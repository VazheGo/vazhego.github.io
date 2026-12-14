#!/usr/bin/env python3
"""
VazheGo bilingual site generator (fa + en) with full SEO/GEO.
Generates static HTML pages, sitemap.xml, robots.txt, llms.txt,
manifest.webmanifest, 404.html, and structured data (JSON-LD).
"""
import os, json, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_site')          # deployable output at repo root
SITE_URL = 'https://vazhego.github.io'

FA_DIGITS = '۰۱۲۳۴۵۶۷۸۹'
def fa(n): return ''.join(FA_DIGITS[int(c)] if c.isdigit() else c for c in str(n))

# ---------------------------------------------------------------- logo svg
# New brand mark: a pen-nib whose stroke flows into speech waves — «واژه» spoken on camera.
LOGO = '''<svg class="mark" viewBox="0 0 40 40" fill="none" aria-hidden="true">
<rect x="1.5" y="1.5" width="37" height="37" rx="10" fill="#0E1F33"/>
<path d="M8.5 24.5c2.6 0 3.7-6.4 5.9-6.4 2.2 0 2.7 6.4 5.3 6.4 1.9 0 2.7-3.7 4-3.7 1.1 0 1.7 2 3.1 2" stroke="#2DD4BF" stroke-width="2.4" stroke-linecap="round" fill="none"/>
<path d="M25.2 13.5l3.8-3.2v6.4z" fill="#2DD4BF"/>
<path d="M27.4 19.8c1.3 0 2.1 1.8 3.5 1.8M27.4 23.4c.9 0 1.4 1.2 2.3 1.2" stroke="#2DD4BF" stroke-width="1.7" stroke-linecap="round"/>
</svg>'''

IC = {
 'scroll':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 4v16M5 12l7 7 7-7"/></svg>',
 'fa':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 19V6l6 8 6-8v13"/></svg>',
 'rec':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="13" height="10" rx="2"/><path d="m15 10 5-3v10l-5-3"/></svg>',
 'off':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 3v10m0 0 4-4m-4 4-4-4"/><path d="M4 17v3h16v-3"/></svg>',
 'ctl':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 8v4l3 2"/></svg>',
 'key':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="4" y="10" width="16" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/></svg>',
 'bolt':'<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M13 2 3 14h7l-1 8 11-13h-7l1-7z"/></svg>',
 'globe':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18 15 15 0 0 1 0-18z"/></svg>',
 'heart':'<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M12 21s-8-4.9-10.5-9.2C-.6 7.6 2.3 3 6.7 3c2.4 0 4.2 1.3 5.3 3 1.1-1.7 2.9-3 5.3-3 4.4 0 7.3 4.6 5.2 8.8C20 16.1 12 21 12 21z"/></svg>',
 'shield':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5l-8-3z"/></svg>',
 'cam':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="13" height="10" rx="2"/><path d="m15 10 5-3v10l-5-3"/><circle cx="8.5" cy="12" r="2.2"/></svg>',
 'doc':'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 2h9l5 5v15H6z"/><path d="M15 2v5h5M9 12h6M9 16h6"/></svg>',
}

# ---------------------------------------------------------------- content
# SLOGAN: «از متن، تا اجرای بی‌نقص» — short, professional, works in EN as "From script to flawless delivery"
T = {
 'fa': {
   'brand': 'واژه‌گو', 'tag': 'از متن، تا اجرای بی‌نقص', 'title_home': 'واژه‌گو — اولین تله‌پرامپتر فارسی رایگان و آفلاین',
   'h1': 'اولین تله‌پرامپتر <em>فارسیِ</em> رایگان و آفلاین',
   'lead': 'واژه‌گو متن شما را جلوی دوربین اجرا می‌کند: اسکرول روان، نیم‌فاصله و اعداد فارسیِ درست و کارکرد کامل بدون اینترنت. بدون نصب، بدون حساب، بدون ارسال متن به هیچ سروری.',
   'first_pill': 'اولین تله‌پرامپتر فارسیِ رایگان و آفلاین',
   'cta': 'شروع اجرا — بدون نصب', 'cta2': 'متن‌ها و امکانات',
   'b1': ('۱۰۰٪','دسترسی آفلاین'), 'b2': ('بدون','نیاز به حساب'), 'b3': ('RTL','فارسی صحیح'), 'b4': ('محلی','حریم خصوصی'),
   'nav': {'home':'خانه','prompter':'تله‌پرامپتر آنلاین','features':'امکانات','faq':'پرسش‌ها','about':'درباره'},
   'demo_bar': 'اجرای زنده · واژه‌گو',
   'demo': ['سلام به همهٔ بینندگان عزیز؛','امروز قراره دربارهٔ «واژه‌گو» حرف بزنیم؛','تله‌پرامپتری که اجرای متن جلوی دوربین را ساده می‌کند.','<span class="cur">اسکرول با سرعتِ شما هماهنگ می‌شود؛</span>','وقتی مکث می‌کنید، متن هم مکث می‌کند.','نیم‌فاصله، اعداد فارسی و متن ترکیبی درست نمایش داده می‌شوند.','پس شروع کنیم!'],
   'stats': [('۱۰','سطح سرعت اسکرول'), ('۱۰۰٪','آفلاین بعد از اولین اجرا'), ('۰','دادهٔ جمع‌آوری‌شده'), ('۲','زبان: فارسی و انگلیسی')],
 },
 'en': {
   'brand': 'VazheGo', 'tag': 'From script to flawless delivery', 'title_home': 'VazheGo — The first free & offline Persian teleprompter',
   'h1': 'The first <em>free & offline</em> Persian teleprompter',
   'lead': 'VazheGo performs your script on camera: smooth scrolling, correct half-spaces and Persian digits, and full offline capability. No install, no account — your script never leaves your browser.',
   'first_pill': 'The first free & offline Persian teleprompter',
   'cta': 'Start prompting — no install', 'cta2': 'Features',
   'b1': ('100%','offline capable'), 'b2': ('No','account needed'), 'b3': ('RTL','done right'), 'b4': ('Local','privacy-first'),
   'nav': {'home':'Home','prompter':'Online Teleprompter','features':'Features','faq':'FAQ','about':'About'},
   'demo_bar': 'Live preview · VazheGo',
   'demo': ['Hello and welcome!','Today we are talking about VazheGo —','a teleprompter that makes on-camera delivery simple.','<span class="cur">The scroll follows your pace;</span>','pause, and the text pauses with you.','Half-spaces, Persian digits and mixed text render correctly.','Let’s begin!'],
   'stats': [('10','scroll speed levels'), ('100%','offline after first load'), ('0','data collected'), ('2','languages: fa + en')],
 }
}

def lang_dir(l): return 'rtl' if l == 'fa' else 'ltr'

