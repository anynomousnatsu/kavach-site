"""Offline JSON-LD and static semantics checks against the saved live crawl."""
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
import json, re

OUT = Path(__file__).parent
crawl = json.loads((OUT/'crawl.json').read_text(encoding='utf-8'))

def walk(value, path='$'):
    if isinstance(value, dict):
        yield path, value
        for key, child in value.items():
            yield from walk(child, path+'.'+key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, path+'['+str(index)+']')

class Semantics(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags=Counter(); self.labels=[]; self.controls=[]; self.interactive=[]
        self.microdata=[]; self.schema_rdfa=[]; self.ids=Counter(); self.scripts=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); self.tags[tag]+=1
        if a.get('id'): self.ids[a['id']]+=1
        if tag=='label': self.labels.append(a)
        if tag in {'input','select','textarea'}: self.controls.append(dict(tag=tag,**a))
        if tag in {'button','a'}: self.interactive.append(dict(tag=tag,**a))
        if 'itemscope' in a or 'itemtype' in a or 'itemprop' in a: self.microdata.append(a)
        if 'schema.org' in a.get('vocab','') or 'schema.org' in a.get('typeof',''): self.schema_rdfa.append(a)
        if tag=='script' and a.get('src'): self.scripts.append(a['src'])

pages=[]; top_types=Counter(); all_types=Counter(); total_blocks=0
for page in crawl['pages']:
    source=(OUT/page['body_file']).read_text(encoding='utf-8')
    static=Semantics(); static.feed(source)
    result={'url':page['url'],'body_file':page['body_file'],'blocks':len(page.get('schema',[])),
            'syntax_errors':[], 'issues':[], 'top_level_types':[], 'business':[], 'articles':[], 'breadcrumbs':[]}
    total_blocks+=result['blocks']
    for block_index,block in enumerate(page.get('schema',[])):
        if not block.get('valid_json'):
            result['syntax_errors'].append(block.get('error')); continue
        graph=block['data']
        if graph.get('@context') not in {'https://schema.org','https://schema.org/'}:
            result['issues'].append('Unexpected context')
        entities=graph.get('@graph',[graph])
        for entity in entities:
            types=entity.get('@type',[])
            if isinstance(types,str): types=[types]
            if not types: result['issues'].append('Top-level node missing @type')
            result['top_level_types']+=types
            top_types.update(types)
            if 'LocalBusiness' in types:
                business=dict(entity)
                result['business'].append(business)
                if not business.get('address'): result['issues'].append('LocalBusiness: missing Google-required address')
            if 'Article' in types:
                result['articles'].append(entity)
                for key in ['headline','author','datePublished','dateModified','image']:
                    if not entity.get(key): result['issues'].append('Article: missing '+key)
            if 'BreadcrumbList' in types:
                items=entity.get('itemListElement',[])
                result['breadcrumbs'].append(items)
                if len(items)<2: result['issues'].append('BreadcrumbList: fewer than two items')
                for i,item in enumerate(items,1):
                    if item.get('position')!=i or not item.get('name'):
                        result['issues'].append('BreadcrumbList: position/name issue')
                    if i<len(items) and not item.get('item'):
                        result['issues'].append('BreadcrumbList: missing non-final item URL')
        for path,node in walk(graph):
            types=node.get('@type',[])
            all_types.update([types] if isinstance(types,str) else types)
            for key,value in node.items():
                if key in {'@id','url','image','logo','item'} and isinstance(value,str) and not value.startswith(('https://','http://','urn:')):
                    result['issues'].append('Non-absolute URL: '+path+'.'+key)
                if key in {'datePublished','dateModified'}:
                    if not re.match(r'^\d{4}-\d{2}-\d{2}(T.*)?$',str(value)):
                        result['issues'].append('Invalid ISO date: '+path+'.'+key)
                    elif str(value)[:10]>'2026-10-21':
                        result['issues'].append('Future date: '+path+'.'+key)
    label_ids={label.get('for') for label in static.labels}
    unlabeled=[]
    for control in static.controls:
        if control.get('type','').lower() in {'hidden','submit','button','reset','image'}: continue
        if not(control.get('aria-label') or control.get('aria-labelledby') or control.get('id') in label_ids):
            unlabeled.append(control)
    result['static_semantics']={'main':static.tags['main'],'nav':static.tags['nav'],'form':static.tags['form'],
        'unlabeled_controls_candidates':unlabeled,'duplicate_ids':[k for k,v in static.ids.items() if v>1],
        'microdata_count':len(static.microdata),'schema_rdfa_count':len(static.schema_rdfa),
        'external_scripts':static.scripts,'webmcp_static_signal':bool(re.search(r'modelContext|registerTool|toolname=|tooldescription=',source)),
        'ai_catalog_link':bool(re.search(r'rel=[\"\x27]ai-catalog',source)),
        'markdown_alternate':bool(re.search(r'type=[\"\x27]text/markdown',source))}
    pages.append(result)

class JSONLD(HTMLParser):
    def __init__(self):
        super().__init__(); self.capture=False; self.parts=[]; self.blocks=[]
    def handle_starttag(self,tag,attrs):
        if tag=='script' and dict(attrs).get('type')=='application/ld+json':
            self.capture=True; self.parts=[]
    def handle_data(self,data):
        if self.capture: self.parts.append(data)
    def handle_endtag(self,tag):
        if tag=='script' and self.capture:
            self.blocks.append(json.loads(''.join(self.parts))); self.capture=False

rendered=[]
for path in sorted(OUT.glob('*-rendered.html')):
    parser=JSONLD(); parser.feed(path.read_text(encoding='utf-8'))
    raw_url='https://kavachpest.com/contact' if 'contact' in path.name else 'https://kavachpest.com/'
    raw_page=next(p for p in crawl['pages'] if p['url']==raw_url)
    raw_blocks=[b['data'] for b in raw_page['schema'] if b['valid_json']]
    rendered.append({'file':path.name,'json_ld_blocks':len(parser.blocks),'matches_raw':parser.blocks==raw_blocks})
(OUT/'rendered-schema-check.json').write_text(json.dumps(rendered,indent=2),encoding='utf-8')

output={'date':'2026-10-21','method':'offline saved live HTML; JSON syntax and bounded property checks, not official Google validator',
        'page_count':len(pages),'blocks':total_blocks,'top_level_types':dict(top_types),'all_types':dict(all_types),'pages':pages}
(OUT/'schema-validation.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in output.items() if k!='pages'},ensure_ascii=False,indent=2))
for p in pages:
    print(json.dumps({'url':p['url'],'types':p['top_level_types'],'issues':p['issues'],'static':p['static_semantics']},ensure_ascii=False))
