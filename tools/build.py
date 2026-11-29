"""Builds the static pages in nou/ from tools/candles.py.
Run:  python3 tools/build.py      (photos live in photos/, which is not committed until launch)"""
import json, html, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from candles import C, HEX
dims = json.load(open(os.path.join(HERE, 'dims.json')))
IG = 'https://www.instagram.com/thefunkyholders/'
IGSVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>'
esc = html.escape
TYPES = [('sweet', 'Sweet tins'), ('winter', 'Winter'), ('shapes', 'Shapes'), ('vessels', 'Vessels')]
COLS = [('lilac', 'Lilac', '#c7a5ff'), ('white', 'White', '#f3efe8'), ('orange', 'Orange', '#ff9a4d'), ('brown', 'Brown', '#7a4a3a'), ('red', 'Red', '#e0243a'), ('blue', 'Blue', '#2a6fd6'), ('black', 'Black', '#1b1b1d')]
FAM = {'Lilac': 'lilac', 'Mauve': 'lilac', 'Purple': 'lilac', 'White': 'white', 'Cream': 'white', 'Blush': 'white', 'Orange': 'orange', 'Coral': 'orange', 'Chocolate': 'brown', 'Red': 'red', 'Blue': 'blue', 'Teal': 'blue', 'Black': 'black'}
CAT = dict(TYPES)
BY = {r[0]: r for r in C}

# ---------- SEO
# LAUNCH stays False while the site is a private draft: every page says noindex and the robots.txt blocks crawlers.
# On launch day: set LAUNCH = True, rebuild, publish nou/ as the site root.
LAUNCH = False
SITE = 'https://www.thefunkyholders.com/'
BRAND = 'The Funky Holders'
ORG = {"@type": "Organization", "@id": SITE + "#org", "name": BRAND, "url": SITE, "logo": SITE + "assets/logo.webp",
       "description": "Handmade sculpted candles from Romania.", "sameAs": [IG]}
def ld(*items): return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(items)}, ensure_ascii=False).replace('</', '<\\/') + '</script>'
def crumbs(*pairs): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": k + 1, "name": n, "item": SITE + u} for k, (n, u) in enumerate(pairs)]}
def clip(t, n=158): return t if len(t) <= n else t[:n - 1].rsplit(' ', 1)[0].rstrip(',.;:—–- ') + '…'

def im(slug, alt, P, sizes, eager=False, extra=''):
    ws, hs = dims[slug + '-s']; wl, _ = dims[slug + '-l']
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{P}photos/{slug}-s.webp" srcset="{P}photos/{slug}-s.webp {ws}w, {P}photos/{slug}-l.webp {wl}w" sizes="{sizes}" '
            f'width="{ws}" height="{hs}" alt="{esc(alt)}" decoding="async" {load} {extra}>')

def dots(cols): return ''.join(f'<i style="background:{HEX[n]}"></i>' for n in cols)

def card(r, P, href, d=0):
    i, t, cat, ty, tag, desc, cols, ph = r
    fams = ' '.join(sorted({FAM[n] for n in cols}))
    return (f'<a class="card rv" href="{href}{i}.html" data-t="{cat}" data-c="{fams}" style="--d:{d}"><figure style="view-transition-name:img-{i}">'
            f'{im(ph[0], f'{t} — handmade candle by The Funky Holders', P, "(max-width:560px) 50vw, (max-width:900px) 33vw, 290px")}</figure><h3>{esc(t)}</h3><div class="dots" aria-hidden="true">{dots(cols)}</div></a>')

def page(title, desc, body, depth, active, path=None, image='assets/og.jpg', graph=None, index=True):
    R = '../' * depth; P = '../' * (depth + 1)
    def nav(cls=''):
        return ''.join(f'<a href="{R}{h}"{" aria-current=page" if k == active else ""}>{n}</a>' for k, h, n in
                       [('candles', 'candles.html', 'Candles'), ('about', 'about.html', 'About'), ('contact', 'contact.html', 'Contact')])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(clip(desc))}">
