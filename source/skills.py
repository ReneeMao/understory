"""Content for every skill page. Plain-language, client-facing, written for this site."""
from illus import *

G = dict(
    found=('Foundations', 'The core skills everything else builds on'),
    feel=('Riding big feelings', 'For worry, overwhelm and thoughts that grab hold'),
    do=('Getting things done', 'For starting, finishing and keeping track of time'),
    pause=('Pausing before acting', 'For strong urges and impulses'),
)

SKILLS = []


def add(**k):
    SKILLS.append(k)


# ───────────────────────────── 1. Dropping anchor
add(
    slug='dropping-anchor', group='found', accent=C['sea'], soft='#E1EDF2',
    title='Dropping Anchor', short='Steady yourself when an emotional storm hits.',
    tagline='When a storm of thoughts and feelings rolls in, an anchor won’t stop the storm. It holds you steady until it passes, so you can choose what to do next.',
    time='1 to 5 minutes', best='Overwhelm, panic, racing thoughts, shutdown',
    hero=svg(
        storm(230, 46, 0.9) + waves(130, C['sky'], 9, 46) + waves(142, C['sea'], 8, 40)
        + person(84, 136, 0.36, C['sea'], 'heart', 'insecure') + boat(110, 128, 0.95)
        + f'<line x1="100" y1="146" x2="134" y2="186" stroke="{C["ink"]}" stroke-width="2.5" stroke-dasharray="5 4"/>'
        + anchor(140, 176, 0.42, C['forest']),
        'A small boat on choppy water under a storm cloud, held steady by an anchor on the sea floor', '#E9F1F4'),
    what='Dropping anchor is a quick way to come back to the present when you feel swept away. You don’t need to get rid of difficult thoughts or feelings first. You notice them, come back into your body, and reconnect with the world around you. It has three parts that spell A.C.E.',
    when=['Your mind is racing and you can’t think straight', 'You feel a wave of panic, anger or overwhelm', 'You’ve zoned out, frozen or shut down', 'Before you start something hard'],
    steps=[
        dict(title='Acknowledge your thoughts and feelings',
             text='Pause and quietly name what’s showing up inside you, like a curious scientist. You’re not trying to fix it or push it away, just notice it.',
             say='“I’m noticing anxiety.” “I’m noticing my mind saying I can’t cope.”',
             art=svg(person(160, 186, 1.0, C['sea'], 'heart', 'anxious') + storm(160, 34, 0.62, C['grey'], False)
                     + chip(70, 70, 'racing heart', C['white'], C['plum']) + chip(256, 70, '“I can’t cope”', C['white'], C['plum'])
                     + chip(66, 118, 'tight chest', C['white'], C['plum']) + chip(258, 118, 'worry', C['white'], C['plum']),
                     'A person with a small storm cloud overhead, gently naming feelings such as racing heart, tight chest and worry')),
        dict(title='Come back into your body',
             text='Gently connect with your body. Slowly push your feet into the floor, sit up a little straighter, press your fingertips together or have a stretch. Notice the movement as you do it.',
             say='“Feet on the floor. Back straight. I’m here.”',
             art=svg(ground(176, C['fern']) + person(160, 176, 1.0, C['sea'], 'hold', 'content')
                     + arrow(110, 136, 110, 172, C['clay'], 4) + arrow(210, 136, 210, 172, C['clay'], 4)
                     + chip(66, 100, 'push feet down', C['white'], C['forest']) + chip(250, 70, 'press hands', C['white'], C['forest'])
                     + chip(252, 118, 'slow stretch', C['white'], C['forest']),
                     'A person standing firmly with arrows showing feet pressing down into the ground')),
        dict(title='Engage with the world',
             text='Now widen your attention. Notice where you are and what you’re doing. Look around and find five things you can see, three things you can hear, and something you can touch.',
             say='“I can see the window, a plant, my cup... I can hear traffic and my breathing.”',
             art=svg(person(116, 186, 0.95, C['sea'], 'point', 'interested')
                     + card(200, 30, 90, 66, C['sky']) + f'<line x1="245" y1="30" x2="245" y2="96" stroke="{C["white"]}" stroke-width="4"/><line x1="200" y1="63" x2="290" y2="63" stroke="{C["white"]}" stroke-width="4"/>'
                     + sprig(222, 176, 1.1) + f'<rect x="212" y="160" width="22" height="18" rx="4" fill="{C["clay"]}"/>'
                     + f'<path d="M262,150 h26 v22 a6,6 0 0 1 -6,6 h-14 a6,6 0 0 1 -6,-6 Z" fill="{C["white"]}"/><path d="M288,156 q10,2 0,12" stroke="{C["white"]}" stroke-width="4" fill="none"/>'
                     + eye(40, 50, 0.9) + t(40, 78, '5 see', 11, C['forest'], 800) + ear(36, 112, 0.8) + t(40, 140, '3 hear', 11, C['forest'], 800),
                     'A person pointing out things around the room: a window, a plant and a cup, with reminders to notice five things you see and three you hear')),
        dict(title='Go around again, slowly',
             text='Cycle through A, C and E three or four times, taking your time. Each round, acknowledge what’s there, reconnect with your body, and look around a little more.',
             say='“Still noticing worry. Feet on the floor. I can see my therapist, the clock, the door.”',
             art=svg(
                 curve_arrow('M160,44 A62,62 0 0 1 214,132', (214, 132), 120, C['moss'], 4)
                 + curve_arrow('M196,152 A62,62 0 0 1 106,140', (106, 140), 205, C['moss'], 4)
                 + curve_arrow('M96,118 A62,62 0 0 1 146,46', (146, 46), -60, C['moss'], 4)
                 + f'<circle cx="160" cy="40" r="24" fill="{C["sea"]}"/>' + t(160, 47, 'A', 20, C['white'], 800)
                 + f'<circle cx="220" cy="140" r="24" fill="{C["clay"]}"/>' + t(220, 147, 'C', 20, C['white'], 800)
                 + f'<circle cx="100" cy="140" r="24" fill="{C["moss"]}"/>' + t(100, 147, 'E', 20, C['white'], 800)
                 + t(160, 112, '3 to 4', 16, C['forest'], 800) + t(160, 130, 'rounds', 12, C['forest'], 700)
                 + t(278, 140, 'body', 11, C['ink'], 700) + t(44, 140, 'world', 11, C['ink'], 700) + t(222, 36, 'notice', 11, C['ink'], 700),
                 'A circle of three letters, A, C and E, joined by arrows to show repeating the cycle three to four times')),
        dict(title='Refocus on what matters',
             text='The storm may still be there, and that’s okay. Check in: are you a bit more present, a bit more in control of your arms and legs? Then turn your attention to what you want to do next.',
             say='“The feelings are still here, and I can carry on with what matters.”',
             art=svg(person(110, 186, 0.95, C['sea'], 'reach', 'joyful') + card(170, 104, 120, 70, C['white'])
                     + lines(186, 124, 86, 3, 14, C['mint'], 6) + storm(266, 40, 0.42, C['grey'], False)
                     + sprig(40, 186, 1.2) + check(272, 160, 1.2),
                     'The person turns calmly to a task, while a small faded cloud stays in the corner')),
    ],
    together='We’ll drop anchor together for about five minutes. Before we start, rate how “swept away” you feel from 0 to 10. Afterwards, rate it again and notice what changed, even a little.',
    home=['Practise once or twice a day for a minute or two, when you’re fairly calm', 'Use it any time a storm shows up, even a small one', 'Try a “mini anchor”: one slow push of your feet and one look around', 'Notice which part (A, C or E) helps you most'],
)

# ───────────────────────────── 2. Choice point
add(
    slug='choice-point', group='found', accent=C['moss'], soft='#E3ECDF',
    title='The Choice Point', short='See your towards and away moves on one simple map.',
    tagline='A one-page map of what happens when life gets hard: the moves that take you towards the life you want, and the moves that pull you away.',
    time='10 to 15 minutes', best='Making sense of patterns, planning for tricky moments',
    hero=svg(choice_point(None, show_person=True), 'The choice point: a fork with an Away arrow on the left and a Towards arrow on the right, rising from a box labelled situation, thoughts and feelings', C['cream']),
    what='We all have moments where hard thoughts and feelings show up. At that point we make a choice, often without noticing. Some actions move us towards the person we want to be (towards moves). Others move us away (away moves). The choice point helps you see this clearly, without judgement, so you can choose more often.',
    when=['You keep getting stuck in the same pattern', 'You want to plan for a situation you know is coming', 'You want to understand what pulls you off track', 'You’re setting goals and want to see what gets in the way'],
    steps=[
        dict(title='Name the situation', text='At the bottom of the map, write down a situation you find difficult. Keep it specific: where you are, who’s there, what’s happening.',
             say='“Sitting down to start my assignment on a Sunday afternoon.”', art=svg(choice_point('base'), 'The choice point with the situation box at the bottom highlighted')),
        dict(title='Notice the thoughts and feelings', text='Next to it, list what shows up inside you in that moment: thoughts, feelings, memories, sensations and urges. All of these are normal.',
             say='“It’s too big.” Dread. Heavy body. Urge to check my phone.', art=svg(choice_point('feel'), 'The choice point with the thoughts and feelings label highlighted')),
        dict(title='Spot your away moves', text='On the left arrow, write what you tend to do when those thoughts and feelings hook you. These are things that move you away from the life you want, even if they bring short-term relief.',
             say='Scrolling for two hours. Telling myself I’m lazy. Cancelling plans.', art=svg(choice_point('away'), 'The away arrow on the left highlighted in clay red')),
        dict(title='Name your towards moves', text='On the right arrow, write what you’d do if you were acting like the person you want to be. Think small and doable.',
             say='Open the document. Write one heading. Text a friend to study together.', art=svg(choice_point('towards'), 'The towards arrow on the right highlighted in green')),
        dict(title='Gather your helpers', text='Along the towards arrow, add what helps you get there: your values (what matters to you), and the skills you’re learning, like dropping anchor or unhooking.',
             say='Values: learning, independence. Skills: drop anchor, make it smaller.', art=svg(choice_point('helpers'), 'The towards arrow with a heart and labels for values and skills')),
    ],
    together='We’ll fill in a choice point together for one situation you care about. There are no wrong answers, and everyone has away moves. We’ll use it as a map for the skills we practise next.',
    home=['Keep your choice point somewhere you’ll see it', 'When you notice an away move, get curious instead of critical', 'Add new towards moves and helpers as you discover them', 'Bring it back next session so we can update it'],
    notes=True,
)

