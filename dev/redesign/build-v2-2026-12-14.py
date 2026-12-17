# Assembles home-v2.html from the saved v1 design (home-v1.html) plus the v2 sections below.
# Run from dev/redesign:  python -I build-v2.py
import re

v1 = open('home-v1.html', encoding='utf-8').read()
css = v1[v1.index('<style>') + 7:v1.index('</style>')]
header = re.search(r'<header>.*?</header>', v1, re.S).group(0)
hero = re.search(r'<section class="hero light" id="hero">.*?</section>', v1, re.S).group(0)
OLD_H1 = ('<span class="in">Brand, websites and imagery</span></span></span><span class="ln" style="--i:1"><span class="clip"><span class="in">for businesses where first impressions</span></span></span>'
          '<span class="ln" style="--i:2"><span class="clip"><span class="in"><em>carry weight</em></span>')
NEW_H1 = ('<span class="in">Brand, websites and imagery</span></span></span><span class="ln" style="--i:1"><span class="clip"><span class="in">for businesses that value</span></span></span>'
          '<span class="ln" style="--i:2"><span class="clip"><span class="in"><em>judgement and craft</em> above all else</span>')
assert hero.count(OLD_H1) == 1; hero = hero.replace(OLD_H1, NEW_H1)
arrow = re.search(r'<svg class="pa".*?</svg>', v1, re.S).group(0)
scripts = re.findall(r'<script>.*?</script>', v1, re.S)
hero_js, cursor_js = scripts[1], scripts[2]
# v2 cursor fix: keep the framed look until the cursor has shrunk back to a square,
# so leaving a link never flashes a link-sized block of inverted colour
_old = "el.classList.toggle('frame', !!target); el.classList.toggle('hide', typing);"
assert cursor_js.count(_old) == 1
cursor_js = cursor_js.replace(_old, "el.classList.toggle('hide', typing);")
_old = "      heat *= 0.93;"
assert cursor_js.count(_old) == 1
cursor_js = cursor_js.replace(_old, "      el.classList.toggle('frame', !!target || w > UNIT * 1.5 || h > UNIT * 1.5);\n      heat *= 0.93;")
logos = re.search(r'<div class="logos">.*?</div>', v1, re.S).group(0)
portrait = re.search(r'<figure class="portrait">.*?</figure>', v1, re.S).group(0)

CDN = 'https://cdn.prod.website-files.com/6ae89a79ac149530e34a9c17/'
CASES = [
    dict(name='Eschler Asset Management', line='Answering to institutional allocators, it needed to read as an institution from the first screen.',
         tags='Brand · Web · Imagery · Motion', url='https://www.pixelsilo.net/case-study/eschler-asset-management',
         img=CDN + '6aea2f85cea96e7bdff715ed_6aea288ff2c869b70b756299_eschler-01.webp',
         video='https://cdn.prod.website-files.com/6ae21a9bfa755795687adbc6/6aeba9feed0778206b6a6cbf_eschler-hero-desktop.h264.mp4'),
    dict(name='Torre Search', line='A new search firm asking private equity to trust it with senior hires, before it had a track record to point to.',
         tags='Brand · Web · Motion', url='https://www.pixelsilo.net/case-study/torre-search',
         img=CDN + '6ae93b1cc331e5ff685d082d_6ae93a137579c8b87f54f446_torre-search-flat-lay-1.webp'),
    dict(name='Crown Mayfair', line='Super-prime clients expect discretion before anything else. A quiet site, with a private area just for them.',
         tags='Web', url='https://www.pixelsilo.net/case-study/crown-mayfair',
         img=CDN + '6ae9d12906a8d46bc88390f9_68c9df0d9f091c1deb9e92e4_crown-mayfair0009.webp'),
    dict(name='Regenta', line='It sells new build homes for developers, so the site has to win over the developer and the buyer at the same time.',
         tags='Web · CMS', url='https://www.pixelsilo.net/case-study/regenta', result='Website leads up over 50%',
         img=CDN + '6ae9d12a06a8d46bc883910b_68c35d628f10c2f099ba64b4_regenta0001.webp'),
]
N = len(CASES)

def plate(i, c):
    media = (f'<video muted loop playsinline preload="metadata" aria-hidden="true" poster="{c["img"]}" src="{c["video"]}"></video>'
             if c.get('video') else f'<img alt="" decoding="async"{"" if i == 0 else " fetchpriority=\"low\""} src="{c["img"]}">')
    return f'      <figure class="wk-plate{" on" if i == 0 else ""}"{"" if i == 0 else " aria-hidden=\"true\""}>{media}</figure>'

def cap(i, c):
    res = f'<span class="res">{c["result"]}</span>' if c.get('result') else ''
    return f'''      <article class="wk-cap{" on" if i == 0 else ""}" id="wk-cap-{i}"{"" if i == 0 else " aria-hidden=\"true\" inert"}>
        <h3>{c["name"]}</h3>
        <p>{c["line"]}</p>
        <div class="meta"><span class="label">{c["tags"]}</span>{res}<a class="link" href="{c["url"]}">Case study</a></div>
      </article>'''

names = ''.join(f'<button type="button" class="{"on" if i == 0 else ""}" data-i="{i}" aria-controls="wk-cap-{i}"{" aria-current=\"true\"" if i == 0 else ""}>{c["name"]}</button>' for i, c in enumerate(CASES))

