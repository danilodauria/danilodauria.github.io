/* Pulsante «Sito»: riporta sempre al sito.
   - Se la pagina è stata aperta in una scheda nuova (da un link), prova a chiuderla:
     si torna così alla scheda precedente.
   - Altrimenti usa il pulsante Indietro del browser.
   - Come ultimo ripiego, naviga al sito nella stessa scheda.
   Se la pagina non ha già un pulsante fisso (classe .torna-fisso) in una barra
   fissa in alto (come vista.html, scheda, lettore PDF), ne crea uno in alto a
   sinistra, sempre visibile su PC, smartphone, tablet e smart TV.
   Si usa con  <a href="..." data-torna>Sito</a>. Autore: Danilo D'Auria · MIT */
(function () {
  "use strict";

  function vai(dove) {
    dove = dove || "/";
    try {
      if (window.opener) { window.close(); return; }
    } catch (x) {}
    if (window.history.length > 1) {
      try { window.history.back(); return; } catch (x) {}
    }
    try { window.close(); } catch (x) {}
    setTimeout(function () { location.href = dove; }, 150);
  }

  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("[data-torna]") : null;
    if (!a) return;
    e.preventDefault();
    vai(a.getAttribute("href") || "/");
  }, true);

  function inBarraFissa(el) {
    var r = el.getBoundingClientRect ? el.getBoundingClientRect() : null;
    if (!r || r.top > 120) return false;
    // 1) antenato fixed/sticky in alto
    var cur = el;
    while (cur && cur !== document.body && cur !== document.documentElement) {
      var cs = window.getComputedStyle ? window.getComputedStyle(cur) : null;
      if (cs && (cs.position === "fixed" || cs.position === "sticky")) {
        var top = parseFloat(cs.top);
        if (isNaN(top) || top <= 5) return true;
      }
      cur = cur.parentElement;
    }
    // 2) pagina che non scorre: la barra resta sempre visibile (es. vista.html)
    try {
      if (document.documentElement.scrollHeight <= window.innerHeight + 50) return true;
    } catch (x) {}
    return false;
  }

  function creaPulsante() {
    if (document.querySelector(".torna-fisso")) return;

    var candidati = document.querySelectorAll("[data-torna]");
    var giaFisso = false;
    for (var i = 0; i < candidati.length; i++) {
      var el = candidati[i];
      if (el.classList && el.classList.contains("torna-fisso")) continue;
      var cs = window.getComputedStyle ? window.getComputedStyle(el) : null;
      if (!cs || cs.display === "none" || cs.visibility === "hidden" || cs.opacity === "0") continue;
      if (inBarraFissa(el)) { giaFisso = true; break; }
    }
    if (giaFisso) return;

    var btn = document.createElement("a");
    btn.href = "/";
    btn.setAttribute("data-torna", "");
    btn.className = "torna-fisso";
    btn.textContent = "\u2190 Sito";
    btn.setAttribute("aria-label", "Torna al sito");
    btn.setAttribute("role", "button");
    btn.addEventListener("click", function (e) { e.preventDefault(); vai("/"); });

    var css = [
      ".torna-fisso{",
      "position:fixed;top:calc(8px + env(safe-area-inset-top,0px));",
      "left:calc(8px + env(safe-area-inset-left,0px));",
      "z-index:2147483647;",
      "background:#f2b33d;color:#14232e;font-weight:700;",
      "font-size:.9rem;padding:8px 14px;border-radius:99px;",
      "text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.3);",
      "font-family:system-ui,sans-serif;line-height:1.2;",
      "min-height:36px;display:inline-flex;align-items:center;justify-content:center;",
      "touch-action:manipulation;-webkit-tap-highlight-color:transparent;",
      "transition:transform .12s ease,box-shadow .12s ease;}",
      ".torna-fisso:hover{transform:translateY(-1px);box-shadow:0 4px 12px rgba(0,0,0,.35);}",
      ".torna-fisso:active{transform:translateY(0);}",
      ".torna-fisso:focus-visible{outline:3px solid #14232e;outline-offset:2px;}",
      "@media (pointer:coarse){.torna-fisso{font-size:1rem;padding:10px 16px;min-height:44px;}}",
      "@media (min-width:1200px) and (pointer:coarse){.torna-fisso{font-size:1.15rem;padding:12px 20px;min-height:52px;}}",
      "@media (min-width:1920px){.torna-fisso{font-size:1.25rem;padding:14px 24px;min-height:56px;}}",
      "@media print{.torna-fisso{display:none !important;}}",
    ].join("");

    if (!document.getElementById("torna-fisso-style")) {
      var style = document.createElement("style");
      style.id = "torna-fisso-style";
      style.textContent = css;
      (document.head || document.documentElement).appendChild(style);
    }

    btn.style.cssText = "";
    (document.body || document.documentElement).appendChild(btn);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", creaPulsante);
  } else {
    setTimeout(creaPulsante, 0);
  }
})();
