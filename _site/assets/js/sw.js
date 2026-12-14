/* ==========================================================================
   واژه‌گو | VazheGo — service worker (offline-first PWA)
   Strategy: app-shell precache + runtime cache-first for static assets,
   network-first fallback-cache for navigations. Persian teleprompter works
   fully offline after first visit.
   ========================================================================== */
'use strict';

var VERSION = 'vazhego-v1.1.0';
var SHELL = [
  '/',
  '/index.html',
  '/online-teleprompter.html',
  '/features.html',
  '/faq.html',
  '/about.html',
  '/privacy.html',
  '/terms.html',
  '/404.html',
  '/en',
  '/en/online-teleprompter.html',
  '/en/features.html',
  '/en/faq.html',
  '/en/about.html',
  '/en/privacy.html',
  '/en/terms.html',
  '/assets/css/main.css',
  '/assets/js/site.js',
  '/assets/js/prompter.js',
  '/assets/fonts/Vazirmatn-Variable-Regular.woff2',
  '/assets/fonts/Vazirmatn-Variable-Medium.woff2',
  '/assets/fonts/Vazirmatn-Variable-SemiBold.woff2',
  '/assets/fonts/Vazirmatn-Variable-Bold.woff2',
  '/assets/icons/favicon.svg',
  '/assets/icons/icon-192.png',
  '/assets/icons/icon-512.png',
  '/assets/icons/apple-touch-icon.png',
  '/manifest.webmanifest'
];

self.addEventListener('install', function (e) {
  e.waitUntil(function () {
    return caches.open(VERSION).then(function (c) {
      // addAll individually so one 404 (e.g. '/en' pretty URL) doesn't fail install
      return Promise.all(SHELL.map(function (u) {
        return c.add(new Request(u, { cache: 'reload' })).catch(function () { /* skip missing */ });
      }));
    }).then(function () { return self.skipWaiting(); });
  }());
});

self.addEventListener('activate', function (e) {
  e.waitUntil(function () {
    return caches.keys().then(function (keys) {
      return Promise.all(keys.filter(function (k) { return k !== VERSION; })
        .map(function (k) { return caches.delete(k); }));
    }).then(function () { return self.clients.claim(); });
  }());
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;

  /* navigations: network-first, fall back to cache (offline) */
  if (req.mode === 'navigate') {
    e.respondWith(function () {
      return fetch(req).then(function (res) {
        var copy = res.clone();
        caches.open(VERSION).then(function (c) { c.put(req, copy); });
        return res;
      }).catch(function () {
        return caches.match(req).then(function (hit) {
          if (hit) return hit;
          // pretty URL fallback: /faq -> /faq.html
          var pretty = new URL(req.url);
          var alt = pretty.pathname.replace(/\/$/, '') + '.html';
          return caches.match(alt.pathname !== pretty.pathname ? new Request(alt) : req)
            .then(function (h2) { return h2 || caches.match('/404.html'); })
            .catch(function () { return caches.match('/404.html'); });
        });
      });
    }());
    return;
  }

  /* static assets: cache-first */
  var url = new URL(req.url);
  if (url.origin === location.origin) {
    e.respondWith(function () {
      return caches.match(req).then(function (hit) {
        if (hit) return hit;
        return fetch(req).then(function (res) {
          if (res.ok) {
            var copy = res.clone();
            caches.open(VERSION).then(function (c) { c.put(req, copy); });
          }
          return res;
        });
      });
    }());
  }
});
