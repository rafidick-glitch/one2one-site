#!/usr/bin/env python3
"""Add (or refresh) the help / terms / privacy links at the bottom of every page.
Idempotent: run again after any build script regenerates pages.
- Pages that already have the big <footer> (index/home): the help link joins the terms/privacy line.
- All other pages: a small bar <div class="o2o-foot"> just before </body>.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
HELP = "https://app.one2onecaregiver.com/help/?lang={}"
L = {
 "he": ("עזרה / צור קשר", "תנאי שימוש", "מדיניות פרטיות", "rtl"),
 "en": ("Help / Contact us", "Terms of use (Hebrew)", "Privacy policy (Hebrew)", "ltr"),
 "ru": ("Помощь / Связаться с нами", "Условия использования (иврит)", "Политика конфиденциальности (иврит)", "ltr"),
 "ar": ("مساعدة / اتصلوا بنا", "شروط الاستخدام (بالعبرية)", "سياسة الخصوصية (بالعبرية)", "rtl"),
}
# "Save ONE2ONE on your phone" (owner 2026-12-06): link in the footer + manifest/icons in <head> + the install helper script.
QA = {"he": "שאלות ותשובות", "en": "Questions &amp; answers", "ru": "Вопросы и ответы", "ar": "أسئلة وأجوبة"}
QA_URL = "https://app.one2onecaregiver.com/qa/?lang={}"
PHONE = {"he": "📱 שמרו את ONE2ONE בטלפון", "en": "📱 Save ONE2ONE on your phone", "ru": "📱 Сохраните ONE2ONE в телефоне", "ar": "📱 احفظوا ONE2ONE في الهاتف"}
HSTART, HEND = "<!--o2o-pwa-->", "<!--/o2o-pwa-->"
HEAD = (HSTART + '<link rel="manifest" href="/pwa/manifest.webmanifest"><link rel="apple-touch-icon" href="/pwa/apple-touch-icon.png">'
        '<meta name="theme-color" content="#1e3a5f"><meta name="apple-mobile-web-app-capable" content="yes">'
        '<meta name="apple-mobile-web-app-title" content="ONE2ONE">' + HEND + "\n")
SCRIPT = HSTART + '<script src="/pwa/install.js" data-banner="0" data-qr="https://app.one2onecaregiver.com/_api/qr" defer></script>' + HEND + "\n"

def lang_of(p: pathlib.Path) -> str:
    rel = p.relative_to(ROOT).parts
    if rel[0] in ("en", "ru", "ar"): return rel[0]
    if rel[0] == "caregivers":
        stem = p.stem
        return "ru" if stem == "ru" else "en"   # help form exists in he/en/ru/ar only
    return "he"


# Small "❓ Q&A" button at the top of every step page of the ten-step guide (owner 10.12.2026).
TSTART, TEND = "<!--o2o-qa-top-->", "<!--/o2o-qa-top-->"
def is_step_page(p):
    return re.match(r"^(Step\w+|D\d\w*|Path|DPath)\.html$", p.name) is not None
def qa_top(lg):
    return (TSTART + f'<a href="{QA_URL.format(lg)}" class="o2o-qa-top" style="margin-inline-start:auto;margin-inline-end:18px;'
            'font-size:15px;font-weight:700;text-decoration:none;color:#1F5F8B;border:1.5px solid #9CC3E0;background:#F3F8FC;'
            f'border-radius:999px;padding:5px 14px;white-space:nowrap">❓ {QA[lg]}</a>'
            '<style>@media(max-width:700px){header:has(.o2o-qa-top){flex-wrap:wrap;row-gap:10px}'
            '.o2o-qa-top{order:3;margin:0 auto!important}}</style>' + TEND)

START, END = "<!--o2o-foot-->", "<!--/o2o-foot-->"
changed = 0
for p in sorted(ROOT.rglob("*.html")):
    s = p.read_text(encoding="utf-8")
    orig = s
    lg = lang_of(p)
    help_t, terms_t, priv_t, d = L[lg]
    help_a = f'<a href="{HELP.format(lg)}">{help_t}</a>'
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    s = re.sub(re.escape(HSTART) + r".*?" + re.escape(HEND) + r"\n?", "", s, flags=re.S)
    s = re.sub(re.escape(TSTART) + r".*?" + re.escape(TEND), "", s, flags=re.S)
    if is_step_page(p) and "</header>" in s:
        m = re.search(r"(<a [^>]*>[^<]*</a>)(\s*</header>)", s)
        if m: s = s[:m.start()] + qa_top(lg) + s[m.start():]
    if "</head>" in s: s = s.replace("</head>", HEAD + "</head>", 1)
    phone_a = f'<a href="#" onclick="window.O2O_INSTALL&&O2O_INSTALL.open();return false">{PHONE[lg]}</a>'
    qa_a = f'<a href="{QA_URL.format(lg)}">❓ {QA[lg]}</a>'
    help_a = help_a + " · " + qa_a + " · " + phone_a
    if "<footer>" in s and 'terms.html">' in s:
        # big footer: put the help link first on the terms/privacy line (once)
        s = re.sub(r'<a href="[^"]*app\.one2onecaregiver\.com/help/[^"]*">[^<]*</a> · ', "", s)
        s = re.sub(r'<a href="#" onclick="window\.O2O_INSTALL[^"]*">[^<]*</a> · ', "", s)
        s = re.sub(r'<a href="https://app\.one2onecaregiver\.com/qa/[^"]*">[^<]*</a> · ', "", s)
        s = re.sub(r'(<span>)(<a href="(?:\.\./)?terms\.html">)', r"\1" + help_a.replace("\\", r"\\") + r" · \2", s, count=1)
    else:
        bar = (f'{START}<div class="o2o-foot" dir="{d}" style="margin:40px 0 0;padding:22px 24px;border-top:2px solid #D5DEE8;'
               f'text-align:center;font-size:20px;line-height:1.8;font-family:inherit">'
               f'<a href="{HELP.format(lg)}" style="font-weight:700">{help_t}</a> · '
               f'{qa_a} · {phone_a} · '
               f'<a href="/terms.html">{terms_t}</a> · <a href="/privacy.html">{priv_t}</a></div>{END}\n')
        if p.name in ("terms.html", "privacy.html"):
            bar = bar.replace(f' · <a href="/terms.html">{terms_t}</a>' if p.name == "terms.html" else f' · <a href="/privacy.html">{priv_t}</a>', "")
        if "</body>" not in s:
            print("no </body>:", p); continue
        i = s.rfind("</body>")
        s = s[:i] + bar + s[i:]
    if "</body>" in s:
        i = s.rfind("</body>"); s = s[:i] + SCRIPT + s[i:]
    if s != orig:
        p.write_text(s, encoding="utf-8"); changed += 1
print("pages changed:", changed)
