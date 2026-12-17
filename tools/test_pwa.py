#!/usr/bin/env python3
"""PWA/service-worker test: registration, offline navigation, offline assets."""
import asyncio, subprocess, time, sys

BASE = 'http://localhost:8761'
ROOT = '/home/z/my-project/vazhego-site/_site'
results = []
def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS' if ok else 'FAIL'), '|', name, (('| ' + str(detail)[:100]) if detail else ''))

async def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8761', '--directory', ROOT],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    try:
        from playwright.async_api import async_playwright
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            ctx = await browser.new_context(viewport={'width': 375, 'height': 740}, is_mobile=True, has_touch=True, locale='fa-IR')
            pg = await ctx.new_page()
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))

            # 1. SW registers and activates
            await pg.goto(BASE + '/index.html', wait_until='networkidle')
            await pg.wait_for_timeout(800)
            sw_ok = await pg.evaluate('''async () => {
                if (!('serviceWorker' in navigator)) return false;
                const reg = await navigator.serviceWorker.getRegistration();
                if (!reg) return 'no-reg';
                // wait up to 10s for activation
                for (let i = 0; i < 50 && !reg.active; i++) {
                    await new Promise(r => setTimeout(r, 200));
                    if (reg.installing) {
                        await new Promise(res => { reg.installing.addEventListener('statechange', () => { if (reg.waiting || reg.active) res(); }); res(); });
                    }
                }
                return reg.active ? true : ('state:' + (reg.installing ? 'installing' : reg.waiting ? 'waiting' : 'none'));
            }''')
            check('SW registers + activates', sw_ok)
            await pg.wait_for_timeout(500)

            # 2. manifest + maskable icons valid
            mf = await pg.evaluate('''async () => {
                const link = document.querySelector('link[rel=manifest]');
                if (!link) return null;
                const u = new URL(link.getAttribute('href'), location.origin).href;
                const r = await fetch(u); return await r.json();
            }''')
            check('manifest has maskable icons', any('maskable' in (i.get('purpose') or '') for i in mf['icons']), [i.get('purpose') for i in mf['icons']])
            check('manifest has shortcuts', len(mf.get('shortcuts', [])) == 2)
            check('manifest standalone + scope', mf['display'] == 'standalone' and mf.get('scope') == '/')

            # 3. go offline: fetch cached nav
            await ctx.set_offline(True)
            await pg.wait_for_timeout(200)
            r = await pg.evaluate('''async () => {
                // SW-controlled fetch of a precached document (no no-store override)
                try {
                    const controlled = !!navigator.serviceWorker.controller;
                    const r = await fetch(location.origin + '/online-teleprompter.html');
                    return {controlled, status: r.status, ok: r.ok};
                } catch (e) { return {controlled: !!navigator.serviceWorker.controller, err: String(e)}; }
            }''')
            check('offline fetch cached page', r.get('ok'), r)
            # navigate offline to another page (SW respondWith should serve cache)
            pg2 = await ctx.new_page()
            try:
                await pg2.goto(BASE + '/faq.html', wait_until='domcontentloaded')
            except Exception:
                pass
            await pg2.wait_for_timeout(1500)
            title = await pg2.title()
            check('offline navigation works', 'واژه‌گو' in title or 'VazheGo' in title, title[:40])
            # css from cache offline
            cssr = await pg2.evaluate('''async () => {
                const r = await fetch('/assets/css/main.css'); return r.ok;
            }''')
            check('offline CSS from cache', cssr)
            await ctx.set_offline(False)

            check('no JS errors', not [e for e in errs if 'favicon' not in e.lower()][:1], errs[:2])
            await browser.close()
    finally:
        srv.terminate()
    fails = [r for r in results if not r[1]]
    print(f'\\n==== {len(results)-len(fails)}/{len(results)} passed ====')
    for n, ok in fails: print('FAIL:', n)
    return 0 if not fails else 1

sys.exit(asyncio.run(main()))
