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

# ---- hero icons: the four points, each built from squares (see icons-squares-anim.html) ----
# Each shape is its own layer (.L) with its shading in a second layer (.B), so the motion only moves finished pictures.
import math as _m
def _rect(x, y, w, h=None):
    h = w if h is None else h
    return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
def _sq(cx, cy, s, deg=0):
    a, h = _m.radians(deg), s / 2
    return [(cx + x * _m.cos(a) - y * _m.sin(a), cy + x * _m.sin(a) + y * _m.cos(a)) for x, y in ((-h, -h), (h, -h), (h, h), (-h, h))]
_f = lambda n: f'{round(n, 2):g}'
_path = lambda pts: 'M' + 'L'.join(f'{_f(x)} {_f(y)}' for x, y in pts) + 'Z'
_pct = lambda pts: 'polygon(' + ','.join(f'{_f(x / .48)}% {_f(y / .48)}%' for x, y in pts) + ')'
HERO_ICONS = {
    'founder': [dict(id='frame', d=_rect(4, 4, 40), base='g', blobs=[(4, 4, 12, 'w'), (44, 44, 12, 'p')]),
                dict(id='turn', d=_sq(24, 24, 28.28, 45), base='k', blobs=[(24, 24, 11, 'o'), (4, 24, 7, 'g')]),
                dict(id='core', d=_rect(14, 14, 20), base='o', blobs=[(14, 14, 7, 'y'), (34, 34, 8, 'd')])],
    'launch':  [dict(id='plan', d=[(4, 10), (4, 44), (38, 44)], base='g', blobs=[(4, 44, 12, 'w'), (20, 30, 9, 'p')]),
                dict(id='lift', d=[(10, 4), (44, 4), (44, 38)], base='o', blobs=[(44, 4, 12, 'd'), (26, 18, 9, 'y')])],
    'ai':      [dict(id='base', d=_sq(24, 24, 29), base='k', blobs=[(10, 10, 9, 'g'), (38, 38, 9, 'g')]),
                dict(id='turn', d=_sq(24, 24, 29, 45), base='o', blobs=[(24, 4, 8, 'y'), (44, 24, 8, 'd')]),
                dict(id='turn', d=_sq(24, 24, 29, 45), within=_sq(24, 24, 29), wid='base', base='p', blobs=[(24, 24, 9, 'o'), (12, 30, 7, 'w')])],
    'after':   [dict(id='outer', d=_sq(24, 24, 38, 0), base='g', blobs=[(5, 5, 10, 'w'), (43, 43, 10, 'p')]),
                dict(id='mid', d=_sq(24, 24, 28, 15), base='p', blobs=[(38, 36, 9, 'o'), (10, 12, 8, 'w')]),
                dict(id='inner', d=_sq(24, 24, 17, 30), base='o', blobs=[(17, 17, 5, 'y'), (31, 31, 6, 'd')])],
}
_at = lambda x, y: f'{_f(x / .48)}% {_f(y / .48)}%'      # a pivot point on the 48 grid
def _cube(th, ph, a=24.5):
    """A cube turned by th and tipped by ph, drawn flat; its three visible faces (the JS turns it with the same maths)."""
    h, c, sn, cp, sp = a / 2, _m.cos(th), _m.sin(th), _m.cos(ph), _m.sin(ph)
    def V(x, y, z):
        X, Z = x * c + z * sn, -x * sn + z * c
        return (24 + X, 24 - (y * cp - Z * sp))
    return dict(front=[V(-h, h, h), V(h, h, h), V(h, -h, h), V(-h, -h, h)], left=[V(-h, h, -h), V(-h, h, h), V(-h, -h, h), V(-h, -h, -h)],
                top=[V(-h, h, -h), V(h, h, -h), V(h, h, h), V(-h, h, h)])
_CUBE = _cube(_m.pi / 4, _m.asin(_m.tan(_m.pi / 6)))
HERO_ICONS.update({
    'brand':     [dict(id='body', d=_rect(4, 4, 30), base='k', blobs=[(4, 4, 9, 'g')]),
                  dict(id='glow', d=_rect(0, 0, 48), within=_rect(4, 4, 30), wid='body', base=None, o=_at(36, 36), blobs=[(33, 33, 15, 'o'), (30, 30, 8, 'y')]),
                  dict(id='stamp', d=_rect(28, 28, 16), base='o', o=_at(36, 36), blobs=[(28, 28, 6, 'y'), (44, 44, 7, 'd')])],
    'web':       [dict(id='a', d=_rect(4, 4, 24), base='g', blobs=[(28, 28, 8, 'p'), (4, 4, 8, 'w')]),
                  dict(id='b', d=_rect(12, 12, 24), base='p', blobs=[(36, 36, 9, 'o'), (12, 12, 7, 'w')]),
                  dict(id='c', d=_rect(20, 20, 24), base='o', blobs=[(20, 20, 8, 'y'), (44, 44, 10, 'd')])],
    'imagery':   [dict(id='left', d=_CUBE['left'], base='k', blobs=[(24, 44, 9, 'g'), (24, 24, 6, 'o')]),
                  dict(id='front', d=_CUBE['front'], base='o', blobs=[(41, 14, 9, 'y'), (24, 44, 9, 'd')]),
                  dict(id='top', d=_CUBE['top'], base='p', blobs=[(24, 4, 8, 'w'), (24, 24, 8, 'o')])],
    'outgrown':  [dict(id='site', d=_rect(4, 28, 16), base='g', blobs=[(4, 44, 8, 'w'), (20, 28, 6, 'p')]),
                  dict(id='grow', d=_rect(12, 4, 32), base='o', o=_at(12, 36), blobs=[(44, 4, 12, 'y'), (44, 36, 10, 'd')]),
                  dict(id='grow', d=_rect(12, 4, 32), within=_rect(4, 28, 16), wid='site', o=_at(12, 36), base='p', blobs=[(12, 36, 6, 'o')])],
    'judged':    [dict(id='beam', d=[(4, 32), (20, 4), (44, 28), (16, 44)], base='p', blobs=[(10, 38, 10, 'o'), (32, 16, 10, 'w')]),
                  dict(id='small', d=_rect(4, 32, 12), base='o', blobs=[(4, 32, 5, 'y'), (16, 44, 6, 'd')]),
                  dict(id='large', d=_rect(20, 4, 24), base='g', o=_at(20, 4), blobs=[(20, 28, 9, 'p'), (44, 4, 9, 'w')])],
    'unbuilt':   [dict(id='ghost', d=_rect(4, 4, 40), base='g', blobs=[(4, 4, 14, 'w'), (44, 44, 9, 'w'), (24, 24, 9, 'p')]),
                  dict(id='real', d=[(44, 4), (44, 44), (4, 44)], base='o', o=_at(44, 44), blobs=[(44, 44, 12, 'd'), (26, 28, 9, 'y')])],
    'still':     [dict(id='rest', d=_rect(6, 18, 24), base='g', blobs=[(6, 42, 9, 'w'), (30, 18, 7, 'p')]),
                  dict(id='go', d=_sq(27, 21, 24, 18), base='o', o=_at(27, 21), blobs=[(27, 5, 8, 'y'), (42, 32, 9, 'd')]),
                  dict(id='go', d=_sq(27, 21, 24, 18), within=_rect(6, 18, 24), wid='rest', o=_at(27, 21), base='p', blobs=[(22, 30, 7, 'o')])],
    'onePerson': [dict(id='field', d=_rect(4, 4, 40), base='p', blobs=[(4, 4, 12, 'w'), (44, 44, 10, 'w')]),
                  dict(id='band', d=[(-40, 80), (36, 4), (44, 4), (44, 12), (-32, 88)], within=_rect(4, 4, 40), wid='field', base='o', blobs=[(4, 44, 9, 'y'), (44, 4, 10, 'd')])],
    'yourWay':   [dict(id='you', d=[(4, 4), (24, 4), (24, 24), (44, 24), (44, 44), (4, 44)], base='k', blobs=[(24, 24, 10, 'o'), (4, 44, 9, 'g')]),
                  dict(id='us', d=_rect(24, 4, 20), base='o', blobs=[(24, 4, 8, 'y'), (44, 24, 9, 'd')])],
    'yours':     [dict(id='a', d=[(3, 3), (43, 3), (3, 43)], base='k', blobs=[(22, 22, 10, 'o'), (3, 3, 9, 'g')]),
                  dict(id='b', d=[(45, 5), (45, 45), (5, 45)], base='g', blobs=[(26, 26, 10, 'p'), (45, 45, 10, 'w')]),
                  dict(id='core', d=_rect(17, 17, 14), base='o', blobs=[(17, 17, 5, 'y'), (31, 31, 6, 'd')])],
    'start':     [dict(id='large', d=_rect(4, 4, 40), base='g', o=_at(4, 44), blobs=[(44, 4, 12, 'w'), (30, 18, 8, 'p')]),
                  dict(id='mid', d=_rect(4, 18, 26), base='p', o=_at(4, 44), blobs=[(30, 18, 8, 'o'), (4, 18, 6, 'w')]),
                  dict(id='seed', d=_rect(4, 32, 12), base='o', o=_at(4, 44), blobs=[(16, 32, 5, 'y'), (4, 44, 5, 'd')])],
    'review':    [dict(id='lens', d=[(4, 24), (24, 7), (44, 24), (24, 41)], base='p', blobs=[(4, 24, 8, 'w'), (44, 24, 9, 'o')]),
                  dict(id='pupil', d=_sq(24, 24, 17, 45), base='o', blobs=[(24, 14, 6, 'y'), (24, 34, 7, 'd')]),
                  dict(id='dot', d=_sq(24, 24, 5, 45), base='k', blobs=[])],
})
_uid = [0]
def _svg(d, inner):
    _uid[0] += 1; i = f'hic{_uid[0]}'
    return f'<svg viewBox="0 0 48 48" aria-hidden="true"><clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{inner}</g></svg>'
