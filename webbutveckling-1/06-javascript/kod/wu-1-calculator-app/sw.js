/**
 * Service worker som sparar appens filer i en cache, så att appen
 * fungerar utan nätverk. Byggd på MDN:s guide om service workers:
 * https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers
 *
 * Byt namn på cacheKey när du lägger till eller tar bort filer.
 */
const cacheKey = "cache-v1";

// Sökvägarna är relativa till sw.js
const cacheArray = [
  "./",
  "index.html",
  "manifest.json",
  "favicon.ico",
  "icons/icon-32x32.png",
  "icons/icon-48x48.png",
  "icons/icon-72x72.png",
  "icons/icon-96x96.png",
  "icons/icon-128x128.png",
  "icons/icon-144x144.png",
  "icons/icon-152x152.png",
  "icons/icon-180x180.png",
  "icons/icon-192x192.png",
  "icons/icon-384x384.png",
  "icons/icon-512x512.png",
  "css/style.css",
  "js/script.js",
  "font/Doto.ttf",
];

// Sparar filerna i cachen när service workern installeras
self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(cacheKey).then((cache) => cache.addAll(cacheArray)),
  );
});

// Tar bort gamla cacheminnen
self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter((key) => key !== cacheKey)
            .map((key) => caches.delete(key)),
        ),
      ),
  );
});

// Svarar med filen från cachen och uppdaterar cachen från servern
self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") {
    return;
  }
  event.respondWith(
    caches.open(cacheKey).then(async (cache) => {
      const cached = await cache.match(event.request);
      const fromNetwork = fetch(event.request).then((response) => {
        if (response.ok) {
          cache.put(event.request, response.clone());
        }
        return response;
      });
      if (cached) {
        event.waitUntil(fromNetwork.catch(() => {}));
        return cached;
      }
      return fromNetwork;
    }),
  );
});
