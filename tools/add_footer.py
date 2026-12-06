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

def lang_of(p: pathlib.Path) -> str:
    rel = p.relative_to(ROOT).parts
    if rel[0] in ("en", "ru", "ar"): return rel[0]
    if rel[0] == "caregivers":
        stem = p.stem
        return "ru" if stem == "ru" else "en"   # help form exists in he/en/ru/ar only
    return "he"

START, END = "<!--o2o-foot-->", "<!--/o2o-foot-->"
changed = 0
for p in sorted(ROOT.rglob("*.html")):
    s = p.read_text(encoding="utf-8")
    orig = s
    lg = lang_of(p)
    help_t, terms_t, priv_t, d = L[lg]
    help_a = f'<a href="{HELP.format(lg)}">{help_t}</a>'
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    if "<footer>" in s and 'terms.html">' in s:
        # big footer: put the help link first on the terms/privacy line (once)
        s = re.sub(r'<a href="[^"]*app\.one2onecaregiver\.com/help/[^"]*">[^<]*</a> · ', "", s)
        s = re.sub(r'(<span>)(<a href="(?:\.\./)?terms\.html">)', r"\1" + help_a.replace("\\", r"\\") + r" · \2", s, count=1)
    else:
        bar = (f'{START}<div class="o2o-foot" dir="{d}" style="margin:40px 0 0;padding:22px 24px;border-top:2px solid #D5DEE8;'
               f'text-align:center;font-size:20px;line-height:1.8;font-family:inherit">'
               f'<a href="{HELP.format(lg)}" style="font-weight:700">{help_t}</a> · '
               f'<a href="/terms.html">{terms_t}</a> · <a href="/privacy.html">{priv_t}</a></div>{END}\n')
        if p.name in ("terms.html", "privacy.html"):
            bar = bar.replace(f' · <a href="/terms.html">{terms_t}</a>' if p.name == "terms.html" else f' · <a href="/privacy.html">{priv_t}</a>', "")
        if "</body>" not in s:
            print("no </body>:", p); continue
        i = s.rfind("</body>")
        s = s[:i] + bar + s[i:]
    if s != orig:
        p.write_text(s, encoding="utf-8"); changed += 1
print("pages changed:", changed)
