#!/usr/bin/env python3
"""Builds public/sitemap.xml and public/robots.txt for https://one2onecaregiver.com.

Run after adding or removing pages:  python3 tools/build_sitemap.py
- URLs are written without .html (the form Cloudflare serves without a redirect).
- Pages that exist in Hebrew (root), en, ru and ar are linked to each other with hreflang.
- Left out: redirect pages (home.html), the "coming soon" page, and the management app.
"""
import os, subprocess, datetime
from xml.sax.saxutils import escape

SITE = "https://one2onecaregiver.com"
ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
SKIP = {"home.html", "soon.html", "match.html", "calculator.html"}  # calculator hidden until the owner approves (9.12.2026)  # match.html forwards to one2onematch.com (owner 8.12.2026)
LANGS = {"": "he", "en": "en", "ru": "ru", "ar": "ar"}
CAREGIVER_LANGS = {"en": "en", "hi": "hi", "ne": "ne", "ro": "ro", "ru": "ru", "si": "si", "th": "th", "tl": "tl"}


def url_of(rel):
    rel = rel.replace(os.sep, "/")
    if rel.endswith("index.html"):
        rel = rel[: -len("index.html")]
    elif rel.endswith(".html"):
        rel = rel[: -len(".html")]
    return SITE + "/" + rel


def lastmod(rel):
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


def priority(name):
    if name == "index.html":
        return "1.0"
    if name in ("Path.html", "DPath.html", "match.html"):
        return "0.9"
    if name in ("privacy.html", "terms.html"):
        return "0.3"
    return "0.7"


entries = []  # (rel, alternates{lang: url}, priority)

# Family / disability pages: Hebrew in the root, translations in en/ ru/ ar/
names = sorted(f for f in os.listdir(ROOT) if f.endswith(".html") and f not in SKIP)
for name in names:
    alts = {}
    for folder, lang in LANGS.items():
        rel = os.path.join(folder, name) if folder else name
        if os.path.exists(os.path.join(ROOT, rel)):
            alts[lang] = url_of(rel)
    for folder, lang in LANGS.items():
        rel = os.path.join(folder, name) if folder else name
        if os.path.exists(os.path.join(ROOT, rel)):
            entries.append((rel, alts if len(alts) > 1 else {}, priority(name), "he" if folder == "" else lang))

# Caregiver pages: language chooser + one page per language
cg_alts = {lang: url_of(f"caregivers/{code}.html") for code, lang in CAREGIVER_LANGS.items() if os.path.exists(os.path.join(ROOT, "caregivers", f"{code}.html"))}
cg_alts_with_default = dict(cg_alts, **{"x-default": url_of("caregivers/index.html")})
entries.append(("caregivers/index.html", cg_alts_with_default, "0.9", "x-default"))
for code in CAREGIVER_LANGS:
    rel = f"caregivers/{code}.html"
    if os.path.exists(os.path.join(ROOT, rel)):
        entries.append((rel, cg_alts_with_default, "0.8", CAREGIVER_LANGS[code]))

# Q&A pages (built by tools/build_qa_pages.py): /qa/<lang>/ and /qa/<lang>/<id>
QA_LANGS = ["he", "en", "ru", "ar"]
qa_root = os.path.join(ROOT, "qa")
if os.path.isdir(qa_root):
    qa_files = sorted({f for l in QA_LANGS if os.path.isdir(os.path.join(qa_root, l)) for f in os.listdir(os.path.join(qa_root, l)) if f.endswith(".html")},
                      key=lambda f: (f != "index.html", int(f[:-5]) if f[:-5].isdigit() else 0))
    for f in qa_files:
        alts = {l: url_of(f"qa/{l}/{f}") for l in QA_LANGS if os.path.exists(os.path.join(qa_root, l, f))}
        for l in alts:
            entries.append((f"qa/{l}/{f}", alts, "0.8" if f == "index.html" else "0.6", l))

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for rel, alts, prio, _ in entries:
    lines.append("  <url>")
    lines.append(f"    <loc>{escape(url_of(rel))}</loc>")
    lines.append(f"    <lastmod>{lastmod(rel)}</lastmod>")
    lines.append(f"    <priority>{prio}</priority>")
    for lang, href in sorted(alts.items()):
        lines.append(f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{escape(href)}"/>')
    if alts and "x-default" not in alts and "he" in alts:
        lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{escape(alts["he"])}"/>')
    lines.append("  </url>")
lines.append("</urlset>")
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\n"
    "Allow: /\n"
    "Disallow: /soon\n"
    "\n"
    f"Sitemap: {SITE}/sitemap.xml\n"
)
print(f"sitemap.xml: {len(entries)} pages")
