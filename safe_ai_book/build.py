#!/usr/bin/env python3
"""Builds the pages: src/chN-intro.md opens a chapter, src/N.M.md is one section. Run: python3 build.py [5 | 5.4 ...]"""
import re, html, json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'tools')); import split1
R = pathlib.Path(__file__).parent
CH = json.loads((R / 'src/chapters.json').read_text())

def slug(n): return 's-' + n.replace('.', '-')
def file_of(sec): return sec.replace('.', '-') + '.html'

CITE = {}      # reference key -> number, filled while a page is built
KNOWN = {}     # section or part number -> its address
HERE = [None]  # the page being built
SUB = ['', 0]  # part being built, sub-headings so far

def cites(s):
    def one(m):
        ks = [k.strip().lstrip('^') for k in m.group(1).split(',')]
        for k in ks: CITE.setdefault(k, len(CITE) + 1)
        return '<sup class="cite">' + ','.join(f'<a href="#r-{k}">{CITE[k]}</a>' for k in ks) + '</sup>'
    return re.sub(r'\[(\^[\w-]+(?:\s*,\s*\^[\w-]+)*)\](?!:)', one, s)

def crosslink(s):
    """'section 5.4.2' in running text becomes a link to it."""
    def num(m):
        u = KNOWN.get(m.group(0))
        if not u: return m.group(0)
        if HERE[0] and u.startswith(HERE[0] + '#'): u = u[len(HERE[0]):]
        return f'<a href="{u}">{m.group(0)}</a>'
    def run(m): return m.group(1) + re.sub(r'\d\.\d{1,2}(?:\.\d{1,2})?', num, m.group(2))
    parts = re.split(r'(<a .*?</a>|<[^>]+>)', s)
    return ''.join(x if i % 2 else re.sub(r'\b([Ss]ections? )(\d\.\d{1,2}(?:\.\d{1,2})?(?:(?:, | and |, and | to )\d\.\d{1,2}(?:\.\d{1,2})?)*)', run, x) for i, x in enumerate(parts))

def inline(s):
    keep = []
    def hold(m): keep.append(m.group(0)); return f'\x00{len(keep)-1}\x00'
    s = re.sub(r'\\\$', '<span>&#36;</span>', s)
    s = re.sub(r'\$[^$\n]+\$', hold, s)
    s = re.sub(r'`([^`]+)`', lambda m: (keep.append('<code>' + html.escape(m.group(1)) + '</code>'), f'\x00{len(keep)-1}\x00')[1], s)
    s = cites(s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s); s = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?!\w)', r'<em>\1</em>', s)
    s = s.replace("'", '’'); s = re.sub(r'(^|[\s(\[>—])"', r'\1“', s).replace('"', '”') if '<a ' not in s else re.sub(r'(<[^>]+>)|"', lambda m: m.group(1) or '\x01', s)
    if '\x01' in s: s = re.sub(r'(^|[\s(\[>—])\x01', r'\1“', s).replace('\x01', '”')
    s = crosslink(s)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))].replace('<', '\\lt ') if keep[int(m.group(1))][0] == '$' else keep[int(m.group(1))], s)


def fig(line):
    fid, rest = line[5:].strip().split(None, 1)
    title, _, cap = [x.strip() for x in rest.partition('|')]
    lab = re.sub('<[^>]+>|\\$', '', inline(cap)).replace('"', '&quot;')
    return (f'<figure class="fig" data-fig="{fid}" id="fig-{fid.replace(".", "-")}"><div class="fig-head"><span class="fig-no">Figure {fid}</span><span class="fig-title">{inline(title)}</span>'
            f'<span class="fig-btns"><button type="button" class="fig-again">restart</button><button type="button" class="fig-play" aria-pressed="false">pause</button></span></div>'
            f'<div class="fig-stage"><canvas role="img" aria-label="{lab}"></canvas></div><div class="fig-ctl"></div><div class="fig-read" aria-live="off"></div><figcaption>{inline(cap)}</figcaption></figure>')

