"""Expressive Arts pages, written for clients from Renee's Expressive Arts Therapy notes
(Cathy Malchiodi's Trauma-Informed Expressive Arts foundation course, the Somatic Expressive Arts
toolbox series, Rhythmic Attunement, and Julie Collura's Creative Parts Work). Wording is our own."""
import json
from html import escape
from illus import *
from skills import SKILLS, TAGS, G, TAG_ORDER, APPROACH
from widgets import section, pick, writer

TAG = 'Expressive Arts'
G['arts'] = ('Creative expression', 'Drawing, colour, rhythm and movement to feel, settle and heal, from Expressive Arts Therapy')
CREDIT = 'Ideas from trauma-informed expressive arts therapy, including the work of Dr. Cathy Malchiodi. There’s no right or wrong way to make art here.'

PAGES = []


def page(**k):
    k.setdefault('group', 'arts')
    PAGES.append(k)


IN_CHARGE = ('You’re in charge', 'You choose the materials and how far to go. You can say “stop” or “not today” at any time. There’s no right way, and nobody will judge or interpret your art.')


def paper(x, y, w, h, rot=0):
    return f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})">' + card(x, y, w, h, '#FFFFFF', 8) + '</g>'


def pencil(x, y, rot=-35, col=C['clay']):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="0" y="-6" width="62" height="12" rx="3" fill="{col}"/>'
            f'<path d="M62,-6 L78,0 L62,6 Z" fill="{C["sand"]}"/><path d="M73,-2 L78,0 L73,2 Z" fill="{C["ink"]}"/></g>')


def scribble(x, y, col, s=1):
    return (f'<path transform="translate({x},{y}) scale({s})" d="M0,20 C10,-10 30,40 40,10 S60,-10 70,25 S95,30 100,0" fill="none" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')


def outline(x, y, s=1, fills=None, stroke='#7A8F8A'):
    """A small gingerbread body outline for illustrations. fills: dict region -> colour."""
    f = fills or {}
    g = lambda r: f.get(r, '#FFFFFF')
    return (f'<g transform="translate({x},{y}) scale({s})" stroke="{stroke}" stroke-width="2.5" stroke-linejoin="round">'
            f'<circle cx="0" cy="-118" r="18" fill="{g("head")}"/>'
            f'<rect x="-24" y="-98" width="48" height="44" rx="14" fill="{g("chest")}"/>'
            f'<rect x="-22" y="-56" width="44" height="34" rx="12" fill="{g("belly")}"/>'
            f'<rect x="-44" y="-96" width="16" height="62" rx="8" fill="{g("arms")}" transform="rotate(12 -36 -96)"/>'
            f'<rect x="28" y="-96" width="16" height="62" rx="8" fill="{g("arms")}" transform="rotate(-12 36 -96)"/>'
            f'<rect x="-20" y="-22" width="18" height="60" rx="8" fill="{g("legs")}"/><rect x="2" y="-22" width="18" height="60" rx="8" fill="{g("legs")}"/>'
            '</g>')


# ───────────────────────── interactive blocks
FEELS = [('Happy', '#9CCB8E'), ('Worried', '#B49AD6'), ('Angry', '#E5806E'), ('Sad', '#86ACD9'), ('Surprised', '#F3AE72'), ('Calm', '#78C6C2')]
REGIONS = [
    ('head', 'head', '<circle cx="110" cy="46" r="32"/>'),
    ('throat', 'throat', '<rect x="96" y="78" width="28" height="18" rx="6"/>'),
    ('shoulders', 'shoulders', '<path d="M48,112 Q52,96 72,96 L148,96 Q168,96 172,112 L172,122 L48,122 Z"/>'),
    ('chest', 'chest and heart', '<rect x="64" y="122" width="92" height="62" rx="10"/>'),
    ('belly', 'stomach', '<rect x="66" y="184" width="88" height="60" rx="18"/>'),
    ('left arm', 'left arm', '<rect x="26" y="122" width="34" height="112" rx="17"/>'),
    ('right arm', 'right arm', '<rect x="160" y="122" width="34" height="112" rx="17"/>'),
    ('left hand', 'left hand', '<circle cx="43" cy="252" r="17"/>'),
    ('right hand', 'right hand', '<circle cx="177" cy="252" r="17"/>'),
    ('left leg', 'left leg', '<rect x="68" y="248" width="38" height="112" rx="18"/>'),
    ('right leg', 'right leg', '<rect x="114" y="248" width="38" height="112" rx="18"/>'),
    ('left foot', 'left foot', '<ellipse cx="84" cy="372" rx="24" ry="12"/>'),
    ('right foot', 'right foot', '<ellipse cx="136" cy="372" rx="24" ry="12"/>'),
]


def bodymap(bid):
    shapes = ''
    for key, label, shp in REGIONS:
        shapes += shp.replace('/>', f' data-region="{key}" fill="#FFFFFF" tabindex="0" role="button" aria-label="Colour the {label}"/>', 1)
    sw = ''.join(f'<li><button type="button" data-feel="{n}" data-col="{c}" aria-pressed="false"><i style="background:{c}"></i>{n}</button></li>' for n, c in FEELS)
    sw += '<li><button type="button" data-feel="own" data-col="#E9CB62" aria-pressed="false"><i style="background:#E9CB62"></i><input type="text" maxlength="24" placeholder="My own feeling" aria-label="Name your own feeling"></button></li>'
    sw += '<li><button type="button" data-feel="erase" data-col="#FFFFFF" aria-pressed="false"><i style="background:#fff;border:2px dashed #bbb"></i>Rub out</button></li>'
    return f'''<div class="bodymap card-soft" data-bodymap="{bid}">
      <div class="bm-figure"><svg viewBox="0 0 220 392" role="group" aria-label="A body outline you can colour in">{shapes}</svg></div>
      <div class="bm-side">
        <h3>1. Pick a feeling colour</h3>
        <ul class="bm-swatches">{sw}</ul>
        <h3>2. Tap where you feel it</h3>
        <p class="bm-hint">Tap a part of the body to colour it. Tap again with another colour to change it.</p>
        <h3>My body map</h3>
        <ul class="bm-legend" data-empty="Nothing coloured yet."></ul>
        <button type="button" class="btn btn-ghost" data-bm-clear>Start again</button>
        <button type="button" class="btn btn-ghost" data-print>Print</button>
      </div>
    </div>'''


