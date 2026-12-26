"""Build the blog hub (blog.html) and one page per post from tools/blog_posts.py.

Run from the repo root: python tools/build_blog.py
The header and footer are copied from resources.html, so they stay in step
with the rest of the site.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from blog_posts import POSTS  # noqa: E402

DOMAIN = "https://kavachpest.com"
PUBLISHED = "2026-12-16"  # posts without their own "date"
MONTHS = "January February March April May June July August September October November December".split()


def nice_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def post_date(post):
    return post.get("date", PUBLISHED)


OG_IMAGE = DOMAIN + "/assets/img/og-kavach-record.jpg"

# Photo for each post: assets/img/pic-<name>-<width>.webp. Sources are in tools/PHOTO-CREDITS.md.
# A new post without a line here gets the technician photo.
ART = {
    "how-to-get-rid-of-cockroaches-in-kitchen": "cockroach",
    "signs-of-bed-bugs": "bed-bug",
    "termite-treatment-before-construction": "termite",
    "pest-control-cost-in-kathmandu": "valley",
    "is-pest-control-safe-for-kids-and-pets": "lounge",
    "how-often-should-you-do-pest-control": "bedroom",
    "stop-mosquitoes-and-dengue-at-home": "mosquito",
    "how-to-get-rid-of-rats-in-house": "rat",
    "before-and-after-pest-control": "home",
    "how-to-choose-a-pest-control-company": "work",
    "how-to-get-rid-of-ants-in-kitchen": "ant",
    "how-to-get-rid-of-house-lizards": "lizard",
    "how-to-get-rid-of-flies-at-home": "fly",
    "keep-rice-and-flour-free-of-insects": "grain",
    "home-remedies-for-pests": "roach-wall",
    "pest-control-before-moving-into-a-new-home": "home",
    "restaurant-kitchen-pest-checklist": "kitchen2",
    "hotel-guest-complains-of-bed-bugs": "hotel",
    "how-to-keep-snakes-away-from-home": "snake",
    "how-to-stop-pigeons-on-balcony": "pigeon",
}
PHOTOS = {  # name: (width, height, alt text)
    "cockroach": (1440, 960, "German cockroach standing on spilled sugar"),
    "bed-bug": (1200, 800, "Close view of a bed bug on skin"),
    "termite": (1440, 960, "Pale termite on damp soil"),
    "valley": (1440, 810, "Hill with houses in the Kathmandu Valley, with snow-covered mountains behind"),
    "lounge": (1440, 960, "Technician in protective clothing working in a living room"),
    "bedroom": (1440, 960, "Technician in protective clothing checking around a bed"),
    "mosquito": (1440, 960, "Striped mosquito on skin"),
    "rat": (1440, 960, "Rat inside a wire cage trap"),
    "work": (1440, 810, "Technician in protective clothing kneeling on a floor beside a hand sprayer"),
    "ant": (960, 640, "Black ants on dry soil"),
    "lizard": (1440, 960, "House lizard resting on a ledge"),
    "fly": (1440, 960, "House fly on a flat surface"),
    "grain": (1440, 960, "Sacks of grain stacked in a storage shed"),
    "roach-wall": (1440, 960, "Cockroach climbing a wall"),
    "home": (1440, 960, "Bright fitted kitchen in a home"),
    "kitchen2": (1440, 960, "Clean, empty restaurant kitchen with steel counters"),
    "hotel": (1440, 960, "Hotel room with a made bed and a bedside table"),
    "snake": (1440, 960, "Cobra on dry grass with its hood raised"),
    "pigeon": (1440, 960, "Three pigeons on a window ledge"),
}


def photo(name, sizes, first=False, alt=True):
    w, h, text = PHOTOS[name]
    widths = [x for x in (480, 960) if x < w] + [w]
    srcset = ", ".join(f"/assets/img/pic-{name}-{x}.webp {x}w" for x in widths)
    load = ' fetchpriority="high"' if first else ' loading="lazy" decoding="async"'
    return (f'<img src="/assets/img/pic-{name}-960.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{text if alt else ""}"{load}>')


def art(post):
    return ART.get(post["slug"], "work")


def anchor(heading):
    return re.sub(r"[^a-z0-9]+", "-", plain(heading).replace("&nbsp;", " ").lower()).strip("-")


src = (ROOT / "resources.html").read_text(encoding="utf-8")
head_links = re.search(r'<link rel="preload"[\s\S]*?design\.min\.css">', src).group(0)
header = re.search(r'<body>[\s\S]*?(?=\s*<main)', src).group(0)
footer = re.search(r'</main>([\s\S]*)$', src).group(1)
site_graph = json.loads(re.search(r'<script type="application/ld\+json">([\s\S]*?)</script>', src).group(1))["@graph"]
business = site_graph[0]
website = next(n for n in site_graph if n.get("@type") == "WebSite")
# The blog is the current section on every blog page, not Guides.
header = header.replace(' aria-current="page"', "")
header = header.replace('<a href="/blog">Blog</a>', '<a href="/blog" aria-current="page">Blog</a>')


BUGS = '<div class="bugs" aria-hidden="true">' + "".join(
    f'<svg class="bug" aria-hidden="true"><use href="/assets/img/icons-v1.svg#{n}"/></svg>'
    for n in ("ant", "cockroach", "spider", "fly", "bed-bug", "mosquito")) + "</div>"


def esc_attr(text):
    return text.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def plain(html):
    return re.sub(r"<[^>]+>", "", html)


def head(title, description, url, graph):
    t, d = esc_attr(title), esc_attr(description)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en-NP">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#173D2D">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="{'article' if url != DOMAIN + '/blog' else 'website'}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Kavach Pest Management">
<meta property="og:locale" content="en_NP">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kavach: pest control in Kathmandu, beside a blank service record">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{OG_IMAGE}">
<meta name="twitter:image:alt" content="Kavach: pest control in Kathmandu, beside a blank service record">
<script type="application/ld+json">
{ld}
</script>
{head_links}
</head>
"""


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "@id": items[-1][1] + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def block_html(block):
    kind, value = block
    if kind == "p":
        return f"        <p>{value}</p>"
    tag = "ul" if kind == "ul" else "ol"
    cls = "points"
    items = "\n".join(f"          <li>{v}</li>" for v in value)
    return f'        <{tag} class="{cls}">\n{items}\n        </{tag}>'


