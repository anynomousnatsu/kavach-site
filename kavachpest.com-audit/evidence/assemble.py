from pathlib import Path
import json, re, csv

ROOT=Path(__file__).resolve().parent.parent
def read(name): return json.loads((ROOT/name).read_text(encoding='utf-8'))
technical=read('findings/technical.json')
content=read('findings/content-local.json')
schema=read('findings/schema-agentic.json')
crawl=read('evidence/crawl.json')
browser=read('evidence/browser.json')
assets=read('evidence/assets.json')

def finding(title,severity,description,recommendation,**kw):
 return dict(title=title,severity=severity,description=description,recommendation=recommendation,**kw)

tech_findings=[]
for f in technical['findings']:
 tech_findings.append(finding(f['title'],f['severity'].capitalize(),f['impact'],f['recommendation'],id=f['id'],evidence=f.get('evidence_file'),sources=f.get('sources',[f.get('source')]) ))

categories=[
 {'name':'Technical SEO','score':96,'weight':22,'score_type':'measured-check heuristic','what_works':['17/17 canonical pages HTTP200 with matching canonicals and crawlable raw HTML','Valid matching 17-URL sitemap; true missing-path404; utility noindex','English/Nepali home and contact reciprocal hreflang'],'findings':tech_findings,'detail_file':'findings/technical.md'},
 {'name':'Content Quality','score':78,'weight':23,'score_type':'editorial heuristic','what_works':['Useful sector/treatment/buyer-guide content','Consistent price, term, hours and scope; illustrative assets disclosed'],'findings':[
  finding('Publish verifiable technical responsibility','High','About explains process but no named responsible technical person/profile was identified. This does not establish that qualifications do not exist.','Add factual responsible-person role/experience and verified appropriate credentials; identify actual guide reviewers.',id='A1',evidence=['evidence/pages/about.html']),
  finding('Add a genuine dated service example','High','Published pictures and blank specimen are labelled illustrative; a completed-service case was not identified.','Publish one permissioned real record/photo example with redactions, dates, scope and bounded observations.',id='A2'),
  finding('Clarify buying terms','Medium','Tax inclusion/exclusion, billing and cancellation/rescheduling detail was not identified in reviewed pricing copy.','Publish actual policy consistent with written contracts.',id='A5'),
  finding('Check stale search previews','Medium','Search sample returned older rates/hours while live pages are consistent; this is not proof of a Google indexation fault.','Use owner GSC crawl/canonical information to investigate and close this verification task.',id='A4')], 'detail_file':'findings/content.md'},
 {'name':'On-Page SEO','score':96,'weight':20,'score_type':'editorial/measured-presence heuristic','what_works':['17 unique titles and descriptions; one H1 and language attribute per page','Distinct relevant service destinations and linked guides'],'findings':[],'detail_file':'findings/on-page.md'},
 {**schema['categories'][0],'weight':10,'detail_file':'findings/schema.md'},
 {'name':'Performance (CWV)','score':None,'weight':10,'status':'unscored','score_type':'no field/Lighthouse score','what_works':['Local browser LCP/CLS observations encouraging','No normal-CPU long tasks or page exceptions observed'],'findings':[finding('Establish field performance baseline','Medium','PSI mobile and desktop returned429; no CrUX or field INP obtained.','Collect supported GSC/CrUX or suitable real-user data; keep lab runs clearly labelled.',id='A7')],'detail_file':'findings/performance.md'},
 {'name':'AI Search Readiness','score':76,'weight':10,'score_type':'editorial readiness heuristic; visibility unmeasured','what_works':['Raw answer-bearing HTML and open robots policy','Useful descriptive sections; sampled controls have accessible names'],'findings':[finding('Strengthen verifiable evidence and identity','High','Independent identity/case evidence is limited in the public sample; actual AI citations unmeasured.','Prioritize A1/A2 and verify only genuine profile links.')]+schema['categories'][1]['findings'],'detail_file':'findings/geo.md','agentic_detail_file':'findings/agentic.md','agentic_score':None},
 {'name':'Images','score':96,'weight':5,'score_type':'measured-presence/editorial heuristic','what_works':['All image occurrences have alt and dimensions','Responsive WebP/lazy delivery; all40 checked assets200'],'findings':[],'detail_file':'findings/images.md'}
]

