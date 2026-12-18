"""Pages and additions from Renee's 'Professional and Praxis Toolbox / 05_Modalities, Trainings & Seminars' notes:
session-ready playbooks (DBT STOP, mini chain analysis, ACT leaves on a stream and physicalizing, passengers on the bus,
MI importance/confidence ruler, CBT behavioural activation, somatic orienting, tree of capacity, couple cycle mapping,
grief dual-process, EXA worry sequence, drawing the breath), the Teen Task Starter handout and the Stanley-Brown
Safety Planning training. Wording is our own, written for clients."""
from illus import *
from skills import SKILLS, TAGS, G, TAG_ORDER, APPROACH
from widgets import section, pick, writer
import dbt
import exa
from exa import paper, pencil, scribble, outline

PAGES = []


def place(entry, after=None, group_end=None):
    if any(s['slug'] == entry['slug'] for s in SKILLS):
        return
    TAGS[entry['slug']] = entry['tags']
    if after:
        idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == after) + 1
    else:
        idx = max(i for i, s in enumerate(SKILLS) if s['group'] == group_end) + 1
    SKILLS.insert(idx, entry)


def find(slug):
    return next(s for s in SKILLS if s['slug'] == slug)


SAFETY_HELP = '''
  <section class="wrap helplines" aria-labelledby="help-h-{slug}">
    <div class="help-card">
      <div class="help-urgent">
        <h2 id="help-h-{slug}">If you are in danger right now</h2>
        <p>Call <a href="tel:911"><b>911</b></a>, or go to your nearest emergency department. You can call or text <a href="tel:988"><b>988</b></a> (Suicide &amp; Crisis Lifeline) any time, day or night.</p>
      </div>
      <div class="help-lines">
        <h3>Free, confidential, 24/7</h3>
        <ul>
          <li><b>988 Suicide &amp; Crisis Lifeline</b><a href="tel:988">Call or text 988</a><span>Chat at 988lifeline.org</span></li>
          <li><b>Crisis Text Line</b><a href="sms:741741">Text HOME to 741741</a><span>Free, 24/7</span></li>
          <li><b>The Trevor Project (LGBTQ+ young people)</b><a href="tel:18664887386">1-866-488-7386</a><span>Or text START to 678-678</span></li>
        </ul>
        <p class="help-note">Share your plan with me and with someone you trust, and keep it where you can find it fast.</p>
      </div>
    </div>
  </section>'''

