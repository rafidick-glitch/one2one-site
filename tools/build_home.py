# WARNING (2026-12-06): public/index.html and en|ru|ar/index.html were hand-tuned after this script ran
# NOTE (2026-12-07): en/ru/ar home + match pages are now copied from the Hebrew pages by tools/build_home_i18n.py.
# (no "מי אתם?" heading, compact band, .ph blurred-photo frames, mobile CSS, slim header).
# Do NOT regenerate the home pages with this script without porting those changes first.
#!/usr/bin/env python3
"""Builds the site's first page (index.html) in he / en / ru / ar.

Layout (approved 2026-12-06): header with languages + "מערכת ניהול"; one photo with the headline;
"מי אתם?" with three cards – family of an older person, person with a disability (both lead to the guide),
and "שידוכים" (matching); a dark caregivers band with their 8 languages at the bottom.
The "שידוכים" tag shows "בקרוב" until the owner opens matching in the admin panel
(the page asks the app: GET /_api/match-open).
Rerun after editing texts:  python3 tools/build_home.py
"""
import os, re, html

ROOT = os.path.join(os.path.dirname(__file__), "..", "public")
APP = "https://app.one2onecaregiver.com"
IMG = {
    "logo": "e8cc6ba02cc492b90515a26d2b77f12d.png",
    "hero": "6ebc94b773d6eabece32c2bf3fb2a613.jpg",
    "match": "match_handshake.jpg",
    "fam": "e88636c520b305c592bd91f9514a6016.jpg",
    "dis": "disability_wheelchair_v2.jpg",
    "cg": "e7fd9cc3e536e16b7035c050d195b02f.png",
}
CG_LANGS = [("en", "English"), ("tl", "Filipino"), ("hi", "हिन्दी"), ("ne", "नेपाली"), ("si", "සිංහල"), ("th", "ไทย"), ("ro", "Română"), ("ru", "Русский")]
SITE_LANGS = [("he", "עברית"), ("en", "English"), ("ru", "Русский"), ("ar", "العربية")]

