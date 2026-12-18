"""Pages from the remaining ACT for ADHD handouts (Russ Harris): neurodiversity, attention training,
hyperfocus vs flow, planning, online study and masking. Plus extra steps for Values and Doable Tasks."""
from illus import *
from skills import SKILLS, TAGS
from widgets import section, pick, writer

CREDIT = 'Adapted in plain language from ACT for ADHD training materials by Dr. Russ Harris (Psychwire).'


def _insert(entry, after, tags):
    if any(s['slug'] == entry['slug'] for s in SKILLS):
        return
    entry['tags'] = tags
    TAGS[entry['slug']] = tags
    if after is None:
        idx = next(i for i, s in enumerate(SKILLS) if s['group'] == entry['group'])
    else:
        idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == after) + 1
    SKILLS.insert(idx, entry)


# ───────────────────────── Your Brain, Your Way
S1, A1 = '#E4EFE9', '#3F8C78'
brain = dict(
    slug='your-brain-your-way', group='found', accent=A1, soft=S1,
    title='Your Brain, Your Way', short='Different isn’t broken: a kinder way to understand how you work.',
    tagline='No two nervous systems are the same. If your brain works differently from most, that’s a difference, not a defect. Our work starts from what you need, not from making you “more typical”.',
    time='5 minutes to read', best='Feeling “wrong”, “too much” or “not enough”, after a new diagnosis, or after years of trying to fit in',
    hero=svg(person(70, 184, 0.62, None, 'up', 'joyful') + person(160, 184, 0.7, None, 'wave', 'interested') + person(250, 184, 0.6, None, 'open', 'content')
             + chip(70, 50, 'curious', '#FFFFFF', A1) + chip(160, 34, 'creative', '#FFFFFF', A1) + chip(250, 50, 'kind', '#FFFFFF', A1),
             'Three different water drops side by side, each with a strength: curious, creative, kind', S1),
    what='“Neurodiversity” simply means that every person’s brain and nervous system is unique, so we all notice, think, feel and act in different ways. ADHD, autism, dyslexia and many other differences are natural variations, not character flaws. Many of the hard parts come from a world that isn’t built for you. So alongside learning skills, we also look at changing your surroundings, finding your people and standing up for what you need.',
    when=['You’ve been told you’re lazy, messy, too much or not trying hard enough', 'You’ve just found out you’re ADHD, autistic or neurodivergent', 'You’re tired from trying to act “normal”', 'You want to understand your strengths as well as your struggles'],
    steps=[
        dict(title='No two brains are the same', text='Just like fingerprints, no two nervous systems are identical. Some ways of thinking and feeling are more common than others, but there’s no single “right” way to be a person.',
             art=svg(''.join(person(40 + k * 60, 180, 0.42, None, a, f) for k, (a, f) in enumerate([('down', 'content'), ('up', 'excited'), ('open', 'interested'), ('heart', 'tranquil'), ('wave', 'joyful')])) + t(160, 46, 'all different, all okay', 15, A1, 800),
                     'Five different water drops in a row under the words all different, all okay', S1)),
        dict(title='Differences, not defects', text='Words like “disorder” and “deficit” can sting. You get to choose the words that fit you, like “ADHDer”, “autistic” or “person with ADHD”. Tell me which you prefer and I’ll use them.',
             say='“My brain works differently, and that’s okay.”',
             art=svg(person(90, 184, 0.86, None, 'heart', 'content') + card(170, 50, 120, 100, '#FFFFFF', 14) + t(230, 82, 'my words', 13, A1, 800) + lines(190, 104, 80, 3, 16, '#D7E8E0', 6),
                     'A content water drop next to a card titled my words', S1)),
        dict(title='A lot of the strain comes from the world', text='Bright offices, long meetings, rigid timetables and judgement from others all add pressure. Feeling stressed or worn out by that makes sense. It isn’t proof that something is wrong with you.',
             art=svg(person(110, 184, 0.84, None, 'heart', 'frustrated') + ''.join(chip(240, 44 + k * 36, w, '#FFFFFF', C['clay'], 11) for k, w in enumerate(['bright lights', 'long meetings', 'judgement', 'rigid rules'])),
                     'A frustrated water drop with labels: bright lights, long meetings, judgement, rigid rules', S1)),
        dict(title='Find your strengths', text='Notice what you’re good at and what lights you up: maybe creativity, humour, deep focus on things you love, fairness, energy or seeing patterns others miss. We’ll build on these.',
             art=svg(person(100, 184, 0.86, None, 'up', 'joyful') + ''.join(f'<path d="M{x},{y} l4,10 l11,1 l-8,7 l3,11 l-10,-6 l-10,6 l3,-11 l-8,-7 l11,-1 Z" fill="{C["sun"]}"/>' for x, y in ((220, 50), (260, 90), (210, 120))),
                     'A joyful water drop with three gold stars', S1)),
        dict(title='Change the environment, not just yourself', text='Small changes around you can make a big difference: noise-cancelling headphones, written instructions, movement breaks, a different seat, or asking for adjustments at work or school.',
             art=svg(person(100, 184, 0.84, None, 'hold', 'tranquil') + headphones(100, 122, 1.5, A1) + chip(236, 70, 'quiet space', '#FFFFFF', A1) + chip(236, 110, 'written steps', '#FFFFFF', A1) + chip(236, 150, 'movement breaks', '#FFFFFF', A1),
                     'A calm water drop wearing headphones with ideas: quiet space, written steps, movement breaks', S1)),
        dict(title='Be on your own side', text='Many people have spent years being criticised. Notice the harsh “not good enough” story when it shows up, and try speaking to yourself the way you’d speak to a good friend.',
             say='“Of course this is hard. I’m doing my best with a brain that works differently.”',
             art=svg(person(110, 184, 0.86, None, 'heart', 'loving') + heart(110, 140, 0.8, '#FFFFFF') + cloud(230, 76, 140, 56, '#FFFFFF', (150, 100), 'I’m on\nmy side.', 13),
                     'A loving water drop hugging itself, thinking I’m on my side', S1)),
    ],
    together='We’ll talk about the words you like, what your brain is great at, and where the world makes things harder. Then we’ll mix skills with practical changes that fit your life.',
    home=['Write down three of your strengths', 'Notice one thing in your surroundings that drains you, and one small fix', 'Catch the “not good enough” story and name it', 'Spend time with someone who gets you'],
)
_insert(brain, None, ['ACT', 'ADHD', 'Values'])

