"""Adds text to sections. FILE holds blocks:
@@ N.M.K            text below goes to the end of part N.M.K (before its closing figure-free end)
@@ N.M.K after: xyz text goes after the paragraph of that part which contains xyz
@@ N.M refs         lines `[^key]: ...` and `- ...` go to the references
Nothing is written when any block does not fit."""
import re, sys
from pathlib import Path
S = Path(__file__).resolve().parent.parent / 'src'
docs, bad = {}, []
for head, body in re.findall(r'(?m)^@@ (.+)\n((?:(?!^@@ ).*\n?)*)', Path(sys.argv[1]).read_text()):
    body = body.strip('\n'); m = re.match(r'(\d+\.\d+)(?:\.(\d+))?\s*(refs|after: (.*))?$', head.strip())
    sec, k, what, near = m[1], m[2], m[3], m[4]; t = docs.setdefault(sec, (S / f'{sec}.md').read_text())
    if what == 'refs':
        i = t.index('\n# References'); top, ref = t[:i], t[i:].rstrip('\n').split('\n')
        new = [l for l in body.split('\n') if l.strip()]
        cit = [l for l in new if l.startswith('[^') and l.split(']:')[0] not in {r.split(']:')[0] for r in ref}]
        urls = {u for l in cit for u in re.findall(r'\((https?://[^)]+)\)', l)}
        ref = [l for l in ref if not (l.startswith('- ') and len(re.findall(r'\]\(http', l)) == 1 and urls & set(re.findall(r'\((https?://[^)]+)\)', l)))]
        at = max([j for j, l in enumerate(ref) if l.startswith('[^')] or [1]) + 1
        ref[at:at] = cit; ref += [l for l in new if l.startswith('- ') and l not in ref]
        docs[sec] = top + '\n'.join(ref) + '\n'; continue
    a = re.search(rf'(?m)^## {re.escape(sec)}\.{k} .*$', t)
    if not a: bad.append(head); continue
    b = re.compile(r'(?m)^(?:## |# References)').search(t, a.end()).start(); part = t[a.end():b].strip('\n')
    if near:
        ps = part.split('\n\n'); hit = [j for j, p in enumerate(ps) if near in p]
        if len(hit) != 1: bad.append(f'{head} ({len(hit)} places)'); continue
        ps.insert(hit[0] + 1, body); part = '\n\n'.join(ps)
    else: part += '\n\n' + body
    docs[sec] = t[:a.end()] + '\n\n' + part + '\n\n' + t[b:]
if bad: sys.exit('nothing written: ' + '; '.join(bad))
for s, t in docs.items(): (S / f'{s}.md').write_text(t); print(s, 'written')
