<p align="center"><img src="images/icon.png" width="112" alt="أيقونة Omega Theme: حرف أوميغا زجاجي فوق طيّات ضوء أزرق"></p>
<h1 align="center">Omega Theme</h1>
<p align="center" dir="rtl">ثيمات زجاجية لبرنامج <a href="https://github.com/stablyai/orca">Orca</a>، داكنة وفاتحة.</p>
<p align="center"><a href="README.md">English</a> · <b>العربية</b></p>

![نافذتان من Orca: ثيم Omega Dark Aurora أمام Omega Light Aurora فوق طيّات ضوء أزرق](images/cover.jpg)

<div dir="rtl">

طيّات من الضوء الأزرق خلف الطرفية ومحادثات الوكلاء، وبقية النافذة هادئة بلون ثابت. إضافة واحدة تجمع ألوان البرنامج وألوان الطرفية وأيقونات الملفات.

## المحتويات

| الجزء | الاسم | الشكل |
| --- | --- | --- |
| ثيم البرنامج | **Omega Dark Aurora** | زجاج رمادي داكن فوق ضوء أزرق عميق |
| ثيم البرنامج | **Omega Light Aurora** | زجاج أبيض فوق نسخة فاتحة من الضوء نفسه |
| ثيم البرنامج | **Omega Dark** و**Omega Light** | الألوان نفسها بلا صورة خلفية |
| ألوان الطرفية | **Omega Dark** و**Omega Light** | لوحة من 16 لونًا لكل وضع |
| أيقونات الملفات | **Omega Files** | 64 أيقونة للملفات والمجلدات |

## التثبيت

تحتاج إلى Orca 1.4.253 أو أحدث.

1. افتح من داخل البرنامج <b dir="ltr">Settings → Plugins → Add plugin → From a Git URL…</b>
2. الصق `https://github.com/Hamntood/Omega-Theme` ثم اضغط **Install**.
3. اضغط **Use** في صفحة الإضافة. يطبّق هذا الزر الثيمين الداكن والفاتح وألوان الطرفية والأيقونات معًا.

يُغني هذا الأمر عن الخطوتين 1 و2:

```sh
orca plugin install Hamntood/Omega-Theme
```

لاختيار كل جزء بنفسك، افتح <b dir="ltr">Settings → Appearance</b>.

## تشغيل الزجاج

يعرض Orca الطرفية والمحادثات بخلفية معتمة إلى أن تخفض إعدادًا واحدًا:

1. افتح <b dir="ltr">Settings → Appearance → Terminal themes → Advanced → Window</b>.
2. اضبط **Background opacity** على `0.8`.

في Windows، فعّل أيضًا **Transparency effects** من <b dir="ltr">Settings → Personalization → Colors</b>. ما دام هذا الخيار متوقفًا، يخفي Orca الصورة ويعرض ألوانًا ثابتة.

عند القيمة `0.8` يبقى تباين النص الأساسي أعلى من 9:1، حتى فوق أصعب جزء من الصورة. القيم الأقل تُظهر ضوءًا أكثر، وتجعل قراءة النص الرمادي الصغير أصعب.

## صور

| الداكن | الفاتح |
| --- | --- |
| ![محادثة وشجرة ملفات في ثيم Omega Dark Aurora](images/shot-chat-dark.jpg) | ![محادثة وشجرة ملفات في ثيم Omega Light Aurora](images/shot-chat-light.jpg) |
| ![سجل Git وفروقات واختبارات بألوان طرفية Omega Dark](images/shot-terminal-dark.jpg) | ![سجل Git وفروقات واختبارات بألوان طرفية Omega Light](images/shot-terminal-light.jpg) |

المشروع والمحادثة في هذه الصور للعرض فقط.

## الألوان الأساسية

| | الداكن | الفاتح |
| --- | --- | --- |
| الخلفية | <span dir="ltr">`#111217`</span> | <span dir="ltr">`#ffffff`</span> |
| الأشرطة الجانبية والتبويبات | <span dir="ltr">`#1b1c20`</span> | <span dir="ltr">`#f1f2f7`</span> |
| النص | <span dir="ltr">`#f5f5f7`</span> | <span dir="ltr">`#1d1d1f`</span> |
| اللون الأساسي | <span dir="ltr">`#0071e3`</span> | <span dir="ltr">`#0071e3`</span> |
| الروابط | <span dir="ltr">`#62b2ff`</span> | <span dir="ltr">`#0066cc`</span> |
| المضاف | <span dir="ltr">`#30d158`</span> | <span dir="ltr">`#1f7a35`</span> |
| المحذوف | <span dir="ltr">`#ff5e57`</span> | <span dir="ltr">`#c9252d`</span> |

## معلومات مفيدة

- يظهر الزجاج في الطرفية ومحادثات الوكلاء. يُبقي Orca الأشرطة الجانبية ومحرر الأكواد بلون ثابت.
- إذا كنت تستخدم <b dir="ltr">Window material → Acrylic blur</b> في Windows، فاختر **Omega Dark** أو **Omega Light**، لأن الصورة الخلفية تغطي هذا التأثير.
- اختُبر الثيم على Windows 11 مع Orca 1.4.322، ولم يُختبر بعد على macOS أو Linux.

## التعديل

تُنشأ الألوان والأيقونات والصور بسكربتات Python. عدّل السكربت ثم شغّله وتحقق من النتيجة:

```sh
python tools/build.py     # app colors, terminal colors and orca-plugin.json
python tools/icons.py     # file icons
python tools/aurora.py    # background pictures (needs numpy, scipy and Pillow)
orca plugin validate .
```

ملف `tools/icon.svg` هو مصدر أيقونة الإضافة.

## الرخصة

الثيم متاح برخصة [MIT](LICENSE). هذا مشروع مستقل، ولم تصنعه أو تعتمده Orca ولا أي شركة تظهر أنواع ملفاتها في الأيقونات.

</div>
