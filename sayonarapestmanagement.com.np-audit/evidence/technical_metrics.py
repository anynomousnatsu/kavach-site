"""Analyze saved responses; no network requests or website modifications."""
import json
from collections import deque
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit
from xml.etree import ElementTree as ET

OUT = Path(__file__).parent
crawl = json.loads((OUT/'crawl.json').read_text(encoding='utf-8'))
pages = {p['url']:p for p in crawl['pages']}
host = urlsplit(crawl['base_url']).hostname
edges, canonical_errors, unexpected_noindex, xrobots, mixed, missing_headers = {}, [], [], [], [], {}
headers = ['strict-transport-security','content-security-policy','x-frame-options','x-content-type-options','referrer-policy']
for url,page in pages.items():
    edges[url] = []
    for a in page['anchors']:
        parsed = urlsplit(urljoin(url,a.get('href','')))
        if parsed.hostname == host:
            edges[url].append(urlunsplit((parsed.scheme,parsed.netloc,parsed.path or '/','','')))
    canonicals = [l.get('href') for l in page['links'] if l.get('rel') == 'canonical']
    if canonicals != [url]: canonical_errors.append({'url':url,'canonicals':canonicals})
    for m in page['meta']:
        if m.get('name','').lower() in {'robots','googlebot'} and 'noindex' in m.get('content','').lower():
            unexpected_noindex.append({'url':url,'meta':m})
    lower_headers = {k.lower():v for k,v in page['headers'].items()}
    if 'x-robots-tag' in lower_headers:xrobots.append({'url':url,'value':lower_headers['x-robots-tag']})
    missing_headers[url] = [h for h in headers if h not in lower_headers]
    for tag in page['links']+page['scripts']+page['images']:
        candidate = tag.get('href',tag.get('src',''))
        if candidate.startswith('http://'): mixed.append({'page':url,'resource':candidate,'tag':tag})

depths={crawl['base_url']:0}
q=deque(depths)
while q:
    u=q.popleft()
    for target in edges.get(u,[]):
        if target in pages and target not in depths:
            depths[target]=depths[u]+1
            q.append(target)

ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','image':'http://www.google.com/schemas/sitemap-image/1.1'}
sitemaps=[]
for record in crawl['sitemaps']:
    tree=ET.parse(OUT/record['body_file'])
    entries=tree.findall('./s:url',ns)
    locs=[e.findtext('s:loc',namespaces=ns) for e in entries]
    dates=[e.text for e in tree.findall('.//s:lastmod',ns)]
    invalid_dates=[]
    future_dates=[]
    for value in dates:
        try:
            parsed=datetime.fromisoformat(value.replace('Z','+00:00'))
            if parsed.replace(tzinfo=parsed.tzinfo or timezone.utc)>datetime(2026,10,21,23,59,59,tzinfo=timezone.utc): future_dates.append(value)
        except ValueError:invalid_dates.append(value)
    deprecated=[]
    for name in ['caption','geo_location','title','license']:
        if tree.findall('.//image:'+name,ns): deprecated.append(name)
    sitemaps.append({'url':record['url'],'status':record['status'],'response_bytes':record['bytes'],
                     'root':tree.getroot().tag,'url_count':len(locs),'unique_urls':len(set(locs)),
                     'index_children':[e.text for e in tree.findall('./s:sitemap/s:loc',ns)],
                     'urls':locs,'lastmod_count':len(dates),'lastmod_unique_values':len(set(dates)),
                     'lastmod_range':[min(dates),max(dates)] if dates else [],'invalid_dates':invalid_dates,'future_dates':future_dates,
                     'image_entries':len(tree.findall('.//image:image',ns)),
                     'max_images_per_url':max([len(e.findall('image:image',ns)) for e in entries] or [0]),
                     'deprecated_image_tags':deprecated,'priority_count':len(tree.findall('.//s:priority',ns)),
                     'changefreq_count':len(tree.findall('.//s:changefreq',ns))})

listed=crawl['sitemap_urls']
out={'html_pages':len(pages),'all_http_200':all(p['status']==200 for p in pages.values()),
     'canonical_errors':canonical_errors,'unexpected_noindex':unexpected_noindex,'html_xrobots_headers':xrobots,
     'mixed_resource_tags':mixed,'missing_security_headers':missing_headers,
     'max_crawl_depth':max(depths.values()),'depths':depths,
     'unreached_inventory_pages':sorted(set(pages)-set(depths)),
     'noninventory_internal_links':sorted({t for e in edges.values() for t in e if t not in pages}),
     'viewport_count':sum(any(m.get('name')=='viewport' for m in p['meta']) for p in pages.values()),
     'max_html_response_bytes':max(p['bytes'] for p in pages.values()),
     'raw_word_count_range':[min(p['word_count'] for p in pages.values()),max(p['word_count'] for p in pages.values())],
     'sitemaps':sitemaps,'sitemap_missing_html':sorted(set(pages)-set(listed)),
     'sitemap_extra_html':sorted(set(listed)-set(pages)),
     'sitemap_all_https':all(u.startswith('https://') for u in listed)}
(OUT/'technical-metrics.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in {'depths','missing_security_headers'}},ensure_ascii=False,indent=2))