# ---------------------------------------------------------------- page registry
# (slug, {fa: {title, desc}, en: {title, desc}})
PAGES = {
  'index': {'fa': {'title': 'واژه‌گو — اولین تله‌پرامپتر فارسی رایگان و آفلاین | اجرای متن جلوی دوربین',
                   'desc': 'اولین تله‌پرامپتر فارسیِ رایگان و آفلاین: متن را اجرا کنید، جلوی دوربین روان صحبت کنید و ویدئو ضبط کنید. بدون نصب و حساب؛ با نیم‌فاصله و اعداد فارسیِ درست.'},
            'en': {'title': 'VazheGo — The First Free & Offline Persian Teleprompter | Script Reading',
                   'desc': 'The first free and offline Persian teleprompter: perform your script, speak fluently on camera and record video. No install, no account, correct RTL rendering.'}},
  'online-teleprompter': {'fa': {'title': 'تله‌پرامپتر آنلاین فارسی — رایگان و آفلاین | واژه‌گو',
                                  'desc': 'تله‌پرامپتر آنلاین فارسی: متن را وارد کنید، سرعت و فونت را تنظیم کنید و با اسکرول روان اجرا کنید. شمارش معکوس، آینه، تمام‌صفحه و میان‌برهای کیبورد.'},
                           'en': {'title': 'Free Online Teleprompter — Persian RTL | VazheGo',
                                  'desc': 'Free online teleprompter tuned for Persian: paste your script, set speed and font, and deliver with smooth scrolling. Countdown, mirroring, fullscreen and keyboard shortcuts.'}},
  'features': {'fa': {'title': 'امکانات واژه‌گو — اسکرول، ضبط، فارسی درست، آفلاین',
                       'desc': 'امکانات تله‌پرامپتر فارسی واژه‌گو: اسکرول روان با ۱۰ سطح سرعت، آینه برای شیشهٔ تله‌پرامپتر، شمارش معکوس، نرمال‌سازی متن فارسی و کارکرد آفلاین کامل.'},
               'en': {'title': 'VazheGo Features — Scrolling, Persian RTL, Offline',
                      'desc': 'VazheGo features: smooth scrolling with 10 speed levels, beam-splitter mirroring, countdown, Persian text normalization and full offline capability.'}},
  'faq': {'fa': {'title': 'پرسش‌های پرتکرار دربارهٔ تله‌پرامپتر فارسی واژه‌گو',
                  'desc': 'پاسخ پرسش‌های رایج دربارهٔ واژه‌گو: کارکرد آفلاین، ذخیره‌سازی محلی، نیم‌فاصله و اعداد فارسی، فرمت ضبط و سرعت اسکرول.'},
          'en': {'title': 'VazheGo FAQ — Free Persian Teleprompter',
                 'desc': 'Answers about VazheGo: offline use, local storage, half-spaces and Persian digits, recording format and scroll speed.'}},
  'about': {'fa': {'title': 'دربارهٔ واژه‌گو — مأموریت و چشم‌انداز',
                    'desc': 'واژه‌گو می‌خواهد استودیوی هوشمند محتوای گفتاری فارسی باشد؛ داستان، مأموریت و اصول محصول.'},
            'en': {'title': 'About VazheGo — Mission & Vision',
                   'desc': 'VazheGo aims to become the intelligent spoken-content studio for Persian creators; our story, mission and principles.'}},
  'privacy': {'fa': {'title': 'حریم خصوصی — واژه‌گو',
                      'desc': 'واژه‌گو دادهٔ شما را جمع نمی‌کند؛ متن‌ها فقط در مرورگر خودتان ذخیره می‌شوند.'},
              'en': {'title': 'Privacy Policy — VazheGo',
                     'desc': 'VazheGo collects no personal data; your scripts live only in your own browser storage.'}},
  'terms': {'fa': {'title': 'شرایط استفاده — واژه‌گو',
                    'desc': 'شرایط استفاده از وب‌اپ و خدمات واژه‌گو.'},
            'en': {'title': 'Terms of Use — VazheGo',
                   'desc': 'Terms of use for the VazheGo web app and services.'}},
}

# routes: (lang, slug) -> url path ('' for fa home, 'en' for en home)
def page_url(l, slug):
    if l == 'fa':
        return '/' if slug == 'index' else '/' + slug
    return '/en' if slug == 'index' else '/en/' + slug

def hreflang_map(slug):
    return [( 'fa-IR', SITE_URL + page_url('fa', slug)),
            ('en',    SITE_URL + page_url('en', slug)),
            ('x-default', SITE_URL + page_url('fa', slug))]

# ---------------------------------------------------------------- html shell
def base_head(l, slug, body_extra=''):
    m = PAGES[slug][l]
    canonical = SITE_URL + page_url(l, slug)
    alt = hreflang_map(slug)
    title, desc = m['title'], m['desc']
    og_type = 'website'
    return f'''<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0E1F33" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0A0F16" media="(prefers-color-scheme: dark)">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
{''.join(f'<link rel="alternate" hreflang="{a}" href="{u}">' for a,u in alt)}
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<meta name="author" content="VazheGo">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{'واژه‌گو' if l=='fa' else 'VazheGo'}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/icons/{'og-image.png' if l=='fa' else 'og-image-en.png'}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{'واژه‌گو — اولین تله‌پرامپتر فارسی رایگان و آفلاین' if l=='fa' else 'VazheGo — the first free and offline Persian teleprompter'}">
<meta property="og:locale" content="{'fa_IR' if l=='fa' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if l=='fa' else 'fa_IR'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{SITE_URL}/assets/icons/{'og-image.png' if l=='fa' else 'og-image-en.png'}">
<meta name="twitter:image:alt" content="{'واژه‌گو — اولین تله‌پرامپتر فارسی رایگان و آفلاین' if l=='fa' else 'VazheGo — the first free and offline Persian teleprompter'}">
<link rel="icon" type="image/svg+xml" href="/assets/icons/favicon.svg">
<link rel="icon" sizes="32x32" type="image/png" href="/assets/icons/icon-32.png">
<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="stylesheet" href="/assets/css/main.css">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'''

def header(l):
    t = T[l]; n = t['nav']
    home = page_url(l, 'index')
    def link(slug, key):
        cur = ' aria-current="page"' if slug == 'index' else ''
        return f'<a href="{page_url(l, slug)}"{cur}>{n[key]}</a>'
    links = (link('index', 'home') + link('online-teleprompter', 'prompter')
             + link('features', 'features') + link('faq', 'faq') + link('about', 'about'))
    other = 'en' if l == 'fa' else 'fa'
    other_url = page_url(other, 'index')
    other_label = 'English' if l == 'fa' else 'فارسی'
    burger = '<button class="burger btn-g btn-sm" id="burgerBtn" aria-label="منو" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h7"/></svg></button>'
    return f'''<a class="skip" href="#main">{'پرش به محتوا' if l=='fa' else 'Skip to content'}</a>
<header class="site"><div class="wrap hdr">
  <a class="logo" href="{home}">{LOGO}<div>{t['brand']}<small>{t['tag']}</small></div></a>
  <nav class="main" id="mainNav" aria-label="main">{links}</nav>
  <a class="lang-sw" href="{other_url}" hreflang="{other}" lang="{other}">{other_label}</a>
  <button class="theme-sw" id="themeToggle" aria-label="حالت تاریک/روشن"></button>
  {burger}
</div></header>'''

def footer(l):
    t = T[l]
    if l == 'fa':
        cols = [
            ('واژه‌گو', f'<p style="max-width:300px">اولین تله‌پرامپتر فارسیِ رایگان و آفلاین؛ برای اجرای متن، ضبط ویدئو و تولید محتوای گفتاری. از متن، تا اجرای بی‌نقص.</p>'),
            ('محصول', f'<a href="/online-teleprompter">تله‌پرامپتر آنلاین</a><a href="/features">امکانات</a><a href="/faq">پرسش‌های پرتکرار</a>'),
            ('سازمان', f'<a href="/about">دربارهٔ واژه‌گو</a><a href="https://github.com/VazheGo" rel="noopener">گیت‌هاب</a><a href="https://github.com/VazheGo/vazhego.github.io/releases" rel="noopener">انتشارها</a>'),
            ('قانونی', f'<a href="/privacy">حریم خصوصی</a><a href="/terms">شرایط استفاده</a>'),
        ]
        note = f'© <span data-year>۲۰۲۶</span> واژه‌گو — <span class="fa-num">v۱٫۲٫۰</span> · بدون جمع‌آوری داده · <a href="/en" hreflang="en" lang="en">English</a>'
        credit = 'ساخته شده با <span class="heart">❤️</span> برای ایران توسط <a class="author" href="https://amirmotefaker.ir" rel="noopener" target="_blank">امیر متفکر</a>'
    else:
        cols = [
            ('VazheGo', '<p style="max-width:300px">The first free & offline Persian teleprompter; for script delivery, video recording and spoken content. From script to flawless delivery.</p>'),
            ('Product', '<a href="/en/online-teleprompter">Online teleprompter</a><a href="/en/features">Features</a><a href="/en/faq">FAQ</a>'),
            ('Organization', '<a href="/en/about">About VazheGo</a><a href="https://github.com/VazheGo" rel="noopener">GitHub</a><a href="https://github.com/VazheGo/vazhego.github.io/releases" rel="noopener">Releases</a>'),
            ('Legal', '<a href="/en/privacy">Privacy</a><a href="/en/terms">Terms</a>'),
        ]
        note = f'© <span data-year>2026</span> VazheGo — v1.2.0 · No data collection · <a href="/" hreflang="fa" lang="fa">فارسی</a>'
        credit = 'Built with <span class="heart">❤️</span> for Iran by <a class="author" href="https://amirmotefaker.ir" rel="noopener" target="_blank">Amir Motefaker</a>'
    grid = ''.join(f'<div><h5>{h}</h5>{c}</div>' for h, c in cols)
    return f'''<footer class="site"><div class="wrap">
<div class="f-grid">{grid}</div>
<div class="f-note"><span>{note}</span><span><a href="https://github.com/VazheGo/vazhego.github.io" rel="noopener">Source</a> · MIT</span></div>
<div class="f-credit">{credit}</div>
</div></footer>
<div class="toast" role="status" aria-live="polite"></div>'''

def script_tags():
    return ('<script src="/assets/js/site.js" defer></script>\n'
            '<script src="/assets/js/prompter.js" defer></script>\n'
            '<script src="/assets/js/pwa.js" defer></script>')

