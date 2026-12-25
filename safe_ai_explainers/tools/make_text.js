/* Writes ../all_subsections.md from the data files. Run: node tools/make_text.js */
const fs = require('fs'), path = require('path'), vm = require('vm'), root = path.join(__dirname, '..');
const ctx = { window: {} }; ctx.window.window = ctx.window; vm.createContext(ctx);
const run = f => vm.runInContext(fs.readFileSync(path.join(root, 'data', f), 'utf8').replace(/\bBOOK\.push/g, 'window.BOOK.push'), ctx);
for (let n = 1; n <= 8; n++) run(`ch${n}.js`); run('sources.js');
const { BOOK, SOURCES } = ctx.window, q = s => s.replace(/'/g, '’');
let o = '# Safe AI, chapters 1 to 8: every subsection explained\n\nGenerated from `data/` by `tools/make_text.js`. Edit the data files, not this one. These are study notes: check the sources before citing.\n';
for (const c of BOOK) { o += `\n## Chapter ${c.n}: ${q(c.title)}\n\n*${q(c.q)}*\n`;
  for (const s of c.sections) { o += `\n### ${s.id} ${q(s.t)}\n` + (s.note ? `\n${q(s.note)}\n` : '');
    for (const u of s.subs) o += `\n#### ${u.id} ${q(u.t)}\n\n${q(u.p)}\n\nKey ideas: ${u.k.map(q).join('; ').replace(/\?$/, '')}.\n` + (u.src ? `\nChecked 25 December 2026: ${u.src.map(([l, h]) => `[${l}](${h})`).join(', ')}\n` : '');
    if (SOURCES[s.id]) o += `\n**Read next for ${s.id}:** ${SOURCES[s.id]}\n`; } }
fs.writeFileSync(path.join(root, 'all_subsections.md'), o);
console.log(BOOK.reduce((n, c) => n + c.sections.reduce((m, s) => m + s.subs.length, 0), 0), 'subsections,', o.split(/\s+/).length, 'words');
