"""Comfort, Stretch and Panic zones page, with an interactive 'my zones' map."""
from illus import *
from skills import SKILLS, TAGS

SOFT = '#E6F0E4'
ZC = {'comfort': '#8FBF8A', 'stretch': '#F2C46A', 'panic': '#E8847E'}


def rings(cx, cy, r, hi=None, labels=True):
    out = ''
    for k, f, name in (('panic', 1.0, 'panic'), ('stretch', 0.68, 'stretch'), ('comfort', 0.36, 'comfort')):
        op = 1 if hi in (None, k) else .35
        out += f'<circle cx="{cx}" cy="{cy}" r="{r*f:.1f}" fill="{ZC[k]}" opacity="{op}" stroke="#FFFFFF" stroke-width="3"/>'
    if labels:
        out += t(cx, cy + 4, 'comfort', 11, '#24452A', 800) + t(cx, cy - r * 0.52 + 4, 'stretch', 11, '#6A4A12', 800) + t(cx, cy - r * 0.84 + 4, 'panic', 11, '#5A1C18', 800)
    return out


extra = f'''
  <section class="wrap zones-sec" id="zones" aria-labelledby="zones-h">
    <div class="section-head">
      <h2 id="zones-h">Map your zones</h2>
      <p class="muted">Tap a zone to see the signs and what helps. Then add things from your own life and place them in a zone. Your map stays on this device.</p>
    </div>
    <div class="zones card-soft" data-zones>
      <div class="zones-body">
        <svg class="zones-svg" viewBox="-160 -160 320 320" role="group" aria-label="Three zones: comfort in the middle, stretch around it, panic on the outside">
          <circle class="zr" data-z="panic" r="150" fill="{ZC['panic']}" tabindex="0" role="button" aria-label="Panic zone"/>
          <circle class="zr" data-z="stretch" r="102" fill="{ZC['stretch']}" tabindex="0" role="button" aria-label="Stretch zone"/>
          <circle class="zr" data-z="comfort" r="54" fill="{ZC['comfort']}" tabindex="0" role="button" aria-label="Comfort zone"/>
          <text y="5" class="zl" fill="#24452A">Comfort</text>
          <text y="-73" class="zl" fill="#6A4A12">Stretch</text>
          <text y="-121" class="zl" fill="#5A1C18">Panic</text>
        </svg>
        <div class="zones-info" aria-live="polite">
          <p class="zi-name"></p><p class="zi-feel"></p>
          <p class="zi-h">Signs you might be here</p><ul class="zi-signs"></ul>
          <p class="zi-h">What helps</p><p class="zi-help"></p>
        </div>
      </div>
      <form class="zones-add" data-zadd>
        <label>Something in my life <input type="text" maxlength="40" placeholder="e.g. speaking up in meetings"></label>
        <span class="zones-pick">
          <button type="submit" class="zp" data-to="comfort">Comfort</button>
          <button type="submit" class="zp" data-to="stretch">Stretch</button>
          <button type="submit" class="zp" data-to="panic">Panic</button>
        </span>
      </form>
      <div class="zones-lists">
        <div data-list="comfort"><h4>Comfort</h4><ul></ul></div>
        <div data-list="stretch"><h4>Stretch</h4><ul></ul></div>
        <div data-list="panic"><h4>Panic</h4><ul></ul></div>
      </div>
    </div>
  </section>'''

