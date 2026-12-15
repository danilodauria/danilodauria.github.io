/* Il sito funziona anche senza Internet. Strategia semplice e sicura:
   - pagine e dati del sito: prima la rete (sempre aggiornati), se manca Internet la copia salvata;
   - tutto il resto (GitHub, comparatori…): solo rete.
   Autore: Danilo D'Auria · licenza MIT */
var VERSIONE = "dd-597a91c7";
var BASE = [
  "./", "fenice.svg", "manifest.webmanifest", "bandi.json", "offerte.json", "progetti.json", "casi.json", "novita.json", "prenota.json", "lezioni.json", "pdf/info.json",
  "icone/icona-192.png", "icone/icona-512.png", "icone/apple-touch-icon.png",
  "fonti/fonti.css", "fonti/atkinson-400.woff2", "fonti/atkinson-400-ext.woff2", "fonti/atkinson-700.woff2", "fonti/atkinson-700-ext.woff2", "fonti/atkinson-400i.woff2", "fonti/atkinson-400i-ext.woff2",
  "fonti/youngserif-400.woff2", "fonti/youngserif-400-ext.woff2", "fonti/jetbrains-400.woff2", "fonti/jetbrains-400-ext.woff2", "fonti/jetbrains-600.woff2", "fonti/jetbrains-600-ext.woff2",
  "lezione/", "lezione/en/", "lezione/fr/", "lezione/es/", "lezione/de/", "lezione/ro/",
  "presentazione/"
  /* Tutto il resto (emblema, guide, i dizionari di lingua, scheda, vista, torna.js, PDF.js)
     si scarica e si salva in cache solo quando serve: la prima visita non li tocca. */
];
/* L'installazione non scarica niente: prepara solo la copia nuova.
   Il riempimento della cache parte quando la pagina ha finito di caricarsi e lo chiede,
   cosi' non ruba banda alle immagini e ai font della prima schermata. */
self.addEventListener("install", function (e) {
  e.waitUntil(self.skipWaiting());
});
self.addEventListener("message", function (e) {
  if (!e.data || e.data.tipo !== "precache") return;
  e.waitUntil(caches.open(VERSIONE).then(function (c) {
    return Promise.all(BASE.map(function (u) { return c.add(u).catch(function () {}); }));
  }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (k) {
    return Promise.all(k.filter(function (n) { return n !== VERSIONE; }).map(function (n) { return caches.delete(n); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener("fetch", function (e) {
  var r = e.request; if (r.method !== "GET") return;
  var u = new URL(r.url);
  if (u.origin === location.origin) {
    e.respondWith(fetch(r).then(function (risp) {
      if (risp && risp.ok && !u.pathname.endsWith(".pdf") && !u.pathname.endsWith(".mp4")) {
        var copia = risp.clone(), chiave = u.search ? u.origin + u.pathname : r; caches.open(VERSIONE).then(function (c) { c.put(chiave, copia); });
      }
      return risp;
    }).catch(function () {
      return caches.match(r, { ignoreSearch: true }).then(function (m) {
        return m || (r.mode === "navigate" ? caches.match("./") : Response.error());
      });
    }));
  }
});
