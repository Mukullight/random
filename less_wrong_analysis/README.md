# Less Wrong analysis

Notes on twelve Less Wrong posts about the orthogonality thesis, acted out by figures cut from Renaissance paintings.

Read it at https://mukullight.github.io/random/less_wrong_analysis/ or open `index.html` in a browser. Nothing to install, and it works offline.

- `index.html` lists the posts, one page each. The first post is long, so it has three
- every page ends with its own numbered sources and the pictures on it
- `sources.html` has all the paintings, posts and papers in one place

"Roll" scrolls the page for you. "Hold still" stops all movement, and it starts that way if your system asks for reduced motion.

## Changing something

Edit the text in `src/pages`, then run `python3 src/build.py`. It writes all the HTML files here, so changes made straight in those get lost. In the text, `[[hume]]` puts in a numbered source. The list of sources and pictures is at the top of `src/build.py`.

`style.css` and `figures.css` hold the look and where the moving parts sit. `stage.js` moves the figures and runs the pebble heap. Everything can be read without it.

`img/share.jpg` is the picture people see when the link is posted somewhere. It is a screenshot of `src/share/share.html` at 1200 by 630.

The pictures are in the public domain. The fonts (IM Fell Double Pica, EB Garamond) are under the SIL Open Font License.