<meta name="robots" content="{'index, follow, max-image-preview:large' if (LAUNCH and index) else 'noindex, nofollow'}">
{f'<link rel="canonical" href="{SITE}{path}">' if path is not None else ''}
<meta property="og:site_name" content="{BRAND}">
<meta property="og:type" content="{'product' if depth else 'website'}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(clip(desc))}">
{f'<meta property="og:url" content="{SITE}{path}">' if path is not None else ''}
<meta property="og:image" content="{SITE}{image}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
{ld(*graph) if graph else ''}
<meta name="theme-color" content="#0b0810">
<link rel="icon" type="image/png" href="{P}favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/site.css">
<script>document.documentElement.classList.add('js')</script>
<script src="{R}assets/site.js" defer></script>
</head>
<body>
<canvas id="wax" aria-hidden="true"></canvas>
<div class="glow" id="glow" aria-hidden="true"></div>
<div class="burn" aria-hidden="true"><div class="stick" id="stick"><i class="flame"></i></div></div>
<header class="hd" id="hd"><div class="wrap">
  <a class="brand" href="{R}index.html" aria-label="The Funky Holders — home"><img src="{P}assets/logo.webp" width="800" height="727" alt="The Funky Holders"></a>
  <nav class="nav" aria-label="Main">{nav()}</nav>
  <div class="hd-r"><div class="lang" aria-label="Language"><a href="#" aria-current="true">EN</a><a href="#" title="Coming soon">RO</a><a href="#" title="Coming soon">IT</a></div>
  <button class="burger" type="button" aria-label="Menu" aria-controls="menu" aria-expanded="false"><i></i><i></i></button></div>
</div></header>
<div class="menu" id="menu" aria-hidden="true">
  <a class="big" href="{R}candles.html">Candles</a><a class="big" href="{R}about.html">About</a><a class="big" href="{R}contact.html">Contact</a>
  <small><a href="{IG}" target="_blank" rel="noopener">@thefunkyholders</a></small>
</div>
<main>
{body}
</main>
<footer><div class="wrap">
  <div class="foot">
    <div><img src="{P}assets/logo.webp" width="800" height="727" alt="The Funky Holders"><p>Cozy candles with a funky soul. Handmade in Romania.</p></div>
    <nav aria-label="Footer"><h4>Explore</h4><ul><li><a href="{R}candles.html">Candles</a></li><li><a href="{R}about.html">About</a></li><li><a href="{R}contact.html">Contact</a></li></ul></nav>
    <div><h4>Follow</h4><a class="btn ig-foot" href="{IG}" target="_blank" rel="noopener">{IGSVG}@thefunkyholders</a></div>
  </div>
  <div class="foot-bottom"><span>© 2026 The Funky Holders</span></div>
</div></footer>
</body>
</html>
'''

def write(path, content):
    full = os.path.join(ROOT, 'nou', path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(content)

# ---------- home
slides = [('bell-night', 'bell'), ('bowl-lit-1', 'stone-bowl'), ('dessert-duo-angle', 'sweet-duo')]
sl = ''.join(im(s, BY[i][1], '../', '(max-width:860px) 90vw, 500px', eager=(k == 0), extra=f'data-t="{esc(BY[i][1])}" data-href="candle/{i}.html"') for k, (s, i) in enumerate(slides))
counts = {k: sum(1 for r in C if r[2] == k) for k, _ in TYPES}
peek = {'sweet': 'dessert-duo-angle', 'winter': 'bell-lilac', 'shapes': 'origami-sphere', 'vessels': 'shell-lit'}
rows = ''.join(f'<li><a href="candles.html#{k}" data-img="../photos/{peek[k]}-s.webp"><span class="n">0{n + 1}</span><span class="t">{name}</span><span class="c">{counts[k]} candles →</span></a></li>' for n, (k, name) in enumerate(TYPES))
feat = ''.join(card(BY[i], '../', 'candle/', d) for d, i in enumerate(['sweet-duo', 'bell', 'shell', 'mittens']))
home = f'''<div class="intro" id="intro" role="dialog" aria-modal="true" aria-label="Welcome to The Funky Holders"
  data-src="../media/intro-1440.mp4" data-src-hi="../media/intro-2160.mp4" data-loop="../media/intro-loop-1440.mp4" data-loop-hi="../media/intro-loop-2160.mp4" data-end="../media/intro-end.jpg">
  <video id="intro-v" playsinline preload="auto" aria-hidden="true"></video>
  <video id="intro-loop" muted playsinline loop preload="none" aria-hidden="true"></video>
  <audio id="intro-amb" loop preload="none" src="../media/intro-ambient.wav"></audio>
  <audio id="intro-music" loop preload="none" data-src="../media/intro-music.mp3"></audio>
  <button class="intro-light" type="button"><i class="flame" aria-hidden="true"></i><span>Tap to light the candle</span><small>sound on</small></button>
  <button class="intro-skip" type="button">Skip</button>
  <button class="intro-enter" type="button" aria-label="Enter the site">
    <img src="../assets/logo.webp" width="800" height="727" alt="The Funky Holders">
    <span>Tap to enter</span>
  </button>
