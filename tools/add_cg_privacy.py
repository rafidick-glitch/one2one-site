#!/usr/bin/env python3
"""Adds the topic "Your personal information" (privacy notice for the caregiver, in her language) to every
caregivers/<lang>.html page, as the last topic. Idempotent – run again after tools/build_caregivers.py.
Owner 4.12.2026 (security item 11): a privacy notice to the worker in her language. Built 7.12.2026.
The page opens the topic automatically when the address ends with #privacy (link used by the payslip page)."""
import html, os, re

ROOT = os.path.join(os.path.dirname(__file__), "..", "public", "caregivers")
MAIL = "support@one2onecaregiver.com"
POLICY = "/privacy.html"

T = {
"en": ("Your personal information", [
  "Your employer (the family) uses ONE2ONE CARE to manage your employment: your salary, your payslips and your documents.",
  "What is kept: your name, passport number, date of birth, nationality, dates of entry and employment, bank account details, salary and payments, vacation and sick days, your payslips with your digital signature, your contract and documents your employer uploads (for example passport, visa, insurance policy).",
  "Your employer enters this information. ONE2ONE does not collect information about you from other places.",
  "Why: to calculate your salary and rights correctly, to give you a payslip in your language, and to keep the documents the law requires.",
  "Who can see it: only your employer, and ONE2ONE's technical team when this is needed to keep the system working. We do not sell your information or give it to others.",
  "Your passport number and bank details are stored encrypted. A payslip you signed stays in the system as a record and cannot be deleted.",
  "The information is kept while your employer uses ONE2ONE and for as long as the law requires wage records to be kept.",
  "If you use the search for a family: your profile and phone number are shown only to families that match you, and only if you agreed. You can hide your profile at any time.",
  "You may ask to see the information about you and to correct it: ask your employer, or write to " + MAIL + " (in English or in your language).",
  "The full privacy policy (in Hebrew): one2onecaregiver.com/privacy.html",
]),
"tl": ("Ang iyong personal na impormasyon", [
  "Ginagamit ng iyong employer (ang pamilya) ang ONE2ONE CARE para pamahalaan ang iyong trabaho: ang iyong sahod, mga payslip at mga dokumento.",
  "Ano ang itinatago: ang iyong pangalan, numero ng pasaporte, petsa ng kapanganakan, nasyonalidad, petsa ng pagpasok at ng trabaho, detalye ng bank account, sahod at mga bayad, mga araw ng bakasyon at pagkakasakit, ang iyong mga payslip na may digital na pirma mo, ang iyong kontrata at mga dokumentong ina-upload ng employer (halimbawa pasaporte, visa, insurance policy).",
  "Ang iyong employer ang naglalagay ng impormasyong ito. Hindi kumukuha ang ONE2ONE ng impormasyon tungkol sa iyo mula sa ibang lugar.",
  "Bakit: para tama ang pagkalkula ng iyong sahod at mga karapatan, para mabigyan ka ng payslip sa iyong wika, at para itago ang mga dokumentong hinihingi ng batas.",
  "Sino ang makakakita: ang iyong employer lamang, at ang technical team ng ONE2ONE kapag kailangan para gumana ang sistema. Hindi namin ibinebenta o ibinibigay sa iba ang iyong impormasyon.",
  "Naka-encrypt ang numero ng iyong pasaporte at ang detalye ng bangko. Ang payslip na pinirmahan mo ay nananatili sa sistema bilang rekord at hindi mabubura.",
  "Itinatago ang impormasyon habang ginagamit ng iyong employer ang ONE2ONE at hangga't hinihingi ng batas na itago ang mga rekord ng sahod.",
  "Kung ginagamit mo ang paghahanap ng pamilya: ang iyong profile at numero ng telepono ay ipinapakita lamang sa mga pamilyang tugma sa iyo, at kung pumayag ka lamang. Maaari mong itago ang iyong profile anumang oras.",
  "Maaari mong hilingin na makita at itama ang impormasyon tungkol sa iyo: magtanong sa iyong employer, o sumulat sa " + MAIL + " (sa English o sa iyong wika).",
  "Ang buong privacy policy (sa Hebrew): one2onecaregiver.com/privacy.html",
]),
"hi": ("आपकी निजी जानकारी", [
  "आपका नियोक्ता (परिवार) आपकी नौकरी संभालने के लिए ONE2ONE CARE का उपयोग करता है: आपका वेतन, आपकी वेतन पर्चियाँ और आपके दस्तावेज़।",
  "क्या रखा जाता है: आपका नाम, पासपोर्ट नंबर, जन्म तिथि, राष्ट्रीयता, प्रवेश और नौकरी की तारीखें, बैंक खाते का विवरण, वेतन और भुगतान, छुट्टी और बीमारी के दिन, आपके डिजिटल हस्ताक्षर वाली वेतन पर्चियाँ, आपका अनुबंध और नियोक्ता द्वारा अपलोड किए गए दस्तावेज़ (जैसे पासपोर्ट, वीज़ा, बीमा पॉलिसी)।",
  "यह जानकारी आपका नियोक्ता दर्ज करता है। ONE2ONE आपके बारे में किसी और जगह से जानकारी नहीं लेता।",
  "क्यों: आपके वेतन और अधिकारों की सही गणना के लिए, आपको आपकी भाषा में वेतन पर्ची देने के लिए, और कानून द्वारा ज़रूरी दस्तावेज़ रखने के लिए।",
  "कौन देख सकता है: केवल आपका नियोक्ता, और ज़रूरत पड़ने पर सिस्टम चलाने के लिए ONE2ONE की तकनीकी टीम। हम आपकी जानकारी न बेचते हैं, न दूसरों को देते हैं।",
  "आपका पासपोर्ट नंबर और बैंक विवरण एन्क्रिप्ट करके रखे जाते हैं। जिस वेतन पर्ची पर आपने हस्ताक्षर किए हैं, वह रिकॉर्ड के रूप में सिस्टम में रहती है और मिटाई नहीं जा सकती।",
  "जानकारी तब तक रखी जाती है जब तक आपका नियोक्ता ONE2ONE का उपयोग करता है, और जितने समय तक कानून वेतन रिकॉर्ड रखने की माँग करता है।",
  "अगर आप परिवार खोजने की सुविधा का उपयोग करती हैं: आपकी प्रोफ़ाइल और फ़ोन नंबर केवल आपसे मेल खाने वाले परिवारों को दिखाए जाते हैं, और केवल आपकी सहमति से। आप कभी भी अपनी प्रोफ़ाइल छिपा सकती हैं।",
  "आप अपनी जानकारी देखने और उसे ठीक करवाने के लिए कह सकती हैं: अपने नियोक्ता से पूछें, या " + MAIL + " पर लिखें (अंग्रेज़ी में या अपनी भाषा में)।",
  "पूरी गोपनीयता नीति (हिब्रू में): one2onecaregiver.com/privacy.html",
]),
"ne": ("तपाईंको व्यक्तिगत जानकारी", [
  "तपाईंको रोजगारदाता (परिवार) ले तपाईंको काम व्यवस्थापन गर्न ONE2ONE CARE प्रयोग गर्छ: तपाईंको तलब, तलब पर्चीहरू र कागजातहरू।",
  "के राखिन्छ: तपाईंको नाम, राहदानी नम्बर, जन्म मिति, राष्ट्रियता, प्रवेश र कामका मितिहरू, बैंक खाताको विवरण, तलब र भुक्तानी, बिदा र बिरामी बिदाका दिन, तपाईंको डिजिटल हस्ताक्षर भएका तलब पर्चीहरू, तपाईंको सम्झौता र रोजगारदाताले अपलोड गरेका कागजातहरू (जस्तै राहदानी, भिसा, बीमा पोलिसी)।",
  "यो जानकारी तपाईंको रोजगारदाताले राख्छ। ONE2ONE ले तपाईंबारे अन्य ठाउँबाट जानकारी लिँदैन।",
  "किन: तपाईंको तलब र अधिकार सही रूपमा गणना गर्न, तपाईंलाई तपाईंकै भाषामा तलब पर्ची दिन, र कानूनले माग गरेका कागजातहरू राख्न।",
  "कसले हेर्न सक्छ: तपाईंको रोजगारदाताले मात्र, र प्रणाली चलाउन आवश्यक परेमा ONE2ONE को प्राविधिक टोलीले। हामी तपाईंको जानकारी बेच्दैनौं र अरूलाई दिँदैनौं।",
  "तपाईंको राहदानी नम्बर र बैंक विवरण इन्क्रिप्ट गरेर राखिन्छ। तपाईंले हस्ताक्षर गरेको तलब पर्ची रेकर्डका रूपमा प्रणालीमा रहन्छ र मेटाउन सकिँदैन।",
  "तपाईंको रोजगारदाताले ONE2ONE प्रयोग गरुन्जेल र कानूनले तलबका रेकर्ड राख्न माग गरेसम्म जानकारी राखिन्छ।",
  "यदि तपाईं परिवार खोज्ने सुविधा प्रयोग गर्नुहुन्छ भने: तपाईंको प्रोफाइल र फोन नम्बर तपाईंसँग मेल खाने परिवारहरूलाई मात्र, र तपाईंको सहमतिमा मात्र देखाइन्छ। तपाईं जुनसुकै बेला आफ्नो प्रोफाइल लुकाउन सक्नुहुन्छ।",
  "तपाईं आफ्नो जानकारी हेर्न र सच्याउन माग गर्न सक्नुहुन्छ: आफ्नो रोजगारदातालाई सोध्नुहोस्, वा " + MAIL + " मा लेख्नुहोस् (अंग्रेजीमा वा आफ्नो भाषामा)।",
  "पूर्ण गोपनीयता नीति (हिब्रूमा): one2onecaregiver.com/privacy.html",
]),
"si": ("ඔබේ පුද්ගලික තොරතුරු", [
  "ඔබේ සේවා යෝජකයා (පවුල) ඔබේ රැකියාව කළමනාකරණය කිරීමට ONE2ONE CARE භාවිතා කරයි: ඔබේ වැටුප, වැටුප් පත්‍රිකා සහ ලේඛන.",
  "තබා ගන්නා දේ: ඔබේ නම, ගමන් බලපත්‍ර අංකය, උපන් දිනය, ජාතිකත්වය, ඇතුළු වූ දිනය සහ රැකියා දින, බැංකු ගිණුම් විස්තර, වැටුප සහ ගෙවීම්, නිවාඩු සහ අසනීප නිවාඩු දින, ඔබේ ඩිජිටල් අත්සන සහිත වැටුප් පත්‍රිකා, ඔබේ ගිවිසුම සහ සේවා යෝජකයා උඩුගත කරන ලේඛන (උදාහරණයක් ලෙස ගමන් බලපත්‍රය, වීසා, රක්ෂණ ඔප්පුව).",
  "මෙම තොරතුරු ඇතුළත් කරන්නේ ඔබේ සේවා යෝජකයාය. ONE2ONE වෙනත් තැන්වලින් ඔබ ගැන තොරතුරු එකතු නොකරයි.",
  "ඇයි: ඔබේ වැටුප සහ අයිතිවාසිකම් නිවැරදිව ගණනය කිරීමට, ඔබේ භාෂාවෙන් වැටුප් පත්‍රිකාවක් ලබා දීමට, සහ නීතියෙන් අවශ්‍ය ලේඛන තබා ගැනීමට.",
  "දැකිය හැක්කේ කාටද: ඔබේ සේවා යෝජකයාට පමණක්, සහ පද්ධතිය ක්‍රියාත්මක කිරීමට අවශ්‍ය විට ONE2ONE තාක්ෂණික කණ්ඩායමට. අපි ඔබේ තොරතුරු විකුණන්නේවත් අන් අයට දෙන්නේවත් නැත.",
  "ඔබේ ගමන් බලපත්‍ර අංකය සහ බැංකු විස්තර සංකේතනය කර තබා ඇත. ඔබ අත්සන් කළ වැටුප් පත්‍රිකාවක් වාර්තාවක් ලෙස පද්ධතියේ ඉතිරි වන අතර එය මැකිය නොහැක.",
  "ඔබේ සේවා යෝජකයා ONE2ONE භාවිතා කරන තාක් කල් සහ නීතිය වැටුප් වාර්තා තබා ගැනීමට අවශ්‍ය කරන තාක් කල් තොරතුරු තබා ගනී.",
  "ඔබ පවුලක් සෙවීමේ පහසුකම භාවිතා කරන්නේ නම්: ඔබේ පැතිකඩ සහ දුරකථන අංකය පෙන්වන්නේ ඔබට ගැලපෙන පවුල්වලට පමණක්, ඔබ එකඟ වූයේ නම් පමණි. ඔබට ඕනෑම වේලාවක ඔබේ පැතිකඩ සැඟවිය හැක.",
  "ඔබ ගැන ඇති තොරතුරු බැලීමට සහ නිවැරදි කිරීමට ඔබට ඉල්ලා සිටිය හැක: ඔබේ සේවා යෝජකයාගෙන් අසන්න, නැතහොත් " + MAIL + " වෙත ලියන්න (ඉංග්‍රීසියෙන් හෝ ඔබේ භාෂාවෙන්).",
  "සම්පූර්ණ පෞද්ගලිකත්ව ප්‍රතිපත්තිය (හීබ්‍රු භාෂාවෙන්): one2onecaregiver.com/privacy.html",
]),
"th": ("ข้อมูลส่วนตัวของคุณ", [
  "นายจ้างของคุณ (ครอบครัว) ใช้ ONE2ONE CARE เพื่อจัดการการจ้างงานของคุณ: เงินเดือน สลิปเงินเดือน และเอกสารของคุณ",
  "ข้อมูลที่เก็บไว้: ชื่อ หมายเลขหนังสือเดินทาง วันเกิด สัญชาติ วันที่เข้าประเทศและวันที่เริ่มงาน รายละเอียดบัญชีธนาคาร เงินเดือนและการจ่ายเงิน วันลาพักร้อนและวันลาป่วย สลิปเงินเดือนพร้อมลายเซ็นดิจิทัลของคุณ สัญญาจ้าง และเอกสารที่นายจ้างอัปโหลด (เช่น หนังสือเดินทาง วีซ่า กรมธรรม์ประกัน)",
  "นายจ้างของคุณเป็นผู้กรอกข้อมูลนี้ ONE2ONE ไม่เก็บข้อมูลเกี่ยวกับคุณจากแหล่งอื่น",
  "เพื่ออะไร: เพื่อคำนวณเงินเดือนและสิทธิของคุณอย่างถูกต้อง เพื่อให้สลิปเงินเดือนเป็นภาษาของคุณ และเพื่อเก็บเอกสารที่กฎหมายกำหนด",
  "ใครเห็นได้: เฉพาะนายจ้างของคุณ และทีมเทคนิคของ ONE2ONE เมื่อจำเป็นเพื่อให้ระบบทำงาน เราไม่ขายข้อมูลของคุณและไม่ให้ผู้อื่น",
  "หมายเลขหนังสือเดินทางและรายละเอียดธนาคารของคุณถูกเก็บแบบเข้ารหัส สลิปเงินเดือนที่คุณเซ็นแล้วจะอยู่ในระบบเป็นหลักฐานและลบไม่ได้",
  "ข้อมูลจะถูกเก็บไว้ตราบที่นายจ้างของคุณใช้ ONE2ONE และนานเท่าที่กฎหมายกำหนดให้เก็บบันทึกค่าจ้าง",
  "หากคุณใช้การค้นหาครอบครัว: โปรไฟล์และหมายเลขโทรศัพท์ของคุณจะแสดงเฉพาะกับครอบครัวที่ตรงกับคุณ และเฉพาะเมื่อคุณยินยอม คุณซ่อนโปรไฟล์ได้ทุกเมื่อ",
  "คุณขอดูและขอแก้ไขข้อมูลเกี่ยวกับตัวคุณได้: สอบถามนายจ้าง หรือเขียนถึง " + MAIL + " (เป็นภาษาอังกฤษหรือภาษาของคุณ)",
  "นโยบายความเป็นส่วนตัวฉบับเต็ม (ภาษาฮีบรู): one2onecaregiver.com/privacy.html",
]),
"ro": ("Informațiile tale personale", [
  "Angajatorul tău (familia) folosește ONE2ONE CARE pentru a-ți administra angajarea: salariul, fluturașii de salariu și documentele tale.",
  "Ce se păstrează: numele, numărul pașaportului, data nașterii, cetățenia, datele de intrare și de angajare, datele contului bancar, salariul și plățile, zilele de concediu și de boală, fluturașii cu semnătura ta digitală, contractul și documentele încărcate de angajator (de exemplu pașaport, viză, poliță de asigurare).",
  "Aceste informații sunt introduse de angajatorul tău. ONE2ONE nu adună informații despre tine din alte surse.",
  "De ce: pentru a calcula corect salariul și drepturile tale, pentru a-ți da fluturașul în limba ta și pentru a păstra documentele cerute de lege.",
  "Cine le poate vedea: doar angajatorul tău și echipa tehnică ONE2ONE, când este nevoie pentru funcționarea sistemului. Nu vindem informațiile tale și nu le dăm altora.",
  "Numărul pașaportului și datele bancare sunt păstrate criptat. Un fluturaș pe care l-ai semnat rămâne în sistem ca dovadă și nu poate fi șters.",
  "Informațiile se păstrează cât timp angajatorul tău folosește ONE2ONE și atât timp cât legea cere păstrarea evidențelor salariale.",
  "Dacă folosești căutarea unei familii: profilul și numărul tău de telefon sunt arătate doar familiilor potrivite, și doar dacă ai fost de acord. Îți poți ascunde profilul oricând.",
  "Poți cere să vezi informațiile despre tine și să le corectezi: întreabă-ți angajatorul sau scrie la " + MAIL + " (în engleză sau în limba ta).",
  "Politica de confidențialitate completă (în ebraică): one2onecaregiver.com/privacy.html",
]),
"ru": ("Ваши личные данные", [
  "Ваш работодатель (семья) использует ONE2ONE CARE для ведения вашей работы: зарплаты, расчётных листов и документов.",
  "Что хранится: ваше имя, номер паспорта, дата рождения, гражданство, даты въезда и начала работы, банковские реквизиты, зарплата и выплаты, дни отпуска и болезни, расчётные листы с вашей цифровой подписью, ваш договор и документы, которые загружает работодатель (например, паспорт, виза, страховой полис).",
  "Эти данные вносит ваш работодатель. ONE2ONE не собирает сведения о вас из других источников.",
  "Зачем: чтобы правильно рассчитывать вашу зарплату и права, выдавать вам расчётный лист на вашем языке и хранить документы, которые требует закон.",
  "Кто их видит: только ваш работодатель и техническая команда ONE2ONE, когда это нужно для работы системы. Мы не продаём ваши данные и не передаём их другим.",
  "Номер паспорта и банковские реквизиты хранятся в зашифрованном виде. Подписанный вами расчётный лист остаётся в системе как документ и не может быть удалён.",
  "Данные хранятся, пока ваш работодатель пользуется ONE2ONE, и столько, сколько закон требует хранить записи о зарплате.",
  "Если вы пользуетесь поиском семьи: ваш профиль и номер телефона видят только подходящие вам семьи и только с вашего согласия. Вы можете скрыть профиль в любой момент.",
  "Вы можете попросить показать и исправить данные о вас: обратитесь к работодателю или напишите на " + MAIL + " (на английском или на вашем языке).",
  "Полная политика конфиденциальности (на иврите): one2onecaregiver.com/privacy.html",
]),
}