def hero_icon(key):
    out = []
    for s in HERO_ICONS[key]:
        d = _path(s['d'])
        blobs = ''.join(f'<circle cx="{x}" cy="{y}" r="{_f(r * 1.3)}" style="fill:var(--{c})" filter="url(#icmelt)"/>' for x, y, r, c in s['blobs'])
        grain = f'<div class="G" style="clip-path:{_pct(s["d"])};--gd:{(_uid[0] % 9) / 10}"><i></i></div>' if s['base'] else ''
        flat = _svg(d, f'<path d="{d}" style="fill:var(--{s["base"]})"/>') if s['base'] else ''
        pivot = f' style="transform-origin:{s["o"]}"' if s.get('o') else ''
        layer = f'<div class="L" data-s="{s["id"]}"{pivot}>{flat}<div class="B">{_svg(d, blobs)}</div>{grain}</div>'
        out.append(f'<div class="W" data-w="{s["wid"]}" style="clip-path:{_pct(s["within"])}">{layer}</div>' if 'within' in s else layer)
    return f'<span class="ic" data-key="{key}" aria-hidden="true">{"".join(out)}</span>'
ICON_DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
             '<filter id="icmelt" x="-60%" y="-60%" width="220%" height="220%" color-interpolation-filters="sRGB">'
             '<feGaussianBlur stdDeviation="3.8" result="b"/><feTurbulence type="fractalNoise" baseFrequency="1.9" numOctaves="2" seed="11" result="n"/>'
             '<feDisplacementMap in="b" in2="n" scale="5.5" xChannelSelector="R" yChannelSelector="G"/></filter></defs></svg>')
hero = re.sub(r'<div class="fact rise" style="--d:[^"]*">', '<div class="fact">', hero)
assert hero.count('<div class="fact">') == 4
for _n, _k in (('01', 'founder'), ('02', 'launch'), ('03', 'ai'), ('04', 'after')):
    _old = f'<div class="head"><span class="num">{_n}</span></div>'
    assert hero.count(_old) == 1
    hero = hero.replace(_old, f'<div class="head"><span class="num">{_n}</span>{hero_icon(_k)}</div>')