# ───────────────────────── Attention training ladder
S2, A2 = '#E1EDF2', C['sea']
ATT_EASY = [('Dropping anchor', 'Notice, come back into your body, engage with the world.'), ('Mindful stretching', 'Stretch slowly and notice every sensation.'),
            ('Mindful walking or moving', 'Feel your feet and the movement of your body.'), ('Noticing what you can see or hear', 'Pick five things to see, or five sounds.'),
            ('Mindful eating or drinking', 'One sip or bite, with full attention.'), ('Muscle mindfulness', 'Tense and release, noticing each muscle group.'),
            ('A pleasant activity, mindfully', 'Music, a shower, stroking a pet, with full attention.')]
ATT_HARD = [('A boring or hard task, mindfully', 'Washing up or filing, noticing every detail.'), ('Mindful breathing', 'Sit and follow the breath for a few minutes.'),
            ('Body scan', 'Move your attention slowly through your body.'), ('Watching your thoughts', 'Notice thoughts come and go, like cars passing.'),
            ('Watching your feelings', 'Notice an emotion, where it is and how it moves.')]
att = dict(
    slug='attention-training', group='found', accent=A2, soft=S2,
    title='Training Your Attention', short='A gentle ladder of practices, from easier to harder.',
    tagline='Attention is like a muscle: it gets stronger with practice. Start with the easier exercises that involve movement and the senses, then build up to still, quiet ones when you’re ready.',
    time='2 to 10 minutes a day', best='Trouble getting started, drifting off, losing focus, restless mind',
    hero=svg(stairs(40, 180, 5, 44, 26, A2) + person(68, 150, 0.36, None, 'up', 'excited') + flag(262, 96, C['sun']) + t(150, 40, 'a step at a time', 13, A2, 800),
             'A small water drop climbing a staircase towards a flag', S2),
    what='When it’s hard to start paying attention or to keep it there, practising attention skills helps. Most people find it easier to begin with practices that involve moving or using the senses, and harder to sit still and watch their inner world. But everyone is different, so treat this ladder as a loose guide and find your own starting step.',
    when=['Your mind wanders off every few seconds', 'You find it hard to get started on things', 'Sitting still to meditate feels impossible', 'You want to feel more present with people'],
    steps=[
        dict(title='Start where it’s easier', text='Choose an exercise with movement or the senses, like mindful stretching, walking, or noticing five things you can hear. These give your attention something to hold onto.',
             art=svg(person(110, 184, 0.86, None, 'up', 'content') + ear(230, 80, 1.4) + t(230, 150, 'five sounds', 13, A2, 800), 'A stretching water drop next to an ear and the words five sounds', S2)),
        dict(title='Keep it short', text='One to three minutes is plenty to begin. A short practice you actually do beats a long one you avoid.',
             art=svg(person(100, 184, 0.84, None, 'hold', 'tranquil') + clock(230, 96, 40, '#FFFFFF', A2, (0, -0.5), (0.35, 0.0), (0, 90, '#CFE1EA')) + t(230, 160, '2 minutes', 13, A2, 800), 'A calm water drop and a clock showing a short time', S2)),
        dict(title='Notice drifting, then come back', text='Your attention will wander. That’s not failing, that’s the practice. Each time you notice and gently come back, you’re building the muscle.',
             say='“Drifted off. Coming back.”',
             art=svg(person(100, 184, 0.86, None, 'heart', 'interested') + curve_arrow('M180,140 C200,40 290,40 280,120', (280, 120), 100, A2) + cloud(250, 150, 80, 34, '#FFFFFF', None, 'back', 12),
                     'An interested water drop with a curved arrow going away and coming back', S2)),
        dict(title='Climb a step when ready', text='Once the easier ones feel familiar, try a slightly harder one: a boring task done mindfully, a short breathing practice, or a body scan.',
             art=svg(stairs(60, 180, 4, 50, 30, A2) + person(140, 120, 0.4, None, 'up', 'excited') + chip(250, 56, 'body scan', '#FFFFFF', A2), 'A water drop stepping up a staircase towards a body scan label', S2)),
        dict(title='Build your ladder', text='Use the list below to pick a couple of easier practices and one to work towards. Tick what feels right for you, not what you think you “should” do.',
             art=svg(card(90, 26, 140, 150, '#FFFFFF', 14) + t(160, 52, 'My ladder', 13, C['ink'], 800) + ''.join(check(112, 78 + k * 26, 1.0, A2, k < 2) + f'<line x1="126" y1="{78+k*26}" x2="206" y2="{78+k*26}" stroke="#D8E6EC" stroke-width="6" stroke-linecap="round"/>' for k in range(4)),
                     'A card titled my ladder with two ticked items', S2)),
    ],
    together='We’ll try a couple of practices together, notice which feel easier for you, and agree on one short practice for the week.',
    home=['Do one short practice each day', 'Pair it with something you already do, like brushing teeth', 'Notice and come back, without telling yourself off', 'Try one step harder after a week or two'],
    extra=section('ladder', 'Build your attention ladder', 'Tick a few easier practices to start with and one harder one to build towards. Your list stays on this device.',
                  pick('attention', [('Easier for most people', ATT_EASY), ('Harder for most people', ATT_HARD)], 'My ladder', 'Tick a few practices to build your ladder.', 'My own practice', 'e.g. mindful colouring'), CREDIT),
)
_insert(att, 'dropping-anchor', ['ACT', 'ADHD', 'Mindfulness'])

