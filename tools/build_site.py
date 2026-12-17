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
# New brand mark: a pen-nib whose stroke flows into speech waves، «واژه» spoken on camera.
LOGO = '''<svg class="mark" viewBox="0 0 40 40" fill="none" aria-hidden="true">
<rect x="1.5" y="1.5" width="37" height="37" rx="10" fill="#0E1F33"/>
<path d="M8.5 24.5c2.6 0 3.7-6.4 5.9-6.4 2.2 0 2.7 6.4 5.3 6.4 1.9 0 2.7-3.7 4-3.7 1.1 0 1.7 2 3.1 2" stroke="#2DD4BF" stroke-width="2.4" stroke-linecap="round" fill="none"/>
<path d="M25.2 13.5l3.8-3.2v6.4z" fill="#2DD4BF"/>
<path d="M27.4 19.8c1.3 0 2.1 1.8 3.5 1.8M27.4 23.4c.9 0 1.4 1.2 2.3 1.2" stroke="#2DD4BF" stroke-width="1.7" stroke-linecap="round"/>
</svg>'''

PLOGO = {
 'win': '<svg width="30" height="30" viewBox="0 0 48 48" fill="none" aria-hidden="true"><path fill="#0078D4" d="M6 12.6 22.5 10.3v14.9H6zM24.6 10 42 7.6v17.6H24.6zM6 28.3h16.5v14.9L6 40.9zM24.6 28.3H42V46l-17.4-2.5z"/></svg>',
 'mac': '<svg width="30" height="30" viewBox="0 0 48 48" fill="#111" aria-hidden="true" style="filter:drop-shadow(0 1px 1px rgba(0,0,0,.25))"><path d="M39.5 25.8c0-4.3 3.5-6.4 3.7-6.5-2-2.9-5.1-3.3-6.2-3.3-2.7-.3-5.1 1.5-6.4 1.5-1.3 0-3.4-1.5-5.6-1.4-2.9 0-5.5 1.6-7 4.2-2.9 5.1-.8 12.7 2.1 16.9 1.4 2 3.1 4.3 5.3 4.2 2.1-.1 2.9-1.4 5.5-1.4 2.6 0 3.3 1.4 5.5 1.3 2.3 0 3.8-2.1 5.2-4.1 1.6-2.3 2.3-4.6 2.3-4.7-.1 0-4.4-1.7-4.4-6.7zM35 12.6c1.2-1.4 2-3.4 1.8-5.3-1.7.1-3.8 1.1-5 2.5-1.1 1.3-2 3.3-1.8 5.2 1.9.2 3.9-1 5-2.4z"/></svg>',
 'linux': '<svg width="30" height="30" viewBox="0 0 48 48" fill="none" aria-hidden="true"><path fill="#111" d="M24.2 7.5c-2.9 0-4.9 2.6-5 5.6-.1 2.1.4 3.4.3 5.3-.1 1.4-1.1 2.6-1.8 4.2-.8 1.8-2 3.6-2 5.9 0 3.9 2.4 8.5 5.4 11.6.7.7 1.6.9 2.6.9-.9 0-1.6 1.9-1.6 3.2 0 1.9 1.5 3.1 3.2 3.1h-.3c1.7 0 3.2-1.2 3.2-3.1 0-1.3-.7-3.2-1.6-3.2 1 0 1.9-.2 2.6-.9 3-3.1 5.4-7.7 5.4-11.6 0-2.3-1.2-4.1-2-5.9-.7-1.6-1.7-2.8-1.8-4.2-.1-1.9.4-3.2.3-5.3-.1-3-2.1-5.6-5-5.6z"/><circle cx="21.6" cy="12.8" r="1.3" fill="#fff"/><circle cx="26.7" cy="12.8" r="1.3" fill="#fff"/><path fill="#E5A50A" d="M24 2.2c-4.5 0-7.7 3.5-7.8 7.5 0 1.1.2 1.9.3 2.7h15c.1-.8.3-1.6.3-2.7 0-4-3.3-7.5-7.8-7.5z" opacity="0" /><path fill="#E5A50A" d="M18.6 4.9c1.4-1.2 3.3-1.9 5.4-1.9 2.1 0 4 .7 5.4 1.9l-1.2 1.6c-1.1-.9-2.6-1.4-4.2-1.4-1.6 0-3.1.5-4.2 1.4z"/></svg>',
 'android': '<svg width="30" height="30" viewBox="0 0 48 48" aria-hidden="true"><path fill="#3DDC84" d="M14.4 20.2c0-1.2 1-2.2 2.2-2.2s2.2 1 2.2 2.2v11.3c0 1.2-1 2.2-2.2 2.2s-2.2-1-2.2-2.2zM29.2 20.2c0-1.2 1-2.2 2.2-2.2s2.2 1 2.2 2.2v11.3c0 1.2-1 2.2-2.2 2.2s-2.2-1-2.2-2.2z"/><path fill="#3DDC84" d="M17.5 33.5c0 2.3 1.9 4.2 4.2 4.2v5.1c0 1.2 1 2.2 2.2 2.2s2.2-1 2.2-2.2v-5.1h2.4v5.1c0 1.2 1 2.2 2.2 2.2s2.2-1 2.2-2.2v-5.1c2.3 0 4.2-1.9 4.2-4.2V20.9H17.5z"/><path fill="#3DDC84" d="M35.2 19.3c-.4-5.2-4.7-8.9-10.5-9.4l1.4-2.8c.2-.4 0-.9-.4-1.1-.4-.2-.9 0-1.1.4l-1.5 3c-.3 0-.7-.1-1-.1h-.2l-1.5-3c-.2-.4-.7-.6-1.1-.4-.4.2-.6.7-.4 1.1l1.4 2.9c-5.8.6-10 4.2-10.4 9.4v.5h25.1zM19.6 14.7c-.5 0-.9-.4-.9-.9s.4-.9.9-.9.9.4.9.9-.4.9-.9.9zm8.8 0c-.5 0-.9-.4-.9-.9s.4-.9.9-.9.9.4.9.9-.4.9-.9.9z"/><path fill="#073042" d="M35.2 20.9v9.4c0 1.2 1 2.2 2.2 2.2s2.2-1 2.2-2.2v-9.4c0-1.2-1-2.2-2.2-2.2-1.2 0-2.2 1-2.2 2.2zM10.8 20.9v9.4c0 1.2 1 2.2 2.2 2.2s2.2-1 2.2-2.2v-9.4c0-1.2-1-2.2-2.2-2.2-1.2 0-2.2 1-2.2 2.2z"/></svg>',
}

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
# SLOGAN: «از متن، تا اجرای بی‌نقص»، short, professional, works in EN as "From script to flawless delivery"
T = {
 'fa': {
   'brand': 'واژه‌گو', 'tag': 'از متن، تا اجرای بی‌نقص', 'title_home': 'واژه‌گو، اولین واژه‌گوی فارسی رایگان و آفلاین',
   'h1': 'اولین واژه‌گو <em>فارسیِ</em> رایگان و آفلاین',
   'lead': 'واژه‌گو متن شما را جلوی دوربین اجرا می‌کند: اسکرول روان، نیم‌فاصله و اعداد فارسیِ درست و کارکرد کامل بدون اینترنت. بدون نصب، بدون حساب، بدون ارسال متن به هیچ سروری.',
   'first_pill': 'اولین واژه‌گوی فارسیِ رایگان و آفلاین',
   'cta': 'شروع اجرا، بدون نصب', 'cta2': 'متن‌ها و امکانات',
   'b1': ('۱۰۰٪','دسترسی آفلاین'), 'b2': ('بدون','نیاز به حساب'), 'b3': ('RTL','فارسی صحیح'), 'b4': ('محلی','حریم خصوصی'),
   'nav': {'home':'خانه','use':'کاربرد','prompter':'واژه‌گو','features':'امکانات','faq':'پرسش‌ها','downloads':'دریافت','about':'درباره'},
   'demo_bar': 'اجرای زنده · واژه‌گو',
   'demo': ['سلام به همهٔ بینندگان عزیز؛','امروز قراره دربارهٔ «واژه‌گو» حرف بزنیم؛','ابزاری که اجرای متن جلوی دوربین را ساده می‌کند.','<span class="cur">اسکرول با سرعتِ شما هماهنگ می‌شود؛</span>','وقتی مکث می‌کنید، متن هم مکث می‌کند.','نیم‌فاصله، اعداد فارسی و متن ترکیبی درست نمایش داده می‌شوند.','پس شروع کنیم!'],
   'stats': [('۱۰','سطح سرعت اسکرول'), ('۱۰۰٪','آفلاین بعد از اولین اجرا'), ('۰','دادهٔ جمع‌آوری‌شده'), ('۲','زبان: فارسی و انگلیسی')],
 },
 'en': {
   'brand': 'VazheGo', 'tag': 'From script to flawless delivery', 'title_home': 'VazheGo — The first free & offline Persian teleprompter',
   'h1': 'The first <em>free & offline</em> Persian VazheGo',
   'lead': 'VazheGo performs your script on camera: smooth scrolling, correct half-spaces and Persian digits, and full offline capability. No install, no account — your script never leaves your browser.',
   'first_pill': 'The first free & offline Persian VazheGo',
   'cta': 'Start prompting, no install', 'cta2': 'Features',
   'b1': ('100%','offline capable'), 'b2': ('No','account needed'), 'b3': ('RTL','done right'), 'b4': ('Local','privacy-first'),
   'nav': {'home':'Home','use':'Use Cases','prompter':'Teleprompter','features':'Features','faq':'FAQ','downloads':'Download','about':'About'},
   'demo_bar': 'Live preview · VazheGo',
   'demo': ['Hello and welcome!','Today we are talking about VazheGo,','a prompter that makes on-camera delivery simple.','<span class="cur">The scroll follows your pace;</span>','pause, and the text pauses with you.','Half-spaces, Persian digits and mixed text render correctly.','Let’s begin!'],
   'stats': [('10','scroll speed levels'), ('100%','offline after first load'), ('0','data collected'), ('2','languages: fa + en')],
 }
}

