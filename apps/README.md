# VazheGo App — واژه‌گو (Android & iOS)

This folder holds the **native app packaging** for VazheGo (the Persian teleprompter).
The app is built with **Capacitor 6** wrapping the published static site
(`https://vazhego.github.io`), so a single codebase serves the website, the
installable PWA, and the store apps.

> Strategy note: the prompter is a local-first web app. The store binaries wrap
> the live site so updates ship instantly without a new store review. When an
> offline-packaged build is preferred (e.g. Cafe Bazaar users with poor
> connectivity), change `server.url` in `capacitor.config.json` to nothing and
> `npx cap sync` will bundle `_site/` inside the binary instead.

## Build (from this directory)

```bash
npm install            # installs Capacitor CLI + plugins
npx cap add android    # creates android/ project (first time)
npx cap add ios        # creates ios/ project (first time, needs macOS)
npx cap sync           # copies web assets + plugins
npx cap open android   # open in Android Studio → build signed AAB
npx cap open ios       # open in Xcode → build & archive
```

## Android (Google Play + Cafe Bazaar)

- Package id: `io.github.vazhego.app`
- Icons: `apps/assets/play-icon-512.png` (512×512, full-bleed)
- Splash: solid `#0E1F33` background, 400 ms
- minSdk 23 / targetSdk 34 (Capacitor 6 defaults)
- Sign with an upload keystore; Google Play uses **Play App Signing**.
- **Cafe Bazaar**: same signed APK/AAB works — upload `app-release-signed.apk`
  on [developer.cafebazaar.ir](https://developer.cafebazaar.ir). Requirements
  that differ from Play: Persian listing mandatory, price free (رایگان),
  support email required, and a valid Iranian national ID for the developer
  account. Privacy policy URL must be reachable — use
  `https://vazhego.github.io/privacy` (Persian version).

## iOS (App Store)

- Bundle id: `io.github.vazhego.app`
- Icon: `apps/assets/ios-icon-1024.png` (1024×1024, no alpha) → drag into
  `Assets.xcassets/AppIcon`
- Requires Xcode 15+, macOS, and an Apple Developer account
- **App Store guideline 4.2 (minimum functionality)** — key review note:
  the reviewer must find real, usable functionality, not a mere website shell.
  Mitigations already in place: the app is a full offline-capable tool with
  its own UI (not a repackaged marketing site), offers native-feel features
  (fullscreen prompting, keyboard shortcuts, dark mode, local storage of
  scripts, PWA install shortcuts). In App Store Connect describe it as a
  **teleprompter utility app**, not a "website app". If review still objects,
  switch to the bundled build (`server.url` removed + `npx cap sync`) so the
  app works with zero connectivity — that consistently resolves 4.2.
- Privacy: "Data Not Collected" (App Privacy section) — matches the
  no-backend, local-only storage design.

## Store listing materials

Persian + English listing texts (title, short & full descriptions, keywords,
whats-new) are in `apps/store-listing/` as ready-to-paste files, and feature
graphics/screenshots in `apps/store-assets/`. Screenshot source pages:
home, prompter run screen, dark mode, features — rendered via
`tools/gen_store_shots.py`.
