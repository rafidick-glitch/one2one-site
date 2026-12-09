"""Builds public/caregivers/: a visual language picker + a 'coming soon' page per language.
Run from the repo root: python3 tools/build_caregivers.py"""
import os, html

OUT = "public/caregivers"
LOGO = "../images/e8cc6ba02cc492b90515a26d2b77f12d.png"

FLAGS = {"tl": ["ph"], "hi": ["in"], "ne": ["np"], "si": ["lk"], "th": ["th"], "ro": ["ro", "md"], "ru": ["ru"]}
GLOBE = '<svg class="globe" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2c3 3.2 3 16.8 0 20M12 2c-3 3.2-3 16.8 0 20"/></svg>'

def flags(code):
    if code == "en":
        return '<span class="fl fl2"><img src="../images/flags/us.svg" alt=""><img class="gl" src="../images/flags/globe.png" alt=""></span>'
    if code not in FLAGS:
        return ''
    return '<span class="fl">' + ''.join(f'<img src="../images/flags/{c}.svg" alt="">' for c in FLAGS[code]) + '</span>'

# code, greeting (big), native name, English name, dir, accent colour, soon-title, soon-text, back label
LANGS = [
    ("en", "Hello", "English", "English", "ltr", "#00499A",
     "Your area is coming soon", "We are building it now: your rights, your payslip and answers to your questions, in your language.", "Back to languages"),
    ("tl", "Mabuhay", "Filipino", "Filipino / Tagalog", "ltr", "#0038A8",
     "Malapit na ang iyong lugar", "Ginagawa namin ito ngayon: ang iyong mga karapatan, ang iyong payslip at mga sagot sa iyong mga tanong, sa iyong wika.", "Bumalik sa mga wika"),
    ("hi", "नमस्ते", "हिन्दी", "Hindi", "ltr", "#E8710A",
     "आपका क्षेत्र जल्द आ रहा है", "हम इसे अभी बना रहे हैं: आपके अधिकार, आपकी वेतन पर्ची और आपके सवालों के जवाब, आपकी भाषा में।", "भाषाओं पर वापस जाएँ"),
    ("ne", "नमस्कार", "नेपाली", "Nepali", "ltr", "#C8102E",
     "तपाईंको क्षेत्र छिट्टै आउँदैछ", "हामी यसलाई अहिले बनाउँदैछौं: तपाईंका अधिकार, तपाईंको तलब पर्ची र तपाईंका प्रश्नहरूको जवाफ, तपाईंको भाषामा।", "भाषाहरूमा फर्कनुहोस्"),
    ("si", "ආයුබෝවන්", "සිංහල", "Sinhala", "ltr", "#8D153A",
     "ඔබේ කොටස ඉක්මනින් පැමිණේ", "අපි දැන් එය සකස් කරමින් සිටිමු: ඔබේ අයිතිවාසිකම්, ඔබේ වැටුප් පත්‍රිකාව සහ ඔබේ ප්‍රශ්නවලට පිළිතුරු, ඔබේ භාෂාවෙන්.", "භාෂා වෙත ආපසු"),
    ("th", "สวัสดี", "ไทย", "Thai", "ltr", "#2D2A4A",
     "พื้นที่ของคุณกำลังจะมาเร็ว ๆ นี้", "เรากำลังสร้างอยู่ตอนนี้: สิทธิของคุณ สลิปเงินเดือนของคุณ และคำตอบสำหรับคำถามของคุณ ในภาษาของคุณ", "กลับไปเลือกภาษา"),
    ("ro", "Bună ziua", "Română", "Romanian", "ltr", "#002B7F",
     "Zona ta vine în curând", "O construim acum: drepturile tale, fluturașul de salariu și răspunsuri la întrebările tale, în limba ta.", "Înapoi la limbi"),
    ("ru", "Добрый день", "Русский", "Russian", "ltr", "#5B2C83",
     "Ваш раздел скоро появится", "Мы создаём его прямо сейчас: ваши права, ваш расчётный лист и ответы на ваши вопросы — на вашем языке.", "Назад к выбору языка"),
]

