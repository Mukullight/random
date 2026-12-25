# Building Safe Superintelligence: the book's pages

Eight chapters, thirteen appendices and an index. Open `index.html` in a browser; there is nothing to install.
Pages load fonts and MathJax from public CDNs, so formulas and typefaces need a connection.

| Page | Chapter | Look |
|---|---|---|
| `aiasathreat.html` | 1 AI as a Threat | the original black and green typewriter page, extended |
| `humanmisery.html` | 2 Human Misery | newspaper archive |
| `scalinglaws.html` | 3 Scaling Laws and Singularity | graph paper |
| `agenticai.html` | 4 Agentic AI Systems | blueprint |
| `safeaiandevaluation.html` | 5 Safe AI and Evaluation | laboratory page, after `interp.html` |
| `aigovernance.html` | 6 AI Governance | official gazette |
| `aieconomics.html` | 7 AI Economics, Law and Ethics | pink financial paper |
| `aidiplomacy.html` | 8 AI Diplomacy and Democracy | night atlas |
| `APPEN/` | Appendices A1 to A13 | one shared reference layout, one accent colour each, no animation |
| `interp.html` | long companion to section 5.4 | its numbers come from `interp_examples.ipynb` |

## How the book is laid out

Each chapter has an opening page (the table above) and one page per section: section 5.4 is `5-4.html`. Links made before the sections had their own pages, such as `safeaiandevaluation.html#s-5-4-10`, are forwarded.

- `src/N.M.md` holds the text of section N.M with its references, `src/chN-intro.md` the opening of chapter N, `src/chapters.json` the titles, file names and fonts.
- `figs/chN.js` holds the main figure of every part, `figs/N-M.js` the additional figures of section N.M.
- `python3 build.py N.M` writes one section, `python3 build.py N` a chapter, `python3 build.py` everything. It prints the length of every part and any citation without a reference.
- A citation is written `[^key]` and listed at the end of the file as `[^key]: ...`. "section 5.3.6" in the text becomes a link by itself.
- `assets/fig.js` runs the figures. Each one computes its model or plots its data live; numbers that are only illustrative say so in the caption. `assets/hold.js` keeps a linked part in place while formulas and figures above it take their final height.
- `src/facts.md` lists dated facts and where they were found.

Sections 1.1 to 1.3 on `aiasathreat.html` and the six older appendix pages are hand-written HTML and are edited directly.

## Checks

- `tools/check.sh N.M` draws every figure of a section at four widths and reports text that overlaps or is cut off (`tools/check.sh N` for all figures in `figs/chN.js`).
- `python3 tools/links.py` checks every link between the pages.
- `python3 tools/make_index.py original.html` rebuilds the index links from the original index page.
