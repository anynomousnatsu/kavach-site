"""Check the blog text against the writing rules in tools/blog_posts.py.

Run from the repo root: python tools/check_blog_text.py
Reports, per post: words in paragraphs vs bullet points, reading grade, and any banned punctuation or phrase.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blog_posts import POSTS  # noqa: E402


def syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    count = len(re.findall(r"[aeiouy]+", word))
    if word.endswith("e") and not word.endswith(("le", "ee")) and count > 1:
        count -= 1
    return max(count, 1)


def fk_grade(text):
    """Flesch-Kincaid grade level, with a simple syllable count."""
    sentences = max(len(re.findall(r"[.?]+(?:\s|$)", text)), 1)
    ws = re.findall(r"[A-Za-z']+", text)
    syl = sum(syllables(w) for w in ws)
    return 0.39 * len(ws) / sentences + 11.8 * syl / len(ws) - 15.59

# Punctuation and phrases that make text read as machine-written.
BANNED_CHARS = {"—": "em dash", "–": "en dash", ";": "semicolon", "…": "ellipsis",
                "“": "curly quote", "”": "curly quote", "’": "curly apostrophe", "!": "exclamation mark"}
BANNED_ENTITIES = ["&mdash;", "&ndash;", "&hellip;", " - ", " -- "]
BANNED_WORDS = [
    "delve", "tapestry", "landscape", "realm", "navigate", "navigating", "crucial", "vital", "essential",
    "seamless", "seamlessly", "robust", "leverage", "elevate", "unlock", "comprehensive", "furthermore",
    "moreover", "additionally", "in conclusion", "in summary", "it's important to note", "it is important to note",
    "it's worth noting", "whether you're", "in today's", "game-changer", "game changer", "dive into", "deep dive",
    "embark", "journey", "foster", "utilize", "utilise", "pivotal", "paramount", "meticulous", "bustling",
    "vibrant", "nestled", "testament", "ever-evolving", "plethora", "myriad", "harness", "empower", "holistic",
    "streamline", "cutting-edge", "unparalleled", "peace of mind", "say goodbye", "look no further",
    "rest assured", "let's", "here's the thing", "the truth is", "picture this", "imagine a", "not only",
    "but also", "boasts", "showcase", "intricate", "underscore", "commendable", "resonate", "ensure",
    "optimal", "optimize", "enhance", "hassle-free", "top-notch", "state-of-the-art", "a must", "unwanted guests",
    "pesky", "uninvited", "nightmare", "battle", "arsenal", "ultimate", "secret weapon", "key takeaway",
    "at the end of the day", "when it comes to", "in the world of", "stands out", "revolutionize",
]


def text_of(post):
    paras, points = [post["lead"]], []
    for h2, blocks in post["sections"]:
        for kind, value in blocks:
            (paras if kind == "p" else points).extend([value] if kind == "p" else value)
    faq = [q + " " + a for q, a in post["faq"]]
    headings = [post["h1"], post["title"], post["description"]] + [h for h, _ in post["sections"]]
    return paras, points, faq, headings


def strip(html):
    return re.sub(r"<[^>]+>", "", html)


def words(chunks):
    return sum(len(strip(c).split()) for c in chunks)


problems = 0
print(f"{'post':45} {'para':>5} {'point':>5} {'para%':>6} {'grade':>6}")
for post in POSTS:
    paras, points, faq, headings = text_of(post)
    pw, lw = words(paras) + words([a for _, a in post["faq"]]), words(points)
    share = 100 * pw / (pw + lw)
    everything = paras + points + faq + headings
    body = " ".join(strip(c) for c in everything)
    # Bullet items have no full stop, so count each one as a sentence.
    grade = fk_grade(" ".join(strip(c).rstrip(".?") + "." for c in paras + points + faq))
    print(f"{post['slug']:45} {pw:5} {lw:5} {share:5.0f}% {grade:6.1f}")
    found = []
    raw = " ".join(everything)
    for ch, name in BANNED_CHARS.items():
        if ch in body:
            found.append(name)
    for ent in BANNED_ENTITIES:
        if ent in raw:
            found.append(repr(ent))
    low = body.lower()
    for w in BANNED_WORDS:
        if re.search(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low):
            found.append(w)
    # Headings stay in sentence case: no capital letter after the first word,
    # except names and the start of the brand title.
    for h, _ in post["sections"]:
        caps = [w for w in h.split()[1:] if w[:1].isupper() and w not in {"Kavach", "Kathmandu", "Nepal", "I"}]
        if caps:
            found.append(f"heading case: {h}")
    if not 44 <= share <= 56:
        found.append(f"paragraph share {share:.0f}% is outside 44 to 56")
    if grade > 6.5:
        found.append(f"reading grade {grade:.1f} is above 6.5")
    if found:
        problems += 1
        print("   PROBLEMS:", ", ".join(sorted(set(found))))
print("OK" if not problems else f"{problems} post(s) need work")
sys.exit(bool(problems))