CSS2 = r'''
  /* ---------- v2 ---------- */
  :root { --grey: #a3a3a8; }
  .label, .num { font-size: .75rem; }
  .hero .facts p, .row p { color: #45454a; }
  .breath { display: none; }
  /* every section opens the same way: a hairline, then an orange unit and a label in column 1 */
  .sec { padding-block: clamp(6.5rem, 15vh, 10.5rem) 0; row-gap: 0; }
  .sec > .rule { grid-column: 1 / -1; height: 1px; background: var(--line); margin-bottom: 1.25rem; }
  .light .sec > .rule { background: var(--line-d); }
  .k { display: inline-flex; align-items: center; gap: .625rem; align-self: start; padding-top: .5rem; }
  .k::before { content: ""; width: .375rem; height: .375rem; background: var(--orange); flex: none; }
  .sec > h2 { grid-column: 2 / 5; max-width: 20ch; }
  .light .label, .light .num { color: #5c5c61; }

  /* where light meets dark: four blocks in the next section's colour rise out of it at different speeds,
     edges on the grid lines, so the new section looks built from four columns moving behind the page */
  .join { position: relative; z-index: 2; height: clamp(4rem, 14vh, 9rem); display: grid; --col: calc((100% - 2 * var(--margin) - 3 * var(--gutter)) / 4 + var(--gutter));
    grid-template-columns: calc(var(--margin) + var(--col)) var(--col) var(--col) 1fr; }
  /* the blocks are taller than the join: they keep rising over the end of the section above until they have left the screen */
  .join i { display: block; align-self: end; height: calc(100% + 80vh); background: var(--c); transform-origin: bottom; transform: scaleY(var(--h, 0)); margin: 0 -1px -1px 0; will-change: transform; }
  .join i:last-child { margin-right: 0; }   /* the 1px overlap that hides seams would stick out past the page edge */
  .join.to-dark { --c: var(--ink); background-color: var(--paper); }
  .join.to-light { --c: var(--paper); background-color: var(--ink); }

  /* clients: one quiet line under the hero */
  .clients { padding-block: 4rem 0; }
  .clients > .rule { display: none; }
  .clients .wall { grid-column: 1 / -1; list-style: none; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); margin-top: 1.5rem; }
  .clients .wall li { height: clamp(5.5rem, 11vh, 7.5rem); position: relative; display: flex; align-items: center; justify-content: center; padding-inline: 1rem; }
  .clients .wall li:nth-child(n+5)::before { content: ""; position: absolute; top: 0; left: 50%; width: 2.5rem; height: 1px; margin-left: -1.25rem; background: #ffffff38; }
  .clients .wall img { width: var(--w, 8rem); height: auto; max-width: 100%; object-fit: contain; object-position: center; filter: brightness(0) invert(1); opacity: .72; transition: opacity .6s ease; }
  .clients .wall li.swap img { opacity: 0; }
  .clients .wall li:not(.swap):hover img { opacity: 1; }

  /* what we do */
  .ways-in { grid-column: 1 / -1; list-style: none; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); margin-top: clamp(3rem, 7vh, 5rem); }
  .ways-in li { display: flex; flex-direction: column; align-items: flex-start; border-top: 1px solid var(--line); padding: 1.25rem 1.5rem 0 0; }
  .ways-in .say { margin-top: 2.5rem; font-weight: 370; font-size: clamp(1.25rem, 1.75vw, 1.875rem); letter-spacing: -.03em; line-height: 1.1; min-height: 3.3em; }
  .ways-in .do { margin-top: 1.25rem; color: var(--grey); font-size: .9375rem; line-height: 1.5; max-width: 19rem; }
  .ways-in .link { margin-top: 1.25rem; }
  .what .parts { grid-column: 2 / 5; display: grid; grid-template-columns: repeat(3, 1fr); column-gap: var(--gutter); margin-top: clamp(3rem, 7vh, 5rem); }
  .part { border-top: 1px solid var(--line); padding: 1.25rem 1.5rem 0 0; }
  .part h4 { font-weight: 400; font-size: clamp(1.125rem, 1.35vw, 1.375rem); letter-spacing: -.02em; margin: 1.25rem 0 .6rem; }
  .part p { color: var(--grey); font-size: .9375rem; line-height: 1.5; max-width: 19rem; }

  /* the work: one pinned screen. A short scroll steps through the cases; each new image wipes up over the last */
  .work { position: relative; height: calc(100vh + (var(--n) - 1) * 50vh); margin-top: clamp(4.5rem, 10vh, 7rem); }
  .work-stage { position: sticky; top: 0; height: 100svh; display: flex; flex-direction: column; padding-block: 5.25rem 1.75rem; }
  .wk-top { align-items: center; padding-bottom: 1rem; }
  .wk-top .k { padding-top: 0; align-self: center; }
  .wk-names { grid-column: 2 / 4; display: flex; gap: 1.75rem; flex-wrap: wrap; }
  .wk-names button { background: none; border: 0; padding: .25rem 0 .55rem; font: inherit; font-size: .875rem; color: #77777c; cursor: pointer; position: relative; transition: color .25s; }
  .wk-names button::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 1px; background: var(--orange); transform: scaleX(var(--p, 0)); transform-origin: left; transition: transform .12s linear; }
  .wk-names button::before { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 1px; background: #ffffff2e; }
  .wk-names button.on { color: var(--paper); }
  @media (hover: hover) { .wk-names button:hover { color: var(--paper); } }
  .wk-names button:focus-visible { outline: 1px solid var(--orange); outline-offset: .25rem; }
  .wk-end { grid-column: 4; display: flex; justify-content: space-between; align-items: center; }
  .wk-count { color: var(--paper); }
  .wk-plates { position: relative; flex: 1; min-height: 0; margin-inline: var(--margin); overflow: hidden; background: var(--ink-2); }
  .wk-plate { position: absolute; inset: 0; overflow: hidden; clip-path: inset(100% 0 0 0); transition: clip-path .75s cubic-bezier(.76, 0, .18, 1); }
  .wk-plate.on { clip-path: inset(0 0 0 0); }
  .wk-plate > * { transform: scale(1.1); transition: transform 1.3s cubic-bezier(.2, .7, .2, 1); }
  .wk-plate.on > * { transform: none; }
  .wk-caps { position: relative; height: 8.5rem; margin-top: 1.5rem; }
  .wk-cap { position: absolute; inset: 0; padding-inline: var(--margin); display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); align-items: start; opacity: 0; transform: translateY(.75rem); transition: opacity .25s, transform .25s; pointer-events: none; }
  .wk-cap.on { opacity: 1; transform: none; transition: opacity .5s .25s, transform .6s cubic-bezier(.2, .7, .2, 1) .25s; pointer-events: auto; }
  .wk-cap h3 { grid-column: 1 / 3; font-weight: 370; font-size: clamp(1.75rem, 2.6vw, 3rem); letter-spacing: -.04em; line-height: 1.02; padding-right: 1.5rem; }
  .wk-cap p { grid-column: 3; color: #d0cfca; font-size: .9375rem; line-height: 1.45; padding-right: 1.5rem; }
  .wk-cap .res { color: var(--orange); font-size: .875rem; }
  .wk-cap .meta { grid-column: 4; display: flex; flex-direction: column; gap: .9rem; align-items: flex-start; }

  /* results */
  .results .fig { padding-right: 1.5rem; }
  .results .fig strong { display: block; font-weight: 300; font-size: clamp(3.5rem, 7vw, 8rem); letter-spacing: -.06em; line-height: .9; }
  .results .fig span { display: block; margin-top: 1rem; color: var(--grey); font-size: .9375rem; }
  .results .src { grid-column: 4; font-size: .9375rem; line-height: 1.5; color: #d0cfca; align-self: end; }
  .results .src b, .results .who b { display: block; font-weight: 400; color: var(--paper); margin-top: 1rem; }
  .results .second { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); border-top: 1px solid var(--line); margin-top: clamp(3rem, 7vh, 5rem); padding-top: 1.25rem; }
  .results blockquote { grid-column: 2 / 4; font-weight: 300; font-size: clamp(1.375rem, 2.1vw, 2.25rem); line-height: 1.18; letter-spacing: -.03em; }
  .results .who { grid-column: 4; align-self: end; font-size: .9375rem; }

  /* how a project runs */
  .process { padding-bottom: 0; }
  .process .stepsrow { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); grid-template-rows: repeat(4, auto); column-gap: var(--gutter); margin-top: clamp(3rem, 7vh, 5rem); }
  .terms { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); margin-top: clamp(3.5rem, 8vh, 5.5rem); padding-top: 1.25rem; border-top: 1px solid var(--line-d); align-items: baseline; }
  .terms .label { padding-top: 0; }
  .terms h4 { font-weight: 400; font-size: 1.0625rem; letter-spacing: -.015em; margin-bottom: .45rem; }
  .terms p { color: #45454a; font-size: .9375rem; line-height: 1.5; max-width: 18rem; padding-right: 1.5rem; }
  .pstep { border-top: 1px solid var(--line-d); padding: 1.25rem 1.5rem 0 0; display: grid; grid-row: span 4; grid-template-rows: subgrid; row-gap: 0; position: relative; }
  .pstep::before { content: ""; position: absolute; top: -1px; left: 0; width: 2rem; height: 1px; background: var(--orange); }
  .pstep h4 { font-weight: 400; font-size: clamp(1.125rem, 1.35vw, 1.375rem); letter-spacing: -.02em; margin: 1.25rem 0 .6rem; }
  .pstep p { color: #3d3d42; font-size: .9375rem; line-height: 1.5; max-width: 18rem; }
  .pstep p { margin-bottom: 1.5rem; }
  .pstep .you { align-self: start; padding-top: 1rem; border-top: 1px dotted #00000040; font-size: .875rem; color: #111113; max-width: 18rem; }
  .pstep .you .label { display: block; margin-bottom: .35rem; }

  /* studio */
  .studio2 .body { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); margin-top: clamp(3.5rem, 8vh, 6rem); align-items: end; }
  .studio2 .portrait { grid-column: 1 / 3; height: 45rem; overflow: hidden; position: relative; }
  .studio2 .portrait img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 10%; display: block; filter: grayscale(1) contrast(1.05); }
  @media (max-width: 61.9375rem) { .studio2 .portrait { height: 32rem; } .ways-in { grid-template-columns: 1fr 1fr; row-gap: 3rem; } }
  @media (max-width: 47.9375rem) { .studio2 .portrait { height: 24rem; } }
  .studio2 .note { grid-column: 3 / 5; display: flex; flex-direction: column; justify-content: flex-end; }
  .studio2 .note .big { font-weight: 300; font-size: clamp(1.375rem, 2.1vw, 2.25rem); line-height: 1.15; letter-spacing: -.03em; }
  .studio2 .note p { margin-top: 1.5rem; max-width: 32rem; color: #3d3d42; }
  .studio2 .note .cred { margin-top: 2.25rem; padding-top: 1.25rem; border-top: 1px solid var(--line-d); font-size: .875rem; color: #55555a; }
  .studio2 .sig { margin-top: 1.75rem; } .studio2 .sig span { display: block; }
  .row .side { grid-column: 4; } .row .side h5 { font-weight: 400; font-size: 1.0625rem; letter-spacing: -.015em; margin-bottom: .4rem; }
  .rows { grid-column: 1 / -1; margin-top: clamp(5rem, 12vh, 8.5rem); }
  .row { display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); border-top: 1px solid var(--line-d); padding-block: 1.5rem 2.25rem; align-items: start; }
  .row .label { padding-top: .35rem; }
  .row h4 { font-weight: 400; font-size: 1.0625rem; letter-spacing: -.015em; margin-bottom: .4rem; }
  .row p { font-size: .875rem; line-height: 1.5; max-width: 19rem; padding-right: 1.5rem; }
  .row .wide { grid-column: 2 / 4; } .row .wide h4 { font-size: clamp(1.25rem, 1.7vw, 1.75rem); font-weight: 370; letter-spacing: -.03em; line-height: 1.1; margin-bottom: .75rem; } .row .wide p { max-width: 30rem; }
  .row .link { grid-column: 4; justify-self: start; align-self: end; }
  .studio-end { height: clamp(4.5rem, 10vh, 7rem); }

  /* enquiry: two ways in */
  .enq .ways { grid-column: 2 / 5; display: grid; grid-template-columns: 1fr 2fr; column-gap: var(--gutter); margin-top: clamp(3rem, 7vh, 5rem); }
  .way { border-top: 1px solid var(--line); padding: 1.25rem 1.5rem 0 0; }
  .way h4 { font-weight: 400; font-size: clamp(1.125rem, 1.35vw, 1.375rem); letter-spacing: -.02em; margin: 1.25rem 0 .6rem; }
  .way p { color: var(--grey); font-size: .9375rem; line-height: 1.5; max-width: 22rem; }
  .way .pbtn { margin-top: 1.75rem; background: var(--paper); color: #111113; }
  .way form { display: grid; grid-template-columns: 1fr 1fr auto; column-gap: 1.5rem; align-items: end; margin-top: 1.25rem; }
  .way form input { background: transparent; border: 0; border-bottom: 1px solid #ffffff40; color: var(--paper); font: inherit; font-size: 1rem; padding: .75rem 0; outline: none; min-width: 0; }
  .way form input:focus { border-color: var(--orange); } .way form input::placeholder { color: #ffffff66; }
  .way .sent { grid-column: 1 / -1; color: var(--orange); font-size: .875rem; display: none; margin-top: 1rem; }

  footer.foot { display: block; padding: 0; margin-top: clamp(4.5rem, 10vh, 7rem); border-top: 1px solid var(--line); font-size: .9375rem; }
  .foot-main { padding-block: 2.5rem clamp(4rem, 9vh, 6rem); align-items: start; }
  .foot .mark svg { width: clamp(5rem, 7vw, 7rem); color: var(--paper); }
  .foot .mark p { margin-top: 1.75rem; color: var(--grey); font-size: .875rem; line-height: 1.5; max-width: 15rem; }
  .foot .col { display: flex; flex-direction: column; gap: .6rem; align-items: flex-start; }
  .foot .col .label { margin-bottom: .9rem; }
  .foot .col a:not(.link):hover, .foot-base a:hover { color: var(--orange); }
  .foot .col .link { margin-top: .5rem; }
  .foot-base { border-top: 1px solid var(--line); padding-block: 1.25rem 1.5rem; margin-inline: var(--margin); padding-inline: 0; align-items: center; }
  .foot-base .top { justify-self: end; }

  @media (max-width: 47.9375rem) {
    .sec > h2, .what .parts, .results .src, .results blockquote, .results .who, .studio2 .portrait, .studio2 .note, .enq .ways, .row .wide, .row .link, .row .side { grid-column: 1 / -1; }
    .sec > .k { grid-column: 1 / -1; padding: 0 0 1.25rem; }
    .join { grid-template-columns: repeat(4, 1fr); height: clamp(3rem, 9vh, 5rem); } .join i { height: calc(100% + 55vh); }
    .clients .wall { grid-template-columns: 1fr 1fr; } .clients .wall li:nth-child(n+7) { display: none; } .clients .wall li:nth-child(n+3):nth-child(-n+4)::before { content: ""; position: absolute; top: 0; left: 50%; width: 2.5rem; height: 1px; margin-left: -1.25rem; background: #ffffff38; } .clients .wall li { height: 4.75rem; } .clients .wall img { width: calc(var(--w, 8rem) * .66); }
    .what .parts, .process .stepsrow, .enq .ways { grid-template-columns: 1fr; row-gap: 2rem; }
    .process .stepsrow { grid-template-rows: none; } .pstep { display: flex; flex-direction: column; grid-row: auto; } .pstep .you { margin-top: .25rem; }
    .terms { grid-template-columns: 1fr; row-gap: 1.5rem; }
    .ways-in { grid-template-columns: 1fr; row-gap: 2.5rem; } .ways-in li { padding-right: 0; } .ways-in .say { margin-top: 1.25rem; min-height: 0; }
    .results .fig { margin-bottom: 2rem; } .results .second, .row { grid-template-columns: 1fr 1fr; } .row > * { grid-column: 1 / -1; margin-bottom: 1rem; }
    .studio2 .body { grid-template-columns: 1fr 1fr; } .studio2 .note { margin-top: 2rem; }
    .way form { grid-template-columns: 1fr; row-gap: 1rem; } .way form .btn { justify-self: start; }
    .foot-main { row-gap: 2.5rem; } .foot .mark { grid-column: 1 / -1; } .foot-base { row-gap: .75rem; } .foot-base .top { justify-self: start; }
    /* hero: let the heading wrap naturally, keep the buttons on one line each */
    .hero .statement .ln, .hero .statement .clip, .hero .statement .in { display: inline; }
    .hero .statement .clip { overflow: visible; } .hero .statement .in { transform: none; animation: none; } .hero .statement .ln::after { content: " "; display: inline; position: static; background: none; height: auto; transform: none; animation: none; opacity: 1; }
    .hero .act { flex-wrap: wrap; gap: 1rem 1.5rem; } .hero .act > a { flex: none; } .hero .act .t { white-space: nowrap; }
    /* work */
    .wk-names { grid-column: 1 / -1; grid-row: 2; flex-wrap: nowrap; gap: .375rem; margin-top: .9rem; } .wk-names button { flex: 1; font-size: 0; padding: 0; height: 1.5rem; margin-block: -.375rem; } .wk-names button::before, .wk-names button::after { height: 2px; } .wk-end { grid-column: 2; }
    .work-stage { padding-block: 5rem 1.25rem; }
    .wk-caps { height: 13.5rem; margin-top: 1.25rem; }
    .wk-cap { grid-template-columns: 1fr 1fr; } .wk-cap h3, .wk-cap p, .wk-cap .meta { grid-column: 1 / -1; } .wk-cap p { margin-top: .75rem; padding: 0; } .wk-cap .meta { margin-top: .9rem; flex-direction: row; gap: 1.25rem; align-items: center; }
  }
  @media (prefers-reduced-motion: reduce) {
    .join { height: 0; } .join i { display: none; }
    .wk-plate, .wk-plate > *, .wk-cap, .wk-cap.on { transition: none; }
  }
'''

