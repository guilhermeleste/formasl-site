(() => {
  'use strict';
  const root = new URL(document.documentElement.dataset.siteRoot || '../', document.baseURI);
  const pagePath = document.documentElement.dataset.pagePath || 'index.html';
  const dataEl = document.getElementById('locale-dataset');
  let local = {};
  if (dataEl) { try { local = JSON.parse(dataEl.textContent); } catch (_) {} }

  const select = document.getElementById('language-select');
  if (select) select.addEventListener('change', () => {
    const choice = select.value;
    if (!['pt', 'en', 'zh-CN'].includes(choice)) return;
    try { localStorage.setItem('forma-site-language', choice); } catch (_) {}
    const next = new URL(choice + '/' + pagePath, root);
    next.hash = location.hash;
    window.location.assign(next.href);
  });

  const menu = document.getElementById('menu-button');
  const nav = document.getElementById('primary-nav');
  if (menu && nav) {
    function close() {
      nav.classList.remove('open');
      menu.setAttribute('aria-expanded', 'false');
      menu.textContent = local.menu || 'Menu';
    }
    menu.addEventListener('click', () => {
      const now = menu.getAttribute('aria-expanded') !== 'true';
      nav.classList.toggle('open', now);
      menu.setAttribute('aria-expanded', String(now));
      menu.textContent = now ? (local.close || 'Close') : (local.menu || 'Menu');
    });
    document.addEventListener('keydown', ev => { if (ev.key === 'Escape') close(); });
    nav.querySelectorAll('a').forEach(a => a.addEventListener('click', close));
  }

  const progress = document.querySelector('.progress');
  if (progress) {
    let busy = false;
    function refresh() {
      const max = document.documentElement.scrollHeight - innerHeight;
      progress.style.width = (max > 0 ? 100 * scrollY / max : 0) + '%';
      busy = false;
    }
    window.addEventListener('scroll', () => { if (!busy) { busy = true; requestAnimationFrame(refresh); } }, { passive: true });
    window.addEventListener('resize', refresh);
    refresh();
  }

  document.querySelectorAll('[data-loss-stage]').forEach(stage => {
    const lenses = local.home?.loss_lenses || {};
    function pick(key) {
      const entry = lenses[key];
      if (!entry) return;
      stage.querySelectorAll('[data-loss-lens]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.lossLens === key)));
      const fields = {
        'conv-label': entry[0],
        'conv-title': entry[1],
        'conv-body': entry[2],
        'nat-label': entry[3],
        'nat-title': entry[4],
        'nat-body': entry[5]
      };
      Object.entries(fields).forEach(([k, val]) => {
        const el = stage.querySelector('[data-loss-' + k + ']');
        if (el) el.textContent = val;
      });
    }
    const buttons = [...stage.querySelectorAll('[data-loss-lens]')];
    buttons.forEach(b => b.addEventListener('click', () => pick(b.dataset.lossLens)));
    if (buttons[0]) pick(buttons[0].dataset.lossLens);
  });

  document.querySelectorAll('[data-role-board]').forEach(board => {
    const ids = ['assignee', 'artifact', 'project', 'environment', 'claim'];
    const detail = board.querySelector('[data-role-detail]');
    function pick(key) {
      board.querySelectorAll('button[data-role]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.role === key)));
      board.querySelectorAll('line[data-role-line]').forEach(l => l.classList.toggle('is-on', l.dataset.roleLine === key));
      const i = ids.indexOf(key);
      if (detail && i >= 0) detail.textContent = local.fund?.roles?.[i + 1] || '';
    }
    board.querySelectorAll('[data-role]').forEach(b => b.addEventListener('click', () => pick(b.dataset.role)));
    pick('claim');
  });

  document.querySelectorAll('[data-world-demo]').forEach(box => {
    const keys = ['sensor', 'carrier', 'recipient', 'governance'];
    function pick(key) {
      const i = keys.indexOf(key);
      if (i < 0) return;
      const v = local.fund?.views?.[i];
      if (!v) return;
      box.querySelectorAll('[data-view]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.view === key)));
      ['label', 'title', 'body', 'note', 'issuer', 'time', 'standing'].forEach((f, j) => {
        const el = box.querySelector('[data-world-' + f + ']');
        if (el && v[j] !== undefined) el.textContent = v[j];
      });
    }
    const buttons = [...box.querySelectorAll('[data-view]')];
    buttons.forEach(b => b.addEventListener('click', () => pick(b.dataset.view)));
    if (buttons[0]) pick(buttons[0].dataset.view);
  });

  document.querySelectorAll('[data-code-browser]').forEach(browser => {
    const tabs = [...browser.querySelectorAll('[data-code-tab]')];
    const samples = [...browser.querySelectorAll('[data-code-sample]')];
    function pick(key, focus = false) {
      tabs.forEach(b => {
        const yes = b.dataset.codeTab === key;
        b.setAttribute('aria-selected', String(yes));
        b.tabIndex = yes ? 0 : -1;
        if (yes && focus) b.focus();
      });
      samples.forEach(s => { s.hidden = s.dataset.codeSample !== key; });
    }
    tabs.forEach((b, i) => {
      b.addEventListener('click', () => pick(b.dataset.codeTab));
      b.addEventListener('keydown', ev => {
        if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(ev.key)) return;
        ev.preventDefault();
        const n = tabs.length;
        const next = ev.key === 'Home' ? 0 : ev.key === 'End' ? n - 1 : (i + (ev.key === 'ArrowRight' ? 1 : -1) + n) % n;
        pick(tabs[next].dataset.codeTab, true);
      });
    });
    if (tabs[0]) pick(tabs[0].dataset.codeTab);
  });

  document.querySelectorAll('[data-architecture]').forEach(board => {
    const profiles = local.arch?.profiles || {};
    function pick(key) {
      const p = profiles[key];
      board.querySelectorAll('[data-arch-option]').forEach(n => n.setAttribute('aria-pressed', String(n.dataset.archOption === key)));
      if (!p) return;
      const runtimeEl = board.querySelector('[data-arch-runtime-sub]');
      const physicalEl = board.querySelector('[data-arch-physical-sub]');
      const outputEl = board.querySelector('[data-arch-message]');
      if (runtimeEl) runtimeEl.textContent = p[0];
      if (physicalEl) physicalEl.textContent = p[1];
      if (outputEl) outputEl.textContent = p[2];
    }
    const buttons = [...board.querySelectorAll('[data-arch-option]')];
    buttons.forEach(b => b.addEventListener('click', () => pick(b.dataset.archOption)));
    if (buttons[0]) pick(buttons[0].dataset.archOption);
  });

  document.querySelectorAll('[data-ecosystem]').forEach(atlas => {
    const items = local.home?.eco_items || {};
    function pick(key) {
      const v = items[key];
      if (!v) return;
      atlas.querySelectorAll('[data-eco]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.eco === key)));
      ['category', 'title', 'body', 'small'].forEach((f, j) => {
        const el = atlas.querySelector('[data-eco-' + f + ']');
        if (el) el.textContent = v[j];
      });
    }
    const buttons = [...atlas.querySelectorAll('[data-eco]')];
    buttons.forEach(b => b.addEventListener('click', () => pick(b.dataset.eco)));
    if (buttons[0]) pick(buttons[0].dataset.eco);
  });

  const side = [...document.querySelectorAll('.chapter-sidebar a[href^="#"]')];
  if (side.length && 'IntersectionObserver' in window) {
    const targets = side.map(a => document.getElementById(a.hash.slice(1))).filter(Boolean);
    const obs = new IntersectionObserver(entries => {
      const shown = entries.filter(x => x.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
      if (!shown.length) return;
      const hash = '#' + shown[0].target.id;
      side.forEach(a => {
        if (a.getAttribute('href') === hash) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
    }, { rootMargin: '-15% 0px -65% 0px' });
    targets.forEach(el => obs.observe(el));
  }
})();