# Kavach Pest Management — Website

Static site with 31 intended indexable pages, plus two noindex legacy/error
templates. Plain HTML/CSS/JS — no framework, no build step, no form backend.

**Phone:** 981-8499308 (`+977 9818499308`) — WhatsApp and tap-to-call on every page. No Viber.

## Pages

| File | URL | Content |
|---|---|---|
| `index.html` | `/` | Hero, quote bar, work grid, how a visit works, programmes, visible FAQ, CTA |
| `services.html` | `/services` | Four Shield programmes · ten one-off treatments (all quoted) · `#pests` list of all pest pages |
| `restaurant-pest-control.html` | `/restaurant-pest-control` | Kitchen Shield sector page |
| `hotel-pest-control.html` | `/hotel-pest-control` | Room Shield sector page — quarterly room inspections, bed-bug treatment |
| `warehouse-pest-control.html` | `/warehouse-pest-control` | Store Shield sector page — dry warehouses and godowns only |
| `pricing.html` | `/pricing` | How quoting works: `#inspection` routes, programme terms, `#guarantee` callback clause |
| `about.html` | `/about` | Why records, four operating rules, what we don't do |
| `contact.html` | `/contact` | Quote form that opens WhatsApp + direct contact |
| `cockroach-control.html` | `/cockroach-control` | Full cockroach page; one-off treatment, distinct from the recurring kitchen programme |
| `bed-bug-treatment.html` | `/bed-bug-treatment` | Full bed-bug page; hotel/home treatment, separate from quarterly hotel inspections |
| `rodent-control.html`, `termite-control.html`, `mosquito-control.html`, `ant-control.html`, `fly-control.html`, `lizard-control.html`, `pigeon-control.html`, `spider-control.html`, `silverfish-control.html` | same names | One page per pest: signs, what to do first, what Kavach does, questions |
| `tick-and-flea-control.html`, `wasp-and-hornet-control.html`, `centipede-and-scorpion-control.html`, `grain-insect-control.html` | same names | As above, for paired pests |
| `snake-removal.html` | `/snake-removal` | What to do now, bite first aid from the national guidelines. Call is the main button here and on the wasp page |
| `resources.html` | `/resources` | Commercial buyer guide hub |
| `blog.html` | `/blog` | Blog hub listing the twenty posts |
| twenty post pages, e.g. `signs-of-bed-bugs.html` | `/signs-of-bed-bugs` etc. | Simple guides for home owners. Edit the text in `tools/blog_posts.py`, give a new post a picture in `ART` in `tools/build_blog.py`, run `python tools/check_blog_text.py`, then `python tools/build_blog.py`. Never edit the generated HTML by hand |
| `restaurant-pest-control-records.html` | `/restaurant-pest-control-records` | Record checklist; blank specimen distinguished from completed-client proof |
| `hotel-bed-bug-preparation.html` | `/hotel-bed-bug-preparation` | Hotel assessment information and access checklist |
| `warehouse-pest-monitoring.html` | `/warehouse-pest-monitoring` | Dry-storage station/visit-record guide |
| `nepali.html` | `/nepali` | Nepali commercial service overview; reciprocal homepage hreflang |
| `contact-nepali.html` | `/contact-nepali` | Nepali quote form with stable internal option values |
| `privacy.html` | `/privacy` | Quote handoff, session attribution and optional analytics information |
| `thank-you.html` | `/thank-you` | Kept for old links (noindex); the form no longer redirects here |
| `404.html` | — | Served with a 404 status for unknown paths (noindex) |

## Run locally

```bash
python tools/preview_server.py
```

Open <http://localhost:8737>. The preview behaves like the live Cloudflare deploy:
extensionless URLs, `.html` → 307 redirects, the designed 404 page, and every path in
`.assetsignore` returning 404. A plain `python -m http.server` will not serve `/pricing`.

## Design system

The layout uses the patterns common on large US pest-control sites: notice bar, dark header,
photo opening, pest list, numbered steps and a four-column footer. Sections are separated by space,
headings and thin rules, not by cards. The words,
colours, logo, icons and photos are Kavach's own. One stylesheet for all 55 pages:
edit `assets/css/design.css`, then run `python tools/build_css.py` to write the served
`design.min.css`. Commit both; there is no build step on the hosting platform.

