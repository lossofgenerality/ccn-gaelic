/* Seanchaí Taighde · Research Seanchaí: service worker, so the app works offline.
   It caches only the app's own files, never the Seanchaí's answers (the kernel's calls are POSTs).
   VERSION changes with each release, so installed copies take the new one. © 2026 Computational Classnotes · CC BY-NC-SA 4.0 */
const VERSION = 'gaeilge-2026.12.25-0127';
const SHELL = ['./', './index.html', './theme.js', './voice.js', './voice-worker.js', './manifest.webmanifest', './library.html', './library/seanchai.html', './library/seanchai-sources.html', './library/spoken-irish-sources.html', './library/ogham.html',
  './brand/ccn-tile.svg', './brand/ccn-brand-stacked.png', './brand/ccn-brand-stacked-on-dark.png',
  './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png', './favicon-32.png', './art/ogham-stone.webp', './art/stone-band.jpg'];

/* shown for a page or a PDF that is not kept on the device, when there is no connection */
const AWAY = `<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>No connection · Gan nasc</title>
<body style="font:18px/1.5 system-ui,sans-serif;max-width:34em;margin:15vh auto;padding:0 20px;background:#F3F1E8;color:#17202B"><h1 style="font-size:1.5em">No connection <span lang="ga">· Gan nasc</span></h1>
<p>This page is not kept on your device. Open it again when you are connected.</p><p><a style="color:#1B5E3B" href="${self.registration.scope}">Back to the app</a></p>`;
const away = () => new Response(AWAY, { status: 503, headers: { 'Content-Type': 'text/html; charset=utf-8' } });

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(VERSION).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k.startsWith('gaeilge-') && k !== VERSION).map((k) => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (req.mode === 'navigate') {                         // the page: network first, the cached copy when offline
    e.respondWith(fetch(req).then((res) => { const copy = res.clone(); caches.open(VERSION).then((c) => c.put(req, copy)); return res; })
      .catch(() => caches.match(req, { ignoreSearch: true }).then((hit) => hit || away())));
    return;
  }
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') {
    e.respondWith(caches.open(VERSION).then((c) => c.match(req).then((hit) => {
      const net = fetch(req).then((res) => { c.put(req, res.clone()); return res; }).catch(() => hit);
      return hit || net;
    })));
    return;
  }
  if (url.origin === self.location.origin) {
    e.respondWith(caches.open(VERSION).then((c) => c.match(req).then((hit) => hit || fetch(req).then((res) => {
      if (res.ok) c.put(req, res.clone()); return res; }))));
  }
});
