#!/usr/bin/env python3
"""New VazheGo brand mark: a 'word' (واژه) turning into speech waves.
Pen-nib + sound-wave story: your words flow on camera. Simple, unique, works 16px→1024px."""
import asyncio, os

# The mark: stylized قلم nib (pen) whose stroke flows into sound waves — «واژه» (the word) spoken.
# 40x40 viewBox version for header, 512 for icons.
MARK = '''<svg class="mark" viewBox="0 0 40 40" fill="none" aria-hidden="true">
<rect x="1.5" y="1.5" width="37" height="37" rx="10" fill="#0E1F33"/>
<path d="M8.5 24.5c2.6 0 3.7-6.4 5.9-6.4 2.2 0 2.7 6.4 5.3 6.4 1.9 0 2.7-3.7 4-3.7 1.1 0 1.7 2 3.1 2" stroke="#2DD4BF" stroke-width="2.4" stroke-linecap="round" fill="none"/>
<path d="M25.2 13.5l3.8-3.2v6.4z" fill="#2DD4BF"/>
<path d="M27.4 19.8c1.3 0 2.1 1.8 3.5 1.8M27.4 23.4c.9 0 1.4 1.2 2.3 1.2" stroke="#2DD4BF" stroke-width="1.7" stroke-linecap="round"/>
</svg>'''

ICON_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="108" fill="#0E1F33"/>
  <path d="M110 314c33 0 47-82 75-82s34 82 68 82c24 0 34-47 51-47s22 26 40 26" stroke="#2DD4BF" stroke-width="30" stroke-linecap="round" fill="none"/>
  <path d="M322 172l48-40v82z" fill="#2DD4BF"/>
  <path d="M350 253c17 0 27 23 45 23M350 299c12 0 18 15 29 15" stroke="#2DD4BF" stroke-width="22" stroke-linecap="round"/>
</svg>'''

MASKABLE_HTML = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0}
body{width:SIZEpx;height:SIZEpx;background:#0E1F33;overflow:hidden}
.mid{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
svg{width:SCALEpx;height:SCALEpx}
</style></head><body><div class="mid">
''' + ICON_SVG + '''
</div></body></html>'''

OG_HTML = '''<!DOCTYPE html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:VazirB;src:url(data:font/woff2;base64,FONTB64) format('woff2')}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;background:#0E1F33;font-family:VazirB,Tahoma,sans-serif;overflow:hidden;position:relative}
.wave{position:absolute;bottom:0;left:0;right:0;height:210px;opacity:.14}
.brand{position:absolute;top:70px;right:90px;display:flex;align-items:center;gap:24px}
.mark{width:92px;height:92px}
.name{color:#F5F7FA;font-size:66px;font-weight:800}
.slogan{color:#2DD4BF;font-size:24px;margin-top:2px}
.h1{position:absolute;top:246px;right:90px;text-align:right;color:#fff;font-size:52px;font-weight:800;line-height:1.5;width:1020px}
.h1 em{font-style:normal;color:#2DD4BF}
.sub{position:absolute;top:414px;right:90px;color:#93A3B8;font-size:24px;width:1020px;text-align:right;line-height:1.6}
.pill{position:absolute;bottom:64px;right:90px;display:flex;gap:14px}
.pill span{border:1.5px solid rgba(45,212,191,.5);color:#7EE0D2;border-radius:999px;padding:10px 22px;font-size:20px}
</style></head><body>
<svg class="wave" viewBox="0 0 1200 210" preserveAspectRatio="none"><path d="M0 105c100 0 130-80 260-80s130 80 260 80 130-80 260-80 130 80 260 80v105H0z" fill="#2DD4BF" opacity=".2"/></svg>
<div class="brand">ICONSVG_HERE<span><div class="name">واژه‌گو</div><div class="slogan">از متن، تا اجرای بی‌نقص</div></span></div>
<div class="h1">اولین تله‌پرامپتر فارسیِ <em>رایگان و آفلاین</em></div>
<div class="sub">جلوی دوربین روان صحبت کنید · نیم‌فاصله و اعداد فارسی درست · بدون نصب و حساب</div>
<div class="pill"><span>۱۰۰٪ آفلاین</span><span>فارسی‌اول</span><span>متن‌باز</span></div>
</body></html>'''

