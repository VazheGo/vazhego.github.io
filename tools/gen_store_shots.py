#!/usr/bin/env python3
"""Render store screenshots for Google Play / Cafe Bazaar / App Store from the built site.
Play: phone (1080x1920), 7" tablet (1200x1920), 10" tablet (1600x2560), iOS 6.7" (1290x2796)."""
import asyncio, subprocess, time, os

BASE = 'http://localhost:8760'
ROOT = '/home/z/my-project/vazhego-site/_site'
OUT = '/home/z/my-project/vazhego-site/apps/store-assets'
FONT_CSS = '/assets/css/main.css'  # site handles fonts itself

# (device, w, h, mobile?) — Google Play requires min 2 screenshots per device type
DEVICES = [
    ('phone', 1080, 1920, True),      # Play phone
    ('tablet7', 1200, 1920, True),    # Play 7"
    ('tablet10', 1600, 2560, True),   # Play 10"
    ('ios67', 1290, 2796, True),      # App Store 6.7"
]
SHOTS = [
    ('home', '/index.html', None),
    ('prompter', '/online-teleprompter.html', 'fill+run'),
    ('dark', '/index.html', 'dark'),
    ('features', '/features.html', None),
]

async def main():
    os.makedirs(OUT, exist_ok=True)
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8760', '--directory', ROOT],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        from playwright.async_api import async_playwright
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            for dev, w, h, mobile in DEVICES:
                ctx = await browser.new_context(viewport={'width': w // 2, 'height': h // 2},
                                                is_mobile=mobile, has_touch=True, locale='fa-IR',
                                                device_scale_factor=2)
                pg = await ctx.new_page()
                for shot, path, action in SHOTS:
                    await pg.goto(BASE + path, wait_until='networkidle')
                    if action == 'dark':
                        await pg.evaluate('localStorage.setItem("vazhego.theme","dark")')
                        await pg.reload(wait_until='networkidle')
                        await pg.wait_for_timeout(400)
                    if action == 'fill+run':
                        await pg.fill('#pText', 'واژه‌گو تله‌پرامپتر فارسی\nمتن شما اینجا، با سرعت دلخواه شما اسکرول می‌شود.\nجلوی دوربین روان صحبت کنید — بدون حفظ‌کردن متن.')
                        await pg.click('#btnRun')
                        await pg.wait_for_timeout(4300)  # countdown 3s + running
                        await pg.wait_for_timeout(1500)
                    else:
                        await pg.wait_for_timeout(400)
                    full = os.path.join(OUT, f'{dev}-{shot}.png')
                    await pg.screenshot(path=full)
                await ctx.close()
            await browser.close()
    finally:
        srv.terminate()

    from PIL import Image
    for f in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, f)
        im = Image.open(p)
        h = im.convert('L').histogram()
        print(f, im.size, f'{os.path.getsize(p)//1024}KB', 'non-white:', round(1 - h[255] / sum(h), 3))

asyncio.run(main())