# ───────────────────────────── 3. Unhooking
add(
    slug='unhooking', group='feel', accent=C['plum'], soft='#EDE5EF',
    title='Unhooking From Thoughts', short='Step back from sticky thoughts so they lose their grip.',
    tagline='Our minds are always talking. Some thoughts hook us and drag us around. Unhooking means stepping back and seeing thoughts for what they are: words and pictures.',
    time='Seconds, any time', best='Self-criticism, “shoulds”, perfectionism, worry',
    hero=svg(head_only(108, 132, 1.25, 'ashamed', body=C['plum']) + hook(214, 88, 1.0)
             + cloud(222, 128, 118, 40, C['white'], text='“I’m useless”', size=13)
             + f'<path d="M150,62 q14,-6 28,0" stroke="{C["plum"]}" stroke-width="3" fill="none" stroke-linecap="round" stroke-dasharray="2 6"/>',
             'A person calmly looking at a thought, “I’m useless”, dangling on a fishing hook at a distance', C['cream']),
    what='When we’re hooked, a thought feels like the absolute truth or an order we must obey. Unhooking (also called defusion) doesn’t mean arguing with thoughts or making them go away. It means noticing them, so they have less power over what you do.',
    when=['Your mind says you’re not good enough', 'A rule like “I have to do it perfectly” stops you starting', 'You keep replaying the same story', 'Your mind tells you “just one more thing” and you run late'],
    steps=[
        dict(title='Notice you’re hooked', text='The first step is catching it. Signs you’re hooked: you’re lost in your head, you feel pushed around, or you’re about to do something that doesn’t match who you want to be.',
             say='“Hang on, I’m getting hooked.”',
             art=svg(person(110, 186, 0.95, C['plum'], 'down', 'insecure') + hook(196, 66, 1.0) + f'<path d="M174,82 Q150,90 128,88" stroke="{C["ink"]}" stroke-width="2" fill="none" stroke-dasharray="4 3"/>'
                     + cloud(236, 104, 120, 38, C['white'], text='“I’ll mess it up”', size=12),
                     'A person being tugged by a line attached to a hooked thought, “I’ll mess it up”')),
        dict(title='Name the thought', text='Put a short phrase in front of the thought. It creates a little space between you and it.',
             say='“I’m having the thought that I’ll mess it up.”',
             art=svg(card(30, 54, 260, 50, C['white'], 25) + t(160, 84, 'I’m having the thought that…', 15, C['plum'], 800)
                     + cloud(160, 148, 150, 42, C['lilac'], text='“I’ll mess it up”', size=13),
                     'A banner reading “I’m having the thought that…” placed above the thought “I’ll mess it up”')),
        dict(title='Name the story', text='Many thoughts are old, familiar stories. Give the story a name. When it shows up, you can recognise it.',
             say='“Ah, here’s the ‘not good enough’ story again.”',
             art=svg(f'<g transform="translate(160,108)"><path d="M-80,-50 Q-40,-60 0,-46 L0,50 Q-40,38 -80,46 Z" fill="{C["white"]}"/>'
                     f'<path d="M80,-50 Q40,-60 0,-46 L0,50 Q40,38 80,46 Z" fill="{C["lilac"]}"/><line x1="0" y1="-46" x2="0" y2="50" stroke="{C["plum"]}" stroke-width="3"/></g>'
                     + t(120, 92, 'The', 12, C['plum'], 700) + t(120, 110, '“Not Good', 14, C['plum'], 800) + t(120, 128, 'Enough”', 14, C['plum'], 800) + t(120, 146, 'story', 12, C['plum'], 700)
                     + lines(178, 86, 50, 5, 12, '#CDBDD3', 4),
                     'An open book titled “The Not Good Enough story”')),
        dict(title='Thank your mind', text='Your mind is trying to help, even when it’s unhelpful. Thank it, kindly or playfully, and let the thought stay without obeying it.',
             say='“Thanks, mind. I know you’re trying to protect me.”',
             art=svg(head_only(110, 120, 1.15, 'loving', body=C['plum']) + heart(108, 186, 1.0, C['clay'])
                     + cloud(232, 70, 130, 44, C['white'], tail=(150, 92), text='“Thanks, mind!”', size=14),
                     'A person smiling and saying “Thanks, mind!”, with a heart below')),
        dict(title='Refocus on what matters', text='Now bring your attention back to what you’re doing and what you care about. The thought can come along for the ride, but you’re driving.',
             say='“I can have this thought and still send the email.”',
             art=svg(ground(170, C['fern']) + f'<path d="M70,200 Q150,150 300,120" stroke="{C["sand"]}" stroke-width="26" fill="none"/>'
                     + person(130, 172, 0.85, C['plum'], 'down', 'excited') + cloud(78, 54, 100, 32, C['white'], text='“I’ll mess it up”', size=10, color=C['grey'])
                     + flag(276, 128, C['moss']) + tree(36, 172, 0.7),
                     'A person walking along a path towards a flag, with a small faded thought following behind')),
    ],
    together='We’ll pick one thought that hooks you often and try each technique on it. You’ll rate how much it grips you (0 to 10) before and after. Different techniques work for different people, so we’ll find yours.',
    home=['Catch one hook a day and name it', 'Give your most common stories names', 'Try saying a sticky thought in a silly voice, or very slowly', 'Write down which technique worked best'],
)

# ───────────────────────────── 4. Urge surfing
add(
    slug='urge-surfing', group='pause', accent=C['deep'], soft='#DDE9EF',
    title='Surfing Urges and Emotions', short='Ride a strong urge like a wave instead of being knocked over.',
    tagline='Urges and emotions are like waves. They rise, peak and fall. If you give them room instead of fighting, they pass more quickly and you stay in charge of what you do.',
    time='5 to 10 minutes', best='Impulses, cravings, anger, the urge to quit or avoid',
    hero=svg(f'<circle cx="262" cy="46" r="22" fill="{C["sun"]}"/>' + waves(150, C['sky'], 8, 50) + waves(162, C['sea'], 7, 40)
             + f'<path d="M30,150 Q120,150 160,70 Q176,42 196,58 Q214,76 230,150 Z" fill="{C["sea"]}"/>'
             + f'<path d="M160,70 Q176,42 196,58" stroke="{C["white"]}" stroke-width="5" fill="none" stroke-linecap="round"/>'
             + f'<g transform="translate(150,86) rotate(-28)"><ellipse rx="28" ry="5" fill="{C["clay"]}"/></g>'
             + person(150, 82, 0.42, C['clay'], 'open', 'excited'),
             'A person balancing on a surfboard at the top of a big wave, with the sun behind', C['cream']),
    what='An urge is the push to do something: shout, eat, scroll, quit, run away. Fighting an urge often makes it crash harder. Surfing means you notice it, breathe into it, and let it rise and fall on its own, while you choose what to actually do.',
    when=['You feel a strong urge to react, escape or give in', 'An emotion feels too big to sit with', 'You want to stop acting on impulse', 'You’re about to do something you might regret'],
    steps=[
        dict(title='Observe it in your body', text='Get curious. Where do you feel the urge? What does it feel like: tight, buzzy, hot, heavy? Notice it like you’re seeing it for the first time.',
             say='“I notice heat in my face and a tight jaw.”',
             art=svg(person(160, 190, 1.05, C['deep'], 'down', 'frustrated') + f'<circle cx="160" cy="156" r="11" fill="{C["sun"]}" opacity=".55"/>'
                     + chip(76, 82, 'hot face', C['white'], C['clay']) + chip(256, 112, 'tight chest', C['white'], C['clay']) + chip(72, 140, 'buzzy hands', C['white'], C['clay']),
                     'A person with warm glowing spots on their face and chest, labelled hot face, tight chest and buzzy hands')),
        dict(title='Acknowledge it', text='Name the urge silently to yourself. Naming it helps you step back from it.',
             say='“I’m having the urge to send that angry text.”',
             art=svg(phone(92, 104, 1.6, C['blush']) + f'<rect x="76" y="86" width="34" height="8" rx="4" fill="{C["clay"]}"/><rect x="76" y="100" width="24" height="8" rx="4" fill="{C["clay"]}"/>'
                     + card(140, 70, 156, 60, C['white'], 14) + t(218, 96, 'I’m having the', 13, C['deep'], 700) + t(218, 114, 'urge to…', 13, C['deep'], 800)
                     + f'<polygon points="140,94 128,100 140,106" fill="{C["white"]}"/>',
                     'A phone with an unsent message next to a speech card reading “I’m having the urge to…”')),
        dict(title='Give it a score', text='Rate how strong the urge is right now, from 1 to 10. Keep checking in every so often: is it rising, peaking or falling?',
             say='“It’s a 7… now an 8… now a 6.”',
             art=svg(t(160, 56, 'How strong is it right now?', 14, C['deep'], 800) + meter(40, 92, 240, 7, 10, C['clay'])
                     + t(40 + 240*0.7, 84, '7', 16, C['clay'], 800) + ''.join(t(40 + i*24, 138, str(i), 10, C['ink'], 600) for i in range(1, 10)),
                     'A strength meter filled to 7 out of 10')),
        dict(title='Breathe into it and make room', text='Breathe slowly into the place where you feel it. Imagine opening up around the feeling, giving it plenty of space. You don’t have to like it. You’re just letting it be there.',
             say='“There’s room for this. I can let it be here.”',
             art=svg(head_only(160, 118, 1.2, 'tranquil', body=C['deep'])
                     + ''.join(f'<circle cx="160" cy="150" r="{r}" fill="none" stroke="{C["sea"]}" stroke-width="2.5" opacity="{o}"/>' for r, o in ((52, .55), (72, .35), (92, .2)))
                     + chip(56, 40, 'breathe in', C['white'], C['deep']) + chip(264, 40, 'make room', C['white'], C['deep']),
                     'A person with eyes closed, breathing slowly, with soft rings opening out around their chest')),
        dict(title='Watch the wave rise, peak and fall', text='Stay with it as it changes. If your mind tells you it will never end, notice that thought and come back to the wave. Every wave peaks and settles, given enough room.',
             say='“It’s peaking… and it’s starting to come down.”',
             art=svg(wave_chart(30, 168, 260, 120, C['deep'], 0.62), 'A wave-shaped curve labelled rises, peaks and falls, with a dot riding down the far side')),
        dict(title='Choose your next move', text='With the urge still there, ask yourself: what would the person I want to be do right now? Then do that, even if it’s small.',
             say='“I’ll put the phone down and go for a short walk first.”',
             art=svg(choice_point('towards', C['mint']), 'The towards arrow from the choice point, showing a chosen action')),
    ],
    together='We’ll practise on a small, safe urge in session, such as resting a grape on your tongue and noticing the urge to swallow, or holding an ice cube. You’ll watch the urge rise and fall while you stay still.',
    home=['Practise on small urges first, like scratching an itch or checking your phone', 'Score urges out of 10 and notice how they change', 'Remember: you have room for this, however big it gets', 'Build up to bigger waves over time, just like a surfer'],
)

