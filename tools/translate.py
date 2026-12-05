"""Builds /en, /ru, /ar versions of the opening screen and home page from the Hebrew pages."""
import os, re, sys

SRC = sys.argv[1]
H = {
 "index_h1": "כשמבינים את התהליך, הכול הרבה יותר קל",
 "index_p": "מלווים אתכם צעד אחר צעד, ברגישות ובמסגרת החוק.",
 "start": "מתחילים כאן",
 "home_title": "ONE2ONE CARE עמוד הבית",
 "qa": "שאלות ותשובות",
 "login": "כניסה למערכת הניהול",
 "eyebrow": "המדריך המלא להעסקת מטפל/ת",
 "home_p": "מלווים אתכם צעד אחר צעד, ברגישות ובמסגרת החוק: מהרגע שיקירכם כבר מתקשים לתפקד לבד, ועד ניהול ההעסקה של המטפל/ת.",
 "who": "מי אתם?",
 "choose": "בחרו את הדרך שמתאימה לכם",
 "c1": "משפחה של מבוגר/ת",
 "c1p": "היקר/ה לכם כבר מתקשה לתפקד לבד? כך מקבלים היתר ומוצאים מטפל/ת.",
 "enter": "כניסה לאזור שלי",
 "c2": "אדם עם מוגבלות",
 "c2p": "הזכויות, הבדיקות והאישורים, בהתאם לגיל ולסוג המוגבלות.",
 "c3": "מטפל/ת",
 "c3p": "הזכויות, החובות וההליכים שלכם, בשפה שלכם.",
 "enter_cg": "כניסה לאזור שלי · Enter",
 "foot": "התוכן כללי ואינו ייעוץ משפטי. כל פרט חוקי מקושר למקור הרשמי. התמונות באתר נוצרו בבינה מלאכותית.",
}
T = {
 "en": {
  "index_h1": "When you understand the process, everything is much easier",
  "index_p": "We guide you step by step, with sensitivity and within the law.",
  "start": "Start here",
  "home_title": "ONE2ONE CARE Home",
  "qa": "Questions & Answers",
  "login": "Management system login",
  "eyebrow": "The complete guide to employing a caregiver",
  "home_p": "We guide you step by step, with sensitivity and within the law: from the moment your loved one is already struggling to cope alone, to managing the caregiver's employment.",
  "who": "Who are you?",
  "choose": "Choose the path that suits you",
  "c1": "Family of an older person",
  "c1p": "Is your loved one already struggling to cope alone? Here is how to get a permit and find a caregiver.",
  "enter": "Enter my area",
  "c2": "Person with a disability",
  "c2p": "Rights, assessments and approvals, by age and type of disability.",
  "c3": "Caregiver",
  "c3p": "Your rights, duties and procedures, in your language.",
  "enter_cg": "Enter my area",
  "foot": "The content is general and is not legal advice. Every legal detail links to its official source. The images on this site were created with AI.",
 },
 "ru": {
  "index_h1": "Когда понимаешь процесс, всё становится намного проще",
  "index_p": "Мы сопровождаем вас шаг за шагом — бережно и в рамках закона.",
  "start": "Начать здесь",
  "home_title": "ONE2ONE CARE — главная",
  "qa": "Вопросы и ответы",
  "login": "Вход в систему управления",
  "eyebrow": "Полное руководство по найму сиделки",
  "home_p": "Мы сопровождаем вас шаг за шагом, бережно и в рамках закона: с момента, когда вашему близкому уже трудно справляться самому, и до управления трудоустройством сиделки.",
  "who": "Кто вы?",
  "choose": "Выберите подходящий вам путь",
  "c1": "Семья пожилого человека",
  "c1p": "Вашему близкому уже трудно справляться самому? Как получить разрешение и найти сиделку.",
  "enter": "Войти в мой раздел",
  "c2": "Человек с ограниченными возможностями",
  "c2p": "Права, проверки и разрешения — в зависимости от возраста и вида ограничений.",
  "c3": "Сиделка",
  "c3p": "Ваши права, обязанности и процедуры — на вашем языке.",
  "enter_cg": "Войти в мой раздел",
  "foot": "Материалы носят общий характер и не являются юридической консультацией. Каждая правовая деталь связана с официальным источником. Изображения на сайте созданы с помощью ИИ.",
 },
 "ar": {
  "index_h1": "عندما تفهمون المسار، يصبح كل شيء أسهل بكثير",
  "index_p": "نرافقكم خطوة بخطوة، بحساسية وضمن إطار القانون.",
  "start": "ابدأوا من هنا",
  "home_title": "ONE2ONE CARE – الصفحة الرئيسية",
  "qa": "أسئلة وأجوبة",
  "login": "الدخول إلى نظام الإدارة",
  "eyebrow": "الدليل الشامل لتشغيل مقدّم/ة رعاية",
  "home_p": "نرافقكم خطوة بخطوة، بحساسية وضمن إطار القانون: من اللحظة التي يجد فيها عزيزكم صعوبة في تدبير أموره وحده، وحتى إدارة تشغيل مقدّم/ة الرعاية.",
  "who": "من أنتم؟",
  "choose": "اختاروا المسار المناسب لكم",
  "c1": "عائلة شخص كبير في السن",
  "c1p": "هل يجد عزيزكم صعوبة في تدبير أموره وحده؟ هكذا تحصلون على تصريح وتجدون مقدّم/ة رعاية.",
  "enter": "الدخول إلى قسمي",
  "c2": "شخص ذو إعاقة",
  "c2p": "الحقوق والفحوصات والتصاريح، بحسب العمر ونوع الإعاقة.",
  "c3": "مقدّم/ة رعاية",
  "c3p": "حقوقكم وواجباتكم والإجراءات، بلغتكم.",
  "enter_cg": "الدخول إلى قسمي",
  "foot": "المحتوى عام ولا يُعدّ استشارة قانونية. كل تفصيل قانوني مرتبط بمصدره الرسمي. الصور في الموقع أُنشئت بالذكاء الاصطناعي.",
 },
}
DIR = {"en": "ltr", "ru": "ltr", "ar": "rtl"}
LANG_ROW_HE_INDEX = '<a href="#" class="cur">עברית</a><a href="#">English</a><a href="#">Русский</a><a href="#">العربية</a>'
LANG_ROW_HE_HOME = '<a class="on" href="#">עברית</a><a href="#">English</a><a href="#">Русский</a><a href="#">العربية</a>'

