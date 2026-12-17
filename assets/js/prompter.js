/* ==========================================================================
   واژه‌گو | VazheGo — prompter engine (embedded online teleprompter)
   Local-first scroll engine: requestAnimationFrame + transform.
   Keys: Space play/pause · ↑↓ speed · PgUp/PgDn jump · F fullscreen ·
         M mirror · +/- font size · Esc exit
   ========================================================================== */
'use strict';

var RUN = {
  playing: false, pos: 0, max: 1, lastT: 0, raf: null,
  elapsed: 0, pxPerSec: 60, dragY: 0, dragging: false, moved: false
};

var P = {
  size: 52, speed: 4, lineH: 1.9, color: '#F5F7FA', margin: 8,
  mirror: false, indic: true, count: true, minutes: 0
};
try {
  var sp = JSON.parse(localStorage.getItem('vazhego.prompter') || 'null');
  if (sp) P = Object.assign(P, sp);
} catch (e) {}

function saveP() { localStorage.setItem('vazhego.prompter', JSON.stringify(P)); }

/* DOM refs filled on load */
var el = {};
function $(id) { return document.getElementById(id); }

function initPrompter() {
  el = {
    text: $('pText'), title: $('pTitle'),
    words: $('stWords'), time: $('stTime'),
    size: $('sSize'), vSize: $('vSize'),
    speed: $('sSpeed'), vSpeed: $('vSpeed'),
    lineH: $('sLineH'), vLineH: $('vLineH'),
    margin: $('sMargin'), vMargin: $('vMargin'),
    minutes: $('sMinutes'), vMinutes: $('vMinutes'),
    colors: $('textColors'),
    cMirror: $('cMirror'), cIndic: $('cIndic'), cCount: $('cCount'),
    runText: $('runText'), viewport: $('viewport'), readLine: $('readLine'),
    runTitle: $('runTitle'), countdown: $('countdown'), cdNum: $('cdNum'),
    progFill: $('progFill'), runElapsed: $('runElapsed'), runRemain: $('runRemain'),
    runSpeedLbl: $('runSpeedLbl'), tapHint: $('tapHint'),
    playPause: $('runPlayPause'), icPlay: $('icPlay'), icPause: $('icPause'),
    runScreen: $('runScreen')
  };
  if (!el.text) return; // prompter not on this page

  // restore last text (local-first)
  var savedTxt = localStorage.getItem('vazhego.lastText');
  if (savedTxt && !el.text.value.trim()) el.text.value = savedTxt;
  var savedTitle = localStorage.getItem('vazhego.lastTitle');
  if (savedTitle && el.title) el.title.value = savedTitle;

  bindControls();
  updateStats();
  el.text.addEventListener('input', function () {
    updateStats();
    localStorage.setItem('vazhego.lastText', el.text.value);
    clearTimeout(window.__t);
    window.__t = setTimeout(function () { localStorage.setItem('vazhego.lastText', el.text.value); }, 300);
  });
}

function bindControls() {
  function rng(input, val, apply) {
    input.value = val;
    input.addEventListener('input', function () { apply(parseFloat(input.value)); syncUI(); saveP(); });
  }
  rng(el.size, P.size, function (v) { P.size = v; });
  rng(el.speed, P.speed, function (v) { P.speed = v; });
  rng(el.lineH, P.lineH, function (v) { P.lineH = v; });
  rng(el.margin, P.margin, function (v) { P.margin = v; });
  rng(el.minutes, P.minutes, function (v) { P.minutes = v; });

  el.cMirror.checked = P.mirror; el.cIndic.checked = P.indic; el.cCount.checked = P.count;
  el.cMirror.addEventListener('change', function () { P.mirror = el.cMirror.checked; saveP(); });
  el.cIndic.addEventListener('change', function () { P.indic = el.cIndic.checked; saveP(); });
  el.cCount.addEventListener('change', function () { P.count = el.cCount.checked; saveP(); });

  if (el.colors) {
    Array.prototype.forEach.call(el.colors.querySelectorAll('.sw'), function (s) {
      s.classList.toggle('sel', s.getAttribute('data-v') === P.color);
      s.addEventListener('click', function () {
        P.color = s.getAttribute('data-v');
        Array.prototype.forEach.call(el.colors.querySelectorAll('.sw'), function (x) { x.classList.remove('sel'); });
        s.classList.add('sel');
        saveP();
      });
    });
  }
  syncUI();
}