def sec(cls, label, inner, tag='section', extra=''):
    return f'<{tag} class="sec grid4 {cls}"{extra}><i class="rule"></i><span class="label k">{label}</span>\n{inner}\n</{tag}>'

L = 'https://cdn.prod.website-files.com/6ae21a9bfa755795687adbc6/'
CLIENTS = [('Eschler Asset Management', L + '6ae3b48a46c0b838e90308ce_logo-eschler.svg'), ('Torre Search', L + '6ae3b48aaba10937222b954c_logo-torre-search.svg'),
           ('Crown Mayfair', L + '6ae3b4871b95a4aa67514fd6_logo-crown-mayfair.svg'), ('Regenta', L + '6ae3b487473ce76dfeb78363_logo-regenta.svg'),
           ('Preece House', L + '6ae3b48b7811e39cbf9aefd9_logo-preece-house.svg'), ('Carmelcrest', L + '6ae3b48cc4192baee57a53e4_logo-carmelcrest.svg'),
           ('Casa', L + '6ae3b488a0c3b34535b810fd_logo-casa.svg'), ('Met Foods', L + '6ae3b48c5d3d7dad2a03a6c1_logo-met-foods.svg'),
           ('Tidywork Studio', 'https://cdn.prod.website-files.com/6ae89a79ac149530e34a9c17/6ae8b7494051399ee0bf919c_6ae8b724a1bbe6b802b3eef3_logo-tidywork-studio.svg'), ('Set Connect', L + '6ae3b48ddf5f01a5e7343861_logo-set-connect.svg'),
           ('Shillingham', L + '6ae3b4895d3d7dad2a03a5a4_logo-shillingham.svg'), ('Throda', L + '6ae3b48ab21b349f6905da9a_logo-throda.svg')]

