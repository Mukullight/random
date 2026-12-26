# Where the book stands, and how to go on

**State on 25 December 2026: every section is written.** Goal was about 6,000 words a section; the 35 that were short now have 5,200 to 7,200. Nothing is left on the list. Work in one session, no parallel agents, no timers.

**Done**
- Chapter 1 is split: `src/ch1-page.html` holds the author's own text (edit there), `tools/split1.py` makes `aiasathreat.html`, `1-1.html`, `1-2.html`, `1-3.html` from it on a full `python3 build.py`.
- Long sections: 1.6, 3.3, 4.1, 4.3, 5.1, 5.3, 5.4, 5.5, 5.6, 6.1, 5.2, 5.7, 1.4, 1.5, 1.7, 2.1 to 2.5, and all of chapters 3 to 8 (5,200 words or more each).

**Still short:** nothing. 1.3 (3,109 words) is the author's own text and was left alone.

**1.1 and 1.2, revised on 26 December 2026 from the author's dictated notes.** 1.1 is an introduction: statements, history, and why AI safety matters. It must have no graphs, formulas or tables; the typewriter is its only figure. Sections 3 to 7 of 1.1 are kept in words until the author sends a draft for them. 1.2 opens with why evolution should not be copied, what may not cross over (figure 1.2.1) and the four drives. All of it is in `src/ch1-page.html`. `typewriter.html` is a copy of `../heretical_typewriter/index.html`: change it there and copy it here. The page shows it as `typewriter.html#embed`. `tools/split1.py` numbers citations by each page's own list.

**Worth doing next, if wanted**
- Proofread from start to end; no one has read the whole book in one go.
- Open the older references again. Those in the added parts were given from general knowledge unless they have a link to safe.ai, Anthropic or an official page.
- Look up every figure marked 2026 once more before printing.

**How to write one section**
1. Read `src/N.M.md`. Keep its headings, numbers, good text and every `!fig` line.
2. Add to each part: a concrete case, the idea, a worked formula, computed numbers, evidence with a source, an objection, what to do.
3. Citations are `[^key]`; the key's line goes under `# References`. Dated facts that were checked are in `src/facts.md`.
4. `python3 build.py N.M` prints words per part and missing references. Then `python3 build.py`, `python3 tools/links.py`, `tools/check.sh N.M`.
5. Commit only this folder.

`python3 tools/add.py FILE` adds text to sections: see the top of that file for the format.
