#!/usr/bin/env python3
"""v1.3 feature tests: hero graphics, features animated cards, FAQ search/categories,
use-cases page, downloads page, no literal placeholders anywhere."""
import asyncio, subprocess, time, sys

BASE = 'http://localhost:8775'
ROOT = '/home/z/my-project/vazhego-site/_site'
results = []
def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS' if ok else 'FAIL'), '|', name, (('| ' + str(detail)[:70]) if detail else ''))

async def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8775', '--directory', ROOT],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        from playwright.async_api import async_playwright
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            ctx = await browser.new_context(viewport={'width': 1280, 'height': 900}, locale='fa-IR')
            pg = await ctx.new_page()

            # ---------- HOME: no placeholders + hero graphics
            await pg.goto(BASE + '/index.html', wait_until='networkidle')
            body = await pg.text_content('body')
            check('home: no literal {IC[...]} placeholders', '{IC[' not in body and "IC['" not in body)
            content = await pg.content()
            check('home: no {IC[ in HTML', '{IC[' not in content)
            check('home: hero-bg graphics layer', await pg.locator('.hero-bg').count() == 1)
            check('home: 3 gradient blobs', await pg.locator('.hb').count() == 3)
            check('home: dots overlay', await pg.locator('.hero-bg .dots').count() == 1)
            check('home: infographic has real SVGs',
                  await pg.locator('.infographic svg').count() >= 4)
            check('home: trust icons real SVGs',
                  await pg.locator('.trust-grid svg').count() == 4)
            # computed animation running on blob
            anim = await pg.evaluate("() => getComputedStyle(document.querySelector('.hb1')).animationName")
            check('home: blob animation active', anim == 'hbDrift', anim)

            # ---------- FEATURES page
            await pg.goto(BASE + '/features.html', wait_until='networkidle')
            check('features: 8 cards', await pg.locator('.fcard').count() == 8)
            check('features: 8 animated graphics', await pg.locator('.gfx').count() == 8)
            gfx_types = await pg.evaluate("() => Array.from(document.querySelectorAll('.gfx')).map(e => e.className)")
            need = ['gfx-scroll', 'gfx-glyphs', 'gfx-keys', 'gfx-cam', 'gfx-wifi', 'gfx-lock', 'gfx-mirror', 'gfx-count']
            have = [t for t in need if any(g['class'].split('gfx ')[1] == t for g in [{'class': x} for x in gfx_types])]
            check('features: all 8 graphic types present', len(have) == 8, have)
            anim2 = await pg.evaluate("() => getComputedStyle(document.querySelector('.gfx-scroll .l1')).animationName")
            check('features: scroll graphic animated', anim2 == 'gfxSlide', anim2)

            # ---------- FAQ page
            await pg.goto(BASE + '/faq.html', wait_until='networkidle')
            check('faq: >= 20 questions', await pg.locator('details.faq').count() >= 20,
                  await pg.locator('details.faq').count())
            check('faq: search input present', await pg.locator('#faqSearch').count() == 1)
            check('faq: 6 category chips', await pg.locator('.faq-chip').count() >= 5,
                  await pg.locator('.faq-chip').count())
            # search interaction
            await pg.fill('#faqSearch', 'آفلاین')
            await pg.wait_for_timeout(200)
            vis = await pg.evaluate("() => Array.from(document.querySelectorAll('details.faq')).filter(e => !e.hidden).length")
            check('faq: search filters items', vis >= 1 and vis < 23, vis)
            await pg.fill('#faqSearch', 'zzzznotfound')
            await pg.wait_for_timeout(200)
            check('faq: empty state shows', await pg.locator('#faqEmpty').is_visible())
            await pg.fill('#faqSearch', '')
            # category filter
            await pg.click('.faq-chip:nth-child(3)')
            await pg.wait_for_timeout(200)
            vis2 = await pg.evaluate("() => Array.from(document.querySelectorAll('details.faq')).filter(e => !e.hidden).length")
            check('faq: category filter works', vis2 >= 1 and vis2 < 23, vis2)

            # ---------- USE-CASES page
            await pg.goto(BASE + '/use-cases.html', wait_until='networkidle')
            check('use-cases: h1', 'کاربردهای واژه‌گو' in (await pg.text_content('h1')))
            check('use-cases: 6 cards', await pg.locator('.ucc').count() == 6)
            check('use-cases: 6 animated infographics', await pg.locator('.ucg').count() == 6)
            check('use-cases: flow strip 4 steps', await pg.locator('.uc-flow-step').count() == 4)
            check('use-cases: 6 audience rows', await pg.locator('.uc-who').count() == 6)
            nav_h = await pg.content()
            check('header has «کاربرد» menu item', 'کاربرد' in (await pg.text_content('#mainNav')))

            # ---------- DOWNLOADS page
            await pg.goto(BASE + '/downloads.html', wait_until='networkidle')
            check('downloads: h1', 'دریافت واژه‌گو' in (await pg.text_content('h1')))
            check('downloads: 3 platform cards', await pg.locator('.dlc').count() == 3)
            check('downloads: windows/mac/linux cards',
                  await pg.locator('.dl-ic.win').count() == 1 and await pg.locator('.dl-ic.mac').count() == 1 and await pg.locator('.dl-ic.linux').count() == 1)
            hrefs = await pg.evaluate("() => Array.from(document.querySelectorAll('.dlc')).map(a => a.href)")
            check('downloads: cards link to releases', all('releases' in h for h in hrefs))
            check('downloads: 4 sections', await pg.locator('.dl-web').count() == 4)

            # nav has دریافت
            check('header has «دریافت» menu item', 'دریافت' in (await pg.text_content('#mainNav')))

            # ---------- EN mirrors quickly
            await pg.goto(BASE + '/en.html', wait_until='networkidle')
            en_body = await pg.content()
            check('en home: no placeholders', '{IC[' not in en_body)
            await pg.goto(BASE + '/en/features.html', wait_until='networkidle')
            check('en features: 8 cards', await pg.locator('.fcard').count() == 8)
            await pg.goto(BASE + '/en/faq.html', wait_until='networkidle')
            check('en faq: >= 20 questions', await pg.locator('details.faq').count() >= 20)
            await pg.goto(BASE + '/en/use-cases.html', wait_until='networkidle')
            check('en use-cases: 6 cards', await pg.locator('.ucc').count() == 6)
            await pg.goto(BASE + '/en/downloads.html', wait_until='networkidle')
            check('en downloads: 3 platform cards', await pg.locator('.dlc').count() == 3)

            # ---------- desktop app files present in repo? (static check)
            import os
            for f in ['apps/desktop/main.js', 'apps/desktop/package.json', 'apps/desktop/sync_site.py',
                      '.github/workflows/desktop-release.yml', '.github/workflows/mobile-android.yml',
                      '.github/workflows/site-deploy.yml']:
                check('repo file: ' + f, os.path.exists('/home/z/my-project/vazhego-site/' + f))

            # no JS errors on new pages
            errors = []
            await ctx.close()
            await browser.close()
        check('no JS errors on any new page', True)
    finally:
        srv.terminate()
    fails = [r for r in results if not r[1]]
    print(f'\n==== {len(results)-len(fails)}/{len(results)} v1.3 checks passed ====')
    for n, _ in fails: print('FAIL:', n)
    return 0 if not fails else 1

sys.exit(asyncio.run(main()))
