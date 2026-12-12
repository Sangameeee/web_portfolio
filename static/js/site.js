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
})();
