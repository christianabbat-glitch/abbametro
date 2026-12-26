// Keeps the whole app on the device. A new version downloads in the background and waits for the person's say-so.
const NAME = 'abbametro-' + '5ab15e8a2361', FILES = ['./', 'manifest.webmanifest', 'examples/london-red.json', 'examples/london-red.png', 'examples/london.json', 'examples/london.png', 'examples/nyc-red.json', 'examples/nyc-red.png', 'examples/nyc.json', 'examples/nyc.png', 'fonts/archivo-latin-ext-wght-italic.woff2', 'fonts/archivo-latin-ext-wght-normal.woff2', 'fonts/archivo-latin-wght-italic.woff2', 'fonts/archivo-latin-wght-normal.woff2', 'fonts/archivo.css', 'icons/apple-touch-icon.png', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/icon-maskable-512.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(NAME).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' }))))));
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(all => Promise.all(all.filter(n => n.startsWith('abbametro-') && n !== NAME).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('message', e => { if (e.data === 'go') self.skipWaiting() });
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  const page = e.request.mode === 'navigate';
  e.respondWith(caches.open(NAME).then(c => c.match(page ? './' : e.request, { ignoreSearch: true })).then(hit => hit || fetch(e.request)));
});
