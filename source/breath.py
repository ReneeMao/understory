"""Belly (diaphragmatic) breathing page, from a Healthline article on breathing exercises, in plain words."""
from illus import *
from skills import SKILLS, TAGS
from widgets import section

S, A = '#E2EEF0', '#4A8C9A'
CREDIT = 'Based on “Breathing Exercises for Severe Asthma” (Healthline, medically reviewed by Avi Varma, MD, updated April 2025), with diaphragmatic breathing guidance from Johns Hopkins All Children’s Hospital (Pain Management). Wording adapted for this site.'

INH, EXH = '#3FA7B5', '#E2735E'


def legend(x=24, y=22):
    return (f'<rect x="{x}" y="{y}" width="14" height="14" rx="4" fill="{INH}"/>' + t(x + 20, y + 12, 'inhale', 11, C['ink'], 800, 'start')
            + f'<rect x="{x}" y="{y+20}" width="14" height="14" rx="4" fill="{EXH}"/>' + t(x + 20, y + 32, 'exhale', 11, C['ink'], 800, 'start'))


def breath_arcs(x1, x2, y, inhale=True, exhale=True):
    """Two arcs over a face: teal coming in, coral going out."""
    out = ''
    if inhale:
        out += curve_arrow(f'M{x2},{y} Q{(x1+x2)/2},{y-46} {x1+8},{y-4}', (x1 + 8, y - 4), 150, INH)
    if exhale:
        out += curve_arrow(f'M{x1+18},{y+10} Q{(x1+x2)/2},{y-24} {x2-10},{y+6}', (x2 - 10, y + 6), 20, EXH)
    return out


def lying(x, y, s, face='tranquil'):
    """A water drop lying on its back on a mat, with a pillow under its knees."""
    return (f'<rect x="{x-110*s}" y="{y}" width="{240*s}" height="{14*s}" rx="{7*s}" fill="{C["deep"]}" opacity=".55"/>'
            + f'<g transform="rotate(-90 {x} {y})">' + person(x, y, s, None, 'heart', face) + '</g>')


def belly(x, y, s, inflate):
    """Drop with hands on chest and belly; inflate shows a soft belly glow."""
    glow = f'<ellipse cx="{x}" cy="{y-26*s}" rx="{(30 if inflate else 20)*s}" ry="{(16 if inflate else 10)*s}" fill="{A}" opacity=".22"/>'
    return person(x, y, s, None, 'heart', 'tranquil')


pacer = section('pacer', 'Breathe along', 'Press start and follow the circle: in through your nose as it grows, slowly out through pursed lips as it shrinks. Stop any time.',
                f'''<div class="breathe card-soft" data-breathe>
      <div class="br-stage"><div class="br-circle"></div><p class="br-cue" aria-live="polite">Ready when you are</p></div>
      <div class="br-side">
        <label class="br-opt">Pace
          <select data-pace>
            <option value="4,6" selected>In 4, out 6 (gentle)</option>
            <option value="3,4">In 3, out 4 (shorter)</option>
            <option value="4,8">In 4, out 8 (longer out-breath)</option>
          </select>
        </label>
        <button type="button" class="btn" data-br-toggle>Start</button>
        <p class="br-count"><b>0</b> breaths</p>
        <p class="muted br-tip">Three to five minutes is a good practice. If you feel dizzy, stop and breathe normally.</p>
      </div>
    </div>''', CREDIT)

safety = '''
  <section class="wrap helplines" aria-labelledby="help-h-breath">
    <div class="help-card">
      <div class="help-urgent">
        <h2 id="help-h-breath">Breathing exercises don’t replace medical care</h2>
        <p>If you have asthma or another lung or heart condition, check with your doctor before you start, and keep using your prescribed treatment. During an asthma attack, use your reliever inhaler and follow your asthma action plan.</p>
        <p class="help-note">Call <a href="tel:911"><b>911</b></a> if you can’t catch your breath, your lips or fingertips look blue or grey, or your reliever isn’t helping.</p>
      </div>
      <div class="help-lines">
        <h3>Go gently</h3>
        <ul>
          <li><b>Stop if you feel dizzy</b><span>Go back to normal breathing for a minute.</span></li>
          <li><b>Little and often</b><span>A few minutes, once or twice a day, works better than one long session.</span></li>
          <li><b>Ask for a teacher</b><span>A respiratory therapist or physiotherapist can coach you, especially if you have asthma.</span></li>
        </ul>
      </div>
    </div>
  </section>'''