function syncUI() {
  el.vSize.textContent = toFa ? toFa(P.size) : P.size;
  el.vSpeed.textContent = toFa ? toFa(P.speed) : P.speed;
  el.vLineH.textContent = toFa ? toFa(P.lineH) : P.lineH;
  el.vMargin.textContent = toFa ? toFa(P.margin) : P.margin;
  el.vMinutes.textContent = P.minutes > 0 ? ((toFa ? toFa(P.minutes) : P.minutes) + (window.__lang === 'en' ? ' min' : ' دقیقه')) : (window.__lang === 'en' ? 'Auto' : 'خودکار');
}

function updateStats() {
  var t = el.text.value;
  var w = countWords(t);
  var sec = Math.max(1, Math.round(w / 130 * 60));
  if (el.words) el.words.textContent = (toFa ? toFa(w) : w) + (window.__lang === 'en' ? ' words' : ' کلمه');
  if (el.time) el.time.textContent = window.__lang === 'en' ? '≈ ' + fmtTime(sec) : '≈ ' + (sec < 60 ? (toFa(sec) + ' ثانیه') : (toFa(Math.floor(sec / 60)) + ' دقیقه'));
}

/* ---------- run screen ---------- */
function openRun() {
  var txt = el.text.value.trim();
  var L = window.__lang === 'en';
  if (!txt) { toast(L ? 'Type or paste some text first.' : 'اول متنی بنویسید یا Paste کنید.'); el.text.focus(); return; }
  localStorage.setItem('vazhego.lastText', el.text.value);
  if (el.title) localStorage.setItem('vazhego.lastTitle', el.title.value);
  el.runTitle.textContent = (el.title && el.title.value.trim()) || (L ? 'Untitled' : 'متن بی‌نام');

  var paras = txt.split(/\n/).map(function (s) { return s.trim(); })
    .filter(function (p, i, a) { return p || (a[i - 1] && a[i - 1] !== ''); });
  el.runText.innerHTML = paras.map(function (p) { return '<p>' + escapeHtml(p) + '</p>'; }).join('');

  applyStyle();
  el.runScreen.classList.add('open');
  document.body.style.overflow = 'hidden';
  requestAnimationFrame(function () {
    measure();
    resetRun();
    var h = el.tapHint; h.style.opacity = .85;
  });
}
function closeRun() {
  pauseRun();
  el.runScreen.classList.remove('open');
  document.body.style.overflow = '';
  if (document.fullscreenElement) { try { document.exitFullscreen(); } catch (e) {} }
}
function applyStyle() {
  el.runText.style.fontSize = P.size + 'px';
  el.runText.style.lineHeight = P.lineH;
  el.runText.style.color = textColor();

  function textColor() {
    // light theme: very light text is unreadable on the light surface — darken it
    var col = P.color || '#F5F7FA';
    if (document.documentElement.getAttribute('data-theme') !== 'light') return col;
    var r = parseInt(col.substr(1, 2), 16), g = parseInt(col.substr(3, 2), 16), b = parseInt(col.substr(5, 2), 16);
    var lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255;
    return lum > 0.5 ? '#16273D' : col;
  }
  el.runText.style.paddingLeft = el.runText.style.paddingRight = (P.margin + 4) + '%';
  el.viewport.style.transform = P.mirror ? 'scaleX(-1)' : '';
  el.readLine.style.opacity = P.indic ? .9 : 0;
  el.runSpeedLbl.textContent = (window.__lang === 'en' ? 'Speed ' : 'سرعت ') + (toFa ? toFa(P.speed) : P.speed);
}
function measure() {
  el.runText.style.transform = 'translateY(0)';
  RUN.max = Math.max(1, el.runText.scrollHeight - window.innerHeight * .34 - 40);
  var base = 14 + P.speed * 13;
  RUN.pxPerSec = P.minutes > 0 ? RUN.max / (P.minutes * 60) : base * (P.size / 52);
}
function resetRun() {
  RUN.pos = 0; RUN.elapsed = 0; RUN.playing = false;
  setPos(0); updateIcons(); updateHud();
}
function setPos(p) {
  RUN.pos = Math.min(RUN.max, Math.max(0, p));
  el.runText.style.transform = 'translateY(' + (-RUN.pos) + 'px)';
  updateHud();
}
function updateHud() {
  var pr = RUN.max ? RUN.pos / RUN.max : 0;
  el.progFill.style.width = (pr * 100).toFixed(1) + '%';
  var rem = RUN.pxPerSec > 0 ? (RUN.max - RUN.pos) / RUN.pxPerSec : 0;
  el.runRemain.textContent = fmtTime(rem);
  el.runElapsed.textContent = fmtTime(RUN.elapsed);
}
function tick(ts) {
  if (!RUN.playing) return;
  var dt = (ts - RUN.lastT) / 1000; RUN.lastT = ts;
  RUN.elapsed += dt;
  setPos(RUN.pos + RUN.pxPerSec * dt);
  if (RUN.pos >= RUN.max) { finishRun(); return; }
  RUN.raf = requestAnimationFrame(tick);
}
function playRun() { RUN.playing = true; RUN.lastT = performance.now(); updateIcons(); RUN.raf = requestAnimationFrame(tick); }
function pauseRun() { RUN.playing = false; if (RUN.raf) cancelAnimationFrame(RUN.raf); updateIcons(); }
function finishRun() {
  pauseRun(); RUN.pos = RUN.max; setPos(RUN.max);
  toast(window.__lang === 'en' ? 'End of script ✓' : 'اجرای متن کامل شد ✓');
}
function updateIcons() {
  el.icPlay.style.display = RUN.playing ? 'none' : 'block';
  el.icPause.style.display = RUN.playing ? 'block' : 'none';
}
function jumpPara(dir) {
  var ps = el.runText.querySelectorAll('p');
  var target = RUN.pos + dir * window.innerHeight * .5, best = 0, bd = 1e9;
  Array.prototype.forEach.call(ps, function (p) {
    var d = Math.abs(p.offsetTop - 34 - target);
    if (d < bd) { bd = d; best = p.offsetTop - 34; }
  });
  setPos(best);
}
function startWithCountdown() {
  if (P.count) {
    el.countdown.classList.add('open');
    var n = 3; el.cdNum.textContent = toFa ? toFa(n) : n;
    var iv = setInterval(function () {
      n--;
      if (n <= 0) { clearInterval(iv); el.countdown.classList.remove('open'); playRun(); }
      else {
        el.cdNum.textContent = toFa ? toFa(n) : n;
        el.cdNum.style.animation = 'none'; void el.cdNum.offsetWidth; el.cdNum.style.animation = '';
      }
    }, 1000);
  } else playRun();
}
function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, function (c) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
  });
}