AGENCY = re.findall(r'<img alt="([^"]+)" src="([^"]+)"', logos)
assert len(AGENCY) >= 4, AGENCY
ALL_LOGOS = CLIENTS + AGENCY
# Optical sizing. (width / height, share of the logo's box that is ink), measured from the SVGs.
# Every logo gets the same box area, nudged up for thin marks and down for heavy ones, then capped.
SHAPE = {'Eschler Asset Management': (3.67, .154), 'Torre Search': (2.19, .232), 'Crown Mayfair': (3.32, .076), 'Regenta': (6.00, .256),
         'Preece House': (2.03, .393), 'Carmelcrest': (3.53, .202), 'Casa': (2.74, .290), 'Met Foods': (6.21, .514),
         'Tidywork Studio': (1.90, .497), 'Set Connect': (5.59, .341), 'Shillingham': (1.94, .215), 'Throda': (2.22, .113),
         'Arm': (3.28, .488), 'Intel': (2.59, .430), 'Nvidia': (5.47, .403), 'AMD': (4.19, .478), 'Mubadala': (9.75, .232)}
def logo_w(name):
    r, fill = SHAPE[name]
    w = 3.85 * r ** .5 * min(1.3, (.3 / fill) ** .25)
    w = min(w, 10.75, 2.9 * r)         # cap the width, and the height at 2.9rem
    return round(w, 2)