def make_page(l, slug, main_html, extra_head='', body_class=''):
    d = lang_dir(l)
    head = base_head(l, slug) + extra_head
    return f'''<!DOCTYPE html>
<html lang="{l}" dir="{d}" data-theme="light">
<head>
{head}
{extra_head}
</head>
<body class="{body_class}">
{header(l)}
<main id="main" class="page wrap">
{main_html}
</main>
{footer(l)}
{script_tags()}
</body>
</html>'''

# ---------------------------------------------------------------- home page
def home_content(l):
    t = T[l]
    demo = ''.join(f'<p>{x}</p>' for x in t['demo']) * 2
    badges = ''.join(f'<div><b>{b[0]}</b>{b[1]}</div>' for b in [t['b1'], t['b2'], t['b3'], t['b4']])
    stats = ''.join(f'<div class="stat-n"><b>{n}</b><span>{s}</span></div>' for n, s in t['stats'])
    feats = [
        ('scroll', 'اسکرول روان و دقیق', 'Smooth, precise scrolling', 'اسکرول دستی، خودکار با ۱۰ سطح سرعت یا زمان‌بندی‌شده بر اساس مدت هدف. تغییر سرعت وسط اجرا با ↑ ↓.', 'Manual, auto with 10 speed levels, or timed to a target duration. Change speed mid-run with ↑ ↓.'),
        ('fa', 'فارسیِ درست', 'Persian done right', 'RTL کامل، حفظ نیم‌فاصله، اعداد فارسی، نرمال‌سازی ي/ك عربی و رندر صحیح متن ترکیبی.', 'Full RTL, preserved half-spaces, Persian digits, Arabic ي/ك normalization and correct mixed-text rendering.'),
        ('rec', 'ضبط ویدئو', 'Video recording', 'در نسخهٔ دسکتاپ با دوربین و MediaRecorder ضبط کنید و خروجی WebM را روی دستگاه ذخیره کنید.', 'On desktop, record with your camera and MediaRecorder and save a WebM output to your device.'),
        ('off', 'کارکرد آفلاین', 'Works offline', 'کل تله‌پرامپتر بدون اینترنت کار می‌کند؛ متن‌ها روی دستگاه ذخیره می‌شوند.', 'The whole prompter runs without internet; scripts are stored on your device.'),
        ('ctl', 'کنترل کامل', 'Full control', 'مکث با لمس، پرش پاراگراف، آینه برای شیشهٔ تله‌پرامپتر، تمام‌صفحه و میان‌برهای کیبورد.', 'Tap-to-pause, paragraph jumps, beam-splitter mirror, fullscreen and keyboard shortcuts.'),
        ('key', 'بدون حساب', 'No account', 'بدون ثبت‌نام؛ متن شما مال شماست و فقط در مرورگر همین دستگاه می‌ماند.', 'No sign-up; your script is yours and stays in your own browser storage.'),
    ]
    fcards = ''.join(
        f'<div class="feat card"><div class="ic">{IC[k]}</div><h3>{(t2 if l=="fa" else te)}</h3><p>{(d if l=="fa" else de)}</p></div>'
        for k, t2, te, d, de in feats)
    if l == 'fa':
        steps = '''<h2>در سه قدم شروع کنید</h2>
<div class="steps">
<div class="step card"><span class="n">۱</span><h4>متن را وارد کنید</h4><p>تایپ، Paste یا ادامهٔ متنِ ذخیره‌شدهٔ قبلی — شمارش کلمه و تخمین زمان خودکار است.</p></div>
<div class="step card"><span class="n">۲</span><h4>تنظیم کنید</h4><p>فونت، سرعت، فاصلهٔ خطوط، رنگ و حاشیه را تنظیم و در همان صفحه تست کنید.</p></div>
<div class="step card"><span class="n">۳</span><h4>اجرا کنید</h4><p>شمارش معکوس، اسکرول روان، مکث با لمس و تمام‌صفحه — جلوی دوربین روان صحبت کنید.</p></div>
</div>'''
        pipeline = '''<h2>از متن تا اجرای بی‌نقص — در یک نگاه</h2>
<section class="infographic card" aria-label="چهار مرحله اجرا">
<div class="pipe">
  <div class="pipe-step"><div class="pipe-ic">{IC['doc']}</div><b>۱. متن</b><span>متن فارسی را بنویسید یا جای‌گذاری کنید</span><div class="pipe-anim lines"><i></i><i></i><i></i></div></div>
  <div class="pipe-arrow"><svg width="34" height="24" viewBox="0 0 34 24" fill="none" stroke="#2DD4BF" stroke-width="2.2" stroke-linecap="round"><path d="M2 12h26m0 0-6-6m6 6-6 6"/></svg></div>
  <div class="pipe-step"><div class="pipe-ic">{IC['ctl']}</div><b>۲. تنظیم</b><span>فونت، سرعت و رنگ را دقیق کنید</span><div class="pipe-anim sliders"><i></i><i></i></div></div>
  <div class="pipe-arrow"><svg width="34" height="24" viewBox="0 0 34 24" fill="none" stroke="#2DD4BF" stroke-width="2.2" stroke-linecap="round"><path d="M2 12h26m0 0-6-6m6 6-6 6"/></svg></div>
  <div class="pipe-step"><div class="pipe-ic">{IC['cam']}</div><b>۳. اجرا</b><span>اسکرول روان، مکث با لمس، تمام‌صفحه</span><div class="pipe-anim waves"><i></i><i></i><i></i><i></i></div></div>
  <div class="pipe-arrow"><svg width="34" height="24" viewBox="0 0 34 24" fill="none" stroke="#2DD4BF" stroke-width="2.2" stroke-linecap="round"><path d="M2 12h26m0 0-6-6m6 6-6 6"/></svg></div>
  <div class="pipe-step done"><div class="pipe-ic">{IC['heart']}</div><b>۴. بی‌نقص</b><span>اجرای حرفه‌ای بدون حافظه‌خوانی</span><div class="pipe-anim check"><i>✓</i></div></div>
</div>
</section>'''
        audience = '''<h2 style="margin-top:34px">برای چه کسانی؟</h2>
<div class="steps">
<div class="step card"><h4>تولیدکنندگان محتوا</h4><p>ویدئوهای شبکه‌های اجتماعی را بدون قطع‌وصلِ حفظ‌کردن متن ضبط کنید.</p></div>
<div class="step card"><h4>مدرس‌ها و معلم‌ها</h4><p>دوره‌های آنلاین و ویدئوهای آموزشی را با اجرای روان ضبط کنید.</p></div>
<div class="step card"><h4>سخنرانان و مجریان</h4><p>جلوی دوربین تمرین کنید؛ تمرکز روی متن، نه حفظ‌کردن آن.</p></div>
<div class="step card"><h4>مدیران و بنیان‌گذاران</h4><p>پیام‌های سازمانی و ارائه‌ها را دقیق و حرفه‌ای اجرا کنید.</p></div>
</div>'''
        trust = '''<section class="trust card">
<h2>چرا می‌توانید واژه‌گو را امتحان کنید؟</h2>
<div class="trust-grid">
<div><div class="ic">{IC['shield']}</div><h4>حرمت به حریم خصوصی</h4><p>متن‌ها فقط در مرورگر شما می‌مانند؛ واژه‌گو سروری ندارد که متن شما را ببیند.</p></div>
<div><div class="ic">{IC['off']}</div><h4>آفلاین واقعی</h4><p>بعد از اولین بازدید، اینترنت قطع شود هم کار می‌کند — چون همه‌چیز روی دستگاه شماست.</p></div>
<div><div class="ic">{IC['globe']}</div><h4>دوزبانه و متن‌باز</h4><p>رابط کامل فارسی و انگلیسی؛ کد پروژه با مجوز MIT در گیت‌هاب منتشر شده است.</p></div>
<div><div class="ic">{IC['bolt']}</div><h4>سبک و سریع</h4><p>بدون فریمورک سنگین؛ زیر ۱۰۰ کیلوبایت جاوااسکریپت و بارگذاری آنی.</p></div>
</div>
</section>'''
    else:
        steps = '''<h2>Get started in three steps</h2>
<div class="steps">
<div class="step card"><span class="n">1</span><h4>Enter your script</h4><p>Type, paste, or continue your last saved text — word count and time estimate are automatic.</p></div>
<div class="step card"><span class="n">2</span><h4>Tune the display</h4><p>Font size, speed, line spacing, color and margins — tested live on the same page.</p></div>
<div class="step card"><span class="n">3</span><h4>Perform</h4><p>Countdown, smooth scrolling, tap-to-pause and fullscreen — speak fluently on camera.</p></div>
</div>'''
        pipeline = '''<h2>From script to flawless delivery — at a glance</h2>
<section class="infographic card" aria-label="four stages">
<div class="pipe">
  <div class="pipe-step"><div class="pipe-ic">{IC['doc']}</div><b>1. Script</b><span>write or paste your Persian text</span><div class="pipe-anim lines"><i></i><i></i><i></i></div></div>
  <div class="pipe-arrow"><svg width="34" height="24" viewBox="0 0 34 24" fill="none" stroke="#2DD4BF" stroke-width="2.2" stroke-linecap="round"><path d="M2 12h26m0 0-6-6m6 6-6 6"/></svg></div>
  <div class="pipe-step"><div class="pipe-ic">{IC['ctl']}</div><b>2. Tune</b><span>font, speed and color, precisely</span><div class="pipe-anim sliders"><i></i><i></i></div></div>
  <div class="pipe-arrow"><svg width="34" height="24" viewBox="0 0 34 24" fill="none" stroke="#2DD4BF" stroke-width="2.2" stroke-linecap="round"><path d="M2 12h26m0 0-6-6m6 6-6 6"/></svg></div>
  <div class="pipe-step"><div class="pipe-ic">{IC['cam']}</div><b>3. Perform</b><span>smooth scroll, tap-to-pause, fullscreen</span><div class="pipe-anim waves"><i></i><i></i><i></i><i></i></div></div>
  <div class="pipe-arrow"><svg width="34" height="24" viewBox="0 0 34 24" fill="none" stroke="#2DD4BF" stroke-width="2.2" stroke-linecap="round"><path d="M2 12h26m0 0-6-6m6 6-6 6"/></svg></div>
  <div class="pipe-step done"><div class="pipe-ic">{IC['heart']}</div><b>4. Flawless</b><span>professional delivery, no memorizing</span><div class="pipe-anim check"><i>✓</i></div></div>
</div>
</section>'''
        audience = '''<h2 style="margin-top:34px">Who is it for?</h2>
<div class="steps">
<div class="step card"><h4>Content creators</h4><p>Record social videos without stumbling over memorized lines.</p></div>
<div class="step card"><h4>Teachers &amp; instructors</h4><p>Record courses and tutorials with a fluent delivery.</p></div>
<div class="step card"><h4>Speakers &amp; presenters</h4><p>Practice on camera focusing on the text, not memorizing it.</p></div>
<div class="step card"><h4>Managers &amp; founders</h4><p>Deliver company messages and pitches precisely and professionally.</p></div>
</div>'''
        trust = '''<section class="trust card">
<h2>Why you can trust VazheGo</h2>
<div class="trust-grid">
<div><div class="ic">{IC['shield']}</div><h4>Privacy-respecting</h4><p>Scripts stay in your browser only; VazheGo has no server that could ever see your text.</p></div>
<div><div class="ic">{IC['off']}</div><h4>Truly offline</h4><p>After the first visit it works with no internet — everything lives on your device.</p></div>
<div><div class="ic">{IC['globe']}</div><h4>Bilingual &amp; open source</h4><p>Full Persian and English UI; the code is MIT-licensed on GitHub.</p></div>
<div><div class="ic">{IC['bolt']}</div><h4>Light &amp; fast</h4><p>No heavy frameworks; under 100 KB of JavaScript and instant loading.</p></div>
</div>
</section>'''
    prompter_url = page_url(l, 'online-teleprompter')
    first_badge = f'<div class="first-pill">{t["first_pill"]} <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M13 2 3 14h7l-1 8 11-13h-7l1-7z"/></svg></div>'
    return f'''<div class="hero">
<div>
  {first_badge}
  <h1>{t['h1']}</h1>
  <p class="lead">{t['lead']}</p>
  <div class="hero-cta">
    <a class="btn btn-a" href="{prompter_url}">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.14v14l11-7-11-7z"/></svg>
      {t['cta']}</a>
    <a class="btn btn-g" href="{page_url(l,'features')}">{t['cta2']}</a>
  </div>
  <div class="hero-badges">{badges}</div>
  <div class="hero-stats">{stats}</div>
</div>
<div class="hero-demo" aria-hidden="true">
  <div class="bar">{t['demo_bar']}</div>
  <div class="demo-win"><div class="demo-track">{demo}</div></div>
</div>
</div>
{pipeline}
<div class="fgrid">{fcards}</div>
<section class="how">{steps}</section>
{trust}
{audience}'''

