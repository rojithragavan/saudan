/* ===== Saudan AG — Interactions ===== */

(() => {
  'use strict';

  // ===== Störer (Jobs CTA) reveal =====
  const stoerer = document.getElementById('stoerer');
  if (stoerer) {
    setTimeout(() => stoerer.classList.add('is-visible'), 1800);
  }

  // ===== Scroll Progress Bar (transform: scaleX — GPU only) =====
  (function scrollProgress() {
    if (document.getElementById('scrollProgress')) return;
    const bar = document.createElement('div');
    bar.id = 'scrollProgress';
    bar.className = 'scroll-progress';
    bar.innerHTML = '<div class="scroll-progress__bar"></div>';
    document.body.appendChild(bar);
    const fill = bar.querySelector('.scroll-progress__bar');

    let ticking = false;
    const update = () => {
      const docH = document.documentElement.scrollHeight - window.innerHeight;
      const ratio = docH > 0 ? window.scrollY / docH : 0;
      fill.style.transform = `scaleX(${ratio})`;
      ticking = false;
    };
    window.addEventListener('scroll', () => {
      if (!ticking) {
        requestAnimationFrame(update);
        ticking = true;
      }
    }, { passive: true });
    update();
  })();

  // ===== Hero Parallax (Text only — Video bleibt stabil) =====
  (function heroParallax() {
    const heroContent = document.querySelector('.hero__content');
    const hero = document.querySelector('.hero');
    if (!hero || !heroContent || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

    let ticking = false;
    const update = () => {
      const y = window.scrollY;
      const heroH = hero.offsetHeight;
      if (y > heroH) { ticking = false; return; }
      const progress = Math.min(Math.max(y / heroH, 0), 1);
      heroContent.style.transform = `translate3d(0, ${y * 0.15}px, 0)`;
      heroContent.style.opacity = String(1 - progress * 0.6);
      ticking = false;
    };

    window.addEventListener('scroll', () => {
      if (!ticking) {
        requestAnimationFrame(update);
        ticking = true;
      }
    }, { passive: true });
  })();

  // ===== Image Scale on Enter =====
  (function imageScaleEnter() {
    const targets = document.querySelectorAll(
      '.service__media img, .about-collage__main img, .about-collage__side img'
    );
    if (!targets.length) return;

    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('scaled-in');
        }
      });
    }, { threshold: 0.2 });

    targets.forEach(img => {
      img.classList.add('scale-enter');
      io.observe(img);
    });
  })();

  // ===== Staggered Reveals nur dort, wo .reveal NICHT greift (kein Double-Anim) =====
  (function staggeredReveals() {
    const groups = document.querySelectorAll('.team-mosaic, .values, .uploads');
    if (!groups.length) return;

    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        const items = Array.from(entry.target.children);
        items.forEach((el, i) => {
          if (el.classList.contains('reveal')) return;
          el.style.setProperty('--stagger', i);
          el.classList.add('stagger-in');
        });
        io.unobserve(entry.target);
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });

    groups.forEach(g => io.observe(g));
  })();

  // ===== Section title slide-up entfernt — Reveal-Klasse auf section__head reicht =====

  // ===== Year =====
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  // ===== Sticky nav state =====
  const nav = document.getElementById('nav');
  const onScroll = () => {
    if (window.scrollY > 30) nav.classList.add('is-scrolled');
    else nav.classList.remove('is-scrolled');
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // ===== Mobile nav burger =====
  const burger = document.getElementById('navBurger');
  const links = document.querySelector('.nav__links');
  if (burger && links) {
    burger.addEventListener('click', () => {
      const open = links.style.display === 'flex';
      links.style.display = open ? '' : 'flex';
      links.style.flexDirection = open ? '' : 'column';
      links.style.position = open ? '' : 'absolute';
      links.style.top = open ? '' : '100%';
      links.style.left = open ? '' : '0';
      links.style.right = open ? '' : '0';
      links.style.background = open ? '' : '#fff';
      links.style.padding = open ? '' : '20px';
      links.style.borderTop = open ? '' : '1px solid rgba(0,0,0,0.08)';
      links.style.boxShadow = open ? '' : '0 20px 40px rgba(0,0,0,0.08)';
    });
    links.querySelectorAll('a').forEach(a =>
      a.addEventListener('click', () => {
        if (window.innerWidth < 980) burger.click();
      })
    );
  }

  // ===== Cursor glow + ring (lerp-follow) =====
  const glow = document.getElementById('cursorGlow');
  const ring = document.getElementById('cursorRing');
  const hasHover = window.matchMedia('(hover: hover)').matches;

  if (hasHover && (glow || ring)) {
    let targetX = window.innerWidth / 2;
    let targetY = window.innerHeight / 2;
    let glowX = targetX, glowY = targetY;
    let ringX = targetX, ringY = targetY;
    let hasMoved = false;

    document.addEventListener('mousemove', (e) => {
      targetX = e.clientX;
      targetY = e.clientY;
      if (!hasMoved) {
        hasMoved = true;
        ring?.classList.add('is-active');
        // Snap initial position to avoid swoop from origin
        glowX = targetX; glowY = targetY;
        ringX = targetX; ringY = targetY;
      }
    });

    document.addEventListener('mouseleave', () => ring?.classList.remove('is-active'));
    document.addEventListener('mouseenter', () => { if (hasMoved) ring?.classList.add('is-active'); });

    // Nur grosse, wichtige interaktive Elemente — keine Standard-Links/Buttons
    const interactiveSel = [
      '.btn--lg',
      '.leistung-card',
      '.ref-card-plus',
      '.ref-feature__card',
      '.team-card-plus',
      '.job-card-plus',
      '.lehre-card',
      '.kd-card',
      '.discipline-tile',
      '.news-card',
      '.member',
      '.face',
      '.service',
      '.ref',
      '.team-card',
      '.choice',
      '.upload',
      '.contact-person-card',
      '.location-card__map',
      '.price-card'
    ].join(', ');
    document.addEventListener('mouseover', (e) => {
      if (e.target.closest(interactiveSel)) ring?.classList.add('is-hovering');
    });
    document.addEventListener('mouseout', (e) => {
      if (e.target.closest(interactiveSel)) ring?.classList.remove('is-hovering');
    });

    document.addEventListener('mousedown', () => ring?.classList.add('is-clicking'));
    document.addEventListener('mouseup', () => ring?.classList.remove('is-clicking'));

    const tick = () => {
      glowX += (targetX - glowX) * 0.12;
      glowY += (targetY - glowY) * 0.12;
      ringX += (targetX - ringX) * 0.22;
      ringY += (targetY - ringY) * 0.22;

      if (glow) {
        glow.style.transform = `translate3d(${glowX}px, ${glowY}px, 0) translate(-50%, -50%)`;
      }
      if (ring) {
        ring.style.transform = `translate3d(${ringX}px, ${ringY}px, 0)`;
      }
      requestAnimationFrame(tick);
    };
    tick();
  }

  // ===== Reveal on scroll =====
  const revealEls = document.querySelectorAll('.reveal');
  const io = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });
  revealEls.forEach(el => io.observe(el));

  // ===== Animated stat counters =====
  const stats = document.querySelectorAll('.stat__num');
  const formatNum = (n) => n.toLocaleString('de-CH');
  const countIO = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      const target = parseInt(el.dataset.count, 10) || 0;
      const duration = 1600;
      const start = performance.now();
      const animate = (now) => {
        const t = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - t, 3);
        el.textContent = formatNum(Math.floor(target * eased));
        if (t < 1) requestAnimationFrame(animate);
        else el.textContent = formatNum(target);
      };
      requestAnimationFrame(animate);
      countIO.unobserve(el);
    });
  }, { threshold: 0.5 });
  stats.forEach(s => countIO.observe(s));

  // ===== Tilt entfernt — kollidierte mit CSS-Transition und verursachte Hover-Stutter =====

  // ===== Reference Slider — Pfeile + Dots + Tastatur =====
  document.querySelectorAll('[data-ref-slider]').forEach(slider => {
    const slides = Array.from(slider.querySelectorAll('.ref__slide'));
    const dots = Array.from(slider.querySelectorAll('.ref__dot'));
    const prevBtn = slider.querySelector('.ref__nav--prev');
    const nextBtn = slider.querySelector('.ref__nav--next');
    if (slides.length < 2) {
      prevBtn?.style.setProperty('display', 'none');
      nextBtn?.style.setProperty('display', 'none');
      slider.querySelector('.ref__dots')?.style.setProperty('display', 'none');
      return;
    }
    let index = 0;

    const go = (i) => {
      index = (i + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle('is-active', k === index));
      dots.forEach((d, k) => d.classList.toggle('is-active', k === index));
    };

    prevBtn?.addEventListener('click', (e) => {
      e.preventDefault(); e.stopPropagation();
      go(index - 1);
    });
    nextBtn?.addEventListener('click', (e) => {
      e.preventDefault(); e.stopPropagation();
      go(index + 1);
    });
    dots.forEach((d, k) => {
      d.addEventListener('click', (e) => {
        e.preventDefault(); e.stopPropagation();
        go(k);
      });
    });

    // Touch/Swipe
    let touchX = null;
    slider.addEventListener('touchstart', (e) => {
      touchX = e.touches[0].clientX;
    }, { passive: true });
    slider.addEventListener('touchend', (e) => {
      if (touchX === null) return;
      const dx = e.changedTouches[0].clientX - touchX;
      if (Math.abs(dx) > 40) go(index + (dx < 0 ? 1 : -1));
      touchX = null;
    });
  });

  // ===== Service modal (Lightbox) =====
  const serviceCards = document.querySelectorAll('.service[data-service]');
  const modals = document.querySelectorAll('.service-modal');
  let lastFocused = null;

  const openModal = (key) => {
    const modal = document.getElementById('modal-' + key);
    if (!modal) return;
    lastFocused = document.activeElement;
    document.body.classList.add('modal-open');
    modal.setAttribute('aria-hidden', 'false');
    requestAnimationFrame(() => modal.classList.add('is-open'));
    modal.querySelector('.service-modal__close')?.focus({ preventScroll: true });
  };

  const closeModal = (modal) => {
    modal.classList.remove('is-open');
    setTimeout(() => {
      modal.setAttribute('aria-hidden', 'true');
      if (![...document.querySelectorAll('.service-modal')].some(m => m.classList.contains('is-open'))) {
        document.body.classList.remove('modal-open');
      }
      lastFocused?.focus?.({ preventScroll: true });
    }, 350);
  };

  serviceCards.forEach(card => {
    card.style.cursor = 'pointer';
    card.setAttribute('role', 'button');
    card.setAttribute('tabindex', '0');
    const trigger = (e) => {
      const key = card.dataset.service;
      if (!key) return;
      e?.preventDefault?.();
      openModal(key);
    };
    card.addEventListener('click', trigger);
    card.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') trigger(e);
    });
  });

  modals.forEach(modal => {
    modal.addEventListener('click', (e) => {
      const t = e.target;
      if (t.closest('[data-close]')) {
        e.preventDefault();
        closeModal(modal);
      } else if (t.closest('[data-close-then]')) {
        // Let the anchor navigate but close the modal first (no preventDefault)
        closeModal(modal);
      }
    });
  });

  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const open = document.querySelector('.service-modal.is-open');
    if (open) closeModal(open);
  });

  // ===== Smooth-scroll for in-page links (offset for nav) =====
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', (e) => {
      const id = a.getAttribute('href');
      if (id.length < 2) return;
      const target = document.querySelector(id);
      if (!target) return;
      e.preventDefault();
      const navH = nav.offsetHeight;
      const y = target.getBoundingClientRect().top + window.scrollY - navH + 1;
      window.scrollTo({ top: y, behavior: 'smooth' });
    });
  });

  // ===== Active section highlight in nav =====
  const sections = document.querySelectorAll('main section[id]');
  const navLinks = document.querySelectorAll('.nav__links a[data-link]');
  const activeIO = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const id = '#' + entry.target.id;
        navLinks.forEach(l => l.style.color = l.getAttribute('href') === id ? 'var(--saudan-blue-dark)' : '');
      }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  sections.forEach(s => activeIO.observe(s));

  // ===== Hero video: first click = unmute + restart, then toggle mute =====
  const video = document.getElementById('heroVideo');
  const vBtn = document.getElementById('heroVideoBtn');
  if (video && vBtn) {
    const icon = vBtn.querySelector('.hero__video-btn-icon');
    const label = vBtn.querySelector('.hero__video-btn-label');
    let firstInteraction = true;

    const setState = (muted) => {
      video.muted = muted;
      icon.dataset.state = muted ? 'muted' : 'unmuted';
      label.textContent = muted ? 'Ton einschalten' : 'Ton ausschalten';
      vBtn.setAttribute('aria-label', muted ? 'Ton einschalten' : 'Ton ausschalten');
    };

    setState(true);

    const handleClick = (e) => {
      e.stopPropagation();
      if (firstInteraction) {
        firstInteraction = false;
        video.currentTime = 0;
        video.load();
        video.muted = false;
        const playPromise = video.play();
        if (playPromise && typeof playPromise.catch === 'function') {
          playPromise.catch(() => {});
        }
        setState(false);
      } else {
        setState(!video.muted);
        if (video.paused) video.play().catch(() => {});
      }
    };

    vBtn.addEventListener('click', handleClick);
    video.addEventListener('click', handleClick);
  }

  // ===== Project Funnel (Kontakt-Bereich) =====
  (function projectFunnel() {
    const root = document.getElementById('projectFunnel');
    if (!root) return;

    const steps = Array.from(root.querySelectorAll('.project-step'));
    const stepKeys = steps.map(s => s.dataset.step);
    const bar = document.getElementById('pfBar');
    const hint = document.getElementById('pfHint');
    const backBtn = document.getElementById('pfBack');
    const form = document.getElementById('projectContact');
    const finalName = document.getElementById('pfName');
    const summary = document.getElementById('pfSummary');

    const numbered = stepKeys.filter(k => k !== 'done');
    let current = '1';
    const answers = { gewerk: '', typ: '', start: '', name: '', phone: '', email: '', message: '' };

    function go(key) {
      const target = root.querySelector(`.project-step[data-step="${key}"]`);
      if (!target) return;
      steps.forEach(s => s.classList.remove('is-active'));
      target.classList.add('is-active');
      current = key;
      updateProgress();
      updateBack();
      const firstInput = target.querySelector('input, button, textarea');
      if (firstInput && key !== '1') firstInput.focus({ preventScroll: true });
    }

    function updateProgress() {
      if (current === 'done') {
        bar.style.width = '100%';
        hint.textContent = 'Fertig';
        return;
      }
      const idx = numbered.indexOf(current);
      const pct = ((idx + 1) / numbered.length) * 100;
      bar.style.width = pct + '%';
      hint.textContent = `Schritt ${idx + 1} von ${numbered.length}`;
    }

    function updateBack() {
      const idx = stepKeys.indexOf(current);
      backBtn.classList.toggle('is-visible', idx > 0 && current !== 'done');
    }

    backBtn.addEventListener('click', () => {
      const idx = stepKeys.indexOf(current);
      if (idx > 0) go(stepKeys[idx - 1]);
    });

    root.querySelectorAll('.project-choices').forEach(group => {
      const field = group.dataset.field;
      group.addEventListener('click', (e) => {
        const btn = e.target.closest('.project-choice');
        if (!btn) return;
        group.querySelectorAll('.project-choice').forEach(c => c.classList.remove('is-selected'));
        btn.classList.add('is-selected');
        answers[field] = btn.dataset.value;
        const idx = stepKeys.indexOf(current);
        setTimeout(() => {
          if (idx >= 0 && idx < stepKeys.length - 1) go(stepKeys[idx + 1]);
        }, 280);
      });
    });

    form?.addEventListener('submit', (e) => {
      e.preventDefault();
      let valid = true;
      form.querySelectorAll('input[required]').forEach(inp => {
        const v = inp.value.trim();
        const ok = v && (inp.type !== 'email' || /^\S+@\S+\.\S+$/.test(v));
        inp.classList.toggle('is-error', !ok);
        if (!ok) valid = false;
        else answers[inp.name] = v;
      });
      const msg = form.querySelector('textarea[name="message"]');
      if (msg) answers.message = msg.value.trim();

      if (!valid) {
        form.querySelector('.is-error')?.focus();
        return;
      }

      summary.innerHTML = `
        <strong>${answers.gewerk}</strong> · ${answers.typ}<br/>
        Start: <strong>${answers.start}</strong><br/>
        Kontakt: ${answers.phone} · ${answers.email}
      `;
      finalName.textContent = answers.name.split(' ')[0] || 'dir';

      console.log('Projektanfrage:', answers);
      go('done');
    });

    updateProgress();
    updateBack();
  })();

  // ===== Team filter chips =====
  const teamFilter = document.getElementById('teamFilter');
  const teamMosaic = document.getElementById('teamMosaic');
  if (teamFilter && teamMosaic) {
    teamFilter.addEventListener('click', (e) => {
      const chip = e.target.closest('.team-chip');
      if (!chip) return;
      teamFilter.querySelectorAll('.team-chip').forEach(c => c.classList.remove('is-active'));
      chip.classList.add('is-active');
      const filter = chip.dataset.filter;
      teamMosaic.querySelectorAll('.member').forEach(m => {
        const depts = (m.dataset.dept || '').split(/\s+/);
        const match = filter === 'all' || depts.includes(filter);
        m.classList.toggle('is-hidden', !match);
      });
    });
  }

  // ===== Faces of Saudan — Marquee slider =====
  const marquee = document.getElementById('facesMarquee');
  const track = document.getElementById('facesTrack');
  if (marquee && track) {
    // Duplicate cards for seamless infinite loop
    const originals = Array.from(track.children);
    originals.forEach(card => {
      const clone = card.cloneNode(true);
      clone.dataset.clone = '1';
      track.appendChild(clone);
    });

    const allFaces = Array.from(track.children);
    let activeFace = null;

    const stopAll = () => {
      allFaces.forEach(f => {
        const v = f.querySelector('video');
        if (!v) return;
        v.pause();
        v.muted = true;
        f.classList.remove('is-active', 'is-hover');
      });
      activeFace = null;
    };

    allFaces.forEach(face => {
      const video = face.querySelector('video');
      if (!video) return;

      // Hover (desktop): start muted preview, pause marquee animation handled by CSS
      if (window.matchMedia('(hover: hover)').matches) {
        face.addEventListener('mouseenter', () => {
          if (activeFace === face) return;
          face.classList.add('is-hover');
          video.muted = true;
          video.play().catch(() => {});
        });
        face.addEventListener('mouseleave', () => {
          face.classList.remove('is-hover');
          if (activeFace !== face) {
            video.pause();
            video.currentTime = 0;
          }
        });
      }

      // Click: reload + play with sound
      face.addEventListener('click', (e) => {
        e.preventDefault();
        const wasActive = activeFace === face;

        // Pause everything else
        allFaces.forEach(f => {
          if (f !== face) {
            const v = f.querySelector('video');
            if (v) { v.pause(); v.muted = true; }
            f.classList.remove('is-active');
          }
        });

        if (wasActive) {
          // Re-click on active = toggle mute
          video.muted = !video.muted;
          face.classList.toggle('is-muted', video.muted);
        } else {
          // New click: reload + sound
          video.load();
          video.muted = false;
          const p = video.play();
          if (p?.catch) p.catch(() => {});
          face.classList.add('is-active');
          face.classList.remove('is-muted');
          activeFace = face;
        }
      });

      // Sync clones: if a clone is interacted with, also keep the original in sync visually
      video.addEventListener('ended', () => {
        face.classList.remove('is-active');
        if (activeFace === face) activeFace = null;
      });
    });

    // Pause everything when marquee scrolls out of view
    const mqIO = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) stopAll();
      });
    }, { threshold: 0.1 });
    mqIO.observe(marquee);
  }

  // ===== Parallax for hero blobs =====
  const blobs = document.querySelectorAll('.hero__blob');
  if (blobs.length && window.matchMedia('(hover: hover)').matches) {
    window.addEventListener('scroll', () => {
      const y = window.scrollY;
      blobs.forEach((b, i) => {
        const speed = i === 0 ? 0.25 : -0.18;
        b.style.transform = `translateY(${y * speed}px)`;
      });
    }, { passive: true });
  }
})();
