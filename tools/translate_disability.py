"""Build en/ru/ar copies of the disability path (public/D*.html) from the Hebrew pages.
Segments shared with the families path come from tr/he.json + tr/{lang}{1,2,3}.json;
the rest from tr/d_he.json + tr/d_{lang}.json. Run from the repo root: python3 tools/translate_disability.py"""
import re, json, glob, os
T = os.path.join(os.path.dirname(__file__), "tr")
PUB = os.path.join(os.path.dirname(__file__), "..", "public")
DIR = {"en": "ltr", "ru": "ltr", "ar": "rtl"}
he = json.load(open(f"{T}/he.json", encoding="utf-8"))
dhe = json.load(open(f"{T}/d_he.json", encoding="utf-8"))

def mapping(lang):
    d = {}
    for i in (1, 2, 3):
        d.update(json.load(open(f"{T}/{lang}{i}.json", encoding="utf-8")))
    m = {he[i]: d[str(i)] for i in range(len(he)) if str(i) in d}
    dd = json.load(open(f"{T}/d_{lang}.json", encoding="utf-8"))
    for i, s in enumerate(dhe):
        m[s] = dd[str(i)]
    return m

def esc_text(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def build(path, lang, m):
    s = open(path, encoding="utf-8").read()
    s = s.replace('lang="he" dir="rtl"', f'lang="{lang}" dir="{DIR[lang]}"', 1)
    if DIR[lang] == "ltr":
        s = s.replace("direction:rtl", "direction:ltr")
    parts = re.split(r"(<style.*?</style>|<script.*?</script>)", s, flags=re.S)
    def tx(mo):
        raw = mo.group(1); core = raw.strip()
        if core in m:
            lead = raw[: len(raw) - len(raw.lstrip())]; trail = raw[len(raw.rstrip()):]
            return ">" + lead + esc_text(m[core]) + trail + "<"
        return mo.group(0)
    def at(mo):
        v = mo.group(2)
        return f'{mo.group(1)}="{m[v].replace(chr(34), "&quot;")}"' if v in m else mo.group(0)
    out = []
    for p in parts:
        if not (p.startswith("<style") or p.startswith("<script")):
            p = re.sub(r">([^<>]+)<", tx, p)
            p = re.sub(r'(alt|title|aria-label|placeholder)="([^"]*)"', at, p)
        out.append(p)
    s = "".join(out)
    s = s.replace('src="images/', 'src="../images/').replace('href="images/', 'href="../images/')
    body = re.sub(r"<style.*?</style>|<script.*?</script>", "", s, flags=re.S)
    left = re.findall(r">([^<>]*[֐-׿][^<>]*)<", body)
    return s, left

for lang in DIR:
    m = mapping(lang)
    for p in sorted(glob.glob(f"{PUB}/D*.html")):
        s, left = build(p, lang, m)
        open(f"{PUB}/{lang}/{os.path.basename(p)}", "w", encoding="utf-8").write(s)
        if left: print(lang, os.path.basename(p), "Hebrew left:", left)
    h = f"{PUB}/{lang}/home.html"
    t = open(h, encoding="utf-8").read()
    t = t.replace('<a class="card" href="soon.html" style="background:#F1EAFD', '<a class="card" href="DPath.html" style="background:#F1EAFD')
    open(h, "w", encoding="utf-8").write(t)
print("done")
