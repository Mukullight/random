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

## How a chapter is made

- `src/chN.md` holds the text, `figs/chN.js` the figures, `src/chapters.json` the titles and file names.
- `python3 build.py N` writes the page for chapter N. Without a number it builds all of them.
- `assets/hold.js` keeps a linked section in place while formulas and figures above it take their final height; every page loads it.
- `assets/fig.js` runs the figures. Each one computes its model or plots its data live; numbers that are only illustrative say so in the caption.
- `src/facts.md` lists dated facts and where they were found.

Chapter 1 and the six older appendix pages are hand-written HTML and are edited directly.

## Checks

- `tools/check.sh N` draws every figure of chapter N at desktop and phone width and reports text that overlaps or is cut off.
- `python3 tools/links.py` checks every link between the pages.
- `python3 tools/make_index.py original.html` rebuilds the index links from the original index page.
