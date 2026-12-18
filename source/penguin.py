"""Soft baby-penguin characters (v3, styled after Renee's reference):
round grey body, dark head cap, white face, tiny dot eyes, pink blush, small beak,
thin dark outline and a scarf (colour varies by page)."""
import math
from illus import C
GREY = '#CFD0D4'
GREY2 = '#DEDFE2'
CAP = '#2B2C31'
FACE = '#FFFFFF'
LINE = '#2B2C31'
FEET = '#4A3B34'
BLUSH = '#F4B6BC'
INK = '#22242A'
LW = 2.6  # outline width
EYE_STYLE = 'dot'


def _eyes(face, ex, ey, r):
    if face == 'closed':
        return (f'<path d="M{-ex-r*1.3},{ey} Q{-ex},{ey+r*1.2} {-ex+r*1.3},{ey} M{ex-r*1.3},{ey} Q{ex},{ey+r*1.2} {ex+r*1.3},{ey}" '
                f'stroke="{INK}" stroke-width="{r*0.75:.2f}" fill="none" stroke-linecap="round"/>')
    out = f'<circle cx="{-ex}" cy="{ey}" r="{r}" fill="{INK}"/><circle cx="{ex}" cy="{ey}" r="{r}" fill="{INK}"/>'
    if face == 'worried':
        out += (f'<path d="M{-ex-r*1.6},{ey-r*2.4} L{-ex+r*1.2},{ey-r*3.2} M{ex+r*1.6},{ey-r*2.4} L{ex-r*1.2},{ey-r*3.2}" '
                f'stroke="{INK}" stroke-width="{r*0.6:.2f}" stroke-linecap="round"/>')
    return out


def _flipper(ax, ay, dx, dy, L=22, w=7, outline=True):
    n = math.hypot(dx, dy) or 1
    ux, uy = dx / n, dy / n
    cx, cy = ax + ux * L / 2, ay + uy * L / 2
    ang = math.degrees(math.atan2(uy, ux))
    st = f' stroke="{LINE}" stroke-width="{LW}"' if outline else ''
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{L/2+4}" ry="{w}" transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})" fill="{GREY}"{st}/>'


def _scarf(y, half, body, tail_dir=1, s=1.0):
    """Neck band at height y with two little tails blowing to one side."""
    band = (f'<path d="M{-half},{y-4} Q0,{y+6} {half},{y-4} L{half-1},{y+5} Q0,{y+15} {-half+1},{y+5} Z" '
            f'fill="{body}" stroke="{LINE}" stroke-width="{LW}" stroke-linejoin="round"/>')
    tx = tail_dir * (half - 4)
    tails = (f'<path d="M{tx},{y+2} q{tail_dir*14},{-6} {tail_dir*24},{-3} q{-tail_dir*4},{5} {tail_dir*1},{9} '
             f'q{-tail_dir*12},{-2} {-tail_dir*25},{4} Z" fill="{body}" stroke="{LINE}" stroke-width="{LW}" stroke-linejoin="round"/>')
    return tails + band


def person(x, y, s=1.0, body=C['sea'], arms='down', face='calm', skin=None, hair=None, legs=None, flip=False):
    """A soft baby penguin; (x, y) is between the feet. `body` colours the scarf."""
    D = {
        'down': [(-0.55, 1), (0.55, 1)], 'up': [(-0.45, -1), (0.45, -1)], 'open': [(-1, 0.3), (1, 0.3)],
        'heart': [(0.9, 0.55), (-0.9, 0.55)], 'point': [(-0.55, 1), (1, -0.3)], 'wave': [(-0.55, 1), (0.45, -1)],
        'hips': [(-0.6, 0.8), (0.6, 0.8)], 'reach': [(-0.55, 1), (1, 0.05)], 'hold': [(0.65, 0.85), (-0.65, 0.85)],
        'stop': [(-0.55, 1), (0.7, -1)],
    }[arms]
    sc = f'scale({-s},{s})' if flip else f'scale({s})'
    front = arms in ('heart', 'hold')
    fl_back = '' if front else _flipper(-29, -46, *D[0]) + _flipper(29, -46, *D[1])
    fl_front = (_flipper(-22, -46, *D[0]) + _flipper(22, -46, *D[1])) if front else ''
    beak = (f'<path d="M-4,-68 Q0,-65 4,-68 Q2,-62 0,-62 Q-2,-62 -4,-68 Z" fill="{CAP}"/>')
    if face == 'big':
        beak += f'<path d="M-3,-61 Q0,-57 3,-61" stroke="{INK}" stroke-width="1.4" fill="none" stroke-linecap="round"/>'
    return (f'<g transform="translate({x},{y}) {sc}">'
            f'<ellipse cx="-13" cy="-3" rx="9" ry="5" fill="{FEET}"/><ellipse cx="13" cy="-3" rx="9" ry="5" fill="{FEET}"/>'
            f'{fl_back}'
            f'<ellipse cx="0" cy="-34" rx="37" ry="33" fill="{GREY}" stroke="{LINE}" stroke-width="{LW}"/>'
            f'<ellipse cx="0" cy="-28" rx="25" ry="22" fill="{GREY2}"/>'
            f'<ellipse cx="0" cy="-79" rx="37" ry="33" fill="{CAP}" stroke="{LINE}" stroke-width="{LW}"/>'
            f'<ellipse cx="0" cy="-70" rx="32" ry="22.5" fill="{FACE}"/>'
            f'<ellipse cx="-19" cy="-65" rx="5.5" ry="3.4" fill="{BLUSH}"/><ellipse cx="19" cy="-65" rx="5.5" ry="3.4" fill="{BLUSH}"/>'
            + _eyes(face, 10, -74, 2.8) + beak
            + _scarf(-49, 30, body, 1)
            + fl_front +
            f'</g>')


def head_only(x, y, s=1.0, face='calm', skin=None, hair=None, body=C['sea']):
    """Baby penguin bust; (x, y) is the chin line. `body` colours the scarf."""
    beak = f'<path d="M-5,4 Q0,8 5,4 Q2.5,11 0,11 Q-2.5,11 -5,4 Z" fill="{CAP}"/>'
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-44,62 Q-46,20 0,18 Q46,20 44,62 Z" fill="{GREY}" stroke="{LINE}" stroke-width="{LW}"/>'
            f'<ellipse cx="0" cy="-10" rx="42" ry="37" fill="{CAP}" stroke="{LINE}" stroke-width="{LW}"/>'
            f'<ellipse cx="0" cy="1" rx="37" ry="25" fill="{FACE}"/>'
            f'<ellipse cx="-20" cy="6" rx="6.5" ry="4" fill="{BLUSH}"/><ellipse cx="20" cy="6" rx="6.5" ry="4" fill="{BLUSH}"/>'
            + _eyes(face, 12, -4, 3.2) + beak
            + _scarf(26, 32, body, 1) +
            f'</g>')
