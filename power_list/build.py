"""Build the ranked list and the web page: python3 build.py"""
import csv, glob, json, math, os, unicodedata
H = os.path.dirname(os.path.abspath(__file__))
NW = json.load(open(H + '/data/networth.json'))          # name -> [billions of US$, 'live' or 'Aug']
WEIGHTS = (.50, .25, .15, .10)                            # strongest score first
KEEP = 1000
rows = []
for f in sorted(glob.glob(H + '/data/[0-9]_*.txt')):
    field = None
    for line in open(f, encoding='utf-8'):
        line = line.strip()
        if line.startswith('#'): field = line[1:]
        elif line:
            name, role, place, *s = line.split('|')
            rule, force, money, minds = map(int, s)
            worth = NW.get(name, [None])[0]
            if worth:                                     # personal fortune sets a floor for the money score
                money = max(money, min(100, round(30 + 22 * math.log10(max(worth, .5)))))
            total = sum(w * x for w, x in zip(WEIGHTS, sorted((rule, force, money, minds), reverse=True)))
            rows.append(dict(name=name, role=role, place=place, field=field, rule=rule, force=force,
                             money=money, minds=minds, worth=worth and round(worth, 1), score=round(total, 2)))
key = lambda s: unicodedata.normalize('NFKD', s).lower()
assert len({r['name'] for r in rows}) == len(rows), 'duplicate name'
rows.sort(key=lambda r: (-r['score'], key(r['name'])))
print('candidates', len(rows), 'cut-off score', rows[KEEP - 1]['score'])
rows = rows[:KEEP]
for i, r in enumerate(rows, 1): r['rank'] = i
cols = ['rank', 'name', 'role', 'place', 'field', 'score', 'rule', 'force', 'money', 'minds', 'worth']
with open(H + '/power_list_1000.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(cols[:-1] + ['net_worth_usd_bn']); w.writerows([[r[c] if r[c] is not None else '' for c in cols] for r in rows])
data = json.dumps([[r[c] for c in cols] for r in rows], ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
open(H + '/index.html', 'w', encoding='utf-8').write(open(H + '/template.html', encoding='utf-8').read().replace('/*DATA*/[]', data))
