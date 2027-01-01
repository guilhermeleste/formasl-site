(() => {
  'use strict';
  const menu = document.getElementById('menu-button');
  const nav = document.getElementById('primary-nav');
  if (menu && nav) {
    const set = open => { nav.classList.toggle('open', open); menu.setAttribute('aria-expanded', String(open)); };
    menu.addEventListener('click', () => set(!nav.classList.contains('open')));
    nav.addEventListener('click', event => { if (event.target.closest('a')) set(false); });
    document.addEventListener('keydown', event => { if (event.key === 'Escape') set(false); });
  }
  // Remember an explicit language choice for the next visit to "/".
  document.querySelectorAll('[data-lang]').forEach(link => link.addEventListener('click', () => {
    try { localStorage.setItem('forma-site-language', link.dataset.lang); } catch (_) { /* storage may be unavailable */ }
  }));
})();
