/* Potenzial-Rechner: Wie viel Geld bringt EOS im Jahr ungefähr?

   Rechnet ein ganzes Jahr stundenweise im Browser. Es wird nichts verschickt.
   Der Akku wird mit dynamischer Programmierung geplant: von hinten nach vorn der beste Wert je Ladestand,
   danach einmal von vorn durchgefahren. bau.py stellt die Daten (rechner-daten.json) voran. */
(function (umgebung) {
  var A = {
    stufen: 30,          // Raster für den Ladestand
    wirkung: 0.93,       // Wirkungsgrad je Richtung
    verschleiss: 2,      // ct je kWh, die der Akku mindestens einbringen muss
    aufschlag: 15.5,     // ct netto auf den Börsenpreis: Netzentgelt, Umlagen, Steuer, Anbieter
    mwst: 1.19,
    verguetung: 8,       // ct je kWh Einspeisung
    mehr_dv: 0.4,        // ct, um die der anzulegende Wert über der Einspeisevergütung liegt
    kosten_dv: 140,      // Euro im Jahr für den Direktvermarkter
    grund: 12,           // Euro Grundgebühr im Monat, heute und beim dynamischen Tarif
    nt_von: 0,           // Niedertarif beim Hoch- und Niedertarif, Ortszeit (wie Octopus Go)
    nt_bis: 5,
    ertrag: 950,         // kWh je kWp im Jahr
    auto_kwh: 0.2,       // kWh je km
    auto_kw: 11,
    treffer: 0.8         // so viel vom möglichen Gewinn bleibt, weil Wetter und Verbrauch nie genau bekannt sind
  };

  function lies(text, wort) {
    var roh = atob(text), n = roh.length / wort, aus = new Float64Array(n);
    for (var i = 0; i < n; i++) {
      if (wort === 1) aus[i] = roh.charCodeAt(i);
      else { var z = roh.charCodeAt(2 * i) + 256 * roh.charCodeAt(2 * i + 1); aus[i] = z > 32767 ? z - 65536 : z; }
    }
    return aus;
  }

  function Modell(D) {
    var boerse = lies(D.boerse, 2), sonne = lies(D.sonne, 1), haus = lies(D.haus, 1), waerme = lies(D.waerme, 1);
    var T = boerse.length, N = A.stufen, stunde = new Uint8Array(T), monat = new Uint8Array(T), t;
    [sonne, haus, waerme].forEach(function (x) {
      var s = 0; for (t = 0; t < T; t++) s += x[t];
      for (t = 0; t < T; t++) x[t] /= s;
    });
    // Ortszeit aus der Weltzeit, mit Sommerzeit
    var anfang = Date.parse(D.anfang), von = Date.parse(D.sommer[0]), bis = Date.parse(D.sommer[1]);
    for (t = 0; t < T; t++) {
      var ms = anfang + t * 36e5, ort = new Date(ms + (ms >= von && ms < bis ? 72e5 : 36e5));
      stunde[t] = ort.getUTCHours(); monat[t] = ort.getUTCMonth() + 1;
    }
    var monate = [0];
    for (t = 1; t < T; t++) if (monat[t] !== monat[t - 1]) monate.push(t);
    monate.push(T);
    // Fester Preis zum Vergleich: Ein Haushalt ohne Akku und Auto zahlt damit in jedem Monat gleich viel wie mit dem
    // dynamischen Tarif. So zählt nur das Verschieben und nicht, ob ein Winter gerade billig oder teuer war.
    var fest = new Float64Array(T);
    for (t = 0; t < T; t++) boerse[t] /= 10;
    for (var m = 0; m < monate.length - 1; m++) {
      var geld = 0, menge = 0;
      for (t = monate[m]; t < monate[m + 1]; t++) { geld += boerse[t] * haus[t]; menge += haus[t]; }
      fest.fill((geld / menge + A.aufschlag) * A.mwst, monate[m], monate[m + 1]);
    }

    function netzentgelt(b) {
      var tag = new Float64Array(24), aus = new Float64Array(T);
      function dazu(zeiten, ct) {
        zeiten.forEach(function (z) { for (var h = 0; h < 24; h++) tag[h] += Math.max(0, Math.min(z[1], h + 1) - Math.max(z[0], h)) * ct; });
      }
      function teile(zeiten) {
        var aus = []; zeiten.forEach(function (z) { if (z[1] > z[0]) aus.push(z); else aus.push([z[0], 24], [0, z[1]]); }); return aus;
      }
      dazu(teile(b.hoch), b.ht - b.st); dazu(teile(b.niedrig), b.nt - b.st);
      for (var t = 0; t < T; t++) {
        var sommer = monat[t] >= 4 && monat[t] <= 9;
        aus[t] = b.gilt === 0 || (b.gilt === 1) === sommer ? tag[stunde[t]] : 0;
      }
      return aus;
    }

    // Auto steht von 18 bis 7 Uhr am Kabel. Ohne EOS lädt es sofort, mit EOS in den billigsten Stunden.
    function auto(km, preis, klug) {
      var aus = new Float64Array(T), tag = km * A.auto_kwh / 365, t = 0;
      while (tag > 0 && t < T) {
        if (stunde[t] !== 18) { t++; continue; }
        var nacht = [];
        for (var i = t; i < Math.min(T, t + 14); i++) if (stunde[i] >= 18 || stunde[i] < 7) nacht.push(i);
        if (klug) nacht.sort(function (a, b) { return preis[a] - preis[b] || a - b; });
        for (var k = 0, rest = tag; k < nacht.length && rest > 1e-9; k++) { var l = Math.min(A.auto_kw, rest); aus[nacht[k]] = l; rest -= l; }
        t += 13;
      }
      return aus;
    }

    // Akku ohne Plan: Überschuss hinein, Bedarf heraus. Kosten in Euro.
    function einfach(netto, kauf, verkauf, C, P) {
      var e = 0, k = 0, w = A.wirkung;
      for (var t = 0; t < T; t++) {
        var n = netto[t];
        if (C > 0 && n < 0) { var c = Math.min(-n, P, (C - e) / w); e += c * w; n += c; }
        else if (C > 0 && n > 0) { var d = Math.min(n, P, e * w); e -= d / w; n -= d; }
        k += n * (n > 0 ? kauf[t] : verkauf[t]);
      }
      return k / 100;
    }

    // Was der Akku in einer Stunde tun kann. Rein = plus, raus = minus.
    var moeglich = new Float64Array(12);
    function aktionen(n, e, C, P, handel) {
      var w = A.wirkung, rein = Math.min(P, (C - e) / w), raus = Math.min(P, e * w), m = 0, f;
      moeglich[m++] = 0;
      if (n < 0 && rein > 0) moeglich[m++] = Math.min(-n, rein);
      if (n > 0 && raus > 0) moeglich[m++] = -Math.min(n, raus);
      if (!handel && rein > 0) for (f = 1; f <= 4; f++) moeglich[m++] = Math.min(f * P / 4, rein);
      if (handel && raus > 0) for (f = 1; f <= 2; f++) moeglich[m++] = -Math.min(f * P / 2, raus);
      return m;
    }
    function kosten(n, x, e, t, kauf, verkauf, dE, V, zeile) {
      var e2 = e + (x > 0 ? x * A.wirkung : x / A.wirkung), h = n + x;
      var z = Math.min(Math.max(e2 / dE, 0), N), i = Math.min(Math.floor(z), N - 1), r = z - i;
      return h * (h > 0 ? kauf[t] : verkauf[t]) - (x < 0 ? A.verschleiss * x : 0) + V[zeile + i] * (1 - r) + V[zeile + i + 1] * r;
    }

    // Akku mit Plan. handel = der Akku darf Solarstrom ins Netz verkaufen, dann lädt er in diesem Monat nicht aus dem Netz.
    function geplant(netto, kauf, verkauf, C, P, handel) {
      if (!(C > 0)) return einfach(netto, kauf, verkauf, 0, 0);
      var B = N + 1, dE = C / N, V = new Float64Array((T + 1) * B), art = new Uint8Array(12), W = V.slice(0, 745 * B);
      for (var m = monate.length - 2; m >= 0; m--) {
        var a = monate[m], b = monate[m + 1], wert = [];
        for (var weise = 0; weise <= (handel ? 1 : 0); weise++) {
          for (var t = b - 1; t >= a; t--) for (var s = 0; s <= N; s++) {
            var e = s * dE, zahl = aktionen(netto[t], e, C, P, weise), best = Infinity;
            for (var j = 0; j < zahl; j++) { var k = kosten(netto[t], moeglich[j], e, t, kauf, verkauf, dE, V, (t + 1) * B); if (k < best) best = k; }
            V[t * B + s] = best;
          }
          wert.push(V[a * B + (N >> 2)]);
          if (handel && weise === 0) W.set(V.subarray(a * B, b * B));
        }
        if (handel && wert[1] < wert[0]) art[m] = 1;
        else if (handel) V.set(W.subarray(0, (b - a) * B), a * B);
      }
      var stand = 0, summe = 0;
      for (m = 0; m < monate.length - 1; m++) for (t = monate[m]; t < monate[m + 1]; t++) {
        var n = netto[t], zahl2 = aktionen(n, stand, C, P, art[m]), gut = Infinity, x = 0;
        for (j = 0; j < zahl2; j++) { k = kosten(n, moeglich[j], stand, t, kauf, verkauf, dE, V, (t + 1) * B); if (k < gut - 1e-9) { gut = k; x = moeglich[j]; } }
        stand = Math.min(C, Math.max(0, stand + (x > 0 ? x * A.wirkung : x / A.wirkung)));
        n += x; summe += n * (n > 0 ? kauf[t] : verkauf[t]);
      }
      return summe / 100;
    }

    // ein.tarif: 'dynamisch' oder 'zwei' (Hoch- und Niedertarif mit ein.nt, ein.ht in ct brutto und ein.grund in Euro im Monat)
    function rechne(ein, betreiber) {
      var C = ein.akku, P = Math.min(C / 2, 10), t;
      var fix = new Float64Array(T).fill(A.verguetung);
      var dyn = new Float64Array(T), zwei = new Float64Array(T), uhr = new Float64Array(T), markt = new Float64Array(T), rest = new Float64Array(T), g = netzentgelt(betreiber);
      for (t = 0; t < T; t++) {
        dyn[t] = Math.max(0, (boerse[t] + A.aufschlag) * A.mwst);
        zwei[t] = stunde[t] >= A.nt_von && stunde[t] < A.nt_bis ? ein.nt : ein.ht;
        uhr[t] = Math.max(0, (ein.tarif === 'zwei' ? zwei : dyn)[t] + g[t] * A.mwst);
        markt[t] = boerse[t] < 0 ? 0 : Math.max(0, boerse[t] + A.verguetung + A.mehr_dv - D.marktwert);
        rest[t] = ein.haus * haus[t] + ein.waerme * waerme[t] - ein.sonne * A.ertrag * sonne[t];
      }
      function netto(preis, klug) { var ev = auto(ein.auto, preis, klug); for (var t = 0; t < T; t++) ev[t] += rest[t]; return ev; }
      // schaltuhr: Bei festen Uhrzeiten lädt das Auto auch ohne EOS schon billig, dafür reicht ein Zeitplan in der Wallbox
      function stufe(kauf, verkauf, handel, schaltuhr) {
        var ohne = einfach(netto(kauf, schaltuhr), kauf, verkauf, C, P), mit = geplant(netto(kauf, true), kauf, verkauf, C, P, handel);
        return { ohne: ohne, mit: mit, echt: ohne - A.treffer * (ohne - mit) };
      }
      var heute = einfach(netto(fest, false), fest, fix, C, P), zweite = ein.tarif === 'zwei';
      var dynamisch = stufe(dyn, fix, false, false), doppel = stufe(zwei, fix, false, true), mehr = (ein.grund - A.grund) * 12;
      doppel.ohne += mehr; doppel.mit += mehr; doppel.echt += mehr;
      var tarif = zweite ? doppel : dynamisch;
      var aus = { heute: heute, tarif_allein: heute - tarif.ohne, tarif: heute - tarif.echt, anderer: heute - (zweite ? dynamisch : doppel).echt, uhrzeit: null, handel: null, roh: { tarif: tarif } };
      var jetzt = tarif, kauf = zweite ? zwei : dyn;
      function weiter(kauf, verkauf, handel) { var s = stufe(kauf, verkauf, handel, zweite); if (zweite) { s.ohne += mehr; s.mit += mehr; s.echt += mehr; } return s; }
      // Netzentgelt nach Uhrzeit gibt es nur mit Wallbox, Wärmepumpe oder einem Akku ab 4,2 kW
      aus.steuerbar = ein.auto > 0 || ein.waerme > 0 || P >= 4.2;
      if (aus.steuerbar) {
        var m3 = weiter(uhr, fix, false); aus.roh.uhrzeit = m3; aus.uhrzeit = jetzt.echt - m3.echt;
        if (aus.uhrzeit > 0) { jetzt = m3; kauf = uhr; }
      }
      if (ein.sonne > 0) { var dv = weiter(kauf, markt, C > 0); aus.roh.handel = dv; aus.handel = jetzt.echt - dv.echt - A.kosten_dv; }
      aus.gesamt = Math.max(0, aus.tarif + Math.max(0, aus.uhrzeit || 0) + Math.max(0, aus.handel || 0));
      return aus;
    }
    return { rechne: rechne, stunde: stunde, monat: monat, fest: fest };
  }

  umgebung.EosRechner = { Modell: Modell, annahmen: A };
})(typeof window === 'undefined' ? globalThis : window);

