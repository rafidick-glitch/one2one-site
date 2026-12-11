#!/usr/bin/env python3
"""Static, indexable Q&A pages on the main site: one page per question per language, plus a list page per language.

  python3 tools/build_qa_pages.py --from /path/to/one2one-app/public/qa/index.html   # refresh data from the app, then build
  python3 tools/build_qa_pages.py                                                   # build from tools/qa/qa_data.json

Output:  public/qa/<lang>/index.html  and  public/qa/<lang>/<id>.html   (served as /qa/<lang>/ and /qa/<lang>/<id>)
- URLs use the question id, which never changes, so shared links keep working when wording is edited.
- Each page has hreflang links to the same question in the other languages, a canonical URL,
  and FAQPage structured data (schema.org) so Google can show the question and answer.
- Live amounts ({{key}}) are printed with the current default and refreshed by /values.js from the admin values table.
After building, run tools/build_sitemap.py so the pages enter the sitemap.
"""
import argparse, html, json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "public")
DATA_FILE = os.path.join(HERE, "qa", "qa_data.json")
SITE = "https://one2onecaregiver.com"
APP = "https://app.one2onecaregiver.com"
LANG_NAMES = {"he": "עברית", "en": "English", "ru": "Русский", "ar": "العربية"}
HOME = {"he": "/", "en": "/en/", "ru": "/ru/", "ar": "/ar/"}
T = {
    "he": {"all": "כל השאלות והתשובות", "search": "🔍 חיפוש חכם בכל השאלות", "related": "שאלות נוספות בנושא", "home": "דף הבית", "share": "שליחת הקישור בווטסאפ", "list_title": "שאלות ותשובות על העסקת עובדת זרה בסיעוד"},
    "en": {"all": "All questions and answers", "search": "🔍 Smart search in all questions", "related": "More questions on this topic", "home": "Home", "share": "Send this link on WhatsApp", "list_title": "Questions and answers on employing a foreign caregiver in Israel"},
    "ru": {"all": "Все вопросы и ответы", "search": "🔍 Умный поиск по всем вопросам", "related": "Другие вопросы по теме", "home": "Главная", "share": "Отправить ссылку в WhatsApp", "list_title": "Вопросы и ответы о найме иностранной сиделки в Израиле"},
    "ar": {"all": "كل الأسئلة والأجوبة", "search": "🔍 بحث ذكي في كل الأسئلة", "related": "أسئلة أخرى في الموضوع", "home": "الصفحة الرئيسية", "share": "إرسال الرابط عبر واتساب", "list_title": "أسئلة وأجوبة حول تشغيل عاملة أجنبية في التمريض في إسرائيل"},
}
GNOTE = {"he": "לשם הנוחות, המטפלת מוזכרת באתר בלשון נקבה והמטופל בלשון זכר – הכול מיועד לנשים ולגברים כאחד."}