DOODLE_PROMPTS = ['Fill a corner with tiny circles', 'Draw waves, one under another', 'Make a spiral, slowly, from the middle out', 'Zigzags, then fill the gaps with dots',
                  'Draw a line that never lifts off the page', 'Draw how you feel as a shape, not a picture', 'Repeat one simple pattern until the box is full', 'Draw your breath going in and out']


def doodle(did):
    cols = ['#3E7C8C', '#E5806E', '#9CCB8E', '#B49AD6', '#F3AE72', '#24302A']
    btns = ''.join(f'<button type="button" class="dd-col" data-col="{c}" style="background:{c}" aria-pressed="{"true" if i == 0 else "false"}" aria-label="Colour {i + 1}"></button>' for i, c in enumerate(cols))
    return f'''<div class="doodle card-soft" data-doodle="{did}" data-prompts="{escape(json.dumps(DOODLE_PROMPTS))}">
      <p class="dd-prompt" aria-live="polite">Draw anything. Or tap “Give me an idea”.</p>
      <canvas width="900" height="600" aria-label="Doodle pad: draw with your finger or mouse"></canvas>
      <div class="dd-tools">{btns}
        <label>Size <input type="range" min="2" max="30" value="8" data-size></label>
        <button type="button" class="btn btn-ghost" data-dd-prompt>Give me an idea</button>
        <button type="button" class="btn btn-ghost" data-dd-clear>Clear</button>
        <button type="button" class="btn btn-ghost" data-dd-save>Save picture</button>
      </div>
      <p class="muted" style="margin-top:12px">Your doodle isn’t saved anywhere unless you tap “Save picture”.</p>
    </div>'''


def pulse():
    return '''<div class="pulse card-soft" data-pulse>
      <div class="pl-stage"><div class="pl-dot" aria-hidden="true"></div><p class="pl-bpm"><b>–</b> beats a minute</p></div>
      <div>
        <label>Start at <select data-pl-start><option value="100">100 (very wound up)</option><option value="90" selected>90 (on edge)</option><option value="80">80 (a bit tense)</option></select></label>
        <label><input type="checkbox" data-pl-sound> Soft sound</label>
        <p class="pl-cue muted" aria-live="polite">Pick a starting speed close to how your body feels now. Over three minutes the beat slows to 60.</p>
        <button type="button" class="btn" data-pl-toggle>Start</button>
      </div>
    </div>'''


