var CACHE = "fases-v3";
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
      return Promise.all(nomes.map(function (n) { if (n.indexOf("fases-") === 0 && n !== CACHE) return caches.delete(n); /* só os caches do FASES */ }));
    }).then(function () { return self.clients.claim(); })
  );
});
self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  /* rede primeiro (consertos chegam na hora); cache só sem internet */
  e.respondWith(
    fetch(e.request).then(function (rede) {
      if (rede.ok) { var copia = rede.clone(); caches.open(CACHE).then(function (c) { c.put(e.request, copia); }); }
      return rede;
    }).catch(function () { return caches.match(e.request); })
  );
});
