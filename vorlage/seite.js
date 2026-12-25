(function () {
  // Beispieltag auf der Startseite: Schalter "Ohne EOS / Mit EOS". Ohne Skript steht "Mit EOS" da.
  document.querySelectorAll('.tag').forEach(function (tag) {
    var knoepfe = tag.querySelectorAll('[data-zeige]');
    var vorfuehrung = 0;
    var beobachter = null;
    function zeige(ansicht) {
      tag.setAttribute('data-ansicht', ansicht);
      knoepfe.forEach(function (k) { k.setAttribute('aria-pressed', String(k.getAttribute('data-zeige') === ansicht)); });
    }
    knoepfe.forEach(function (k) {
      k.addEventListener('click', function () { clearTimeout(vorfuehrung); if (beobachter) beobachter.disconnect(); zeige(k.getAttribute('data-zeige')); });
    });
    // Einmal vorführen, sobald das Bild zu sehen ist: erst ohne EOS, dann rücken die Balken in die günstigen Stunden
    if (window.IntersectionObserver && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      zeige('ohne');
      beobachter = new IntersectionObserver(function (faelle) {
        if (!faelle.some(function (f) { return f.isIntersecting; })) return;
        beobachter.disconnect();
        vorfuehrung = setTimeout(function () { zeige('mit'); }, 2000);
      }, { threshold: 0.6 });
      beobachter.observe(tag);
    }
  });

  // Kopierknopf an Code-Blöcken
  document.addEventListener('click', function (ereignis) {
    var knopf = ereignis.target.closest('.kopieren');
    if (!knopf || !navigator.clipboard) return;
    var text = knopf.parentNode.querySelector('code').textContent.trim();
    navigator.clipboard.writeText(text).then(function () {
      knopf.textContent = 'Kopiert';
      setTimeout(function () { knopf.textContent = 'Kopieren'; }, 1500);
    }, function () {
      knopf.textContent = 'Bitte von Hand markieren';
    });
  });

  // Bilder antippen: in voller Größe zeigen, noch einmal antippen oder Esc schließt
  var gross = null;
  function schliessen() {
    if (gross) { gross.remove(); gross = null; }
  }
  document.addEventListener('click', function (ereignis) {
    if (gross) { schliessen(); return; }
    var bild = ereignis.target.closest('.text img');
    if (!bild || bild.closest('a')) return;
    gross = document.createElement('div');
    gross.className = 'grossbild';
    var kopie = document.createElement('img');
    kopie.src = bild.src;
    kopie.alt = bild.alt;
    gross.appendChild(kopie);
    document.body.appendChild(gross);
  });
  document.addEventListener('keydown', function (ereignis) {
    if (ereignis.key === 'Escape') schliessen();
  });
  window.addEventListener('hashchange', schliessen);

  // Sprungziel in einem zugeklappten Kasten: Kasten öffnen
  function aufklappen(el) {
    for (; el; el = el.parentElement) if (el.tagName === 'DETAILS') el.open = true;
  }

  // "Auf dieser Seite" am Rand: den Abschnitt markieren, der gerade zu sehen ist
  function randMarkieren() {
    var rand = Array.prototype.find.call(document.querySelectorAll('.rand'), function (r) { return r.offsetParent; });
    if (!rand) return;
    var links = Array.prototype.slice.call(rand.querySelectorAll('a'));
    var hier = links[0];
    links.forEach(function (a) {
      var ziel = document.getElementById(decodeURIComponent(a.hash.slice(1)));
      if (ziel && ziel.getBoundingClientRect().top < 140) hier = a;
    });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) hier = links[links.length - 1];
    links.forEach(function (a) { a.classList.toggle('hier', a === hier); });
  }
  var wartet = false;
  window.addEventListener('scroll', function () {
    if (wartet) return;
    wartet = true;
    requestAnimationFrame(function () { wartet = false; randMarkieren(); });
  }, { passive: true });

  function springe(ziel) {
    aufklappen(ziel);
    ziel.scrollIntoView();
  }

  if (document.body.getAttribute('data-modus') === 'eine') {
    // Vorschau in einer Datei: Die Adresse hinter # wählt die Seite
    var zeigeSeite = function () {
      var name = decodeURIComponent(location.hash.slice(1)) || 'start';
      var ziel = document.getElementById(name);
      var seite = ziel && ziel.closest('section.seite');
      if (!seite) { seite = document.getElementById('start'); ziel = seite; }
      document.querySelectorAll('section.seite').forEach(function (s) { s.hidden = s !== seite; });
      var bereich = seite.getAttribute('data-menue');
      document.querySelectorAll('.menue a').forEach(function (a) {
        if (a.getAttribute('data-menue') === bereich) a.setAttribute('aria-current', 'page');
        else a.removeAttribute('aria-current');
      });
      if (ziel === seite) {
        // Nach dem Sprung des Browsers noch einmal ganz nach oben, damit der Kopf zu sehen ist
        var hoch = function () { window.scrollTo(0, 0); };
        hoch();
        setTimeout(hoch, 0);
      } else springe(ziel);
      randMarkieren();
    };
    window.addEventListener('hashchange', zeigeSeite);
    zeigeSeite();
  } else {
    var zuMarke = function () {
      var ziel = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
      if (ziel) springe(ziel);
      randMarkieren();
    };
    window.addEventListener('hashchange', zuMarke);
    zuMarke();
  }
})();