hero = hero.replace('<div class="facts grid4">', ICON_DEFS + '<div class="facts grid4">', 1)
ICON_CSS = """
  /* hero icons */
  .facts .head { display: flex; flex-direction: column; align-items: flex-start; gap: 1rem; margin-bottom: 1.25rem; }
  .ic { --k: #111113; --g: #b4b3ad; --o: #ff5b1f; --p: #ffc7a6; --y: #ffb040; --d: #cf3a06; --w: #ffffff;
    display: block; position: relative; width: 3rem; height: 3rem; }
  .ic .L, .ic .W, .ic .B { position: absolute; inset: 0; will-change: transform, opacity; }
  .ic svg { display: block; width: 100%; height: 100%; overflow: visible; }
  .js .ic:not(.played) .L { opacity: 0; }
  .what .ic, .enq .ic { --k: #f2f1ee; --g: #5a5a62; --w: #0b0b0c; }
  /* the section icons: above the heading in each cell, the same size as the hero's */
  .row .ic, .ways-in .ic, .way .ic { width: 3.75rem; height: 3.75rem; margin-bottom: 1.25rem; }   /* a step up from the hero's 3rem */
  .ways-in .head, .way .head { display: flex; flex-direction: column; align-items: flex-start; gap: 1rem; }
  .ways-in .head .ic, .way .head .ic { margin-bottom: 0; }
  .ways-in .say { margin-top: 1.75rem; }
  /* where we come in and the hero points: each piece waits hidden, then drops a short way into place as it fades up */
  @media (prefers-reduced-motion: no-preference) {
    .js .ways-in li .head > :not(.ic), .js .ways-in li > :not(.head), .js .hero .fact .head > :not(.ic), .js .hero .fact > :not(.head), .js .row.drops > div > :not(.ic) { opacity: 0; }
  }
  /* the What we make and Working with us headings match the process step headings */
  .row.drops h4 { font-size: clamp(1.375rem, 1.75vw, 1.875rem); letter-spacing: -.03em; line-height: 1.1; margin-bottom: .75rem; }
  @media (max-width: 47.9375rem) { .row.drops h4 { font-size: 1.25rem; } }
  /* footer links size to their words, so the cursor's frame fits them instead of the whole column */
  .foot-base a:not(.top) { justify-self: start; }
  /* button hover: the wipe now carries the icons' melted glow (amber top left, burnt orange bottom right, a peach bloom),
     slowly drifting, with the same live grain over it */
  .pbtn::before { background: radial-gradient(55% 130% at 10% 0%, #ffb040 0%, #ffb04000 70%), radial-gradient(55% 150% at 95% 100%, #cf3a06 0%, #cf3a0600 72%),
    radial-gradient(35% 90% at 55% 45%, #ffc7a6b3 0%, #ffc7a600 70%), var(--orange); background-size: 170% 170%; background-position: 0% 0%; }
  .pbtn.hot::before { background: radial-gradient(55% 130% at 10% 0%, #ffffff 0%, #ffffff00 70%), radial-gradient(55% 150% at 95% 100%, #ffc7a6 0%, #ffc7a600 72%),
    radial-gradient(35% 90% at 55% 45%, #ffb04059 0%, #ffb04000 70%), var(--paper); background-size: 170% 170%; }
  .pbtn:hover::before, .pbtn:focus-visible::before { animation: btn-glow 4.5s cubic-bezier(.45, 0, .55, 1) infinite alternate; }
  @keyframes btn-glow { from { background-position: 0% 0%; } to { background-position: 100% 100%; } }
  .pbtn::after { content: ""; position: absolute; inset: -50%; z-index: -1; background: var(--noise) 0 0 / 6rem 6rem; opacity: 0; transition: opacity .4s .15s; pointer-events: none; }
  .pbtn:hover::after, .pbtn:focus-visible::after { opacity: .6; animation: grain .9s steps(1) infinite; }
  @media (prefers-reduced-motion: reduce) { .pbtn:hover::before, .pbtn:focus-visible::before, .pbtn:hover::after, .pbtn:focus-visible::after { animation: none; } }
  /* smooth, not stepped: hovers and small reveals use the icons' easing (a quick start and a long, soft settle) */
  .pa { transition: transform .55s cubic-bezier(.22, 1, .36, 1); }
  .pbtn::before { transition: clip-path .7s cubic-bezier(.22, 1, .36, 1); }
  .plink::after { transition: background-position .7s cubic-bezier(.22, 1, .36, 1); }
  .hero .facts .fact::after { transition: transform .8s cubic-bezier(.22, 1, .36, 1); }
  .js-k .sec > .label.k::before { transition: transform .6s cubic-bezier(.34, 1.56, .64, 1) .3s; }
  .link, .foot-base a, .wk-names button { transition: color .4s cubic-bezier(.22, 1, .36, 1), border-color .4s cubic-bezier(.22, 1, .36, 1); }
  .row.adapt { padding-block: 3.5rem 4.25rem; }   /* Adapt gets more room than the rows around it */
  .row .adapt-logo { display: block; height: 1rem; width: auto; margin: .35rem 0 2rem; color: currentColor; overflow: hidden; }
  /* the wordmark rises letter by letter from behind its own baseline, then the orange full stop is stamped on */
  .js .adapt-logo path { transform-box: fill-box; transform: translateY(115%); transition: transform 1.1s cubic-bezier(.16, 1, .3, 1); }
  .js .adapt-logo path:nth-child(2) { transition-delay: .07s; } .js .adapt-logo path:nth-child(3) { transition-delay: .14s; }
  .js .adapt-logo path:nth-child(4) { transition-delay: .21s; } .js .adapt-logo path:nth-child(5) { transition-delay: .28s; }
  .js .adapt-logo path:last-child { transform-origin: center; transform: scale(0); transition: transform .75s cubic-bezier(.34, 1.56, .64, 1) .62s; }
  .js .adapt-logo.in path { transform: none; }
  @media (prefers-reduced-motion: reduce) { .js .adapt-logo path { transform: none !important; transition: none; } }
  .ic circle { transform-box: fill-box; transform-origin: center; }
  /* live grain: a noise tile in its own small layer, clipped to the shape, jumping a few times a second */
  .ic .G { position: absolute; inset: 0; overflow: hidden; pointer-events: none; }
  .ic .G i { position: absolute; inset: -50%; background: var(--noise) 0 0 / 6rem 6rem; opacity: .5; will-change: transform;
    animation: grain .9s steps(1) infinite; animation-delay: calc(var(--gd, 0) * -1s); }
  @keyframes grain { 0% { transform: translate(0, 0); } 12% { transform: translate(-7%, 4%); } 25% { transform: translate(5%, -9%); }
    37% { transform: translate(-11%, -3%); } 50% { transform: translate(9%, 7%); } 62% { transform: translate(-3%, 11%); }
    75% { transform: translate(12%, -5%); } 87% { transform: translate(-8%, -10%); } }
  @media (prefers-reduced-motion: reduce) { .ic .G i { animation: none; } }
  @media (prefers-reduced-motion: reduce) { .js .ic .L { opacity: 1; } }
"""
ICON_JS = """<script>
  // hero icons: each plays as its point rises in (the points rise from about 1.5s), and again on hover once finished
  (() => {
    const EASE = 'cubic-bezier(.22, 1, .36, 1)', GLIDE = 'cubic-bezier(.65, 0, .35, 1)';
    const move = (els, from, dur, delay) => [...els].flatMap(el => [
      el.animate([{ transform: from }, { transform: 'none' }], { duration: dur, delay, easing: EASE, fill: 'both' }),
      el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: dur * .4, delay, easing: 'ease-out', fill: 'both' }),
    ]);
    // glows bloom out of small, offset seeds on an exponential curve, each with its own size, drift and timing
    const EXPO = 'cubic-bezier(.16, 1, .3, 1)';
    const rand = seed => { const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
    const shade = (els, delay) => [...els].flatMap((el, j) => {
      const B = el.querySelector('.B');
      return [B.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 380, delay, easing: 'ease-out', fill: 'both' }),
        ...[...B.querySelectorAll('circle')].map((c, i) => {
          const k = j * 7 + i + 1, a = rand(k) * Math.PI * 2, dist = 3 + rand(k + 9) * 5;
          return c.animate([
            { transform: `translate(${(Math.cos(a) * dist).toFixed(2)}px, ${(Math.sin(a) * dist).toFixed(2)}px) scale(${(.12 + rand(k + 3) * .2).toFixed(2)})`, opacity: 0 },
            { transform: 'none', opacity: 1 },
          ], { duration: 2200 + rand(k + 5) * 1400, delay: delay + i * 110 + rand(k + 7) * 220, easing: EXPO, fill: 'both' });
        })];
    });
    // the grain tile, made once
    const n = 96, cv = Object.assign(document.createElement('canvas'), { width: n, height: n }), cx = cv.getContext('2d'), img = cx.createImageData(n, n);
    for (let i = 0; i < n * n; i++) { const v = Math.random() < .5 ? 0 : 255; img.data.set([v, v, v, Math.random() * 46], i * 4); }
    cx.putImageData(img, 0, 0);
    document.documentElement.style.setProperty('--noise', `url(${cv.toDataURL()})`);
    const held = (els, from, hold, dur, delay) => [...els].flatMap(el => [
      el.animate([{ transform: from[0], easing: EASE }, { transform: from[1], offset: hold, easing: GLIDE }, { transform: 'none' }], { duration: dur, delay, fill: 'both' }),
      el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 650, delay, easing: 'ease-out', fill: 'both' }),
    ]);
    // frame-by-frame motion (the cube and the telescope): outlines are rebuilt each frame from one WAAPI clock
    const path = pts => 'M' + pts.map(p => p.map(n => +n.toFixed(2)).join(' ')).join('L') + 'Z';
    const pct = pts => `polygon(${pts.map(([x, y]) => `${+(x / .48).toFixed(3)}% ${+(y / .48).toFixed(3)}%`).join(',')})`;
    const bezier = (x1, y1, x2, y2) => {
      const at = (a, b, t) => ((1 - 3 * b + 3 * a) * t + (3 * b - 6 * a)) * t * t + 3 * a * t;
      return x => { let lo = 0, hi = 1, t = x;
        for (let i = 0; i < 24; i++) { t = (lo + hi) / 2; if (at(x1, x2, t) < x) lo = t; else hi = t; }
        return at(y1, y2, t); };
    };
    const extend = bezier(.6, 0, .2, 1);
    const CUBE_TH = Math.PI / 4, CUBE_PH = Math.asin(Math.tan(Math.PI / 6));
    const cube = (th, ph, a = 24.5) => {
      const h = a / 2, c = Math.cos(th), sn = Math.sin(th), cp = Math.cos(ph), sp = Math.sin(ph);
      const V = (x, y, z) => { const X = x * c + z * sn, Z = -x * sn + z * c; return [24 + X, 24 - (y * cp - Z * sp)]; };
      return { front: [V(-h, h, h), V(h, h, h), V(h, -h, h), V(-h, -h, h)], left: [V(-h, h, -h), V(-h, h, h), V(-h, -h, h), V(-h, -h, -h)],
               top: [V(-h, h, -h), V(h, h, -h), V(h, h, h), V(-h, h, h)] };
    };
    const clocked = (el, dur, delay, draw) => {
      const clock = el.animate([{ opacity: 1 }, { opacity: 1 }], { duration: dur, delay, fill: 'both' });
      const tick = () => { draw(clock.effect.getComputedTiming().progress ?? 0);
        if (clock.playState !== 'idle' && clock.playState !== 'finished') requestAnimationFrame(tick); };
      tick();
      return [clock];
    };
    // the grey square travels out of the orange one and grows; the beam joining them stretches after it
    const telescope = (large, beam, dur, delay) => {
      const paths = beam.querySelectorAll('path'), G = beam.querySelector('.G');
      return clocked(beam, dur, delay, p => {
        const e = extend(p), x = 4 + 16 * e, y = 32 - 28 * e, sz = 12 + 12 * e, pts = [[4, 32], [x, y], [x + sz, y + sz], [16, 44]];
        paths.forEach(el => el.setAttribute('d', path(pts))); G.style.clipPath = pct(pts);
        large.style.transform = `translate(${(x - 20) / .48}%, ${(y - 4) / .48}%) scale(${sz / 24})`;
        large.style.opacity = Math.min(1, p * 8);
      });
    };
    // an orange square, face on, turns towards us into a cube
    const turnCube = (faces, dur, delay) => clocked(faces.front, dur, delay, p => {
      const e = extend(p), f = cube(CUBE_TH * e, CUBE_PH * e);
      for (const k in faces) { const d = path(f[k]); faces[k].querySelectorAll('path').forEach(el => el.setAttribute('d', d)); faces[k].querySelector('.G').style.clipPath = pct(f[k]); }
    });
    const T = {
      brand: q => [move([...q('body'), ...q('body', 'w')], 'scale(.9)', 1500, 0),
                   [...q('stamp')].map(el => el.animate([
                     { transform: 'scale(2.4)', opacity: 0, easing: 'cubic-bezier(.55, 0, 1, .45)' },
                     { transform: 'scale(.88)', opacity: 1, offset: .42, easing: EASE },
                     { transform: 'none', opacity: 1 },
                   ], { duration: 1100, delay: 450, fill: 'both' })),
                   move(q('glow'), 'scale(0)', 2200, 880), shade(q('body'), 300), shade(q('stamp'), 950), shade(q('glow'), 880)],
      web: q => [move(q('a'), 'scale(.86)', 1600, 0),
                 held(q('b'), ['translate(-16.67%, -16.67%) scale(.9)', 'translate(-16.67%, -16.67%)'], .25, 2300, 200),
                 held(q('c'), ['translate(-33.33%, -33.33%) scale(.9)', 'translate(-33.33%, -33.33%)'], .25, 2300, 200),
                 shade(q('a'), 300), shade(q('b'), 800), shade(q('c'), 1100)],
      imagery: q => [move([...q('front'), ...q('left'), ...q('top')], 'scale(.8)', 900, 0),
                     turnCube({ front: q('front')[0], left: q('left')[0], top: q('top')[0] }, 2100, 500),
                     shade(q('front'), 1900), shade(q('left'), 1900), shade(q('top'), 2000)],
      outgrown: q => [move([...q('site'), ...q('site', 'w')], 'scale(.8)', 1500, 0), move(q('grow'), 'scale(.35)', 2200, 350),
                      shade(q('site'), 250), shade(q('grow'), 900)],
      judged: q => [move(q('small'), 'scale(.5)', 1400, 0), telescope(q('large')[0], q('beam')[0], 2300, 450),
                    shade(q('small'), 250), shade(q('beam'), 900), shade(q('large'), 1100)],
      unbuilt: q => [move(q('ghost'), 'scale(.9)', 1700, 0), move(q('real'), 'scale(0)', 2100, 450), shade(q('ghost'), 250), shade(q('real'), 1000)],
      still: q => [move([...q('rest'), ...q('rest', 'w')], 'scale(.86)', 1600, 0),
                   held(q('go'), ['translate(-18.75%, 18.75%) rotate(-18deg) scale(.86)', 'translate(-18.75%, 18.75%) rotate(-18deg)'], .4, 2600, 0),
                   shade(q('rest'), 300), shade(q('go'), 1300)],
      onePerson: q => [move([...q('field'), ...q('field', 'w')], 'scale(.88)', 1700, 0),
                       [...q('band')].map(el => el.animate([{ transform: 'translate(-83.33%, 83.33%)' }, { transform: 'none' }], { duration: 2700, delay: 300, easing: EASE, fill: 'both' })),
                       shade(q('field'), 250), shade(q('band'), 900)],
      yourWay: q => [move(q('you'), 'scale(.86)', 1700, 0), held(q('us'), ['translate(25%, -25%) scale(.8)', 'translate(25%, -25%)'], .3, 2400, 200),
                     shade(q('you'), 300), shade(q('us'), 1200)],
      yours: q => [move(q('a'), 'translate(-22%, -22%)', 2000, 0), move(q('b'), 'translate(22%, 22%)', 2000, 0), move(q('core'), 'rotate(-90deg) scale(0)', 1800, 650),
                   shade(q('a'), 400), shade(q('b'), 400), shade(q('core'), 1100)],
      start: q => [move(q('seed'), 'scale(0)', 1500, 0), move(q('mid'), 'scale(0)', 1900, 280), move(q('large'), 'scale(0)', 2100, 520),
                   shade(q('seed'), 300), shade(q('mid'), 700), shade(q('large'), 1000)],
      review: q => [move(q('lens'), 'scaleY(0)', 1600, 0), move(q('pupil'), 'rotate(-90deg) scale(0)', 1800, 380), move(q('dot'), 'scale(0)', 1200, 900),
                    shade(q('lens'), 300), shade(q('pupil'), 800)],
      founder: q => [move(q('frame'), 'scale(.86)', 1700, 0), move(q('turn'), 'rotate(-45deg) scale(.6)', 2000, 180),
                     move(q('core'), 'rotate(45deg) scale(.4)', 2000, 420), shade(q('frame'), 300), shade(q('turn'), 600), shade(q('core'), 900)],
      launch: q => [move(q('plan'), 'scale(.88)', 1600, 0), held(q('lift'), ['translate(-12.5%, 12.5%) scale(.88)', 'translate(-12.5%, 12.5%)'], .45, 2900, 0),
                    shade(q('plan'), 300), shade(q('lift'), 1200)],
      ai: q => [move([...q('base'), ...q('base', 'w')], 'scale(.86)', 1700, 0), held(q('turn'), ['rotate(-45deg)', 'rotate(-45deg)'], .3, 2600, 150),
                shade(q('base'), 300), shade(q('turn'), 1100)],
      after: q => [move(q('outer'), 'scale(.86)', 1700, 0), move(q('mid'), 'rotate(-45deg) scale(.7)', 2200, 200),
                   move(q('inner'), 'rotate(-90deg) scale(.5)', 2400, 400), shade(q('outer'), 300), shade(q('mid'), 650), shade(q('inner'), 1000)],
    };
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const live = new WeakMap();
    const play = (ic, onlyIfDone) => {
      const prev = live.get(ic) || [];
      if (onlyIfDone && prev.some(a => a.playState === 'running')) return;
      prev.forEach(a => a.cancel());
      ic.classList.add('played');
      if (reduce || !ic.animate) return;
      const q = (id, attr = 's') => ic.querySelectorAll(`[data-${attr}="${id}"]`);
      live.set(ic, T[ic.dataset.key](q).flat(2));
    };
    // section icons: each plays as its cell slides in, the cells of one row a beat apart, and again on hover
    const io = new IntersectionObserver(entries => entries.forEach(e => {
      if (!e.isIntersecting) return;
      io.unobserve(e.target);
      const row = [...e.target.closest('.row, .ways-in, .ways').querySelectorAll('.ic')];
      setTimeout(() => play(e.target), 250 + row.indexOf(e.target) * 160);
    }), { rootMargin: '0px 0px -12% 0px' });
    const lio = new IntersectionObserver(entries => entries.forEach(e => {
      if (!e.isIntersecting) return;
      lio.unobserve(e.target);
      setTimeout(() => e.target.classList.add('in'), 250);
    }), { rootMargin: '0px 0px -12% 0px' });
    document.querySelectorAll('.adapt-logo').forEach(el => lio.observe(el));
    // where we come in: the four cells drop in from behind the line, left to right; inside each, the number, then the
    // statement, then the text and link follow one another down. Each icon starts once the number above it has landed.
    // the hero's four points and the four 'where we come in' cells: each piece drops a short way into place as it fades up,
    // number first, then the heading, the text and the link. Each icon starts once the number above it has landed.
    const drop = (cell, base) => {
      const d = 2.25 * parseFloat(getComputedStyle(document.documentElement).fontSize);
      const parts = [...cell.querySelectorAll('.head > *'), ...cell.querySelectorAll(':scope > :not(.head)')].filter(el => !el.classList.contains('ic'));
      parts.forEach((el, i) => {
        const delay = base + i * 90;
        el.animate([{ transform: `translateY(${-d}px)` }, { transform: 'none' }], { duration: 1400, delay, easing: 'cubic-bezier(.16, 1, .3, 1)', fill: 'both' });
        el.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 900, delay, easing: 'cubic-bezier(.2, .7, .2, 1)', fill: 'both' });
      });
      setTimeout(() => play(cell.querySelector('.ic')), base + 450);
    };
    const facts = [...document.querySelectorAll('.hero .fact')], wayIn = [...document.querySelectorAll('.ways-in li, .row.drops > div')];
    [...facts, ...wayIn].forEach(c => c.addEventListener('mouseenter', () => { const ic = c.querySelector('.ic'); if (ic.classList.contains('played')) play(ic, true); }));
    if (reduce) [...facts, ...wayIn].forEach(c => play(c.querySelector('.ic')));
    else {
      facts.forEach((c, n) => drop(c, Math.max(0, 1450 + n * 140 - performance.now())));
      const dio = new IntersectionObserver(entries => entries.filter(e => e.isIntersecting).map(e => e.target)
        .sort((a, b) => a.getBoundingClientRect().left - b.getBoundingClientRect().left)
        .forEach((li, n) => { dio.unobserve(li); drop(li, 150 + n * 140); }), { rootMargin: '0px 0px -15% 0px' });
      wayIn.forEach(li => dio.observe(li));
    }
    document.querySelectorAll('.ic:not(.hero .ic):not(.ways-in .ic):not(.row.drops .ic)').forEach(ic => {
      io.observe(ic);
      ic.closest('.row > div, .ways-in li, .way').addEventListener('mouseenter', () => play(ic, true));
    });
  })();
</script>"""
arrow = re.search(r'<svg class="pa".*?</svg>', v1, re.S).group(0)
scripts = re.findall(r'<script>.*?</script>', v1, re.S)
hero_js, cursor_js = scripts[1], scripts[2]
# fluid rem: the cursor's square and its padding round links follow the root size too
_old = "const UNIT = 10, PAD = 8, k = reduce ? 1 : 0.22;"
assert cursor_js.count(_old) == 1
cursor_js = cursor_js.replace(_old, "let UNIT = 10, PAD = 8; const k = reduce ? 1 : 0.22;\n    const sizes = () => { const r = parseFloat(getComputedStyle(document.documentElement).fontSize); UNIT = r * .625; PAD = r * .5; };\n    sizes(); addEventListener('resize', sizes);")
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
    dict(name='Eschler Asset Management', sector='Alternative investment platform', line='Answering to institutional allocators, it needed to read as an institution from the first screen.',
         tags='Brand · Web · Imagery · Motion', url='https://www.pixelsilo.net/case-study/eschler-asset-management',
         img=CDN + '6aea2f85cea96e7bdff715ed_6aea288ff2c869b70b756299_eschler-01.webp',
         more=[CDN + '6aea2f85cea96e7bdff715e9_6aea288f76dfaa0362c4faab_eschler-03.webp', CDN + '6aea2f86cea96e7bdff715fa_6aea2890f8ce51511b326b4f_eschler-05.webp'],
         video='https://cdn.prod.website-files.com/6ae21a9bfa755795687adbc6/6aeba9feed0778206b6a6cbf_eschler-hero-desktop.h264.mp4'),
    dict(name='Torre Search', sector='PE backed executive search', line='A new search firm asking private equity to trust it with senior hires, before it had a track record to point to.',
         tags='Brand · Web · Motion', url='https://www.pixelsilo.net/case-study/torre-search',
         img=CDN + '6ae93b1cc331e5ff685d082d_6ae93a137579c8b87f54f446_torre-search-flat-lay-1.webp',
         more=[CDN + '6ae93b1cc331e5ff685d0839_6ae93a1390f6c7d0815d4792_torre-search-flat-lay-2.webp', CDN + '6ae93b1cc331e5ff685d083f_6ae93a1339e448db7f75c07c_torre-search-flat-lay-6.webp']),
    dict(name='Crown Mayfair', sector='London super prime sales', line='Super-prime clients expect discretion before anything else. A quiet site, with a private area just for them.',
         tags='Web', url='https://www.pixelsilo.net/case-study/crown-mayfair',
         img=CDN + '6ae9d12906a8d46bc88390f9_68c9df0d9f091c1deb9e92e4_crown-mayfair0009.webp',
         more=[CDN + '6ae9d12906a8d46bc88390f6_68c9dec24e0cce70f529024b_crown-mayfair0002.webp', CDN + '6ae9d12a06a8d46bc8839113_68c9df27feb63bb56ba53794_crown-mayfair0010.webp']),
    dict(name='Regenta', sector='London property marketing', line='It sells new build homes for developers, so the site has to win over the developer and the buyer at the same time.',
         tags='Web · CMS', url='https://www.pixelsilo.net/case-study/regenta', result='Website leads up over 50%',
         img=CDN + '6ae9d12a06a8d46bc883910b_68c35d628f10c2f099ba64b4_regenta0001.webp',
         more=[CDN + '6ae9d12b06a8d46bc883912b_68c99d010e4f82073882077e_regenta-1.png', CDN + '6ae9d12a06a8d46bc883911c_68c99d17707e6e6c557ca02e_regenta-3.webp']),
]
N = len(CASES)