# ───────────────────────── Hyperfocus vs flow
S3, A3 = '#F3E8DA', '#C27F45'
hyper = dict(
    slug='hyperfocus-and-flow', group='do', accent=A3, soft=S3,
    title='Hyperfocus and Flow', short='Enjoy deep focus, and learn to step out of it when you need to.',
    tagline='Getting completely absorbed in something can be wonderful. It only becomes a problem when you can’t step out, and other important things get missed.',
    time='5 minutes to learn, a few seconds to use', best='Losing hours to games, scrolling or projects, forgetting to eat, missing appointments',
    hero=svg(person(100, 184, 0.86, None, 'hold', 'interested') + phone(152, 150, 0.7) + clock(240, 90, 40, '#FFFFFF', A3, (0.3, -0.5), (0.0, 0.6)) + t(240, 158, 'where did the time go?', 11, A3, 800),
             'A focused water drop holding a phone, next to a clock and the words where did the time go?', S3),
    what='Almost everyone gets deeply absorbed sometimes: in a game, a book, a hobby or an exciting project. That’s not a disorder, and it’s often a gift. People call it “flow” when it’s easy to step out of, and “hyperfocus” when it’s hard to stop, and you lose track of food, sleep, people or plans. The labels overlap a lot. What matters is whether you can shift your attention when you choose to.',
    when=['You lose hours without noticing', 'You forget to eat, drink or sleep when absorbed', 'People complain they can’t get your attention', 'You want to use your deep focus on purpose'],
    steps=[
        dict(title='Deep focus is a strength', text='Being able to get lost in something you love is valuable. We don’t want to get rid of it. We want you to be able to choose where it goes.',
             art=svg(person(120, 184, 0.9, None, 'up', 'joyful') + f'<circle cx="240" cy="100" r="44" fill="{A3}" opacity=".25"/>' + t(240, 106, 'in the zone', 13, A3, 800), 'A joyful water drop next to a glowing circle labelled in the zone', S3)),
        dict(title='Notice the cost', text='Ask: is this absorption costing me anything that matters? Missed meals, sleep, people waiting, deadlines? If not, enjoy it. If so, it’s worth a plan.',
             art=svg(person(90, 184, 0.84, None, 'heart', 'confused') + ''.join(chip(230, 50 + k * 34, w, '#FFFFFF', C['clay'], 11) for k, w in enumerate(['skipped lunch', 'late to bed', 'missed a call', 'deadline'])),
             'A confused water drop with labels: skipped lunch, late to bed, missed a call, deadline', S3)),
        dict(title='Set an exit before you go in', text='Before you start, decide when you’ll stop and set an alarm, or ask someone to tap you on the shoulder. A timer on the other side of the room helps, because you have to get up.',
             say='“I’ll play until the 7 o’clock alarm, then make dinner.”',
             art=svg(person(100, 184, 0.84, None, 'point', 'content') + clock(236, 96, 42, '#FFFFFF', A3, (0, -0.6), (0.0, 0.5)) + t(236, 160, 'alarm set', 13, A3, 800), 'A water drop pointing to a clock with an alarm set', S3)),
        dict(title='Step out gently', text='When it’s time, pause, take a breath, and notice your body: hungry? thirsty? stiff? Stand up and stretch before switching. Expect a pull to keep going, and make room for it.',
             art=svg(person(110, 184, 0.88, None, 'up', 'tranquil') + arrow(180, 110, 270, 110, A3, 3) + t(226, 96, 'stretch, then switch', 12, A3, 800), 'A stretching water drop with an arrow: stretch, then switch', S3)),
        dict(title='Point it at what matters', text='Use your focus on purpose. Save absorbing tasks for times when you have room, and use interest, music or a deadline to help you get into flow with important things.',
             art=svg(person(100, 184, 0.86, None, 'point', 'excited') + compass(230, 100, 40, '#FFFFFF', A3), 'An excited water drop pointing at a compass', S3)),
    ],
    together='We’ll look at when deep focus helps you and when it costs you, and plan simple exits that fit your day.',
    home=['Set one exit alarm before a long session', 'Keep water and a snack nearby', 'Notice the pull to keep going, and name it', 'Plan one flow block for something that matters'],
)
_insert(hyper, 'time-blindness', ['ACT', 'ADHD', 'Getting things done', 'Mindfulness'])