# ───────────────────────────── 5. Worry stream
add(
    slug='worry-stream', group='feel', accent=C['sea'], soft='#E1EDF2',
    title='Stepping Out of the Worry Stream', short='Notice when you’ve fallen into worry, and climb back out.',
    tagline='Worry and rumination are like a fast stream. We fall in without noticing. With practice, you get quicker at spotting it and stepping back onto the bank.',
    time='3 to 4 minutes, twice a day', best='Worry, rumination, overthinking, daydreaming',
    hero=svg(f'<path d="M0,96 Q80,80 160,104 T320,96 L320,150 Q240,160 160,138 T0,150 Z" fill="{C["sea"]}"/>'
             + f'<path d="M20,116 q20,-8 40,0 M120,124 q20,-8 40,0 M220,116 q20,-8 40,0" stroke="{C["white"]}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".7"/>'
             + ground(170, C['fern']) + f'<path d="M0,0 L320,0 L320,80 Q240,90 160,84 T0,80 Z" fill="{C["mint"]}"/>' + tree(40, 82, 0.8) + tree(290, 82, 0.7)
             + person(262, 194, 0.6, C['sea'], 'wave', 'content')
             + chip(70, 108, 'what if…', C['white'], C['deep']) + chip(140, 130, 'I should have…', C['white'], C['deep']),
             'A person standing safely on a riverbank, watching worries like “what if” float past in the stream', C['cream']),
    what='The aim isn’t to stop worrying forever. It’s to notice when you’ve been pulled into the stream, acknowledge the thoughts, and make a choice: stay in, or step out and engage with what’s in front of you.',
    when=['You keep going over the same worries', 'Your mind replays conversations or mistakes', 'You lose time daydreaming when you need to focus', 'Worry keeps you awake'],
    steps=[
        dict(title='Step into the stream on purpose', text='Set a timer for 20 seconds. Let your mind daydream about something pleasant, or later on, worry about something on purpose.',
             say='“Okay mind, off you go for 20 seconds.”',
             art=svg(f'<path d="M0,110 Q80,96 160,116 T320,110 L320,180 Q240,190 160,170 T0,180 Z" fill="{C["sea"]}"/>' + head_only(160, 116, 0.85, 'anxious', body=C['sea'])
                     + cloud(70, 48, 90, 34, C['white'], text='what if…', size=11) + cloud(246, 46, 100, 34, C['white'], text='remember when…', size=10) + clock(274, 156, 18),
                     'A person waist-deep in a stream of thoughts, with a small timer set')),
        dict(title='Pause and notice', text='When the timer goes, pause. What is your mind saying right now? Acknowledge it. This step matters: it’s what makes this more than distraction.',
             say='“My mind is telling me I’ll run out of money.”',
             art=svg(f'<circle cx="160" cy="96" r="44" fill="{C["white"]}"/>' + f'<rect x="144" y="74" width="10" height="44" rx="4" fill="{C["sea"]}"/><rect x="166" y="74" width="10" height="44" rx="4" fill="{C["sea"]}"/>'
                     + t(160, 172, 'Pause. What is my mind saying?', 14, C['deep'], 800),
                     'A big pause symbol with the question “What is my mind saying?”')),
        dict(title='Step out onto the bank', text='Now engage with the world for 10 to 20 seconds. Stretch, look around the room, notice what you can see and hear, and notice what you’re doing.',
             say='“I see the lamp, I hear the fan, I’m stretching my arms.”',
             art=svg(f'<path d="M0,130 Q80,120 140,140 L140,200 L0,200 Z" fill="{C["sea"]}"/>' + f'<path d="M140,200 L140,140 Q200,126 320,136 L320,200 Z" fill="{C["fern"]}"/>'
                     + person(220, 182, 0.85, C['sea'], 'up', 'joyful') + eye(80, 50) + ear(266, 50, 0.9),
                     'A person stepping out of the water onto a grassy bank, stretching, and noticing what they can see and hear')),
        dict(title='Make a choice', text='You have a choice now: jump back into the stream, or keep your attention on what you’re doing. Both are okay in practice. What matters is that you are choosing.',
             say='“I’ll stay with my work for now.”',
             art=svg(person(160, 186, 0.9, C['sea'], 'open', 'interested') + arrow(124, 92, 76, 62, C['sea'], 5) + arrow(196, 92, 244, 62, C['moss'], 5)
                     + chip(80, 40, 'back in the stream', C['white'], C['deep']) + chip(244, 40, 'engage with life', C['white'], C['forest']),
                     'A person at a fork choosing between going back into the stream or engaging with life')),
        dict(title='Repeat a few rounds', text='Do four to six rounds, about three to four minutes in total. Start with daydreaming, then build up to worry. You’re training the muscle of noticing and returning.',
             say='“In… pause… out. In… pause… out.”',
             art=svg(''.join(f'<rect x="{30+i*44}" y="76" width="36" height="48" rx="10" fill="{C["sea"] if i%2==0 else C["fern"]}" opacity="{0.55+0.08*i}"/>' for i in range(6))
                     + ''.join(t(48+i*44, 105, ('in' if i%2==0 else 'out'), 11, C['white'], 800) for i in range(6))
                     + t(160, 160, '20 seconds in · 10 to 20 seconds out', 13, C['deep'], 800),
                     'Six alternating blocks labelled in and out, showing rounds of 20 seconds in and 10 to 20 seconds out')),
        dict(title='Bonus: set a worry time', text='Choose 10 to 15 minutes each day for worry. When worries pop up at other times, tell your mind you’ll get to them later. In worry time, notice what you care about underneath the worry, and make a small plan.',
             say='“Thanks, mind. I’ll come back to this at 5 pm.”',
             art=svg(calendar(40, 50, 110, 96, (1, 3), C['sea']) + clock(230, 98, 40, slice_=(0, 60, C['sky'])) + t(230, 166, '5:00 – 5:15', 13, C['deep'], 800)
                     + t(95, 166, 'every day', 13, C['deep'], 800),
                     'A calendar and a clock with a 15-minute slice marked as worry time')),
    ],
    together='We’ll do a few rounds together: I’ll time 20 seconds of daydreaming, then say “pause”, and help you step out. Then we’ll try it with a real worry and talk about what you noticed.',
    home=['Practise for 3 to 4 minutes, twice a day, with a timer', 'Whenever you catch yourself in the stream, take 10 seconds to stretch and look around', 'Try a daily worry time and notice what happens to worries outside it', 'Be kind to yourself: everyone falls back in. Getting out faster is the win'],
)

# ───────────────────────────── 6. HARD barriers
add(
    slug='hard-barriers', group='do', accent=C['clay'], soft='#F6E4DA',
    title='Finding Your HARD Barriers', short='Work out what’s really stopping you, and pick the right fix.',
    tagline='When something important feels impossible to start, there are usually one or more of four barriers in the way. Each one has its own antidote.',
    time='15 minutes', best='Procrastination, avoidance, stuck goals',
    hero=svg(ground(172, C['fern']) + person(70, 172, 0.8, C['clay'], 'hips', 'content')
             + ''.join(f'<rect x="{120+i*44}" y="86" width="40" height="86" rx="8" fill="{c}"/>' + t(140+i*44, 138, L, 26, C['white'], 800)
                       for i, (L, c) in enumerate((('H', C['plum']), ('A', C['sea']), ('R', C['moss']), ('D', C['clay']))))
             + flag(300, 172, C['sun']),
             'A person facing a wall of four blocks, H, A, R and D, with a goal flag on the other side', C['cream']),
    what='H.A.R.D. stands for Hooked, Avoiding discomfort, Remoteness from values and Doubtful goals. Working out which ones are in play helps us choose the right skill, instead of just “trying harder”.',
    when=['You keep putting something off', 'You want to change but feel stuck', 'A goal feels heavy or out of reach', 'You’re being hard on yourself for not doing it'],
    steps=[
        dict(title='H: Hooked', text='What reasons does your mind give for why you can’t, shouldn’t or don’t have to? What does it say will go wrong? If these thoughts hook you, you won’t move.',
             say='Antidote: unhooking skills. You can’t stop your mind saying it, but you can unhook.',
             art=svg(hook(110, 74, 1.1, C['plum']) + cloud(110, 126, 140, 42, C['lilac'], text='“I’ll do it wrong”', size=13)
                     + f'<rect x="208" y="50" width="76" height="100" rx="12" fill="{C["plum"]}"/>' + t(246, 116, 'H', 48, C['white'], 800),
                     'The letter H beside a thought on a hook: “I’ll do it wrong”')),
        dict(title='A: Avoiding discomfort', text='Growth means stepping outside your comfort zone, and that brings discomfort. Which feelings, thoughts or urges are you unwilling to have?',
             say='Antidote: open up and make room for the discomfort. Drop anchor first if it helps.',
             art=svg(person(110, 186, 0.9, C['sea'], 'open', 'anxious') + f'<circle cx="110" cy="112" r="20" fill="{C["sea"]}" opacity=".25"/>'
                     + chip(52, 60, 'anxiety', C['white'], C['deep']) + chip(166, 54, 'boredom', C['white'], C['deep'])
                     + f'<rect x="208" y="50" width="76" height="100" rx="12" fill="{C["sea"]}"/>' + t(246, 116, 'A', 48, C['white'], 800),
                     'The letter A beside a person opening their arms to make room for anxiety and boredom')),
        dict(title='R: Remoteness from values', text='When we lose sight of why something matters, it’s hard to bother. What value would you be living by if you did this?',
             say='Antidote: connect with your values. What makes this meaningful to you?',
             art=svg(compass(110, 104, 46) + f'<rect x="208" y="50" width="76" height="100" rx="12" fill="{C["moss"]}"/>' + t(246, 116, 'R', 48, C['white'], 800),
                     'The letter R beside a compass, pointing to what matters')),
        dict(title='D: Doubtful goals', text='Score your goal from 0 to 10: how realistic does it feel? Below a 7, you probably won’t follow through. Is it too big, too fast, too perfect, or missing resources like time or energy?',
             say='Antidote: make the goal smaller, simpler and easier until it scores at least 7.',
             art=svg(t(108, 70, 'How realistic?', 13, C['ink'], 800) + meter(30, 92, 156, 4, 10, C['clay'], True, 7) + t(30 + 156*0.7, 82, '7+', 11, C['forest'], 800)
                     + t(30 + 156*0.4, 128, 'now: 4', 11, C['clay'], 800)
                     + f'<rect x="208" y="50" width="76" height="100" rx="12" fill="{C["clay"]}"/>' + t(246, 116, 'D', 48, C['white'], 800),
                     'The letter D beside a realism meter at 4 out of 10, with a target line at 7')),
        dict(title='Pick your antidote', text='Look at which barriers are strongest for this goal. Choose one to work on first, with the matching skill. Small progress on one barrier often loosens the others.',
             say='“My biggest one is D. I’ll shrink the goal to 15 minutes.”',
             art=svg(''.join(f'<rect x="{34+i*66}" y="{60 if L!="D" else 44}" width="54" height="{80 if L!="D" else 96}" rx="10" fill="{c}" opacity="{1 if L=="D" else .35}"/>' + t(61+i*66, 112, L, 26, C['white'], 800)
                             for i, (L, c) in enumerate((('H', C['plum']), ('A', C['sea']), ('R', C['moss']), ('D', C['clay']))))
                     + check(259, 164, 1.4, C['forest']) + t(160, 172, 'start here', 12, C['forest'], 800, 'end'),
                     'Four letter blocks with D highlighted and ticked as the one to start with')),
    ],
    together='We’ll choose one goal you’ve been stuck on and go through all four barriers together. Then we’ll pick the barrier to tackle first and practise its antidote in the session.',
    home=['Use the notes box below to write your barriers for one goal', 'Score your goal for realism. Shrink it until it’s a 7 or more', 'Notice which barrier shows up most often for you', 'Be kind to yourself: barriers are normal, not a character flaw'],
    notes=True,
)

