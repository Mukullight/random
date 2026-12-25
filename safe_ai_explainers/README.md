# Safe AI explainers

An illustrated companion to chapters 1 to 8 of the Safe AI book. Each of the 420 subsections has a short explanation, its key ideas, and an animated figure showing how the idea works.

Open `index.html` in a browser. The contents page links to every subsection, and each has its own address, such as `index.html#ch5-4-9`.

## What is here

| File | What it holds |
|---|---|
| `index.html` | The page: contents, chapter views, colours and lettering for each chapter |
| `engine.js` | 32 kinds of animation, drawn as SVG |
| `data/ch1.js` to `data/ch8.js` | The text and figure settings for each chapter |
| `data/sources.js` | Reading lists copied from `../safe_ai_outline/chapters.md` |
| `all_subsections.md` | All the text in one plain file, generated from the data |
| `tools/check_figures.html` | Draws every figure and lists layout faults (`?check=1`) |
| `tools/make_text.js` | Rebuilds `all_subsections.md` |

## Changing a subsection

Each entry in a data file looks like this:

    { id: '4.1.1', t: 'title', p: 'explanation', k: ['key idea', ...], a: ['cycle', { stages: [...] }], cap: 'caption' }

`a` names the kind of animation and gives its settings. After a change, open `tools/check_figures.html?check=1` and run `node tools/make_text.js`.

## Before citing anything

- Numbers marked "illustrative" or "shape only" are invented to show a pattern. They are not data.
- Facts that change quickly have links and were checked on 25 December 2026.
- Other facts and study results were written from general knowledge and have not each been looked up. Check them against the reading lists.