entry = dict(
    slug='comfort-stretch-panic', group='feel', accent='#C98A2E', soft='#FBF1DA',
    title='Comfort, Stretch and Panic Zones', short='Grow by stepping into your stretch zone, without tipping into panic.',
    tagline='Picture three circles. In the middle is your comfort zone, around it your stretch zone, and on the outside your panic zone. Growth happens in the stretch zone: a little uncomfortable, but still manageable.',
    time='10 minutes to map, then use it any time', best='Anxiety, avoidance, trying new things, feeling stuck or overwhelmed',
    hero=svg(rings(214, 100, 84, None, False) + person(214, 162, 0.36, None, 'up', 'excited') + person(76, 186, 0.8, None, 'point', 'interested')
             + t(214, 34, 'panic', 10, '#5A1C18', 800) + t(214, 54, 'stretch', 10, '#6A4A12', 800),
             'Three circles for the comfort, stretch and panic zones, with a water drop stepping into the stretch zone', '#FBF1DA'),
    what='The comfort zone feels safe and familiar, which is great for rest but doesn’t help us grow. The stretch zone feels new and a bit uncomfortable, and that’s where we learn and build confidence. The panic zone is too much at once: stress takes over and it’s hard to think or learn. The aim isn’t to live in the stretch zone all the time. It’s to step into it on purpose, in doable steps, and to come back to comfort to rest. Over time, what was a stretch becomes comfortable, and your comfort zone grows.',
    when=['You avoid things that feel scary or new', 'You want to grow but keep jumping in too deep', 'Something feels overwhelming and you want to break it down', 'You’re planning exposure or brave steps in therapy'],
    steps=[
        dict(title='Know your three zones', text='Comfort: familiar, easy, safe. Stretch: new, a bit wobbly, but you can still think and choose. Panic: too much, your body is in alarm mode and it’s hard to think.',
             art=svg(rings(160, 104, 86), 'Three circles labelled comfort, stretch and panic', '#FBF1DA')),
        dict(title='Find your sweet spot', text='A little pressure helps us focus and do our best. Too little and we get bored and flat; too much and we freeze, fight or want to run. The stretch zone is the middle of that curve. Where your sweet spot sits depends on your skills, how anxious you tend to feel, and how hard the task is, so it’s different for everyone and can change from day to day.',
             say='“A bit of nerves means I’m in the right place.”',
             art=svg(f'<path d="M30,170 L290,170" stroke="{C["ink"]}" stroke-width="2" opacity=".4"/>'
                     + f'<path d="M40,160 Q160,-10 280,160" stroke="#C98A2E" stroke-width="5" fill="none" stroke-linecap="round"/>'
                     + f'<rect x="40" y="176" width="70" height="14" rx="7" fill="{ZC["comfort"]}"/><rect x="125" y="176" width="70" height="14" rx="7" fill="{ZC["stretch"]}"/><rect x="210" y="176" width="70" height="14" rx="7" fill="{ZC["panic"]}"/>'
                     + t(98, 132, 'bored', 10, '#24452A', 800) + t(160, 66, 'best', 11, '#6A4A12', 800) + t(222, 132, 'overwhelmed', 10, '#5A1C18', 800)
                     + f'<circle cx="160" cy="76" r="6" fill="#C98A2E"/>' + t(30, 20, 'how well I do', 10, C['grey'], 700, 'start') + t(290, 166, 'pressure →', 10, C['grey'], 700, 'end'),
                     'A curve rising from bored, peaking at best in the stretch zone, and falling to overwhelmed', '#FBF1DA')),
        dict(title='Notice where you are', text='Check in with your body and mind. Calm and a little bored? Comfort. Nervous but focused? Stretch. Racing heart, can’t think, want to run? Panic.',
             say='“I’m nervous, but I can still think. I’m in my stretch zone.”',
             art=svg(person(70, 184, 0.62, None, 'down', 'content') + person(160, 184, 0.62, None, 'down', 'excited') + person(250, 184, 0.62, None, 'down', 'frustrated')
                     + chip(70, 46, 'comfort', ZC['comfort'], '#24452A') + chip(160, 46, 'stretch', ZC['stretch'], '#6A4A12') + chip(250, 46, 'panic', ZC['panic'], '#5A1C18'),
                     'Three water drops: content in comfort, excited in stretch, frustrated in panic', '#FBF1DA')),
        dict(title='Map things from your life', text='Use the map below. Add things you do or want to do, and place each one in a zone. The same thing can sit in different zones for different people, and on different days.',
             art=svg(rings(110, 104, 76, None, False) + chip(236, 62, 'cooking: comfort', C['white'], '#24452A', 11) + chip(236, 100, 'new class: stretch', C['white'], '#6A4A12', 11) + chip(236, 138, 'big party: panic', C['white'], '#5A1C18', 11),
                     'Three circles with example activities placed in each zone', '#FBF1DA')),
        dict(title='Choose a stretch step', text='Pick something just outside your comfort zone, and choose it yourself. Stretching works best when it’s your decision; when someone else pushes us before we’re ready, we tend to slide into panic. If a goal sits in the panic zone, break it into smaller goals until the first step lands in stretch.',
             say='“A big party is panic. Having coffee with one friend is a stretch.”',
             art=svg(stairs(60, 170, 5, 30, 18, '#F2C46A') + person(110, 132, 0.5, None, 'down', 'excited') + flag(226, 80, '#E8847E') + t(240, 186, 'one step at a time', 11, '#6A4A12', 800),
                     'A water drop on a small staircase towards a flag', '#FBF1DA')),
        dict(title='Make room for the wobble', text='Stretch feels uncomfortable. That’s normal, not a sign to stop. Mistakes and wobbles are part of learning. Breathe, drop anchor, name the feeling, and remind yourself why this step matters to you.',
             say='“Here’s nervousness. I can make room for it. This matters to me.”',
             art=svg(person(110, 184, 0.9, None, 'heart', 'anxious') + heart(220, 90, 1.4, '#C98A2E') + t(220, 140, 'why it matters', 12, '#6A4A12', 800),
                     'An anxious water drop holding their heart, with a heart labelled why it matters', '#FBF1DA')),
        dict(title='If you tip into panic, step back', text='Panic isn’t failure. It just means the step was too big for today. Ground yourself, come back towards comfort, and try a smaller step next time.',
             art=svg(rings(110, 104, 76, 'comfort', False) + arrow(170, 40, 130, 90, '#5A1C18', 3) + anchor(240, 100, 1.1, '#C98A2E'),
                     'An arrow from the panic ring back to the comfort centre, with an anchor', '#FBF1DA')),
        dict(title='Rest in comfort to refill', text='You can’t stretch all the time. The comfort zone is where you recover and fill your cup: a walk, a swim, a book, time with people who feel easy. Before a big stretch, plan some comfort too. Pushing at the edge of panic without rest leads to exhaustion and burnout.',
             say='“Big day tomorrow, so tonight is a comfort night.”',
             art=svg(f'<circle cx="160" cy="104" r="70" fill="{ZC["comfort"]}"/>' + person(160, 150, 0.6, None, 'heart', 'tranquil') + f'<rect x="214" y="138" width="28" height="22" rx="5" fill="#FFFFFF"/><path d="M242,144 q8,0 8,6 q0,6 -8,6" stroke="#FFFFFF" stroke-width="3" fill="none"/>'
                     + t(160, 186, 'fill your cup', 12, '#24452A', 800), 'A calm water drop resting in the comfort circle with a warm cup', '#FBF1DA')),
        dict(title='Watch your comfort zone grow', text='Each time you practise in the stretch zone, things that were hard become easier. Notice it and celebrate it. It works the other way too: if we avoid things for a long time, the comfort zone can shrink, and things that used to feel easy start to feel scary. That’s why small, regular stretches help.',
             art=svg(f'<circle cx="100" cy="104" r="28" fill="{ZC["comfort"]}"/>' + arrow(140, 104, 176, 104, C['ink'], 3) + f'<circle cx="236" cy="104" r="52" fill="{ZC["comfort"]}"/>'
                     + person(236, 138, 0.42, None, 'down', 'joyful') + t(100, 160, 'before', 12, '#24452A', 800) + t(236, 176, 'after practice', 12, '#24452A', 800),
                     'A small comfort circle growing into a bigger one after practice', '#FBF1DA')),
    ],
    together='We’ll map your zones together, pick one stretch step that matters to you, and plan how to handle the wobble. If something sits in panic, we’ll break it into smaller steps.',
    home=['Notice which zone you’re in a few times a day', 'Take one small stretch step this week', 'Rest in your comfort zone on purpose, too', 'Move things on your map as they get easier'],
    extra=extra + '<p class="love-credit wrap">Also drawing on the Comfort, Stretch and Panic model (Karl Rohnke) and the Yerkes–Dodson curve, as discussed by Ute Limacher-Riebold, <i>Why comfort zone and stretching zone can be (almost) one</i>. Wording adapted for this site.</p>',
)

if not any(s['slug'] == 'comfort-stretch-panic' for s in SKILLS):
    idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == 'worry-stream') + 1
    entry['tags'] = ['Emotions', 'Body', 'Values']
    TAGS['comfort-stretch-panic'] = entry['tags']
    SKILLS.insert(idx, entry)
