"""Drawing activities, from classic art therapy prompts in an Introduction to Art Therapy course syllabus Renee shared
(visualising words, one object in different materials, door, bridge, volcano, family as fruits or animals, clay,
visual conversation). Written for clients in our own words: no interpretation, the client is the expert on their art."""
import json
from html import escape
from illus import *
from skills import SKILLS, TAGS
from widgets import section, writer
from exa import paper, pencil, scribble, IN_CHARGE

TAG = 'Expressive Arts'
CREDIT = 'Classic art therapy prompts, adapted for our sessions. There’s no right or wrong way to draw, and only you decide what your picture means.'


def place(entry, after):
    if any(s['slug'] == entry['slug'] for s in SKILLS):
        return
    TAGS[entry['slug']] = entry['tags']
    idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == after) + 1
    SKILLS.insert(idx, entry)


PROMPTS = [
    ('Draw a word', 'Pick a word, like “calm”, “home” or “stuck”, and draw it without using letters. Just colours, lines and shapes.', 'What did you choose, and why?'),
    ('One thing, three ways', 'Draw the same simple object (a cup, a leaf, your hand) three times with three different materials.', 'Which felt best to use? Which felt most like you?'),
    ('A door', 'Draw a door, any kind. Is it open or closed? What might be on the other side?', 'Would you like to go through it? What would help?'),
    ('A bridge', 'Draw a bridge from where you are now to where you’d like to be.', 'What’s under the bridge? Where are you on it?'),
    ('A volcano', 'Draw a volcano. Is it quiet, rumbling or erupting?', 'What builds up inside it? What helps it cool?'),
    ('My family as fruits or animals', 'Draw the people in your family, or your chosen family, as fruits or animals.', 'What do you notice about sizes, distances and who’s near whom?'),
    ('Today’s weather', 'If your mood today were weather, what would it be? Draw it.', 'What would the forecast for tomorrow be?'),
    ('A safe container', 'Draw a box, jar or chest strong enough to hold worries for now.', 'What would you put in it for today?'),
    ('My shield', 'Draw a shield with symbols for your strengths and the things that protect you.', 'Which symbol do you most need this week?'),
    ('Inside and outside', 'Draw an outline of a mask or a face. Outside: what people see. Inside: what you feel.', 'Who gets to see the inside?'),
    ('A place I’d like to be', 'Draw a place, real or imagined, where you would like to be right now.', 'What can you hear and smell there?'),
    ('Scribble chase', 'Make a fast scribble with your eyes closed. Then open them, look for shapes, and colour them in.', 'What did you find in the scribble?'),
    ('My road', 'Draw your life as a road or a river: the bends, the bumps, the calm stretches.', 'Where are you on it now?'),
    ('A gift for me', 'Draw a gift you’d like to give yourself, it can be something you can’t buy.', 'How could you give yourself a little of it this week?'),
    ('Squish and shape', 'With clay, play dough or even bread dough, squeeze, roll and shape whatever your hands want to.', 'How does your body feel after?'),
    ('Draw a conversation', 'With someone else, take turns adding to one drawing without talking.', 'What did it feel like to “talk” without words?'),
]


def deck():
    data = escape(json.dumps([{'t': a, 'p': b, 'q': c} for a, b, c in PROMPTS]))
    return f'''<div class="deck card-soft" data-deck="draw" data-prompts="{data}">
      <div class="dk-card" aria-live="polite">
        <p class="dk-n"></p>
        <h3 class="dk-t">Tap “Give me a prompt”</h3>
        <p class="dk-p">You’ll get a drawing idea. Use any materials you like, for as long as you like.</p>
        <p class="dk-q"></p>
      </div>
      <div class="dk-tools">
        <button type="button" class="btn" data-dk-next>Give me a prompt</button>
        <button type="button" class="btn btn-ghost" data-dk-save>♡ Save to my list</button>
      </div>
      <h3>My favourite prompts</h3>
      <ul class="dk-mine" data-empty="Nothing saved yet."></ul>
      <details class="dk-all"><summary>See all {len(PROMPTS)} prompts</summary><ol>{''.join(f'<li><b>{a}</b> {b}</li>' for a, b, c in PROMPTS)}</ol></details>
    </div>'''


