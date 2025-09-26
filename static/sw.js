self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open('brgy-v1').then((cache) => cache.addAll([
      '/',
      '/submit/',
      '/map/',
      '/static/manifest.webmanifest',
      '/static/css/app.css',
      '/static/js/app.js'
    ]))
  );
});

self.addEventListener('fetch', (e) => {
  e.respondWith(
    caches.match(e.request).then((resp) => resp || fetch(e.request).catch(() => resp))
  );
});


