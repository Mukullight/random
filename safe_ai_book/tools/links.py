#!/usr/bin/env python3
"""Check every link between the book's own pages: files exist and anchors exist."""
import glob, os, re, sys
from urllib.parse import unquote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = [p for p in glob.glob(ROOT + '/*.html') + glob.glob(ROOT + '/APPEN/*.html')]
text = {p: open(p, encoding='utf-8').read() for p in pages}
ids = {p: set(re.findall(r'\b(?:id|name)="([^"]+)"', t)) for p, t in text.items()}
bad = n = 0
for p, t in text.items():
    body = re.sub(r'<script\b.*?</script>|<!--.*?-->', '', t, flags=re.S)
    refs = re.findall(r'\b(?:href|src|poster)="([^"]*)"', body) + re.findall(r'<script[^>]*\bsrc="([^"]+)"', t)
    for r in refs:
        if re.match(r'(?:[a-z]+:|//)', r) or not r: continue
        n += 1
        f, _, a = r.partition('#')
        f = f.split('?')[0]
        q = os.path.normpath(os.path.join(os.path.dirname(p), unquote(f))) if f else p
        if os.path.isdir(q): q = os.path.join(q, 'index.html')
        if not os.path.exists(q): print(os.path.relpath(p, ROOT), '-> missing file', r); bad += 1
        elif a and q in ids and unquote(a) not in ids[q]: print(os.path.relpath(p, ROOT), '-> missing anchor', r); bad += 1
print(f'{len(pages)} pages, {n} internal links, {bad} broken')
sys.exit(bool(bad))
