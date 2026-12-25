#!/usr/bin/env python3
"""Builds every page of the site from src/pages. Run: python3 src/build.py"""
import html, pathlib, re

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
URL = "https://mukullight.github.io/random/less_wrong_analysis/"
LW = "https://www.lesswrong.com/"
COMMONS = "https://commons.wikimedia.org/wiki/File:"
MET = "https://www.metmuseum.org/art/collection/search/"

# slug, title, byline, colour, text colour, figure on its strip, one line for the index, key of the post, part of the first post
PAGES = [
    ("orthogonality", "Orthogonality Thesis", "Eliezer Yudkowsky", "#f3bd1d", "#16120f", "shop", "Can something be really smart and only want paper clips?", "thesis", 1),
    ("is-and-ought", "Is and ought", "Eliezer Yudkowsky", "#2f7f86", "#fff", "hume", "It is raining outside. Should you bring an umbrella?", "thesis", 2),
    ("clippy", "A smart AI is turning you into a paper clip", "Eliezer Yudkowsky", "#ef8f8a", "#16120f", "heraclitus", "Is it evil, or is it a calculator?", "thesis", 3),
    ("self-reference", "Self-Reference Breaks the Orthogonality Thesis", "lsusr", "#8fb6cf", "#16120f", "mirror", "An AI that has itself in the picture.", "selfref", 0),
    ("pebbles", "Sorting Pebbles Into Correct Heaps", "Eliezer Yudkowsky", "#3c8f4f", "#fff", "k_two", "A strange little species, and a war over 1957 pebbles.", "pebbles", 0),
    ("atmosphere", "If we had known the atmosphere would ignite", "Jeffs", "#b3321c", "#fff", "kratzer", "What if nobody does the calculation?", "atmosphere", 0),
    ("basin", "Alignment has a Basin of Attraction: Beyond the Orthogonality Thesis", "RogerDearnaley", "#5f9fd6", "#16120f", "adam", "Get it roughly right, and it finds its way back.", "basin", 0),
    ("theses", "Proposed Orthogonality Theses #2-5", "rjbg", "#6a4c93", "#fff", "hare", "Four more of them, about feelings.", "theses", 0),
    ("introspection", "Superintelligent Introspection: A Counter-argument to the Orthogonality Thesis", "DirectedEvolution", "#e9722b", "#16120f", "vesalius", "It looks at its own weights. Does it want what is in there?", "introspection", 0),
    ("expensive", "Orthogonality is expensive", "beren", "#a7c4a0", "#16120f", "man", "You can swap the goal, but you pay for it.", "expensive", 0),
    ("fleshlings", "On Fleshling Safety: A Debate by Klurl and Trapaucius", "Eliezer Yudkowsky", "#15245c", "#fff", "fire", "Two machines have a drink and worry about us.", "fleshlings", 0),
    ("battle-flag", "Response to nostalgebraist: proudly waving my moral-antirealist battle flag", "Steven Byrnes", "#c92f4e", "#fff", "duchess", "Doing good things because it is lucrative.", "flag", 0),
    ("pythia", "Pythia", "plex", "#dfe3e0", "#16120f", "sibyl-unfinished", "This one is unfinished.", "pythia", 0),
    ("unbounded", "Methodology of unbounded analysis", "Eliezer Yudkowsky", "#1f8f8a", "#fff", "chess", "How to play perfect chess, if you had forever.", "unbounded", 0),
]