ALL_LOGOS = [(n, u, logo_w(n)) for n, u in ALL_LOGOS]
import json, html as _html
WALL = ('  <ul class="wall" data-all="' + _html.escape(json.dumps(ALL_LOGOS), quote=True) + '">'
        + ''.join(f'<li><img alt="{n}" src="{u}" style="--w:{w}rem"></li>' for n, u, w in ALL_LOGOS[:12]) + '</ul>')

MAIN = f'''<main id="top">

{hero}
<div class="join to-dark" aria-hidden="true"><i style="--d:1"></i><i style="--d:1.9"></i><i style="--d:1.6"></i><i style="--d:1.3"></i></div>

<!-- clients -->
{sec('clients', 'Clients', WALL)}

<!-- ways in: the situations clients arrive with, in their words -->
{sec('what', 'Where we come in', """  <h2 class="reveal">Most projects start with one of these.</h2>
  <ol class="ways-in">
    <li><span class="num">01</span><p class="say">The site no longer looks like the business.</p><p class="do">A brand and site that show where the business is now, with the story settled before any design starts.</p></li>
    <li><span class="num">02</span><p class="say">Investors will judge us on this site first.</p><p class="do">A site written and designed for people who read every word closely and look for reasons to say no.</p></li>
    <li><span class="num">03</span><p class="say">We have something to sell before it exists.</p><p class="do">Imagery and films of the building, product or place, made in-house and used across the whole sale.</p></li>
    <li><span class="num">04</span><p class="say">The site launched, and then it stood still.</p><p class="do">Adapt: a plan for what the site should do next, and the time to see it through, month by month.</p><a class="link" href="https://www.pixelsilo.net/adapt">How Adapt works</a></li>
  </ol>""")}

<!-- the work: one pinned screen, a short scroll per case -->
<section class="work" id="work" style="--n:{N}">
  <div class="work-stage">
    <div class="wk-top grid4"><span class="label k">Selected work</span><div class="wk-names" id="wkNames" role="group" aria-label="Case studies">{names}</div><div class="wk-end"><a class="link" href="https://www.pixelsilo.net/work">All work</a><span class="num wk-count" id="wkCount">01 / {N:02d}</span></div></div>
    <div class="wk-plates">
{chr(10).join(plate(i, c) for i, c in enumerate(CASES))}
    </div>
    <div class="wk-caps">
{chr(10).join(cap(i, c) for i, c in enumerate(CASES))}
    </div>
  </div>
</section>

<!-- results -->
{sec('results', 'Results', """  <div class="fig" style="grid-column:2"><strong>50%+</strong><span>more website leads</span></div>
  <div class="fig" style="grid-column:3"><strong>35%</strong><span>higher engagement rate</span></div>
  <p class="src">"Our new website has increased website leads by over 50% and our engagement rate by 35%, leading to more viewings and sales."<b>Joel Rayney</b><span class="label">SiteSales (now Regenta)</span></p>
  <div class="second">
    <span class="label k">Said about the work</span>
    <blockquote>"The site now explains us clearly to allocators and managers, which our old one never did."</blockquote>
    <div class="who"><b>Theron de Ris CFA CAIA</b><span class="label">Founder, Eschler Asset Management LLP</span></div>
  </div>""")}
<div style="height:clamp(4.5rem, 10vh, 7rem)"></div>
<div class="join to-light" aria-hidden="true"><i style="--d:1.3"></i><i style="--d:1.6"></i><i style="--d:1.9"></i><i style="--d:1"></i></div>

<div class="light" id="studio">

<!-- how a project runs -->
{sec('process', 'How a project runs', """  <h2 class="reveal">Four steps from the first conversation to launch.</h2>
  <div class="stepsrow">
    <div class="pstep"><span class="num">01</span><h4>Brief</h4><p>We talk through the business, who you need to convince and what's getting in the way.</p><div class="you"><span class="label">From you</span>A conversation, and what you already have.</div></div>
    <div class="pstep"><span class="num">02</span><h4>Plan</h4><p>The story and structure of the site, set out as wireframes with the real words in them.</p><div class="you"><span class="label">From you</span>A read through, and your comments.</div></div>
    <div class="pstep"><span class="num">03</span><h4>Design and build</h4><p>Brand, pages and imagery made together, and shared with you as the work takes shape.</p><div class="you"><span class="label">From you</span>Feedback at the points we agree.</div></div>
    <div class="pstep"><span class="num">04</span><h4>Launch and after</h4><p>We put it live, look after anything that needs fixing, and agree what comes next.</p><div class="you"><span class="label">From you</span>Sign-off, and what matters next.</div></div>
  </div>
  <div class="terms">
    <span class="label">Working with us</span>
    <div><h4>One person, start to finish</h4><p>You brief the person who designs and builds it, so nothing gets lost in a handoff.</p></div>
    <div><h4>Working the way you do</h4><p>Meetings, calls, email or a quick video, whichever suits. We fit around your team and your diary.</p></div>
    <div><h4>Yours to keep</h4><p>Built on the platform that suits the business, with the site and its accounts in your name.</p></div>
  </div>""")}

<!-- the studio -->
{sec('studio2', 'The studio', f"""  <h2 class="reveal">What does someone need to believe about you in the first five seconds?</h2>
  <div class="body">
    {portrait.replace('<figure class="portrait">', '<figure class="portrait" data-module="portrait-3d" data-plate="/dist/portrait-3d/plate.webp" data-person="/dist/portrait-3d/person.webp" data-smooth="0.08">')}
    <div class="note">
      <p class="big">Every project starts with that question, before anyone opens a design file.</p>
      <p>Strategy, brand, website and imagery are then planned and made in one studio in Cambridgeshire, by the same hands, so nothing waits for a handoff.</p>
      <p class="cred">Before the studio, fifteen years leading brand and digital work for Arm, Intel, Nvidia, AMD and Mubadala.</p>
      <div class="sig"><span>Luke</span><span class="label">Founder &amp; Creative Principal</span></div>
    </div>
  </div>
  <div class="rows">
    <div class="row"><span class="label">What we make</span>
      <div><h4>Brand</h4><p>Positioning, identity and the words around it, settled first so the rest of the work stands on them.</p></div>
      <div><h4>Websites and tools</h4><p>Built on the platform that suits the business, with the tools around it to run it day to day.</p></div>
      <div><h4>Imagery</h4><p>Abstract 3D, films and product visuals, made in-house so they match the brand and the site.</p></div>
    </div>
    <div class="row ai"><span class="label">With AI</span>
      <div class="wide"><h4>AI takes the legwork. The judgement stays with people.</h4><p>Research, first drafts, mockups and code move far faster than they did. That time goes back into the strategy and the craft, the parts a client is really paying for.</p></div>
    </div>
    <div class="row"><span class="label">After launch</span>
      <div class="wide"><h4>Adapt: a plan for your site, and the time to see it through.</h4><p>Each month we take the next step in the plan, handle your requests alongside it, and review where the site has got to.</p></div>
      <a class="link" href="https://www.pixelsilo.net/adapt">How Adapt works</a>
    </div>
  </div>""")}
<div class="studio-end"></div>
<div class="join to-dark" aria-hidden="true"><i style="--d:1"></i><i style="--d:1.6"></i><i style="--d:1.9"></i><i style="--d:1.3"></i></div>
</div>

<!-- enquiry -->
{sec('enq', 'Enquiries', f"""  <h2 class="reveal">Tell us what your business needs next.</h2>
  <div class="ways">
    <div class="way"><span class="num">01</span><h4>Start a project</h4><p>Send a few lines about the business and what you need. We'll reply with questions, or a time to talk.</p><a class="pbtn" href="mailto:luke@pixelsilo.net"><span class="u"></span><span class="t">luke@pixelsilo.net</span>{arrow}</a></div>
    <div class="way"><span class="num">02</span><h4>Get a first-impressions review</h4><p>Send us your site and we'll tell you how it reads to a serious buyer on a first visit. By email, no call needed.</p>
      <form id="fi"><input type="url" required placeholder="Your website" aria-label="Your website"><input type="email" required placeholder="Your email" aria-label="Your email"><button class="btn" type="submit">Send my site</button><p class="sent" id="sent">Local prototype, so nothing was sent.</p></form>
    </div>
  </div>""", extra=' id="enquire"')}

</main>

<footer class="foot">
  <div class="foot-main grid4">
    <div class="mark">{re.search(r'<svg viewBox="0 0 162 96".*?</svg>', header, re.S).group(0)}<p>Brand, websites and imagery for businesses that value judgement and craft above all else.</p></div>
    <div class="col"><span class="label">Site</span><a href="#work">Work</a><a href="#studio">Studio</a><a href="https://www.pixelsilo.net/adapt">Adapt</a><a href="#enquire">Enquiries</a></div>
    <div class="col"><span class="label">Contact</span><a href="mailto:luke@pixelsilo.net">luke@pixelsilo.net</a><span>Cambridgeshire, UK</span></div>
    <div class="col"><span class="label">Availability</span><span>Scoping projects for early 2027</span><a class="link" href="#enquire">Start a project</a></div>
  </div>
  <div class="foot-base grid4"><span class="num">&copy; 2026 PIXEL SILO</span><span class="num">Perception, engineered</span><a class="num" href="https://www.pixelsilo.net/privacy-policy">Privacy</a><a class="num top" href="#top">Back to top</a></div>
</footer>
'''

