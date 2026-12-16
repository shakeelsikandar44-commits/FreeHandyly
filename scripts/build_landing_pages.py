"""Builds the dedicated landing pages from their parent tool pages.

Run from the project root:   python scripts/build_landing_pages.py

For every page in landing_content.PAGES it copies the parent tool page, swaps the SEO layer (title, description,
canonical, Open Graph, schema, H1, intro, guide, FAQ, related links) and adds a small preset so the right coin, size or
tab opens first. It also writes data/landing_pages.json (read by app.py and seo_routes.py) and adds internal links from the
parent pages, the home page and the site map. Safe to run again: every patch is idempotent."""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from landing_content import PAGES  # noqa: E402

OUT = ROOT / "pages" / "landing"
OUT.mkdir(exist_ok=True)
Q = lambda s: html.escape(s, quote=True)  # noqa: E731


def sub1(pattern, repl, text, flags=re.S):
    new, n = re.subn(pattern, lambda m: repl, text, count=1, flags=flags)
    if n != 1:
        raise SystemExit("pattern not found: " + pattern)
    return new


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def article(p):
    out = ['<article class="seo-content" id="guide">']
    for h, paras in p["sections"]:
        out.append("  <h2>%s</h2>" % h)
        for para in paras:
            out.append(para if para.lstrip().startswith("<p") else "  <p>%s</p>" % para)
    out.append("  <h2>Questions people ask</h2>")
    for q, a in p["faqs"]:
        out.append("  <h3>%s</h3>\n  <p>%s</p>" % (Q(q).replace("&#x27;", "&#39;"), a))
    links = ['<a href="%s">%s</a>' % (href, Q(name)) for href, name, _ in p["related"]]
    out.append("  <h2>More tools you might need</h2>\n  <p>Other helpful pages: %s.</p>" % ", ".join(links))
    out.append('  <p class="content-meta">Last reviewed December 2026. Found a mistake or have an idea to make this better? <a href="/contact">Tell us</a>.</p>')
    out.append("</article>")
    return "\n".join(out)


def related(p):
    cards = "".join('<a class="related-card" href="%s"><strong>%s</strong><span>%s</span></a>' % (h, Q(n), Q(b)) for h, n, b in p["related"])
    return ('<section class="related-tools" aria-labelledby="related-h"><h2 id="related-h" class="related-title">Related free tools</h2>'
            '<div class="related-grid">%s</div></section>' % cards)


def jsonld(h, p, tool_name):
    def fix(m):
        data = json.loads(m.group(1))
        for node in data.get("@graph", []):
            t = node.get("@type")
            if t == "WebApplication":
                node["name"] = p["h1"] if len(p["h1"]) < 70 else p["crumb"]
                node["description"] = p["desc"]
                node["url"] = "__SITE_URL__" + p["path"]
            elif t == "FAQPage":
                node["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p["faqs"]]
            elif t == "BreadcrumbList":
                items = [("Home", "/")] + ([(p["parent"][1], p["parent"][0])] if p["parent"] else []) + [(p["crumb"], p["path"])]
                node["itemListElement"] = [{"@type": "ListItem", "position": i + 1, "name": n, "item": "__SITE_URL__" + u} for i, (n, u) in enumerate(items)]
        return '<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False)
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, h, flags=re.S)


def build(p, tools):
    base = (ROOT / "pages" / "tools" / (p["base"] + ".html")).read_text(encoding="utf-8")
    h = base
    url = "__SITE_URL__" + p["path"]
    h = sub1(r"<title>.*?</title>", "<title>%s</title>" % Q(p["title"]), h)
    h = sub1(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % Q(p["desc"]), h)
    h = sub1(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, h)
    h = sub1(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % Q(p["title"]), h)
    h = sub1(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % Q(p["desc"]), h)
    h = sub1(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, h)
    h = sub1(r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % Q(p["title"]), h)
    h = sub1(r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % Q(p["desc"]), h)
    h = sub1(r"<h1>.*?</h1>", "<h1>%s</h1>" % Q(p["h1"]), h)
    h = sub1(r'<p class="lead">.*?</p>', '<p class="lead">%s</p>' % Q(p["lead"]), h)
    crumb = ""
    if p["parent"]:
        crumb = '<li class="breadcrumb-item"><a href="%s">%s</a></li>\n      ' % (p["parent"][0], Q(p["parent"][1]))
    h = sub1(r'<li class="breadcrumb-item active" aria-current="page">.*?</li>',
             crumb + '<li class="breadcrumb-item active" aria-current="page">%s</li>' % Q(p["crumb"]), h)
    h = sub1(r'<section class="related-tools".*?</section>', related(p), h)
    h = sub1(r'<article class="seo-content" id="guide">.*?</article>', article(p), h)
    h = sub1(r'<main id="main">', '<main id="main" data-landing="%s">' % Q(json.dumps(p["preset"], separators=(",", ":"))), h)
    h = jsonld(h, p, p["h1"])
    if p["kind"] != "none" or p["base"] == "engagement-rate-calculator":
        pass
    h = sub1(r"</body>", '<script src="/static/js/landing-presets.js"></script>\n</body>', h)
    # JSON-LD must not mention the parent page's own name any more
    return h


