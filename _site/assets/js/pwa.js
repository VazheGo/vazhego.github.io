/* VazheGo PWA: service worker registration */
if ('serviceWorker' in navigator) {
  window.addEventListener('load', function () {
    navigator.serviceWorker.register('/assets/js/sw.js').catch(function () {
      /* offline mode unavailable — the prompter still works fully in-page */
    });
  });
}
