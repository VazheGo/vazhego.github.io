# واژه‌گو دسکتاپ — VazheGo Desktop

اپلیکیشن دسکتاپ واژه‌گو (اولین تله‌پرامپتر فارسیِ رایگان و آفلاین) برای **ویندوز، مک و لینوکس** — با Electron، بسته‌بندی‌شده با electron-builder.

## خروجی‌ها

| سیستم‌عامل | فرمت‌ها |
|---|---|
| ویندوز | `VazheGo-Setup-x.y.z-win-x64.exe` (نصب NSIS) + نسخهٔ Portable |
| مک | `.dmg` + `.zip` (x64 و arm64 / Apple Silicon) |
| لینوکس | `.AppImage` + `.deb` + `.rpm` + `.snap` |

همهٔ بسته‌ها به‌صورت خودکار در [GitHub Releases](https://github.com/VazheGo/vazhego.github.io/releases) منتشر می‌شوند (workflow `desktop-release.yml`).

## اجرا در حالت توسعه

```bash
# ۱) سایت را بیلد کن
python3 tools/build_site.py

# ۲) محتوای بیلد را داخل اپ کپی کن
python3 apps/desktop/sync_site.py

# ۳) اجرا / بسته‌بندی
cd apps/desktop
npm install
npm start        # اجرا
npm run dist     # بسته‌بندی برای سیستم‌عامل فعلی
npm run dist:all # ویندوز + مک + لینوکس
```

## ساختار

```
apps/desktop/
├── main.js       # پنجرهٔ Electron + منوی فارسی
├── preload.js    # پل امن contextIsolation
├── package.json  # electron-builder: nsis/dmg/deb/rpm/appimage/snap
├── sync_site.py  # کپی _site به داخل اپ (برای آفلاین کامل)
└── site/         # محتوای باندل‌شدهٔ سایت (خروجی sync)
```

## مجوز
MIT — © امیر متفکر