assessed=sum(c['weight'] for c in categories if c['score'] is not None)
raw=sum(c['weight']*c['score'] for c in categories if c['score'] is not None)/assessed
slow=[b for b in browser if b['name'].startswith('mobile-slow')]
envelope={
 'target':'https://kavachpest.com/','audit_date':'2026-10-21','timezone':'Asia/Katmandu','status':'complete_with_measurement_limits',
 'summary':{'health_score':round(raw),'health_score_unrounded':raw,'score_status':'provisional; assessed categories only','assessed_weight_percent':assessed,'unscored_categories':['Performance (CWV)'],'score_method':'Weighted original skill rubric; missing10% performance weight excluded and remaining90% normalized. Editorial assessment, not a Google score or rank forecast.','business_type':'Local service-area pest management business; Kathmandu Valley','critical_findings_verified':0,'pages_crawled':17,'top_findings':['Publish verified technical responsibility and real service evidence','Verify actual GBP/profile and owner search data','Clarify buying terms','LocalBusiness address absent: conditional Google feature-eligibility gap'],'quick_wins':['Publish confirmed billing/tax/change terms','Link the correct public GBP if owner verified','Review representative URL Inspection/last-crawl data','Use permanent path redirects if normalization is permanently intended']},
 'categories':categories,
 'supplementary':{'sitemap':technical['sitemap'],'local':content['scores']['local'],'sxo':content['scores']['sxo'],'eeat':content['scores']['content']['eeat'],'agentic':schema['categories'][1]},
 'action_plan':{'detail_file':'ACTION-PLAN.md','phases':[
  {'name':'Phase1: Identity, proof and baseline','timeframe':'Week1','items':['A1 factual operator/technical responsibility','A2 genuine permissioned service evidence','A3 owner GBP verification','A4 owner GSC/index/query baseline']},
  {'name':'Phase2: Clarity and technical improvements','timeframe':'Weeks2–3','items':['A5 verified tax/billing/change terms','A6 conditional truthful schema eligibility','A7 field performance baseline','A8 permanent redirects where appropriate']},
  {'name':'Phase3: Evidence-led expansion','timeframe':'Month2','items':['Verify/link real profiles and reviews','Consider demand-supported pest/Nepali pages','Optional mobile quote-link experiment and measured font work']},
  {'name':'Phase4: Monitoring','timeframe':'Ongoing; review4–6weeks after changes','items':['Track relevant query impressions, index coverage and qualified enquiries','Track verified GBP interactions','Track supported fieldCWV; repeat crawl after deployments']}
 ]},
 'metrics':{'crawl_pages':len(crawl['pages']),'http200_pages':sum(p['status']==200 for p in crawl['pages']),'assets_checked':len(assets),'assets_http200':sum(a.get('status')==200 for a in assets),'mobile_throttled_lcp_ms':[b['lab']['lcpMs'] for b in slow],'mobile_throttled_cls':[b['lab']['cls'] for b in slow],'field_cwv_status':'unverified','field_inp_ms':None,'lighthouse_score':None,'lighthouse_agentic_fraction':None},
 'limitations':['No authenticated Search Console/GA4/GBP data; actual Google indexation, selected canonicals, traffic, local pack and conversions unverified.','No CrUX/fieldINP; PSI API quota429 for both strategies; no Lighthouse score.','Limited cached public search sample; no full backlink/citation database or geo-grid.','JSON-LD checked offline; no official Rich Results Test/Schema.org validator execution.','Managed skill runtime unconfigured; existing local tools used with no dependency installation.','No business credentials/customer count/operating quality verified; public absence is not proof of nonexistence.','DFTQC linked source content could not be independently verified.'],
 'artifacts':{'report':'FULL-AUDIT-REPORT.md','action_plan':'ACTION-PLAN.md','findings_dir':'findings/','evidence_dir':'evidence/','screenshots_dir':'screenshots/','page_inventory':'evidence/page-inventory.csv'},
 'website_source_changed':False,'forms_submitted':False,
}
(ROOT/'audit-data.json').write_text(json.dumps(envelope,ensure_ascii=False,indent=2),encoding='utf-8')

# Meaningful artifact validation: JSON parseability, score arithmetic, all local report links, complete specialist outputs.
for file in ROOT.rglob('*.json'): json.loads(file.read_text(encoding='utf-8-sig'))
assert round(raw)==88 and assessed==90
assert len(crawl['pages'])==17 and all(p['status']==200 for p in crawl['pages'])
assert len(assets)==40 and all(a.get('status')==200 for a in assets)
required=['technical','sitemap','content','local','sxo','schema','agentic','geo','on-page','performance','visual','images']
for name in required:
 file=ROOT/'findings'/f'{name}.md'
 assert file.exists() and file.stat().st_size>1000,file
for name in ['FULL-AUDIT-REPORT.md','ACTION-PLAN.md']:
 file=ROOT/name
 for target in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf-8')):
  if target.startswith(('http:','https:','#')):continue
  assert (file.parent/target.split('#',1)[0]).exists(),(name,target)
print(json.dumps({'validated':True,'health_score':round(raw),'unrounded':raw,'assessed_weight_percent':assessed,'canonical_pages':len(crawl['pages']),'assets':len(assets),'specialist_reports':len(required)},indent=2))
