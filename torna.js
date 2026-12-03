/* Pulsante «Sito»: riporta sempre al sito.
   - Se la pagina è stata aperta in una scheda nuova (da un link), prova a chiuderla:
     si torna così alla scheda precedente.
   - Altrimenti usa il pulsante Indietro del browser.
   - Come ultimo ripiego, naviga al sito nella stessa scheda.
   Se la pagina non ha già un elemento con data-torna, ne crea uno fisso in alto a sinistra.
   Si usa con  <a href="..." data-torna>Sito</a>. Autore: Danilo D'Auria · MIT */
(function () {
  function vai(dove) {
    dove = dove || "/";
    // 1) scheda aperta da un link: chiudila
    try {
      if (window.opener) { window.close(); return; }
    } catch (x) {}
    // 2) c'è cronologia: torna indietro
    if (window.history.length > 1) {
      try { window.history.back(); return; } catch (x) {}
    }
    // 3) ultimo ripiego: naviga al sito
    try { window.close(); } catch (x) {}
    setTimeout(function () { location.href = dove; }, 150);
  }

  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("[data-torna]") : null;
    if (!a) return;
    e.preventDefault();
    vai(a.getAttribute("href") || "/");
  }, true);

  // Se la pagina non ha già un pulsante visibile, ne crea uno fisso.
  // (solo dopo che il DOM è pronto)
  function creaPulsante() {
    if (document.querySelector("[data-torna]")) return;
    var btn = document.createElement("a");
    btn.href = "/";
    btn.setAttribute("data-torna", "");
    btn.textContent = "\u2190 Sito";
    btn.style.cssText = "position:fixed;top:8px;left:8px;z-index:99999;background:#f2b33d;color:#14232e;font-weight:700;font-size:.9rem;padding:8px 14px;border-radius:99px;text-decoration:none;box-shadow:0 2px 8px rgba(0,0,0,.3);font-family:system-ui,sans-serif;";
    btn.addEventListener("click", function (e) { e.preventDefault(); vai("/"); });
    (document.body || document.documentElement).appendChild(btn);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", creaPulsante);
  } else {
    creaPulsante();
  }
})();