def plate(i, c):
    media = (f'<video muted loop playsinline preload="metadata" aria-hidden="true" poster="{c["img"]}" src="{c["video"]}"></video>'
             if c.get('video') else f'<img alt="" decoding="async"{"" if i == 0 else " fetchpriority=\"low\""} src="{c["img"]}">')
    more = ''.join(f'<div class="sl"><img alt="" decoding="async" loading="lazy" fetchpriority="low" src="{u}"></div>' for u in c.get('more', []))
    return f'      <figure class="wk-plate{" on" if i == 0 else ""}"{"" if i == 0 else " aria-hidden=\"true\""}><div class="sls"><div class="sl show run">{media}</div>{more}</div></figure>'

def cap(i, c):
    res = f'<span class="res">{c["result"]}</span>' if c.get('result') else ''
    return f'''      <article class="wk-cap{" on" if i == 0 else ""}" id="wk-cap-{i}"{"" if i == 0 else " aria-hidden=\"true\" inert"}>
        <h3>{c["name"]}</h3>
        <span class="sector">{c["sector"]}</span>
        <p>{c["line"]}</p>
        <div class="meta"><span class="label">{c["tags"]}</span>{res}<a class="link" href="{c["url"]}">Case study</a></div>
      </article>'''

names = ''.join(f'<button type="button" class="{"on" if i == 0 else ""}" data-i="{i}" aria-controls="wk-cap-{i}"{" aria-current=\"true\"" if i == 0 else ""}><span class="nm">{c["name"]}</span><span class="sh" aria-hidden="true">{c["name"].split(" ")[0] if c["name"].startswith("Eschler") else c["name"]}</span></button>' for i, c in enumerate(CASES))

