// Le programme est après le « # » : il n'est envoyé à aucun serveur. Il est lu ici, avec les mêmes bornes que l'app,
// et écrit avec textContent seulement.
(function () {
  "use strict";
  var anglais = !/^fr/i.test(navigator.language || "fr");
  var T = anglais
    ? { sur: "SHARED PROGRAM", titre: "Shared program", sous: "Your own loads are worked out in the app.", ouvrir: "Open in Ferralis",
        store: "Get Ferralis on the App Store", mauvais: "This link can’t be read. Ask for it to be sent again.",
        jours: ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"], j: ["day","days"], e: ["exercise","exercises"] }
    : { sur: "PROGRAMME PARTAGÉ", titre: "Programme partagé", sous: "Tes charges à toi se calculent dans l’app.", ouvrir: "Ouvrir dans Ferralis",
        store: "Télécharger Ferralis sur l’App Store", mauvais: "Ce lien ne se lit pas. Demande qu’on te le renvoie.",
        jours: ["lundi","mardi","mercredi","jeudi","vendredi","samedi","dimanche"], j: ["jour","jours"], e: ["exercice","exercices"] };
  function el(id) { return document.getElementById(id); }
  function ajout(parent, balise, texte, classe) {
    var n = document.createElement(balise);
    if (texte !== undefined) n.textContent = texte;
    if (classe) n.className = classe;
    parent.appendChild(n);
    return n;
  }
  function entier(v, min, max) { return Number.isInteger(v) && v >= min && v <= max; }
  function propre(t) {
    if (typeof t !== "string") throw 0;
    return Array.from(t.replace(/[\p{Cc}\p{Cf}\p{Zl}\p{Zp}]/gu, " ").replace(/:\/\//g, " ").replace(/\s+/g, " ").trim()).slice(0, 60).join("");
  }
  function reps(r) { if (typeof r !== "string" || !/^(|max|\d{1,3}\+?|\d{1,3}-\d{1,3}|\d{1,3}(-\d{1,3})? s)$/.test(r)) throw 0; return r; }

  function lire(fragment) {
    if (fragment.length > 16000) throw 0;
    var m = /^#1\.([A-Za-z0-9_-]+)$/.exec(fragment);
    if (!m) throw 0;
    var brut = atob(m[1].replace(/-/g, "+").replace(/_/g, "/"));
    var octets = Uint8Array.from(brut, function (c) { return c.charCodeAt(0); });
    var p = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(octets));
    var x = p.x || [];
    if (!Array.isArray(p.s) || !entier(p.s.length, 1, 7) || !Array.isArray(x) || x.length > 100) throw 0;
    var crees = x.map(function (e) { var n = propre(e.n); if (!n) throw 0; return n; });
    return p.s.map(function (s) {
      if (!entier(s.j, 0, 6) || !Array.isArray(s.l) || !entier(s.l.length, 1, 40)) throw 0;
      return { nom: propre(s.n), jour: s.j, lignes: s.l.map(function (l) {
        var nom;
        if (typeof l.e === "string" && l.c === undefined && Object.prototype.hasOwnProperty.call(NOMS, l.e)) nom = NOMS[l.e][anglais ? 1 : 0];
        else if (l.e === undefined && entier(l.c, 0, crees.length - 1)) nom = crees[l.c];
        else throw 0;
        if (!entier(l.s, 1, 20)) throw 0;
        return { nom: nom, series: l.s, reps: reps(l.r) };
      }) };
    });
  }

  function montrer() {
    document.documentElement.lang = anglais ? "en" : "fr";
    el("sur").textContent = T.sur; el("store").textContent = T.store; el("ouvrir").textContent = T.ouvrir;
    var liste = el("liste");
    liste.textContent = "";
    var seances;
    try { seances = lire(location.hash); } catch (e) {
      el("titre").textContent = T.titre; el("sous").textContent = T.mauvais; el("ouvrir").hidden = true;
      return;
    }
    var noms = seances.map(function (s) { return s.nom; }).filter(Boolean);
    var total = seances.reduce(function (n, s) { return n + s.lignes.length; }, 0);
    el("titre").textContent = noms.length ? noms.join(", ") : T.titre;
    el("sous").textContent = seances.length + " " + T.j[seances.length > 1 ? 1 : 0] + ", " + total + " " + T.e[total > 1 ? 1 : 0] + ". " + T.sous;
    el("ouvrir").hidden = false;
    el("ouvrir").href = "ferralis://p" + location.hash;
    seances.forEach(function (s) {
      var h = ajout(liste, "h2");
      ajout(h, "span", s.nom || T.jours[s.jour]);
      if (s.nom) ajout(h, "small", T.jours[s.jour]);
      s.lignes.forEach(function (l) {
        var d = ajout(liste, "div", undefined, "ligne");
        ajout(d, "span", l.nom);
        ajout(d, "b", l.series + " × " + (l.reps || "—"));
      });
    });
  }
  window.addEventListener("hashchange", montrer);
  montrer();
})();
