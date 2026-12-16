"""Bounded, read-only same-host probes; public DNS pinned per HTTPS request."""
from pathlib import Path
from urllib.robotparser import RobotFileParser
from urllib.parse import urlsplit
import hashlib, http.client, ipaddress, json, socket, ssl, time

OUT = Path(__file__).parent
BASE = 'https://kavachpest.com'
HOST = 'kavachpest.com'
UA = 'KavachSEOAudit/1.0 (+read-only site audit)'
robot = RobotFileParser()
robot.parse((OUT/'robots.txt').read_text(encoding='utf-8').splitlines())

class PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self, host, pinned):
        super().__init__(host, timeout=20, context=ssl.create_default_context())
        self.pinned = pinned
    def connect(self):
        self.sock = socket.create_connection((self.pinned, 443), timeout=20)
        self.sock = self._context.wrap_socket(self.sock, server_hostname=HOST)

probes = [
    ('/llms.txt', 'text/plain'),
    ('/.well-known/ai-catalog.json', 'application/json'),
    ('/ai-catalog.json', 'application/json'),
    ('/.well-known/api-catalog', 'application/linkset+json'),
    ('/.well-known/oauth-protected-resource', 'application/json'),
    ('/.well-known/oauth-authorization-server', 'application/json'),
    ('/.well-known/agent-card.json', 'application/json'),
    ('/.well-known/ucp', 'application/json'),
    ('/', 'text/markdown'),
    ('/index.md', 'text/markdown'),
]
records = []
for index, (path, accept) in enumerate(probes):
    url = BASE + path
    if not robot.can_fetch(UA, url):
        records.append({'requested_url': url, 'skipped': 'robots.txt disallow'})
        continue
    if urlsplit(url).hostname != HOST or urlsplit(url).scheme != 'https':
        raise RuntimeError('Unexpected target')
    addresses = {item[4][0] for item in socket.getaddrinfo(HOST, 443, type=socket.SOCK_STREAM)}
    if not addresses or any(not ipaddress.ip_address(a).is_global for a in addresses):
        raise RuntimeError('Only publicly routable DNS results allowed')
    pinned = next((a for a in sorted(addresses) if ipaddress.ip_address(a).version == 4), sorted(addresses)[0])
    record = {'requested_url': url, 'accept': accept, 'redirects_followed': False}
    connection = PinnedHTTPS(HOST, pinned)
    try:
        connection.request('GET', path, headers={'User-Agent': UA, 'Accept': accept})
        response = connection.getresponse()
        raw = response.read(500001)
        record.update(status=response.status, headers=dict(response.getheaders()), bytes=len(raw), truncated=len(raw)>500000)
        name = 'discovery-' + str(index) + '.txt'
        text = raw[:500000].decode('utf-8', errors='replace')
        (OUT/name).write_text(text, encoding='utf-8')
        record.update(body_file=name, sha256=hashlib.sha256(raw).hexdigest(), body_prefix=text[:1200])
    except Exception as exc:
        record['error'] = str(exc)
    finally:
        connection.close()
    records.append(record)
    print(json.dumps({k:v for k,v in record.items() if k in {'requested_url','accept','status','error','bytes'}}, ensure_ascii=False), flush=True)
    (OUT/'discovery.json').write_text(json.dumps({'date':'2026-10-21','method':'HTTPS, certificate-verified, public DNS pinned, no redirects, one-second spacing','probes':records}, ensure_ascii=False, indent=2),encoding='utf-8')
    time.sleep(1)
