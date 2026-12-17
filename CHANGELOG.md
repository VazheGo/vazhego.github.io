# Changelog

All notable changes to VazheGo are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
follows [Semantic Versioning](https://semver.org/).

## [1.4.0] — 2026-12-17

- اجرای زنده در تم روشن: پس‌زمینهٔ روشن و متن تیرهٔ خوانا (تطبیق هوشمند رنگ متن با luminance)
- لوگوی برند فلت جدید + فاویکون، آیکون‌های PWA و og-image بازساخته‌شده؛ شعار «از متن تا اجرا»
- لوگوهای رسمی ویندوز/اپل/لینوکس/اندروید در صفحهٔ دریافت
- حذف کامل واژه‌های تله‌پرامپتر/Teleprompter از کل سایت (فارسی و انگلیسی)؛ آدرس صفحهٔ اجرا به `/online-prompter` تغییر کرد (آدرس قبلی ریدایرکت می‌شود)
- حذف «خانه» از منوی بالا
- سایت v1.4: بازطراحی گرافیکی «کاربرد» و «امکانات»، فوتر جدید، کنتراست هیرو در تم روشن

[1.4.0]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.4.0

## [1.3.3] — 2026-12-14

### Changed (CI)
- Linux desktop targets: AppImage + deb + snap (rpm dropped — `rpmbuild`
  fails on ubuntu runners with an opaque exit-1 and no captured stderr;
  AppImage runs on rpm-based distros too).

[1.3.3]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.3.3

## [1.3.2] — 2026-12-14

### Fixed (CI)
- Capacitor dependencies pinned to versions that actually exist on the npm
  registry: `status-bar ^6.0.3`, `keyboard/splash-screen ^6.0.4`,
  `android/ios/cli/core ^6.2.4` (each verified before pinning).

[1.3.2]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.3.2

## [1.3.1] — 2026-12-14

### Fixed (CI)
- Windows build: NSIS license file — `LICENSE` copied into `apps/desktop`
  (electron-builder resolves it from the app directory).
- Linux build: `rpmbuild` installed on the Ubuntu runner via apt.
- Mobile build: Capacitor plugin pins corrected — `@capacitor/keyboard`,
  `status-bar`, `splash-screen` `^6.0.4` (the `^6.2.0` versions never
  existed on npm and failed with ETARGET).
- Workflow scope granted on the release token; the three standard
  workflows now live in `.github/workflows/` and builds are fully
  automated (tag → exe/dmg/AppImage/deb/rpm + APK → GitHub Release).

[1.3.1]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.3.1

## [1.3.0] — 2026-12-14

### Fixed
- Home page: literal `{IC[...]}` placeholders visible in hero infographic and
  trust sections (pipeline/trust templates were not f-strings) — all icons now
  render as real SVGs.

### Added
- Features page redesigned: 8 feature cards each with a live animated graphic
  (scrolling text demo, RTL glyph tokens, keycap pulses, blinking REC camera,
  wifi-off, closing padlock, mirroring lines, countdown number).
- FAQ redesigned: 23 questions in 4 categories (general, script & delivery,
  technical, privacy) with instant search and category filter chips.
- New header menu item «کاربرد» (Use Cases) with a dedicated page: 6 use-case
  cards with animated infographics (clapper+EQ for video, writing board for
  teaching, tie+chart for business, mic+wave for podcast, ticker+LIVE for news,
  globe+bolt for offline-anywhere), full workflow strip and audience grid.
- New «دریافت» (Download) page: web app, Windows/macOS/Linux desktop packages,
  Android APK, PWA install guide and releases link.
- Desktop app (apps/desktop): Electron + electron-builder packaging for
  Windows (NSIS + Portable), macOS (DMG x64/arm64) and Linux (AppImage, deb,
  rpm, snap) with fully bundled offline site content.
- GitHub Actions workflows: desktop-release.yml (3-OS matrix build, artifacts
  + release upload on tags), mobile-android.yml (Capacitor APK build), and
  site-deploy.yml (Pages deploy from main).

[1.3.0]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.3.0

## [1.2.0] — 2026-12-14

### Added
- New brand identity: simple unique logo (pen-nib flowing into speech
  waves), regenerated in all sizes (favicon, 32/180/192/512, maskable,
  bilingual og-images 1200x630).
- Slogan: «از متن، تا اجرای بی‌نقص» / "From script to flawless delivery"
  — shown in header, footer, README and og-images.
- Positioning across the site: "the first free & offline Persian
  teleprompter" now leads the hero (badge + h1), page titles, the first
  FAQ entry and llms.txt.
- Home redesign: first-pill badge, hero stats strip, animated 4-step
  infographic pipeline (script → tune → perform → flawless) and a
  four-card trust section.
- Footer credit: "ساخته شده با ❤️ برای ایران توسط امیر متفکر" with
  red heart/name linking to amirmotefaker.ir (fa + en).
- SEO/GEO: og:image per locale with dimensions and alt, HowTo and
  VideoObject JSON-LD on home, slogan + founder in llms.txt, enriched
  title/description targeting the "first free offline Persian
  teleprompter" query space.
- Professional GitHub README (badges, quick start, structure, tests
  table, roadmap, license, brand credit).
- New v1.2 test suite (tools/test_v12.py): 20 checks covering hero,
  slogan, footer credit color/link, infographic, schemas, llms.txt.

[1.2.0]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.2.0

## [1.1.0] — 2026-12-14

### Added
- Full PWA: service worker with app-shell precache, cache-first assets and
  network-first navigations — the whole site works offline after first visit.
- Installable app: manifest with maskable icons (192/512), app shortcuts and
  display-override; installable on Android/Chrome, iOS/Safari and desktop.
- Complete responsive audit across 12 pages × 6 viewport sizes
  (320/375/414/768/1024/1280): new ≤480px header/nav/logo breakpoint,
  compact gaps and hidden tagline — zero horizontal overflow everywhere.
- Mobile app packaging (`apps/`): Capacitor 6 config (Android + iOS),
  store icons (Play 512, iOS 1024 no-alpha), and the repo has everything
  needed to wrap the live site or bundle it offline.
- Store listing materials in Persian + English for Google Play,
  Cafe Bazaar and App Store (`apps/store-listing/`), including an
  App Store guideline 4.2 mitigation plan and Cafe Bazaar's Iranian
  identity requirements.
- Store screenshots generated at Play phone/7"/10" and iOS 6.7"
  resolutions (home, prompter-run, dark mode, features) plus the
  1024×500 Play feature graphic.
- `SUBMISSION-GUIDE.md`: step-by-step publishing guide for all three stores.
- New tests: responsive audit (12 pages × 6 sizes) and PWA suite
  (SW activation, offline navigation, offline assets, manifest checks) —
  60 automated checks total, all passing.

[1.1.0]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.1.0

## [1.0.0] — 2025-12-14

### Added
- Bilingual website: Persian (fa-IR, RTL, default) + English (en, LTR) with a
  language switch in the header.
- Free online teleprompter: rAF + transform scroll engine with 10 speed
  levels, live speed change, timed-duration mode, manual drag, paragraph
  jumps, tap-to-pause, 3-second countdown, progress bar, remaining-time
  estimate and reading-line indicator.
- Beam-splitter horizontal mirror (M), fullscreen (F) and full keyboard
  shortcuts (Space, ↑↓, PageUp/Down, +/−, Esc).
- Prompter settings: font size 28–110px, scroll speed, line spacing, text
  color, margins — persisted in localStorage alongside the last script.
- Dark mode with OS preference detection and persistence across pages.
- Embedded Vazirmatn font (WOFF2, OFL-licensed) for correct Persian
  rendering everywhere.
- Persian text normalizer: Arabic ي/ك treated as Persian ی/ک for word
  counts and matching; half-spaces preserved.
- SEO/GEO: per-page titles/descriptions, canonical URLs, hreflang
  (fa-IR / en / x-default), Open Graph + Twitter cards with a custom
  og-image, JSON-LD (Organization, WebSite, SoftwareApplication, FAQPage,
  AboutPage), sitemap.xml with hreflang alternates, robots.txt,
  manifest.webmanifest, 404 pages in both languages, and llms.txt for
  AI answer engines.
- Repository tooling: `tools/build_site.py` (site generator),
  `tools/gen_icons.py` (icons + og-image), `tools/test_site.py`
  (52 Playwright tests), and `deploy.sh` (one-command repo + push +
  GitHub Pages + release).

[1.0.0]: https://github.com/VazheGo/vazhego.github.io/releases/tag/v1.0.0
