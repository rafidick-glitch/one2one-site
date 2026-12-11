#!/usr/bin/env python3
"""Search-engine details in the <head> of every page of one2onecaregiver.com (owner 8.12.2026: SEO).

Run after any build script, and before build_sitemap.py:   python3 tools/seo_meta.py
Safe to run again and again: everything it adds sits between <!--o2o-seo--> and <!--/o2o-seo--> and is rebuilt.

For each page (not redirects / noindex / "coming soon"):
- meta description, when the page has none: the first sentence(s) of the page, up to ~155 characters
- canonical address, in the same form as the sitemap (no ".html")
- hreflang links to the same page in the other languages (Hebrew in the root, en/ ru/ ar/; caregiver languages)
- Open Graph title / description / address, for nice previews in WhatsApp and Facebook
- the organisation (JSON-LD) on the home pages
Titles: "ONE2ONE CARE <name>" becomes "<name> | ONE2ONE CARE" (the words people search for come first), and the
disability-track pages (D*.html) get the track name, so they no longer share a title with the elderly-track pages.
"""
import os, re, json, html

SITE = "https://one2onecaregiver.com"
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SKIP = {"home.html", "soon.html"}
LANGS = {"": "he", "en": "en", "ru": "ru", "ar": "ar"}
CG = {"en": "en", "hi": "hi", "ne": "ne", "ro": "ro", "ru": "ru", "si": "si", "th": "th", "tl": "tl"}
TRACK = {"he": "אדם עם מוגבלות", "en": "person with a disability", "ru": "человек с инвалидностью", "ar": "شخص مع إعاقة"}
START, END = "<!--o2o-seo-->", "<!--/o2o-seo-->"
LOCALE = {"he": "he_IL", "en": "en_US", "ru": "ru_RU", "ar": "ar_AR"}
HOME_TITLE = {"he": "המדריך המלא להעסקת מטפלת | ONE2ONE CARE", "en": "The complete guide to employing a caregiver in Israel | ONE2ONE CARE",
              "ru": "Полное руководство по найму сиделки в Израиле | ONE2ONE CARE", "ar": "الدليل الكامل لتشغيل مقدّمة رعاية في إسرائيل | ONE2ONE CARE"}


def url_of(rel):
    rel = rel.replace(os.sep, "/")
    if rel.endswith("index.html"):
        rel = rel[: -len("index.html")]
    elif rel.endswith(".html"):
        rel = rel[: -len(".html")]
    return SITE + "/" + rel