CSS2 = r'''
  /* fluid rem: 1rem is 16px at each layout's design width (1600 desktop, 1024 tablet, 410 phone) and scales in step with the
     viewport from there, so the whole page resizes as one. No minimum sizes: small type is checked by eye at each band
     and stepped up in that band's media query if it reads too small. Lines and borders stay at 1px. Breakpoints are in rem, which media queries read
     from the browser's default size, so they don't move when the root does. */
  /* each band is a straight line through two points, so every band keeps scaling all the way across; the bands meet almost exactly where the layout changes */
  html { font-size: min(calc(.5625rem + .4375vw), 1.375rem); }                                    /* desktop: 13.3px at 992, 16px at 1600, 17.4px at 1920 */
  @media (max-width: 61.9375rem) { html { font-size: calc(.52rem + .67vw); } }                     /* tablet: 13.5px at 768, 15px at 991 */
  @media (max-width: 47.9375rem) { html { font-size: calc(.6375rem + 1.276vw); } }                /* phone: 14.3px at 320, 15px at 375, 20px at 767 */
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
  /* section openers: the hairline draws across the grid, the orange square snaps in, then the label types out beside
     it, a character at a time. Stepped, like the buttons, rather than a fade. (--n, the character count, is set by script.) */
  .js-k .sec > .rule { transform: scaleX(0); transform-origin: left; transition: transform 1.1s cubic-bezier(.7, 0, .2, 1); }
  .js-k .sec > .label.k::before { transform: scale(0); transition: transform .24s steps(3) .3s; }
  .js-k .sec > .label.k { clip-path: inset(-.3em calc(100% - .5rem) -.3em -.3em); transition: clip-path calc(var(--n, 16) * .03s) steps(var(--n, 16)) .5s; }
  .js-k .sec.k-in > .rule { transform: none; }
  .js-k .sec.k-in > .label.k::before { transform: none; }
  .js-k .sec.k-in > .label.k { clip-path: inset(-.3em -.3em -.3em -.3em); }
  .sec > h2 { grid-column: 2 / 5; max-width: 20ch; }
  /* section headings rise line by line from behind their own baseline, as the hero statement does */
  /* section headings echo the hero entrance: each line is uncovered from its baseline upwards, the way the columns lift
     off the hero, while it glides up into place; lines follow one another. No underlines. */
  .hl { display: block; }
  .hl > span { display: block; transform: translate3d(0, 5rem, 0); clip-path: inset(100% -.1em 0 -.1em);   /* bottom edge closed: nothing below the line can show before the reveal */
    transition: transform 1.5s cubic-bezier(.16, 1, .3, 1) var(--ld, 0s), clip-path 1.1s cubic-bezier(.6, 0, .2, 1) var(--ld, 0s); }
  .lines-in .hl > span { transform: none; clip-path: inset(-.25em -.1em -.25em -.1em); }
  .js .sec > h2:not(.split) { visibility: hidden; }   /* never shown whole before the script has split it into lines */
  .light .label, .light .num { color: #5c5c61; }

  /* where light meets dark: four blocks in the next section's colour rise out of it at different speeds,
     edges on the grid lines, so the new section looks built from four columns moving behind the page */
  .join { position: relative; z-index: 2; height: clamp(4rem, 14vh, 9rem); display: grid; --col: calc((100% - 2 * var(--margin) - 3 * var(--gutter)) / 4 + var(--gutter));
    grid-template-columns: calc(var(--margin) + var(--col)) var(--col) var(--col) 1fr; }
  /* the blocks are taller than the join: they keep rising over the end of the section above until they have left the screen */
  .join i { display: block; align-self: end; height: calc(100% + 80vh); background: var(--c); transform-origin: bottom; transform: scaleY(var(--h, 0)); margin: 0 -1px -1px 0; will-change: transform; }
  /* content slides up into place as it arrives; pieces side by side follow each other left to right */
  .slide { opacity: 0; transform: translate3d(0, 6rem, 0); transition: opacity 1s cubic-bezier(.2, .7, .2, 1) var(--sd, 0s), transform 1.5s cubic-bezier(.16, 1, .3, 1) var(--sd, 0s); }
  .slide.in { opacity: 1; transform: none; }
  /* headings break into lines of similar length; body text avoids a lone word on its last line */
  h2, h3, h4, h5, blockquote, .ways-in .say, .studio2 .note .big { text-wrap: balance; }
  p { text-wrap: pretty; }
  /* hero entrance, all CSS so it starts on the first frame: the page opens on the four columns in ink, and they lift
     away almost at once, centre two first; the statement settles line by line as they clear it, then the label, buttons,
     points, and the header last. The heading is never transparent: it is wiped in with clip-path and transform only, and
     Chrome still records it as the page's main content on the first paint (measured: Largest Contentful Paint ~70-150ms
     locally). The curtain has no text, so it can't be mistaken for the main content. */
  .intro { position: fixed; inset: 0; z-index: 8; pointer-events: none; display: grid;
    --col: calc((100% - 2 * var(--margin) - 3 * var(--gutter)) / 4 + var(--gutter));
    grid-template-columns: calc(var(--margin) + var(--col)) var(--col) var(--col) 1fr;
    animation: intro-gone 0s linear 1.3s forwards; }
  .intro i { position: relative; background: var(--ink); transform-origin: top; margin-right: -1px; animation: intro-lift .85s cubic-bezier(.7, 0, .2, 1) forwards; }
  .intro i:nth-child(1) { animation-delay: .32s; } .intro i:nth-child(2) { animation-delay: .2s; }
  .intro i:nth-child(3) { animation-delay: .25s; } .intro i:nth-child(4) { animation-delay: .37s; margin-right: 0; }
  @keyframes intro-lift { to { transform: scaleY(0); } }
  @keyframes intro-gone { to { visibility: hidden; } }
  @keyframes intro-fade { from { opacity: 0; } }

  /* the statement: no mask, never transparent; each line glides up a short way as the columns clear it */
  /* the statement, as in v1: each line's underline draws across, and the words rise out from behind it, masked at the
     baseline; timed to start as the columns clear the middle of the screen */
  .hero .statement .in { animation-delay: calc(var(--i) * .14s + .82s); }
  .hero .statement .ln::after { animation-delay: calc(var(--i) * .14s + .68s) !important; }
  .hero .rise { animation-delay: calc(var(--d, 0s) + .95s); }
  .hero .facts::before { animation-delay: 1s; }
  header { animation: intro-fade .5s ease 1.05s both; }
  @media (prefers-reduced-motion: reduce) { .intro { display: none; } .hero .statement .in, header { animation: none; transform: none; opacity: 1; } }
  .join i:last-child { margin-right: 0; }
  /* phones show two of the four columns: the second one carries the right-hand margin line, and the lines are a little
     stronger so they still read on small, dense screens */
  @media (max-width: 47.9375rem) { .rules span:nth-child(2) { border-right: 1px solid #ffffff14; } .rules span { border-color: #ffffff24 !important; } }   /* the 1px overlap that hides seams would stick out past the page edge */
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
  .ways-in { grid-column: 1 / -1; list-style: none; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); margin-top: clamp(3rem, 7vh, 5rem); border-top: 1px solid var(--line); }
  .ways-in li { display: flex; flex-direction: column; align-items: flex-start; padding: 1.25rem 1.5rem 0 0; }
  .ways-in .say { margin-top: 2.5rem; font-weight: 370; font-size: clamp(1.25rem, 1.75vw, 1.875rem); letter-spacing: -.03em; line-height: 1.1; min-height: 3.3em; }
  .ways-in .do { margin-top: 1.25rem; color: var(--grey); font-size: .9375rem; line-height: 1.5; max-width: 19rem; }
  .ways-in .link { margin-top: 1.25rem; }
  .wk-names .sh { display: none; }
  @media (max-width: 61.9375rem) and (min-width: 48rem) { .wk-names { flex-wrap: nowrap; gap: 1.25rem; } .wk-names .nm { display: none; } .wk-names .sh { display: inline; } }
  /* the situations share rows (subgrid): number, line, description and link line up across a row, with no padding
     under a one-line situation */
  .ways-in { grid-template-rows: repeat(4, auto); }
  .ways-in li { display: grid; grid-row: span 4; grid-template-rows: subgrid; row-gap: 0; align-items: start; justify-items: start; }
  .ways-in .say { min-height: 0; }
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
  /* each case shows three images in turn: a slow crossfade, each image drifting (zooming in, zooming out, panning) */
  .wk-plate .sls { position: absolute; inset: 0; }
  .wk-plate .sl { position: absolute; inset: 0; overflow: hidden; opacity: 0; transition: opacity 2.2s cubic-bezier(.45, 0, .55, 1); }
  .wk-plate .sl.show { opacity: 1; }
  .wk-plate .sl > * { transform-origin: 50% 50%; }
  .wk-plate .sl.run > * { animation: kb-in 11s cubic-bezier(.33, .1, .67, .9) both; }
  .wk-plate .sl.run:nth-child(2) > * { animation-name: kb-out; }
  .wk-plate .sl.run:nth-child(3) > * { animation-name: kb-pan; }
  @keyframes kb-in { from { transform: scale(1.02) translate(0, 0); } to { transform: scale(1.14) translate(-1.5%, -1%); } }
  @keyframes kb-out { from { transform: scale(1.16) translate(1.5%, 1%); } to { transform: scale(1.03) translate(0, 0); } }
  @keyframes kb-pan { from { transform: scale(1.1) translate(-2.5%, 1%); } to { transform: scale(1.1) translate(2.5%, -1%); } }
  @media (prefers-reduced-motion: reduce) { .wk-plate .sl.run > * { animation: none; } }
  .wk-caps { position: relative; height: 8.5rem; margin-top: 1.5rem; }
  .wk-cap { position: absolute; inset: 0; padding-inline: var(--margin); display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); align-items: start; opacity: 0; transform: translateY(.75rem); transition: opacity .25s, transform .25s; pointer-events: none; }
  .wk-cap.on { opacity: 1; transform: none; transition: opacity .5s .25s, transform .6s cubic-bezier(.2, .7, .2, 1) .25s; pointer-events: auto; }
  .wk-cap h3 { grid-column: 1; font-weight: 370; font-size: clamp(1.75rem, 2.6vw, 3rem); letter-spacing: -.04em; line-height: 1.02; padding-right: 1.5rem; }
  /* the sector line beside the name, in column 2: paper white with the orange pixel, a step up from the grey copy */
  .wk-cap .sector { grid-column: 2; display: flex; align-items: baseline; gap: .6rem; color: var(--paper); font-size: 1.125rem; letter-spacing: -.015em; line-height: 1.3; padding: .35rem 1.5rem 0 0; }
  .wk-cap .sector::before { content: ""; flex: none; width: .45rem; height: .45rem; background: var(--orange); transform: translateY(-.1em); }
  .wk-cap p { grid-column: 3; color: #d0cfca; font-size: .9375rem; line-height: 1.45; padding-right: 1.5rem; }
  .wk-cap .res { color: var(--orange); font-size: .875rem; }
  .wk-cap .meta { grid-column: 4; display: flex; flex-direction: column; gap: .9rem; align-items: flex-start; }

  /* results */
  .results .fig { padding-right: 1.5rem; } .results .f1 { grid-column: 2; } .results .f2 { grid-column: 3; }
  .results .fig strong { display: block; font-weight: 300; font-size: clamp(3.5rem, 7vw, 8rem); letter-spacing: -.06em; line-height: .9; }
  .results .fig span { display: block; margin-top: 1rem; color: var(--grey); font-size: .9375rem; }
  .results .src { grid-column: 4; font-size: .9375rem; line-height: 1.5; color: #d0cfca; align-self: end; }
  .results .src b, .results .who b { display: block; font-weight: 400; color: var(--paper); margin-top: 1rem; }
  .results .second { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); border-top: 1px solid var(--line); margin-top: clamp(3rem, 7vh, 5rem); padding-top: 1.25rem; }
  .results blockquote { grid-column: 2 / 4; font-weight: 300; font-size: clamp(1.375rem, 2.1vw, 2.25rem); line-height: 1.18; letter-spacing: -.03em; }
  .results .who { grid-column: 4; align-self: end; font-size: .9375rem; }

  /* how a project runs */
  .process { padding-bottom: 0; }
  .process .stepsrow { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); grid-template-rows: repeat(4, auto); column-gap: var(--gutter); margin-top: clamp(3rem, 7vh, 5rem); position: relative; }
  .terms { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); margin-top: clamp(3.5rem, 8vh, 5.5rem); padding-top: 1.25rem; border-top: 1px solid var(--line-d); align-items: baseline; }
  .terms .label { padding-top: 0; }
  .terms h4 { font-weight: 400; font-size: 1.0625rem; letter-spacing: -.015em; margin-bottom: .45rem; }
  .terms p { color: #45454a; font-size: .9375rem; line-height: 1.5; max-width: 18rem; padding-right: 1.5rem; }
  .pstep { padding: 0 1.5rem 0 0; display: grid; grid-row: span 4; grid-template-rows: subgrid; row-gap: 0; position: relative; }
  .pstep::before { content: ""; position: absolute; top: calc(-.3125rem + .5px); left: 0; width: .625rem; height: .625rem; background: var(--paper); box-shadow: inset 0 0 0 1px #00000040; transition: background-color .4s, box-shadow .4s; }
  .pstep.on::before { background: var(--orange); box-shadow: inset 0 0 0 1px var(--orange); }
  .pstep::before { z-index: 2; }
  .pstep::after, .pstep .seg { content: ""; position: absolute; left: 0; top: 0; height: 1px; width: calc(100% + var(--gutter)); }
  .pstep::after { background: var(--line-d); }
  .pstep .seg { z-index: 1; background: var(--orange); transform-origin: left; transform: scaleX(var(--f, 0)); }
  .pstep:last-child::after, .pstep:last-child .seg { width: 100%; }
  .pstep .num { font-family: var(--sans); font-weight: 250; font-size: clamp(1.625rem, 2.2vw, 2.5rem); letter-spacing: -.04em; line-height: .9; margin-top: 1.75rem; color: #d3d2cd; transition: color .6s cubic-bezier(.2, .7, .2, 1); font-variant-numeric: tabular-nums; }
  .pstep.on .num { color: #111113; }
  .pstep h4 { font-weight: 400; font-size: clamp(1.375rem, 1.75vw, 1.875rem); letter-spacing: -.03em; line-height: 1.1; margin: 1.25rem 0 .75rem; }
  .pstep p { color: #3d3d42; font-size: .9375rem; line-height: 1.5; max-width: 18rem; }
  .pstep p { margin-bottom: 1.5rem; }
  .pstep .you { align-self: start; padding-top: 1rem; border-top: 1px dotted #00000040; font-size: .875rem; color: #111113; max-width: 18rem; }
  .pstep .you .label { display: block; margin-bottom: .35rem; }

  /* studio */
  .studio2 .body { grid-column: 1 / -1; display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); margin-top: clamp(3.5rem, 8vh, 6rem); align-items: end; }
  .studio2 .portrait { grid-column: 1 / 3; height: 45rem; overflow: hidden; position: relative; }
  .studio2 .portrait img { width: 100%; height: 100%; object-fit: cover; object-position: 50% 10%; display: block; filter: grayscale(1) contrast(1.05); }
  @media (max-width: 61.9375rem) { .studio2 .portrait { height: 32rem; } .ways-in { grid-template-columns: 1fr 1fr; grid-template-rows: repeat(8, auto); row-gap: 0; } .ways-in li:nth-child(n+3) { margin-top: 3rem; } }
  @media (max-width: 47.9375rem) { .studio2 .portrait { height: 24rem; } }
  /* the note sits on columns 3 and 4: the opening line across both, then the detail in column 3 and the background in column 4,
     on one solid hairline, and the signature under the detail */
  .studio2 .note { grid-column: 3 / 5; display: grid; grid-template-columns: 1fr 1fr; column-gap: var(--gutter); align-content: end; }
  .studio2 .note .big { grid-column: 1 / -1; grid-row: 1; font-weight: 300; font-size: clamp(1.375rem, 2.1vw, 2.25rem); line-height: 1.15; letter-spacing: -.03em; padding-right: 1.5rem; }
  .studio2 .note p:not(.big) { grid-row: 2; margin-top: 2.5rem; padding: 1.25rem 1.5rem 0 0; border-top: 1px solid var(--line-d); color: #3d3d42; font-size: .9375rem; line-height: 1.5; }
  .studio2 .note p:not(.big):not(.cred) { grid-column: 1; margin-right: calc(-1 * var(--gutter)); padding-right: calc(1.5rem + var(--gutter)); }
  .studio2 .note .cred { grid-column: 2; color: #55555a; }
  .studio2 .sig { grid-column: 1; grid-row: 3; margin-top: 1.75rem; } .studio2 .sig span { display: block; }
  .row .side { grid-column: 4; } .row .side h5 { font-weight: 400; font-size: 1.0625rem; letter-spacing: -.015em; margin-bottom: .4rem; }
  .process .rows { margin-top: clamp(3.5rem, 8vh, 5.5rem); }
  .row.ai h4 b { font-weight: 560; }
  .rows { grid-column: 1 / -1; margin-top: clamp(5rem, 12vh, 8.5rem); }
  .row { display: grid; grid-template-columns: repeat(4, 1fr); column-gap: var(--gutter); border-top: 1px solid var(--line-d); padding-block: 1.5rem 2.25rem; align-items: start; }
  .row .label { padding-top: .35rem; }
  .row h4 { font-weight: 400; font-size: 1.0625rem; letter-spacing: -.015em; margin-bottom: .4rem; }
  .row p { font-size: .875rem; line-height: 1.5; max-width: 19rem; padding-right: 1.5rem; }
  .row .wide { grid-column: 2 / 4; } .row .wide h4 { font-size: clamp(1.25rem, 1.7vw, 1.75rem); font-weight: 370; letter-spacing: -.03em; line-height: 1.1; margin-bottom: .75rem; } .row .wide p { max-width: 30rem; }
  .row .link { grid-column: 4; justify-self: start; align-self: end; }
  .studio-end { height: clamp(4.5rem, 10vh, 7rem); }

  /* enquiry: two ways in */
  .enq .ways { grid-column: 2 / 5; display: grid; grid-template-columns: repeat(3, 1fr); column-gap: var(--gutter); margin-top: clamp(3rem, 7vh, 5rem); border-top: 1px solid var(--line); }
  .enq .way + .way { grid-column: 2 / 4; padding-right: 0; }   /* the review spans columns 3 and 4, so its two fields sit on those column lines */
  .way { padding: 1.25rem 1.5rem 0 0; }
  .way h4 { font-weight: 400; font-size: clamp(1.125rem, 1.35vw, 1.375rem); letter-spacing: -.02em; margin: 1.25rem 0 .6rem; }
  .way p { color: var(--grey); font-size: .9375rem; line-height: 1.5; max-width: 22rem; }
  .way .pbtn { margin-top: 1.75rem; background: var(--paper); color: #111113; }
  .way form { display: grid; grid-template-columns: 1fr 1fr; column-gap: var(--gutter); row-gap: 1.75rem; align-items: end; margin-top: 1.25rem; }
  .way form input { margin-right: 1.5rem; } .way form .pbtn { grid-column: 2; justify-self: start; margin-top: 0; }
  /* the form's button: the site's pixel button in orange, filling with paper in steps on hover */
  button.pbtn { border: 0; font: inherit; font-size: .875rem; cursor: pointer; }
  .pbtn.hot { background: var(--orange); color: #111113; }
  .pbtn.hot .u { background: #111113; }
  .pbtn.hot::before { background: var(--paper); }
  .pbtn.hot:hover, .pbtn.hot:focus-visible { color: #111113; }
  .pbtn.hot:hover .u, .pbtn.hot:focus-visible .u { background: var(--orange); }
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
    .process .stepsrow { grid-template-columns: 1fr 1fr; grid-template-rows: repeat(8, auto); row-gap: 0; }
    .pstep { padding-right: .75rem; } .pstep:nth-child(n+3) { margin-top: 2.75rem; }
    .pstep:nth-child(2n)::after, .pstep:nth-child(2n) .seg { width: 100%; }
    .pstep .num { margin-top: 1.25rem; font-size: 2rem; } .pstep h4 { font-size: 1.25rem; }
    .terms { grid-template-columns: 1fr; row-gap: 1.5rem; }
    .ways-in { grid-template-columns: 1fr; grid-template-rows: none; row-gap: 2.5rem; } .ways-in li { display: flex; flex-direction: column; grid-row: auto; margin-top: 0 !important; padding-right: 0; } .ways-in li + li { border-top: 1px solid var(--line); } .ways-in .say { margin-top: 1.25rem; min-height: 0; }
    .results .fig { margin-bottom: 2rem; padding-right: .75rem; } .results .f1 { grid-column: 1; } .results .f2 { grid-column: 2; } .results .fig strong { font-size: 13vw; } .results .second > .label { grid-column: 1 / -1; margin-bottom: 1.25rem; }
    .results .second, .row { grid-template-columns: 1fr 1fr; } .row > * { grid-column: 1 / -1; margin-bottom: 1rem; }
    .studio2 .body { grid-template-columns: 1fr 1fr; } .studio2 .note { margin-top: 2rem; grid-template-columns: 1fr; } .studio2 .note > * { grid-column: 1 !important; grid-row: auto !important; } .studio2 .note p:not(.big):not(.cred) { margin-right: 0; padding-right: 0; } .studio2 .note .cred { margin-top: 1.25rem; }
    .way form { grid-template-columns: 1fr; row-gap: 1rem; } .way form input { margin-right: 0; } .way form .pbtn { grid-column: 1; justify-self: start; } .enq .way + .way { grid-column: 1; border-top: 1px solid var(--line); }
    .foot-main { row-gap: 2.5rem; } .foot .mark { grid-column: 1 / -1; } .foot-base { row-gap: .75rem; } .foot-base .top { justify-self: start; }
    /* hero: let the heading wrap naturally, keep the buttons on one line each */
    .hero .statement .ln, .hero .statement .clip, .hero .statement .in { display: inline; }
    .hero .statement .clip { overflow: visible; } .hero .statement .in { transform: none; animation: none; } .hero .statement .ln::after { content: " "; display: inline; position: static; background: none; height: auto; transform: none; animation: none; opacity: 1; }
    .hero .act { flex-wrap: wrap; gap: 1rem 1.5rem; } .hero .act > a { flex: none; } .hero .act .t { white-space: nowrap; }
    /* work */
    .wk-names { grid-column: 1 / -1; grid-row: 2; flex-wrap: nowrap; gap: .375rem; margin-top: .9rem; } .wk-names button { flex: 1; font-size: 0; padding: 0; height: 1.5rem; margin-block: -.375rem; } .wk-names button::before, .wk-names button::after { height: 2px; } .wk-end { grid-column: 2; }
    .work-stage { padding-block: 5rem 1.25rem; }
    .wk-caps { height: 15.5rem; margin-top: 1.25rem; }
    .wk-cap { grid-template-columns: 1fr 1fr; } .wk-cap h3, .wk-cap .sector, .wk-cap p, .wk-cap .meta { grid-column: 1 / -1; } .wk-cap .sector { padding: .6rem 0 0; font-size: 1rem; } .wk-cap p { margin-top: .75rem; padding: 0; } .wk-cap .meta { margin-top: .9rem; flex-direction: row; flex-wrap: wrap; gap: .5rem 1.25rem; align-items: center; } .wk-cap .res { flex-basis: 100%; order: -1; }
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
{sec('clients', 'Delivered for', WALL)}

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
{sec('results', 'Results', """  <div class="fig f1"><strong data-count="50" data-after="%+">50%+</strong><span>more website leads</span></div>
  <div class="fig f2"><strong data-count="35" data-after="%">35%</strong><span>higher engagement rate</span></div>
  <p class="src">"Our new website has increased website leads by over 50% and our engagement rate by 35%, leading to more viewings and sales."<b>Joel Rayney</b><span class="label">SiteSales (now Regenta)</span></p>
  <div class="second">
    <blockquote>"The site now explains us clearly to allocators and managers, which our old one never did."</blockquote>
    <div class="who"><b>Theron de Ris CFA CAIA</b><span class="label">Founder, Eschler Asset Management LLP</span></div>
  </div>""")}
<div style="height:clamp(4.5rem, 10vh, 7rem)"></div>
<div class="join to-light" aria-hidden="true"><i style="--d:1.3"></i><i style="--d:1.6"></i><i style="--d:1.9"></i><i style="--d:1"></i></div>

<div class="light" id="studio">

<!-- how a project runs -->
{sec('process', 'How a project runs', """  <h2 class="reveal">Four steps from the first conversation to launch.</h2>
  <div class="stepsrow">
    <div class="pstep"><b class="seg" aria-hidden="true"></b><span class="num">01</span><h4>Brief</h4><p>We talk through the business, who you need to convince and what's getting in the way.</p><div class="you"><span class="label">From you</span>A conversation, and what you already have.</div></div>
    <div class="pstep"><b class="seg" aria-hidden="true"></b><span class="num">02</span><h4>Plan</h4><p>The story and structure of the site, set out as wireframes with the real words in them.</p><div class="you"><span class="label">From you</span>A read through, and your comments.</div></div>
    <div class="pstep"><b class="seg" aria-hidden="true"></b><span class="num">03</span><h4>Design and build</h4><p>Brand, pages and imagery made together, and shared with you as the work takes shape.</p><div class="you"><span class="label">From you</span>Feedback at the points we agree.</div></div>
    <div class="pstep"><b class="seg" aria-hidden="true"></b><span class="num">04</span><h4>Launch and after</h4><p>We put it live, look after anything that needs fixing, and agree what comes next.</p><div class="you"><span class="label">From you</span>Sign-off, and what matters next.</div></div>
  </div>
  <div class="rows">
    <div class="row adapt"><span class="label">After launch</span>
      <div class="wide"><h4>Adapt: a plan for your site, and the time to see it through.</h4><p>Each month we take the next step in the plan, handle your requests alongside it, and review where the site has got to.</p></div>
      <a class="link" href="https://www.pixelsilo.net/adapt">How Adapt works</a>
    </div>
    <div class="row drops"><span class="label">What we make</span>
      <div><h4>Brand</h4><p>Positioning, identity and the words around it, settled first so the rest of the work stands on them.</p></div>
      <div><h4>Websites and tools</h4><p>Built on the platform that suits the business, with the tools around it to run it day to day.</p></div>
      <div><h4>Imagery</h4><p>Abstract 3D, films and product visuals, made in-house so they match the brand and the site.</p></div>
    </div>
    <div class="row ai"><span class="label">With AI</span>
      <div class="wide"><h4><b>AI takes the legwork.</b><br>The judgement stays with people.</h4><p>Research, first drafts, mockups and code move far faster than they did. That time goes back into the strategy and the craft, the parts a client is really paying for.</p></div>
    </div>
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
    <div class="row drops"><span class="label">Working with us</span>
      <div><h4>One person, start to finish</h4><p>You brief the person who designs and builds it, so nothing gets lost in a handoff.</p></div>
      <div><h4>Working the way you do</h4><p>Meetings, calls, email or a quick video, whichever suits. We fit around your team and your diary.</p></div>
      <div><h4>Yours to keep</h4><p>Built on the platform that suits the business, with the site and its accounts in your name.</p></div>
    </div>
  </div>""")}
<div class="studio-end"></div>
<div class="join to-dark" aria-hidden="true"><i style="--d:1"></i><i style="--d:1.6"></i><i style="--d:1.9"></i><i style="--d:1.3"></i></div>
</div>

<!-- enquiry -->
{sec('enq', 'Enquiries', f"""  <h2 class="reveal">Tell us what your business needs next.</h2>
  <div class="ways">
    <div class="way"><span class="num">01</span><h4>Start a project</h4><p>Send a few lines about the business and what you need. We'll reply with questions, or a time to talk.</p><a class="pbtn" href="mailto:luke@pixelsilo.net"><span class="u"></span><span class="t">luke@pixelsilo.net</span>{arrow}</a></div>
    <div class="way"><span class="num">02</span><h4>Get a first-impressions review</h4><p>Send us your site. We'll tell you how it reads to a serious buyer, and suggest what to change first. All by email.</p>
      <form id="fi"><input type="url" required placeholder="Your website" aria-label="Your website"><input type="email" required placeholder="Your email" aria-label="Your email"><button class="pbtn hot" type="submit"><span class="u"></span><span class="t">Send my site</span>{arrow}</button><p class="sent" id="sent">Local prototype, so nothing was sent.</p></form>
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

    // slide-up reveals. In every section: the label, the heading, then each block of content. Blocks that sit side by side
    // (columns, logos, steps) start one after another from the left, so a row arrives as a quick ripple across the grid.
    (() => {
      if (reduce) return;
      const PIECES = [

        '.wall li', '.results .fig', '.results .src', '.results .second > *',
        '.pstep', '.terms > *', '.studio2 .portrait', '.studio2 .note > *', '.row > *', '.enq .ways > *'
      ].join(',');
      const items = [];
      document.querySelectorAll('section.sec').forEach(sec => sec.querySelectorAll(PIECES).forEach(el => {
        if (el.parentElement.closest('.slide')) return;               // already moving with its parent
        if (el.matches('.row.drops > div')) return;                     // these drop in with their icons (see the icon script)
        el.classList.remove('reveal'); el.classList.add('slide'); items.push(el);
      }));
      // stagger by row: pieces whose tops are within 2rem of each other count as one row; left to right, 90ms apart
      const io = new IntersectionObserver(entries => {
        const arriving = entries.filter(e => e.isIntersecting).map(e => e.target);
        if (!arriving.length) return;
        const rows = [];
        arriving.map(el => ({ el, r: el.getBoundingClientRect() })).sort((a, b) => a.r.top - b.r.top || a.r.left - b.r.left).forEach(o => {
          const row = rows.find(r => Math.abs(r.top - o.r.top) < 2 * parseFloat(getComputedStyle(document.documentElement).fontSize));
          if (row) row.items.push(o); else rows.push({ top: o.r.top, items: [o] });
        });
        rows.forEach((row, ri) => row.items.sort((a, b) => a.r.left - b.r.left).forEach((o, i) => {
          o.el.style.setProperty('--sd', (ri * .08 + i * .09).toFixed(2) + 's');
          o.el.classList.add('in');
          io.unobserve(o.el);
        }));
      }, { rootMargin: '0px 0px -6% 0px' });   /* starts a little earlier, since each piece now travels twice as far */
      items.forEach(el => io.observe(el));
    })();

    // process timeline: each row of steps has its own line; as the row crosses the screen the orange fills it left to right,
    // and each step lights as the fill reaches it. Four across on desktop, two by two on phones.
    (() => {
      const row = document.querySelector('.stepsrow'); if (!row) return;
      const steps = [...row.querySelectorAll('.pstep')];
      const light = (s, f) => { s.querySelector('.seg').style.setProperty('--f', f.toFixed(4)); s.classList.toggle('on', f > .04); };
      if (reduce) { steps.forEach(s => light(s, 1)); return; }
      let ticking = false;
      const draw = () => {
        ticking = false;
        const vh = innerHeight, r = row.getBoundingClientRect();
        if (r.bottom < -vh || r.top > vh * 2) return;
        const rows = [];
        steps.forEach(s => { const t = r.top + s.offsetTop, g = rows.find(g => Math.abs(g.t - t) < 4); g ? g.s.push(s) : rows.push({ t, s: [s] }); });   /* resting position: ignores the slide-in movement */
        rows.forEach(g => {
          const p = clamp((vh * .78 - g.t) / (vh * .42));              // 0 as the row reaches 78% down the screen, 1 by 36%
          g.s.forEach((s, j) => light(s, clamp(p * g.s.length - j)));
        });
      };
      const ask = () => { if (!ticking) { ticking = true; requestAnimationFrame(draw); } };
      addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); draw();
    })();

    // section headings: split into the lines the browser actually sets (after balancing), each line masked, then the
    // lines rise one after another as the heading comes into view. Re-split on resize so the breaks always match.
    (() => {
      const heads = [...document.querySelectorAll('.sec > h2')];
      if (reduce) { heads.forEach(h => h.classList.add('split')); return; }
      heads.forEach(h => { h.dataset.text = h.textContent.trim(); h.setAttribute('aria-label', h.dataset.text); h.classList.remove('reveal'); });   /* the line reveal replaces the old fade */
      const split = h => {
        // measure on an invisible copy of the heading at the same width, so the real one is never touched just to measure
        const m = h.cloneNode(false);
        m.removeAttribute('aria-label'); m.classList.add('split'); m.setAttribute('aria-hidden', 'true');
        m.style.cssText = `position:absolute;visibility:hidden;pointer-events:none;left:0;top:0;width:${h.getBoundingClientRect().width}px`;
        m.innerHTML = h.dataset.text.split(/\s+/).map(w => `<span class="w">${w}</span>`).join(' ');
        h.parentNode.appendChild(m);
        const lines = [];
        m.querySelectorAll('.w').forEach(w => { const t = w.offsetTop, l = lines.find(l => Math.abs(l.t - t) < 4); l ? l.w.push(w.textContent) : lines.push({ t, w: [w.textContent] }); });
        m.remove();
        const key = lines.map(l => l.w.join(' ')).join('|');
        if (h.dataset.lines === key) return;                            /* same breaks: leave it exactly as it is */
        h.dataset.lines = key;
        h.innerHTML = lines.map((l, i) => `<span class="hl" aria-hidden="true"><span style="--ld:${(i * .11 + .05).toFixed(2)}s">${l.w.join(' ')}</span></span>`).join('');
        h.classList.add('split');
      };
      heads.forEach(split);
      if (document.fonts) document.fonts.ready.then(() => heads.forEach(split));   // the real font sets different breaks from the fallback
      const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('lines-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -12% 0px' });   /* earlier now the lines travel further */
      heads.forEach(h => io.observe(h));
      let t = 0, w = innerWidth;
      addEventListener('resize', () => { if (innerWidth === w) return; w = innerWidth; clearTimeout(t); t = setTimeout(() => heads.forEach(split), 150); });
    })();

    // section openers: count each label's characters for the typing steps, then run the sequence as the label arrives
    (() => {
      if (reduce) return;
      document.documentElement.classList.add('js-k');
      const secs = [...document.querySelectorAll('section.sec')].filter(s => s.querySelector(':scope > .label.k'));
      secs.forEach(s => { const l = s.querySelector(':scope > .label.k'); l.style.setProperty('--n', l.textContent.trim().length + 2); });
      const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.closest('section').classList.add('k-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -18% 0px' });
      secs.forEach(s => io.observe(s.querySelector(':scope > .label.k')));
    })();

    // results: the figures count up from zero as they arrive. The final text is in the HTML, so it reads correctly with
    // no script; the box is held at its final width so nothing shifts while the digits change.
    (() => {
      const figs = [...document.querySelectorAll('[data-count]')]; if (!figs.length || reduce) return;
      const ease = t => 1 - Math.pow(1 - t, 3);
      const run = el => {
        const to = +el.dataset.count, after = el.dataset.after || '', t0 = performance.now(), dur = 3000;
        const tick = now => { const t = Math.min(1, (now - t0) / dur); el.textContent = Math.round(to * ease(t)) + after; if (t < 1) requestAnimationFrame(tick); };
        requestAnimationFrame(tick);
      };
      figs.forEach(el => { el.style.display = 'inline-block'; el.style.fontVariantNumeric = 'tabular-nums'; el.textContent = '0' + (el.dataset.after || ''); });
      const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { const el = e.target; el.textContent = el.dataset.count + (el.dataset.after || ''); el.style.minWidth = el.getBoundingClientRect().width + 'px'; el.textContent = '0' + (el.dataset.after || ''); run(el); io.unobserve(el); } }), { rootMargin: '0px' });   /* as soon as any of it is on screen, so it is already moving when it fades in */
      figs.forEach(el => io.observe(el));
    })();

    // the work: scroll position picks a case; the change itself runs on its own clock, so it always feels quick
    const work = document.getElementById('work');
    const plates = [...work.querySelectorAll('.wk-plate')], caps = [...work.querySelectorAll('.wk-cap')];
    const names = [...work.querySelectorAll('.wk-names button')], count = document.getElementById('wkCount');
    const n = plates.length; let active = 0, inView = false;
    // video only plays while its case is showing and the section is on screen (saves battery; iOS Low Power Mode stays happy)
    const media = () => plates.forEach((p, j) => { const v = p.querySelector('video'); if (!v) return;
      if (j === active && inView && !reduce) { const pr = v.play(); if (pr) pr.catch(() => {}); } else v.pause(); });
    new IntersectionObserver(([e]) => { inView = e.isIntersecting; media(); }).observe(work);
    // the three images of the case on show take turns, about every 7s; each starts its drift as it begins to fade in,
    // and keeps drifting while it fades out. Paused off screen; never with reduced motion.
    let lastTurn = performance.now();
    setInterval(() => {
      if (reduce || !inView || document.hidden || performance.now() - lastTurn < 7000) return;
      lastTurn = performance.now();
      const sl = [...plates[active].querySelectorAll('.sl')]; if (sl.length < 2) return;
      const cur = sl.findIndex(s => s.classList.contains('show')), nx = (cur + 1) % sl.length, el = sl[nx];
      el.classList.remove('run'); void el.offsetWidth; el.classList.add('run', 'show');
      const old = sl[cur]; old.classList.remove('show');
      setTimeout(() => { if (!old.classList.contains('show')) old.classList.remove('run'); }, 2400);
    }, 250);
    const span = () => work.offsetHeight - innerHeight;
    const set = i => {
      if (i === active) return; active = i; lastTurn = performance.now();   // a new case always gets its full first image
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
def scale_css(c):
    """Sizes tied straight to the window width (the vw inside clamp()) were drawn for a 1440 design; the page is now
    16px at 1600, so they come down 10% to stay in proportion. Only clamp() is touched, never the root formulas."""
    vw = lambda m: f'{round(float(m.group(1)) * .9, 3):g}vw'
    return re.sub(r'clamp\([^()]*\)', lambda m: re.sub(r'(\d*\.?\d+)vw', vw, m.group(0)), c)
_root = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'src')
STAMP = int(max(_os.path.getmtime(_os.path.join(_root, f)) for f in ('global/smooth-scroll.js', 'modules/portrait-3d.js')))   # cache-buster: changes when either module does
page = f'''<!doctype html>
<html lang="en">
<head>
<script>document.documentElement.classList.add('js')</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PIXEL SILO: homepage v2 (local prototype)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@100..900&family=Geist+Mono:wght@400&display=swap" rel="stylesheet">
<style>{scale_css(css + CSS2 + ICON_CSS)}</style>
</head>
<body>
<div class="intro" aria-hidden="true"><i></i><i></i><i></i><i></i></div>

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