</div>
<section class="hero"><div class="wrap hero-grid">
  <div>
    <p class="eyebrow rv">Handmade in Romania</p>
    <h1 class="mask"><span style="--d:0"><i>Candles with</i></span><span style="--d:1"><i>a <em class="grad">funky soul.</em></i></span></h1>
    <p class="sub rv" style="--d:3">Sculpted, sweet and a little bit extra.</p>
    <div class="btns rv" style="--d:4"><a class="btn solid" href="candles.html">Explore the candles</a><a class="link-arrow" href="{IG}" target="_blank" rel="noopener">@thefunkyholders <span>↗</span></a></div>
  </div>
  <div class="fig rv" style="--d:2"><div class="slides">{sl}</div><div class="cap"><a id="cap-t" href="#"></a><span id="cap-n"></span></div></div>
</div></section>
<section><div class="wrap">
  <div class="sec-hd rv"><div><p class="eyebrow">Featured</p><h2 style="margin-top:1rem">A few favourites</h2></div><a class="link-arrow" href="candles.html">All candles <span>→</span></a></div>
  <div class="grid four">{feat}</div>
</div></section>
<section><div class="wrap"><p class="eyebrow rv" style="margin-bottom:2rem">Our story</p><h2 class="rv" style="margin-bottom:1.6rem">The only art you're <em class="grad">allowed to burn.</em></h2><p class="words">Born on a quiet morning in a house in the forest near Brașov. Poured by hand in Bucharest. Made to bring a little of that silence into your evening.</p>
  <div class="btns rv"><a class="link-arrow" href="about.html">Read the story <span>→</span></a></div></div></section>
<section><div class="wrap"><div class="sec-hd rv"><div><p class="eyebrow">Collections</p><h2 style="margin-top:1rem">Find your kind of funky</h2></div></div>
  <ul class="rows rv">{rows}</ul></div></section>
<section><div class="wrap" style="text-align:center"><p class="eyebrow rv">Say hi</p><h2 class="rv" style="margin:1.2rem 0 0">Found your <em class="grad">favourite?</em></h2>
  <p class="lead rv" style="margin:1.6rem auto 0">Send us a message on Instagram — we answer every one.</p>
  <div class="btns rv" style="justify-content:center"><a class="btn solid" href="{IG}" target="_blank" rel="noopener">{IGSVG}Message us</a></div></div></section>