# ───────────────────────── hub: drawing prompts
S, A = '#F3ECF2', '#94597F'
place(dict(
    slug='drawing-prompts', group='arts', accent=A, soft=S, tags=[TAG, 'Emotions', 'Mindfulness'],
    title='Drawing Prompts', short='A deck of simple drawing ideas to try in session or at home.',
    tagline='Sometimes a blank page is the hardest part. These prompts give you somewhere to start, then your hand can take it from there.',
    time='5 to 30 minutes', best='When you want to express something but don’t know where to begin',
    hero=svg(paper(40, 46, 90, 110, -8) + paper(115, 36, 90, 110, 2) + paper(190, 46, 90, 110, 9) + t(160, 96, '?', 34, A, 900) + pencil(196, 176, -20, A),
             'A fanned deck of drawing prompt cards', S),
    what='Art lets us say things that are hard to put into words, and it can be calming just to make marks. These prompts come from classic art therapy exercises. They’re invitations, not tests. Nobody will analyse your picture or tell you what it means. You’re the expert on your own art, and we can talk about it as much or as little as you like.',
    when=['You feel stuck for words', 'You want a calm, creative break', 'Before a session, to bring something to talk about'],
    steps=[
        dict(title=IN_CHARGE[0], text=IN_CHARGE[1],
             art=svg(person(110, 186, 0.9, None, 'stop', 'content') + chips(236, 66, 38, ['your choice', 'stop any time', 'no right way'], A, 12), 'A drop holding up a hand: your choice, stop any time, no right way', S)),
        dict(title='Gather a few materials', text='Pencils, crayons, markers, pastels, paint, collage scraps, or clay. Notice which feel good, and which you’d rather skip, including their smell and texture.',
             art=svg(pencil(60, 130, -60, C['clay']) + pencil(100, 140, -70, '#78C6C2') + pencil(140, 140, -80, A) + f'<ellipse cx="236" cy="126" rx="44" ry="26" fill="#D9B79C"/>', 'Coloured pencils and clay', S)),
        dict(title='Pick a prompt', text='Use the deck below, or choose one that speaks to you. If a prompt doesn’t feel right today, skip it.',
             art=svg(paper(90, 40, 140, 120, -3) + t(160, 92, 'A bridge', 15, A, 900) + lines(116, 112, 88, 2, 14, '#EADBE5', 5), 'A prompt card that says A bridge', S)),
        dict(title='Let your hand lead', text='Start anywhere. Scribbles, shapes and colours all count. You can change your mind, cover things up, or start again.',
             art=svg(paper(70, 30, 180, 140, 2) + scribble(96, 80, A, 1.1) + f'<circle cx="210" cy="130" r="16" fill="{C["sun"]}" opacity=".8"/>', 'A sheet with a free scribble and a yellow circle', S)),
        dict(title='Notice how it felt to make', text='Fast or slow? Hard to start? Did anything change in your body as you drew?',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + chips(236, 66, 38, ['slow', 'calmer', 'surprised'], A, 12), 'A calm drop noticing how it felt', S)),
        dict(title='Look at it with kind eyes', text='Step back. What do you notice? What would you call it? Is there a part you like, or want to say more about?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'loving') + paper(186, 60, 100, 100, 3) + scribble(196, 96, A, 0.75), 'A loving drop looking at its drawing', S)),
        dict(title='Keep it, share it, or let it go', text='You decide what happens to your art: keep it, bring it to our session, take a photo, or fold it away.',
             art=svg(paper(60, 60, 80, 90, -5) + arrow(150, 106, 186, 106, A, 3) + f'<rect x="196" y="70" width="80" height="80" rx="10" fill="#E8D9E3"/>' + t(236, 116, 'mine', 13, A, 900), 'A drawing going into a folder marked mine', S)),
    ],
    together='We can draw side by side in session. I’ll be curious with you, but I won’t interpret your art. What it means is up to you.',
    home=['Try one prompt this week', 'Save your favourites', 'Bring any drawing you’d like to share'],
    extra=section('deck', 'Prompt deck', 'Tap for a random prompt. Saved prompts stay on this device.', deck(), CREDIT),
), 'drawing-the-hurt')