# ---------------------------------------------------------------- prompter page (embedded app)
def prompter_app_html(l):
    if l == 'fa':
        w, est, ttl = 'کلمه', '≈ ۰ ثانیه', 'عنوان متن (اختیاری)'
        ph = 'متن خود را اینجا بنویسید یا Paste کنید…\n\nهر خط، یک پاراگراف است. نیم‌فاصله، اعداد فارسی (۱۲۳۴) و کلمات لاتین مثل VazheGo درست نمایش داده می‌شوند.'
        labels = dict(size='اندازهٔ متن', speed='سرعت اسکرول', line='فاصلهٔ خطوط', color='رنگ متن', margin='حاشیهٔ متن (٪)', minutes='زمان‌بندی کل اجرا', auto='خودکار',
                      mirror='آینهٔ افقی (برای شیشهٔ تله‌پرامپتر)', indic='نشانگر خط فعال', count='شمارش معکوس ۳ ثانیه',
                      run='شروع اجرا', hint='برای مکث، روی متن بزنید', keyboard='کیبورد و میان‌برها')
        kb = '<b>Space</b> شروع/توقف · <b>↑/↓</b> سرعت · <b>PageUp/Down</b> پرش · <b>F</b> تمام‌صفحه · <b>M</b> آینه · <b>+/−</b> اندازه · <b>Esc</b> خروج'
        note = 'متن شما فقط در همین مرورگر ذخیره می‌شود (localStorage)؛ هیچ داده‌ای به هیچ سروری ارسال نمی‌شود.'
    else:
        w, est, ttl = 'words', '≈ 0s', 'Script title (optional)'
        ph = 'Type or paste your script here…\n\nEach line is a paragraph. Half-spaces, Persian digits (۱۲۳۴) and Latin words like VazheGo render correctly.'
        labels = dict(size='Font size', speed='Scroll speed', line='Line spacing', color='Text color', margin='Text margin (%)', minutes='Total run time', auto='Auto',
                      mirror='Horizontal mirror (for beam-splitter glass)', indic='Reading line indicator', count='3-second countdown',
                      run='Start prompting', hint='Tap the text to pause', keyboard='Keyboard shortcuts')
        kb = '<b>Space</b> play/pause · <b>↑/↓</b> speed · <b>PageUp/Down</b> jump · <b>F</b> fullscreen · <b>M</b> mirror · <b>+/−</b> font size · <b>Esc</b> exit'
        note = 'Your script is stored only in this browser (localStorage); nothing is ever sent to any server.'
    sws = ''.join(f'<div class="sw{" sel" if i==0 else ""}" data-v="{v}" style="background:{v}"></div>'
                  for i, v in enumerate(['#F5F7FA', '#FFD37A', '#7EE0D2', '#FFFFFF']))
    return f'''<div class="card" style="padding:20px;margin-top:14px">
  <input class="input" id="pTitle" placeholder="{ttl}" maxlength="90" style="margin-bottom:12px;width:100%;padding:10px 14px;border:1.5px solid var(--border);border-radius:10px;background:var(--panel);color:var(--tx)">
  <textarea id="pText" placeholder="{html.escape(ph)}" spellcheck="false" aria-label="script"></textarea>
  <div class="stat-row"><span class="stat" id="stWords">۰ {w}</span><span class="stat" id="stTime">{est}</span></div>
  <div class="set-grid">
    <div class="set"><label class="label">{labels['size']} <b id="vSize" class="fa-num">۵۲</b>px</label><div class="range-row"><input type="range" id="sSize" min="28" max="110" value="52" aria-label="font size"></div></div>
    <div class="set"><label class="label">{labels['speed']}</label><div class="range-row"><input type="range" id="sSpeed" min="1" max="10" value="4" aria-label="scroll speed"><span class="range-val fa-num" id="vSpeed">۴</span></div></div>
    <div class="set"><label class="label">{labels['line']}</label><div class="range-row"><input type="range" id="sLineH" min="1.2" max="2.6" step="0.1" value="1.9" aria-label="line height"><span class="range-val fa-num" id="vLineH">۱٫۹</span></div></div>
    <div class="set"><label class="label">{labels['color']}</label><div class="swatches" id="textColors">{sws}</div></div>
    <div class="set"><label class="label">{labels['margin']}</label><div class="range-row"><input type="range" id="sMargin" min="0" max="18" value="8" aria-label="margin"><span class="range-val fa-num" id="vMargin">۸</span></div></div>
    <div class="set"><label class="label">{labels['minutes']}</label><div class="range-row"><input type="range" id="sMinutes" min="0" max="60" value="0" aria-label="target minutes"><span class="range-val" id="vMinutes">{labels['auto']}</span></div></div>
  </div>
  <div style="display:flex;gap:16px;flex-wrap:wrap;padding-top:10px;border-top:1px solid var(--border)">
    <label class="chk"><input type="checkbox" id="cMirror"> {labels['mirror']}</label>
    <label class="chk"><input type="checkbox" id="cIndic" checked> {labels['indic']}</label>
    <label class="chk"><input type="checkbox" id="cCount" checked> {labels['count']}</label>
  </div>
  <button class="btn btn-a" id="btnRun" style="width:100%;margin-top:16px;padding:13px;font-size:15.5px">
    <svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.14v14l11-7-11-7z"/></svg>
    {labels['run']}</button>
  <p style="font-size:12px;color:var(--tx2);margin-top:10px">{note}</p>
</div>
<div class="card" style="padding:16px;margin-top:14px">
  <h4 style="font-size:13.5px;color:var(--tx2);font-weight:700;margin-bottom:8px">{labels['keyboard']}</h4>
  <p style="font-size:13px;color:var(--tx2);line-height:2.1">{kb}</p>
</div>

<!-- run screen -->
<div id="runScreen" aria-modal="true" role="dialog">
  <div class="run-top">
    <button id="runExit" title="Esc" aria-label="exit"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    <div class="t" id="runTitle"></div>
    <button id="runFs" aria-label="fullscreen"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M8 3H5a2 2 0 0 0-2 2v3M16 3h3a2 2 0 0 1 2 2v3M8 21H5a2 2 0 0 1-2-2v-3M16 21h3a2 2 0 0 0 2-2v-3"/></svg></button>
  </div>
  <div class="run-hud">
    <span class="tm" id="runElapsed">00:00</span>
    <div class="prog-bar"><div class="prog-fill" id="progFill"></div></div>
    <span class="tm" id="runRemain">--:--</span>
    <span class="spd" id="runSpeedLbl"></span>
  </div>
  <div class="viewport" id="viewport">
    <div class="read-line" id="readLine"></div>
    <div id="runText"></div>
    <div class="run-fab">
      <button class="fab-side" id="runRew" aria-label="restart"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 12a9 9 0 1 0 3-6.7M3 4v5h5"/></svg></button>
      <button class="fab-main" id="runPlayPause" aria-label="play/pause">
        <svg id="icPlay" width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.14v14l11-7-11-7z"/></svg>
        <svg id="icPause" width="24" height="24" viewBox="0 0 24 24" fill="currentColor" style="display:none"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>
      </button>
      <button class="fab-side" id="runStop" aria-label="stop"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M6 6h12v12H6z"/></svg></button>
    </div>
    <div class="run-fab" style="top:16px;bottom:auto;left:auto;right:16px;transform:none;display:flex;flex-direction:column" aria-hidden="false">
      <button class="fab-side" id="runMirrorBtn" aria-label="mirror"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v18M7 8 3 12l4 4M17 8l4 4-4 4"/></svg></button>
      <button class="fab-side" id="runFontUp" aria-label="larger"><svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M4 7V5h10v2h-4v10h-2V7zM14 12v-2h6v2h-2.4l-1 6h-2l-1-6z"/></svg></button>
      <button class="fab-side" id="runFontDown" aria-label="smaller"><svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M4 7V5h10v2h-4v10h-2V7zM14 8h6v2h-2.4l1 6h-2l-1-6z"/></svg></button>
      <button class="fab-side" id="runRewind" aria-label="jump back"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M11 12 22 4v16zM2 12l11-8v16z" transform="scale(-1,1) translate(-24,0)"/></svg></button>
      <button class="fab-side" id="runForward" aria-label="jump forward"><svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M11 12 22 4v16zM2 12l11-8v16z"/></svg></button>
    </div>
    <div class="tap-hint fa-num" id="tapHint" style="position:absolute;top:12px;left:50%;transform:translateX(-50%);color:#4E5D6E;font-size:11.5px;transition:opacity 1s">{labels['hint']}</div>
    <div class="countdown" id="countdown"><div class="num fa-num" id="cdNum">۳</div></div>
  </div>
</div>'''