<img class="peek" alt="" src="../photos/bell-lilac-s.webp">'''
write('index.html', page('The Funky Holders — Handmade Sculpted Candles from Romania', 'Handmade candles with a funky soul: sweet tins topped with wax treats, knitted snowmen, bubble trees and stone vessels. Made by hand in Romania.', home, 0, 'home', path='', graph=[ORG, {"@type": "WebSite", "@id": SITE + "#site", "url": SITE, "name": BRAND, "publisher": {"@id": SITE + "#org"}, "inLanguage": "en"}]))

# ---------- candles
filt = ('<div class="f-type" role="group" aria-label="Collection"><a href="#all">All</a>' + ''.join(f'<a href="#{k}">{n}</a>' for k, n in TYPES) + '</div>'
        '<div class="f-col" role="group" aria-label="Colour"><span>Colour</span>' + ''.join(f'<a href="#{k}" aria-label="{n}" title="{n}"><i style="background:{h}"></i></a>' for k, n, h in COLS) + '</div>')
cards = ''.join(card(r, '../', 'candle/', k % 4) for k, r in enumerate(C))
candles = f'''<section class="page-hd" style="padding-bottom:0"><div class="wrap"><p class="eyebrow">The collection</p><h1 class="mask"><span><i>Candles</i></span></h1>
  <p class="count rv"><span id="count">{len(C)}</span> candles · arranged by colour, from violet to black</p></div></section>
<section style="padding-top:clamp(32px,5vw,56px)"><div class="wrap"><div class="filters rv">{filt}</div><div class="grid" id="grid">{cards}</div></div></section>'''
write('candles.html', page('Handmade Candles — The Collection | The Funky Holders', f'All {len(C)} handmade candles by The Funky Holders: sweet tins, winter figures, bubble shapes and stone vessels, arranged by colour. Made by hand in Romania.', candles, 0, 'candles', path='candles.html', graph=[{"@type": "CollectionPage", "name": "Candles", "url": SITE + "candles.html", "isPartOf": {"@id": SITE + "#site"}, "mainEntity": {"@type": "ItemList", "numberOfItems": len(C), "itemListElement": [{"@type": "ListItem", "position": k + 1, "url": f"{SITE}candle/{r[0]}.html", "name": r[1]} for k, r in enumerate(C)]}}, crumbs(('Home', ''), ('Candles', 'candles.html'))]))

# ---------- about: the story, told in chapters; the scroll candle burns down as you read and goes out at the end
def chap(eyebrow, text):
    return f'<section class="chap"><div class="wrap"><p class="eyebrow rv">{eyebrow}</p><p class="words">{text}</p></div></section>'
def interlude(slug, alt, side='l'):
    return f'<section class="chap-pic {side}"><div class="wrap"><div class="pic rv">{im(slug, alt, "../", "(max-width:860px) 80vw, 460px")}</div></div></section>'
STORY_DESC = "Born in a quiet house in the forest near Brașov, poured by hand in Bucharest: 100% soy wax candles made to bring a little silence into your evening."
about = ''.join([
    '''<section class="page-hd story-hd"><div class="wrap"><p class="eyebrow">Our story</p><h1 class="mask"><span><i>The only art you're</i></span><span style="--d:1"><i><em class="grad">allowed to burn.</em></i></span></h1>
  <p class="lead rv" style="--d:3;margin-top:1.6rem">A story in eight short chapters. Scroll slowly, the candle on the right burns while you read.</p></div></section>''',
    chap('Brașov · October 2021', "It started on a quiet morning, in a house hidden among the trees near Brașov, in the heart of the Carpathians. A view that made you forget about time. No big plan, no brand. Just a need to make something with my hands, something warm that would bring me calm."),
    chap('The first one', "I used to work with epoxy resin. But candles had something resin never had: light, scent, warmth. A presence. The evening I lit the first one I'd made, I felt a strange kind of joy, as if I had made something alive."),
    interlude('shell-lit', 'A lit handmade shell candle glowing in the dark', 'r'),
    chap('Bucharest · now', "Then life brought me to Bucharest, a city that never goes quiet. For two years I kept making candles there, slowly, with music on. That's when I understood what they really were: a way to carry the silence of the forest into the noise."),
    chap('Slow by design', "Every candle is poured by hand in 100% soy wax and left to cool slowly, for a day or two. Then the wick is checked, the scent tested, the label tied. A few days, for one candle. I wouldn't make them any other way."),
    chap('Then you light it', "And then I hand it to you and say: light it. Watch it soften, lean, melt. Every night it becomes a shape no one has ever seen. Not even me."),
    interlude('bowl-lit-2', 'A handmade candle burning in a stone-effect bowl', 'l'),
    chap('A letter from Italy', "A customer in Italy wrote to me after her candle arrived. The scent took her back to an evening in a cabin in the forest near Brașov. She lit it that night, and cried a little. That's when I knew a candle can carry a memory, not just a fragrance."),
    chap('Beautifully imperfect', "Not every candle comes out perfect. Some cool unevenly, some turn out a little wild. A few of those mistakes became my favourites. Beauty isn't perfection. It's character."),
    chap('This season', "This season the hobby became The Funky Holders. Same calm, same hands, a lot more colour. Funky souls don't do beige."),
    '''<section><div class="wrap split">
  <div class="pic rv">''' + im('snow-set-glow', 'A set of handmade winter candles glowing', '../', '(max-width:860px) 100vw, 480px') + '''</div>
  <div>
    <p class="eyebrow rv">What goes into every candle</p>
    <ul class="values" style="margin-top:1.6rem">
      <li class="rv"><span class="eyebrow">01</span><div><b>100% soy wax</b><span>No paraffin. A cleaner, slower, softer burn.</span></div></li>
      <li class="rv" style="--d:1"><span class="eyebrow">02</span><div><b>100% cotton wick</b><span>Checked by hand on every candle.</span></div></li>
      <li class="rv" style="--d:2"><span class="eyebrow">03</span><div><b>IFRA-certified fragrance</b><span>Safe, tested scents, or no scent at all, just the warm light.</span></div></li>
      <li class="rv" style="--d:3"><span class="eyebrow">04</span><div><b>Days, not minutes</b><span>Poured, cooled slowly, tested and finished by hand.</span></div></li>
    </ul>
  </div>
