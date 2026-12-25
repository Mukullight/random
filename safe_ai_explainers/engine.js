/* Animation engine for the Safe AI explainers.
   Each kind builds an SVG figure and returns {P, f(t), still}: P is the loop length
   in seconds, f draws frame t, still is the frame shown when motion is reduced. */
{
const NS = 'http://www.w3.org/2000/svg', W = 440, H = 280, TAU = Math.PI * 2;
const A = 'var(--a)', B = 'var(--b)', C = 'var(--c)', INK = 'var(--ink)', MU = 'var(--mu)', CARD = 'var(--card)', BAD = 'var(--bad)', TINT = 'var(--tint)';

const S = (tag, at, p) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); if (p) p.appendChild(e); return e; };
const set = (e, at) => { for (const k in at) e.setAttribute(k, at[k]); };
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => (x = clamp(x), x < .5 ? 2 * x * x : 1 - ((-2 * x + 2) ** 2) / 2);
const ph = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, k) => a + (b - a) * k;
function rng(seed) { let s = seed >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) >>> 0; let x = Math.imul(s ^ (s >>> 15), 1 | s); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; }; }
function wrap(s, m) { const out = []; let cur = ''; for (const w of String(s).split(' ')) { if ((cur + ' ' + w).trim().length > m && cur) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); } if (cur) out.push(cur); return out; }
function T(p, x, y, s, size = 14, max = 18, at = {}) {
  const e = S('text', Object.assign({ x, y, 'text-anchor': 'middle', 'font-size': size, fill: INK, 'dominant-baseline': 'middle' }, at), p);
  e._z = size; e._m = max; e._x = x; e._y = y; e._s = null;
  put(e, s);
  return e;
}
function put(e, s, x = e._x, y = e._y) {
  s = String(s ?? '').replace(/'/g, '’');
  if (e._s === s && e._x === x && e._y === y) return;
  e._s = s; e._x = x; e._y = y; e.setAttribute('x', x);
  const w = wrap(s, e._m), lines = w.length ? w : [''], lh = e._z * 1.18, y0 = y - (lines.length - 1) * lh / 2;
  while (e.firstChild) e.firstChild.remove();
  lines.forEach((l, i) => { S('tspan', { x, y: y0 + i * lh }, e).textContent = l; });
}
const box = (p, x, y, w, h, s, size = 13, at = {}) => {
  const r = S('rect', Object.assign({ x: x - w / 2, y: y - h / 2, width: w, height: h, rx: 9, fill: CARD, stroke: A, 'stroke-width': 2 }, at), p);
  const t = T(p, x, y, s, size, Math.max(6, Math.round(w / (size * .56))));
  return { r, t };
};
const arrowHead = (svg) => {
  const d = S('defs', {}, svg), id = 'ah' + Math.random().toString(36).slice(2, 8);
  const m = S('marker', { id, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' }, d);
  S('path', { d: 'M0 0L10 5L0 10z', fill: MU }, m); return `url(#${id})`;
};

const F = {
  linear: x => x, grow: x => x * x, sqrt: x => Math.sqrt(x),
  exp: x => (Math.exp(4 * x) - 1) / (Math.exp(4) - 1),
  logistic: x => 1 / (1 + Math.exp(-12 * (x - .5))),
  decay: x => .92 * Math.pow(x * 9 + 1, -.75),
  power: x => .9 * Math.pow(x * 30 + 1, -.45),
  plateau: x => .9 * (1 - Math.exp(-5 * x)),
  proxy: x => .08 + .88 * (1 - Math.exp(-2.6 * x)),
  hump: x => .08 + .82 * Math.sin(Math.PI * Math.min(1, x * 1.05)) * (1 - .35 * x),
  compound: x => Math.pow(.99, x * 100),
  step: x => .06 + .86 / (1 + Math.exp(-40 * (x - .62))),
  smooth: x => .06 + .86 * x,
  flat: x => .25 + .05 * Math.sin(x * 9),
  wave: x => .5 + .32 * Math.sin(x * TAU * 2.2),
  kink: x => x < .55 ? .1 + .5 * x : .375 + 1.2 * (x - .55) ** 1.3,
  lag: x => .05 + .9 * Math.max(0, (x - .45) / .55) ** 1.6,
  bend: x => .9 * (1 - Math.exp(-3 * x)) * (x < .7 ? 1 : 1 - .6 * (x - .7)),
  drop: x => .9 - .7 * x * x, slow: x => .1 + .35 * x,
};

const K = {};

K.flow = (g, o, svg) => {
  const n = o.nodes.length, two = n > 4, per = two ? Math.ceil(n / 2) : n;
  const pos = o.nodes.map((s, i) => { const r = two && i >= per ? 1 : 0, j = r ? i - per : i; return [r ? W - (j + .5) * W / per : (j + .5) * W / per, two ? (r ? 205 : 75) : 140]; });
  const bw = Math.min(116, W / per - 14), bh = two ? 76 : 96, seg = n - 1 + (o.loop ? 1 : 0), mk = arrowHead(svg);
  for (let i = 0; i < seg; i++) { const a = pos[i], b = pos[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), ox = dx / L, oy = dy / L, ex = Math.abs(ox) > .5 ? bw / 2 + 3 : bh / 2 + 3;
    if (o.loop && i === seg - 1 && n > 2) S('path', { d: `M${a[0]} ${a[1] + bh / 2}Q${(a[0] + b[0]) / 2} ${H + 10} ${b[0]} ${b[1] + bh / 2}`, fill: 'none', stroke: MU, 'stroke-width': 2, 'stroke-dasharray': '5 5', 'marker-end': mk }, g);
    else S('line', { x1: a[0] + ox * ex, y1: a[1] + oy * ex, x2: b[0] - ox * ex, y2: b[1] - oy * ex, stroke: MU, 'stroke-width': 2, 'marker-end': mk }, g); }
  const bx = o.nodes.map((s, i) => box(g, pos[i][0], pos[i][1], bw, bh, s, 13));
  if (o.fail != null) T(g, pos[o.fail][0], pos[o.fail][1] + bh / 2 + 16, o.failText || 'fails here', 12, 20, { fill: BAD, 'font-weight': 600 });
  const dot = S('circle', { r: 7, fill: C }, g), low = bh / 2 - 9, step = 1.3, P = seg * step + 1.6;
  return { P, still: seg * step, f(t) {
    const u = Math.min(t / step, seg), i = Math.min(Math.floor(u), seg - 1), k = ease(u - i), a = pos[i % n], b = pos[(i + 1) % n];
    let x = lerp(a[0], b[0], k), y = lerp(a[1], b[1], k), cur = Math.round(u) % n;
    if (o.loop && i === seg - 1 && n > 2) { const q = [(a[0] + b[0]) / 2, H + 10]; x = (1 - k) ** 2 * a[0] + 2 * (1 - k) * k * q[0] + k * k * b[0]; y = (1 - k) ** 2 * (a[1] + bh / 2) + 2 * (1 - k) * k * q[1] + k * k * (b[1] + bh / 2); }
    const failed = o.fail != null && u >= o.fail;
    if (failed) { x = pos[o.fail][0] + 26; y = pos[o.fail][1] - bh / 2 + 6 + Math.min(t - o.fail * step, 1) * 20; cur = o.fail; }
    if (!failed && !(o.loop && i === seg - 1 && n > 2)) y += low;
    set(dot, { cx: x, cy: y, fill: failed ? BAD : C });
    bx.forEach((b, j) => set(b.r, { fill: j === cur ? TINT : CARD, 'stroke-width': j === cur ? 3.5 : 2, stroke: failed && j === o.fail ? BAD : A }));
  } };
};

K.ladder = (g, o) => {
  const n = o.steps.length, sw = (W - 24) / n, sh = (H - 70) / n;
  const rs = o.steps.map((s, i) => { const x = 12 + i * sw, y = H - 18 - (i + 1) * sh;
    const r = S('rect', { x: x + 2, y, width: sw - 4, height: (i + 1) * sh, rx: 7, fill: CARD, stroke: A, 'stroke-width': 1.5 }, g);
    T(g, x + sw / 2, y + 26, s, 12.5, Math.max(7, Math.round(sw / 7.4))); return { r, x: x + sw / 2, y }; });
  if (o.top) T(g, W - 12, 16, o.top, 12, 30, { 'text-anchor': 'end', fill: MU });
  if (o.bottom) T(g, 12, 16, o.bottom, 12, 30, { 'text-anchor': 'start', fill: MU });
  const m = S('circle', { r: 10, fill: C, stroke: CARD, 'stroke-width': 3 }, g), P = n + 2;
  return { P, still: n, f(t) { const u = Math.min(t, n - 1), i = Math.floor(u), k = ease((u - i) * 1.6), a = rs[i], b = rs[Math.min(i + 1, n - 1)];
    set(m, { cx: lerp(a.x, b.x, k), cy: lerp(a.y, b.y, k) - 14 - Math.sin(k * Math.PI) * 26 });
    rs.forEach((r, j) => set(r.r, { fill: j <= Math.round(u) ? TINT : CARD, 'stroke-width': j === Math.round(u) ? 3.5 : 1.5 })); } };
};

K.bars = (g, o) => {
  const it = o.items, n = it.length, mx = o.max || Math.max(...it.flatMap(r => [r[1], r[2] ?? 0])), top = o.from ? 44 : 22, rh = (H - top - 12) / n, lw = 150, bw = W - lw - 62;
  const head = o.from ? T(g, W / 2, 20, o.from, 14, 50, { 'font-weight': 600, fill: A }) : null;
  const rows = it.map((r, i) => { const y = top + i * rh + rh / 2;
    T(g, lw - 8, y, r[0], 12.5, 22, { 'text-anchor': 'end' });
    S('rect', { x: lw, y: y - rh * .3, width: bw, height: rh * .6, rx: 4, fill: TINT }, g);
    return { b: S('rect', { x: lw, y: y - rh * .3, width: 0, height: rh * .6, rx: 4, fill: i % 2 ? B : A }, g), v: T(g, lw + 6, y, '', 12.5, 12, { 'text-anchor': 'start', 'font-weight': 600 }), r }; });
  const fmt = v => (Math.abs(v) >= 10 ? Math.round(v) : Math.round(v * 10) / 10) + (o.u || '');
  return { P: 6, still: o.from ? 4 : 3, f(t) {
    const grow = ease(ph(t, 0, 1.4)), sw = o.from ? ease(ph(t, 2.2, 3.6)) - ease(ph(t, 5, 5.9)) : 0, out = o.from ? 1 : 1 - ease(ph(t, 5, 5.9));
    if (head) put(head, sw > .5 && o.to ? o.to : o.from);
    rows.forEach(({ b, v, r }) => { const val = (r[2] != null ? lerp(r[1], r[2], sw) : r[1]) * grow * out, w = Math.max(0, val / mx * bw);
      set(b, { width: w }); put(v, fmt(val), lw + w + 6); });
  } };
};

K.curve = (g, o, svg) => {
  const x0 = 46, y0 = H - 34, w = W - x0 - 96, h = H - 64, mk = arrowHead(svg);
  S('line', { x1: x0, y1: y0, x2: x0 + w + 8, y2: y0, stroke: MU, 'stroke-width': 1.5, 'marker-end': mk }, g);
  S('line', { x1: x0, y1: y0, x2: x0, y2: y0 - h - 8, stroke: MU, 'stroke-width': 1.5, 'marker-end': mk }, g);
  T(g, x0 + w / 2, H - 12, o.x || '', 12.5, 40, { fill: MU });
  T(g, 14, y0 - h / 2, o.y || '', 12.5, 30, { fill: MU, transform: `rotate(-90 14 ${y0 - h / 2})` });
  (o.marks || []).forEach(([mx, lab]) => { const X = x0 + mx * w; S('line', { x1: X, y1: y0, x2: X, y2: y0 - h, stroke: MU, 'stroke-dasharray': '3 4' }, g); T(g, X, y0 - h - 2, lab, 11.5, 16, { fill: MU }); });
  const cols = [A, C, B, INK];
  const ser = o.s.map((s, i) => { const f = typeof s.f === 'function' ? s.f : F[s.f], pts = [];
    for (let j = 0; j <= 80; j++) { const x = j / 80; pts.push([x0 + x * w, y0 - clamp(f(x), 0, 1) * h]); }
    const p = S('path', { d: 'M' + pts.map(q => q.map(v => v.toFixed(1)).join(' ')).join('L'), fill: 'none', stroke: s.c || cols[i], 'stroke-width': 3.2, 'stroke-linecap': 'round', pathLength: 1, 'stroke-dasharray': s.dash ? '0.02 0.015' : '1 1' }, g);
    const end = pts[80], lab = T(g, end[0] + 6, end[1], s.l || '', 12.5, 13, { 'text-anchor': 'start', fill: s.c || cols[i], 'font-weight': 600 });
    return { p, pts, lab, dash: s.dash }; });
  const ord = ser.filter(s => s.lab._s).map(s => ({ s, y: s.lab._y, h: wrap(s.lab._s, 13).length * 14.8 + 3 })).sort((a, b) => a.y - b.y);
  for (let i = 1; i < ord.length; i++) ord[i].y = Math.max(ord[i].y, ord[i - 1].y + (ord[i].h + ord[i - 1].h) / 2);
  if (ord.length) { const z = ord[ord.length - 1]; let lim = H - 16 - z.h / 2; for (let i = ord.length - 1; i >= 0; i--) { ord[i].y = Math.min(ord[i].y, lim); if (i) lim = ord[i].y - (ord[i].h + ord[i - 1].h) / 2; } }
  ord.forEach(q => put(q.s.lab, q.s.lab._s, q.s.lab._x, q.y));
  const dot = S('circle', { r: 6.5, fill: C, stroke: CARD, 'stroke-width': 2 }, g);
  return { P: 6.5, still: 4, f(t) { const k = ease(ph(t, .2, 3.4)) * (1 - ph(t, 6, 6.5));
    ser.forEach(s => { if (!s.dash) s.p.setAttribute('stroke-dashoffset', 1 - k); else s.p.setAttribute('opacity', k); s.lab.setAttribute('opacity', ph(k, .9, 1)); });
    const q = ser[0].pts[Math.round(k * 80)]; set(dot, { cx: q[0], cy: q[1], opacity: k > 0 ? 1 : 0 }); } };
};

K.net = (g, o) => {
  const labels = o.labels || [], n = o.n || labels.length || 10, r = rng(o.seed || 7), mode = o.mode || 'messages', cx = W / 2, cy = H / 2;
  const pos = []; let start = 0;
  if (mode === 'hub') { pos.push([cx, cy]); for (let i = 1; i < n; i++) { const a = (i - 1) / (n - 1) * TAU - Math.PI / 2; pos.push([cx + Math.cos(a) * 165, cy + Math.sin(a) * 105]); } }
  else for (let i = 0; i < n; i++) { const a = i / n * TAU - Math.PI / 2, j = labels.length ? 0 : (r() - .5) * 22; pos.push([cx + Math.cos(a) * (165 + j), cy + Math.sin(a) * (102 + j * .6)]); }
  const E = [];
  if (mode === 'hub') for (let i = 1; i < n; i++) E.push([0, i]);
  else { for (let i = 0; i < n; i++) E.push([i, (i + 1) % n]); for (let i = 0; i < n; i += 2) E.push([i, (i + Math.floor(n / 3)) % n]); if (mode !== 'collude') E.push([1, Math.floor(n / 2) + 1]); }
  const adj = pos.map(() => []); E.forEach(([a, b]) => { adj[a].push(b); adj[b].push(a); });
  const dist = pos.map(() => 99); dist[start] = 0; const q = [start]; while (q.length) { const u = q.shift(); for (const v of adj[u]) if (dist[v] > dist[u] + 1) { dist[v] = dist[u] + 1; q.push(v); } }
  const md = Math.max(...dist.filter(d => d < 99));
  const lines = E.map(([a, b]) => S('line', { x1: pos[a][0], y1: pos[a][1], x2: pos[b][0], y2: pos[b][1], stroke: MU, 'stroke-width': 1.6, opacity: .7 }, g));
  const pair = [1 % n, (Math.floor(n / 2) + 1) % n];
  const secret = mode === 'collude' ? S('path', { d: `M${pos[pair[0]][0]} ${pos[pair[0]][1]}Q${cx} ${cy - 10} ${pos[pair[1]][0]} ${pos[pair[1]][1]}`, fill: 'none', stroke: BAD, 'stroke-width': 3, 'stroke-dasharray': '6 6' }, g) : null;
  const rad = labels.length ? 28 : 12;
  const names = [], nodes = pos.map((p, i) => { const c = S('circle', { cx: p[0], cy: p[1], r: mode === 'hub' && i === 0 ? rad + 8 : rad, fill: CARD, stroke: A, 'stroke-width': 2.5 }, g); names[i] = labels[i] ? T(g, p[0], p[1], labels[i], 11, 9) : null; return c; });
  if (o.note) T(g, cx, mode === 'collude' ? cy + 30 : cy, o.note, 13, 18, { fill: mode === 'collude' ? BAD : MU, 'font-weight': 600 });
  const pk = Array.from({ length: mode === 'spread' || mode === 'cascade' ? 0 : 7 }, () => S('circle', { r: 5.5, fill: C }, g));
  const P = mode === 'spread' || mode === 'cascade' ? md * .9 + 2.6 : 6;
  return { P, still: P - 1, f(t) {
    if (mode === 'spread' || mode === 'cascade') {
      const col = mode === 'cascade' ? BAD : C;
      nodes.forEach((c, i) => { const on = t > dist[i] * .9 + .3; set(c, { fill: on ? col : CARD, stroke: on ? col : A }); if (names[i]) set(names[i], { fill: on ? CARD : INK, 'font-weight': on ? 600 : 400 }); });
      lines.forEach((l, j) => { const [a, b] = E[j], on = t > Math.max(dist[a], dist[b]) * .9 + .3; set(l, { stroke: on ? col : MU, 'stroke-width': on ? 2.6 : 1.6 }); });
      return; }
    pk.forEach((p, j) => { let e = E[(j * 5 + Math.floor(t / 1.5)) % E.length], k = (t / 1.5 + j * .37) % 1; if (mode === 'collude' && j < 2) { const a = pos[pair[0]], b = pos[pair[1]], kk = j ? 1 - k : k; set(p, { cx: (1 - kk) ** 2 * a[0] + 2 * (1 - kk) * kk * cx + kk * kk * b[0], cy: (1 - kk) ** 2 * a[1] + 2 * (1 - kk) * kk * (cy - 10) + kk * kk * b[1], fill: BAD }); return; }
      const [a, b] = j % 2 ? [e[1], e[0]] : e; set(p, { cx: lerp(pos[a][0], pos[b][0], k), cy: lerp(pos[a][1], pos[b][1], k) }); });
    if (secret) secret.setAttribute('stroke-dashoffset', -t * 20);
    if (mode === 'hub') set(nodes[0], { fill: Math.sin(t * 3) > 0 ? TINT : CARD });
    if (mode === 'collude') pair.forEach(i => set(nodes[i], { stroke: BAD, fill: TINT }));
  } };
};

K.matrix = (g, o) => {
  const R = o.rows, Cc = o.cols, nr = R.length, nc = Cc.length, lw = 110, cw = (W - lw - 10) / nc, top = 52, ch = (H - top - (o.note ? 34 : 10)) / nr;
  if (o.title) T(g, lw + (W - lw) / 2, 14, o.title, 12.5, 50, { fill: MU });
  Cc.forEach((c, j) => T(g, lw + j * cw + cw / 2, 36, c, 13, 16, { 'font-weight': 600, fill: A }));
  R.forEach((r, i) => T(g, lw - 10, top + i * ch + ch / 2, r, 13, 14, { 'text-anchor': 'end', 'font-weight': 600, fill: A }));
  const cells = [];
  R.forEach((r, i) => Cc.forEach((c, j) => { const rc = S('rect', { x: lw + j * cw + 3, y: top + i * ch + 3, width: cw - 6, height: ch - 6, rx: 8, fill: CARD, stroke: MU, 'stroke-width': 1.2 }, g);
    T(g, lw + j * cw + cw / 2, top + i * ch + ch / 2, o.cells[i][j], 13, Math.round(cw / 7.6)); cells.push({ rc, i, j }); }));
  if (o.note) T(g, W / 2, H - 15, o.note, 12.5, 64, { fill: MU });
  const hl = o.hl || [[0, 0]], P = hl.length * 1.8;
  return { P, still: P - .9, f(t) { const [hi, hj] = hl[Math.floor(t / 1.8) % hl.length];
    cells.forEach(c => { const on = c.i === hi && c.j === hj; set(c.rc, { fill: on ? TINT : CARD, stroke: on ? C : MU, 'stroke-width': on ? 3.5 : 1.2 }); }); } };
};

K.quad = (g, o, svg) => {
  const cx = W / 2, cy = H / 2, w = W / 2 - 22, h = H / 2 - 30, mk = arrowHead(svg);
  S('line', { x1: cx - w, y1: cy, x2: cx + w, y2: cy, stroke: MU, 'stroke-width': 1.5, 'marker-end': mk, 'marker-start': mk }, g);
  S('line', { x1: cx, y1: cy + h, x2: cx, y2: cy - h, stroke: MU, 'stroke-width': 1.5, 'marker-end': mk, 'marker-start': mk }, g);
  T(g, cx - w + 2, cy + 14, o.x[0], 11.5, 26, { 'text-anchor': 'start', fill: MU }); T(g, cx + w - 2, cy + 14, o.x[1], 11.5, 26, { 'text-anchor': 'end', fill: MU });
  T(g, cx + 8, cy + h + 14, o.y[0], 11.5, 30, { 'text-anchor': 'start', fill: MU }); T(g, cx + 8, cy - h - 14, o.y[1], 11.5, 30, { 'text-anchor': 'start', fill: MU });
  const pts = o.pts.map(([l, x, y], i) => { const X = cx + x * (w - 50), Y = cy - y * (h - 16);
    const c = S('circle', { r: 9, fill: i % 2 ? B : A, stroke: CARD, 'stroke-width': 2 }, g);
    const t = T(g, X, Y + (y > 0 ? -20 : 21), l, 12, 18, { 'font-weight': 600 }); return { c, t, X, Y }; });
  const P = pts.length * .9 + 2.4;
  return { P, still: P - .5, f(t) { pts.forEach((p, i) => { const k = ease(ph(t, i * .9, i * .9 + .8));
    set(p.c, { cx: lerp(cx, p.X, k), cy: lerp(cy, p.Y, k), r: Math.floor(t / .9) === i ? 12 : 9 }); p.t.setAttribute('opacity', k); }); } };
};

K.timeline = (g, o) => {
  const ev = o.ev, n = ev.length, y = H / 2 + 4, x0 = 26, x1 = W - 26;
  S('line', { x1: x0, y1: y, x2: x1, y2: y, stroke: MU, 'stroke-width': 2 }, g);
  const its = ev.map(([yr, lab], i) => { const x = n === 1 ? W / 2 : lerp(x0 + 22, x1 - 22, i / (n - 1)), up = i % 2 === 0;
    const c = S('circle', { cx: x, cy: y, r: 8, fill: CARD, stroke: A, 'stroke-width': 2.5 }, g);
    S('line', { x1: x, y1: y + (up ? -10 : 10), x2: x, y2: y + (up ? -30 : 30), stroke: MU }, g);
    const yt = T(g, x, y + (up ? 22 : -22), yr, 12, 10, { 'font-weight': 700, fill: A });
    const lt = T(g, x, y + (up ? -62 : 62), lab, 12, Math.max(9, Math.round((x1 - x0) / n / 6.2))); return { c, lt, x }; });
  const m = S('rect', { x: x0, y: y - 3, width: 0, height: 6, rx: 3, fill: C }, g), P = n * 1.1 + 2;
  return { P, still: P - .5, f(t) { const k = ph(t, 0, n * 1.1), X = lerp(x0, x1, k); m.setAttribute('width', X - x0);
    its.forEach((e, i) => { const on = X >= e.x - 2; e.lt.setAttribute('opacity', on ? 1 : .25); set(e.c, { fill: on ? C : CARD, r: on && X - e.x < 40 ? 11 : 8 }); }); } };
};

K.cycle = (g, o, svg) => {
  const st = o.stages, n = st.length, cx = W / 2, cy = H / 2 + 2, rx = 160, ry = 96, mk = arrowHead(svg);
  const pos = st.map((s, i) => { const a = i / n * TAU - Math.PI / 2; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry, a]; });
  pos.forEach((p, i) => { const a1 = p[2] + .32, a2 = pos[(i + 1) % n][2] + (i === n - 1 ? TAU : 0) - .32;
    S('path', { d: `M${cx + Math.cos(a1) * rx} ${cy + Math.sin(a1) * ry}A${rx} ${ry} 0 0 1 ${cx + Math.cos(a2) * rx} ${cy + Math.sin(a2) * ry}`, fill: 'none', stroke: MU, 'stroke-width': 2, 'marker-end': mk }, g); });
  if (o.center) T(g, cx, cy, o.center, 15, 16, { 'font-weight': 700, fill: A });
  const bw = n > 5 ? 92 : 108, bx = st.map((s, i) => box(g, pos[i][0], pos[i][1], bw, 46, s, 12.5));
  const dot = S('circle', { r: 7, fill: C }, g), P = n * 1.2;
  return { P, still: .1, f(t) { const a = (t / P) * TAU - Math.PI / 2; set(dot, { cx: cx + Math.cos(a) * rx * .62, cy: cy + Math.sin(a) * ry * .62 });
    const cur = Math.floor(t / 1.2 + .5) % n; bx.forEach((b, i) => set(b.r, { fill: i === cur ? TINT : CARD, 'stroke-width': i === cur ? 3.5 : 2 })); } };
};

K.scale = (g, o) => {
  const L = o.l.items, R = o.r.items, wl = o.w ? o.w[0] : L.map(() => 1), wr = o.w ? o.w[1] : R.map(() => 1), px = W / 2, py = 108, arm = 150;
  S('path', { d: `M${px} ${py}L${px - 34} ${H - 14}L${px + 34} ${H - 14}z`, fill: TINT, stroke: MU }, g);
  const beam = S('g', {}, g);
  S('rect', { x: px - arm - 10, y: py - 4, width: 2 * arm + 20, height: 8, rx: 4, fill: INK }, beam);
  S('circle', { cx: px, cy: py, r: 7, fill: C }, beam);
  const side = (items, sx, title) => { T(beam, sx, py - 22, title, 13.5, 18, { 'font-weight': 700, fill: A }); S('line', { x1: sx, y1: py, x2: sx, y2: py + 24, stroke: MU }, beam);
    return items.map((s, i) => { const gg = S('g', {}, beam); S('rect', { x: sx - 66, y: py + 26 + i * 30, width: 132, height: 26, rx: 6, fill: CARD, stroke: A, 'stroke-width': 1.5 }, gg); T(gg, sx, py + 39 + i * 30, s, 11.5, 22); return gg; }); };
  const gl = side(L, px - arm, o.l.t), gr = side(R, px + arm, o.r.t), m = Math.max(L.length, R.length), P = m * .8 + 3;
  return { P, still: P - 1, f(t) { let sl = 0, sr = 0;
    gl.forEach((e, i) => { const k = ph(t, i * .8, i * .8 + .5); e.setAttribute('opacity', k); sl += wl[i] * k; });
    gr.forEach((e, i) => { const k = ph(t, i * .8 + .4, i * .8 + .9); e.setAttribute('opacity', k); sr += wr[i] * k; });
    beam.setAttribute('transform', `rotate(${clamp((sr - sl) * 3.2, -9, 9)} ${px} ${py})`); } };
};

K.venn = (g, o) => {
  const n = o.sets.length, cy = H / 2 + 6, r = n === 3 ? 82 : 96;
  const home = n === 3 ? [[-58, -30], [58, -30], [0, 46]] : [[-62, 0], [62, 0]];
  const cs = o.sets.map((s, i) => { const c = S('circle', { r, fill: [A, C, B][i], 'fill-opacity': .22, stroke: [A, C, B][i], 'stroke-width': 2.5 }, g); return c; });
  const ls = o.sets.map((s, i) => T(g, 0, 0, s, 13, 12, { 'font-weight': 700 }));
  const mid = T(g, W / 2, cy + (n === 3 ? 4 : 0), o.mid || '', 13, 11, { 'font-weight': 700, fill: INK });
  return { P: 6, still: 3, f(t) { const k = ease(ph(t, 0, 2)) * (1 - ease(ph(t, 5, 6)));
    cs.forEach((c, i) => { const [hx, hy] = home[i], x = W / 2 + hx * (1 + (1 - k) * 1.1), y = cy + hy * (1 + (1 - k) * .4); set(c, { cx: x, cy: y });
      put(ls[i], o.sets[i], x + hx * .55, y + hy * .55); });
    mid.setAttribute('opacity', ph(k, .7, 1)); } };
};

K.tree = (g, o) => {
  const lv = [[{ t: o.root, x: W / 2, y: 34 }]], kids = o.kids || [];
  const l1 = kids.map((k, i) => ({ t: k.t || k, x: (i + .5) * W / kids.length, y: kids.some(k => k.kids) ? 128 : 190, p: lv[0][0], kids: k.kids || [] }));
  lv.push(l1); const l2 = [];
  l1.forEach((k, i) => k.kids.forEach((c, j) => { const span = W / kids.length; l2.push({ t: c, x: i * span + (j + .5) * span / k.kids.length, y: 226, p: k }); }));
  if (l2.length) lv.push(l2);
  const ls = [], bs = [];
  lv.forEach((L, d) => L.forEach(nd => { if (nd.p) { const ln = S('line', { x1: nd.p.x, y1: nd.p.y + 18, x2: nd.p.x, y2: nd.p.y + 18, stroke: MU, 'stroke-width': 2 }, g); ls.push({ ln, nd, d }); } }));
  lv.forEach((L, d) => L.forEach(nd => { const w = d === 0 ? 170 : Math.min(140, W / L.length - 8); const b = box(g, nd.x, nd.y, w, d === 2 ? 50 : 40, nd.t, d === 2 ? 11 : 12.5); bs.push({ b, d }); }));
  const P = lv.length * 1.2 + 2.5;
  return { P, still: P - 1, f(t) { ls.forEach(({ ln, nd, d }) => { const k = ease(ph(t, (d - 1) * 1.2 + .4, d * 1.2)); set(ln, { x2: lerp(nd.p.x, nd.x, k), y2: lerp(nd.p.y + 18, nd.y - 18, k) }); });
    bs.forEach(({ b, d }) => { const k = ph(t, d * 1.2 - .1, d * 1.2 + .3); b.r.setAttribute('opacity', d ? k : 1); b.t.setAttribute('opacity', d ? k : 1); }); } };
};

K.sieve = (g, o) => {
  const L = o.layers, n = L.length, x0 = 130, x1 = W - 14, top = 40, bot = H - 30, gap = (bot - top) / (n + 1), r = rng(o.seed || 3), catchP = o.catch || L.map(() => .5);
  if (o.top) T(g, (x0 + x1) / 2, 14, o.top, 12.5, 50, { fill: MU });
  L.forEach((s, i) => { const y = top + (i + 1) * gap; S('line', { x1: x0, y1: y, x2: x1, y2: y, stroke: A, 'stroke-width': 4, 'stroke-dasharray': '22 9', 'stroke-linecap': 'round' }, g); T(g, x0 - 10, y, s, 12.5, 17, { 'text-anchor': 'end', 'font-weight': 600 }); });
  S('line', { x1: x0, y1: bot + 6, x2: x1, y2: bot + 6, stroke: BAD, 'stroke-width': 2 }, g);
  const cnt = T(g, x0 - 10, bot + 6, '', 12.5, 17, { 'text-anchor': 'end', fill: BAD, 'font-weight': 700 });
  const ps = Array.from({ length: 26 }, (_, i) => { let stop = n; for (let j = 0; j < n; j++) if (r() < catchP[j]) { stop = j; break; }
    return { c: S('circle', { r: 5, fill: C }, g), x: x0 + 10 + r() * (x1 - x0 - 20), d: r() * 3.2, stop }; });
  const P = 6.5;
  return { P, still: 6, f(t) { let through = 0;
    ps.forEach(p => { const u = clamp((t - p.d) / 2.4), yEnd = p.stop < n ? top + (p.stop + 1) * gap - 6 : bot, y = lerp(top - 10, yEnd, u);
      set(p.c, { cx: p.x, cy: y, opacity: t < p.d ? 0 : 1, fill: p.stop < n ? (u >= 1 ? MU : C) : BAD }); if (u >= 1 && p.stop === n) through++; });
    put(cnt, (o.bottom || 'got through') + ': ' + through); } };
};

K.gauge = (g, o) => {
  const cx = W / 2, cy = H - 48, R = 150, z = o.zones, n = z.length, cols = [A, C, BAD, B];
  z.forEach((s, i) => { const a0 = Math.PI + i / n * Math.PI, a1 = Math.PI + (i + 1) / n * Math.PI;
    S('path', { d: `M${cx + Math.cos(a0) * R} ${cy + Math.sin(a0) * R}A${R} ${R} 0 0 1 ${cx + Math.cos(a1) * R} ${cy + Math.sin(a1) * R}`, fill: 'none', stroke: cols[i % 4], 'stroke-width': 24 }, g);
    const am = (a0 + a1) / 2; T(g, cx + Math.cos(am) * (R - 44), cy + Math.sin(am) * (R - 44), s, 12, 11, { 'font-weight': 600 }); });
  const nd = S('line', { x1: cx, y1: cy, x2: cx, y2: cy - R + 30, stroke: INK, 'stroke-width': 5, 'stroke-linecap': 'round' }, g);
  S('circle', { cx, cy, r: 10, fill: INK }, g);
  T(g, cx, cy + 28, o.label || '', 13.5, 50, { 'font-weight': 600 });
  const v = o.v || [.15, .85];
  return { P: 6, still: 2.5, f(t) { const k = ease(ph(t, .3, 2.5)) - ease(ph(t, 4, 5.8)), val = lerp(v[0], v[1], k), a = Math.PI + val * Math.PI;
    set(nd, { x2: cx + Math.cos(a) * (R - 32), y2: cy + Math.sin(a) * (R - 32) }); } };
};

K.swarm = (g, o) => {
  const mode = o.mode || 'converge', n = o.n || 36, r = rng(o.seed || 11), cx = W / 2, cy = H / 2;
  const ps = Array.from({ length: n }, (_, i) => ({ x: 20 + r() * (W - 40), y: 20 + r() * (H - 40), a: r() * TAU, s: .5 + r(), k: r(), c: S('circle', { r: 5, fill: i % 5 ? A : C }, g) }));
  let res, ring, lane = [];
  if (mode === 'converge' || mode === 'drift') { ring = S('circle', { cx, cy, r: 38, fill: 'none', stroke: C, 'stroke-width': 2.5, 'stroke-dasharray': '6 5' }, g); T(g, cx, cy - 52, o.target || 'goal', 13, 22, { 'font-weight': 700, fill: C }); }
  if (mode === 'commons') { res = S('circle', { cx, cy, r: 70, fill: TINT, stroke: A, 'stroke-width': 2 }, g); g.insertBefore(res, g.firstChild); T(g, cx, 14, o.target || 'shared resource', 13.5, 30, { 'font-weight': 700, fill: A }); }
  if (mode === 'race') { const ln = o.labels || ['Lab A', 'Lab B', 'Lab C', 'Lab D']; ln.forEach((l, i) => { const y = 64 + i * (H - 90) / ln.length; S('line', { x1: 80, y1: y, x2: W - 16, y2: y, stroke: MU, 'stroke-dasharray': '3 6' }, g); T(g, 70, y, l, 12.5, 10, { 'text-anchor': 'end' }); lane.push({ y, c: S('circle', { r: 9, fill: i % 2 ? B : A }, g), s: o.speeds ? o.speeds[i] : .8 + r() * .4 }); });
    ps.forEach(p => p.c.setAttribute('opacity', 0)); res = S('rect', { x: 80, y: 18, height: 12, rx: 6, fill: C }, g); T(g, 70, 24, o.target || 'safety work', 11.5, 12, { 'text-anchor': 'end', fill: C }); }
  if (o.label) T(g, W - 12, H - 14, o.label, 12, 40, { 'text-anchor': 'end', fill: MU });
  const P = 7;
  return { P, still: mode === 'drift' ? 5.5 : 3.5, f(t) {
    if (mode === 'race') { const k = ph(t, 0, 6); lane.forEach(l => set(l.c, { cx: 80 + (W - 110) * Math.min(1, (k * l.s) ** 1.6), cy: l.y })); res.setAttribute('width', Math.max(4, (W - 96) * (1 - k * .85))); return; }
    ps.forEach((p, i) => { let x, y;
      if (mode === 'converge') { const k = ease(ph(t, .4, 3.2)) * (1 - ease(ph(t, 5.6, 7))), tx = cx + Math.cos(p.a) * 26 * p.k, ty = cy + Math.sin(p.a) * 26 * p.k; x = lerp(p.x, tx, k); y = lerp(p.y, ty, k); }
      else if (mode === 'drift') { const k = (t / P) ** 1.5, d = 18 * p.k + k * 170 * p.s; x = cx + Math.cos(p.a + t * .2) * d; y = cy + Math.sin(p.a + t * .2) * d * .62; p.c.setAttribute('fill', d > 60 ? BAD : A); }
      else if (mode === 'commons') { const k = ph(t, 0, 5), a = p.a + t * p.s * .6, dart = Math.max(0, Math.sin(t * 2 * p.s + p.k * 9)); const rr = 70 * (o.managed ? .85 + .15 * Math.sin(t) : 1 - .8 * k); res.setAttribute('r', rr); const d = rr + 30 + 60 * p.k - dart * 50; x = cx + Math.cos(a) * d * 1.5; y = cy + Math.sin(a) * d * .85; }
      else { const a = t * .7 + p.k * 1.4; x = cx + Math.cos(a) * (120 + 30 * p.s) + Math.sin(t + i) * 8; y = cy + Math.sin(a * 2) * 70 + Math.cos(t + i) * 8; }
      set(p.c, { cx: clamp(x, 6, W - 6), cy: clamp(y, 6, H - 6) }); }); } };
};

K.stack = (g, o) => {
  const it = o.items, n = it.length, bh = Math.min(44, (H - 40) / n), bw = 250;
  if (o.label) T(g, W / 2, 14, o.label, 12.5, 60, { fill: MU });
  const bs = it.map((s, i) => { const gg = S('g', {}, g); S('rect', { x: W / 2 - bw / 2 + (i % 2) * 8 - 4, y: 0, width: bw, height: bh - 5, rx: 7, fill: i === n - 1 ? C : [A, B][i % 2], 'fill-opacity': i === n - 1 ? 1 : .2 + .1 * (i % 3), stroke: [A, B][i % 2], 'stroke-width': 1.6 }, gg); T(gg, W / 2 + (i % 2) * 8 - 4, (bh - 5) / 2, s, 13, 34, { 'font-weight': 600 }); return { gg, y: H - 8 - (i + 1) * bh }; });
  const P = n * .7 + 2.5;
  return { P, still: P - .6, f(t) { bs.forEach((b, i) => { const k = ph(t, i * .7, i * .7 + .55), kk = k * k; b.gg.setAttribute('transform', `translate(0 ${lerp(-60, b.y, kk)})`); b.gg.setAttribute('opacity', k > 0 ? 1 : 0); }); } };
};

K.split = (g, o) => {
  const pw = W / 2 - 12, cols = [{ ...o.a, x: 6 }, { ...o.b, x: W / 2 + 6 }], items = [];
  cols.forEach((c, j) => { S('rect', { x: c.x, y: 4, width: pw, height: H - 8, rx: 12, fill: CARD, stroke: j ? C : A, 'stroke-width': 2 }, g);
    T(g, c.x + pw / 2, 26, c.t, 15, 22, { 'font-weight': 700, fill: j ? C : A });
    const m = c.pts.length; c.pts.forEach((s, i) => items.push({ e: T(g, c.x + pw / 2, 64 + i * (H - 76) / m + 12, s, 12.5, 25), j, i })); });
  items.sort((a, b) => a.i - b.i || a.j - b.j);
  const vs = T(g, W / 2, H / 2, o.vs ?? 'vs', 12, 6, { fill: MU, 'font-weight': 700 });
  const P = items.length * .65 + 2.6;
  return { P, still: P - .5, f(t) { items.forEach((it, i) => { const k = ph(t, i * .65, i * .65 + .45); it.e.setAttribute('opacity', k); it.e.setAttribute('transform', `translate(0 ${(1 - k) * 8})`); }); vs.setAttribute('opacity', .5 + .5 * Math.sin(t * 3)); } };
};

K.grid = (g, o) => {
  const cols = o.cols || 20, rows = o.rows || 5, tot = cols * rows, on = Math.round((o.on ?? .3) * tot), r = rng(o.seed || 5), cw = (W - 20) / cols, ch = (H - 80) / rows;
  const order = [...Array(tot).keys()]; if (o.mode !== 'sweep') for (let i = tot - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
  const rank = []; order.forEach((c, i) => rank[c] = i);
  const ds = Array.from({ length: tot }, (_, i) => S('circle', { cx: 10 + (i % cols + .5) * cw, cy: 14 + (Math.floor(i / cols) + .5) * ch, r: Math.min(cw, ch) * .34, fill: TINT }, g));
  const big = T(g, W / 2, H - 42, '', 24, 30, { 'font-weight': 800, fill: A }), lab = T(g, W / 2, H - 15, o.label || '', 12.5, 60, { fill: MU });
  return { P: 6, still: 3.5, f(t) { const k = ease(ph(t, .2, 3)) * (1 - ph(t, 5.4, 6)), m = Math.round(k * on);
    ds.forEach((d, i) => d.setAttribute('fill', rank[i] < m ? (o.bad ? BAD : A) : TINT));
    put(big, o.fmt ? o.fmt(m, tot) : `${Math.round(m / tot * 100)}%`); } };
};

K.orbit = (g, o) => {
  const cx = W / 2, cy = H / 2, sats = o.sats, n = sats.length;
  [1, 2].forEach(k => S('ellipse', { cx, cy, rx: k * 64 + 40, ry: k * 44 + 24, fill: 'none', stroke: MU, 'stroke-dasharray': '3 5' }, g));
  const ls = sats.map(() => S('line', { x1: cx, y1: cy, stroke: A, 'stroke-width': 1.2, opacity: .5 }, g));
  S('circle', { cx, cy, r: 46, fill: TINT, stroke: C, 'stroke-width': 3 }, g); T(g, cx, cy, o.center, 12.5, 11, { 'font-weight': 700 });
  const ss = sats.map((s, i) => { const gg = S('g', {}, g); S('rect', { x: -48, y: -15, width: 96, height: 30, rx: 15, fill: CARD, stroke: i % 2 ? B : A, 'stroke-width': 2 }, gg); T(gg, 0, 0, s, 11.5, 15); return { gg, rr: i % 2 ? 2 : 1, a0: i / n * TAU, sp: 1 }; });
  return { P: 26, still: 1, f(t) { ss.forEach((s, i) => { const a = s.a0 + t * TAU / 26, x = cx + Math.cos(a) * (s.rr * 64 + 40), y = cy + Math.sin(a) * (s.rr * 44 + 24);
    s.gg.setAttribute('transform', `translate(${x} ${y})`); set(ls[i], { x2: x, y2: y, opacity: .25 + .5 * (Math.sin(t * 2 + i) * .5 + .5) }); }); } };
};

K.domino = (g, o) => {
  const it = o.items, n = it.length, gap = (W - 76) / n, th = 84, tw = 20, base = H - 84;
  S('line', { x1: 10, y1: base, x2: W - 10, y2: base, stroke: MU, 'stroke-width': 2 }, g);
  const ds = it.map((s, i) => { const x = 12 + i * gap + gap / 2 - tw / 2, gg = S('g', {}, g);
    S('rect', { x, y: base - th, width: tw, height: th, rx: 4, fill: i === 0 ? C : A, 'fill-opacity': i === 0 ? 1 : .8 }, gg);
    T(g, x + tw / 2, base + 28, s, 11.5, Math.max(8, Math.round(gap / 6.4))); return { gg, x }; });
  if (o.stop != null) { const x = ds[o.stop].x - 12; S('rect', { x: x - 5, y: base - th - 10, width: 9, height: th + 10, rx: 3, fill: C }, g); T(g, x, base - th - 22, o.stopText || 'circuit breaker', 12, 20, { fill: C, 'font-weight': 700 }); }
  const end = o.stop != null ? o.stop : n, P = end * .45 + 3;
  return { P, still: P - 1, f(t) { ds.forEach((d, i) => { const ang = i < end ? 68 * ease(ph(t, .3 + i * .45, .3 + i * .45 + .5)) : 0;
    d.gg.setAttribute('transform', `rotate(${Math.min(ang, i < end - 1 || o.stop == null ? 68 : 40)} ${d.x + tw} ${base})`); }); } };
};

K.signal = (g, o) => {
  const N = 220, r = rng(o.seed || 9), base = [], th = o.th ?? .7, y0 = H - 40, h = H - 80;
  for (let i = 0; i < N; i++) base.push(.32 + .1 * Math.sin(i * .21) + .06 * Math.sin(i * .67) + (r() - .5) * .14);
  const spikes = o.spikes || [[30, 1], [85, 0], [140, 1], [190, 0]];
  spikes.forEach(([i, real]) => { for (let d = -3; d <= 3; d++) base[(i + d + N) % N] += (real ? .5 : .43) * Math.exp(-(d * d) / 3); });
  const ty = y0 - th * h;
  S('line', { x1: 10, y1: ty, x2: W - 10, y2: ty, stroke: C, 'stroke-width': 2, 'stroke-dasharray': '7 5' }, g);
  T(g, 12, H - 14, '- - ' + (o.label || 'alert threshold'), 12.5, 46, { 'text-anchor': 'start', fill: C, 'font-weight': 600 });
  const path = S('path', { fill: 'none', stroke: A, 'stroke-width': 2.6, 'stroke-linejoin': 'round' }, g);
  const marks = spikes.map(([, real]) => ({ c: S('circle', { r: 9, fill: 'none', stroke: real ? BAD : MU, 'stroke-width': 3 }, g), t: T(g, 0, 0, real ? (o.real || 'real') : (o.fake || 'false alarm'), 11.5, 14, { fill: real ? BAD : MU, 'font-weight': 700 }) }));
  const win = 110, dx = (W - 20) / win;
  return { P: N / 22, still: 2, f(t) { const off = t * 22;
    let d = ''; for (let j = 0; j <= win; j++) { const v = base[Math.floor(off + j) % N]; d += (j ? 'L' : 'M') + (10 + j * dx).toFixed(1) + ' ' + (y0 - clamp(v, 0, 1.1) * h).toFixed(1); }
    path.setAttribute('d', d);
    spikes.forEach(([i], k) => { let j = ((i - off) % N + N) % N, vis = j <= win, x = 10 + j * dx, y = y0 - clamp(base[i], 0, 1.1) * h; set(marks[k].c, { cx: x, cy: y, opacity: vis && base[i] > th ? 1 : 0 }); put(marks[k].t, marks[k].t._s, clamp(x, 44, W - 44), Math.max(20, y - 26)); marks[k].t.setAttribute('opacity', vis && base[i] > th ? 1 : 0); }); } };
};

K.radar = (g, o) => {
  const ax = o.axes, n = ax.length, cx = W / 2, cy = H / 2 + 6, R = 100, pr = o.prof;
  const pt = (i, v) => { const a = i / n * TAU - Math.PI / 2; return [cx + Math.cos(a) * R * v, cy + Math.sin(a) * R * v]; };
  [.33, .66, 1].forEach(k => S('polygon', { points: ax.map((_, i) => pt(i, k).join(',')).join(' '), fill: 'none', stroke: MU, opacity: .5 }, g));
  ax.forEach((s, i) => { const p = pt(i, 1), q = pt(i, 1.22); S('line', { x1: cx, y1: cy, x2: p[0], y2: p[1], stroke: MU, opacity: .5 }, g); T(g, q[0], q[1], s, 12, 13, { 'font-weight': 600 }); });
  const poly = S('polygon', { fill: A, 'fill-opacity': .25, stroke: A, 'stroke-width': 3, 'stroke-linejoin': 'round' }, g);
  const tt = T(g, 12, 26, '', 13.5, 15, { 'text-anchor': 'start', 'font-weight': 700, fill: A });
  const P = pr.length * 2.4;
  return { P, still: .9, f(t) { const i = Math.floor(t / 2.4) % pr.length, j = (i + 1) % pr.length, k = ease(ph(t % 2.4, 1.5, 2.4));
    poly.setAttribute('points', ax.map((_, a) => pt(a, lerp(pr[i].v[a], pr[j].v[a], k)).join(',')).join(' ')); put(tt, k > .5 ? pr[j].t : pr[i].t); } };
};

K.clock = (g, o) => {
  const cx = W / 2 - 80, cy = H / 2, R = 96;
  S('circle', { cx, cy, r: R, fill: CARD, stroke: A, 'stroke-width': 3 }, g);
  for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; S('line', { x1: cx + Math.cos(a) * (R - 10), y1: cy + Math.sin(a) * (R - 10), x2: cx + Math.cos(a) * (R - 3), y2: cy + Math.sin(a) * (R - 3), stroke: MU, 'stroke-width': 2 }, g); }
  const wedge = S('path', { fill: C, 'fill-opacity': .55 }, g);
  const big = T(g, W / 2 + 90, cy - 18, '', 30, 12, { 'font-weight': 800, fill: A }), lab = T(g, W / 2 + 90, cy + 30, o.label || '', 13, 20, { fill: MU });
  const [f0, f1] = o.frac || [.9, .1], [l0, l1] = o.labels || ['', ''];
  return { P: 6, still: 3.8, f(t) { const k = ease(ph(t, .5, 3.5)) * (1 - ease(ph(t, 5.2, 6))), fr = lerp(f0, f1, k), a = -Math.PI / 2 + fr * TAU;
    wedge.setAttribute('d', `M${cx} ${cy}L${cx} ${cy - R + 12}A${R - 12} ${R - 12} 0 ${fr > .5 ? 1 : 0} 1 ${cx + Math.cos(a) * (R - 12)} ${cy + Math.sin(a) * (R - 12)}z`);
    put(big, k > .5 ? l1 : l0); } };
};

K.counter = (g, o) => {
  const seq = o.seq || [[o.from, ''], [o.to, o.sub || '']];
  const big = T(g, W / 2, H / 2 - 18, '', 64, 20, { 'font-weight': 800, fill: A });
  const sub = T(g, W / 2, H / 2 + 44, '', 14, 46, { fill: INK });
  S('rect', { x: 60, y: H - 34, width: W - 120, height: 10, rx: 5, fill: TINT }, g);
  const bar = S('rect', { x: 60, y: H - 34, width: 0, height: 10, rx: 5, fill: C }, g);
  if (o.top) T(g, W / 2, 22, o.top, 13, 56, { fill: MU });
  const n = seq.length, step = 2.2, mx = o.max ?? Math.max(...seq.map(s => Math.abs(s[0])));
  return { P: n * step + 1, still: n * step - .2, f(t) { const i = Math.min(Math.floor(t / step), n - 1), j = Math.max(i - 1, 0), k = ease(ph(t - i * step, 0, 1.2)), v = i === 0 ? seq[0][0] : lerp(seq[j][0], seq[i][0], k);
    put(big, (o.pre || '') + (o.d != null ? v.toFixed(o.d) : Math.round(v).toLocaleString()) + (o.suf || ''));
    put(sub, seq[i][1]); bar.setAttribute('width', (W - 120) * clamp(Math.abs(v) / mx)); } };
};

/* chat: a conversation appears message by message; a flagged message is marked as the problem */
K.chat = (g, o) => {
  const ms = o.msgs, sz = 12.5, lh = 15; let y = o.title ? 34 : 10;
  if (o.title) T(g, W / 2, 14, o.title, 12.5, 60, { fill: MU });
  const need = ms.reduce((s, m) => s + wrap(m[1], 40).length * lh + 25, 0), gap = Math.max(5, Math.min(18, (H - y - 6 - need) / ms.length + 7));
  const bs = ms.map(([who, text, flag]) => { const n = wrap(text, 40).length, h = n * lh + 16, w = Math.min(290, Math.max(70, Math.max(...wrap(text, 40).map(l => [...l].reduce((n, c) => n + (c.charCodeAt(0) > 0x2E7F ? 2 : 1), 0))) * 6.6 + 24)), x = who ? W - 12 - w : 12, gg = S('g', {}, g);
    if (who === 2) { T(gg, W / 2, y + h / 2, text, sz, 52, { fill: flag ? BAD : MU, 'font-weight': 600 }); y += h + gap; return { gg, who }; }
    S('rect', { x, y, width: w, height: h, rx: 12, fill: who ? TINT : CARD, stroke: flag ? BAD : who ? C : A, 'stroke-width': flag ? 3 : 1.8 }, gg);
    T(gg, x + w / 2, y + h / 2, text, sz, 40, flag ? { fill: BAD, 'font-weight': 600 } : {});
    const nm = (o.who || [])[who]; if (nm) T(gg, who ? x - 8 : x + w + 8, y + h / 2, nm, 11.5, 12, { 'text-anchor': who ? 'end' : 'start', fill: MU, 'font-weight': 600 });
    y += h + gap; return { gg, who }; });
  const P = ms.length * 1.2 + 2.8;
  return { P, still: P - 1, f(t) { bs.forEach((b, i) => { const k = ease(ph(t, i * 1.2, i * 1.2 + .5)) * (1 - ph(t, P - .4, P)); b.gg.setAttribute('opacity', k); b.gg.setAttribute('transform', b.who === 2 ? `translate(0 ${(1 - k) * 12})` : `translate(${(b.who ? 1 : -1) * (1 - k) * 26} 0)`); }); } };
};

/* nn: a small network lights up layer by layer; modes forward, ablate, steer, probe */
K.nn = (g, o) => {
  const L = o.layers || [4, 5, 5, 3], n = L.length, mode = o.mode || 'forward', x0 = o.in ? 104 : 40, x1 = W - (o.out ? 112 : 40), yT = 34, yB = H - 34;
  const hot = o.hot || L.map((c, i) => i % 2 ? [0, 2].filter(v => v < c) : [1]), alt = o.alt || hot;
  const pos = L.map((c, i) => Array.from({ length: c }, (_, j) => [lerp(x0, x1, i / (n - 1)), lerp(yT, yB, (j + .5) / c)]));
  const E = []; for (let i = 0; i < n - 1; i++) pos[i].forEach((a, p) => pos[i + 1].forEach((b, q) => E.push({ e: S('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: MU, 'stroke-width': 1, opacity: .28 }, g), i, p, q })));
  const N = pos.map(l => l.map(p => S('circle', { cx: p[0], cy: p[1], r: 11, fill: CARD, stroke: A, 'stroke-width': 2 }, g)));
  const outs = (o.out || []).map((s, j) => pos[n - 1][j] && T(g, x1 + 18, pos[n - 1][j][1], s, 12, 14, { 'text-anchor': 'start', 'font-weight': 600 }));
  (o.in || []).forEach((s, j) => pos[0][j] && T(g, x0 - 18, pos[0][j][1], s, 12, 13, { 'text-anchor': 'end' }));
  const at = o.at || [1, hot[1][0]], m = pos[at[0]][at[1]];
  const mark = S('g', { opacity: 0 }, g);
  if (mode === 'ablate') S('path', { d: `M${m[0] - 13} ${m[1] - 13}L${m[0] + 13} ${m[1] + 13}M${m[0] + 13} ${m[1] - 13}L${m[0] - 13} ${m[1] + 13}`, stroke: BAD, 'stroke-width': 4.5, 'stroke-linecap': 'round' }, mark);
  if (mode === 'steer') S('path', { d: `M${m[0]} 6L${m[0]} ${m[1] - 15}M${m[0] - 7} ${m[1] - 24}L${m[0]} ${m[1] - 14}L${m[0] + 7} ${m[1] - 24}`, stroke: C, 'stroke-width': 4, fill: 'none', 'stroke-linecap': 'round' }, mark);
  if (mode === 'probe') S('circle', { cx: m[0], cy: m[1], r: 19, fill: 'none', stroke: C, 'stroke-width': 4 }, mark);
  const note = T(g, W / 2, H - 12, '', 13, 60, { 'font-weight': 700, fill: A });
  const two = mode === 'ablate' || mode === 'steer', half = n * .7 + 1.8, P = two ? half * 2 : half + (mode === 'probe' ? 1.6 : .6);
  return { P, still: P - .7, f(t) { const second = two && t >= half, u = second ? t - half : t, path = second ? alt : hot;
    const on = (i, j) => path[i].includes(j) && u > i * .7 + .1;
    N.forEach((l, i) => l.forEach((c, j) => { const dead = mode === 'ablate' && second && i === at[0] && j === at[1]; set(c, { fill: dead ? CARD : on(i, j) ? (second ? C : A) : CARD, r: on(i, j) && !dead ? 12.5 : 11 }); }));
    E.forEach(({ e, i, p, q }) => { const h = on(i, p) && path[i + 1].includes(q); set(e, { stroke: h ? (second ? C : A) : MU, 'stroke-width': h ? 3 : 1, opacity: h ? .95 : .28 }); });
    outs.forEach((s, j) => s && s.setAttribute('opacity', on(n - 1, j) ? 1 : .35));
    mark.setAttribute('opacity', mode === 'probe' ? ph(t, at[0] * .7 + .5, at[0] * .7 + 1) : second ? 1 : 0);
    put(note, second ? (o.note2 || '') : mode === 'probe' && t < at[0] * .7 + .8 ? '' : (o.note || '')); } };
};

/* pixels: an image, a change to it and the label a classifier gives; modes attack, saliency */
K.pixels = (g, o) => {
  const M = ['............', '.##......##.', '.###....###.', '.##########.', '.##########.', '.##.####.##.', '.##########.', '.####..####.', '.###.##.###.', '..########..', '...######...', '............'];
  const q = 18, x0 = 16, y0 = 32, r = rng(o.seed || 4), sal = o.mode === 'saliency', cs = [];
  M.forEach((row, i) => [...row].forEach((ch, j) => { const e = S('rect', { x: x0 + j * q, y: y0 + i * q, width: q - 1, height: q - 1, fill: ch === '#' ? A : TINT }, g), key = (i < 3 && ch === '#') || (i >= 5 && i <= 8 && j > 2 && j < 9);
    cs.push({ v: S('rect', { x: x0 + j * q, y: y0 + i * q, width: q - 1, height: q - 1, fill: sal ? C : r() > .5 ? C : B, opacity: 0 }, g), k: sal ? (key ? .55 + .45 * r() : .08 * r()) : r() * .34 }); }));
  T(g, x0 + 6 * q, 16, o.top || 'input image', 12.5, 34, { fill: MU });
  const X = 342, l1 = T(g, X, 82, 'the model says', 12.5, 24, { fill: MU }), big = T(g, X, 116, '', 21, 14, { 'font-weight': 800, fill: A }), sub = T(g, X, 148, '', 14, 22), note = T(g, X, 210, '', 12.5, 24, { fill: MU });
  return { P: 7, still: 5, f(t) { const k = ease(ph(t, 1.6, 3)) * (1 - ease(ph(t, 6.3, 7))); cs.forEach(c => c.v.setAttribute('opacity', k * c.k));
    const f = k > .6 && !sal; put(big, f ? o.after[0] : o.before[0]); big.setAttribute('fill', f ? BAD : A); put(sub, f ? o.after[1] : o.before[1]); put(note, k > .3 ? (o.note || '') : (o.note0 || '')); } };
};

/* vectors: more features than dimensions, packed as directions in a plane */
K.vectors = (g, o) => {
  const F2 = o.features, n = F2.length, cx = W / 2 - (o.side ? 70 : 0), cy = H / 2 + 4, R = 88;
  S('line', { x1: cx - 112, y1: cy, x2: cx + 112, y2: cy, stroke: MU, 'stroke-dasharray': '3 5' }, g); S('line', { x1: cx, y1: cy - 112, x2: cx, y2: cy + 112, stroke: MU, 'stroke-dasharray': '3 5' }, g);
  const vs = F2.map((s, i) => ({ l: S('line', { x1: cx, y1: cy, stroke: [A, C, B][i % 3], 'stroke-width': 4.5, 'stroke-linecap': 'round' }, g), c: S('circle', { r: 7, fill: [A, C, B][i % 3] }, g), t: T(g, 0, 0, s, 12.5, 12, { 'font-weight': 700 }) }));
  const cap = T(g, o.side ? W - 78 : W / 2, o.side ? cy : H - 8, '', 13, o.side ? 20 : 60, { fill: MU, 'font-weight': 600 });
  const P = 8; return { P, still: 6, f(t) { const k = ease(ph(t, 2.2, 4)) * (1 - ease(ph(t, 7.2, 8)));
    vs.forEach((v, i) => { const a0 = i < 2 ? -Math.PI / 2 + i * Math.PI / 2 : -Math.PI / 4, a1 = -Math.PI / 2 + i / n * TAU, a = lerp(a0, a1, k), len = R * (i < 2 ? 1 : k), hot = k > .95 && Math.floor(t * 1.6) % n === i;
      const x = cx + Math.cos(a) * len, y = cy + Math.sin(a) * len; set(v.l, { x2: x, y2: y, 'stroke-width': hot ? 7.5 : 4.5, opacity: i < 2 ? 1 : k }); set(v.c, { cx: x, cy: y, r: hot ? 10 : 7, opacity: i < 2 ? 1 : k });
      put(v.t, v.t._s, cx + Math.cos(a) * (len + 34), cy + Math.sin(a) * (len + 20)); v.t.setAttribute('opacity', i < 2 ? 1 : k); });
    put(cap, k > .5 ? (o.after || '') : (o.before || '')); } };
};

/* pulse: a signal crosses a gap and returns while a counter runs */
K.pulse = (g, o) => {
  const y = 136, xa = 66, xb = W - 66;
  S('line', { x1: xa, y1: y, x2: xb, y2: y, stroke: MU, 'stroke-dasharray': '3 7' }, g);
  [[xa, o.l, A], [xb, o.r, B]].forEach(([x, s, c]) => { S('circle', { cx: x, cy: y, r: 34, fill: TINT, stroke: c, 'stroke-width': 3 }, g); T(g, x, y, s, 13, 9, { 'font-weight': 700 }); });
  const wv = [0, 1, 2].map(i => S('circle', { cy: y, r: 9 + i * 7, fill: i ? 'none' : C, stroke: C, 'stroke-width': 2.5, opacity: 1 - i * .33 }, g));
  const big = T(g, W / 2, 48, '', 30, 26, { 'font-weight': 800, fill: A }), sub = T(g, W / 2, 224, '', 13.5, 54), P = 8;
  return { P, still: 3.2, f(t) { const k = clamp(t / 6.6), go = k < .5, u = go ? k * 2 : 2 - k * 2; wv.forEach(w => set(w, { cx: lerp(xa + 40, xb - 40, u) }));
    put(big, `${(k * o.time).toFixed(o.d ?? 0)} ${o.unit}`); put(sub, k >= 1 ? (o.done || '') : go ? (o.out || '') : (o.back || '')); } };
};

/* share: a ring split into parts that change from one state to another */
K.share = (g, o) => {
  const cx = 128, cy = H / 2 + 8, R = 82, n = o.parts.length, cols = [A, C, B, MU, INK], s0 = o.parts.reduce((s, p) => s + p[1], 0), s1 = o.parts.reduce((s, p) => s + p[2], 0), len = TAU * R;
  const tt = T(g, W / 2, 14, '', 13.5, 56, { 'font-weight': 700, fill: A });
  const ps = o.parts.map((p, i) => { const y = cy + (i - (n - 1) / 2) * Math.min(42, 200 / n); S('rect', { x: 248, y: y - 8, width: 16, height: 16, rx: 4, fill: cols[i] }, g); T(g, 272, y, p[0], 12.5, 17, { 'text-anchor': 'start' });
    return { e: S('circle', { cx, cy, r: R, fill: 'none', stroke: cols[i], 'stroke-width': 42, transform: `rotate(-90 ${cx} ${cy})` }, g), v: T(g, W - 8, y, '', 13.5, 8, { 'text-anchor': 'end', 'font-weight': 700 }), a: p[1] / s0, b: p[2] / s1 }; });
  return { P: 7, still: 5, f(t) { const k = ease(ph(t, 1.8, 3.6)) * (1 - ease(ph(t, 6.2, 7))); let c = 0;
    ps.forEach(p => { const v = lerp(p.a, p.b, k); set(p.e, { 'stroke-dasharray': `${Math.max(0, v * len - 2.5)} ${len}`, 'stroke-dashoffset': -c * len }); put(p.v, Math.round(v * 100) + '%'); c += v; }); put(tt, k > .5 ? o.to : o.from); } };
};

/* runs: many attempts at a long task; each step can fail, so few reach the end */
K.runs = (g, o) => {
  const n = o.n || 10, steps = o.steps || 100, p = o.p ?? .99, r = rng(o.seed || 2), x0 = 62, x1 = W - 16, top = 26, rh = (H - 76) / n;
  const rs = Array.from({ length: n }, (_, i) => { let s = 0; while (s < steps && r() < p) s++; const y = top + (i + .5) * rh; T(g, x0 - 8, y, (o.row || 'Run') + ' ' + (i + 1), 11, 12, { 'text-anchor': 'end', fill: MU });
    S('rect', { x: x0, y: y - rh * .3, width: x1 - x0, height: rh * .6, rx: 3, fill: TINT }, g); return { b: S('rect', { x: x0, y: y - rh * .3, width: 0, height: rh * .6, rx: 3, fill: A }, g), x: T(g, 0, y, '×', 17, 2, { fill: BAD, 'font-weight': 800 }), s, y }; });
  T(g, x0, 12, 'step 1', 11.5, 12, { 'text-anchor': 'start', fill: MU }); T(g, x1, 12, `step ${steps}`, 11.5, 12, { 'text-anchor': 'end', fill: MU });
  const sum = T(g, W / 2, H - 32, '', 16, 60, { 'font-weight': 800, fill: A }); T(g, W / 2, H - 10, o.label || '', 12.5, 64, { fill: MU });
  return { P: 7.5, still: 6.5, f(t) { const at = ph(t, .2, 5) * steps; let ok = 0; rs.forEach(q => { const v = Math.min(at, q.s), dead = q.s < steps && at > q.s; set(q.b, { width: v / steps * (x1 - x0), fill: dead ? MU : A }); put(q.x, '×', x0 + v / steps * (x1 - x0) + 7, q.y); q.x.setAttribute('opacity', dead ? 1 : 0); if (!dead) ok++; });
    put(sum, `${ok} of ${n} ${at >= steps ? 'finished without an error' : 'still going'}`); } };
};

/* scatter: points and a fitted line or boundary; modes fit, boundary, margin, shift */
K.scatter = (g, o, svg) => {
  const mode = o.mode || 'boundary', r = rng(o.seed || 6), x0 = 44, y0 = H - 36, w = W - 64, h = H - 62, mk = arrowHead(svg), n = o.n || 34, X = v => x0 + v * w, Y = v => y0 - v * h;
  S('line', { x1: x0, y1: y0, x2: x0 + w + 8, y2: y0, stroke: MU, 'stroke-width': 1.5, 'marker-end': mk }, g); S('line', { x1: x0, y1: y0, x2: x0, y2: y0 - h - 8, stroke: MU, 'stroke-width': 1.5, 'marker-end': mk }, g);
  T(g, x0 + w / 2, H - 14, o.x || '', 12.5, 40, { fill: MU }); T(g, 16, y0 - h / 2, o.y || '', 12.5, 30, { fill: MU, transform: `rotate(-90 16 ${y0 - h / 2})` });
  const ps = Array.from({ length: n }, (_, i) => { const c = i % 2, a = r(), b = r(); let x, y; if (mode === 'fit') { x = .05 + .9 * a; y = .12 + .7 * x + (b - .5) * .22; } else { x = (c ? .58 : .06) + a * .34; y = (c ? .5 : .08) + b * .4; }
    return { e: S('circle', { r: 5.5, fill: mode === 'fit' ? A : c ? C : A }, g), x, y, c }; });
  const band = mode === 'margin' ? S('polygon', { fill: C, 'fill-opacity': .16 }, g) : null, ln = S('line', { stroke: INK, 'stroke-width': 3.4, 'stroke-linecap': 'round' }, g), lab = T(g, x0 + 10, 12, '', 13, 56, { 'text-anchor': 'start', 'font-weight': 700, fill: A });
  return { P: 7, still: 4.6, f(t) { const k = ease(ph(t, .5, 3)) * (1 - ease(ph(t, 6.3, 7))), s = mode === 'shift' ? ease(ph(t, 3.2, 4.4)) * (1 - ease(ph(t, 6.3, 7))) : 0; let L;
    if (mode === 'fit') L = [0, lerp(.5, .12, k), 1, lerp(.5, .82, k)]; else if (mode === 'margin') L = [lerp(.05, .31, k), lerp(.35, .96, k), lerp(.95, .75, k), lerp(.6, .02, k)]; else L = [lerp(.05, .28, k), lerp(.35, .96, k), lerp(.95, .72, k), lerp(.6, .02, k)];
    set(ln, { x1: X(L[0]), y1: Y(L[1]), x2: X(L[2]), y2: Y(L[3]) });
    if (band) { const d = .13 * k; band.setAttribute('points', [[L[0] - d, L[1]], [L[2] - d, L[3]], [L[2] + d, L[3]], [L[0] + d, L[1]]].map(([a, b]) => X(a) + ',' + Y(b)).join(' ')); }
    let bad = 0; ps.forEach(p => { const x = p.x + s * (p.c ? -.26 : .2), y = p.y + s * (p.c ? -.16 : .1), side = (x - L[0]) / (L[2] - L[0]) , yl = L[1] + side * (L[3] - L[1]), right = y > yl, wrong = mode !== 'fit' && k > .97 && right !== !!p.c; if (wrong) bad++; set(p.e, { cx: X(x), cy: Y(y), stroke: wrong ? BAD : 'none', 'stroke-width': 3 }); });
    put(lab, s > .5 ? `${o.after || 'After the shift'}: ${bad} wrong` : k > .97 ? (o.label || '') : (o.start || 'fitting…')); } };
};

/* ------------------------------------------------------------------ runtime */
const live = new Set(), all = [];
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
let t0 = performance.now();
function mount(holder, spec) {
  const [kind, o] = spec, svg = S('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img' });
  holder.appendChild(svg);
  const g = S('g', {}, svg);
  let anim; try { anim = K[kind](g, o, svg); } catch (e) { console.error(kind, e); T(g, W / 2, H / 2, 'Figure failed to draw', 14, 40); return; }
  const rec = { anim, paused: false, off: Math.random() * 3, el: holder };
  anim.f(anim.still ?? anim.P * .75);
  all.push(rec); holder._rec = rec;
  return rec;
}
const io = new IntersectionObserver(es => es.forEach(e => { const r = e.target._rec; if (!r) return; e.isIntersecting ? live.add(r) : live.delete(r); }), { rootMargin: '80px' });
function loop(now) {
  if (!reduce.matches) for (const r of live) if (!r.paused) { r.anim.f(((now - t0) / 1000 + r.off) % r.anim.P); }
  requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
window.Explainer = {
  mount(holder, spec) { const r = mount(holder, spec); if (r) io.observe(holder); return r; },
  unmountAll() { all.forEach(r => io.unobserve(r.el)); all.length = 0; live.clear(); },
  kinds: Object.keys(K),
};
}
