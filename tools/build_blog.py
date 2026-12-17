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

src = (ROOT / "resources.html").read_text(encoding="utf-8")
head_links = re.search(r'<link rel="preload"[\s\S]*?design\.min\.css">', src).group(0)
header = re.search(r'<body>[\s\S]*?</header>', src).group(0)
footer = re.search(r'</main>([\s\S]*)$', src).group(1)
site_graph = json.loads(re.search(r'<script type="application/ld\+json">([\s\S]*?)</script>', src).group(1))["@graph"]
business = site_graph[0]
website = next(n for n in site_graph if n.get("@type") == "WebSite")
# The blog is the current section on every blog page, not Guides.
header = header.replace(' aria-current="page"', "")
header = header.replace('<a href="/blog">Blog</a>', '<a href="/blog" aria-current="page">Blog</a>')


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
      <div class="prose">
        <h1>{post['h1']}</h1>
        <p class="lead">{post['lead']}</p>
        <p class="small byline">By Kavach Pest Management. Published <time datetime="{post_date(post)}">{nice_date(post_date(post))}</time>.</p>
      </div>
    </div>
  </section>
""")
    for i, (h2, blocks) in enumerate(post["sections"]):
        band = " surface" if i % 2 == 0 else ""
        body = "\n".join(block_html(b) for b in blocks)
        out.append(f"""
  <section class="section{band}">
    <div class="wrap">
      <div class="prose">
        <h2>{h2}</h2>
{body}
      </div>
    </div>
  </section>
""")
    band = " surface" if len(post["sections"]) % 2 == 0 else ""
    faqs = "\n".join(
        f"        <details{' open' if j == 0 else ''}>\n          <summary>{q}</summary>\n          <p>{a}</p>\n        </details>"
        for j, (q, a) in enumerate(post["faq"]))
    out.append(f"""
  <section class="section{band}">
    <div class="wrap split">
      <h2>Common questions</h2>
      <div class="faq">
{faqs}
      </div>
    </div>
  </section>
""")
    band2 = "" if band else " surface"
    more = "\n".join(f'        <li><a href="/{o["slug"]}">{o["h1"]}</a></li>' for o in others)
    out.append(f"""
  <section class="section{band2}">
    <div class="wrap split">
      <div class="prose">
        <h2>Need help with pests?</h2>
        <p>Send us the type of place, the area and what you have seen. We reply on WhatsApp within <span class="num">2 to 3 hours</span>, between 5&nbsp;AM and 9&nbsp;PM. The inspection is free, and every price is quoted in writing. You can also read about <a href="{post['pest_link'][0]}">{post['pest_link'][1]}</a>.</p>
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
        f'        <li><h3><a href="/{p["slug"]}">{p["h1"]}</a></h3><p>{plain(p["description"])}</p></li>' for p in POSTS)
    return (head(title, description, url, graph) + header + f"""

<main id="main">

  <section class="first">
    <div class="wrap">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span aria-hidden="true">/</span> <span aria-current="page">Blog</span></nav>
      <div class="prose">
        <h1>Pest control blog</h1>
        <p class="lead">Simple answers to the questions people ask us most. Each guide tells you what you can do yourself, and when it is time to call for help.</p>
      </div>
    </div>
  </section>

  <section class="section surface">
    <div class="wrap">
      <h2>All posts</h2>
      <ul class="sites">
{items}
      </ul>
      <p class="after">Looking for something for your business? Read our <a href="/resources">guides for restaurant, hotel and warehouse managers</a>.</p>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="prose">
      <h2>Have a pest problem now?</h2>
      <p>Send us the type of place, the area and what you have seen. We reply on WhatsApp within 2 to 3 hours.</p>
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
        (ROOT / f"{post['slug']}.html").write_text(post_page(post, others), encoding="utf-8")
    (ROOT / "blog.html").write_text(hub_page(), encoding="utf-8")
    print(f"Wrote blog.html and {len(POSTS)} posts")


if __name__ == "__main__":
    main()