T = {
 "he": dict(dir="rtl", h1="כשמבינים את התהליך, הכול הרבה יותר קל", sub="מלווים אתכם צעד אחר צעד, ברגישות ובמסגרת החוק",
   who="מי אתם?", mgmt="📋 מערכת ניהול", langLabel="שפה",
   fam="משפחה של מבוגר", famP="יקירכם מתקשה לתפקד לבד? כך מקבלים היתר, מוצאים מטפלת ומעסיקים כחוק.",
   dis="אדם עם מוגבלות", disP="הזכויות, הבדיקות והאישורים – לפי הגיל וסוג המוגבלות.",
   guide="המדריך – צעד אחר צעד", employ="📋 כבר מעסיקים מטפלת",
   match="\"שידוכים\"", matchP="אנחנו משדכים בין המטפלת לבין המטופל. ממלאים פעם אחת, מקבלים הצעות מתאימות, ומתקדמים רק כששני הצדדים אמרו 👍.",
   find="🤝 מחפשים מטפלת", enter="🤝 כניסה – מטפלת או מטופל", perm="מטפלת קבועה", repl="מחליפה לחופש", new="חדש", soon="בקרוב",
   law="\"שידוכים\": אנחנו מסייעים רק במציאת המטפלת. אחרי השידוך חובה להירשם בתאגיד פרטי מורשה."),
 "en": dict(dir="ltr", h1="When you understand the process, everything is much easier", sub="We guide you step by step, with sensitivity and within the law",
   who="Who are you?", mgmt="📋 Management system", langLabel="Language",
   fam="Family of an older person", famP="Is your loved one struggling to cope alone? How to get a permit, find a caregiver and employ her legally.",
   dis="Person with a disability", disP="Rights, assessments and approvals – by age and type of disability.",
   guide="The guide – step by step", employ="📋 We already employ a caregiver",
   match="Caregiver matching", matchP="We match the caregiver with the person in care. Fill in once, get suitable suggestions, and move forward only when both sides say 👍.",
   find="🤝 Looking for a caregiver", enter="🤝 Enter – caregiver or family", perm="Permanent caregiver", repl="Holiday replacement", new="New", soon="Coming soon",
   law="Matching: we only help you find the caregiver. After the match, the law requires registration with a licensed private agency."),
 "ru": dict(dir="ltr", h1="Когда понимаешь процесс, всё становится намного проще", sub="Мы сопровождаем вас шаг за шагом, бережно и в рамках закона",
   who="Кто вы?", mgmt="📋 Система управления", langLabel="Язык",
   fam="Семья пожилого человека", famP="Вашему близкому трудно справляться самому? Как получить разрешение, найти сиделку и оформить её по закону.",
   dis="Человек с ограниченными возможностями", disP="Права, проверки и разрешения – в зависимости от возраста и вида ограничений.",
   guide="Путеводитель – шаг за шагом", employ="📋 У нас уже есть сиделка",
   match="«Подбор сиделки»", matchP="Мы подбираем сиделку для подопечного. Заполните один раз, получайте подходящие предложения – и двигайтесь дальше, только когда обе стороны поставили 👍.",
   find="🤝 Ищем сиделку", enter="🤝 Войти – сиделка или семья", perm="Постоянная сиделка", repl="Замена на отпуск", new="Новое", soon="Скоро",
   law="«Подбор»: мы только помогаем найти сиделку. После подбора закон требует регистрации в лицензированном частном бюро."),
 "ar": dict(dir="rtl", h1="عندما تفهمون المسار، يصبح كل شيء أسهل بكثير", sub="نرافقكم خطوة بخطوة، بحساسية وضمن إطار القانون",
   who="من أنتم؟", mgmt="📋 نظام الإدارة", langLabel="اللغة",
   fam="عائلة شخص كبير في السن", famP="هل يجد عزيزكم صعوبة في تدبير أموره وحده؟ هكذا تحصلون على تصريح، وتجدون مقدّمة رعاية، وتشغّلونها وفق القانون.",
   dis="شخص ذو إعاقة", disP="الحقوق والفحوصات والتصاريح، بحسب العمر ونوع الإعاقة.",
   guide="الدليل – خطوة بخطوة", employ="📋 نشغّل مقدّمة رعاية بالفعل",
   match="«مطابقة مقدّمة الرعاية»", matchP="نطابق بين مقدّمة الرعاية والشخص الذي يحتاج إلى الرعاية. تملؤون مرة واحدة، وتتلقون اقتراحات مناسبة، ولا نتقدم إلا عندما يقول الطرفان 👍.",
   find="🤝 نبحث عن مقدّمة رعاية", enter="🤝 الدخول – مقدّمة رعاية أو عائلة", perm="مقدّمة رعاية دائمة", repl="بديلة لفترة الإجازة", new="جديد", soon="قريبًا",
   law="«المطابقة»: نساعد فقط في إيجاد مقدّمة الرعاية. بعد المطابقة يُلزم القانون بالتسجيل لدى مكتب خاص مرخّص."),
}

