#!/usr/bin/env python3
"""v1.5 — regenerate og-image.png (fa) and og-image-en.png (1200x630) with the
new flat logo and «از متن تا اجرا» slogan."""
import asyncio, os
from playwright.async_api import async_playwright

ICONS = '/home/z/my-project/vazhego-site/assets/icons'
LOGO_SVG = '''<svg width="150" height="150" viewBox="0 0 40 40" xmlns="http://www.w3.org/2000/svg">
<rect width="40" height="40" rx="11" fill="#0E1F33"/>
<rect x="8" y="11.4" width="14" height="3.4" rx="1.7" fill="#F5F7FA"/>
<rect x="8" y="18.3" width="10" height="3.4" rx="1.7" fill="#F5F7FA" opacity=".72"/>
<rect x="8" y="25.2" width="7" height="3.4" rx="1.7" fill="#F5F7FA" opacity=".45"/>
<path d="M24.5 12.6 33.6 20l-9.1 7.4z" fill="#2DD4BF"/>
</svg>'''

HTML = '''<!DOCTYPE html><html lang="{lang}"><head><meta charset="UTF-8"><style>
@font-face {{ font-family:'Vazirmatn'; src:url('file:///home/z/my-project/vazhego-site/assets/fonts/Vazirmatn-Variable-Bold.woff2') format('woff2'); font-weight:800; }}
@font-face {{ font-family:'Vazirmatn'; src:url('file:///home/z/my-project/vazhego-site/assets/fonts/Vazirmatn-Variable-Medium.woff2') format('woff2'); font-weight:500; }}
*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#F6F8FA;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px;
  font-family:'Vazirmatn',sans-serif;position:relative;
  background:radial-gradient(700px 420px at 15% -10%,rgba(45,212,191,.18),transparent 65%),
             radial-gradient(600px 380px at 90% 115%,rgba(59,130,246,.12),transparent 65%),#F6F8FA;
  direction:{dir};}}
.brand{{display:flex;align-items:center;gap:34px;{rev}}}
h1{{font-size:96px;font-weight:800;color:#0E1F33;letter-spacing:-1px}}
.slogan{{font-size:44px;font-weight:500;color:#41526B}}
.pill{{position:absolute;bottom:56px;display:flex;gap:18px}}
.pill span{{font-size:26px;font-weight:800;color:#0F766E;background:rgba(45,212,191,.14);
  border:1.5px solid rgba(45,212,191,.4);padding:10px 30px;border-radius:999px}}
</style></head><body>
<div class="brand">{logo}<h1>{name}</h1></div>
<div class="slogan">{slogan}</div>
<div class="pill">{chips}</div>
</body></html>'''

PAGES = [
    dict(lang='fa', dir='rtl', rev='', name='واژه‌گو', slogan='از متن تا اجرا',
         chips='<span>رایگان و آفلاین</span><span>فارسیِ درست</span><span>بدون جمع‌آوری داده</span>',
         logo=LOGO_SVG, out=ICONS + '/og-image.png'),
    dict(lang='en', dir='ltr', rev='flex-direction:row-reverse', name='VazheGo', slogan='From script to delivery',
         chips='<span>Free &amp; offline</span><span>Persian done right</span><span>No data collection</span>',
         logo=LOGO_SVG, out=ICONS + '/og-image-en.png'),
]

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for cfg in PAGES:
            path = '/tmp/og_' + cfg['lang'] + '.html'
            open(path, 'w', encoding='utf-8').write(HTML.format(**cfg))
            await pg.goto('file://' + path)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=cfg['out'], clip={'x': 0, 'y': 0, 'width': 1200, 'height': 630})
            print(cfg['out'], os.path.getsize(cfg['out']) // 1024, 'KB')
        await b.close()

asyncio.run(main())
