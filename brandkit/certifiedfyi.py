# certifiedfyi.py <out dir>: the Certified FYI part of the brand kit, from its badge system (brand guide 2026-12-10).
# Two colours only: oxblood #713749 and white. One ink for lettering and outline, interior open.
# Full badge at 96 px or wider; below that the FYI mini. Thumbnail = white FYI mini on an oxblood square tile.
# Masters: masters/certifiedfyi/badge.svg + fyi-mini.svg (potrace of the guide's own artwork, 724 viewBox, fill=currentColor).
# Rewrites only docs/assets/brandkit/certifiedfyi/{logos,avatars,social,stickers} (same file names) and refreshes
# their sizes / checksums in brandkit.json. Colours come from palette.py as for every brand.
import os, sys, re, json, hashlib, subprocess
from PIL import Image
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen

OUT = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); K = 'certifiedfyi'
OX, WHITE = '#713749', '#FFFFFF'
ROOT = os.path.join(OUT, K)
TAGLINE = ['Verifiable certificates', 'for speakers & organisers']

def inner(name):
    s = open(os.path.join(HERE, 'masters', K, name + '.svg')).read()
    return re.search(r'<g .*</g>', s, re.S).group(0)
BADGE, MINI = inner('badge'), inner('fyi-mini')

def art(g, ink, x, y, side):   # the 724-unit artwork, placed
    return '<g transform="translate(%.2f,%.2f) scale(%.5f)" color="%s">%s</g>' % (x, y, side / 724, ink, g)
def doc(w, h, body, bg=None):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (w, h, w, h)
            + ('<rect width="%d" height="%d" fill="%s"/>' % (w, h, bg) if bg else '') + body + '</svg>\n')

_font = instantiateVariableFont(TTFont(os.path.join(HERE, 'fonts', 'DMSans%5Bopsz,wght%5D.ttf')), {'wght': 700, 'opsz': 40})
_gs, _cmap, _upm = _font.getGlyphSet(), _font.getBestCmap(), _font['head'].unitsPerEm
def text(line, size, ink, x, y, anchor='middle'):   # outlined DM Sans Bold, baseline at y
    adv = sum(_gs[_cmap[ord(c)]].width for c in line) * size / _upm
    x0 = x - adv / 2 if anchor == 'middle' else x; out = []
    for c in line:
        g = _gs[_cmap[ord(c)]]; pen = SVGPathPen(_gs); g.draw(pen); d = pen.getCommands()
        if d: out.append('<path transform="translate(%.2f,%.2f) scale(%.5f,-%.5f)" d="%s"/>' % (x0, y, size / _upm, size / _upm, d))
        x0 += g.width * size / _upm
    return '<g fill="%s">%s</g>' % (ink, ''.join(out)), adv

def write(rel, svg, png_w=None, fmts=()):
    p = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    if rel.endswith('.svg'): open(p, 'w').write(svg)
    else:
        tmp = p + '.tmp.svg'; open(tmp, 'w').write(svg); subprocess.run(['rsvg-convert', '-w', str(png_w), tmp, '-o', p], check=True); os.remove(tmp)
        subprocess.run(['oxipng', '-q', '-o', '2', '--strip', 'safe', p], check=False)
    for f in fmts:
        subprocess.run(['rsvg-convert', '-f', f, p, '-o', p[:-4] + '.' + f], check=True)

# logos: the full badge, one ink, open interior (trimmed to the artwork with a little air)
def logo(ink): return doc(640, 590, art(BADGE, ink, -42, -68, 724))
write('logos/%s-logo-color.png' % K, logo(OX), 2000)
for v, ink in (('black', '#000000'), ('white', WHITE)):
    write('logos/%s-logo-%s.svg' % (K, v), logo(ink), fmts=('pdf', 'eps'))
    write('logos/%s-logo-%s.png' % (K, v), logo(ink), 2000)
# sticker slot ("Logo, original"): the reverse badge, as in the guide
write('stickers/%s-sticker.svg' % K, doc(724, 724, art(BADGE, WHITE, 0, 0, 724), OX))
write('stickers/%s-sticker.png' % K, doc(724, 724, art(BADGE, WHITE, 0, 0, 724), OX), 2172)
# avatars: the thumbnail (white FYI mini on an oxblood tile); round = padded so a circle crop keeps the outline
for px in (1000, 400):
    sq = doc(px, px, art(MINI, WHITE, 0, 0, px), OX)
    rd = doc(px, px, '<circle cx="%g" cy="%g" r="%g" fill="%s"/>' % (px / 2, px / 2, px / 2, OX) + art(MINI, WHITE, px * .17, px * .17, px * .66))
    for n, s in (('square', sq), ('round', rd)):
        write('avatars/%s-avatar-%s-%d.svg' % (K, n, px), s); write('avatars/%s-avatar-%s-%d.png' % (K, n, px), s, px)
# social: reverse badge + tagline on oxblood
for f in sorted(os.listdir(os.path.join(ROOT, 'social'))):
    m = re.search(r'-(\d+)x(\d+)\.svg$', f)
    if not m: continue
    W, H = int(m.group(1)), int(m.group(2))
    safe_h = H * (.42 if 'youtube' in f else 1)   # YouTube shows only the middle band on most screens
    if W / safe_h > 2.9:   # wide: badge left of the tagline
        side = safe_h * .62
        if side * 4.9 > W * .8: side = W * .8 / 4.9   # badge + gap + tagline is about 4.9 badge widths
        ts = side * .27
        t1, a1 = text(TAGLINE[0], ts, WHITE, 0, 0, 'start'); t2, a2 = text(TAGLINE[1], ts, WHITE, 0, ts * 1.22, 'start')
        gap = side * .3; total = side + gap + max(a1, a2); x = (W - total) / 2
        body = art(BADGE, WHITE, x - side * .06, (H - side) / 2 - side * .01, side) + '<g transform="translate(%.2f,%.2f)">%s%s</g>' % (x + side + gap, H / 2 - ts * .28, t1, t2)
    else:                  # tall: badge above the tagline
        side = safe_h * .56; ts = safe_h * .068
        t1, _ = text(TAGLINE[0], ts, WHITE, W / 2, 0); t2, _ = text(TAGLINE[1], ts, WHITE, W / 2, ts * 1.22)
        top = (H - (side * .9 + ts * 2.6)) / 2
        body = art(BADGE, WHITE, (W - side) / 2, top - side * .09, side) + '<g transform="translate(0,%.2f)">%s%s</g>' % (top + side * .9 + ts * 1.1, t1, t2)
    s = doc(W, H, body, OX); write('social/' + f, s); write('social/' + f[:-4] + '.png', s, W)

# index: sizes, checksums, pixel sizes; "traced" no longer applies (these SVGs are the artwork itself)
J = os.path.join(OUT, 'brandkit.json'); D = json.load(open(J))
def fresh(i):
    if i.get('brand') != K or not i.get('file'): return
    p = os.path.join(OUT, i['file']); i['size'] = os.path.getsize(p); i['sha256'] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    if i.get('fmt') == 'png': i['px'] = '%dx%d' % Image.open(p).size
    i.pop('traced', None)
    if i['group'] in ('Avatars', 'Stickers') and 'bg' in i: i['bg'] = 'light'
for i in D['items']: fresh(i)
for c in D['cards']:
    for i in c.get('files', []): fresh(i)
for b in D['brands']:
    if b['key'] == K: b['ink'] = OX.lower()
json.dump(D, open(J, 'w'), indent=1)
print('certifiedfyi rebuilt')
