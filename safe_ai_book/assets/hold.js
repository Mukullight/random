/* A link to a section jumps before formulas and figures have their final height. Hold the section in place until the page settles or the reader moves. */
(() => { let el = null, moving = false, off = 0;
  const target = () => { try { return document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) { return null; } };
  const line = () => Math.max(parseFloat(getComputedStyle(el).scrollMarginTop) || 0, 0) + (parseFloat(getComputedStyle(document.documentElement).scrollPaddingTop) || 0);
  const align = () => { if (!el || moving) return; const d = el.getBoundingClientRect().top - line(); if (Math.abs(d) > 2) scrollTo({ top: scrollY + d, behavior: 'instant' }); };
  const hold = (ms, glide) => { el = location.hash.length > 1 ? target() : null; clearTimeout(off); own(!!el); if (!el) return; moving = glide; if (glide) setTimeout(() => { moving = false; align(); }, 'onscrollend' in window ? 4000 : 1500); else align(); off = setTimeout(free, ms); };
  const own = on => { document.documentElement.style.overflowAnchor = on ? 'none' : ''; };  // the browser's own correction would be added to this one
  const free = () => { if (el) { el = null; own(false); } };
  for (const e of ['wheel', 'touchstart', 'pointerdown', 'keydown']) addEventListener(e, free, { passive: true, capture: true });
  addEventListener('scrollend', () => { moving = false; align(); });
  addEventListener('hashchange', () => hold(8000, true));
  if (window.ResizeObserver) new ResizeObserver(align).observe(document.body);
  const nav = performance.getEntriesByType('navigation')[0]; if (!nav || nav.type === 'navigate') hold(15000, false);
})();