| Token | Value | Use |
|---|---|---|
| `--ink` / `--ink-soft` | `#1C2420` / `#505C55` | text / captions and hints |
| `--page` / `--surface` | `#FFFFFF` / `#F3F5F0` | page / the closing request |
| `--sand` | `#E8ECE3` | picture placeholder, record headings, floor plans |
| `--line` / `--field` | `#D3D9D1` / `#74827A` | thin rules / input borders |
| `--brand` | `#173D2D` | headings, header, photo openings, footer |
| `--deep` | `#112E22` | notice bar |
| `--action` | `#C5F24C` | the main button and the logo, nothing else |
| `--green` | `#1F6B47` | menu-row button, ticks and step numbers |
| `--link` | `#1C5A3E` | links |

**Type.** Mukta (400, 600, 700) for Latin text. Nepali pages use Noto Sans Devanagari; English
pages load only a small subset of it for their fixed Nepali labels. After changing those
labels, run `python tools/subset_nepali_labels.py` (free Fonts API), then
`python tools/build_css.py`. Fonts are self-hosted with hashed filenames, and the SIL Open
Font Licence files are in `assets/fonts/`.

**House rules.** Sentence-case headings, left-aligned. Photos have square corners; only buttons and
fields are slightly rounded (4px). A box means a form, the service record or a danger warning. No icons
in circles. One filled button per section, always the same
action ("Request a quote"). Phone number visible in the header. On phones, a bar with Call
and Request a quote appears once the buttons at the top have scrolled away. Large
photos carry an "Illustrative image" label until they are replaced by real ones.

**Parts:** `.promo` (notice bar) · `.site-head` / `.nav-bar` · `.first` (opening section), with
`.bleed` (home, restaurant, hotel, warehouse: words on green, photo to the edge) or words beside a
picture · `.trust` and `.facts` (short facts) · `.sites` (photos with words under them) · `.posts`
(blog list) · `.pests` (pest list) · `.tiles` (words beside a photo) · `.panels` / `.panel` (two
columns) · `.points--do` / `.points--no` · `.keeps` · `.steps` (real sequences only) · `.checks` ·
`.plan` and `.record` (drawings) · `.faq` · `.table--stack` (rows become blocks on phones; needs
`data-label`) · `.form` · `.cta` (closing request) · `.call-bar`.

## Images

`photo-*.webp` files are smaller copies of the generated photos described in
[IMAGE-PROMPTS.md](IMAGE-PROMPTS.md). They do not show client jobs: large photos have a
visible "Illustrative image" label, and the footer line covers the small ones.
Replace them with real photos once a
client has agreed.

`icons-v1.svg` holds the pest drawings and the small icons. The blank service record, the two
simplified rooms and the example station map are drawn in HTML and SVG. The share images are
`assets/img/og-kavach-record.jpg` and `og-kavach-record-ne.jpg` (1200×630).

## SEO

**Live domain is `kavachpest.com`.** Everything — canonicals, `og:url`, the sitemap,
`robots.txt` and the enquiry attribution — points there. There is no configured
support mailbox. `kavach.com.np`
was never registered; if you do register it later, 301 it to `kavachpest.com` rather than
serving both, or you split your own ranking signal in half.

Cloudflare serves clean URLs and 307s `/x.html` to `/x`, so canonicals are extensionless.
Internal links point straight at the extensionless URLs — never link to `.html`.

**In place on every page:** individual `<title>`, concise `<meta description>`,
explicit `robots`, canonical, full Open Graph and
Twitter card pointing at the share image for its language (1200×630), and `lang="en-NP"`
or `lang="ne-NP"` for the two Nepali pages. No
`keywords` meta and no map coordinates — there is no office to pin.

**Structured data** (JSON-LD, one `@graph` per page):