# ───────────────────────────── 7. Making tasks doable
add(
    slug='doable-tasks', group='do', accent=C['moss'], soft='#E3ECDF',
    title='Making Tasks Doable', short='Shrink big, scary tasks into steps you can actually start.',
    tagline='If a task feels too big, too vague or too hard, it’s natural to freeze or put it off. These simple tweaks turn it into something you can actually begin.',
    time='5 to 10 minutes of planning', best='Overwhelm, procrastination, big projects',
    hero=svg(stairs(60, 176, 6, 34, 20, C['fern']) + person(94, 136, 0.48, C['clay'], 'wave', 'excited') + flag(268, 56, C['sun']) + sprig(30, 176, 1) + sprig(300, 176, 0.9),
             'A person climbing a gentle staircase of small steps towards a flag', C['cream']),
    what='Mix and match these strategies. You don’t need them all. Pick whichever makes the task feel realistic and doable for you, right now, with the energy you have today.',
    when=['A task feels overwhelming', 'You don’t know where to start', 'You keep running out of time', 'You start strong and then stall'],
    steps=[
        dict(title='Make it specific', text='Swap vague goals for specific actions. Say what you’ll do, when and where.',
             say='Not “get fit”, but “walk for 20 minutes on Thursday at lunchtime.”',
             art=svg(cloud(84, 92, 110, 50, C['white'], text='“get fit”', size=14, color=C['grey']) + arrow(150, 96, 184, 96, C['moss'], 4)
                     + card(192, 56, 110, 82, C['white']) + f'<rect x="192" y="56" width="110" height="12" rx="6" fill="{C["moss"]}"/>' + t(247, 88, 'Thu 12:30', 13, C['forest'], 800) + t(247, 106, '20-min walk', 12, C['ink'], 700) + t(247, 124, 'park loop', 11, C['grey'], 700),
                     'A vague cloud saying “get fit” turning into a specific card: Thursday 12:30, 20-minute walk')),
        dict(title='Schedule it', text='Block out time in a calendar or planner, and add a reminder. Tasks with a time slot are far more likely to happen.',
             say='“It’s in my calendar with an alarm 10 minutes before.”',
             art=svg(calendar(52, 44, 140, 116, (1, 2), C['moss']) + phone(250, 100, 1.5) + f'<circle cx="262" cy="70" r="9" fill="{C["clay"]}"/>' + t(262, 74, '!', 12, C['white'], 800),
                     'A calendar with one time slot highlighted and a phone showing a reminder')),
        dict(title='Make it smaller, simpler, easier', text='If it still feels too hard, break it down again. Keep shrinking until the first step feels almost too easy.',
             say='“Gym twice a week” → “gym once for 10 minutes” → “a 10-minute walk.”',
             art=svg(f'<rect x="30" y="56" width="90" height="90" rx="12" fill="{C["moss"]}"/>' + arrow(128, 100, 150, 100, C['ink'], 3)
                     + f'<rect x="158" y="76" width="56" height="56" rx="10" fill="{C["fern"]}"/>' + arrow(222, 104, 242, 104, C['ink'], 3)
                     + f'<rect x="250" y="92" width="30" height="30" rx="8" fill="{C["sun"]}"/>' + t(75, 166, 'too big', 11, C['ink'], 700) + t(186, 152, 'smaller', 11, C['ink'], 700) + t(265, 142, 'doable!', 11, C['forest'], 800),
                     'A big block shrinking into a medium block and then a small, doable block')),
        dict(title='Allow more time', text='Most of us underestimate how long things take. Give yourself more time, or plan to do less in each time slot.',
             say='“I’ll give it an hour, not 30 minutes.”',
             art=svg(clock(110, 100, 52, slice_=(0, 180, C['sky'])) + t(110, 176, 'what I guessed', 11, C['ink'], 700)
                     + clock(234, 100, 52, slice_=(0, 300, C['butter'])) + t(234, 176, 'what I’ll allow', 11, C['ink'], 700),
                     'Two clocks: a small slice for what was guessed and a much bigger slice for what to allow')),
        dict(title='Nibble away at it', text='Most tasks don’t need doing in one go. Do a small piece now and another later. A little each day adds up.',
             say='“200 words a day, not 5,000 words on Sunday.”',
             art=svg(f'<circle cx="110" cy="100" r="58" fill="{C["sun"]}"/><path d="M110,100 L168,100 A58,58 0 0 0 151,59 Z" fill="{C["mint"]}"/><path d="M110,100 L151,59 A58,58 0 0 0 110,42 Z" fill="{C["mint"]}"/>'
                     + ''.join(check(214, 64 + i*28, 1.1, C['moss'], i < 2) + lines(232, 64 + i*28, 54, 1, 0, C['white'], 7) for i in range(4)),
                     'A round task with a couple of slices taken out, next to a list with the first two pieces ticked off')),
        dict(title='Use the 7 Rs', text='Bring in support from the 7 Rs: Reminders, Records, Rewards, Routines, Relationships, Reflecting, and Restructuring your environment.',
             say='“A sticky note on the door, a friend to text, a treat after.”',
             art=svg(''.join(
                 f'<g transform="translate({40 + (i%4)*80},{62 + (i//4)*74})"><circle r="26" fill="{c}"/>' + t(0, 5, n, 11, C['white'], 800) + '</g>'
                 for i, (n, c) in enumerate((('Remind', C['sea']), ('Record', C['plum']), ('Reward', C['sun']), ('Routine', C['moss']),
                                             ('People', C['clay']), ('Reflect', C['deep']), ('Space', C['fern'])))),
                 'Seven circles for the 7 Rs: reminders, records, rewards, routines, relationships, reflecting and restructuring your space')),
    ],
    together='Bring one task that’s been hanging over you. We’ll make it specific, shrink it, schedule the first step and choose one or two of the 7 Rs to help. You might even start it in the session.',
    home=['Pick one stuck task and shrink it until the first step feels easy', 'Schedule that first step with a reminder', 'Choose one of the 7 Rs to try this week', 'Celebrate small wins: they count'],
)

