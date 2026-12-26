"""Chapter 1: src/ch1-page.html (the author's own page, one file) -> its opening page and the pages 1-1, 1-2, 1-3.
Nothing in the author's text, formulas, videos or sketches is changed; build.py calls split()."""
import html, json, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent
OWN = [('1.1', 'Introduction', 's1', 's2'), ('1.2', 'The Anthropomorphic Argument', 's2', 's3'), ('1.3', 'Power Seeking', 's3', 's4')]
SUBS = {'1.1': 'Why the question of machine intelligence starts with our own place among other species.',
        '1.2': 'Is it a mistake to see evolution at work in machines? A model of selection with four traits, worked out in full.',
        '1.3': 'Three ways to power, what the theorems about it prove, and what they leave open.'}
def text(s): return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', re.sub(r'<!--.*?-->|<(script|style|svg)\b.*?</\1>', ' ', s, flags=re.S)))).strip()

def split(stats, secs):
    t = (R / 'src/ch1-page.html').read_text()
    at = lambda i: t.rindex('<', 0, t.index(f'id="{i}"'))
    main0, notes = t.index('<!-- SCOPE -->'), t.index('<!-- FOOTNOTES -->')
    block = {n: re.sub(r'<!-- SECTION [IVX]+ -->\s*$', '', t[at(a):at(b)]) for n, _, a, b in OWN}
    foot = t[notes:t.index('<div class="chapter-nav')]; refs = re.findall(r'<li id="ref-[^"]+">.*?</li>', foot, re.S)
    page = lambda n: n.replace('.', '-') + '.html'
    parts, mins, where = {}, {}, {}
    for n, title, a, b in OWN:
        s = block[n]; mins[n] = max(1, round(len(text(s).split()) / 220)); lst = []
        for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', s, re.S):
            ids = re.findall(r'\bid="([^"]+)"', s[:m.end()]); lst.append((ids[-1], re.sub(r'\s+', ' ', re.sub('<br[^>]*>', ' ', m[1])).strip()))
        parts[n] = [p for k, p in enumerate(lst) if not (k == 0 and text(p[1]) == title)]
        for i in re.findall(r'\bid="([^"]+)"', s): where[i] = page(n)
    menu_all = lambda cur: ''.join(f'<li{" class=now" if n == cur else ""}><a href="{page(n)}">{n} {x}</a></li>' for n, x in [(o[0], o[1]) for o in OWN] + [(s['id'], html.escape(s['t'])) for s in secs])

    def make(name, title, desc, num, h1, sub, menu, body, prev, nxt, cited, script, go):
        h = t[:main0] + body + '\n      <!-- FOOTNOTES -->\n' + re.sub(r'<ol>.*</ol>', lambda m: '<ol>' + ''.join(r for r in refs if re.match(r'<li id="([^"]+)"', r)[1] in cited) + '</ol>', foot[len('<!-- FOOTNOTES -->'):], flags=re.S) + t[t.index('<div class="chapter-nav'):]
        h = re.sub(r'<script>.*?</script>', lambda m: f'<script>{script}</script>', h, count=1, flags=re.S)
        h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{title}</title>', h, count=1, flags=re.S)
        h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m[1] + html.escape(desc), h, count=1)
        for k in ('<ul id="mobileTocList">', '<ul class="toc-list">'):
            i = h.index(k) + len(k); h = h[:i] + menu + h[h.index('</ul>', i):]
        h = h.replace('<a class="nav-back" href="index.html">← Book Index</a>', go, 1)
        if num:
            h = re.sub(r'<span class="bh-chapter-num">.*?</span>\s*<h1>.*?</h1>\s*<p class="bh-subtitle">.*?</p>\s*<div class="bh-meta">.*?</div>\s*</div>\s*</div>', lambda m: f'<span class="bh-chapter-num">{num}</span>\n<h1>{h1}</h1>\n<p class="bh-subtitle">{sub}</p>\n</div>', h, count=1, flags=re.S)
        nav = lambda c, d, x: f'<a class="{c}" href="{x[0]}"><span class="cn-dir">{d}</span><span class="cn-title">{x[1]}</span></a>'
        h = re.sub(r'(<div class="chapter-nav[^>]*>).*?</div>', lambda m: m[1] + nav('cn-prev', '← Previous', prev) + nav('cn-next', 'Next →', nxt) + '</div>', h, count=1, flags=re.S)
        order = re.findall(r'<li id="(ref-[^"]+)"', h[h.index('id="notes"'):])   # citation numbers follow this page's own list
        h = re.sub(r'(<a\b[^>]*href="#(ref-[^"]+)"[^>]*>)(\[?)\d+(\]?</a>)', lambda m: m[1] + m[3] + str(order.index(m[2]) + 1) + m[4] if m[2] in order else m[0], h)
        (R / name).write_text(h)

    order = [('aiasathreat.html', 'Chapter 1')] + [(page(n), f'{n} {x}') for n, x, _, _ in OWN] + [('1-4.html', '1.4 Proxy Gaming')]
    for k, (n, title, a, b) in enumerate(OWN, 1):
        s = block[n]
        if len(parts[n]) < len(re.findall('<h2', s)): s = re.sub(r'<span class="section-num">.*?</span>\s*<h2[^>]*>.*?</h2>', '', s, count=1, flags=re.S)
        cited = set(re.findall(r'href="#(ref-[^"]+)"', s)) | ({'ref-1'} if n == '1.2' else set())
        menu = ''.join(f'<li><a href="#{i}">{x}</a></li>' for i, x in parts[n]) + '<li><a href="#notes">References &amp; Notes</a></li><li class="ch1-all">All of chapter 1</li>' + menu_all(n)
        make(page(n), f'{n} {title} · Safe AI', SUBS[n], f'Section {n}', title, SUBS[n], menu, s, order[k - 1], order[k + 1], cited, '', '<a class="nav-back" href="aiasathreat.html">← Chapter 1</a>')
    cards = ''
    for (n, title, a, b), roman in zip(OWN, ('I', 'II', 'III')):
        s = block[n]; ps = [p for p in re.findall(r'<p>.*?</p>', re.sub(r'<!--.*?-->', '', s, flags=re.S), re.S) if len(text(p).split()) > 25][:2]
        ps = re.sub(r'<sup>.*?</sup>|<a class="(?:cite|ref)[^>]*>.*?</a>', '', ''.join(ps), flags=re.S); ps = re.sub(r'<a [^>]*href="#ref[^>]*>.*?</a>', '', ps, flags=re.S)
        f = re.search(r'<figure class="fig"[^>]*data-fig=.*?</figure>', s, re.S)
        cards += f'''\n<div class="chapter-section" id="card-{a}"><a class="anchor" id="s-{page(n)[:-5]}"></a><span class="section-num">Section {roman}</span><h2><a href="{page(n)}">{title}</a></h2><div class="prose">{ps}</div>
{f[0] if f else ""}
<ol class="ch1-parts">{"".join(f'<li><a href="{page(n)}#{i}">{x}</a></li>' for i, x in parts[n])}</ol>
<p class="ch1-go"><a href="{page(n)}">Read section {n}</a> <span>{mins[n]} min</span></p></div>'''
    rest = t[at('s4'):notes]; body = t[main0:at('s1')] + cards + rest
    menu = '<li><a href="#scope">Scope &amp; Methodology</a></li>' + menu_all(None) + '<li><a href="#notes">References &amp; Notes</a></li>'
    fwd = "{const h=location.hash,m=h.match(/^#(?:s|fig)-(1)-([4-7])-\\d+/),w=" + json.dumps({k: v for k, v in where.items() if not k.startswith('s-1-')}, separators=(',', ':')) + ";if(m)location.replace('1-'+m[2]+'.html'+h);else if(w[h.slice(1)])location.replace(w[h.slice(1)]+h)}"
    make('aiasathreat.html', 'AI as a Threat · Safe AI, Chapter 1', 'An examination of risks emergent from the structural properties of AI: agency, goal-directedness and optimization.', None, '', '', menu, body, ('index.html', 'Book Index'), ('1-1.html', '1.1 Introduction'), set(re.findall(r'href="#(ref-[^"]+)"', body)), fwd, '<a class="nav-back" href="index.html">← Book Index</a>')
    for n, _, _, _ in OWN: print(page(n), len(text(block[n]).split()), 'words (author)')
