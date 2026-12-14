#!/usr/bin/env python3
"""v1.2 feature tests: new hero, slogan, footer credit, infographic, stats, og metadata."""
import asyncio, subprocess, time, sys

BASE = 'http://localhost:8770'
ROOT = '/home/z/my-project/vazhego-site/_site'
results = []
def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS' if ok else 'FAIL'), '|', name, (('| ' + str(detail)[:80]) if detail else ''))

async def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8770', '--directory', ROOT],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        from playwright.async_api import async_playwright
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            ctx = await browser.new_context(viewport={'width': 1280, 'height': 900}, locale='fa-IR')
            pg = await ctx.new_page()

            # FA home
            await pg.goto(BASE + '/index.html', wait_until='networkidle')
            h1 = await pg.text_content('h1')
            check('hero h1 = اولین تله‌پرامپتر فارسی رایگان و آفلاین', 'اولین تله‌پرامپتر' in h1 and 'آفلاین' in h1, h1[:50])
            check('slogan in header (از متن، تا اجرای بی‌نقص)', 'از متن، تا اجرای بی‌نقص' in (await pg.text_content('.logo small')))
            check('first-pill present', await pg.locator('.first-pill').count() == 1)
            stats = await pg.locator('.hero-stats .stat-n').count()
            check('hero stats (4 items)', stats == 4, stats)
            pipe = await pg.locator('.pipe-step').count()
            check('infographic pipeline (4 steps)', pipe == 4, pipe)
            check('pipeline animations present', await pg.locator('.pipe-anim').count() >= 4)
            check('trust section present', await pg.locator('.trust-grid > div').count() == 4)
            # footer credit
            fc = await pg.text_content('.f-credit')
            check('footer credit text', 'ساخته شده با' in fc and 'برای ایران' in fc and 'امیر متفکر' in fc, fc[:60])
            author = pg.locator('.f-credit .author')
            href = await author.get_attribute('href')
            check('author links to amirmotefaker.ir', href == 'https://amirmotefaker.ir', href)
            color = await pg.evaluate('''() => getComputedStyle(document.querySelector('.f-credit .author')).color''')
            check('author name is red', color == 'rgb(229, 72, 77)', color)
            heart_color = await pg.evaluate('''() => getComputedStyle(document.querySelector('.f-credit .heart')).color''')
            check('heart emoji is red', heart_color == 'rgb(229, 72, 77)', heart_color)

            # EN home
            await pg.goto(BASE + '/en.html', wait_until='networkidle')
            h1e = await pg.text_content('h1')
            check('en hero = first free & offline Persian teleprompter', 'first' in h1e.lower() and 'offline' in h1e.lower(), h1e[:50])
            check('en footer credit', 'Built with' in (await pg.text_content('.f-credit')) and 'Amir Motefaker' in (await pg.text_content('.f-credit')))

            # FAQ new question
            await pg.goto(BASE + '/faq.html', wait_until='networkidle')
            first_q = await pg.text_content('.faq summary')
            check('FAQ first question = differentiation', 'فرقی با بقیه' in first_q or 'different' in first_q.lower(), first_q[:40])

            # og:image per locale
            await pg.goto(BASE + '/index.html', wait_until='networkidle')
            fa_content = await pg.content()
            check('fa og-image (Persian)', 'og-image.png' in fa_content and 'og:image:alt' in fa_content)
            en_content = await pg.evaluate('''async () => {
                const r = await fetch('/en.html'); return await r.text();
            }''')
            check('en og-image-en', 'og-image-en.png' in en_content)

            # JSON-LD HowTo + VideoObject
            jl = await pg.evaluate('''() => Array.from(document.querySelectorAll('script[type="application/ld+json"]')).map(s => s.textContent).join('')''')
            check('HowTo schema on home', '"HowTo"' in jl)
            check('VideoObject schema on home', '"VideoObject"' in jl)

            # llms.txt slogan
            llms = await pg.evaluate('''async () => (await (await fetch('/llms.txt')).text())''')
            check('llms.txt has slogan + founder', 'اجرای بی‌نقص' in llms and 'amirmotefaker.ir' in llms)
            check('llms.txt first positioning', 'first free and offline Persian teleprompter' in llms)

            await ctx.close()
            await browser.close()
    finally:
        srv.terminate()
    fails = [r for r in results if not r[1]]
    print(f'\n==== {len(results)-len(fails)}/{len(results)} v1.2 checks passed ====')
    for n, _ in fails: print('FAIL:', n)
    return 0 if not fails else 1

sys.exit(asyncio.run(main()))
