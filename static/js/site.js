(() => {
  const navbar = document.getElementById('navbar');
  const progress = document.getElementById('progress');
  const hamburger = document.getElementById('hamburger');
  const mobileMenu = document.getElementById('mobileMenu');

  /* Mobile menu */
  const setMenu = (open) => {
    mobileMenu.classList.toggle('open', open);
    hamburger.classList.toggle('hamburger-open', open);
    hamburger.setAttribute('aria-expanded', String(open));
  };
  hamburger?.addEventListener('click', () => setMenu(!mobileMenu.classList.contains('open')));
  document.querySelectorAll('.mobile-link').forEach((a) => a.addEventListener('click', () => setMenu(false)));

  /* Navbar border + reading progress */
  const onScroll = () => {
    const y = window.scrollY;
    navbar.classList.toggle('scrolled', y > 10);
    const max = document.documentElement.scrollHeight - window.innerHeight;
    progress.style.width = max > 0 ? `${(y / max) * 100}%` : '0';
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Active section in nav */
  const links = document.querySelectorAll('.nav-link[data-section]');
  const sections = [...links].map((l) => document.getElementById(l.dataset.section)).filter(Boolean);
  if (sections.length) {
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        links.forEach((l) => l.classList.toggle('active', l.dataset.section === e.target.id));
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach((s) => spy.observe(s));
  }

  /* Reveal on scroll */
  const reveal = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) {
        e.target.classList.add('visible');
        reveal.unobserve(e.target);
      }
    });
  }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach((el) => reveal.observe(el));

  /* Copy to clipboard: email and BibTeX */
  document.querySelectorAll('[data-copy]').forEach((btn) => {
    btn.addEventListener('click', async () => {
      const source = btn.dataset.copyFrom ? document.getElementById(btn.dataset.copyFrom).textContent : btn.dataset.copy;
      try {
        await navigator.clipboard.writeText(source.trim());
        const label = btn.querySelector('[data-label]');
        const old = label.textContent;
        label.textContent = 'Copied';
        setTimeout(() => { label.textContent = old; }, 1600);
      } catch (_) { /* clipboard unavailable: the text is still visible to select */ }
    });
  });

  /* BibTeX toggles */
  document.querySelectorAll('[data-bibtex-toggle]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const panel = document.getElementById(btn.getAttribute('aria-controls'));
      const open = panel.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
  });

  /* Image carousels */
  document.querySelectorAll('[data-carousel]').forEach((carousel) => {
    const track = carousel.querySelector('.carousel-track');
    const slides = track.children;
    const dots = carousel.querySelector('.carousel-dots');
    const total = slides.length;
    let current = 0;
    let timer;

    const render = () => {
      track.style.transform = `translateX(-${current * 100}%)`;
      [...dots.children].forEach((d, i) => {
        d.className = `h-1.5 rounded-full transition-all duration-300 ${i === current ? 'w-5 bg-ink' : 'w-1.5 bg-gray-300 hover:bg-gray-400'}`;
      });
    };
    const go = (i) => { current = (i + total) % total; render(); };

    for (let i = 0; i < total; i += 1) {
      const d = document.createElement('button');
      d.setAttribute('aria-label', `Show image ${i + 1}`);
      d.addEventListener('click', () => go(i));
      dots.appendChild(d);
    }
    carousel.querySelector('.carousel-prev')?.addEventListener('click', () => go(current - 1));
    carousel.querySelector('.carousel-next')?.addEventListener('click', () => go(current + 1));

    let startX = 0;
    carousel.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; }, { passive: true });
    carousel.addEventListener('touchend', (e) => {
      const dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 50) go(current + (dx > 0 ? -1 : 1));
    });

    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const start = () => { if (!reduce && total > 1) timer = setInterval(() => go(current + 1), 6000); };
    const stop = () => clearInterval(timer);
    carousel.addEventListener('mouseenter', stop);
    carousel.addEventListener('mouseleave', start);
    render();
    start();
  });
})();