def lang_dir(l): return 'rtl' if l == 'fa' else 'ltr'

# ---------------------------------------------------------------- page registry
# (slug, {fa: {title, desc}, en: {title, desc}})
PAGES = {
  'index': {'fa': {'title': 'واژه‌گو، اولین واژه‌گوی فارسی رایگان و آفلاین | اجرای متن جلوی دوربین',
                   'desc': 'اولین واژه‌گوی فارسیِ رایگان و آفلاین: متن را اجرا کنید، جلوی دوربین روان صحبت کنید و ویدئو ضبط کنید. بدون نصب و حساب؛ با نیم‌فاصله و اعداد فارسیِ درست.'},
            'en': {'title': 'VazheGo — The First Free & Offline Persian Teleprompter | Script Reading',
                   'desc': 'The first free and offline Persian VazheGo: perform your script, speak fluently on camera and record video. No install, no account, correct RTL rendering.'}},
  'online-teleprompter': {'fa': {'title': 'واژه‌گوی آنلاین فارسی، رایگان و آفلاین | واژه‌گو',
                                  'desc': 'واژه‌گوی آنلاین فارسی: متن را وارد کنید، سرعت و فونت را تنظیم کنید و با اسکرول روان اجرا کنید. شمارش معکوس، آینه، تمام‌صفحه و میان‌برهای کیبورد.'},
                           'en': {'title': 'Free Online Teleprompter — Persian RTL | VazheGo',
                                  'desc': 'Free online VazheGo tuned for Persian: paste your script, set speed and font, and deliver with smooth scrolling. Countdown, mirroring, fullscreen and keyboard shortcuts.'}},
  'features': {'fa': {'title': 'امکانات واژه‌گو، اسکرول، ضبط، فارسی درست، آفلاین',
                       'desc': 'امکانات واژه‌گو: اسکرول روان با ۱۰ سطح سرعت، آینه برای شیشهٔ واژه‌گو، شمارش معکوس، نرمال‌سازی متن فارسی و کارکرد آفلاین کامل.'},
               'en': {'title': 'VazheGo Features — Scrolling, Persian RTL, Offline',
                      'desc': 'VazheGo features: smooth scrolling with 10 speed levels, beam-splitter mirroring, countdown, Persian text normalization and full offline capability.'}},
  'faq': {'fa': {'title': 'پرسش‌های پرتکرار دربارهٔ واژه‌گو',
                  'desc': 'پاسخ پرسش‌های رایج دربارهٔ واژه‌گو: کارکرد آفلاین، ذخیره‌سازی محلی، نیم‌فاصله و اعداد فارسی، فرمت ضبط و سرعت اسکرول.'},
          'en': {'title': 'VazheGo FAQ, Free Persian Teleprompter',
                 'desc': 'Answers about VazheGo: offline use, local storage, half-spaces and Persian digits, recording format and scroll speed.'}},
  'about': {'fa': {'title': 'دربارهٔ واژه‌گو، مأموریت و چشم‌انداز',
                    'desc': 'واژه‌گو می‌خواهد استودیوی هوشمند محتوای گفتاری فارسی باشد؛ داستان، مأموریت و اصول محصول.'},
            'en': {'title': 'About VazheGo — Mission & Vision',
                   'desc': 'VazheGo aims to become the intelligent spoken-content studio for Persian creators; our story, mission and principles.'}},
  'downloads': {'fa': {'title': 'دریافت واژه‌گو، دسکتاپ ویندوز/مک/لینوکس + موبایل',
                        'desc': 'دریافت اپ واژه‌گو: دسکتاپ برای ویندوز، مک و لینوکس (نصب یا Portable) و اپ موبایل اندروید؛ به‌همراه نسخهٔ وب و PWA.'},
               'en': {'title': 'Download VazheGo — Windows, macOS & Linux + Mobile',
                      'desc': 'Download VazheGo apps: desktop for Windows, macOS and Linux (installer or portable) and the Android app; plus the web version and PWA.'}},
  'use-cases': {'fa': {'title': 'کاربردهای واژه‌گو، از ویدئو تا ارائه و تدریس',
                        'desc': 'کاربردهای واژه‌گو: تولید محتوای ویدئویی، دوره‌های آموزشی، ارائه‌های سازمانی، پادکست ویدئویی، خبر و گزارش، با اینفوگرافیک.'},
               'en': {'title': 'VazheGo Use Cases — Video, Teaching, Presenting',
                      'desc': 'Where the Persian prompter shines: video content, online courses, corporate messages, video podcasts, news reporting — with infographics.'}},
  'privacy': {'fa': {'title': 'حریم خصوصی، واژه‌گو',
                      'desc': 'واژه‌گو دادهٔ شما را جمع نمی‌کند؛ متن‌ها فقط در مرورگر خودتان ذخیره می‌شوند.'},
              'en': {'title': 'Privacy Policy — VazheGo',
                     'desc': 'VazheGo collects no personal data; your scripts live only in your own browser storage.'}},
  'terms': {'fa': {'title': 'شرایط استفاده، واژه‌گو',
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
<meta property="og:image:alt" content="{'واژه‌گو، اولین واژه‌گوی فارسی رایگان و آفلاین' if l=='fa' else 'VazheGo, the first free and offline Persian VazheGo'}">
<meta property="og:locale" content="{'fa_IR' if l=='fa' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if l=='fa' else 'fa_IR'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{SITE_URL}/assets/icons/{'og-image.png' if l=='fa' else 'og-image-en.png'}">
<meta name="twitter:image:alt" content="{'واژه‌گو، اولین واژه‌گوی فارسی رایگان و آفلاین' if l=='fa' else 'VazheGo, the first free and offline Persian VazheGo'}">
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
    links = (link('index', 'home') + link('use-cases', 'use') + link('online-teleprompter', 'prompter')
             + link('features', 'features') + link('faq', 'faq') + link('downloads', 'downloads') + link('about', 'about'))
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
            ('واژه‌گو', f'<div class="f-brand">{LOGO}<div class="f-bt">{t["brand"]}<small>از متن، تا اجرای بی‌نقص</small></div></div>'
                       '<p class="f-desc">واژه‌گوی فارسیِ رایگان و آفلاین، برای اجرای متن، ضبط ویدئو و تولید محتوای گفتاری.</p>'
                       f'<a class="btn btn-g btn-sm" href="/online-teleprompter">اجرای بدون نصب</a>'),
            ('محصول', '<a href="/use-cases">کاربردها</a><a href="/online-teleprompter">واژه‌گوی آنلاین</a><a href="/features">امکانات</a><a href="/downloads">دریافت اپ</a><a href="/faq">پرسش‌های پرتکرار</a>'),
            ('سازمان', '<a href="/about">دربارهٔ واژه‌گو</a><a href="https://github.com/VazheGo" rel="noopener">گیت‌هاب</a><a href="https://github.com/VazheGo/vazhego.github.io/releases" rel="noopener">انتشارها</a>'),
            ('قانونی', '<a href="/privacy">حریم خصوصی</a><a href="/terms">شرایط استفاده</a>'),
        ]
        credit = '<span>ساخته شده با <span class="heart">❤️</span> برای ایران توسط <a class="author" href="https://amirmotefaker.ir" rel="noopener" target="_blank">امیر متفکر</a></span>'
        copy = 'واژه‌گو'
    else:
        cols = [
            ('VazheGo', f'<div class="f-brand">{LOGO}<div class="f-bt">{t["brand"]}<small>From script to flawless delivery</small></div></div>'
                        '<p class="f-desc">The free &amp; offline Persian prompter for script delivery, video recording and spoken content.</p>'
                        '<a class="btn btn-g btn-sm" href="/en/online-teleprompter">Start prompting</a>'),
            ('Product', '<a href="/en/use-cases">Use cases</a><a href="/en/online-teleprompter">Online prompter</a><a href="/en/features">Features</a><a href="/en/downloads">Download apps</a><a href="/en/faq">FAQ</a>'),
            ('Organization', '<a href="/en/about">About VazheGo</a><a href="https://github.com/VazheGo" rel="noopener">GitHub</a><a href="https://github.com/VazheGo/vazhego.github.io/releases" rel="noopener">Releases</a>'),
            ('Legal', '<a href="/en/privacy">Privacy</a><a href="/en/terms">Terms</a>'),
        ]
        credit = '<span>Built with <span class="heart">❤️</span> for Iran by <a class="author" href="https://amirmotefaker.ir" rel="noopener" target="_blank">Amir Motefaker</a></span>'
        copy = 'VazheGo'
    grid = ''.join(f'<div><h5>{h}</h5>{c}</div>' for h, c in cols)
    return f'''<footer class="site"><div class="wrap">
<div class="f-grid">{grid}</div>
<div class="f-credit">{credit}<span class="f-copy">© <span data-year>۲۰۲۶</span> {copy}</span></div>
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
        ('off', 'کارکرد آفلاین', 'Works offline', 'کل واژه‌گو بدون اینترنت کار می‌کند؛ متن‌ها روی دستگاه ذخیره می‌شوند.', 'The whole prompter runs without internet; scripts are stored on your device.'),
        ('ctl', 'کنترل کامل', 'Full control', 'مکث با لمس، پرش پاراگراف، آینه برای شیشهٔ واژه‌گو، تمام‌صفحه و میان‌برهای کیبورد.', 'Tap-to-pause, paragraph jumps, beam-splitter mirror, fullscreen and keyboard shortcuts.'),
        ('key', 'بدون حساب', 'No account', 'بدون ثبت‌نام؛ متن شما مال شماست و فقط در مرورگر همین دستگاه می‌ماند.', 'No sign-up; your script is yours and stays in your own browser storage.'),
    ]
    fcards = ''.join(
        f'<div class="feat card"><div class="ic">{IC[k]}</div><h3>{(t2 if l=="fa" else te)}</h3><p>{(d if l=="fa" else de)}</p></div>'
        for k, t2, te, d, de in feats)
    if l == 'fa':
        steps = '''<h2>در سه قدم شروع کنید</h2>
<div class="steps">
<div class="step card"><span class="n">۱</span><h4>متن را وارد کنید</h4><p>تایپ، Paste یا ادامهٔ متنِ ذخیره‌شدهٔ قبلی، شمارش کلمه و تخمین زمان خودکار است.</p></div>
<div class="step card"><span class="n">۲</span><h4>تنظیم کنید</h4><p>فونت، سرعت، فاصلهٔ خطوط، رنگ و حاشیه را تنظیم و در همان صفحه تست کنید.</p></div>
<div class="step card"><span class="n">۳</span><h4>اجرا کنید</h4><p>شمارش معکوس، اسکرول روان، مکث با لمس و تمام‌صفحه، جلوی دوربین روان صحبت کنید.</p></div>
</div>'''
        pipeline = f'''<h2>از متن تا اجرای بی‌نقص، در یک نگاه</h2>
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
        trust = f'''<section class="trust card">
<h2>چرا می‌توانید واژه‌گو را امتحان کنید؟</h2>
<div class="trust-grid">
<div><div class="ic">{IC['shield']}</div><h4>حرمت به حریم خصوصی</h4><p>متن‌ها فقط در مرورگر شما می‌مانند؛ واژه‌گو سروری ندارد که متن شما را ببیند.</p></div>
<div><div class="ic">{IC['off']}</div><h4>آفلاین واقعی</h4><p>بعد از اولین بازدید، اینترنت قطع شود هم کار می‌کند، چون همه‌چیز روی دستگاه شماست.</p></div>
<div><div class="ic">{IC['globe']}</div><h4>دوزبانه و متن‌باز</h4><p>رابط کامل فارسی و انگلیسی؛ کد پروژه با مجوز MIT در گیت‌هاب منتشر شده است.</p></div>
<div><div class="ic">{IC['bolt']}</div><h4>سبک و سریع</h4><p>بدون فریمورک سنگین؛ زیر ۱۰۰ کیلوبایت جاوااسکریپت و بارگذاری آنی.</p></div>
</div>
</section>'''
    else:
        steps = '''<h2>Get started in three steps</h2>
<div class="steps">
<div class="step card"><span class="n">1</span><h4>Enter your script</h4><p>Type, paste, or continue your last saved text, word count and time estimate are automatic.</p></div>
<div class="step card"><span class="n">2</span><h4>Tune the display</h4><p>Font size, speed, line spacing, color and margins, tested live on the same page.</p></div>
<div class="step card"><span class="n">3</span><h4>Perform</h4><p>Countdown, smooth scrolling, tap-to-pause and fullscreen, speak fluently on camera.</p></div>
</div>'''
        pipeline = f'''<h2>From script to flawless delivery, at a glance</h2>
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
        trust = f'''<section class="trust card">
<h2>Why you can trust VazheGo</h2>
<div class="trust-grid">
<div><div class="ic">{IC['shield']}</div><h4>Privacy-respecting</h4><p>Scripts stay in your browser only; VazheGo has no server that could ever see your text.</p></div>
<div><div class="ic">{IC['off']}</div><h4>Truly offline</h4><p>After the first visit it works with no internet, everything lives on your device.</p></div>
<div><div class="ic">{IC['globe']}</div><h4>Bilingual &amp; open source</h4><p>Full Persian and English UI; the code is MIT-licensed on GitHub.</p></div>
<div><div class="ic">{IC['bolt']}</div><h4>Light &amp; fast</h4><p>No heavy frameworks; under 100 KB of JavaScript and instant loading.</p></div>
</div>
</section>'''
    prompter_url = page_url(l, 'online-teleprompter')
    first_badge = f'<div class="first-pill">{t["first_pill"]} <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M13 2 3 14h7l-1 8 11-13h-7l1-7z"/></svg></div>'
    return f'''<div class="hero">
<div class="hero-bg" aria-hidden="true"><i class="hb hb1"></i><i class="hb hb2"></i><i class="hb hb3"></i><span class="dots"></span></div>
<div class="hero-copy">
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
                      mirror='آینهٔ افقی (برای شیشهٔ واژه‌گو)', indic='نشانگر خط فعال', count='شمارش معکوس ۳ ثانیه',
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
    """Features page, v1.4 graphic redesign: stat band, feature cards with
    numbered ribbon + tech chip + live animated scene, and roadmap trail."""
    if l == 'fa':
        h1 = 'امکانات واژه‌گو'
        intro = ('هر آنچه برای اجرای روان متن فارسی جلوی دوربین لازم دارید، سبک و سریع و بدون نیاز به نصب. '
                 'هر قابلیت با صحنهٔ متحرک زندهٔ خودش:')
        stats = [('۱۰', 'سطح سرعت اسکرول'), ('۱۰۰٪', 'کارکرد آفلاین'), ('۰', 'دادهٔ جمع‌آوری‌شده'), ('<۳۵ms', 'پاسخ لمس')]
        cards = [
            ('scroll', 'موتور اسکرول روان', 'rAF + transform',
             'اسکرول با requestAnimationFrame و transform، روان حتی برای متن‌های طولانی. ۱۰ سطح سرعت، تغییر حین اجرا، حالت زمان‌بندی‌شده بر اساس مدت هدف، درگ دستی و پرش پاراگراف.',
             'demo', '<div class="gfx gfx-scroll"><i>متن روان اجرا می‌شود…</i><i class="line l1"></i><i class="line l2"></i><i class="line l3"></i></div>'),
            ('fa', 'فارسیِ درست', 'RTL + Bidi',
             'رابط راست‌به‌چپ کامل، حفظ نیم‌فاصلهٔ U+200C، اعداد فارسی، هم‌ارزی ي/ك عربی در آمار و جست‌وجو و رندر صحیح متن ترکیبی فارسی/لاتین با Bidi.',
             'glyphs', '<div class="gfx gfx-glyphs"><i>نیم‌فاصله</i><i>۱۲۳۴</i><i>VazheGo</i><i>یِ ك → ی ک</i></div>'),
            ('ctl', 'کنترل کامل اجرا', 'کیبورد + لمس',
             'Play/Pause/Stop/Restart، مکث با لمس متن، پرش پاراگراف با PageUp/Down، تغییر سرعت با ↑↓، تمام‌صفحه با F و آینه با M.',
             'keys', '<div class="gfx gfx-keys"><i class="k">Space</i><i class="k">↑↓</i><i class="k">F</i><i class="k">M</i><i class="k">Esc</i></div>'),
            ('rec', 'ضبط ویدئو', 'MediaRecorder',
             'در نسخهٔ دسکتاپ با دوربین و MediaRecorder ضبط کنید و خروجی WebM را روی دستگاه ذخیره کنید؛ برای ویدئوهای شبکه‌های اجتماعی و دوره‌های آموزشی.',
             'cam', '<div class="gfx gfx-cam"><i class="rec-dot"></i><i class="cam-frame"></i><span class="gfx-lbl">REC</span></div>'),
            ('off', 'کارکرد آفلاین', 'Local-first',
             'کل موتور روی دستگاه اجرا می‌شود؛ متن آخر در localStorage ذخیره می‌شود و بدون اینترنت کار می‌کند. هیچ داده‌ای به هیچ سروری ارسال نمی‌شود.',
             'wifi', '<div class="gfx gfx-wifi"><i class="wifi-off"></i><span class="gfx-lbl">بدون اینترنت ✓</span></div>'),
            ('key', 'بدون حساب و امن', 'localStorage',
             'بدون ثبت‌نام؛ متن شما مال شماست و فقط در مرورگر همین دستگاه می‌ماند. پاک‌کردن دادهٔ مرورگر، همه‌چیز را حذف می‌کند.',
             'lock', '<div class="gfx gfx-lock"><i class="lock-b"></i><i class="lock-s"></i></div>'),
            ('ctl', 'آینه برای تجهیزات', 'Mirror',
             'آینهٔ افقی برای خوانش متن از شیشهٔ واژه‌گو سخت‌افزاری (Beam Splitter) با یک کلیک یا کلید M حین اجرا.',
             'mirror', '<div class="gfx gfx-mirror"><i class="m-line"></i><i class="m-line"></i><i class="m-line"></i></div>'),
            ('ctl', 'شمارش معکوس', 'Countdown',
             'شمارش معکوس ۳ ثانیه‌ای قبل از شروع اسکرول تا با آرامش شروع کنید؛ قابل خاموش‌کردن در تنظیمات.',
             'count', '<div class="gfx gfx-count"><i class="c-num fa-num">۳</i></div>'),
        ]
        roadmap_h = 'نقشهٔ راه'
        roadmap = [('حساب اختیاری و همگام‌سازی', 'هیچ‌وقت اجباری نمی‌شود'), ('کنترل از راه دور با دستگاه دوم', 'با QR'),
                   ('دنبال‌کردن گفتار', 'Voice-Following'), ('زیرنویس خودکار فارسی', 'خودکار')]
        cta = 'همین حالا امتحان کن'
        cta2 = 'واژه‌گوی آنلاین'
    else:
        h1 = 'VazheGo features'
        intro = ('Everything you need to deliver Persian scripts on camera, light, fast and install-free. '
                 'Every feature with its own live animated scene:')
        stats = [('10', 'scroll speed levels'), ('100%', 'offline capable'), ('0', 'data collected'), ('<35ms', 'tap response')]
        cards = [
            ('scroll', 'Smooth scroll engine', 'rAF + transform',
             'requestAnimationFrame + transform scrolling, smooth even on long scripts. 10 speed levels, live speed change, timed-to-duration mode, manual drag and paragraph jumps.',
             'demo', '<div class="gfx gfx-scroll"><i>the script flows smoothly…</i><i class="line l1"></i><i class="line l2"></i><i class="line l3"></i></div>'),
            ('fa', 'Persian done right', 'RTL + Bidi',
             'Full RTL interface, preserved U+200C half-spaces, Persian digits, Arabic ي/ك equivalence in stats and search, and correct mixed Persian/Latin rendering via Bidi.',
             'glyphs', '<div class="gfx gfx-glyphs"><i>half-space</i><i>۱۲۳۴</i><i>VazheGo</i><i>ي ك → ی ک</i></div>'),
            ('ctl', 'Full run control', 'Keyboard + touch',
             'Play/Pause/Stop/Restart, tap-to-pause on the text, paragraph jumps with PageUp/Down, ↑↓ speed, F fullscreen and M mirroring.',
             'keys', '<div class="gfx gfx-keys"><i class="k">Space</i><i class="k">↑↓</i><i class="k">F</i><i class="k">M</i><i class="k">Esc</i></div>'),
            ('rec', 'Video recording', 'MediaRecorder',
             'On desktop, record with your camera and MediaRecorder and save a WebM output to your device, for social videos and course lessons.',
             'cam', '<div class="gfx gfx-cam"><i class="rec-dot"></i><i class="cam-frame"></i><span class="gfx-lbl">REC</span></div>'),
            ('off', 'Works offline', 'Local-first',
             'The whole engine runs on-device; your last script is kept in localStorage and works without internet. Nothing is ever sent anywhere.',
             'wifi', '<div class="gfx gfx-wifi"><i class="wifi-off"></i><span class="gfx-lbl">No internet ✓</span></div>'),
            ('key', 'No account, private', 'localStorage',
             'No sign-up; your script is yours and stays in your own browser storage. Clearing browser data removes everything.',
             'lock', '<div class="gfx gfx-lock"><i class="lock-b"></i><i class="lock-s"></i></div>'),
            ('ctl', 'Beam-splitter mirror', 'Mirror',
             'Horizontal mirror for reading through hardware prompter glass, one click away, or the M key during a run.',
             'mirror', '<div class="gfx gfx-mirror"><i class="m-line"></i><i class="m-line"></i><i class="m-line"></i></div>'),
            ('ctl', 'Countdown', 'Countdown',
             'A 3-second countdown before the scroll starts so you begin calmly; can be disabled in settings.',
             'count', '<div class="gfx gfx-count"><i class="c-num">3</i></div>'),
        ]
        roadmap_h = 'Roadmap'
        roadmap = [('Optional accounts & sync', 'never mandatory'), ('Second-device remote', 'via QR'),
                   ('Voice-following', 'after benchmarking'), ('Automatic Persian subtitles', 'auto')]
        cta = 'Try it right now'
        cta2 = 'Online prompter'

    stat_band = ''.join('<div class="fstat"><b>' + v + '</b><span>' + s + '</span></div>' for v, s in stats)
    fcards = ''.join(
        '<article class="fcard card"><div class="fhead"><div class="ic">' + IC[k] + '</div>'
        '<h3>' + t2 + '</h3><span class="tech">' + tech + '</span></div><p>' + d + '</p>' + gfx + '</article>'
        for k, t2, tech, d, _, gfx in cards)
    roadmap_items = ''.join(
        '<div class="rm-item"><span class="rm-dot"></span><div><b>' + a + '</b><span>' + b + '</span></div></div>'
        for a, b in roadmap)

    return ('<section class="feat-hero"><h1>' + h1 + '</h1><p class="lead">' + intro + '</p>'
            '<div class="fstats">' + stat_band + '</div></section>\n'
            '<div class="fcards">' + fcards + '</div>\n'
            '<section class="card rm-wrap"><h2>' + roadmap_h + '</h2><div class="rm-trail">' + roadmap_items + '</div></section>\n'
            '<div class="uc-cta"><a class="btn btn-a" href="' + page_url(l, 'online-teleprompter') + '">' + cta + '</a>'
            '<a class="btn btn-g" href="' + page_url(l, 'downloads') + '">' + cta2 + '</a></div>')

FAQ_FA = [
 # (category, question, answer)، categories: عمومی، کار با متن و اجرا، تکنیکال، حریم خصوصی
 ('عمومی', 'واژه‌گو چه فرقی با بقیهٔ واژه‌گوها دارد؟',
  'واژه‌گو اولین واژه‌گوی فارسیِ رایگان و آفلاین است: فارسی را درست (نیم‌فاصله، اعداد، RTL) رندر می‌کند، بدون حساب کاربری و بدون ارسال متن به هیچ سروری کار می‌کند و بعد از اولین بازدید کامل آفلاین است.'),
 ('عمومی', 'واژه‌گو چیست و چه کاری انجام می‌دهد؟',
  'واژه‌گو یک واژه‌گو (متن‌خوان حرفه‌ای) تحت وب است؛ متن شما را روی صفحه با سرعت دلخواه اسکرول می‌کند تا جلوی دوربین بدون حافظه‌خوانی روان صحبت کنید، برای ویدئو، پادکست ویدئویی، ارائه و ضبط دورهٔ آموزشی.'),
 ('عمومی', 'واژه‌گو واقعاً رایگان است؟',
  'بله؛ کاملاً رایگان و متن‌باز. کد پروژه با مجوز MIT در سازمان گیت‌هاب VazheGo منتشر شده و ابزار هیچ هزینه‌ای، اشتراک، حساب یا «نسخهٔ پرو»، ندارد.'),
 ('عمومی', 'چه کسانی از واژه‌گو استفاده می‌کنند؟',
  'تولیدکنندگان محتوای ویدئویی، مدرس‌ها و معلم‌ها، سخنرانان و مجریان، بنیان‌گذاران و مدیران، خبرنگاران ویدئویی و هر کسی که باید متن آماده را جلوی دوربین روان اجرا کند.'),
 ('عمومی', 'واژه‌گو روی چه دستگاه‌هایی کار می‌کند؟',
  'هر دستگاهی با مرورگر مدرن: ویندوز، مک، لینوکس، اندروید و iOS، موبایل، تبلت و دسکتاپ. اپ‌های اختصاصی دسکتاپ و موبایل هم در مسیر انتشار هستند.'),
 ('عمومی', 'برای شروع باید نصب یا ثبت‌نام کنم؟',
  'نه؛ مرورگر را باز کنید، به صفحهٔ واژه‌گو بروید و شروع کنید. می‌توانید واژه‌گو را به‌عنوان PWA روی گوشی نصب کنید تا آفلاین هم همیشه در دسترس باشد.'),
 ('کار با متن و اجرا', 'چطور متن را وارد کنم؟',
  'متن را تایپ کنید یا از جایی کپی و Paste کنید. هر خطِ خالی یعنی پاراگراف جدید. شمارش کلمه و تخمین زمان اجرا خودکار انجام می‌شود و متن آخر به‌صورت خودکار ذخیره می‌شود.'),
 ('کار با متن و اجرا', 'سرعت اسکرول را چطور تنظیم کنم؟',
  'قبل از اجرا با اسلایدر «سرعت اسکرول» (۱ تا ۱۰) و حین اجرا با کلیدهای ↑ و ↓، تغییر بلافاصله اعمال می‌شود. حالت «زمان‌بندی کل اجرا» سرعت را طوری تنظیم می‌کند که اجرا دقیقاً در دقیقهٔ هدف تمام شود.'),
 ('کار با متن و اجرا', 'مکث و ادامهٔ اجرا چطور کار می‌کند؟',
  'حین اجرا روی متن بزنید تا مکث کند و دوباره بزنید تا ادامه پیدا کند؛ یا کلید Space را بزنید. برای شروع مجدد از ابتدا، دکمهٔ Restart یا پرش پاراگراف با PageUp/PageDown را داشته باشید.'),
 ('کار با متن و اجرا', 'اندازهٔ فونت و رنگ متن قابل تنظیم است؟',
  'بله؛ اندازه از ۲۸ تا ۱۱۰ پیکسل، فاصلهٔ خطوط، حاشیهٔ متن و رنگ متن (۴ رنگ بهینه برای خوانش)، همه قبل از اجرا قابل تنظیم و حین اجرا با + و − قابل تغییرند.'),
 ('کار با متن و اجرا', 'نیم‌فاصله و اعداد فارسی درست دیده می‌شوند؟',
  'بله؛ نیم‌فاصلهٔ U+200C دقیقاً حفظ می‌شود، اعداد به‌صورت فارسی (۱۲۳۴) نمایش داده می‌شوند و متن ترکیبی فارسی/لاتین با استاندارد یونیکد Bidi درست چیده می‌شود، این‌ها اولویت تست‌های پروژه هستند.'),
 ('کار با متن و اجرا', 'آینه (Mirror) برای چیست؟',
  'اگر از شیشهٔ واژه‌گو سخت‌افزاری (Beam Splitter) استفاده می‌کنید، متن به‌صورت آینه‌ای نمایش داده می‌شود تا در انعکاس درست خوانده شود. با تیک «آینهٔ افقی» یا کلید M فعال می‌شود.'),
 ('کار با متن و اجرا', 'شمارش معکوس قابل خاموش‌کردن است؟',
  'بله؛ تیک «شمارش معکوس ۳ ثانیه» را بردارید تا اجرا بلافاصله شروع شود. با شمارش معکوس، فرصت تنظیم نفس و نگاه به دوربین دارید.'),
 ('کار با متن و اجرا', 'چند متن مختلف را می‌توانم نگه دارم؟',
  'نسخهٔ وب متن آخر را در localStorage نگه می‌دارد؛ برای آرشیو کامل، متن‌ها را در فایل خودتان (مثلاً notes.txt) نگه دارید. مدیریت چند متن در نقشهٔ راه است.'),
 ('تکنیکال', 'آیا بدون اینترنت کار می‌کند؟',
  'بله؛ بعد از اولین بارگذاری، Service Worker فایل‌ها را روی دستگاه کش می‌کند و کل موتور بدون اینترنت کار می‌کند. متن‌ها هم روی دستگاه ذخیره می‌شوند، نه روی سرور.'),
 ('تکنیکال', 'کدام مرورگرها پشتیبانی می‌شوند؟',
  'کروم، اج، فایرفاکس و سافاری در نسخه‌های اخیر؛ روی اندروید و iOS هم. تمام منطق، HTML/CSS/JS خالص است بدون فریمورک سنگین، برای همین روی دستگاه‌های ضعیف هم روان اجرا می‌شود.'),
 ('تکنیکال', 'می‌توانم آن را به‌عنوان اپ نصب کنم؟',
  'بله؛ واژه‌گو یک PWA کامل است: در کروم/اندروید «Add to Home Screen» و در iOS سافاری Share → Add to Home Screen. آیکون، اجرای تمام‌صفحه و کارکرد آفلاین همان اپ بومی را دارد.'),
 ('تکنیکال', 'میان‌برهای کیبورد کدام‌ها هستند؟',
  'Space شروع/توقف · ↑↓ سرعت · PageUp/Down پرش پاراگراف · F تمام‌صفحه · M آینه · + و − اندازهٔ فونت · Esc خروج، همه در حین اجرا کار می‌کنند.'),
 ('تکنیکال', 'خروجی ضبط ویدئو با چه فرمتی است؟',
  'در دسکتاپ با MediaRecorder ضبط می‌شود و خروجی WebM روی دستگاه ذخیره می‌شود؛ قابل تبدیل به MP4 با هر ابزار تبدیل ویدئو. در اپ‌های بومی، ضبط با فرمت و کیفیت انتخابی در نقشهٔ راه است.'),
 ('تکنیکال', 'واژه‌گو روی چه فناوری‌هایی ساخته شده؟',
  'HTML/CSS/JS خالص + Service Worker، بدون فریمورک و بدون بک‌اند؛ فونت وزیرمتن (مجوز آزاد OFL) و بیلد پایتونیِ استاتیک. کل کد در گیت‌هاب VazheGo منتشر است.'),
 ('حریم خصوصی', 'متن‌هایم کجا ذخیره می‌شوند؟',
  'فقط در localStorage مرورگر همین دستگاه. هیچ داده‌ای به هیچ سروری ارسال نمی‌شود؛ واژه‌گو اصلاً سروری ندارد که متن شما را ببیند.'),
 ('حریم خصوصی', 'آیا کوکی یا آنالیتیکس دارید؟',
  'نه؛ هیچ کوکی ردیاب، آنالیتیکس شخصی یا تبلیغاتی وجود ندارد. GitHub Pages به‌عنوان میزبان، لاگ‌های استاندارد وب (مثل IP برای دسترسی به صفحات) را طبق سیاست خودش نگه می‌دارد، خارج از کنترل ما و عمومی برای هر سایت.'),
 ('حریم خصوصی', 'چطور همهٔ داده‌هایم را پاک کنم؟',
  'در تنظیمات مرورگر «Clear site data» برای vazhego.github.io را بزنید؛ متن، تنظیمات و تم پاک می‌شوند. کنترل کامل با شماست.'),
]

FAQ_EN = [
 ('General', 'What makes VazheGo different from other teleprompters?',
  'VazheGo is the first free and offline Persian VazheGo: it renders Persian correctly (half-spaces, digits, RTL), works with no account, never sends your script to any server, and runs fully offline after the first visit.'),
 ('General', 'What is VazheGo?',
  'A web-based teleprompter that scrolls your script at your chosen pace so you can speak fluently on camera for video, presentations and recorded lessons, without memorizing lines.'),
 ('General', 'Is VazheGo really free?',
  'Yes, completely free and open source (MIT) under the VazheGo GitHub organization. No subscription, no account, no "pro" tier.'),
 ('General', 'Who uses VazheGo?',
  'Video creators, teachers and instructors, speakers and presenters, founders and managers, video journalists, anyone who must deliver a prepared script on camera.'),
 ('General', 'Which devices does it work on?',
  'Any device with a modern browser: Windows, macOS, Linux, Android and iOS, mobile, tablet and desktop. Native desktop and mobile apps are on the way.'),
 ('General', 'Do I need to install or sign up?',
  'No. Open VazheGo page and start. Optionally install it as a PWA so it is always available offline.'),
 ('Script & delivery', 'How do I enter my script?',
  'Type or paste it; each blank line starts a new paragraph. Word count and duration estimate are automatic, and your last script is auto-saved.'),
 ('Script & delivery', 'How do I set scroll speed?',
  'Use the speed slider (1–10) before the run, or ↑/↓ during it, changes apply instantly. The "total run time" mode computes speed to finish at your target minute.'),
 ('Script & delivery', 'How does pause/resume work?',
  'Tap the text (or press Space) to pause and again to resume. Restart from the top or jump paragraphs with PageUp/PageDown.'),
 ('Script & delivery', 'Can I change font size and color?',
  'Yes, size from 28 to 110 px, line spacing, margins and one of four optimized reading colors, adjustable live with + and − during a run.'),
 ('Script & delivery', 'Are half-spaces and Persian digits rendered correctly?',
  'Yes. U+200C half-spaces are preserved exactly, digits render as Persian (۱۲۳۴), and mixed Persian/Latin text lays out correctly via Unicode Bidi, these are tested priorities.'),
 ('Script & delivery', 'What is mirroring for?',
  'For hardware beam-splitter glass: the text is mirrored so it reads correctly through the reflection. Toggle it in settings or with the M key.'),
 ('Script & delivery', 'Can the countdown be disabled?',
  'Yes, uncheck "3-second countdown" to start immediately, or keep it to settle your breath and eye contact before the scroll starts.'),
 ('Script & delivery', 'Can I keep several scripts?',
  'The web build keeps your last script in localStorage; for a full archive keep your own files. Multi-script management is on the roadmap.'),
 ('Technical', 'Does it work offline?',
  'Yes. After the first load a Service Worker caches everything; the engine runs with no internet, and scripts are stored on your device.'),
 ('Technical', 'Which browsers are supported?',
  'Recent Chrome, Edge, Firefox and Safari on desktop, Android and iOS. Everything is plain HTML/CSS/JS with no heavy framework, so it runs smoothly even on weak devices.'),
 ('Technical', 'Can I install it as an app?',
  'Yes, it is a full PWA: "Add to Home Screen" on Chrome/Android, or Share → Add to Home Screen on iOS Safari. You get an icon, fullscreen window and offline capability.'),
 ('Technical', 'What are the keyboard shortcuts?',
  'Space play/pause · ↑↓ speed · PageUp/Down jump · F fullscreen · M mirror · +/− font size · Esc exit, all during a run.'),
 ('Technical', 'What format is the video recording?',
  'On desktop it records via MediaRecorder to a WebM file saved on your device; convert to MP4 with any video tool. Native-format recording is on the roadmap.'),
 ('Technical', 'What is the tech stack?',
  'Plain HTML/CSS/JS + Service Worker; no framework, no backend; Vazirmatn font (OFL) and a Python static build. All code is on the VazheGo GitHub org.'),
 ('Privacy', 'Where are my scripts stored?',
  'Only in your own browser\u2019s localStorage. Nothing is sent to any server, VazheGo has no backend that could see your text.'),
 ('Privacy', 'Do you use cookies or analytics?',
  'No trackers, no personal analytics, no ad cookies. GitHub Pages keeps standard web logs (like IPs for page requests) per its own policy, outside our control and common to every site.'),
 ('Privacy', 'How do I delete all my data?',
  'Use "Clear site data" for vazhego.github.io in your browser settings; script, settings and theme are removed. You are in full control.'),
]

FAQ_CATS_FA = [('همه', 'همهٔ پرسش‌ها'), ('عمومی', 'عمومی'), ('کار با متن و اجرا', 'کار با متن و اجرا'), ('تکنیکال', 'تکنیکال'), ('حریم خصوصی', 'حریم خصوصی')]
FAQ_CATS_EN = [('همه', 'All'), ('عمومی', 'General'), ('کار با متن و اجرا', 'Script & delivery'), ('تکنیکال', 'Technical'), ('حریم خصوصی', 'Privacy')]

def faq_html(l):
    items = FAQ_FA if l == 'fa' else FAQ_EN
    cats = FAQ_CATS_FA if l == 'fa' else FAQ_CATS_EN
    if l == 'fa':
        h1 = 'پرسش‌های پرتکرار'
        intro = 'پاسخ هر آنچه دربارهٔ اولین واژه‌گوی فارسیِ رایگان و آفلاین باید بدانید، دسته‌بندی‌شده و قابل جست‌وجو.'
        ph = 'جست‌وجو در پرسش‌ها…'
        no_res = 'پرسشی با این عبارت پیدا نشد.'
    else:
        h1 = 'Frequently asked questions'
        intro = 'Everything about the first free & offline Persian VazheGo, categorized and searchable.'
        ph = 'Search questions…'
        no_res = 'No question matched your search.'
    chips = ''.join(f'<button class="faq-chip{" sel" if c=="همه" else ""}" data-cat="{c}">{lbl}</button>' for c, lbl in cats)
    blocks = ''.join(
        f'<details class="faq" data-cat="{c}" data-q="{q} {a}"><summary><span class="faq-cat">{c}</span>{q}</summary><p>{a}</p></details>'
        for c, q, a in items)
    return f"""<h1>{h1}</h1>
<p class="lead">{intro}</p>
<div class="faq-tools">
  <input class="faq-search input" id="faqSearch" type="search" placeholder="{ph}" aria-label="search faq">
  <div class="faq-chips" id="faqChips">{chips}</div>
</div>
<div class="faq-list" id="faqList">{blocks}</div>
<p class="faq-empty" id="faqEmpty" hidden>{no_res}</p>
<script>
(function(){{
  var q = document.getElementById('faqSearch'), chips = document.querySelectorAll('.faq-chip'),
      items = document.querySelectorAll('.faq'), empty = document.getElementById('faqEmpty'), cat = 'همه';
  function apply(){{
    var n = 0;
    items.forEach(function(el){{
      var okc = (cat === 'همه' || el.dataset.cat === cat);
      var okq = !q.value || el.dataset.q.toLowerCase().indexOf(q.value.toLowerCase()) > -1;
      var show = okc && okq; el.hidden = !show; if (show) n++;
    }});
    empty.hidden = n > 0;
  }}
  q.addEventListener('input', apply);
  chips.forEach(function(c){{ c.addEventListener('click', function(){{
    chips.forEach(function(x){{ x.classList.remove('sel'); }});
    c.classList.add('sel'); cat = c.dataset.cat; apply();
  }});}});
}})();
</script>"""

def about_html(l):
    if l == 'fa':
        return '''<h1>دربارهٔ واژه‌گو</h1>
<p>واژه‌گو در سال ۲۰۲۵ با یک مشاهدهٔ ساده شکل گرفت: فارسی‌زبان‌ها هم به اندازهٔ بقیهٔ دنیا جلوی دوربین صحبت می‌کنند، ویدئوهای آموزشی، محتوای شبکه‌های اجتماعی، پیام‌های سازمانی، اما ابزارهای واژه‌گو موجود یا RTL را درست پشتیبانی نمی‌کنند یا دادهٔ کاربر را به ابر می‌برند. واژه‌گو از روز اول قرار شد فارسی‌اول، آفلاین‌پسند و حرمت‌گذار به حریم خصوصی باشد.</p>
<h2>مأموریت</h2>
<p>ساختن استودیوی هوشمند محتوای گفتاری فارسی؛ از واژه‌گو رایگان امروز تا دنبال‌کردن گفتار و زیرنویس خودکار در نقشهٔ راه. چشم‌انداز بلندمدت ما این است که هر فارسی‌زبانِ خالق محتوا، ابزاری در سطح بهترین ابزارهای جهانی، و بومی‌تر از آن‌ها، در اختیار داشته باشد.</p>
<h2>اصول</h2>
<ul><li><b>Local-first:</b> موتور روی دستگاه شما اجرا می‌شود؛ اینترنت قطع، متن‌خوانی را متوقف نمی‌کند.</li>
<li><b>حریم خصوصی:</b> بدون حساب، بدون آنالیتیکس شخصی، بدون ارسال متن به سرور.</li>
<li><b>فارسی درست:</b> نیم‌فاصله، اعداد و متن ترکیبی اولویت تست‌ها هستند، نه جزئیات.</li>
<li><b>متن‌باز:</b> کل پروژه در سازمان <a href="https://github.com/VazheGo" rel="noopener">VazheGo روی گیت‌هاب</a> با مجوز MIT منتشر شده است.</li></ul>
<h2>سازنده</h2>
<p>واژه‌گو را <a href="https://amirmotefaker.ir" rel="noopener" target="_blank">امیر متفکر</a> ساخته است، ساخته شده با <span style="color:#E5484D">❤️</span> برای ایران و فارسی‌زبان‌های جهان.</p>
<h2>پیوند با ما</h2>
<p>پیشنهاد، گزارش خطا یا مشارکت؟ مخزن پروژه را ببینید: <a href="https://github.com/VazheGo/vazhego.github.io" rel="noopener">VazheGo/vazhego.github.io</a>. دامنهٔ رسمی vazhego.ir در آینده به همین سایت متصل می‌شود.</p>'''
    return '''<h1>About VazheGo</h1>
<p>VazheGo started in 2025 with a simple observation: Persian speakers record on camera as much as anyone else: courses, social content, company messages — yet existing teleprompters either render RTL incorrectly or push user data to the cloud. VazheGo was built Persian-first, offline-friendly and privacy-respecting from day one.</p>
<h2>Mission</h2>
<p>To build the intelligent spoken-content studio for Persian creators, from today’s free prompter to voice-following and automatic subtitles on the roadmap. Our long-term vision: every Persian content creator deserves tooling as good as the world’s best, and more native than any of it.</p>
<h2>Principles</h2>
<ul><li><b>Local-first:</b> the engine runs on your device; losing internet never stops the prompter.</li>
<li><b>Privacy:</b> no account, no personal analytics, no script ever leaving your browser.</li>
<li><b>Correct Persian:</b> half-spaces, digits and mixed text are test priorities, not details.</li>
<li><b>Open source:</b> the whole project lives on the <a href="https://github.com/VazheGo" rel="noopener">VazheGo</a> GitHub organization under MIT.</li></ul>
<h2>Founder</h2>
<p>VazheGo is built by <a href="https://amirmotefaker.ir" rel="noopener" target="_blank">Amir Motefaker</a>، built with <span style="color:#E5484D">&#10084;&#65039;</span> for Iran and Persian speakers worldwide.</p>
<h2>Get in touch</h2>
<p>Suggestions, bug reports or contributions? See the project repo: <a href="https://github.com/VazheGo/vazhego.github.io" rel="noopener">VazheGo/vazhego.github.io</a>. The official domain vazhego.ir will point to this site in the future.</p>'''

def use_cases_html(l):
    """Dedicated use-cases page, v1.4 graphic redesign: hero band, scene cards
    with side-by-side split panels (icon chip + stat chip + mini-scene), journey
    timeline and audience chips."""
    if l == 'fa':
        h1 = 'کاربردهای واژه‌گو'
        intro = ('هر کسی که باید متن آماده را جلوی دوربین اجرا کند، واژه‌گو ابزارش است؛ '
                 'از استودیوی خانگی تا خبرگزاری، بدون اینترنت و بدون نصب.')
        hero_chips = ['ویدئو', 'آموزش', 'ارائه', 'پادکست', 'خبر', 'آفلاین']
        cases = [
            ('cam', 'تولید محتوای ویدئویی', 'سوشال مدیا', '۹ از ۱۰ ویدئو',
             'ویدئوهای اینستاگرام، یوتیوب و آپارات را بدون «حافظه‌خوانیِ» شکننده ضبط کنید؛ متن جلوی دوربین است، شما فقط اجرا می‌کنید. مکث با لمس یعنی هیچ تِیکی به‌خاطر فراموشی خط از دست نمی‌رود.',
             'uc-video', '<div class="ucg ucg-video"><i class="clap"></i><i class="play"></i><i class="bar b1"></i><i class="bar b2"></i><i class="bar b3"></i></div>'),
            ('fa', 'دوره‌ها و تدریس آنلاین', 'آموزش', 'جلسه‌های دقیق',
             'درس‌ها را روان و بدون لحنِ خواندن ضبط کنید؛ هر پاراگراف با PageUp/Down قابل پرش است و زمان‌بندی کل اجرا معیارِ دقیقی برای «هر جلسه چند دقیقه» می‌دهد.',
             'uc-teach', '<div class="ucg ucg-teach"><i class="board"></i><i class="pen"></i></div>'),
            ('ctl', 'ارائه‌های سازمانی و پیام مدیران', 'کسب‌وکار', 'پیام بی‌لحن‌خوانی',
             'پیام‌های مهم شرکت و ارائه‌های سرمایه‌گذاری را دقیق، بدون «اِم‌اِم‌م» و با اعتماد اجرا کنید؛ خروجی حرفه‌ای برای جلسات، وبینارها و همه‌گیرنامه‌های ویدئویی.',
             'uc-biz', '<div class="ucg ucg-biz"><i class="tie"></i><i class="chart"></i></div>'),
            ('rec', 'پادکست ویدئویی و گفت‌وگو', 'رسانه', 'تمرکز روی گفت‌وگو',
             'اپیزودهای پادکست ویدئویی و اینتروهای حرفه‌ای ضبط کنید؛ متن ترکیبی فارسی/لاتین (نام‌ها، برندها) درست چیده می‌شود و تمرکز روی گفت‌وگو می‌ماند.',
             'uc-pod', '<div class="ucg ucg-pod"><i class="mic"></i><i class="wave"><b></b><b></b><b></b><b></b><b></b></i></div>'),
            ('key', 'خبر و گزارش ویدئویی', 'خبرنگاری', 'دقیقاً در زمان مقرر',
             'متن خبر یا گزارش را جلوی دوربین با سرعت خودتان اجرا کنید؛ حالت «زمان‌بندی کل اجرا» تضمین می‌کند گزارش دقیقاً در زمان مقرر تمام شود.',
             'uc-news', '<div class="ucg ucg-news"><i class="ticker"></i><i class="live fa-num">زنده</i></div>'),
            ('off', 'اجرا در هر جا، حتی بی‌اینترنت', 'آفلاین', '۰ نیاز به شبکه',
             'استودیوی خانگی، کلاس بدون اینترنت یا سفر: واژه‌گو PWA است و بعد از اولین بازدید، بی‌اینترنت هم اجرا می‌شود. متن هم روی همان دستگاه می‌ماند.',
             'uc-any', '<div class="ucg ucg-any"><i class="globe"></i><i class="bolt"></i></div>'),
        ]
        journey_h = 'مسیر اجرا، از ایده تا انتشار'
        journey = [('ایده و متن', 'نوشتن یا جای‌گذاری متن فارسی'), ('تنظیم اجرا', 'فونت، سرعت و رنگ دقیق‌شده'),
                   ('ضبط جلوی دوربین', 'اسکرول روان با مکثِ لمسی'), ('انتشار', 'سوشال، دوره یا جلسه')]
        who_h = 'برای چه کسانی؟'
        who = [('تولیدکنندگان محتوا', 'یوتیوب، اینستاگرام، آپارات'), ('مدرس‌ها', 'دورهٔ آنلاین و ویدئوهای آموزشی'),
               ('سخنرانان و مجریان', 'همایش، وبینار، اجرای زنده'), ('مدیران و بنیان‌گذاران', 'پیام شرکت، ارائه، سرمایه‌گذاری'),
               ('خبرنگاران ویدئویی', 'خبر، گزارش، مصاحبه آماده'), ('پادکسترها', 'پادکست ویدئویی و اینترو')]
        cta = 'همین حالا اجرای اول را تجربه کن، بدون نصب'
        cta2 = 'واژه‌گوی آنلاین'
        stat_lbl = 'امتیاز کاربرد'
    else:
        h1 = 'VazheGo use cases'
        intro = ('Anyone who must deliver a prepared script on camera has a use for VazheGo; '
                 'from a home studio to a newsroom, offline and install-free.')
        hero_chips = ['video', 'teaching', 'pitching', 'podcast', 'news', 'offline']
        cases = [
            ('cam', 'Video content creation', 'Social media', '9 of 10 videos',
             'Record Instagram, YouTube and Aparat videos without fragile memorization; the script is in front of you and you just perform. Tap-to-pause means no take is lost to a forgotten line.',
             'uc-video', '<div class="ucg ucg-video"><i class="clap"></i><i class="play"></i><i class="bar b1"></i><i class="bar b2"></i><i class="bar b3"></i></div>'),
            ('fa', 'Courses & online teaching', 'Education', 'exact lesson minutes',
             'Record lessons fluently without a "reading tone"; jump paragraphs with PageUp/Down and use timed-duration as a precise "minutes per lesson" meter.',
             'uc-teach', '<div class="ucg ucg-teach"><i class="board"></i><i class="pen"></i></div>'),
            ('ctl', 'Corporate & founder messaging', 'Business', 'no reading tone',
             'Deliver company messages and investor pitches precisely, without "umm", professional output for meetings, webinars and video memos.',
             'uc-biz', '<div class="ucg ucg-biz"><i class="tie"></i><i class="chart"></i></div>'),
            ('rec', 'Video podcast & talk shows', 'Media', 'focus on the talk',
             'Record podcast episodes and professional intros; mixed Persian/Latin text (names, brands) lays out correctly so the focus stays on the conversation.',
             'uc-pod', '<div class="ucg ucg-pod"><i class="mic"></i><i class="wave"><b></b><b></b><b></b><b></b><b></b></i></div>'),
            ('key', 'News & video reporting', 'Journalism', 'exactly on time',
             'Deliver news or reports on camera at your own pace; timed-duration mode guarantees the report ends exactly on time.',
             'uc-news', '<div class="ucg ucg-news"><i class="ticker"></i><i class="live">LIVE</i></div>'),
            ('off', 'Perform anywhere, even offline', 'Offline', 'zero network need',
             'Home studio, an offline classroom or on the road: VazheGo is a PWA and after the first visit it runs with no internet; scripts stay on the device.',
             'uc-any', '<div class="ucg ucg-any"><i class="globe"></i><i class="bolt"></i></div>'),
        ]
        journey_h = 'The run journey, from idea to publish'
        journey = [('Idea & script', 'write or paste the Persian text'), ('Tune the run', 'font, speed and color set'),
                   ('Record on camera', 'smooth scroll with tap-pause'), ('Publish', 'social, course or meeting')]
        who_h = 'Who is it for?'
        who = [('Content creators', 'YouTube, Instagram, Aparat'), ('Teachers', 'online courses & tutorials'),
               ('Speakers & hosts', 'conferences, webinars, live'), ('Managers & founders', 'company messages, pitches'),
               ('Video journalists', 'news, reports, interviews'), ('Podcasters', 'video podcasts & intros')]
        cta = 'Try your first run now, no install'
        cta2 = 'Online prompter'
        stat_lbl = 'use-case win'

    chips = ''.join(f'<span class="uc-chip">{c}</span>' for c in hero_chips)
    cards = ''.join(
        '<article class="ucc card"><div class="uch"><div class="ic">' + IC[k] + '</div>'
        '<div class="uct"><h3>' + t2 + '</h3><span class="tag">' + tag + '</span></div>'
        '<span class="uc-win">' + win + '</span></div><p>' + d + '</p>' + gfx + '</article>'
        for k, t2, tag, win, d, _, gfx in cases)
    jsteps = ''.join(
        '<div class="ucj-step"><span class="ucj-n">' + str(i + 1) + '</span><div><b>' + a + '</b><span>' + b + '</span></div></div>'
        for i, (a, b) in enumerate(journey))
    who_rows = ''.join('<div class="uc-who"><b>' + a + '</b><span>' + b + '</span></div>' for a, b in who)
    prompter_url = page_url(l, 'online-teleprompter')

    return ('<section class="uc-hero"><h1>' + h1 + '</h1><p class="lead">' + intro + '</p>'
            '<div class="uc-chips">' + chips + '</div></section>\n'
            '<div class="uccs">' + cards + '</div>\n'
            '<section class="card uc-flow"><h2>' + journey_h + '</h2><div class="ucj">' + jsteps + '</div></section>\n'
            '<section class="card uc-who-wrap"><h2>' + who_h + '</h2><div class="uc-who-grid">' + who_rows + '</div></section>\n'
            '<div class="uc-cta"><a class="btn btn-a" href="' + prompter_url + '">' + cta + '</a>'
            '<a class="btn btn-g" href="' + page_url(l, 'features') + '">' + cta2 + '</a></div>')

def downloads_html(l):
    REL = 'https://github.com/VazheGo/vazhego.github.io/releases'
    if l == 'fa':
        h1 = 'دریافت واژه‌گو'
        intro = ('همهٔ راه‌های اجرای واژه‌گو: اپ دسکتاپ برای ویندوز، مک و لینوکس؛ اپ موبایل اندروید؛ '
                 'وب‌اپ بدون نصب و PWA نصب‌شدنی. همه رایگان، همه با موتور واحد فارسی‌اول.')
        web_h = 'بدون نصب، همین حالا'
        web_p = 'وب‌اپ کامل در مرورگر؛ بدون نصب و بدون حساب. بعد از اولین بازدید آفلاین است.'
        web_cta = 'اجرای وب‌اپ'
        desk_h = 'اپ دسکتاپ، ویندوز، مک، لینوکس'
        desk_p = ('بسته‌های رسمی: نصب NSIS و Portable برای ویندوز؛ DMG برای مک (Intel و Apple Silicon)؛ '
                  'AppImage / deb / snap برای لینوکس. به‌صورت خودکار با هر انتشار نسخه ساخته می‌شوند.')
        plat = [
            ('win', 'ویندوز', 'exe · x64', 'نصب NSIS + Portable', 'apps/desktop/README.md', 'دسکتاپ · ویندوز'),
            ('mac', 'مک', 'dmg · x64/arm64', 'Intel و Apple Silicon', 'apps/desktop/README.md', 'دسکتاپ · مک'),
            ('linux', 'لینوکس', 'AppImage · deb · snap', 'توزیع‌های اصلی', 'apps/desktop/README.md', 'دسکتاپ · لینوکس'),
        ]
        mob_h = 'اپ موبایل، اندروید'
        mob_p = ('APK رسمی واژه‌گو برای اندرویم؛ در Cafe Bazaar هم منتشر می‌شود. نسخهٔ iOS در مسیر انتشار. '
                 'می‌توانید وب‌اپ را هم به‌عنوان PWA روی صفحهٔ اصلی نصب کنید.')
        pwa_h = 'PWA، نصب بدون فروشگاه'
        pwa_p = 'در کروم/اندروید «Add to Home Screen»؛ در سافاری iOS «Share → Add to Home Screen». آیکون، تمام‌صفحه و کارکرد آفلاین همان اپ بومی.'
        src_h = 'سورس و مشارکت'
        all_h = 'همهٔ بسته‌ها'
        all_p = 'هر نسخهٔ واژه‌گو با تمام بسته‌های دسکتاپ و موبایل در صفحهٔ انتشارهای گیت‌هاب منتشر می‌شود.'
    else:
        h1 = 'Download VazheGo'
        intro = ('Every way to run VazheGo: desktop app for Windows, macOS and Linux; the Android app; '
                 'the zero-install web app and installable PWA. All free, one Persian-first engine.')
        web_h = 'No install, right now'
        web_p = 'The full web app in your browser; no install, no account. Offline after the first visit.'
        web_cta = 'Open web app'
        desk_h = 'Desktop app, Windows, macOS, Linux'
        desk_p = ('Official packages: NSIS installer and Portable for Windows; DMG for macOS (Intel and Apple Silicon); '
                  'AppImage / deb / snap for Linux. Built automatically with every release.')
        plat = [
            ('win', 'Windows', 'exe · x64', 'NSIS installer + Portable', 'apps/desktop/README.md', 'Desktop · Windows'),
            ('mac', 'macOS', 'dmg · x64/arm64', 'Intel and Apple Silicon', 'apps/desktop/README.md', 'Desktop · macOS'),
            ('linux', 'Linux', 'AppImage · deb · snap', 'major distros', 'apps/desktop/README.md', 'Desktop · Linux'),
        ]
        mob_h = 'Mobile app, Android'
        mob_p = ('The official VazheGo APK for Android; also published on Cafe Bazaar. iOS release is on the way. '
                 'You can also install the web app as a PWA to your home screen.')
        pwa_h = 'PWA, install without a store'
        pwa_p = '"Add to Home Screen" on Chrome/Android; "Share → Add to Home Screen" on iOS Safari. Icon, fullscreen and offline just like a native app.'
        src_h = 'Source & contributing'
        all_h = 'All releases'
        all_p = 'Every VazheGo version ships with all desktop and mobile packages on the GitHub releases page.'

    prompter_url = page_url(l, 'online-teleprompter')
    plat_cards = ''.join(
        '<a class="dlc card" href="' + REL + '" rel="noopener" target="_blank">'
        '<div class="dl-ic ' + k + '">' + PLOGO[k] + '</div>'
        '<div class="dl-b"><h3>' + n + '</h3><span class="dl-f">' + f + '</span><span class="dl-s">' + s + '</span></div>'
        '<span class="dl-go">' + ('دریافت' if l == 'fa' else 'Get') + '</span></a>'
        for k, n, f, s, _r, _lab in plat)

    return ('<h1>' + h1 + '</h1>\n<p class="lead">' + intro + '</p>\n'

            '<section class="dl-web card"><div><h2>' + web_h + '</h2><p>' + web_p + '</p></div>'
            '<a class="btn btn-a" href="' + prompter_url + '">' + web_cta + '</a></section>\n'

            '<h2>' + desk_h + '</h2><p>' + desk_p + '</p>\n<div class="dl-grid">' + plat_cards + '</div>\n'

            '<section class="dl-web card"><div class="dl-mob"><div class="dl-ic android">' + PLOGO['android'] + '</div><div><h2>' + mob_h + '</h2><p>' + mob_p + '</p></div></div>'
            '<a class="btn btn-a" href="' + REL + '" rel="noopener" target="_blank">' + ('دریافت APK اندروید' if l == 'fa' else 'Get Android APK') + '</a></section>\n'

            '<section class="dl-web card"><div><h2>' + pwa_h + '</h2><p>' + pwa_p + '</p></div></section>\n'

            '<section class="dl-web card"><div><h2>' + all_h + '</h2><p>' + all_p + '</p></div>'
            '<a class="btn btn-g" href="' + REL + '" rel="noopener" target="_blank">' + (src_h if False else ('صفحهٔ انتشارها' if l == 'fa' else 'Releases page')) + '</a></section>')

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
<p>VazheGo does not need your data to work. This policy states plainly what happens, and what never does.</p>
<h2>What is stored</h2>
<ul><li>Your script and prompter settings (font size, speed, …)، only in <b>your browser’s localStorage</b>.</li>
<li>Your theme choice (light/dark), likewise, only on your device.</li></ul>
<h2>What is never sent</h2>
<ul><li>Scripts are never transmitted to, stored on, or analyzed by any server.</li><li>No analytics, trackers or advertising cookies exist.</li><li>No account or email is collected.</li></ul>
<h2>Deleting your data</h2>
<p>To remove everything, clear the site’s data in your browser settings (Clear site data). You are always in full control.</p>
<p>The site is hosted on GitHub Pages; GitHub retains standard web logs (such as IP and User-Agent for page requests) under its own policy, outside our control and common to every website.</p>'''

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
        'description': ('واژه‌گو فارسی رایگان برای اجرای متن و ضبط ویدئو' if l == 'fa'
                        else 'Free Persian VazheGo for script delivery and video recording'),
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
            'name': 'VazheGo Teleprompter', 'alternateName': 'واژه‌گو',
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
            'name': ('اجرای متن با واژه‌گو' if l == 'fa' else 'How to deliver a script with the VazheGo Persian VazheGo'),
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
            'name': ('دموی اجرای واژه‌گو' if l == 'fa' else 'VazheGo Persian VazheGo run demo'),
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
                            'acceptedAnswer': {'@type': 'Answer', 'text': a}} for _c, q, a in faq],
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
                         ('use-cases', use_cases_html),
                         ('downloads', downloads_html),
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

> The first free and offline Persian VazheGo, from script to flawless delivery. Open source (MIT), local-first, privacy-respecting. Bilingual: Persian (fa-IR, RTL) and English. Slogan: «از متن، تا اجرای بی‌نقص» / "From script to flawless delivery". Built by Amir Motefaker (https://amirmotefaker.ir) for Iran and Persian speakers worldwide.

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
        'description': 'واژه‌گو فارسی رایگان، Free Persian VazheGo',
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
            {'name': 'واژه‌گو', 'short_name': 'Prompter', 'url': '/online-teleprompter'},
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
