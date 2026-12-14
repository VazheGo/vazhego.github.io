<div dir="rtl" align="center">

# واژه‌گو | VazheGo

**تله‌پرامپتر فارسی رایگان و متن‌باز برای اجرای متن جلوی دوربین**

[![VazheGo](assets/icons/icon-192.png)](https://vazhego.github.io)

جلوی دوربین، روان و حرفه‌ای صحبت کن.

[🇮🇷 فارسی](https://vazhego.github.io/) | [🇬🇧 English](https://vazhego.github.io/en)

[![Release](https://img.shields.io/badge/release-v1.0.0-14B8A6.svg)](CHANGELOG.md) [![License: MIT](https://img.shields.io/badge/license-MIT-0E1F33.svg)](LICENSE) [![Pages](https://img.shields.io/badge/ GitHub-Pages-181717.svg?logo=github)](https://vazhego.github.io)

</div>

---

<div dir="rtl">

## واژه‌گو چیست؟

واژه‌گو یک **تله‌پرامپتر (تلپرومپتر) آنلاین فارسی** است: متن را وارد می‌کنید، سرعت و ظاهر را تنظیم می‌کنید و جلوی دوربین با اسکرول روان اجرا می‌کنید. همه‌چیز **روی دستگاه خودتان** اجرا می‌شود — بدون حساب کاربری، بدون سرور و بدون ارسال هیچ داده‌ای.

مشابه ابزارهایی مثل teleprompter.com، اما با تمرکز کامل روی فارسی: راست‌به‌چپِ درست، نیم‌فاصلهٔ حفظ‌شده، اعداد فارسی و متن ترکیبی.

## امکانات نسخهٔ ۱٫۰

- 🌀 **اسکرول روان** با `requestAnimationFrame` + `transform` — ۱۰ سطح سرعت با تغییر حین اجرا
- ⏱️ حالت **زمان‌بندی کل اجرا** (سرعت برای رسیدن به دقیقهٔ هدف) + درگ دستی و پرش پاراگراف
- 🪞 **آینهٔ افقی** برای شیشهٔ تله‌پرامپتر سخت‌افزاری (کلید M)
- 🌐 **دوزبانه**: فارسی (RTL، پیش‌فرض) و انگلیسی (LTR) با سوییچ زبان در هدر
- 🌙 **دارک مود** کامل با ذخیرهٔ انتخاب و پیش‌فرض از سیستم‌عامل
- 🔤 فونت **Vazirmatn** تعبیه‌شده (WOFF2) — نمایش فارسی مستقل از فونت سیستم
- 🎨 تنظیم فونت/سرعت/فاصلهٔ خطوط/رنگ/حاشیه، نشانگر خط و شمارش معکوس
- 🔐 **Local-first**: متن فقط در localStorage مرورگر خودتان
- 📴 کارکرد کامل **آفلاین** بعد از اولین باز شدن

## سئو و GEO

- `sitemap.xml` (۱۴ URL با hreflang برای fa-IR/en/x-default)، `robots.txt`، `manifest.webmanifest`
- **JSON-LD**: Organization، WebSite، SoftwareApplication و FAQPage
- `hreflang` + `canonical` روی تمام صفحات؛ OG/Twitter کامل با og-image اختصاصی
- **`llms.txt`** و متادیتای غنی برای موتورهای پاسخ/AI (GEO)
- `theme-color` برای لایت/دارک، فونت `font-display: swap`، بدون هیچ JS سنگین

## ساختار پروژه

```
├── _site/                 ← خروجی ساخته‌شده (همین پوشه روی GitHub Pages منتشر می‌شود)
├── assets/
│   ├── css/main.css       ← دیزاین سیستم (لایت + دارک، fa + en)
│   ├── js/site.js         ← تم، منو، ابزارهای فارسی
│   ├── js/prompter.js     ← موتور تله‌پرامپتر
│   └── fonts/             ← Vazirmatn (OFL)
├── tools/
│   ├── build_site.py      ← مولد کل سایت (۲۰ صفحه fa/en + سئو)
│   ├── gen_icons.py       ← مولد آیکون‌ها و og-image
│   └── test_site.py       ← ۵۲ آزمون Playwright
├── deploy.sh              ← انتشار یک‌فرمانی (مخزن + پوش + Pages + Release)
└── CHANGELOG.md / LICENSE / README.md
```

## اجرا محلی

```bash
python3 tools/build_site.py                 # ساخت سایت در _site/
cd _site && python3 -m http.server 8000     # پیش‌نمایش در localhost:8000
```

تست‌ها (نیازمند `playwright`):

```bash
python3 tools/test_site.py         # ۵۲ چک: رندر، دارک مود، موتور اسکرول، سئو
python3 tools/test_responsive.py   # ۱۲ صفحه × ۶ سایز موبایل/تبلت/دسکتاپ
python3 tools/test_pwa.py          # ۸ چک: SW، آفلاین، manifest
```

## انتشار روی GitHub Pages

سریع‌ترین راه: این مخزن را به سازمان `VazheGo` اضافه کنید، نامش را
**`vazhego.github.io`** بگذارید و Settings → Pages → Source: `main / root` را فعال کنید.
سایت روی <https://vazhego.github.io> بالا می‌آید.

مسیر کامل (ساخت مخزن + پوش + فعال‌سازی Pages + تگ + Release با یک فرمان):

```bash
GH_TOKEN=<توکن-شخصی-با-اختیارات-repo> ./deploy.sh
```

## اپ موبایل (اندروید و iOS)

کد بسته‌بندی اپ در پوشهٔ `apps/` آماده است: **Capacitor 6** که سایت زنده را در WebView بومی
می‌پیچد (به‌روزرسانی بی‌درنگ بدون ریویو). مواد کامل انتشار در سه فروشگاه داخل مخزن است:

- `apps/store-listing/` — متن‌های لیستینگ فارسی+انگلیسی: Google Play، **Cafe Bazaar** و App Store
- `apps/store-assets/` — اسکرین‌شات‌های فروشگاه (Play phone/7"/10"، iOS 6.7") + Feature graphic
- `apps/SUBMISSION-GUIDE.md` — راهنمای گام‌به‌گام سابمیشن هر سه فروشگاه (شامل نیازمندی‌های
  هویتی کافه بازار و راهکار Guideline 4.2 اپل)

از آنجا که سایت یک **PWA کامل** است (Service Worker + manifest + آیکون ماسک‌بل)، روی
اندروید و iOS مستقیم «Add to Home Screen» هم نصب می‌شود و کاملاً آفلاین کار می‌کند.

## نقشهٔ راه

- [x] تله‌پرامپتر وب دوزبانه با دارک مود
- [x] PWA نصب‌شدنی + کارکرد کامل آفلاین (Service Worker)
- [x] ریسپانسیو کامل موبایل/تبلت (تست ۱۲ صفحه × ۶ سایز)
- [x] بسته‌بندی اپ اندروید/iOS + مواد سه فروشگاه
- [ ] حساب اختیاری + همگام‌سازی متن‌ها
- [ ] کنترل از راه دور با دستگاه دوم (QR)
- [ ] ضبط ویدئو در نسخهٔ اپ
- [ ] دنبال‌کردن گفتار فارسی (Voice-Following)
- [ ] زیرنویس خودکار فارسی

## مشارکت و مجوز

- کد: **MIT** — [LICENSE](LICENSE)
- فونت Vazirmatn: **OFL 1.1** — پروژهٔ rastikerdar/vazirmatn
- بازخورد و مشارکت: Issue یا Pull Request در همین مخزن

<div dir="ltr">

**VazheGo** — the free, open-source Persian teleprompter. RTL-first, bilingual (fa/en), dark-mode, offline-capable, privacy-respecting: your script never leaves your browser.

</div>

</div>
