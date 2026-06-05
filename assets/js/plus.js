/* Plus-Seiten: Nav-Dropdowns, Filter, Team-Modal & Helper */
(() => {

  // ===== Team Clean Grid: Filter + Detail-Modal =====
  const tmGrid = document.getElementById('teamGrid');
  const tmFilter = document.getElementById('teamFilter');
  const tmModal = document.getElementById('tmModal');
  if (tmGrid && tmModal) {
    // Filter
    if (tmFilter) {
      tmFilter.addEventListener('click', (e) => {
        const chip = e.target.closest('.chip');
        if (!chip) return;
        tmFilter.querySelectorAll('.chip').forEach(c => c.classList.remove('is-active'));
        chip.classList.add('is-active');
        const f = chip.dataset.filter;
        tmGrid.querySelectorAll('.tm').forEach(t => {
          const depts = (t.dataset.dept || '').split(/\s+/);
          const match = f === 'all' || depts.includes(f);
          t.classList.toggle('is-hidden', !match);
        });
      });
    }

    const elName = document.getElementById('tmModalName');
    const elRole = document.getElementById('tmModalRole');
    const elDept = document.getElementById('tmModalDept');
    const elPhoto = document.getElementById('tmModalPhoto');
    const elBio = document.getElementById('tmModalBio');
    const elActions = document.getElementById('tmModalActions');

    const open = (tm) => {
      elName.textContent = tm.dataset.name || '';
      elRole.textContent = tm.dataset.role || '';
      elDept.textContent = tm.dataset.deptLabel || '';
      elPhoto.src = tm.dataset.photo || '';
      elPhoto.alt = tm.dataset.name || '';
      elBio.textContent = tm.dataset.bio || '';
      elActions.innerHTML = '';
      if (tm.dataset.phone) {
        const a = document.createElement('a');
        a.href = 'tel:' + tm.dataset.phone;
        a.innerHTML = '<strong>📞 Anrufen</strong><small>' + tm.dataset.phone + '</small>';
        elActions.appendChild(a);
      }
      if (tm.dataset.email) {
        const a = document.createElement('a');
        a.href = 'mailto:' + tm.dataset.email;
        a.innerHTML = '<strong>✉ E-Mail schreiben</strong><small>' + tm.dataset.email + '</small>';
        elActions.appendChild(a);
      }
      if (!tm.dataset.phone && !tm.dataset.email) {
        const a = document.createElement('a');
        a.href = 'tel:+41326282222';
        a.innerHTML = '<strong>📞 Saudan AG</strong><small>+41 32 628 22 22</small>';
        elActions.appendChild(a);
      }
      tmModal.classList.add('is-open');
      tmModal.setAttribute('aria-hidden', 'false');
      document.body.style.overflow = 'hidden';
    };
    const close = () => {
      tmModal.classList.remove('is-open');
      tmModal.setAttribute('aria-hidden', 'true');
      document.body.style.overflow = '';
    };

    tmGrid.addEventListener('click', (e) => {
      const tm = e.target.closest('.tm');
      if (tm) open(tm);
    });
    tmModal.addEventListener('click', (e) => {
      if (e.target.closest('[data-close]')) close();
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && tmModal.classList.contains('is-open')) close();
    });
  }

  // (Parallax entfernt — verursachte Bugs)


  // ===== Dropdown-Navigation =====
  const items = document.querySelectorAll('.nav__item.has-dropdown');
  items.forEach(item => {
    const trigger = item.querySelector('.nav__trigger');
    if (!trigger) return;
    trigger.addEventListener('click', (e) => {
      e.preventDefault();
      const isOpen = item.classList.contains('is-open');
      items.forEach(i => i.classList.remove('is-open'));
      if (!isOpen) {
        item.classList.add('is-open');
        trigger.setAttribute('aria-expanded', 'true');
      } else {
        trigger.setAttribute('aria-expanded', 'false');
      }
    });
  });

  // Close on outside click
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.nav__item.has-dropdown')) {
      items.forEach(i => {
        i.classList.remove('is-open');
        i.querySelector('.nav__trigger')?.setAttribute('aria-expanded', 'false');
      });
    }
  });

  // Close on ESC
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    items.forEach(i => {
      i.classList.remove('is-open');
      i.querySelector('.nav__trigger')?.setAttribute('aria-expanded', 'false');
    });
  });


  // Referenz-Filter
  const refFilter = document.querySelector('.ref-filter');
  const refGrid = document.getElementById('refGrid');
  if (refFilter && refGrid) {
    refFilter.addEventListener('click', (e) => {
      const chip = e.target.closest('.chip');
      if (!chip) return;
      refFilter.querySelectorAll('.chip').forEach(c => c.classList.remove('is-active'));
      chip.classList.add('is-active');
      const filter = chip.dataset.filter;
      refGrid.querySelectorAll('.ref-card-plus').forEach(c => {
        const tags = (c.querySelector('.ref-card-plus__tag')?.textContent || '').toLowerCase();
        const match = filter === 'all' || tags.includes(filter) || tags.includes('alle gewerke');
        c.style.display = match ? '' : 'none';
      });
    });
  }
})();