HEAD = """<!doctype html>
<html lang="{lang}" dir="{dir}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="{logo}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800&amp;family=Noto+Sans+Devanagari:wght@600;700&amp;family=Noto+Sans+Sinhala:wght@600;700&amp;family=Noto+Sans+Thai:wght@600;700&amp;display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800&amp;family=Noto+Sans+Devanagari:wght@600;700&amp;family=Noto+Sans+Sinhala:wght@600;700&amp;family=Noto+Sans+Thai:wght@600;700&amp;display=swap"></noscript>
<style>
body{{margin:0;font-family:'Heebo','Noto Sans Devanagari','Noto Sans Sinhala','Noto Sans Thai',system-ui,sans-serif;background:#F8FBFE;color:#15294B;line-height:1.5}}
header{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 48px;background:#15294B}}
header a.logo{{display:flex;align-items:center;gap:12px;color:#fff;text-decoration:none;font-weight:800;font-size:24px}}
header a.logo img{{height:52px;width:auto;border-radius:10px}}
header a.home{{color:#D5E3F2;font-size:16px}}
main{{max-width:1100px;margin:0 auto;padding:40px 24px 64px}}
h1{{margin:0;text-align:center;font-size:40px;font-weight:800}}
.sub{{text-align:center;color:#4A5A6E;font-size:20px;margin:8px 0 36px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:20px}}
a.lang{{display:flex;flex-direction:column;gap:6px;text-decoration:none;color:#15294B;background:#fff;border:2px solid #E1E8F0;border-top:8px solid var(--c);border-radius:20px;padding:24px 22px;transition:transform .15s,box-shadow .15s}}
a.lang:hover,a.lang:focus{{transform:translateY(-4px);box-shadow:0 12px 26px rgba(21,41,75,.14);border-color:var(--c)}}
a.lang .fl{{display:flex;gap:8px;height:34px;margin-bottom:6px}}a.lang .fl img{{height:34px;width:auto;border-radius:5px;box-shadow:0 1px 4px rgba(0,0,0,.25)}}a.lang .fl2{{justify-content:space-between}}a.lang .fl img.gl,.soon .fl img.gl{{box-shadow:none;border-radius:50%}}a.lang .fl img.gl{{height:40px;margin-top:-4px}}
.soon .fl{{display:flex;gap:10px;justify-content:center;height:56px;margin-bottom:8px}}.soon .fl img{{height:56px;width:auto;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.25)}}.soon .fl .globe{{height:56px;width:56px;color:var(--c)}}
a.lang .g{{font-size:38px;font-weight:700;color:var(--c);line-height:1.25}}
a.lang .n{{font-size:24px;font-weight:700}}
a.lang .e{{font-size:16px;color:#6A7A8E}}
.soon{{text-align:center;padding:56px 16px}}
.soon .g{{font-size:56px;font-weight:700;color:var(--c)}}
.soon h1{{font-size:38px;margin:12px 0}}
.soon p{{font-size:22px;color:#4A5A6E;max-width:640px;margin:0 auto 32px}}
.btn{{display:inline-block;background:var(--c);color:#fff;text-decoration:none;font-weight:700;font-size:20px;padding:14px 30px;border-radius:14px}}
@media (max-width:760px){{header{{padding:12px 16px;flex-wrap:wrap}}header>span{{width:100%;justify-content:center}}header a.logo{{font-size:20px}}header a.logo img{{height:42px}}h1{{font-size:30px}}.grid{{grid-template-columns:1fr 1fr;gap:12px}}a.lang{{padding:16px 14px}}a.lang .fl{{display:flex;gap:8px;height:34px;margin-bottom:6px}}a.lang .fl img{{height:34px;width:auto;border-radius:5px;box-shadow:0 1px 4px rgba(0,0,0,.25)}}a.lang .fl2{{justify-content:space-between}}a.lang .fl img.gl,.soon .fl img.gl{{box-shadow:none;border-radius:50%}}a.lang .fl img.gl{{height:40px;margin-top:-4px}}
.soon .fl{{display:flex;gap:10px;justify-content:center;height:56px;margin-bottom:8px}}.soon .fl img{{height:56px;width:auto;border-radius:8px;box-shadow:0 2px 8px rgba(0,0,0,.25)}}.soon .fl .globe{{height:56px;width:56px;color:var(--c)}}
a.lang .g{{font-size:28px}}a.lang .n{{font-size:19px}}}}
</style>
</head>
"""