# ───────────────────────────── 8. Time blindness
add(
    slug='time-blindness', group='do', accent=C['sun'], soft='#FBF0D2', accent_text=C['forest'],
    title='Guess, Track, Adjust', short='Get a truer sense of time with a simple experiment.',
    tagline='Losing track of time, running late and underestimating tasks are really common. This gentle experiment helps you learn your own time patterns, without judgement.',
    time='A few minutes a day for a week', best='Running late, missed deadlines, losing track of time',
    hero=svg(clock(110, 100, 60, slice_=(0, 120, C['butter']))              + card(196, 76, 104, 84, C['white']) + t(248, 100, 'guess: 10', 12, C['ink'], 700) + t(248, 122, 'real: 25', 12, C['clay'], 800) + t(248, 146, '+15 buffer', 12, C['moss'], 800),
             'A clock next to a note: guessed 10 minutes, really 25, so add a 15-minute buffer', C['cream']),
    what='“Time blindness” means finding it hard to sense and manage time. It’s not laziness. By noticing your sticking points, catching your mind’s overly hopeful guesses, and checking them against reality, you can plan in a way that works for your brain.',
    when=['You’re often running late', 'Tasks always take longer than you think', 'You lose hours on one thing and forget others', 'You feel like there’s never enough time'],
    steps=[
        dict(title='Notice your sticky moments', text='Get curious, not critical. When and where do you most often run into trouble with time? Which kinds of tasks?',
             say='“Mornings before work, and whenever I start on my emails.”',
             art=svg(person(100, 186, 0.9, C['sun'], 'down', 'confused', legs=C['forest']) + f'<circle cx="190" cy="80" r="28" fill="none" stroke="{C["forest"]}" stroke-width="5"/><line x1="210" y1="100" x2="236" y2="126" stroke="{C["forest"]}" stroke-width="7" stroke-linecap="round"/>'
                     + chip(262, 50, 'mornings', C['white'], C['forest']) + chip(262, 150, 'emails', C['white'], C['forest']),
                     'A person looking through a magnifying glass at sticky moments like mornings and emails')),
        dict(title='Catch the “one more thing” story', text='Notice the thoughts that make you late, like “I’ll just do one more thing.” Thank your mind, and let it go.',
             say='“Thanks, mind. I want to get there on time, so this can wait.”',
             art=svg(head_only(96, 124, 1.0, 'content', body=C['sun']) + cloud(220, 70, 150, 46, C['white'], tail=(130, 96), text='“just one more thing…”', size=12)
                     + f'<line x1="150" y1="50" x2="290" y2="92" stroke="{C["clay"]}" stroke-width="4" stroke-linecap="round" opacity=".8"/>',
                     'A person noticing and crossing out the thought “just one more thing”')),
        dict(title='Write down your mind’s guess', text='Before you start a task, note how long your mind says it will take.',
             say='“Mind says: shower and dressed in 10 minutes.”',
             art=svg(card(90, 40, 140, 120, C['white']) + t(160, 70, 'My guess', 14, C['forest'], 800) + t(160, 112, '10 min', 26, C['ink'], 800) + lines(112, 136, 96, 1, 0, C['mint'], 5)
                     + f'<path d="M248,150 L272,60 L282,64 L258,154 Z" fill="{C["sun"]}"/><path d="M248,150 L258,154 L250,162 Z" fill="{C["ink"]}"/>',
                     'A note card saying “My guess: 10 minutes” with a pencil')),
        dict(title='Time it for real', text='Use a timer or the clock on your phone to track how long it really takes. No pressure to go faster, just collect the facts.',
             say='“Started 7:40… finished 8:05.”',
             art=svg(phone(110, 100, 2.2, C['butter']) + t(110, 104, '25:00', 14, C['ink'], 800) + clock(230, 100, 46, slice_=(0, 150, C['butter'])),
                     'A phone stopwatch showing 25 minutes next to a clock')),
        dict(title='Compare the gap', text='Look at your guess next to the real time. Track it over several days. How big is the gap, usually?',
             say='“My mind usually guesses about half the real time.”',
             art=svg(''.join(
                 f'<rect x="{46+i*68}" y="{160-g*4}" width="22" height="{g*4}" rx="5" fill="{C["sky"]}"/><rect x="{70+i*68}" y="{160-r*4}" width="22" height="{r*4}" rx="5" fill="{C["clay"]}"/>' + t(69+i*68, 178, d, 11, C['ink'], 700)
                 for i, (g, r, d) in enumerate(((10, 25, 'Mon'), (15, 28, 'Tue'), (10, 22, 'Wed'), (12, 26, 'Thu'))))
                 + chip(96, 34, 'guess', C['sky'], C['ink']) + chip(170, 34, 'real', C['clay'], C['white']),
                 'A bar chart comparing guessed times with real times across four days; the real bars are about twice as tall')),
        dict(title='Add a buffer and supports', text='Use what you learned. Add extra time to your plans, even if you think you won’t need it. Bring in alarms, routines, a visual schedule, or a friend who can give you a nudge.',
             say='“I’ll plan 30 minutes to get ready, and set a leave-the-house alarm.”',
             art=svg(card(30, 50, 170, 110, C['white']) + ''.join(
                 f'<rect x="44" y="{62+i*24}" width="{w}" height="16" rx="5" fill="{c}"/>' + t(52 + w, 74+i*24, n, 10, C['ink'], 700, 'start')
                 for i, (w, c, n) in enumerate(((70, C['sky'], 'get ready'), (34, C['butter'], 'buffer'), (52, C['fern'], 'travel'), (30, C['butter'], 'buffer'))))
                 + clock(256, 84, 30) + t(256, 140, 'alarm', 12, C['ink'], 800) + f'<path d="M232,58 l-8,-8 M280,58 l8,-8" stroke="{C["clay"]}" stroke-width="4" stroke-linecap="round"/>',
                 'A visual schedule with buffer blocks between activities, and an alarm clock')),
    ],
    together='We’ll pick one daily routine to experiment with, like getting out the door. Together we’ll set up a simple way to record guesses and real times, and decide on one support to add.',
    home=['Guess, then time, one routine task each day this week', 'Notice your mind’s typical gap, kindly', 'Add a buffer to your plans', 'Try one support: an alarm, a visual schedule or a friend’s nudge'],
    notes=True,
)

# ───────────────────────────── 9. Sensory overload
add(
    slug='sensory-overload', group='feel', accent=C['plum'], soft='#EDE5EF',
    title='Calming Sensory Overload', short='A toolkit for when sights, sounds or textures get too much.',
    tagline='When there’s too much to see, hear, smell or feel, your body’s alarm system can kick in. These tools help you turn things down, steady yourself and recover.',
    time='In the moment, and afterwards', best='Noisy, bright, crowded or busy places',
    hero=svg(person(160, 186, 0.95, C['plum'], 'heart', 'tranquil') + headphones(160, 80, 1.0, C['deep'])
             + ''.join(f'<path d="M{x},{y} l{dx},{dy}" stroke="{C["grey"]}" stroke-width="3" stroke-linecap="round" opacity=".5"/>' for x, y, dx, dy in ((70, 50, -16, -10), (60, 90, -20, 0), (250, 50, 16, -10), (262, 90, 20, 0), (74, 130, -16, 10), (248, 130, 16, 10)))
             + f'<circle cx="160" cy="110" r="78" fill="none" stroke="{C["lilac"]}" stroke-width="8" opacity=".9"/>',
             'A calm person wearing headphones inside a soft protective circle, with noise lines kept outside', C['cream']),
    what='Sensory overload isn’t a weakness. Anything you can see, hear, touch, taste or smell can trigger it, and it often brings frustration, anxiety or a strong urge to escape. The goal is to look after yourself before, during and after.',
    when=['Shops, parties, concerts or busy public transport', 'Bright lights, strong smells or scratchy clothes', 'When you feel irritable, panicky or want to escape', 'After a long day of too much input'],
    steps=[
        dict(title='Spot the early signs', text='Learn your personal warning signs, so you can act sooner. What do you notice in your body and mood when it starts building?',
             say='“Jaw clenching, snapping at people, wanting to cover my ears.”',
             art=svg(person(160, 190, 1.0, C['plum'], 'hips', 'frustrated') + chip(66, 60, 'clenched jaw', C['white'], C['plum']) + chip(258, 60, 'irritable', C['white'], C['plum'])
                     + chip(62, 130, 'want to escape', C['white'], C['plum']) + chip(260, 130, 'hard to think', C['white'], C['plum']),
                     'A person with warning signs around them: clenched jaw, irritable, wanting to escape, hard to think')),
        dict(title='Turn down the input', text='Reduce what’s coming in where you can: earplugs, noise-cancelling headphones, sunglasses, a quieter spot, dimmer lights, softer clothes, cutting out tags.',
             say='“I keep my earplugs and sunglasses in my bag.”',
             art=svg(headphones(70, 100, 1.4, C['deep']) + f'<g transform="translate(160,100)"><circle cx="-18" cy="0" r="14" fill="{C["ink"]}"/><circle cx="18" cy="0" r="14" fill="{C["ink"]}"/><line x1="-4" y1="0" x2="4" y2="0" stroke="{C["ink"]}" stroke-width="4"/></g>'
                     + f'<g transform="translate(250,100)"><path d="M-14,-20 h28 l-6,26 h-16 Z" fill="{C["butter"]}"/><line x1="0" y1="6" x2="0" y2="26" stroke="{C["ink"]}" stroke-width="3"/><path d="M-10,-2 h20" stroke="{C["sun"]}" stroke-width="3"/></g>'
                     + t(70, 160, 'quieter', 11, C['ink'], 700) + t(160, 160, 'shade', 11, C['ink'], 700) + t(250, 160, 'dimmer', 11, C['ink'], 700),
                     'Headphones, sunglasses and a dimmed lamp for reducing sensory input')),
        dict(title='Drop anchor and make room', text='Acknowledge what you’re feeling, come back into your body, and notice one calming thing around you. Make room for the discomfort while you decide what to do.',
             say='“This is overload. Feet on the ground. I can see the exit and the green plant.”',
             art=svg(anchor(110, 110, 1.3, C['plum']) + f'<circle cx="230" cy="100" r="46" fill="{C["white"]}"/>' + t(230, 92, 'A · C · E', 16, C['plum'], 800) + t(230, 114, 'see page 1', 11, C['grey'], 700),
                     'An anchor beside the letters A, C, E, linking to the dropping anchor skill')),
        dict(title='Soothe yourself afterwards', text='After an overload, give your nervous system time to settle. Find a quiet place, a warm drink, a soft blanket, gentle music or time with a pet.',
             say='“Quiet room, tea, weighted blanket, 20 minutes.”',
             art=svg(f'<rect x="60" y="110" width="200" height="54" rx="20" fill="{C["lilac"]}"/><rect x="60" y="94" width="60" height="36" rx="14" fill="{C["white"]}"/>'
                     + f'<path d="M210,74 h30 v26 a8,8 0 0 1 -8,8 h-14 a8,8 0 0 1 -8,-8 Z" fill="{C["clay"]}"/><path d="M240,80 q10,3 0,14" stroke="{C["clay"]}" stroke-width="4" fill="none"/>'
                     + f'<path d="M218,66 q-4,-8 2,-14 M228,66 q-4,-8 2,-14" stroke="{C["grey"]}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
                     + t(160, 186, 'rest · warmth · quiet', 13, C['plum'], 800),
                     'A cosy couch with a pillow and a warm cup of tea')),
        dict(title='Speak up for what you need', text='It’s okay to ask for changes, set limits, or leave politely. A few prepared phrases make it easier in the moment.',
             say='“Could you please turn the music down?” “I need a short break, I’ll be back.”',
             art=svg(person(96, 186, 0.85, C['plum'], 'wave', 'insecure') + card(152, 48, 148, 64, C['white'], 14) + f'<polygon points="152,80 138,86 152,92" fill="{C["white"]}"/>'
                     + t(226, 76, 'Could you turn', 12, C['plum'], 700) + t(226, 94, 'the music down?', 12, C['plum'], 700),
                     'A person politely asking: “Could you turn the music down?”')),
        dict(title='Look after the basics', text='Sleep, food, movement, rest and less alcohol all make you more resilient to sensory input. Small improvements help.',
             say='“I cope better when I’ve slept and eaten.”',
             art=svg(''.join(f'<g transform="translate({50+i*74},96)"><circle r="30" fill="{c}"/>' + t(0, 52, n, 11, C['ink'], 700) + '</g>'
                             for i, (n, c) in enumerate((('sleep', C['sky']), ('food', C['butter']), ('move', C['fern']), ('rest', C['lilac']))))
                     + f'<path d="M42,90 a12,12 0 1 0 16,-12 a9,9 0 1 1 -16,12 Z" fill="{C["deep"]}"/>'
                     + f'<circle cx="124" cy="96" r="12" fill="{C["clay"]}"/><path d="M124,84 q4,-8 10,-6" stroke="{C["moss"]}" stroke-width="3" fill="none"/>'
                     + f'<path d="M188,108 l10,-22 l12,12 l12,-8" stroke="{C["forest"]}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                     + heart(272, 98, 0.8, C['plum']),
                     'Four circles for sleep, food, movement and rest')),
    ],
    together='We’ll map your common triggers and early signs, then build a personal “overload kit”: what to carry, what to say, and how to recover. We may practise dropping anchor with some mild sensory input.',
    home=['Write down your top three triggers and early signs', 'Pack a small kit: earplugs, sunglasses, something soothing', 'Practise one “speak up” phrase out loud', 'Plan your recovery time after busy events'],
)