def row(page, cur, cls):
    items = [("he", "עברית"), ("en", "English"), ("ru", "Русский"), ("ar", "العربية")]
    out = []
    for code, label in items:
        if cur == "he":
            href = page if code == "he" else f"{code}/{page}"
        else:
            href = f"../{page}" if code == "he" else (page if code == cur else f"../{code}/{page}")
        c = f' class="{cls}"' if code == cur else ""
        out.append(f'<a href="{href}"{c} lang="{code}">{label}</a>')
    return "".join(out)

def build(page, lang):
    s = open(os.path.join(SRC, page), encoding="utf-8").read()
    t = T[lang]
    s = s.replace('lang="he" dir="rtl"', f'lang="{lang}" dir="{DIR[lang]}"', 1)
    if DIR[lang] == "ltr":
        s = s.replace("direction:rtl", "direction:ltr")
    he_row = LANG_ROW_HE_INDEX if page == "index.html" else LANG_ROW_HE_HOME
    assert he_row in s, (page, "lang row")
    s = s.replace(he_row, row(page, lang, "cur" if page == "index.html" else "on"))
    keys = ["index_h1", "index_p", "start"] if page == "index.html" else ["home_title", "index_h1", "qa", "login", "eyebrow", "home_p", "who", "choose", "c1p", "c1", "c2p", "c2", "c3p", "enter_cg", "enter", "foot", "start"]
    for k in keys:
        if k == "c3":
            continue
        if H[k] in s:
            s = s.replace(H[k], t[k])
    s = s.replace("<h3>מטפל/ת</h3>", f"<h3>{t['c3']}</h3>")
    if page == "index.html":
        s = s.replace(H["index_h1"], t["index_h1"])
    # paths: images and Hebrew-only pages live one level up
    s = s.replace('src="images/', 'src="../images/').replace('href="images/', 'href="../images/')
    for p in ["Path.html", "soon.html"]:
        s = s.replace(f'href="{p}"', f'href="../{p}"')
    left = [w for w in re.findall(r">([^<>]*[֐-׿][^<>]*)<", re.sub(r"<style.*?</style>|<script.*?</script>", "", s, flags=re.S))]
    return s, left

for lang in T:
    os.makedirs(os.path.join(SRC, lang), exist_ok=True)
    for page in ["index.html", "home.html"]:
        s, left = build(page, lang)
        open(os.path.join(SRC, lang, page), "w", encoding="utf-8").write(s)
        if left:
            print(lang, page, "Hebrew left:", left)

# Hebrew pages: make the language buttons real links
for page in ["index.html", "home.html"]:
    p = os.path.join(SRC, page)
    s = open(p, encoding="utf-8").read()
    he_row = LANG_ROW_HE_INDEX if page == "index.html" else LANG_ROW_HE_HOME
    if he_row in s:
        s = s.replace(he_row, row(page, "he", "cur" if page == "index.html" else "on"))
        open(p, "w", encoding="utf-8").write(s)
print("done")