</div></section>''',
    f'''<section class="story-end"><div class="wrap" style="text-align:center"><p class="eyebrow rv">No two candles are alike. No two evenings are either.</p><h2 class="rv" style="margin:1.2rem 0 0;font-size:clamp(2.6rem,9vw,5.5rem)">Your <em class="grad">turn.</em></h2>
  <p class="lead rv" style="margin:1.4rem auto 0">One match, ten quiet minutes, the room finally still.</p>
  <div class="btns rv" style="justify-content:center"><a class="btn solid" href="candles.html">Find yours</a><a class="link-arrow" href="{IG}" target="_blank" rel="noopener">@thefunkyholders <span>↗</span></a></div></div></section>''',
])
write('about.html', page('Our Story — From a Forest near Brașov to Your Evening | The Funky Holders', STORY_DESC, about, 0, 'about', path='about.html', graph=[{"@type": "AboutPage", "name": "Our story", "url": SITE + "about.html", "description": STORY_DESC, "about": {"@id": SITE + "#org"}}, crumbs(('Home', ''), ('About', 'about.html'))]))

# ---------- contact
contact = f'''<section class="page-hd"><div class="wrap"><p class="eyebrow">Contact</p><h1 class="mask"><span><i>Say hi.</i></span></h1></div></section>
<section style="padding-top:0"><div class="wrap">
  <a class="ig-big rv" href="{IG}" target="_blank" rel="noopener">{IGSVG}<span>@thefunkyholders</span><span class="ar">↗</span></a>
  <p class="lead rv" style="margin-top:2.4rem">Questions about a candle, collaborations, or just to say hello — send us a message on Instagram. We answer every one, in English, Romanian or Italian.</p>
