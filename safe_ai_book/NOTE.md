# Where the book stands, and how to go on

**Goal:** every section about 6,000 words or more. Work in one session, no parallel agents, no timers.

**Done**
- Chapter 1 is split: `src/ch1-page.html` holds the author's own text (edit there), `tools/split1.py` makes `aiasathreat.html`, `1-1.html`, `1-2.html`, `1-3.html` from it on a full `python3 build.py`.
- Long sections: 1.6, 3.3, 4.1, 4.3, 5.1, 5.3, 5.4, 5.5, 5.6, 6.1.

**Still short, in this order** (strike off when done)
5.2, 5.7 | 1.4, 1.5, 1.7 | 2.1 to 2.5 | 3.1, 3.2, 3.4, 3.5, 3.6 | 4.2, 4.4, 4.5, 4.6 | 6.2 to 6.5 | 7.1 to 7.7 | 8.1 to 8.5

**How to write one section**
1. Read `src/N.M.md`. Keep its headings, numbers, good text and every `!fig` line.
2. Add to each part: a concrete case, the idea, a worked formula, computed numbers, evidence with a source, an objection, what to do.
3. Citations are `[^key]`; the key's line goes under `# References`. Dated facts that were checked are in `src/facts.md`.
4. `python3 build.py N.M` prints words per part and missing references. Then `python3 build.py`, `python3 tools/links.py`, `tools/check.sh N.M`.
5. Commit only this folder.

`python3 tools/add.py FILE` adds text to sections: see the top of that file for the format.
