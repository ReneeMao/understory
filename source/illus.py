"""Small SVG illustration kit for the Understory skills site.
Every illustration is drawn on a 320 x 200 canvas in one flat, soft style."""
import math
from html import escape

C = dict(
    forest='#1F3A2E', moss='#4F6F52', fern='#86A789', mint='#DCE8D5',
    cream='#FBF7EF', sand='#F1E6D2', clay='#C8775A', blush='#F4D9CB',
    sky='#CFE1EA', sea='#5B8FA8', deep='#33617A', sun='#E9B949', butter='#F7E7B4',
    ink='#24302A', plum='#7A5C7E', lilac='#E6DCEA', white='#FFFFFF', grey='#9AA59E',
    skin='#E2B293', skin2='#B9805F', hair='#3B2F2A',
)


LEAF_GREENS = ('#6E9A5E', '#4F7F4A', '#86A789', '#5C8B52')
FLOWER_SETS = (('#F2A7A0', '#E9B949'), ('#FFFFFF', '#E9B949'), ('#C8775A', '#F7E7B4'), ('#B79AC8', '#F7E7B4'))


def flower(x, y, r, petal, centre, n=5):
    out = ''
    for i in range(n):
        a = math.radians(i * 360 / n - 90)
        out += f'<circle cx="{x + r*0.62*math.cos(a):.3f}" cy="{y + r*0.62*math.sin(a):.3f}" r="{r*0.48:.3f}" fill="{petal}"/>'
    return out + f'<circle cx="{x}" cy="{y}" r="{r*0.38:.3f}" fill="{centre}"/>'


def tint(hexc, k):
    """Mix a hex colour towards white by k (0..1)."""
    h = hexc.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % tuple(round(v + (255 - v) * k) for v in (r, g, b))


def _leaf(px, py, rot, L, col, w=0.26):
    return (f'<path transform="translate({px:.3f},{py:.3f}) rotate({rot:.1f})" '
            f'd="M0,0.1 Q{w:.3f},-{L*0.4:.3f} {w*0.35:.3f},-{L:.3f} Q-{w*0.9:.3f},-{L*0.5:.3f} 0,0.1 Z" fill="{col}"/>')


def foliage(cx, cy, r, seed=0):
    """Simple leafy hair: a green cap, five leaves tilted by a breeze, one short trailing vine and one flower."""
    g = LEAF_GREENS
    out = (f'<g transform="translate({cx},{cy}) scale({r})">'
           f'<path d="M-1.06,-0.1 Q-1.04,-1.22 0,-1.22 Q1.04,-1.22 1.06,-0.1 Q0.7,-0.72 -0.1,-0.66 Q-0.72,-0.6 -1.06,-0.1 Z" fill="{g[1]}"/>'
           f'<path d="M0.95,-0.5 Q1.5,-0.1 1.4,0.6" stroke="{g[1]}" stroke-width="0.11" fill="none" stroke-linecap="round"/>')
    out += _leaf(1.42, 0.1, 75, 0.42, g[(seed + 2) % len(g)]) + _leaf(1.38, 0.6, 125, 0.36, g[seed % len(g)])
    for i, ang in enumerate((-160, -125, -90, -55, -20)):
        a = math.radians(ang)
        L = (0.6, 0.78, 0.7, 0.8, 0.55)[i]
        out += _leaf(math.cos(a), math.sin(a), ang + 90 + 20, L, g[(i + seed) % len(g)], 0.3)
    out += flower(-0.55, -0.98, 0.32, *FLOWER_SETS[seed % len(FLOWER_SETS)])
    return out + '</g>'


WC_DEFS = ('<defs><filter id="wc" x="-10%" y="-10%" width="120%" height="120%">'
           '<feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="n"/>'
           '<feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G" result="d"/>'
           '<feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" seed="7" result="g"/>'
           '<feColorMatrix in="g" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 -1.1 1.05" result="gw"/>'
           '<feComposite in="gw" in2="d" operator="in" result="gm"/>'
           '<feBlend in="gm" in2="d" mode="soft-light"/></filter>'
           '<pattern id="grain" width="5" height="40" patternUnits="userSpaceOnUse"><path d="M1,0 Q2,20 1,40" stroke="#fff" stroke-width=".8" fill="none" opacity=".45"/><path d="M3.5,0 Q2.6,20 3.5,40" stroke="#000" stroke-width=".5" fill="none" opacity=".08"/></pattern></defs>')


def svg(content, label, bg=C['mint'], vb='0 0 320 200'):
    w, h = vb.split()[2:]
    return (f'<svg class="illus" viewBox="{vb}" role="img" aria-label="{escape(label)}" '
            f'xmlns="http://www.w3.org/2000/svg"><title>{escape(label)}</title>{WC_DEFS}'
            f'<rect width="{w}" height="{h}" rx="18" fill="{bg}"/>{content}</svg>')


def t(x, y, s, size=12, color=C['ink'], weight=600, anchor='middle', extra=''):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def chip(x, y, s, fill=C['white'], color=C['ink'], size=11, anchor='middle'):
    w = len(s) * size * 0.56 + 18
    x0 = x - w / 2 if anchor == 'middle' else x
    return (f'<rect x="{x0:.1f}" y="{y-11}" width="{w:.1f}" height="22" rx="11" fill="{fill}"/>'
            + t(x0 + w / 2, y + 4, s, size, color, 700))


def arrow(x1, y1, x2, y2, color=C['ink'], w=3, head=9, dash=''):
    a = math.atan2(y2 - y1, x2 - x1)
    hx1 = x2 - head * math.cos(a - 0.45); hy1 = y2 - head * math.sin(a - 0.45)
    hx2 = x2 - head * math.cos(a + 0.45); hy2 = y2 - head * math.sin(a + 0.45)
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - (head*0.6)*math.cos(a):.1f}" y2="{y2 - (head*0.6)*math.sin(a):.1f}" '
            f'stroke="{color}" stroke-width="{w}" stroke-linecap="round"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {hx1:.1f},{hy1:.1f} {hx2:.1f},{hy2:.1f}" fill="{color}"/>')