# ───────────────────────── 1. Express it to address it
S, A = '#F4ECE4', '#B4684C'
HURT = [
    ('looks', 'What my hurt or worry looks like', 'Describe your drawing, or what you’d draw', 'e.g. a tangled grey knot'),
    ('size', 'How big is it right now? (tiny, small, medium, big, huge)', '', 'e.g. big'),
    ('says', 'If it could talk, it would say…', '', 'e.g. “Don’t let anyone see you struggle”'),
    ('reply', 'If it could listen, I would tell it…', '', 'e.g. “I hear you. I’m safe enough right now.”'),
    ('later', 'How big is it after drawing? Or next week?', '', 'e.g. medium, a bit looser'),
]
page(
    slug='drawing-the-hurt', accent=A, soft=S, tags=[TAG, 'Emotions'],
    title='Drawing the Hurt', short='When words are hard, let a drawing show what you feel.',
    tagline='Sometimes we can’t “name it to tame it”. But we can express it to address it. Putting a worry or hurt on paper makes it something you can look at, rather than something you’re stuck inside.',
    time='10 to 20 minutes', best='Feelings that are hard to put into words, worries that feel shapeless',
    hero=svg(person(92, 186, 0.84, None, 'hold', 'tranquil') + paper(162, 36, 132, 120, 4) + scribble(178, 76, '#8A97A6', 1.1) + pencil(168, 170, -30),
             'A calm water drop with a drawing of a scribbled worry and a pencil', S),
    what='Big feelings often live in the body and the senses, not in neat sentences. Drawing, colour and shape let you show what you feel without having to explain it. You get a little distance from it, you can see its size, and you can even talk to it. You don’t need to be good at art. Scribbles count.',
    when=['A worry or hurt feels big and blurry', 'You don’t know how to explain what you feel', 'Talking about it feels like too much right now'],
    steps=[
        dict(title=IN_CHARGE[0], text=IN_CHARGE[1],
             art=svg(person(110, 186, 0.9, None, 'stop', 'content') + chips(236, 66, 38, ['your choice', 'stop any time', 'no right way'], A, 12), 'A water drop holding up a hand: your choice, stop any time, no right way', S)),
        dict(title='Pick your materials', text='Pencils, crayons, pens, paint, clay, or a drawing app. Notice which ones feel nice to you, and skip any that don’t.',
             art=svg(pencil(60, 130, -60, C['clay']) + pencil(100, 140, -70, '#78C6C2') + pencil(140, 140, -80, '#B49AD6') + f'<ellipse cx="236" cy="126" rx="44" ry="26" fill="#D9B79C"/>' + t(236, 176, 'clay, paint, pencils…', 12, A, 800),
                     'Coloured pencils and a lump of clay', S)),
        dict(title='Draw what it looks like', text='Let your hand show what the hurt or worry looks like. A shape, a colour, a scribble, a creature. It doesn’t have to look like anything real.',
             art=svg(paper(70, 30, 180, 140, -2) + scribble(108, 80, '#8A97A6', 1.0) + f'<circle cx="190" cy="120" r="16" fill="none" stroke="{A}" stroke-width="4"/>', 'A sheet with a grey scribble and a circle', S)),
        dict(title='How big is it?', text='Draw it again as a box: tiny, small, medium, big or huge. Or point to the size that fits. You can check again later and see if it changes.',
             art=svg(''.join(f'<rect x="{x}" y="{150 - sz}" width="{sz}" height="{sz}" rx="6" fill="#FFFFFF" stroke="{A}" stroke-width="3" opacity="{0.5 + i * 0.12:.2f}"/>' for i, (x, sz) in enumerate([(30, 16), (60, 28), (104, 44), (164, 64), (244, 84)][:4]))
                     + f'<rect x="240" y="66" width="72" height="84" rx="6" fill="{A}" opacity=".35"/>' + t(160, 180, 'tiny → huge', 12, A, 800), 'Boxes from tiny to huge', S)),
        dict(title='If it could talk', text='Look at your drawing. If it could talk, what would it say? Write the words beside it, or say them out loud.',
             art=svg(paper(40, 60, 110, 100, -3) + scribble(56, 96, '#8A97A6', 0.8) + cloud(236, 70, 140, 54, '#FFFFFF', None, 'don’t let them see', 11), 'A worry drawing with a speech bubble', S)),
        dict(title='If it could listen', text='Now, what would you like to say to it? Maybe “I see you”, “you’ve been heavy”, or “you can rest now”.',
             say='“I see you. You don’t have to shout.”',
             art=svg(person(100, 186, 0.86, None, 'open', 'loving') + paper(186, 80, 100, 88, 3) + scribble(196, 112, '#8A97A6', 0.75) + heart(160, 54, 0.7, A), 'A caring drop talking to its drawing', S)),
        dict(title='Look at it like a kind witness', text='Notice what you see, without judging or analysing it. What colours, lines and shapes are there? What do you feel as you look at it?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'tranquil') + eye(176, 60, 1.0) + paper(200, 66, 92, 92, 2) + scribble(208, 100, '#8A97A6', 0.7), 'A drop looking kindly at its art', S)),
        dict(title='Come back to now', text='Put the drawing aside, or fold it away if you like. Feel your feet, look around the room, take a slow breath.',
             art=svg(person(110, 186, 0.9, None, 'down', 'content') + ground(192, A) + chip(236, 80, 'feet on the floor', '#FFFFFF', A, 12), 'A drop standing on the ground', S)),
    ],
    together='We can draw together in session. I’ll be curious with you about your art, but I won’t tell you what it “means”. You’re the expert on your own pictures.',
    home=['Draw your worry in a few minutes when it shows up', 'Check its size before and after', 'Bring any drawings you’d like to share, only if you want to'],
    extra=section('hurt', 'My notes about my drawing', 'This stays on this device.', writer('hurt', HURT), CREDIT),
)

# ───────────────────────── 2. Colour your feelings
S, A = '#EAF0EC', '#4E7C6B'
page(
    slug='colour-your-feelings', accent=A, soft=S, tags=[TAG, 'Emotions', 'Body'],
    title='Colour Your Feelings', short='Choose a colour for each feeling and show where it lives in your body.',
    tagline='Feelings aren’t just in our heads. Worry might sit in your stomach, anger in your hands, sadness in your chest. Colouring a body map helps you notice and name them.',
    time='5 to 10 minutes', best='Getting to know your feelings, or showing them when words are hard',
    hero=svg(outline(110, 152, 0.95, {'head': '#B49AD6', 'chest': '#86ACD9', 'belly': '#B49AD6', 'arms': '#E5806E'}) + chips(236, 50, 36, ['worried', 'sad', 'angry', 'calm?'], A, 12),
             'A body outline coloured in with feelings', S),
    what='Every feeling has a body side: a tight throat, a heavy chest, buzzing hands, butterflies in the stomach. Noticing where feelings sit is called interoception, your inner sense of “how do I feel?”. A body map turns that into colours you can see, and it helps you spot early signs of a feeling and what helps.',
    when=['You feel “off” and aren’t sure what the feeling is', 'You’d like to notice feelings sooner', 'To show me what you feel without needing words'],
    steps=[
        dict(title='Name a few feelings', text='Think of the feelings you’ve had today or this week. If naming them is hard, the Emotion Wheel page can help.',
             art=svg(person(100, 186, 0.86, None, 'point', 'content') + chips(236, 56, 36, ['worried', 'tired', 'a bit happy', 'annoyed'], A, 12), 'A drop pointing to feeling words', S)),
        dict(title='Pick a colour for each', text='Choose whatever colour feels right. There are no rules. Anger doesn’t have to be red.',
             art=svg(''.join(f'<circle cx="{60 + i * 50}" cy="92" r="20" fill="{c}"/>' + t(60 + i * 50, 134, n.lower(), 11, A, 800) for i, (n, c) in enumerate(FEELS[:5])), 'Five colour dots with feelings', S)),
        dict(title='Scan your body', text='Close your eyes or soften your gaze. Slowly move your attention from your head to your feet. Where do you notice tension, heat, heaviness, fluttering or calm?',
             art=svg(outline(110, 152, 0.95) + arrow(176, 40, 176, 170, A, 3, 8) + t(232, 104, 'head to toe', 12, A, 800), 'A body outline with an arrow from head to toe', S)),
        dict(title='Colour where you feel it', text='Use your colours to show where each feeling lives. Use the body map below, or draw your own outline on paper. Lines, dots and shapes are welcome too.',
             art=svg(outline(110, 152, 0.95, {'chest': '#B49AD6', 'belly': '#B49AD6', 'head': '#86ACD9'}) + pencil(180, 140, -40, '#B49AD6'), 'A body outline being coloured', S)),
        dict(title='Notice what it tells you', text='Look at your map. Which feeling takes up the most room? Is anything surprising? Where in your body feels okay, or even good?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'content') + outline(236, 152, 0.8, {'chest': '#86ACD9', 'legs': '#78C6C2'}), 'A drop looking at its body map', S)),
        dict(title='Show what calm feels like', text='Now add a colour for calm or ease. Where in your body could you feel even a little of it? You can also show calm with a gesture, a movement or a shape.',
             art=svg(person(110, 186, 0.9, None, 'open', 'tranquil') + outline(236, 152, 0.8, {'chest': '#78C6C2', 'belly': '#78C6C2', 'head': '#78C6C2'}), 'A calm drop with a body map coloured teal', S)),
    ],
    together='We can colour body maps together and look at them over time, noticing what changes and what helps.',
    home=['Do a quick body map once a day for a week', 'Notice the first place a feeling shows up', 'Try one thing that helps that part of your body'],
    extra=section('map', 'My body map', 'Choose a colour, then tap the body. Your map stays on this device.', bodymap('feelings'), CREDIT),
)

# ───────────────────────── 3. A peaceful place through your senses
S, A = '#E6EFF0', '#3F7F86'
SENSES = [
    ('See', [('Soft light or a sunset', ''), ('Trees, plants or the sea', ''), ('A photo of someone or somewhere I love', '')]),
    ('Hear', [('Rain, waves or birds', ''), ('A favourite song', ''), ('A kind voice', '')]),
    ('Touch', [('A soft blanket or jumper', ''), ('Warm water or a warm mug', ''), ('A smooth stone in my hand', '')]),
    ('Smell and taste', [('Fresh coffee or tea', ''), ('A candle, flowers or clean washing', ''), ('A comforting food', '')]),
    ('Move', [('Gentle rocking or swaying', ''), ('A slow walk', ''), ('Stretching like a cat', '')]),
]
page(
    slug='peaceful-place', accent=A, soft=S, tags=[TAG, 'Mindfulness', 'Body'],
    title='A Peaceful Place, Through Your Senses', short='Build a feeling of calm with sights, sounds, textures and memories that soothe you.',
    tagline='Peace is something we feel in the body, not just picture in the mind. Here you gather the sensations that help you feel “all fine”, so you can find your way back to them.',
    time='5 to 15 minutes', best='Winding down, after a hard moment, or building calm you can return to',
    hero=svg(waves(150, '#9CC9CE', 6, 40, 0.8) + f'<circle cx="250" cy="56" r="22" fill="{C["sun"]}" opacity=".8"/>' + person(110, 140, 0.8, None, 'heart', 'tranquil'),
             'A calm water drop by gentle waves with a soft sun', S),
    what='Some people are asked to imagine a “safe place”, and for many that doesn’t feel safe at all. So we keep it gentle. You can think of a peaceful or “all fine” moment, a comforting person or memory, or even just one pleasant sensation. Then you let your senses fill it in and notice how your body responds.',
    when=['Winding down at night', 'After something stressful', 'To build up calm memories you can come back to'],
    steps=[
        dict(title=IN_CHARGE[0], text='If imagining something brings up hard feelings, stop, open your eyes and look around the room. You can use a real object or a photo instead.',
             art=svg(person(110, 186, 0.9, None, 'stop', 'content') + chip(236, 80, 'stop any time', '#FFFFFF', A, 13), 'A drop holding up a hand', S)),
        dict(title='Choose a peaceful moment', text='It doesn’t have to be perfect. A cosy afternoon, a walk, a kind conversation, a pet curled up next to you. Something that felt “all fine”, even briefly.',
             art=svg(person(100, 186, 0.86, None, 'hold', 'loving') + cloud(228, 74, 140, 70, '#FFFFFF', None, '', 12) + f'<circle cx="208" cy="78" r="10" fill="{C["sun"]}"/>' + tree(250, 98, 0.5), 'A drop remembering a sunny moment', S)),
        dict(title='What can you see?', text='Notice colours, light and shapes. Let the picture fill in slowly.',
             art=svg(eye(160, 90, 1.8) + t(160, 160, 'colours, light, shapes', 12, A, 800), 'A big eye', S)),
        dict(title='What can you hear, smell and feel?', text='Maybe waves, birdsong, or a voice. Maybe tea or fresh air. Maybe warm sun or a soft blanket.',
             art=svg(ear(90, 90, 1.4) + chips(220, 56, 38, ['birdsong', 'warm tea', 'soft blanket'], A, 12), 'An ear with sensory words', S)),
        dict(title='Notice your body', text='How does your breathing change? Where do you feel easier, warmer, softer? Stay with that for a few breaths.',
             art=svg(outline(110, 152, 0.95, {'chest': '#9CC9CE', 'belly': '#9CC9CE'}) + chip(236, 86, 'softer breath', '#FFFFFF', A, 12), 'A body outline with a calm chest and belly', S)),
        dict(title='Or care for something else', text='If calm for yourself is hard to imagine, make a cosy spot for something small: a toy, a pebble, a plant. What would help it feel safe and comfortable?',
             art=svg(f'<ellipse cx="160" cy="150" rx="80" ry="22" fill="#E8D7BE"/><ellipse cx="160" cy="140" rx="64" ry="18" fill="#F3E6CF"/>' + person(160, 146, 0.5, None, 'heart', 'tranquil') + heart(244, 70, 0.7, A),
                     'A tiny drop resting in a cosy nest', S)),
        dict(title='Make a reminder', text='Draw it, find a photo, or collect a small object that brings the feeling back. A shell, a scent, a playlist.',
             art=svg(paper(70, 40, 100, 110, -4) + f'<circle cx="120" cy="80" r="14" fill="{C["sun"]}"/>' + f'<path d="M 84 116 q 9 -8 18 0 t 18 0 t 18 0 t 18 0" fill="none" stroke="#7FB8BE" stroke-width="4" stroke-linecap="round"/>' + f'<ellipse cx="236" cy="124" rx="34" ry="22" fill="#E7D7C6"/>', 'A drawing of a peaceful scene and a shell', S)),
    ],
    together='We can build your peaceful place together and practise returning to it, slowly, so it becomes easier to reach.',
    home=['Spend two minutes with your peaceful place each day', 'Tick the sensations that soothe you', 'Keep a small reminder with you'],
    extra=section('senses', 'What soothes my senses', 'Tick what helps and add your own. This stays on this device.', pick('senses', SENSES, 'My calming senses', 'Tick what soothes you.', 'Add my own', 'e.g. my cat purring'), CREDIT),
)

# ───────────────────────── 4. Doodle to settle
S, A = '#F1ECF4', '#7B5E96'
page(
    slug='doodle-to-settle', accent=A, soft=S, tags=[TAG, 'Mindfulness', 'ADHD'],
    title='Doodle to Settle', short='Repetitive lines and patterns that calm your body and help you focus.',
    tagline='Doodling isn’t wasting time. Repeating simple lines and patterns can soothe the nervous system, keep you present, and even help you remember what you hear.',
    time='2 to 15 minutes', best='Restlessness, racing thoughts, long meetings or lectures, winding down',
    hero=svg(paper(60, 30, 200, 140, -2) + ''.join(f'<circle cx="{100 + i * 24}" cy="70" r="7" fill="none" stroke="{A}" stroke-width="3"/>' for i in range(6))
             + f'<path d="M 90 110 q 15 -18 30 0 t 30 0 t 30 0 t 30 0 t 30 0" fill="none" stroke="{C["clay"]}" stroke-width="4" stroke-linecap="round"/>' + pencil(196, 168, -30, A),
             'A page of circles and waves with a pencil', S),
    what='Doodling is simple, unplanned mark-making. When you do it slowly and on purpose, with repeated lines, dots and shapes, it becomes a kind of mindfulness. It gives restless energy somewhere to go, helps your mind stay in the moment instead of wandering, and lets you feel differently, not just think differently. One study found that people who doodled while listening remembered almost a third more.',
    when=['Your mind is racing or your body is restless', 'You need to focus while listening', 'You want something calming that doesn’t need words'],
    steps=[
        dict(title='Grab anything to draw with', text='A pen and the corner of a page is enough. Or use the doodle pad below.',
             art=svg(pencil(100, 130, -30, A) + paper(170, 50, 110, 100, 4), 'A pencil and paper', S)),
        dict(title='Start with one simple mark', text='A dot, a line, a small circle. Then repeat it. And again.',
             art=svg(''.join(f'<circle cx="{70 + i * 30}" cy="100" r="9" fill="none" stroke="{A}" stroke-width="3.5"/>' for i in range(7)), 'A row of repeated circles', S)),
        dict(title='Let a pattern grow', text='Fill a box with waves, zigzags, spirals or tiny shapes. Add shading or dots in the gaps. There’s nothing to get right.',
             art=svg(card(70, 40, 180, 120, '#FFFFFF', 12) + ''.join(f'<path d="M 82 {66 + r * 22} q 10 -12 20 0 t 20 0 t 20 0 t 20 0 t 20 0 t 20 0 t 20 0 t 20 0" fill="none" stroke="{A if r % 2 else C["clay"]}" stroke-width="3" stroke-linecap="round"/>' for r in range(4)),
                     'A box filled with wave patterns', S)),
        dict(title='Slow your hand down', text='Draw a little slower than feels normal. Notice the feel of the pen, the sound it makes, the line appearing.',
             art=svg(person(100, 186, 0.86, None, 'hold', 'tranquil') + f'<path d="M 180 120 C 200 60 250 60 260 110 S 220 150 210 120" fill="none" stroke="{A}" stroke-width="4" stroke-linecap="round"/>', 'A calm drop drawing a slow spiral', S)),
        dict(title='Match your breath', text='Try drawing a line up as you breathe in, and down as you breathe out. Mountains for breaths.',
             art=svg(f'<path d="M 40 140 L 80 70 L 120 140 L 160 70 L 200 140 L 240 70 L 280 140" fill="none" stroke="{A}" stroke-width="4" stroke-linejoin="round"/>' + t(80, 54, 'in', 12, A, 800) + t(120, 166, 'out', 12, C['clay'], 800), 'A zigzag line for breathing in and out', S)),
        dict(title='Notice how you feel', text='After a few minutes, check in. Calmer? More focused? Still buzzing? Any change is useful to notice.',
             art=svg(person(110, 186, 0.9, None, 'open', 'content') + chip(236, 80, 'a bit calmer', '#FFFFFF', A, 13), 'A content drop', S)),
    ],
    together='We can doodle together while we talk. Some people find it easier to share when their hands are busy.',
    home=['Doodle for two minutes when you feel restless', 'Try doodling in your next lecture or meeting', 'Save a favourite doodle'],
    extra=section('pad', 'Doodle pad', 'Draw with your finger or mouse. Tap “Give me an idea” for a pattern to try.', doodle('pad'), CREDIT),
)

# ───────────────────────── 5. Rhythm to calm
S, A = '#F5EAE3', '#B46A50'
page(
    slug='rhythm-to-calm', accent=A, soft=S, tags=[TAG, 'Body', 'Mindfulness'],
    title='Rhythm to Calm', short='Use a beat, a hum or a song to help your body slow down.',
    tagline='Our bodies run on rhythm: heartbeat, breath, footsteps. When we listen to a steady beat, the body tends to fall in step with it. Start where you are, then let the beat slow you down.',
    time='3 to 10 minutes', best='Feeling wound up, anxious, restless, or flat',
    hero=svg(''.join(f'<circle cx="{60 + i * 50}" cy="96" r="{22 - i * 3}" fill="{A}" opacity="{0.9 - i * 0.15:.2f}"/>' for i in range(5)) + t(160, 160, 'fast → slow', 13, A, 900),
             'Circles getting smaller and slower from left to right', S),
    what='Your body naturally syncs with rhythms around it. This is called entrainment. Music therapists use it by matching music to how fast someone’s body is going, then gently slowing it. Your heart rate and breathing often follow. You can do the same with a song, a drum, tapping, humming or swaying.',
    when=['You feel wound up or on edge', 'You can’t sit still with a breathing exercise', 'You want to shift your mood'],
    steps=[
        dict(title='Notice your rhythm', text='Is your body going fast or slow right now? Feel your heartbeat or your breath for a moment. No need to change it yet.',
             art=svg(person(100, 186, 0.86, None, 'heart', 'anxious') + heart(232, 80, 1.2, A) + t(232, 140, 'fast?', 13, A, 800), 'An anxious drop with a heart', S)),
        dict(title='Match it first', text='Start with a beat or song that matches how you feel, not the calm you wish you felt. If you’re wound up, start a bit upbeat.',
             art=svg(person(110, 186, 0.9, None, 'up', 'joyful') + ''.join(f'<rect x="{196 + i * 18}" y="{120 - h}" width="10" height="{h}" rx="4" fill="{A}"/>' for i, h in enumerate([30, 52, 40, 64, 44]))
                     , 'A dancing drop with sound bars', S)),
        dict(title='Tap, drum or sway along', text='Tap on your knees, drum on a table, or sway. Moving with the beat helps your body join in.',
             art=svg(person(110, 186, 0.9, None, 'reach', 'content') + f'<ellipse cx="236" cy="142" rx="44" ry="14" fill="{A}"/><rect x="192" y="142" width="88" height="34" fill="{A}" opacity=".7"/><ellipse cx="236" cy="142" rx="44" ry="14" fill="#F3D9C9"/>',
                     'A drop drumming on a drum', S)),
        dict(title='Let the beat slow down', text='Switch to slower songs, or use the slow-down beat below. It starts near your speed and gently slows to 60 beats a minute.',
             art=svg(''.join(f'<circle cx="{60 + i * 50}" cy="96" r="{22 - i * 3}" fill="{A}" opacity="{0.9 - i * 0.15:.2f}"/>' for i in range(5)), 'Circles slowing down', S)),
        dict(title='Hum or sing', text='Humming and singing naturally lengthen your out-breath, which helps the body relax. Try a slow hum on each breath out.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + t(212, 80, '♪', 30, A, 800) + t(250, 110, '♫', 26, A, 800) + t(226, 140, 'mmm…', 13, A, 800), 'A calm drop humming', S)),
        dict(title='Choose your own music', text='Music that soothes one person can annoy another. Notice which songs help you, and make a short playlist for hard moments.',
             art=svg(person(100, 186, 0.86, None, 'hold', 'content') + headphones(232, 90, 1.4) + t(232, 160, 'my playlist', 12, A, 800), 'A drop with headphones', S)),
    ],
    together='We can try rhythm in session: tapping, drumming or humming together, and noticing what your body does.',
    home=['Make a three-song “slow down” playlist, fast to slow', 'Tap along for two minutes when you feel wound up', 'Hum on the out-breath before sleep'],
    extra=section('beat', 'Slow-down beat', 'Tap your knees, hum or sway in time. Use headphones for the sound if you like.', pulse(), CREDIT),
)

# ───────────────────────── 6. When feelings flood
S, A = '#E8EEF4', '#46709A'
FLOOD = [
    ('signs', 'My early signs of flooding', 'In my body and mind', 'e.g. hot face, can’t think straight, fists'),
    ('where', 'Where I feel it most', '', 'e.g. chest and jaw'),
    ('move', 'A movement that helps me', '', 'e.g. a fast walk, swinging my arms'),
    ('soothe', 'Something that soothes me after', '', 'e.g. cold water on my face, my blanket'),
    ('calm', 'What calm looks like in my body', 'A gesture, shape or colour', 'e.g. loose shoulders, open hands, light blue'),
]
page(
    slug='when-feelings-flood', accent=A, soft=S, tags=[TAG, 'Emotions', 'Body'],
    title='When Feelings Flood', short='What’s happening when emotions take over, and how moving your body helps.',
    tagline='Sometimes a feeling rises so fast it floods you. You can’t think, find words or decide. That’s your survival brain taking over, and it happens to everyone.',
    time='2 to 10 minutes', best='Overwhelm, panic, rage, or freezing up',
    hero=svg(waves(130, '#9DB9D6', 10, 40, 0.9) + waves(150, A, 8, 50, 0.6) + person(160, 120, 0.7, None, 'up', 'anxious'),
             'A water drop with waves rising around it', S),
    what='When your brain senses danger, the alarm system takes over and floods your body with adrenaline: racing heart, fast breathing, tight muscles. The thinking part of the brain goes offline for a bit, which is why words and decisions are hard. Understanding this helps you go easier on yourself. And because it lives in the body, moving the body is one of the best ways through.',
    when=['You feel overwhelmed and can’t think', 'You go blank or freeze', 'You notice your body revving up fast'],
    steps=[
        dict(title='It’s flooding, and it’s normal', text='Name it: “I’m flooded.” It’s not a weakness. It’s your alarm system trying to protect you. It will pass.',
             say='“I’m flooded. This will pass.”',
             art=svg(person(110, 186, 0.9, None, 'heart', 'anxious') + chip(236, 80, 'I’m flooded', '#FFFFFF', A, 13), 'An anxious drop naming flooding', S)),
        dict(title='Notice where you feel it', text='Hot face, racing heart, tight jaw, can’t breathe, dry mouth, aches. Mark them on a body outline if you like.',
             art=svg(outline(110, 152, 0.95, {'head': '#E5806E', 'chest': '#E5806E', 'arms': '#F3AE72'}) + chips(236, 60, 36, ['hot face', 'racing heart', 'tight fists'], A, 11), 'A body outline with hot spots', S)),
        dict(title='Move to shift it', text='Strong, rhythmic, two-sided movement helps the body use up the alarm energy: a brisk walk, marching, arm swings, jumping jacks. If you’ve frozen, even wiggling fingers and toes helps.',
             art=svg(person(110, 186, 0.9, None, 'up', 'joyful') + curve_arrow('M 60 70 Q 40 100 60 130', (60, 130), 100, A) + curve_arrow('M 160 70 Q 180 100 160 130', (160, 130), 80, A) + chip(250, 90, 'swing, march, walk', '#FFFFFF', A, 11),
                     'A drop swinging its arms', S)),
        dict(title='Put on the brakes', text='Once you’ve moved, slow down. Long breaths out, cold water on your face, or press your feet into the floor.',
             art=svg(person(110, 186, 0.9, None, 'down', 'tranquil') + ground(192, A) + chips(236, 60, 38, ['long breath out', 'cold water', 'feet down'], A, 11), 'A calming drop on the ground', S)),
        dict(title='Show what calm feels like', text='Make a gesture, a movement, a shape or a colour that shows peace in your body. Practising it when you’re calm makes it easier to find later.',
             art=svg(person(110, 186, 0.9, None, 'open', 'tranquil') + outline(236, 152, 0.8, {'chest': '#9DCFD0', 'belly': '#9DCFD0', 'head': '#9DCFD0', 'arms': '#9DCFD0'}), 'A calm drop with a body map in soft blue', S)),
        dict(title='Rehearse a new response', text='Draw or act out a hard moment, and then the way you’d like to respond. It’s a practice run for your body, not just your mind.',
             art=svg(paper(40, 40, 110, 110, -3) + person(95, 136, 0.5, None, 'hips', 'frustrated') + arrow(160, 96, 190, 96, A, 3) + paper(196, 40, 110, 110, 3) + person(251, 136, 0.5, None, 'heart', 'tranquil'),
                     'Two drawings: before and after, frustrated then calm', S)),
    ],
    together='We’ll practise movement and calming together when you’re not flooded, so your body knows the way when you are.',
    home=['Notice your early signs this week', 'Try one movement when you feel the flood coming', 'Practise your calm gesture once a day'],
    extra=section('flood', 'My flood plan', 'This stays on this device.', writer('flood', FLOOD, 'My flood plan', ' · '), CREDIT),
)

# ───────────────────────── 7. Marks of resilience
S, A = '#F2EEE2', '#8C7440'
MAP = [
    ('pose', 'A posture that feels like me', 'How would I stand or sit in my body map?', 'e.g. standing tall with one hand on my heart'),
    ('from', 'Where I come from', '', 'e.g. a big family, a small town by the sea'),
    ('going', 'Where I’m going', 'Hopes and goals', 'e.g. a calmer home, finishing my degree'),
    ('marks', 'Marks of resilience', 'Things I’ve survived, carried or overcome, and where on the body I’d put them', 'e.g. moving countries, on my feet'),
    ('strength', 'Sources of strength', 'Mottos, quotes, symbols', 'e.g. “One day at a time”, a tree'),
    ('support', 'My support', 'People, pets, communities, faith', 'e.g. my sister, my dog, my choir'),
    ('wisdom', 'What life has taught me', '', 'e.g. I can ask for help'),
]
page(
    slug='marks-of-resilience', accent=A, soft=S, tags=[TAG, 'Values', 'Body'],
    title='Marks of Resilience', short='Map your body as a story of what you’ve lived through, carried and learned.',
    tagline='Our bodies carry our stories. A body map doesn’t only show the hurt. It shows what you survived, what helped you keep going, and the strengths you found along the way.',
    time='30 minutes or more, over a few sittings', best='Seeing your strengths, after a hard chapter, celebrating growth',
    hero=svg(outline(110, 152, 1.0, {'chest': '#E8D7A8'}) + f'<circle cx="110" cy="62" r="5" fill="{C["sun"]}"/>' + flower(92, 82, 7, '#F2C9C0', C['sun']) + leaf(130, 120, 0.8, 30, C['fern'])
             + chips(236, 50, 36, ['where I’m from', 'what I survived', 'my strengths', 'my people'], A, 11),
             'A body outline decorated with symbols of strength', S),
    what='Body mapping means drawing a life-size or small outline of your body, then filling it in and around with colours, symbols, words and pictures about your life. Instead of asking only “what happened to my body?”, it asks “what has my body lived through, carried, survived and learned?”. You choose what goes on the map, and what stays private.',
    when=['After a hard chapter, to see how far you’ve come', 'When you forget your own strengths', 'As a longer creative project, alone or with me'],
    steps=[
        dict(title=IN_CHARGE[0], text='This can bring up memories. Go slowly, skip anything you don’t want to include, and take breaks. You don’t have to show anyone.',
             art=svg(person(110, 186, 0.9, None, 'stop', 'content') + chip(236, 80, 'my pace, my map', '#FFFFFF', A, 12), 'A drop holding up a hand', S)),
        dict(title='Choose a posture', text='Draw a body outline in a pose that feels like you: standing tall, sitting, arms open. Trace around yourself on big paper, or draw a small one.',
             art=svg(outline(110, 152, 1.0) + person(236, 186, 0.8, None, 'open', 'content'), 'A body outline beside an open-armed drop', S)),
        dict(title='Where I come from, where I’m going', text='Add symbols for your roots on one side, and your hopes and goals on the other. Footprints, a road, a home, a star.',
             art=svg(outline(160, 152, 0.9) + arrow(40, 150, 100, 150, A, 3) + arrow(220, 150, 290, 150, A, 3) + t(60, 176, 'roots', 11, A, 800) + t(256, 176, 'hopes', 11, A, 800) + f'<circle cx="276" cy="56" r="10" fill="{C["sun"]}"/>',
                     'A body outline with arrows from roots to hopes', S)),
        dict(title='Add marks of resilience', text='Use a symbol, colour or image for challenges you’ve come through, or are still moving through. Place them where they feel right on the body.',
             art=svg(outline(110, 152, 1.0) + ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{A}"/>' for x, y in [(110, 92), (88, 130), (132, 150)]) + chip(236, 90, 'I came through this', '#FFFFFF', A, 12), 'A body outline with marks placed on it', S)),
        dict(title='Add your sources of strength', text='Mottos, quotes, symbols, colours that remind you of what keeps you going.',
             art=svg(outline(110, 152, 1.0, {'chest': '#E8D7A8'}) + tree(236, 150, 0.8) + t(236, 176, '“one day at a time”', 11, A, 800), 'A body outline beside a tree and a motto', S)),
        dict(title='Add your support', text='People, pets, communities, faith or places that hold you up. Photos, handprints or symbols around the outline.',
             art=svg(outline(160, 152, 0.9) + ''.join(heart(x, y, 0.5, A) for x, y in [(70, 60), (60, 120), (250, 60), (262, 120)]), 'A body outline surrounded by hearts', S)),
        dict(title='Add what you’ve learned', text='What wisdom would you pass on to someone going through what you went through? Write it near the head or heart.',
             art=svg(outline(110, 152, 1.0) + cloud(240, 70, 130, 50, '#FFFFFF', None, 'I can ask for help', 11), 'A body outline with a wise message', S)),
        dict(title='Step back and witness', text='Look at the whole map. What do you notice? How do you feel towards the person in it?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'loving') + outline(236, 152, 0.8, {'chest': '#E8D7A8', 'head': '#E8D7A8'}), 'A loving drop looking at its body map', S)),
    ],
    together='Body mapping works well over a few sessions. We can create it together, at your pace, and look at it with kind eyes.',
    home=['Add one symbol or word to your map this week', 'Notice moments that show your strength', 'Keep your map somewhere you choose'],
    extra=section('bodymap', 'Plan my body map', 'Jot down ideas before you draw. This stays on this device.', writer('marks', MAP), CREDIT),
)

# ───────────────────────── 8. Drawing your parts (Your inner parts group)
S, A = '#EEEAF4', '#6C5A96'
PARTS = [
    ('who', 'The part I’m getting to know', '', 'e.g. the planner, the one who never stops'),
    ('image', 'Its image', 'What did you make? Colours, shapes, materials', 'e.g. a spiky orange tower'),
    ('move', 'If it moved or made a sound', '', 'e.g. fast tapping, a sharp “hurry!”'),
    ('says', 'What the image seems to say', '', 'e.g. “If I stop, everything falls apart”'),
    ('feel', 'How I feel towards it', 'Curious? Calm? Compassionate?', 'e.g. curious, a bit tired of it'),
    ('change', 'What changed as I looked at it', '', 'e.g. it seemed smaller, and a bit scared'),
]
page(
    slug='drawing-your-parts', group='parts', accent=A, soft=S, tags=[TAG, 'IFS', 'Emotions'],
    title='Drawing Your Parts', short='Give your inner parts a shape, a colour or a sound, so you can get to know them.',
    tagline='“Part of me wants to go out, part of me wants to stay home.” Art gives each part a way to be seen and heard, especially the parts that don’t use words.',
    time='15 to 30 minutes', best='Feeling torn, stuck in old reactions, or curious about your inner world',
    hero=svg(paper(30, 50, 84, 84, -6) + f'<path d="M 50 120 L 72 64 L 94 120 Z" fill="{C["clay"]}" opacity=".8"/>' + paper(124, 40, 84, 84, 3) + f'<circle cx="166" cy="82" r="24" fill="#9DB9D6"/>'
             + paper(218, 56, 84, 84, -2) + scribble(226, 88, '#B49AD6', 0.6) + t(160, 172, 'each part, its own image', 12, A, 800),
             'Three drawings, each a different part', S),
    what='In Internal Family Systems (IFS), we all have parts: the planner, the critic, the one who wants to escape, the young one who feels hurt. There are no bad parts, and underneath them is your calm, curious Self. Making art for a part gets it out of your head and onto the page, so you can step back and see it, rather than be swept up in it.',
    when=['You feel pulled in different directions', 'A strong reaction keeps taking over', 'After reading the “Getting to Know Your Parts” page'],
    steps=[
        dict(title='Check in', text='Take a breath and notice what’s here today. Which part is loudest? Is there one you’d like to get to know?',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + chips(236, 60, 38, ['the planner?', 'the critic?', 'the tired one?'], A, 12), 'A calm drop wondering which part is here', S)),
        dict(title='Give the part an image', text='Draw, paint, sculpt or collage how the part looks or feels. A creature, a colour, a shape. Let your hands lead.',
             art=svg(paper(80, 36, 160, 130, -2) + f'<path d="M 130 140 L 160 60 L 190 140 Z" fill="{C["clay"]}" opacity=".8"/>' + pencil(220, 170, -40, A), 'A drawing of a spiky shape', S)),
        dict(title='Try another way to express it', text='Move like the part, make its sound, or write a few words in its voice. Each way shows something new.',
             art=svg(person(110, 186, 0.9, None, 'up', 'joyful') + t(224, 80, '♪', 28, A, 800) + chip(236, 130, 'in its voice…', '#FFFFFF', A, 12), 'A drop moving and making sound', S)),
        dict(title='Step back and witness', text='Place the art in front of you. Notice it, without needing to interpret or fix anything. What do you see? What are you curious about?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'content') + eye(186, 60, 1.0) + paper(200, 72, 90, 90, 2) + f'<path d="M 222 150 L 245 92 L 268 150 Z" fill="{C["clay"]}" opacity=".8"/>', 'A drop witnessing its art', S)),
        dict(title='Ask the image', text='What’s your job? What are you afraid would happen if you stopped? What do you need? Listen for any answer, in words, pictures or feelings.',
             say='“What do you want me to know?”',
             art=svg(person(96, 186, 0.84, None, 'open', 'loving') + paper(186, 70, 96, 96, 3) + f'<path d="M 210 150 L 234 94 L 258 150 Z" fill="{C["clay"]}" opacity=".8"/>' + cloud(234, 40, 120, 36, '#FFFFFF', None, 'I keep you safe', 11), 'A drop asking its drawing a question', S)),
        dict(title='Notice how you feel towards it', text='If you feel curious, calm or kind, that’s your Self. If you feel annoyed or scared of it, that’s another part. Ask it to step back a little, and draw it too if you like.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'loving') + chips(236, 50, 30, ['curious', 'calm', 'compassion', 'clarity', 'courage'], A, 11), 'A loving drop with Self qualities', S)),
        dict(title='Thank it, and come back', text='Thank the part for showing itself. Put the art somewhere you choose. Feel your feet, and look around the room.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + chip(236, 80, 'thank you', '#FFFFFF', A, 14) + ground(192, A), 'A drop saying thank you', S)),
    ],
    together='We can do this together in session, moving between drawing, movement and words, at a pace your parts are okay with.',
    home=['Make a quick image for a part that shows up this week', 'Ask it one question', 'Notice how you feel towards it'],
    extra=section('parts', 'My part, in pictures', 'Jot down what you noticed. This stays on this device.', writer('artparts', PARTS),
                  'Ideas from Internal Family Systems (Dr. Richard Schwartz) and intermodal expressive arts. Inspired by a Creative Parts Work training with Julie Collura.'),
)

# ───────────────────────── register
for p in PAGES:
    if any(s['slug'] == p['slug'] for s in SKILLS):
        continue
    TAGS[p['slug']] = p['tags']
    if p['group'] == 'parts':
        idx = max(i for i, s in enumerate(SKILLS) if s['group'] == 'parts') + 1
        SKILLS.insert(idx, p)
    else:
        SKILLS.append(p)
if TAG not in TAG_ORDER:
    anchor = 'IFS' if 'IFS' in TAG_ORDER else 'ADHD'
    TAG_ORDER.insert(TAG_ORDER.index(anchor) + 1, TAG)
APPROACH.add(TAG)