def text(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def describe(body, h1):
    """The first meaningful paragraph(s), cut at a word boundary near 155 characters."""
    parts = [text(p) for p in re.findall(r"<p\b[^>]*>(.*?)</p>", body, flags=re.S | re.I)]
    parts += [text(li) for li in re.findall(r"<li\b[^>]*>(.*?)</li>", body, flags=re.S | re.I)]
    parts = [p for p in parts if len(p) >= 25 and "ONE2ONE CARE ·" not in p and "©" not in p]
    d = ""
    for p in parts:
        d = (d + " " + p).strip()
        if len(d) >= 110:
            break
    if not d:
        d = h1
    if len(d) > 158:
        cut = d[:155]
        d = cut[: cut.rfind(" ")] if " " in cut else cut
        d = d.rstrip(" ,.;:–-") + "…"
    return d


def page_lang(rel):
    top = rel.split("/")[0]
    if top in ("en", "ru", "ar"):
        return top
    if top == "caregivers":
        code = os.path.basename(rel)[:-5]
        return CG.get(code, "en")
    return "he"


def alternates(rel):
    name = os.path.basename(rel)
    if rel.startswith("caregivers/"):
        alts = {lang: url_of(f"caregivers/{code}.html") for code, lang in CG.items() if os.path.exists(os.path.join(ROOT, "caregivers", f"{code}.html"))}
        alts["x-default"] = url_of("caregivers/index.html")
        return alts
    if "/" in rel and rel.split("/")[0] not in LANGS:
        return {}
    alts = {}
    for folder, lang in LANGS.items():
        r = os.path.join(folder, name) if folder else name
        if os.path.exists(os.path.join(ROOT, r)):
            alts[lang] = url_of(r)
    if len(alts) > 1 and "he" in alts:
        alts["x-default"] = alts["he"]
    return alts if len(alts) > 1 else {}


def fix_title(t, rel, lang):
    t = t.strip()
    if t == "ONE2ONE CARE" and os.path.basename(rel) == "index.html" and lang in HOME_TITLE:
        return HOME_TITLE[lang]
    m = re.match(r"^ONE2ONE CARE\s*[–-]?\s*(.+)$", t)
    if m and m.group(1).strip():
        t = f"{m.group(1).strip()} | ONE2ONE CARE"
    name = os.path.basename(rel)
    if re.match(r"^D\d", name) and TRACK.get(lang) and TRACK[lang] not in t:
        t = t.replace(" | ONE2ONE CARE", f" – {TRACK[lang]} | ONE2ONE CARE")
    return t


def org_ld():
    return json.dumps({
        "@context": "https://schema.org", "@type": "Organization", "name": "ONE2ONE CARE", "url": SITE + "/",
        "logo": SITE + "/pwa/icon-512.png", "email": "support@one2onecaregiver.com",
        "description": "המדריך המלא להעסקת מטפלת: היתר, מציאת מטפלת והעסקה כחוק – בעברית ובשפת המטפלת.",
        "sameAs": ["https://one2onematch.com/"],
    }, ensure_ascii=False)


# Owner 9.12.2026: descriptions written by hand for the most important pages (shown under the title in Google).
DESC_OVERRIDE = {
    "index.html": "יקירכם מתקשה לתפקד לבד? ONE2ONE מלווה אתכם צעד אחר צעד, ברגישות ובמסגרת החוק: איך מקבלים היתר, מוצאים מטפלת ומעסיקים אותה כחוק.",
    "en/index.html": "Is your loved one struggling to cope alone? ONE2ONE guides you step by step, with sensitivity and within the law: how to get a permit, find a caregiver and employ her legally.",
    "ru/index.html": "Вашему близкому трудно справляться одному? ONE2ONE сопровождает вас шаг за шагом, бережно и в рамках закона: как получить разрешение, найти сиделку и оформить её по закону.",
    "ar/index.html": "هل يجد عزيزكم صعوبة في تدبّر أموره وحده؟ يرافقكم ONE2ONE خطوة بخطوة، بحساسية وضمن إطار القانون: كيف تحصلون على تصريح، وتجدون مقدّمة رعاية وتشغّلونها وفق القانون.",
    "caregivers/index.html": "Salary, allowed deductions, rest days, holidays, vacation, sick pay, pension and your contract – explained in your language, with official sources. Free.",
}

def process(rel):
    path = os.path.join(ROOT, rel)
    src = open(path, encoding="utf-8").read()
    head_m = re.search(r"<head\b[^>]*>(.*?)</head>", src, flags=re.S | re.I)
    if not head_m:
        return False
    head = head_m.group(1)
    if re.search(r'http-equiv=["\']refresh', head, re.I) or re.search(r'name=["\']robots["\'][^>]*noindex', head, re.I):
        return False
    head = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", head, flags=re.S)
    body = src[head_m.end():]
    lang = page_lang(rel)
    h1m = re.search(r"<h1\b[^>]*>(.*?)</h1>", body, flags=re.S | re.I)
    h1 = text(h1m.group(1)) if h1m else ""
    # title
    tm = re.search(r"<title>(.*?)</title>", head, flags=re.S | re.I)
    title = html.unescape(tm.group(1)) if tm else h1
    new_title = fix_title(title, rel, lang)
    if new_title in DUP_TITLES and h1:  # two pages with the same title: use the page's own heading
        new_title = f"{h1} | ONE2ONE CARE"
    if tm:
        head = head[: tm.start()] + "<title>" + html.escape(new_title, quote=False) + "</title>" + head[tm.end():]
    has_desc = re.search(r'<meta\s+name=["\']description["\']', head, re.I)
    desc = None
    if has_desc:
        dm = re.search(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', head, re.I | re.S)
        desc = html.unescape(dm.group(1)) if dm else None
    add = []
    if not has_desc:
        desc = DESC_OVERRIDE.get(rel) or describe(body, h1)
        add.append(f'<meta name="description" content="{html.escape(desc)}">')
    canon = url_of(rel)
    if not re.search(r'rel=["\']canonical["\']', head, re.I):
        add.append(f'<link rel="canonical" href="{canon}">')
    if not re.search(r'hreflang=', head, re.I):
        for l, u in alternates(rel).items():
            add.append(f'<link rel="alternate" hreflang="{l}" href="{u}">')
    if not re.search(r'property=["\']og:title', head, re.I):
        add.append(f'<meta property="og:type" content="website">')
        add.append(f'<meta property="og:site_name" content="ONE2ONE CARE">')
        add.append(f'<meta property="og:title" content="{html.escape(new_title)}">')
        if desc:
            add.append(f'<meta property="og:description" content="{html.escape(desc)}">')
        add.append(f'<meta property="og:url" content="{canon}">')
        if lang == "he" and not rel.replace("\\", "/").startswith("caregivers/"):
            # owner 11.12.2026: a large banner when a Hebrew page is shared on WhatsApp / Facebook
            add.append(f'<meta property="og:image" content="{SITE}/images/og-care-he.jpg">')
            add.append('<meta property="og:image:width" content="1200">')
            add.append('<meta property="og:image:height" content="630">')
            add.append('<meta property="og:image:alt" content="ONE2ONE CARE – המדריך המלא להעסקת מטפלת ומערכת חכמה לניהול העסקת המטפלת">')
            add.append('<meta name="twitter:card" content="summary_large_image">')
        else:
            add.append(f'<meta property="og:image" content="{SITE}/pwa/icon-512.png">')
        if lang in LOCALE:
            add.append(f'<meta property="og:locale" content="{LOCALE[lang]}">')
    if os.path.basename(rel) == "index.html" and "/" not in rel.replace("\\", "/") and "Organization" not in head:
        add.append(f'<script type="application/ld+json">{org_ld()}</script>')
    block = START + "\n" + "\n".join(add) + "\n" + END + "\n" if add else ""
    # put it right after <meta charset> / viewport, before the styles
    vm = re.search(r'<meta\s+name=["\']viewport["\'][^>]*>\n?', head, re.I)
    if block:
        head = head[: vm.end()] + block + head[vm.end():] if vm else block + head
    out = src[: head_m.start(1)] + head + src[head_m.end(1):]
    if out != src:
        open(path, "w", encoding="utf-8").write(out)
        return True
    return False


def all_pages():
    for dp, dn, fn in os.walk(ROOT):
        for f in fn:
            if f.endswith(".html"):
                rel = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/")
                if not (f in SKIP and "/" not in rel):
                    yield rel


# titles that more than one page would get
_seen = {}
for _rel in all_pages():
    _src = open(os.path.join(ROOT, _rel), encoding="utf-8").read()
    _tm = re.search(r"<title>(.*?)</title>", _src, flags=re.S | re.I)
    if _tm and "http-equiv" not in _src[:600].lower():
        _t = fix_title(html.unescape(_tm.group(1)), _rel, page_lang(_rel))
        _seen.setdefault(_t, []).append(_rel)
DUP_TITLES = {t for t, l in _seen.items() if len(l) > 1 and t != "ONE2ONE CARE"}

changed = 0
for dp, dn, fn in os.walk(ROOT):
    for f in fn:
        if not f.endswith(".html"):
            continue
        rel = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/")
        if f in SKIP and "/" not in rel:
            continue
        if process(rel):
            changed += 1
print(f"seo_meta: {changed} pages updated")
