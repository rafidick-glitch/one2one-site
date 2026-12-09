"""Build public/terms.html and public/privacy.html from tools/legal/*.md (Hebrew). Run: python3 tools/build_legal.py"""
import subprocess, os, re
D = os.path.dirname(os.path.abspath(__file__)); PUB = os.path.join(D, "..", "public")
LOGO = "images/e8cc6ba02cc492b90515a26d2b77f12d.png"
for name, title in (("terms", "תנאי שימוש"), ("privacy", "מדיניות פרטיות")):
    md = open(os.path.join(D, "legal", name + ".md"), encoding="utf-8").read()
    md = re.sub(r"^---.*?---\s*", "", md, flags=re.S)
    body = subprocess.run(["pandoc", "-f", "markdown", "-t", "html"], input=md, capture_output=True, text=True, check=True).stdout
    body = re.sub(r"<p>טיוטה[^<]*</p>", '<p class="note">נוסח זמני. הנוסח הסופי יפורסם לאחר בדיקה משפטית.</p>', body, count=1)
    other = ("privacy.html", "מדיניות פרטיות") if name == "terms" else ("terms.html", "תנאי שימוש")
    html = f"""<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>ONE2ONE CARE – {title}</title><link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800&amp;display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800&amp;display=swap"></noscript>
<style>body{{margin:0;font-family:'Heebo',system-ui,sans-serif;background:#F8FBFE;color:#15294B;direction:rtl;font-size:18px;line-height:1.7}}
header{{display:flex;gap:16px;align-items:center;justify-content:space-between;padding:16px 32px;border-bottom:2px solid #D5DEE8}}
header a{{display:flex;align-items:center;gap:10px;text-decoration:none;color:inherit;font-weight:800;font-size:22px}}header img{{height:48px}}
main{{max-width:860px;margin:0 auto;padding:24px 24px 64px}}h1{{font-size:32px}}h2{{font-size:22px;margin-top:28px}}
.note{{background:#FFF4E5;border-radius:12px;padding:12px 16px;font-size:16px}}footer{{text-align:center;padding:24px;font-size:15px;color:#4A5A6E}}</style></head>
<body><header><a href="index.html"><img src="{LOGO}" alt="">ONE2ONE CARE</a><a href="{other[0]}" style="font-size:16px;font-weight:600;text-decoration:underline">{other[1]}</a></header>
<main><h1>{title}</h1>
{body}</main><footer>ONE2ONE CARE · support@one2onecaregiver.com</footer></body></html>
"""
    open(os.path.join(PUB, name + ".html"), "w", encoding="utf-8").write(html)
print("ok")