# ───────────────────────────── 10. Values
add(
    slug='values', group='found', accent=C['clay'], soft='#F6E4DA',
    title='Connecting With Your Values', short='Find what truly matters to you, and use it as a compass.',
    tagline='Values are what you want to stand for and how you want to treat yourself, others and the world. They’re a compass that helps you choose your direction, even when things are hard.',
    time='15 to 20 minutes', best='Motivation, direction, hard decisions',
    hero=svg(ground(170, C['fern']) + f'<path d="M110,200 Q150,150 250,110" stroke="{C["sand"]}" stroke-width="22" fill="none"/>'
             + person(120, 176, 0.75, C['clay'], 'point', 'interested') + compass(262, 70, 32) + tree(40, 172, 0.8) + sprig(300, 172, 1),
             'A person pointing along a path towards a compass on the horizon', C['cream']),
    what='Values aren’t goals you tick off. They’re ongoing qualities, like being caring, curious, brave or creative. When you connect with them, hard things feel more worth doing, and you can live by them in small ways every day.',
    when=['You feel flat, unmotivated or directionless', 'You’re facing a hard choice', 'You want a reason to do something uncomfortable', 'Life feels busy but not meaningful'],
    steps=[
        dict(title='Ask what really matters', text='In the big picture, what do you want your life to be about? What gives you a sense of meaning or energy, even a little?',
             say='“Being there for my sister. Learning new things. Making stuff.”',
             art=svg(head_only(110, 124, 1.1, 'awed', body=C['clay']) + cloud(232, 64, 130, 44, C['white'], tail=(150, 90), text='what matters?', size=13) + heart(236, 140, 1.4, C['clay']),
                     'A person wondering “what matters?” with a heart nearby')),
        dict(title='Imagine the birthday speech', text='Picture a future birthday. Someone you care about stands up to talk about you, in a world where you’ve lived as the person you want to be. What would you love to hear?',
             say='“You were always kind, you kept learning, and you made us laugh.”',
             art=svg(f'<rect x="100" y="110" width="120" height="50" rx="8" fill="{C["blush"]}"/><rect x="100" y="110" width="120" height="14" rx="7" fill="{C["white"]}"/>'
                     + ''.join(f'<rect x="{x}" y="92" width="6" height="20" rx="2" fill="{C["sun"]}"/><path d="M{x+3},84 q4,4 0,8 q-4,-4 0,-8 Z" fill="{C["clay"]}"/>' for x in (128, 157, 186))
                     + person(48, 186, 0.6, C['moss'], 'wave', 'joyful') + card(196, 30, 110, 46, C['white'], 14) + t(251, 58, '“so kind…”', 13, C['clay'], 800),
                     'A birthday cake with candles, and a friend giving a speech: “so kind…”')),
        dict(title='Look beneath the pain', text='Painful feelings often point to what we care about. What does your worry, sadness or frustration show you is important?',
             say='“I worry about my friendships because connection matters to me.”',
             art=svg(storm(110, 70, 0.62, C['grey'], False) + arrow(156, 100, 196, 112, C['ink'], 3) + heart(236, 112, 1.8, C['clay']) + t(110, 140, 'worry', 12, C['grey'], 800) + t(236, 160, 'care', 12, C['clay'], 800),
                     'A grey cloud of worry with an arrow pointing to a heart labelled care')),
        dict(title='Choose a few value words', text='Pick two or three words that capture what you want to stand for right now. There’s no right answer, and they can change over time.',
             say='Kind. Curious. Brave.',
             art=svg(''.join(chip(x, y, w, f, c, 13) for x, y, w, f, c in (
                 (78, 60, 'kind', C['clay'], C['white']), (170, 56, 'curious', C['white'], C['ink']), (254, 64, 'brave', C['clay'], C['white']),
                 (90, 104, 'playful', C['white'], C['ink']), (190, 104, 'honest', C['white'], C['ink']), (270, 108, 'fair', C['white'], C['ink']),
                 (70, 148, 'creative', C['clay'], C['white']), (170, 150, 'caring', C['white'], C['ink']), (256, 150, 'patient', C['white'], C['ink']))),
                 'Word chips such as kind, curious, brave, playful, honest and creative, with a few chosen')),
        dict(title='Take one small step', text='Choose one tiny action this week that lives out a value. Small and doable is perfect.',
             say='“Being caring: text my sister to ask how her week went.”',
             art=svg(''.join(f'<ellipse cx="{50+i*48}" cy="{160-i*20}" rx="10" ry="15" fill="{C["clay"]}" opacity="{0.4+0.15*i}" transform="rotate(20 {50+i*48} {160-i*20})"/>' for i in range(5))
                     + compass(278, 56, 26),
                     'Small footprints stepping up towards a compass')),
    ],
    together='We’ll explore your values together using one or two of these exercises, and link them to the goals you’re working on. You’ll leave with a few value words and one small step.',
    home=['Try the Core Values Sort to find your top five values', 'Write your value words somewhere you’ll see them', 'Each day, notice one small moment you lived a value', 'When something feels hard, ask: what value would this serve?', 'Bring your words next session so we can build on them'],
    notes=True,
)

_order = ['found', 'feel', 'do', 'pause']
SKILLS.sort(key=lambda k: _order.index(k['group']))
for _s in SKILLS:
    if _s['slug'] != 'time-blindness':
        for _st in _s['steps']:
            _st['art'] = _st['art'].replace('<rect width="320" height="200" rx="18" fill="#DCE8D5"/>', f'<rect width="320" height="200" rx="18" fill="{_s["soft"]}"/>', 1)


# ═════════════ Added 2026-12-16 from new folder material ═════════════
G['rel'] = ('Relationships', 'For the people who matter most to you')


def pmm_art(cy, rx, ry, label, arms='down', extra=''):
    glow = ''.join(f'<ellipse cx="160" cy="{cy}" rx="{rx*k}" ry="{ry*k}" fill="{C["sun"]}" opacity="{o}"/>' for k, o in ((1.5, .18), (1.0, .35)))
    return svg(glow + person(160, 188, 1.05, C['moss'], arms, 'closed') + extra
               + chip(62, 56, 'tense gently', C['white'], C['forest']) + chip(62, 84, 'notice', C['white'], C['forest'])
               + chip(258, 56, 'ease off slowly', C['white'], C['forest']) + chip(258, 84, 'notice again', C['white'], C['forest'])
               + t(160, 30, label, 13, C['forest'], 800), f'A person with eyes closed, a warm glow over their {label.lower()}, tensing and then slowly easing off')


_pmm = dict(
    slug='muscle-mindfulness', group='found', accent=C['sun'], soft='#FBF0D2', accent_text=C['forest'],
    title='Progressive Muscle Mindfulness', short='Tense and ease each part of your body, and simply notice.',
    tagline='Move slowly through your body from your feet to your head, gently tensing each area and then easing off, noticing every sensation with curiosity.',
    time='10 to 15 minutes', best='Restlessness, building focus, reconnecting with your body',
    hero=svg(''.join(f'<circle cx="160" cy="{y}" r="{r}" fill="{C["sun"]}" opacity="{o}"/>' for y, r, o in ((112, 88, .12), (112, 62, .2)))
             + person(160, 188, 1.05, C['moss'], 'heart', 'tranquil') + sprig(40, 186, 1.2) + sprig(284, 186, 1.0, C['moss'])
             + ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="{C["sun"]}"/>' for x, y in ((92, 60), (228, 70), (82, 130), (240, 140))),
             'A calm person with eyes closed, surrounded by a soft warm glow', C['cream']),
    what='This isn’t a relaxation exercise, though you might feel calmer afterwards. The aim is to notice the feelings in your body as you tense and then release each group of muscles, and let them be however they are. Tense firmly but gently, never to the point of strain. Your mind will chatter away like a radio in the background, and that’s fine.',
    when=['You’re building your attention “muscles”, starting with an easier practice', 'You feel restless, fidgety or disconnected from your body', 'Sitting still with your breath feels too hard right now', 'You want a few minutes to reset between tasks'],
    steps=[
        dict(title='Get comfortable', text='Sit, lie down or stand, whatever suits you. Close your eyes, or rest your gaze on one spot.',
             say='“I’m settling in. I’ll just notice whatever comes up.”',
             art=svg(f'<rect x="70" y="120" width="180" height="52" rx="20" fill="{C["sand"]}"/><rect x="88" y="84" width="144" height="50" rx="18" fill="{C["butter"]}"/>'
                     + head_only(160, 78, 0.9, 'tranquil', body=C['moss']) + t(160, 190, 'sit · lie · stand', 13, C['forest'], 800),
                     'A person sitting comfortably on a cushioned seat with eyes closed')),
        dict(title='Feet', text='Curl your toes and the arches of your feet. Hold for about five seconds and notice the feelings on top, underneath and in your toes. Then, very slowly, ease off and notice what changes.',
             say='“Tight… and now softening.”', art=pmm_art(184, 34, 12, 'Feet')),
        dict(title='Legs', text='Tense your calves and shins, hold and notice, then slowly let go. Then do the same with your thighs.',
             say='“Calves… thighs… just noticing.”', art=pmm_art(160, 26, 30, 'Legs')),
        dict(title='Tummy and chest', text='Gently suck in your stomach. Notice the feelings in your tummy and chest, then ease off slowly.',
             say='“There’s tightness here, and I’m letting it be.”', art=pmm_art(124, 30, 24, 'Tummy and chest')),
        dict(title='Back, hands and arms', text='Squeeze your shoulders together behind you, then release. Next, clench your fists and tense all the way up your arms, then slowly let go.',
             say='“Shoulders back… fists tight… and ease.”', art=pmm_art(112, 52, 28, 'Back, hands and arms', 'open')),
        dict(title='Neck, face and head', text='Scrunch up your forehead and the muscles around your eyes, and clench your jaw. Notice, then slowly soften.',
             say='“Scrunch… and soften.”', art=pmm_art(82, 22, 24, 'Neck, face and head')),
        dict(title='Whole body, then come back', text='Tense your whole body at once from head to toe, hold, then slowly let go. Finally, stretch, open your eyes, and notice where you are and what you’re doing.',
             say='“Whole body… release… and I’m back in the room.”', art=pmm_art(118, 40, 72, 'Whole body', 'up')),
    ],
    together='We’ll do a full round together, with me guiding each area and the pauses. If you get hooked by a thought along the way, that’s normal: notice what hooked you and come back to your body. Afterwards we’ll talk about what you noticed.',
    home=['Practise once a day, or use just two or three areas if time is short', 'Tense gently, never to the point of pain', 'Notice sensations with curiosity, as if for the first time', 'Skip or adapt any area that’s painful or injured'],
)