</div></section>'''
write('contact.html', page('Contact — The Funky Holders', 'Questions about a candle or a collaboration? Message The Funky Holders on Instagram — we answer in English, Romanian and Italian.', contact, 0, 'contact', path='contact.html', graph=[{"@type": "ContactPage", "name": "Contact", "url": SITE + "contact.html", "about": {"@id": SITE + "#org"}}, crumbs(('Home', ''), ('Contact', 'contact.html'))]))

# ---------- one page per candle
for n, r in enumerate(C):
    i, t, cat, ty, tag, desc, cols, ph = r
    P = '../../'
    photos = [{'l': f'{P}photos/{p}-l.webp', 'w': dims[p + '-l'][0], 'h': dims[p + '-l'][1]} for p in ph]
    thumbs = ''.join(f'<button type="button" aria-label="Photo {k + 1}" aria-current="{str(k == 0).lower()}"><img src="{P}photos/{p}-s.webp" alt="" width="{dims[p + "-s"][0]}" height="{dims[p + "-s"][1]}"></button>' for k, p in enumerate(ph)) if len(ph) > 1 else ''
    prev, nxt = C[(n - 1) % len(C)], C[(n + 1) % len(C)]
    more = ''.join(card(C[(n + k) % len(C)], P, '', k - 1) for k in range(1, 5))
    facts = (f'<div><dt>Colours</dt><dd>{"".join(f"<span><i style=background:{HEX[c]}></i>{c}</span>" for c in cols)}</dd></div>'
             f'<div><dt>Type</dt><dd>{esc(ty)}</dd></div><div><dt>Collection</dt><dd><a class="link-arrow" style="padding:0" href="../candles.html#{cat}">{CAT[cat]} <span>→</span></a></dd></div>')
    body = f'''<div class="wrap pdp">
  <div class="crumbs"><a href="../candles.html#{cat}">← All candles</a><a class="x" href="../candles.html#{cat}" aria-label="Close">×</a></div>
  <div class="pdp-grid">
    <div class="pdp-gal" data-photos='{json.dumps(photos)}'>
      <figure class="pdp-main" style="view-transition-name:img-{i}">{im(ph[0], t, P, "(max-width:860px) 100vw, 560px", eager=True, extra='id="main"')}</figure>
      <div class="thumbs">{thumbs}</div>
    </div>
    <div class="pdp-info">
      <p class="eyebrow">{esc(ty)}</p>
      <h1 class="mask"><span><i>{esc(t)}</i></span></h1>
      <p class="tag rv">{esc(tag)}</p>
      <p class="lead rv">{esc(desc)}</p>
      <dl class="facts rv">{facts}</dl>
      <p class="draft">Scent, size and burn time — coming soon. Texts are drafts.</p>
      <div class="btns rv"><a class="btn solid" href="{IG}" target="_blank" rel="noopener">{IGSVG}Ask on Instagram</a></div>
      <nav class="pn" aria-label="More candles"><a href="{prev[0]}.html">← {esc(prev[1])}</a><a href="{nxt[0]}.html">{esc(nxt[1])} →</a></nav>
    </div>
  </div>