| Type | Where | Notes |
|---|---|---|
| `LocalBusiness` (`/#business`) | every page | Service-area business: no address, no opening hours until days are confirmed |
| `Service` | services, each sector page and the 16 pest pages | `@id` = page URL + `#service`; no `Offer` or price markup |
| `WebPage` / `ContactPage` | existing public pages | Page entity separate from the business ID |
| `Blog` / `BlogPosting` | blog hub and twenty posts | Organization author, published date |
| `Article` | three buyer guides | Organization author, actual content date and relevant programme links |
| `CollectionPage` | resources | Guide hub |
| `BreadcrumbList` | inner pages | Sector pages: Home → Services → sector, matching the visible breadcrumb |
| `WebSite` | home | site name handling |

Never use `PestControlService` (not a schema.org type), and never add `Review` or
`AggregateRating` nodes without real, permitted reviews.

Visible FAQs remain useful, but FAQPage markup was removed: Google discontinued
FAQ rich results from 7 May 2026. No special AEO/GEO markup or llms.txt is required
for Google AI features. Content is available in raw HTML, with clear service
scope, quoting steps, exclusions and buyer answers. See Google's official
[AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
and [documentation updates](https://developers.google.com/search/updates).

Content follows the SEO Bullet format: descriptive headings, direct answers,
focused fact lists and labelled comparison tables. Keep contract
terms and exclusions beside the claims they qualify. Tables compare programme
schedules and how each is quoted; never publish a price. Existing
business/service entity IDs remain
the source of truth for JSON-LD. Revise a guide's visible update date and its
Article `dateModified` together when its content changes.

English homepage/contact and their Nepali equivalents are self-canonical, with
reciprocal `en-NP`, `ne-NP` and `x-default` alternates in HTML. Language links
are explicit; there is no automatic browser-language redirect. Sector/treatment
pages have no hreflang until genuine equivalent translations exist. `geo.*`
meta tags are legacy descriptive metadata, not a Google targeting mechanism.

**After deploying, do these three things** — the markup alone will not rank you:

1. **Google Search Console** — add `kavachpest.com`, verify, submit
   `https://kavachpest.com/sitemap.xml`, then *Request indexing* on the homepage.
2. **Google Business Profile** — the biggest lever for "pest control Kathmandu". There
   is no office, so set it up as a **service-area business** (hide the address, list
   Kathmandu, Lalitpur and Bhaktapur). Category: *Pest Control Service*. Name and phone
   must match the site exactly.
3. **Real reviews** on that profile. Request honest reviews consistently after
   completed service, without incentives or screening for positive feedback.

The owner confirmed on 12 October 2026 that no GA4 ID, verified profile link,
real client photos/records or technician credentials were available for this
implementation. Account setup, verification and genuine proof remain pending.

## Enquiry attribution and optional GA4

`assets/js/enquiries.js` keeps a sanitized entry-page path and broad source
category in session storage. The WhatsApp quote includes that source clue so
the owner can reconcile received enquiries manually. No private name/address/
notes or full referrer/query URLs are stored in the attribution record.
Source is a clue, not guaranteed campaign attribution; unknown stays unknown.

`assets/js/analytics-config.js` has an empty `measurementId`, so **GA4 is off**.
No ID was invented and no Google Analytics request is sent by this integration
in its default configuration. Once the owner has a real GA4 property:

1. Set its `G-...` ID in that file.
2. Disable GA4 Enhanced Measurement form interactions and outbound-link tracking
   to avoid collecting WhatsApp message URLs or private form values.
3. Verify consent and sanitized payloads in DebugView before relying on reports.

With a valid configured ID, optional analytics loads only after opt-in and
respects Do Not Track / Global Privacy Control. Events are `phone_click`,
`whatsapp_click`, `quote_handoff` plus an explicit sanitized page view. Their
dimensions use enumerated sector/city/request buckets. These events are contact
action proxies, not received enquiries, qualified leads or contracts.
Cloudflare's existing hosting analytics is separate from this GA4 integration.

Future GBP website link: `https://kavachpest.com/?utm_source=google&utm_medium=organic&utm_campaign=gbp`.
This exact tag is recognized as profile traffic. No profile link was changed.
Maintain a private lead log by sector, city, qualification, quote and contract
outcome; deduplicate repeat contact actions and record attribution uncertainty.

Both quote forms require only the place type and location (area and city in one field);
size, pest, request type, inspection method and notes are optional. Both support
facility, pest and request prefill and use the same internal values. No-JavaScript
visitors receive a direct WhatsApp path; no form field aggregation is claimed
without JS. Do not interpret `/thank-you` as a backend confirmation.

## Testimonials

The homepage has no testimonial section. It previously held clearly-badged placeholders;
those are gone, and an FAQ section answers practical programme and pricing
questions. It does not produce Google FAQ rich results.

`_snippets/testimonials.html` is the old carousel markup. Its CSS and JS went with the old
design, so restyle real quotes in the current design when you have them. Use only
with words a client actually said and agreed to publish. Never invent clients,
outcomes, credentials, ratings or permissioned photographs.

## Deploy (Cloudflare Workers static assets)

The live site is a Cloudflare **Worker with static assets**, connected to this repo. Every
push to `main` redeploys.

- `wrangler.jsonc` — Worker name `kavach-site`, assets served from the repo root,
  `not_found_handling: "404-page"` so unknown URLs get `404.html` with a 404 status.
- `.assetsignore` — keeps `.git`, `.claude`, `_snippets`, `tools`, `*.md` and `*.py` off the
  public site. Anything new that should stay private goes in here.
- `_headers` — 30-day cache on `/assets/img/*`. Replace an image under a **new filename**,
  or visitors keep the old one for up to a month.
  Hash-named WOFF2 font files have a one-year immutable cache.

Dashboard-only settings (not in the repo): **SSL/TLS → Edge Certificates → Always Use
HTTPS** on; a proxied `www` record with a redirect rule `www.kavachpest.com/*` →
`https://kavachpest.com/$1` (301). Inspect verified search-crawler access in
Cloudflare/GSC before changing bot rules. Search access and model-training
preferences are separate; do not broadly disable protection to chase AI citations.

**Rollback:** Cloudflare dashboard → Workers & Pages → `kavach-site` → Deployments →
pick the previous version → *Rollback*. In git, `git revert <merge commit>` and push.

## Business facts the copy depends on (confirmed 2026-10-06; quoting 2026-12-15)

Visits 5 AM – 9 PM by appointment · WhatsApp replies (quotes and complaints) within
2–3 hours · no published prices: every price is quoted after a site
inspection, which is a free visit in person or photos, videos or a guided video call,
depending on the site · restaurants: 12-month contract, 1–2 visits a month · records: logbook, WhatsApp photo report, certificate, per-room
card (no monthly trend report) · steam for bed bugs · dry warehouses only · no
fumigation · every pest with its own page is a job Kavach takes (confirmed 2026-12-16) · no office · no Viber · not yet a registered company (never write "Pvt.
Ltd.") · photos are illustrative and labelled so.

Change any of these and grep the whole site — they repeat across pages, and the
callback clause must read the same everywhere, including the sample PDF.

## Still open

1. **Email** — no mailbox yet, so no address is published. When one exists, add MX/SPF/
   DKIM in Cloudflare DNS, then add it to the footer, contact page and JSON-LD `email`.
2. **Company registration + PAN** — add both to the footer once they exist.
3. **Licence/credential evidence** — owner confirmation and actual documents are
   required before any credential or compliance claim is added.
4. **Days of operation** — add `openingHoursSpecification` once the days are confirmed.
5. **Real photos** with client permission, to replace the illustrative ones.
6. **Demand/performance evidence** — owner Search Console/lead data and live field
   CWV are still needed; local lab checks do not establish ranking or field results.

## Launch gate

- [x] No horizontal overflow at 320–1280px on any page
- [x] Photos and drawings have honest labels and text descriptions
- [x] No `.html` internal links; 0 internal 3xx in a local crawl
- [x] Structured data uses only schema.org types; no price markup, because no price is published
- [x] Quote form opens WhatsApp with the request pre-filled
- [ ] Google Search Console verified + sitemap submitted
- [ ] Google Business Profile (service-area) created and verified
- [ ] WhatsApp form and tap-to-call tested on a real Android phone
- [ ] Lighthouse / PageSpeed mobile run after deploy
