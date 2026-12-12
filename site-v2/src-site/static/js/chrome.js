/* Header/footer chrome: menu, one open disclosure, hide the walking broom when the footer is on screen. */
(function () {
  'use strict';
  var d = document, w = window;
  var btn = d.querySelector('.mast__btn');
  var pane = d.querySelector('#menu-site');

  function setOpen(open) {
    if (!btn) return;
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Fechar o menu' : 'Abrir o menu');
    d.documentElement.classList.toggle('is-menu', open);
  }
  function openPane() {
    if (!pane) return;
    if (typeof pane.showModal === 'function') pane.showModal();
    else pane.setAttribute('open', '');
    setOpen(true);
    var closeBtn = pane.querySelector('.navpane__close');
    if (closeBtn) closeBtn.focus();
  }
  function closePane() {
    if (!pane) return;
    if (pane.open && typeof pane.close === 'function') pane.close();
    else pane.removeAttribute('open');
    setOpen(false);
    if (btn) btn.focus();
  }
  if (btn && pane) {
    btn.addEventListener('click', function () { (pane.open) ? closePane() : openPane(); });
    var c = pane.querySelector('.navpane__close');
    if (c) c.addEventListener('click', function () { closePane(); });
    pane.addEventListener('close', function () { setOpen(false); });
    pane.addEventListener('click', function (e) { if (e.target === pane) closePane(); });
    pane.addEventListener('keydown', function (e) { if (e.key === 'Escape') closePane(); });
  }

  function closeDetails(except) {
    d.querySelectorAll('.mast__more').forEach(function (o) { if (o !== except) o.open = false; });
  }
  d.querySelectorAll('.mast__more').forEach(function (el) {
    el.addEventListener('toggle', function () { if (el.open) closeDetails(el); });
  });
  d.addEventListener('pointerdown', function (e) {
    if (!e.target.closest('.mast__more')) closeDetails(null);
  });
  d.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeDetails(null);
  });

  var foot = d.querySelector('footer.foot');
  if (foot && 'IntersectionObserver' in w) {
    new IntersectionObserver(function (ents) {
      d.documentElement.classList.toggle('is-foot', ents.some(function (x) { return x.isIntersecting; }));
    }, { threshold: 0.02 }).observe(foot);
  }

  var THEME_KEY = 'vassoura.tema';
  var THEME_LIGHT = '#f6f4ef';
  var THEME_DARK = '#16140f';
  function systemTheme() {
    return (w.matchMedia && w.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
  }
  function savedTheme() {
    try {
      var t = localStorage.getItem(THEME_KEY);
      return (t === 'light' || t === 'dark') ? t : null;
    } catch (e) { return null; }
  }
  function currentTheme() {
    return d.documentElement.getAttribute('data-theme') || savedTheme() || systemTheme();
  }
  function setThemeColor(theme) {
    var c = theme === 'dark' ? THEME_DARK : THEME_LIGHT;
    var ms = d.querySelectorAll('meta[name="theme-color"]');
    if (ms[0]) { ms[0].setAttribute('content', c); ms[0].removeAttribute('media'); }
    for (var i = 1; i < ms.length; i++) ms[i].parentNode.removeChild(ms[i]);
  }
  function syncThemeButton(theme) {
    var tb = d.querySelector('.mast__theme');
    if (!tb) return;
    var dark = theme === 'dark';
    tb.setAttribute('aria-pressed', dark ? 'true' : 'false');
    tb.setAttribute('aria-label', dark ? 'Mudar para modo claro' : 'Mudar para modo escuro');
  }
  function applyTheme(theme) {
    d.documentElement.setAttribute('data-theme', theme);
    try { localStorage.setItem(THEME_KEY, theme); } catch (e) {}
    setThemeColor(theme);
    syncThemeButton(theme);
  }
  syncThemeButton(currentTheme());
  var themeBtn = d.querySelector('.mast__theme');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      applyTheme(currentTheme() === 'dark' ? 'light' : 'dark');
    });
  }
  if (w.matchMedia) {
    var mq = w.matchMedia('(prefers-color-scheme: dark)');
    var onSys = function () { if (!savedTheme()) syncThemeButton(systemTheme()); };
    if (mq.addEventListener) mq.addEventListener('change', onSys);
    else if (mq.addListener) mq.addListener(onSys);
  }

})();
