"""Belly (diaphragmatic) breathing page, from a Healthline article on breathing exercises, in plain words."""
from illus import *
from skills import SKILLS, TAGS
from widgets import section

S, A = '#E2EEF0', '#4A8C9A'
CREDIT = 'Based on “Breathing Exercises for Severe Asthma” (Healthline, medically reviewed by Avi Varma, MD, updated April 2025). Wording adapted for this site.'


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
    title='Belly Breathing', short='Breathe low and slow from your diaphragm to settle your body.',
    tagline='When we’re stressed, we tend to breathe fast and high in the chest. Breathing slowly from your belly, with a longer out-breath, tells your body it’s safe to settle.',
    time='3 to 5 minutes', best='Stress, anxiety, feeling tense or short of breath, winding down for sleep',
    hero=svg(belly(110, 188, 0.92, True) + f'<circle cx="236" cy="96" r="44" fill="{A}" opacity=".18"/><circle cx="236" cy="96" r="28" fill="{A}" opacity=".35"/>'
             + t(236, 101, 'in… out…', 13, C['ink'], 800),
             'A calm water drop with hands on its chest and belly, next to a soft breathing circle', S),
    what='Your diaphragm is the dome-shaped muscle under your lungs. Belly breathing (also called diaphragmatic breathing) uses it fully, so your belly rises as you breathe in and your chest stays fairly still. With practice it can strengthen the diaphragm, help you breathe more deeply, and calm your nervous system. Breathing in through your nose also warms and moistens the air. It’s a helpful extra, not a replacement for any medical treatment you need.',
    when=['You notice fast, shallow breathing in your chest', 'You feel anxious, tense or on edge', 'You want to wind down before sleep', 'Your doctor has suggested breathing exercises alongside your treatment'],
    steps=[
        dict(title='Get comfortable', text='Lie on your back with your knees bent and a pillow under them, or sit up tall in a chair with your feet on the floor.',
             art=svg(f'<rect x="40" y="150" width="240" height="16" rx="8" fill="{C["sand"]}"/>' + f'<ellipse cx="226" cy="140" rx="34" ry="12" fill="#FFFFFF"/>' + person(120, 150, 0.6, None, 'heart', 'tranquil') + t(160, 56, 'lie down or sit tall', 13, A, 800),
                     'A relaxed water drop resting, with a pillow, under the words lie down or sit tall', S)),
        dict(title='One hand on your chest, one on your belly', text='Place one hand flat on your upper chest and the other on your stomach, just below your ribs. Your hands will show you where the breath is going.',
             art=svg(belly(160, 190, 1.0, False) + chip(66, 48, 'chest hand: still', '#FFFFFF', A, 11) + chip(244, 176, 'belly hand: moves', '#FFFFFF', A, 11),
                     'A water drop with hands on chest and belly, labelled chest still and belly moves', S)),
        dict(title='Breathe in slowly through your nose', text='Let the air gently push your belly out against your hand. The hand on your chest should stay fairly still. No need to force it.',
             say='In… two… three… four.',
             art=svg(belly(110, 190, 0.92, True) + arrow(240, 150, 240, 70, A, 4) + t(240, 172, 'belly rises', 13, A, 800), 'A water drop with a softly rising belly and an upward arrow', S)),
        dict(title='Breathe out slowly through pursed lips', text='Purse your lips as if you were about to whistle and let the air out slowly. Your belly sinks back in. Try to make the out-breath a little longer than the in-breath.',
             say='Out… two… three… four… five… six.',
             art=svg(belly(110, 190, 0.92, False) + arrow(240, 70, 240, 150, A, 4) + t(240, 172, 'belly falls', 13, A, 800) + ''.join(f'<path d="M{150+k*12},{120-k*4} q6,-4 12,0" stroke="{A}" stroke-width="2" fill="none" opacity="{1-k*0.25:.2f}"/>' for k in range(3)),
                     'A water drop breathing out gently with a downward arrow', S)),
        dict(title='Keep your body soft', text='Let your shoulders drop and your jaw loosen. If your mind wanders, notice where it went and come back to the feel of your belly rising and falling.',
             art=svg(person(110, 190, 0.92, None, 'down', 'tranquil') + chips(240, 60, 40, ['soft shoulders', 'loose jaw', 'slow breath'], A, 12), 'A relaxed water drop with soft shoulders, loose jaw, slow breath', S)),
        dict(title='Practise little and often', text='A few minutes once or twice a day builds the habit, so it’s easier to reach for when you’re stressed. Over time, aim to breathe in and out without your chest moving much.',
             art=svg(calendar(110, 50, 100, 90, (1, 2), A) + check(250, 96, 2.0, A), 'A calendar and a tick for daily practice', S)),
        dict(title='Try pursed-lip breathing on the go', text='Out and about, or a bit short of breath? Breathe in through your nose with your mouth closed, purse your lips, then breathe out slowly to a count of four.',
             art=svg(person(110, 190, 0.9, None, 'hold', 'content') + chip(236, 70, 'in through nose', '#FFFFFF', A, 12) + chip(236, 120, 'out through lips: 4', '#FFFFFF', A, 12), 'A water drop with in through nose and out through lips', S)),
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