CSS = """
body{margin:0;font-family:'Heebo','Noto Sans Arabic','Noto Sans Devanagari','Noto Sans Sinhala','Noto Sans Thai',system-ui,sans-serif;background:#F8FBFE;color:#15294B;font-size:20px;line-height:1.55}
a{color:inherit}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;padding:14px 48px;background:#fff;border-bottom:2px solid #D5DEE8}
.logo{display:flex;align-items:center;gap:12px;text-decoration:none;font-weight:800;font-size:26px}
.logo img{height:52px}
.hr{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
nav{display:flex;gap:6px;font-size:16px}
nav a{padding:6px 14px;border-radius:999px;border:2px solid #D5DEE8;text-decoration:none}
nav a.on{background:#15294B;color:#fff;border-color:#15294B}
.login{white-space:nowrap;font-size:17px;font-weight:700;text-decoration:none;padding:8px 18px;border-radius:10px;border:2px solid #15294B}
.top{position:relative;height:230px;overflow:hidden}
.top img{width:100%;height:100%;object-fit:cover;object-position:center 30%}
.top .sh{position:absolute;inset:0;background:rgba(21,41,75,.6)}
.top .t{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;padding:0 16px}
.top h1{margin:0;font-size:44px;font-weight:800;line-height:1.2}
.top p{margin:8px 0 0;font-size:23px}
h2.who{margin:34px 0 22px;font-size:36px;font-weight:800;text-align:center}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;max-width:1280px;margin:0 auto;padding:0 32px 44px}
.card{border-radius:24px;overflow:hidden;display:flex;flex-direction:column}
.card>img{width:100%;height:170px;object-fit:cover;object-position:center 30%}
.card .in{padding:20px 22px 22px;display:flex;flex-direction:column;gap:12px;flex:1}
.card h3{margin:0;font-size:30px;font-weight:800}
.card p{margin:0;font-size:19px;color:#3E4E63}
.go{margin-top:auto;display:flex;flex-direction:column;gap:9px}
.b{display:block;text-align:center;text-decoration:none;font-weight:700;font-size:19px;padding:12px 14px;border-radius:12px;color:#fff}
.s{display:flex;gap:9px}
.s a{flex:1;text-align:center;text-decoration:none;font-weight:700;font-size:16px;padding:9px 6px;border-radius:12px;background:#fff;border:2px solid}
.k1{background:#E7F5E7;border:2px solid #B9DDB9}.k1 .b{background:#047A0F}.k1 .s a{border-color:#B9DDB9;color:#046B0D}
.k2{background:#F1EAFD;border:2px solid #D3C2F2}.k2 .b{background:#50009C}.k2 .s a{border-color:#D3C2F2;color:#50009C}
.k4>img{object-position:center 40%}
.k4{background:#FFF1E6;border:2px solid #F2B98A}.k4 .b{background:#C2540A}.k4 .s a{border-color:#F2B98A;color:#C2540A}
.tag{display:inline-block;font-size:14px;font-weight:700;padding:1px 10px;border-radius:999px;vertical-align:middle;background:#8A94A3;color:#fff}
.tag.new{background:#C2540A}
.law{text-align:center;font-size:15px;color:#6A5A4A;margin:-26px 16px 30px}
.cgband{background:#15294B;color:#fff;display:flex;flex-wrap:wrap;gap:26px;align-items:center;justify-content:center;padding:30px 24px}
.cgband img{width:120px;height:120px;object-fit:cover;border-radius:50%;border:4px solid #fff}
.cgband h2{margin:0 0 4px;font-size:28px;text-align:left}
.cgband p{margin:0 0 12px;color:#C9D6E6}
.langs2{display:flex;flex-wrap:wrap;gap:8px}
.langs2 a{background:#fff;color:#15294B;text-decoration:none;font-weight:700;font-size:17px;padding:7px 15px;border-radius:999px}
@media (max-width:980px){header{padding:10px 14px}.top{height:190px}.top h1{font-size:28px}.top p{font-size:18px}.cards{grid-template-columns:1fr;padding:0 12px 30px}h2.who{font-size:28px}.law{margin-top:-14px}}
"""

def foot(lang):
    p = os.path.join(ROOT, "index.html" if lang == "he" else f"{lang}/index.html")
    m = re.search(r"<!--o2o-foot-->.*?<!--/o2o-foot-->", open(p, encoding="utf-8").read(), re.S)
    return m.group(0) if m else ""