START, END = "<!--o2o-privacy-->", "<!--/o2o-privacy-->"
OPEN_JS = "<script>if(location.hash==='#privacy'){var d=document.getElementById('privacy');if(d){d.open=true;setTimeout(function(){d.scrollIntoView()},50)}}</script>"

def block(lang):
    title, items = T[lang]
    lis = []
    for x in items:
        e = html.escape(x)
        e = e.replace(MAIL, f'<a href="mailto:{MAIL}" style="font-weight:700;color:var(--c)">{MAIL}</a>')
        e = e.replace("one2onecaregiver.com/privacy.html", f'<a href="{POLICY}" style="color:var(--c)">one2onecaregiver.com/privacy.html</a>')
        lis.append(f"<li>{e}</li>")
    return f'{START}<details id="privacy"><summary><span class="ic">🔒</span>{html.escape(title)}</summary><ul>{"".join(lis)}</ul></details>{OPEN_JS}{END}'

for lang in T:
    p = os.path.join(ROOT, lang + ".html")
    s = open(p, encoding="utf-8").read()
    s = re.sub(re.escape(START) + ".*?" + re.escape(END), "", s, flags=re.S)
    i = s.rfind("</details>")
    if i < 0:
        raise SystemExit("no topics in " + p)
    i += len("</details>")
    s = s[:i] + "\n" + block(lang) + s[i:]
    open(p, "w", encoding="utf-8").write(s)
    print("updated", p)