# ---------------------------------------------------------------- simple pages
def features_html(l):
    if l == 'fa':
        rows = [
            ('موتور اسکرول', 'rAF + transform', 'اسکرول با requestAnimationFrame و transform — روان حتی برای متن‌های طولانی. ۱۰ سطح سرعت، تغییر حین اجرا، حالت زمان‌بندی‌شده بر اساس مدت هدف، درگ دستی و پرش پاراگراف.'),
            ('نمایش فارسی', 'RTL + Bidi', 'رابط راست‌به‌چپ کامل، حفظ نیم‌فاصلهٔ U+200C، اعداد فارسی، هم‌ارزی ي/ك عربی در آمار و جست‌وجو و رندر صحیح متن ترکیبی فارسی/لاتین با Bidi.'),
            ('کنترل اجرا', 'کیبورد + لمس', 'Play/Pause/Stop/Restart، مکث با لمس متن، پرش پاراگراف با PageUp/Down، تغییر سرعت با ↑↓، تمام‌صفحه با F و آینه با M.'),
            ('آینه برای تجهیزات', 'Mirror', 'آینهٔ افقی برای خوانش متن از شیشهٔ تله‌پرامپتر سخت‌افزاری (Beam Splitter) با یک کلیک.'),
            ('شمارش معکوس', 'Countdown', 'شمارش معکوس ۳ ثانیه‌ای قبل از شروع تا با آرامش شروع کنید (قابل خاموش‌کردن).'),
            ('حالت آفلاین', 'Local-first', 'کل موتور روی دستگاه اجرا می‌شود؛ متن آخر در localStorage ذخیره می‌شود و بدون اینترنت کار می‌کند. هیچ داده‌ای ارسال نمی‌شود.'),
        ]
        tbl = f'''<div class="toc-overflow"><table>
<thead><tr><th>قابلیت</th><th>فناوری</th><th>جزئیات</th></tr></thead>
<tbody>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td style="font-size:13px;color:var(--tx2)">{c}</td></tr>' for a,b,c in rows)}</tbody>
</table></div>
<h2>نقشهٔ راه</h2>
<p>مسیر پیشِ‌روی واژه‌گو بر اساس سند محصول: حساب کاربری اختیاری و همگام‌سازی، کنترل از راه دور با دستگاه دوم (QR)، نسخهٔ اپ موبایل، دنبال‌کردن گفتار (Voice-Following) پس از آزمون معیارها و زیرنویس خودکار فارسی.</p>'''
        return ('<h1>امکانات واژه‌گو</h1><p>هر آنچه برای اجرای روان متن فارسی جلوی دوربین لازم دارید — سبک، سریع و بدون نیاز به نصب. جدول زیر قابلیت‌های فعال نسخهٔ ۱٫۰ را نشان می‌دهد.</p>' + tbl)
    else:
        rows = [
            ('Scroll engine', 'rAF + transform', 'requestAnimationFrame + transform scrolling — smooth even on long scripts. 10 speed levels, live speed change, timed-to-duration mode, manual drag and paragraph jumps.'),
            ('Persian rendering', 'RTL + Bidi', 'Full RTL interface, preserved U+200C half-spaces, Persian digits, Arabic ي/ك equivalence in stats and search, and correct mixed Persian/Latin rendering via Bidi.'),
            ('Run controls', 'Keyboard + touch', 'Play/Pause/Stop/Restart, tap-to-pause on the text, PageUp/Down jumps, ↑↓ speed, F fullscreen and M mirroring.'),
            ('Beam-splitter mirror', 'Mirror', 'Horizontal mirror for reading through hardware teleprompter glass, one click away.'),
            ('Countdown', 'Countdown', 'A 3-second countdown before the scroll starts so you begin calmly (can be disabled).'),
            ('Offline mode', 'Local-first', 'The whole engine runs on-device; your last script is kept in localStorage and works without internet. Nothing is sent anywhere.'),
        ]
        tbl = f'''<div class="toc-overflow"><table>
<thead><tr><th>Feature</th><th>Tech</th><th>Details</th></tr></thead>
<tbody>{''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td style="font-size:13px;color:var(--tx2)">{c}</td></tr>' for a,b,c in rows)}</tbody>
</table></div>
<h2>Roadmap</h2><p>What is ahead per the product blueprint: optional accounts and sync, second-device remote control (QR), a mobile app build, voice-following after benchmarking, and automatic Persian subtitles.</p>'''
        return ('<h1>VazheGo features</h1><p>Everything you need to deliver Persian scripts on camera — light, fast, and install-free. The table below lists the capabilities shipped in v1.0.</p>' + tbl)