# ───────────────────────── Draw a bridge
S, A = '#E5EDF2', '#4C7591'
BR = [
    ('here', 'Where I am now (this side)', '', 'e.g. stuck at home, anxious about work'),
    ('there', 'Where I’d like to be (the other side)', '', 'e.g. back at work, feeling steadier'),
    ('under', 'What’s under the bridge', 'What could I fall into? What’s in the way?', 'e.g. a fast river of worry'),
    ('me', 'Where I am on the bridge', '', 'e.g. one step on'),
    ('help', 'What makes the bridge stronger', 'People, skills, steps', 'e.g. my sister, small steps, our sessions'),
]
place(dict(
    slug='draw-a-bridge', group='arts', accent=A, soft=S, tags=[TAG, 'Values'],
    title='Draw a Bridge', short='Picture the way from where you are now to where you want to be.',
    tagline='A bridge connects two places. Drawing one can help you see where you are, where you’d like to go, and what might help you cross.',
    time='15 to 20 minutes', best='Times of change, feeling stuck, setting a direction',
    hero=svg(f'<path d="M 20 150 Q 160 50 300 150" fill="none" stroke="{A}" stroke-width="8"/>' + ''.join(f'<line x1="{x}" y1="{150 - (1 - ((x - 160) / 140) ** 2) * 100 * 0.5 - 2:.0f}" x2="{x}" y2="150" stroke="{A}" stroke-width="3"/>' for x in range(50, 300, 30))
             + waves(166, '#9DB9D0', 5, 40, 0.8) + person(96, 118, 0.42, None, 'up', 'content'),
             'A little water drop starting to cross an arched bridge over water', S),
    what='The bridge is a simple picture that can hold a lot: this side, the other side, the gap in between, and what helps you cross. There’s no right way to draw it. Some bridges are sturdy, some are rope, some are half built. Whatever you draw is useful to talk about.',
    when=['You’re going through a change', 'You feel stuck between two places', 'You want to picture a goal'],
    steps=[
        dict(title='Draw this side', text='On one side of the page, show where you are now. Colours, shapes, a scene, or just a few marks.',
             art=svg(paper(30, 50, 110, 110, -2) + f'<rect x="50" y="110" width="70" height="40" fill="#C9D6DF"/>' + person(84, 110, 0.4, None, 'down', 'insecure'), 'A drawing of this side', S)),
        dict(title='Draw the other side', text='On the other side, show where you’d like to be. It can be a place, a feeling, or a version of you.',
             art=svg(paper(180, 50, 110, 110, 2) + f'<circle cx="250" cy="86" r="14" fill="{C["sun"]}"/>' + tree(224, 140, 0.5), 'A sunny drawing of the other side', S)),
        dict(title='Draw the bridge', text='What kind of bridge is it? Stone, wood, rope, half built? Long or short? Steep or flat?',
             art=svg(f'<path d="M 30 140 Q 160 60 290 140" fill="none" stroke="{A}" stroke-width="8"/><path d="M 30 150 Q 160 70 290 150" fill="none" stroke="{A}" stroke-width="3" stroke-dasharray="6 6"/>', 'An arched bridge', S)),
        dict(title='What’s under it?', text='Water, a gap, rocks, nothing at all? What feels risky about crossing?',
             art=svg(f'<path d="M 30 90 Q 160 30 290 90" fill="none" stroke="{A}" stroke-width="6"/>' + waves(140, '#9DB9D0', 8, 40, 0.9), 'A bridge over rough water', S)),
        dict(title='Put yourself on it', text='Where are you? Not started yet, a few steps on, halfway, nearly there? Draw yourself there.',
             art=svg(f'<path d="M 30 140 Q 160 60 290 140" fill="none" stroke="{A}" stroke-width="8"/>' + person(118, 108, 0.42, None, 'open', 'content'), 'A drop a few steps onto a bridge', S)),
        dict(title='What makes it stronger?', text='Add anything that would help you cross: people, rails, steps, light, supplies. Then name one small step for this week.',
             art=svg(f'<path d="M 30 140 Q 160 60 290 140" fill="none" stroke="{A}" stroke-width="8"/><path d="M 30 116 Q 160 36 290 116" fill="none" stroke="{C["clay"]}" stroke-width="4"/>' + chip(160, 170, 'a handrail: my sister', '#FFFFFF', A, 12), 'A bridge with a handrail added', S)),
    ],
    together='We can draw bridges together and come back to them later to see if you’ve moved along.',
    home=['Add one thing that makes your bridge stronger', 'Take one small step across', 'Redraw it in a month and compare'],
    extra=section('bridge', 'My bridge', 'This stays on this device.', writer('bridge', BR), CREDIT),
), 'drawing-prompts')

