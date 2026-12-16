"""Read-only, robots-aware public crawl. No packages or site changes."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from urllib.robotparser import RobotFileParser
import json, socket, ipaddress, time, xml.etree.ElementTree as ET

BASE = 'https://sayonarapestmanagement.com.np/'
OUT = Path(__file__).parent
UA = 'SayonaraSEOAudit/1.0 (+read-only site audit)'
HOSTS = {'sayonarapestmanagement.com.np', 'www.sayonarapestmanagement.com.np'}
for host in HOSTS:
    for result in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM):
        if not ipaddress.ip_address(result[4][0]).is_global:
            raise RuntimeError('Public address required')

def fetch(url):
    started = time.monotonic()
    try:
        response = urlopen(Request(url, headers={'User-Agent': UA}), timeout=30)
    except HTTPError as exc:
        response = exc
    with response:
        raw = response.read(8_000_000)
        return {'requested_url': url, 'url': response.url, 'status': response.code,
                'headers': dict(response.headers), 'elapsed_ms': round((time.monotonic()-started)*1000),
                'bytes': len(raw), 'body': raw.decode(response.headers.get_content_charset() or 'utf-8', errors='replace')}

def normalize(href, parent):
    u = urlsplit(urljoin(parent, href))
    if u.scheme not in {'https', 'http'} or u.hostname not in HOSTS:
        return None
    path = u.path or '/'
    return urlunsplit((u.scheme, u.netloc, path, '', ''))

class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.data = {'titles': [], 'meta': [], 'links': [], 'anchors': [], 'images': [], 'headings': [], 'schema': [], 'scripts': [], 'forms': []}
        self.capture = None
        self.buffer = []
        self.ignore = 0
        self.text = []
        self.html_lang = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.html_lang = a.get('lang')
        if tag == 'meta': self.data['meta'].append(a)
        if tag == 'link': self.data['links'].append(a)
        if tag == 'a': self.data['anchors'].append(a)
        if tag == 'img': self.data['images'].append(a)
        if tag == 'form': self.data['forms'].append(a)
        if tag == 'script': self.data['scripts'].append(a)
        if tag in {'script', 'style'}: self.ignore += 1
        if tag == 'title' or tag in {'h1','h2','h3','h4','h5','h6'} or (tag == 'script' and a.get('type') == 'application/ld+json'):
            self.capture, self.buffer = tag, []
    def handle_endtag(self, tag):
        if self.capture == tag:
            value = ''.join(self.buffer).strip()
            if tag == 'title': self.data['titles'].append(value)
            elif tag == 'script':
                try: self.data['schema'].append({'valid_json': True, 'data': json.loads(value)})
                except Exception as exc: self.data['schema'].append({'valid_json': False, 'error': str(exc), 'raw': value})
            else: self.data['headings'].append({'level': tag, 'text': ' '.join(value.split())})
            self.capture, self.buffer = None, []
        if tag in {'script', 'style'}: self.ignore = max(0,self.ignore-1)
    def handle_data(self, value):
        if self.capture: self.buffer.append(value)
        if not self.ignore and value.strip(): self.text.append(value.strip())

def store_response(name, response):
    (OUT / name).write_text(response['body'], encoding='utf-8')
    response['body_file'] = name
    return {k:v for k,v in response.items() if k != 'body'}

OUT.mkdir(parents=True, exist_ok=True)
(OUT/'pages').mkdir(exist_ok=True)
robots = fetch(urljoin(BASE, 'robots.txt'))
robot = RobotFileParser()
if robots['status'] == 200: robot.parse(robots['body'].splitlines())
elif robots['status'] in {404,410}: robot.parse([])
else: raise RuntimeError(f"robots unavailable: {robots['status']}")
robots_record = store_response('robots.txt', robots)
sitemaps = robot.site_maps() or [urljoin(BASE, 'sitemap_index.xml'), urljoin(BASE,'wp-sitemap.xml'),urljoin(BASE,'sitemap.xml')]
sitemap_records, sitemap_urls = [], []
maps_seen=set()
while sitemaps and len(maps_seen)<30:
    sitemap=sitemaps.pop(0)
    if sitemap in maps_seen:continue
    maps_seen.add(sitemap)
    if urlsplit(sitemap).hostname not in HOSTS: continue
    time.sleep(1)
    try:r = fetch(sitemap)
    except Exception as exc:
        sitemap_records.append({'requested_url':sitemap,'error':str(exc)})
        continue
    sitemap_records.append(store_response('sitemap.xml' if not sitemap_records else f'sitemap-{len(sitemap_records)}.xml',r))
    if r['status'] == 200:
        try:tree = ET.fromstring(r['body'])
        except ET.ParseError:continue
        for entry in tree:
            loc=next((e.text.strip() for e in entry if e.tag.split('}')[-1]=='loc' and e.text),None)
            if not loc:continue
            if tree.tag.split('}')[-1]=='sitemapindex':sitemaps.append(loc)
            elif tree.tag.split('}')[-1]=='urlset':sitemap_urls.append(loc)

pending = [BASE] + [u for u in sitemap_urls if normalize(u,BASE) == u]
seen, records, skipped = set(), [], []
def crawl_one(url):
    time.sleep(1)
    try:
        r = fetch(url)
        name = 'pages/' + (urlsplit(url).path.strip('/').replace('/','__') or 'home') + '.html'
        rec = store_response(name, r)
        p = Parser()
        if 'text/html' in next((v for k,v in r['headers'].items() if k.lower() == 'content-type'), ''):
            p.feed(r['body'])
            rec.update(p.data)
            rec['html_lang'] = p.html_lang
            rec['text'] = '\n'.join(p.text)
            rec['word_count'] = len(rec['text'].split())
        return rec
    except Exception as exc: return {'requested_url':url,'error':str(exc)}

with ThreadPoolExecutor(max_workers=5) as pool:
    while pending and len(seen) < 500:
        batch = []
        for url in list(dict.fromkeys(pending)):
            if url in seen: continue
            if not robot.can_fetch(UA,url):
                skipped.append({'url':url,'reason':'robots.txt disallow'})
                seen.add(url)
                continue
            batch.append(url); seen.add(url)
            if len(batch) == 5 or len(seen) == 500: break
        pending = [u for u in pending if u not in seen]
        if not batch: break
        for rec in pool.map(crawl_one,batch):
            records.append(rec)
            print(json.dumps({'url':rec['requested_url'],'status':rec.get('status'),'bytes':rec.get('bytes'),'error':rec.get('error')}),flush=True)
            for anchor in rec.get('anchors',[]):
                u = normalize(anchor.get('href',''),rec.get('url',rec['requested_url']))
                if u and u not in seen and not urlsplit(u).path.lower().endswith(('.pdf','.png','.webp','.jpg','.svg','.jpeg','.css','.js','.woff2','.ico','.xml','.txt')):
                    pending.append(u)
        (OUT/'crawl.json').write_text(json.dumps({'base_url':BASE,'robots':robots_record,'sitemaps':sitemap_records,'sitemap_urls':sitemap_urls,'pages':records,'skipped':skipped,'remaining':pending},ensure_ascii=False,indent=2),encoding='utf-8')
print(f'COMPLETE: {len(records)} pages, {len(skipped)} blocked, {len(pending)} pending',flush=True)