FIND_LABELS={'en': 'Looking for a family', 'tl': 'Naghahanap ng pamilya', 'hi': 'परिवार की तलाश', 'ne': 'परिवार खोज्दै', 'si': 'පවුලක් සොයමින්', 'th': 'หาครอบครัว', 'ro': 'Caut o familie', 'ru': 'Ищу семью'}
MATCH_LABELS={'en':'My matches','tl':'Mga match ko','hi':'मेरे मिलान','ne':'मेरा मिलानहरू','si':'මගේ ගැළපීම්','th':'การจับคู่ของฉัน','ro':'Potrivirile mele','ru':'Мои предложения'}
def header(lang="en"):
    MATCH_LANG=lang; MATCH_LABEL=MATCH_LABELS.get(lang,'My matches')
    return f'<header><a class="logo" href="../index.html"><img src="{LOGO}" alt="">ONE2ONE CARE</a><span style="display:flex;gap:14px;align-items:center;flex-wrap:wrap"><a class="home ffh" href="https://one2onematch.com/match/caregiver/?lang={MATCH_LANG}" style="background:#1E7BE0;color:#fff;padding:6px 26px;white-space:nowrap;border-radius:999px;text-decoration:none;font-weight:700">🔍 {FIND_LABELS.get(MATCH_LANG,FIND_LABELS["en"])}</a><a data-hidden-matches class="home" href="https://one2onematch.com/match/suggestions/?lang={MATCH_LANG}" style="display:none !important;background:#C2540A;color:#fff;padding:6px 14px;border-radius:999px;text-decoration:none;font-weight:700">💞 {MATCH_LABEL}</a><a class="home" href="../index.html">ONE2ONE CARE · Home</a></span></header>\n'

os.makedirs(OUT, exist_ok=True)

cards = "\n".join(
    f'<a class="lang" href="{c}.html" lang="{c}" style="--c:{col}">{flags(c)}<span class="g">{html.escape(g)}</span><span class="n">{html.escape(n)}</span><span class="e">{html.escape(e)}</span></a>'
    for c, g, n, e, d, col, *_ in LANGS)
page = HEAD.format(lang="en", dir="ltr", title="ONE2ONE CARE – Your rights as a caregiver in Israel – in your language", logo=LOGO) + "<body>\n" + header() + \
    f'<main><h1>Choose your language</h1><p class="sub">Caregivers\' area · ONE2ONE CARE</p>\n<div class="grid">\n{cards}\n</div></main>\n</body>\n</html>\n'
open(f"{OUT}/index.html", "w", encoding="utf-8").write(page)