FAQ_FA = [
 ('واژه‌گو چه فرقی با بقیهٔ تله‌پرامپترها دارد؟', 'واژه‌گو اولین تله‌پرامپتر فارسیِ رایگان و آفلاین است: فارسی را درست (نیم‌فاصله، اعداد، RTL) رندر می‌کند، بدون حساب کاربری و بدون ارسال متن به هیچ سروری کار می‌کند و بعد از اولین بازدید کامل آفلاین است.'),
 ('واژه‌گو چیست؟', 'واژه‌گو یک تله‌پرامپتر فارسی رایگان است؛ متن را روی صفحه نشان می‌دهد و با سرعت دلخواه شما اسکرول می‌کند تا جلوی دوربین بدون حافظه‌خوانی، روان صحبت کنید.'),
 ('آیا بدون اینترنت کار می‌کند؟', 'بله. کل موتور متن‌خوانی روی دستگاه شما اجرا می‌شود و متن آخر در حافظهٔ مرورگر ذخیره می‌شود. بعد از اولین باز شدن، حتی با قطع اینترنت کار می‌کند.'),
 ('متن‌هایم کجا ذخیره می‌شوند؟', 'فقط در localStorage مرورگر همین دستگاه. هیچ داده‌ای به هیچ سروری ارسال نمی‌شود؛ واژه‌گو هیچ سروری ندارد که متن شما را ببیند.'),
 ('نیم‌فاصله و اعداد فارسی درست دیده می‌شوند؟', 'بله؛ به‌علاوه ي و ك عربی در شمارش کلمات هم‌ارز با ی و ک فارسی می‌شوند و متن ترکیبی فارسی/لاتین با یونیکد دوجهته درست رندر می‌شود.'),
 ('چطور سرعت اسکرول را تغییر بدهم؟', 'قبل از اجرا با اسلایدر و حین اجرا با کلیدهای ↑ و ↓. سرعت بلافاصله اعمال می‌شود. حالت «زمان‌بندی کل اجرا» سرعت را برای رسیدن به دقیقهٔ هدف تنظیم می‌کند.'),
 ('آینه (Mirror) برای چیست؟', 'اگر از شیشهٔ تله‌پرامپتر سخت‌افزاری استفاده می‌کنید، متن آینه می‌شود تا در انعکاس درست خوانده شود. کلید M حین اجرا آینه را تغییر می‌دهد.'),
 ('چرا خروجی وب‌اپ ضبط ویدئو ندارد؟', 'نسخهٔ وب سایت عمومی است و ضبط ویدئوی کامل در نقشهٔ راه و اپ دسکتاپ/موبایل قرار دارد؛ موتور اجرا و نمایش در نسخهٔ فعلی کامل است.'),
 ('آیا واژه‌گو رایگان است؟', 'بله، کاملاً رایگان و متن‌باز. کد پروژه در گیت‌هاب سازمان VazheGo منتشر شده است.'),
]
FAQ_EN = [
 ('What makes VazheGo different from other teleprompters?', 'VazheGo is the first free and offline Persian teleprompter: it renders Persian correctly (half-spaces, digits, RTL), works with no account, never sends your script to any server, and runs fully offline after the first visit.'),
 ('What is VazheGo?', 'VazheGo is a free Persian teleprompter: it shows your script on screen and scrolls it at your chosen pace so you can speak fluently on camera without memorizing lines.'),
 ('Does it work offline?', 'Yes. The whole prompter engine runs on your device and your last script is kept in browser storage. After the first load, it works even without internet.'),
 ('Where are my scripts stored?', 'Only in your own browser’s localStorage. Nothing is sent to any server — VazheGo has no backend that could see your text.'),
 ('Are half-spaces and Persian digits rendered correctly?', 'Yes. Arabic ي/ك are treated as equivalent to Persian ی/ک in word counts, and mixed Persian/Latin text renders correctly through Unicode Bidi.'),
 ('How do I change scroll speed?', 'Use the slider before starting, or the ↑ and ↓ keys during a run — changes apply instantly. The “total run time” mode sets speed to hit your target minutes.'),
 ('What is mirroring for?', 'If you use hardware beam-splitter glass, mirroring flips the text so it reads correctly through the reflection. Press M during a run to toggle it.'),
 ('Why is video recording not in the web app?', 'The public web release focuses on the prompting engine; full recording is on the roadmap for the desktop/mobile builds.'),
 ('Is VazheGo free?', 'Yes — completely free and open source. The code lives on the VazheGo organization on GitHub.'),
]

def faq_html(l):
    items = FAQ_FA if l == 'fa' else FAQ_EN
    fa = ''.join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)
    if l == 'fa':
        return '<h1>پرسش‌های پرتکرار</h1><div class="card" style="padding:8px 18px">' + fa + '</div>'
    return '<h1>Frequently asked questions</h1><div class="card" style="padding:8px 18px">' + fa + '</div>'

def about_html(l):
    if l == 'fa':
        return '''<h1>دربارهٔ واژه‌گو</h1>
<p>واژه‌گو در سال ۲۰۲۵ با یک مشاهدهٔ ساده شکل گرفت: فارسی‌زبان‌ها هم به اندازهٔ بقیهٔ دنیا جلوی دوربین صحبت می‌کنند — ویدئوهای آموزشی، محتوای شبکه‌های اجتماعی، پیام‌های سازمانی — اما ابزارهای تله‌پرامپتر موجود یا RTL را درست پشتیبانی نمی‌کنند یا دادهٔ کاربر را به ابر می‌برند. واژه‌گو از روز اول قرار شد فارسی‌اول، آفلاین‌پسند و حرمت‌گذار به حریم خصوصی باشد.</p>
<h2>مأموریت</h2>
<p>ساختن استودیوی هوشمند محتوای گفتاری فارسی؛ از تله‌پرامپتر رایگان امروز تا دنبال‌کردن گفتار و زیرنویس خودکار در نقشهٔ راه. چشم‌انداز بلندمدت ما این است که هر فارسی‌زبانِ خالق محتوا، ابزاری در سطح بهترین ابزارهای جهانی — و بومی‌تر از آن‌ها — در اختیار داشته باشد.</p>
<h2>اصول</h2>
<ul><li><b>Local-first:</b> موتور روی دستگاه شما اجرا می‌شود؛ اینترنت قطع، متن‌خوانی را متوقف نمی‌کند.</li>
<li><b>حریم خصوصی:</b> بدون حساب، بدون آنالیتیکس شخصی، بدون ارسال متن به سرور.</li>
<li><b>فارسی درست:</b> نیم‌فاصله، اعداد و متن ترکیبی اولویت تست‌ها هستند، نه جزئیات.</li>
<li><b>متن‌باز:</b> کل پروژه در سازمان <a href="https://github.com/VazheGo" rel="noopener">VazheGo روی گیت‌هاب</a> با مجوز MIT منتشر شده است.</li></ul>
<h2>سازنده</h2>
<p>واژه‌گو را <a href="https://amirmotefaker.ir" rel="noopener" target="_blank">امیر متفکر</a> ساخته است — ساخته شده با <span style="color:#E5484D">❤️</span> برای ایران و فارسی‌زبان‌های جهان.</p>
<h2>پیوند با ما</h2>
<p>پیشنهاد، گزارش خطا یا مشارکت؟ مخزن پروژه را ببینید: <a href="https://github.com/VazheGo/vazhego.github.io" rel="noopener">VazheGo/vazhego.github.io</a>. دامنهٔ رسمی vazhego.ir در آینده به همین سایت متصل می‌شود.</p>'''
    return '''<h1>About VazheGo</h1>
<p>VazheGo started in 2025 with a simple observation: Persian speakers record on camera as much as anyone else — courses, social content, company messages — yet existing teleprompters either render RTL incorrectly or push user data to the cloud. VazheGo was built Persian-first, offline-friendly and privacy-respecting from day one.</p>
<h2>Mission</h2>
<p>To build the intelligent spoken-content studio for Persian creators — from today’s free prompter to voice-following and automatic subtitles on the roadmap. Our long-term vision: every Persian content creator deserves tooling as good as the world’s best, and more native than any of it.</p>
<h2>Principles</h2>
<ul><li><b>Local-first:</b> the engine runs on your device; losing internet never stops the prompter.</li>
<li><b>Privacy:</b> no account, no personal analytics, no script ever leaving your browser.</li>
<li><b>Correct Persian:</b> half-spaces, digits and mixed text are test priorities, not details.</li>
<li><b>Open source:</b> the whole project lives on the <a href="https://github.com/VazheGo" rel="noopener">VazheGo</a> GitHub organization under MIT.</li></ul>
<h2>Founder</h2>
<p>VazheGo is built by <a href="https://amirmotefaker.ir" rel="noopener" target="_blank">Amir Motefaker</a> — built with <span style="color:#E5484D">&#10084;&#65039;</span> for Iran and Persian speakers worldwide.</p>
<h2>Get in touch</h2>
<p>Suggestions, bug reports or contributions? See the project repo: <a href="https://github.com/VazheGo/vazhego.github.io" rel="noopener">VazheGo/vazhego.github.io</a>. The official domain vazhego.ir will point to this site in the future.</p>'''

