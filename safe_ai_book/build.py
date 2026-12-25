#!/usr/bin/env python3
"""Builds the chapter pages from src/chN.md. Run: python3 build.py [chapter numbers]"""
import re, html, json, sys, pathlib
R = pathlib.Path(__file__).parent
CH = json.loads((R / 'src/chapters.json').read_text())

def inline(s):
    keep = []
    def hold(m): keep.append(m.group(0)); return f'\x00{len(keep)-1}\x00'
    s = re.sub(r'\\\$', '&#36;', s)
    s = re.sub(r'\$[^$\n]+\$', hold, s)
    s = re.sub(r'`([^`]+)`', lambda m: (keep.append('<code>' + html.escape(m.group(1)) + '</code>'), f'\x00{len(keep)-1}\x00')[1], s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s); s = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?!\w)', r'<em>\1</em>', s)
    s = s.replace("'", '’'); s = re.sub(r'(^|[\s(\[>—])"', r'\1“', s).replace('"', '”') if '<a ' not in s else re.sub(r'(<[^>]+>)|"', lambda m: m.group(1) or '\x01', s)
    if '\x01' in s: s = re.sub(r'(^|[\s(\[>—])\x01', r'\1“', s).replace('\x01', '”')
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))].replace('<', '\\lt ') if keep[int(m.group(1))][0] == '$' else keep[int(m.group(1))], s)

def slug(n): return 's-' + n.replace('.', '-')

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
    secs, cur = [], None; intro = []; tail = None; buf = intro
    for l in text.split('\n'):
        if l.startswith('# '):
            num, _, t = l[2:].partition(' ')
            if num == 'References': tail = []; buf = tail; continue
            cur = dict(id=num, t=t, lead=[], subs=[]); secs.append(cur); buf = cur['lead']
        elif l.startswith('## '):
            num, _, t = l[3:].partition(' '); s = dict(id=num, t=t, body=[]); cur['subs'].append(s); buf = s['body']
        else: buf.append(l)
    return intro, secs, tail

def page(c):
    intro, secs, tail = parse((R / f'src/ch{c["n"]}.md').read_text())
    toc = ''.join(f'<li><a href="#{slug(s["id"])}">{s["id"]} {inline(s["t"])}</a><ol>' + ''.join(f'<li><a href="#{slug(u["id"])}">{inline(u["t"])}</a></li>' for u in s['subs']) + '</ol></li>' for s in secs)
    body = f'<section class="opening">{blocks(intro)}</section>'
    for s in secs:
        body += f'\n<section class="sec" id="{slug(s["id"])}"><header class="sec-head"><span class="sec-no">{s["id"]}</span><h2>{inline(s["t"])}</h2></header><div class="sec-lead">{blocks(s["lead"])}</div>'
        for u in s['subs']: body += f'\n<article class="sub" id="{slug(u["id"])}"><h3><span class="sub-no">{u["id"]}</span> {inline(u["t"])}</h3>\n{blocks(u["body"])}</article>'
        body += '</section>'
    if tail is not None: body += f'<section class="sec refs" id="references"><header class="sec-head"><span class="sec-no">{c["n"]}</span><h2>References and further reading</h2></header>{blocks(tail)}</section>'
    words = len(re.sub('<[^>]+>', ' ', body).split()); mins = round(words / 230)
    nf = sum(len(re.findall(r'data-fig=', x)) for x in [body])
    nav = lambda k, d: f'<a class="pg {d}" href="{CH[k]["file"]}"><small>{"Previous" if d == "prev" else "Next"} chapter</small>{CH[k]["n"]}. {CH[k]["title"]}</a>' if 0 <= k < len(CH) else '<span></span>'
    k = c['n'] - 1
    return f'''<!DOCTYPE html>
<html lang="en" data-theme="{c["default"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c["n"]}. {c["title"]} · Building Safe Superintelligence</title>
<meta name="description" content="{html.escape(c["sub"])}">
<meta name="claude:search" content="Chapter {c["n"]} of the book Building Safe Superintelligence: {html.escape(c["title"])}. {html.escape(c["sub"])} A long illustrated chapter with {nf} live simulations, equations and references.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{c["fonts"]}&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="assets/book.css">
<script>try{{const t=localStorage.getItem('safeai-theme-{c["n"]}');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body class="ch{c["n"]}">
<a class="skip" href="#main">Skip to the chapter</a>
<div id="prog"></div>
<nav class="bar"><a class="bar-back" href="index.html">← Book index</a><span class="bar-title">{c["n"]}. {c["title"]}</span><span class="bar-time">{mins} min read</span><button type="button" id="theme">{"light" if c["default"] == "dark" else "dark"}</button></nav>
<header class="hero"><div class="hero-in"><div class="hero-text"><p class="hero-series">{c["series"]}</p><p class="hero-ch">Chapter {c["word"]}</p><h1>{c["h1"]}</h1><p class="hero-sub">{c["sub"]}</p>
<dl class="hero-meta">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in c["meta"])}</dl></div>
<figure class="fig hero-fig" data-fig="{c["n"]}.0"><div class="fig-stage"><canvas role="img" aria-label="{html.escape(c["heroalt"])}"></canvas></div><div class="fig-ctl"></div><div class="fig-read"></div></figure></div></header>
<div class="layout"><aside class="toc"><details open><summary>Chapter contents</summary><ol>{toc}<li><a href="#references">References</a></li></ol></details></aside>
<main id="main">{body}
<nav class="pager">{nav(k - 1, "prev")}{nav(k + 1, "next")}</nav></main></div>
<footer class="foot"><span>Building Safe Superintelligence</span><span>Mukul Namagiri · Open draft</span></footer>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script src="assets/hold.js"></script>
<script src="assets/fig.js"></script>
<script src="figs/ch{c["n"]}.js"></script>
<script src="assets/book.js"></script>
</body>
</html>
''', words, nf

if __name__ == '__main__':
    want = [int(a) for a in sys.argv[1:]] or [c['n'] for c in CH if (R / f'src/ch{c["n"]}.md').exists()]
    for c in CH:
        if c['n'] in want and (R / f'src/ch{c["n"]}.md').exists():
            h, w, nf = page(c); (R / c['file']).write_text(h); print(c['file'], w, 'words', nf, 'figures')
