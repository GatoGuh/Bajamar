// Primero la red (con revalidación: lo que no ha cambiado no se vuelve a bajar); si no hay conexión, la última copia guardada.
const C = 'bajamar';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url); if (r.method !== 'GET' || u.origin !== location.origin || r.headers.has('range')) return;
  e.respondWith((async () => {
    const c = await caches.open(C);
    try { const x = await fetch(r.mode === 'navigate' ? r.url : r, { cache: 'no-cache' }); if (x.ok && x.status === 200) e.waitUntil(c.put(r.url, x.clone())); return x; }
    catch (err) { const m = await c.match(r.url, { ignoreSearch: true }); if (m) return m; throw err; }
  })());
});
