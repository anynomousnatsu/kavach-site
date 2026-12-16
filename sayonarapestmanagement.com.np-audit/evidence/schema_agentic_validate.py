"""Offline structured-data and saved CDP accessibility evidence summary."""
from collections import Counter
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import json, re

OUT=Path(__file__).parent
crawl=json.loads((OUT/'crawl.json').read_text(encoding='utf-8'))

def nodes(value,path='$'):
    if isinstance(value,dict):
        yield path,value
        for key,child in value.items(): yield from nodes(child,path+'.'+key)
    elif isinstance(value,list):
        for i,child in enumerate(value): yield from nodes(child,path+'['+str(i)+']')

class Markup(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=Counter(); self.ids=Counter(); self.micro=[]; self.rdfa=[]
        self.labels=[]; self.controls=[]; self.links=[]; self.schema=[]; self.parts=[]; self.capture=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs); self.tags[tag]+=1
        if a.get('id'): self.ids[a['id']]+=1
        if tag=='label': self.labels.append(a)
        if tag in {'input','select','textarea'}: self.controls.append(dict(tag=tag,**a))
        if tag=='link': self.links.append(a)
        if 'itemscope' in a or 'itemtype' in a or 'itemprop' in a: self.micro.append(dict(tag=tag,**a))
        if 'schema.org' in a.get('vocab','') or 'schema.org' in a.get('typeof',''): self.rdfa.append(dict(tag=tag,**a))
        if tag=='script' and a.get('type')=='application/ld+json': self.capture=True; self.parts=[]
    def handle_data(self,data):
        if self.capture: self.parts.append(data)
    def handle_endtag(self,tag):
        if tag=='script' and self.capture:
            raw=''.join(self.parts)
            try: self.schema.append({'valid_json':True,'data':json.loads(raw)})
            except Exception as exc: self.schema.append({'valid_json':False,'error':str(exc)})
            self.capture=False

pages=[]; total_types=Counter(); all_types=Counter(); total_blocks=0; valid_blocks=0
for page in crawl['pages']:
    source=(OUT/page['body_file']).read_text(encoding='utf-8'); p=Markup(); p.feed(source)
    rec={'url':page['url'],'body_file':page['body_file'],'blocks':len(p.schema),'syntax_errors':[],
         'issues':[],'entities':[],'types':[],'unresolved_internal_ids':[],'faq':[]}
    total_blocks+=len(p.schema); defined=set(); referenced=set()
    for block in p.schema:
        if not block['valid_json']: rec['syntax_errors'].append(block['error']); continue
        valid_blocks+=1; data=block['data']
        top=data.get('@graph',[data]) if isinstance(data,dict) else data
        if isinstance(data,dict) and data.get('@context') not in ['https://schema.org','https://schema.org/','http://schema.org','http://schema.org/']:
            rec['issues'].append('Missing or unexpected top-level context')
        for entity in top:
            types=entity.get('@type',[]); types=[types] if isinstance(types,str) else types
            rec['types']+=types; total_types.update(types); rec['entities'].append(entity)
            if not types: rec['issues'].append('Top-level entity without @type')
            if 'BreadcrumbList' in types:
                items=entity.get('itemListElement',[])
                if len(items)<2: rec['issues'].append('BreadcrumbList has fewer than two ListItems')
                for i,item in enumerate(items,1):
                    if item.get('position')!=i or not item.get('name'): rec['issues'].append('Breadcrumb name/position issue')
                    if i<len(items) and not item.get('item'): rec['issues'].append('Nonfinal breadcrumb missing item')
            if 'FAQPage' in types: rec['faq']+=entity.get('mainEntity',[])
        for path,node in nodes(data):
            types=node.get('@type',[]); all_types.update([types] if isinstance(types,str) else types)
            if node.get('@id'):
                (defined if len(node)>1 else referenced).add(node['@id'])
            for key,value in node.items():
                if key in {'@id','url','contentUrl','thumbnailUrl','sameAs','item'}:
                    for url in value if isinstance(value,list) else [value]:
                        if isinstance(url,str) and not url.startswith(('https://','http://','urn:')):
                            rec['issues'].append('Nonabsolute URL at '+path+'.'+key)
                if key in {'dateModified','datePublished'}:
                    try: datetime.fromisoformat(value.replace('Z','+00:00'))
                    except Exception: rec['issues'].append('Invalid date at '+path+'.'+key)
    rec['unresolved_internal_ids']=sorted(x for x in referenced-defined if x.startswith(page['url']+'#'))
    label_ids={label.get('for') for label in p.labels if label.get('for')}
    unlabeled=[c for c in p.controls if c.get('type','').lower() not in {'hidden','submit','button','reset','image'} and not(c.get('aria-label') or c.get('aria-labelledby') or c.get('id') in label_ids)]
    rec['semantics']={'main':p.tags['main'],'nav':p.tags['nav'],'forms':p.tags['form'],'duplicate_ids':[k for k,v in p.ids.items() if v>1],
        'unlabelled_control_candidates':unlabeled,'microdata':p.micro,'schema_rdfa':p.rdfa,
        'static_webmcp_signal':bool(re.search(r'modelContext|registerTool|toolname=|tooldescription=',source)),
        'ai_catalog_link':any(a.get('rel')=='ai-catalog' for a in p.links),
        'markdown_link':any(a.get('type')=='text/markdown' for a in p.links)}
    pages.append(rec)
