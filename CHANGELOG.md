# Changelog

All notable changes to VazheGo are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project
follows [Semantic Versioning](https://semver.org/).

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