def post_page(post, others):
    url = f"{DOMAIN}/{post['slug']}"
    graph = [business, website, {
        "@type": "BlogPosting",
        "@id": url + "#page",
        "url": url,
        "name": post["title"],
        "headline": post["h1"],
        "description": post["description"],
        "inLanguage": "en-NP",
        "datePublished": post_date(post),
        "dateModified": post_date(post),
        "author": {"@id": DOMAIN + "/#business"},
        "publisher": {"@id": DOMAIN + "/#business"},
        "about": {"@id": DOMAIN + "/#business"},
        "image": OG_IMAGE,
        "isPartOf": {"@id": DOMAIN + "/blog#page"},
        "breadcrumb": {"@id": url + "#breadcrumb"},
        "mainEntityOfPage": {"@id": url},
    }, crumbs_ld([("Home", DOMAIN + "/"), ("Blog", DOMAIN + "/blog"), (post["short"], url)])]

    out = [head(post["title"], post["description"], url, graph), header, "\n\n<main id=\"main\">\n"]
    out.append(f"""
  <section class="first">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <a href="/blog">Blog</a> <span aria-hidden="true">/</span> <span aria-current="page">{post['short']}</span></nav>
      <div class="hero-text">
        <h1>{post['h1']}</h1>
        <p class="lead">{post['lead']}</p>
        <p class="small byline">By Kavach Pest Management. Published <time datetime="{post_date(post)}">{nice_date(post_date(post))}</time>.</p>
      </div>
    </div>
  </section>
""")
    toc = "\n".join(f'          <li><a href="#{anchor(h2)}">{h2}</a></li>' for h2, _ in post["sections"])
    parts = "\n\n".join(
        f'        <section id="{anchor(h2)}">\n          <h2>{h2}</h2>\n' + "\n".join("  " + line for b in blocks for line in block_html(b).split("\n")) + "\n        </section>"
        for h2, blocks in post["sections"])
    out.append(f"""
  <div class="wrap with-side">
    <div class="side-stack">
      <aside class="side" aria-label="Request a quote">
        <p class="side-h">Need help with pests?</p>
        <a class="btn" href="{post['quote']}">Request a quote</a>
        <a class="side-tel" href="tel:+9779818499308"><svg class="i" aria-hidden="true"><use href="/assets/img/icons-v1.svg#phone"/></svg><span>Call <span class="num">981-8499308</span></span></a>
      </aside>
      <nav class="toc" aria-label="On this page">
        <p class="foot-h">On this page</p>
        <ul>
{toc}
        </ul>
      </nav>
    </div>
    <div class="main-col post-body">
        <figure class="pic">{photo(art(post), "(min-width: 78rem) 50rem, (min-width: 62rem) 65vw, 100vw", first=True)}</figure>
{parts}
    </div>
  </div>
""")
    faqs = "\n".join(
        f"        <details{' open' if j == 0 else ''}>\n          <summary>{q}</summary>\n          <p>{a}</p>\n        </details>"
        for j, (q, a) in enumerate(post["faq"]))
    out.append(f"""
  <section class="section faqs">
    <div class="wrap split">
      <h2>Common questions</h2>
      <div class="faq">
{faqs}
      </div>
    </div>
  </section>
""")
    more = "\n".join(f'        <li><a href="/{o["slug"]}">{o["h1"]}</a></li>' for o in others)
    out.append(f"""
  <section class="section cta">
    {BUGS}
    <div class="wrap split">
      <div class="prose">
        <h2>Need help with pests?</h2>
        <p>Kavach does <a href="/">pest control in Kathmandu</a>, Lalitpur and Bhaktapur, for homes and businesses. Send us the type of place, the area and what you have seen. We reply on WhatsApp within <span class="num">2 to 3 hours</span>, between 5&nbsp;AM and 9&nbsp;PM. The inspection is free, and every price is quoted in writing. You can also read about <a href="{post['pest_link'][0]}">{post['pest_link'][1]}</a>.</p>
        <div class="actions">
          <a class="btn" href="{post['quote']}">Request a quote</a>
          <a class="btn btn--quiet" href="tel:+9779818499308">Call 981-8499308</a>
        </div>
      </div>
      <div>
        <h3>More from the blog</h3>
        <ul class="checks">
{more}
        </ul>
      </div>
    </div>
  </section>
""")
    out.append("\n</main>" + footer)
    return "".join(out)


