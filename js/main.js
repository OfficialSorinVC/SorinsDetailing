/* SORIN'S PREMIER DETAILING — main.js */
document.documentElement.classList.add('js');

const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- mobile nav ---------- */
const navToggle = document.querySelector('.nav-toggle');
if (navToggle) {
  navToggle.addEventListener('click', () => {
    const open = document.body.classList.toggle('nav-open');
    navToggle.setAttribute('aria-expanded', open);
  });
  document.querySelectorAll('.nav a').forEach(a =>
    a.addEventListener('click', () => document.body.classList.remove('nav-open'))
  );
}

/* ---------- logo intro (once per session, home page only) ---------- */
const intro = document.querySelector('.intro');
if (intro) {
  const seen = sessionStorage.getItem('sd_intro');
  const finish = () => {
    intro.classList.add('done');
    sessionStorage.setItem('sd_intro', '1');
  };
  if (seen || reduceMotion || typeof gsap === 'undefined') {
    finish();
  } else {
    document.querySelector('.intro-skip').addEventListener('click', () => {
      gsap.killTweensOf('*');
      finish();
    });
    const tl = gsap.timeline({ onComplete: finish });
    tl.to('.intro-logo', { opacity: 1, scale: 1.04, duration: .8, ease: 'power2.out' })
      .to('.intro-wipe', { left: '120%', duration: .9, ease: 'power3.inOut' }, '-=.25')
      .to('.intro-logo', { scale: 1, duration: .4 }, '<')
      .to(intro, { autoAlpha: 0, duration: .55, ease: 'power2.inOut', delay: .35 });
  }
}

/* ---------- GSAP scroll reveals ---------- */
if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') {
  // CDN failed — never leave content hidden
  document.querySelectorAll('.reveal').forEach(el => { el.style.opacity = 1; el.style.transform = 'none'; });
  document.querySelectorAll('[data-count]').forEach(el => { el.textContent = el.dataset.count + (el.dataset.suffix || ''); });
}
if (typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined') {
  gsap.registerPlugin(ScrollTrigger);

  const mm = gsap.matchMedia();
  mm.add({
    ok: '(prefers-reduced-motion: no-preference)',
    reduce: '(prefers-reduced-motion: reduce)'
  }, (ctx) => {
    const { reduce } = ctx.conditions;
    if (reduce) {
      gsap.set('.reveal', { opacity: 1, y: 0 });
      return;
    }

    // batch reveals
    ScrollTrigger.batch('.reveal', {
      start: 'top 86%',
      once: true,
      onEnter: batch => gsap.to(batch, {
        opacity: 1, y: 0, duration: .8, ease: 'power3.out', stagger: .12, overwrite: true
      })
    });

    // hero entrance
    if (document.querySelector('.hero')) {
      const h = gsap.timeline({ delay: intro && !sessionStorage.getItem('sd_intro') ? 0 : .1 });
      h.from('.hero .eyebrow', { y: 20, autoAlpha: 0, duration: .6, ease: 'power2.out' })
        .from('.hero h1 .line', { yPercent: 60, autoAlpha: 0, duration: .7, ease: 'power3.out', stagger: .1 }, '-=.3')
        .from('.hero .lead, .hero-ctas, .hero-points', { y: 24, autoAlpha: 0, duration: .6, stagger: .12 }, '-=.35')
        .from('.hero-visual', { x: 40, autoAlpha: 0, duration: .9, ease: 'power2.out' }, '-=.7');

      // subtle parallax on the hero logo
      gsap.to('.hero-visual img', {
        y: -60,
        ease: 'none',
        scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: 1 }
      });
    }

    // correction bars fill on scroll
    document.querySelectorAll('.correction-bar i').forEach(bar => {
      gsap.from(bar, {
        width: 0, duration: 1.1, ease: 'power3.out',
        scrollTrigger: { trigger: bar, start: 'top 90%', once: true }
      });
    });
  });

  /* ---------- stat counters ---------- */
  document.querySelectorAll('[data-count]').forEach(el => {
    const target = parseFloat(el.dataset.count);
    const suffix = el.dataset.suffix || '';
    const decimals = el.dataset.count.includes('.') ? 1 : 0;
    const obj = { v: 0 };
    ScrollTrigger.create({
      trigger: el, start: 'top 88%', once: true,
      onEnter: () => {
        if (reduceMotion) { el.textContent = target.toFixed(decimals) + suffix; return; }
        gsap.to(obj, {
          v: target, duration: 1.6, ease: 'power2.out',
          onUpdate: () => { el.textContent = obj.v.toFixed(decimals) + suffix; }
        });
      }
    });
  });
}

/* ---------- before / after slider ---------- */
document.querySelectorAll('.ba').forEach(ba => {
  const range = ba.querySelector('input[type=range]');
  if (!range) return;
  const update = () => ba.style.setProperty('--split', range.value + '%');
  range.addEventListener('input', update);
  update();
});

/* ---------- gallery filter ---------- */
const filterBtns = document.querySelectorAll('.filter-btn');
if (filterBtns.length) {
  filterBtns.forEach(btn => btn.addEventListener('click', () => {
    filterBtns.forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const f = btn.dataset.filter;
    const items = document.querySelectorAll('.gal-item');
    items.forEach(item => {
      const show = f === 'all' || item.dataset.cat === f;
      item.classList.toggle('hidden', !show);
    });
    if (typeof gsap !== 'undefined' && !reduceMotion) {
      gsap.from('.gal-item:not(.hidden)', { autoAlpha: 0, y: 20, duration: .4, stagger: .05, overwrite: true });
    }
    if (typeof ScrollTrigger !== 'undefined') ScrollTrigger.refresh();
  }));
}

/* ---------- year ---------- */
const yr = document.getElementById('year');
if (yr) yr.textContent = new Date().getFullYear();

/* ---------- preselect service from ?service= ---------- */
const svcSelect = document.querySelector('select[name=service]');
if (svcSelect) {
  const q = new URLSearchParams(location.search).get('service');
  if (q && svcSelect.querySelector(`option[value="${CSS.escape(q)}"]`)) svcSelect.value = q;
}