def curve_arrow(d, end, angle, color=C['ink'], w=3):
    """Path d plus an arrowhead at end=(x,y) pointing at angle (degrees)."""
    x, y = end
    a = math.radians(angle)
    h = 9
    p1 = (x - h * math.cos(a - 0.45), y - h * math.sin(a - 0.45))
    p2 = (x - h * math.cos(a + 0.45), y - h * math.sin(a + 0.45))
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x},{y} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')


def person(x, y, s=1.0, body=C['moss'], arms='down', face='calm', skin=C['skin'], hair=C['hair'], legs=None, flip=False):
    """A friendly simple figure; (x, y) is the point between the feet."""
    legs = legs or C['forest']
    A = {
        'down': [(-18, -80, -27, -46), (18, -80, 27, -46)],
        'up': [(-18, -82, -36, -118), (18, -82, 36, -118)],
        'open': [(-18, -80, -46, -66), (18, -80, 46, -66)],
        'heart': [(-18, -80, -5, -66), (18, -80, 5, -66)],
        'point': [(-18, -80, -27, -46), (18, -80, 48, -90)],
        'wave': [(-18, -80, -27, -46), (18, -82, 38, -114)],
        'hips': [(-18, -80, -30, -60), (18, -80, 30, -60)],
        'reach': [(-18, -80, -27, -46), (18, -80, 50, -74)],
        'hold': [(-18, -80, -8, -58), (18, -80, 8, -58)],
        'stop': [(-18, -80, -27, -46), (18, -80, 44, -100)],
    }[arms]
    eyes = (f'<circle cx="-5.5" cy="-106" r="1.9" fill="{C["ink"]}"/><circle cx="5.5" cy="-106" r="1.9" fill="{C["ink"]}"/>')
    if face == 'closed':
        eyes = (f'<path d="M-8.5,-106 Q-5.5,-103.5 -2.5,-106 M2.5,-106 Q5.5,-103.5 8.5,-106" stroke="{C["ink"]}" '
                f'stroke-width="1.7" fill="none" stroke-linecap="round"/>')
    mouth = {
        'calm': 'M-4.5,-99 Q0,-95.5 4.5,-99',
        'closed': 'M-4.5,-99 Q0,-95.5 4.5,-99',
        'worried': 'M-4.5,-97 Q0,-100.5 4.5,-97',
        'flat': 'M-4,-98 L4,-98',
        'big': 'M-6,-100 Q0,-93 6,-100',
    }[face]
    sc = f'scale({-s},{s})' if flip else f'scale({s})'
    arm_svg = ''.join(
        f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{body}" stroke-width="9" stroke-linecap="round"/>'
        f'<circle cx="{c}" cy="{d}" r="5" fill="{skin}"/>' for a, b, c, d in A)
    return (f'<g transform="translate({x},{y}) {sc}">'
            f'<rect x="-15" y="-44" width="12" height="44" rx="6" fill="{legs}"/>'
            f'<rect x="3" y="-44" width="12" height="44" rx="6" fill="{legs}"/>'
            f'<ellipse cx="-10" cy="0" rx="9" ry="4" fill="{C["ink"]}"/><ellipse cx="10" cy="0" rx="9" ry="4" fill="{C["ink"]}"/>'
            f'<path d="M-20,-76 Q-20,-90 -7,-90 L7,-90 Q20,-90 20,-76 L23,-54 Q27,-42 33,-35 Q24,-39 18,-33 Q11,-39 3,-33 Q-5,-39 -12,-33 Q-19,-38 -27,-36 Q-23,-44 -22,-54 Z" fill="{body}"/>'
            f'<path d="M-8,-70 Q-10,-54 -14,-38 M7,-66 Q10,-52 14,-38" stroke="{tint(body, .25)}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
            f'<path d="M-7,-89 Q0,-83 7,-89 Q14,-85 21,-85 Q28,-84 31,-77 Q26,-78 22,-77 Q27,-72 28,-65 Q20,-71 14,-77 Q6,-80 0,-80 Q-8,-82 -7,-89 Z" fill="{tint(body, .45)}"/>'
            f'{arm_svg}'
            f'<rect x="-4.5" y="-94" width="9" height="8" fill="{skin}"/>'
            f'<circle cx="0" cy="-106" r="16" fill="{skin}"/>'
            + foliage(0, -106, 16, sum(map(ord, body))) +
            f'{eyes}<path d="{mouth}" stroke="{C["ink"]}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
            f'</g>')