# ───────────────────────── Planning
S4, A4 = '#E9F0DD', C['moss']
PLAN = [('A simple to-do list', 'On paper, a whiteboard or your phone.'), ('Colour code it', 'Red = today, yellow = tomorrow, green = later this week. Or use 1, 2, 3.'),
        ('A short project list', '5 to 7 projects for the week, with tasks under each.'), ('A calendar', 'Paper or digital, with a colour or number code.'),
        ('Urgent / important grid', 'Sort tasks into four boxes by urgency and importance.'), ('Sticky notes on one board', 'Keep them all in one place, not all over the house.'),
        ('Goblin Tools (free app)', 'Its Magic To-Do breaks big tasks into small steps.'), ('Ask someone for a reminder', '“Could you nudge me half an hour before we leave?”'),
        ('Share a calendar', 'Sync with a partner, friend or colleague.'), ('A review routine', 'Check your list at breakfast, lunch and late afternoon.')]
plan = dict(
    slug='planning-made-gentle', group='do', accent=A4, soft=S4,
    title='Planning, Gently', short='Plan, prioritise and organise, one small step at a time.',
    tagline='There are endless planners, apps and systems, and just researching them can be overwhelming. Go slowly, keep it simple, and find the one small thing that works for you.',
    time='10 minutes to set up, a minute or two each day', best='Forgetting things, feeling scattered, too many tasks, planner overwhelm',
    hero=svg(person(80, 184, 0.8, None, 'hold', 'content') + card(150, 34, 140, 140, '#FFFFFF', 14) + t(220, 58, 'To do', 14, C['ink'], 800)
             + ''.join(f'<rect x="166" y="{74+k*26}" width="12" height="12" rx="3" fill="{c}"/><line x1="186" y1="{80+k*26}" x2="270" y2="{80+k*26}" stroke="#E6EEDB" stroke-width="6" stroke-linecap="round"/>' for k, c in enumerate(['#E38A82', '#E9B949', '#86A789', '#86A789'])),
             'A content water drop beside a colour-coded to-do list', S4),
    what='Planning and organising are skills that can grow little by little. The goal isn’t a perfect system. It’s a simple one you’ll actually look at. Many people do best with a plain to-do list, a bit of colour, a calendar, and help from people around them. If perfectionism kicks in, that’s a sign to make it even simpler.',
    when=['You often forget things or double-book', 'Your to-do list is endless and scary', 'You’ve tried lots of apps and dropped them all', 'You feel scattered and don’t know where to start'],
    steps=[
        dict(title='Go slow and keep it simple', text='Pick one small tool to try for a week. Not five. If it starts to feel stressful, make it smaller.',
             say='“Little by little does the trick.”',
             art=svg(person(110, 184, 0.88, None, 'heart', 'tranquil') + chip(236, 80, 'one tool', '#FFFFFF', A4, 14) + chip(236, 120, 'one week', '#FFFFFF', A4, 14), 'A calm water drop with labels: one tool, one week', S4)),
        dict(title='Lean on people', text='Asking for help is a real planning skill. Ask for a reminder, share a calendar, or ask a colleague to help you sort a task. If thoughts like “I shouldn’t need help” show up, notice them and ask anyway.',
             art=svg(person(100, 184, 0.84, None, 'reach', 'insecure') + person(220, 184, 0.84, None, 'open', 'loving', flip=True) + phone(160, 70, 0.8), 'One water drop asking another for help, with a phone between them', S4)),
        dict(title='Colour your list', text='Mark each item: red for today, yellow for tomorrow, green for later in the week. No colours? Use 1, 2 and 3.',
             art=svg(''.join(f'<rect x="70" y="{44+k*44}" width="180" height="32" rx="12" fill="#FFFFFF"/><circle cx="92" cy="{60+k*44}" r="9" fill="{c}"/>' + t(170, 65 + k * 44, w, 12, C['ink'], 700) for k, (c, w) in enumerate([('#E38A82', 'today'), ('#E9B949', 'tomorrow'), ('#86A789', 'later this week')])),
             'Three list items marked red for today, yellow for tomorrow and green for later this week', S4)),
        dict(title='Keep it in one place', text='Sticky notes all over the house get lost. Put them on one small whiteboard, or keep one list and one calendar.',
             art=svg(card(90, 36, 140, 120, '#FFFFFF', 10, A4) + ''.join(f'<rect x="{104+(k%3)*40}" y="{52+(k//3)*46}" width="34" height="34" rx="4" fill="{c}"/>' for k, c in enumerate(['#F7E7B4', '#F4D9CB', '#CFE1EA', '#DCE8D5', '#F7E7B4', '#E6DCEA'])),
             'A whiteboard with six sticky notes kept together', S4)),
        dict(title='Build a review routine', text='A system only works if you look at it. Link a quick check to something you already do: breakfast, opening your laptop, lunch, or late afternoon.',
             art=svg(person(90, 184, 0.84, None, 'hold', 'content') + ''.join(chip(230, 56 + k * 40, w, '#FFFFFF', A4) for k, w in enumerate(['breakfast', 'lunch', 'late afternoon'])), 'A water drop with check-in times: breakfast, lunch, late afternoon', S4)),
    ],
    together='We’ll look at what you already use, what’s worked before, and pick one small change to try. Then we’ll check in on it next time.',
    home=['Try one tool for one week', 'Ask one person for one reminder', 'Review your list at a set time each day', 'If it gets stressful, make it simpler'],
    extra=section('tools', 'Pick one or two to try', 'Tick the ideas you’d like to try. Start small: one or two is plenty.',
                  pick('planning', [('', PLAN)], 'I’ll try', 'Tick one or two ideas to try this week.', 'My own idea', 'e.g. alarms on my watch'), CREDIT + ' Goblin Tools is a free app at goblin.tools.'),
)
_insert(plan, 'doable-tasks', ['ACT', 'ADHD', 'Getting things done'])

