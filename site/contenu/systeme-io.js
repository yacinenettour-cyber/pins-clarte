/* Espace des cours systeme.io. Chargé par une ligne dans Formations > Paramètres > Code personnalisé :
   <script src=https://www.contactapaisement-mental.fr/systeme-io.js></script>
   1) applique systeme-io.css à la page et au cadre où s'affiche la leçon ;
   2) affiche les titres sans émoji ni majuscules (les vrais titres restent inchangés dans systeme.io) ;
   3) mène les liens des fiches vers la version du kit indiquée dans KIT (sans le script, l'ancienne version s'ouvre). */
(function () {
  "use strict";
  var CSS = "https://www.contactapaisement-mental.fr/systeme-io.css";
  var KIT = "https://cdn.jsdelivr.net/gh/yacinenettour-cyber/pins-clarte@57dff7b131ca05ff318f9797bf32048df68d2b2f/medias/formation/kit/";
  function style(d) {
    if (!d || !d.head || d.getElementById("cm-couleurs")) return;
    var l = d.createElement("link"); l.id = "cm-couleurs"; l.rel = "stylesheet"; l.href = CSS; d.head.appendChild(l);
  }
  function fiches(d) {
    if (d) d.querySelectorAll('a[href*="/medias/formation/kit/"]').forEach(function (a) {
      if (a.href.indexOf(KIT) !== 0) a.href = KIT + a.href.split("/").pop();
    });
  }
  function titre(t) {
    var s = t.replace(/[\p{Extended_Pictographic}\u{1F7E6}\uFE0F]/gu, "").trim();
    if (s.length < 4 || s !== s.toLocaleUpperCase("fr")) return s;
    s = s.toLocaleLowerCase("fr").replace(" — ", " : ").replace("accorde toi", "accorde-toi").replace("bien démarrer + audio", "bien démarrer, audio");
    return s.replace(/(^|[?!.] )(\p{L})/gu, function (m, a, b) { return a + b.toLocaleUpperCase("fr"); });
  }
  function titres() {
    document.querySelectorAll(".SIO-course-modules-list__module-title span, .SIO-course-modules-list__lecture a, .SIO-course__app nav, .SIO-course__app button span.truncate").forEach(function (e) {
      e.querySelectorAll("*").forEach(noeuds); noeuds(e);
    });
  }
  function noeuds(e) {
    e.childNodes.forEach(function (n) {
      if (n.nodeType !== 3 || !/\p{L}{2}/u.test(n.nodeValue)) return;
      var v = titre(n.nodeValue); if (v && v !== n.nodeValue.trim()) n.nodeValue = v;
    });
  }
  function passe() {
    style(document); fiches(document);
    document.querySelectorAll("iframe").forEach(function (f) { try { style(f.contentDocument); fiches(f.contentDocument); } catch (e) { /* cadre d'un autre site */ } });
    titres();
  }
  passe(); setInterval(passe, 400);
})();
