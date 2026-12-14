# راهنمای انتشار اپ اندروید و iOS — واژه‌گو

این راهنما، از صفر تا انتشار در **Google Play**، **Cafe Bazaar** و **App Store** را پوشش می‌دهد.
استراتژی: یک کدبیس (سایت استاتیک واژه‌گو) → سه خروجی: وب + PWA (نصب مستقیم) + اپ بومی با **Capacitor 6**.

> اپ فعلی remote است: یعنی WebView به `https://vazhego.github.io` وصل می‌شود و به‌روزرسانی‌ها
> بدون نیاز به ریویو جدید فروشگاه، بی‌درنگ اعمال می‌شوند. برای حالت کاملاً آفلاین
> (پیشنهادی برای کاربران کافه بازار با اینترنت ضعیف): در `apps/capacitor.config.json`
> بخش `server.url` را حذف کنید و `npx cap sync` بزنید تا `_site` داخل باینری قرار بگیرد.

## ۰) پیش‌نیاز مشترک

- سایت روی گیت‌هاب پیجز پابلیش باشد (deploy.sh)
- Node.js ≥ 18 برای Capacitor
- برای اندروید: Android Studio (+ JDK 17) — برای هر دو فروشگاه اندروید
- برای iOS: macOS + Xcode 15+ و اکانت Apple Developer (99$ در سال)

## ۱) ساخت پروژه اپ

```bash
cd apps
npm install
npx cap add android        # پروژه اندروید
# روی مک:
npx cap add ios            # پروژه iOS
npx cap sync
```

## ۲) Google Play

1. اکانت توسعه‌دهنده در play.google.com/console (25$ یک‌بار)
2. **Create app** → نام: «واژه‌گو — تله‌پرامپتر فارسی»، دسته: Tools
3. متن‌های لیستینگ را از `apps/store-listing/google-play.md` کپی کنید (فارسی + انگلیسی)
4. دارایی‌ها:
   - آیکون ۵۱۲: `apps/assets/play-icon-512.png`
   - Feature graphic 1024×500: `apps/store-assets/feature-graphic.png`
   - اسکرین‌شات: `apps/store-assets/phone-*.png` (و tablet7/tablet10 برای تبلت)
5. App content:
   - **Privacy policy URL:** `https://vazhego.github.io/privacy`
   - **Data safety:** «No data collected / No data shared» (وب‌اپ محلی است)
   - Ads: No ads
6. بیلد: `npx cap open android` → در اندرویداستودیو **Build → Generate Signed Bundle (AAB)** با keystore خودتان
7. Upload به Internal testing → تست → Production rollout (بعد از تأیید، در ~۱۲۴ کشور منتشر می‌شود)

## ۳) Cafe Bazaar (کافه بازار)

1. ثبت‌نام در **developer.cafebazaar.ir** — نیازمند:
   - کد ملی و اطلاعات هویتی ایرانی
   - ایمیل و شماره تماس
2. «ثبت برنامهٔ جدید» → آپلود همان APK امضاشده (APK کافی است؛ ABB را پشتیبانی نمی‌کند — از اندرویداستودیو خروجی APK release بگیرید: `./gradlew assembleRelease`)
3. متن فارسی از `apps/store-listing/cafebazaar.md` (کافه بازار زبان لیستینگ فارسی الزامی دارد)
4. آیکون و اسکرین‌شات‌ها همان پوشهٔ `apps/store-assets/`
5. دسترسی‌ها (Permissions): فقط `INTERNET` — مشکلی با تأیید ندارد
6. قیمت: رایگان — بدون درگاه پرداخت
7. توضیح مهم: کافه بازار سرویس گوگل‌پلی نیست؛ اپ ما Capacitor خالص است (بدون Firebase/Google Services) و در کافه بازار بدون هیچ تغییری اجرا می‌شود.

## ۴) App Store (iOS)

1. Apple Developer اکانت + App Store Connect → «مطمئن شوید Bundle ID در capacitor.config.json و Apple یکی است: `io.github.vazhego.app`»
2. آیکون: `apps/assets/ios-icon-1024.png` را در `ios/App/App/Assets.xcassets/AppIcon.appiconset` قرار دهید (Xcode خودش مقیاس می‌کند)
3. اسکرین‌شات 6.7": `apps/store-assets/ios67-*.png` (۴ عدد: home/prompter/dark/features)
4. متن‌ها: `apps/store-listing/app-store.md` (فارسی + انگلیسی)
5. **Guideline 4.2 (حداقل کارایی)** — مهم‌ترین ریسک ریویو:
   - در Notes ریویو بنویسید: ابزار تله‌پرامپتر آفلاین با موتور اجرا و تنظیمات مستقل است، نه پوستهٔ سایت
   - اگر ریویوتر اعتراض کرد: `server.url` را حذف + `npx cap sync` → اپ کاملاً آفلاین می‌شود و 4.2 حل می‌شود
6. Privacy: **Data Not Collected** (همهٔ فرم‌ها)
7. بیلد: `npx cap open ios` → Xcode → Archive → Upload to App Store → TestFlight → Submit

## ۵) PWA — بدون فروشگاه

سایت همین حالا PWA کامل است (SW + manifest + آیکون ماسک‌بل):
- اندروید/کروم: بنر «افزودن به صفحهٔ اصلی» → اپ نصب می‌شود (کاملاً آفلاین)
- iOS/Safari: Share → «Add to Home Screen»
- مایکروسافت و گوگل قبلاً PWAهای باکیفیت را از وب ایندکس می‌کنند (TWA بدون کد جدید)

## ۶) چک‌لیست نهایی

| قلم | Play | Bazaar | iOS |
|---|---|---|---|
| باینری | AAB | APK | IPA (Archive) |
| آیکون | 512 PNG | 512 PNG | 1024 no-alpha |
| اسکرین‌شات | 4 phone + tablet | ≥2 | 4× 6.7" |
| متن فارسی | ✓ | ✓ (الزامی) | ✓ |
| Privacy URL | ✓ | ✓ | ✓ |
| هویت/پرداخت | 25$ | کد ملی | 99$/سال |

همهٔ فایل‌ها در `apps/` آماده است؛ متن‌ها copy-paste و تصاویر مستقیم قابل آپلود.