def hub_page():
    url = DOMAIN + "/blog"
    title = "Pest Control Blog: Simple Tips for Homes in Kathmandu | Kavach"
    description = "Easy guides on cockroaches, bed bugs, termites, rats, mosquitoes and dengue, pest control cost and safety, for homes and businesses in Kathmandu."
    graph = [business, website, {
        "@type": "Blog",
        "@id": url + "#page",
        "url": url,
        "name": title,
        "description": description,
        "inLanguage": "en-NP",
        "isPartOf": {"@id": DOMAIN + "/#website"},
        "breadcrumb": {"@id": url + "#breadcrumb"},
        "publisher": {"@id": DOMAIN + "/#business"},
        "about": {"@id": DOMAIN + "/#business"},
        "dateModified": max(post_date(p) for p in POSTS),
        "blogPost": [{"@id": f"{DOMAIN}/{p['slug']}#page"} for p in POSTS],
    }, crumbs_ld([("Home", DOMAIN + "/"), ("Blog", url)])]
    items = "\n".join(
        f'        <li>{photo(art(p), "(min-width: 62rem) 24rem, (min-width: 40rem) 50vw, 100vw", alt=False)}<div><h3><a href="/{p["slug"]}">{p["h1"]}</a></h3><p>{plain(p["description"])}</p></div></li>' for p in POSTS)
    return (head(title, description, url, graph) + header + f"""

<main id="main">

  <section class="first">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">Blog</span></nav>
      <div class="hero-text">
        <h1>Pest control blog</h1>
        <p class="lead">Simple answers to the questions people ask us most. Each guide tells you what you can do yourself, and when it is time to call for help.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <h2>All posts</h2>
      <ul class="posts">
{items}
      </ul>
      <p class="after">Looking for something for your business? Read our <a href="/resources">guides for restaurant, hotel and warehouse managers</a>.</p>
    </div>
  </section>

  <section class="section cta">
    {BUGS}
    <div class="wrap">
      <div class="prose">
      <h2>Have a pest problem now?</h2>
      <p>Send us the type of place, the area and what you have seen. We reply on WhatsApp within 2 to 3 hours. Kavach does <a href="/">pest control in Kathmandu</a>, Lalitpur and Bhaktapur.</p>
      <div class="actions">
        <a class="btn" href="/contact">Request a quote</a>
        <a class="btn btn--quiet" href="tel:+9779818499308">Call 981-8499308</a>
      </div>
      </div>
    </div>
  </section>

</main>""" + footer)


def main():
    for i, post in enumerate(POSTS):
        others = [POSTS[(i + k) % len(POSTS)] for k in (1, 2, 3)]
        (ROOT / f"{post['slug']}.html").write_text(post_page(post, others), encoding="utf-8", newline="\n")
    (ROOT / "blog.html").write_text(hub_page(), encoding="utf-8", newline="\n")
    print(f"Wrote blog.html and {len(POSTS)} posts")


if __name__ == "__main__":
    main()
