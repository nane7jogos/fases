var CACHE = "fases-v2";
var ARQUIVOS = [
  "/fases/",
  "/fases/index.html",
  "/fases/manifest.webmanifest",
  "/fases/icon-192.png",
  "/fases/icon-512.png",
  "/fases/icon-maskable-512.png",
  "/fases/share.png"
];
self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(ARQUIVOS); }).then(function () { return self.skipWaiting(); })
  );
});
self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (nomes) {
      return Promise.all(nomes.map(function (n) { if (n !== CACHE) return caches.delete(n); }));
    }).then(function () { return self.clients.claim(); })
  );
});
self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request).then(function (resp) {
      return resp || fetch(e.request).then(function (rede) {
        var copia = rede.clone();
        caches.open(CACHE).then(function (c) { c.put(e.request, copia); });
        return rede;
      });
    })
  );
});
