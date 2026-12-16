"""Bounded read-only URL normalization probes using bundled SSRF-safe fetcher."""
import hashlib, json, sys, time, ssl
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit
sys.path.insert(0, r'C:\Users\Administrator\.codex\repos\claude-seo\scripts')
from url_safety import safe_requests_session
from requests.adapters import HTTPAdapter

class SystemTrustAdapter(HTTPAdapter):
    def init_poolmanager(self, connections, maxsize, block=False, **kwargs):
        kwargs['ssl_context'] = ssl.create_default_context()
        return super().init_poolmanager(connections, maxsize, block=block, **kwargs)

OUT = Path(__file__).parent
UA = 'KavachSEOAudit/1.0 (+read-only site audit)'
HOSTS = {'kavachpest.com', 'www.kavachpest.com'}
urls = [
    'http://kavachpest.com/', 'https://www.kavachpest.com/',
    'https://kavachpest.com/index.html', 'https://kavachpest.com/services.html',
    'https://kavachpest.com/services/', 'https://kavachpest.com/thank-you',
    'https://kavachpest.com/audit-missing-page-20261021',
    'https://kavachpest.com/404'
]
records = []
for original in urls:
    chain = []
    target = original
    try:
        for hop in range(6):
            if urlsplit(target).hostname not in HOSTS:
                raise ValueError('Redirect outside fixed audited hosts')
            with safe_requests_session(target) as session:
                session.mount('https://', SystemTrustAdapter())
                response = session.get(target, headers={'User-Agent': UA}, timeout=15,
                                       allow_redirects=False)
                raw = response.content
                headers = dict(response.headers)
                body = raw.decode(response.encoding or 'utf-8', errors='replace')
                chain.append({'url': target, 'status': response.status_code,
                              'location': headers.get('Location'), 'headers': headers,
                              'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
                if response.status_code in {301, 302, 303, 307, 308} and headers.get('Location'):
                    target = urljoin(target, headers['Location'])
                else:
                    name = 'variant-' + str(len(records)) + '.html'
                    (OUT/name).write_text(body, encoding='utf-8')
                    chain[-1]['body_file'] = name
                    break
        else:
            raise ValueError('Redirect hop limit exceeded')
        records.append({'requested_url': original, 'chain': chain, 'final_url': target,
                        'final_status': chain[-1]['status'], 'redirects': len(chain)-1})
    except Exception as exc:
        records.append({'requested_url': original, 'chain': chain, 'error': str(exc)})
    time.sleep(0.35)
result = {'measured_at_utc': datetime.now(timezone.utc).isoformat(), 'method': 'Bundled url_safety.safe_requests_session; fixed domain allowlist; Python/Windows system TLS trust; certificate verification enabled; no form submission', 'probes': records}
(OUT/'variants.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps([{'requested_url':r['requested_url'], 'chain':[{k:c[k] for k in ['url','status','location']} for c in r['chain']], 'error':r.get('error')} for r in records], indent=2))