</div>
<section><div class="wrap"><div class="sec-hd rv"><div><p class="eyebrow">Keep exploring</p><h2 style="margin-top:1rem">Next in the colour flow</h2></div><a class="link-arrow" href="../candles.html">All candles <span>→</span></a></div><div class="grid four">{more}</div></div></section>'''
    prod = {"@type": "Product", "name": t, "description": desc, "image": [f"{SITE}photos/{x}-l.webp" for x in ph], "url": f"{SITE}candle/{i}.html",
            "brand": {"@type": "Brand", "name": BRAND}, "manufacturer": {"@id": SITE + "#org"}, "category": f"Candles > {CAT[cat]}", "color": ", ".join(cols),
            "material": "Wax", "countryOfOrigin": "RO"}
    write(f'candle/{i}.html', page(f'{t} Candle — Handmade | The Funky Holders', f'{tag} {desc}', body, 1, 'candles', path=f'candle/{i}.html', image=f'photos/{ph[0]}-l.webp',
          graph=[prod, crumbs(('Home', ''), ('Candles', 'candles.html'), (CAT[cat], f'candles.html#{cat}'), (t, f'candle/{i}.html'))]))
# ---------- font comparison (not linked from the menu): chunky hand-lettered display, offset shadow like the reference
FONTS = [
  ('1', 'Lilita One', 'closest to your reference: chunky, slightly condensed', "'Lilita One', system-ui, sans-serif", 'font-weight:400', '#ff4fb3'),
  ('2', 'Fredoka', 'rounder and softer, very friendly', "'Fredoka', system-ui, sans-serif", 'font-weight:700', '#8b5cff'),
  ('3', 'Baloo 2', 'bubbly, playful, a bit wider', "'Baloo 2', system-ui, sans-serif", 'font-weight:800;line-height:.95', '#ffa25e'),
  ('4', 'Bagel Fat One', 'extra bold and bouncy, the most funky', "'Bagel Fat One', system-ui, sans-serif", 'font-weight:400', '#35d0ff'),
]
FL = '<link href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Fredoka:wght@400;500;700&family=Baloo+2:wght@500;800&family=Bagel+Fat+One&display=swap" rel="stylesheet">'
blocks = ''
for n, name, note, fam, var, sh in FONTS:
    pop = f'color:#fff1d6;{var};filter:drop-shadow(.055em .055em 0 {sh});letter-spacing:.005em;line-height:1'
    blocks += (f'<section style="padding:clamp(64px,10vw,120px) 0;border-top:1px solid var(--line)"><div class="wrap">'
               f'<p class="eyebrow">Font {n} · {name} — {note}</p>'
               f'<h2 style="margin-top:1.6rem;font-family:{fam};{pop};font-size:clamp(2.6rem,9vw,5.6rem)">Candles with<br>a <span class="grad">funky soul.</span></h2>'
               f'<p class="words" style="margin-top:2.6rem;font-family:{fam};{var};font-size:clamp(1.5rem,4.6vw,2.6rem);line-height:1.18;max-width:22em">Every Funky Holder is shaped, coloured and finished by hand in Romania. No two are exactly alike — and that is the whole point.</p>'
               f'<p style="margin-top:2.2rem;font-family:{fam};{pop};font-size:1.7rem">Knit snowman · Sweet tin · Sea shell</p></div></section>')
fonts = (FL + '<section class="page-hd" style="padding-bottom:clamp(40px,6vw,72px)"><div class="wrap"><p class="eyebrow">Choose a font</p>'
         '<h1 style="font-family:system-ui,sans-serif;font-weight:600;font-size:clamp(2.2rem,7vw,4.4rem);margin-top:1.2rem">Like your reference: chunky, hand-lettered, with a coloured shadow</h1>'
         '<p class="lead" style="margin-top:1.4rem">Four fonts close to the one you liked. The shadow colour is different on each, so you can pick that too. Scroll slowly — the words fade in.</p></div></section>' + blocks)
write('fonts.html', page('Fonts — The Funky Holders', 'Font comparison', fonts, 0, '', index=False))
# ---------- sitemap, robots, 404 (SEO)
urls = [('', '1.0'), ('candles.html', '0.9'), ('about.html', '0.6'), ('contact.html', '0.5')] + [(f'candle/{r[0]}.html', '0.8') for r in C]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + ''.join(f'  <url><loc>{SITE}{u}</loc><priority>{pr}</priority></url>\n' for u, pr in urls) + '</urlset>\n')
write('robots.txt', ('User-agent: *\nAllow: /\nDisallow: /fonts.html\n' if LAUNCH else 'User-agent: *\nDisallow: /\n') + f'\nSitemap: {SITE}sitemap.xml\n')
nf = ('<section class="page-hd"><div class="wrap"><p class="eyebrow">404</p><h1 class="mask"><span><i>This candle burned out.</i></span></h1>'
      '<p class="lead rv" style="margin-top:1.6rem">The page you were looking for is not here — but the candles are.</p>'
      '<div class="btns rv"><a class="btn solid" href="/candles.html">See the candles</a><a class="link-arrow" href="/">Home <span>→</span></a></div></div></section>')
write('404.html', page('Page not found — The Funky Holders', 'This page does not exist.', nf, 0, '', index=False).replace('<head>', '<head>\n<base href="/">', 1))
print('built', 4 + len(C), 'pages')