result={'date':'2026-10-21','method':'offline raw/rendered HTML parsing and documented property checks, not official validator',
        'pages':pages,'page_count':len(pages),'blocks':total_blocks,'valid_blocks':valid_blocks,
        'top_level_types':dict(total_types),'all_types':dict(all_types)}
rendered=[]
for file in sorted(OUT.glob('*-rendered.html')):
    p=Markup(); p.feed(file.read_text(encoding='utf-8'))
    raw_url=crawl['base_url']+'contact-us/' if 'contact' in file.name else crawl['base_url']
    raw=next((x for x in crawl['pages'] if x['url']==raw_url),None)
    rendered.append({'file':file.name,'blocks':len(p.schema),'all_valid':all(b['valid_json'] for b in p.schema),
                     'matches_raw':p.schema==raw.get('schema') if raw else None})
result['rendered_checks']=rendered
(OUT/'schema-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
roles={'button','link','textbox','combobox','checkbox','radio','searchbox','spinbutton','listbox','menuitem','slider','switch','DisclosureTriangle'}
ax=[]
for path in sorted(OUT.glob('*-ax.json')):
    tree=json.loads(path.read_text(encoding='utf-8')); exposed=[n for n in tree.get('nodes',[]) if not n.get('ignored',False)]
    interactive=[n for n in exposed if n.get('role',{}).get('value') in roles]
    missing=[{'nodeId':n.get('nodeId'),'backendDOMNodeId':n.get('backendDOMNodeId'),'role':n.get('role',{}).get('value'),'properties':n.get('properties')} for n in interactive if not str(n.get('name',{}).get('value','')).strip()]
    ax.append({'file':path.name,'exposed_nodes':len(exposed),'interactive_count':len(interactive),'roles':dict(Counter(n.get('role',{}).get('value') for n in exposed)),
        'unnamed_interactive':missing,'form_controls':[{'role':n['role']['value'],'name':n.get('name',{}).get('value'),'backendDOMNodeId':n.get('backendDOMNodeId')} for n in interactive if n['role']['value'] not in {'button','link','DisclosureTriangle'}]})
(OUT/'agent-ax-summary.json').write_text(json.dumps({'date':'2026-10-21','method':'CDP exposed role/name scan only, not axe or Agent-UX heuristic','snapshots':ax},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'pages':len(pages),'blocks':total_blocks,'valid_blocks':valid_blocks,'types':dict(total_types),'issues':[{'url':p['url'],'issues':p['issues']} for p in pages if p['issues']],
                  'rendered_checks':rendered,'ax':[{'file':a['file'],'unnamed_count':len(a['unnamed_interactive']),'form_controls':a['form_controls']} for a in ax]},ensure_ascii=True,indent=2))