{ICON_JS}
{hero_js}

{cursor_js}
</body>
</html>
'''
assert '—' not in MAIN and '–' not in MAIN
# the Adapt wordmark from the dashboard (src/components/brand.tsx, AdaptLogo): ink letters, orange full stop
_brand = open('D:/code/pixelsilo-dashboard/src/components/brand.tsx', encoding='utf-8').read()
ADAPT_SVG = re.search(r'<svg viewBox="0 0 281 30".*?</svg>', _brand, re.S).group(0)
ADAPT_SVG = re.sub(r'\s*className=\{`[^`]*`\}', '', ADAPT_SVG).replace('fillRule="evenodd"', 'fill-rule="evenodd"').replace('clipRule="evenodd"', 'clip-rule="evenodd"')
ADAPT_SVG = re.sub(r'\s+', ' ', ADAPT_SVG.replace('fill="var(--brand)"', 'fill="#ff5b1f"').replace('role="img" aria-label="Adapt" ', 'role="img" aria-label="Adapt" class="adapt-logo" '))
assert 'className' not in ADAPT_SVG and 'fillRule' not in ADAPT_SVG
_old = '<div class="wide"><h4>Adapt: a plan for your site, and the time to see it through.</h4>'
assert page.count(_old) == 1
page = page.replace(_old, f'<div class="wide">{ADAPT_SVG}<h4>A plan for your site, and the time to see it through.</h4>')
for _old, _new in [
        ('<div><h4>Brand</h4>', f'<div>{hero_icon("brand")}<h4>Brand</h4>'),
        ('<div><h4>Websites and tools</h4>', f'<div>{hero_icon("web")}<h4>Websites and tools</h4>'),
        ('<div><h4>Imagery</h4>', f'<div>{hero_icon("imagery")}<h4>Imagery</h4>'),
        ('<li><span class="num">01</span><p class="say">', f'<li><div class="head"><span class="num">01</span>{hero_icon("outgrown")}</div><p class="say">'),
        ('<li><span class="num">02</span><p class="say">', f'<li><div class="head"><span class="num">02</span>{hero_icon("judged")}</div><p class="say">'),
        ('<li><span class="num">03</span><p class="say">', f'<li><div class="head"><span class="num">03</span>{hero_icon("unbuilt")}</div><p class="say">'),
        ('<li><span class="num">04</span><p class="say">', f'<li><div class="head"><span class="num">04</span>{hero_icon("still")}</div><p class="say">'),
        ('<div><h4>One person, start to finish</h4>', f'<div>{hero_icon("onePerson")}<h4>One person, start to finish</h4>'),
        ('<div><h4>Working the way you do</h4>', f'<div>{hero_icon("yourWay")}<h4>Working the way you do</h4>'),
        ('<div><h4>Yours to keep</h4>', f'<div>{hero_icon("yours")}<h4>Yours to keep</h4>'),
        ('<div class="way"><span class="num">01</span>', f'<div class="way"><div class="head"><span class="num">01</span>{hero_icon("start")}</div>'),
        ('<div class="way"><span class="num">02</span>', f'<div class="way"><div class="head"><span class="num">02</span>{hero_icon("review")}</div>')]:
    assert page.count(_old) == 1, _old
    page = page.replace(_old, _new)
open('home-v2.html', 'w', encoding='utf-8', newline='\n').write(page)
print('ok', len(page))
