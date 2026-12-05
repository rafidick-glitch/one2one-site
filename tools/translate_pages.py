"""Build en/ru/ar copies of the families pages (Path, Step*, soon) from the Hebrew pages in site/.
Translations: tr/he.json (segments by index) + tr/{lang}{1,2,3}.json."""
import re, json, glob, os, sys

SRC = "site"
DIR = {"en": "ltr", "ru": "ltr", "ar": "rtl"}
he = json.load(open("tr/he.json", encoding="utf-8"))
heb = re.compile("[֐-׿]")

def load(lang):
    d = {}
    for i in (1, 2, 3):
        d.update(json.load(open(f"tr/{lang}{i}.json", encoding="utf-8")))
    missing = [i for i in range(len(he)) if str(i) not in d]
    assert not missing, (lang, missing[:10])
    return {he[i]: d[str(i)] for i in range(len(he))}

def esc_attr(t):
    return t.replace("&", "&amp;").replace('"', "&quot;")

def build(path, lang, m):
    s = open(path, encoding="utf-8").read()
    s = s.replace('lang="he" dir="rtl"', f'lang="{lang}" dir="{DIR[lang]}"', 1)
    if DIR[lang] == "ltr":
        s = s.replace("direction:rtl", "direction:ltr")
    # split off <style> blocks so CSS is never touched
    parts = re.split(r"(<style.*?</style>)", s, flags=re.S)
    def tx(mo):
        raw = mo.group(1)
        core = raw.strip()
        if core in m:
            lead = raw[: len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            return ">" + lead + m[core] + trail + "<"
        return mo.group(0)
    def at(mo):
        v = mo.group(2)
        return f'{mo.group(1)}="{esc_attr(m[v])}"' if v in m else mo.group(0)
    out = []
    for p in parts:
        if not p.startswith("<style"):
            p = re.sub(r">([^<>]+)<", tx, p)
            p = re.sub(r'(alt|title|aria-label|placeholder)="([^"]*)"', at, p)
        out.append(p)
    s = "".join(out)
    s = s.replace('src="images/', 'src="../images/').replace('href="images/', 'href="../images/')
    body = re.sub(r"<style.*?</style>", "", s, flags=re.S)
    left = re.findall(r">([^<>]*[֐-׿][^<>]*)<", body) + re.findall(r'(?:alt|title|aria-label)="([^"]*[֐-׿][^"]*)"', body)
    return s, left

pages = sorted(f for f in glob.glob(f"{SRC}/*.html") if os.path.basename(f) not in ("index.html", "home.html"))
for lang in DIR:
    m = load(lang)
    os.makedirs(f"{SRC}/{lang}", exist_ok=True)
    for p in pages:
        s, left = build(p, lang, m)
        open(f"{SRC}/{lang}/{os.path.basename(p)}", "w", encoding="utf-8").write(s)
        if left:
            print(lang, os.path.basename(p), "Hebrew left:", left)
    # language home pages: Path/soon now exist inside the language folder
    for hp in ("home.html", "index.html"):
        f = f"{SRC}/{lang}/{hp}"
        t = open(f, encoding="utf-8").read()
        t = t.replace('href="../Path.html"', 'href="Path.html"').replace('href="../soon.html"', 'href="soon.html"')
        open(f, "w", encoding="utf-8").write(t)
print("built", len(pages), "pages x", len(DIR))
