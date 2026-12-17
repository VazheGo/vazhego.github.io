#!/usr/bin/env python3
"""v1.5 — favicon.svg + PWA icon PNGs from the new flat logo.

Logo geometry (flat): navy rounded tile, three script bars fading, teal play arrow.
Variants:
  - favicon.svg   : tile with margin 0 (viewBox 40)
  - maskable      : full-bleed navy, glyph scaled to 72% safe zone
  - apple-touch   : full-bleed navy (iOS rounds corners), glyph at 78%
"""
import io, os

ICONS = '/home/z/my-project/vazhego-site/assets/icons'
os.makedirs(ICONS, exist_ok=True)

GLYPH = '''<rect x="8" y="11.4" width="14" height="3.4" rx="1.7" fill="#F5F7FA"/>
<rect x="8" y="18.3" width="10" height="3.4" rx="1.7" fill="#F5F7FA" opacity=".72"/>
<rect x="8" y="25.2" width="7" height="3.4" rx="1.7" fill="#F5F7FA" opacity=".45"/>
<path d="M24.5 12.6 33.6 20l-9.1 7.4z" fill="#2DD4BF"/>'''

def svg_view(safe=1.0, bleed=True):
    """Return SVG body for a 40x40 canvas; safe<1 shrinks glyph around center (maskable)."""
    if safe == 1.0 and not bleed:
        tile = '<rect width="40" height="40" rx="11" fill="#0E1F33"/>'
        return tile + '\n' + GLYPH
    # full-bleed tile, glyph scaled around center (20,20)
    k = safe
    inner = (f'<g transform="translate(20 20) scale({k}) translate(-20 -20)">' + GLYPH + '</g>')
    return '<rect width="40" height="40" fill="#0E1F33"/>\n' + inner

# favicon.svg — rounded tile version
io.open(ICONS + '/favicon.svg', 'w', encoding='utf-8').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">\n' + svg_view() + '\n</svg>\n')
print('favicon.svg written')

# temporary variant SVGs for rendering
io.open('/tmp/icon-app.svg', 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">\n' + svg_view(0.80) + '\n</svg>')
io.open('/tmp/icon-maskable.svg', 'w').write(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">\n' + svg_view(0.66) + '\n</svg>')

# render PNGs with playwright
import asyncio
from playwright.async_api import async_playwright

SIZES = {'icon-32.png': 32, 'icon-192.png': 192, 'icon-512.png': 512,
         'apple-touch-icon.png': 180}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 600, 'height': 600}, device_scale_factor=1)
        for name, size in SIZES.items():
            src = '/tmp/icon-app.svg'
            if 'maskable' in name:
                src = '/tmp/icon-maskable.svg'
            await pg.goto('file://' + src)
            el = await pg.query_selector('svg')
            await el.screenshot(path='/tmp/_icon_raw.png')
            from PIL import Image
            im = Image.open('/tmp/_icon_raw.png').convert('RGBA')
            im = im.resize((size, size), Image.LANCZOS)
            im.save(ICONS + '/' + name, optimize=True)
            print(name, im.size)
        # maskable 192/512
        from PIL import Image
        await pg.goto('file:///tmp/icon-maskable.svg')
        el = await pg.query_selector('svg')
        await el.screenshot(path='/tmp/_icon_raw.png')
        base = Image.open('/tmp/_icon_raw.png').convert('RGBA')
        for size in (192, 512):
            base.resize((size, size), Image.LANCZOS).save(ICONS + f'/maskable-{size}.png', optimize=True)
            print(f'maskable-{size}.png', (size, size))
        await b.close()

asyncio.run(main())
print('icons regenerated')
