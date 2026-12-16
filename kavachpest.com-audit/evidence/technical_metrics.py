"""Analyze saved evidence only; does not access network or change website files."""
import json
from collections import deque
from datetime import date
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit
from xml.etree import ElementTree as ET

OUT = Path(__file__).parent
crawl = json.loads((OUT/'crawl.json').read_text(encoding='utf-8'))
pages = {p['url']: p for p in crawl['pages']}
edges, mixed, canonical_errors, unexpected_noindex, hreflang_errors = {}, [], [], [], []
headers = ['strict-transport-security', 'content-security-policy', 'x-frame-options', 'x-content-type-options', 'referrer-policy']
missing_headers = {}
for url, page in pages.items():
    edges[url] = []
    for anchor in page['anchors']:
        parsed = urlsplit(urljoin(url, anchor.get('href', '')))
        if parsed.hostname == 'kavachpest.com':
            edges[url].append(urlunsplit((parsed.scheme, parsed.netloc, parsed.path or '/', '', '')))
    canonical = [l.get('href') for l in page['links'] if l.get('rel') == 'canonical']
    if canonical != [url]: canonical_errors.append({'url': url, 'canonicals': canonical})
    for meta in page['meta']:
        if meta.get('name','').lower() == 'robots' and 'noindex' in meta.get('content','').lower():
            unexpected_noindex.append(url)
    for tag in page['links'] + page['scripts'] + page['images']:
        if tag.get('href', tag.get('src', '')).startswith('http://'): mixed.append({'url':url,'tag':tag})
    missing_headers[url] = [h for h in headers if h not in {k.lower() for k in page['headers']}]
    alternates = {l['hreflang']:l.get('href') for l in page['links'] if l.get('hreflang')}
    for language, target in alternates.items():
        target_page = pages.get(target)
        reciprocal = {} if target_page is None else {l['hreflang']:l.get('href') for l in target_page['links'] if l.get('hreflang')}
        if reciprocal != alternates: hreflang_errors.append({'url':url,'language':language,'target':target})

depths = {crawl['base_url']: 0}
queue = deque(depths)
while queue:
    parent = queue.popleft()
    for target in edges.get(parent, []):
        if target in pages and target not in depths:
            depths[target] = depths[parent]+1
            queue.append(target)

tree = ET.parse(OUT/'sitemap.xml')
ns = {'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
listed = [e.text for e in tree.findall('.//s:loc',ns)]
lastmod = [e.text for e in tree.findall('.//s:lastmod',ns)]
invalid_dates = []
for value in lastmod:
    try: date.fromisoformat(value)
    except ValueError: invalid_dates.append(value)

metrics = {
    'html_pages':len(pages), 'status_counts': {str(k):sum(p['status']==k for p in pages.values()) for k in sorted({p['status'] for p in pages.values()})},
    'max_crawl_depth':max(depths.values()), 'depths': depths,
    'orphan_pages_within_observed_inventory':sorted(set(pages)-set(depths)),
    'noninventory_internal_anchor_targets': sorted({t for links in edges.values() for t in links if t not in pages}),
    'canonical_errors': canonical_errors, 'unexpected_noindex': unexpected_noindex,
    'mixed_resource_tag_urls':mixed, 'hreflang_reciprocity_errors':hreflang_errors,
    'missing_security_headers':missing_headers,
    'viewport_count':sum(any(m.get('name')=='viewport' for m in p['meta']) for p in pages.values()),
    'min_raw_word_count_including_navigation_footer':min(p['word_count'] for p in pages.values()),
    'max_raw_word_count_including_navigation_footer':max(p['word_count'] for p in pages.values()),
    'max_http_html_bytes':max(p['bytes'] for p in pages.values()),
    'sitemap':{'http_status':crawl['sitemaps'][0]['status'], 'http_bytes':crawl['sitemaps'][0]['bytes'],
               'xml_root':tree.getroot().tag, 'url_count':len(listed),'unique_url_count':len(set(listed)),
               'missing_html_urls':sorted(set(pages)-set(listed)), 'extra_html_urls':sorted(set(listed)-set(pages)),
               'all_https':all(u.startswith('https://') for u in listed), 'lastmod_values':sorted(set(lastmod)),
               'invalid_lastmod':invalid_dates, 'priority_count':len(tree.findall('.//s:priority',ns)),
               'changefreq_count':len(tree.findall('.//s:changefreq',ns))}
}
(OUT/'technical-metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in metrics.items() if k not in {'depths','missing_security_headers'}},ensure_ascii=False,indent=2))
