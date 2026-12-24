(function () {
  "use strict";
  var id = "G-N7ZT134J2X", key = "cm-statistiques-v1";
  var path = location.pathname;
  // Do not instrument interactive health tools, including internal search.
  if (/^\/(journal-humeur|test-stress-anxiete|recherche|ressources-urgence)(\/|$)/.test(path)) return;
  var excluded = false;
  try { excluded = localStorage.getItem("cm-ne-pas-compter") === "1"; } catch(e) { return; }
  if (excluded || /[?&]compter=non(?:&|$)/.test(location.search)) return;

  var consent;
  try {
    var saved = JSON.parse(localStorage.getItem(key) || "null");
    if (saved && Date.now() < saved.until && /^(yes|no)$/.test(saved.value)) consent = saved.value;
  } catch(e) {}
  var started = false, box;
  function element(tag, text) {
    var e = document.createElement(tag); if (text) e.textContent = text; return e;
  }
  function remember(value) {
    try {
      localStorage.setItem(key, JSON.stringify({value:value, until:Date.now()+180*864e5}));
      return true;
    } catch(e) { return false; }
  }
  function start() {
    if (started || consent !== "yes") return;
    started = true;
    var origin = location.origin + "/", ref = "";
    try {
      var u = new URL(document.referrer);
      if (u.protocol === "https:" || u.protocol === "http:") ref = u.origin + "/";
    } catch(e) {}
    window["ga-disable-" + id] = false;
    window.dataLayer = window.dataLayer || [];
    function gtag(){ window.dataLayer.push(arguments); }
    window.gtag = gtag;
    // Only the base URL is sent; never the actual health article, title, query or hash.
    gtag("consent", "default", {analytics_storage:"granted",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
    gtag("set", {allow_google_signals:false,allow_ad_personalization_signals:false,ads_data_redaction:true,url_passthrough:false,page_location:origin,page_title:"Clarté Mentale",page_referrer:ref});
    gtag("js", new Date());
    gtag("config", id, {send_page_view:false,page_location:origin,page_title:"Clarté Mentale",page_referrer:ref,allow_google_signals:false,allow_ad_personalization_signals:false,cookie_expires:15552000,cookie_update:false});
    gtag("event", "page_view", {page_location:origin,page_title:"Clarté Mentale",page_referrer:ref});
    var script = element("script");
    script.async = true; script.referrerPolicy = "no-referrer";
    script.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
    document.head.appendChild(script);
  }
  function removeCookies() {
    try {
      document.cookie.split(";").forEach(function(pair) {
        var name = pair.split("=")[0].trim();
        if (!/^_ga(?:_|$)/.test(name)) return;
        var expired = name + "=; Max-Age=0; Path=/; SameSite=Lax; Secure";
        document.cookie = expired;
        document.cookie = expired + "; Domain=" + location.hostname;
        document.cookie = expired + "; Domain=contactapaisement-mental.fr";
      });
    } catch(e) {}
  }
  function choose(value) {
    var stored = remember(value);
    if (!stored && value === "yes") {
      box.querySelector("[data-cm-message]").textContent = "Le choix n’a pas pu être enregistré. Les statistiques Google restent désactivées.";
      return;
    }
    if (!stored && value === "no") {
      try { localStorage.removeItem(key); stored = localStorage.getItem(key) === null; } catch(e) {}
    }
    consent = value;
    if (box) { box.remove(); box = null; }
    if (value === "yes") start();
    else {
      window["ga-disable-" + id] = true;
      removeCookies();
      if (started && stored) location.reload();
      if (!stored) {
        show();
        box.querySelector("[data-cm-message]").textContent = "Statistiques désactivées pour cette page. Le choix n’a pas pu être enregistré : efface les données de ce site dans les paramètres de ton navigateur pour le rendre permanent.";
      }
    }
  }
  function show() {
    if (box) return;
    box = element("section");
    box.id = "cm-statistiques";
    box.setAttribute("role","region");
    box.setAttribute("aria-label","Choix de mesure d’audience");
    box.style.cssText = "position:fixed;left:12px;right:12px;bottom:12px;margin:auto;max-width:640px;z-index:95;background:#162434;color:#f8f6f1;border:1px solid #8FBF9A;border-radius:12px;padding:15px;box-shadow:0 6px 24px #0005;font:15px/1.45 system-ui,sans-serif";
    var title = element("strong","Statistiques de visite");
    var p = element("p","Avec ton accord, Google Analytics mesure les visites. Le suivi est configuré pour ne pas envoyer à Google le détail de tes lectures, de ton journal ou de tes réponses aux tests. Tu peux refuser ou modifier ton choix à tout moment.");
    p.setAttribute("data-cm-message","");
    p.style.cssText = "margin:8px 0 10px;color:inherit";
    var details = element("a","Confidentialité et cookies");
    details.href="/mentions-legales/"; details.style.color="#C5E7C8";
    var actions = element("div"); actions.style.cssText="display:flex;flex-wrap:wrap;gap:8px;margin-top:12px";
    [["Refuser","no"],["Accepter","yes"]].forEach(function(choice) {
      var b = element("button",choice[0]); b.type="button";
      b.style.cssText="flex:1;min-width:110px;padding:10px 12px;border:1px solid #8FBF9A;border-radius:7px;background:#E3F0E3;color:#13271C;font:600 15px system-ui;cursor:pointer";
      b.addEventListener("click",function(){ choose(choice[1]); }); actions.appendChild(b);
    });
    box.appendChild(title); box.appendChild(p); box.appendChild(details); box.appendChild(actions);
    document.body.appendChild(box);
  }
  // Persistent, equally accessible choice/withdrawal link.
  var footer = document.querySelector("footer .pied-bas") || document.querySelector("footer");
  if (footer) {
    var manage = element("button","Préférences de statistiques");
    manage.type = "button";
    manage.style.cssText="display:block;margin:10px auto 0;border:1px solid currentColor;border-radius:5px;padding:7px 10px;color:inherit;background:transparent;font:inherit;cursor:pointer";
    manage.addEventListener("click",show);
    footer.appendChild(manage);
  }
  if (consent === "yes") start();
  else if (consent !== "no") { removeCookies(); show(); }
})();
