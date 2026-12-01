(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Header ---------- */
  const hdr = $('[data-header]');
  const toTop = $('[data-to-top]');
  const onScroll = () => {
    const y = window.scrollY;
    hdr.classList.toggle('is-scrolled', y > 40);
    toTop.classList.toggle('is-on', y > 900);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
  toTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }));

  const toggle = $('[data-menu-toggle]');
  const mnav = $('#mnav');
  const setMenu = (open) => {
    mnav.hidden = !open;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    toggle.classList.toggle('is-open', open);
    hdr.classList.toggle('menu-open', open);
    document.body.classList.toggle('no-scroll', open);
  };
  toggle.addEventListener('click', () => setMenu(mnav.hidden));
  $$('a', mnav).forEach((a) => a.addEventListener('click', () => setMenu(false)));
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && !mnav.hidden) { setMenu(false); toggle.focus(); } });

  // Active section in the desktop menu
  const navLinks = $$('.hdr__nav a');
  const sections = navLinks.map((a) => $(a.getAttribute('href'))).filter(Boolean);
  const navIO = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (en.isIntersecting) navLinks.forEach((a) => a.classList.toggle('is-active', a.getAttribute('href') === '#' + en.target.id));
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  sections.forEach((s) => navIO.observe(s));

  /* ---------- Hero video: lighter file on small screens ---------- */
  const hv = $('[data-hero-video]');
  if (hv) {
    if (reduce) { hv.removeAttribute('autoplay'); hv.preload = 'none'; }
    else {
      const mq = window.matchMedia('(min-width: 821px)');
      const pick = () => {
        const src = mq.matches ? hv.dataset.srcDesktop : hv.dataset.srcMobile;
        if (hv.getAttribute('src') === src) return;
        hv.src = src;
        hv.muted = true;
        const p = hv.play(); if (p && p.catch) p.catch(() => {});
      };
      pick();
      mq.addEventListener('change', pick);
    }
  }

  /* ---------- Reveal on scroll ---------- */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  $$('.reveal, .reveal-img').forEach((el) => io.observe(el));

  /* ---------- Parallax ---------- */
  const px = $$('[data-parallax]');
  if (!reduce && px.length && window.matchMedia('(min-width: 821px)').matches) {
    let ticking = false;
    const run = () => {
      const vh = window.innerHeight;
      px.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        const mid = r.top + r.height / 2 - vh / 2;
        el.style.setProperty('--py', (mid * parseFloat(el.dataset.parallax)).toFixed(1) + 'px');
      });
      ticking = false;
    };
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  }

  /* ---------- Count up ---------- */
  const cio = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      cio.unobserve(en.target);
      const el = en.target, end = parseFloat(el.dataset.count), dec = +(el.dataset.dec || 0), suf = el.dataset.suffix || '';
      if (reduce) return;
      const t0 = performance.now(), dur = 1600;
      const step = (t) => {
        const p = Math.min(1, (t - t0) / dur), v = end * (1 - Math.pow(1 - p, 3));
        el.textContent = v.toFixed(dec) + (p === 1 ? suf : '');
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
  }, { threshold: 0.6 });
  $$('[data-count]').forEach((el) => cio.observe(el));

  /* ---------- Reviews: read more + modal ---------- */
  const ticker = $('[data-ticker]');
  const modal = $('[data-rmodal]');
  const markClamps = () => $$('.rcard').forEach((card) => {
    const t = $('[data-clamp]', card), b = $('[data-more]', card);
    b.classList.toggle('is-hidden', t.scrollHeight <= t.clientHeight + 2);
  });
  markClamps();
  window.addEventListener('resize', markClamps);
  document.fonts && document.fonts.ready.then(markClamps);
  $$('[data-more]').forEach((b) => b.addEventListener('click', () => {
    const card = b.closest('.rcard');
    $('[data-rmodal-name]', modal).textContent = $('.rcard__name', card).textContent;
    $('[data-rmodal-avatar]', modal).textContent = $('.rcard__avatar', card).textContent;
    $('[data-rmodal-body]', modal).innerHTML = $('[data-clamp]', card).innerHTML;
    ticker.classList.add('is-paused');
    modal.showModal();
  }));
  $('[data-rmodal-close]', modal).addEventListener('click', () => modal.close());
  modal.addEventListener('click', (ev) => { if (ev.target === modal) modal.close(); });
  modal.addEventListener('close', () => ticker.classList.remove('is-paused'));

  /* ---------- Before and after ---------- */
  $$('[data-bacomp]').forEach((c) => {
    const r = $('input', c);
    const set = () => c.style.setProperty('--pos', r.value + '%');
    r.addEventListener('input', set);
    set();
  });
  const baTrack = $('[data-ba-track]');
  if (baTrack) {
    const prev = $('[data-ba-prev]'), next = $('[data-ba-next]');
    let idx = 0;
    const perView = () => (innerWidth <= 640 ? 1 : innerWidth <= 1000 ? 2 : 3);
    const update = () => {
      const items = baTrack.children, max = Math.max(0, items.length - perView());
      idx = Math.min(Math.max(idx, 0), max);
      const gap = parseFloat(getComputedStyle(baTrack).gap) || 0;
      const w = items[0].getBoundingClientRect().width + gap;
      baTrack.style.transform = `translateX(${-idx * w}px)`;
      prev.disabled = idx === 0; next.disabled = idx === max;
    };
    prev.addEventListener('click', () => { idx -= perView(); update(); });
    next.addEventListener('click', () => { idx += perView(); update(); });
    window.addEventListener('resize', update);
    // swipe on touch
    let sx = null;
    baTrack.addEventListener('touchstart', (ev) => { if (ev.target.type !== 'range') sx = ev.touches[0].clientX; }, { passive: true });
    baTrack.addEventListener('touchend', (ev) => {
      if (sx === null) return; const dx = ev.changedTouches[0].clientX - sx; sx = null;
      if (Math.abs(dx) > 50) { idx += dx < 0 ? 1 : -1; update(); }
    });
    update();
  }

  /* ---------- Tabs (consultants and fees) ---------- */
  const tabs = (root, tabSel, onShow) => {
    const list = $$(tabSel, root);
    const show = (tab, focus) => {
      list.forEach((t) => {
        const on = t === tab, panel = document.getElementById(t.getAttribute('aria-controls'));
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        panel.hidden = !on;
        if (on) { panel.classList.remove('is-anim'); void panel.offsetWidth; panel.classList.add('is-anim'); onShow && onShow(panel); }
      });
      if (focus) tab.focus();
    };
    list.forEach((t, i) => {
      t.addEventListener('click', () => show(t));
      t.addEventListener('keydown', (ev) => {
        const k = ev.key, dir = k === 'ArrowRight' || k === 'ArrowDown' ? 1 : k === 'ArrowLeft' || k === 'ArrowUp' ? -1 : 0;
        if (dir) { ev.preventDefault(); show(list[(i + dir + list.length) % list.length], true); }
      });
    });
  };
  const team = $('[data-team]');
  if (team) {
    const scroller = $('[data-team-scroller]', team), hint = $('[data-team-hint]', team);
    // Keep the selected dermatologist visible inside the list without moving the page
    tabs(team, '.team__tab', (panel) => {
      const tab = document.getElementById(panel.getAttribute('aria-labelledby'));
      if (!scroller || !tab) return;
      const s = scroller.getBoundingClientRect(), r = tab.getBoundingClientRect();
      if (scroller.scrollHeight > scroller.clientHeight + 2) {
        if (r.top < s.top + 30 || r.bottom > s.bottom - 50) scroller.scrollTop += r.top - s.top - s.height / 2 + r.height / 2;
      } else if (r.left < s.left || r.right > s.right) {
        scroller.scrollLeft += r.left - s.left - s.width / 2 + r.width / 2;
      }
    });
    if (scroller) {
      const edges = () => {
        const v = scroller.scrollHeight > scroller.clientHeight + 2;
        const pos = v ? scroller.scrollTop : scroller.scrollLeft;
        const max = v ? scroller.scrollHeight - scroller.clientHeight : scroller.scrollWidth - scroller.clientWidth;
        scroller.classList.toggle('is-scrolled', pos > 4);
        scroller.classList.toggle('is-end', pos >= max - 4);
        if (hint && pos > 40) hint.classList.add('is-done');
      };
      scroller.addEventListener('scroll', edges, { passive: true });
      window.addEventListener('resize', edges);
      edges();
    }
  }
  const ft = $('[data-ftabs]');
  if (ft) tabs(ft, '[role=tab]');

  /* ---------- Treatments: accordion + sticky image swap ---------- */
  const tlist = $('[data-treat]');
  if (tlist) {
    const items = $$('.titem', tlist), frame = $('[data-treat-frame]'), lens = $('[data-treat-lens]');
    const imgs = items.map((it, i) => {
      const a = new Image(); a.src = it.dataset.img; a.alt = ''; a.loading = 'lazy'; a.decoding = 'async';
      const b = new Image(); b.src = it.dataset.lens; b.alt = ''; b.loading = 'lazy'; b.decoding = 'async';
      if (i === 0) { a.className = 'is-on'; b.className = 'is-on'; }
      frame.appendChild(a); lens.appendChild(b);
      return [a, b];
    });
    const activate = (i) => {
      items.forEach((it, j) => {
        const on = j === i;
        it.classList.toggle('is-on', on);
        $('button', it).setAttribute('aria-expanded', String(on));
        imgs[j][0].classList.toggle('is-on', j === i);
        imgs[j][1].classList.toggle('is-on', j === i);
      });
    };
    items.forEach((it, i) => {
      $('button', it).addEventListener('click', () => activate(i));
      if (matchMedia('(hover: hover)').matches) it.addEventListener('mouseenter', () => activate(i));
    });
  }

  /* ---------- Journey progress line ---------- */
  const jw = $('[data-journey]');
  if (jw) {
    const line = $('.journey__line', jw);
    const upd = () => {
      const r = jw.getBoundingClientRect(), vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.3)));
      line.style.setProperty('--p', reduce ? 1 : p.toFixed(3));
    };
    window.addEventListener('scroll', upd, { passive: true });
    upd();
  }

  /* ---------- Booking form ---------- */
  const form = $('[data-book-form]');
  if (form) {
    const done = $('[data-book-done]');
    const msgs = {
      first_name: 'Enter your first name',
      last_name: 'Enter your last name',
      email: 'Enter an email address, like name@example.com',
      phone: 'Enter a phone number we can call you on',
      heard_about: 'Choose how you heard about us',
    };
    const check = (el) => {
      const f = el.closest('.field'); if (!f) return true;
      let ok = el.checkValidity();
      if (el.name === 'phone' && ok) ok = el.value.replace(/\D/g, '').length >= 10;
      f.classList.toggle('is-bad', !ok);
      $('.field__err', f).textContent = ok ? '' : msgs[el.name] || 'Complete this field';
      el.setAttribute('aria-invalid', String(!ok));
      return ok;
    };
    $$('input, select', form).forEach((el) => el.addEventListener('blur', () => { if (el.value) check(el); }));
    // Pre-fill the message when a "Book with" consultant button is used
    $$('[data-consultant]').forEach((a) => a.addEventListener('click', () => {
      const m = $('#f-msg'); if (!m.value) m.value = `I would like to book with ${a.dataset.consultant}.`;
    }));
    form.addEventListener('submit', async (ev) => {
      ev.preventDefault();
      const fields = $$('input:not([type=checkbox]), select', form);
      const bad = fields.filter((el) => !check(el));
      const consent = $('input[name=consent]', form);
      if (!consent.checked) { bad.push(consent); consent.closest('.consent').style.color = '#b03224'; } else consent.closest('.consent').style.color = '';
      if (bad.length) { bad[0].focus(); return; }
      const data = Object.fromEntries(new FormData(form));
      const btn = $('button[type=submit]', form);
      btn.disabled = true; btn.textContent = 'Sending';
      try {
        if (form.dataset.endpoint) {
          const res = await fetch(form.dataset.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
          if (!res.ok) throw new Error('Request failed');
        } else {
          const body = `Name: ${data.first_name} ${data.last_name}\nEmail: ${data.email}\nPhone: ${data.phone}\nHow did you hear about us: ${data.heard_about}\n\n${data.message || ''}`;
          window.location.href = `mailto:${form.dataset.mailto}?subject=${encodeURIComponent(form.dataset.subject || 'Dermatology consultation request')}&body=${encodeURIComponent(body)}`;
        }
        form.hidden = true; done.hidden = false; done.focus();
      } catch (err) {
        btn.disabled = false; btn.textContent = 'Book a consultation';
        alert('Your request could not be sent. Please try again, or call us on 020 7183 4565.');
      }
    });
  }

  const yr = $('[data-year]');
  if (yr) yr.textContent = new Date().getFullYear();
})();
