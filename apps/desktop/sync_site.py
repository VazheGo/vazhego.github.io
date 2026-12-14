#!/usr/bin/env python3
"""Copy the built static site into the desktop app bundle (for full offline)."""
import os, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SITE_OUT = os.path.join(ROOT, '_site')
APP_SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
ICONS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icons')

if os.path.isdir(APP_SITE):
    shutil.rmtree(APP_SITE)
shutil.copytree(SITE_OUT, APP_SITE)

# icons for the app bundle
os.makedirs(ICONS, exist_ok=True)
for f in ('icon-512.png', 'icon-192.png'):
    shutil.copy2(os.path.join(ROOT, 'assets', 'icons', f), os.path.join(ICONS, f))
print('synced _site ->', APP_SITE)
