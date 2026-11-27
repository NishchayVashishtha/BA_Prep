/* PS Launchpad service worker. Placeholders below are filled in by tools/precache.mjs after the build. */
const VERSION = '__VERSION__';
const CACHE = 'psl-' + VERSION;
const PRECACHE = __PRECACHE__;

self.addEventListener('install', (e) => {
  e.waitUntil((async () => {
    const c = await caches.open(CACHE);
    // add one by one so a single missing optional file cannot abort the install
    await Promise.all(PRECACHE.map(async (u) => { try { const r = await fetch(u, { cache: 'reload' }); if (r.ok) await c.put(u, r); } catch (_) {} }));
  })());
});
self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k.startsWith('psl-') && k !== CACHE) await caches.delete(k);
    await self.clients.claim();
  })());
});
self.addEventListener('message', (e) => { if (e.data === 'SKIP_WAITING') self.skipWaiting(); });
self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const u = new URL(req.url);
  if (u.origin !== location.origin) return;
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    let hit = await c.match(req, { ignoreSearch: true });
    if (!hit && req.mode === 'navigate') {
      const p = u.pathname.endsWith('/') ? u.pathname : u.pathname + '/';
      hit = await c.match(p) || await c.match(p + 'index.html');
    }
    if (hit) return hit;
    try {
      const r = await fetch(req);
      if (r.ok && u.pathname.startsWith('__BASE__')) c.put(req, r.clone());
      return r;
    } catch (err) {
      if (req.mode === 'navigate') { const h = await c.match('__BASE__'); if (h) return h; }
      throw err;
    }
  })());
});