def extract_from_app(path):
    s = open(path, encoding="utf-8").read()
    data = json.loads(re.search(r"const DATA = (\{.*?\});\n", s).group(1))
    vdef = json.loads(re.search(r"const VDEF = (\{.*?\});", s).group(1))
    for lang in data:  # hidden questions (duplicates, owner 9.12.2026) get no page
        data[lang]["items"] = [i for i in data[lang]["items"] if not i.get("hidden")]
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    json.dump({"data": data, "vdef": vdef}, open(DATA_FILE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def fmt_value(x, lang):
    v, d = float(x["v"]), int(x.get("d") or 0)
    s = f"{v:,.{d}f}"
    if lang == "ru":
        s = s.replace(",", " ").replace(".", ",")
    return s


def fill(text, vdef, lang, as_html):
    def rep(m):
        k = m.group(1)
        x = vdef.get(k)
        if not x:
            return m.group(0)
        val = fmt_value(x, lang)
        return f'<span data-v="{k}" data-d="{int(x.get("d") or 0)}">{val}</span>' if as_html else val
    return re.sub(r"\{\{([a-z0-9_]+)\}\}", rep, html.escape(text) if as_html else text)


def abs_url(u):
    return u if re.match(r"^https?://", u) else APP + u


def page(lang, d, title, desc, canonical, alternates, body, jsonld=None):
    alt = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates.items())
    if "he" in alternates:
        alt += f'\n<link rel="alternate" hreflang="x-default" href="{alternates["he"]}">'
    langs = "".join(f'<a href="{u}"{" class=on" if l == lang else ""} lang="{l}">{LANG_NAMES[l]}</a>' for l, u in alternates.items())
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/")}</script>' if jsonld else ""
    note = d["ui"]["note"]
    g = f'<p class="gnote">{html.escape(GNOTE[lang])}</p>' if lang in GNOTE else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{d['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
{alt}
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="ONE2ONE CARE">
<link rel="stylesheet" href="/qa/qa.css">
{ld}
</head>
<body>
<header><div class="wrap"><div class="top"><a class="brand" href="{HOME[lang]}">ONE2ONE CARE</a><nav class="langs">{langs}</nav></div></div></header>
<main class="wrap">
{body}
<div class="note">{html.escape(note)}</div>
{g}
</main>
<footer class="wrap">© ONE2ONE CARE · <a href="mailto:support@one2onecaregiver.com">support@one2onecaregiver.com</a></footer>
<script src="/values.js" defer></script><script src="/pwa/clarity.js" defer></script>
</body>
</html>
"""


CSS = """:root{--navy:#1f3a5f;--navy-2:#2c4f7c;--sand:#f6f1ea;--ink:#1d2430;--muted:#5b6574;--line:#e3dccf;--accent:#c9822b}
*{box-sizing:border-box}html,body{overflow-x:hidden}
body{margin:0;font-family:"Assistant","Rubik",system-ui,-apple-system,"Segoe UI",Arial,sans-serif;background:var(--sand);color:var(--ink);font-size:19px;line-height:1.7}
a{color:var(--navy-2)}
header{background:var(--navy);color:#fff;padding:14px 0}
.wrap{max-width:860px;margin:0 auto;padding:0 18px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.brand{font-weight:800;letter-spacing:.5px;font-size:16px;color:#fff;text-decoration:none}
.langs{display:flex;gap:6px;flex-wrap:wrap}.langs a{color:#fff;text-decoration:none;font-size:14px;padding:4px 10px;border-radius:999px;border:1px solid rgba(255,255,255,.35)}.langs a.on{background:#fff;color:var(--navy);font-weight:700}
.crumbs{font-size:15px;margin:18px 0 6px;color:var(--muted)}.crumbs a{color:var(--muted)}
.section{color:var(--accent);font-weight:700;font-size:16px;margin:4px 0}
h1{font-size:28px;line-height:1.3;color:var(--navy);margin:6px 0 14px}
.answer{background:#fff;border:1px solid var(--line);border-radius:14px;padding:18px 20px}
.answer p{margin:0 0 10px;white-space:pre-line}
.source{font-size:15px;color:var(--muted)}
ul.files{margin:4px 0 10px;padding-inline-start:20px;font-size:16px}
.actions{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}
.btn{display:inline-block;background:var(--navy);color:#fff;text-decoration:none;border-radius:12px;padding:10px 16px;font-weight:700;font-size:16px}
.btn.wa{background:#1f8f4e}
h2{font-size:21px;color:var(--navy);margin:26px 0 8px}
ul.qlist{list-style:none;margin:0;padding:0}ul.qlist li{background:#fff;border:1px solid var(--line);border-radius:12px;margin:8px 0}
ul.qlist a{display:block;padding:12px 16px;text-decoration:none;color:var(--ink);font-weight:600}ul.qlist a:hover{color:var(--navy-2)}
.note{background:#fff;border-inline-start:4px solid var(--accent);padding:12px 14px;border-radius:8px;font-size:15px;margin-top:22px}
.gnote{font-size:14px;color:var(--muted)}
footer{color:var(--muted);font-size:14px;padding:30px 0 40px}
@media (max-width:600px){body{font-size:18px}h1{font-size:24px}}
"""


def build():
    blob = json.load(open(DATA_FILE, encoding="utf-8"))
    data, vdef = blob["data"], blob["vdef"]
    out_root = os.path.join(ROOT, "qa")
    if os.path.isdir(out_root):
        shutil.rmtree(out_root)
    os.makedirs(out_root)
    open(os.path.join(out_root, "qa.css"), "w", encoding="utf-8").write(CSS)
    langs = [l for l in LANG_NAMES if l in data]
    ids_by_lang = {l: {it["id"] for it in data[l]["items"]} for l in langs}
    total = 0
    for lang in langs:
        d, t, ui = data[lang], T[lang], data[lang]["ui"]
        folder = os.path.join(out_root, lang)
        os.makedirs(folder)
        list_url = f"{SITE}/qa/{lang}/"
        search_url = f"{APP}/qa/?lang={lang}"
        items = d["items"]
        by_section = {}
        for it in items:
            by_section.setdefault(it["s"], []).append(it)
        for it in items:
            qid = it["id"]
            q_text = fill(it["q"], vdef, lang, False)
            a_plain = fill(it["a"], vdef, lang, False)
            a_html = fill(it["a"], vdef, lang, True)
            canonical = f"{SITE}/qa/{lang}/{qid}"
            alternates = {l: f"{SITE}/qa/{l}/{qid}" for l in langs if qid in ids_by_lang[l]}
            section = d["sections"][it["s"]]
            files = ""
            if it.get("files"):
                files = f'<p class="source">{html.escape(ui.get("forms", ""))}:</p><ul class="files">' + "".join(
                    f'<li>📄 <a href="{html.escape(abs_url(f["url"]))}" target="_blank" rel="noopener" dir="auto">{html.escape(f["name"])}</a></li>' for f in it["files"]) + "</ul>"
            src = ""
            if it.get("src"):
                tag = f' <span dir="auto">({html.escape(ui["hebrew"])})</span>' if ui.get("hebrew") else ""
                name = html.escape(it["src"]["name"])
                link = f'<a href="{html.escape(it["src"]["url"])}" target="_blank" rel="noopener" dir="auto">{name}</a>' if it["src"].get("url") else f'<span dir="auto">{name}</span>'
                src = f'<p class="source">{html.escape(ui["source"])}: {link}{tag}</p>'
            related = [x for x in by_section[it["s"]] if x["id"] != qid][:6]
            rel_html = ""
            if related:
                rel_html = f'<h2>{html.escape(t["related"])}</h2><ul class="qlist">' + "".join(
                    f'<li><a href="/qa/{lang}/{x["id"]}">{html.escape(fill(x["q"], vdef, lang, False))}</a></li>' for x in related) + "</ul>"
            # Owner 10.12.2026: an answer with a calculator (Q&A 249) – the calculator itself runs in the Q&A page of the system
            CALC_LABEL = {"he": "🧮 לבדיקה במחשבון", "en": "🧮 Check in the calculator", "ru": "🧮 Проверить в калькуляторе", "ar": "🧮 الفحص في الحاسبة"}
            calc_btn = (f'<p><a class="btn" href="{APP}/qa/?lang={lang}#q{qid}" style="display:inline-block">{html.escape(CALC_LABEL.get(lang, CALC_LABEL["en"]))}</a></p>'
                        if it.get("calc") else
                        f'<p><a class="btn" href="{APP}/qa/?lang={lang}#q{it["calcLink"]}" style="display:inline-block">{html.escape(CALC_LABEL.get(lang, CALC_LABEL["en"]))}</a></p>'
                        if it.get("calcLink") else "")
            wa = "https://wa.me/?text=" + re.sub(r"[^A-Za-z0-9\-_.~]", lambda m: "%" + "%".join(f"{b:02X}" for b in m.group(0).encode()), q_text + "\n" + canonical)
            body = (f'<div class="crumbs"><a href="{HOME[lang]}">{html.escape(t["home"])}</a> › <a href="/qa/{lang}/">{html.escape(t["all"])}</a></div>'
                    f'<div class="section">{html.escape(section)}</div><h1>{html.escape(q_text)}</h1>'
                    f'<div class="answer"><p>{a_html}</p>{calc_btn}{files}{src}</div>'
                    f'<div class="actions"><a class="btn" href="{search_url}">{html.escape(t["search"])}</a><a class="btn wa" href="{wa}" target="_blank" rel="noopener">{html.escape(t["share"])}</a></div>'
                    f'{rel_html}')
            jsonld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "url": canonical,
                      "mainEntity": [{"@type": "Question", "name": q_text, "acceptedAnswer": {"@type": "Answer", "text": a_plain}}]}
            desc = a_plain if len(a_plain) <= 155 else a_plain[:152].rsplit(" ", 1)[0] + "…"
            open(os.path.join(folder, f"{qid}.html"), "w", encoding="utf-8").write(
                page(lang, d, f"{q_text} – ONE2ONE CARE", desc, canonical, alternates, body, jsonld))
            total += 1
        # list page
        parts = [f'<div class="crumbs"><a href="{HOME[lang]}">{html.escape(t["home"])}</a></div><h1>{html.escape(t["list_title"])}</h1>',
                 f'<p>{html.escape(ui["sub"])}</p><div class="actions"><a class="btn" href="{search_url}">{html.escape(t["search"])}</a></div>']
        for s_idx, sec in enumerate(d["sections"]):
            its = by_section.get(s_idx, [])
            if not its:
                continue
            parts.append(f'<h2>{html.escape(sec)}</h2><ul class="qlist">' + "".join(
                f'<li><a href="/qa/{lang}/{x["id"]}">{html.escape(fill(x["q"], vdef, lang, False))}</a></li>' for x in its) + "</ul>")
        alternates = {l: f"{SITE}/qa/{l}/" for l in langs}
        open(os.path.join(folder, "index.html"), "w", encoding="utf-8").write(
            page(lang, d, f"{t['list_title']} – ONE2ONE CARE", ui["sub"], list_url, alternates, "".join(parts)))
    print(f"Q&A pages: {total} questions + {len(langs)} list pages")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="src")
    a = ap.parse_args()
    if a.src:
        extract_from_app(a.src)
    build()