/* Anzeige: Regler lesen, rechnen, Ergebnis eintragen */
(function () {
  if (typeof document === 'undefined') return;
  var zahl = new Intl.NumberFormat('de-DE');
  function rund(x) { var s = Math.abs(x) < 100 ? 5 : 10; return Math.round(x / s) * s || 0; }
  function euro(x) { return zahl.format(Math.abs(rund(x))) + ' €'; }
  function plus(x) { return (rund(x) > 0 ? '+' : rund(x) < 0 ? '−' : '') + euro(x); }

  // Eine Zeile je Hebel: Name, Wert (null = geht nicht), Satz, zählt mit?
  function uhrzeiten(n) {
    function eine(z) {
      return z.map(function (h) { var m = Math.round(h % 1 * 60); return Math.floor(h) + (m ? ':' + (m < 10 ? '0' : '') + m : ''); }).join(' bis ');
    }
    function alle(liste) { return liste.map(eine).join(' und ') + ' Uhr'; }
    return 'billig ' + alle(n.niedrig) + ', teuer ' + alle(n.hoch) + ['', ', nur April bis September', ', nur Oktober bis März'][n.gilt];
  }
  function zeilen(ein, r, n, bekannt) {
    var zwei = ein.tarif === 'zwei', A = EosRechner.annahmen;
    var tarif = 'Der Tarif allein, ohne EOS, bringt ' + (rund(r.tarif_allein) > 0 ? 'davon ' + euro(r.tarif_allein) + '.' : 'nichts.');
    if (rund(r.tarif_allein) < 0) tarif = 'Ohne EOS zahlst du mit diesem Tarif sogar ' + euro(r.tarif_allein) + ' mehr.';
    if (!ein.akku && !ein.auto) tarif = 'Ohne Akku und E-Auto kann EOS hier nichts verschieben.';
    else if (zwei && !ein.akku) tarif += ' Fürs Auto reicht hier ein Zeitplan in der Wallbox.';
    if (zwei) tarif = 'Billig von ' + A.nt_von + ' bis ' + A.nt_bis + ' Uhr. ' + tarif;
    var uhr = '§ 14a, Modul 3: ' + (bekannt ? uhrzeiten(n) : 'meist nachts billig und abends teuer') + '.';
    if (r.uhrzeit === null) uhr = 'Geht nur mit Wallbox, Wärmepumpe oder einem Akku mit mehr als 4,2 kW.';
    else if (rund(r.uhrzeit) <= 0) uhr = 'Bringt hier nichts: ' + uhrzeiten(n) + '.';
    var handel = 'Der Akku verkauft Solarstrom, wenn er teuer ist. ' + EosRechner.annahmen.kosten_dv + ' € Gebühren sind abgezogen.';
    if (r.handel === null) handel = 'Geht nur mit einer Solaranlage.';
    else if (rund(r.handel) <= 0) handel = 'Lohnt sich hier nicht, die Gebühren kosten mehr. Zählt oben nicht mit.';
    return [
      zwei ? ['Hoch- und Niedertarif mit EOS', r.tarif, tarif, 'der Hoch- und Niedertarif'] : ['Dynamischer Tarif mit EOS', r.tarif, tarif, 'der dynamische Tarif'],
      ['Dazu das Netzentgelt nach Uhrzeit', r.uhrzeit, uhr, 'das Netzentgelt nach Uhrzeit'],
      ['Dazu Direktvermarktung', r.handel, handel, 'die Direktvermarktung']
    ];
  }

  // Der jeweils andere Tarif zum Vergleich, ohne Netzentgelt nach Uhrzeit und Direktvermarktung
  function vergleich(ein, r) {
    var name = ein.tarif === 'zwei' ? 'Mit einem dynamischen Tarif' : 'Mit einem einfachen Hoch- und Niedertarif (' + zahl.format(ein.nt) + ' und ' + zahl.format(ein.ht) + ' ct)';
    var w = rund(r.anderer);
    return 'Zum Vergleich: ' + name + (w < 0 ? ' würdest du mit EOS rund ' + euro(w) + ' mehr zahlen als heute.' : ' wären es mit EOS ' + (w ? 'rund ' : '') + euro(w) + ' statt ' + (rund(r.tarif) < 0 ? '−' : '') + euro(r.tarif) + '.');
  }

  function urteil(ein, r, liste) {
    var beste = liste.reduce(function (a, b) { return (b[1] || 0) > (a[1] || 0) ? b : a; });
    if (r.gesamt < 40) return ['Kaum Potenzial.', ein.akku || ein.auto ? 'Auf der Stromrechnung merkst du das kaum.' : 'Ohne Akku oder E-Auto gibt es wenig zu verschieben.', 'wenig'];
    var satz = 'Am meisten bringt hier ' + beste[3] + '.';
    return r.gesamt < 150 ? ['Etwas Potenzial.', satz, 'etwas'] : ['Viel Potenzial.', satz, 'viel'];
  }

  function starte(wurzel, daten) {
    var netz = [daten.typisch].concat(daten.betreiber), modell = null, warte = 0;
    var auswahl = wurzel.querySelector('[data-netz]'), tarif = wurzel.querySelector('[data-tarif]'), regler = Array.prototype.slice.call(wurzel.querySelectorAll('[data-ein]'));
    function feld(name) { return wurzel.querySelector('[data-aus="' + name + '"]'); }
    function wert(r) { return Number(r.getAttribute('data-werte').split(' ')[r.value]); }
    function beschrifte(r) {
      var w = wert(r), text = w ? zahl.format(w) + ' ' + r.getAttribute('data-einheit') : r.getAttribute('data-leer');
      document.getElementById(r.id + '-wert').textContent = text;
      r.setAttribute('aria-valuetext', text);
    }
    function zeige() {
      var ein = {}, n = netz[auswahl.value];
      regler.forEach(function (r) { ein[r.getAttribute('data-ein')] = wert(r); });
      ein.tarif = tarif.value;
      modell = modell || EosRechner.Modell(daten);
      var r = modell.rechne(ein, n), liste = zeilen(ein, r, n, auswahl.value !== '0'), u = urteil(ein, r, liste);
      var groesster = Math.max.apply(null, liste.map(function (z) { return Math.abs(z[1] || 0); })) || 1;
      feld('summe').textContent = feld('kurz').textContent = (rund(r.gesamt) ? 'rund ' : '') + euro(r.gesamt);
      feld('urteil').textContent = u[0]; feld('satz').textContent = u[1]; wurzel.setAttribute('data-urteil', u[2]);
      feld('hebel').textContent = '';
      liste.forEach(function (z) {
        var li = document.createElement('li'), w = rund(z[1] || 0);
        li.className = z[1] === null ? 'geht-nicht' : w > 0 ? 'bringt' : 'kostet';
        [['strong', z[0]], ['b', z[1] === null ? '–' : plus(z[1])], ['i', ''], ['span', z[2]]].forEach(function (t) {
          var el = document.createElement(t[0]); el.textContent = t[1];
          if (t[0] === 'i') { el.style.setProperty('--w', w ? Math.max(0.02, Math.abs(z[1]) / groesster) : 0); el.setAttribute('aria-hidden', 'true'); }
          li.appendChild(el);
        });
        feld('hebel').appendChild(li);
      });
      feld('vergleich').textContent = vergleich(ein, r);
      feld('ausserdem').textContent = r.steuerbar
        ? 'Dazu kommen ' + zahl.format(Math.round(n.modul1 * 1.19 / 5) * 5) + ' € feste Ermäßigung im Jahr (§ 14a, Modul 1). Die bekommst du auch ohne EOS.' : '';
    }
    function bald() { clearTimeout(warte); warte = setTimeout(zeige, 40); }
    // Der Niedertarif bleibt immer unter dem Hochtarif: Der andere Regler rückt mit
    function ordne(r) {
      var nt = wurzel.querySelector('[data-ein="nt"]'), ht = wurzel.querySelector('[data-ein="ht"]');
      if (r === nt) while (wert(ht) <= wert(nt)) ht.value++;
      else if (r === ht) while (wert(nt) >= wert(ht)) nt.value--;
      else return;
      beschrifte(nt); beschrifte(ht);
    }
    regler.forEach(function (r) { beschrifte(r); r.addEventListener('input', function () { ordne(r); beschrifte(r); bald(); }); });
    auswahl.addEventListener('change', bald);
    function preise() { wurzel.querySelector('[data-zwei]').hidden = tarif.value !== 'zwei'; }
    preise(); tarif.addEventListener('change', function () { preise(); bald(); });
    // Am Handy schwebt die Summe unten, solange man an den Reglern ist und das Ergebnis nicht sieht
    var kurz = wurzel.querySelector('.rechner-kurz'), oben = wurzel.querySelector('.rechner-ein'), da = {};
    if (window.IntersectionObserver) {
      var blick = new IntersectionObserver(function (liste) {
        liste.forEach(function (e) { da[e.target === oben ? 'regler' : 'summe'] = e.isIntersecting; });
        kurz.classList.toggle('an', !!da.regler && !da.summe);
      });
      blick.observe(oben); blick.observe(feld('summe'));
    }
    bald();
  }
  document.querySelectorAll('[data-rechner]').forEach(function (w) { starte(w, window.EOS_RECHNER_DATEN); });
})();