_rel = dict(
    slug='relationship-values', group='rel', accent=C['clay'], soft='#F6E4DA',
    title='Kinder Thinking in Relationships', short='For partners, friends and family: unhook from harsh thoughts and act on your values.',
    tagline='When we’re hooked by unhelpful thoughts about someone close, whether a partner, friend or family member, we often act in ways that hurt the relationship. This practice helps you unhook and think in a way that fits who you want to be with them.',
    time='15 to 20 minutes', best='Conflict, resentment, harsh thoughts about a partner, friend or family member',
    hero=svg(ground(176, C['fern']) + person(110, 178, 0.9, C['clay'], 'reach', 'loving') + person(212, 178, 0.9, C['sea'], 'reach', 'calm', flip=True)
             + heart(161, 56, 1.6, C['clay']) + sprig(40, 176, 1.1) + sprig(286, 176, 1.0, C['moss']),
             'Two people reaching towards each other with a heart between them', C['cream']),
    what='This works for any important relationship: a partner, a friend, a parent, a sibling or a child. It follows five steps: find what you want to stand for, notice the thoughts that hook you, see how those thoughts drive your actions, unhook from them, and then find a new way of thinking that serves your values.',
    when=['You keep having the same argument', 'Your mind is full of blame, criticism or “they always…” thoughts', 'You want to show up better for someone you care about', 'You feel stuck or distant in a relationship'],
    steps=[
        dict(title='Find your relationship values', text='Imagine it’s a year from now and, as if by magic, you’ve both healed and built a wonderful relationship. Someone asks that person (a partner, friend or family member) what you stand for and your greatest qualities. What would you love to hear them say? This is a daydream, not what they’d realistically say.',
             say='“That I’m patient, playful, and I really listen.”',
             art=svg(person(84, 186, 0.85, C['sea'], 'wave', 'loving') + card(140, 34, 160, 96, C['white'], 16) + f'<polygon points="140,80 126,88 140,94" fill="{C["white"]}"/>'
                     + t(220, 60, 'Their greatest', 12, C['clay'], 800) + t(220, 76, 'qualities are…', 12, C['clay'], 800)
                     + chip(184, 104, 'patient', C['blush'], C['clay'], 11) + chip(254, 104, 'playful', C['blush'], C['clay'], 11)
                     + f'<path d="M236,150 l6,-12 l6,12 l-12,-8 h12 Z" fill="{C["sun"]}"/><path d="M270,168 l4,-8 l4,8 l-8,-5 h8 Z" fill="{C["sun"]}"/>',
                     'Someone being asked about you, describing your best qualities, such as patient and playful')),
        dict(title='Notice the unhelpful thoughts', text='What does your mind say about them, or about you, when things get tense? Write the thoughts down, just as they are.',
             say='“They never listen.” “I always mess this up.”',
             art=svg(head_only(160, 128, 1.1, 'resentful', body=C['clay']) + cloud(68, 52, 110, 38, C['white'], text='“they never listen”', size=11)
                     + cloud(250, 52, 112, 38, C['white'], text='“it’s hopeless”', size=11) + cloud(262, 128, 96, 34, C['white'], text='“not again”', size=11),
                     'A worried person surrounded by thoughts: they never listen, it’s hopeless, not again')),
        dict(title='Make the link', text='Notice what you do when those thoughts hook you, and what that does to the relationship. No blame, just honest noticing.',
             say='“When I’m hooked by ‘they never listen’, I go quiet and sulk, and we drift further apart.”',
             art=svg(cloud(64, 100, 96, 40, C['lilac'], text='hooked by\na thought', size=10)
                     + arrow(116, 100, 142, 100, C['ink'], 3) + card(146, 78, 70, 44, C['white'], 12) + t(181, 98, 'go quiet,', 11, C['ink'], 700) + t(181, 112, 'snap', 11, C['ink'], 700)
                     + arrow(220, 100, 244, 100, C['ink'], 3) + person(254, 180, 0.5, C['clay'], 'down', 'disappointed') + person(284, 180, 0.5, C['sea'], 'down', 'flat', flip=True)
                     + t(132, 162, 'thought → action → distance', 12, C['clay'], 800),
                     'A chain: a hooked thought leads to an action like going quiet, which leads to two people feeling distant')),
        dict(title='Unhook from them', text='Use your unhooking skills. Name the thought, name the story, and thank your mind. The thought can be there without steering what you do.',
             say='“Ah, the ‘they never listen’ story. Thanks, mind.”',
             art=svg(head_only(96, 128, 1.05, 'content', body=C['clay']) + hook(214, 80, 1.0, C['plum']) + cloud(226, 118, 128, 38, C['lilac'], text='“they never listen”', size=11)
                     + t(220, 174, 'noticed and named', 13, C['plum'], 800),
                     'A calm person looking at a hooked thought from a distance')),
        dict(title='Find a more helpful way of thinking', text='Ask yourself: thinking in line with my values, what would help here? Often this means a kinder, more compassionate view of them and of yourself. Then choose one action that fits.',
             say='“We’re both tired. I value patience, so I’ll ask to talk after dinner.”',
             art=svg(person(110, 186, 0.9, C['clay'], 'heart', 'loving') + cloud(222, 62, 150, 52, C['butter'], tail=(140, 90), text='“we’re both tired,\nlet’s try later”', size=11)
                     + heart(222, 140, 1.2, C['clay']) + chip(222, 172, 'patient', C['white'], C['clay']),
                     'A person with a kinder thought, “we’re both tired, let’s try later”, linked to the value of patience')),
    ],
    together='We’ll choose one important relationship (a partner, a friend or someone in your family) and go through the five steps together. The values questions can be a short eyes-closed exercise or a normal conversation, whichever suits you.',
    home=['Write down two or three of your relationship values', 'Notice your most common hooking thought about this person', 'When you catch it, name it and remember your values', 'Try one small values-based action this week, and notice what happens'],
    notes=True,
)

SKILLS.insert([s['slug'] for s in SKILLS].index('choice-point') + 1, _pmm)
SKILLS.append(_rel)
for _s in (_pmm, _rel):
    for _st in _s['steps']:
        _st['art'] = _st['art'].replace('<rect width="320" height="200" rx="18" fill="#DCE8D5"/>', f'<rect width="320" height="200" rx="18" fill="{_s["soft"]}"/>', 1)
_order = ['found', 'feel', 'do', 'pause', 'rel']
SKILLS.sort(key=lambda k: _order.index(k['group']))


