from illus import C
PDARK = '#2E3D45'
PBELLY = '#FFFDF7'
PORANGE = '#F0A24A'


def _face(face, ex=5.5, ey=-105, r=1.9, s=1.0):
    ink = C['ink']
    if face == 'closed':
        eyes = (f'<path d="M{-ex-3*s},{ey} Q{-ex},{ey+2.5*s} {-ex+3*s},{ey} M{ex-3*s},{ey} Q{ex},{ey+2.5*s} {ex+3*s},{ey}" '
                f'stroke="{ink}" stroke-width="{1.8*s}" fill="none" stroke-linecap="round"/>')
    else:
        eyes = (f'<circle cx="{-ex}" cy="{ey}" r="{r}" fill="{ink}"/><circle cx="{ex}" cy="{ey}" r="{r}" fill="{ink}"/>'
                f'<circle cx="{-ex+0.7*s}" cy="{ey-0.8*s}" r="{0.6*s}" fill="#fff"/><circle cx="{ex+0.7*s}" cy="{ey-0.8*s}" r="{0.6*s}" fill="#fff"/>')
    extra = ''
    if face == 'worried':
        extra = (f'<path d="M{-ex-3.5*s},{ey-5*s} L{-ex+2.5*s},{ey-7*s} M{ex+3.5*s},{ey-5*s} L{ex-2.5*s},{ey-7*s}" stroke="{ink}" '
                 f'stroke-width="{1.6*s}" stroke-linecap="round"/>')
    elif face in ('calm', 'big', 'closed'):
        extra = (f'<ellipse cx="{-ex-4*s}" cy="{ey+5*s}" rx="{3*s}" ry="{1.8*s}" fill="#F2A7A0" opacity=".7"/>'
                 f'<ellipse cx="{ex+4*s}" cy="{ey+5*s}" rx="{3*s}" ry="{1.8*s}" fill="#F2A7A0" opacity=".7"/>')
    return eyes + extra


def person(x, y, s=1.0, body=C['moss'], arms='down', face='calm', skin=None, hair=None, legs=None, flip=False):
    """A friendly penguin; (x, y) is between the feet. `body` colours the scarf."""
    A = {
        'down': [(-22, -78, -30, -46), (22, -78, 30, -46)],
        'up': [(-22, -84, -38, -118), (22, -84, 38, -118)],
        'open': [(-22, -80, -48, -68), (22, -80, 48, -68)],
        'heart': [(-22, -80, -6, -64), (22, -80, 6, -64)],
        'point': [(-22, -78, -30, -46), (22, -80, 50, -90)],
        'wave': [(-22, -78, -30, -46), (22, -84, 40, -114)],
        'hips': [(-22, -80, -32, -58), (22, -80, 32, -58)],
        'reach': [(-22, -78, -30, -46), (22, -80, 52, -74)],
        'hold': [(-22, -80, -10, -58), (22, -80, 10, -58)],
        'stop': [(-22, -78, -30, -46), (22, -80, 46, -102)],
    }[arms]
    sc = f'scale({-s},{s})' if flip else f'scale({s})'
    flips = ''.join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{PDARK}" stroke-width="11" stroke-linecap="round"/>' for a, b, c, d in A)
    mouth = {'big': f'<path d="M-3,-93 Q0,-90 3,-93" stroke="{C["ink"]}" stroke-width="1.4" fill="none"/>'}.get(face, '')
    return (f'<g transform="translate({x},{y}) {sc}">'
            f'<ellipse cx="-10" cy="-1" rx="10" ry="4.5" fill="{PORANGE}"/><ellipse cx="10" cy="-1" rx="10" ry="4.5" fill="{PORANGE}"/>'
            f'{flips}'
            f'<ellipse cx="0" cy="-58" rx="27" ry="55" fill="{PDARK}"/>'
            f'<circle cx="0" cy="-104" r="21" fill="{PDARK}"/>'
            f'<ellipse cx="0" cy="-50" rx="19" ry="42" fill="{PBELLY}"/>'
            f'<path d="M-15,-104 Q-15,-118 -3,-113 L0,-110 L3,-113 Q15,-118 15,-104 Q15,-92 0,-90 Q-15,-92 -15,-104 Z" fill="{PBELLY}"/>'
            f'{_face(face)}'
            f'<path d="M-4.5,-99 L4.5,-99 L0,-93 Z" fill="{PORANGE}"/>{mouth}'
            f'<path d="M-21,-87 Q0,-79 21,-87 L21,-80 Q0,-72 -21,-80 Z" fill="{body}"/>'
            f'<path d="M10,-80 L16,-64 L8,-62 L5,-78 Z" fill="{body}"/>'
            f'</g>')


def head_only(x, y, s=1.0, face='calm', skin=None, hair=None, body=C['moss']):
    """Penguin bust; (x, y) is the chin line. `body` colours the scarf."""
    ink = C['ink']
    if face == 'closed':
        eyes = (f'<path d="M-14,-14 Q-9,-10 -4,-14 M4,-14 Q9,-10 14,-14" stroke="{ink}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
    else:
        eyes = (f'<circle cx="-9" cy="-14" r="3" fill="{ink}"/><circle cx="9" cy="-14" r="3" fill="{ink}"/>'
                f'<circle cx="-8" cy="-15.2" r="1" fill="#fff"/><circle cx="10" cy="-15.2" r="1" fill="#fff"/>')
    extra = ''
    if face == 'worried':
        extra = f'<path d="M-15,-22 L-5,-25 M15,-22 L5,-25" stroke="{ink}" stroke-width="2.2" stroke-linecap="round"/>'
    elif face in ('calm', 'closed'):
        extra = (f'<ellipse cx="-16" cy="-5" rx="4.5" ry="2.6" fill="#F2A7A0" opacity=".7"/>'
                 f'<ellipse cx="16" cy="-5" rx="4.5" ry="2.6" fill="#F2A7A0" opacity=".7"/>')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-42,60 Q-44,14 0,12 Q44,14 42,60 Z" fill="{PDARK}"/>'
            f'<path d="M-24,60 Q-24,22 0,22 Q24,22 24,60 Z" fill="{PBELLY}"/>'
            f'<circle cx="0" cy="-12" r="30" fill="{PDARK}"/>'
            f'<path d="M-22,-12 Q-22,-32 -5,-25 L0,-21 L5,-25 Q22,-32 22,-12 Q22,6 0,9 Q-22,6 -22,-12 Z" fill="{PBELLY}"/>'
            f'{eyes}{extra}<path d="M-6,-5 L6,-5 L0,3 Z" fill="{PORANGE}"/>'
            f'<path d="M-32,14 Q0,26 32,14 L32,24 Q0,36 -32,24 Z" fill="{body}"/>'
            f'<path d="M14,26 L22,46 L12,48 L8,28 Z" fill="{body}"/>'
            f'</g>')
