/*
  BLOOM ORAL CARE Tokyo  Shared interactions
  Card viewer: tap/click to open, swipe or mouse-drag left/right to switch, swipe down / outside click / Esc / × to close,
  arrow buttons + ←→ keys + trackpad horizontal gesture, focus management, scroll position restore.
  Website designed by Silver Fox Production ATL, Inc.
*/
(() => {
  'use strict';
  const doc = document.documentElement;
  doc.classList.remove('no-js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const dur = (ms) => (reduce.matches ? 0 : ms);
  const EASE = 'cubic-bezier(.34,1.32,.64,1)'; // A03 lively: short spring

  /* ---------------- Mobile menu ---------------- */
  const toggle = document.querySelector('.menu-toggle');
  const gnav = document.getElementById('gnav');
  if (toggle && gnav) {
    const setOpen = (open) => {
      toggle.setAttribute('aria-expanded', String(open));
      gnav.classList.toggle('open', open);
    };
    toggle.addEventListener('click', () => setOpen(toggle.getAttribute('aria-expanded') !== 'true'));
    gnav.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && gnav.classList.contains('open')) { setOpen(false); toggle.focus(); } });
    document.addEventListener('click', (e) => {
      if (gnav.classList.contains('open') && !e.target.closest('#gnav,.menu-toggle')) setOpen(false);
    });
  }

  /* ---------------- Reveal on scroll ---------------- */
  const rvs = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce.matches) {
    const io = new IntersectionObserver((ents) => {
      ents.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    rvs.forEach((el) => io.observe(el));
  } else rvs.forEach((el) => el.classList.add('in'));

  /* ---------------- Home hero crossfade ---------------- */
  const hero = document.querySelector('.hero .visual');
  if (hero) {
    const slides = [...hero.querySelectorAll('.slide')];
    const dots = [...hero.querySelectorAll('.dots button')];
    let cur = 0, timer = null;
    const show = (i) => {
      cur = (i + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle('on', k === cur));
      dots.forEach((d, k) => d.setAttribute('aria-current', String(k === cur)));
    };
    const play = () => { clearInterval(timer); if (!reduce.matches && slides.length > 1) timer = setInterval(() => show(cur + 1), 6500); };
    dots.forEach((d, k) => d.addEventListener('click', () => { show(k); play(); }));
    show(0); play();
    document.addEventListener('visibilitychange', () => (document.hidden ? clearInterval(timer) : play()));
  }

  /* ---------------- Card viewer ---------------- */
  const ICON_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  const ICON_L = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>';
  const ICON_R = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';

  const decks = [...document.querySelectorAll('[data-deck]')].map((el) => ({
    el,
    name: el.dataset.deck,
    cards: [...el.querySelectorAll('[data-card]')],
    vw: +el.dataset.vw || 720,
    vh: +el.dataset.vh || 760,
    mar: el.dataset.mar || '2.2/1',
    fit: el.dataset.fit || 'cover',
  }));
  if (!decks.length) return;

  // Build viewer once
  const viewer = document.createElement('div');
  viewer.className = 'viewer';
  viewer.setAttribute('role', 'dialog');
  viewer.setAttribute('aria-modal', 'true');
  viewer.innerHTML =
    '<div class="backdrop" data-close></div>' +
    '<div class="stage"><div class="track"></div></div>' +
    '<button class="nav prev" type="button" aria-label="前のカード">' + ICON_L + '</button>' +
    '<button class="nav next" type="button" aria-label="次のカード">' + ICON_R + '</button>' +
    '<p class="sr-only" aria-live="polite"></p>';
  document.body.appendChild(viewer);
  const track = viewer.querySelector('.track');
  const backdrop = viewer.querySelector('.backdrop');
  const btnPrev = viewer.querySelector('.prev');
  const btnNext = viewer.querySelector('.next');
  const live = viewer.querySelector('[aria-live]');

  let state = null; // {deck, index, opener, scrollY}
  let sheet = null;
  let busy = false;

  const buildSheet = (deck, i) => {
    const card = deck.cards[i];
    const s = document.createElement('article');
    s.className = 'sheet';
    s.setAttribute('aria-labelledby', 'sheet-title');
    const photo = card.dataset.photo;
    const title = card.querySelector('h3')?.textContent.trim() || '';
    const detail = card.querySelector('.detail');
    const pos = card.dataset.pos || '50% 50%';
    let head = '';
    if (photo) {
      head = '<div class="s-ph' + (deck.fit === 'contain' ? ' contain' : '') + '" style="--mar:' + deck.mar + '">' +
        '<img src="' + photo + '" alt="' + (card.dataset.alt || '') + '" draggable="false" style="object-position:' + pos + '">' +
        '<span class="grab" aria-hidden="true"></span>' +
        '<button class="x" type="button" aria-label="閉じる">' + ICON_X + '</button>' +
        (deck.cards.length > 1 ? '<span class="count" aria-hidden="true">' + (i + 1) + ' / ' + deck.cards.length + '</span>' : '') +
        '</div>';
    } else {
      head = '<div class="s-nophoto"><span class="grab" aria-hidden="true"></span>' +
        '<button class="x" type="button" aria-label="閉じる">' + ICON_X + '</button></div>';
    }
    s.innerHTML = head + '<div class="s-body" tabindex="-1"><h3 id="sheet-title">' + title + '</h3>' + (detail ? detail.innerHTML : '') + '</div>';
    s.querySelectorAll('img').forEach((im) => { im.draggable = false; });
    s.querySelectorAll('a[href^="http"]').forEach((a) => { a.target = '_blank'; a.rel = 'noopener'; });
    s.querySelector('.x').addEventListener('click', close);
    return s;
  };

  const sizeTrack = (deck) => {
    viewer.style.setProperty('--vw', 'min(' + deck.vw + 'px, 100%)');
    viewer.style.setProperty('--vh', 'min(' + deck.vh + 'px, 100%)');
    track.style.width = 'var(--vw)';
    track.style.height = 'var(--vh)';
    requestAnimationFrame(() => viewer.style.setProperty('--vwpx', track.getBoundingClientRect().width / 2 + 'px'));
  };

  const updateNav = () => {
    const n = state.deck.cards.length;
    viewer.classList.toggle('single', n < 2);
    btnPrev.disabled = state.index === 0;
    btnNext.disabled = state.index === n - 1;
  };

  const lockScroll = () => {
    state.scrollY = window.scrollY;
    document.body.style.position = 'fixed';
    document.body.style.top = -state.scrollY + 'px';
    document.body.style.left = '0';
    document.body.style.right = '0';
    document.body.classList.add('locked');
    doc.style.overscrollBehaviorX = 'none';
  };
  const unlockScroll = () => {
    document.body.style.position = '';
    document.body.style.top = '';
    document.body.style.left = '';
    document.body.style.right = '';
    document.body.classList.remove('locked');
    doc.style.overscrollBehaviorX = '';
    const prev = doc.style.scrollBehavior;
    doc.style.scrollBehavior = 'auto';
    window.scrollTo(0, state.scrollY);
    doc.style.scrollBehavior = prev;
  };

  const fromRect = (card) => {
    const a = card.getBoundingClientRect();
    const b = track.getBoundingClientRect();
    if (!a.width || a.bottom < 0 || a.top > innerHeight) return null;
    const sc = Math.max(0.2, a.width / b.width);
    const dx = a.left + a.width / 2 - (b.left + b.width / 2);
    const dy = a.top + a.height / 2 - (b.top + b.height / 2);
    return 'translate(' + dx + 'px,' + dy + 'px) scale(' + sc + ')';
  };

  function open(deck, index, opener) {
    if (state) return;
    state = { deck, index, opener: opener || deck.cards[index] };
    lockScroll();
    sizeTrack(deck);
    viewer.classList.add('open');
    viewer.setAttribute('aria-label', deck.name);
    track.innerHTML = '';
    sheet = buildSheet(deck, index);
    track.appendChild(sheet);
    updateNav();
    requestAnimationFrame(() => {
      viewer.classList.add('show');
      const t = fromRect(deck.cards[index]);
      if (t && dur(1)) sheet.animate([{ transform: t, opacity: 0.4 }, { transform: 'none', opacity: 1 }], { duration: dur(400), easing: EASE });
      else sheet.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: dur(380), easing: EASE });
      sheet.querySelector('.x').focus({ preventScroll: true });
    });
    setHash(deck.cards[index].id);
    live.textContent = deck.cards[index].querySelector('h3')?.textContent || '';
  }

  function close() {
    if (!state || busy) return;
    busy = true;
    const { deck, index } = state;
    const card = deck.cards[index];
    viewer.classList.remove('show');
    unlockScroll(); // restore position first so the card rect is right
    const t = fromRect(card);
    const anim = sheet.animate(
      t ? [{ transform: getComputedStyle(sheet).transform === 'none' ? 'none' : getComputedStyle(sheet).transform, opacity: 1 }, { transform: t, opacity: 0 }]
        : [{ opacity: 1 }, { opacity: 0, transform: 'translateY(40px)' }],
      { duration: dur(420), easing: 'cubic-bezier(.4,0,.2,1)', fill: 'forwards' });
    const done = () => {
      viewer.classList.remove('open', 'single');
      track.innerHTML = '';
      sheet = null;
      const back = card || state.opener;
      state = null;
      busy = false;
      setHash('');
      if (back) (back.querySelector('.stretch') || back).focus({ preventScroll: true });
    };
    anim.onfinish = done;
    if (!dur(1)) done();
  }

  function go(step) {
    if (!state || busy) return;
    const n = state.deck.cards.length;
    const to = state.index + step;
    if (to < 0 || to >= n) { bounce(step); return; }
    busy = true;
    const old = sheet;
    const dir = step > 0 ? -1 : 1;
    const cur = getComputedStyle(old).transform;
    const outAnim = old.animate([{ transform: cur === 'none' ? 'none' : cur, opacity: 1 }, { transform: 'translateX(' + dir * 60 + '%) rotate(' + dir * 3 + 'deg)', opacity: 0 }],
      { duration: dur(320), easing: 'cubic-bezier(.4,0,.6,1)', fill: 'forwards' });
    state.index = to;
    sheet = buildSheet(state.deck, to);
    track.appendChild(sheet);
    sheet.animate([{ transform: 'translateX(' + -dir * 40 + '%)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: dur(400), easing: EASE });
    const finish = () => { old.remove(); busy = false; };
    outAnim.onfinish = finish;
    if (!dur(1)) finish();
    updateNav();
    const focused = document.activeElement;
    if (!viewer.contains(focused) || !document.contains(focused)) sheet.querySelector('.x').focus({ preventScroll: true });
    setHash(state.deck.cards[to].id);
    live.textContent = (to + 1) + ' / ' + n + '：' + (state.deck.cards[to].querySelector('h3')?.textContent || '');
  }

  function bounce(step) {
    if (!sheet) return;
    sheet.animate([{ transform: 'none' }, { transform: 'translateX(' + -step * 18 + 'px)' }, { transform: 'none' }], { duration: dur(320), easing: EASE });
  }

  const setHash = (id) => {
    try {
      const url = location.pathname + location.search + (id ? '#' + id : '');
      history.replaceState(null, '', url);
    } catch (e) { /* ignore */ }
  };

  // Card triggers
  decks.forEach((deck) => {
    deck.cards.forEach((card, i) => {
      card.querySelectorAll('img').forEach((im) => { im.draggable = false; });
      card.addEventListener('click', (e) => { if (e.target.closest('a')) return; e.preventDefault(); open(deck, i, card); });
    });
  });

  btnPrev.addEventListener('click', () => go(-1));
  btnNext.addEventListener('click', () => go(1));
  backdrop.addEventListener('click', close);
  viewer.querySelector('.stage').addEventListener('click', (e) => { if (e.target === e.currentTarget) close(); });

  // Keyboard
  document.addEventListener('keydown', (e) => {
    if (!state) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowRight' && !/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft' && !/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) { e.preventDefault(); go(-1); }
    else if (e.key === 'Tab') {
      const f = [...viewer.querySelectorAll('button:not([disabled]),a[href],[tabindex="0"],summary,input,select,textarea')].filter((el) => el.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  // Trackpad horizontal gesture
  let wheelAcc = 0, wheelLock = 0;
  track.addEventListener('wheel', (e) => {
    if (!state) return;
    if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
    e.preventDefault();
    const now = performance.now();
    if (now < wheelLock) return;
    wheelAcc += e.deltaX;
    if (Math.abs(wheelAcc) > 70) { go(wheelAcc > 0 ? 1 : -1); wheelAcc = 0; wheelLock = now + 650; }
    clearTimeout(track._wt); track._wt = setTimeout(() => { wheelAcc = 0; }, 180);
  }, { passive: false });

  /* Drag / swipe (touch + mouse) */
  let g = null, suppressClick = false;
  const INTERACTIVE = 'a,button,input,select,textarea,summary,label';

  const dStart = (x, y, target, kind) => {
    if (!state || busy || !sheet || !sheet.contains(target)) return;
    if (kind === 'mouse' && target.closest(INTERACTIVE)) return;
    const body = sheet.querySelector('.s-body');
    g = { x0: x, y0: y, dx: 0, dy: 0, axis: null, t: performance.now(), kind, inBody: body.contains(target), body, startTop: body.scrollTop };
  };
  const dMove = (x, y, e) => {
    if (!g) return;
    g.dx = x - g.x0; g.dy = y - g.y0;
    if (!g.axis) {
      const ax = Math.abs(g.dx), ay = Math.abs(g.dy);
      const th = g.kind === 'mouse' && g.inBody ? 14 : 8;
      if (ax < th && ay < th) return;
      if (g.kind === 'mouse' && g.inBody) {
        const sel = window.getSelection && window.getSelection();
        if (sel && String(sel).length) { g = null; return; } // user is selecting text
      }
      if (ax > ay * 1.1) g.axis = 'x';
      else if (g.dy > 0 && (!g.inBody || g.body.scrollTop <= 0)) g.axis = 'y';
      else { g = null; return; }
      if (window.getSelection) window.getSelection().removeAllRanges();
      sheet.style.transition = 'none';
    }
    if (e.cancelable) e.preventDefault();
    if (g.axis === 'x') {
      const n = state.deck.cards.length;
      const atEdge = (g.dx > 0 && state.index === 0) || (g.dx < 0 && state.index === n - 1);
      const d = atEdge ? g.dx * 0.3 : g.dx;
      sheet.style.transform = 'translateX(' + d + 'px) rotate(' + d / 70 + 'deg)';
    } else {
      const d = Math.max(0, g.dy);
      sheet.style.transform = 'translateY(' + d + 'px) scale(' + (1 - Math.min(d, 500) / 2500) + ')';
      backdrop.style.opacity = String(Math.max(0.15, 1 - d / 500));
    }
  };
  const dEnd = () => {
    if (!g) return;
    const gg = g; g = null;
    if (!gg.axis) return;
    suppressClick = true; setTimeout(() => { suppressClick = false; }, 60);
    const dt = Math.max(1, performance.now() - gg.t);
    const vx = gg.dx / dt, vy = gg.dy / dt;
    const reset = () => {
      const from = sheet.style.transform;
      sheet.style.transform = '';
      sheet.style.transition = '';
      sheet.animate([{ transform: from }, { transform: 'none' }], { duration: dur(380), easing: EASE });
      backdrop.style.opacity = '';
    };
    if (gg.axis === 'x') {
      const n = state.deck.cards.length;
      const step = gg.dx < 0 ? 1 : -1;
      const ok = state.index + step >= 0 && state.index + step < n;
      if (ok && (Math.abs(gg.dx) > 70 || Math.abs(vx) > 0.45)) { sheet.style.transition = ''; go(step); }
      else reset();
    } else {
      if (gg.dy > 110 || vy > 0.6) { sheet.style.transition = ''; backdrop.style.opacity = ''; close(); }
      else reset();
    }
  };

  // touch
  track.addEventListener('touchstart', (e) => { if (e.touches.length === 1) dStart(e.touches[0].clientX, e.touches[0].clientY, e.target, 'touch'); }, { passive: true });
  track.addEventListener('touchmove', (e) => { if (g && e.touches.length === 1) dMove(e.touches[0].clientX, e.touches[0].clientY, e); }, { passive: false });
  track.addEventListener('touchend', dEnd);
  track.addEventListener('touchcancel', () => { if (g && g.axis) dEnd(); g = null; });
  // mouse
  track.addEventListener('mousedown', (e) => { if (e.button === 0) dStart(e.clientX, e.clientY, e.target, 'mouse'); });
  window.addEventListener('mousemove', (e) => { if (g && g.kind === 'mouse') dMove(e.clientX, e.clientY, e); });
  window.addEventListener('mouseup', () => { if (g && g.kind === 'mouse') dEnd(); });
  track.addEventListener('dragstart', (e) => e.preventDefault());
  track.addEventListener('click', (e) => { if (suppressClick) { e.preventDefault(); e.stopPropagation(); } }, true);

  window.addEventListener('resize', () => { if (state) viewer.style.setProperty('--vwpx', track.getBoundingClientRect().width / 2 + 'px'); });

  // Deep link: open a card from #id
  const openFromHash = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    if (!id || state) return;
    for (const deck of decks) {
      const i = deck.cards.findIndex((c) => c.id === id);
      if (i > -1) { deck.cards[i].scrollIntoView({ block: 'center' }); setTimeout(() => open(deck, i), 60); return; }
    }
  };
  if (document.readyState === 'complete') openFromHash(); else window.addEventListener('load', openFromHash);
  window.addEventListener('hashchange', openFromHash);
})();
