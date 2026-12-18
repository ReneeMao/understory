"""Emotion wheel data (from Renee's Wheel of Emotions handout) and SVG drawing."""
import math
from html import escape
from illus import C, svg, t, tint, person, cloud, chip, arrow, heart

WHEEL = [  # core, colour, [(middle, [outer, outer]), ...]  clockwise, Anger centred at 12 o'clock (Renee's Wheel of Emotions handout)
    ('Anger', '#E8747A', [('Hurt', ['Embarrassed', 'Devastated']), ('Threatened', ['Insecure', 'Jealous']), ('Hateful', ['Resentful', 'Violated']),
                          ('Mad', ['Furious', 'Enraged']), ('Aggressive', ['Provoked', 'Hostile']), ('Frustrated', ['Infuriated', 'Irritated']),
                          ('Distant', ['Withdrawn', 'Suspicious']), ('Critical', ['Sceptical', 'Sarcastic'])]),
    ('Disgust', '#9A82C8', [('Disapproval', ['Judgemental', 'Loathing']), ('Disappointed', ['Repugnant', 'Revolted']),
                            ('Awful', ['Revulsion', 'Detestable']), ('Avoidance', ['Aversion', 'Hesitant'])]),
    ('Sad', '#5A9AD6', [('Guilty', ['Remorseful', 'Ashamed']), ('Abandoned', ['Ignored', 'Victimised']), ('Despair', ['Powerless', 'Vulnerable']),
                        ('Depressed', ['Inferior', 'Empty']), ('Lonely', ['Abandoned', 'Isolated']), ('Bored', ['Apathetic', 'Indifferent'])]),
    ('Happy', '#EDB83C', [('Optimistic', ['Inspired', 'Open']), ('Intimate', ['Playful', 'Sensitive']), ('Peaceful', ['Hopeful', 'Loving']),
                          ('Powerful', ['Provocative', 'Courageous']), ('Accepted', ['Respected', 'Fulfilled']), ('Proud', ['Important', 'Confident']),
                          ('Interested', ['Amused', 'Inquisitive']), ('Joyful', ['Ecstatic', 'Liberated'])]),
    ('Surprise', '#3DB5CB', [('Excited', ['Energetic', 'Eager']), ('Amazed', ['Awe', 'Astonished']), ('Confused', ['Perplexed', 'Disillusioned']),
                             ('Startled', ['Dismayed', 'Shocked'])]),
    ('Fear', '#3E9E62', [('Scared', ['Terrified', 'Frightened']), ('Anxious', ['Overwhelmed', 'Worried']), ('Insecure', ['Inadequate', 'Inferior']),
                         ('Submissive', ['Worthless', 'Insignificant']), ('Rejected', ['Inadequate', 'Alienated']), ('Humiliated', ['Disrespected', 'Ridiculed'])]),
]
START = -len(WHEEL[0][2]) * 2 * 360 / sum(len(m) * 2 for _, _, m in WHEEL) / 2  # centre the first core at the top


R0, R1, R2, R3 = 0, 92, 190, 300


def _pt(r, a):
    a = math.radians(a - 90)
    return r * math.cos(a), r * math.sin(a)


def _sector(r_in, r_out, a0, a1):
    large = 1 if a1 - a0 > 180 else 0
    x0, y0 = _pt(r_out, a0); x1, y1 = _pt(r_out, a1)
    if r_in == 0:
        return f'M0,0 L{x0:.2f},{y0:.2f} A{r_out},{r_out} 0 {large} 1 {x1:.2f},{y1:.2f} Z'
    x2, y2 = _pt(r_in, a1); x3, y3 = _pt(r_in, a0)
    return (f'M{x0:.2f},{y0:.2f} A{r_out},{r_out} 0 {large} 1 {x1:.2f},{y1:.2f} '
            f'L{x2:.2f},{y2:.2f} A{r_in},{r_in} 0 {large} 0 {x3:.2f},{y3:.2f} Z')