def check(p):
    t, d = p["title"], p["desc"]
    assert 15 <= len(t) <= 70, (p["slug"], len(t), t)
    assert 70 <= len(d) <= 160, (p["slug"], len(d), d)
    assert len(p["faqs"]) >= 3, p["slug"]


def patch_parent_links(pages):
    """Add a 'Specialised pages' paragraph to each parent tool page, before its 'More tools' heading."""
    by_base = {}
    for p in pages:
        by_base.setdefault(p["base"], []).append(p)
    labels = {p["path"]: p["crumb"][0].upper() + p["crumb"][1:] for p in pages}
    for base, group in by_base.items():
        f = ROOT / "pages" / "tools" / (base + ".html")
        h = f.read_text(encoding="utf-8")
        h = re.sub(r"\s*<!-- landing-links -->.*?<!-- /landing-links -->", "", h, flags=re.S)
        links = ", ".join('<a href="%s">%s</a>' % (g["path"], Q(labels[g["path"]])) for g in group)
        block = ('\n  <!-- landing-links -->\n  <h2>Specialised pages</h2>\n  <p>Looking for something more specific? Try: %s.</p>\n  <!-- /landing-links -->' % links)
        marker = "  <h2>More tools you might need</h2>"
        if marker not in h:
            marker = '  <p class="content-meta">'
        h = h.replace(marker, block.lstrip("\n") + "\n" + marker, 1)
        f.write_text(h, encoding="utf-8")


def patch_home_and_sitemap(pages):
    cards = "".join('<a class="related-card" href="%s"><strong>%s</strong><span>%s</span></a>' % (p["path"], Q(p["crumb"][0].upper() + p["crumb"][1:]), Q(p["desc"][:70].rsplit(" ", 1)[0] + "...")) for p in pages)
    home = ROOT / "pages" / "index.html"
    h = home.read_text(encoding="utf-8")
    h = re.sub(r"\s*<!-- popular-pages -->.*?<!-- /popular-pages -->", "", h, flags=re.S)
    block = ('\n<!-- popular-pages -->\n<section class="container popular-pages mb-5" aria-labelledby="popular-h">'
             '<h2 id="popular-h" class="related-title">Popular searches</h2><div class="popular-slider" id="popular-slider"><div class="popular-track">%s</div></div>'
             '<script>(function(){var b=document.getElementById("popular-slider");if(!b||window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches)return;var t=b.firstElementChild;[].slice.call(t.children).forEach(function(a){var c=a.cloneNode(true);c.setAttribute("aria-hidden","true");c.setAttribute("tabindex","-1");t.appendChild(c);});b.classList.add("is-moving");})();</script></section>\n<!-- /popular-pages -->\n' % cards)
    h = h.replace("</main>", block + "</main>", 1)
    home.write_text(h, encoding="utf-8")

    sm = ROOT / "pages" / "site-map.html"
    h = sm.read_text(encoding="utf-8")
    h = re.sub(r"\s*<!-- landing-pages -->.*?<!-- /landing-pages -->", "", h, flags=re.S)
    items = "".join('<li><a href="%s">%s</a><br><span class="text-muted small">%s</span></li>\n' % (p["path"], Q(p["h1"]), Q(p["lead"])) for p in pages)
    block = '\n  <!-- landing-pages -->\n  <h2>More tool pages</h2>\n  <ul class="site-map-list">\n%s  </ul>\n  <!-- /landing-pages -->\n' % items
    # insert after the tools list (before the legal section heading or the end of the container)
    m = re.search(r"(<h2>Free tools</h2>\s*<ul class=\"site-map-list\">.*?</ul>)", h, re.S)
    if not m:
        raise SystemExit("site-map structure changed")
    h = h[:m.end()] + block + h[m.end():]
    sm.write_text(h, encoding="utf-8")


def main():
    tools = json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8"))
    meta = []
    for p in PAGES:
        check(p)
        (OUT / (p["slug"] + ".html")).write_text(build(p, tools), encoding="utf-8")
        meta.append({"slug": p["slug"], "path": p["path"], "file": p["slug"] + ".html", "title": p["title"], "h1": p["h1"], "desc": p["desc"], "lead": p["lead"]})
    (ROOT / "data" / "landing_pages.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    patch_parent_links(PAGES)
    patch_home_and_sitemap(PAGES)
    print("built %d landing pages" % len(PAGES))


if __name__ == "__main__":
    main()
