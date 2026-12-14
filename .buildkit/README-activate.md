# فعال‌سازی بیلدهای استاندارد گیت‌هاب — یک‌بار برای همیشه

سه workflow آماده در پوشهٔ `.buildkit/` مخزن قرار دارد. توکنِ دسترسی فعلی این
agent دامنهٔ (scope) `workflow` ندارد و گیت‌هاب اجازهٔ نوشتن مستقیم در
`.github/workflows/` را نمی‌دهد؛ به همین دلیل فایل‌ها در `.buildkit/` ارسال شدند.
**با یک دستور** (یا کپی دستی در UI) فعال می‌شوند و از آن پس همه‌چیز خودکار است.

## روش سریع (CLI)

```bash
cd vazhego.github.io
mkdir -p .github/workflows
mv .buildkit/desktop-release.yml .buildkit/mobile-android.yml .buildkit/site-deploy.yml .github/workflows/
rmdir .buildkit
git add .github/workflows
git commit -m "ci: activate standard GitHub workflows"
git push origin main
```

## روش UI (بدون ترمینال)

1. در گیت‌هاب: مخزن → **Add file → Create new file**
2. نام: `.github/workflows/desktop-release.yml` — محتوا را از `.buildkit/desktop-release.yml` کپی کنید (UI اجازهٔ نوشتن در مسیر workflow را بدون محدودیت scope می‌دهد).
3. همین‌طور برای `mobile-android.yml` و `site-deploy.yml`.
4. بعد از سه کامیت، پوشهٔ `.buildkit/` را حذف کنید.

## بعد از فعال‌سازی چه می‌شود؟

| Workflow | کجا | چه کاری |
|---|---|---|
| `desktop-release.yml` | با تگ `v*` یا دستی | در سه رانر (Ubuntu/Windows/macOS) اپ دسکتاپ را بیلد می‌کند: **ویندوز** exe نصب+Portable، **مک** dmg برای x64 و arm64، **لینوکس** AppImage/deb/rpm/snap — همه به‌عنوان آرتیفکت و ضمیمهٔ GitHub Release |
| `mobile-android.yml` | با تگ `v*` یا دستی | **APK اندروید** واژه‌گو را با Capacitor بیلد و به Release ضمیمه می‌کند |
| `site-deploy.yml` | با پوش به main | سایت را بیلد و در GitHub Pages دیپلوی می‌کند |

## اجرای دستی همین الان

بدون انتقال فایل‌ها هم می‌توان بیلد را دید: مخزن → **Actions** → workflow → **Run workflow**.
(بعد از فعال‌سازی مسیرهای بالا.)

## راهنمای انتشار نسخهٔ کامل

```bash
# ۱) تغییرات را کامیت و پوش کن
# ۲) تگ بزن — این خودش بیلد دسکتاپ ۳-پلتفرم + APK + Release را راه می‌اندازد:
git tag -a v1.3.0 -m "VazheGo v1.3.0"
git push origin v1.3.0
```

انتشار (Release) به‌صورت خودکار با فایل‌های زیر ساخته می‌شود:

```
VazheGo-Setup-1.3.0-win-x64.exe      ← نصب ویندوز (NSIS)
VazheGo-1.3.0-win-x64.exe             ← Portable ویندوز
VazheGo-1.3.0-mac-x64.dmg             ← مک Intel
VazheGo-1.3.0-mac-arm64.dmg            ← مک Apple Silicon
VazheGo-1.3.0-linux-x64.AppImage       ← لینوکس (همهٔ توزیع‌ها)
VazheGo-1.3.0-linux-x64.deb            ← دبیان/اوبونتو
VazheGo-1.3.0-linux-x64.rpm            ← فدورا/RHEL
VazheGo-Android.apk                    ← اندروید
```

> توکنِ agent باید برای فعال‌سازی از طریق API دامنهٔ `workflow` داشته باشد؛
> با دستور CLI بالا نیازی به توکن نیست چون با حساب خودتان انجام می‌شود.