# ───────────────────────── Draw a volcano
S, A = '#F6E6DF', '#B6553A'
VO = [
    ('build', 'What builds up inside my volcano', '', 'e.g. feeling ignored, too much on my plate'),
    ('signs', 'Signs it’s rumbling', 'In my body and actions', 'e.g. clenched jaw, short replies'),
    ('erupt', 'What an eruption looks like for me', '', 'e.g. shouting, then feeling ashamed'),
    ('cool', 'What helps it cool', '', 'e.g. a walk, cold water, telling someone early'),
    ('vent', 'A safe way to let some steam out', '', 'e.g. scribbling hard on paper, a run'),
]
place(dict(
    slug='draw-a-volcano', group='arts', accent=A, soft=S, tags=[TAG, 'Emotions'],
    title='Draw a Volcano', short='Show what builds up inside, and what helps it cool down.',
    tagline='Feelings like anger and stress can build like heat under a volcano. Drawing it helps you see what fuels it, the early rumbles, and safe ways to let the pressure out.',
    time='15 minutes', best='Anger, frustration, stress that keeps building',
    hero=svg(f'<path d="M 70 170 L 140 70 L 180 70 L 250 170 Z" fill="#A58A7A"/><path d="M 140 70 Q 160 90 180 70 Z" fill="{A}"/>' + ''.join(f'<circle cx="{160 + dx}" cy="{50 - dy}" r="{r}" fill="#D9CFC9" opacity=".8"/>' for dx, dy, r in [(-8, 0, 10), (8, 12, 12), (-4, 26, 9)]),
             'A volcano with a little steam rising', S),
    what='Anger is a normal, useful feeling. It tells us something matters or isn’t fair. Problems come when it builds without an outlet, then erupts in ways we regret. A volcano drawing helps you notice what feeds the heat, what the early rumbles look like, and how to let steam out safely before an eruption.',
    when=['Anger or frustration keeps building up', 'You’ve had an outburst and want to understand it', 'Words for anger feel hard'],
    steps=[
        dict(title='Draw your volcano', text='Big or small? Quiet, rumbling or erupting today? There’s no right answer.',
             art=svg(f'<path d="M 90 170 L 150 80 L 170 80 L 230 170 Z" fill="#A58A7A"/>', 'A quiet volcano', S)),
        dict(title='Show what’s building inside', text='Inside the volcano, use colours or words for what heats it up: stress, unfairness, hurt, tiredness, things left unsaid.',
             art=svg(f'<path d="M 70 170 L 140 70 L 180 70 L 250 170 Z" fill="#A58A7A"/><path d="M 120 170 Q 160 110 200 170 Z" fill="{A}" opacity=".8"/>' + chips(276, 60, 34, ['stress', 'hurt', 'tired'], A, 10), 'A volcano with red heat building inside', S)),
        dict(title='Notice the rumbles', text='Draw the early warning signs around it: a tight jaw, hot face, snapping, going quiet. Catching rumbles early gives you more choices.',
             art=svg(f'<path d="M 90 170 L 150 80 L 170 80 L 230 170 Z" fill="#A58A7A"/>' + ''.join(f'<path d="M {x} 160 q 4 -8 8 0" stroke="{A}" stroke-width="3" fill="none"/>' for x in (60, 70, 240, 250)) + t(160, 40, 'rumble, rumble', 12, A, 800), 'A volcano with rumble marks', S)),
        dict(title='Let it erupt on paper', text='If you like, draw the eruption, as big and messy as it feels. Press hard, use strong colours. Paper can take it.',
             art=svg(f'<path d="M 90 170 L 150 80 L 170 80 L 230 170 Z" fill="#A58A7A"/>' + ''.join(f'<path d="M 160 80 L {160 + dx} {40 + abs(dx) // 3}" stroke="{A}" stroke-width="6" stroke-linecap="round"/>' for dx in (-60, -30, 0, 30, 60)), 'A volcano erupting on paper', S)),
        dict(title='Add what cools it', text='Draw what helps: rain, a cool river, a vent for steam, a person, a walk. What lets pressure out safely, before it erupts?',
             art=svg(f'<path d="M 90 170 L 150 80 L 170 80 L 230 170 Z" fill="#A58A7A"/>' + ''.join(f'<line x1="{x}" y1="30" x2="{x - 6}" y2="56" stroke="#8DB3D0" stroke-width="3" stroke-linecap="round"/>' for x in range(110, 230, 20)) + waves(186, '#8DB3D0', 4, 40, 0.8), 'Cool rain falling on a volcano', S)),
        dict(title='Plan one safe vent', text='Choose one thing to try when you notice the rumble: move your body, cold water, a pause, telling someone how you feel.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + chips(236, 66, 38, ['a fast walk', 'cold water', 'say it early'], A, 12), 'A calm drop with safe vents', S)),
    ],
    together='We can draw volcanoes together and use them to plan what to do when the rumbling starts. The Working With Anger and When Feelings Flood pages go well with this.',
    home=['Notice one rumble this week', 'Try your safe vent', 'Scribble hard on paper when you need to let steam out'],
    extra=section('volcano', 'My volcano', 'This stays on this device.', writer('volcano', VO), CREDIT),
), 'draw-a-bridge')

# ───────────────────────── Draw a door
S, A = '#EEF0E4', '#6E7F3D'
DO = [
    ('door', 'My door', 'What does it look like? Open, closed, locked, ajar?', 'e.g. a heavy wooden door, a little open'),
    ('side', 'What’s on the other side', '', 'e.g. a garden, but I can’t see all of it'),
    ('feel', 'How I feel looking at it', '', 'e.g. curious and a bit nervous'),
    ('step', 'What would help me open it a little more', '', 'e.g. knowing someone is with me'),
]
place(dict(
    slug='draw-a-door', group='arts', accent=A, soft=S, tags=[TAG, 'Values', 'Emotions'],
    title='Draw a Door', short='Draw a door, and wonder what’s on the other side.',
    tagline='Doors are about choices, thresholds and new beginnings. Is yours open or closed? Do you want to go through? What might help?',
    time='10 to 15 minutes', best='Decisions, new beginnings, feeling shut in or shut out',
    hero=svg(f'<rect x="120" y="30" width="80" height="150" rx="6" fill="#FFFFFF" stroke="{A}" stroke-width="4"/><path d="M 120 30 L 160 44 L 160 186 L 120 180 Z" fill="{A}" opacity=".85"/><circle cx="152" cy="110" r="4" fill="{C["sun"]}"/>'
             + f'<circle cx="182" cy="72" r="10" fill="{C["sun"]}" opacity=".8"/>' + tree(184, 166, 0.4),
             'A door half open, with sunlight and a little tree on the other side', S),
    what='A door can stand for many things: a choice, a new chapter, something you’re keeping out, or somewhere you’d like to go. You don’t need to decide what it means before you draw. Just draw a door and see what shows up, then get curious about it.',
    when=['You’re facing a decision or a new start', 'You feel shut in, or shut out', 'You want an easy way into talking'],
    steps=[
        dict(title='Draw any door', text='Big or small, old or new, plain or decorated. Let your hand choose.',
             art=svg(f'<rect x="120" y="30" width="80" height="150" rx="6" fill="#FFFFFF" stroke="{A}" stroke-width="4"/><circle cx="188" cy="110" r="4" fill="{A}"/>', 'A closed door', S)),
        dict(title='Open, closed or in between?', text='Is it open, closed, locked, or just ajar? Who has the key?',
             art=svg(f'<rect x="60" y="40" width="60" height="120" rx="5" fill="{A}"/><rect x="200" y="40" width="60" height="120" rx="5" fill="#FFFFFF" stroke="{A}" stroke-width="3"/><path d="M 200 40 L 230 50 L 230 168 L 200 160 Z" fill="{A}" opacity=".8"/>' + t(90, 180, 'closed', 11, A, 800) + t(230, 186, 'ajar', 11, A, 800), 'A closed door and a door ajar', S)),
        dict(title='What’s on the other side?', text='Draw it, or leave it a mystery. Is it somewhere you want to go, or something you want to keep out?',
             art=svg(f'<rect x="100" y="30" width="120" height="150" rx="6" fill="#F7F3DD"/>' + f'<circle cx="190" cy="66" r="14" fill="{C["sun"]}"/>' + tree(140, 170, 0.6) + flower(196, 150, 8, '#F2C9C0', C['sun']), 'A sunny garden behind a doorway', S)),
        dict(title='Where are you?', text='Are you in front of the door, behind it, in the doorway, or somewhere else?',
             art=svg(f'<rect x="170" y="30" width="80" height="150" rx="6" fill="#FFFFFF" stroke="{A}" stroke-width="4"/>' + person(110, 186, 0.8, None, 'heart', 'content'), 'A drop standing in front of a door', S)),
        dict(title='Notice how you feel', text='Curious, nervous, hopeful, tired? There’s no wrong feeling about a door.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + chips(236, 66, 38, ['curious', 'a bit nervous', 'hopeful'], A, 12), 'A calm drop with feelings', S)),
        dict(title='What would help?', text='What would make it easier to open the door a little, or to keep it closed if that’s what you need? Add it to your drawing.',
             art=svg(f'<rect x="170" y="30" width="80" height="150" rx="6" fill="#FFFFFF" stroke="{A}" stroke-width="4"/>' + person(66, 186, 0.6, None, 'hold', 'content') + person(132, 186, 0.54, None, 'open', 'loving'), 'Two drops by a door, side by side', S)),
    ],
    together='We can draw doors together and talk about the choices and thresholds in your life right now.',
    home=['Draw a door when a choice is on your mind', 'Notice what you want on the other side', 'Name one thing that would help'],
    extra=section('door', 'My door', 'This stays on this device.', writer('door', DO), CREDIT),
), 'draw-a-volcano')

# ───────────────────────── Family as fruits or animals
S, A = '#F4EBDD', '#A26E2F'
FA = [
    ('who', 'Who I included', 'Family, chosen family, pets, people who have passed', 'e.g. Mum, my brother, Gran, our dog'),
    ('as', 'What each one became, and why', '', 'e.g. Mum a sunflower-bright orange, my brother a busy squirrel'),
    ('me', 'What I became', '', 'e.g. a small quiet owl'),
    ('notice', 'What I notice about sizes, closeness and distance', '', 'e.g. I put myself near Gran and far from my dad'),
    ('wish', 'Anything I wish were different', '', 'e.g. I wish my brother and I were closer'),
]
place(dict(
    slug='family-as-fruits-or-animals', group='rel', accent=A, soft=S, tags=[TAG, 'Relationships'],
    title='My Family as Fruits or Animals', short='A playful way to show the people in your life and how they fit together.',
    tagline='Drawing your family as fruits or animals makes it easier to show personalities, closeness and distance, without having to draw people.',
    time='15 to 20 minutes', best='Exploring family, chosen family and relationships',
    hero=svg(f'<circle cx="80" cy="120" r="30" fill="#E59A5A"/><path d="M 80 90 q 6 -12 14 -10" stroke="{C["moss"]}" stroke-width="4" fill="none"/>' + f'<circle cx="160" cy="130" r="22" fill="#D8574A"/>'
             + f'<ellipse cx="236" cy="118" rx="18" ry="30" fill="#E7C94F"/>' + f'<circle cx="200" cy="160" r="12" fill="#8E6BB0"/>' + t(160, 46, 'who’s who?', 13, A, 900),
             'Fruits of different sizes, like a family', S),
    what='Family can mean the people you grew up with, your chosen family, or both. Turning each person into a fruit or an animal lets you show what they’re like, and how close or far they feel, in a light, playful way. Families are complicated, so whatever comes up is okay. You choose who to include.',
    when=['You want to explore family relationships', 'Family feels hard to talk about directly', 'Thinking about where you fit'],
    steps=[
        dict(title='Choose who’s in it', text='Your family of origin, your chosen family, pets, people who have passed. It’s your choice.',
             art=svg(person(100, 186, 0.86, None, 'point', 'content') + chips(236, 60, 36, ['Mum', 'my brother', 'Gran', 'our dog'], A, 11), 'A drop choosing who to include', S)),
        dict(title='Fruits or animals?', text='Pick whichever feels easier. Then, for each person, what fruit or animal fits them, and why?',
             art=svg(f'<circle cx="100" cy="100" r="30" fill="#E59A5A"/>' + t(100, 160, 'fruits', 12, A, 800) + f'<ellipse cx="222" cy="104" rx="34" ry="24" fill="#B9A27E"/><circle cx="250" cy="86" r="14" fill="#B9A27E"/>' + t(222, 160, 'animals', 12, A, 800), 'An orange and a simple animal shape', S)),
        dict(title='Draw them on the page', text='Notice where you put each one, how big they are, and who is close to whom.',
             art=svg(paper(60, 30, 200, 140, -1) + f'<circle cx="110" cy="90" r="22" fill="#E59A5A"/><circle cx="150" cy="110" r="14" fill="#D8574A"/><ellipse cx="216" cy="100" rx="12" ry="22" fill="#E7C94F"/>', 'Fruits arranged on paper', S)),
        dict(title='Add yourself', text='What are you? Where did you put yourself?',
             art=svg(f'<circle cx="110" cy="100" r="22" fill="#E59A5A"/><circle cx="210" cy="100" r="14" fill="#8E6BB0"/>' + chip(210, 140, 'me', '#FFFFFF', A, 12), 'A small purple fruit labelled me', S)),
        dict(title='Step back and notice', text='Sizes, distances, colours. Anything that surprises you? You don’t have to explain it, just notice.',
             art=svg(person(100, 186, 0.86, None, 'heart', 'content') + eye(232, 70, 1.1) + f'<circle cx="212" cy="130" r="14" fill="#E59A5A"/><circle cx="252" cy="140" r="9" fill="#8E6BB0"/>', 'A drop noticing its drawing', S)),
        dict(title='If you could change one thing', text='If you could move one fruit or animal, or add something, what would it be?',
             art=svg(f'<circle cx="90" cy="100" r="18" fill="#8E6BB0"/>' + arrow(116, 100, 186, 100, A, 3) + f'<circle cx="230" cy="100" r="26" fill="#E59A5A"/><circle cx="208" cy="104" r="14" fill="#8E6BB0"/>', 'Moving one fruit closer to another', S)),
    ],
    together='We can draw this together and talk about what comes up, at a pace that feels okay. Family can bring up big feelings, so we’ll take care with it.',
    home=['Draw your family as fruits or animals', 'Notice one surprise', 'Bring it to our session if you’d like'],
    extra=section('fam', 'My family drawing', 'This stays on this device.', writer('famfruit', FA), CREDIT),
), 'our-stuck-pattern' if any(s['slug'] == 'our-stuck-pattern' for s in SKILLS) else 'relationship-values')

# ───────────────────────── Visual conversation
S, A = '#E8EEF3', '#56709A'
place(dict(
    slug='visual-conversation', group='rel', accent=A, soft=S, tags=[TAG, 'Relationships'],
    title='A Conversation Without Words', short='Two people, one page, taking turns to draw. No talking.',
    tagline='Sometimes words get in the way. Drawing together, in turns and in silence, can show a lot about how you connect, lead, follow and make room for each other.',
    time='10 to 20 minutes', best='Partners, parents and children, friends, groups',
    hero=svg(paper(70, 30, 180, 140, 0) + scribble(90, 70, A, 0.9) + scribble(150, 110, C['clay'], 0.8) + pencil(40, 176, -40, A) + pencil(280, 40, 140, C['clay']),
             'One sheet with two people’s marks in two colours', S),
    what='Each person picks a colour. You take turns adding to the same picture without talking. Afterwards, you talk about how it felt. It’s a gentle, playful way to notice patterns: who leads, who follows, who holds back, who adds to the other’s marks. In groups, a “round robin” passes each page around the circle so everyone adds something.',
    when=['Couples, families or friends who want to connect differently', 'Talking keeps turning into arguing', 'A group wants a shared, fun activity'],
    steps=[
        dict(title='Each choose one colour', text='Pick different colours so you can see each person’s marks. One sheet of paper between you.',
             art=svg(pencil(80, 120, -40, A) + pencil(200, 120, -40, C['clay']) + paper(130, 60, 60, 60, 0), 'Two pencils in different colours and a sheet', S)),
        dict(title='Take turns, without talking', text='One person makes a mark, then the other. Lines, shapes, dots, anything. Keep going for a few minutes.',
             art=svg(person(70, 186, 0.66, None, 'reach', 'content') + paper(116, 60, 90, 90, 0) + scribble(126, 96, A, 0.55) + person(250, 186, 0.66, None, 'reach', 'content', flip=True), 'Two drops drawing on one page in turns', S)),
        dict(title='Respond to each other', text='You can add to their marks, mirror them, go around them, or start something new. All of it is “conversation”.',
             art=svg(paper(70, 30, 180, 140, 0) + f'<circle cx="130" cy="100" r="26" fill="none" stroke="{A}" stroke-width="4"/><circle cx="130" cy="100" r="40" fill="none" stroke="{C["clay"]}" stroke-width="4" stroke-dasharray="6 6"/>', 'One circle, and a second circle drawn around it', S)),
        dict(title='Give it a title together', text='When you feel it’s finished, agree on a name for it. This can be the first words you say.',
             art=svg(paper(70, 30, 180, 120, 0) + scribble(96, 70, A, 0.8) + chip(160, 170, '“The busy garden”', '#FFFFFF', A, 13), 'A shared drawing with a title', S)),
        dict(title='Talk about it', text='How did it feel? Who led, who followed? Were there moments you felt understood, or crowded out? What would you like more of?',
             art=svg(person(96, 186, 0.84, None, 'open', 'content') + person(224, 186, 0.84, None, 'point', 'content', flip=True) + chips(160, 50, 34, ['who led?', 'what felt good?'], A, 11), 'Two drops talking about their drawing', S)),
        dict(title='Try a round robin', text='In a group or family, each person starts a page, then everyone passes their page on after a minute and adds something. In the end each person gets their page back, changed by everyone.',
             art=svg(''.join(paper(60 + i * 70, 60 + (i % 2) * 10, 60, 70, (-1) ** i * 4) for i in range(3)) + curve_arrow('M 80 46 Q 160 10 240 46', (240, 46), 20, A), 'Pages passed around in a circle', S)),
    ],
    together='We can try this in a couples, family or group session. I’ll keep time and help you talk about it afterwards.',
    home=['Try a two-minute visual conversation with someone close', 'Notice who leads and who follows', 'Talk about it kindly afterwards'],
    notes=True,
), 'family-as-fruits-or-animals')
