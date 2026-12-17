#!/usr/bin/env python3
"""Responsive audit: test fa/en pages at mobile/tablet/desktop sizes, find overflow & layout bugs."""
import asyncio, subprocess, time, sys

BASE = 'http://localhost:8741'
ROOT = '/home/z/my-project/vazhego-site/_site'
PAGES = ['/index.html', '/online-teleprompter.html', '/features.html', '/faq.html', '/about.html', '/privacy.html', '/terms.html',
         '/en.html', '/en/online-teleprompter.html', '/en/features.html', '/en/faq.html', '/en/about.html']
SIZES = [
    ('mobile-sm', 320, 568),   # iPhone SE
    ('mobile', 375, 667),      # iPhone 12/13 mini
    ('mobile-lg', 414, 896),   # iPhone 11 Pro Max
    ('tablet', 768, 1024),     # iPad portrait
    ('tablet-lg', 1024, 768),  # iPad landscape
    ('desktop', 1280, 800),
]

async def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8741', '--directory', ROOT],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.2)
    issues = []
    try:
        from playwright.async_api import async_playwright
        async with async_playwright() as pw:
            browser = await pw.chromium.launch()
            for sname, w, h in SIZES:
                ctx = await browser.new_context(viewport={'width': w, 'height': h}, is_mobile=(w < 500), has_touch=(w < 800), locale='fa-IR')
                pg = await ctx.new_page()
                for path in PAGES:
                    await pg.goto(BASE + path, wait_until='networkidle')
                    label = f'{sname}({w}px) {path}'
                    # horizontal overflow?
                    ov = await pg.evaluate('''() => {
                        const doc = document.documentElement;
                        const body = document.body;
                        const sw = Math.max(doc.scrollWidth, body ? body.scrollWidth : 0);
                        return sw - doc.clientWidth;
                    }''')
                    if ov > 1:
                        # find the offending element
                        culprit = await pg.evaluate('''() => {
                        const vw = document.documentElement.clientWidth;
                        let worst = null, worstR = 0;
                        document.querySelectorAll('*').forEach(el => {
                            const r = el.getBoundingClientRect();
                            if (r.width > 0 && (r.right > vw + 1 || r.left < -1)) {
                                const over = Math.max(r.right - vw, -r.left);
                                if (over > worstR) { worstR = over; worst = el.tagName + '.' + (el.className || '') + ' w=' + Math.round(r.width); }
                            }
                        });
                        return worst || 'unknown';
                    }''')
                        issues.append(f'OVERFLOW {label}: +{ov}px -> {culprit}')
                    # min font size sanity (readable)
                    # tap targets >= 40px on mobile (theme/lang/burger)
                    if w < 500:
                        smallbtn = await pg.evaluate('''() => {
                        const out = [];
                        document.querySelectorAll('button, a.btn').forEach(el => {
                            const r = el.getBoundingClientRect();
                            if (r.height > 0 && r.height < 30) out.push(el.id + ':' + Math.round(r.height) + 'px');
                        });
                        return out;
                    }''')
                        if smallbtn:
                            issues.append(f'TINY TARGETS {label}: {smallbtn[:3]}')
                await ctx.close()
            await browser.close()
    finally:
        srv.terminate()
    print('==== RESPONSIVE ISSUES ====')
    if not issues:
        print('NONE — all sizes clean')
    for i in issues:
        print(' -', i)
    return 0

sys.exit(asyncio.run(main()))
