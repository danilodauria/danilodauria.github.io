/* Il codice della pagina: ricerca, lingua, test, calcolatrici, prenotazione e moduli.
   Sta fuori da index.html per non farla pesare a ogni visita; il nome porta l'impronta
   del contenuto, così il browser può tenerlo in cache per sempre.
   Autore: Danilo D'Auria · licenza MIT */

(function () {
  var P = {
    "p-professore": "Professore Digitale", "p-fenice": "FeniceOS", "p-consulente": "Consulente Digitale",
    "p-quiz": "Il Grande Quiz", "p-nonni": "Nonni Teach", "p-naturopata": "Naturopata Digitale", "p-psicologo": "Psicologo Digitale", "p-tutor": "Tutor Digitale", "libro": "Il libro"
  };
  var T = [
    { id: "anziani", bandi: "terzo-settore", nome: "Centro anziani",
      titolo: "Per un centro anziani",
      perche: "Lezioni con i tempi giusti, testo grande e voce che legge: si impara senza paura di sbagliare, e i ricordi dei nonni diventano un podcast.",
      offerte: [["Corso «primi passi»", "Mouse, tastiera, smartphone, WhatsApp, SPID e difesa dalle truffe, con il Professore Digitale proiettato."],
                ["PC donati che tornano utili", "Recupero dei computer ricevuti in dono con FeniceOS, pronti per la sala."],
                ["Nonni Teach", "Interviste registrate con il consenso scritto e pubblicate come podcast."],
                ["Quiz a squadre", "Il Grande Quiz per ripassare giocando."]],
      progetti: ["p-professore", "p-tutor", "p-fenice", "p-nonni", "p-quiz"],
      msg: "Buongiorno Danilo,\nscrivo per conto del centro anziani ______ di ______.\nCi interessa un corso di informatica per circa __ persone e, se possibile, recuperare alcuni computer donati con FeniceOS.\nPotremmo sentirci per un preventivo?\nGrazie,\n______" },
    { id: "scuola", bandi: "scuole", nome: "Scuola o biblioteca",
      titolo: "Per una scuola o una biblioteca",
      perche: "Un'aula che funziona anche senza rete, programmi installati su tutti i PC in un colpo solo e un quiz pronto per la verifica.",
      offerte: [["Laboratori di cittadinanza digitale", "Password, truffe, SPID/CIE/IO, Intelligenza Artificiale e uso consapevole."],
                ["Installazione in aula", "Professore Digitale su tutti i PC, anche senza Internet, da chiavetta verificata."],
                ["Aula di PC rigenerati", "Computer vecchi rimessi in servizio con FeniceOS invece di comprarne di nuovi."],
                ["Verifica con il Grande Quiz", "A tempo o su scheda, da proiettare, con correttore automatico per il docente."]],
      progetti: ["p-professore", "p-quiz", "p-fenice", "p-naturopata", "libro"],
      msg: "Buongiorno Danilo,\nsono ______ della scuola/biblioteca ______ di ______.\nVorremmo organizzare un laboratorio di alfabetizzazione digitale e installare il Professore Digitale sui PC della nostra aula (circa __ postazioni).\nPossiamo fissare un incontro?\nGrazie,\n______" },
    { id: "ente", bandi: "enti", nome: "Comune, ente o associazione",
      titolo: "Per un Comune, un ente o un'associazione",
      perche: "Progetti di inclusione digitale concreti e misurabili, che riusano l'hardware invece di buttarlo e lasciano strumenti liberi sul territorio.",
      offerte: [["Progetti di inclusione digitale", "Percorsi per cittadini, volontari e operatori dei servizi sociali."],
                ["Riuso dei computer dismessi", "PC tolti dagli uffici rigenerati con FeniceOS e donati a chi ne ha bisogno."],
                ["Presentazione del libro", "Incontri pubblici su Tecnologia Gentile, sostenibilità e diritti digitali."],
                ["Strumenti liberi per sempre", "Codice MIT e contenuti Creative Commons: nessuna licenza da rinnovare."]],
      progetti: ["p-fenice", "p-professore", "libro", "p-nonni"],
      msg: "Buongiorno Danilo,\nscrivo per ______ (Comune/ente/associazione) di ______.\nStiamo valutando un progetto di inclusione digitale e il riuso di alcuni computer dismessi. Ci piacerebbe conoscere la sua proposta.\nResto in attesa,\n______" },
    { id: "azienda", bandi: "aziende", nome: "Azienda o ditta",
      titolo: "Per un'azienda o una ditta",
      perche: "PC che non passano a Windows 11 non sono per forza da buttare: si analizzano, si ottimizzano o si rigenerano, e quelli dismessi possono diventare un gesto concreto verso il territorio.",
      offerte: [["Analisi del parco PC", "Compatibilità con Windows 11, sistema consigliato, migliorie convenienti e scheda tecnica per ogni postazione."],
                ["Manutenzione e sicurezza", "Aggiornamenti e driver da fonti ufficiali, antivirus, salute dei dischi, kit di emergenza."],
                ["Recupero dati", "Salvadati per dischi, chiavette e schede illeggibili, con rapporto dei file recuperati."],
                ["PC dismessi con valore sociale", "Rigenerazione con FeniceOS e donazione a scuole o centri anziani."]],
      progetti: ["p-consulente", "p-fenice", "libro"],
      msg: "Buongiorno Danilo,\nsono ______ dell'azienda ______ di ______.\nAbbiamo circa __ computer e vorremmo un'analisi (compatibilità, ottimizzazione, sicurezza). Ci interessa anche capire come riutilizzare i PC dismessi.\nPuò inviarci un preventivo?\nCordiali saluti,\n______" },
    { id: "benessere", nome: "Studio, erboristeria o farmacia",
      titolo: "Per chi lavora nella salute e nel benessere",
      perche: "Due strumenti gratuiti da consigliare a pazienti e clienti: arrivano al colloquio più preparati e si informano su fonti curate, con la sicurezza sempre al primo posto.",
      offerte: [["Psicologo Digitale per il vostro studio", "Uno strumento da suggerire prima del primo colloquio: il paziente porta una relazione ordinata, voi decidete come usarla."],
                ["Naturopata Digitale per erboristerie e farmacie", "Erbario con controllo delle interazioni e dei segnali d'allarme, da usare al banco o in vetrina."],
                ["Incontri divulgativi", "Serate su piante officinali, fitoalimurgia o benessere digitale, con il programma proiettato."],
                ["Contenuti su misura", "Schede e domande dedicate alla vostra attività, nel rispetto della deontologia."]],
      progetti: ["p-psicologo", "p-naturopata", "libro"],
      msg: "Buongiorno Danilo,\nsono ______, ______ (psicologo/naturopata/erborista/farmacista) a ______.\nMi interessa conoscere meglio ______ (Psicologo Digitale / Naturopata Digitale) per proporlo ai miei ______ (pazienti/clienti).\nPossiamo sentirci?\nGrazie,\n______" },
    { id: "privato", nome: "Privato o famiglia",
      titolo: "Per voi e la vostra famiglia",
      perche: "Il computer lento si può salvare, le foto perse si possono cercare, e i nonni possono imparare con calma, a casa loro.",
      offerte: [["Il PC lento non si butta", "Diagnosi, pulizia, aggiornamenti, oppure una seconda vita con FeniceOS."],
                ["Foto e documenti da recuperare", "Ricerca dei file da dischi, chiavette e schede che non si aprono più."],
                ["Lezioni per i nonni", "A casa loro, con Tutor Digitale: computer, tablet, smartphone e Smart TV, e il Professore Digitale installato per continuare da soli."],
                ["Comprare bene", "Cosa serve davvero e il momento giusto per acquistarlo."],
                ["App gratuite per il benessere", "Naturopata Digitale e Psicologo Digitale, installati e spiegati sul vostro computer o telefono."]],
      progetti: ["p-consulente", "p-tutor", "p-professore", "p-fenice", "p-naturopata", "p-psicologo"],
      msg: "Buongiorno Danilo,\nmi chiamo ______ e abito a ______.\nHo bisogno di aiuto con ______ (computer lento / recupero foto / lezioni per i miei genitori / consiglio d'acquisto).\nQuando potremmo sentirci?\nGrazie,\n______" }
  ];
  var scelta = document.getElementById("scelta"), corrente = T[0];
  function $(id) { return document.getElementById(id); }
  T.forEach(function (t) {
    var b = document.createElement("button"); b.type = "button"; b.textContent = t.nome; b.id = "chi-" + t.id;
    b.addEventListener("click", function () { mostra(t, true); }); scelta.appendChild(b);
  });
  function mostra(t, salva) {
    corrente = t;
    T.forEach(function (x) { $("chi-" + x.id).setAttribute("aria-pressed", x === t ? "true" : "false"); });
    $("sm-titolo").textContent = t.titolo; $("sm-perche").textContent = t.perche;
    $("sm-offerte").innerHTML = t.offerte.map(function (o) { return "<li><div><b>" + o[0] + "</b><span>" + o[1] + "</span></div></li>"; }).join("");
    $("sm-progetti").innerHTML = t.progetti.map(function (p) { return '<a href="#' + p + '">' + P[p] + "</a>"; }).join("") +
      (t.bandi ? '<a href="#bandi" data-chi-bandi="' + t.bandi + '">Bandi per voi</a>' : "");
    $("sm-messaggio").textContent = t.msg; $("esito-msg").textContent = "";
    document.querySelectorAll(".prog").forEach(function (el) { el.classList.toggle("evidenza", t.progetti.indexOf(el.id) !== -1); });
    if (salva) { try { localStorage.setItem("dd-chi", t.id); } catch (e) {} }
  }
  var salvato = null; try { salvato = localStorage.getItem("dd-chi"); } catch (e) {}
  mostra(T.filter(function (t) { return t.id === salvato; })[0] || T[0], false);

  function copia(testo, esito, nodo) {
    function ok() { esito.textContent = "Copiato. Ora incollatelo in una email a danilodauria.site@gmail.com."; }
    function seleziona() {
      try { var r = document.createRange(); r.selectNodeContents(nodo); var s = getSelection(); s.removeAllRanges(); s.addRange(r); } catch (e) {}
      esito.textContent = "Il testo è selezionato: premete Ctrl + C (o Copia) per copiarlo.";
    }
    try { navigator.clipboard.writeText(testo).then(ok, seleziona); } catch (e) { seleziona(); }
  }
  $("copia-msg").addEventListener("click", function () { copia(corrente.msg, $("esito-msg"), $("sm-messaggio")); });
  $("copia-email").addEventListener("click", function () {
    var e = $("esito-email");
    try { navigator.clipboard.writeText("danilodauria.site@gmail.com").then(function () { e.textContent = "Indirizzo copiato."; }, function () { e.textContent = "Selezionate l'indirizzo e copiatelo."; }); }
    catch (x) { e.textContent = "Selezionate l'indirizzo e copiatelo."; }
  });

  /* ---- Leggibilita' ---- */
  var radice = document.documentElement;
  function attiva(classe, btn, chiave, su) {
    radice.classList.toggle(classe, su); btn.setAttribute("aria-pressed", su ? "true" : "false");
    try { localStorage.setItem(chiave, su ? "1" : "0"); } catch (e) {}
  }
  [["testo-grande", "btn-testo", "dd-testo"], ["contrasto", "btn-contrasto", "dd-contrasto"]].forEach(function (c) {
    var b = $(c[1]), v = false;
    try { v = localStorage.getItem(c[2]) === "1"; } catch (e) {}
    attiva(c[0], b, c[2], v);
    b.addEventListener("click", function () { attiva(c[0], b, c[2], !radice.classList.contains(c[0])); });
  });
  /* ---- Tema scuro a scelta: senza scelta segue l'impostazione del dispositivo ---- */
  var btTema = $("btn-tema");
  if (btTema) {
    var mqScuro = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
    var mostraTema = function (tema) {
      var scuro = tema === "dark" || (!tema && !!(mqScuro && mqScuro.matches));
      btTema.setAttribute("aria-pressed", scuro ? "true" : "false");
    };
    var temaSalvato = null;
    try { temaSalvato = localStorage.getItem("dd-tema"); } catch (e) {}
    if (temaSalvato !== "dark" && temaSalvato !== "light") temaSalvato = null;
    mostraTema(temaSalvato);
    btTema.addEventListener("click", function () {
      var ora = radice.getAttribute("data-theme") || ((mqScuro && mqScuro.matches) ? "dark" : "light");
      var nuovo = ora === "dark" ? "light" : "dark";
      try { localStorage.setItem("dd-tema", nuovo); } catch (e) {}
      radice.setAttribute("data-theme", nuovo);
      mostraTema(nuovo);
    });
    if (mqScuro && mqScuro.addEventListener) mqScuro.addEventListener("change", function () { if (!radice.getAttribute("data-theme")) mostraTema(null); });
  }

  /* ---- Bandi ---- */
  var SALVATI = {"aggiornato": "2026-12-30", "nota": "Elenco informativo curato per Danilo D'Auria. Verificate sempre requisiti, importi e date sul sito ufficiale prima di candidarvi.", "bandi": [{"id": "frd-cofinanziamento", "titolo": "Canale di cofinanziamento per l'inclusione digitale (2ª edizione)", "ente": "Fondo per la Repubblica Digitale", "per": ["terzo-settore", "aziende"], "cosa": "Progetti di formazione e inclusione digitale realizzati da enti non profit e sostenuti almeno per metà da aziende o altri cofinanziatori privati.", "importo": "circa 9,5 milioni € in totale", "scadenza": "2026-12-31", "nota_scadenza": "salvo esaurimento anticipato delle risorse", "aiuto": "Un'azienda può cofinanziare un corso in un centro anziani o in una scuola: io curo la formazione, i programmi e i PC rigenerati.", "fonte": "https://www.fondorepubblicadigitale.it/iniziative-cofinanziamento/"}, {"id": "frd-idea", "titolo": "Call for Partnerships «IdeA»", "ente": "Fondo per la Repubblica Digitale con Google.org", "per": ["terzo-settore"], "cosa": "Seleziona da 2 a 4 enti non profit per un programma di formazione sull'Intelligenza Artificiale rivolto a professionisti di cinema, musica e giornalismo, nel 2027 e 2028.", "importo": "870.000 € per i partner operativi", "scadenza": "2026-11-12", "aiuto": "Formazione sull'IA spiegata in modo semplice, con strumenti che girano sul computer e rispettano la privacy.", "fonte": "https://www.ueam.it/2026/10/20/call-for-partnerships-idea/"}, {"id": "frd-polaris-plus", "titolo": "Bando Polaris+", "ente": "Fondo per la Repubblica Digitale", "per": ["scuole", "terzo-settore"], "cosa": "Formazione e orientamento STEM e informatica per studenti delle scuole medie e superiori. Finanzia meno progetti, ma più grandi, rispetto alla prima edizione.", "importo": "25 milioni € in totale", "scadenza": "2027-01-21", "pubblicato": "2026-09-30", "nota_scadenza": "ore 13:00, domande sul portale Re@dy del Fondo", "aiuto": "Laboratori di informatica, Linux e Intelligenza Artificiale con il Professore Digitale, FeniceOS e Il Grande Quiz.", "fonte": "https://www.soldionline.it/notizie/economia-politica/polaris-mette-25-milioni-sulle-competenze-digitali-cosa-prevede"}, {"id": "pid-doppia-transizione", "titolo": "Voucher Doppia Transizione 2026", "ente": "Camere di commercio · Punti Impresa Digitale", "per": ["aziende"], "cosa": "Voucher per progetti di digitalizzazione e sostenibilità delle imprese. Ogni Camera di commercio pubblica il proprio bando con date e importi propri.", "importo": "variabile, secondo la Camera di commercio", "scadenza": "2026-12-15", "nota_scadenza": "Frosinone-Latina 10/11/2026 · Arezzo-Siena 15/12/2026 · Lombardia fino a esaurimento fondi: controllate la vostra Camera di commercio", "aiuto": "Analisi dei PC, ottimizzazione e riuso dei computer non compatibili con Windows 11: verificate con la vostra Camera di commercio se rientrano tra le spese ammesse.", "fonte": "https://www.puntoimpresadigitale.camcom.it/bandi-nazionali/bando-doppia-transizione-2026"}, {"id": "lazio-voucher-digitalizzazione-2026", "titolo": "Voucher Digitalizzazione PMI 2026", "ente": "Regione Lazio · Lazio Innova (FESR 2021-2027)", "per": ["aziende"], "cosa": "Contributi alle micro, piccole e medie imprese con sede operativa nel Lazio per diagnosi digitale, postazioni di lavoro, commercio elettronico, cloud e sicurezza informatica. Graduatoria su criteri oggettivi, non in ordine di arrivo.", "importo": "15 milioni € in totale; fino a 50.000 € (micro), 100.000 € (piccole), 150.000 € (medie); progetti da almeno 14.000 €", "scadenza": "2026-11-05", "nota_scadenza": "chiuso: domande prorogate al 5 novembre 2026, ore 17:00", "aiuto": "Per la parte «Digital Workplace» e la diagnosi: analisi dei PC, rigenerazione con SSD, sistema e programmi adatti, schede tecniche da allegare.", "fonte": "https://www.lazioinnova.it/bandi/voucher-digitalizzazione-pmi-2026/"}, {"id": "erasmus-2027-ka210", "titolo": "Erasmus+ 2027 · Partenariati su piccola scala per l'educazione degli adulti", "ente": "Commissione europea · Agenzia nazionale Erasmus+", "per": ["terzo-settore", "enti", "scuole"], "cosa": "Piccoli progetti europei con partner di altri Paesi per la formazione degli adulti: adatti a corsi di alfabetizzazione digitale per anziani e cittadini.", "importo": "secondo la Guida al programma 2027", "scadenza": "2027-03-09", "pubblicato": "2026-11-18", "nota_scadenza": "ore 12:00, ora di Bruxelles. L'Agenzia nazionale può aprire una seconda tornata il 5 ottobre 2027: se lo fa, lo scrive sul suo sito", "aiuto": "Contenuti già pronti in sei lingue nel Professore Digitale, utili per lavorare con partner europei.", "fonte": "https://www.erasmusplus.it/news/programma/call-2027/"}, {"id": "frd-zenit", "titolo": "Bando Zenit", "ente": "Fondo per la Repubblica Digitale e Ministra per le Disabilità", "per": ["terzo-settore", "enti"], "cosa": "Competenze digitali per l'inclusione sociale e lavorativa delle persone con disabilità tra 16 e 67 anni. Capofila non profit, da 2 a 5 partner.", "importo": "6 milioni €, da 250.000 a 500.000 € a progetto", "scadenza": "2026-09-18", "aiuto": "Programmi accessibili: testo grande, alto contrasto, lettura ad alta voce.", "fonte": "https://www.dire.it/18-05-2026/1240864-sei-milioni-di-euro-da-fondo-repubblica-digitale-ministero-per-le-disabilita-per-inclusione-sociale-e-lavorativa/"}, {"id": "auto-185a78ba28e1", "auto": true, "trovato": "2026-12-29", "titolo": "Infoday Erasmus+ Progetti di mobilità di breve termine nell’EdA – Bando 2027", "ente": "Agenzia Erasmus+ INDIRE", "per": ["terzo-settore", "enti", "scuole"], "cosa": "Avviso nuovo, trovato in automatico tra le fonti ufficiali: leggete requisiti, importi e date sul sito della fonte.", "importo": "da leggere sulla fonte", "scadenza": null, "aiuto": "Se fa per voi, scrivetemi: prepariamo insieme il progetto con il kit per i bandi.", "fonte": "https://www.erasmusplus.it/eventi/programma/infoday-erasmus-progetti-di-mobilita-di-breve-termine-nelleda-bando-2027/"}, {"id": "auto-0c6f53486b51", "auto": true, "trovato": "2026-12-30", "titolo": "Le Azioni Jean Monnet per la scuola: risorse utili per la Call Erasmus+ 2027", "ente": "Agenzia Erasmus+ INDIRE", "per": ["terzo-settore", "enti", "scuole"], "cosa": "Avviso nuovo, trovato in automatico tra le fonti ufficiali: leggete requisiti, importi e date sul sito della fonte.", "importo": "da leggere sulla fonte", "scadenza": null, "aiuto": "Se fa per voi, scrivetemi: prepariamo insieme il progetto con il kit per i bandi.", "fonte": "https://www.erasmusplus.it/news/istruzione-scolastica/jean-monnet-2027/"}], "controllato": "2026-12-30"};
  var ARCHIVIO_SALVATI = {"bandi": [{"id": "frd-prospettive-plus", "titolo": "Bando Prospettive+", "ente": "Fondo per la Repubblica Digitale", "per": ["terzo-settore", "enti"], "cosa": "Competenze digitali per disoccupati e inattivi tra 34 e 67 anni, per la riqualificazione e il lavoro.", "importo": "25 milioni € in totale", "scadenza": "2026-05-15", "aiuto": "Percorsi di base e avanzati con il Professore Digitale, anche su PC rigenerati.", "fonte": "https://www.fondazionecrt.it/fondo-per-la-repubblica-digitale-2026/"}, {"id": "lazio-facilitazione-2026", "titolo": "PNRR 1.7.2 · Avviso premiale 2026 per i centri di facilitazione digitale del Lazio", "ente": "Regione Lazio", "per": ["enti"], "cosa": "Ha prolungato fino al 30 aprile 2026 l'apertura di fino a 90 centri di facilitazione digitale dei Comuni che avevano raggiunto gli obiettivi. Utile sapere che sul territorio esiste già una rete di centri.", "importo": "697.500 € in totale, fino a 7.750 € a centro", "scadenza": "2026-04-30", "nota_scadenza": "data di fine delle attività", "aiuto": "I centri già nati possono continuare con programmi gratuiti e offline, senza licenze da rinnovare.", "fonte": "https://www.regione.lazio.it/sites/default/files/documentazione/2025/DD-G16899-11-12-2025-Avviso.pdf"}, {"id": "erasmus-2026-ka210", "titolo": "Erasmus+ 2026 · Partenariati su piccola scala per l'educazione degli adulti", "ente": "Commissione europea · Agenzia nazionale Erasmus+", "per": ["terzo-settore", "enti", "scuole"], "cosa": "La tornata 2026, per progetti in partenza tra settembre e dicembre 2026.", "importo": "secondo la Guida al programma 2026", "scadenza": "2026-03-05", "aiuto": "Si prepara il progetto per la tornata 2027.", "fonte": "https://www.leargas.ie/application-process/deadlines"}]};
  var dati = SALVATI, filtroStato = "attivi", filtroChi = "tutti";
  var CHI = [["tutti", "Per tutti"], ["enti", "Comuni ed enti"], ["terzo-settore", "Terzo settore"], ["scuole", "Scuole"], ["aziende", "Aziende"]];
  var STATI = [["attivi", "Aperti e in arrivo"], ["aperto", "Aperti"], ["arrivo", "In arrivo"], ["chiuso", "Chiusi"], ["tutti", "Tutti"]];
  var MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"];
  function giorno(iso) { var p = iso.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]); }
  function data(iso) { var d = giorno(iso); return d.getDate() + " " + MESI[d.getMonth()] + " " + d.getFullYear(); }
  function oggi() { var d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  /* Un indirizzo che arriva da fuori (GitHub, novita.json) può essere «javascript:»: passa
     solo se è web, email o relativo, altrimenti non diventa un collegamento. */
  function indirizzo(u) { return /^(https?:\/\/|mailto:|\/|\.{1,2}\/|#)/i.test(String(u || "")) ? u : ""; }
  function stato(b) {
    if (b.previsto) return { k: "arrivo", chip: "In arrivo", cls: "arrivo" };
    if (b.auto && !b.scadenza) return { k: "arrivo", chip: "Segnalato", cls: "arrivo" };
    if (!b.scadenza) return { k: "aperto", chip: "Aperto", cls: "aperto" };
    var g = Math.round((giorno(b.scadenza) - oggi()) / 864e5);
    if (g < 0) return { k: "chiuso", chip: "Chiuso", cls: "chiuso", g: g };
    if (g === 0) return { k: "aperto", chip: "Scade oggi", cls: "urgente", g: 0 };
    return { k: "aperto", chip: g === 1 ? "Scade domani" : "Mancano " + g + " giorni", cls: g <= 14 ? "urgente" : "aperto", g: g };
  }
  function passa(b, st) {
    var okStato = filtroStato === "tutti" || (filtroStato === "attivi" ? st.k !== "chiuso" : st.k === filtroStato);
    var okChi = filtroChi === "tutti" || b.per.indexOf(filtroChi) !== -1;
    return okStato && okChi;
  }
  function bottoni(id, voci, cur, conta, su) {
    var el = $(id);
    el.innerHTML = voci.map(function (v) {
      return '<button type="button" data-v="' + v[0] + '" aria-pressed="' + (v[0] === cur) + '">' + v[1] + (conta ? '<span class="n">' + conta(v[0]) + "</span>" : "") + "</button>";
    }).join("");
    el.querySelectorAll("button").forEach(function (b) { b.addEventListener("click", function () { su(b.getAttribute("data-v")); }); });
  }
  function disegna() {
    var elenco = dati.bandi.map(function (b) { return { b: b, st: stato(b) }; });
    var ordine = { aperto: 0, arrivo: 1, chiuso: 2 };
    elenco.sort(function (x, y) {
      if (ordine[x.st.k] !== ordine[y.st.k]) return ordine[x.st.k] - ordine[y.st.k];
      if (x.st.k === "chiuso") return (y.b.scadenza || "").localeCompare(x.b.scadenza || "");
      return (x.st.g === undefined ? 9999 : x.st.g) - (y.st.g === undefined ? 9999 : y.st.g);
    });
    bottoni("filtro-stato", STATI, filtroStato, function (v) {
      return elenco.filter(function (e) { return (filtroChi === "tutti" || e.b.per.indexOf(filtroChi) !== -1) && (v === "tutti" || (v === "attivi" ? e.st.k !== "chiuso" : e.st.k === v)); }).length;
    }, function (v) { filtroStato = v; disegna(); });
    bottoni("filtro-chi", CHI, filtroChi, null, function (v) { filtroChi = v; disegna(); });
    var vis = elenco.filter(function (e) { return passa(e.b, e.st); });
    $("lista-bandi").innerHTML = vis.length ? vis.map(function (e) {
      var b = e.b, st = e.st;
      var sc = b.scadenza ? data(b.scadenza) : "da definire";
      return '<article class="bando' + (st.k === "chiuso" ? " chiuso-b" : "") + '"><div class="cima"><h3>' + esc(b.titolo) + '</h3><span class="chip ' + st.cls + '">' + st.chip + "</span></div>" +
        '<p class="ente">' + esc(b.ente) + "</p><p>" + esc(b.cosa) + "</p>" +
        "<dl><dt>Importo</dt><dd>" + esc(b.importo) + "</dd><dt>" + (st.k === "chiuso" ? "Chiuso il" : "Scadenza") + "</dt><dd>" + sc + (b.nota_scadenza ? ' <span style="color:var(--ink2)">(' + esc(b.nota_scadenza) + ")</span>" : "") + "</dd></dl>" +
        '<p class="aiuto"><b>Come posso aiutarvi:</b> ' + esc(b.aiuto) + "</p>" +
        (b.auto ? '<p class="trovato-auto">Trovato in automatico il ' + data(b.trovato) + ": verificate i dettagli sulla fonte.</p>" : "") +
        '<p class="link-card"><a href="' + esc(b.fonte) + '" target="_blank" rel="noopener">Leggi la fonte</a>' +
        (b.scadenza && st.k !== "chiuso" ? '<button type="button" class="btn-testo" data-ics-bando="' + esc(b.id) + '">Aggiungi al calendario</button>' : "") + "</p></article>";
    }).join("") : '<p class="vuoto-bandi">Nessun bando con questi filtri. Provate «Tutti» oppure scrivetemi: cerco io quello adatto a voi.</p>';
    $("avviso-bandi").textContent = dati.nota + " Elenco aggiornato al " + data(dati.aggiornato) + (dati.controllato && dati.controllato !== dati.aggiornato ? ", ricontrollato il " + data(dati.controllato) : "") + ".";
  }
  function led(colore, testo) { $("led").className = "led " + colore; $("stato-testo").textContent = testo; }
  function controlla() {
    if (navigator.onLine === false) { dati = SALVATI; disegna(); led("arancio", "Senza connessione: mostro l'elenco salvato del " + data(SALVATI.controllato || SALVATI.aggiornato) + "."); return; }
    led("", "Controllo l'elenco aggiornato…");
    var fatto = false, t = setTimeout(function () { if (!fatto) { fatto = true; giallo(); } }, 8000);
    function giallo() { dati = SALVATI; disegna(); led("", "Online, ma l'elenco aggiornato non è raggiungibile: mostro quello salvato del " + data(SALVATI.controllato || SALVATI.aggiornato) + "."); }
    try {
      fetch("bandi.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
        if (fatto) return; fatto = true; clearTimeout(t);
        if (!j || !j.bandi) throw 0;
        dati = j; disegna(); led("verde", "Online: elenco ricontrollato il " + data(j.controllato || j.aggiornato) + ".");
      }).catch(function () { if (!fatto) { fatto = true; clearTimeout(t); giallo(); } });
    } catch (e) { fatto = true; clearTimeout(t); giallo(); }
  }
  function disegnaConclusi(arch) {
    var el = $("bandi-conclusi"), lista = $("lista-conclusi");
    if (!el || !lista) return;
    var voci = (arch && arch.bandi ? arch.bandi : []).slice().sort(function (a, b) {
      return (b.scadenza || "").localeCompare(a.scadenza || "");
    });
    el.hidden = voci.length === 0;
    lista.innerHTML = voci.map(function (b) {
      var sc = b.scadenza ? data(b.scadenza) : "";
      return '<article class="bando chiuso-b"><div class="cima"><h3>' + esc(b.titolo) + '</h3><span class="chip chiuso">Chiuso</span></div>' +
        '<p class="ente">' + esc(b.ente) + "</p><p>" + esc(b.cosa) + "</p>" +
        "<dl><dt>Importo</dt><dd>" + esc(b.importo) + "</dd>" + (sc ? "<dt>Chiuso il</dt><dd>" + sc + (b.nota_scadenza ? ' <span style="color:var(--ink2)">(' + esc(b.nota_scadenza) + ")</span>" : "") + "</dd>" : "") + "</dl>" +
        '<p class="aiuto"><b>Come posso aiutarvi:</b> ' + esc(b.aiuto) + "</p>" +
        '<p class="link-card"><a href="' + esc(b.fonte) + '" target="_blank" rel="noopener">Leggi la fonte</a></p></article>';
    }).join("");
    $("avviso-conclusi").textContent = voci.length ? "" : "Nessun bando concluso nell'archivio.";
  }
  function caricaConclusi() {
    disegnaConclusi(ARCHIVIO_SALVATI);
    try {
      fetch("bandi-archivio.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(disegnaConclusi).catch(function () {});
    } catch (e) {}
  }
  disegna(); controlla();
  caricaConclusi();
  $("ricontrolla").addEventListener("click", controlla);
  window.addEventListener("online", controlla);
  window.addEventListener("offline", controlla);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) disegna(); });
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("[data-chi-bandi]") : null;
    if (a) { filtroChi = a.getAttribute("data-chi-bandi"); filtroStato = "attivi"; disegna(); }
  });


  /* ---- Progetti: le versioni arrivano da progetti.json, che il robot riscrive ogni ora ---- */
  var PROGETTI_SALVATI = {"aggiornato":"2026-12-26","controllato":"2026-12-26","progetti":[{"nome":"musica-free","titolo":"Musica Free","descrizione":"Musica Free — raccolta musicale gratuita e indipendente di Danilo D'Auria. Testi originali CC BY-NC-ND 4.0, musica con Suno AI (uso non commerciale).","versione":"","sito":"https://danilodauria.github.io/musica-free/","github":"https://github.com/danilodauria/musica-free","linguaggio":"HTML","creato":"2026-12-23","aggiornato":"2026-12-23"},{"nome":"musica-free-video","titolo":"Musica Free Video","descrizione":"Musica Free · Video — video musicali con scene generate dal testo, testo sincronizzato e materiali per YouTube. Testi originali CC BY-NC-ND 4.0, musica Suno AI (uso non commerciale).","versione":"","sito":"","github":"https://github.com/danilodauria/musica-free-video","linguaggio":"Python","creato":"2026-12-23","aggiornato":"2026-12-23"},{"nome":"catena-doro-tv","titolo":"Catena d'Oro","descrizione":"Catena d'Oro: TV Party Edition - quiz multiplayer da salotto per TV e telefoni (Motore 1.9.0)","versione":"1.9.0","sito":"https://danilodauria.github.io/catena-doro-tv/","github":"https://github.com/danilodauria/catena-doro-tv","linguaggio":"JavaScript","creato":"2026-12-21","aggiornato":"2026-12-26"},{"nome":"fioridiluce","titolo":"Fioridiluce","descrizione":"Sito e tema WordPress dell’Associazione Fiori di Luce ODV — tema 1.0.5 con eventi, prenotazioni, newsletter e pagina Sostienici","versione":"1.0.5","sito":"","github":"https://github.com/danilodauria/fioridiluce","linguaggio":"HTML","creato":"2026-12-17","aggiornato":"2026-12-17"},{"nome":"artigianato-digitale","titolo":"Artigianato Digitale","descrizione":"Artigianato Digitale · Le mani conoscono il mestiere, la testa lo fa durare: otto botteghe, schede, ripasso, quiz e attestato · PWA offline in italiano, senza account e senza tracciamento.","versione":"1.0.2","sito":"https://danilodauria.github.io/artigianato-digitale/","github":"https://github.com/danilodauria/artigianato-digitale","linguaggio":"JavaScript","creato":"2026-12-03","aggiornato":"2026-12-03"},{"nome":"portatile","titolo":"Portatile","descrizione":"Portatile · Il tuo GitHub a casa: clone di Git del sito su Hdd, Ssd o pendrive, GitHub offline con le credenziali del computer, verifica, cronologia e libretto PDF. Programma Python senza dipendenze, PWA installabile.","versione":"1.2.1","sito":"https://danilodauria.github.io/portatile/","github":"https://github.com/danilodauria/portatile","linguaggio":"Python","creato":"2026-12-02","aggiornato":"2026-12-04"},{"nome":"tutor-digitale","titolo":"Tutor Digitale","descrizione":"Tutor Digitale: lezioni di tecnologia su misura dai primi passi a esperto · quiz casuali, esercizi, clienti, liberatoria e attestato PDF · PWA anche offline","versione":"1.22.1","sito":"https://danilodauria.github.io/tutor-digitale/","github":"https://github.com/danilodauria/tutor-digitale","linguaggio":"JavaScript","creato":"2026-11-13","aggiornato":"2026-12-21"},{"nome":"psicologo-digitale","titolo":"Psicologo Digitale","descrizione":"Psicologo Digitale · La stanza d'ascolto — colloquio con Neura, sei questionari, percorso in otto tappe e relazione PDF per il professionista. PWA statica, offline, in italiano.","versione":"1.8.0","sito":"https://danilodauria.github.io/psicologo-digitale/","github":"https://github.com/danilodauria/psicologo-digitale","linguaggio":"JavaScript","creato":"2026-10-30","aggiornato":"2026-12-21"},{"nome":"naturopata-digitale","titolo":"Naturopata Digitale","descrizione":"Naturopata Digitale · L'erbario: piante, rimedi e benessere naturale · PWA offline in italiano, senza account e senza tracciamento.","versione":"1.3.53","sito":"https://danilodauria.github.io/naturopata-digitale/","github":"https://github.com/danilodauria/naturopata-digitale","linguaggio":"JavaScript","creato":"2026-10-23","aggiornato":"2026-12-02"},{"nome":"consulente-digitale","titolo":"Consulente Digitale","descrizione":"Consulente Digitale: Il cervello che sceglie, aggiorna e ottimizza i vostri dispositivi · Windows · Linux · macOS","versione":"1.5.2","sito":"https://danilodauria.github.io/consulente-digitale/","github":"https://github.com/danilodauria/consulente-digitale","linguaggio":"JavaScript","creato":"2026-10-15","aggiornato":"2026-11-04"},{"nome":"nonni-teach","titolo":"Nonni Teach","descrizione":"Nonni Teach · La tecnologia raccontata con calma, una puntata alla volta: podcast e sito statico con feed, senza account.","versione":"","sito":"https://danilodauria.github.io/nonni-teach/","github":"https://github.com/danilodauria/nonni-teach","linguaggio":"HTML","creato":"2026-10-15","aggiornato":"2026-11-26"},{"nome":"feniceos","titolo":"FeniceOS","descrizione":"FeniceOS · Distribuzione Linux live basata su Debian, leggera e pronta all'uso: per computer vecchi e nuovi.","versione":"2.2","sito":"https://danilodauria.github.io/feniceos/","github":"https://github.com/danilodauria/feniceos","linguaggio":"Shell","creato":"2026-10-13","aggiornato":"2026-11-28"},{"nome":"grande-quiz","titolo":"Il Grande Quiz dell'Informatica","descrizione":"Il Grande Quiz dell'Informatica · Domande e manuali interattivi per imparare l'informatica giocando · offline, senza account.","versione":"1.1.0","sito":"https://danilodauria.github.io/grande-quiz/","github":"https://github.com/danilodauria/grande-quiz","linguaggio":"HTML","creato":"2026-10-12","aggiornato":"2026-12-11"},{"nome":"professore-digitale","titolo":"Professore Digitale","descrizione":"Cattedra Digitale Portatile – alfabetizzazione digitale offline","versione":"3.9.1","sito":"https://danilodauria.github.io/professore-digitale/","github":"https://github.com/danilodauria/professore-digitale","linguaggio":"JavaScript","creato":"2026-10-11","aggiornato":"2026-12-02"}]};
  /* Repository che non sono progetti a se': il sito stesso e la vecchia copia
     di «Il Grande Quiz dell'Informatica» (lo stesso programma di grande-quiz).
     Deve restare uguale a ESCLUSI in strumenti/aggiorna-progetti.py. */
  var ESCLUSI = { "danilodauria.github.io": 1, "Quiz-Interattivo-Terminale-Fenice-OS": 1 };
  function dataIt(iso) { return iso ? data(iso) : ""; }
  function disegnaProgetti(dati) {
    var vetrina = {};
    document.querySelectorAll("[data-repo]").forEach(function (a) { vetrina[a.getAttribute("data-repo")] = a; });
    var altri = [];
    dati.progetti.forEach(function (pr) {
      var card = vetrina[pr.nome];
      if (card) {
        var v = card.querySelector(".versione");
        var nv = (pr.versione || "").match(/\d+(?:\.\d+)+/); if (v && nv) v.textContent = "v" + nv[0];
      } else if (!ESCLUSI[pr.nome]) { altri.push(pr); }
    });
    $("n-progetti").textContent = Object.keys(vetrina).length + altri.length;
    var oggiMs = oggi().getTime();
    $("lab-griglia").innerHTML = altri.map(function (pr) {
      var nuovo = pr.creato && (oggiMs - giorno(pr.creato).getTime()) < 90 * 864e5;
      return '<article class="lab-card"><div class="cima"><h4>' + esc(pr.titolo || pr.nome) + "</h4>" +
        (nuovo ? '<span class="chip-nuovo">Nuovo</span>' : (pr.versione ? '<span class="versione">v' + esc(pr.versione) + "</span>" : "")) + "</div>" +
        (pr.descrizione ? "<p>" + esc(pr.descrizione) + "</p>" : "") +
        '<p class="meta">' + [pr.versione && nuovo ? "v" + pr.versione : "", pr.linguaggio, pr.aggiornato ? "aggiornato il " + dataIt(pr.aggiornato) : ""].filter(Boolean).map(esc).join(" · ") + "</p>" +
        '<div class="collegamenti">' + (indirizzo(pr.sito) ? '<a href="' + esc(indirizzo(pr.sito)) + '" target="_blank" rel="noopener">Apri</a>' : "") +
        '<a href="' + esc(indirizzo(pr.github)) + '" target="_blank" rel="noopener">GitHub</a></div></article>';
    }).join("");
    $("lab-vuoto").hidden = altri.length > 0;
    $("lab-stato").textContent = dati.aggiornato ? "Elenco dei progetti al " + data(dati.aggiornato) + "." : "";
  }
  function leggi(url) { return fetch(url, { cache: "no-store" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }); }
  /* Le versioni arrivano solo da progetti.json, che il robot riscrive ogni ora: la pagina non interroga
     l'API di GitHub mentre la si guarda. Senza linea restano i dati salvati dentro la pagina. */
  function caricaProgetti() {
    disegnaProgetti(PROGETTI_SALVATI);
    /* L'elenco con le versioni lo riscrive ogni ora l'azione su GitHub. */
    leggi("progetti.json")
      .then(function (j) { if (j && j.progetti) disegnaProgetti(j); })
      .catch(function () { /* resta l'elenco gia' mostrato */ });
  }
  caricaProgetti();

  /* ---- Offerte: calendario che si ricalcola da solo + prezzi di oggi nei comparatori ---- */
  var OFF_SALVATE = {"aggiornato": "2026-11-05", "nota": "Calendario informativo curato da Danilo D'Auria. Le date con la dicitura «stimata» seguono gli anni passati: i negozi le confermano poche settimane prima. Non ricevo commissioni dai negozi.", "eventi": [{"id": "esu", "titolo": "Windows 10: aggiornamenti di sicurezza gratuiti", "dal": "2025-10-14", "al": "2027-10-12", "testo": "Per i PC di casa con Windows 10 gli aggiornamenti estesi (ESU) sono gratuiti fino al 12 ottobre 2027.", "consiglio": "Iscrivete il PC da Impostazioni › Windows Update: è il tempo giusto per decidere con calma tra Windows 11, Linux o ChromeOS Flex.", "fonte": "https://bleepingcomputer.com/news/microsoft/microsoft-quietly-extends-free-windows-10-esu-support-to-october-2027"}, {"id": "scuola", "titolo": "Prezzi scuola Apple e Microsoft", "sempre": true, "testo": "Studenti, docenti e personale della scuola hanno sconti tutto l'anno su Mac, iPad e Microsoft 365.", "consiglio": "Prima di comprare un Mac nuovo confrontatelo con un ricondizionato Apple: stessa garanzia di un anno."}, {"id": "singles", "titolo": "Singles Day", "regola": "singles-day", "testo": "Giornata di sconti nata in Cina e ripresa da molti negozi online, anche in Italia.", "consiglio": "Buona per accessori, SSD e memorie; per le licenze comprate solo da rivenditori autorizzati."}, {"id": "black-friday", "titolo": "Black Friday e Cyber Monday", "regola": "black-friday", "testo": "Le offerte più forti dell'anno su SSD, memorie, portatili e abbonamenti Microsoft 365. Molti negozi partono già una settimana prima.", "consiglio": "Segnatevi oggi il prezzo di ciò che vi serve: così vedete se lo sconto è vero."}, {"id": "natale", "titolo": "Regali di Natale", "regola": "natale", "testo": "Dopo il Cyber Monday molti prezzi risalgono; a ridosso di Natale tornano offerte mirate.", "consiglio": "Un PC rigenerato con un SSD nuovo è un regalo utile e sostenibile."}, {"id": "saldi-inverno", "titolo": "Saldi invernali", "regola": "saldi-invernali", "stimato": true, "testo": "Nei negozi, di solito dal primo sabato di gennaio per circa due mesi. La data la fissa ogni Regione.", "consiglio": "Buon momento per i portatili dell'anno precedente."}, {"id": "scuola-apple", "titolo": "Promozione Apple per la scuola", "regola": "apple-scuola", "stimato": true, "testo": "In estate Apple aggiunge di solito un regalo all'acquisto di Mac e iPad con i prezzi scuola.", "consiglio": "Conviene a chi deve comprare comunque un Mac per studiare."}, {"id": "saldi-estate", "titolo": "Saldi estivi", "regola": "saldi-estivi", "stimato": true, "testo": "Nei negozi, di solito dal primo sabato di luglio per circa due mesi. La data la fissa ogni Regione.", "consiglio": ""}, {"id": "prime-day", "titolo": "Prime Day", "regola": "prime-day", "stimato": true, "testo": "Giornate di offerte Amazon per gli iscritti a Prime, di solito a metà luglio.", "consiglio": "Ottimo per SSD e memorie; Amazon annuncia le date qualche settimana prima."}, {"id": "nuovi-iphone", "titolo": "Nuovi iPhone: calano i modelli precedenti", "regola": "nuovi-iphone", "stimato": true, "testo": "A settembre Apple presenta i nuovi iPhone: i modelli precedenti e i ricondizionati diventano più convenienti.", "consiglio": "Per un nonno o un ragazzo, un iPhone dell'anno prima basta e avanza."}, {"id": "festa-prime", "titolo": "Festa delle Offerte Prime", "regola": "festa-prime", "stimato": true, "testo": "Seconda tornata di offerte Amazon, di solito nella prima metà di ottobre.", "consiglio": ""}, {"id": "fine-esu", "titolo": "Finiscono gli aggiornamenti gratuiti di Windows 10", "dal": "2027-10-12", "al": "2027-10-12", "scadenza": true, "testo": "Dopo il 12 ottobre 2027 un PC con Windows 10 non riceve più correzioni di sicurezza.", "consiglio": "Pianifichiamo prima il passaggio: Windows 11, Linux o ChromeOS Flex, secondo il computer."}], "cerca": [{"nome": "Windows 11 Home", "listino": "145 €", "q": "Windows 11 Home", "ufficiale": ["Microsoft Store", "https://www.microsoft.com/it-it/d/windows-11-home/dg7gmgf0krt0"]}, {"nome": "Windows 11 Pro", "listino": "259 €", "q": "Windows 11 Pro", "ufficiale": ["Microsoft Store", "https://www.microsoft.com/it-it/d/windows-11-pro/dg7gmgf0d8h4"]}, {"nome": "Microsoft 365 Family", "listino": "129 € l'anno", "q": "Microsoft 365 Family 12 mesi", "ufficiale": ["Microsoft", "https://www.microsoft.com/it-it/microsoft-365/buy/compare-all-microsoft-365-products"]}, {"nome": "Office Home 2024", "listino": "149 €", "q": "Office Home 2024", "ufficiale": ["Microsoft", "https://www.microsoft.com/it-it/microsoft-365/buy/compare-all-microsoft-365-products"]}, {"nome": "SSD 500 GB per il «Turbo»", "listino": "il pezzo che rende veloce un vecchio PC", "q": "SSD 500GB SATA 2,5", "ufficiale": null}, {"nome": "Mac ricondizionato", "listino": "garanzia di un anno dal ricondizionato Apple", "q": "MacBook Air M1 ricondizionato", "ufficiale": ["Apple ricondizionati", "https://www.apple.com/it/shop/refurbished/mac"], "usato": true}], "controllato": "2026-12-30"};
  var off = OFF_SALVATE, offOnline = false;
  function piu(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function ennesimo(a, m, gs, n) { var d = new Date(a, m, 1); return new Date(a, m, 1 + (gs - d.getDay() + 7) % 7 + 7 * (n - 1)); }
  var REGOLE = {
    "singles-day": function (a) { var d = new Date(a, 10, 11); return [d, d]; },
    "black-friday": function (a) { var v = piu(ennesimo(a, 10, 4, 4), 1); return [v, piu(v, 3)]; },
    "natale": function (a) { return [new Date(a, 11, 1), new Date(a, 11, 24)]; },
    "saldi-invernali": function (a) { var d = ennesimo(a, 0, 6, 1); return [d, piu(d, 59)]; },
    "saldi-estivi": function (a) { var d = ennesimo(a, 6, 6, 1); return [d, piu(d, 59)]; },
    "prime-day": function (a) { var d = ennesimo(a, 6, 2, 2); return [d, piu(d, 3)]; },
    "festa-prime": function (a) { var s = new Date(a, 9, 7), d = piu(s, (2 - s.getDay() + 7) % 7); return [d, piu(d, 1)]; },
    "apple-scuola": function (a) { return [new Date(a, 5, 17), new Date(a, 8, 30)]; },
    "nuovi-iphone": function (a) { var d = ennesimo(a, 8, 2, 2); return [d, piu(d, 20)]; }
  };
  function quando(ev, oggi0) {
    if (ev.sempre) return { sempre: true };
    if (ev.dal) { var x = { dal: giorno(ev.dal), al: giorno(ev.al || ev.dal) }; return x.al < oggi0 ? null : x; }
    var f = REGOLE[ev.regola]; if (!f) return null;
    for (var a = oggi0.getFullYear() - 1; a <= oggi0.getFullYear() + 1; a++) { var r = f(a); if (r[1] >= oggi0) return { dal: r[0], al: r[1] }; }
    return null;
  }
  function gma(d, anno) { return d.getDate() + " " + MESI[d.getMonth()] + (anno ? " " + d.getFullYear() : ""); }
  function periodo(q) {
    if (q.sempre) return "Tutto l'anno";
    if (+q.dal === +q.al) return gma(q.dal, true);
    return gma(q.dal, q.dal.getFullYear() !== q.al.getFullYear()) + " – " + gma(q.al, true);
  }
  function disegnaOfferte() {
    var o0 = oggi(), corsie = { adesso: [], breve: [], lungo: [] };
    off.eventi.forEach(function (ev) {
      var q = quando(ev, o0); if (!q) return;
      var c, chip;
      if (q.sempre) { c = "adesso"; chip = ["Tutto l'anno", "aperto"]; }
      else {
        var g = Math.round((q.dal - o0) / 864e5), fine = Math.round((q.al - o0) / 864e5);
        if (g <= 0) { c = "adesso"; chip = [fine === 0 ? "Ultimo giorno" : "Ancora " + fine + " giorni", fine <= 7 ? "urgente" : "aperto"]; }
        else { c = g <= 60 ? "breve" : "lungo"; chip = [g === 1 ? "Domani" : "Tra " + g + " giorni", ev.scadenza ? "urgente" : "arrivo"]; }
        if (ev.scadenza && g > 0) chip[0] = "Scadenza tra " + g + " giorni";
      }
      corsie[c].push({ ev: ev, q: q, chip: chip, ord: q.sempre ? 9e15 : +q.dal });
    });
    ["adesso", "breve", "lungo"].forEach(function (c) {
      var l = corsie[c].sort(function (a, b) { return c === "adesso" ? (+a.q.al || 9e15) - (+b.q.al || 9e15) : a.ord - b.ord; });
      $("ev-" + c).innerHTML = l.length ? l.map(function (x) {
        var e = x.ev;
        return '<article class="evento" data-id="' + esc(e.id) + '"><div class="chips"><span class="chip ' + x.chip[1] + '">' + esc(x.chip[0]) + "</span>" +
          (e.stimato ? '<span class="chip stima">data stimata</span>' : "") + "</div><h4>" + esc(e.titolo) + '</h4><p class="quando">' + periodo(x.q) + "</p>" +
          "<p>" + esc(e.testo) + "</p>" + (e.consiglio ? '<p class="consiglio"><b>Il mio consiglio:</b> ' + esc(e.consiglio) + "</p>" : "") +
          '<p class="link-card">' + (e.fonte ? '<a href="' + esc(e.fonte) + '" target="_blank" rel="noopener">Leggi la fonte</a>' : "") +
          (x.q.sempre ? "" : '<button type="button" class="btn-testo" data-ics-ev="' + esc(e.id) + '">Aggiungi al calendario</button>') + "</p></article>";
      }).join("") : '<p class="vuoto-bandi">Niente in questo periodo.</p>';
    });
    var qq = function (t) { return encodeURIComponent(t); };
    $("cerca").className = "cerca" + (offOnline ? "" : " spento");
    $("cerca").innerHTML = off.cerca.map(function (p) {
      var v = [["Trovaprezzi", "https://www.trovaprezzi.it/categoria.aspx?libera=" + qq(p.q) + "&id=-1"],
               ["Google Shopping", "https://www.google.com/search?tbm=shop&q=" + qq(p.q)],
               ["Amazon", "https://www.amazon.it/s?k=" + qq(p.q)]];
      if (p.usato) v.splice(1, 1, ["Back Market", "https://www.backmarket.it/it-it/search?q=" + qq(p.q)]);
      if (p.ufficiale) v.unshift([p.ufficiale[0], p.ufficiale[1], "uff"]);
      return '<div class="prodotto"><h4>' + esc(p.nome) + '</h4><p class="listino-p">' + (/€/.test(p.listino) ? "Listino ufficiale: <b>" + esc(p.listino) + "</b>" : esc(p.listino)) + '</p><div class="vai">' +
        v.map(function (l) { return '<a href="' + esc(l[1]) + '" target="_blank" rel="noopener"' + (l[2] ? ' class="uff"' : "") + ">" + esc(l[0]) + "</a>"; }).join("") + "</div></div>";
    }).join("");
    $("avviso-off").textContent = off.nota + " Calendario aggiornato al " + data(off.aggiornato) + (off.controllato && off.controllato !== off.aggiornato ? ", ricontrollato il " + data(off.controllato) : "") + ".";
  }
  function ledOff(colore, testo) { $("led-off").className = "led " + colore; $("stato-off").textContent = testo; }
  function controllaOfferte() {
    if (navigator.onLine === false) { off = OFF_SALVATE; offOnline = false; disegnaOfferte(); ledOff("arancio", "Senza connessione: calendario salvato del " + data(OFF_SALVATE.controllato || OFF_SALVATE.aggiornato) + ". I prezzi di oggi si aprono quando torna Internet."); return; }
    ledOff("", "Controllo le offerte aggiornate…");
    var fatto = false, t = setTimeout(function () { if (!fatto) { fatto = true; giallo(); } }, 8000);
    function giallo() { off = OFF_SALVATE; offOnline = true; disegnaOfferte(); ledOff("", "Online, ma il calendario aggiornato non è raggiungibile: mostro quello salvato. I prezzi di oggi si aprono comunque."); }
    try {
      fetch("offerte.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
        if (fatto) return; fatto = true; clearTimeout(t);
        if (!j || !j.eventi || !j.cerca) throw 0;
        off = j; offOnline = true; disegnaOfferte(); ledOff("verde", "Online: calendario ricontrollato il " + data(j.controllato || j.aggiornato) + ", prezzi di oggi a un clic.");
      }).catch(function () { if (!fatto) { fatto = true; clearTimeout(t); giallo(); } });
    } catch (e) { fatto = true; clearTimeout(t); giallo(); }
  }
  disegnaOfferte(); controllaOfferte();
  $("ricontrolla-off").addEventListener("click", controllaOfferte);
  window.addEventListener("online", controllaOfferte);
  window.addEventListener("offline", controllaOfferte);
  document.addEventListener("visibilitychange", function () { if (!document.hidden) disegnaOfferte(); });

  /* ---- Statistiche rispettose (GoatCounter): conta solo azioni, mai dati personali ---- */
  function conta(evento) { try { if (window.goatcounter && window.goatcounter.count) window.goatcounter.count({ path: "azione-" + evento, title: evento, event: true }); } catch (e) {} }
  var EMAIL = "danilodauria.site@gmail.com";
  function posta(oggetto, testo) { return "mailto:" + EMAIL + "?subject=" + encodeURIComponent(oggetto) + "&body=" + encodeURIComponent(testo); }
  function migliaia(n) { var t = String(Math.abs(Math.round(n))).replace(/\B(?=(\d{3})+(?!\d))/g, "."); return (n < 0 ? "−" : "") + t; }
  function euro(n) { return migliaia(n) + " €"; }
  function copiaTesto(testo, esito) {
    function ok() { esito.textContent = "Copiato: incollatelo dove volete."; }
    function no() { esito.textContent = "Non riesco a copiare da qui: selezionate il testo e copiatelo."; }
    try { navigator.clipboard.writeText(testo).then(ok, no); } catch (e) { no(); }
  }

  /* ---- Listino unico, usato da test e calcolatori ---- */
  var LISTINO = {
    linux:   { nome: "Linux", pacc: [["check", "Check-up diagnostico", 0], ["seconda", "Seconda vita", 45], ["turbo", "Turbo · hardware + software", 85]] },
    windows: { nome: "Windows", pacc: [["check", "Check-up diagnostico", 0], ["seconda", "Seconda vita Windows", 55], ["turbo", "Turbo Windows · hardware + software", 95]] },
    mac:     { nome: "Mac", pacc: [["check", "Check-up diagnostico", 0], ["seconda", "Seconda vita Mac", 60], ["turbo", "Turbo Mac · hardware + software", 110, true]] },
    telefono:{ nome: "iPhone o iPad", pacc: [["config", "Configurazione e trasferimento dati", 30]] }
  };
  var LICENZE_P = [["w11home", "Windows 11 Home", "una tantum", 145], ["w11pro", "Windows 11 Pro", "una tantum", 259], ["o2024", "Office Home 2024", "una tantum", 149],
    ["o2024b", "Office Home & Business 2024", "una tantum", 299], ["m365p", "Microsoft 365 Personal", "un anno", 99], ["m365f", "Microsoft 365 Family", "un anno, fino a 6 persone", 129]];
  function paccDi(sist, k) { var l = LISTINO[sist].pacc; for (var i = 0; i < l.length; i++) if (l[i][0] === k) return l[i]; return l[0]; }

  /* ---- Test: il vostro computer può tornare a volare? ---- */
  var ANNO = new Date().getFullYear();
  var DOMANDE = [
    { id: "tipo", q: "Che computer è?", aiuto: "", o: [["portatile", "Un portatile (Windows o altra marca)"], ["fisso", "Un PC fisso"], ["mac", "Un Mac di Apple"]] },
    { id: "eta", q: "Quanti anni ha, più o meno?", aiuto: "Lo trovate sulla fattura, sull'etichetta sotto il portatile o nelle informazioni di sistema.",
      o: [["nuovo", "Meno di 7 anni (dal " + (ANNO - 6) + " in poi)"], ["medio", "Da 7 a 11 anni (" + (ANNO - 11) + "–" + (ANNO - 7) + ")"], ["vecchio", "Più di 11 anni (prima del " + (ANNO - 11) + ")"], ["?", "Non lo so"]] },
    { id: "ram", q: "Quanta memoria (RAM) ha?", aiuto: "Su Windows: Impostazioni › Sistema › Informazioni. Su Mac: menu Apple › Informazioni su questo Mac.",
      o: [["2", "2 GB o meno"], ["4", "4 GB"], ["8", "8 GB o più"], ["?", "Non lo so"]] },
    { id: "disco", q: "Il disco è un SSD?", aiuto: "Su Windows: Gestione attività › Prestazioni dice «SSD» o «HDD». Se all'accensione sentite il disco lavorare a lungo, è quasi sicuramente meccanico.",
      o: [["ssd", "Sì, è un SSD"], ["hdd", "No, è un disco meccanico (HDD)"], ["?", "Non lo so"]] },
    { id: "sistema", q: "Che sistema ha adesso?", aiuto: "", salta: function (r) { return r.tipo === "mac"; },
      o: [["win78", "Windows 7 o 8"], ["win10", "Windows 10"], ["win11", "Windows 11"], ["linux", "Linux o altro"], ["?", "Non lo so"]] },
    { id: "uso", q: "A cosa vi serve soprattutto?", aiuto: "",
      o: [["base", "Internet, email, videochiamate, studio"], ["ufficio", "Ufficio: documenti, fogli di calcolo, gestionali"], ["pesante", "Foto, video, grafica o giochi"], ["semplice", "Per un bambino o una persona anziana"]] },
    { id: "prog", q: "Usate programmi che funzionano solo su Windows o solo su Mac?", aiuto: "Per esempio un gestionale, un programma della banca o della scuola, un software professionale.",
      o: [["si", "Sì, mi servono"], ["no", "No"], ["?", "Non lo so"]] }
  ];
  var risposte = {}, passo = 0, box = $("test-box");
  function domandeAttive() { return DOMANDE.filter(function (d) { return !(d.salta && d.salta(risposte)); }); }
  function etichetta(d, v) { for (var i = 0; i < d.o.length; i++) if (d.o[i][0] === v) return d.o[i][1]; return ""; }
  function mostraDomanda() {
    var att = domandeAttive();
    if (passo >= att.length) return mostraEsito();
    var d = att[passo];
    box.innerHTML = '<div class="test-barra" aria-hidden="true"><span style="width:' + Math.round(passo / att.length * 100) + '%"></span></div>' +
      '<p class="test-passo">Domanda ' + (passo + 1) + ' di ' + att.length + '</p><h3 tabindex="-1" id="test-q">' + esc(d.q) + '</h3>' +
      (d.aiuto ? '<p class="test-aiuto">' + esc(d.aiuto) + '</p>' : '<p class="test-aiuto"></p>') +
      '<div class="test-scelte" role="group" aria-labelledby="test-q">' + d.o.map(function (o) {
        return '<button type="button" data-v="' + o[0] + '" aria-pressed="' + (risposte[d.id] === o[0]) + '">' + esc(o[1]) + "</button>"; }).join("") + "</div>" +
      '<div class="test-piede"><button type="button" class="btn-testo" id="test-indietro"' + (passo ? "" : " disabled") + '>← Indietro</button>' +
      (passo === 0 ? '<button type="button" class="btn-testo" id="test-rileva">Sto usando proprio quel computer: rispondete voi dove si può</button>' : "") +
      '<span class="test-rileva" id="test-rilevato"></span></div>';
    box.querySelectorAll(".test-scelte button").forEach(function (b) {
      b.addEventListener("click", function () { risposte[d.id] = b.getAttribute("data-v"); passo++; mostraDomanda(); focusTest(); });
    });
    $("test-indietro").addEventListener("click", function () { if (passo) { passo--; mostraDomanda(); focusTest(); } });
    if ($("test-rileva")) $("test-rileva").addEventListener("click", rileva);
  }
  function focusTest() { var h = $("test-q") || box.querySelector("h3"); if (h) { h.focus({ preventScroll: true }); } var r = box.getBoundingClientRect(); if (r.top < 60 || r.top > innerHeight * .6) box.scrollIntoView({ behavior: "smooth", block: "start" }); }
  function rileva() {
    var ua = navigator.userAgent, n = 0, fatto = function () { $("test-rilevato").textContent = n ? "Ho preparato " + n + " risposte: controllatele andando avanti." : "Da questo dispositivo non riesco a capire molto: rispondete voi."; };
    if (/iPhone|iPad|Android|Mobile/i.test(ua)) { $("test-rilevato").textContent = "State usando un telefono o un tablet: fate il test dal computer da controllare, oppure rispondete a memoria."; return; }
    if (/Macintosh|Mac OS X/.test(ua)) { risposte.tipo = "mac"; n++; }
    else if (/Windows/.test(ua)) { risposte.sistema = "win10"; n++; }
    else if (/Linux|X11|CrOS/.test(ua)) { risposte.sistema = "linux"; n++; }
    if (navigator.deviceMemory) { risposte.ram = navigator.deviceMemory <= 2 ? "2" : navigator.deviceMemory < 8 ? "4" : "8"; n++; }
    var uad = navigator.userAgentData;
    if (uad && uad.getHighEntropyValues && /Windows/.test(ua)) {
      uad.getHighEntropyValues(["platformVersion"]).then(function (v) { if (parseInt(v.platformVersion, 10) >= 13) risposte.sistema = "win11"; fatto(); }, fatto);
    } else fatto();
    box.querySelectorAll(".test-scelte button").forEach(function (b) { b.setAttribute("aria-pressed", String(risposte.tipo === b.getAttribute("data-v"))); });
  }
  function consiglio(r) {
    var perche = [], alt = "", sist, pk, titolo;
    var vecchio = r.eta === "vecchio", nuovo = r.eta === "nuovo", hdd = r.disco === "hdd", ram2 = r.ram === "2", serveOS = r.prog === "si";
    if (r.tipo === "mac") {
      sist = "mac";
      if (vecchio && !serveOS) { titolo = "Seconda vita con Linux, oppure l'ultimo macOS che riceve"; perche.push("Un Mac di più di 11 anni non riceve più il macOS attuale: Linux lo rende di nuovo sicuro e aggiornato."); alt = "Se vi servono programmi solo per Mac, valutiamo l'ultimo macOS possibile o OpenCore Legacy Patcher, con un backup completo prima."; }
      else if (vecchio) { titolo = "L'ultimo macOS possibile, con prudenza"; perche.push("Vi servono programmi per Mac: teniamo macOS, all'ultima versione che il modello può ricevere."); alt = "Senza programmi indispensabili, Linux lo terrebbe aggiornato per anni."; }
      else if (nuovo) { titolo = "Mac pulito e aggiornato all'ultimo macOS"; perche.push("Il vostro Mac riceve ancora gli aggiornamenti di Apple: basta rimetterlo in ordine."); }
      else { titolo = "Il macOS più recente supportato"; perche.push("Controllo quale versione di macOS può ricevere: i Mac Intel arrivano al massimo a macOS 26 Tahoe."); alt = "Se il modello è escluso dagli aggiornamenti: Linux, oppure OpenCore Legacy Patcher."; }
    } else {
      var compat = nuovo && r.ram !== "2";
      if (serveOS && compat) { sist = "windows"; titolo = "Windows 11, pulito e veloce"; perche.push("Il computer è abbastanza recente per Windows 11 e vi servono programmi per Windows."); perche.push("La licenza già presente si riattiva: di solito non c'è niente da comprare."); }
      else if (serveOS) { sist = "windows"; titolo = "Windows 10 con gli aggiornamenti gratuiti, e un piano per dopo"; perche.push("Vi servono programmi per Windows, ma il computer probabilmente non è adatto a Windows 11."); perche.push("Windows 10 riceve aggiornamenti di sicurezza gratuiti fino al 12 ottobre 2027: c'è tempo per decidere."); alt = "Intanto verifico se i vostri programmi hanno un'alternativa su Linux o sul web: così il computer potrà durare ancora anni."; }
      else if (r.uso === "pesante" && vecchio) { sist = "linux"; titolo = "Un check-up prima di decidere"; perche.push("Per video, grafica e giochi un computer di più di 11 anni fatica anche rigenerato."); perche.push("Con il check-up gratuito vi dico onestamente se conviene rigenerarlo o affiancarlo a uno nuovo."); }
      else if (compat && (r.uso === "ufficio" || r.uso === "pesante")) { sist = "windows"; titolo = "Windows 11, pulito e veloce"; perche.push("Il computer è abbastanza recente per Windows 11, adatto all'uso che ne fate."); alt = "Se preferite un sistema libero e senza licenze, Linux va benissimo anche qui."; }
      else {
        sist = "linux"; titolo = ram2 ? "Seconda vita con un Linux leggero" : "Seconda vita con Linux (FeniceOS o Linux Lite)";
        perche.push(compat ? "Il computer funziona ancora bene: Linux lo rende più veloce, sicuro e senza licenze da pagare." : "Probabilmente il computer non è adatto a Windows 11: con Linux torna sicuro e aggiornato, senza scadenze.");
        if (r.uso === "base" || r.uso === "semplice") { perche.push("Per Internet, email, videochiamate e studio Linux ha tutto, gratis."); if (!ram2) alt = "Per chi vuole solo navigare, anche ChromeOS Flex di Google è un'ottima scelta: semplice e sempre aggiornato."; }
        if (ram2) perche.push("Con 2 GB di memoria serve un sistema leggero; se si può, aggiungere memoria costa poco e cambia molto.");
      }
    }
    pk = hdd ? "turbo" : "seconda";
    if (hdd) perche.push("Il disco è meccanico: sostituirlo con un SSD è il cambio che si sente di più.");
    if (r.disco === "?" && !nuovo) perche.push("Se il disco è meccanico, consiglio il pacchetto Turbo con un SSD nuovo: lo verifico al check-up.");
    if (r.ram === "?" || r.eta === "?") perche.push("Le risposte «Non lo so» le verifico io al check-up gratuito.");
    if (titolo === "Un check-up prima di decidere") pk = "check";
    return { titolo: titolo, perche: perche, alt: alt, sist: sist, pk: pk };
  }
  var ultimoEsito = null;
  function mostraEsito() {
    var e = consiglio(risposte), p = paccDi(e.sist, e.pk); ultimoEsito = e;
    var riep = domandeAttive().map(function (d) { return "- " + d.q + " " + etichetta(d, risposte[d.id]); }).join("\n");
    var testo = "Buongiorno Danilo,\nho fatto il test sul vostro sito. Vorrei prenotare il check-up gratuito.\n\nLe mie risposte:\n" + riep +
      "\n\nIl test consiglia: " + e.titolo + " (" + p[1] + ", " + LISTINO[e.sist].nome + ").\n\nGrazie,\n";
    box.innerHTML = '<div class="esito-test"><div class="test-barra" aria-hidden="true"><span style="width:100%"></span></div><p class="test-passo">Il mio consiglio</p>' +
      '<h3 tabindex="-1" id="test-q">' + esc(e.titolo) + '</h3><ul class="perche">' + e.perche.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>" +
      '<div class="esito-pacc"><span>' + esc(p[1]) + " · " + esc(LISTINO[e.sist].nome) + "</span><b>" + (p[2] ? (p[3] ? "da " : "") + euro(p[2]) : "GRATIS") + "</b><span>a computer · il check-up è sempre gratuito</span></div>" +
      (e.alt ? '<p class="esito-alt"><b>In alternativa:</b> ' + esc(e.alt) + "</p>" : "") +
      '<div class="esito-azioni"><a class="btn pieno" id="test-mail" href="#prenota">Prenotate il check-up GRATIS</a>' +
      '<button type="button" class="btn vuoto" id="test-prev">Calcolate il preventivo</button>' +
      '<button type="button" class="btn-testo" id="test-ris">Quanto risparmio?</button>' +
      '<button type="button" class="btn-testo" id="test-rifai">Rifate il test</button></div></div>';
    $("test-mail").addEventListener("click", function () {
      conta("test-prenota");
      var cosa = risposte.tipo === "mac" ? "Un Mac" : risposte.sistema === "linux" ? "Un computer con Linux" : "Un computer Windows";
      prenotaDa(cosa, "Ho fatto il test sul sito.\n" + riep + "\nIl test consiglia: " + e.titolo + " (" + p[1] + ", " + LISTINO[e.sist].nome + ").");
    });
    $("test-prev").addEventListener("click", function () { righe = [{ sist: e.sist, pk: e.pk === "check" ? "seconda" : e.pk, n: 1 }]; disegnaPrev(); apriCalc("prev"); });
    $("test-ris").addEventListener("click", function () { $("ris-tipo").value = risposte.tipo === "fisso" ? "fisso" : "portatile"; impostaPaccRis(e.sist + ":" + (e.pk === "check" ? "seconda" : e.pk)); calcolaRis(); apriCalc("ris"); });
    $("test-rifai").addEventListener("click", function () { risposte = {}; passo = 0; mostraDomanda(); focusTest(); });
    conta("test-completato");
  }
  mostraDomanda();
  window.__test = { consiglio: consiglio, DOMANDE: DOMANDE, LISTINO: LISTINO };

  /* ---- Calcolatori: schede ---- */
  function apriCalc(quale) {
    [["prev", "tab-prev", "pan-prev"], ["ris", "tab-ris", "pan-ris"]].forEach(function (x) {
      var su = x[0] === quale; $(x[1]).setAttribute("aria-selected", String(su)); $(x[1]).tabIndex = su ? 0 : -1; $(x[2]).hidden = !su;
    });
    $("calcola").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  ["prev", "ris"].forEach(function (q) {
    $("tab-" + q).addEventListener("click", function () { apriCalc(q); });
    $("tab-" + q).addEventListener("keydown", function (ev) { if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") { var a = q === "prev" ? "ris" : "prev"; apriCalc(a); $("tab-" + a).focus(); } });
  });

  /* ---- Preventivo ---- */
  var righe = [{ sist: "linux", pk: "seconda", n: 1 }], licQ = {};
  function opz(lista, cur) { return lista.map(function (o) { return '<option value="' + o[0] + '"' + (o[0] === cur ? " selected" : "") + ">" + esc(o[1]) + "</option>"; }).join(""); }
  function disegnaPrev() {
    $("righe-prev").innerHTML = righe.map(function (r, i) {
      var sist = Object.keys(LISTINO).map(function (k) { return [k, LISTINO[k].nome]; });
      var pac = LISTINO[r.sist].pacc.map(function (p) { return [p[0], p[1] + (p[2] ? " · " + (p[3] ? "da " : "") + euro(p[2]) : " · GRATIS")]; });
      return '<div class="riga-prev" data-i="' + i + '"><label>Sistema<select data-k="sist">' + opz(sist, r.sist) + '</select></label>' +
        '<label>Servizio<select data-k="pk">' + opz(pac, r.pk) + '</select></label>' +
        '<label>Quanti<input type="number" data-k="n" min="1" max="200" value="' + r.n + '" inputmode="numeric"></label>' +
        '<button type="button" class="togli" aria-label="Togli questa riga" title="Togli"' + (righe.length < 2 ? " disabled" : "") + '>×</button></div>';
    }).join("");
    $("righe-prev").querySelectorAll(".riga-prev").forEach(function (div) {
      var i = +div.getAttribute("data-i");
      div.querySelectorAll("[data-k]").forEach(function (el) {
        el.addEventListener("change", function () {
          var k = el.getAttribute("data-k");
          if (k === "n") righe[i].n = Math.max(1, Math.min(200, parseInt(el.value, 10) || 1));
          else righe[i][k] = el.value;
          if (k === "sist") righe[i].pk = LISTINO[el.value].pacc[Math.min(1, LISTINO[el.value].pacc.length - 1)][0];
          disegnaPrev();
        });
      });
      div.querySelector(".togli").addEventListener("click", function () { righe.splice(i, 1); disegnaPrev(); });
    });
    $("licenze-prev").innerHTML = LICENZE_P.map(function (l) {
      return '<div class="lic-prev"><span class="nome">' + esc(l[1]) + "<small>" + euro(l[3]) + " · " + esc(l[2]) + '</small></span><label>Quante<input type="number" data-lic="' + l[0] + '" min="0" max="200" value="' + (licQ[l[0]] || 0) + '" inputmode="numeric"></label></div>';
    }).join("");
    $("licenze-prev").querySelectorAll("[data-lic]").forEach(function (el) {
      el.addEventListener("change", function () { licQ[el.getAttribute("data-lic")] = Math.max(0, Math.min(200, parseInt(el.value, 10) || 0)); el.value = licQ[el.getAttribute("data-lic")]; riepilogo(); });
    });
    riepilogo();
  }
  var testoPrev = "";
  function riepilogo() {
    var voci = [], tot = 0, totLic = 0, pezzi = 0, da = false, righeTesto = [];
    righe.forEach(function (r) {
      var p = paccDi(r.sist, r.pk), imp = p[2] * r.n; tot += imp; pezzi += r.n; if (p[3]) da = true;
      voci.push([r.n + " × " + p[1] + " (" + LISTINO[r.sist].nome + ")", p[2] ? (p[3] ? "da " : "") + euro(imp) : "GRATIS"]);
    });
    LICENZE_P.forEach(function (l) { var q = licQ[l[0]] || 0; if (q) { totLic += q * l[3]; voci.push([q + " × " + l[1], euro(q * l[3])]); } });
    $("riep-voci").innerHTML = voci.map(function (v) { return "<dt>" + esc(v[0]) + "</dt><dd>" + esc(v[1]) + "</dd>"; }).join("");
    $("riep-totale").textContent = (da ? "da " : "") + euro(tot + totLic);
    var note = [];
    if (totLic) note.push("Servizi " + euro(tot) + " + licenze " + euro(totLic) + " a prezzo di listino.");
    if (pezzi >= 6) note.push("Per 6 o più computer vi faccio un prezzo dedicato: chiedetemelo.");
    if (da) note.push("Per il Turbo Mac il ricambio dipende dal modello e lo concordiamo prima.");
    note.push("È una stima: il prezzo definitivo arriva dopo il check-up gratuito.");
    $("riep-note").innerHTML = note.map(function (x) { return "<span>" + esc(x) + "</span>"; }).join(" ");
    testoPrev = "Richiesta di preventivo dal sito\n\n" + voci.map(function (v) { return "- " + v[0] + ": " + v[1]; }).join("\n") + "\n\nTotale indicativo: " + $("riep-totale").textContent + "\n" + note.join(" ") + "\n";
    $("prev-email").href = posta("Richiesta di preventivo", "Buongiorno Danilo,\n\n" + testoPrev + "\nChi siamo e dove ci troviamo: \n\nGrazie,\n");
  }
  $("aggiungi-riga").addEventListener("click", function () { righe.push({ sist: "windows", pk: "seconda", n: 1 }); disegnaPrev(); var s = $("righe-prev").lastElementChild.querySelector("select"); if (s) s.focus(); });
  $("prev-copia").addEventListener("click", function () { copiaTesto(testoPrev, $("prev-esito")); conta("preventivo-copiato"); });
  $("prev-email").addEventListener("click", function () { conta("preventivo-email"); });
  $("prev-stampa").addEventListener("click", function () {
    document.documentElement.classList.add("solo-preventivo");
    setTimeout(function () { window.print(); setTimeout(function () { document.documentElement.classList.remove("solo-preventivo"); }, 300); }, 50);
  });
  disegnaPrev();

  /* ---- Quanto risparmio (stime ADEME 2022, per anno di utilizzo) ---- */
  var ADEME = { portatile: { co2: 27.3, mat: 126.7, raee: 0.314 }, fisso: { co2: 42.5, mat: 259.3, raee: 1.08 } };
  var tocchiNuovo = false;
  function impostaPaccRis(v) {
    $("ris-pacc").innerHTML = ["linux", "windows", "mac"].map(function (k) {
      return LISTINO[k].pacc.filter(function (p) { return p[2]; }).map(function (p) { var val = k + ":" + p[0]; return '<option value="' + val + '"' + (val === v ? " selected" : "") + ">" + esc(p[1] + " (" + LISTINO[k].nome + ") · " + (p[3] ? "da " : "") + euro(p[2])) + "</option>"; }).join("");
    }).join("");
  }
  function numIt(n, dec) { if (!dec) return migliaia(n); var x = Math.round(n * 10) / 10, i = Math.floor(x); return migliaia(i) + "," + Math.round((x - i) * 10); }
  var testoRis = "";
  function calcolaRis() {
    var n = Math.max(1, Math.min(500, parseInt($("ris-n").value, 10) || 1)), tipo = $("ris-tipo").value, anni = +$("ris-anni").value;
    if (!tocchiNuovo) $("ris-nuovo").value = tipo === "fisso" ? 650 : 500;
    var nuovo = Math.max(0, parseInt($("ris-nuovo").value, 10) || 0), sel = $("ris-pacc").value.split(":"), p = paccDi(sel[0], sel[1]);
    var a = ADEME[tipo], risp = n * (nuovo - p[2]);
    $("ris-anni-v").textContent = anni + (anni === 1 ? " anno" : " anni");
    $("ris-euro").textContent = euro(Math.max(0, risp));
    $("ris-co2").textContent = numIt(n * anni * a.co2) + " kg";
    $("ris-mat").textContent = numIt(n * anni * a.mat) + " kg";
    $("ris-raee").textContent = numIt(n * anni * a.raee, 1) + " kg";
    testoRis = "Rigenerazione di " + n + " " + (tipo === "fisso" ? "PC fissi" : "portatili") + " per " + anni + " " + (anni === 1 ? "anno" : "anni") + " di utilizzo in più:\n" +
      "- risparmio stimato: " + $("ris-euro").textContent + " rispetto all'acquisto di computer nuovi da " + euro(nuovo) + "\n" +
      "- CO2 equivalente evitata: circa " + $("ris-co2").textContent + "\n- materie prime non estratte: circa " + $("ris-mat").textContent + "\n- rifiuti elettronici evitati: circa " + $("ris-raee").textContent + "\n" +
      "Fonte dei fattori: ADEME (2022), studio sull'impatto ambientale dei computer ricondizionati. Rigenerazione a cura di Danilo D'Auria, danilodauria.github.io\n";
  }
  impostaPaccRis("linux:seconda");
  ["ris-n", "ris-tipo", "ris-pacc", "ris-anni"].forEach(function (id) { $(id).addEventListener("input", calcolaRis); $(id).addEventListener("change", calcolaRis); });
  $("ris-nuovo").addEventListener("input", function () { tocchiNuovo = true; calcolaRis(); });
  $("ris-copia").addEventListener("click", function () { copiaTesto(testoRis, $("ris-esito")); conta("risparmio-copiato"); });
  $("ris-prev").addEventListener("click", function () { var sel = $("ris-pacc").value.split(":"); righe = [{ sist: sel[0], pk: sel[1], n: Math.max(1, parseInt($("ris-n").value, 10) || 1) }]; disegnaPrev(); apriCalc("prev"); });
  calcolaRis();

  /* ---- Aggiungi al calendario (.ics): bandi e offerte, con promemoria ---- */
  function due(n) { return (n < 10 ? "0" : "") + n; }
  function icsGiorno(d) { return d.getFullYear() + due(d.getMonth() + 1) + due(d.getDate()); }
  function icsTesto(t) { return String(t).replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n"); }
  function piega(riga) { var out = [], r = riga; while (r.length > 72) { out.push(r.slice(0, 72)); r = " " + r.slice(72); } out.push(r); return out.join("\r\n"); }
  function vevento(uid, titolo, dal, al, descr, url, avviso) {
    var ora = new Date(), stamp = ora.getUTCFullYear() + due(ora.getUTCMonth() + 1) + due(ora.getUTCDate()) + "T" + due(ora.getUTCHours()) + due(ora.getUTCMinutes()) + "00Z";
    var fine = new Date(al.getFullYear(), al.getMonth(), al.getDate() + 1);
    return ["BEGIN:VEVENT", "UID:" + uid + "@danilodauria.github.io", "DTSTAMP:" + stamp, "DTSTART;VALUE=DATE:" + icsGiorno(dal), "DTEND;VALUE=DATE:" + icsGiorno(fine),
      "SUMMARY:" + icsTesto(titolo), "DESCRIPTION:" + icsTesto(descr), url ? "URL:" + url : "", "TRANSP:TRANSPARENT",
      "BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:" + icsTesto(titolo), "TRIGGER:-P" + avviso + "D", "END:VALARM", "END:VEVENT"].filter(Boolean).map(piega).join("\r\n");
  }
  function scaricaIcs(nome, eventi) {
    if (!eventi.length) return false;
    var testo = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Danilo D'Auria//Tecnologia Gentile//IT", "CALSCALE:GREGORIAN", "METHOD:PUBLISH"].join("\r\n") + "\r\n" + eventi.join("\r\n") + "\r\nEND:VCALENDAR\r\n";
    var a = document.createElement("a");
    if (/iPhone|iPad|iPod/.test(navigator.userAgent)) a.href = "data:text/calendar;charset=utf-8," + encodeURIComponent(testo);
    else { try { a.href = URL.createObjectURL(new Blob([testo], { type: "text/calendar;charset=utf-8" })); } catch (e) { a.href = "data:text/calendar;charset=utf-8," + encodeURIComponent(testo); } }
    a.download = nome + ".ics"; document.body.appendChild(a); a.click(); setTimeout(function () { a.remove(); }, 1000);
    conta("calendario-" + nome); return true;
  }
  var SITO = "https://danilodauria.github.io/";
  function evBando(b) {
    var d = giorno(b.scadenza);
    return vevento("bando-" + b.id, "Scadenza bando: " + b.titolo, d, d, b.ente + ". " + b.cosa + (b.nota_scadenza ? " (" + b.nota_scadenza + ")" : "") + "\nFonte: " + b.fonte + "\nVerificate sempre la data sul sito ufficiale.", b.fonte, 7);
  }
  function evOfferta(ev) {
    var o0 = oggi(), q = quando(ev, o0); if (!q || q.sempre) return null;
    var dal = q.dal, al = q.al, tit = ev.titolo;
    if ((q.al - q.dal) / 864e5 > 31) { if (q.dal > o0) { al = dal; tit = "Inizia: " + tit; } else { dal = al; tit = "Ultimo giorno: " + tit; } }
    return vevento("offerta-" + ev.id + "-" + q.dal.getFullYear(), tit + (ev.stimato ? " (data stimata)" : ""), dal, al, ev.testo + (ev.consiglio ? "\nIl consiglio di Danilo: " + ev.consiglio : ""), SITO + "#offerte", ev.scadenza ? 30 : 1);
  }
  document.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target.closest("[data-ics-bando],[data-ics-ev]") : null;
    if (!t) return;
    if (t.hasAttribute("data-ics-bando")) { var id = t.getAttribute("data-ics-bando"); dati.bandi.forEach(function (b) { if (b.id === id && b.scadenza) scaricaIcs("bando-" + id, [evBando(b)]); }); }
    else { var ide = t.getAttribute("data-ics-ev"); off.eventi.forEach(function (ev) { if (ev.id === ide) { var x = evOfferta(ev); if (x) scaricaIcs("offerta-" + ide, [x]); } }); }
  });
  $("cal-bandi").addEventListener("click", function () {
    var o0 = oggi(), ev = dati.bandi.filter(function (b) { return b.scadenza && giorno(b.scadenza) >= o0; }).map(evBando);
    if (!scaricaIcs("scadenze-bandi", ev)) $("stato-testo").textContent = "Nessuna scadenza aperta da aggiungere.";
  });
  $("cal-offerte").addEventListener("click", function () { scaricaIcs("calendario-offerte", off.eventi.map(evOfferta).filter(Boolean)); });

  /* ---- Sito installabile come app, che funziona anche senza Internet ---- */
  var sitoVero = /github\.io$|^localhost$|^127\.0\.0\.1$/.test(location.hostname);
  if (sitoVero && "serviceWorker" in navigator) { try {
    navigator.serviceWorker.register("sw.js").then(function () {
      navigator.serviceWorker.ready.then(function (reg) {
        /* La copia offline si prepara dopo il caricamento, quando la pagina ha gia' tutto: cosi' non si rubano banda e tempo alla prima schermata. */
        var chiedi = function () { if (reg.active) reg.active.postMessage({ tipo: "precache" }); };
        var quando = function () {
          if ("requestIdleCallback" in window) { requestIdleCallback(chiedi, { timeout: 3000 }); } else { setTimeout(chiedi, 1500); }
        };
        if (document.readyState === "complete") { quando(); } else { window.addEventListener("load", quando); }
      });
    }).catch(function () {});
  } catch (e) {} }
  var richiestaInstalla = null;
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); richiestaInstalla = e; $("installa").hidden = false; });
  $("installa").addEventListener("click", function () {
    if (!richiestaInstalla) return;
    richiestaInstalla.prompt(); richiestaInstalla.userChoice.then(function (c) { if (c && c.outcome === "accepted") { $("installa").hidden = true; conta("app-installata"); } richiestaInstalla = null; });
  });
  window.addEventListener("appinstalled", function () { $("installa").hidden = true; });

  /* ---- Prima e dopo: casi reali (casi.json), la sezione compare dal primo caso ---- */
  function disegnaCasi(j) {
    var c = (j && j.casi) || []; if (!c.length) { $("casi").hidden = true; return; }
    c = c.slice().sort(function (a, b) { return (b.data || "").localeCompare(a.data || ""); });
    $("lista-casi").innerHTML = c.map(function (k) {
      var pa = k.prima && k.prima.avvio, da = k.dopo && k.dopo.avvio, mx = Math.max(pa || 0, da || 0) || 1;
      var av = pa && da ? '<div class="avvio"><div class="prima"><span>Prima</span><span class="barra-av" style="width:' + Math.round(pa / mx * 100) + '%"></span><b>' + pa + ' s</b></div>' +
        '<div class="dopo"><span>Dopo</span><span class="barra-av" style="width:' + Math.max(4, Math.round(da / mx * 100)) + '%"></span><b>' + da + " s</b></div></div>" : "";
      return '<article class="caso"><h3>' + esc(k.titolo) + '</h3><p class="chi">' + esc([k.chi, k.dove, k.data ? data(k.data) : ""].filter(Boolean).join(" · ")) + "</p>" +
        (k.dispositivo ? "<p>" + esc(k.dispositivo) + (k.prima && k.prima.sistema ? " · prima " + esc(k.prima.sistema) : "") + (k.dopo && k.dopo.sistema ? " · dopo " + esc(k.dopo.sistema) : "") + "</p>" : "") + av +
        (k.lavori && k.lavori.length ? "<ul>" + k.lavori.map(function (l) { return "<li>" + esc(l) + "</li>"; }).join("") + "</ul>" : "") +
        (k.costo ? '<p class="costo-caso">' + esc(k.servizio || "Costo") + ": " + esc(k.costo) + "</p>" : "") +
        (k.frase ? '<p class="frase">«' + esc(k.frase) + "»</p>" : "") + "</article>";
    }).join("");
    $("casi").hidden = false;
  }
  try { fetch("casi.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(disegnaCasi).catch(function () {}); } catch (e) {}

  /* ---- Statistiche senza cookie (GoatCounter). Si attiva scrivendo qui il codice scelto all'iscrizione gratuita. ---- */
  var STATISTICHE = "danilodauria";
  if (STATISTICHE && /github\.io$/.test(location.hostname) && navigator.doNotTrack !== "1") {
    var gc = document.createElement("script"); gc.async = true; gc.src = "https://gc.zgo.at/count.js";
    gc.setAttribute("data-goatcounter", "https://" + STATISTICHE + ".goatcounter.com/count"); document.head.appendChild(gc);
  }

  /* ---- Il sito in sei lingue: traduce i testi della pagina, anche quelli disegnati dopo ---- */
  (function () {
    var SIGLE = ["it", "en", "fr", "es", "de", "ro"];
    var MESI_L = {
      en: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
      fr: ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
      es: ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
      de: ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"],
      ro: ["ianuarie", "februarie", "martie", "aprilie", "mai", "iunie", "iulie", "august", "septembrie", "octombrie", "noiembrie", "decembrie"] };
    var RE = /(\d{1,2}) (gennaio|febbraio|marzo|aprile|maggio|giugno|luglio|agosto|settembre|ottobre|novembre|dicembre)(?: (\d{4}))?|\d+(?:[.,]\d+)*/g;
    var DIZ = {}, lingua = "it", orig = new WeakMap(), messo = new WeakMap(), attrOrig = new WeakMap(), titoloOrig = document.title, osserva = null;
    function chiave(t) {
      var d = [], n = [];
      var k = t.replace(/\s+/g, " ").trim().replace(RE, function (m, g, me, a) {
        if (me) { d.push([+g, MESI.indexOf(me), a || ""]); return "{d" + (d.length - 1) + "}"; }
        n.push(m); return "{n" + (n.length - 1) + "}";
      });
      return { k: k, d: d, n: n };
    }
    function numero(x) { return lingua === "en" ? x.replace(/[.,]/g, function (c) { return c === "." ? "," : "."; }) : x; }
    function dataL(d) {
      var m = MESI_L[lingua][d[1]], a = d[2];
      if (lingua === "en") return m + " " + d[0] + (a ? ", " + a : "");
      if (lingua === "es") return d[0] + " de " + m + (a ? " de " + a : "");
      if (lingua === "de") return d[0] + ". " + m + (a ? " " + a : "");
      return d[0] + " " + m + (a ? " " + a : "");
    }
    function traduci(testo) {
      var core = testo.replace(/\s+/g, " ").trim();
      if (!core || !/[A-Za-zÀ-ÿ]/.test(core)) return null;
      var c = chiave(core), t = DIZ[c.k];
      if (t == null || t === "") return null;
      return t.replace(/\{([dn])(\d+)\}/g, function (m, tipo, i) { i = +i; return tipo === "n" ? (c.n[i] != null ? numero(c.n[i]) : m) : (c.d[i] ? dataL(c.d[i]) : m); });
    }
    function escluso(el) { return !el || (el.closest && el.closest("script,style,noscript,.notranslate,[translate='no'],textarea,.email,title")); }
    function nodo(n) {
      var o = orig.get(n);
      if (o === undefined || messo.get(n) !== n.nodeValue) { o = n.nodeValue; orig.set(n, o); }
      var v = o;
      if (lingua !== "it") { var t = traduci(o); if (t != null) { if (/['’]\s*$/.test(o) && !/['’]$/.test(t)) t += " "; v = (o.match(/^\s*/)[0]) + t + (o.match(/\s*$/)[0]); } }
      if (n.nodeValue !== v) n.nodeValue = v;
      messo.set(n, v);
    }
    var ATTR = ["title", "aria-label", "placeholder", "alt"];
    function attributi(el) {
      if (escluso(el)) return;
      var o = attrOrig.get(el);
      if (!o) { o = {}; ATTR.forEach(function (a) { if (el.hasAttribute(a)) o[a] = el.getAttribute(a); }); attrOrig.set(el, o); }
      Object.keys(o).forEach(function (a) { var t = lingua === "it" ? null : traduci(o[a]); el.setAttribute(a, t == null ? o[a] : t); });
    }
    function percorri(radice) {
      if (radice.nodeType === 3) { if (!escluso(radice.parentNode)) nodo(radice); return; }
      if (radice.nodeType !== 1 || escluso(radice)) return;
      var w = document.createTreeWalker(radice, NodeFilter.SHOW_TEXT, { acceptNode: function (n) { return escluso(n.parentNode) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT; } }), n;
      var lista = []; while ((n = w.nextNode())) lista.push(n);
      lista.forEach(nodo);
      if (radice.matches && radice.matches("[title],[aria-label],[placeholder],[alt]")) attributi(radice);
      radice.querySelectorAll("[title],[aria-label],[placeholder],[alt]").forEach(attributi);
    }
    function avviaOsservatore() {
      if (osserva || !window.MutationObserver) return;
      osserva = new MutationObserver(function (lista) {
        lista.forEach(function (m) {
          if (m.type === "characterData") { if (messo.get(m.target) !== m.target.nodeValue && !escluso(m.target.parentNode)) nodo(m.target); }
          else m.addedNodes.forEach(percorri);
        });
      });
      osserva.observe(document.body, { childList: true, subtree: true, characterData: true });
    }
    function applica() {
      document.documentElement.lang = lingua;
      try { document.dispatchEvent(new CustomEvent("lingua", { detail: lingua })); } catch (e) {}
      percorri(document.body);
      var t = lingua === "it" ? null : traduci(titoloOrig); document.title = t || titoloOrig;
      $("lingua-sigla").textContent = lingua.toUpperCase();
      document.querySelectorAll("#menu-lingue [data-l]").forEach(function (b) { b.setAttribute("aria-current", String(b.getAttribute("data-l") === lingua)); });
      if (lingua !== "it") avviaOsservatore();
    }
    function carica(l, poi) {
      if (l === "it") { DIZ = {}; return poi(true); }
      var fatto = false;
      function prova(url, altrimenti) {
        try {
          fetch(url, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) { if (fatto) return; fatto = true; DIZ = j || {}; poi(true); })
            .catch(function () { if (altrimenti) altrimenti(); else poi(false); });
        } catch (e) { if (altrimenti) altrimenti(); else poi(false); }
      }
      prova("i18n/" + l + ".json", function () { prova("https://raw.githubusercontent.com/danilodauria/danilodauria.github.io/main/i18n/" + l + ".json"); });
    }
    function scegli(l, salva) {
      if (SIGLE.indexOf(l) === -1) l = "it";
      carica(l, function (ok) {
        lingua = ok ? l : "it"; applica();
        if (salva) { try { localStorage.setItem("dd-lingua", lingua); } catch (e) {} conta("lingua-" + lingua); }
      });
    }
    (function () {
      var bm = $("btn-menu"), ms = $("menu-sezioni");
      function chiudiMenu(fuoco) { if (ms.hidden) return; ms.hidden = true; bm.setAttribute("aria-expanded", "false"); if (fuoco) bm.focus(); }
      bm.addEventListener("click", function (e) {
        e.stopPropagation(); var su = ms.hidden; ms.hidden = !su; bm.setAttribute("aria-expanded", String(su));
        if (su) { var l = $("menu-lingue"); if (!l.hidden) { l.hidden = true; $("btn-lingua").setAttribute("aria-expanded", "false"); } ms.querySelector("a").focus(); }
      });
      ms.addEventListener("click", function (e) { if (e.target.closest("a")) chiudiMenu(false); });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape") chiudiMenu(true); });
      document.addEventListener("click", function (e) { if (!e.target.closest("#menu-sezioni") && !e.target.closest("#btn-menu")) chiudiMenu(false); });
      window.addEventListener("resize", function () { if (window.innerWidth > 760) chiudiMenu(false); });
    })();
    var menu = $("menu-lingue"), btn = $("btn-lingua");
    function chiudi() { menu.hidden = true; btn.setAttribute("aria-expanded", "false"); }
    btn.addEventListener("click", function (e) { e.stopPropagation(); var su = menu.hidden; var ms = $("menu-sezioni"); if (!ms.hidden) { ms.hidden = true; $("btn-menu").setAttribute("aria-expanded", "false"); } menu.hidden = !su; btn.setAttribute("aria-expanded", String(su)); if (su) { var c = menu.querySelector('[aria-current="true"]') || menu.querySelector("button"); c.focus(); } });
    menu.addEventListener("click", function (e) { var b = e.target.closest("[data-l]"); if (!b) return; chiudi(); btn.focus(); scegli(b.getAttribute("data-l"), true); });
    menu.addEventListener("keydown", function (e) {
      var v = Array.prototype.slice.call(menu.querySelectorAll("button")), i = v.indexOf(document.activeElement);
      if (e.key === "ArrowDown") { e.preventDefault(); v[(i + 1) % v.length].focus(); }
      else if (e.key === "ArrowUp") { e.preventDefault(); v[(i - 1 + v.length) % v.length].focus(); }
      else if (e.key === "Escape") { chiudi(); btn.focus(); }
    });
    document.addEventListener("click", function (e) { if (!menu.hidden && !e.target.closest(".lingua")) chiudi(); });
    document.querySelectorAll("#menu-lingue [data-l]").forEach(function (b) { b.setAttribute("aria-current", String(b.getAttribute("data-l") === "it")); });
    window.__i18n = { chiave: function (t) { return chiave(t).k; }, scegli: scegli, attuale: function () { return lingua; } };
    var iniziale = null, q = /[?&]lang=([a-z]{2})/.exec(location.search);
    if (q) iniziale = q[1];
    if (!iniziale) { try { iniziale = localStorage.getItem("dd-lingua"); } catch (e) {} }
    if (iniziale && iniziale !== "it") scegli(iniziale, false);
    /* L'invito in lingua e' gia' nel documento, messo dallo script subito dopo </header>: qui si collegano i pulsanti. */
    var barInvito = document.querySelector(".invito-lingua"), propostaInvito = window.__invitoLingua;
    if (barInvito && propostaInvito) {
      barInvito.querySelector("[data-si]").addEventListener("click", function () { barInvito.remove(); scegli(propostaInvito, true); });
      barInvito.querySelector("[data-no]").addEventListener("click", function () { barInvito.remove(); try { localStorage.setItem("dd-lingua", "it"); } catch (e) {} });
    }
  })();

  /* ---- Guide nella lingua scelta ---- */
  function guideLingua(l) {
    document.querySelectorAll("[data-guida]").forEach(function (a) { var id = a.getAttribute("data-guida"); a.setAttribute("href", l && l !== "it" ? "guide/" + l + "/" + id + ".html" : "guide/" + id + ".html"); });
    document.querySelectorAll("[data-guida-pdf]").forEach(function (a) { var id = a.getAttribute("data-guida-pdf"); a.setAttribute("href", l && l !== "it" ? "pdf/guide/" + l + "/" + id + ".pdf" : "pdf/guide/" + id + ".pdf"); });
  }
  document.addEventListener("lingua", function (e) { guideLingua(e.detail); disegnaGiorni(); });
  guideLingua(lingNow());

  /* ---- Numero di pagine del profilo in PDF: lo scrive il robot in pdf/info.json ---- */
  try {
    fetch("pdf/info.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (j && j.profilo) { var el = $("pdf-pagine"); el.textContent = j.profilo + " pagine A4, si aggiorna da solo quando cambia il sito.";
        document.querySelectorAll(".btn-pdf").forEach(function (b) { b.title = "Profilo completo in PDF, " + j.profilo + " pagine A4"; }); }
    }).catch(function () {});
  } catch (e) {}

  /* ---- Prenotazione del check-up: giorni e fasce da prenota.json, la richiesta parte per email ---- */
  var PREN = { giorni_settimana: [1, 2, 3, 4, 5, 6], preavviso: 1, quanti: 12,
    fasce: [["mattina", "Mattina", "9–13"], ["pomeriggio", "Pomeriggio", "14–18"], ["sera", "Sera", "18–20"]],
    dove: [["domicilio", "A domicilio"], ["remoto", "In videochiamata"], ["concordare", "Da concordare"]],
    chiusure: ["01-01", "01-06", "04-25", "05-01", "06-02", "08-15", "11-01", "12-08", "12-25", "12-26"] };
  var scelte = { dove: "domicilio", giorni: [], fasce: [] };
  function lingNow() { try { return window.__i18n ? window.__i18n.attuale() : "it"; } catch (e) { return "it"; } }
  function chip(lista, attr, multipla, sel) {
    return lista.map(function (x) {
      var su = multipla ? sel.indexOf(x[0]) !== -1 : sel === x[0];
      return '<button type="button" data-' + attr + '="' + esc(x[0]) + '" ' + (multipla ? 'aria-pressed="' + su + '"' : 'role="radio" aria-checked="' + su + '"') + ">" + esc(x[1]) + (x[2] ? " <small>" + esc(x[2]) + "</small>" : "") + "</button>";
    }).join("");
  }
  function iso(d) { return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function disegnaGiorni() {
    var out = [], d = piu(oggi(), PREN.preavviso), fmt;
    try { fmt = new Intl.DateTimeFormat(lingNow(), { weekday: "short", day: "numeric", month: "short" }); } catch (e) { fmt = null; }
    for (var n = 0; out.length < PREN.quanti && n < 60; n++, d = piu(d, 1)) {
      if (PREN.giorni_settimana.indexOf(d.getDay()) === -1 || PREN.chiusure.indexOf(iso(d).slice(5)) !== -1 || PREN.chiusure.indexOf(iso(d)) !== -1) continue;
      out.push([iso(d), fmt ? fmt.format(d) : gma(d)]);
    }
    scelte.giorni = scelte.giorni.filter(function (g) { return out.some(function (x) { return x[0] === g; }); });
    $("pr-giorni").innerHTML = chip(out, "giorno", true, scelte.giorni);
    riepPren();
  }
  function disegnaPren() {
    $("pr-dove").innerHTML = chip(PREN.dove, "dove", false, scelte.dove);
    $("pr-fasce").innerHTML = chip(PREN.fasce, "fascia", true, scelte.fasce);
    disegnaGiorni();
  }
  function etich(lista, k) { for (var i = 0; i < lista.length; i++) if (lista[i][0] === k) return lista[i][1] + (lista[i][2] ? " (" + lista[i][2] + ")" : ""); return k; }
  var testoPren = "";
  function riepPren() {
    var giorni = scelte.giorni.map(function (g) { return gma(giorno(g), true); });
    var voci = [["Per", $("pr-cosa").value], ["Dove", etich(PREN.dove, scelte.dove)], ["Giorni", giorni.join(", ") || "da concordare"],
      ["Fascia", scelte.fasce.map(function (f) { return etich(PREN.fasce, f); }).join(", ") || "da concordare"]];
    if ($("pr-nome").value.trim()) voci.unshift(["Nome", $("pr-nome").value.trim()]);
    if ($("pr-zona").value.trim()) voci.push(["Zona", $("pr-zona").value.trim()]);
    $("pr-riep").innerHTML = voci.map(function (v) { return "<dt>" + esc(v[0]) + "</dt><dd>" + esc(v[1]) + "</dd>"; }).join("");
    testoPren = "Buongiorno Danilo,\nvorrei prenotare il check-up gratuito.\n\n" + voci.map(function (v) { return v[0] + ": " + v[1]; }).join("\n") +
      ($("pr-note").value.trim() ? "\n\nNote:\n" + $("pr-note").value.trim() : "") + "\n\nAttendo la vostra conferma. Grazie,\n" + ($("pr-nome").value.trim() || "");
    $("pr-invia").href = posta("Prenotazione check-up gratuito", testoPren);
  }
  document.querySelector(".prenota").addEventListener("click", function (e) {
    var b = e.target.closest("button"); if (!b) return;
    if (b.hasAttribute("data-dove")) { scelte.dove = b.getAttribute("data-dove"); $("pr-dove").innerHTML = chip(PREN.dove, "dove", false, scelte.dove); }
    else if (b.hasAttribute("data-giorno")) {
      var g = b.getAttribute("data-giorno"), i = scelte.giorni.indexOf(g);
      if (i !== -1) scelte.giorni.splice(i, 1); else { if (scelte.giorni.length >= 3) scelte.giorni.shift(); scelte.giorni.push(g); }
      scelte.giorni.sort(); disegnaGiorni(); return;
    } else if (b.hasAttribute("data-fascia")) {
      var f = b.getAttribute("data-fascia"), j = scelte.fasce.indexOf(f);
      if (j !== -1) scelte.fasce.splice(j, 1); else scelte.fasce.push(f);
      $("pr-fasce").innerHTML = chip(PREN.fasce, "fascia", true, scelte.fasce);
    } else return;
    riepPren();
  });
  ["pr-cosa", "pr-nome", "pr-zona", "pr-note"].forEach(function (id) { $(id).addEventListener("input", riepPren); $(id).addEventListener("change", riepPren); });
  $("pr-invia").addEventListener("click", function () { conta("prenotazione-email"); });
  $("pr-copia").addEventListener("click", function () { copiaTesto(testoPren, $("pr-esito")); conta("prenotazione-copiata"); });
  function prenotaDa(cosa, note) {
    $("pr-cosa").value = cosa; $("pr-note").value = note; riepPren();
    $("prenota").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  disegnaPren();
  try {
    fetch("prenota.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j) return; ["giorni_settimana", "preavviso", "quanti", "fasce", "dove", "chiusure"].forEach(function (k) { if (j[k]) PREN[k] = j[k]; });
      if (PREN.dove.every(function (x) { return x[0] !== scelte.dove; })) scelte.dove = PREN.dove[0][0];
      disegnaPren();
    }).catch(function () {});
  } catch (e) {}

  /* ---- Prezzi delle lezioni individuali: si cambiano in lezioni.json, senza toccare la pagina ---- */
  try {
    fetch("lezioni.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j) return;
      if (j.pacchetto_5) j.pacchetto_ora = Math.round(j.pacchetto_5 / 5 * 100) / 100;
      document.querySelectorAll("[data-lez]").forEach(function (el) { var v = j[el.getAttribute("data-lez")]; if (typeof v === "number") el.textContent = String(v).replace(".", ","); });
    }).catch(function () {});
  } catch (e) {}

  /* ---- Novità (novita.json, la aggiorna il robot dei progetti) ---- */
  function disegnaNovita(j) {
    var v = (j && j.voci) || []; if (!v.length) return;
    var tutte = false;
    function lista() {
      var mostra = tutte ? v : v.slice(0, 5);
      $("nov-lista").innerHTML = mostra.map(function (x) {
        var t = esc(x.titolo), u = indirizzo(x.link);
        if (u) t = '<a href="' + esc(u) + '"' + (/^https?:/.test(u) ? ' target="_blank" rel="noopener"' : "") + ">" + t + "</a>";
        return '<li><span class="quando">' + data(x.data) + "</span><span><b" + (x.nome ? ' class="notranslate" translate="no"' : "") + ">" + t + '</b><span class="t">' + esc(x.testo || "") + "</span></span></li>";
      }).join("");
      $("nov-tutte").hidden = tutte || v.length <= 5;
    }
    $("nov-tutte").onclick = function () { tutte = true; lista(); };
    lista(); $("novita").hidden = false;
  }
  try { fetch("novita.json?v=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(disegnaNovita).catch(function () {}); } catch (e) {}

  /* ---- PDF: sul telefono si aprono nel lettore del sito, in una nuova scheda ---- */
  /* ---- Sito in casa: aperto dal GitHub di casa (http://localhost:8080 o dall'indirizzo del PC in rete)
     i collegamenti a danilodauria.github.io restano in casa, quelli a GitHub vanno al GitHub di casa (porta 3000),
     e quelli verso altri siti, se manca Internet, spiegano che serve la linea invece di dare una pagina d'errore. ---- */
  var IN_CASA = /^https?:$/.test(location.protocol) && !/(^|\.)github\.io$/i.test(location.hostname);
  if (IN_CASA) {
    var SITO_ONLINE = "https://danilodauria.github.io", GITHUB_CASA = location.protocol + "//" + location.hostname + ":3000";
    var reteFuori = navigator.onLine !== false;
    var inCasa = function (a) {
      if (a.hasAttribute("data-online")) return;
      var h = a.getAttribute("href") || "", n = "";
      if (h === SITO_ONLINE || h.indexOf(SITO_ONLINE + "/") === 0) n = h.slice(SITO_ONLINE.length) || "/";
      else if (/^https:\/\/github\.com\/danilodauria(\/|\?|$)/i.test(h)) n = GITHUB_CASA + h.slice("https://github.com".length);
      if (n) { a.setAttribute("data-online", h); a.setAttribute("href", n); if (!a.getAttribute("title")) a.setAttribute("title", "In casa: funziona anche senza Internet"); }
    };
    var tuttiInCasa = function (radice) { if (radice.querySelectorAll) radice.querySelectorAll("a[href]").forEach(inCasa); if (radice.matches && radice.matches("a[href]")) inCasa(radice); };
    tuttiInCasa(document);
    try { new MutationObserver(function (l) { l.forEach(function (m) { m.addedNodes.forEach(tuttiInCasa); }); }).observe(document.body, { childList: true, subtree: true }); } catch (e) {}
    /* c'è Internet fuori di casa? (navigator.onLine dice solo se c'è la rete di casa) */
    var provaRete = function () {
      var finito = false, t = setTimeout(function () { if (!finito) { finito = true; reteFuori = false; } }, 4000);
      try {
        fetch(SITO_ONLINE + "/manifest.webmanifest?r=" + Date.now(), { mode: "no-cors", cache: "no-store" })
          .then(function () { if (!finito) { finito = true; clearTimeout(t); reteFuori = true; } })
          .catch(function () { if (!finito) { finito = true; clearTimeout(t); reteFuori = false; } });
      } catch (e) { reteFuori = false; }
    };
    provaRete(); window.addEventListener("online", provaRete); window.addEventListener("offline", function () { reteFuori = false; });
    var avvisoRete = document.createElement("div");
    avvisoRete.className = "avviso-rete"; avvisoRete.setAttribute("role", "status"); avvisoRete.hidden = true;
    document.body.appendChild(avvisoRete);
    var chiudiAvviso = null;
    document.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("a[href]") : null; if (!a || reteFuori) return;
      var x; try { x = new URL(a.href, location.href); } catch (z) { return; }
      if (!/^https?:$/.test(x.protocol) || x.hostname === location.hostname) return;
      e.preventDefault(); e.stopPropagation();
      avvisoRete.innerHTML = "";
      var p = document.createElement("p"), dove = document.createElement("b");
      dove.className = "notranslate"; dove.setAttribute("translate", "no"); dove.textContent = x.hostname.replace(/^www\./, "");
      var spiega = document.createElement("span"); spiega.textContent = "Questo collegamento porta fuori dal sito e serve Internet. Tutto il resto del sito funziona anche così.";
      p.appendChild(dove); p.appendChild(document.createTextNode(" · ")); p.appendChild(spiega);
      var b = document.createElement("button"); b.type = "button"; b.className = "btn-testo"; b.textContent = "Copia l'indirizzo";
      b.onclick = function () { copiaTesto(x.href, p); };
      var c = document.createElement("button"); c.type = "button"; c.className = "btn-testo"; c.textContent = "Chiudi";
      c.onclick = function () { avvisoRete.hidden = true; };
      avvisoRete.appendChild(p); avvisoRete.appendChild(b); avvisoRete.appendChild(c); avvisoRete.hidden = false;
      clearTimeout(chiudiAvviso); chiudiAvviso = setTimeout(function () { avvisoRete.hidden = true; }, 12000);
      provaRete();
    }, true);
  }

  var telefono = /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent) || (window.matchMedia && matchMedia("(pointer: coarse)").matches);
  if (telefono) {
    document.querySelectorAll('a[href^="pdf/"][href$=".pdf"]').forEach(function (a) {
      a.setAttribute("href", "pdf/leggi.html#" + a.getAttribute("href").slice(4));
      a.setAttribute("target", "_blank"); a.setAttribute("rel", "noopener");
    });
    /* sul telefono e sul tablet ogni collegamento che porta fuori da questa pagina si apre in una nuova scheda (anche quelli disegnati dopo) */
    document.addEventListener("click", function (e) {
      var a = e.target.closest ? e.target.closest("a[href]") : null; if (!a) return;
      var h = a.getAttribute("href") || "";
      if (!h || h.charAt(0) === "#" || /^(mailto|tel|sms|javascript|data|blob):/i.test(h) || a.hasAttribute("download")) return;
      /* i siti dei progetti (danilodauria.github.io/progetto/) si aprono con la barra del sito in alto e il pulsante «Sito» per tornare */
      try {
        var x = new URL(a.href, location.href), primo = x.pathname.split("/")[1] || "";
        if (x.origin === location.origin && primo && !/^(guide|pdf|scheda|video|i18n|icone|strumenti|vista\.html|index\.html|torna\.js)$/.test(primo) && !/\.(pdf|deb|iso|zip|exe|msi|apk|mp4)$/i.test(x.pathname)) {
          var sez = a.closest("section[id]"); a.setAttribute("href", "vista.html?u=" + encodeURIComponent(x.href) + "&da=" + (sez ? sez.id : "progetti"));
        }
      } catch (z) {}
      a.setAttribute("target", "_blank"); a.setAttribute("rel", "noopener");
    }, true);
  }

  document.querySelectorAll(".mappa [data-vai]").forEach(function (g) {
    g.setAttribute("tabindex", "0"); g.setAttribute("role", "link");
    function vai() { var el = document.getElementById(g.getAttribute("data-vai")); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); }
    g.addEventListener("click", vai); g.addEventListener("keydown", function (ev) { if (ev.key === "Enter") vai(); });
  });

  /* ---- Cerca nel sito: pulsante nella barra, finestra con i risultati (Ctrl K) ---- */
  (function () {
    var btn = document.getElementById("btn-cerca"), fin = document.getElementById("ricerca"),
        campo = document.getElementById("ricerca-campo"), esiti = document.getElementById("ricerca-esiti"),
        aiuto = document.getElementById("ricerca-aiuto"), vuoto = document.getElementById("ricerca-vuoto"),
        x = document.getElementById("ricerca-chiudi");
    if (!btn || !fin || !campo || !esiti) return;
    var voci = [], opzioni = [], attivo = -1, prima = null, guide = {},
        testoVuoto = vuoto ? vuoto.firstChild : null;   // il nodo della pagina: se cambia lingua, cambia con lei

    function piano(s) {
      return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/\s+/g, " ").trim();
    }

    /* Il testo delle guide non sta nella pagina: si scarica alla prima apertura della ricerca,
       una volta sola, e da lì in poi resta in memoria (e nella copia offline del service worker). */
    function caricaGuide() {
      document.querySelectorAll("a[data-guida]").forEach(function (a) {
        var href = a.getAttribute("href");
        if (!href || href in guide) return;
        guide[href] = "";                      // segnato subito: non si chiede due volte
        fetch(href).then(function (r) { return r.ok ? r.text() : ""; }).then(function (html) {
          var doc = html ? new DOMParser().parseFromString(html, "text/html") : null;
          var corpo = doc ? doc.querySelector("main") : null;
          if (!corpo) return;
          corpo.querySelectorAll(".lingue, .piede").forEach(function (el) { el.remove(); });
          var testo = String(corpo.textContent || "").replace(/\s+/g, " ").trim();
          if (!testo) return;
          guide[href] = testo;
          raccogli();
          if (!fin.hidden) mostra(trova(campo.value), campo.value.trim());
        }).catch(function () {});
      });
    }

    function raccogli() {
      voci = [];
      var visti = {};
      function aggiungi(titolo, testo, vai) {
        titolo = String(titolo || "").replace(/\s+/g, " ").trim();
        if (titolo.length < 2) return;
        var k = titolo + "|" + vai;
        if (visti[k]) return;
        visti[k] = 1;
        testo = String(testo || "").replace(/\s+/g, " ").trim();
        voci.push({ titolo: titolo, testo: piano(testo).slice(0, 4000), originale: testo.slice(0, 4000), pezzo: testo.slice(0, 140), cerca: piano(titolo), vai: vai });
      }
      var main = document.querySelector("main") || document.body;
      main.querySelectorAll("[id]").forEach(function (el) {
        if (el.closest(".ricerca-finestra")) return;
        var t = el.querySelector("h1, h2, h3, h4");
        if (t) aggiungi(t.textContent, el.textContent, "#" + el.id);
      });
      main.querySelectorAll("a[data-guida], a[data-guida-pdf], a[href^='pdf/']").forEach(function (a) {
        var href = a.getAttribute("href");
        if (!href) return;
        var scheda = a.closest("article, li, .guida, .corsia, div");
        var testa = scheda ? scheda.querySelector("h2, h3, h4") : null;
        var etichetta = (a.textContent || "").replace(/\s+/g, " ").trim() || a.getAttribute("title") || "";
        var titolo = testa ? testa.textContent : etichetta;
        if (testa && /\.pdf$/i.test(href)) titolo += " · PDF";
        aggiungi(titolo, etichetta + " " + (scheda ? scheda.textContent : ""), href);
      });
      /* Bandi e offerte: si prendono dai dati della pagina, così si trovano anche quelli
         che un filtro tiene nascosti e i chiusi nell'archivio. */
      function aggiungiBando(b, dove) {
        if (!b || !b.titolo) return;
        aggiungi(b.titolo, [b.ente, b.cosa, b.importo ? "Importo: " + b.importo : "", b.nota_scadenza || ""].join(" "), dove);
      }
      if (typeof dati !== "undefined" && dati && dati.bandi) {
        dati.bandi.forEach(function (b) { aggiungiBando(b, "#bandi"); });
      }
      if (typeof ARCHIVIO_SALVATI !== "undefined" && ARCHIVIO_SALVATI && ARCHIVIO_SALVATI.bandi) {
        ARCHIVIO_SALVATI.bandi.forEach(function (b) { aggiungiBando(b, "#bandi-conclusi"); });
      }
      if (typeof off !== "undefined" && off) {
        (off.eventi || []).forEach(function (e) {
          if (!e || !e.titolo) return;
          aggiungi(e.titolo, [e.testo, e.consiglio || ""].join(" "), "#offerte");
        });
        (off.cerca || []).forEach(function (p) {
          if (!p || !p.nome) return;
          aggiungi(p.nome, p.listino || "", "#offerte");
        });
      }
      Object.keys(guide).forEach(function (href) {
        var corpo = guide[href];
        if (!corpo) return;
        var voce = null;
        voci.forEach(function (v) { if (v.vai === href) voce = v; });
        if (voce) {
          voce.testo = (voce.testo + " " + piano(corpo)).slice(0, 4000);
          voce.originale = (voce.originale + " " + corpo).slice(0, 4000);
        } else aggiungi(href, corpo, href);
      });
      caricaGuide();
    }

    function conta(dove, ago) { return dove.split(ago).length - 1; }

    function trova(q) {
      var pezzi = piano(q).split(" ").filter(function (w) { return w.length > 1 || /[0-9]/.test(w); });
      if (!pezzi.length) return null;
      var out = [];
      voci.forEach(function (v) {
        var punti = 0;
        var ok = pezzi.every(function (w) {
          var nelTitolo = conta(v.cerca, w), nelTesto = conta(v.testo, w);
          if (!nelTitolo && !nelTesto) return false;
          punti += nelTitolo * 9 + Math.min(nelTesto, 4) * 2;
          return true;
        });
        if (ok) out.push({ v: v, punti: punti });
      });
      out.sort(function (a, b) { return b.punti - a.punti; });
      return out.slice(0, 8);
    }

    function conEvidenza(b, titolo, q) {
      var ago = String(q || "").trim(), i = ago ? titolo.toLowerCase().indexOf(ago.toLowerCase()) : -1;
      if (i === -1) { b.textContent = titolo; return; }
      b.appendChild(document.createTextNode(titolo.slice(0, i)));
      var m = document.createElement("mark");
      m.textContent = titolo.slice(i, i + ago.length);
      b.appendChild(m);
      b.appendChild(document.createTextNode(titolo.slice(i + ago.length)));
    }

    /* Il pezzo sotto il titolo: il testo attorno alla parola cercata, non l'inizio della scheda.
       Vale anche per il corpo delle guide, che si aggiunge a voce.testo e voce.originale. */
    function estratto(v, q) {
      var orig = v.originale || "",
          parole = piano(q).split(" ").filter(function (w) { return w.length > 1 || /[0-9]/.test(w); });
      var pos = -1, lunga = 0;
      parole.forEach(function (w) {
        var p = v.testo.indexOf(w);
        if (p !== -1 && (!lunga || w.length > lunga)) { pos = p; lunga = w.length; }
      });
      if (pos === -1) return (v.pezzo || "") + (v.pezzo && v.pezzo.length >= 140 ? "…" : "");
      var inizio = Math.max(0, pos - 60), fine = Math.min(orig.length, pos + lunga + 80);
      var pezzo = orig.slice(inizio, fine).trim();
      return (inizio > 0 ? "…" : "") + pezzo + (fine < orig.length ? "…" : "");
    }

    /* Quando non si trova niente: le voci più vicine alla parola scritta, invece del solo
       «Nessun risultato». Si confrontano parole intere a una o due lettere di distanza
       («bitwardn» trova «Bitwarden»), non lettere sparse: «zzzqqq» non trova niente. */
    function distanza(a, b, tetto) {
      if (Math.abs(a.length - b.length) > tetto) return tetto + 1;
      var prec = [], cur, i, j;
      for (j = 0; j <= b.length; j++) prec[j] = j;
      for (i = 1; i <= a.length; i++) {
        cur = [i];
        for (j = 1; j <= b.length; j++) {
          cur[j] = Math.min(prec[j] + 1, cur[j - 1] + 1, prec[j - 1] + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1));
        }
        prec = cur;
      }
      return prec[b.length];
    }

    function vicina(parola, parole) {
      var tetto = parola.length > 5 ? 2 : 1;
      for (var i = 0; i < parole.length; i++) {
        var p = parole[i];
        if (!p) continue;
        if (p === parola) return true;
        if (distanza(parola, p, tetto) <= tetto) return true;
      }
      return false;
    }

    function simili(q) {
      var parole = piano(q).split(/[^a-z0-9]+/).filter(function (w) { return w.length >= 3; }), out = [];
      if (!parole.length) return out;
      voci.forEach(function (v) {
        if (!v.parole) v.parole = v.testo.split(/[^a-z0-9]+/).filter(Boolean);
        if (!v.titoloParole) v.titoloParole = v.cerca.split(/[^a-z0-9]+/).filter(Boolean);
        var punti = 0, nelTitolo = false;
        parole.forEach(function (w) {
          if (vicina(w, v.titoloParole)) { punti += 30; nelTitolo = true; }
          else if (vicina(w, v.parole)) punti += 6;
        });
        if (punti >= 6) out.push({ v: v, punti: punti, titolo: nelTitolo ? 1 : 0 });
      });
      out.sort(function (a, b) { return (b.titolo - a.titolo) || (b.punti - a.punti); });
      return out.slice(0, 3);
    }

    function mostra(lista, q) {
      esiti.textContent = ""; opzioni = []; attivo = -1;
      campo.removeAttribute("aria-activedescendant");
      if (lista === null) { esiti.hidden = true; aiuto.hidden = false; vuoto.hidden = true; campo.setAttribute("aria-expanded", "false"); return; }
      aiuto.hidden = true;
      vuoto.textContent = "";
      if (!lista.length) {
        var proposte = simili(q);
        esiti.hidden = true; vuoto.hidden = false;
        campo.setAttribute("aria-expanded", "false");   // la lista è vuota: niente da annunciare come elenco
        if (!proposte.length) { if (testoVuoto) vuoto.appendChild(testoVuoto); return; }
        vuoto.appendChild(document.createTextNode("Forse cercavi: "));
        proposte.forEach(function (r) {
          var b = document.createElement("button");
          b.type = "button"; b.className = "suggerimento";
          b.textContent = r.v.titolo;
          b.addEventListener("click", function () { vaiA(r.v); });
          vuoto.appendChild(b);
        });
        return;
      }
      esiti.hidden = false; vuoto.hidden = true;
      campo.setAttribute("aria-expanded", "true");
      lista.forEach(function (r, i) {
        var b = document.createElement("button");
        b.type = "button"; b.id = "ricerca-esito-" + i;
        b.setAttribute("role", "option"); b.setAttribute("aria-selected", "false");
        var t = document.createElement("b");
        conEvidenza(t, r.v.titolo, q);
        b.appendChild(t);
        var pezzo = estratto(r.v, q);
        if (pezzo && pezzo !== r.v.titolo) {
          var s = document.createElement("small");
          s.textContent = pezzo;
          b.appendChild(s);
        }
        b.addEventListener("click", function () { vaiA(r.v); });
        esiti.appendChild(b); opzioni.push(b);
      });
    }

    function attiva(i) {
      if (!opzioni.length) return;
      attivo = (i + opzioni.length) % opzioni.length;
      opzioni.forEach(function (b, j) { b.setAttribute("aria-selected", String(j === attivo)); });
      campo.setAttribute("aria-activedescendant", opzioni[attivo].id);
      opzioni[attivo].scrollIntoView({ block: "nearest" });
    }

    function vaiA(voce) {
      chiudi(false);
      if (voce.vai.charAt(0) === "#") {
        var el = document.getElementById(voce.vai.slice(1));
        if (el) {
          el.scrollIntoView({ behavior: "smooth", block: "start" });
          try { el.setAttribute("tabindex", "-1"); el.focus({ preventScroll: true }); } catch (e) {}
        }
        return;
      }
      window.open(voce.vai, "_blank", "noopener");
    }

    function apri(tornaA) {
      prima = tornaA || document.activeElement;
      raccogli(); campo.value = ""; mostra(null, "");
      fin.hidden = false; btn.setAttribute("aria-expanded", "true");
      try { campo.focus(); } catch (e) {}
    }

    function chiudi(riporta) {
      if (fin.hidden) return;
      fin.hidden = true; btn.setAttribute("aria-expanded", "false");
      mostra(null, "");
      if (riporta !== false && prima && prima.focus) { try { prima.focus(); } catch (e) {} }
    }

    btn.addEventListener("click", function () { apri(); });
    var voceMenu = document.getElementById("ms-cerca");
    if (voceMenu) voceMenu.addEventListener("click", function () { apri(document.getElementById("btn-menu")); });
    if (x) x.addEventListener("click", function () { chiudi(); });
    fin.addEventListener("click", function (e) { if (e.target === fin) chiudi(); });
    campo.addEventListener("input", function () { mostra(trova(campo.value), campo.value.trim()); });
    fin.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { e.preventDefault(); chiudi(); return; }
      if (e.key === "ArrowDown") { e.preventDefault(); attiva(attivo + 1); return; }
      if (e.key === "ArrowUp") { e.preventDefault(); attiva(attivo - 1); return; }
      if (e.key === "Enter") {
        e.preventDefault();
        if (attivo >= 0) opzioni[attivo].click(); else if (opzioni.length) opzioni[0].click();
        return;
      }
      if (e.key === "Tab") {
        var f = fin.querySelectorAll("button, input, a[href]");
        if (!f.length) return;
        var primo = f[0], ultimo = f[f.length - 1];
        if (e.shiftKey && document.activeElement === primo) { e.preventDefault(); ultimo.focus(); }
        else if (!e.shiftKey && document.activeElement === ultimo) { e.preventDefault(); primo.focus(); }
      }
    });
    document.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && !e.altKey && (e.key === "k" || e.key === "K")) {
        e.preventDefault();
        if (fin.hidden) apri(); else chiudi();
      }
    });
    document.addEventListener("lingua", function () {
      if (!fin.hidden) { raccogli(); mostra(trova(campo.value), campo.value.trim()); }
    });
  })();
})();