/* ---------- wiring ---------- */
document.addEventListener('DOMContentLoaded', function () {
  if (typeof initPrompter === 'function') initPrompter();
  var b = $('btnRun'); if (b) b.addEventListener('click', function () { openRun(); setTimeout(startWithCountdown, 350); });
  var pp = $('runPlayPause');
  if (pp) pp.addEventListener('click', function () {
    if (!RUN.playing && RUN.pos >= RUN.max) resetRun();
    if (RUN.playing) pauseRun(); else playRun();
  });
  ['runExit', 'runStop'].forEach(function (id) {
    var x = $(id);
    if (x) x.addEventListener('click', x.id === 'runExit' ? closeRun : finishRun);
  });
  var rw = $('runRew'); if (rw) rw.addEventListener('click', function () { resetRun(); });
  var fwd = $('runForward'), back = $('runRewind');
  if (back) back.addEventListener('click', function () { jumpPara(-1); });
  if (fwd) fwd.addEventListener('click', function () { jumpPara(1); });
  var mir = $('runMirrorBtn');
  if (mir) mir.addEventListener('click', function () { P.mirror = !P.mirror; saveP(); applyStyle(); });
  var fu = $('runFontUp'), fd = $('runFontDown');
  if (fu) fu.addEventListener('click', function () { P.size = Math.min(110, P.size + 4); saveP(); applyStyle(); measure(); });
  if (fd) fd.addEventListener('click', function () { P.size = Math.max(28, P.size - 4); saveP(); applyStyle(); measure(); });
  var fsBtn = $('runFs');
  if (fsBtn) fsBtn.addEventListener('click', toggleFs);

  /* pointer drag on viewport */
  var vp = $('viewport');
  if (vp) {
    vp.addEventListener('pointerdown', function (e) {
      if (e.target.closest('button')) return;
      RUN.dragging = true; RUN.dragY = e.clientY; RUN.moved = false;
      vp.classList.add('dragging');
      try { vp.setPointerCapture(e.pointerId); } catch (err) {}
    });
    vp.addEventListener('pointermove', function (e) {
      if (RUN.dragging && Math.abs(e.clientY - RUN.dragY) > 6) RUN.moved = true;
      if (!RUN.dragging) return;
      setPos(RUN.pos - (e.clientY - RUN.dragY)); RUN.dragY = e.clientY;
    });
    vp.addEventListener('pointerup', function () { RUN.dragging = false; vp.classList.remove('dragging'); });
    vp.addEventListener('click', function (e) {
      if (e.target.closest('button') || RUN.moved) return;
      if (!el.runText) return;
      if (RUN.playing) pauseRun(); else if (RUN.pos < RUN.max) playRun();
      var h = $('tapHint'); if (h) setTimeout(function () { h.style.opacity = 0; }, 1800);
    });
  }
});
function toggleFs() {
  var rs = document.getElementById('runScreen');
  if (document.fullscreenElement) { document.exitFullscreen(); }
  else if (rs.requestFullscreen) rs.requestFullscreen().catch(function () {});
}
document.addEventListener('keydown', function (e) {
  var rs = document.getElementById('runScreen');
  if (!rs || !rs.classList.contains('open')) return;
  if (['INPUT', 'TEXTAREA'].indexOf(e.target.tagName) >= 0) return;
  var k = e.key;
  if (k === ' ' || k === 'Enter') { e.preventDefault(); document.getElementById('runPlayPause').click(); }
  else if (k === 'ArrowUp') { P.speed = Math.min(10, P.speed + 1); saveP(); applyStyle(); measure(); toast((window.__lang === 'en' ? 'Speed: ' : 'سرعت: ') + (toFa ? toFa(P.speed) : P.speed)); }
  else if (k === 'ArrowDown') { P.speed = Math.max(1, P.speed - 1); saveP(); applyStyle(); measure(); toast((window.__lang === 'en' ? 'Speed: ' : 'سرعت: ') + (toFa ? toFa(P.speed) : P.speed)); }
  else if (k === 'PageUp' || k === 'PageDown') { e.preventDefault(); jumpPara(k === 'PageUp' ? -1 : 1); }
  else if (k === 'f' || k === 'F') toggleFs();
  else if (k === 'm' || k === 'M') document.getElementById('runMirrorBtn').click();
  else if (k === 'Escape') closeRun();
  else if (k === 'ArrowLeft') jumpPara(1);
  else if (k === 'ArrowRight') jumpPara(-1);
  else if (k === '+' || k === '=') { P.size = Math.min(110, P.size + 4); saveP(); applyStyle(); measure(); }
  else if (k === '-') { P.size = Math.max(28, P.size - 4); saveP(); applyStyle(); measure(); }
});
