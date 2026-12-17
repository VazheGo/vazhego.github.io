#!/usr/bin/env python3
"""Generate VazheGo icons (SVG/PNG 32/192/512, apple-touch) + og-image via Playwright."""
import asyncio, os, json

ICON_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="108" fill="#0E1F33"/>
  <path d="M108 320c41 0 59-102 95-102s44 102 85 102c31 0 44-59 64-59s28 33 52 33" stroke="#2DD4BF" stroke-width="38" stroke-linecap="round" fill="none"/>
  <path d="M358 154l51-43v87z" fill="#2DD4BF"/>
  <path d="M404 204v128" stroke="#2DD4BF" stroke-width="33" stroke-linecap="round"/>
</svg>'''

OG_HTML = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#0E1F33;font-family:Tahoma,sans-serif;overflow:hidden;position:relative}
.wave{position:absolute;bottom:0;left:0;right:0;height:210px;opacity:.14}
.brand{position:absolute;top:74px;right:90px;display:flex;align-items:center;gap:26px}
.mark{width:96px;height:96px}
.name{color:#F5F7FA;font-size:64px;font-weight:800}
.tag{color:#2DD4BF;font-size:22px;letter-spacing:8px;margin-top:6px}
.h1{position:absolute;top:250px;right:90px;text-align:right;color:#fff;font-size:54px;font-weight:800;line-height:1.5;width:1020px}
.h1 em{font-style:normal;color:#2DD4BF}
.sub{position:absolute;top:420px;right:90px;color:#93A3B8;font-size:26px;width:1020px;text-align:right;line-height:1.6}
.pill{position:absolute;bottom:70px;right:90px;display:flex;gap:14px}
.pill span{border:1.5px solid rgba(45,212,191,.5);color:#7EE0D2;border-radius:999px;padding:10px 22px;font-size:20px}
.en{left:90px;text-align:left;direction:ltr}
</style></head><body>
<svg class="wave" viewBox="0 0 1200 210" preserveAspectRatio="none"><path d="M0 105c100 0 130-80 260-80s130 80 260 80 130-80 260-80 130 80 260 80v105H0z" fill="#2DD4BF" opacity=".2"/></svg>
<div class="brand"><svg class="mark" viewBox="0 0 512 512"><rect width="512" height="512" rx="108" fill="#16283F"/><path d="M108 320c41 0 59-102 95-102s44 102 85 102c31 0 44-59 64-59s28 33 52 33" stroke="#2DD4BF" stroke-width="38" stroke-linecap="round" fill="none"/><path d="M358 154l51-43v87z" fill="#2DD4BF"/><path d="M404 204v128" stroke="#2DD4BF" stroke-width="33" stroke-linecap="round"/></svg></div>
<div class="name" style="position:absolute;top:92px;right:210px;color:#F5F7FA;font-size:64px;font-weight:800">واژه‌گو</div>
<div class="h1">جلوی دوربین، <em>روان و حرفه‌ای</em> صحبت کن</div>
<div class="sub">تله‌پرامپتر فارسی رایگان · آفلاین · بدون حساب · vazhego.github.io</div>
<div class="pill"><span>RTL درست</span><span>اسکرول روان</span><span>متن‌باز</span></div>
</body></html>'''

OG_HTML_EN = OG_HTML.replace('واژه‌گو', 'VazheGo').replace(
    'جلوی دوربین، <em>روان و حرفه‌ای</em> صحبت کن',
    'Speak on camera, <em>fluently</em>').replace(
    'تله‌پرامپتر فارسی رایگان · آفلاین · بدون حساب · vazhego.github.io',
    'Free Persian teleprompter · offline · no account · vazhego.github.io').replace(
    '<span>RTL درست</span><span>اسکرول روان</span><span>متن‌باز</span>',
    '<span>RTL done right</span><span>Smooth scrolling</span><span>Open source</span>')

FA_FONT = open('/home/z/my-project/vazhego-site/assets/fonts/Vazirmatn-Variable-Bold.woff2', 'rb').read()
import base64
FONT_B64 = base64.b64encode(FA_FONT).decode()
for h in (OG_HTML, OG_HTML_EN):
    h = h.replace('<style>', f'''<style>
@font-face{{font-family:VazirB;src:url(data:font/woff2;base64,{FONT_B64}) format('woff2')}}
body{{font-family:VazirB,Tahoma,sans-serif}}
''')

async def main():
    from playwright.async_api import async_playwright
    out = '/home/z/my-project/vazhego-site/assets/icons'
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'favicon.svg'), 'w') as f:
        f.write(ICON_SVG)

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={'width': 1200, 'height': 630})
        # render icon from svg at each size
        for size in (32, 192, 512):
            await page.set_viewport_size({'width': size, 'height': size})
            await page.set_content(f'<html><body style="margin:0">{ICON_SVG.replace("512", str(size)).replace("512", str(size), 1)}</body></html>'.replace('viewBox="0 0 512 512"', f'viewBox="0 0 512 512" width="{size}" height="{size}"'))
            await page.screenshot(path=os.path.join(out, f'icon-{size}.png'), clip={'x': 0, 'y': 0, 'width': size, 'height': size})
        await page.set_viewport_size({'width': 180, 'height': 180})
        await page.set_content(f'<html><body style="margin:0">{ICON_SVG}</body></html>'.replace('<svg ', '<svg width="180" height="180" '))
        await page.screenshot(path=os.path.join(out, 'apple-touch-icon.png'), clip={'x': 0, 'y': 0, 'width': 180, 'height': 180})
        # og image (Persian primary)
        await page.set_viewport_size({'width': 1200, 'height': 630})
        await page.set_content(OG_HTML.replace('<style>', f'''<style>
@font-face{{font-family:VazirB;src:url(data:font/woff2;base64,{FONT_B64}) format('woff2')}}
body{{font-family:VazirB,Tahoma,sans-serif}}
''', 1))
        await page.wait_for_timeout(400)
        await page.screenshot(path=os.path.join(out, 'og-image.png'))
        await browser.close()
    for f in sorted(os.listdir(out)):
        print(f, os.path.getsize(os.path.join(out, f)))

asyncio.run(main())