def page(lang):
    t = T[lang]; e = lambda s: html.escape(s, quote=False)
    up = "" if lang == "he" else "../"
    img = lambda k: f"{up}images/{IMG[k]}"
    nav = "".join(f'<a href="{up}{"" if l == "he" else l + "/"}index.html" lang="{l}"' + (' class="on"' if l == lang else "") + f">{n}</a>" for l, n in SITE_LANGS)
    al = lang if lang in ("he", "en", "ru", "ar") else "he"
    cg = "".join(f'<a href="{up}caregivers/{l}.html" lang="{l}">{n}</a>' for l, n in CG_LANGS)
    fam_font = '&family=Noto+Sans+Arabic:wght@400;600;700;800' if lang == "ar" else ''
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ONE2ONE CARE</title>
<link rel="icon" href="{img('logo')}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800{fam_font}&family=Noto+Sans+Devanagari:wght@600;700&family=Noto+Sans+Sinhala:wght@600;700&family=Noto+Sans+Thai:wght@600;700&display=swap" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;600;700;800{fam_font}&family=Noto+Sans+Devanagari:wght@600;700&family=Noto+Sans+Sinhala:wght@600;700&family=Noto+Sans+Thai:wght@600;700&display=swap"></noscript>
<style>{CSS}</style>
</head>
<body>
<header>
  <a class="logo" href="{up}index.html"><img src="{img('logo')}" alt="">ONE2ONE CARE</a>
  <div class="hr">
    <nav aria-label="{e(t['langLabel'])}">{nav}</nav>
    <a class="login" href="{APP}/login?lang={al}">{e(t['mgmt'])}</a>
  </div>
</header>

<div class="top">
  <img src="{img('hero')}" alt="">
  <div class="sh"></div>
  <div class="t"><h1>{e(t['h1'])}</h1><p>{e(t['sub'])}</p></div>
</div>

<h2 class="who">{e(t['who'])}</h2>
<div class="cards">
  <div class="card k1">
    <img src="{img('fam')}" alt="">
    <div class="in"><h3>{e(t['fam'])}</h3><p>{e(t['famP'])}</p>
      <div class="go"><a class="b" href="Path.html">{e(t['guide'])}</a>
        <div class="s"><a href="{APP}/login?lang={al}">{e(t['employ'])}</a></div></div></div>
  </div>
  <div class="card k2">
    <img src="{img('dis')}" alt="">
    <div class="in"><h3>{e(t['dis'])}</h3><p>{e(t['disP'])}</p>
      <div class="go"><a class="b" href="DPath.html">{e(t['guide'])}</a>
        <div class="s"><a href="{APP}/login?lang={al}">{e(t['employ'])}</a></div></div></div>
  </div>
  <div class="card k4">
    <img src="{img('match')}" alt="">
    <div class="in"><h3>{e(t['match'])} <span class="tag" id="mtag">{e(t['soon'])}</span></h3><p>{e(t['matchP'])}</p>
      <div class="go"><a class="b" href="{APP}/match/?lang={al}">{e(t['enter'])}</a></div></div></div>
  </div>
</div>
<p class="law">{e(t['law'])}</p>

<section class="cgband" dir="ltr" lang="en">
  <img src="{img('cg')}" alt="">
  <div>
    <h2>Caregivers – your rights, in your language</h2>
    <p>Choose your language:</p>
    <div class="langs2">{cg}</div>
  </div>
</section>

<script>
fetch("{APP}/_api/match-open").then(function(r){{return r.json()}}).then(function(j){{if(j&&j.open){{var m=document.getElementById("mtag");m.textContent={t['new']!r};m.className="tag new";}}}}).catch(function(){{}});
</script>
{foot(lang)}
</body>
</html>
"""

if __name__ == "__main__":
    out = {l: page(l) for l in T}  # build all first: foot() reads the current files
    for l, s in out.items():
        p = os.path.join(ROOT, "index.html" if l == "he" else f"{l}/index.html")
        open(p, "w", encoding="utf-8").write(s)
        print("wrote", p)
