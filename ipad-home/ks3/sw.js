// Offline copy of the Key Stage 3 menu. The page is always fetched fresh when there is internet, so new workbooks appear.
const CACHE = 'dt-ks3-54df86a5aced';
const FILES = ["../book-kit/icons/circuit-build-192.png", "../book-kit/icons/drawing-to-svg-192.png", "../book-kit/icons/heic-to-jpeg-192.png", "../book-kit/icons/ks3-electronics-192.png", "../book-kit/icons/tin-can-lamp-192.png", "../book-kit/icons/winter-wonderland-192.png", "../fonts/files/lexend-latin-wght-normal.woff2", "../fonts/lexend.css", "../site.css?v=2c9def2f21", "./", "app.webmanifest", "icon-180.png", "icon-192.png", "index.html"];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => Promise.all(FILES.map((f) => c.add(f).catch(() => {})))).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((x) => x.startsWith('dt-ks3-') && x !== CACHE).map((x) => caches.delete(x)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const r = e.request; if (r.method !== 'GET') return;
  if (r.mode === 'navigate') { e.respondWith(fetch(r).then((res) => { const cp = res.clone(); caches.open(CACHE).then((c) => c.put('./', cp)); return res; }).catch(() => caches.match('./'))); return; }
  e.respondWith(caches.match(r, { ignoreVary: true }).then((hit) => hit || fetch(r)));
});
