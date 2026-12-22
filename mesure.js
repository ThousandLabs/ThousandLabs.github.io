/* Thousand Labs — mesure du site, vers la même feuille que les applis (lue dans Thousand Admin, onglet Site).
   Envoyé : un identifiant d'appareil tiré au hasard, le modèle du téléphone, la page ouverte, d'où vient la visite,
   et le nom du bouton touché. Aucun nom, aucun numéro, aucun texte saisi.
   Une page peut aussi signaler une action : TLM('ile', 'ScoreUp'). Pour nommer un lien : data-m="Nom". */
(function () {
  var EP = 'https://script.google.com/macros/s/AKfycbzcejzdzXU6rjj0xL6upMCOKbj-ovVBOB70d6h4G7nX_fvtjRR468FWjTzAu4uH9tcjCA/exec';
  if (navigator.webdriver && !window.TLM_ESSAI) return;
  var L = location, QK = 'tl_site_q';
  function g(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function s(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  /* Même identifiant que les applis (même adresse) : on sait ainsi si un visiteur a ensuite ouvert une appli */
  var dev = g('tl_dev');
  if (!dev || !/^[a-z0-9]{6,32}$/.test(dev)) { dev = (Date.now().toString(36) + Math.random().toString(36).slice(2, 10)).slice(0, 20); s('tl_dev', dev); }
  var page = /^\/carte\//.test(L.pathname) ? 'Carte' : 'Accueil';
  function modele() {
    var n = g('tl_dev_nom'); if (n) return n; var u = navigator.userAgent || '', m;
    if (/iPad/.test(u)) return 'iPad'; if (/iPhone/.test(u)) return 'iPhone';
    if ((m = u.match(/Android[^;)]*;\s*([^;)]+?)\s*(?:Build|\))/)) && m[1] !== 'K' && m[1] !== 'wv') return m[1];
    return /Android/.test(u) ? 'Android' : /Windows/.test(u) ? 'Ordinateur Windows' : /Macintosh/.test(u) ? 'Mac' : /CrOS/.test(u) ? 'Chromebook' : /Linux/.test(u) ? 'Ordinateur Linux' : 'Appareil';
  }
  function origine() {
    try { if (!document.referrer) return 'Lien direct'; var h = new URL(document.referrer).hostname.replace(/^www\./, ''); if (h === L.hostname) return 'Site Thousand Labs';
      return /google\./.test(h) ? 'Google' : /whatsapp|wa\.me/.test(h) ? 'WhatsApp' : /instagram/.test(h) ? 'Instagram' : /facebook|fb\./.test(h) ? 'Facebook' : /tiktok/.test(h) ? 'TikTok' : h.slice(0, 30); } catch (e) { return 'Lien direct'; }
  }
  var busy = false, encore = false;
  function file() { try { var q = JSON.parse(g(QK)); return Array.isArray(q) ? q : []; } catch (e) { return []; } }
  function send() {
    if (navigator.onLine === false) return; if (busy) { encore = true; return; }
    var q = file(); if (!q.length) return; var lot = q.slice(0, 50); busy = true;
    fetch(EP, { method: 'POST', mode: 'no-cors', keepalive: true, headers: { 'Content-Type': 'text/plain' }, body: JSON.stringify({ e: lot }) })
      .then(function () { s(QK, JSON.stringify(file().slice(lot.length))); busy = false; if (encore || file().length) { encore = false; send(); } }, function () { busy = false; });
  }
  function note(v, k) { var q = file(); q.push({ a: 'site', v: v, d: dev, t: Date.now(), x: { n: String(modele()).slice(0, 40), k: String(k).slice(0, 60) } }); s(QK, JSON.stringify(q.slice(-100))); send(); }
  window.TLM = note;
  /* Nom lisible d'un lien : « Grand Line / Appli », « Pack Nika / WhatsApp »… */
  var APPS = { 'scoreup': 'ScoreUp', 'grand-line': 'Grand Line', 'budget-flow': 'Budget Flow', 'nexus-track': 'Nexus Track', 'power-log': 'Power Log', 'tone-dial': 'Tone Dial' };
  function nom(a) {
    if (a.dataset.m) return a.dataset.m; var u; try { u = new URL(a.href, L.href); } catch (e) { return ''; }
    var p = decodeURIComponent(u.pathname).toLowerCase(), k = Object.keys(APPS).filter(function (x) { return p.indexOf('/' + x) >= 0; })[0];
    if (k) return APPS[k] + ' / ' + (/\.pdf$/.test(p) ? 'Brochure' : /\.apk$/.test(p) ? 'Téléchargement' : u.hostname === 'github.com' ? 'GitHub' : 'Appli');
    if (u.hostname === 'wa.me') { var t = (u.searchParams.get('text') || '').toLowerCase(); return (/combin/.test(t) ? 'Offre combinée' : /nika/.test(t) ? 'Pack Nika' : /lite/.test(t) ? 'Pack Lite' : /sunny/.test(t) ? 'Sunny English' : 'Contact') + ' / WhatsApp'; }
    if (/\.pdf$/.test(p)) return p.split('/').pop().replace('.pdf', '').replace(/-/g, ' ').replace(/(^| )\w/g, function (c) { return c.toUpperCase(); }) + ' / Brochure';
    if (u.hostname === 'github.com') return 'GitHub'; if (/thousandlabs-games/.test(u.hostname)) return 'Thousand Labs Games';
    if (u.hostname === L.hostname && u.pathname === L.pathname) { var x = { '#applis': 'Nos applications', '#services': 'Nos services', '#contact': 'Contact', '#pourquoi': 'Pourquoi nous', '#liste': 'Voir la liste', '#etudes': 'Études', '#sans-pub': 'Sans pub', '#tone-dial': 'Musique' }[u.hash]; return x ? 'Menu / ' + x : ''; }
    return u.hostname === L.hostname ? 'Menu / Autre page' : u.hostname;
  }
  document.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[href],[data-m]'); if (!a) return; var n = nom(a); if (n) note('clic', n); }, true);
  /* Une visite par page et par demi-heure : recharger la page ne gonfle pas les chiffres */
  var VK = 'tl_site_v_' + page, last = +g(VK) || 0; if (Date.now() - last > 18e5) note('visite', page + ' / ' + origine()); s(VK, String(Date.now()));
  addEventListener('online', send); setTimeout(send, 2000);
})();