def privacy_html(l):
    if l == 'fa':
        return '''<h1>حریم خصوصی</h1>
<p>واژه‌گو برای کار کردن نیازی به دادهٔ شما ندارد. این سند شفاف می‌گوید چه چیزی اتفاق می‌افتد و چه چیزی هرگز رخ نمی‌دهد.</p>
<h2>چه چیزی ذخیره می‌شود؟</h2>
<ul><li>متن شما و تنظیمات اجرا (اندازهٔ فونت، سرعت و…) فقط در <b>localStorage مرورگر خودتان</b>.</li>
<li>تنظیم تم (روشن/تاریک) به همین شکل، فقط روی دستگاه شما.</li></ul>
<h2>چه چیزی ارسال نمی‌شود؟</h2>
<ul><li>متن‌ها هرگز به هیچ سروری ارسال، ذخیره یا تحلیل نمی‌شوند.</li><li>هیچ آنالیتیکس، ردیاب یا کوکی تبلیغاتی وجود ندارد.</li><li>هیچ حساب کاربری و ایمیلی جمع نمی‌شود.</li></ul>
<h2>پاک‌کردن داده</h2>
<p>برای حذف همهٔ داده‌ها کافی است در تنظیمات مرورگر، دادهٔ سایت را پاک کنید (Clear site data). خودتان کنترل کامل دارید.</p>
<p>سایت روی GitHub Pages میزبانی می‌شود؛ GitHub Logs استاندارد وب (مانند IP و User-Agent در دسترسی به صفحات) را طبق سیاست خودش نگه می‌دارد که خارج از کنترل ما و عمومی برای هر سایتی است.</p>'''
    return '''<h1>Privacy</h1>
<p>VazheGo does not need your data to work. This policy states plainly what happens — and what never does.</p>
<h2>What is stored</h2>
<ul><li>Your script and prompter settings (font size, speed, …) — only in <b>your browser’s localStorage</b>.</li>
<li>Your theme choice (light/dark), likewise, only on your device.</li></ul>
<h2>What is never sent</h2>
<ul><li>Scripts are never transmitted to, stored on, or analyzed by any server.</li><li>No analytics, trackers or advertising cookies exist.</li><li>No account or email is collected.</li></ul>
<h2>Deleting your data</h2>
<p>To remove everything, clear the site’s data in your browser settings (Clear site data). You are always in full control.</p>
<p>The site is hosted on GitHub Pages; GitHub retains standard web logs (such as IP and User-Agent for page requests) under its own policy — outside our control and common to every website.</p>'''

def terms_html(l):
    if l == 'fa':
        return '''<h1>شرایط استفاده</h1>
<p>با استفاده از واژه‌گو، این شرایط را می‌پذیرید. اگر موافق نیستید، لطفاً از ابزار استفاده نکنید.</p>
<ul><li><b>ماهیت سرویس:</b> واژه‌گو یک ابزار نمایش متن است «همان‌طور که هست» (AS IS) و بدون هیچ تضمین صریح یا ضمنی ارائه می‌شود.</li>
<li><b>مسئولیت محتوا:</b> محتوایی که وارد می‌کنید متعلق به شماست؛ مسئولیت حقوقی آن با شماست.</li>
<li><b>داده:</b> متن‌ها فقط در مرورگر شما می‌مانند (به <a href="/privacy">حریم خصوصی</a> مراجعه کنید). پاک‌کردن دادهٔ مرورگر، متن‌ها را حذف می‌کند.</li>
<li><b>محدودیت مسئولیت:</b> نویسندگان هیچ مسئولیتی در قبال خروج حاصل از استفاده یا ناتوانی در استفاده از ابزار نمی‌پذیرند.</li>
<li><b>مجوز:</b> کد پروژه تحت مجوز MIT و در سازمان <a href="https://github.com/VazheGo" rel="noopener">VazheGo</a> منتشر شده است؛ محتوای متنی سایت نیز با ارجاع منبع قابل استفاده است.</li>
<li><b>تغییرات:</b> این شرایط ممکن است با اعلان در همین صفحه به‌روز شوند؛ استفادهٔ ادامه‌دار به‌منزلهٔ پذیرش نسخهٔ جدید است.</li></ul>'''
    return '''<h1>Terms of use</h1>
<p>By using VazheGo you accept these terms. If you do not agree, please do not use the tool.</p>
<ul><li><b>Nature:</b> VazheGo is a text-display tool provided “AS IS”, without warranty of any kind.</li>
<li><b>Your content:</b> whatever you type is yours; its legal responsibility is yours.</li>
<li><b>Data:</b> scripts stay in your browser only (see <a href="/en/privacy">Privacy</a>). Clearing browser data deletes them.</li>
<li><b>Liability:</b> the authors accept no liability for outcomes of using or failing to use the tool.</li>
<li><b>License:</b> the code is MIT-licensed under the <a href="https://github.com/VazheGo" rel="noopener">VazheGo</a> organization; site text may be reused with attribution.</li>
<li><b>Changes:</b> these terms may be updated with notice on this page; continued use constitutes acceptance.</li></ul>'''

