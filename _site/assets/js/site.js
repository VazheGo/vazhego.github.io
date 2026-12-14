/* ==========================================================================
   واژه‌گو | VazheGo — shared site script (theme, nav, i18n helpers, toast)
   ========================================================================== */
'use strict';

/* ---------- theme (dark/light) ---------- */
(function initTheme() {
  const saved = localStorage.getItem('vazhego.theme');
  const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  const theme = saved || (prefersDark ? 'dark' : 'light');
  document.documentElement.setAttribute('data-theme', theme);
})();
function setTheme(t) {
  document.documentElement.setAttribute('data-theme', t);
  localStorage.setItem('vazhego.theme', t);
  updateThemeIcon();
}
function toggleTheme() {
  const cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  setTheme(cur === 'dark' ? 'light' : 'dark');
}
function updateThemeIcon() {
  const btn = document.getElementById('themeToggle');
  if (!btn) return;
  const dark = document.documentElement.getAttribute('data-theme') === 'dark';
  btn.innerHTML = dark
    ? '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2.5M12 19.5V22M2 12h2.5M19.5 12H22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M19.1 4.9l-1.8 1.8M6.7 17.3l-1.8 1.8"/></svg>'
    : '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  btn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'حالت تاریک');
}
document.addEventListener('DOMContentLoaded', function () {
  updateThemeIcon();
  const t = document.getElementById('themeToggle');
  if (t) t.addEventListener('click', toggleTheme);

  /* burger */
  const burger = document.getElementById('burgerBtn');
  const nav = document.getElementById('mainNav');
  if (burger && nav) {
    burger.addEventListener('click', function () { nav.classList.toggle('open'); burger.setAttribute('aria-expanded', nav.classList.contains('open')); });
  }

  /* year */
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
});

/* ---------- Persian digit + text utils (shared by fa pages) ---------- */
var FA_DIGITS = '۰۱۲۳۴۵۶۷۸۹';
function toFa(n) { return String(n).replace(/\d/g, function (d) { return FA_DIGITS[+d]; }); }
function pad2(n) { return String(n).padStart(2, '0'); }
function fmtTime(s) { s = Math.max(0, Math.round(s)); return pad2(Math.floor(s / 60)) + ':' + pad2(s % 60); }

/* ---------- toast ---------- */
function toast(msg) {
  var box = document.querySelector('.toast');
  if (!box) {
    box = document.createElement('div'); box.className = 'toast'; document.body.appendChild(box);
  }
  var el = document.createElement('div');
  el.className = 'toast-item'; el.textContent = msg;
  box.appendChild(el);
  requestAnimationFrame(function () { el.classList.add('show'); });
  setTimeout(function () { el.classList.remove('show'); setTimeout(function () { el.remove(); }, 300); }, 3000);
}

/* ---------- Persian normalizer (مستقل — برای matching و آمار) ---------- */
var PersianTextNormalizer = (function () {
  var MAP = { 'ي': 'ی', 'ك': 'ک', '\u0649': 'ی', '\u0629': 'ه' };
  function normalize(str) {
    var s = String(str);
    s = s.replace(/[يك\u0649\u0629]/g, function (c) { return MAP[c] || c; });
    s = s.replace(/\u0640/g, '');
    s = s.replace(/[ \t]{2,}/g, ' ');
    s = s.replace(/[\u0660-\u0669]/g, function (d) { return FA_DIGITS[+d]; });
    s = s.replace(/\u200C{2,}/g, '\u200C');
    s = s.replace(/(^|[ \n])\u200C|(\u200C(?=[ \n]|$))/g, function (m, a) { return a ? a : ''; });
    return s;
  }
  return { normalize: normalize };
})();

/* ---------- word counting (mixed fa/en) ---------- */
function countWords(t) {
  return PersianTextNormalizer.normalize(t).trim().split(/\s+/).filter(Boolean).length;
}
