#!/usr/bin/env python3
"""Checks the generated site/ folder. Netlify runs this straight after the site
is generated; any error fails the deploy, so the previous version stays live.
"""
import json, os, re, sys
from html.parser import HTMLParser

SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
DOMAIN = "https://houseclear.uk"
errors, warnings = [], []


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.canonical, self.robots = "", None, None, ""
        self.h1, self.iframes, self.code = 0, 0, ""
        self.links, self.assets, self.ids, self.schemas, self.text = [], [], [], [], []
        self._in = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "iframe":
            self.iframes += 1
        if tag == "script":
            self.code += a.get("src") or ""
        if tag == "h1":
            self.h1 += 1
        elif tag == "title":
            self._in = "title"
        elif tag == "meta" and a.get("name") == "description":
            self.meta = a.get("content", "")
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in = "schema"
            self.schemas.append("")
        elif tag in ("script", "style"):
            self._in = "code"
        if tag in ("link", "script", "img"):
            src = a.get("href") or a.get("src") or ""
            if src.startswith("/assets/"):
                self.assets.append(src)

    def handle_endtag(self, tag):
        if tag in ("title", "script", "style"):
            self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "schema":
            self.schemas[-1] += data
        elif self._in == "code":
            self.code += data
        elif self._in is None:
            self.text.append(data)


def walk(node, defined, used):
    """Collect the @ids a page defines and the ones it only points to."""
    if isinstance(node, dict):
        if "@id" in node:
            (used if set(node) == {"@id"} else defined).add(node["@id"])
        for v in node.values():
            walk(v, defined, used)
    elif isinstance(node, list):
        for v in node:
            walk(v, defined, used)


pages = {}
for root, _, files in os.walk(SITE):
    for f in files:
        if f.endswith(".html"):
            full = os.path.join(root, f)
            rel = "/" + os.path.relpath(full, SITE).replace(os.sep, "/")
            url = rel[:-len("index.html")] if rel.endswith("/index.html") else rel
            p = Page()
            with open(full, encoding="utf-8") as fh:
                p.feed(fh.read())
            pages[url] = p

if not pages:
    sys.exit("check_site: no pages found in " + SITE)

seen = {"title": {}, "description": {}}
for url, p in sorted(pages.items()):
    def err(m): errors.append(f"{url}: {m}")
    def warn(m): warnings.append(f"{url}: {m}")
    indexable = "noindex" not in p.robots
    if p.h1 != 1:
        err(f"{p.h1} h1 headings, expected 1")
    if not p.title or not p.meta:
        err("missing title or description")
    if indexable:
        if p.canonical != DOMAIN + url:
            err(f"canonical is {p.canonical}")
        for kind, value in (("title", p.title), ("description", p.meta)):
            if value in seen[kind]:
                err(f"same {kind} as {seen[kind][value]}")
            seen[kind][value] = url
        if len(p.title) > 62:
            warn(f"title is {len(p.title)} characters")
        if p.meta and len(p.meta) > 160:
            warn(f"description is {len(p.meta)} characters")
        if not p.schemas:
            err("no structured data")
    elif p.canonical:
        err("noindex page has a canonical")
    for i in sorted({i for i in p.ids if p.ids.count(i) > 1}):
        err(f"id '{i}' used more than once")
    text = " ".join(p.text) + p.title + (p.meta or "") + "".join(p.schemas)
    if "[[" in text:
        err("unfilled [[token]] in the text")
    defined, used = set(), set()
    for s in p.schemas:
        try:
            walk(json.loads(s), defined, used)
        except ValueError as e:
            err(f"structured data is not valid JSON: {e}")
    for ref in sorted(used - defined):
        err(f"structured data points to {ref}, which is not on the page")
    for href in p.links:
        if href.startswith("#"):
            if href[1:] not in p.ids:
                err(f"link to missing section {href}")
            continue
        if not href.startswith("/"):
            continue
        path, _, frag = href.partition("#")
        path = path.split("?")[0]
        if path not in pages:
            err(f"broken link {href}")
        elif frag and frag not in pages[path].ids:
            err(f"link to missing section {href}")
    if p.iframes:
        err("an embed loads without the visitor asking (see consent.py)")
    if "googletagmanager" in p.code:
        err("analytics loads without consent (see consent.py)")
    for a in p.assets:
        if not os.path.exists(os.path.join(SITE, a.split("?")[0].lstrip("/"))):
            err(f"missing file {a}")

with open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8") as fh:
    sitemap = set(re.findall(r"<loc>(.*?)</loc>", fh.read()))
expected = {DOMAIN + u for u, p in pages.items() if "noindex" not in p.robots}
for u in sorted(sitemap ^ expected):
    errors.append(f"sitemap and pages disagree about {u}")

linked = {h.partition("#")[0] for p in pages.values() for h in p.links}
for u, p in sorted(pages.items()):
    if "noindex" not in p.robots and u not in linked:
        warnings.append(f"{u}: no page links here")

for w in warnings:
    print("warning:", w)
for e in errors:
    print("ERROR:", e)
print(f"check_site: {len(pages)} pages, {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
