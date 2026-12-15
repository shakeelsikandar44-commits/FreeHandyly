"""robots.txt, sitemap.xml and ads.txt (Flask blueprint, registered in app.py)."""
import json
import os
import re
import datetime
from pathlib import Path

from flask import Blueprint, Response, request

BASE = Path(__file__).resolve().parent
seo = Blueprint("fh_seo", __name__)
TOOL_SLUGS = [t["slug"] for t in json.loads((BASE / "data" / "tools.json").read_text(encoding="utf-8"))]
LANDING = json.loads((BASE / "data" / "landing_pages.json").read_text(encoding="utf-8"))
PAGES = ["/", "/about", "/contact", "/privacy-policy", "/terms", "/disclaimer", "/cookie-policy", "/site-map"] + ["/tools/" + s for s in TOOL_SLUGS] + [l["path"] for l in LANDING]


def _site():
    return (os.environ.get("SITE_URL") or request.url_root).strip().rstrip("/")


def _lastmod():
    """SITEMAP_LASTMOD (YYYY-MM-DD) if set, otherwise None (no <lastmod> tag).

    File dates on a host like Render are the deploy time for every page, which makes <lastmod> identical and
    inaccurate; Google ignores lastmod from sites where it is not reliable, so we only emit it when set by hand."""
    return os.environ.get("SITEMAP_LASTMOD") or None


@seo.route("/robots.txt")
def robots():
    body = "User-agent: *\nAllow: /\nDisallow: /search\nDisallow: /api/\n\nSitemap: %s/sitemap.xml\n" % _site()
    return Response(body, mimetype="text/plain")


@seo.route("/sitemap.xml")
def sitemap():
    base, lm = _site(), _lastmod()
    tag = "<lastmod>%s</lastmod>" % lm if lm else ""
    rows = "".join("  <url><loc>%s%s</loc>%s</url>\n" % (base, p, tag) for p in PAGES)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % rows
    resp = Response(xml, mimetype="application/xml")
    resp.headers["X-Robots-Tag"] = "noindex"  # keep the sitemap file itself out of search results
    return resp


@seo.route("/ads.txt")
def ads_txt():
    """Serves ads.txt from the project root or static/ once you add it (see README, AdSense section)."""
    for p in (BASE / "ads.txt", BASE / "static" / "ads.txt"):
        if p.is_file():
            return Response(p.read_text(encoding="utf-8"), mimetype="text/plain")
    return Response("ads.txt is not set up yet", status=404, mimetype="text/plain")


@seo.route("/BingSiteAuth.xml")
def bing_site_auth():
    """Bing Webmaster Tools verification file (kept in the project root)."""
    p = BASE / "BingSiteAuth.xml"
    if p.is_file():
        return Response(p.read_text(encoding="utf-8"), mimetype="application/xml")
    return Response("Not found", status=404, mimetype="text/plain")


@seo.route("/<key>.txt")
def indexnow_key(key):
    """Serve a root-level IndexNow key file only when its name and contents match."""
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}", key):
        return Response("Not found", status=404, mimetype="text/plain")
    p = BASE / (key + ".txt")
    if not p.is_file():
        return Response("Not found", status=404, mimetype="text/plain")
    try:
        value = p.read_text(encoding="utf-8").strip()
    except (OSError, UnicodeError):
        return Response("Not found", status=404, mimetype="text/plain")
    if value != key:
        return Response("Not found", status=404, mimetype="text/plain")
    return Response(value, mimetype="text/plain")


@seo.route("/llms.txt")
def llms_txt():
    """Plain-text guide for AI assistants (llms.txt): what the site is and where each tool lives."""
    base = _site()
    tools = json.loads((BASE / "data" / "tools.json").read_text(encoding="utf-8"))
    lines = [
        "# FreeHandyly",
        "",
        "> FreeHandyly is a free collection of online tools for PDF, image, video, social media, money and health "
        "calculations. No signup is needed. Most tools run in your browser; Resume Maker AI uses an AI provider and "
        "currency rates come from external data services.",
        "",
        "## Tools",
        "",
    ]
    for t in tools:
        lines.append("- [%s](%s/tools/%s): %s" % (t["name"], base, t["slug"], t["description"]))
    lines += [
        "",
        "## More specific pages",
        "",
    ]
    for l in LANDING:
        lines.append("- [%s](%s%s): %s" % (l["h1"], base, l["path"], l["lead"]))
    lines += [
        "",
        "## Site",
        "",
        "- [Home](%s/): all tools by category" % base,
        "- [About](%s/about): who runs FreeHandyly" % base,
        "- [Contact](%s/contact): contact form" % base,
        "- [Privacy policy](%s/privacy-policy): how data is handled" % base,
        "- [Sitemap](%s/sitemap.xml): full URL list" % base,
        "",
    ]
    resp = Response("\n".join(lines), mimetype="text/plain")
    resp.headers["Cache-Control"] = "public, max-age=3600"
    return resp
