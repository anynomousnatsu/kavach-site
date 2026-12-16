"""Assemble audit envelope and validate the completed evidence/report package."""
from pathlib import Path
import json,re,csv

ROOT=Path(__file__).resolve().parent.parent
def read(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
tech=read('findings/technical.json')
cl=read('findings/content-local.json')
sc=read('findings/schema-agentic.json')
crawl=read('evidence/crawl.json')
assets=read('evidence/assets.json')
browser=read('evidence/browser.json')
menu=read('evidence/menu-check.json')
rows=list(csv.DictReader((ROOT/'evidence/page-inventory.csv').open(encoding='utf-8-sig')))

def f(title,severity,description,recommendation,**other):
 return dict(title=title,severity=severity,description=description,recommendation=recommendation,**other)

technical_findings=[f(x['title'],x['severity'].capitalize(),x['impact'],x['recommendation'],id=x['id'],evidence=x.get('evidence_files',[])) for x in tech['findings']]
content_findings=[f(x['title'],x.get('priority','Medium'),x.get('evidence',x.get('description','')),x['recommendation'],id=x['id'],validation=x.get('validation')) for x in cl['findings']]
categories=[
 {'name':'Technical SEO','score':95,'weight':22,'score_type':'measured-check heuristic','what_works':['25 pages HTTP200, self-canonical and index/follow','Valid sitemap index/child and true404','Sampled host/path redirects use one-hop301'],'findings':technical_findings,'detail_file':'findings/technical.md'},
 {'name':'Content Quality','score':50,'weight':23,'score_type':'editorial heuristic; actual operating quality unverified','what_works':['Pest catalogue, documents/certificates, testimonials and social/Maps references present','Matching founder recognition credited'],'findings':content_findings,'detail_file':'findings/content.md'},
 {'name':'On-Page SEO','score':72,'weight':20,'score_type':'editorial/measured-presence heuristic','what_works':['25 unique titles and matching canonicals','24/25 oneH1'],'findings':[
  f('21 pages lack meta descriptions','Medium','All19 service-detail pages and two policy pages have no description.','Write accurate distinct descriptions after correcting service facts; no indexing block inferred.'),
  f('Residential page is internally orphaned','Medium','No inbound anchor from the25-page raw inventory; page is in sitemap.','Add contextual links from Services and homepage residential section.'),
  f('Gallery anchors have no distinct destination','Medium','Observed Gallery links use href=#.','Implement the intended gallery action/destination or remove the placeholder.'),
  f('Privacy page has twoH1s','Low','Main and body title both useH1.','Clean heading hierarchy without claiming a ranking penalty.')], 'detail_file':'findings/on-page.md'},
 {**sc['categories'][0],'weight':10,'detail_file':'findings/schema.md'},
 {'name':'Performance (CWV)','score':None,'weight':10,'status':'unscored','what_works':['Low observed load CLS','Responsive hero background'],'findings':[
  f('Field performance unavailable','Medium','PSI429 in both modes; noCrUX/fieldINP or Lighthouse score.','Collect supported field data or labelled repeatable lab evidence.'),
  f('Profile first interaction with delayedJavaScript','Medium','Real input initializes LiteSpeed widgets; initial loads exclude full widget activation cost.','Trace first menu/form/scroll interaction on lower-end devices before changing optimizer settings.')],'detail_file':'findings/performance.md'},
 {'name':'AI Search Readiness','score':58,'weight':10,'score_type':'editorial readiness, actual citations unmeasured','what_works':['Core content in rawHTML','Public crawling allowed; optional discovery absences not penalized'],'findings':sc['categories'][1]['findings'],'detail_file':'findings/geo.md','agentic_detail_file':'findings/agentic.md','agentic_score':None},
 {'name':'Images','score':86,'weight':5,'score_type':'measured-presence/editorial heuristic','what_works':['129image occurrences have nonempty alt','Responsive WebP; all157checked assets200'],'findings':[f('34 logo occurrences omit dimensions','Medium','Homepage carousel logos lack width/height attributes; observedCLS low.','Reserve dimensions/aspect ratio or testedCSS slots without distorting marks.')],'detail_file':'findings/images.md'}
]
weight=sum(c['weight'] for c in categories if c['score'] is not None)
score=sum(c['score']*c['weight'] for c in categories if c['score'] is not None)/weight
slow=[b for b in browser if b['name'].startswith('mobile-slow')]
envelope={
 'target':'https://sayonarapestmanagement.com.np/','audit_date':'2026-10-21','timezone':'Asia/Katmandu','status':'complete_with_measurement_limits',
 'summary':{'health_score':round(score),'health_score_unrounded':score,'score_status':'provisional: assessed categories only','assessed_weight_percent':weight,'unscored_categories':['Performance (CWV)'],'score_method':'Original skill weights; unmeasured10% performance excluded, other90% normalized. Editorial assessment, not Google score/rank forecast.','business_type':'Local residential/commercial pest-management service; actual storefront/service-area configuration to verify','pages_crawled':25,'critical_findings_verified':0,'top_findings':['Conflicting location and email domains','Pest taxonomy/headings require qualified correction','Actual service scope and safety wording need accurate detail','Schema identity reference relationship unverified','21 missing descriptions and residential internal-link gap'],'quick_wins':['Confirm/correct authoritative shared contact record','Correct cricket/flea heading mismatches after review','Correct WebSite name and verify social identity settings','Link residential page contextually','Label location selectors and use semantic menu button']},
 'categories':categories,
 'supplementary':{'sitemap':tech['sitemap'],'scores':cl['scores'],'agentic':sc['categories'][1]},
 'action_plan':{'detail_file':'ACTION-PLAN.md','phases':[
  {'name':'Phase1: Correct facts and identity','timeframe':'Week1','items':['A1 current contact/location/mailbox','A2 pest taxonomy/headings','A3 accurate product/method precautions','A4 verified schema identity']},
  {'name':'Phase2: Improve service usefulness and paths','timeframe':'Weeks2–3','items':['A5 actual service scope','A6 accurate service descriptions','A7 residential/Gallery navigation','A8 accessible menu/select/landmark','A9 owner-approved terms']},
  {'name':'Phase3: Local identity, proof and measurement','timeframe':'Month2','items':['Reconcile actual owned profiles and possible domain history','Enrich truthful local/service schema and document provenance','Establish GSC/enquiries/field metrics and first-interaction trace']},
  {'name':'Phase4: Monitor','timeframe':'Ongoing; review4–6weeks after changes','items':['Recheck all25pages and corrected facts','Track service-query impressions/CTR and qualified enquiries','Review verified GBP and supported fieldCWV']}
 ]},
 'metrics':{'pages':len(crawl['pages']),'http200_pages':sum(p.get('status')==200 for p in crawl['pages']),'unique_titles':len({r['title'] for r in rows}),'missing_descriptions':sum(not r['description'] for r in rows),'one_h1_pages':sum(r['h1_count']=='1' for r in rows),'image_occurrences':sum(int(r['images']) for r in rows),'missing_alt':sum(int(r['missing_alt']) for r in rows),'empty_alt':sum(int(r['empty_alt']) for r in rows),'missing_image_dimensions':sum(int(r['missing_dimensions']) for r in rows),'assets_checked':len(assets),'asset200':sum(a.get('status')==200 for a in assets),'mobile_throttled_lcp_ms':[b['lab']['lcpMs'] for b in slow],'mobile_throttled_cls':[b['lab']['cls'] for b in slow],'field_cwv_status':'unverified','field_inp_ms':None,'lighthouse_score':None,'lighthouse_agentic_fraction':None,'location_select_accessible_name_after_interaction':menu['comboboxes'][0]['name']},
 'limitations':['No authenticated GSC/GA4/GBP: actual indexation/selectedcanonicals/traffic/localrank/conversions unknown.','No CrUX/fieldINP; PSI429; no Lighthouse score or agenticfraction.','Limited cached publicsearch; no comprehensive backlink/reviewdatabase or geo-grid.','Offline schema checks only; no officialRichResultsTest or onlineSchema.org validation.','Certificates/clientlogos/testimonials detected, not authenticated; no claim of fabrication or actualbusinessperformance.','Mailboxdelivery not tested; currentlocation/ownedprofiles/possible spmss.com relationship require owner confirmation.','Forms/newsletter not submitted; full accessibility/keyboard/firstinteraction latency not exhaustively tested.'],
 'artifacts':{'report':'FULL-AUDIT-REPORT.md','action_plan':'ACTION-PLAN.md','findings_dir':'findings/','screenshots_dir':'screenshots/','evidence_dir':'evidence/','page_inventory':'evidence/page-inventory.csv'},
 'website_source_changed':False,'forms_submitted':False,
}
(ROOT/'audit-data.json').write_text(json.dumps(envelope,ensure_ascii=False,indent=2),encoding='utf-8')

for p in ROOT.rglob('*.json'):json.loads(p.read_text(encoding='utf-8-sig'))
assert round(score)==71 and weight==90
assert len(crawl['pages'])==25 and all(p['status']==200 for p in crawl['pages'])
assert len(assets)==157 and all(a.get('status')==200 for a in assets)
for name in ['technical','sitemap','content','local','sxo','schema','agentic','geo','on-page','performance','images','visual']:
 p=ROOT/'findings'/f'{name}.md';assert p.exists() and p.stat().st_size>1000,p
for name in ['FULL-AUDIT-REPORT.md','ACTION-PLAN.md']:
 p=ROOT/name
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
  if target.startswith(('https:','http:','#')):continue
  assert (p.parent/target.split('#',1)[0]).exists(),(name,target)
print(json.dumps({'validated':True,'score':round(score),'unrounded':score,'assessed_weight_percent':weight,'pages':25,'assets':157,'specialist_reports':12},indent=2))
