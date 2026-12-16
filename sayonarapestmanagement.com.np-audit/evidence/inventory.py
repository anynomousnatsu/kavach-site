from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
import csv,json,re,time,hashlib

OUT=Path(__file__).parent
crawl=json.loads((OUT/'crawl.json').read_text(encoding='utf-8'))
assets=set()
class AssetParser(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag in {'img','source','script'} and a.get('src'):assets.add(urljoin('https://sayonarapestmanagement.com.np/',a['src']))
  for key in ['data-src','data-thumbnail','data-original']:
   if a.get(key):assets.add(urljoin(self.base,a[key]))
  if tag in {'img','source'}:
   for item in a.get('srcset','').split(','):
    if item.strip():assets.add(urljoin('https://sayonarapestmanagement.com.np/',item.strip().split()[0]))
  if tag=='link' and a.get('rel') in {'stylesheet','icon','preload'}:assets.add(urljoin(self.base,a.get('href','')))
  if tag=='a' and a.get('href','').endswith('.pdf'):assets.add(urljoin('https://sayonarapestmanagement.com.np/',a['href']))

rows=[]
for p in crawl['pages']:
 parser=AssetParser();parser.base=p['url'];parser.feed((OUT/p['body_file']).read_text(encoding='utf-8'))
 meta={m.get('name',m.get('property','')).lower():m.get('content','') for m in p['meta']}
 canon=[l.get('href') for l in p['links'] if l.get('rel')=='canonical']
 h1=[h['text'] for h in p['headings'] if h['level']=='h1']
 rows.append({'url':p['url'],'status':p['status'],'title':' | '.join(p['titles']),'title_chars':len(p['titles'][0]) if p['titles'] else 0,'description':meta.get('description',''),'description_chars':len(meta.get('description','')),'canonical':' | '.join(canon),'h1':' | '.join(h1),'h1_count':len(h1),'lang':p.get('html_lang'),'robots':meta.get('robots',''),'words_with_navigation_footer':p['word_count'],'images':len(p['images']),'missing_alt':sum('alt' not in i for i in p['images']),'empty_alt':sum('alt' in i and not i['alt'].strip() for i in p['images']),'missing_dimensions':sum(not i.get('width') or not i.get('height') for i in p['images']),'html_bytes':p['bytes']})
with (OUT/'page-inventory.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

def fetch(url):
 time.sleep(1)
 try:
  try:r=urlopen(Request(url,headers={'User-Agent':'SayonaraSEOAudit/1.0'}),timeout=20)
  except HTTPError as e:r=e
  with r:
   body=r.read(8_000_000)
   info={'url':url,'final_url':r.url,'status':r.status,'bytes':len(body),'headers':dict(r.headers),'sha256':hashlib.sha256(body).hexdigest()}
   if urlsplit(url).path.endswith('.css'):
    name=urlsplit(url).path.rsplit('/',1)[-1];(OUT/name).write_bytes(body)
    info['font_urls']=[urljoin(url,m.strip(' \"\'')) for m in re.findall(r'url\(([^)]+)\)',body.decode(errors='replace')) if not m.startswith('data:')]
   return info
 except Exception as e:return {'url':url,'error':str(e)}

assets={a for a in assets if urlsplit(a).hostname=='sayonarapestmanagement.com.np'}
previous=json.loads((OUT/'assets.json').read_text(encoding='utf-8')) if (OUT/'assets.json').exists() else []
cached={a['url']:a for a in previous if a.get('status')==200}
with ThreadPoolExecutor(max_workers=5) as pool:
 results=[cached[a] for a in sorted(assets) if a in cached]+list(pool.map(fetch,sorted(assets-set(cached))))
 fonts={u for a in results for u in a.get('font_urls',[]) if urlsplit(u).hostname=='sayonarapestmanagement.com.np' and urlsplit(u).path.lower().endswith(('.woff','.woff2','.ttf','.eot','.svg'))}
 results+=[cached[a] for a in sorted(fonts-assets) if a in cached]+list(pool.map(fetch,sorted(fonts-assets-set(cached))))
(OUT/'assets.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps({'pages':len(rows),'unique_titles':len({r['title'] for r in rows}),'unique_descriptions':len({r['description'] for r in rows}),'one_h1':sum(r['h1_count']==1 for r in rows),'missing_alt_occurrences':sum(r['missing_alt'] for r in rows),'missing_dimension_occurrences':sum(r['missing_dimensions'] for r in rows),'assets':len(results),'failed_assets':[a for a in results if a.get('status')!=200],'largest_assets':sorted([{'url':a['url'],'bytes':a.get('bytes',0)} for a in results],key=lambda a:a['bytes'],reverse=True)[:8]},ensure_ascii=True,indent=2))