def _label(r, a, text, size, weight=600, color='#fff', radial=True):
    """Text placed at radius r, angle a; radial text reads outward, flipped on the left so it is never upside down."""
    x, y = _pt(r, a)
    if radial:
        rot = a - 90
        if 180 < a % 360 < 360:
            rot += 180
    else:
        rot = a if a % 360 <= 90 or a % 360 >= 270 else a + 180
    return (f'<text x="{x:.2f}" y="{y:.2f}" transform="rotate({rot:.2f} {x:.2f} {y:.2f})" font-size="{size}" font-weight="{weight}" '
            f'fill="{color}" text-anchor="middle" dominant-baseline="central">{escape(text)}</text>')


def wheel_svg():
    total = sum(len(m) * 2 for _, _, mids in WHEEL for m in [mids])
    step = 360 / total
    a = START
    out = ['<svg class="wheel" viewBox="-310 -310 620 620" role="group" aria-label="Emotion wheel: choose a feeling" xmlns="http://www.w3.org/2000/svg">']
    for core, col, mids in WHEEL:
        n = len(mids) * 2
        ca0, ca1 = a, a + n * step
        out.append(f'<g class="core-group" data-core="{core}">')
        out.append(f'<path class="seg seg-core" d="{_sector(R0, R1, ca0, ca1)}" fill="{col}" data-path="{core}" tabindex="0" role="button" aria-label="{core}"/>')
        narrow = (ca1 - ca0) < 60
        out.append(_label(R1 * (0.6 if narrow else 0.62), (ca0 + ca1) / 2, core, 12.5 if narrow else 15, 700, '#fff', radial=narrow))
        for mid, outs in mids:
            ma0, ma1 = a, a + 2 * step
            out.append(f'<path class="seg seg-mid" d="{_sector(R1, R2, ma0, ma1)}" fill="{tint(col, .28)}" data-path="{core} › {mid}" tabindex="0" role="button" aria-label="{core}: {mid}"/>')
            out.append(_label((R1 + R2) / 2, (ma0 + ma1) / 2, mid, 12.5, 700))
            for o in outs:
                oa0, oa1 = a, a + step
                out.append(f'<path class="seg seg-out" d="{_sector(R2, R3, oa0, oa1)}" fill="{tint(col, .12)}" data-path="{core} › {mid} › {o}" tabindex="0" role="button" aria-label="{core}: {mid}: {o}"/>')
                out.append(_label((R2 + R3) / 2 + 4, (oa0 + oa1) / 2, o, 11.5, 600))
                a += step
        out.append('</g>')
    out.append('</svg>')
    return ''.join(out).replace('<text ', '<text pointer-events="none" ')


def mini_wheel(cx, cy, r, focus=None):
    """Small decorative wheel. focus: None, 'core' or 'outer' highlight."""
    out = ''
    a = START
    total = sum(len(m) * 2 for _, _, m in WHEEL)
    step = 360 / total
    for core, col, mids in WHEEL:
        n = len(mids) * 2
        for (r_in, r_out, k, key) in ((0, r * 0.32, 0, 'core'), (r * 0.32, r * 0.64, .28, 'mid'), (r * 0.64, r, .12, 'outer')):
            op = 1
            if focus == 'core' and key != 'core':
                op = .3
            if focus == 'outer' and key == 'core':
                op = .45
            d = _sector(r_in, r_out, a, a + n * step)
            out += f'<path d="{d}" fill="{tint(col, k)}" opacity="{op}" stroke="#fff" stroke-width="1.5"/>'
        a += n * step
    return f'<g transform="translate({cx},{cy})">{out}</g>'