PAGE_JS = r'''<script>
  // reveals, header colour over light sections, and the work showcase
  (() => {
    const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .25 });
    document.querySelectorAll('.reveal').forEach(el => io.observe(el));

    const header = document.querySelector('header'), lights = [...document.querySelectorAll('.light')];
    const onLight = () => header.classList.toggle('on-light', lights.some(l => { const r = l.getBoundingClientRect(); return r.top < 40 && r.bottom > 40; }));
    addEventListener('scroll', onLight, { passive: true }); onLight();
    document.getElementById('fi').addEventListener('submit', e => { e.preventDefault(); document.getElementById('sent').style.display = 'block'; });

    // client wall: twelve cells, one at a time fades to a logo that isn't on show
    (() => {
      const wall = document.querySelector('.wall'); if (!wall) return;
      const all = JSON.parse(wall.dataset.all), cells = [...wall.children];
      all.forEach(a => { new Image().src = a[1]; });
      let last = -1;
      setInterval(() => {
        const r = wall.getBoundingClientRect();
        if (document.hidden || r.bottom < 0 || r.top > innerHeight) return;
        const live = cells.filter(c => c.offsetParent), shown = new Set(live.map(c => c.firstChild.getAttribute('src')));
        const spare = all.filter(a => !shown.has(a[1])); if (!spare.length || live.length < 2) return;
        let i; do { i = Math.floor(Math.random() * live.length); } while (i === last); last = i;
        const cell = live[i], img = cell.firstChild, [n, u, w] = spare[Math.floor(Math.random() * spare.length)];
        cell.classList.add('swap');
        setTimeout(() => { img.alt = n; img.style.setProperty('--w', w + 'rem'); img.src = u; const show = () => cell.classList.remove('swap'); img.decode ? img.decode().then(show, show) : show(); }, 620);
      }, 1500);
    })();

    // joins: the four blocks rise one just after another and stay staggered for the whole move.
    // Scroll sets where each should be (eased in and out); a soft follow then glides it there.
    const joins = [...document.querySelectorAll('.join')].map(j => ({ j, cols: [...j.children].map(c => ({ c, d: parseFloat(c.style.getPropertyValue('--d')), to: 0, at: 0 })) }));
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const easeIO = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
    const SPAN = .91;   // share of the move each block takes; the rest is the stagger
    let running = false;
    const aim = () => joins.forEach(({ j, cols }) => {
      const r = j.getBoundingClientRect(), vh = innerHeight;
      if (r.top > vh * 1.7 || r.bottom < -vh * .2) return;
      const run = vh * .86 - r.top;   /* px scrolled since the join came into view */
      cols.forEach(o => { o.to = reduce ? 1 : clamp(run * .4 * o.d / o.c.offsetHeight); /* --d is each block's speed; the top edge climbs .4 to .76 of the scroll */ });
    });
    const glide = () => {
      let moving = false;
      joins.forEach(({ cols }) => cols.forEach(o => {
        const gap = o.to - o.at;
        if (Math.abs(gap) < .0005) { if (o.at !== o.to) { o.at = o.to; o.c.style.setProperty('--h', o.at.toFixed(4)); } return; }
        o.at += gap * (reduce ? 1 : .11); moving = true;
        o.c.style.setProperty('--h', o.at.toFixed(4));
      }));
      if (moving) requestAnimationFrame(glide); else running = false;
    };
    const grow = () => { aim(); if (!running) { running = true; requestAnimationFrame(glide); } };
    addEventListener('scroll', grow, { passive: true }); addEventListener('resize', grow); grow();

    // the work: scroll position picks a case; the change itself runs on its own clock, so it always feels quick
    const work = document.getElementById('work');
    const plates = [...work.querySelectorAll('.wk-plate')], caps = [...work.querySelectorAll('.wk-cap')];
    const names = [...work.querySelectorAll('.wk-names button')], count = document.getElementById('wkCount');
    const n = plates.length; let active = 0, inView = false;
    // video only plays while its case is showing and the section is on screen (saves battery; iOS Low Power Mode stays happy)
    const media = () => plates.forEach((p, j) => { const v = p.querySelector('video'); if (!v) return;
      if (j === active && inView && !reduce) { const pr = v.play(); if (pr) pr.catch(() => {}); } else v.pause(); });
    new IntersectionObserver(([e]) => { inView = e.isIntersecting; media(); }).observe(work);
    const span = () => work.offsetHeight - innerHeight;
    const set = i => {
      if (i === active) return; active = i;
      plates.forEach((p, j) => p.classList.toggle('on', j <= i));     // earlier plates stay underneath, so going back wipes down
      plates.forEach((p, j) => p.toggleAttribute('aria-hidden', j !== i));
      caps.forEach((c, j) => { c.classList.toggle('on', j === i); c.toggleAttribute('inert', j !== i); c.toggleAttribute('aria-hidden', j !== i); });
      names.forEach((b, j) => { b.classList.toggle('on', j === i); j === i ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current'); });
      media();
      count.textContent = String(i + 1).padStart(2, '0') + ' / ' + String(n).padStart(2, '0');
    };
    const rest = i => work.offsetTop + span() * i / (n - 1);        // where the page settles for case i: the first where it pins, the last where it lets go
    const pinned = () => { const r = work.getBoundingClientRect(); return r.top <= 1 && r.bottom >= innerHeight - 1; };
    const onScroll = () => {
      const at = -work.getBoundingClientRect().top / span() * (n - 1);   /* 0 at the first case, n - 1 at the last; below 0 while arriving */
      set(clamp(Math.round(at), 0, n - 1));
      names.forEach((b, i) => b.style.setProperty('--p', clamp(at - i + 1).toFixed(3)));   // each bar fills over the step before its case; the first as the section arrives
    };
    addEventListener('scroll', onScroll, { passive: true }); onScroll();

    // moving: one case per gesture, and the page always settles on a case
    let anim = 0, animating = false, lockUntil = 0, lastWheel = 0, lastMag = 0, touching = false, idle = 0;
    const go = top => {
      cancelAnimationFrame(anim);
      if (window.lenis) {                                           // smooth scroll is on: let Lenis do the glide
        animating = true;
        window.lenis.scrollTo(top, { duration: .62, easing: easeIO, lock: true, force: true, onComplete: () => { animating = false; } });
        return;
      }
      const from = scrollY, dist = top - from, t0 = performance.now(), dur = reduce ? 0 : 620;
      animating = true;
      const step = now => {
        const k = dur ? clamp((now - t0) / dur) : 1;
        scrollTo(0, from + dist * easeIO(k));
        if (k < 1) anim = requestAnimationFrame(step); else animating = false;
      };
      anim = requestAnimationFrame(step);
    };
    const next = dir => {                                           // the case after (or before) the one on show
      const i = active + dir;
      return i >= 0 && i < n ? rest(i) : undefined;
    };
    addEventListener('wheel', e => {
      if (e.ctrlKey) return;
      const dir = Math.sign(e.deltaY); if (!dir) return;
      const now = performance.now(), mag = Math.abs(e.deltaY);
      if (!pinned()) { lastWheel = now; lastMag = mag; return; }    // still track the gesture, so a flick that carries you in doesn't count as a new push
      // a gesture is one unbroken stream of wheel events (a flick, its momentum, a fast spin of a mouse wheel).
      // It counts once. A new one starts after a pause, or when the user pushes again harder mid-coast.
      const fresh = now - lastWheel > 200 || (mag > lastMag * 1.8 && mag > 12);
      lastWheel = now; lastMag = mag;
      const take = () => { e.preventDefault(); e.stopImmediatePropagation(); };
      if (animating || now < lockUntil || !fresh) {
        take();
        // arriving mid-glide: stop on the case that's showing rather than coasting on into the next
        if (!animating && window.lenis && Math.abs(window.lenis.targetScroll - rest(active)) > 4) go(rest(active));
        return;
      }
      const to = next(dir); if (to === undefined) return;           // past the first or last case: the page (and Lenis) scroll as normal
      take(); go(to); lockUntil = now + 650;
    }, { passive: false });
    addEventListener('keydown', e => {
      const dir = ['ArrowDown', 'PageDown', ' '].includes(e.key) ? 1 : ['ArrowUp', 'PageUp'].includes(e.key) ? -1 : 0;
      if (!dir || !pinned() || /^(INPUT|TEXTAREA|SELECT|BUTTON|A)$/.test(e.target.tagName) && e.key === ' ') return;
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
      const to = next(dir); if (to === undefined) return;
      e.preventDefault(); if (!animating) go(to);
    });
    const settle = () => {
      if (animating || touching || !pinned()) return;
      const y = scrollY; let best = rest(0);
      for (let i = 1; i < n; i++) if (Math.abs(rest(i) - y) < Math.abs(best - y)) best = rest(i);
      const d = Math.abs(best - y), outside = y < rest(0) || y > rest(n - 1);
      if (d > 4 && d < innerHeight * (outside ? .12 : .3)) go(best);   // near the ends it lets go, so you can leave the section
    };
    addEventListener('scroll', () => { clearTimeout(idle); if (!animating) idle = setTimeout(settle, 170); }, { passive: true });
    addEventListener('touchstart', () => { touching = true; cancelAnimationFrame(anim); if (!window.lenis) animating = false; }, { passive: true });
    addEventListener('touchend', () => { touching = false; clearTimeout(idle); idle = setTimeout(settle, 170); }, { passive: true });
    names.forEach((b, i) => b.addEventListener('click', () => go(rest(i))));
  })();
</script>'''