# ═════════════ Added 2026-12-16: Working with Anger ═════════════
_anger = dict(
    slug='working-with-anger', group='feel', accent=C['clay'], soft='#F6E4DA',
    title='Working With Anger', short='Feel the anger fully, without letting it push you around.',
    tagline='Anger is a normal human feeling, the “fight” part of our fight-or-flight system. You can’t stop it showing up, but you can learn to handle it so it doesn’t control what you say and do.',
    time='5 to 15 minutes', best='Irritation, frustration, snapping at people, rage',
    hero=svg(person(108, 186, 1.0, C['sea'], 'heart', 'resentful')
             + ''.join(f'<path d="M{44+dx},{104+dy} q-9,-15 0,-27 q9,12 0,27 Z" fill="{c}"/>' for dx, dy, c in ((-6, 0, C['clay']), (2, -4, C['sun']), (8, 2, C['clay'])))
             + card(170, 52, 128, 96, C['white'], 16) + t(246, 80, 'feeling', 13, C['clay'], 800) + arrow(234, 90, 234, 112, C['ink'], 3)
             + t(234, 132, 'my choice', 13, C['moss'], 800) + f'<line x1="186" y1="100" x2="282" y2="100" stroke="{C["sand"]}" stroke-width="2" stroke-dasharray="4 4"/>',
             'A calm person with a small flame at their chest, and a note showing that the feeling and the choice of action are separate', C['cream']),
    what='Anger only becomes a problem when it hooks us and drives actions that make life worse, like shouting, sulking or saying things we regret. This practice separates the feeling from the action. You notice anger, name it, make room for it, learn from it, and then choose what to do.',
    when=['You snap, shout or go cold when you’re annoyed', 'Small frustrations build up into big blow-ups', 'You feel guilty or ashamed after getting angry', 'Anger is getting in the way of your relationships or work'],
    steps=[
        dict(title='Separate the feeling from the action', text='Anger is a feeling. Shouting, slamming doors or going silent are actions. You can’t stop the feeling from arising, but with practice you get more say over what you do when it shows up.',
             say='“I can feel angry and still choose what I do.”',
             art=svg(f'<circle cx="94" cy="100" r="50" fill="{C["blush"]}"/>' + f'<path d="M94,128 q-20,-26 0,-58 q20,32 0,58 Z" fill="{C["clay"]}"/><path d="M94,128 q-9,-14 0,-30 q9,16 0,30 Z" fill="{C["sun"]}"/>'
                     + t(94, 172, 'the feeling', 12, C['clay'], 800) + f'<line x1="160" y1="44" x2="160" y2="160" stroke="{C["ink"]}" stroke-width="3" stroke-dasharray="6 6"/>'
                     + f'<circle cx="226" cy="100" r="50" fill="{C["mint"]}"/>' + compass(226, 100, 28) + t(226, 172, 'the action', 12, C['moss'], 800),
                     'A flame labelled the feeling on one side of a dotted line, and a compass labelled the action on the other')),
        dict(title='Notice where it lives in your body', text='Get curious. Where do you feel it most? What size and shape is it? Is it hot or cold, moving or still, near the surface or deep inside? If it feels “all over”, scan slowly from your fingers up.',
             say='“A hot, tight ball in my chest, about the size of a fist.”',
             art=svg(person(160, 190, 1.05, C['sea'], 'down', 'hateful') + f'<circle cx="160" cy="156" r="12" fill="{C["sun"]}" opacity=".5"/><circle cx="160" cy="156" r="6" fill="{C["clay"]}"/>'
                     + chip(70, 70, 'hot', C['white'], C['clay']) + chip(252, 70, 'tight', C['white'], C['clay']) + chip(66, 130, 'fist-sized', C['white'], C['clay']) + chip(256, 130, 'buzzing', C['white'], C['clay']),
                     'A person with a hot spot in their chest, labelled hot, tight, fist-sized and buzzing')),
        dict(title='Name it', text='Name it without judgement. Anger has many shades, so try to find the closest word. You can also use your own picture for it, like “a red-hot coal”.',
             say='“Here’s anger.” “I’m noticing irritation.”',
             art=svg(t(160, 40, 'Which shade is it?', 14, C['clay'], 800) + ''.join(
                 f'<rect x="{30+i*54}" y="{60}" width="46" height="{40+i*16}" rx="10" fill="{C["clay"]}" opacity="{0.25+i*0.15:.2f}"/>' + t(53+i*54, 118+i*16 + 14, w, 10, C['ink'], 700)
                 for i, w in enumerate(('annoyed', 'irritated', 'frustrated', 'angry', 'furious'))),
                 'Five bars from light to dark: annoyed, irritated, frustrated, angry, furious')),
        dict(title='Be kind to yourself', text='Anger is a natural response, not a sign that something is wrong with you. Gently place a hand where you feel it, and send some kindness inwards, the way you would comfort a friend.',
             say='“This is hard. It makes sense I feel this way.”',
             art=svg(person(130, 190, 1.05, C['sea'], 'heart', 'tranquil') + heart(130, 118, 0.9, C['blush'])
                     + cloud(242, 64, 124, 48, C['white'], tail=(160, 86), text='“this is hard,\nand that’s okay”', size=11),
                     'A person with eyes closed and a hand on their chest, saying “this is hard, and that’s okay”')),
        dict(title='Make room for it', text='Breathe into the feeling and give it space. Imagine it as an object: what colour, shape, weight and texture is it? Let it be there, and let it come, stay and go in its own time.',
             say='“A heavy red stone. I can let it sit there.”',
             art=svg(''.join(f'<circle cx="160" cy="100" r="{r}" fill="none" stroke="{C["clay"]}" stroke-width="2.5" opacity="{o}"/>' for r, o in ((44, .5), (64, .3), (84, .18)))
                     + f'<ellipse cx="160" cy="104" rx="26" ry="20" fill="{C["clay"]}"/><ellipse cx="152" cy="96" rx="8" ry="5" fill="{C["blush"]}" opacity=".6"/>'
                     + chip(56, 40, 'colour', C['white'], C['clay']) + chip(264, 40, 'weight', C['white'], C['clay']) + chip(56, 168, 'shape', C['white'], C['clay']) + chip(264, 168, 'texture', C['white'], C['clay']),
                     'A red stone inside soft expanding rings, with labels for colour, weight, shape and texture')),
        dict(title='Look underneath', text='Anger often sits on top of other feelings. Gently peel back the top layer. Is there hurt, fear, sadness, guilt or shame underneath? Sometimes there’s only more anger, and that’s okay too.',
             say='“Underneath the anger, I feel hurt that I wasn’t listened to.”',
             art=svg(f'<rect x="70" y="40" width="180" height="40" rx="12" fill="{C["clay"]}"/>' + t(160, 66, 'anger', 14, C['white'], 800)
                     + f'<path d="M232,40 q24,-14 30,10" stroke="{C["ink"]}" stroke-width="2.5" fill="none" stroke-dasharray="4 3"/>'
                     + f'<rect x="70" y="90" width="180" height="34" rx="12" fill="{C["sky"]}"/>' + t(160, 112, 'hurt', 13, C['deep'], 800)
                     + f'<rect x="70" y="130" width="180" height="34" rx="12" fill="{C["lilac"]}"/>' + t(160, 152, 'fear · sadness', 13, C['plum'], 800),
                     'Layers of feelings: anger on top, with hurt, fear and sadness underneath')),
        dict(title='Ask what it’s telling you', text='Feelings carry useful information. What does this anger tell you matters to you? What do you want to stand up for, deal with, or change?',
             say='“It tells me fairness matters to me, and I need to raise this calmly.”',
             art=svg(f'<path d="M110,140 q-30,-40 0,-90 q30,50 0,90 Z" fill="{C["clay"]}"/><path d="M110,140 q-14,-20 0,-46 q14,26 0,46 Z" fill="{C["sun"]}"/>'
                     + arrow(150, 96, 186, 96, C['ink'], 3) + heart(236, 92, 1.7, C['clay']) + t(236, 150, 'what matters', 13, C['clay'], 800) + t(110, 168, 'anger', 12, C['clay'], 800),
                     'A flame of anger with an arrow pointing to a heart labelled what matters')),
        dict(title='Choose your next move', text='Widen your attention: notice your body, the room and the people around you, as well as the anger. Move your arms and legs, have a stretch or a sip of water. Notice any rigid “shoulds” and unhook from them. Then do what the person you want to be would do.',
             say='“Still angry. Feet on the floor. I’ll take a breath, then say how I feel.”',
             art=svg(choice_point('towards', C['mint']), 'The towards arrow from the choice point, showing a chosen, values-based action')),
    ],
    together='We’ll gently bring up a little anger in session, for example by remembering a recent frustrating moment, and practise noticing, naming and making room for it. You’ll see that you can still move, speak calmly and choose your actions while the feeling is there.',
    home=['Each day, notice one moment of irritation and name its shade', 'Practise “hand on heart” kindness when anger shows up', 'Write down what your anger told you mattered', 'Notice one “should” rule that fuels your anger, and name it'],
    notes=True,
)
_anger['steps'] = [dict(st, art=st['art'].replace('<rect width="320" height="200" rx="18" fill="#DCE8D5"/>', '<rect width="320" height="200" rx="18" fill="#F6E4DA"/>', 1)) for st in _anger['steps']]
SKILLS.insert([s['slug'] for s in SKILLS].index('unhooking') + 1, _anger)


# ═════════════ Added 2026-12-16: Emotion wheel + tags ═════════════
from wheel import wheel_page, mini_wheel  # noqa: E402
_wsteps, _wextra = wheel_page('#E6F2F0')
_wheel = dict(
    slug='emotion-wheel', group='feel', accent='#2E9C8A', soft='#E6F2F0',
    title='The Emotion Wheel', short='Find the exact word for what you’re feeling.',
    tagline='Sometimes we only know we feel “bad” or “off”. The emotion wheel helps you move from a broad feeling in the centre to a more precise word on the outside. Naming a feeling clearly makes it easier to work with.',
    time='1 to 5 minutes', best='Mixed or confusing feelings, building emotional vocabulary',
    hero=svg(mini_wheel(232, 100, 80) + person(72, 188, 0.95, C['sea'], 'point', 'interested'), 'A person pointing at a colourful emotion wheel', C['cream']),
    what='The wheel has three rings. The centre holds six core feelings: anger, disgust, sad, happy, surprise and fear. The middle ring breaks each one into more specific feelings, and the outer ring gives even finer words. There’s no right answer, and you can pick more than one.',
    when=['You feel something strongly but can’t say what it is', 'Everything feels like “stressed” or “fine”', 'Before dropping anchor or surfing a feeling, to name it first', 'When journalling or talking about your week'],
    steps=_wsteps, extra=_wextra,
    together='We’ll use the wheel together on something that happened this week. You’ll find the closest words, and we’ll notice how naming them changes the feeling, even a little.',
    home=['Check in with the wheel once a day, morning or evening', 'Try to find an outer-ring word at least once', 'Notice feelings that often come together', 'Bring a word that surprised you to our next session'],
    notes=True,
)
SKILLS.insert([s['slug'] for s in SKILLS].index('unhooking'), _wheel)

TAGS = {
    'dropping-anchor': ['ACT', 'ADHD', 'Mindfulness', 'Emotions'],
    'choice-point': ['ACT', 'ADHD', 'Values'],
    'muscle-mindfulness': ['ACT', 'ADHD', 'Mindfulness', 'Body'],
    'values': ['ACT', 'ADHD', 'Values'],
    'emotion-wheel': ['Emotions'],
    'unhooking': ['ACT', 'ADHD', 'Thoughts'],
    'working-with-anger': ['ACT', 'ADHD', 'Emotions'],
    'worry-stream': ['ACT', 'ADHD', 'Thoughts', 'Mindfulness'],
    'sensory-overload': ['ACT', 'ADHD', 'Body', 'Emotions'],
    'hard-barriers': ['ACT', 'ADHD', 'Getting things done'],
    'doable-tasks': ['ACT', 'ADHD', 'Getting things done'],
    'time-blindness': ['ACT', 'ADHD', 'Getting things done'],
    'urge-surfing': ['ACT', 'ADHD', 'Emotions', 'Mindfulness'],
    'relationship-values': ['ACT', 'ADHD', 'Values', 'Relationships'],
}
TAG_ORDER = ['ACT', 'ADHD', 'Mindfulness', 'Emotions', 'Thoughts', 'Values', 'Body', 'Getting things done', 'Relationships']
APPROACH = {'ACT', 'ADHD'}
for _s in SKILLS:
    _s['tags'] = TAGS[_s['slug']]
