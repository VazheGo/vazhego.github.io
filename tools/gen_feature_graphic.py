#!/usr/bin/env python3
"""Generate Google Play feature graphic (1024x500) with Persian typography."""
import asyncio, base64, os

FONT_B64 = base64.b64encode(open('/home/z/my-project/vazhego-site/assets/fonts/Vazirmatn-Variable-Bold.woff2', 'rb').read()).decode()

HTML = f'''<!DOCTYPE html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:VazirB;src:url(data:font/woff2;base64,{FONT_B64}) format('woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1024px;height:500px;background:#0E1F33;font-family:VazirB,Tahoma,sans-serif;overflow:hidden;position:relative}}
.wave{{position:absolute;bottom:0;left:0;right:0;height:120px;opacity:.25}}
.logo{{position:absolute;top:78px;right:64px;display:flex;align-items:center;gap:20px}}
.logo svg{{width:84px;height:84px}}
.lname{{color:#F5F7FA;font-size:52px;font-weight:800}}
.h1{{position:absolute;top:196px;right:64px;color:#fff;font-size:44px;font-weight:800;line-height:1.45;width:896px;text-align:right}}
.h1 em{{font-style:normal;color:#2DD4BF}}
.sub{{position:absolute;top:286px;right:64px;color:#93A3B8;font-size:21px;width:896px;text-align:right}}
.pill{{position:absolute;bottom:56px;right:64px;display:flex;gap:12px}}
.pill span{{border:1.5px solid rgba(45,212,191,.5);color:#7EE0D2;border-radius:999px;padding:8px 18px;font-size:16.5px}}
</style></head><body>
<svg class="wave" viewBox="0 0 1024 120" preserveAspectRatio="none"><path d="M0 60c86 0 110-46 220-46s110 46 220 46 110-46 220-46 110 46 220 46v60H0z" fill="#2DD4BF" opacity=".2"/></svg>
<div class="logo">
<svg viewBox="0 0 512 512"><rect width="512" height="512" rx="108" fill="#16283F"/><path d="M108 320c41 0 59-102 95-102s44 102 85 102c31 0 44-59 64-59s28 33 52 33" stroke="#2DD4BF" stroke-width="38" stroke-linecap="round" fill="none"/><path d="M358 154l51-43v87z" fill="#2DD4BF"/><path d="M404 204v128" stroke="#2DD4BF" stroke-width="33" stroke-linecap="round"/></svg>
<span class="lname">واژه‌گو</span>
</div>
<div class="h1">جلوی دوربین، <em>روان و حرفه‌ای</em> صحبت کن</div>
<div class="sub">تله‌پرامپتر فارسی رایگان · آفلاین · بدون حساب · متن‌باز</div>
<div class="pill"><span>RTL درست</span><span>اسکرول روان</span><span>دارک مود</span></div>
</body></html>'''

async def main():
    from playwright.async_api import async_playwright
    out = '/home/z/my-project/vazhego-site/apps/store-assets/feature-graphic.png'
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        pg = await browser.new_page(viewport={'width': 1024, 'height': 500})
        await pg.set_content(HTML)
        await pg.wait_for_timeout(400)
        await pg.screenshot(path=out, clip={'x': 0, 'y': 0, 'width': 1024, 'height': 500})
        await browser.close()
    from PIL import Image
    im = Image.open(out).convert('L'); h = im.histogram()
    print('feature-graphic', Image.open(out).size, f'{os.path.getsize(out)//1024}KB', 'non-white:', round(1 - h[255] / sum(h), 3))

asyncio.run(main())
