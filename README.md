<div align="center">

<img src="assets/icons/icon-192.png" width="96" height="96" alt="VazheGo logo"/>

# واژه‌گو | VazheGo

**اولین تله‌پرامپتر فارسیِ رایگان و آفلاین**
*از متن، تا اجرای بی‌نقص — From script to flawless delivery*

[![Website](https://img.shields.io/badge/website-vazhego.github.io-2DD4BF?style=flat-square)](https://vazhego.github.io)
[![Release](https://img.shields.io/badge/release-v1.2.0-blue?style=flat-square)](https://github.com/VazheGo/vazhego.github.io/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-ff69b4?style=flat-square)](https://github.com/VazheGo/vazhego.github.io/pulls)
[![PWA](https://img.shields.io/badge/PWA-installable-5A0FC8?style=flat-square)](https://vazhego.github.io)
[![Offline](https://img.shields.io/badge/offline-100%25-22c55e?style=flat-square)](https://vazhego.github.io)

[سایت زنده 🌐](https://vazhego.github.io) · [تله‌پرامپتر 🎬](https://vazhego.github.io/online-teleprompter) · [کاربرد 🎯](https://vazhego.github.io/use-cases) · [امکانات ✨](https://vazhego.github.io/features) · [پرسش‌ها ❓](https://vazhego.github.io/faq) · [دریافت ⬇️](https://vazhego.github.io/downloads) · [English](https://vazhego.github.io/en)

**فارسی/RTL 💚 · آفلاین کامل ⚡ · بدون حساب 🔒 · متن‌باز 🧩**

</div>

---

## واژه‌گو چیست؟

واژه‌گو (**اولین تله‌پرامپتر فارسیِ رایگان و آفلاین**) یک وب‌اپ متن‌باز است که متن شما را جلوی دوربین اجرا می‌کند: متن را می‌نویسید، نمایش را تنظیم می‌کنید و با اسکرول روان، بی‌نقص اجرا می‌کنید — بدون حافظه‌خوانی، بدون قطع‌وصلِ متن.

ساخته‌شده با ❤️ برای ایران و فارسی‌زبان‌های جهان — جایی که بقیهٔ ابزارها RTL را ناقص رندر می‌کنند یا متن شما را به ابر می‌برند، واژه‌گو فارسی‌اول، آفلاین‌پسند و حرمت‌گذار به حریم خصوصی است.

## ✨ امکانات کلیدی

| | |
|---|---|
| 🌊 **اسکرول روان** | موتور rAF + transform؛ ۱۰ سطح سرعت با تغییر حین اجرا، حالت زمان‌بندی‌شده و درگ دستی |
| 🇮🇷 **فارسیِ درست** | RTL کامل، حفظ نیم‌فاصله (U+200C)، اعداد فارسی، نرمال‌سازی ي/ك و Bidi درستِ متن ترکیبی |
| ⚡ **آفلاین واقعی** | PWA کامل با Service Worker — بعد از اولین بازدید، بدون اینترنت کار می‌کند |
| 🎭 **کنترل کامل** | مکث با لمس، پرش پاراگراف، آینه برای شیشهٔ تله‌پرامپتر، تمام‌صفحه و میان‌برهای کیبورد |
| 🔒 **حریم خصوصی** | بدون حساب، بدون آنالیتیکس، بدون سرور — متن فقط در مرورگر خودتان می‌ماند |
| 🌗 **دارک مود** | روشن/تاریک با تشخیص خودکار تم سیستم‌عامل |
| 🌍 **دوزبانه** | رابط کامل فارسی و انگلیسی با hreflang و URLهای جدا |

## 🚀 شروع سریع

**استفاده (بدون نصب):** مستقیم به [vazhego.github.io/online-teleprompter](https://vazhego.github.io/online-teleprompter) بروید — همین حالا کار می‌کند.

**اجرای پروژه به‌صورت محلی:**

```bash
git clone https://github.com/VazheGo/vazhego.github.io.git
cd vazhego.github.io
python3 tools/build_site.py          # بیلد کامل به _site/
python3 -m http.server 8000 -d _site # پیش‌نمایش: http://localhost:8000
```

**نصب به‌عنوان اپ:** واژه‌گو PWA است — روی اندروید/کروم «Add to Home Screen»، روی iOS سافری Share → Add to Home Screen.

## 📁 ساختار پروژه

```
├── _site/               # خروجی بیلد (مستقیم روی GitHub Pages سرو می‌شود)
├── assets/
│   ├── css/main.css     # استایل کامل (روشن/تاریک، ریسپانسیو)
│   ├── js/prompter.js   # موتور اجرا: rAF، مکث، آینه، کیبورد
│   ├── js/site.js       # تم، منو، زبان
│   ├── js/sw.js         # Service Worker (precache + آفلاین)
│   └── icons/           # لوگو و آیکون‌های PWA/OG (تولید tools/gen_brand.py)
├── apps/
│   ├── desktop/         # اپ دسکتاپ Electron — Win/Mac/Linux + electron-builder
│   │   ├── main.js      # پنجره + منوی فارسی + بارگذاری محتوای آفلاین
│   │   └── package.json # nsis/portable · dmg x64+arm64 · AppImage/deb/rpm/snap
│   ├── store-listing/   # متن‌های لیستینگ: Google Play / Cafe Bazaar / App Store
│   ├── store-assets/    # اسکرین‌شات‌ها + feature graphic
│   └── SUBMISSION-GUIDE.md
├── .github/workflows/   # بیلدهای استاندارد GitHub
│   ├── desktop-release.yml  # ۳ سیستم‌عامل: exe/dmg/AppImage → Release
│   ├── mobile-android.yml   # بیلد APK اندروید (Capacitor)
│   └── site-deploy.yml      # دیپلوی سایت به Pages
├── tools/
│   ├── build_site.py    # تولیدکنندهٔ سایت استاتیک دوزبانه + سئو
│   ├── gen_brand.py     # تولید لوگو/آیکون‌ها/og-image
│   ├── test_site.py     # ۵۲ چک عملکردی
│   ├── test_v12.py      # ۲۰ چک ویژگی‌های v1.2
│   ├── test_pwa.py     # ۸ چک SW/آفلاین
│   ├── test_responsive.py # ۱۲ صفحه × ۶ سایز
│   └── test_live.py     # ۱۱ چک روی دامنهٔ زنده
├── deploy.sh            # انتشار یک‌فرمانی (repo + Pages + Release)
├── CHANGELOG.md         # تاریخچهٔ نسخه‌ها
└── README.md            # همین فایل
```

## 🧪 تست‌ها (۱۰۰+ چک خودکار — همهٔ سبز)

| مجموعه | چک‌ها | پوشش |
|---|---|---|
| `test_site.py` | 52 | رندر fa/en، دارک مود، موتور اسکرول، سئو/متادیتا |
| `test_v12.py` | 20 | هیرو جدید، شعار، فوتر، اینفوگرافیک، JSON-LD |
| `test_pwa.py` | 8 | Service Worker، آفلاین، manifest |
| `test_responsive.py` | 12×6 | همهٔ صفحات در ۳۲۰→۱۲۸۰ پیکسل |
| `test_live.py` | 11 | تأیید روی دامنهٔ پروڈاکشن |

```bash
python3 tools/test_site.py && python3 tools/test_v12.py && python3 tools/test_pwa.py && python3 tools/test_responsive.py
```

## 🤝 مشارکت

مشارکت‌ها با آغوش باز پذیرفته می‌شوند! از [Issues](https://github.com/VazheGo/vazhego.github.io/issues) برای گزارش باگ و پیشنهاد قابلیت، و Pull Request برای کد استفاده کنید. برای شروع، نقشهٔ راه را در [features](https://vazhego.github.io/features) ببینید.

## 🗺 نقشهٔ راه

- [x] تله‌پرامپتر وب دوزبانه + دارک مود
- [x] PWA نصب‌شدنی + آفلاین کامل
- [x] ریسپانسیو کامل موبایل/تبلت
- [x] بسته‌بندی اپ اندروید/iOS + مواد سه فروشگاه
- [x] اپ دسکتاپ Electron (Win/Mac/Linux) + workflowهای بیلد استاندارد GitHub
- [ ] حساب اختیاری + همگام‌سازی
- [ ] کنترل از راه دور با دستگاه دوم (QR)
- [ ] دنبال‌کردن گفتار فارسی (Voice-Following)
- [ ] زیرنویس خودکار فارسی

## 📄 مجوز

- کد: [MIT](LICENSE)
- فونت وزیرمتن: SIL OFL 1.1
- لوگو و برند: © واژه‌گو — استفاده با ارجاع آزاد است

---

<div align="center">

**ساخته شده با ❤️ برای ایران توسط [امیر متفکر](https://amirmotefaker.ir)**

«از متن، تا اجرای بی‌نقص»

</div>