# key: (who, title, link, where and when, note)
REFS = {
    "thesis": ("Eliezer Yudkowsky", "Orthogonality Thesis", LW + "w/orthogonality-thesis", "Less Wrong wiki, moved there from Arbital", ""),
    "selfref": ("lsusr", "Self-Reference Breaks the Orthogonality Thesis", LW + "posts/tFjoPbLGrvEvAL9TL/self-reference-breaks-the-orthogonality-thesis", "Less Wrong, 17 February 2023", ""),
    "pebbles": ("Eliezer Yudkowsky", "Sorting Pebbles Into Correct Heaps", LW + "posts/mMBTPTjRbsrqbSkZE/sorting-pebbles-into-correct-heaps", "Less Wrong, 10 August 2008", ""),
    "atmosphere": ("Jeffs", "If we had known the atmosphere would ignite", LW + "posts/atxoviwLcPJPdYMqo/if-we-had-known-the-atmosphere-would-ignite", "Less Wrong, 16 August 2023", ""),
    "basin": ("RogerDearnaley", "Alignment has a Basin of Attraction: Beyond the Orthogonality Thesis", LW + "posts/bTusuAFmwyTpnBfEm/alignment-has-a-basin-of-attraction-beyond-the-orthogonality", "Less Wrong, 1 February 2024", ""),
    "theses": ("rjbg", "Proposed Orthogonality Theses #2-5", LW + "posts/r4SSCX839CkJEiGH4/proposed-orthogonality-theses-2-5", "Less Wrong, 14 July 2022", ""),
    "introspection": ("DirectedEvolution", "Superintelligent Introspection: A Counter-argument to the Orthogonality Thesis", LW + "posts/etNBDLKZP6EP8ZmJZ/superintelligent-introspection-a-counter-argument-to-the", "Less Wrong, 29 August 2021", ""),
    "expensive": ("beren", "Orthogonality is expensive", LW + "posts/WXLJASckbjJcoaEmx/orthogonality-is-expensive", "Less Wrong, 3 April 2023", ""),
    "fleshlings": ("Eliezer Yudkowsky", "On Fleshling Safety: A Debate by Klurl and Trapaucius", LW + "posts/dHLdf8SB8oW5L27gg/on-fleshling-safety-a-debate-by-klurl-and-trapaucius", "Less Wrong, 26 October 2025", ""),
    "flag": ("Steven Byrnes", "Response to nostalgebraist: proudly waving my moral-antirealist battle flag", LW + "posts/8YhjpgQ2eLfnzQ7ec/response-to-nostalgebraist-proudly-waving-my-moral", "Less Wrong, 29 May 2024", ""),
    "pythia": ("plex", "Pythia", LW + "posts/qqEndN5Cuzbat9fyx/pythia", "Less Wrong, 7 November 2025", ""),
    "unbounded": ("Eliezer Yudkowsky", "Methodology of unbounded analysis", LW + "w/methodology-of-unbounded-analysis", "Less Wrong wiki, moved there from Arbital", ""),

    "bostrom": ("Nick Bostrom", "The Superintelligent Will: Motivation and Instrumental Rationality in Advanced Artificial Agents", "https://nickbostrom.com/superintelligentwill.pdf", "Minds and Machines 22, 2012, pages 71 to 85", ""),
    "hutter": ("Marcus Hutter", "A Theory of Universal Artificial Intelligence based on Algorithmic Complexity", "https://arxiv.org/abs/cs/0004001", "arXiv, 2000", "Where AIXI and AIXI-tl come from."),
    "sha": ("National Institute of Standards and Technology", "Secure Hash Standard, FIPS 180-4", "https://csrc.nist.gov/pubs/fips/180-4/upd1/final", "2015", "What SHA-512 is."),
    "hume": ("David Hume", "A Treatise of Human Nature, book 3, part 1, section 1", "https://davidhume.org/texts/t/3/1/1", "1740", "The is and ought paragraph is the last one."),
    "scotsman": ("Wikipedia", "No true Scotsman", "https://en.wikipedia.org/wiki/No_true_Scotsman", "", ""),
    "dyson": ("Freeman J. Dyson", "Search for Artificial Stellar Sources of Infrared Radiation", "https://doi.org/10.1126/science.131.3414.1667", "Science 131, 1960, pages 1667 to 1668", "Where Dyson spheres come from."),
    "internalism": ("Stanford Encyclopedia of Philosophy", "Moral Motivation", "https://plato.stanford.edu/entries/moral-motivation/", "", ""),
    "funsearch": ("Bernardino Romera-Paredes and others", "Mathematical discoveries from program search with large language models", "https://doi.org/10.1038/s41586-023-06924-6", "Nature 625, 2024, pages 468 to 475", "One example, a language model used to find new results on the cap set problem."),
    "goodhart": ("Wikipedia", "Goodhart’s law", "https://en.wikipedia.org/wiki/Goodhart%27s_law", "", ""),
    "la602": ("E. J. Konopinski, C. Marvin and E. Teller", "Ignition of the Atmosphere with Nuclear Bombs", "https://web.archive.org/web/2020/https://fas.org/sgp/othergov/doe/lanl/docs1/00329010.pdf", "Los Alamos report LA-602, 1946", "The last lines quoted here are on its final page of text."),
    "dqn": ("Volodymyr Mnih and others", "Playing Atari with Deep Reinforcement Learning", "https://arxiv.org/abs/1312.5602", "arXiv, 2013", "The deep Q-learning work the post mentions."),
    "lem": ("Wikipedia", "The Cyberiad", "https://en.wikipedia.org/wiki/The_Cyberiad", "", "Stanisław Lem’s stories about Trurl and Klapaucius."),
    "nost": ("nostalgebraist", "The post that this one replies to", "https://nostalgebraist.tumblr.com/post/751581192465383424/its-been-a-long-time-since-ive-posted-much-of", "Tumblr, 2024", ""),
    "shannon": ("Claude E. Shannon", "Programming a Computer for Playing Chess", "https://doi.org/10.1080/14786445008521796", "Philosophical Magazine 41, 1950, pages 256 to 275", ""),
    "alphabeta": ("Donald E. Knuth and Ronald W. Moore", "An Analysis of Alpha-Beta Pruning", "https://doi.org/10.1016/0004-3702(75)90019-3", "Artificial Intelligence 6, 1975, pages 293 to 326", ""),
    "deepblue": ("Murray Campbell, A. Joseph Hoane and Feng-hsiung Hsu", "Deep Blue", "https://doi.org/10.1016/S0004-3702(01)00129-1", "Artificial Intelligence 134, 2002, pages 57 to 83", ""),
    "poe": ("Edgar Allan Poe", "Maelzel’s Chess-Player", "https://www.eapoe.org/works/essays/maelzel.htm", "Southern Literary Messenger, April 1836", ""),
    "solomonoff": ("Alex_Altair", "An Intuitive Explanation of Solomonoff Induction", LW + "posts/Kyc5dFDzBg4WccrbK/an-intuitive-explanation-of-solomonoff-induction", "Less Wrong, 11 July 2012", ""),
}

