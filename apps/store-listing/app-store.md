# App Store — VazheGo (iOS)

## App information

**App name (30):** واژه‌گو VazheGo
**Subtitle (30):** تله‌پرامپتر فارسی Teleprompter
**Bundle ID:** io.github.vazhego.app
**Category:** Utilities (ثانویه: Productivity)
**Price:** Free, no IAP

## Primary language: fa-IR

**Description:**
واژه‌گو یک تله‌پرامپتر فارسی رایگان و متن‌باز است؛ برای تولیدکنندگان محتوا، مدرس‌ها و هر کسی که جلوی دوربین صحبت می‌کند.

متن را بنویسید، فونت و سرعت اسکرول را تنظیم کنید و با شمارش معکوس اجرای روان را شروع کنید. همه‌چیز روی دستگاه خودتان اجرا می‌شود — بدون حساب، بدون ارسال متن به سرور و با کارکرد آفلاین.

ویژگی‌ها:
• فارسی درست: راست‌به‌چپ کامل، نیم‌فاصله و اعداد فارسی
• اسکرول روان با ۱۰ سطح سرعت و حالت زمان‌بندی
• مکث با لمس، پرش پاراگراف، آینه و دارک مود
• دوزبانه: فارسی و انگلیسی

**Keywords (100 chars):** تله‌پرامپتر,تلپرومپتر,متن,دوربین,ویدئو,teleprompter,persian,rtl

## en-US

**Description:** VazheGo is a free, open-source Persian teleprompter for creators, teachers and speakers. Paste your script, tune speed and typography, and deliver fluently on camera — fully offline, no account, privacy-first. Correct RTL rendering with preserved half-spaces and Persian digits, 10 scroll speeds, timed mode, tap-to-pause, mirroring for beam-splitter glass, dark mode, bilingual fa/en.

**Keywords:** teleprompter,persian,farsi,rtl,script,camera,video,scroll

## App Review information (مهم!)

**Guideline 4.2 — Minimum Functionality:** reviewer username/password NOT needed (app is fully usable instantly, no login). Demo notes for the reviewer:
- Open the app → tap «شروع اجرا» on home → the full prompter works: type/paste Persian text, adjust speed/font, press the play button, text scrolls smoothly with countdown; tap to pause; M mirrors; dark mode toggles.
- The app is a local-first utility with its own interaction model (not a passive website view): input, settings, run-engine, storage, shortcuts.

**Privacy (App Privacy form):** Data NOT collected. Select:
- Contact Info: Not collected
- Identifiers: Not collected
- Usage Data: Not collected
- Diagnostics: Not collected
- Website/App Functionality reason not needed since nothing is collected.

**Review notes (paste into App Review Information → Notes):**
This app wraps our open-source web app (github.com/VazheGo) in a native shell for offline and fullscreen prompting. No accounts, no analytics, no data collection. All features are immediately usable.

## Assets checklist

- [ ] Icon 1024×1024 (no alpha): `apps/assets/ios-icon-1024.png`
- [ ] Screenshots 6.7" (1290×2796): `apps/store-assets/ios67-*.png` (home/prompter/dark/features)
- [ ] Screenshots iPad 13" if iPad support enabled: regenerate with `tools/gen_store_shots.py` (add ('ipad13', 2064, 2752, ...) to DEVICES)
- [ ] Privacy Policy URL: https://vazhego.github.io/privacy
- [ ] Support URL: https://vazhego.github.io/faq (or vazhego.ir later)
- [ ] Marketing URL: https://vazhego.github.io
- [ ] App Privacy: "Data Not Collected"
- [ ] Build with Xcode 15+; upload via Xcode or Transporter; TestFlight optional
