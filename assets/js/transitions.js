/* ===== Saudan Plus — Clean Page Transitions ===== */
/* Sanftes Fade-through-Blau zwischen allen internen Seiten */

(() => {
  'use strict';

  const STORAGE_KEY = 'saudan-pt';

  // ===== Incoming: blaue Schicht fadet weg =====
  function handleIncoming() {
    if (!sessionStorage.getItem(STORAGE_KEY)) return;
    sessionStorage.removeItem(STORAGE_KEY);

    const overlay = document.createElement('div');
    overlay.className = 'pt-overlay pt-overlay--in';
    document.body.appendChild(overlay);

    // Pre-Overlay aus dem Inline-Head-Script entfernen
    const pre = document.getElementById('ptPre');
    if (pre) pre.remove();

    void overlay.offsetWidth;
    requestAnimationFrame(() => {
      overlay.classList.add('is-leaving');
    });

    setTimeout(() => overlay.remove(), 700);
  }
  // Direkt laufen falls DOM schon ready, sonst warten
  if (document.body) {
    handleIncoming();
  } else {
    document.addEventListener('DOMContentLoaded', handleIncoming);
  }

  // ===== Outgoing: blaue Schicht fadet rein =====
  document.addEventListener('click', (e) => {
    if (e.defaultPrevented) return;
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    if (e.button !== undefined && e.button !== 0) return;

    const link = e.target.closest('a[href]');
    if (!link) return;
    if (link.target === '_blank') return;
    if (link.hasAttribute('download')) return;

    const href = link.getAttribute('href');
    if (!href) return;
    if (href.startsWith('#')) return;
    if (href.startsWith('mailto:') || href.startsWith('tel:')) return;
    if (href.startsWith('http://') || href.startsWith('https://')) {
      // External — pass through
      const u = new URL(href, location.href);
      if (u.origin !== location.origin) return;
    }

    // Nav-Trigger (Dropdown-Toggles) niemals abfangen
    if (link.classList.contains('nav__trigger')) return;

    e.preventDefault();
    runTransition(link.href || href);
  });

  function runTransition(destination) {
    const overlay = document.createElement('div');
    overlay.className = 'pt-overlay pt-overlay--out';
    document.body.appendChild(overlay);

    sessionStorage.setItem(STORAGE_KEY, '1');

    void overlay.offsetWidth;
    requestAnimationFrame(() => {
      overlay.classList.add('is-entering');
    });

    setTimeout(() => {
      window.location.href = destination;
    }, 380);
  }

  // Back/Forward Cache: stuck overlays cleanup
  window.addEventListener('pageshow', (e) => {
    if (e.persisted) {
      sessionStorage.removeItem(STORAGE_KEY);
      document.querySelectorAll('.pt-overlay').forEach(el => el.remove());
    }
  });
})();