def wheel_page(soft):
    from illus import person as P
    steps = [
        dict(title='Pause and notice', text='When something feels off, or strong, stop for a moment. Notice that a feeling is here, even if you can’t name it yet.',
             say='“Something’s going on inside me right now.”',
             art=svg(P(110, 190, 1.0, C['sea'], 'heart', 'flat') + cloud(236, 66, 120, 46, C['white'], tail=(140, 92), text='what am I\nfeeling?', size=12), 'A person pausing with a hand on their chest, wondering what they are feeling', soft)),
        dict(title='Start in the middle', text='Look at the six feelings in the centre: anger, disgust, sad, happy, surprise and fear. Which one is closest?',
             say='“Probably fear.”', art=svg(mini_wheel(160, 100, 80, 'core'), 'A small emotion wheel with the inner circle highlighted', soft)),
        dict(title='Move outwards to get precise', text='From that slice, move outwards. The middle ring and the outer ring give more exact words. Pick the one that fits best. It’s fine to stop at the middle ring.',
             say='“Fear… anxious… overwhelmed. Yes, overwhelmed.”',
             art=svg(mini_wheel(130, 100, 80, 'outer') + arrow(150, 96, 206, 64, C['ink'], 3) + chip(250, 56, 'overwhelmed', C['white'], C['deep'], 12), 'A small emotion wheel with an arrow pointing out to the word overwhelmed', soft)),
        dict(title='Name it kindly', text='Say it to yourself, without judging it. Naming a feeling helps you step back from it a little, so it’s easier to handle.',
             say='“I’m noticing I feel overwhelmed.”',
             art=svg(P(96, 190, 0.95, C['sea'], 'wave', 'calm') + f'<rect x="150" y="62" width="150" height="58" rx="16" fill="#fff"/>' + f'<polygon points="150,88 136,94 150,100" fill="#fff"/>'
                     + t(225, 88, 'I’m noticing I feel', 12, C['deep'], 700) + t(225, 106, 'overwhelmed', 14, C['clay'], 800), 'A person saying “I’m noticing I feel overwhelmed”', soft)),
        dict(title='Notice if there’s more than one', text='Feelings often come in mixtures. You might feel excited and anxious, or hurt and angry. You can name each one you find.',
             say='“Excited… and a bit anxious too.”',
             art=svg(chip(110, 80, 'excited', '#3DB5CB', '#fff', 14) + t(160, 86, '+', 22, C['ink'], 800) + chip(214, 80, 'anxious', '#3E9E62', '#fff', 14)
                     + P(160, 192, 0.7, C['moss'], 'open', 'big'), 'Two feeling words, excited and anxious, above a person with open arms', soft)),
        dict(title='Ask what it’s telling you', text='Each feeling carries information. What does it say matters to you? What might help right now? Then choose your next small step, using the other skills on this site.',
             say='“Overwhelmed tells me I care about doing this well. I’ll break it into smaller steps.”',
             art=svg(chip(80, 100, 'overwhelmed', C['white'], C['deep'], 12) + arrow(130, 100, 170, 100, C['ink'], 3) + heart(204, 100, 1.4, C['clay']) + arrow(232, 100, 260, 100, C['ink'], 3)
                     + t(290, 92, 'small', 11, C['forest'], 800) + t(290, 108, 'step', 11, C['forest'], 800), 'A feeling word leading to a heart, then to a small step', soft)),
    ]
    extra = f'''
  <section class="wrap wheel-sec" id="wheel" aria-labelledby="wheel-h">
    <div class="section-head">
      <h2 id="wheel-h">Try the wheel</h2>
      <p class="muted">Tap or click any slice. Start in the centre and move outwards. Your choice shows below the wheel.</p>
    </div>
    <div class="wheel-wrap card-soft">
      {wheel_svg()}
      <div class="wheel-out" aria-live="polite">
        <p class="wheel-path">Nothing chosen yet</p>
        <p class="wheel-say">I’m noticing I feel <b>…</b></p>
        <button type="button" class="btn btn-ghost" data-wheel-clear>Clear</button>
      </div>
    </div>
  </section>'''
    return steps, extra