# ───────────────────────── Online learning and study
S5, A5 = '#E3ECEF', C['deep']
STUDY = [
    ('Move your body', [('Stretch breaks', ''), ('Walking breaks', ''), ('Exercise breaks', ''), ('Stand up to watch videos', ''), ('Sit on an exercise ball', ''), ('Walk slowly while watching on your phone', '')]),
    ('Set up your space', [('Tidy the desk first', ''), ('Phone off or in another room', ''), ('Comfortable chair and screen height', ''), ('Lighting that suits you, bright or dim', ''), ('Headphones, focus music or brown noise', ''), ('A scent you like', ''), ('Try a library, café or outdoors', '')]),
    ('Make it stick', [('Watch 2–4 minutes, pause, summarise aloud', ''), ('Repeat key points out loud', ''), ('Take notes with pen and paper', ''), ('Print things out', ''), ('Flash cards', ''), ('Mind maps', ''), ('Write questions to test yourself', ''), ('Practise the skill, don’t just read', '')]),
    ('Do it with others', [('Find a study buddy', ''), ('Watch together and talk about it after', '')]),
    ('Look after yourself', [('Coffee, tea or snack breaks', ''), ('Study when your energy is best', '')]),
]
study = dict(
    slug='online-study', group='do', accent=A5, soft=S5,
    title='Studying Online', short='Set up your space and your habits so screen learning sticks.',
    tagline='Online courses can be great for ADHDers: you can pause, rewind, and study when your focus is best. A few changes to how and where you learn can make it much easier.',
    time='10 minutes to set up', best='Online courses, training videos, studying at a screen, zoning out during lectures',
    hero=svg(card(150, 50, 140, 90, '#FFFFFF', 10, A5) + f'<path d="M210,82 L234,96 L210,110 Z" fill="{A5}"/>' + f'<rect x="190" y="140" width="60" height="8" rx="4" fill="{A5}"/>'
             + person(84, 184, 0.8, None, 'up', 'interested'),
             'A water drop stretching next to a laptop playing a video', S5),
    what='Sitting still in front of a screen is hard for lots of brains. The good news is that online learning is flexible. You can move, pause, take notes your way and study at your best time. Pick a few ideas from the list below and experiment to find what works for you.',
    when=['You zone out during online lectures or videos', 'You get to the end of a module and remember nothing', 'Studying at home is full of distractions', 'There’s no textbook, only screens'],
    steps=[
        dict(title='Use what’s good about online', text='You can pause, rewind, rewatch and choose when you study. Plan your learning for the time of day when your focus is best.',
             art=svg(card(80, 50, 160, 100, '#FFFFFF', 12, A5) + f'<rect x="140" y="80" width="10" height="34" rx="3" fill="{A5}"/><rect x="160" y="80" width="10" height="34" rx="3" fill="{A5}"/>' + t(160, 172, 'pause, rewind, rewatch', 13, A5, 800), 'A screen with a pause button and the words pause, rewind, rewatch', S5)),
        dict(title='Move while you learn', text='Stand up, stretch, walk while listening, or sit on an exercise ball. Movement often helps attention rather than getting in the way.',
             art=svg(person(110, 184, 0.88, None, 'up', 'excited') + phone(230, 100, 1.0) + t(230, 160, 'walk and watch', 12, A5, 800), 'An excited water drop moving, next to a phone', S5)),
        dict(title='Learn in small bites', text='Watch for 2 to 4 minutes, pause, stretch, then say aloud or write down what you just learned. Then watch the next bit.',
             say='“So the main point there was…”',
             art=svg(''.join(f'<rect x="{22+k*96}" y="80" width="84" height="40" rx="10" fill="#FFFFFF"/>' + t(64 + k * 96, 105, w, 12, A5, 800) for k, w in enumerate(['watch 3 min', 'pause', 'summarise'])) + arrow(107, 100, 117, 100, A5, 2) + arrow(203, 100, 213, 100, A5, 2),
                     'Three boxes: watch three minutes, pause, summarise', S5)),
        dict(title='Make notes your way', text='Pen and paper, mind maps, flash cards, slides, or questions to test yourself later. Doing something with the information helps it stick.',
             art=svg(card(60, 40, 110, 120, '#FFFFFF', 10) + lines(76, 66, 78, 4, 22, '#D5E2E8', 6) + f'<circle cx="236" cy="100" r="22" fill="{A5}" opacity=".3"/>' + ''.join(f'<line x1="236" y1="100" x2="{236+dx}" y2="{100+dy}" stroke="{A5}" stroke-width="3"/><circle cx="{236+dx}" cy="{100+dy}" r="10" fill="#FFFFFF" stroke="{A5}" stroke-width="2"/>' for dx, dy in ((-50, -40), (50, -40), (-50, 44), (50, 44))),
                     'Handwritten notes and a mind map', S5)),
        dict(title='Learn with someone', text='A study buddy, in person or on a video call, makes it easier to start and more fun to finish. Watch together or talk it over afterwards.',
             art=svg(person(100, 184, 0.84, None, 'open', 'joyful') + person(220, 184, 0.84, None, 'wave', 'interested', flip=True), 'Two water drops studying together', S5)),
    ],
    together='We’ll look at how you study now, and pick a few changes to try for your next module.',
    home=['Pick three ideas from the list and try them this week', 'Use the watch, pause, summarise rhythm', 'Put your phone in another room', 'Notice which place helps you focus best'],
    extra=section('kit', 'Build your study kit', 'Tick the ideas you want to try. Your kit stays on this device.',
                  pick('study', STUDY, 'My study kit', 'Tick a few ideas to build your kit.', 'My own idea', 'e.g. fidget toy'), CREDIT),
)
_insert(study, 'planning-made-gentle', ['ACT', 'ADHD', 'Getting things done'])

