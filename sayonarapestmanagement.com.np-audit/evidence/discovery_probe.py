"""Bounded, certificate-verified same-host HTTPS probes with DNS pinning."""
from pathlib import Path
from urllib.robotparser import RobotFileParser
from urllib.parse import urlsplit
import http.client, ipaddress, json, socket, ssl, time

OUT=Path(__file__).parent
crawl=json.loads((OUT/'crawl.json').read_text(encoding='utf-8'))
BASE=crawl['base_url'].rstrip('/'); HOST=urlsplit(BASE).hostname
UA='ReadOnlySEOAudit/1.0'
robot=RobotFileParser(); robot.parse((OUT/'robots.txt').read_text(encoding='utf-8').splitlines())

class PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self,ip): super().__init__(HOST,timeout=20,context=ssl.create_default_context()); self.pinned=ip
    def connect(self):
        self.sock=socket.create_connection((self.pinned,443),timeout=20)
        self.sock=self._context.wrap_socket(self.sock,server_hostname=HOST)

probes=[('/llms.txt','text/plain'),('/.well-known/ai-catalog.json','application/json'),('/ai-catalog.json','application/json'),
        ('/.well-known/api-catalog','application/linkset+json'),('/.well-known/oauth-protected-resource','application/json'),
        ('/.well-known/oauth-authorization-server','application/json'),('/.well-known/agent-card.json','application/json'),
        ('/.well-known/ucp','application/json'),('/','text/markdown'),('/index.md','text/markdown')]
records=[]
for index,(path,accept) in enumerate(probes):
    url=BASE+path; rec={'requested_url':url,'accept':accept,'redirects_followed':False}
    if not robot.can_fetch(UA,url): rec['skipped']='robots disallow'; records.append(rec); continue
    ips={item[4][0] for item in socket.getaddrinfo(HOST,443,type=socket.SOCK_STREAM)}
    if not ips or any(not ipaddress.ip_address(a).is_global for a in ips): raise RuntimeError('Nonpublic DNS result')
    ip=next((a for a in sorted(ips) if ipaddress.ip_address(a).version==4),sorted(ips)[0]); conn=PinnedHTTPS(ip)
    try:
        conn.request('GET',path,headers={'User-Agent':UA,'Accept':accept}); response=conn.getresponse(); raw=response.read(300001)
        name='discovery-'+str(index)+'.txt'; text=raw[:300000].decode('utf-8',errors='replace'); (OUT/name).write_text(text,encoding='utf-8')
        rec.update(status=response.status,headers=dict(response.getheaders()),bytes=len(raw),truncated=len(raw)>300000,body_file=name,body_prefix=text[:400])
    except Exception as exc: rec['error']=str(exc)
    finally: conn.close()
    records.append(rec); print(json.dumps({k:v for k,v in rec.items() if k in {'requested_url','status','error'}},ensure_ascii=True),flush=True)
    (OUT/'discovery.json').write_text(json.dumps({'date':'2026-10-21','method':'certificate-verified HTTPS, public DNS pinning, one-second spacing, no redirects','probes':records},ensure_ascii=False,indent=2),encoding='utf-8')
    time.sleep(1)