def blocks(lines):
    out, i, n = [], 0, len(lines)
    while i < n:
        l = lines[i]
        if not l.strip(): i += 1; continue
        if l.startswith('### '): SUB[1] += 1; out.append(f'<h4 id="{SUB[0]}-{SUB[1]}">{inline(l[4:])}</h4>'); i += 1; continue
        if l.startswith('!fig '): out.append(fig(l)); i += 1; continue
        if l.startswith(':::'):
            kind, _, lab = l[3:].strip().partition(' '); j = i + 1
            while lines[j].strip() != ':::': j += 1
            out.append(f'<div class="box box-{kind}">' + (f'<span class="box-label">{inline(lab)}</span>' if lab else '') + blocks(lines[i+1:j]) + '</div>'); i = j + 1; continue
        if l.startswith('$$'):
            j = i
            while not (lines[j].rstrip().endswith('$$') and (j > i or len(lines[j].strip()) > 3)): j += 1
            out.append('<div class="eq">' + '\n'.join(lines[i:j+1]).replace('<', '\\lt ') + '</div>'); i = j + 1; continue
        if l.startswith('```'):
            j = i + 1
            while not lines[j].startswith('```'): j += 1
            out.append('<pre><code>' + html.escape('\n'.join(lines[i+1:j])) + '</code></pre>'); i = j + 1; continue
        if l.startswith('|'):
            j = i
            while j < n and lines[j].startswith('|'): j += 1
            rows = [[c.strip() for c in re.split(r'(?<!\\)\|', r.strip()[1:-1])] for r in lines[i:j] if not re.match(r'^\|[\s:|-]+\|$', r)]
            t = '<div class="tbl"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr></thead><tbody>'
            t += ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</tbody></table></div>'
            out.append(t); i = j; continue
        if re.match(r'^(- |\d+\. )', l):
            j, items, od = i, [], l[0] != '-'
            while j < n and re.match(r'^(- |\d+\. )', lines[j]): items.append(re.sub(r'^(- |\d+\. )', '', lines[j])); j += 1
            tag = 'ol' if od else 'ul'; out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>'); i = j; continue
        if l.startswith('> '):
            j, q, c = i, [], ''
            while j < n and lines[j].startswith('> '):
                if lines[j].startswith('> — '): c = lines[j][4:]
                else: q.append(lines[j][2:])
                j += 1
            out.append('<blockquote><p>' + inline(' '.join(q)) + '</p>' + (f'<cite>{inline(c)}</cite>' if c else '') + '</blockquote>'); i = j; continue
        j = i; p = []
        while j < n and lines[j].strip() and not re.match(r'^(!fig |:::|\$\$|```|\||- |\d+\. |> |#)', lines[j]): p.append(lines[j].strip()); j += 1
        out.append(f'<p>{inline(" ".join(p))}</p>'); i = max(j, i + 1)
    return '\n'.join(out)

def parse(text):
    """One section file: '# 5.4 Title', lead, '## 5.4.1 Title' parts, '# References'."""
    sec = None; refs = []; buf = None
    for l in text.split('\n'):
        if l.startswith('# References'): buf = refs; continue
        if l.startswith('# ') and sec is None: num, _, t = l[2:].partition(' '); sec = dict(id=num, t=t, lead=[], subs=[]); buf = sec['lead']
        elif l.startswith('## '): num, _, t = l[3:].partition(' '); s = dict(id=num, t=t, body=[]); sec['subs'].append(s); buf = s['body']
        elif buf is not None: buf.append(l)
    sec['refs'] = refs; return sec