OG_HTML_EN = OG_HTML.replace('dir="rtl"', 'dir="ltr"').replace('واژه‌گو', 'VazheGo').replace(
    'از متن، تا اجرای بی‌نقص', 'From script to flawless delivery').replace(
    'اولین تله‌پرامپتر فارسیِ <em>رایگان و آفلاین</em>',
    'The first <em>free &amp; offline</em> Persian teleprompter').replace(
    'جلوی دوربین روان صحبت کنید · نیم‌فاصله و اعداد فارسی درست · بدون نصب و حساب',
    'Speak fluently on camera · correct half-spaces &amp; Persian digits · no install, no account').replace(
    '<span>۱۰۰٪ آفلاین</span><span>فارسی‌اول</span><span>متن‌باز</span>',
    '<span>100% offline</span><span>Persian-first</span><span>Open source</span>').replace(
    'text-align:right', 'text-align:left')

async def main():
    from playwright.async_api import async_playwright
    import base64
    out = '/home/z/my-project/vazhego-site/assets/icons'
    os.makedirs(out, exist_ok=True)

    # favicon svg (the icon art itself)
    with open(os.path.join(out, 'favicon.svg'), 'w') as f:
        f.write(ICON_SVG)

    font_b64 = base64.b64encode(open('/home/z/my-project/vazhego-site/assets/fonts/Vazirmatn-Variable-Bold.woff2', 'rb').read()).decode()

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={'width': 512, 'height': 512})

        # raster icons at 32/192/512 from the SVG directly
        for size in (32, 192, 512):
            await page.set_viewport_size({'width': size, 'height': size})
            sized = ICON_SVG.replace('<svg ', '<svg width="%d" height="%d" ' % (size, size), 1)
            await page.set_content('<html><body style="margin:0">' + sized + '</body></html>')
            await page.screenshot(path=os.path.join(out, 'icon-%d.png' % size), clip={'x': 0, 'y': 0, 'width': size, 'height': size})
        await page.set_viewport_size({'width': 180, 'height': 180})
        sized180 = ICON_SVG.replace('<svg ', '<svg width="180" height="180" ', 1)
        await page.set_content('<html><body style="margin:0">' + sized180 + '</body></html>')
        await page.screenshot(path=os.path.join(out, 'apple-touch-icon.png'), clip={'x': 0, 'y': 0, 'width': 180, 'height': 180})

        # maskable icons (safe-zone 80%)
        for size, scale in [(192, 154), (512, 410)]:
            await page.set_viewport_size({'width': size, 'height': size})
            h = MASKABLE_HTML.replace('SIZE', str(size)).replace('SCALE', str(scale))
            await page.set_content(h)
            await page.screenshot(path=os.path.join(out, f'maskable-{size}.png'), clip={'x': 0, 'y': 0, 'width': size, 'height': size})

        # og images fa + en
        for name, h in [('og-image.png', OG_HTML), ('og-image-en.png', OG_HTML_EN)]:
            await page.set_viewport_size({'width': 1200, 'height': 630})
            h2 = (h.replace('FONTB64', font_b64)
                   .replace('ICONSVG_HERE', f'<svg class="mark" viewBox="0 0 512 512">{ICON_SVG.split(chr(10),1)[1]}'))
            await page.set_content(h2)
            await page.wait_for_timeout(500)
            await page.screenshot(path=os.path.join(out, name))
        await browser.close()

    # verify visually: icons non-blank + sizes
    from PIL import Image
    for f in ['favicon.svg', 'icon-32.png', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png',
              'maskable-192.png', 'maskable-512.png', 'og-image.png', 'og-image-en.png']:
        p = os.path.join(out, f)
        if f.endswith('.svg'):
            print(f, os.path.getsize(p), 'bytes')
        else:
            im = Image.open(p).convert('L'); hh = im.histogram()
            print(f, Image.open(p).size, f'{os.path.getsize(p)//1024}KB', 'non-white:', round(1 - hh[255]/sum(hh), 3))

asyncio.run(main())