import os as _os
_root = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'src')
STAMP = int(max(_os.path.getmtime(_os.path.join(_root, f)) for f in ('global/smooth-scroll.js', 'modules/portrait-3d.js')))   # cache-buster: changes when either module does
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PIXEL SILO: homepage v2 (local prototype)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@100..900&family=Geist+Mono:wght@400&display=swap" rel="stylesheet">
<style>{css}{CSS2}</style>
</head>
<body>

<div class="rules" aria-hidden="true"><span></span><span></span><span></span><span></span></div>

{header}

{MAIN}
<div class="cursor" id="cursor" aria-hidden="true"></div><div class="cursor-heat" id="heat" aria-hidden="true"></div>

{PAGE_JS}
<!-- the live site's smooth scroll (src/global/smooth-scroll.js, Lenis 1.3) and portrait module (src/modules/portrait-3d.js) -->
<script type="importmap">{{ "imports": {{ "lenis": "/node_modules/lenis/dist/lenis.mjs" }} }}</script>
<script type="module">
  import smoothScroll from '/src/global/smooth-scroll.js?v={STAMP}';
  import portrait3d from '/src/modules/portrait-3d.js?v={STAMP}';
  smoothScroll();
  document.querySelectorAll('[data-module="portrait-3d"]').forEach(el => portrait3d(el));
</script>

{hero_js}

{cursor_js}
</body>
</html>
'''
assert '—' not in MAIN and '–' not in MAIN
open('home-v2.html', 'w', encoding='utf-8', newline='\n').write(page)
print('ok', len(page))