# ───────────────────────── Masking
S6, A6 = '#ECE5F3', C['plum']
MASK = [('key', 'Where do I mask?', 'Places or people where you hide parts of yourself.', 'e.g. at work meetings, with my in-laws'),
        ('how', 'How do I mask?', 'What you do to fit in.', 'e.g. force eye contact, rehearse what to say, hide my stimming'),
        ('cost', 'What does it cost me?', 'Tiredness, loneliness, burnout, not getting needs met…', 'e.g. I’m exhausted after work'),
        ('safe', 'Where can I be myself?', 'People or places where you feel at ease.', 'e.g. with my best friend, at my art class'),
        ('step', 'One small, safe step', 'A gentle way to unmask a little, somewhere safe.', 'e.g. tell my friend what I really think about the film')]
mask = dict(
    slug='masking-and-unmasking', group='rel', accent=A6, soft=S6,
    title='Masking and Unmasking', short='Choose when, where and with whom you take the mask off.',
    tagline='Everyone wears a mask sometimes. But hiding who you are all day can be exhausting. The goal isn’t to never mask. It’s to choose, flexibly and safely.',
    time='15 minutes to reflect', best='Exhaustion after social time, burnout, feeling no one knows the real you',
    hero=svg(person(110, 184, 0.9, None, 'hold', 'content') + f'<ellipse cx="226" cy="96" rx="40" ry="48" fill="#FFFFFF"/>'
             + f'<path d="M206,86 q8,-8 16,0 M232,86 q8,-8 16,0" stroke="{C["ink"]}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M208,112 q18,16 36,0" stroke="{C["ink"]}" stroke-width="3" fill="none" stroke-linecap="round"/>'
             + f'<line x1="186" y1="96" x2="150" y2="120" stroke="{A6}" stroke-width="2"/>',
             'A water drop holding a smiling mask to one side', S6),
    what='Masking means hiding your real thoughts, feelings or natural ways of being, to fit in or avoid judgement. We all do it a bit, and sometimes it’s useful. For many ADHD and autistic people, it becomes constant: forcing eye contact, rehearsing scripts, copying others, hiding stims. That can lead to burnout, anxiety, shame and loneliness. The antidote isn’t to rip the mask off. It’s to learn to mask and unmask flexibly, in ways that build the life you want.',
    when=['You feel drained after being around people', 'You rehearse conversations or copy how others act', 'Nobody seems to know the real you', 'You’re thinking about telling people about your diagnosis'],
    steps=[
        dict(title='Masking makes sense', text='Masking is a way of protecting yourself. If you’ve been judged, teased or rejected for being yourself, of course you learned to hide. Be kind to the part of you that does it.',
             art=svg(person(110, 184, 0.88, None, 'heart', 'insecure') + heart(230, 96, 1.3, A6) + t(230, 160, 'it kept me safe', 12, A6, 800), 'An unsure water drop beside a heart and the words it kept me safe', S6)),
        dict(title='Notice the cost', text='When masking takes over, it can cost energy, closeness, support and your sense of who you are. Notice where it’s costing you the most.',
             art=svg(person(100, 184, 0.86, None, 'down', 'disappointed') + ''.join(chip(236, 54 + k * 34, w, '#FFFFFF', A6, 11) for k, w in enumerate(['exhausted', 'lonely', 'burnt out', 'unseen'])), 'A tired water drop with labels: exhausted, lonely, burnt out, unseen', S6)),
        dict(title='Find yourself', text='If you’ve masked for a long time, you might not be sure who you are underneath. Explore your values, strengths, passions and interests. Notice the harsh “not good enough” story and meet it with kindness.',
             art=svg(person(110, 184, 0.88, None, 'up', 'interested') + compass(236, 96, 38, '#FFFFFF', A6), 'A curious water drop next to a compass', S6)),
        dict(title='Find your people', text='Who do you feel at ease with? Who shares your interests and “gets” you? Spend more time with them. These are the safest places to unmask.',
             art=svg(person(90, 184, 0.78, None, 'open', 'joyful') + person(170, 184, 0.72, None, 'wave', 'loving') + person(250, 184, 0.76, None, 'up', 'content'), 'Three happy water drops together', S6)),
        dict(title='Find your path, one small step', text='Unmask in small ways, somewhere safe. Share a real opinion with a friend. Make less eye contact if it strains you. Tell a trusted manager that you find it hard to focus. You decide how far, with whom, and when.',
             art=svg(stairs(50, 180, 4, 46, 24, A6) + person(76, 156, 0.4, None, 'open', 'content') + chip(220, 50, 'a little at a time', '#FFFFFF', A6), 'A water drop on the first of a few small steps', S6)),
        dict(title='Find your voice', text='Practise asking for what you need, saying no, and setting boundaries. These skills take time, and they make it easier to be yourself around others.',
             say='“I focus better when I can take notes instead of looking at you. Is that okay?”',
             art=svg(person(110, 184, 0.88, None, 'point', 'excited') + cloud(232, 80, 140, 56, '#FFFFFF', (150, 110), 'This is what\nI need.', 13), 'A water drop speaking up: this is what I need', S6)),
        dict(title='Expect wobbles and go gently', text='Taking off armour feels exposed, so anxiety is normal. You don’t have to unmask at all if you don’t want to, and no one should push you. Unhook from anxious thoughts, make room for the feelings, and be kind to yourself.',
             art=svg(person(110, 184, 0.88, None, 'heart', 'anxious') + cloud(232, 80, 140, 56, '#FFFFFF', (150, 110), 'Scary, and\nworth it.', 13), 'An anxious water drop thinking: scary, and worth it', S6)),
    ],
    together='We’ll map where you mask, what it costs, and where you feel safest. Then we’ll choose one small, safe step, and practise what you might say.',
    home=['Notice one moment you mask this week, without judging it', 'Spend time with someone you can be yourself with', 'Try one small, safe step', 'Be kind to yourself afterwards'],
    extra=section('mymap', 'My masking map', 'Write as much or as little as you like. This stays on this device.',
                  writer('masking', MASK), CREDIT),
)
_insert(mask, 'triangle-of-love', ['ACT', 'ADHD', 'Relationships', 'Values'])

