/* ===== Bewerbung — Funnel logic ===== */

(() => {
  'use strict';

  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

  // Views
  const viewJobs = $('[data-view="jobs"]');
  const viewFunnel = $('[data-view="funnel"]');

  // Funnel elements
  const steps = $$('.funnel__step');
  const progressBar = $('#funnelProgress');
  const backBtn = $('#funnelBack');
  const closeBtn = $('#funnelClose');
  const selectedJobLabel = $('#selectedJob');

  // Step order for navigation
  const stepOrder = ['1', '2', '3', '4', '5', '6', '7', 'done'];
  let currentStep = '1';

  // Answer store
  const answers = {
    job: '',
    department: '',
    experience: '',
    start: '',
    pensum: '',
    skills: [],
    firstname: '',
    lastname: '',
    email: '',
    phone: '',
    city: '',
    files: {},
    message: ''
  };

  // ===== Job filter =====
  const filterBar = $('#jobFilter');
  if (filterBar) {
    filterBar.addEventListener('click', (e) => {
      const chip = e.target.closest('.chip');
      if (!chip) return;
      $$('.chip', filterBar).forEach(c => c.classList.remove('is-active'));
      chip.classList.add('is-active');
      const filter = chip.dataset.filter;
      $$('.job-card').forEach(card => {
        const match = filter === 'all' || card.dataset.dept === filter;
        card.style.display = match ? '' : 'none';
      });
    });
  }

  // ===== Open funnel =====
  document.addEventListener('click', (e) => {
    const trigger = e.target.closest('[data-apply]');
    if (!trigger) return;
    e.preventDefault();
    const card = trigger.closest('[data-job]') || trigger;
    answers.job = card.dataset.job || trigger.dataset.job || 'Bewerbung';
    answers.department = card.dataset.deptLabel || trigger.dataset.deptLabel || '';
    selectedJobLabel.textContent = answers.job;
    openFunnel();
  });

  function openFunnel() {
    viewJobs.classList.remove('apply-view--active');
    viewFunnel.classList.add('apply-view--active');
    document.body.classList.add('funnel-active');
    goToStep('1');
    window.scrollTo({ top: 0, behavior: 'instant' });
  }

  function closeFunnel() {
    viewFunnel.classList.remove('apply-view--active');
    viewJobs.classList.add('apply-view--active');
    document.body.classList.remove('funnel-active');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function tryCloseFunnel() {
    if (currentStep === '1' || currentStep === 'done' || confirm('Deine Bewerbung wird verworfen. Sicher?')) {
      closeFunnel();
    }
  }

  closeBtn.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    tryCloseFunnel();
  });

  backBtn.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    const idx = stepOrder.indexOf(currentStep);
    if (idx > 0) goToStep(stepOrder[idx - 1]);
    else closeFunnel();
  });

  // Escape key closes the funnel
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && document.body.classList.contains('funnel-active')) {
      tryCloseFunnel();
    }
  });

  function goToStep(step) {
    const current = $(`.funnel__step.is-active`);
    const next = $(`.funnel__step[data-step="${step}"]`);
    if (!next) return;

    if (current && current !== next) {
      current.classList.add('is-leaving');
      setTimeout(() => {
        current.classList.remove('is-active', 'is-leaving');
      }, 350);
    }

    setTimeout(() => {
      next.classList.add('is-active');
      next.querySelector('input, button, textarea')?.focus({ preventScroll: true });
    }, current && current !== next ? 180 : 0);

    currentStep = step;
    updateProgress();
  }

  function updateProgress() {
    const idx = stepOrder.indexOf(currentStep);
    const pct = Math.max(8, ((idx + 1) / stepOrder.length) * 100);
    progressBar.style.width = pct + '%';
  }

  // ===== Choice handlers =====
  $$('.choices').forEach(group => {
    const isMulti = group.hasAttribute('data-multi');
    const field = group.dataset.field;
    group.addEventListener('click', (e) => {
      const btn = e.target.closest('.choice');
      if (!btn) return;

      if (isMulti) {
        btn.classList.toggle('is-selected');
        const selected = $$('.choice.is-selected', group).map(c => c.dataset.value);
        answers[field] = selected;
      } else {
        $$('.choice', group).forEach(c => c.classList.remove('is-selected'));
        btn.classList.add('is-selected');
        answers[field] = btn.dataset.value;
        // Auto-advance
        setTimeout(() => {
          const stepEl = btn.closest('.funnel__step');
          const stepKey = stepEl.dataset.step;
          const idx = stepOrder.indexOf(stepKey);
          if (idx >= 0 && idx < stepOrder.length - 1) goToStep(stepOrder[idx + 1]);
        }, 280);
      }
    });
  });

  // ===== Next / Skip buttons =====
  document.addEventListener('click', (e) => {
    const next = e.target.closest('[data-next]');
    const skip = e.target.closest('[data-skip]');
    if (!next && !skip) return;
    e.preventDefault();

    const stepEl = (next || skip).closest('.funnel__step');
    const stepKey = stepEl.dataset.step;

    // Validate step 6 (contact)
    if (next && stepKey === '6') {
      const form = $('#contactForm');
      let valid = true;
      $$('input[required]', form).forEach(inp => {
        if (!inp.value.trim() || (inp.type === 'email' && !/^\S+@\S+\.\S+$/.test(inp.value))) {
          inp.classList.add('is-error');
          valid = false;
        } else {
          inp.classList.remove('is-error');
          answers[inp.name] = inp.value.trim();
        }
      });
      $$('input:not([required])', form).forEach(inp => {
        answers[inp.name] = inp.value.trim();
      });
      if (!valid) {
        $('.is-error', form)?.focus();
        return;
      }
    }

    const idx = stepOrder.indexOf(stepKey);
    if (idx >= 0 && idx < stepOrder.length - 1) goToStep(stepOrder[idx + 1]);
  });

  // ===== File uploads =====
  $$('.upload input[type="file"]').forEach(input => {
    input.addEventListener('change', (e) => {
      const upload = input.closest('.upload');
      const fileLabel = upload.querySelector('.upload__file');
      const files = Array.from(e.target.files || []);
      if (files.length === 0) {
        upload.classList.remove('is-filled');
        fileLabel.textContent = '';
        delete answers.files[input.dataset.upload];
        return;
      }
      const total = files.reduce((s, f) => s + f.size, 0);
      if (total > 10 * 1024 * 1024) {
        alert('Datei zu gross (max 10 MB).');
        input.value = '';
        return;
      }
      upload.classList.add('is-filled');
      fileLabel.textContent = files.map(f => f.name).join(', ');
      answers.files[input.dataset.upload] = files.map(f => f.name);
    });
  });

  // ===== Submit =====
  const submitBtn = $('#submitApp');
  if (submitBtn) {
    submitBtn.addEventListener('click', (e) => {
      e.preventDefault();
      const cv = $('input[data-upload="cv"]');
      const check = $('#dsCheck');
      if (!cv.files || cv.files.length === 0) {
        cv.closest('.upload').classList.add('shake');
        setTimeout(() => cv.closest('.upload').classList.remove('shake'), 500);
        alert('Bitte CV hochladen.');
        return;
      }
      if (!check.checked) {
        check.closest('.step__check').style.color = '#e0394a';
        alert('Bitte Datenschutz akzeptieren.');
        return;
      }

      answers.message = $('textarea[name="message"]')?.value || '';

      // Update success screen
      $('#finalName').textContent = answers.firstname || 'Du';
      $('#finalJob').textContent = answers.job;

      // Log for debugging (in real app, send to backend)
      console.log('Bewerbung abgesendet:', answers);

      goToStep('done');
    });
  }

  // ===== Init progress =====
  updateProgress();
})();
