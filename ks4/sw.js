// Offline copy of the Key Stage 4 menu. The page is always fetched fresh when there is internet, so new workbooks appear.
const CACHE = 'dt-ks4-540a2aaa4d6d';
const FILES = ["../book-kit/icons/cams-gears-pulleys-192.png", "../book-kit/icons/compound-cut-192.png", "../book-kit/icons/drawing-to-svg-192.png", "../book-kit/icons/gcse-revision-192.png", "../book-kit/icons/heic-to-jpeg-192.png", "../book-kit/icons/levers-linkages-192.png", "../book-kit/icons/material-properties-192.png", "../book-kit/icons/metals-alloys-192.png", "../book-kit/icons/nea-practice-192.png", "../book-kit/icons/papers-boards-192.png", "../book-kit/icons/polymers-192.png", "../book-kit/icons/smart-materials-challenge-192.png", "../book-kit/icons/smart-modern-composite-192.png", "../book-kit/icons/systems-electronics-192.png", "../book-kit/icons/textiles-192.png", "../book-kit/icons/thermoform-bauble-192.png", "../book-kit/icons/woods-and-timbers-192.png", "../fonts/files/lexend-latin-wght-normal.woff2", "../fonts/lexend.css", "../site.css?v=2c9def2f21", "./", "app.webmanifest", "icon-180.png", "icon-192.png", "index.html"];
self.addEventListener('install', (e) => { e.waitUntil(caches.open(CACHE).then((c) => Promise.all(FILES.map((f) => c.add(f).catch(() => {})))).then(() => self.skipWaiting())); });
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((x) => x.startsWith('dt-ks4-') && x !== CACHE).map((x) => caches.delete(x)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  const r = e.request; if (r.method !== 'GET') return;
  if (r.mode === 'navigate') { e.respondWith(fetch(r).then((res) => { const cp = res.clone(); caches.open(CACHE).then((c) => c.put('./', cp)); return res; }).catch(() => caches.match('./'))); return; }
  e.respondWith(caches.match(r, { ignoreVary: true }).then((hit) => hit || fetch(r)));
});