# ───────────────────────── Enrich Values and Doable Tasks
for s in SKILLS:
    if s['slug'] == 'values' and not any(st['title'] == 'Values or rules?' for st in s['steps']):
        acc = s['accent']
        s['steps'].insert(1, dict(
            title='Start from what you enjoy', text='Not sure what your values are? Start with questions. Who do you care about? What do you enjoy? When do you feel most like yourself? What would people see on a video of you at your best? The qualities you bring to those moments point to your values.',
            say='“When I’m cooking for friends, I’m generous, playful and relaxed.”',
            art=svg(person(100, 184, 0.86, None, 'up', 'joyful') + ''.join(chip(236, 56 + k * 38, w, '#FFFFFF', acc) for k, w in enumerate(['Who matters?', 'What do I enjoy?', 'When am I me?'])),
                    'A joyful water drop with three questions: who matters, what do I enjoy, when am I me', s['soft'])))
        s['steps'].insert(5, dict(
            title='Values or rules?', text='A value can usually be said in a word or two, like kind, brave or fair. A rule needs a whole sentence, often with should, must or always: “I must always be kind or I’m a bad person.” If a value starts to feel heavy, rigid or shaming, it has probably turned into a rule. Hold it lightly again.',
            art=svg(chip(90, 70, 'kind', '#FFFFFF', acc, 15) + chip(90, 120, 'brave', '#FFFFFF', acc, 15) + t(90, 168, 'values', 13, acc, 800)
                    + card(170, 52, 130, 90, '#FFFFFF', 12) + t(235, 84, 'I must always', 12, C['ink'], 700) + t(235, 104, 'be kind or', 12, C['ink'], 700) + t(235, 124, 'I’m bad.', 12, C['ink'], 700) + t(235, 168, 'a rule', 13, C['grey'], 800),
                    'Value words kind and brave on one side, and a rigid rule on the other', s['soft'])))
    if s['slug'] == 'doable-tasks' and not any(st['title'] == 'Start with kindness' for st in s['steps']):
        acc = s['accent']
        s['steps'].insert(0, dict(
            title='Start with kindness', text='Before the practical stuff: struggling to start or finish things is common, and it isn’t laziness. Notice harsh self-judgement or perfectionist rules, and treat yourself the way you’d treat a friend. If you’re exhausted or in pain, plan in rest and pacing too.',
            say='“This is hard for me, and that’s okay. Let’s find a way in.”',
            art=svg(person(110, 184, 0.88, None, 'heart', 'loving') + heart(232, 96, 1.4, acc), 'A water drop hugging itself next to a heart', s['soft'])))
        s['steps'].append(dict(
            title='Find where you’re stuck', text='Check the HARD barriers. Hooked by perfectionism or rigid rules? Practise unhooking and dropping anchor. Avoiding discomfort? Make room for the feelings. Lost touch with why it matters? Reconnect with your values. Goal too big or vague? Make it smaller and clearer. You won’t need every tool every time.',
            art=svg(''.join(chip(80 + (k % 2) * 160, 66 + (k // 2) * 60, w, '#FFFFFF', acc, 12) for k, w in enumerate(['Hooked → unhook', 'Avoiding → make room', 'Remote → values', 'Doubtful → smaller'])),
                    'Four labels: hooked to unhook, avoiding to make room, remote to values, doubtful to smaller', s['soft'])))
