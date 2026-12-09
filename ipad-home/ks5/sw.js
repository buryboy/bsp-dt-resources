// Offline copy of the Key Stage 5 menu. The page is always fetched fresh when there is internet, so new workbooks appear.
const CACHE = 'dt-ks5-9c85290deb72';
const FILES = ["../book-kit/icons/alevel-revision-192.png", "../book-kit/icons/compound-cut-192.png", "../book-kit/icons/critical-path-192.png", "../book-kit/icons/drawing-to-svg-192.png", "../book-kit/icons/grooved-pine-192.png", "../book-kit/icons/heic-to-jpeg-192.png", "../book-kit/icons/nea-alevel-192.png", "../book-kit/icons/thermoform-bauble-192.png", "../fonts/files/lexend-latin-wght-normal.woff2", "../fonts/lexend.css", "../site.css?v=2c9def2f21", "./", "app.webmanifest", "icon-180.png", "icon-192.png", "index.html"];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => Promise.all(FILES.map((f) => c.add(f).catch(() => {})))).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((x) => x.startsWith('dt-ks5-') && x !== CACHE).map((x) => caches.delete(x)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const r = e.request; if (r.method !== 'GET') return;
  if (r.mode === 'navigate') { e.respondWith(fetch(r).then((res) => { const cp = res.clone(); caches.open(CACHE).then((c) => c.put('./', cp)); return res; }).catch(() => caches.match('./'))); return; }
  e.respondWith(caches.match(r, { ignoreVary: true }).then((hit) => hit || fetch(r)));
});
