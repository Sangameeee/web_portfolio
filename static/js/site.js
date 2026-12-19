(() => {
  /* Abstract and BibTeX toggles */
  document.querySelectorAll('[data-toggle]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const panel = document.getElementById(btn.getAttribute('aria-controls'));
      panel.hidden = !panel.hidden;
      btn.setAttribute('aria-expanded', String(!panel.hidden));
    });
  });

  /* Copy BibTeX */
  document.querySelectorAll('[data-copy-from]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(document.getElementById(btn.dataset.copyFrom).textContent.trim());
        btn.textContent = 'Copied';
        setTimeout(() => { btn.textContent = 'Copy'; }, 1600);
      } catch (_) { /* clipboard unavailable: the text is still visible to select */ }
    });
  });

  /* Light theme by default; a visitor's choice is remembered */
  const root = document.documentElement;
  const themeButton = document.querySelector('.theme-button');
  const labelThemeButton = () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    themeButton.setAttribute('aria-label', `Switch to ${next} theme`);
  };
  themeButton.addEventListener('click', () => {
    const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = next;
    labelThemeButton();
    try { localStorage.setItem('theme', next); } catch (_) { /* storage blocked: applies to this visit only */ }
  });
  labelThemeButton();

  /* Small-screen menu */
  const menuButton = document.querySelector('.menu-button');
  const menu = document.getElementById('menu');
  const setMenu = (open) => {
    menu.classList.toggle('open', open);
    menuButton.setAttribute('aria-expanded', String(open));
  };
  menuButton.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  menu.addEventListener('click', () => setMenu(false));
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.site-nav')) setMenu(false);
  });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || !menu.classList.contains('open')) return;
    setMenu(false);
    menuButton.focus();
  });
})();