entry = dict(
    slug='belly-breathing', group='found', accent=A, soft=S,
    title='Belly Breathing and Other Breathing Exercises', short='Six ways to breathe more slowly and easily, starting with your diaphragm.',
    tagline='When we’re stressed, we tend to breathe fast and high in the chest. Breathing slowly from your belly, with a longer out-breath, tells your body it’s safe to settle.',
    time='3 to 10 minutes', best='Stress, anxiety, pain, feeling tense or short of breath, asthma (alongside your treatment), winding down for sleep',
    hero=svg(belly(110, 188, 0.92, True) + f'<circle cx="236" cy="96" r="44" fill="{A}" opacity=".18"/><circle cx="236" cy="96" r="28" fill="{A}" opacity=".35"/>'
             + t(236, 101, 'in… out…', 13, C['ink'], 800),
             'A calm water drop with hands on its chest and belly, next to a soft breathing circle', S),
    what='Your diaphragm is the dome-shaped muscle under your lungs. Belly breathing (also called diaphragmatic breathing) uses it fully, so your belly rises as you breathe in and your chest stays fairly still. With practice it can strengthen the diaphragm, help you breathe more deeply, and calm your nervous system. Breathing in through your nose also warms and moistens the air. It’s a helpful extra, not a replacement for any medical treatment you need.',
    when=['You notice fast, shallow breathing in your chest', 'You feel anxious, tense or on edge', 'You want to wind down before sleep', 'Your doctor has suggested breathing exercises alongside your treatment'],
    steps=[
        dict(title='1. Belly breathing: get comfortable', text='Lie on your back with your knees bent and a pillow under them, or sit up tall in a chair with your feet flat on the floor.',
             art=svg(lying(96, 150, 0.6) + f'<ellipse cx="150" cy="142" rx="20" ry="8" fill="#FFFFFF"/>' + t(160, 100, 'or', 13, C['grey'], 800)
                     + f'<rect x="206" y="110" width="12" height="80" rx="4" fill="{C["sand"]}"/><rect x="206" y="150" width="74" height="12" rx="4" fill="{C["sand"]}"/><rect x="270" y="150" width="8" height="40" rx="3" fill="{C["sand"]}"/>'
                     + person(244, 150, 0.5, None, 'heart', 'tranquil') + t(96, 186, 'lie down', 12, A, 800) + t(244, 40, 'sit up tall', 12, A, 800),
                     'A water drop lying on a mat, or sitting tall in a chair', S)),
        dict(title='Hands on your chest and belly', text='Place one hand flat on your upper chest and the other on your stomach, just below your ribs. Your hands show you where the breath is going.',
             art=svg(belly(160, 190, 1.0, False) + chip(66, 48, 'chest hand: still', '#FFFFFF', A, 11) + chip(244, 176, 'belly hand: moves', '#FFFFFF', A, 11),
                     'A water drop with hands on chest and belly, labelled chest still and belly moves', S)),
        dict(title='Breathe in slowly through your nose', text='Let the air gently push your belly out against your hand. The hand on your chest stays fairly still. No need to force it.',
             say='In… two… three… four.',
             art=svg(legend() + belly(150, 190, 0.92, True) + breath_arcs(150, 290, 110, True, False) + t(240, 172, 'belly rises', 13, INH, 800), 'A water drop breathing in, with a teal arrow coming in', S)),
        dict(title='Breathe out slowly through pursed lips', text='Purse your lips as if you’re about to whistle and let the air out slowly. Your belly sinks back in. Make the out-breath a little longer than the in-breath.',
             say='Out… two… three… four… five… six.',
             art=svg(legend() + belly(150, 190, 0.92, False) + breath_arcs(150, 290, 110, False, True) + t(240, 172, 'belly falls', 13, EXH, 800), 'A water drop breathing out, with a coral arrow going out', S)),
        dict(title='Practise little and often', text='A few minutes, once or twice a day, builds the habit so it’s easier to reach for when you’re stressed or in pain. Over time, aim to breathe without your chest moving much.',
             art=svg(calendar(110, 50, 100, 90, (1, 2), A) + check(250, 96, 2.0, A), 'A calendar and a tick for daily practice', S)),
        dict(title='2. Nasal breathing', text='Breathe in and out through your nose when you can. Your nose warms and moistens the air before it reaches your lungs, which can be gentler on sensitive airways. Mouth breathing may be linked with worse asthma symptoms.',
             art=svg(legend() + person(120, 190, 0.92, None, 'down', 'tranquil') + breath_arcs(120, 270, 120) + chip(236, 178, 'nose in, nose out', '#FFFFFF', A, 12), 'A calm water drop breathing in and out through the nose', S)),
        dict(title='3. The Papworth method', text='This combines slow belly breathing with relaxation. Get comfortable, one hand on your belly and one on your chest. Breathe in slowly through your nose so your belly rises. Breathe out through your mouth so it falls, making the out-breath longer than the in-breath. Keep your body soft. Learning to handle stress this way can ease breathing symptoms.',
             art=svg(legend() + belly(110, 190, 0.9, False) + f'<rect x="196" y="70" width="40" height="16" rx="8" fill="{INH}"/><rect x="196" y="100" width="80" height="16" rx="8" fill="{EXH}"/>' + t(216, 62, 'in', 11, INH, 800) + t(236, 134, 'longer out', 11, EXH, 800),
                     'A relaxed water drop with a short in-breath bar and a longer out-breath bar', S)),
        dict(title='4. Buteyko breathing', text='This teaches you to breathe more slowly and gently, because fast over-breathing can make breathlessness worse. Breathe normally for a few minutes. After a gentle out-breath, pinch your nose and pause only until you feel the first mild urge to breathe. Then breathe in gently through your nose and breathe normally for at least 10 seconds. Repeat a few times. Never push past the urge. Skip this one if you’re pregnant, or have heart or lung concerns or panic attacks, unless your doctor says it’s okay.',
             art=svg(person(110, 190, 0.9, None, 'hold', 'content') + chips(236, 54, 36, ['breathe normally', 'gentle pause', 'first urge: breathe', 'rest 10 seconds'], A, 11), 'A calm water drop with the Buteyko steps: breathe normally, gentle pause, first urge breathe, rest', S)),
        dict(title='5. Pursed-lip breathing', text='Great when you’re short of breath or need to calm down on the go. Breathe in slowly through your nose with your mouth closed. Purse your lips as if to whistle. Breathe out gently through your lips to a count of four.',
             say='In through the nose… out through the lips: one, two, three, four.',
             art=svg(legend() + person(120, 190, 0.92, None, 'hold', 'content') + breath_arcs(120, 270, 120) + ''.join(f'<circle cx="{200+k*22}" cy="176" r="8" fill="{EXH}" opacity="{0.4+k*0.15:.2f}"/>' for k in range(4)),
                     'A water drop breathing out through pursed lips to a count of four', S)),
        dict(title='6. Yoga breathing', text='Yoga pairs gentle movement with slow, controlled breathing. A few small studies suggest this kind of breathing may help asthma symptoms and lung function. A beginner or chair yoga class is a good place to start.',
             art=svg(person(110, 190, 0.9, None, 'up', 'tranquil') + person(230, 190, 0.8, None, 'open', 'joyful') + f'<rect x="40" y="190" width="250" height="6" rx="3" fill="{A}" opacity=".5"/>',
                     'Two water drops stretching on a yoga mat', S)),
        dict(title='Find what works for you', text='Some of these help more than others, and everyone is different. Talk with your doctor about which are best for you, and ask about a respiratory therapist or physiotherapist who can teach you. Use the breathe-along circle below to practise.',
             art=svg(person(100, 190, 0.86, None, 'point', 'joyful') + chips(236, 34, 27, ['belly', 'nasal', 'Papworth', 'Buteyko', 'pursed lip', 'yoga'], A, 11), 'A water drop pointing to the six breathing exercises', S)),
    ],
    together='We’ll practise belly breathing together, find a pace that feels comfortable for you, and link it to the moments in your day when it would help most.',
    home=['Practise for 3 minutes once or twice a day', 'Use the breathe-along circle below', 'Try it before sleep or before a stressful moment', 'Check with your doctor if you have asthma or a lung condition'],
    extra=pacer + safety,
)

if not any(s['slug'] == entry['slug'] for s in SKILLS):
    idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == 'muscle-mindfulness') + 1
    entry['tags'] = ['Body', 'Mindfulness']
    TAGS[entry['slug']] = entry['tags']
    SKILLS.insert(idx, entry)
