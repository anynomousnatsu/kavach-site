"""Bounded read-only normalization/error probes with robots and SSRF checks."""
import hashlib, json, ssl, sys, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser
from requests.adapters import HTTPAdapter
sys.path.insert(0, r'C:\Users\Administrator\.codex\repos\claude-seo\scripts')
from url_safety import safe_requests_session

OUT = Path(__file__).parent
DOMAIN = 'sayonarapestmanagement.com.np'
BASE = 'https://' + DOMAIN + '/'
HOSTS = {DOMAIN, 'www.'+DOMAIN, 'mail.'+DOMAIN}
UA = 'SayonaraSEOAudit/1.0 (+read-only site audit)'

class SystemTrustAdapter(HTTPAdapter):
    def init_poolmanager(self, connections, maxsize, block=False, **kwargs):
        kwargs['ssl_context'] = ssl.create_default_context()
        return super().init_poolmanager(connections, maxsize, block=block, **kwargs)

def single(url):
    if urlsplit(url).hostname not in HOSTS:
        raise ValueError('Outside fixed audited host allowlist')
    with safe_requests_session(url) as session:
        session.mount('https://', SystemTrustAdapter())
        with session.get(url, headers={'User-Agent':UA}, timeout=15, allow_redirects=False) as response:
            raw = response.content
            return {'url':url, 'status':response.status_code, 'location':response.headers.get('Location'),
                    'headers':dict(response.headers), 'bytes':len(raw), 'sha256':hashlib.sha256(raw).hexdigest()}, raw.decode(response.encoding or 'utf-8', errors='replace')

main_robot = RobotFileParser()
main_robot.parse((OUT/'robots.txt').read_text(encoding='utf-8').splitlines())
robots = {DOMAIN:main_robot}
robot_evidence = []

def permitted(url):
    host = urlsplit(url).hostname
    if host not in robots:
        rurl = 'https://' + host + '/robots.txt'
        record, body = single(rurl)
        robot_evidence.append(record)
        (OUT/('robots-'+host.split('.')[0]+'.txt')).write_text(body,encoding='utf-8')
        parser = RobotFileParser()
        if record['status'] == 200: parser.parse(body.splitlines())
        elif record['status'] in {404,410}: parser.parse([])
        elif record['status'] in {301,302,307,308} and urlsplit(urljoin(rurl,record['location'] or '')).hostname == DOMAIN:
            parser = main_robot
        else: raise ValueError('Robots unavailable: '+str(record['status']))
        robots[host] = parser
    return robots[host].can_fetch(UA,url)

urls = ['http://'+DOMAIN+'/', 'https://www.'+DOMAIN+'/', BASE+'index.php',
        BASE+'services', BASE+'services/', BASE+'about-us',
        BASE+'audit-missing-page-20261021', 'https://mail.'+DOMAIN+'/']
records = []
for original in urls:
    chain=[]
    target=original
    try:
        for hop in range(4):
            if not permitted(target): raise ValueError('robots.txt disallows audit request')
            record, body = single(target)
            chain.append(record)
            if record['status'] in {301,302,303,307,308} and record.get('location'):
                target=urljoin(target,record['location'])
            else:
                name='variant-'+str(len(records))+'.html'
                (OUT/name).write_text(body,encoding='utf-8')
                record['body_file']=name
                break
        else: raise ValueError('Exceeded three redirect hops')
        records.append({'requested_url':original,'chain':chain,'final_url':target,
                        'final_status':chain[-1]['status'],'redirects':len(chain)-1})
    except Exception as exc:
        records.append({'requested_url':original,'chain':chain,'error':str(exc)})
    time.sleep(0.7)

result={'measured_at_utc':datetime.now(timezone.utc).isoformat(),
        'method':'SSRF-safe pinned sessions; system trust; TLS verification enabled; fixed main/www/mail hosts; robots checked; no forms',
        'additional_robots_responses':robot_evidence,'probes':records}
(OUT/'variants.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps([{'requested_url':r['requested_url'],'chain':[{k:c[k] for k in ['url','status','location']} for c in r['chain']],'error':r.get('error')} for r in records],indent=2))
