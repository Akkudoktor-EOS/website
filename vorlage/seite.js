(function () {
  // Kopierknopf an Code-Blöcken
  document.addEventListener('click', function (ereignis) {
    var knopf = ereignis.target.closest('.kopieren');
    if (!knopf || !navigator.clipboard) return;
    var text = knopf.parentNode.querySelector('code').textContent;
    navigator.clipboard.writeText(text).then(function () {
      knopf.textContent = 'Kopiert';
      setTimeout(function () { knopf.textContent = 'Kopieren'; }, 1500);
    }, function () {
      knopf.textContent = 'Bitte von Hand markieren';
    });
  });

  // Hauptmenü: Punkt der sichtbaren Seite markieren und auf schmalen Schirmen ins Bild rollen
  function menueMarkieren(seite) {
    var punkt = seite && seite.getAttribute('data-menue');
    var aktiv = null;
    document.querySelectorAll('.menue a').forEach(function (a) {
      if (a.getAttribute('data-menue') === punkt) { a.setAttribute('aria-current', 'page'); aktiv = a; }
      else a.removeAttribute('aria-current');
    });
    var liste = document.querySelector('.menue ul');
    if (aktiv && liste && liste.scrollWidth > liste.clientWidth) liste.scrollLeft = Math.max(0, aktiv.offsetLeft - 16);
  }

  // Vorschau in einer Datei: Die Adresse hinter # wählt die Seite
  if (document.body.getAttribute('data-modus') === 'eine') {
    var zeige = function () {
      var name = decodeURIComponent(location.hash.slice(1)) || 'start';
      var ziel = document.getElementById(name);
      var seite = ziel && ziel.closest('section.seite');
      if (!seite) { seite = document.getElementById('start'); ziel = seite; }
      document.querySelectorAll('section.seite').forEach(function (s) { s.hidden = s !== seite; });
      if (ziel === seite) window.scrollTo(0, 0); else ziel.scrollIntoView();
      menueMarkieren(seite);
    };
    window.addEventListener('hashchange', zeige);
    zeige();
  } else {
    menueMarkieren(document.querySelector('section.seite'));
  }
})();