def references(lines):
    keyed, plain = {}, []
    for l in lines:
        m = re.match(r'\[\^([\w-]+)\]:\s*(.*)', l)
        if m: keyed[m.group(1)] = m.group(2)
        elif l.startswith('- '): plain.append(l[2:])
    for k in CITE:
        if k not in keyed: print('   citation without a reference:', k)
    cited = sorted((k for k in keyed if k in CITE), key=CITE.get); rest = [keyed[k] for k in keyed if k not in CITE] + plain
    h = '<ol class="cited">' + ''.join(f'<li id="r-{k}">{inline(keyed[k])}</li>' for k in cited) + '</ol>' if cited else ''
    return h + (('<h3>Further reading</h3>' if cited else '') + '<ul>' + ''.join(f'<li>{inline(x)}</li>' for x in rest) + '</ul>' if rest else '')

def count(h):
    h = re.sub(r'<pre.*?</pre>', ' ', h, flags=re.S); return len(re.sub('<[^>]+>', ' ', h).split())

def shell(c, title, desc, search, bar, head, body, figs=(), extra=''):
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="{c["default"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Building Safe Superintelligence</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="claude:search" content="{html.escape(search)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{c["fonts"]}&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="assets/book.css">
<script>{extra}try{{const t=localStorage.getItem('safeai-theme-{c["n"]}');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body class="ch{c["n"]}{'' if extra else ' secpage'}">
<a class="skip" href="#main">Skip to the text</a>
<div id="prog"></div>
<nav class="bar">{bar}<button type="button" id="theme">{"light" if c["default"] == "dark" else "dark"}</button></nav>
{head}
{body}
<footer class="foot"><span>Building Safe Superintelligence</span><span>Mukul Namagiri · Open draft</span></footer>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script src="assets/hold.js"></script>
<script src="assets/fig.js"></script>
{"".join(f'<script src="{f}"></script>' for f in figs)}
<script src="assets/book.js"></script>
</body>
</html>
'''

def load(n):
    return [parse(p.read_text()) for p in sorted((R / 'src').glob(f'{n}.*.md'), key=lambda p: int(p.stem.split('.')[1]))]

def plain(s): return html.unescape(re.sub(r'<sup class="cite">.*?</sup>|<[^>]+>', '', s)).strip()

def section_page(c, sec, secs, prev, nxt):
    CITE.clear(); HERE[0] = file_of(sec['id']); toc, parts = '', ''; SUB[:] = [slug(sec['id']) + '-0', 0]
    lead = blocks(sec['lead'])
    for u in sec['subs']:
        SUB[:] = [slug(u['id']), 0]; b = blocks(u['body']); u['words'] = count(b)
        hs = re.findall(r'<h4 id="([^"]+)">(.*?)</h4>', b)
        toc += f'<li><a href="#{slug(u["id"])}"><span class="toc-no">{u["id"]}</span> {inline(u["t"])}</a>' + ('<ol>' + ''.join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", t)}</a></li>' for i, t in hs) + '</ol>' if hs else '') + '</li>'
        parts += f'\n<article class="sub" id="{slug(u["id"])}"><h3><span class="sub-no">{u["id"]}</span> {inline(u["t"])}</h3>\n{b}</article>'
    refs = references(sec['refs']); w = count(lead + parts); nf = parts.count('data-fig='); mins = max(1, round(w / 230))
    sibs = ''.join(f'<li><a href="{file_of(x["id"])}"{" aria-current=page" if x["id"] == sec["id"] else ""}>{x["id"]} {inline(x["t"])}</a></li>' for x in ([dict(id=n, t=y) for n, y, _, _ in split1.OWN] if c['n'] == 1 else []) + secs)
    nav = lambda x, d: f'<a class="pg {d}" href="{x[0]}"><small>{"Previous" if d == "prev" else "Next"} section</small>{x[1]}</a>' if x else '<span></span>'
    t = plain(inline(sec['t'])); first = plain(blocks(sec['lead'])).split('\n')[0]
    head = f'''<header class="sec-hero"><div class="sec-hero-in"><p class="crumb"><a href="{c["file"]}">Chapter {c["n"]}: {c["title"]}</a></p>
<div class="sec sec-top" id="{slug(sec["id"])}"><header class="sec-head"><span class="sec-no">{sec["id"]}</span><h1>{inline(sec["t"])}</h1></header></div>
<p class="sec-meta">{len(sec["subs"])} parts · {nf} live figures · {mins} min read</p></div></header>'''
    body = f'''<div class="layout"><aside class="toc"><details open><summary>In this section</summary><ol>{toc}<li><a href="#references">References</a></li></ol></details>
<details class="toc-sibs"><summary>All of chapter {c["n"]}</summary><ol>{sibs}</ol></details></aside>
<main id="main"><div class="opening sec-lead">{lead}</div>{parts}
<section class="refs" id="references"><h2>References</h2>{refs}</section>
<nav class="pager">{nav(prev, "prev")}{nav(nxt, "next")}</nav></main></div>'''
    own = f'figs/{sec["id"].replace(".", "-")}.js'
    figs = [f'figs/ch{c["n"]}.js'] + ([own] if (R / own).exists() else [])
    bar = f'<a class="bar-back" href="{c["file"]}">← Chapter {c["n"]}</a><span class="bar-title">{sec["id"]} {t}</span><span class="bar-time">{mins} min read</span>'
    return shell(c, f'{sec["id"]} {t}', first[:300], f'Section {sec["id"]} of the book Building Safe Superintelligence: {t}. {first[:220]} An in-depth section with {nf} live simulations, worked examples, equations and references.', bar, head, body, figs), w, nf

def chapter_page(c, secs, stats):
    CITE.clear(); HERE[0] = None
    intro = blocks((R / f'src/ch{c["n"]}-intro.md').read_text().split('\n')); toc = cards = ''
    for s in secs:
        w, nf = stats[s['id']]; f = file_of(s['id']); title = inline(s['t'])
        toc += f'<li><a href="#{slug(s["id"])}">{s["id"]} {title}</a></li>'
        pick = next((l for u in s['subs'] for l in u['body'] if l.startswith('!fig ')), None)
        # the chapter page shows the first two paragraphs of the section's opening
        lead = '\n'.join(re.findall(r'<p>.*?</p>', re.sub(r'<sup class="cite">.*?</sup>', '', blocks(s['lead'])), re.S)[:2])
        cards += f'''\n<section class="sec hub" id="{slug(s["id"])}"><header class="sec-head"><span class="sec-no">{s["id"]}</span><h2><a href="{f}">{title}</a></h2></header><div class="sec-lead">{lead}</div>
{fig(pick) if pick else ""}
<ol class="hub-list">{"".join(f'<li><a href="{f}#{slug(u["id"])}"><span>{u["id"]}</span> {inline(u["t"])}</a></li>' for u in s["subs"])}</ol>
<p class="hub-go"><a href="{f}">Read section {s["id"]}</a> <span>{len(s["subs"])} parts · {nf} figures · {round(w / 230)} min</span></p></section>'''
    k = c['n'] - 1; tw = sum(stats[s['id']][0] for s in secs); tf = sum(stats[s['id']][1] for s in secs)
    nav = lambda k, d: f'<a class="pg {d}" href="{CH[k]["file"]}"><small>{"Previous" if d == "prev" else "Next"} chapter</small>{CH[k]["n"]}. {CH[k]["title"]}</a>' if 0 <= k < len(CH) else '<span></span>'
    head = f'''<header class="hero"><div class="hero-in"><div class="hero-text"><p class="hero-series">{c["series"]}</p><p class="hero-ch">Chapter {c["word"]}</p><h1>{c["h1"]}</h1><p class="hero-sub">{c["sub"]}</p>
<dl class="hero-meta">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in c["meta"])}</dl></div>
<figure class="fig hero-fig" data-fig="{c["n"]}.0"><div class="fig-stage"><canvas role="img" aria-label="{html.escape(c["heroalt"])}"></canvas></div><div class="fig-ctl"></div><div class="fig-read"></div></figure></div></header>'''
    body = f'''<div class="layout"><aside class="toc"><details open><summary>Sections</summary><ol>{toc}</ol></details></aside>
<main id="main"><section class="opening">{intro}</section>{cards}
<nav class="pager">{nav(k - 1, "prev")}{nav(k + 1, "next")}</nav></main></div>'''
    bar = f'<a class="bar-back" href="index.html">← Book index</a><span class="bar-title">{c["n"]}. {c["title"]}</span><span class="bar-time">{len(secs)} sections, about {max(1, round(tw / 230 / 60))} hours</span>'
    # a link to a part (…#s-5-4-10) made before sections had their own pages is forwarded
    go = "{const h=location.hash.match(/^#(?:s|fig)-(\\d+)-(\\d+)-\\d+/);if(h)location.replace(h[1]+'-'+h[2]+'.html'+location.hash)}"
    return shell(c, f'{c["n"]}. {c["title"]}', c['sub'], f'Chapter {c["n"]} of the book Building Safe Superintelligence: {c["title"]}. {c["sub"]} Opens {len(secs)} in-depth sections with {tf} live simulations, equations and references.', bar, head, body, [f'figs/ch{c["n"]}.js'], go), tw, tf

def first_chapter(secs, stats):
    p = R / 'src/ch1-page.html'; h = p.read_text()   # the author's page; tools/split1.py makes the pages from it
    for s in secs:
        w, nf = stats[s['id']]; f = file_of(s['id'])
        new = ''.join(f'<li><a href="{f}#{slug(u["id"])}"><span>{u["id"]}</span> {inline(u["t"])}</a></li>' for u in s['subs'])
        new = f'<ol class="ch1-parts">{new}</ol>\n<p class="ch1-go"><a href="{f}">Read section {s["id"]}</a> <span>{len(s["subs"])} parts · {nf} figures · {round(w / 230)} min</span></p>'
        h = re.sub(rf'(<!-- parts {re.escape(s["id"])} -->).*?(<!-- /parts)', lambda m: m[1] + new + m[2], h, flags=re.S)
    p.write_text(h); split1.split(stats, secs)

if __name__ == '__main__':
    # python3 build.py      -> every page
    # python3 build.py 5    -> chapter 5: its opening page and all its sections
    # python3 build.py 5.4  -> that section, and the opening page of its chapter
    want = sys.argv[1:] or [str(c['n']) for c in CH]
    ALL = {c['n']: load(c['n']) for c in CH}
    for a in re.findall(r'id="s-(1-\d(?:-\d+)?)"', (R / CH[0]['file']).read_text()): KNOWN[a.replace('-', '.')] = CH[0]['file'] + '#s-' + a
    for n, x, _, _ in split1.OWN: KNOWN[n] = file_of(n)
    for ss in ALL.values():
        for s in ss:
            KNOWN[s['id']] = file_of(s['id'])
            for u in s['subs']: KNOWN[u['id']] = file_of(s['id']) + '#' + slug(u['id'])
    flat = [(file_of(s['id']), f'{s["id"]} {inline(s["t"])}', s['id']) for c in CH for s in ALL[c['n']]]
    flat[:0] = [(file_of(n), f'{n} {x}', n) for n, x, _, _ in split1.OWN]
    for c in CH:
        secs = ALL[c['n']]
        if not secs or not any(w.split('.')[0] == str(c['n']) for w in want): continue
        stats = {}
        for s in secs:
            i = next(k for k, x in enumerate(flat) if x[2] == s['id'])
            h, w, nf = section_page(c, s, secs, flat[i - 1] if i else None, flat[i + 1] if i + 1 < len(flat) else None); stats[s['id']] = (w, nf)
            if str(c['n']) in want or s['id'] in want:
                (R / file_of(s['id'])).write_text(h); print(file_of(s['id']), w, 'words', nf, 'figures |', ' '.join(f'{u["id"].split(".")[2]}:{u["words"]}' for u in s['subs']))
        if c['n'] == 1: first_chapter(secs, stats)  # hand-written page: only the lists of parts are filled in
        if c['n'] > 1: h, w, nf = chapter_page(c, secs, stats); (R / c['file']).write_text(h); print(c['file'], w, 'words', nf, 'figures')