# key: (title, artist, date, where it hangs, link, thumbnail, what it plays)
PICS = {
    "pa": ("The School of Athens, Plato and Aristotle", "Raphael", "1509 to 1511", "Apostolic Palace, Vatican", COMMONS + "Sanzio_01_Plato_Aristotle.jpg", "pa", "Plato and Aristotle, on the first screen."),
    "athens": ("The School of Athens", "Raphael", "1509 to 1511", "Apostolic Palace, Vatican", COMMONS + "%22The_School_of_Athens%22_by_Raffaello_Sanzio_da_Urbino.jpg", "athens", "Socrates, Heraclitus and Diogenes."),
    "goldsmith": ("A Goldsmith in his Shop", "Petrus Christus", "1449", "The Metropolitan Museum of Art, New York, 1975.1.110", MET + "459052", "goldsmith", "Us, making paper clips."),
    "demons": ("Saint Anthony Tormented by Demons", "Martin Schongauer", "1470 to 1474", "The Metropolitan Museum of Art, New York, 41.1.28", MET + "336639", "demons", "The strange alien creature, and the one flying about."),
    "hume": ("David Hume, 1711 to 1776. Historian and philosopher", "Allan Ramsay", "1766", "National Galleries of Scotland, Edinburgh", COMMONS + "Allan_Ramsay_-_David_Hume,_1711_-_1776._Historian_and_philosopher_-_Google_Art_Project.jpg", "hume", "David Hume, as himself. He is two centuries late for the Renaissance, but nobody else could say it."),
    "sibyl": ("The Delphic Sibyl", "Michelangelo", "1508 to 1512", "Sistine Chapel, Vatican", COMMONS + "Delphic_Sibyl.jpg", "sibyl", "Pythia, left half painted because my notes are half written. Clippy borrows one of her eyes, twice."),
    "mirror": ("Self-portrait in a Convex Mirror", "Parmigianino", "about 1523 to 1524", "Kunsthistorisches Museum, Vienna", COMMONS + "Parmigianino_Selfportrait.jpg", "parmigianino", "The AI that has to include itself."),
    "games": ("Children’s Games", "Pieter Bruegel the Elder", "1560", "Kunsthistorisches Museum, Vienna", COMMONS + "Pieter_Bruegel_the_Elder_-_Children%E2%80%99s_Games_-_Google_Art_Project.jpg", "games", "The pebble sorters, and later the fleshlings."),
    "kratzer": ("Nikolaus Kratzer", "Hans Holbein the Younger", "1528", "Musée du Louvre, Paris", COMMONS + "Portrait_of_Nicholas_Kratzer_(1528)_Hans_Holbein_d._J._(Louvre_Museum).jpg", "kratzer2", "The one asking about the calculation. He was astronomer to Henry VIII."),
    "sodom": ("Landscape with the Destruction of Sodom and Gomorrah", "Joachim Patinir", "about 1520", "Museum Boijmans Van Beuningen, Rotterdam", COMMONS + "Joachim_Patinir_-_Landscape_with_the_Destruction_of_Sodom_and_Gomorrah_-_Google_Art_Project.jpg", "sodom", "The atmosphere, igniting."),
    "adam": ("The Creation of Adam", "Michelangelo", "about 1511", "Sistine Chapel, Vatican", COMMONS + "Michelangelo_-_Creation_of_Adam_(cropped).jpg", "adam", "The creator and the constructed agent. The hand pointing at what I think is from here too, turned around, and so is the picture you see when the link is shared."),
    "melencolia": ("Melencolia I", "Albrecht Dürer", "1514", "The Metropolitan Museum of Art, New York", COMMONS + "Melencolia_I_MET_DP815743.jpg", "melencolia", "Theses 2 and 4."),
    "hare": ("Hare", "Albrecht Dürer", "1502", "Albertina, Vienna", COMMONS + "Albrecht_D%C3%BCrer_-_Hare,_1502_-_Google_Art_Project.jpg", "hare", "Theses 3 and 5."),
    "vesalius": ("De humani corporis fabrica, page 164", "Andreas Vesalius", "1543", "Printed in Basel by Johannes Oporinus", COMMONS + "Vesalius_Fabrica_p164.jpg", "vesalius", "The AI looking at its own weights."),
    "moneylender": ("The Moneylender and his Wife", "Quinten Massijs", "1514", "Musée du Louvre, Paris", COMMONS + "Massysm_Quentin_%E2%80%94_The_Moneylender_and_his_Wife_%E2%80%94_1514.jpg", "moneylender", "The two talking about what flexibility costs."),
    "fire": ("Fire", "Giuseppe Arcimboldo", "1566", "Kunsthistorisches Museum, Vienna", COMMONS + "Arcimboldo_Fire.jpg", "fire", "Klurl."),
    "librarian": ("The Librarian", "Giuseppe Arcimboldo, or a copy after him", "dated 1562 on Wikimedia Commons", "Skokloster Castle, Sweden", COMMONS + "Guiseppe_Arcimboldo,_copy%3F,_after%3F_-_The_Librarian_-_Google_Art_Project.jpg", "librarian", "Trapaucius."),
    "standard": ("The Standard Bearer", "Lucas van Leyden", "about 1510", "The Metropolitan Museum of Art, New York, 1993.1070.1", MET + "359822", "flag_lucas", "The one waving the battle flag."),
    "duchess": ("An Old Woman, also called The Ugly Duchess", "Quinten Massijs", "about 1513", "The National Gallery, London", COMMONS + "Quentin_Matsys_-_A_Grotesque_old_woman.jpg", "duchess", "Somebody in the audience."),
    "chess": ("The Chess Players", "Liberale da Verona", "about 1475", "The Metropolitan Museum of Art, New York, 43.98.8", MET + "436884", "chessmet", "The two inside the game tree."),
}
# which painting each cut-out came from
FROM = dict(plato="pa", aristotle="pa", socrates="athens", heraclitus="athens", diogenes="athens", shop="goldsmith", alien="demons", alien2="demons",
            hume="hume", mirror="mirror", kratzer="kratzer", sodom="sodom", adam="adam", god="adam", hand="adam", melencolia="melencolia", hare="hare",
            vesalius="vesalius", man="moneylender", woman="moneylender", fire="fire", librarian="librarian", lucasman="standard", lucasflag="standard",
            duchess="duchess", chess="chess", eye1="sibyl")
