from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError
import json

out=Path(__file__).parent
def run(strategy):
    url='https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=https%3A%2F%2Fsayonarapestmanagement.com.np%2F&strategy='+strategy+'&category=performance&category=accessibility&category=seo&category=best-practices'
    try:
        r=urlopen(Request(url,headers={'User-Agent':'SayonaraSEOAudit/1.0'}),timeout=55)
    except HTTPError as e: r=e
    except Exception as e:
        result={'strategy':strategy,'error':str(e)}
        (out/f'psi-{strategy}.json').write_text(json.dumps(result,indent=2))
        return result
    with r:
        data=json.loads(r.read())
        (out/f'psi-{strategy}.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
        return {'strategy':strategy,'status':r.status,'error':data.get('error'),'version':data.get('lighthouseResult',{}).get('lighthouseVersion'),'categories':data.get('lighthouseResult',{}).get('categories')}
with ThreadPoolExecutor(max_workers=2) as pool:
    for result in pool.map(run,['mobile','desktop']): print(json.dumps(result),flush=True)
