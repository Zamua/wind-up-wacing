// The page comes from the network when there is one. Files in a/ never change under their name, so each is fetched once and kept, also for playing offline.
const V = '__VERSION__', FILES = __FILES__, NOW = new Set(Object.values(FILES)), SHELL = 'smallhours-page', KEEP = 'smallhours-files', root = new URL('./', location.href);
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(SHELL).then(c => c.addAll(['./', 'manifest.json', 'icon-192.png', 'icon-180.png'].map(u => new Request(u, { cache: 'reload' })))).catch(() => { })); });
self.addEventListener('activate', e => e.waitUntil((async () => { for (const n of await caches.keys()) if (n.startsWith('smallhours-') && n !== SHELL && n !== KEEP) await caches.delete(n); const c = await caches.open(KEEP); for (const q of await c.keys()) if (!NOW.has(q.url.slice(root.href.length))) await c.delete(q); await self.clients.claim(); })()));
const kept = async url => { const c = await caches.open(KEEP), h = await c.match(url); if (h) return h; const r = await fetch(url); if (r.ok && r.status === 200) c.put(url, r.clone()).catch(() => { }); return r; };
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url); if (e.request.method !== 'GET' || !u.href.startsWith(root.href) || u.pathname.startsWith('/api/')) return; const p = u.href.slice(root.href.length).replace(/[?#].*$/, ''); if (p === 'version.json') return;
  if (e.request.mode === 'navigate') { e.respondWith(fetch(u.href, { cache: 'no-cache' }).then(r => { if (r.ok) { const k = r.clone(); caches.open(SHELL).then(c => c.put('./', k)); } return r; }).catch(() => caches.match('./'))); return; }
  if (p.startsWith('a/')) { e.respondWith(kept(root.href + p)); return; }
  const old = p.match(/^v-\w+\/((?:data|tex|img|fonts)\/.+)$/); if (old && FILES[old[1]] && !old[1].endsWith('.bin')) { e.respondWith(kept(root.href + FILES[old[1]])); return; }   // a page from before the names had hashes
  e.respondWith(fetch(e.request).then(r => { if (r.ok && r.status === 200) { const k = r.clone(); caches.open(SHELL).then(c => c.put(e.request, k)).catch(() => { }); } return r; }).catch(() => caches.match(e.request, { ignoreSearch: true })));
});
