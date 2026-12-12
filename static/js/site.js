(() => {
  /* Abstracts: two-line preview or full text */
  document.querySelectorAll('[data-expand]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const open = document.getElementById(btn.getAttribute('aria-controls')).classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
      btn.textContent = open ? 'Shorter abstract' : 'Full abstract';
    });
  });

  /* BibTeX toggles */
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

  /* Small-screen menu */
  const menuButton = document.querySelector('.menu-button');
  const menu = document.getElementById('menu');
  const setMenu = (open) => {
    menu.classList.toggle('open', open);
    menuButton.setAttribute('aria-expanded', String(open));
  };
  menuButton.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  menu.addEventListener('click', () => setMenu(false));

  /* Project image sliders */
  document.querySelectorAll('[data-gallery]').forEach((gallery) => {
    const slides = gallery.querySelector('.slides');
    const total = slides.children.length;
    const buttons = gallery.querySelectorAll('[data-step]');
    const behavior = window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
    const current = () => Math.round(slides.scrollLeft / slides.clientWidth);
    const update = () => {
      gallery.querySelector('[data-count]').textContent = `${current() + 1} of ${total}`;
      buttons[0].disabled = current() === 0;
      buttons[1].disabled = current() === total - 1;
    };
    buttons.forEach((btn) => btn.addEventListener('click', () => {
      slides.scrollTo({ left: (current() + Number(btn.dataset.step)) * slides.clientWidth, behavior });
    }));
    slides.addEventListener('scroll', update, { passive: true });
    update();
  });
})();
