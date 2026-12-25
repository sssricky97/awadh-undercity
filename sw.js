/* Only for the daily reminder. It keeps no copy of the game, so nobody is ever stuck on an old version. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('push', e => e.waitUntil(self.registration.showNotification('Aaj ka Danav aa gaya!', { body: 'Ek round khelo, streak bachao 🔥', icon: 'data/icon192.png', badge: 'data/icon192.png', tag: 'aaj', lang: 'hi-Latn' })));
self.addEventListener('notificationclick', e => { e.notification.close(); e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(L => { const c = L.find(c => c.url.startsWith(self.registration.scope)); return c ? c.focus() : self.clients.openWindow('./?s=yaad'); })); });
