#!/usr/bin/env python3
"""Generate maskable PWA icons + Android/iOS app icons for store submission."""
import asyncio, os

# Maskable: logo at 80% scale inside solid brand background (safe zone), no rounded corners.
MASKABLE_HTML = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0}
body{width:SIZEpx;height:SIZEpx;background:#0E1F33;overflow:hidden}
.mid{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
svg{width:SCALEpx;height:SCALEpx}
</style></head><body><div class="mid">
<svg viewBox="0 0 512 512"><path d="M108 320c41 0 59-102 95-102s44 102 85 102c31 0 44-59 64-59s28 33 52 33" stroke="#2DD4BF" stroke-width="38" stroke-linecap="round" fill="none"/><path d="M358 154l51-43v87z" fill="#2DD4BF"/><path d="M404 204v128" stroke="#2DD4BF" stroke-width="33" stroke-linecap="round"/></svg>
</div></body></html>'''

# Play Store icon: 512x512, full-bleed rounded square (legacy 30% radius ok within alpha)
PLAY_HTML = MASKABLE_HTML  # same art, full size

# iOS: no alpha, square PNG (iOS applies its own mask), 1024
IOS_HTML = '''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0}
body{width:1024px;height:1024px;background:#0E1F33;overflow:hidden}
.mid{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
svg{width:780px;height:780px}
</style></head><body><div class="mid">
<svg viewBox="0 0 512 512"><path d="M108 320c41 0 59-102 95-102s44 102 85 102c31 0 44-59 64-59s28 33 52 33" stroke="#2DD4BF" stroke-width="38" stroke-linecap="round" fill="none"/><path d="M358 154l51-43v87z" fill="#2DD4BF"/><path d="M404 204v128" stroke="#2DD4BF" stroke-width="33" stroke-linecap="round"/></svg>
</div></body></html>'''

async def main():
    from playwright.async_api import async_playwright
    icons = '/home/z/my-project/vazhego-site/assets/icons'
    apps = '/home/z/my-project/vazhego-site/apps/assets'
    os.makedirs(apps, exist_ok=True)

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={'width': 512, 'height': 512})

        # maskable icons (safe zone 80%)
        for size, scale in [(192, 154), (512, 410)]:
            await page.set_viewport_size({'width': size, 'height': size})
            html = MASKABLE_HTML.replace('SIZE', str(size)).replace('SCALE', str(scale))
            await page.set_content(html)
            await page.screenshot(path=os.path.join(icons, f'maskable-{size}.png'),
                                  clip={'x': 0, 'y': 0, 'width': size, 'height': size})

        # Play Store 512 icon
        await page.set_viewport_size({'width': 512, 'height': 512})
        html = MASKABLE_HTML.replace('SIZE', '512').replace('SCALE', '410')
        await page.set_content(html)
        await page.screenshot(path=os.path.join(apps, 'play-icon-512.png'),
                              clip={'x': 0, 'y': 0, 'width': 512, 'height': 512})

        # iOS 1024 no-alpha icon
        await page.set_viewport_size({'width': 1024, 'height': 1024})
        await page.set_content(IOS_HTML)
        await page.screenshot(path=os.path.join(apps, 'ios-icon-1024.png'),
                              clip={'x': 0, 'y': 0, 'width': 1024, 'height': 1024})
        await browser.close()

    # verify: maskable must be full-bleed (no transparent corners matter for bg), iOS no alpha
    from PIL import Image
    for f in ['maskable-192.png', 'maskable-512.png']:
        im = Image.open(os.path.join(icons, f)).convert('RGBA')
        px = im.getpixel((1, 1))
        print(f, im.size, 'corner px:', px)
    im = Image.open(os.path.join(apps, 'ios-icon-1024.png'))
    print('ios-icon-1024', im.size, 'mode:', im.mode)
    im = Image.open(os.path.join(apps, 'play-icon-512.png'))
    print('play-icon-512', im.size)

asyncio.run(main())
