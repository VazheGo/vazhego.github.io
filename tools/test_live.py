#!/usr/bin/env python3
"""Live-site E2E: real browser against https://vazhego.github.io — render, prompter engine,
theme toggle, SW on production origin, responsive at mobile/tablet sizes."""
import asyncio, sys

BASE = 'https://vazhego.github.io'
results = []
def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS' if ok else 'FAIL'), '|', name, (('| ' + str(detail)[:90]) if detail else ''))

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        browser = await pw.chromium.launch()

        # --- functional on live origin ---
        ctx = await browser.new_context(viewport={'width': 1280, 'height': 800}, locale='fa-IR')
        pg = await ctx.new_page()
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))

        await pg.goto(BASE, wait_until='networkidle')
        check('live home renders (fa title)', 'واژه‌گو' in await pg.title())
        check('Vazirmatn font loaded', await pg.evaluate('''async () => {
            await document.fonts.ready;
            return document.fonts.check('16px Vazirmatn');
        }'''))

        # prompter live
        await pg.goto(BASE + '/online-teleprompter.html', wait_until='networkidle')
        await pg.fill('#pText', 'تست زنده از سایت آنلاین')
        await pg.click('#btnRun')
        await pg.wait_for_timeout(4300)
        y = await pg.evaluate("document.getElementById('runText').getBoundingClientRect().top")
        check('live prompter scrolls after countdown', y > 40, f'runText top={round(y)}')
        await pg.keyboard.press('Escape')

        # theme toggle live
        theme = await pg.evaluate('localStorage.getItem("vazhego.theme")')
        await pg.click('#themeToggle')
        await pg.wait_for_timeout(200)
        theme2 = await pg.evaluate('document.documentElement.getAttribute("data-theme")')
        check('live theme toggle works', theme2 in ('dark', 'light'), theme2)

        # SW on production origin
        sw = await pg.evaluate('''async () => {
            if (!('serviceWorker' in navigator)) return 'unsupported';
            for (let i = 0; i < 40; i++) {
                const regs = await navigator.serviceWorker.getRegistrations();
                if (regs.some(r => r.active)) return 'active';
                await new Promise(r => setTimeout(r, 250));
            }
            return 'not-active';
        }''')
        check('service worker active on live origin', sw == 'active', sw)

        # offline on live origin!
        await pg.wait_for_timeout(500)
        await ctx.set_offline(True)
        await pg.wait_for_timeout(300)
        try:
            pg2 = await ctx.new_page()
            await pg2.goto(BASE + '/faq.html', wait_until='domcontentloaded')
            t = await pg2.title()
            check('LIVE OFFLINE navigation works (SW serving cache)', 'واژه‌گو' in t or 'VazheGo' in t, t[:40])
        except Exception as e:
            check('LIVE OFFLINE navigation works (SW serving cache)', False, str(e)[:60])
        await ctx.set_offline(False)

        check('no JS errors on live', not errs, errs[:2])
        await ctx.close()

        # --- responsive on live ---
        for name, w, h in [('mobile-375', 375, 740), ('mobile-320', 320, 568), ('tablet-768', 768, 1024), ('tablet-1024', 1024, 768)]:
            ctx2 = await browser.new_context(viewport={'width': w, 'height': h}, is_mobile=(w < 500), has_touch=(w < 800))
            p2 = await ctx2.new_page()
            await p2.goto(BASE, wait_until='networkidle')
            ov = await p2.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
            check(f'live responsive {name} no overflow', ov <= 1, f'overflow={ov}')
            await ctx2.close()
        await browser.close()

    fails = [r for r in results if not r[1]]
    print(f'\n==== {len(results)-len(fails)}/{len(results)} LIVE checks passed ====')
    for n, _ in fails: print('FAIL:', n)
    return 0 if not fails else 1

sys.exit(asyncio.run(main()))
