/* Page behaviour: theme, progress bar, contents highlighting, maths, figures. */
(() => {
const root = document.documentElement, btn = document.getElementById('theme'), key = 'safeai-theme-' + document.body.className.match(/ch(\d)/)[1];
const lab = () => { btn.textContent = root.dataset.theme === 'dark' ? 'light' : 'dark'; btn.setAttribute('aria-label', 'Switch to ' + btn.textContent + ' colours'); };
lab(); btn.onclick = () => { root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark'; try { localStorage.setItem(key, root.dataset.theme); } catch (e) {} lab(); rethemeFigs(); };
const bar = document.getElementById('prog'); addEventListener('scroll', () => { const h = root.scrollHeight - innerHeight; bar.style.width = (h > 0 ? scrollY / h * 100 : 0) + '%'; }, { passive: true });
const det = document.querySelector('.toc details'); if (matchMedia('(max-width: 1023px)').matches) det.open = false;
const links = new Map([...document.querySelectorAll('.toc a')].map(a => [a.hash.slice(1), a]));
const io = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; const a = links.get(e.target.id); if (!a) return; document.querySelectorAll('.toc .on').forEach(x => x.classList.remove('on')); a.classList.add('on'); const li = a.closest('.toc details > ol > li'); if (li) li.classList.add('on'); const box = document.querySelector('.toc'); if (box.scrollHeight > box.clientHeight) { const r = a.getBoundingClientRect(), b = box.getBoundingClientRect(); if (r.top < b.top + 40 || r.bottom > b.bottom - 40) box.scrollTop += r.top - b.top - b.height / 2; } }), { rootMargin: '-15% 0px -75% 0px' });
document.querySelectorAll('.hub, .sub, .sub h4[id]').forEach(s => io.observe(s));
addEventListener('DOMContentLoaded', () => { if (window.renderMathInElement) renderMathInElement(document.getElementById('main'), { delimiters: [{ left: '$$', right: '$$', display: true }, { left: '$', right: '$', display: false }], throwOnError: false }); });
const go = () => mountFigs(); document.fonts && document.fonts.ready ? Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 1500))]).then(go) : go();
})();