import json
CSS2 = """<style>
.cg{max-width:860px}.cg .top{text-align:center;margin-bottom:26px}.cg .top .fl{display:flex;gap:10px;justify-content:center;height:48px;margin-bottom:8px}.cg .top .fl img{height:48px;width:auto;border-radius:7px;box-shadow:0 2px 8px rgba(0,0,0,.25)}
.cg .top .g{font-size:44px;font-weight:700;color:var(--c);line-height:1.3}.cg .top h1{font-size:30px;margin:6px 0}.cg .top p{font-size:19px;color:#4A5A6E;margin:6px auto 0;max-width:680px}
.cg details{background:#fff;border:2px solid #E1E8F0;border-inline-start:8px solid var(--c);border-radius:16px;margin:0 0 14px;overflow:hidden}
.cg summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:14px;padding:18px 20px;font-size:23px;font-weight:700}
.cg summary::-webkit-details-marker{display:none}.cg summary .ic{font-size:30px}.cg summary::after{content:"+";margin-inline-start:auto;font-size:30px;color:var(--c);font-weight:400}.cg details[open] summary::after{content:"−"}
.cg ul{margin:0;padding:4px 24px 20px 48px;font-size:19px;line-height:1.65}.cg[dir=rtl] ul{padding:4px 48px 20px 24px}.cg li{margin:0 0 10px}
.cg .note{font-size:15px;color:#6A7A8E;text-align:center;margin:24px auto 18px;max-width:680px}.cg .foot{text-align:center}
@media (max-width:760px){.cg .top .g{font-size:34px}.cg summary{font-size:19px;padding:14px}.cg ul{font-size:17px;padding:2px 14px 14px 34px}}
</style>"""
for c, g, n, e, d, col, st, sx, back in LANGS:
    src = f"tools/cg/{c}.json"
    if not os.path.exists(src):
        p = HEAD.format(lang=c, dir=d, title=f"ONE2ONE CARE – {n}", logo=LOGO) + "<body>\n" + header(c) + \
            f'<main class="soon" style="--c:{col}">{flags(c)}<div class="g">{html.escape(g)}</div><h1>{html.escape(st)}</h1><p>{html.escape(sx)}</p><a class="btn" href="index.html">{html.escape(back)}</a></main>\n</body>\n</html>\n'
        open(f"{OUT}/{c}.html", "w", encoding="utf-8").write(p); continue
    T = json.load(open(src, encoding="utf-8"))
    secs = "\n".join(
        f'<details{" open" if i == 0 else ""}><summary><span class="ic">{ic}</span>{html.escape(title)}</summary><ul>' +
        "".join((lambda u,l: f'<li><a href="{u}" style="font-weight:700;color:var(--c)">{html.escape(l)}</a></li>')(*x.split("|",2)[1:]) if x.startswith("LINK|") else f"<li>{html.escape(x)}</li>" for x in items) + "</ul></details>"
        for i, (ic, title, items) in enumerate(T["sections"]))
    p = HEAD.format(lang=c, dir=d, title=f"ONE2ONE CARE – {T['hello']}", logo=LOGO).replace("</head>", CSS2 + '<style>.cg .ffm{display:none}@media (max-width:760px){.ffh{display:none !important}.cg .top{position:relative}.cg .ffm{display:inline-block;position:absolute;left:0;top:0;background:#1E7BE0;color:#fff;padding:7px 14px;border-radius:999px;text-decoration:none;font-weight:700;font-size:15px;white-space:nowrap}.cg .top .fl{justify-content:flex-end}}</style>' + "\n</head>") + "<body>\n" + header(c) + \
        f'<main class="cg" dir="{d}" style="--c:{col}"><div class="top">'+(f'<a class="ffm" href="https://one2onematch.com/match/caregiver/?lang={c}">🔍 {html.escape(FIND_LABELS.get(c,FIND_LABELS["en"]))}</a>')+f'{flags(c)}<div class="g">{html.escape(g)}</div><h1>{html.escape(T["hello"])}</h1><p>{html.escape(T["intro"])}</p></div>\n{secs}\n' + \
        f'<p class="note">{html.escape(T["note"])}</p><div class="foot"><a class="btn" href="index.html">{html.escape(T["back"])}</a></div></main>\n</body>\n</html>\n'
    open(f"{OUT}/{c}.html", "w", encoding="utf-8").write(p)
print("built", len(LANGS) + 1, "pages")

# Keep live values: mark legal numbers so they are pulled from the admin values table.
import subprocess, sys
subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "mark_values.py")], check=True, stdout=subprocess.DEVNULL)