FROM["sibyl-unfinished"] = "sibyl"
FROM.update({k: "games" for k in "k_bend k_bones k_drum k_kneel k_red k_two k_warL k_warR".split()})
JAWS = "adam alien aristotle duchess fire god heraclitus hume kratzer librarian lucasman man mirror plato shop socrates vesalius woman".split()

e = html.escape
img = lambda name, cls="", lazy=True: f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="img/{name}.webp" alt=""{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>'


def puppet(m):
    """<puppet who="shop" class="L" style="--h:67">extra</puppet> becomes the layers of one figure."""
    a = dict(re.findall(r'(\w+)="([^"]*)"', m[1]))
    who, extra = a["who"], m[2] or ""
    s = f'<div class="puppet p-{who}{" " + a["class"] if a.get("class") else ""}" data-who="{a.get("as", who)}" style="{a.get("style", "")}">'
    s += {"alien2": img("alien2-wingr", "wingr") + img("alien2-wingl", "wingl"), "lucasman": img("lucasflag", "flag")}.get(who, "")
    s += img(who, lazy="now" not in a)
    if who == "plato": s += img("plato-arm", "arm")
    if who in JAWS: s += img(who + "-jaw", "jaw mouth") + img(who + "-jaw", "jaw")
    if who == "fire": s += img("fire-flame", "flame")
    return s + extra + "</div>"


def quotes(t):
    """Straight quotes become curly ones, in the text and never inside a tag."""
    out, prev = [], " "
    for part in re.split(r"(<[^>]+>)", t):
        if part.startswith("<"):
            if re.match(r"</?(p|div|li|dd|dt|h\d|span|blockquote|summary)", part): prev = " "
        else:
            s = ""
            for ch in part:
                if ch in "\"'": ch = {'"': "“”", "'": "‘’"}[ch][0 if prev in " \n(" else 1]
                s += ch
                prev = ch
            part = s
        out.append(part)
    return "".join(out)


def figures(t):
    t = t.replace("{umbrella}", (SRC / "umbrella.svg").read_text().strip())
    return re.sub(r"<puppet([^>]*?)(?:/>|>(.*?)</puppet>)", puppet, t, flags=re.S)


def ref_item(k, n=None):
    who, title, link, where, note = REFS[k]
    tail = ". ".join(x for x in (where, note.rstrip(".")) if x)
    return f'<li{f" id={chr(34)}ref-{n}{chr(34)}" if n else ""}>{e(who)}, <a href="{e(link)}">{e(title)}</a>{". " + e(tail) if tail else ""}.</li>'


def band(p, label="", tag="a"):
    slug, title, by, c, on, fig, hook, ref, part = p
    small = label or (f"{by}, part {part} of 3" if part else by)
    return (f'<a class="band f-{fig}" href="{slug}.html" style="--c:{c};--on:{on}"><span class="box"><span class="t"><small>{e(small)}</small><strong>{e(title)}</strong>'
            f'<em>{e(hook)}</em></span>{img(fig)}</span></a>')


def shell(title, desc, body, cls="", page="", script=True, colour="#2346a8"):
    name = "Less Wrong analysis"
    full = title if title == name else f"{title}, {name}"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="{colour}">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{name}">
<meta property="og:url" content="{URL}{'' if page == 'index.html' else page}">
<meta name="image" property="og:image" content="{URL}img/share.jpg">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Michelangelo’s two hands reaching for each other with a giant yellow paper clip in between. It says: Super smart. Only wants paper clips.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="figures.css">
<script>document.documentElement.classList.add('js');try{{if(localStorage.getItem('still')==='1')document.documentElement.classList.add('still')}}catch{{}}</script>
</head>
<body{f' class="{cls}"' if cls else ""}>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="clip" viewBox="0 0 120 300"><path d="M104 96V230a44 44 0 0 1-88 0V64a32 32 0 0 1 64 0V216a20 20 0 0 1-40 0V96"/></symbol></svg>
<nav class="bar" aria-label="Site">
  <a href="index.html{'#posts' if page not in ('', 'index.html') else ''}"{' hidden' if page == 'index.html' else ''}>All posts</a>
  <a href="sources.html"{' aria-current="page"' if page == 'sources.html' else ''}>Sources</a>
  <button id="roll" type="button" aria-pressed="false">Roll</button>
  <button id="still" type="button" aria-pressed="false">Hold still</button>
</nav>
{body}
<script src="stage.js"></script>
</body>
</html>
'''


whole = lambda t: re.sub(r'\w+-\w{4,}', r'<span style="white-space:nowrap">\g<0></span>', e(t))  # no line break inside a hyphenated word
used_refs, used_pics = {}, {}


def post_page(i):
    slug, title, by, c, on, fig, hook, ref, part = PAGES[i]
    raw = (SRC / "pages" / f"{slug}.html").read_text()
    meta, scene, tell = re.split(r"^-----\n", raw, flags=re.M)
    meta = dict(l.split(": ", 1) for l in meta.strip().splitlines())
    order = []

    def cite(m):
        k = m[1]
        assert k in REFS, k
        if k not in order: order.append(k)
        n = order.index(k) + 1
        return f'<sup><a href="#ref-{n}" aria-label="Source {n}">{n}</a></sup>'
    tell = re.sub(r"\[\[(\w+)\]\]", cite, tell)
    scene, tell = figures(scene), figures(quotes(tell))
    assert ref in order, slug
    tell = re.sub(r"<take>(.*?)</take>", lambda m: f'<div class="take">{img("hand", "hand")}<div class="sheet"><h2>What I think</h2>{m[1]}</div></div>', tell, flags=re.S)
    names = re.findall(r"img/([\w-]+)\.webp", scene + tell) + meta.get("pics", "").split()
    pics = list(dict.fromkeys(FROM[n] for n in names if n in FROM))
    for k in order: used_refs.setdefault(k, []).append(slug)
    for k in pics: used_pics.setdefault(k, []).append(slug)

    where = f"Part {part} of 3 of Orthogonality Thesis by {e(by)}" if part > 1 else f"by {e(by)}"
    body = f'''<main>
<article class="act {meta.get("side", "")}" id="{slug}" data-act{" data-count" if "count" in meta else ""} style="--c:{c};--on:{on};--tile:{meta.get("tile", "#fff")};--peek:{meta.get("peek", ".5")}">
  <div class="scene" aria-hidden="true">
{scene.strip()}
  </div>
  <div class="tell">
    <header class="title"><h1>{whole(title)}</h1><p>{where}, <a href="{e(REFS[ref][2])}">read it on Less Wrong</a></p></header>
{tell.strip()}
  </div>
</article>
<section class="cite" id="sources" aria-labelledby="src-h">
  <div>
    <h2 id="src-h">Sources</h2>
    <ol>
      {(chr(10) + "      ").join(ref_item(k, n + 1) for n, k in enumerate(order))}
    </ol>{f"{chr(10)}    <p>{quotes(meta['help'])}</p>" if "help" in meta else ""}
  </div>
  <div>
    <h3>Pictures on this page</h3>
    <ul class="thumbs">
      {(chr(10) + "      ").join(f'<li><a href="{e(PICS[k][4])}"><img src="img/src/{PICS[k][5]}.webp" alt="" loading="lazy"></a><p><a href="{e(PICS[k][4])}">{e(PICS[k][0])}</a>, {e(PICS[k][1])}, {e(PICS[k][2])}. {e(PICS[k][3])}.</p></li>' for k in pics)}
    </ul>
  </div>
</section>
</main>
<nav class="turn" aria-label="Next page">
  {band(PAGES[i + 1], "Next") if i + 1 < len(PAGES) else '<a class="band f-hand" href="sources.html" style="--c:#ffd83d;--on:#16120f"><span class="box"><span class="t"><small>That was the last one</small><strong>Where everything came from</strong><em>Every painting, post and paper, in one place.</em></span>' + img("hand") + '</span></a>'}
  <p>{f'<a href="{PAGES[i - 1][0]}.html">Back to {e(PAGES[i - 1][1])}</a>' if i else ''}<a href="index.html#posts">All the posts</a></p>
</nav>'''
    (OUT / f"{slug}.html").write_text(shell(title, hook, body, page=f"{slug}.html", colour=c))


def index():
    t = figures(quotes((SRC / "pages" / "index.html").read_text()))
    t = t.replace("{bands}", "\n".join(f"    <li>{band(p)}</li>" for p in PAGES))
    (OUT / "index.html").write_text(shell("Less Wrong analysis", "My notes on twelve Less Wrong posts about the orthogonality thesis, acted out by figures cut from Renaissance paintings.", t, page="index.html"))


def sources():
    names = {p[0]: p[1] for p in PAGES}
    link = lambda slugs: ", ".join(f'<a href="{s}.html">{e(names[s])}</a>' for s in slugs)
    pics = "\n".join(f'''    <li><a class="pic" href="{e(v[4])}"><img src="img/src/{v[5]}.webp" alt="{e(v[0])}, {e(v[1])}" loading="lazy"></a>
      <h3><a href="{e(v[4])}">{e(v[0])}</a></h3><p>{e(v[1])}, {e(v[2])}.<br>{e(v[3])}.</p><p class="part">{e(v[6])}</p></li>''' for v in PICS.values())
    posts = list(dict.fromkeys(p[7] for p in PAGES))
    others = sorted((k for k in REFS if k not in posts), key=lambda k: re.split(r",| and ", REFS[k][0])[0].split()[-1].lower())
    missing = [k for k in REFS if k not in used_refs]
    assert not missing, f"never cited: {missing}"
    with_use = lambda k: ref_item(k).replace("</li>", f' <span>Used in {link(used_refs[k])}.</span></li>')
    t = (SRC / "pages" / "sources.html").read_text()
    t = t.replace("{pics}", pics).replace("{posts}", "\n".join("      " + ref_item(k) for k in posts)).replace("{others}", "\n".join("      " + with_use(k) for k in others))
    (OUT / "sources.html").write_text(shell("Sources", "Every painting, post and paper used in Less Wrong analysis, with links to where each one came from.", t, cls="src", page="sources.html"))


for i in range(len(PAGES)): post_page(i)
index()
sources()
unused = [k for k in PICS if k not in used_pics and k != "pa"]
assert not unused, f"picture on no page: {unused}"
print(f"built {len(PAGES) + 2} pages")
