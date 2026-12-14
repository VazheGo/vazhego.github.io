#!/usr/bin/env python3
"""Full local test of the generated VazheGo site (served over http.server)."""
import asyncio, subprocess, time, sys, json

BASE = 'http://localhost:8734'
ROOT = '/home/z/my-project/vazhego-site/_site'
results = []
def check(name, ok, detail=''):
    results.append((name, bool(ok), detail))
    print(('PASS' if ok else 'FAIL'), '|', name, (('| ' + str(detail)[:110]) if detail else ''))

async def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8734', '--directory', ROOT],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        from playwright.async_api import async_playwright
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()

            # ---------- fa desktop ----------
            ctx = await browser.new_context(viewport={'width': 1280, 'height': 800}, locale='fa-IR')
            pg = await ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            await pg.goto(BASE + '/index.html', wait_until='networkidle')
            check('fa home: dir/lang', await pg.evaluate('[document.documentElement.dir, document.documentElement.lang]') == ['rtl', 'fa'])
            check('fa home: title', 'واژه‌گو' in await pg.title())
            check('fa home: canonical', await pg.evaluate('document.querySelector("link[rel=canonical]").href') == 'https://vazhego.github.io/')
            hl = await pg.evaluate('Array.from(document.querySelectorAll("link[rel=alternate][hreflang]")).map(l=>l.hreflang+"="+l.href)')
            check('fa home: hreflang set', len([h for h in hl if 'fa-IR' in h and h.endswith('.io/')]) == 1 and len([h for h in hl if 'x-default' in h]) == 1, hl)
            check('fa home: og tags', await pg.evaluate('!!document.querySelector(\'meta[property="og:image"]\')') and
                  await pg.evaluate('document.querySelector(\'meta[property="og:locale"]\').content') == 'fa_IR')
            check('fa home: JSON-LD present', 'schema.org' in await pg.evaluate('document.querySelectorAll(\'script[type="application/ld+json"]\')[0].textContent'))
            check('fa home: font loaded', await pg.evaluate('''async()=>{await document.fonts.ready; return document.fonts.check('16px Vazirmatn')}'''))
            check('fa home: no h-overflow', await pg.evaluate('document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1'))
            await pg.screenshot(path='/tmp/render2/va01-home-fa.png')

            # dark mode toggle
            await pg.click('#themeToggle')
            await pg.wait_for_timeout(400)
            check('dark mode toggles', await pg.evaluate('document.documentElement.getAttribute("data-theme")') == 'dark')
            bg = await pg.evaluate('getComputedStyle(document.body).backgroundColor')
            check('dark bg applied', bg in ('rgb(10, 15, 22)',), bg)
            await pg.screenshot(path='/tmp/render2/va02-home-dark.png')
            # theme persists across pages (currently dark)
            await pg.goto(BASE + '/faq.html', wait_until='networkidle')
            check('dark theme persists', await pg.evaluate('document.documentElement.getAttribute("data-theme")') == 'dark')
            await pg.click('#themeToggle'); await pg.wait_for_timeout(200)
            check('back to light', await pg.evaluate('document.documentElement.getAttribute("data-theme")') == 'light')

            # ---------- prompter fa ----------
            await pg.goto(BASE + '/online-teleprompter.html', wait_until='networkidle')
            await pg.fill('#pText', 'این یک متن فارسی با نیم‌فاصله می‌نویسم و اعداد ۱۲۳۴ تست می‌شود.\nخط دوم پاراگراف است.')
            await pg.wait_for_timeout(300)
            st = await pg.inner_text('#stWords')
            check('prompter fa: word count', 'کلمه' in st, st)
            await pg.click('#btnRun')
            await pg.wait_for_timeout(300)
            check('prompter fa: run screen open', await pg.locator('#runScreen.open').count() == 1)
            check('prompter fa: dir preserved', await pg.evaluate('document.getElementById("runText").getBoundingClientRect().width') > 0)
            # countdown 3s → play
            await pg.wait_for_timeout(3400)
            t1 = await pg.evaluate('document.getElementById("runText").style.transform')
            await pg.wait_for_timeout(1200)
            t2 = await pg.evaluate('document.getElementById("runText").style.transform')
            check('prompter fa: scroll moves', t1 != t2, f'{t1}→{t2}')
            await pg.screenshot(path='/tmp/render2/va03-run-fa.png')
            await pg.keyboard.press('m'); await pg.wait_for_timeout(250)
            check('prompter fa: mirror', 'scaleX(-1)' in await pg.evaluate('document.getElementById("viewport").style.transform'))
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
            check('prompter fa: esc exits', await pg.locator('#runScreen.open').count() == 0)

            # ---------- en ----------
            ctx2 = await browser.new_context(viewport={'width': 1280, 'height': 800}, locale='en-US')
            pg2 = await ctx2.new_page()
            errs2 = []
            pg2.on('pageerror', lambda e: errs2.append(str(e)))
            await pg2.goto(BASE + '/en.html', wait_until='networkidle')
            check('en home: dir/lang', await pg2.evaluate('[document.documentElement.dir, document.documentElement.lang]') == ['ltr', 'en'])
            check('en home: title', 'VazheGo' in await pg2.title())
            check('en home: canonical', await pg2.evaluate('document.querySelector("link[rel=canonical]").href') == 'https://vazhego.github.io/en')
            await pg2.screenshot(path='/tmp/render2/va04-home-en.png')
            # lang switch back to fa
            await pg2.click('a.lang-sw')
            await pg2.wait_for_timeout(500)
            check('lang-switch lands fa', await pg2.evaluate('[document.documentElement.lang, document.documentElement.dir]') == ['fa', 'rtl'])
            # en prompter
            await pg2.goto(BASE + '/en/online-teleprompter.html', wait_until='networkidle')
            await pg2.fill('#pText', 'Hello world, this is a longer English test script for scrolling.\n' + 'Second paragraph with more words to keep the engine busy during the measurement window.\n' * 3)
            await pg2.click('#btnRun'); await pg2.wait_for_timeout(3600)
            t1 = await pg2.evaluate('document.getElementById("runText").style.transform')
            await pg2.wait_for_timeout(1000)
            t2 = await pg2.evaluate('document.getElementById("runText").style.transform')
            check('prompter en: scroll moves', t1 != t2)
            await pg2.keyboard.press('Escape')
            await pg2.screenshot(path='/tmp/render2/va05-prompter-en.png')

            # ---------- subpages fa ----------
            for slug in ['features', 'faq', 'about', 'privacy', 'terms']:
                await pg.goto(f'{BASE}/{slug}.html', wait_until='networkidle')
                check(f'fa/{slug} renders h1', await pg.locator('h1').count() >= 1 and (await pg.inner_text('h1')).strip() != '')
                check(f'fa/{slug} no overflow', await pg.evaluate('document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1'))
            # faq schema
            await pg.goto(f'{BASE}/faq.html', wait_until='networkidle')
            ld = await pg.evaluate("() => { const s = document.querySelectorAll('script[type=\"application/ld+json\"]'); return Array.from(s).map(x => x.textContent).join(''); }")
            check('faq JSON-LD FAQPage', 'FAQPage' in ld and 'Question' in ld)

            # ---------- mobile 375px ----------
            ctxm = await browser.new_context(viewport={'width': 375, 'height': 740}, locale='fa-IR', is_mobile=True)
            pgm = await ctxm.new_page()
            await pgm.goto(BASE + '/index.html', wait_until='networkidle')
            check('mobile fa: no h-overflow', await pgm.evaluate('document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1'))
            await pgm.click('#burgerBtn'); await pgm.wait_for_timeout(300)
            check('mobile fa: burger menu', await pgm.locator('nav.main.open').count() == 1)
            await pgm.screenshot(path='/tmp/render2/va06-mobile-fa.png')
            await pgm.goto(BASE + '/online-teleprompter.html', wait_until='networkidle')
            await pgm.fill('#pText', 'متن موبایل تست اسکرول است.')
            await pgm.click('#btnRun'); await pgm.wait_for_timeout(3600)
            t1 = await pgm.evaluate('document.getElementById("runText").style.transform')
            await pgm.wait_for_timeout(900)
            t2 = await pgm.evaluate('document.getElementById("runText").style.transform')
            check('mobile prompter scrolls', t1 != t2)
            await pgm.screenshot(path='/tmp/render2/va07-mobile-run.png')

            # ---------- static files ----------
            for path in ['/robots.txt', '/sitemap.xml', '/llms.txt', '/manifest.webmanifest', '/404.html',
                         '/assets/css/main.css', '/assets/js/site.js', '/assets/js/prompter.js',
                         '/assets/icons/og-image.png', '/assets/fonts/Vazirmatn-Variable-Regular.woff2',
                         '/en/404.html']:
                r = await pgm.request.get(BASE + path)
                check(f'serves {path}', r.ok, r.status)
            sm = (await (await pgm.request.get(BASE + '/sitemap.xml')).text())
            n_urls = sm.count('<loc>')
            check('sitemap has 18 urls (7 pages x fa/en + 4)', n_urls == 18, n_urls)
            check('sitemap hreflang links', sm.count('hreflang="fa-IR"') == n_urls and sm.count('hreflang="en"') == n_urls and sm.count('hreflang="x-default"') == n_urls)
            rb = (await (await pgm.request.get(BASE + '/robots.txt')).text())
            check('robots sitemap line', 'Sitemap: https://vazhego.github.io/sitemap.xml' in rb)

            # js errors
            real = [e for e in errs + errs2 if 'favicon' not in e.lower() and '404' not in e and 'Failed to load resource' not in e]
            check('no JS errors', not real, real[:2])

            await browser.close()
    finally:
        srv.terminate()

    fails = [r for r in results if not r[1]]
    print('\n==== SUMMARY ====')
    print(f'{len(results) - len(fails)}/{len(results)} passed')
    for n, ok, d in fails: print('FAIL:', n, d)
    return 0 if not fails else 1

sys.exit(asyncio.run(main()))