# ───────────────────────── 1. My Safety Plan
S, A = '#E7EEF3', '#3F6E8C'
PLAN = [
    ('signs', '1. My warning signs', 'Thoughts, feelings, situations or behaviours that tell me a crisis may be starting', 'e.g. not sleeping, pulling away from people, thinking “what’s the point”'),
    ('self', '2. Things I can do on my own to take my mind off things', 'Without contacting anyone', 'e.g. a hot shower, my playlist, walking the dog, the doodle pad'),
    ('places', '3. People and places that help me feel better or distracted', 'Not to talk about the crisis, just to be around others', 'e.g. the café on Main St, my cousin Ana, the library'),
    ('ask', '4. People I can ask for help', 'Names and numbers', 'e.g. Mum 555-0101, my friend Jo 555-0102'),
    ('pros', '5. Professionals and services I can contact', 'Therapist, doctor, crisis lines, emergency', 'e.g. my therapist (office hours), 988, nearest emergency department'),
    ('space', '6. Making my space safer', 'What I can put away, lock up or give to someone, especially during a hard time', 'e.g. ask my partner to keep my medications'),
    ('reasons', '7. My reasons for living', 'People, pets, hopes, things I love', 'e.g. my sister, seeing the sea again, my cat'),
]
place(dict(
    slug='my-safety-plan', group='feel', accent=A, soft=S, tags=['Emotions'],
    title='My Safety Plan', short='A step-by-step plan, in your own words, for getting through a crisis safely.',
    tagline='In a crisis it’s hard to think clearly. A safety plan is something we write together ahead of time, so when things get dark you can just follow the steps.',
    time='Write it together: 30 to 60 minutes. Use it: any time', best='Anyone who sometimes has thoughts of suicide or harming themselves',
    hero=svg(card(70, 30, 180, 140, '#FFFFFF', 16) + ''.join(t(96, 58 + 20 * i, str(i + 1), 12, A, 900) + f'<rect x="110" y="{50 + 20 * i}" width="{110 - (i % 3) * 14}" height="9" rx="4.5" fill="#D6E3EC"/>' for i in range(6)) + heart(250, 156, 0.8, C['clay']),
             'A numbered plan with six steps and a heart', S),
    what='Thoughts of suicide often come in waves. The most intense part usually passes, even when it doesn’t feel like it will. A safety plan helps you ride out that time. It’s a short, ordered list: your warning signs, things that help, people to reach out to, and ways to make your surroundings safer. You start at step 1, and if that isn’t enough, you move to the next. Having it written down matters, because problem-solving gets much harder in a crisis.',
    when=['You sometimes have thoughts of suicide or self-harm', 'After a crisis, to be better prepared next time', 'Anyone who wants a plan for very dark moments'],
    steps=[
        dict(title='Spot your warning signs', text='What tells you a hard time is starting? A thought (“I can’t do this”), a feeling (numb, trapped), a situation (an argument, an anniversary) or something you do (not eating, isolating). Use your own words.',
             art=svg(person(100, 186, 0.86, None, 'heart', 'insecure') + chips(236, 60, 38, ['can’t sleep', 'pulling away', '“what’s the point”'], A, 11), 'A worried drop with three warning signs', S)),
        dict(title='Things you can do on your own', text='Simple things that take your mind off it for a while, without needing anyone: a shower, music, a walk, a game, a pet, a skill from these pages.',
             art=svg(person(110, 186, 0.9, None, 'hold', 'tranquil') + headphones(236, 80, 1.2) + t(236, 150, 'music, walk, shower', 12, A, 800), 'A calm drop with headphones', S)),
        dict(title='Be around people or places', text='Go somewhere with people around, or contact someone just to be with them. You don’t have to talk about how you feel.',
             art=svg(person(96, 186, 0.8, None, 'wave', 'content') + person(220, 186, 0.8, None, 'open', 'joyful', flip=True), 'Two drops spending time together', S)),
        dict(title='Ask someone for help', text='Reach out to someone you trust and tell them you’re having a hard time. Write their names and numbers down now, so you don’t have to search later.',
             say='“I’m having a really hard time. Can you stay with me for a bit?”',
             art=svg(person(100, 186, 0.86, None, 'hold', 'insecure') + phone(204, 54, 1.3) + heart(270, 70, 0.6, A), 'A drop holding a phone to call someone', S)),
        dict(title='Contact a professional or crisis line', text='Call me during office hours, your doctor, or a crisis line any time. Call or text 988. If you’re in danger, call 911 or go to the emergency department.',
             art=svg(card(70, 54, 180, 92, '#FFFFFF', 16) + t(160, 96, '988', 34, A, 900) + t(160, 130, 'call or text, any time', 12, C['ink'], 700), 'A card that says 988, call or text any time', S)),
        dict(title='Make your space safer', text='Thoughts of suicide often peak and pass. Putting distance between you and anything you could use to hurt yourself (locking it away, giving it to someone, getting rid of it) can save your life during that time. We’ll plan this together.',
             art=svg(person(100, 186, 0.86, None, 'hold', 'content') + card(182, 70, 96, 80, '#FFFFFF', 12) + f'<path d="M 214 70 v -14 a 16 16 0 0 1 32 0 v 14" fill="none" stroke="{A}" stroke-width="6"/><circle cx="230" cy="106" r="8" fill="{A}"/>',
                     'A drop next to a locked box', S)),
        dict(title='Hold on to your reasons', text='Write down what matters to you: people, pets, hopes, things you still want to do or see. Read them when things feel hopeless.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'loving') + chips(236, 60, 38, ['my sister', 'my cat', 'the sea'], A, 12), 'A loving drop with reasons for living', S)),
        dict(title='Keep it where you can reach it', text='Save a photo on your phone, keep a copy in your wallet, and share it with someone you trust. We’ll update it together whenever things change.',
             art=svg(phone(110, 46, 1.5) + card(186, 60, 90, 70, '#FFFFFF', 10) + lines(198, 80, 66, 3, 14, '#D6E3EC', 5), 'A phone and a paper copy of the plan', S)),
    ],
    together='We’ll write your plan together, in your own words, and practise using it. It’s yours, and we can change it any time.',
    home=['Keep your plan on your phone and on paper', 'Share it with one person you trust', 'Look at it when you notice a warning sign, not only in a crisis'],
    extra=section('plan', 'My safety plan', 'Fill this in with me. It’s saved only in this browser on this device. Print it or screenshot it too.', writer('safetyplan', PLAN, 'My safety plan', ' · '),
                  'Based on the Stanley-Brown Safety Planning Intervention (Dr. Barbara Stanley and Dr. Gregory Brown).') + SAFETY_HELP.replace('{slug}', 'my-safety-plan'),
), after='crisis-survival' if any(s['slug'] == 'crisis-survival' for s in SKILLS) else None, group_end='feel')
find('my-safety-plan')['group'] = find('crisis-survival')['group'] if any(s['slug'] == 'crisis-survival' for s in SKILLS) else 'feel'

# ───────────────────────── 2. STOP skill (DBT)
S, A = '#F3E6E3', '#B0503F'
STOPW = [
    ('cue', 'When I notice…', 'Your cue: a feeling, urge or situation', 'e.g. opening the message thread for the third time'),
    ('before', 'Before I…', 'The action the urge wants', 'e.g. send another angry text'),
    ('then', 'I will STOP and…', 'Your pause', 'e.g. put my phone across the room and set a ten-minute timer'),
]
place(dict(
    slug='stop-skill', group='dbt', accent=A, soft=S, tags=['DBT', 'Emotions'],
    title='The STOP Skill', short='A quick pause between a strong urge and what you do next.',
    tagline='When emotions surge, urges shout “do it now!”. STOP buys you a few seconds, so you can choose instead of react.',
    time='30 seconds to 3 minutes', best='Urges to text, yell, leave, quit, use or decide something right now',
    hero=svg(f'<path d="M 128 40 h 64 l 30 30 v 60 l -30 30 h -64 l -30 -30 v -60 z" fill="{A}"/>' + t(160, 108, 'STOP', 28, '#FFFFFF', 900) + person(262, 186, 0.6, None, 'stop', 'content'),
             'A red stop sign and a calm water drop', S),
    what='A strong urge is like a command: send it, say it, leave, now. STOP doesn’t solve the whole problem. It just helps you hold off on obeying the urge for long enough to get your choice back. It works best if you practise it before you need it.',
    when=['You feel a rush of anger, panic or hurt', 'You’re about to do something you might regret', 'You notice the same urge you’ve acted on before'],
    steps=[
        dict(title='S: Stop', text='Freeze. Don’t send, say, leave or decide anything for the next 30 seconds. Just hold still.',
             art=svg(person(110, 186, 0.9, None, 'stop', 'frustrated') + chip(236, 80, 'freeze for 30 seconds', '#FFFFFF', A, 12), 'A frustrated drop holding up a hand to freeze', S)),
        dict(title='T: Take a step back', text='Make some space. Put the phone down, step away, sit back, or say “I need a minute.” Take a slow breath.',
             art=svg(person(100, 186, 0.86, None, 'down', 'content') + arrow(190, 176, 150, 176, A, 3) + phone(220, 70, 1.2), 'A drop stepping back from a phone', S)),
        dict(title='O: Observe', text='Notice what’s happening, inside and out. What happened? What is your body doing? What feeling and urge are here? What story is your mind telling?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'tranquil') + eye(230, 64, 1.2) + chips(230, 110, 30, ['body', 'feeling and urge', 'story'], A, 11), 'A calm drop noticing body, feeling and story', S)),
        dict(title='P: Proceed mindfully', text='Ask: what do I want right now, and what next step is least likely to make this worse? Wait ten minutes, write it without sending, call someone, or come back to it later.',
             say='“What’s my goal here? What won’t make it worse?”',
             art=svg(person(100, 186, 0.86, None, 'point', 'content') + chips(236, 60, 36, ['wait 10 minutes', 'write, don’t send', 'call someone'], A, 11), 'A drop choosing a wise next step', S)),
        dict(title='Plan your cue ahead of time', text='Pick your most common hot moment and plan your STOP for it now: “When I notice…, before I…, I will STOP and…”. If ten minutes feels impossible, start with 30 seconds.',
             art=svg(card(60, 46, 200, 108, '#FFFFFF', 14) + t(160, 76, 'When I notice…', 12, A, 800) + t(160, 102, 'before I…', 12, A, 800) + t(160, 128, 'I will STOP and…', 12, A, 800), 'A card with the STOP plan', S)),
    ],
    together='We’ll rehearse STOP in session with a real situation, so your body remembers it when the urge hits.',
    home=['Write your STOP plan for one hot moment', 'Practise it once on a small urge', 'Notice what happened when you paused'],
    extra=section('stopplan', 'My STOP plan', 'This stays on this device.', writer('stopplan', STOPW, 'My STOP plan', ' '), dbt.CREDIT) + dbt.HELP.replace('{slug}', 'stop-skill'),
), after='crisis-survival', group_end='dbt')

# ───────────────────────── 3. Chain analysis (DBT)
S, A = '#EEE8F0', '#76568A'
CHAIN = [
    ('what', 'What I did', 'Describe it like a video would, without labels', 'e.g. sent 18 messages in 25 minutes'),
    ('trigger', 'What set it off', 'What happened right before? What did I see, hear, remember or assume?', 'e.g. saw he was online but hadn’t replied'),
    ('vuln', 'What made me more vulnerable that day', 'Sleep, food, illness, stress, loneliness, alcohol…', 'e.g. four hours of sleep, skipped lunch'),
    ('links', 'The links, step by step', 'Thoughts → body sensations → feelings → urges → actions', 'e.g. “he doesn’t care” → hot chest → hurt, scared → urge to make him reply'),
    ('helped', 'What it did for me right then', '', 'e.g. less uncertainty for a moment'),
    ('cost', 'What it cost me later', '', 'e.g. a fight, feeling ashamed'),
    ('next', 'Next time, at this link I’ll try…', 'Choose one early, realistic link and one skill', 'e.g. at the hot chest: STOP and put the phone in another room'),
]
place(dict(
    slug='understanding-a-hard-moment', group='dbt', accent=A, soft=S, tags=['DBT', 'Emotions', 'Thoughts'],
    title='Understanding a Hard Moment', short='Slow down what happened, link by link, to find where you could do something different.',
    tagline='Big reactions rarely come out of nowhere. They’re a chain of small links: a trigger, a thought, a feeling, an urge. Find the links, and you can find a place to break the chain.',
    time='15 minutes', best='After an outburst, a regret, or something you keep doing and want to change',
    hero=svg(''.join(f'<ellipse cx="{56 + i * 52}" cy="100" rx="28" ry="18" fill="none" stroke="{A if i != 3 else C["clay"]}" stroke-width="7"/>' for i in range(5)) + t(212, 150, 'one link to change', 12, C['clay'], 800),
             'A chain of five links with one highlighted', S),
    what='This is called a chain analysis. It isn’t about blame. It’s about understanding how something made sense moment by moment. We look at what set it off, what made you more vulnerable that day, and every link in between. Then you choose one link, early enough and realistic enough, where a skill could change the ending next time.',
    when=['After something you regret', 'A pattern keeps repeating', 'Before our session, to bring one example'],
    steps=[
        dict(title='Name what you did, like a video', text='Swap “I lost it” for what a camera would see: “I sent 18 messages in 25 minutes.” Being specific makes it easier to change.',
             art=svg(card(70, 46, 180, 108, '#FFFFFF', 14) + f'<circle cx="104" cy="100" r="18" fill="{A}"/><path d="M 98 90 L 114 100 L 98 110 Z" fill="#FFFFFF"/>' + lines(136, 84, 96, 3, 16, '#E2D8E8', 6), 'A video card describing what happened', S)),
        dict(title='Find the trigger', text='What happened just before? Something you saw, heard, remembered or assumed.',
             art=svg(person(100, 186, 0.86, None, 'heart', 'insecure') + phone(210, 60, 1.2) + t(236, 160, '“seen” but no reply', 11, A, 800), 'A worried drop looking at a phone', S)),
        dict(title='Notice what made you vulnerable', text='Poor sleep, hunger, pain, stress or loneliness can turn the volume up. They explain the reaction. They don’t mean it’s all your fault, or none of it.',
             art=svg(person(110, 186, 0.9, None, 'down', 'bored') + chips(236, 60, 38, ['4 hours’ sleep', 'skipped lunch', 'lonely'], A, 11), 'A tired drop with vulnerabilities', S)),
        dict(title='Link by link', text='Keep asking “and then what?” A thought, a body sensation, a feeling, an urge, an action. Slow down the jumps: what happened in those ten seconds?',
             art=svg(chips(90, 46, 30, ['thought', 'body', 'feeling', 'urge', 'action'], A, 11) + ''.join(arrow(90, 58 + 30 * i, 90, 70 + 30 * i, A, 2, 5) for i in range(4)) + person(230, 186, 0.8, None, 'point', 'content', flip=True), 'A drop pointing at a vertical chain of links', S)),
        dict(title='What did it do for you?', text='Every behaviour does something for us in the moment: less uncertainty, relief, distance, feeling in control. Then notice the cost later.',
             art=svg(card(40, 56, 110, 90, '#FFFFFF', 14) + card(170, 56, 110, 90, '#FFFFFF', 14) + t(95, 84, 'right then', 12, C['moss'], 800) + t(95, 112, 'relief', 12) + t(225, 84, 'later', 12, C['clay'], 800) + t(225, 112, 'a fight', 12), 'Two cards: relief right then, a fight later', S)),
        dict(title='Pick one link to change', text='Choose a link early in the chain that you could realistically interrupt. Match a skill: STOP for urges, cold water or paced breathing for a racing body, checking the facts for painful assumptions.',
             art=svg(''.join(f'<ellipse cx="{56 + i * 52}" cy="90" rx="26" ry="17" fill="none" stroke="{A if i != 1 else C["clay"]}" stroke-width="6"/>' for i in range(5)) + chip(108, 140, 'STOP here', '#FFFFFF', C['clay'], 12), 'A chain with an early link marked STOP here', S)),
        dict(title='Practise the new link', text='Picture the trigger again and rehearse the first 30 seconds of your new response. How likely are you to try it, 0 to 10? What would make it one point more likely?',
             art=svg(person(110, 186, 0.9, None, 'up', 'joyful') + meter(176, 96, 120, 7, 10, A, False) + t(236, 70, '7 out of 10', 12, A, 800), 'A cheering drop with a 7 out of 10 meter', S)),
    ],
    together='We’ll go through one chain together, kindly and slowly, and practise the new link before you leave.',
    home=['Bring one hard moment to our next session', 'Notice your vulnerabilities this week', 'Try your new link once'],
    extra=section('chain', 'My chain', 'Fill in what you can. This stays on this device.', writer('chain', CHAIN), dbt.CREDIT),
), after='stop-skill', group_end='dbt')

# ───────────────────────── 4. Leaves on a stream (ACT)
S, A = '#E6F0EA', '#3E7F63'
place(dict(
    slug='leaves-on-a-stream', group='feel', accent=A, soft=S, tags=['ACT', 'Mindfulness', 'Thoughts'],
    title='Leaves on a Stream', short='Practise noticing thoughts, and catching the moment one hooks you.',
    tagline='Picture thoughts as leaves floating by on a stream. The point isn’t to make them float away. It’s to notice when one grabs you, and come back.',
    time='5 minutes', best='Sticky self-judgements, worries, a busy mind',
    hero=svg(waves(150, '#9DCBB4', 6, 46, 0.9) + ''.join(leaf(x, y, 0.9, r, C['fern']) for x, y, r in [(80, 128, 20), (160, 118, -30), (240, 130, 50)]) + tree(276, 96, 0.7) + t(150, 54, 'thoughts floating by', 12, A, 800),
             'Leaves floating on a gentle stream under a tree', S),
    what='Thoughts like “I’m lazy” or “I’m not wanted” can steer us without us noticing. In this exercise you watch your thoughts go by, one per leaf. Sooner or later, you’ll get pulled in. That moment is the whole point: noticing it trains the difference between having a thought and buying it. It isn’t a relaxation exercise, although calm is welcome if it comes.',
    when=['A harsh thought keeps steering you', 'Your mind is busy and loud', 'After learning Unhooking, to go deeper'],
    steps=[
        dict(title='Get settled', text='Feet on the floor. Notice where your body touches the chair. Eyes closed, or resting on one spot. Notice that you’re noticing.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + ground(192, A), 'A calm drop sitting grounded', S)),
        dict(title='Picture the stream', text='Imagine sitting beside a gentle stream, under a tree. Leaves float past on the water, at their own pace.',
             art=svg(waves(150, '#9DCBB4', 6, 46, 0.9) + tree(70, 120, 0.9) + leaf(200, 130, 1, 10, C['fern']), 'A stream with a tree and a leaf', S)),
        dict(title='Put each thought on a leaf', text='Whatever shows up, a thought, feeling, image or sensation, put it on a leaf in words and watch it float by. Don’t speed it up or slow it down. Pleasant thoughts go on leaves too.',
             art=svg(waves(150, '#9DCBB4', 6, 46, 0.9) + leaf(110, 120, 1.1, 0, C['fern']) + chip(110, 84, '“I’m lazy”', '#FFFFFF', A, 12) + leaf(230, 128, 1.1, 20, C['fern']) + chip(230, 92, 'lunch?', '#FFFFFF', A, 12), 'Leaves carrying thoughts down a stream', S)),
        dict(title='Notice when you get hooked', text='At some point you’ll realise you’re off thinking, not watching. That’s it, that’s the skill. Raise a finger, notice which thought pulled you in, and gently come back to the stream.',
             art=svg(person(110, 186, 0.9, None, 'point', 'content') + t(150, 60, 'ah, hooked!', 14, A, 900) + hook(240, 80, 1.3, A), 'A drop raising a finger, noticing a hook', S)),
        dict(title='Look back', text='Which thoughts hooked you? Often judgements, worries or thoughts about the exercise itself. Did you push one away? Pushing is a kind of hook too.',
             art=svg(person(100, 186, 0.86, None, 'hold', 'content') + chips(236, 60, 38, ['judgements', 'worries', '“am I doing it right?”'], A, 11), 'A drop reflecting on which thoughts hooked it', S)),
        dict(title='Try it the other way: give a thought a shape', text='Put a sticky thought on the floor in front of you. What shape, colour and size is it? How heavy? Does it move? Then take it back gently, like a tired child, or tuck it in your pocket.',
             art=svg(person(96, 186, 0.84, None, 'open', 'content') + f'<path d="M 190 170 q 10 -50 50 -40 q 40 10 30 40 z" fill="#B49AD6" opacity=".8"/>' + t(236, 80, 'shape? colour? weight?', 11, A, 800), 'A drop looking at a thought given a soft purple shape', S)),
        dict(title='Carry it and do what matters', text='You can have the thought and still do what matters. If you like, write it on a card and carry it all week, as a thought, not as the truth.',
             say='“I can have this thought and still go.”',
             art=svg(person(110, 186, 0.9, None, 'hold', 'joyful') + card(186, 80, 96, 60, '#FFFFFF', 10) + t(234, 114, '“I’m lazy”', 11, A, 800), 'A drop carrying a thought card', S)),
    ],
    together='We’ll try the stream together for a few minutes and talk about which thoughts hooked you. If closing your eyes doesn’t feel good, keep them open.',
    home=['Practise for 3 to 5 minutes a day', 'Notice which kinds of thoughts hook you most', 'Do one thing that matters with a sticky thought along for the ride'],
    notes=True,
), after='unhooking', group_end='feel')

# ───────────────────────── 5. Passengers on the bus (ACT)
S, A = '#F4ECDD', '#B07A2E'
BUS = [
    ('passengers', 'My loudest passengers', 'Give them names', 'e.g. Not Good Enough, Something Bad Will Happen, Too Tired'),
    ('strategy', 'What I usually do with them', 'Argue? Stop the bus? Make a deal?', 'e.g. I stay home so they’ll be quiet'),
    ('sign', 'The destination sign on my bus', 'A value: a direction, not a finish line', 'e.g. being a caring friend'),
    ('trip', 'One short trip this week', 'When, where, how long', 'e.g. go to Sam’s birthday for one hour on Saturday'),
    ('reply', 'What I’ll say to the loudest passenger', '', 'e.g. “Thanks, mind. I’m driving.”'),
]
place(dict(
    slug='passengers-on-the-bus', group='found', accent=A, soft=S, tags=['ACT', 'Values', 'Thoughts'],
    title='Passengers on the Bus', short='Scary thoughts can ride along, but you’re the one driving.',
    tagline='Imagine you’re driving the bus of your life. Over the years, passengers climbed on: memories, fears, harsh thoughts. They shout directions. But they can’t grab the wheel.',
    time='15 minutes', best='When you’re waiting for fear or shame to go quiet before you live your life',
    hero=svg(f'<rect x="40" y="70" width="230" height="84" rx="20" fill="{A}"/><rect x="226" y="82" width="34" height="34" rx="6" fill="#FFF7E6"/>'
             + ''.join(f'<rect x="{60 + i * 42}" y="82" width="32" height="30" rx="6" fill="#FFF7E6"/>' for i in range(4)) + f'<circle cx="86" cy="160" r="14" fill="{C["ink"]}"/><circle cx="226" cy="160" r="14" fill="{C["ink"]}"/>'
             + head_only(243, 108, 0.28, 'content') + chip(140, 44, 'my values →', '#FFFFFF', A, 12),
             'A bus with a little water drop driving, heading towards my values', S),
    what='This ACT story brings three skills together: making room for feelings, unhooking from thoughts, and heading towards what matters. Most of us try to deal with the scary passengers by arguing with them, stopping the bus to throw them off, or making a secret deal: “If you stay quiet, I’ll go where you say.” That last one feels like it works, but it means they’re setting the route. Note: this story is for inner experiences, not for real danger from another person.',
    when=['You’re putting life on hold until you feel ready', 'You avoid things to keep fear or shame quiet', 'After the Values and Choice Point pages'],
    steps=[
        dict(title='Meet your passengers', text='Name two or three of the loudest. “Not Good Enough.” “Something Bad Will Happen.” “Too Tired.” Some passengers are kind. Some are scary.',
             art=svg(person(70, 186, 0.6, None, 'hips', 'contemptuous') + person(160, 186, 0.6, None, 'heart', 'anxious') + person(250, 186, 0.6, None, 'down', 'bored')
                     + chip(70, 44, 'Not Good Enough', '#FFFFFF', A, 10) + chip(160, 72, 'What If', '#FFFFFF', A, 10) + chip(250, 44, 'Too Tired', '#FFFFFF', A, 10), 'Three passenger drops with names', S)),
        dict(title='Notice what you usually do', text='Argue back? Stop the bus and try to throw them off? Make a deal to keep them quiet? What happens to your driving when you do?',
             art=svg(person(110, 186, 0.9, None, 'hips', 'frustrated') + chips(236, 60, 38, ['argue', 'stop the bus', 'secret deal'], A, 12), 'A frustrated drop with three strategies', S)),
        dict(title='Who’s holding the wheel?', text='Passengers can shout, but can they actually steer? Try saying “I can’t raise my hand” while raising your hand.',
             say='“I can’t raise my hand.” (raises hand)',
             art=svg(person(130, 186, 0.9, None, 'up', 'joyful') + cloud(240, 56, 130, 40, '#FFFFFF', None, 'I can’t!', 12), 'A drop raising its hand while thinking I can’t', S)),
        dict(title='Choose your destination', text='If the passengers weren’t choosing the route, what would your bus’s destination sign say? A value is a direction, like “being a caring friend”. Goals are stops on the way.',
             art=svg(f'<rect x="80" y="50" width="160" height="56" rx="10" fill="{C["ink"]}"/>' + t(160, 84, 'caring friend', 16, C['sun'], 900) + person(160, 196, 0.6, None, 'heart', 'content'), 'A destination sign reading caring friend', S)),
        dict(title='Are you willing to let them ride?', text='If heading that way means the passengers come too, loud and scary, are you willing to let them ride while you drive? Willingness is a yes or no, but you can choose a short trip.',
             art=svg(person(110, 186, 0.9, None, 'open', 'tranquil') + chip(236, 70, 'yes, for one hour', '#FFFFFF', A, 12) + chip(236, 112, 'passengers welcome', '#FFFFFF', A, 12), 'A calm drop saying yes', S)),
        dict(title='Take one short trip', text='Pick a small, specific drive towards your value this week. Predict which passenger will shout loudest, and plan what you’ll say: “Thanks, mind.”',
             art=svg(f'<rect x="40" y="90" width="150" height="56" rx="14" fill="{A}"/><circle cx="74" cy="150" r="10" fill="{C["ink"]}"/><circle cx="160" cy="150" r="10" fill="{C["ink"]}"/>' + arrow(200, 118, 280, 118, A, 4) + t(150, 70, 'Sat, 1 hour', 12, A, 800), 'A bus heading forward on a short trip', S)),
    ],
    together='We’ll name your passengers together and plan one short trip. Next time, we’ll look at who showed up and how you drove.',
    home=['Name the passenger when it shouts', 'Say “and” instead of “but”: “I’m anxious and I’m going”', 'Take your one short trip'],
    extra=section('bus', 'My bus', 'This stays on this device.', writer('bus', BUS), 'Passengers on the Bus is a classic ACT metaphor (Steven Hayes and colleagues).'),
), after='choice-point', group_end='found')

# ───────────────────────── 6. Ready for change? (MI)
S, A = '#E6EEF4', '#3D6F96'
RULER = '''<div class="ruler card-soft" data-ruler="change">
      <label class="rl-row"><b>What change are you thinking about?</b><input type="text" maxlength="80" data-rl-what placeholder="e.g. drinking less on work nights"></label>
      <div class="rl-scale">
        <h3>How important is this change to you right now?</h3>
        <input type="range" min="0" max="10" value="5" data-rl="imp" aria-label="Importance from 0 to 10"><output data-rl-out="imp">5</output>
        <p class="rl-q" data-rl-q="imp"></p>
      </div>
      <div class="rl-scale">
        <h3>If you decided to, how confident are you that you could take a first step?</h3>
        <input type="range" min="0" max="10" value="5" data-rl="conf" aria-label="Confidence from 0 to 10"><output data-rl-out="conf">5</output>
        <p class="rl-q" data-rl-q="conf"></p>
      </div>
      <p class="muted">Your answers stay on this device.</p>
    </div>'''
REASONS = [
    ('why', 'Why I’m not lower on importance', 'My own reasons for change', 'e.g. I hate the mornings after; I want my daughter to rely on me'),
    ('like', 'What I like about things as they are', 'It’s okay to be honest', 'e.g. it’s the only way I really unwind'),
    ('helped', 'What has helped me make a hard change before', '', 'e.g. telling a friend, starting small'),
    ('next', 'What, if anything, I’d like to do next', '“Nothing yet” is an okay answer', 'e.g. try two alcohol-free work nights'),
]
place(dict(
    slug='ready-for-change', group='do', accent=A, soft=S, tags=['MI', 'Values', 'Getting things done'],
    title='Ready for Change?', short='Two quick scales to explore how much a change matters to you, and how doable it feels.',
    tagline='Part of you wants to change, and part of you doesn’t. That’s normal. These two scales help you hear your own reasons, without anyone pushing you.',
    time='5 to 10 minutes', best='Feeling torn about a habit, a health change, or a big decision',
    hero=svg(t(60, 72, 'important', 12, A, 800, 'start') + meter(60, 84, 200, 7, 10, A, False) + t(60, 128, 'confident', 12, C['clay'], 800, 'start') + meter(60, 140, 200, 4, 10, C['clay'], False),
             'Two scales: importance at 7, confidence at 4', S),
    what='This comes from Motivational Interviewing. Change is easier when it’s your idea, for your reasons. Importance is about why: does this matter to you? Confidence is about how: do you believe you could do it? They can be very different. You might care a lot and still feel stuck, and that tells us where to work.',
    when=['You feel two ways about a change', 'People keep telling you what to do', 'Before setting a goal'],
    steps=[
        dict(title='Name the change', text='Pick one change you’re thinking about. It might be about health, habits, relationships or work. It should be your goal, not someone else’s.',
             art=svg(person(100, 186, 0.86, None, 'point', 'content') + chip(232, 90, 'drink less on work nights', '#FFFFFF', A, 11), 'A drop naming a change', S)),
        dict(title='Notice both sides', text='Part of you wants this, and part of you doesn’t, or depends on how things are now. Both make sense.',
             say='“Part of me wants…, and part of me…”',
             art=svg(person(96, 186, 0.8, None, 'open', 'content') + person(224, 186, 0.8, None, 'hold', 'confused', flip=True), 'Two drops showing both sides', S)),
        dict(title='Rate importance, 0 to 10', text='Then ask yourself: why am I at a 4 and not a 1? The answer is your own reasons for change. (Don’t ask why you’re not higher. That just invites arguing.)',
             art=svg(meter(40, 84, 240, 4, 10, A, False) + t(160, 130, 'why 4 and not 1?', 14, A, 900), 'A scale at 4 with the question why not 1', S)),
        dict(title='Rate confidence, 0 to 10', text='If you decided to, how sure are you that you could take the first step? Why that number and not lower? What’s helped you change before?',
             art=svg(meter(40, 84, 240, 5, 10, C['clay'], False) + t(160, 130, 'what has helped before?', 13, C['clay'], 900), 'A confidence scale at 5', S)),
        dict(title='One point higher', text='What would move either number up by just one point? More information, support, a smaller first step, a better time?',
             art=svg(meter(40, 84, 240, 6, 10, A, False) + t(160, 130, '5 → 6: what would help?', 13, A, 900), 'A scale moving from 5 to 6', S)),
        dict(title='Decide what’s next, or not yet', text='Sum up your reasons in your own words. Then choose a next step, or decide “not yet”. Both are fine. You can come back to it.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + chips(236, 70, 40, ['a next step', 'or, not yet'], A, 12), 'A calm drop with two options', S)),
    ],
    together='We’ll explore both sides together. I won’t push you towards an answer. It’s your decision.',
    home=['Use the scales on one change this week', 'Write down your own reasons', 'Notice what moves the numbers'],
    extra=section('rulers', 'My scales', 'Slide each scale to where you are.', RULER, 'Based on the importance and confidence rulers from Motivational Interviewing (William Miller and Stephen Rollnick).')
          + section('reasons', 'My reasons', 'This stays on this device.', writer('mireasons', REASONS), ''),
), after='doable-tasks', group_end='do')

# ───────────────────────── 7. Task starter (ADHD)
S, A = '#F4EADF', '#B36A3C'
STARTER = [
    ('task', 'The task', 'And when it’s due', 'e.g. history essay, due Friday'),
    ('start', 'What “starting” looks like', 'Something you could film someone doing', 'e.g. open the document and write the title'),
    ('tiny', 'My first tiny step, and for how long', '2, 5 or 10 minutes. Low energy? Go smaller', 'e.g. write 3 bullet points for 5 minutes'),
    ('cue', 'After I…, I will…', 'Tie it to something you already do', 'e.g. after my snack, I’ll open the doc'),
    ('easy', 'Make it easy', 'Where will my things be? What will I move away?', 'e.g. laptop open on the desk, phone in the kitchen'),
    ('buddy', 'Someone to check in with', 'Optional but powerful', 'e.g. text Mia “Done!” when I finish'),
    ('break', 'My break afterwards', 'Something with a clear end', 'e.g. 10 minutes of drawing'),
    ('mark', 'How I’ll mark it', 'So your brain knows it counted', 'e.g. a big tick on my whiteboard'),
]
place(dict(
    slug='task-starter', group='do', accent=A, soft=S, tags=['ADHD', 'Getting things done'],
    title='My Task Starter', short='Make the first step so small it’s hard to say no to.',
    tagline='Getting started is often the hardest part. That’s about how brains handle big tasks, not about being lazy. This plan shrinks the start until it’s almost too easy.',
    time='5 minutes to plan', best='Homework, emails, chores, anything you keep putting off',
    hero=svg(person(100, 186, 0.86, None, 'point', 'joyful') + stairs(170, 170, 3, 30, 18, A) + flag(176, 152, C['clay']) + t(236, 70, 'just step 1', 13, A, 900),
             'A cheerful drop pointing at a very small first step', S),
    what='Big tasks feel like a wall. Brains, especially ADHD brains, struggle to start without a clear, small, visible first step. This plan helps you get the task out of your head, shrink the start, tie it to a cue, set up your space, and decide on a break and a reward. Any start counts, even two minutes.',
    when=['You keep putting something off', 'A task feels too big or vague', 'Homework, admin, chores'],
    steps=[
        dict(title='Make “start” something you can see', text='Not “work on my essay”, but “open the document and write the title”. If you could film it, it’s clear enough.',
             art=svg(card(70, 46, 180, 110, '#FFFFFF', 14) + t(160, 84, 'My Essay', 16, A, 900) + f'<rect x="96" y="102" width="4" height="20" fill="{C["ink"]}"/>', 'A blank document with a title and a cursor', S)),
        dict(title='Shrink it until it’s almost too easy', text='Pick 2, 5 or 10 minutes. Low energy today? Go smaller.',
             art=svg(''.join(f'<rect x="{50 + i * 80}" y="{140 - h}" width="56" height="{h}" rx="10" fill="{A}" opacity="{0.4 + i * 0.25:.2f}"/>' + t(78 + i * 80, 164, f'{m} min', 12, A, 800) for i, (h, m) in enumerate([(30, 2), (55, 5), (80, 10)])), 'Bars for 2, 5 and 10 minutes', S)),
        dict(title='Tie it to a cue', text='Link it to something you already do: “After my snack, I’ll open the doc.”',
             say='“After I…, I will…”',
             art=svg(chip(90, 90, 'after my snack', '#FFFFFF', A, 12) + arrow(150, 90, 190, 90, A, 3) + chip(240, 90, 'open the doc', A, '#FFFFFF', 12), 'After my snack, open the doc', S)),
        dict(title='Set up your space', text='Put your things where you’ll trip over them. Have the right page open. Move the phone, tabs and games away. Set a timer.',
             art=svg(person(100, 186, 0.86, None, 'hold', 'content') + clock(232, 90, 34, '#FFFFFF', A, slice_=(0, 0.17, '#F1D9C7')), 'A drop with a timer', S)),
        dict(title='Bring a buddy', text='Text someone when you finish, or work at the same time as someone (each doing your own work). It really helps.',
             art=svg(person(96, 186, 0.8, None, 'hold', 'content') + person(224, 186, 0.8, None, 'hold', 'content', flip=True) + chip(160, 50, '“Done!”', '#FFFFFF', A, 13), 'Two drops working side by side', S)),
        dict(title='Plan the break and mark it', text='Your break is part of the plan, with a clear end. Then tick it off, cross it out, or add a sticker. Any start counts.',
             art=svg(person(110, 186, 0.9, None, 'up', 'joyful') + check(236, 96, 2.2, A), 'A cheering drop and a big tick', S)),
        dict(title='If it didn’t happen, get curious', text='Was the step still too big? Make it smaller. Was the cue hard to see? Put it where you’ll trip over it. Too tired or hungry? Try another time.',
             art=svg(person(110, 186, 0.9, None, 'point', 'content') + chips(236, 60, 38, ['smaller', 'more visible', 'another time'], A, 12), 'A drop with three fixes', S)),
    ],
    together='We’ll fill in a task starter together for something real you’re putting off.',
    home=['Use the starter for one task this week', 'Give yourself credit for any start', 'Notice what size of step works for you'],
    extra=section('starter', 'My task starter', 'This stays on this device.', writer('starter', STARTER, 'My plan', ' · '), ''),
), after='ready-for-change', group_end='do')

# ───────────────────────── 8. Small actions for low mood (CBT behavioural activation)
import cbt
S, A = '#F3EEDD', '#8D7A2E'
BA = [
    ('stopped', 'What I’ve stopped doing since my mood dropped', '', 'e.g. seeing friends, cooking, walking'),
    ('kind', 'Which is missing most: achievement, connection or enjoyment?', '', 'e.g. connection'),
    ('action', 'My small action', 'Almost too small to fail', 'e.g. send one text to Lee'),
    ('when', 'When and where, after which cue', '', 'e.g. Tuesday, after my morning coffee'),
    ('planb', 'Plan B that still counts', '', 'e.g. send an emoji instead'),
    ('rate', 'Before and after: mood, achievement, enjoyment or connection (0 to 10)', '', 'e.g. mood 3 → 4, connection 2 → 5'),
]
place(dict(
    slug='small-actions-low-mood', group='cbt', accent=A, soft=S, tags=['CBT', 'Emotions', 'Getting things done'],
    title='Small Actions for Low Mood', short='When you’re low, act first and let motivation follow.',
    tagline='Low mood says: wait until you feel like it. But often, feeling better comes after doing something small, not before.',
    time='5 minutes to plan, a few minutes to do', best='Low mood, low energy, pulling away from life',
    hero=svg(person(100, 186, 0.86, None, 'down', 'disappointed') + arrow(150, 120, 190, 120, A, 3) + person(240, 186, 0.86, None, 'open', 'content') + t(170, 60, 'one small step', 13, A, 900),
             'A low drop becoming a content one after one small step', S),
    what='When mood drops, we stop doing things. That brings relief today (less effort, less disappointment) but takes away the things that could lift us tomorrow, and mood sinks further. This is called behavioural activation: choose one tiny action that brings a sense of achievement, connection or enjoyment, plan exactly when, and notice what happens. It still counts if your mood doesn’t change straight away.',
    when=['You’ve stopped doing things you used to enjoy', 'Everything feels like too much effort', 'Days feel empty or stuck'],
    steps=[
        dict(title='See the low-mood loop', text='Mood drops → you stop doing things → brief relief → fewer good moments → mood drops more. Noticing the loop is the first step out.',
             art=svg(curve_arrow('M 100 60 Q 160 20 220 60', (220, 60), 30, A) + curve_arrow('M 220 140 Q 160 180 100 140', (100, 140), 210, A) + chip(80, 100, 'low mood', '#FFFFFF', A, 12) + chip(240, 100, 'do less', '#FFFFFF', A, 12), 'A loop between low mood and doing less', S)),
        dict(title='Pick what’s missing', text='Achievement (getting something done), connection (contact, belonging) or enjoyment (comfort, play, something nice for the senses). Which is most missing, and most possible?',
             art=svg(chips(160, 56, 40, ['achievement', 'connection', 'enjoyment'], A, 13), 'Three kinds of actions', S)),
        dict(title='Make it almost too small to fail', text='“Exercise” becomes “put on shoes and walk for five minutes”. “Clean the flat” becomes “clear one corner of the desk”. “Socialise” becomes “send one short text”.',
             art=svg(chip(100, 76, 'clean the flat', '#FFFFFF', C['grey'], 12) + f'<line x1="50" y1="76" x2="150" y2="76" stroke="{C["clay"]}" stroke-width="3"/>' + arrow(160, 76, 190, 76, A, 3) + chip(244, 76, 'clear one corner', A, '#FFFFFF', 12) + person(160, 196, 0.5, None, 'hold', 'content'), 'A big task crossed out and shrunk', S)),
        dict(title='Schedule it exactly', text='Day, time, place, and a cue: “After I pour my coffee on Tuesday, I’ll stand outside for five minutes.”',
             art=svg(calendar(56, 48, 96, 86, (0, 1), A) + chip(232, 90, 'Tue, after coffee', '#FFFFFF', A, 12), 'A calendar and a cue', S)),
        dict(title='Plan for the “not today” thought', text='Your mind will probably say “I can’t be bothered.” Expect it, and have a Plan B that still counts.',
             art=svg(person(100, 186, 0.86, None, 'hold', 'bored') + cloud(228, 64, 130, 44, '#FFFFFF', None, 'not today…', 12) + chip(228, 130, 'Plan B counts', '#FFFFFF', A, 12), 'A bored drop with a not today thought and a Plan B', S)),
        dict(title='Rate before and after', text='Rate your mood, and your sense of achievement, connection or enjoyment, from 0 to 10, before and after. Look for small shifts.',
             art=svg(t(60, 76, 'before', 12, C['grey'], 800, 'start') + meter(130, 70, 150, 3, 10, C['grey'], False) + t(60, 126, 'after', 12, A, 800, 'start') + meter(130, 120, 150, 5, 10, A, False), 'Before and after meters, 3 and 5', S)),
        dict(title='Repeat, shrink, or change it', text='Not “did I do my homework?” but “what did I learn?” Was it the right size, time and kind of action? Adjust and go again.',
             art=svg(person(110, 186, 0.9, None, 'point', 'content') + chips(236, 60, 38, ['repeat', 'shrink', 'change'], A, 12), 'A drop choosing repeat, shrink or change', S)),
    ],
    together='We’ll choose one small action together and plan it down to the minute.',
    home=['Do your one small action', 'Rate before and after', 'Bring what you noticed to our next session'],
    extra=section('ba', 'My small action', 'This stays on this device.', writer('activation', BA), cbt.CREDIT),
), after='thought-feeling-link', group_end='cbt')

# ───────────────────────── 9. Orienting (somatic)
S, A = '#E5EFEF', '#3A7C7A'
place(dict(
    slug='orienting-to-the-room', group='arts', accent=A, soft=S, tags=['Expressive Arts', 'Body', 'Mindfulness'],
    title='Orienting: Arriving in the Room', short='Let your eyes and body take in where you are, right now.',
    tagline='When we’re on high alert or shut down, attention narrows. Orienting gently widens it again, so your nervous system can take in where you actually are today.',
    time='3 to 7 minutes', best='Feeling on edge, spaced out, flooded or numb',
    hero=svg(person(160, 186, 0.9, None, 'open', 'tranquil') + eye(60, 60, 1.0) + eye(260, 60, 1.0) + f'<rect x="30" y="100" width="40" height="70" rx="6" fill="#C9DCDB"/><circle cx="270" cy="130" r="18" fill="{C["sun"]}" opacity=".7"/>',
             'A calm water drop looking around a room', S),
    what='Orienting is a simple, eyes-open way to settle. Instead of turning inward (which can feel worse for some people), you look outward: at the room, the floor, the support under you. You don’t have to feel safe or calm. Any small change, or no change, is useful to notice. This is about the present, not about going into hard memories.',
    when=['You feel on high alert or jumpy', 'You feel far away, foggy or numb', 'Breathing exercises make you feel worse'],
    steps=[
        dict(title='Keep your eyes open', text='You can move, shift, or stop at any time. There’s nothing you have to feel.',
             art=svg(person(110, 186, 0.9, None, 'stop', 'content') + chip(236, 80, 'eyes open, my pace', '#FFFFFF', A, 12), 'A drop holding up a hand, eyes open', S)),
        dict(title='Let your eyes wander', text='Let your eyes move slowly around the room. Notice three ordinary things, their colours, and where they are. They don’t need to be beautiful.',
             art=svg(eye(80, 80, 1.3) + chips(220, 56, 36, ['a blue mug', 'a grey chair', 'a window'], A, 12), 'An eye and three ordinary objects', S)),
        dict(title='Find the door and your space', text='Notice where the door is, and the space around you. Would you like to change anything: the light, your seat, how close things are?',
             art=svg(f'<rect x="210" y="56" width="60" height="110" rx="6" fill="#C9DCDB"/><circle cx="258" cy="114" r="4" fill="{A}"/>' + person(110, 186, 0.9, None, 'point', 'content'), 'A drop pointing to a door', S)),
        dict(title='Feel what’s holding you up', text='The floor under your feet, the chair under you, or your hands touching each other. Notice that support for about ten seconds, without trying to relax.',
             art=svg(person(130, 176, 0.9, None, 'heart', 'tranquil') + ground(186, A) + arrow(130, 196, 130, 186, A, 3, 6), 'A drop with feet on the ground', S)),
        dict(title='Find one small resource', text='Is there anything, here or in your life, that gives even one percent of support right now? A person, a pet, a sound, a memory, a plan for later.',
             art=svg(person(110, 186, 0.9, None, 'hold', 'loving') + heart(236, 80, 1.0, A) + t(236, 140, 'even 1%', 13, A, 800), 'A drop with a small heart', S)),
        dict(title='Notice what changes', text='More ease? No change? Something else? Every answer is useful. Numbness isn’t the same as calm, so let me know if you feel more far away.',
             art=svg(person(110, 186, 0.9, None, 'open', 'content') + chips(236, 66, 38, ['more ease', 'no change', 'something else'], A, 12), 'A drop with three possible answers', S)),
        dict(title='Come fully back', text='Say today’s date, where you are, and what you’ll do next. How present do you feel, 0 to 10?',
             say='“Today is…, I’m in…, next I’ll…”',
             art=svg(calendar(56, 48, 96, 86, (1, 2), A) + meter(176, 96, 110, 7, 10, A, False), 'A calendar and a presence meter', S)),
    ],
    together='We’ll practise orienting at the start or end of sessions. Stop any time if you feel more confused, far away or panicky, and we’ll come back to ordinary talk.',
    home=['Try it when you arrive somewhere new', 'Notice three ordinary things when you feel on edge', 'Feel your feet for ten seconds, a few times a day'],
    notes=True,
), group_end='arts')

# ───────────────────────── 10. Tree of capacity (EXA)
S, A = '#EAF0E2', '#5C7F3C'
TREE = [
    ('roots', 'My roots: what helps me calm down and feel connected', 'People, places, routines, pets, practices', 'e.g. my morning walk, my grandmother, my faith'),
    ('trunk', 'My trunk: how strong I feel right now', 'Any words are okay', 'e.g. thin but healing'),
    ('branches', 'My branches: what grows joy, confidence, curiosity or play', 'What’s there, and what I’d like to grow', 'e.g. painting, my book club; I’d like to try dancing'),
    ('notice', 'Looking at the whole tree, I notice…', '', 'e.g. more roots than I thought'),
]
place(dict(
    slug='tree-of-capacity', group='arts', accent=A, soft=S, tags=['Expressive Arts', 'Values'],
    title='Tree of Capacity', short='Draw a tree that shows what grounds you, how strong you feel, and what helps you grow.',
    tagline='Hard times can make us forget what we’re capable of. Drawing a tree helps you see your strengths and support alongside the struggle, not instead of it.',
    time='20 minutes', best='Feeling broken or stuck, seeing your strengths, tracking growth over time',
    hero=svg(tree(160, 160, 1.6, C['moss']) + ''.join(f'<path d="M 160 160 q {dx} 20 {dx * 2} 30" fill="none" stroke="#7A5B45" stroke-width="3"/>' for dx in (-30, -12, 12, 30)) + t(60, 70, 'branches', 11, A, 800) + t(270, 186, 'roots', 11, A, 800),
             'A tree with roots and branches labelled', S),
    what='The tree is a picture of your whole life. The roots are what help you calm down and feel connected. The trunk is how strong you feel right now. The branches are what helps you grow joy, confidence, curiosity and play, whether it’s already there or something you’d like. It doesn’t have to look a certain way, and a thin or bare tree is just as meaningful.',
    when=['You feel like you have nothing to draw on', 'You want to see your strengths', 'To look back and see growth over time'],
    steps=[
        dict(title='Draw a tree, any tree', text='It doesn’t need to look real. The trunk is your whole life, from where you started to now. You can also use collage, or just write the words.',
             art=svg(paper(80, 30, 160, 140, -2) + tree(160, 150, 1.0), 'A tree drawn on paper', S)),
        dict(title='Roots: what grounds you', text='What helps you calm down or feel steady? Who or what helps you feel connected, to people, community or nature? Draw a root for each.',
             art=svg(''.join(f'<path d="M 160 70 q {dx} 50 {dx * 2.4} 100" fill="none" stroke="#7A5B45" stroke-width="5" stroke-linecap="round"/>' for dx in (-34, -14, 10, 30)) + chips(270, 70, 34, ['walks', 'Gran', 'my dog'], A, 11) + f'<rect x="146" y="30" width="28" height="44" rx="6" fill="#7A5B45"/>', 'Roots with labels', S)),
        dict(title='Trunk: how strong you feel now', text='Sturdy, thin, healing, growing? Use your own words. There’s no wrong answer.',
             art=svg(f'<rect x="140" y="40" width="40" height="130" rx="10" fill="#7A5B45"/><path d="M 150 90 q 10 10 0 24" stroke="{C["fern"]}" stroke-width="4" fill="none"/>' + chip(250, 100, 'healing', '#FFFFFF', A, 13), 'A trunk labelled healing', S)),
        dict(title='Branches: what helps you grow', text='What brings joy, confidence, kindness, play or curiosity? Include what you’d like to grow, as well as what’s already there.',
             art=svg(tree(160, 170, 1.4) + leaf(86, 60, 0.9, -20, C['fern']) + leaf(236, 56, 0.9, 30, C['fern']) + flower(250, 90, 8, '#F2C9C0', C['sun']), 'A tree with new leaves and a flower', S)),
        dict(title='Trees change with the seasons', text='Your tree doesn’t need to be finished. It can change next time you draw it, just like you.',
             art=svg(tree(90, 160, 0.9, '#C9A85A') + arrow(140, 110, 180, 110, A, 3) + tree(230, 160, 0.9), 'An autumn tree turning green', S)),
        dict(title='Look at the whole tree', text='Roots, trunk and branches together: what stands out? What surprises you?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'loving') + tree(232, 170, 1.1), 'A drop looking warmly at its tree', S)),
    ],
    together='We can draw your tree together and come back to it every few months to see what has grown.',
    home=['Add one root or branch this week', 'Notice what grounds you on a hard day', 'Keep your tree somewhere you’ll see it'],
    extra=section('tree', 'My tree', 'This stays on this device.', writer('tree', TREE), exa.CREDIT),
), after='marks-of-resilience', group_end='arts')

# ───────────────────────── 11. Our stuck pattern (couples)
S, A = '#F4E7E7', '#A65A64'
CYCLE = [
    ('first', 'What I noticed first', '', 'e.g. he looked at his phone while I was talking'),
    ('meaning', 'What my mind made it mean', '', 'e.g. I don’t matter to him'),
    ('show', 'The feeling I showed', '', 'e.g. anger'),
    ('under', 'The feeling underneath', 'Fear, hurt, loneliness, shame, longing…', 'e.g. lonely, scared of losing him'),
    ('did', 'What I did to protect myself', '', 'e.g. criticised, then went quiet'),
    ('soft', 'My softer message', 'When __ happens, I tell myself __. Under my anger, I feel __. What I need you to understand is __.', ''),
]
place(dict(
    slug='our-stuck-pattern', group='rel', accent=A, soft=S, tags=['Relationships', 'Emotions'],
    title='Our Stuck Pattern', short='See the loop you both get caught in, so you can step out of it together.',
    tagline='In most arguments, it isn’t really you against each other. It’s both of you against a pattern that takes over. When you can see the loop, you can start to change it.',
    time='15 minutes', best='Couples who keep having the same fight',
    hero=svg(curve_arrow('M 100 60 Q 160 20 220 60', (220, 60), 30, A) + curve_arrow('M 220 140 Q 160 180 100 140', (100, 140), 210, A) + person(76, 150, 0.6, None, 'hips', 'frustrated') + person(244, 150, 0.6, None, 'down', 'lonely', flip=True) + t(160, 104, 'the pattern', 12, A, 800),
             'Two drops caught in a loop: one pushes, one pulls away', S),
    what='A common loop: one partner reaches for closeness and reassurance, and it comes out as criticism or pushing. The other hears blame and pulls away to calm things down. The pulling away feels like abandonment, so the first pushes harder. Both are trying to protect the relationship. Mapping the loop, without looking for who started it, helps you both see the hurt underneath. Important: this is for ordinary conflict. If you feel afraid of your partner, controlled or unsafe, please tell me, and see the Gaslighting page for support lines.',
    when=['The same argument keeps coming back', 'One of you pushes and the other pulls away', 'You want to understand each other better'],
    steps=[
        dict(title='Pick a small, recent moment', text='Not the biggest fight. Something medium or small from the last week or two.',
             art=svg(person(110, 186, 0.9, None, 'point', 'content') + chip(236, 80, 'Tuesday, at dinner', '#FFFFFF', A, 12), 'A drop choosing a small moment', S)),
        dict(title='Each of you: what did you notice first?', text='What did you see or hear? “He looked at his phone while I was talking.”',
             art=svg(person(100, 186, 0.86, None, 'heart', 'insecure') + phone(210, 60, 1.2), 'A drop noticing a partner on a phone', S)),
        dict(title='What did your mind make it mean?', text='“I don’t matter.” “I can never get it right.” The meaning is often what really hurts.',
             art=svg(person(100, 186, 0.86, None, 'heart', 'lonely') + cloud(228, 70, 130, 48, '#FFFFFF', None, 'I don’t matter', 12), 'A lonely drop with a hurtful thought', S)),
        dict(title='The feeling you showed, and the one underneath', text='Anger or shutting down is often what shows. Underneath there may be fear, hurt, loneliness, shame or longing.',
             art=svg(card(60, 40, 200, 56, '#FFFFFF', 12) + t(160, 74, 'showed: anger', 13, C['clay'], 800) + card(60, 108, 200, 56, '#FFFFFF', 12) + t(160, 142, 'underneath: scared, lonely', 13, A, 800), 'Two layers: anger on top, fear underneath', S)),
        dict(title='Connect the loop', text='“When I push for reassurance, you hear criticism and pull away. When you pull away, I feel alone and push harder.” Does that fit for both of you?',
             art=svg(curve_arrow('M 100 60 Q 160 20 220 60', (220, 60), 30, A) + curve_arrow('M 220 140 Q 160 180 100 140', (100, 140), 210, A) + chip(80, 100, 'I push', '#FFFFFF', A, 12) + chip(240, 100, 'you pull away', '#FFFFFF', A, 12), 'A loop: I push, you pull away', S)),
        dict(title='Share a softer message', text='Try: “When __ happens, I tell myself __. Under my anger, I feel __. What I need you to understand is __.” The listener reflects back without defending: “What I hear is… Did I get it?”',
             art=svg(person(96, 186, 0.84, None, 'heart', 'loving') + person(220, 186, 0.84, None, 'open', 'content', flip=True) + heart(158, 64, 0.9, A), 'Two drops sharing softly', S)),
        dict(title='Name your early cue', text='What’s one sign the loop is starting? Agree on a word you can both say: “It’s the pattern again.”',
             say='“Hey, it’s the pattern again.”',
             art=svg(person(96, 186, 0.8, None, 'stop', 'content') + person(224, 186, 0.8, None, 'stop', 'content', flip=True) + chip(160, 56, 'it’s the pattern', '#FFFFFF', A, 12), 'Two drops naming the pattern together', S)),
    ],
    together='We’ll map one moment together in a couples session. I’m not looking for who started it, but for the pattern you’re both caught in.',
    home=['Notice the early cue of the pattern', 'Try one softer message', 'Reflect back before responding'],
    extra=section('cycle', 'My side of the pattern', 'Each partner can fill in their own. This stays on this device.', writer('cycle', CYCLE), 'Inspired by emotionally focused approaches to couple therapy.'),
), after='relationship-values', group_end='rel')

# ───────────────────────── additions to existing pages
g = find('grief-your-own-way')
GA, GS = g['accent'], g['soft']
if not any(st['title'] == 'Move between the loss and life' for st in g['steps']):
    idx = next(i for i, st in enumerate(g['steps']) if st['title'] == 'Carry what matters')
    g['steps'][idx:idx] = [
        dict(title='Move between the loss and life', text='Grief often swings between being with the loss (memories, longing, anger) and rebuilding daily life (routines, roles, plans). Both are part of grieving. Neither side is more correct, and moving back and forth is healthy.',
             art=svg(person(90, 186, 0.8, None, 'heart', 'grieving') + curve_arrow('M 140 80 Q 160 60 180 80', (180, 80), 40, GA) + curve_arrow('M 180 130 Q 160 150 140 130', (140, 130), 220, GA) + person(230, 186, 0.8, None, 'hold', 'content'), 'A grieving drop and a steadier drop with arrows going back and forth', GS)),
        dict(title='Choose today’s dose', text='What would help more this week: a little time with the loss (look at one photo, write one paragraph, tell one story) or one step back into life (one meal routine, one call, one task)?',
             art=svg(chips(100, 70, 40, ['one photo', 'one story'], GA, 12) + chips(230, 70, 40, ['one meal', 'one call'], GA, 12) + t(100, 40, 'with the loss', 11, GA, 800) + t(230, 40, 'back into life', 11, GA, 800), 'Two small lists: with the loss, and back into life', GS)),
    ]

h = find('drawing-the-hurt')
if not any(st['title'] == 'Start with a gesture or sound' for st in h['steps']):
    idx = next(i for i, st in enumerate(h['steps']) if st['title'] == 'Draw what it looks like')
    h['steps'].insert(idx, dict(title='Start with a gesture or sound', text='Before drawing, try this: if the worry were a movement, a gesture or a sound, what would it be? Just try it, then notice what you felt.',
                                art=svg(person(110, 186, 0.9, None, 'up', 'confused') + t(226, 80, '♪', 28, h['accent'], 800) + chip(236, 130, 'a tight fist? a hum?', '#FFFFFF', h['accent'], 11), 'A drop trying a gesture and a sound', h['soft'])))
    idx = next(i for i, st in enumerate(h['steps']) if st['title'] == 'Come back to now')
    h['steps'].insert(idx, dict(title='Show what “okay” looks like', text='Now use a colour, a mark or a gesture to show what calm or feeling okay looks like in your body. Try one longer breath out or press your feet down, then check: how big is the worry now?',
                                art=svg(person(110, 186, 0.9, None, 'open', 'tranquil') + f'<circle cx="236" cy="96" r="30" fill="#9DCFD0" opacity=".8"/>' + t(236, 152, 'okay looks like…', 12, h['accent'], 800), 'A calm drop and a soft blue circle', h['soft'])))

d = find('doodle-to-settle')
if not any(st['title'] == 'Draw your breath' for st in d['steps']):
    idx = next(i for i, st in enumerate(d['steps']) if st['title'] == 'Match your breath')
    d['steps'][idx] = dict(title='Draw your breath', text='If breathing exercises make you feel worse, try this instead. Don’t change your breath. Start a mark as you breathe in, keep drawing as you breathe out. Circles, arches, back-and-forth lines, whatever comes. Soft materials like chalk or pastels work well. No paper? Trace slow figure-eights in the air.',
                           art=svg(f'<path d="M 40 140 C 60 60 100 60 120 140 C 140 60 180 60 200 140 C 220 60 260 60 280 140" fill="none" stroke="{d["accent"]}" stroke-width="6" stroke-linecap="round"/>' + t(80, 54, 'in', 12, d['accent'], 800) + t(120, 166, 'out', 12, C['clay'], 800), 'Soft arches drawn with each breath', d['soft']))

# ───────────────────────── tags
if 'MI' not in TAG_ORDER:
    TAG_ORDER.insert(TAG_ORDER.index('Expressive Arts') + 1 if 'Expressive Arts' in TAG_ORDER else 2, 'MI')
APPROACH.add('MI')