def head_only(x, y, s=1.0, face='calm', skin=C['skin'], hair=C['hair'], body=C['moss']):
    """Bust: head and shoulders, centred at (x, y) on the chin line."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-40,60 Q-40,18 0,18 Q40,18 40,60 Z" fill="{body}"/>'
            f'<path d="M-14,30 Q-18,46 -22,60 M14,30 Q18,46 22,60" stroke="{tint(body, .25)}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
            f'<path d="M-10,19 Q0,28 10,19 Q20,21 30,21 Q40,22 44,32 Q38,31 33,32 Q40,38 41,48 Q31,40 24,34 Q12,30 0,30 Q-12,28 -10,19 Z" fill="{tint(body, .45)}"/>'
            f'<rect x="-7" y="4" width="14" height="16" fill="{skin}"/>'
            f'<circle cx="0" cy="-14" r="26" fill="{skin}"/>'
            + foliage(0, -14, 26, sum(map(ord, body)))
            + (f'<path d="M-14,-14 Q-9,-10 -4,-14 M4,-14 Q9,-10 14,-14" stroke="{C["ink"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
               if face == 'closed' else
               f'<circle cx="-9" cy="-14" r="2.8" fill="{C["ink"]}"/><circle cx="9" cy="-14" r="2.8" fill="{C["ink"]}"/>')
            + {'calm': f'<path d="M-7,-2 Q0,4 7,-2" stroke="{C["ink"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
               'closed': f'<path d="M-7,-2 Q0,4 7,-2" stroke="{C["ink"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
               'worried': f'<path d="M-7,1 Q0,-4 7,1" stroke="{C["ink"]}" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
               'flat': f'<path d="M-6,0 L6,0" stroke="{C["ink"]}" stroke-width="2.4" stroke-linecap="round"/>'}[face]
            + '</g>')


def cloud(x, y, w, h, fill=C['white'], tail=None, text='', size=12, color=C['ink'], stroke=None):
    """Thought cloud centred at x,y. tail=(tx,ty) draws little bubbles toward a head."""
    r = h / 2
    bumps = ''
    n = max(3, int(w // 34))
    for i in range(n):
        cx = x - w / 2 + r * 0.9 + i * (w - r * 1.8) / max(1, n - 1)
        bumps += f'<circle cx="{cx:.1f}" cy="{y - h*0.18:.1f}" r="{r*0.78:.1f}"/>'
        bumps += f'<circle cx="{cx:.1f}" cy="{y + h*0.2:.1f}" r="{r*0.7:.1f}"/>'
    st = f' stroke="{stroke}" stroke-width="2"' if stroke else ''
    out = f'<g fill="{fill}"{st}>{bumps}<rect x="{x-w/2+r*0.5}" y="{y-h*0.38}" width="{w-r}" height="{h*0.76}" rx="{r*0.6}"/></g>'
    if stroke:  # paint over inner strokes
        out += f'<g fill="{fill}">{bumps.replace("r=", "data-r=")}</g>'
    if tail:
        tx, ty = tail
        for k, rr in ((0.45, 5), (0.75, 3.2)):
            out += f'<circle cx="{x + (tx-x)*k:.1f}" cy="{y + h/2 + (ty-(y+h/2))*k:.1f}" r="{rr}" fill="{fill}"/>'
    if text:
        lines = text.split('\n')
        for i, ln in enumerate(lines):
            out += t(x, y + 4 + (i - (len(lines) - 1) / 2) * (size + 3), ln, size, color, 700)
    return out


def ground(y=172, color=C['fern'], bg=None):
    return f'<path d="M0,{y} Q80,{y-10} 160,{y-2} T320,{y-4} L320,200 L0,200 Z" fill="{color}"/>'


def tree(x, y, s=1, canopy=C['moss'], trunk='#7A5B45'):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-4" y="-34" width="8" height="34" rx="3" fill="{trunk}"/>'
            f'<circle cx="0" cy="-48" r="22" fill="{canopy}"/><circle cx="-14" cy="-38" r="14" fill="{canopy}"/>'
            f'<circle cx="14" cy="-38" r="14" fill="{canopy}"/></g>')


def leaf(x, y, s=1, rot=0, fill=C['fern']):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0,0 Q14,-18 0,-38 Q-14,-18 0,0 Z" fill="{fill}"/>'
            f'<line x1="0" y1="-2" x2="0" y2="-32" stroke="{C["cream"]}" stroke-width="1.4" opacity=".7"/></g>')


def sprig(x, y, s=1, fill=C['fern']):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 Q2,-20 0,-40" stroke="{C["moss"]}" stroke-width="2" fill="none"/>'
            + leaf(0, -12, .5, -50, fill) + leaf(0, -20, .5, 50, fill) + leaf(0, -30, .45, -40, fill) + leaf(0, -36, .4, 10, fill)
            + '</g>')


def anchor(x, y, s=1, color=C['forest']):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round">'
            f'<circle cx="0" cy="-40" r="7"/><line x1="0" y1="-33" x2="0" y2="24"/><line x1="-15" y1="-21" x2="15" y2="-21"/>'
            f'<path d="M-25,2 Q-22,26 0,26 Q22,26 25,2"/><path d="M-31,8 L-25,0 L-18,7" /><path d="M31,8 L25,0 L18,7"/></g>')


def waves(y, color=C['sea'], amp=8, length=40, opacity=1, x0=0, x1=320):
    d = f'M{x0},{y}'
    x = x0
    while x < x1:
        d += f' q{length/4},{-amp} {length/2},0 t{length/2},0'
        x += length
    return f'<path d="{d} L{x1},200 L{x0},200 Z" fill="{color}" opacity="{opacity}"/>'


def boat(x, y, s=1, hull=C['clay'], sail=C['cream']):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-44,0 L44,0 L32,18 L-32,18 Z" fill="{hull}"/>'
            f'<line x1="0" y1="0" x2="0" y2="-62" stroke="{C["ink"]}" stroke-width="3"/>'
            f'<path d="M3,-58 L3,-6 L36,-6 Z" fill="{sail}"/><path d="M-3,-50 L-3,-6 L-28,-6 Z" fill="{sail}" opacity=".85"/></g>')


def storm(x, y, s=1, fill=C['grey'], bolt=True):
    out = f'<g transform="translate({x},{y}) scale({s})">' + cloud(0, 0, 110, 46, fill)
    if bolt:
        out += f'<path d="M-6,22 L-16,44 L-4,44 L-12,64 L10,36 L-2,36 L6,22 Z" fill="{C["sun"]}"/>'
        out += ''.join(f'<line x1="{dx}" y1="26" x2="{dx-5}" y2="40" stroke="{C["sea"]}" stroke-width="3" stroke-linecap="round"/>' for dx in (-38, 24, 40))
    return out + '</g>'


def heart(x, y, s=1, fill=C['clay']):
    return (f'<path transform="translate({x},{y}) scale({s})" d="M0,10 C-14,0 -22,-8 -16,-17 C-11,-24 -3,-22 0,-15 '
            f'C3,-22 11,-24 16,-17 C22,-8 14,0 0,10 Z" fill="{fill}"/>')


def clock(x, y, r=30, face=C['white'], rim=C['forest'], h=(0, -0.55), m=(0.6, 0.0), slice_=None):
    out = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{face}" stroke="{rim}" stroke-width="4"/>'
    if slice_:
        a0, a1, col = slice_
        p0 = (x + r * 0.86 * math.sin(math.radians(a0)), y - r * 0.86 * math.cos(math.radians(a0)))
        p1 = (x + r * 0.86 * math.sin(math.radians(a1)), y - r * 0.86 * math.cos(math.radians(a1)))
        large = 1 if (a1 - a0) > 180 else 0
        out += f'<path d="M{x},{y} L{p0[0]:.1f},{p0[1]:.1f} A{r*0.86},{r*0.86} 0 {large} 1 {p1[0]:.1f},{p1[1]:.1f} Z" fill="{col}"/>'
    for i in range(12):
        a = math.radians(i * 30)
        out += f'<circle cx="{x + r*0.78*math.sin(a):.1f}" cy="{y - r*0.78*math.cos(a):.1f}" r="1.6" fill="{rim}"/>'
    out += f'<line x1="{x}" y1="{y}" x2="{x + r*h[0]:.1f}" y2="{y + r*h[1]:.1f}" stroke="{rim}" stroke-width="4" stroke-linecap="round"/>'
    out += f'<line x1="{x}" y1="{y}" x2="{x + r*m[0]:.1f}" y2="{y + r*m[1]:.1f}" stroke="{rim}" stroke-width="3" stroke-linecap="round"/>'
    return out + f'<circle cx="{x}" cy="{y}" r="3" fill="{rim}"/>'


def card(x, y, w, h, fill=C['white'], rx=10, stroke=None):
    st = f' stroke="{stroke}" stroke-width="2"' if stroke else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}/>'


def lines(x, y, w, n=3, gap=10, color=C['mint'], wid=5):
    return ''.join(f'<line x1="{x}" y1="{y+i*gap}" x2="{x + (w if i < n-1 else w*0.6)}" y2="{y+i*gap}" stroke="{color}" stroke-width="{wid}" stroke-linecap="round"/>' for i in range(n))


def check(x, y, s=1, color=C['moss'], done=True):
    box = f'<rect x="{x-8*s}" y="{y-8*s}" width="{16*s}" height="{16*s}" rx="{4*s}" fill="{C["white"]}" stroke="{color}" stroke-width="2"/>'
    if done:
        box += f'<path d="M{x-4.5*s},{y} L{x-1*s},{y+3.5*s} L{x+5*s},{y-4*s}" stroke="{color}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return box


def hook(x, y, s=1, color=C['ink']):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round">'
            f'<line x1="0" y1="-60" x2="0" y2="0"/><path d="M0,0 Q0,16 -12,16 Q-22,16 -22,4"/><path d="M-22,4 L-17,10"/></g>')


def compass(x, y, r=30, fill=C['white'], needle=C['clay']):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{C["forest"]}" stroke-width="4"/>'
            f'<circle cx="{x}" cy="{y}" r="{r*0.72}" fill="none" stroke="{C["mint"]}" stroke-width="2"/>'
            f'<path d="M{x},{y-r*0.68} L{x+r*0.18},{y} L{x},{y+r*0.68} L{x-r*0.18},{y} Z" fill="{C["forest"]}"/>'
            f'<path d="M{x},{y-r*0.68} L{x+r*0.18},{y} L{x-r*0.18},{y} Z" fill="{needle}"/>'
            + t(x, y - r - 6, 'N', 10, C['forest'], 800))


def eye(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-18,0 Q0,-14 18,0 Q0,14 -18,0 Z" fill="{C["white"]}" stroke="{C["forest"]}" stroke-width="2.5"/>'
            f'<circle r="6" fill="{C["sea"]}"/><circle r="2.6" fill="{C["ink"]}"/></g>')


def ear(x, y, s=1):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{C["forest"]}" stroke-width="3" stroke-linecap="round">'
            f'<path d="M-8,10 Q-12,-14 4,-16 Q16,-16 14,-2 Q12,6 4,8 Q0,10 0,16"/><path d="M-2,-4 Q2,-8 6,-4"/>'
            f'<path d="M22,-10 Q28,0 22,10" stroke="{C["sea"]}"/><path d="M28,-16 Q38,0 28,16" stroke="{C["sea"]}"/></g>')


def phone(x, y, s=1, screen=C['sky']):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-14" y="-26" width="28" height="52" rx="6" fill="{C["ink"]}"/>'
            f'<rect x="-11" y="-21" width="22" height="40" rx="3" fill="{screen}"/></g>')


def headphones(x, y, s=1, color=C['plum']):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-22,4 Q-22,-26 0,-26 Q22,-26 22,4" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round"/>'
            f'<rect x="-29" y="-2" width="14" height="22" rx="6" fill="{color}"/><rect x="15" y="-2" width="14" height="22" rx="6" fill="{color}"/></g>')


def calendar(x, y, w=90, h=80, mark=None, accent=C['clay']):
    out = card(x, y, w, h, C['white']) + f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="10" fill="{accent}"/><rect x="{x}" y="{y+9}" width="{w}" height="9" fill="{accent}"/>'
    cw, ch = (w - 12) / 5, (h - 28) / 3
    for r in range(3):
        for c in range(5):
            cx, cy = x + 6 + c * cw, y + 23 + r * ch
            fill = C['butter'] if mark == (r, c) else C['sand']
            out += f'<rect x="{cx+1:.1f}" y="{cy+1:.1f}" width="{cw-2:.1f}" height="{ch-2:.1f}" rx="3" fill="{fill}"/>'
    return out


def stairs(x, y, n=5, w=26, h=16, color=C['fern']):
    out = ''
    for i in range(n):
        out += f'<rect x="{x + i*w}" y="{y - (i+1)*h}" width="{w}" height="{(i+1)*h}" fill="{color}" opacity="{0.55 + 0.45*i/(n-1):.2f}"/>'
    return out


def flag(x, y, color=C['clay']):
    return (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-40}" stroke="{C["ink"]}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M{x},{y-40} L{x+26},{y-32} L{x},{y-24} Z" fill="{color}"/>')


def wave_chart(x, y, w, h, color=C['sea'], marker=None, labels=True, fill=C['sky']):
    """A single urge wave rising, cresting and falling. marker in 0..1 places a surfer dot."""
    pts = []
    for i in range(41):
        u = i / 40
        v = math.exp(-((u - 0.45) ** 2) / 0.045)
        pts.append((x + u * w, y - v * h))
    d = 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts)
    out = f'<path d="{d} L{x+w},{y} L{x},{y} Z" fill="{fill}"/>'
    out += f'<path d="{d}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
    out += f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="{C["ink"]}" stroke-width="2" opacity=".4"/>'
    if labels:
        out += t(x + w * 0.14, y - h * 0.32, 'rises', 11, C['deep'], 700)
        out += t(x + w * 0.45, y - h - 8, 'peaks', 11, C['deep'], 700)
        out += t(x + w * 0.80, y - h * 0.32, 'falls', 11, C['deep'], 700)
    if marker is not None:
        u = marker
        v = math.exp(-((u - 0.45) ** 2) / 0.045)
        out += f'<circle cx="{x+u*w:.1f}" cy="{y - v*h - 7:.1f}" r="7" fill="{C["clay"]}" stroke="{C["white"]}" stroke-width="2"/>'
    return out


def meter(x, y, w, value, maxv=10, color=C['clay'], label=True, threshold=None):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="14" rx="7" fill="{C["white"]}"/>'
    out += f'<rect x="{x}" y="{y}" width="{w*value/maxv:.1f}" height="14" rx="7" fill="{color}"/>'
    if threshold is not None:
        tx = x + w * threshold / maxv
        out += f'<line x1="{tx}" y1="{y-6}" x2="{tx}" y2="{y+20}" stroke="{C["forest"]}" stroke-width="2.5" stroke-dasharray="3 3"/>'
    if label:
        out += t(x, y + 32, '0', 10, C['ink'], 700, 'start') + t(x + w, y + 32, str(maxv), 10, C['ink'], 700, 'end')
    return out


def choice_point(focus=None, bg=C['mint'], show_person=False, small_labels=True):
    """The towards / away diagram. focus in {None,'base','feel','away','towards','helpers'}."""
    def op(key):
        return '1' if focus in (None, key) else '.28'
    out = ''
    # base box: situations + thoughts & feelings
    base_op = '1' if focus in (None, 'base', 'feel') else '.28'
    out += f'<g opacity="{base_op}">' + card(70, 150, 180, 38, C['white'], 12)
    out += f'<line x1="160" y1="154" x2="160" y2="184" stroke="{C["mint"]}" stroke-width="2"/></g>'
    sit_op = '1' if focus in (None, 'base') else '.28'
    feel_op = '1' if focus in (None, 'feel') else '.28'
    out += f'<g opacity="{sit_op}">' + t(115, 173, 'Situation', 12, C['forest'], 800) + '</g>'
    out += f'<g opacity="{feel_op}">' + t(205, 168, 'Thoughts &', 11, C['plum'], 800) + t(205, 181, 'feelings', 11, C['plum'], 800) + '</g>'
    # arrows
    out += f'<g opacity="{op("away")}">' + arrow(160, 146, 72, 52, C['clay'], 7, 18) + chip(62, 36, 'AWAY', C['clay'], C['white'], 12) + '</g>'
    out += f'<g opacity="{op("towards") if focus != "helpers" else "1"}">' + arrow(160, 146, 248, 52, C['moss'], 7, 18) + chip(258, 36, 'TOWARDS', C['moss'], C['white'], 12) + '</g>'
    if focus in (None, 'helpers'):
        out += f'<g opacity="{op("helpers")}">' + heart(229, 102, 0.75, C['clay']) + chip(268, 104, 'values', C['white'], C['forest'], 10) + chip(262, 128, 'skills', C['white'], C['forest'], 10) + '</g>'
    if show_person:
        out += person(160, 146, 0.42, C['sea'])
    return out



# ---------- Water-drop characters (replace the human figures) ----------
def shade(hexc, k):
    """Mix a hex colour towards black by k (0..1)."""
    h = hexc.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % tuple(round(v * (1 - k)) for v in (r, g, b))


DROP = 'M1,-122 C9,-103 34,-84 34,-56 C34,-33 18,-22 0,-22 C-18,-22 -34,-33 -34,-56 C-34,-83 -7,-102 1,-122 Z'
DROP_ARMS = {
    'down': [(-44, -26), (44, -26)],
    'up': [(-50, -98), (50, -98)],
    'open': [(-60, -58), (60, -58)],
    'heart': [(-8, -40), (8, -40)],
    'point': [(-44, -26), (64, -76)],
    'wave': [(-44, -26), (54, -100)],
    'hips': [(-42, -36), (42, -36)],
    'reach': [(-44, -26), (66, -56)],
    'hold': [(-14, -34), (14, -34)],
    'stop': [(-44, -26), (58, -88)],
}



# ---- v2 drops, drawn after Renee's own emotion drawings ----
FAM = {  # body, outline, ink, blush
    'happy': ('#A9B486', '#7D8A57', '#3F4A28', '#F3EBC2'),
    'surprised': ('#EFAA70', '#CC8245', '#6A3512', '#F6C8A8'),
    'angry': ('#E38A82', '#C4605A', '#5A1C18', '#F5B8B0'),
    'fearful': ('#AE92DA', '#8A6CC0', '#3A2766', '#E3D3F5'),
    'sad': ('#86B3E2', '#5A8CC6', '#1E3A63', '#C9DDF4'),
}
EMO_FAM = dict(content='happy', joyful='happy', tranquil='happy', interested='happy', loving='happy',
               excited='surprised', confused='surprised', awed='surprised',
               resentful='angry', hateful='angry', contemptuous='angry', frustrated='angry',
               insecure='fearful', anxious='fearful', ashamed='fearful',
               lonely='sad', bored='sad', disappointed='sad', guilty='sad', grieving='sad')
FACE_ALIAS = dict(calm='loving', closed='tranquil', worried='anxious', flat='disappointed', big='joyful',
                  happy='joyful', sad='grieving', angry='resentful', surprised='awed', determined='excited',
                  curious='interested', pensive='confused', shy='content', overwhelmed='frustrated')
BODY_D = 'M0,-112 C10,-94 44,-74 44,-42 C44,-13 25,0 0,0 C-25,0 -44,-13 -44,-42 C-44,-74 -10,-94 0,-112 Z'
BODY_TILT = 'M16,-110 C8,-92 44,-78 44,-45 C44,-14 25,0 0,0 C-25,0 -44,-13 -44,-41 C-44,-72 -14,-88 16,-110 Z'
BODY_PUDDLE = 'M-56,0 C-62,-3 -56,-14 -40,-17 C-30,-30 24,-33 36,-20 C52,-17 62,-5 54,0 Z'
ARMS2 = {
    'down': [(-50, -14), (50, -14)], 'up': [(-54, -94), (54, -94)], 'open': [(-66, -54), (66, -54)],
    'heart': [(-10, -16), (10, -16)], 'point': [(-50, -14), (68, -72)], 'wave': [(-50, -14), (58, -96)],
    'hips': [(-50, -22), (50, -22)], 'reach': [(-50, -14), (70, -46)], 'hold': [(-14, -16), (14, -16)],
    'stop': [(-50, -14), (62, -82)],
}


def _eye(cx, cy, ink, gx=0, gy=0, rx=5.6, ry=6.4, ir=4.0, lid=None):
    """White eye with a dark iris looking (gx, gy); lid cuts the top off with a straight line."""
    clip = ''
    out = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#fff"/>'
    out += f'<circle cx="{cx+gx}" cy="{cy+gy}" r="{ir}" fill="{ink}"/>'
    out += f'<circle cx="{cx+gx+1.4}" cy="{cy+gy-1.6}" r="1.4" fill="#fff"/><circle cx="{cx+gx-1.4}" cy="{cy+gy+1.6}" r=".7" fill="#fff"/>'
    return out


def _face2(e, ink, line, blush):
    st = f'stroke="{ink}" stroke-width="2.3" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    th = f'stroke="{ink}" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    ck = f'<ellipse cx="-25" cy="-30" rx="6" ry="3.8" fill="{blush}" opacity=".95"/><ellipse cx="25" cy="-30" rx="6" ry="3.8" fill="{blush}" opacity=".95"/>'
    E = lambda **k: _eye(-12, -40, ink, **k) + _eye(12, -40, ink, **k)
    tear = lambda x, y: f'<path d="M{x},{y} Q{x+4},{y+7} {x+2},{y+10} Q{x-1},{y+12} {x-3},{y+9} Q{x-3},{y+5} {x},{y} Z" fill="#DCEBFA" stroke="{line}" stroke-width="1"/>'
    F = {
        'content': ck + f'<path d="M-17,-38 Q-12,-43 -7,-38 M7,-39 Q12,-44 17,-39" {st}/><ellipse cx="0" cy="-27" rx="3" ry="2.4" {th}/>',
        'joyful': ck + f'<path d="M-17,-38 Q-12,-45 -7,-38 M7,-38 Q12,-45 17,-38" {st}/>'
                  f'<path d="M-7,-30 L7,-30 Q6,-20 0,-20 Q-6,-20 -7,-30 Z" fill="#fff" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>',
        'tranquil': ck + f'<path d="M-18,-40 Q-12,-35 -6,-40 M6,-40 Q12,-35 18,-40" {st}/><path d="M-6,-28 Q0,-23 6,-28" {st}/>',
        'interested': ck + (f'<ellipse cx="-12" cy="-40" rx="6.6" ry="8" fill="#fff" stroke="{ink}" stroke-width="2"/>'
                            f'<ellipse cx="12" cy="-40" rx="6.6" ry="8" fill="#fff" stroke="{ink}" stroke-width="2"/>'
                            f'<ellipse cx="-12" cy="-40" rx="4.3" ry="5.6" fill="{ink}"/><ellipse cx="12" cy="-40" rx="4.3" ry="5.6" fill="{ink}"/>'
                            + ''.join(f'<path d="M{x},-45 Q{x+.6},-40.6 {x+3.5},-40 Q{x+.6},-39.4 {x},-35 Q{x-.6},-39.4 {x-3.5},-40 Q{x-.6},-40.6 {x},-45 Z" fill="#fff"/>' for x in (-12, 12))
                            + f'<path d="M-15,-51 L-9,-49 M9,-49 L15,-51" {st}/><path d="M-3,-26 Q0,-24 3,-26" {th}/>'),
        'loving': ck + f'<path d="M-19,-39 Q-12,-45 -5,-39 M5,-39 Q12,-45 19,-39" {st}/><path d="M-8,-29 Q0,-24 8,-29" {st}/>',
        'excited': ck + E(gx=1, gy=1) + f'<path d="M-18,-52 L-7,-48 M7,-48 L18,-52" {st}/><path d="M-3,-28 L3,-28 L0,-21 Z" fill="none" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>',
        'confused': ck + _eye(-12, -40, ink, gx=1.5, gy=-1.5) + _eye(12, -40, ink, gx=1.5, gy=-1.5, ry=5)
                    + f'<path d="M-17,-52 Q-12,-55 -7,-51 M6,-48 L18,-51" {st}/><path d="M-4,-24 Q4,-30 10,-26 Q16,-22 22,-26" {st}/>',
        'awed': ck + E(gx=.5, gy=-1.6, rx=7, ry=8, ir=5) + f'<path d="M-17,-54 Q-12,-57 -7,-54 M7,-54 Q12,-57 17,-54" {th}/><ellipse cx="0" cy="-25" rx="2.6" ry="3.2" {st}/>',
        'resentful': ck + E(gy=2) + f'<path d="M-19,-48 L-5,-41 M5,-41 L19,-48" stroke="{line}" stroke-width="5" stroke-linecap="round"/>'
                     f'<path d="M-19,-48 L-5,-42 M5,-42 L19,-48" {st}/><path d="M-5,-25 Q0,-30 5,-25" {st}/>',
        'hateful': E(gy=0, rx=6, ry=5.6, ir=3) + f'<path d="M-20,-49 Q-12,-50 -5,-44 M5,-44 Q12,-50 20,-49" stroke="{ink}" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
                   f'<path d="M-1,-52 L-1,-47 M2,-52 L2,-47" {th}/><path d="M-27,-42 l4,1 M-27,-38 l4,0 M27,-42 l-4,1 M27,-38 l-4,0" {th}/>'
                   f'<path d="M-9,-25 Q0,-31 9,-25 Q0,-21 -9,-25 Z" fill="#fff" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/><path d="M-8,-25 L8,-25" {th}/>',
        'contemptuous': _eye(-12, -41, ink, gx=2.5, ry=4, ir=3.4) + _eye(12, -41, ink, gx=2.5, ry=4, ir=3.4)
                        + f'<path d="M-18,-46 L-6,-45 M6,-46 Q12,-51 18,-48" {st}/><path d="M-2,-30 Q5,-32 9,-35" {st}/>',
        'frustrated': f'<path d="M-18,-46 L-7,-40 L-18,-35 M18,-46 L7,-40 L18,-35" {st}/><path d="M-1,-52 L-3,-47 M3,-52 L1,-47" {th}/>'
                      f'<path d="M-22,-45 l-4,-1 M-22,-40 l-5,0 M22,-45 l4,-1 M22,-40 l5,0" {th}/>'
                      f'<path d="M-10,-24 Q-6,-32 0,-29 Q6,-32 10,-24 Q0,-20 -10,-24 Z" fill="#fff" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>'
                      f'<path d="M-22,-70 l6,6 M-16,-70 l-6,6 M17,-72 l6,6 M23,-72 l-6,6" stroke="{ink}" stroke-width="1.8" stroke-linecap="round"/>',
        'insecure': ck + E(gx=-2.4, gy=1) + f'<path d="M-18,-48 Q-12,-52 -7,-51 M7,-51 Q12,-52 18,-48" {st}/>'
                    f'<path d="M-6,-24 Q-4,-29 0,-27 Q4,-29 6,-24 Q0,-22 -6,-24 Z" fill="#fff" stroke="{ink}" stroke-width="2" stroke-linejoin="round"/>'
                    f'<path d="M24,-58 Q27,-53 25,-51 Q22,-50 21,-53 Z" fill="#fff" opacity=".9"/>',
        'anxious': ck + E(gx=1, gy=-1.6) + f'<path d="M-18,-48 L-7,-52 M7,-52 L18,-48" {st}/><path d="M-12,-26 Q-8,-30 -4,-26 Q0,-22 4,-26 Q8,-30 12,-26" {st}/>',
        'ashamed': f'<ellipse cx="-24" cy="-31" rx="7" ry="4.5" fill="{blush}"/><ellipse cx="24" cy="-31" rx="7" ry="4.5" fill="{blush}"/>'
                   + E(gx=2.6, gy=.5) + f'<path d="M-18,-50 Q-12,-54 -7,-52 M7,-52 Q12,-54 18,-50" {st}/>'
                   f'<path d="M-6,-25 Q-3,-28 0,-25 Q3,-28 6,-25 Q3,-22 0,-24 Q-3,-22 -6,-25 Z" fill="#fff" stroke="{ink}" stroke-width="1.8" stroke-linejoin="round"/>',
        'lonely': _eye(-10, -34, ink, gx=-1, gy=2, ry=4.6, ir=3.6) + _eye(10, -34, ink, gx=-1, gy=2, ry=4.6, ir=3.6)
                  + f'<path d="M-17,-37 L-4,-38 M4,-38 L17,-37" {st}/><path d="M6,-23 Q8,-25 10,-23" {th}/>',
        'bored': _eye(-14, -14, ink, gy=1.5, ry=3.6, ir=3) + _eye(14, -14, ink, gy=1.5, ry=3.6, ir=3)
                 + f'<path d="M-21,-16 L-7,-17 M7,-17 L21,-16" {st}/><path d="M-22,-22 L-8,-24 M8,-24 L22,-22" {th}/><rect x="-5" y="-8" width="10" height="2.4" rx="1.2" fill="none" stroke="{ink}" stroke-width="1.6"/>',
        'disappointed': f'<ellipse cx="-24" cy="-32" rx="5" ry="3.2" fill="{blush}"/><ellipse cx="24" cy="-32" rx="5" ry="3.2" fill="{blush}"/>'
                        + E(gx=1.6, gy=2.4, ry=5) + f'<path d="M-18,-46 L-7,-49 M7,-49 L18,-46" {st}/><path d="M-4,-24 Q0,-28 4,-24" {st}/>',
        'guilty': E(gx=0, gy=0, rx=7, ry=7.6, ir=4.6) + f'<path d="M-19,-50 Q-13,-55 -6,-53 M6,-53 Q13,-55 19,-50" {st}/>'
                  f'<path d="M-9,-27 L-6,-29 L-3,-26 L0,-29 L3,-26 L6,-29 L9,-27" {st}/><path d="M-27,-44 l3,2 M27,-44 l-3,2" {th}/>',
        'grieving': E(gx=0, gy=1, ry=5.6) + f'<path d="M-19,-47 L-7,-51 M7,-51 L19,-47" {st}/>'
                    f'<path d="M-7,-23 Q-3,-28 0,-26 Q3,-28 7,-23 Q0,-24 -7,-23 Z" fill="#fff" stroke="{ink}" stroke-width="1.8" stroke-linejoin="round"/>'
                    + tear(-15, -34) + tear(-13, -24),
    }
    return F[e]


def _arm(x0, y0, hx, hy, ink, front=False):
    mx, my = (x0 + hx) / 2, (y0 + hy) / 2 + 3
    sx = 1 if hx >= x0 else -1
    ang = math.atan2(hy - my, hx - mx)
    fing = ''
    for da in (-0.7, 0, 0.7):
        a = ang + da
        fing += f'<path d="M{hx},{hy} l{4.2*math.cos(a):.2f},{4.2*math.sin(a):.2f}" stroke="{ink}" stroke-width="1.9" stroke-linecap="round"/>'
    return f'<path d="M{x0},{y0} Q{mx:.1f},{my:.1f} {hx},{hy}" stroke="{ink}" stroke-width="2.2" fill="none" stroke-linecap="round"/>' + fing


def _drop(body, face, arms='down', with_legs=True):
    e = FACE_ALIAS.get(face, face)
    fam = EMO_FAM[e]
    fill, line, ink, blush = FAM[fam]
    shape = BODY_PUDDLE if e == 'bored' else BODY_TILT if e in ('content', 'lonely') else BODY_D
    # poses from Renee's drawings
    pose = arms
    if arms in ('down', 'heart', 'hold'):
        pose = {'contemptuous': 'cross', 'interested': 'chin', 'ashamed': 'cheeks', 'grieving': 'wipe',
                'excited': 'up', 'tranquil': 'belly', 'confused': 'think', 'frustrated': 'none', 'awed': 'none',
                'bored': 'none', 'lonely': 'none', 'guilty': 'none', 'resentful': 'none', 'hateful': 'none'}.get(e, arms)
    back, front = '', ''
    if pose == 'cross':
        front = f'<path d="M-40,-24 Q-10,-6 24,-18 M40,-24 Q12,-6 -22,-16" stroke="{ink}" stroke-width="2.3" fill="none" stroke-linecap="round"/>'
    elif pose == 'chin':
        front = _arm(-20, -6, -9, -18, ink) + _arm(20, -6, 9, -18, ink)
    elif pose == 'cheeks':
        front = _arm(-22, -4, -24, -24, ink) + _arm(22, -4, 24, -24, ink)
    elif pose == 'wipe':
        back = _arm(-38, -30, -50, -12, ink)
        front = _arm(38, -26, 30, -38, ink)
    elif pose == 'belly':
        front = _arm(-40, -18, -26, -4, ink) + _arm(40, -18, 26, -4, ink)
    elif pose == 'think':
        back = _arm(-38, -30, -50, -12, ink)
        front = _arm(14, -6, -6, -26, ink)
    elif pose == 'none':
        pass
    else:
        for (hx, hy), sx in zip(ARMS2[pose], (-1, 1)):
            a = _arm(42 * sx, -40, hx, hy, ink)
            if abs(hx) < 20:
                front += a
            else:
                back += a
    extra = ''
    if e == 'excited':
        extra = f'<path d="M-46,-104 l-6,-8 M-38,-110 l-2,-10 M-54,-94 l-9,-3" stroke="{line}" stroke-width="2.6" stroke-linecap="round"/>'
    shadow = f'<ellipse cx="0" cy="1" rx="{46 if e=="bored" else 30}" ry="3.2" fill="#000" opacity=".08"/>'
    body_svg = (f'<g filter="url(#wc)"><path d="{shape}" fill="{fill}" stroke="{line}" stroke-width="3" stroke-linejoin="round"/>'
                f'<path d="{shape}" fill="url(#grain)" opacity=".5"/></g>')
    fy = -12 if e == 'bored' else -34
    face_svg = f'<g transform="translate(0,{fy}) scale({1.25 if e == "bored" else 1.3}) translate(0,{-fy})">{_face2(e, ink, line, blush)}</g>'
    return shadow + back + body_svg + face_svg + front + extra


def person(x, y, s=1.0, body=None, arms='down', face='calm', skin=None, hair=None, legs=None, flip=False):
    """A water-drop friend whose colour and face show an emotion; (x, y) is the ground point."""
    sc = f'scale({-s},{s})' if flip else f'scale({s})'
    return f'<g transform="translate({x},{y}) {sc}">{_drop(body, face, arms)}</g>'


def head_only(x, y, s=1.0, face='calm', skin=None, hair=None, body=None):
    """Close-up drop, centred near (x, y)."""
    return f'<g transform="translate({x},{y + 34*s}) scale({s*1.02})">{_drop(body, face, "down")}</g>'


def chips(x, y0, gap, words, color=C['ink'], size=11, fill=C['white']):
    """A vertical stack of chips centred on x."""
    return ''.join(chip(x, y0 + k * gap, w, fill, color, size) for k, w in enumerate(words))
