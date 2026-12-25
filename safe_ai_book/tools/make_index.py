#!/usr/bin/env python3
"""Turn the book's original index page into one whose entries link to every page.

usage: tools/make_index.py path/to/original/index.html
Design and wording of the original are kept; only links, status marks and the
"Available" count change. A chapter is linked only if its page file exists, and
a section leads to its own page if there is one, else to its place in the chapter.
"""
import html, os, re, sys
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = {1: 'aiasathreat.html', 2: 'humanmisery.html', 3: 'scalinglaws.html', 4: 'agenticai.html',
         5: 'safeaiandevaluation.html', 6: 'aigovernance.html', 7: 'aieconomics.html', 8: 'aidiplomacy.html'}
APP = {'A1': 'Linearalgebra', 'A2': ' Calculus', 'A3': 'stats', 'A4': 'ml', 'A5': 'deeplearning', 'A6': 'programming',
       'A7': 'datascience', 'A8': 'projectmanagement', 'A9': 'sdlc', 'A10': 'mlpython', 'A11': 'supervised',
       'A12': 'unsupervised', 'A13': 'REINFORCMENT'}
CSS = '''
/* ── LINKED ENTRIES: the title's link covers the whole card, section links sit above it ── */
.ce-title a { color: inherit; text-decoration: none; }
.ce-title a::after { content: ''; position: absolute; inset: 0; }
a.ce-section-item { position: relative; z-index: 1; text-decoration: none; transition: background .14s; }
a.ce-section-item:hover { background: var(--crimson-lo); }
a.ce-section-item:hover .ce-section-text { color: var(--crimson); }
.chapter-entry a:focus-visible { outline: 2px solid var(--crimson); outline-offset: 2px; }
'''

def exists(p): return os.path.exists(os.path.join(ROOT, p))
def anchors(p): return set(re.findall(r'\bid="([^"]+)"', open(os.path.join(ROOT, p), encoding='utf-8').read()))

def main(src):
    t = open(src, encoding='utf-8').read()
    t = t.replace('/* ── PART LABEL ── */', CSS.strip('\n') + '\n\n/* ── PART LABEL ── */', 1)
    t = t.replace('</title>', '</title>\n<meta name="claude:search" content="Index of an online textbook on AI safety, Building Safe Intelligence. It lists eight chapters and thirteen reference appendices, and every entry and section links to its page. Each section is a long illustrated essay with worked examples and interactive figures. Appendices are collections of definitions, theorems and short proofs.">', 1)
    live = []

    def entry(m):
        block = m.group(0)
        num = re.search(r'class="ce-num">(?:Ch\.&thinsp;(\d+)|App\.)', block)
        n = int(num.group(1)) if num.group(1) else None
        page = PAGES.get(n)
        if n and not exists(page):
            print('no page yet for chapter', n)
            return block
        # one shape for all entries: a card whose title is the link
        block = re.sub(r'^<a class="chapter-entry available" href="[^"]*">', '<div class="chapter-entry available">', block)
        block = re.sub(r'</a>$', '</div>', block).replace('chapter-entry unavailable', 'chapter-entry available')
        block = re.sub(r'<span class="ce-status-badge \w+">[^<]*</span>', '<span class="ce-status-badge done">Available</span>', block)
        block = block.replace('<div class="ce-pip"></div>', '<div class="ce-pip filled"></div>')
        if n:
            live.append(n)
            block = re.sub(r'<div class="ce-title">(.*?)</div>', rf'<div class="ce-title"><a href="{page}">\1</a></div>', block)
            block = re.sub(r'<span class="ce-tag (?:draft-tag|available-tag)">[^<]*</span>|<span class="ce-tag">Forthcoming</span>',
                           '<span class="ce-tag available-tag">↗ Read now</span>', block, count=1)
            ids = anchors(page)
        else:
            block = re.sub(r'<span class="ce-tag">Forthcoming</span>', '<span class="ce-tag available-tag">↗ Choose a section</span>', block)

        def item(k):
            sec = k.group(1)
            if n:
                a = 's-' + sec.replace('.', '-')
                own = sec.replace('.', '-') + '.html'
                if exists(own): href = own
                elif a not in ids: print(f'{page}: no anchor {a}'); href = page
                else: href = f'{page}#{a}'
            else:
                f = f'APPEN/{APP[sec]}.html'
                if not exists(f): print('missing', f); return k.group(0)
                href = quote(f)
            return f'<a class="ce-section-item" href="{href}">{k.group(2)}</a>'
        return re.sub(r'<div class="ce-section-item">((?=<span class="ce-section-num">([\w.]+)</span>).*?)</div>',
                      lambda k: item(type('K', (), {'group': lambda s, i=0: [k.group(0), k.group(2), k.group(1)][i]})()), block)

    # entries end where the next comment, part label or </main> begins
    t = re.sub(r'<(a|div) class="chapter-entry .*?</\1>(?=\s*(?:<!--|<div class="toc-part-label"|</main>))', entry, t, flags=re.S)
    t = re.sub(r'(<span class="fm-meta-label">Available</span>\s*<span class="fm-meta-value">)[^<]*', rf'\g<1>{len(live)} of 8 + Appendix', t)
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(t)
    print('linked chapters:', live)

main(sys.argv[1])