# ---------------------------------------------------------------- JSON-LD
def jsonld(l, slug):
    m = PAGES[slug][l]
    org = {
        '@context': 'https://schema.org', '@type': 'Organization',
        'name': 'VazheGo', 'alternateName': 'واژه‌گو',
        'url': SITE_URL + '/',
        'logo': SITE_URL + '/assets/icons/apple-touch-icon.png',
        'sameAs': ['https://github.com/VazheGo'],
        'description': ('تله‌پرامپتر فارسی رایگان برای اجرای متن و ضبط ویدئو' if l == 'fa'
                        else 'Free Persian teleprompter for script delivery and video recording'),
    }
    site_name = 'واژه‌گو' if l == 'fa' else 'VazheGo'
    web = {
        '@context': 'https://schema.org', '@type': 'WebSite',
        'name': site_name, 'url': SITE_URL + '/',
        'inLanguage': 'fa-IR' if l == 'fa' else 'en',
    }
    blocks = [org, web]
    if slug == 'index':
        soft = {
            '@context': 'https://schema.org', '@type': 'SoftwareApplication',
            'name': 'VazheGo Teleprompter', 'alternateName': 'واژه‌گو تله‌پرامپتر',
            'applicationCategory': 'MultimediaApplication', 'operatingSystem': 'Any (Web Browser)',
            'inLanguage': ['fa', 'en'],
            'url': SITE_URL + page_url(l, 'online-teleprompter'),
            'description': m['desc'],
            'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'},
            'featureList': [
                'Persian RTL teleprompter with correct half-space rendering',
                '10-level auto scrolling speed with live adjustment',
                'Timed-duration mode and manual drag scrolling',
                'Horizontal mirroring for beam-splitter glass',
                '3-second countdown, progress bar, reading line indicator',
                'Offline-capable, local-first storage, no account needed'],
        }
        blocks.append(soft)
        blocks.append({
            '@context': 'https://schema.org', '@type': 'HowTo',
            'name': ('اجرای متن با تله‌پرامپتر فارسی واژه‌گو' if l == 'fa' else 'How to deliver a script with the VazheGo Persian teleprompter'),
            'description': ('سه قدم: متن را وارد کنید، نمایش را تنظیم کنید و جلوی دوربین اجرا کنید.' if l == 'fa' else 'Three steps: enter your script, tune the display, and perform on camera.'),
            'totalTime': 'PT2M',
            'step': [
                {'@type': 'HowToStep', 'position': 1,
                 'name': ('واردکردن متن' if l == 'fa' else 'Enter the script'),
                 'text': ('متن فارسی خود را بنویسید یا Paste کنید.' if l == 'fa' else 'Type or paste your Persian script.')},
                {'@type': 'HowToStep', 'position': 2,
                 'name': ('تنظیم نمایش' if l == 'fa' else 'Tune the display'),
                 'text': ('اندازهٔ فونت، سرعت اسکرول، رنگ و حاشیه را تنظیم کنید.' if l == 'fa' else 'Set font size, scroll speed, color and margins.')},
                {'@type': 'HowToStep', 'position': 3,
                 'name': ('اجرا' if l == 'fa' else 'Perform'),
                 'text': ('با شمارش معکوس اجرا را شروع کنید و جلوی دوربین روان صحبت کنید.' if l == 'fa' else 'Start with the countdown and speak fluently on camera.')},
            ],
        })
        blocks.append({
            '@context': 'https://schema.org', '@type': 'VideoObject',
            'name': ('دموی اجرای تله‌پرامپتر فارسی واژه‌گو' if l == 'fa' else 'VazheGo Persian teleprompter run demo'),
            'description': ('نمایش انیمیشنی اجرای متن با اسکرول روان واژه‌گو.' if l == 'fa' else 'Animated demonstration of smooth script scrolling with VazheGo.'),
            'thumbnailUrl': [SITE_URL + '/assets/icons/og-image.png'],
            'uploadDate': '2026-12-14',
            'embedUrl': SITE_URL + page_url(l, 'index'),
        })
    if slug == 'faq':
        faq = FAQ_FA if l == 'fa' else FAQ_EN
        blocks.append({
            '@context': 'https://schema.org', '@type': 'FAQPage',
            'mainEntity': [{'@type': 'Question', 'name': q,
                            'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq],
        })
    if slug == 'about':
        blocks.append({
            '@context': 'https://schema.org', '@type': 'AboutPage',
            'name': m['title'], 'description': m['desc'], 'inLanguage': l,
        })
    return json.dumps(blocks, ensure_ascii=False)

# ---------------------------------------------------------------- build
def build():
    if os.environ.get('CLEAN'):
        import shutil
        shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT, exist_ok=True)
    pages_written = []

    def write(path, content):
        full = os.path.join(OUT, path.lstrip('/'))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'w', encoding='utf-8') as f:
            f.write(content)
        pages_written.append(path)


    # disable Jekyll on GitHub Pages (prevents Liquid reprocessing; standard practice)
    write('.nojekyll', '')

    # static assets (css/js/fonts/icons) are copied from source into the output
    import shutil
    for folder in ('css', 'js', 'fonts', 'icons'):
        src_dir = os.path.join(ROOT, 'assets', folder)
        dst_dir = os.path.join(OUT, 'assets', folder)
        if os.path.isdir(src_dir):
            if os.path.isdir(dst_dir):
                shutil.rmtree(dst_dir)
            shutil.copytree(src_dir, dst_dir)
    for l in ('fa', 'en'):
        for slug, fn in [('index', home_content),
                         ('online-teleprompter', prompter_app_html),
                         ('features', features_html),
                         ('faq', faq_html),
                         ('about', about_html),
                         ('privacy', privacy_html),
                         ('terms', terms_html)]:
            html_out = make_page(l, slug, fn(l),
                                 extra_head=f'<script type="application/ld+json">{jsonld(l, slug)}</script>')
            # set lang marker for prompter js
            if slug == 'online-teleprompter':
                html_out = html_out.replace('<script src="/assets/js/site.js" defer>',
                                            f'<script>window.__lang="{l}";</script><script src="/assets/js/site.js" defer>')
            path = page_url(l, slug)
            write(path + ('index.html' if not path.endswith('/') else '') if path != '/' else '/index.html',
                  html_out) if False else None
            # simpler: compute file path
            if path == '/':
                write('/index.html', html_out)
            elif path.endswith('/'):
                write(path + 'index.html', html_out)
            else:
                write(path + '.html' if not path.endswith('.html') else path, html_out)

    # robots.txt
    write('/robots.txt',
          f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')

    # sitemap.xml
    urls = []
    for slug in PAGES:
        for l in ('fa', 'en'):
            alt = ''.join(f'    <xhtml:link rel="alternate" hreflang="{a}" href="{SITE_URL}{page_url(ll, slug)}"/>'
                          for a, ll in [('fa-IR', 'fa'), ('en', 'en')])
            alt += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{page_url("fa", slug)}"/>'
            urls.append(f'''  <url>
    <loc>{SITE_URL}{page_url(l, slug)}</loc>
{alt}
    <changefreq>weekly</changefreq>
    <priority>{'1.0' if slug == 'index' else '0.8'}</priority>
  </url>''')
    write('/sitemap.xml',
          '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>')

    # llms.txt (GEO)
    llms = '''# VazheGo (واژه‌گو)

> The first free and offline Persian teleprompter — from script to flawless delivery. Open source (MIT), local-first, privacy-respecting. Bilingual: Persian (fa-IR, RTL) and English. Slogan: «از متن، تا اجرای بی‌نقص» / "From script to flawless delivery". Built by Amir Motefaker (https://amirmotefaker.ir) for Iran and Persian speakers worldwide.

VazheGo is a browser-based teleprompter tuned for Persian: correct RTL rendering with preserved half-spaces (U+200C) and Persian digits, smooth requestAnimationFrame scrolling with 10 speed levels, timed-duration mode, manual drag, paragraph jumps, beam-splitter mirroring, countdown, fullscreen, and keyboard shortcuts (Space, arrows, PageUp/Down, F, M, Esc). Scripts are stored only in the browser's localStorage; nothing is sent to any server. The project is open source (MIT) under the VazheGo GitHub organization, hosted on GitHub Pages; the vazhego.ir domain will point to the same site later.

## Pages
- [Home (Persian)](https://vazhego.github.io/): overview and quick start
- [Online Teleprompter (Persian)](https://vazhego.github.io/online-teleprompter): the free prompter app
- [Features (Persian)](https://vazhego.github.io/features): capability list and roadmap
- [FAQ (Persian)](https://vazhego.github.io/faq): common questions with FAQPage structured data
- [About (Persian)](https://vazhego.github.io/about): mission and principles
- [Home (English)](https://vazhego.github.io/en/): English overview
- [Online Teleprompter (English)](https://vazhego.github.io/en/online-teleprompter)
- [Features (English)](https://vazhego.github.io/en/features)
- [FAQ (English)](https://vazhego.github.io/en/faq)
- [About (English)](https://vazhego.github.io/en/about)
- [Privacy](https://vazhego.github.io/privacy) and [Terms](https://vazhego.github.io/terms)

## Key facts
- Name: VazheGo / واژه‌گو
- Version: 1.2.0
- License: MIT (code), OFL (Vazirmatn font)
- Stack: static HTML/CSS/JS, no backend, no tracking
- Organization: https://github.com/VazheGo
- Contact: open an issue on GitHub
'''
    write('/llms.txt', llms)

    # manifest
    write('/manifest.webmanifest', json.dumps({
        'name': 'واژه‌گو | VazheGo', 'short_name': 'واژه‌گو',
        'description': 'تله‌پرامپتر فارسی رایگان — Free Persian teleprompter',
        'start_url': '/', 'scope': '/',
        'display': 'standalone', 'display_override': ['standalone', 'minimal-ui'],
        'dir': 'rtl', 'lang': 'fa',
        'background_color': '#F6F8FA', 'theme_color': '#0E1F33',
        'icons': [
            {'src': '/assets/icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
            {'src': '/assets/icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
            {'src': '/assets/icons/maskable-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'maskable'},
            {'src': '/assets/icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
        ],
        'shortcuts': [
            {'name': 'تله‌پرامپتر', 'short_name': 'Prompter', 'url': '/online-teleprompter'},
            {'name': 'Teleprompter (EN)', 'url': '/en/online-teleprompter'},
        ],
    }, ensure_ascii=False, indent=1))

    # 404
    for l in ('fa', 'en'):
        if l == 'fa':
            c = '<h1 style="font-size:64px;margin:40px 0 10px">۴۰۴</h1><h2>این صفحه پیدا نشد</h2><p>شاید آدرس عوض شده یا اشتباه تایپ شده است.</p><p><a class="btn btn-a" href="/">بازگشت به خانه</a></p>'
        else:
            c = '<h1 style="font-size:64px;margin:40px 0 10px">404</h1><h2>Page not found</h2><p>The address may have changed or contains a typo.</p><p><a class="btn btn-a" href="/en/">Back to home</a></p>'
        page = f'''<!DOCTYPE html>
<html lang="{l}" dir="{lang_dir(l)}" data-theme="light">
<head>{base_head(l, 'index').replace(html.escape(PAGES['index'][l]['title']), ('صفحه پیدا نشد | واژه‌گو' if l=='fa' else 'Page not found | VazheGo'))}
<meta name="robots" content="noindex">
</head><body>
{header(l)}
<main id="main" class="page wrap" style="text-align:center">{c}</main>
{footer(l)}
{script_tags()}
</body></html>'''
        write('/404.html' if l == 'fa' else '/en/404.html', page)

    print(f'BUILT {len(pages_written)} files into {OUT}:')
    for p in sorted(pages_written): print('  ', p)

if __name__ == '__main__':
    build()
