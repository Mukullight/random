"""Read the TextGrid transcripts and summarise the words in each stimulus."""
import json, re, sys
from collections import Counter
from pathlib import Path
import numpy as np

TR = 2.0
SILENT = {"", "sp", "sil", "{sl}", "{ns}", "{br}", "{lg}", "{cg}", "{ls}", "{ig}", "br", "ns", "ls", "lg", "cg", "sl", "sentence_start", "sentence_end"}

def read_words(path):
    """Return [(start, end, word)] from the 'word' tier, silences removed, and the length in seconds."""
    text = Path(path).read_text(errors="replace")
    total = float(re.search(r"xmax = ([\d.]+)", text).group(1))
    tier = text[text.index('name = "word"'):]
    rows = re.findall(r'xmin = ([\d.]+)\s*\n\s*xmax = ([\d.]+)\s*\n\s*text = "([^"]*)"', tier)
    raw = [(float(a), float(b), w.strip()) for a, b, w in rows]
    words = [(a, b, w.lower()) for a, b, w in raw if w.lower() not in SILENT]
    return words, total, Counter(w for _, _, w in raw if w.lower() in SILENT or not re.fullmatch(r"[A-Za-z'\-.]+", w))

def word_rate(words, n_tr, first=10.0, tr=TR):
    """Words that start in each scan. Row 0 of a trimmed response covers stimulus time `first`..`first`+tr."""
    onset = np.array([w[0] for w in words])
    return np.histogram(onset, bins=first + tr * np.arange(n_tr + 1))[0].astype(float)

if __name__ == "__main__":
    root = Path(sys.argv[1]) / "derivative/TextGrids"
    out = {}
    for p in sorted(root.rglob("*.TextGrid")):
        words, total, odd = read_words(p)
        s = np.array([w[0] for w in words]); e = np.array([w[1] for w in words])
        gaps = np.clip(s[1:] - e[:-1], 0, None)
        per2 = np.histogram(s, bins=np.arange(0, total + TR, TR))[0]
        toks = [w[2] for w in words]
        out[f"{p.parent.name}/{p.stem}"] = dict(
            seconds=round(total, 1), words=len(words), unique=len(set(toks)),
            wps=round(len(words) / total, 2), median_ms=round(float(np.median(e - s)) * 1000),
            speech_share=round(float((e - s).sum() / total), 3), longest_gap=round(float(gaps.max()), 1),
            gaps_over_2s=int((gaps > 2).sum()), per_scan=per2.tolist(), text=" ".join(toks), odd=dict(odd.most_common(12)))
    Path(sys.argv[2]).write_text(json.dumps(out))
    for k, v in out.items():
        print(k, {a: b for a, b in v.items() if a not in ("per_scan", "text")}); print("   ", v["text"][:230])
