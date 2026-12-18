"""CBT skills pages, written for clients from Renee's CBT training notes (Beck Institute courses:
CBT Basics, CBT for Depression, CBT for Anxiety). CBT was developed by Dr. Aaron T. Beck; the course
material follows Dr. Judith Beck's Cognitive Behavior Therapy: Basics and Beyond. All wording here is our own."""
from illus import *
from skills import SKILLS, TAGS, G, TAG_ORDER, APPROACH
from widgets import section, pick, writer

G['cbt'] = ('CBT skills', 'Notice your thoughts, check them out, and try new ways of acting, from Cognitive Behavioural Therapy')
CREDIT = 'Cognitive Behavioural Therapy (CBT) was developed by Dr. Aaron T. Beck and is taught by the Beck Institute. These pages put its tools in plain language for our sessions.'

PAGES = []


def page(**k):
    k['group'] = 'cbt'
    PAGES.append(k)


def flow(labels, y=100, x0=40, x1=280, color='#3E7C8C'):
    """A row of chips joined by arrows."""
    n = len(labels)
    xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    out = ''
    for i in range(n - 1):
        out += arrow(xs[i] + 26, y, xs[i + 1] - 26, y, color, 2.5, 7)
    for x, l in zip(xs, labels):
        out += chip(x, y, l, '#FFFFFF', color, 11)
    return out


# ───────────────────────── 1. Thought–feeling link
S, A = '#E4EEF2', '#3A7590'
TF = [
    ('sit', 'Situation', 'Where were you? What was happening? Just the facts.', 'e.g. My friend hadn’t replied for a day'),
    ('thought', 'What went through my mind?', 'Words or a picture. Write it as you heard it.', 'e.g. She’s annoyed with me'),
    ('feel', 'Feeling (and how strong, 0 to 100)', 'Usually one word: sad, anxious, angry, ashamed…', 'e.g. anxious 70'),
    ('body', 'In my body', '', 'e.g. tight chest, restless'),
    ('did', 'What I did', '', 'e.g. checked my phone again and again'),
    ('other', 'Another way to see it', 'Optional, for now', 'e.g. She’s often slow to reply when work is busy'),
]
page(
    slug='thought-feeling-link', accent=A, soft=S, tags=['CBT', 'Thoughts', 'Emotions'],
    title='The Thought–Feeling Link', short='It isn’t only what happens. It’s what we tell ourselves about it.',
    tagline='Two people can live through the same moment and feel completely different. The difference is often the quick thought that pops up in between.',
    time='5 minutes', best='When your mood suddenly drops or spikes, or you do something you wish you hadn’t',
    hero=svg(arrow(118, 50, 196, 50, A, 3, 8) + arrow(250, 64, 250, 112, A, 3, 8) + arrow(196, 128, 118, 128, A, 3, 8) + chip(76, 50, 'situation', '#FFFFFF', A, 13) + chip(250, 50, 'thought', A, '#FFFFFF', 13) + chip(250, 128, 'feeling', '#FFFFFF', A, 13) + chip(76, 128, 'action', '#FFFFFF', A, 13) + t(160, 178, 'the thought shapes the rest', 12, A, 800),
             'Four linked labels: situation, thought, feeling, action', S),
    what='Situations don’t make us feel things all on their own. In between comes a quick, automatic thought, a few words or a picture that flashes through your mind. Those thoughts can feel true without being fully true. When you start to notice them, you get a choice about how much to believe them.',
    when=['Your mood changes and you’re not sure why', 'You keep replaying a moment', 'You avoided something and want to understand why', 'Before we work on a thought together'],
    steps=[
        dict(title='Same moment, two stories', text='Imagine posting a message in a group chat. One thought: “Good, I’ll get some ideas.” You feel curious, and you post. Another thought: “They’ll think it’s stupid.” You feel anxious, your heart races, and you delete it.',
             art=svg(person(84, 186, 0.78, None, 'open', 'joyful') + person(236, 186, 0.78, None, 'heart', 'anxious', flip=True)
                     + cloud(84, 40, 120, 38, '#FFFFFF', None, 'ideas!', 12) + cloud(236, 40, 128, 38, '#FFFFFF', None, 'they’ll judge', 12), 'Two water drops with different thoughts about the same situation', S)),
        dict(title='Use the feeling as a cue', text='When you notice a shift in your mood, or an urge to do something unhelpful, pause. That’s the moment to look for the thought.',
             art=svg(person(100, 186, 0.86, None, 'heart', 'insecure') + meter(176, 96, 120, 7, 10, C['clay'], False) + t(236, 70, 'mood dip', 12, C['clay'], 800), 'A water drop noticing a mood dip on a meter', S)),
        dict(title='Ask: what was going through my mind?', text='Catch the words or picture as they were. They’re often short and fast: “I’ll mess this up.” “Nobody cares.” A picture of something going wrong counts too.',
             say='“What was going through my mind just then?”',
             art=svg(person(100, 186, 0.86, None, 'point', 'content') + cloud(230, 70, 130, 54, '#FFFFFF', None, 'I’ll mess up', 12), 'A water drop pointing at a thought bubble', S)),
        dict(title='Sort thoughts from feelings', text='Feelings are usually one word: sad, angry, worried, ashamed. If it’s a sentence, it’s probably a thought. “I feel like I’ll fail” is a thought. The feeling under it might be fear.',
             art=svg(card(36, 50, 116, 100, '#FFFFFF', 14) + card(168, 50, 116, 100, '#FFFFFF', 14) + t(94, 76, 'thought', 12, A, 800) + t(226, 76, 'feeling', 12, C['clay'], 800)
                     + t(94, 108, '“I’ll fail”', 12) + t(226, 108, 'scared', 12), 'Two cards: a thought, “I’ll fail”, and a feeling, scared', S)),
        dict(title='Notice your body and what you did', text='Feelings show up in the body (racing heart, heavy limbs) and nudge us to act (avoid, snap, check). Write those down too. They’re part of the pattern.',
             art=svg(person(110, 186, 0.9, None, 'hold', 'anxious') + chips(236, 64, 38, ['heart racing', 'shallow breath', 'avoided it'], A, 11), 'An anxious drop with body signs and an action', S)),
        dict(title='Hold the thought a little more loosely', text='You don’t have to argue with it yet. Just notice: this is a thought, not a fact. Later we’ll learn how to check it.',
             say='“I’m having the thought that…”',
             art=svg(person(110, 186, 0.9, None, 'open', 'tranquil') + cloud(232, 72, 120, 44, '#FFFFFF', None, 'just a thought', 12), 'A calm water drop next to a thought bubble saying just a thought', S)),
    ],
    together='We’ll take one recent moment and slow it down together, finding the thought in the middle.',
    home=['When your mood shifts, ask “what was going through my mind?”', 'Fill in the log once or twice this week', 'Bring one example to our next session'],
    extra=section('log', 'My thought log', 'Pick one recent moment. This stays on this device.', writer('tflog', TF, 'My moment', ' · '), CREDIT),
)

# ───────────────────────── 2. Thinking traps
S, A = '#EFE9F2', '#7A5C8E'
TRAPS = [
    ('All-or-nothing', 'Only two options: perfect or failure, always or never. “If it isn’t great, it’s worthless.”'),
    ('Fortune-telling', 'Predicting the worst when other outcomes are more likely. “It’ll go badly.”'),
    ('Labelling', 'Putting one harsh label on your whole self. “I’m a failure.”'),
    ('Emotional reasoning', 'It feels true, so it must be. “I feel useless, so I am.”'),
    ('Mental filter', 'Seeing only the bad parts and missing the rest. “I made so many mistakes.”'),
    ('Over-generalising', 'One thing goes wrong and it becomes “everything”. “I do everything wrong.”'),
    ('Mind reading', 'Being sure you know what others think. “They think I’m foolish.”'),
    ('Personalising', 'Taking things personally that may have nothing to do with you. “She did that to upset me.”'),
    ('Shoulds and musts', 'Rigid rules for yourself or others. “I should always do my absolute best.”'),
    ('Magnify / shrink', 'Blowing up the negatives, shrinking the positives. “My kindness doesn’t count.”'),
]
page(
    slug='thinking-traps', accent=A, soft=S, tags=['CBT', 'Thoughts'],
    title='Thinking Traps', short='Spot the common mind-tricks that make things feel worse than they are.',
    tagline='Everyone’s mind falls into the same few traps, especially when we’re stressed or low. Giving a trap a name helps you step back from it.',
    time='5 minutes', best='When a thought feels very convincing and very harsh',
    hero=svg(person(110, 186, 0.9, None, 'point', 'content') + chips(240, 44, 34, ['all-or-nothing', 'mind reading', 'fortune-telling', 'shoulds'], A, 11),
             'A curious water drop pointing at the names of thinking traps', S),
    what='Thoughts are rarely 100% true or 100% false. Most sit somewhere in the middle. When we’re upset, the mind takes shortcuts, called thinking traps. Spotting them isn’t about blaming yourself for thinking wrong. It just gives you a little distance, so the thought has less grip.',
    when=['A thought feels harsh and very certain', 'You notice the same kind of thought again and again', 'After you’ve caught a thought on the Thought–Feeling Link page'],
    steps=[
        dict(title='Catch the thought', text='Write it down in the words your mind used. “I always ruin things.”',
             art=svg(person(100, 186, 0.86, None, 'hold', 'disappointed') + cloud(230, 70, 140, 50, '#FFFFFF', None, 'I always ruin it', 12), 'A disappointed drop with the thought I always ruin it', S)),
        dict(title='Ask how true it feels, 0 to 100', text='Rate how much you believe it right now. Most thoughts land somewhere in between.',
             art=svg(meter(40, 96, 240, 8.5, 10, A, False) + t(160, 140, 'how true does it feel? 85', 12, A, 800), 'A meter at 85 out of 100', S)),
        dict(title='Look for the trap', text='Check the list below. “Always” is often over-generalising. “I ruin things” is labelling. One thought can fall into more than one trap.',
             art=svg(person(100, 186, 0.86, None, 'point', 'content') + chips(236, 70, 40, ['over-generalising', 'labelling'], A, 12), 'A drop pointing to two trap names', S)),
        dict(title='Name it kindly', text='Say to yourself, gently: “Ah, that’s mind reading again.” You’re not wrong for thinking it. You’re noticing what your mind does.',
             say='“There’s my old friend, fortune-telling.”',
             art=svg(person(110, 186, 0.9, None, 'wave', 'content') + chip(226, 80, 'hi, mind reading', '#FFFFFF', A, 12), 'A water drop waving hello to a thinking trap', S)),
        dict(title='Re-rate it', text='After naming the trap, rate the thought again. Even a small drop, from 85 to 70, is worth noticing.',
             art=svg(meter(40, 80, 240, 7, 10, A, False) + t(160, 126, 'now: 70', 14, A, 900) + t(160, 152, 'a little lighter', 12, C['ink'], 700), 'A meter that has dropped to 70', S)),
    ],
    together='We’ll look for your most common traps, so you can spot them faster when they show up.',
    home=['Tick the traps you fall into most', 'Name one trap a day', 'Notice how believable the thought feels before and after'],
    extra=section('traps', 'Ten common thinking traps', 'Tick the ones that sound familiar to build your list. This stays on this device.',
                  pick('traps', [('', TRAPS)], 'My usual traps', 'Tick a few traps to build your list.', 'Add my own', 'e.g. comparing myself'), CREDIT),
)

# ───────────────────────── 3. Questioning a thought
S, A = '#E6F0EA', '#3F7D5E'
QS = [
    ('thought', 'The thought', '', 'e.g. I’m going to fail this interview'),
    ('evid', 'What supports it? What doesn’t?', 'Look at all the facts, on both sides', 'e.g. I was nervous last time. But I got a second interview, and I’ve prepared'),
    ('other', 'Is there another way to see it?', '', 'e.g. Being nervous is normal and doesn’t mean I’ll fail'),
    ('cope', 'If the worst happened, how could I cope?', 'And what’s the best, and the most likely, outcome?', 'e.g. I could learn from it and apply elsewhere. Most likely it’ll be okay'),
    ('effect', 'What happens when I believe it? What if I changed it?', '', 'e.g. I feel sick and stop preparing'),
    ('friend', 'What would I tell a friend?', '', 'e.g. You’re ready. You don’t have to be perfect'),
    ('do', 'What would be good to do now?', '', 'e.g. Practise two answers out loud, then rest'),
]
CARD = [
    ('when', 'When I think…', '', 'e.g. “I’ll mess up”'),
    ('remind', 'I can remind myself…', '', 'e.g. I’ve prepared, and nerves are normal'),
    ('then', 'And then I can…', '', 'e.g. take three slow breaths and start'),
]
page(
    slug='questioning-a-thought', accent=A, soft=S, tags=['CBT', 'Thoughts'],
    title='Questioning a Thought', short='Six questions that help you look at the whole picture.',
    tagline='Instead of just trying to think positive, we get curious. What does the evidence say? Is there another way to see this? Then you write the answer that fits you on a coping card.',
    time='10 minutes', best='When a thought keeps upsetting you and you want to check it out',
    hero=svg(person(100, 186, 0.86, None, 'point', 'content') + card(172, 44, 120, 112, '#FFFFFF', 14) + t(232, 70, '?', 26, A, 900) + lines(190, 104, 84, 3, 16, '#D3E6DA', 6),
             'A curious water drop with a card of questions', S),
    what='This isn’t about talking yourself out of your feelings, or about reassurance. It’s about looking at all the facts, like a fair detective, and coming to your own conclusion. Answers stick better when you find them yourself. It’s okay if the thought turns out to be partly true. Then we look at how you could cope.',
    when=['After you’ve caught a thought that hurts', 'Before something you’re anxious about', 'When you notice a thinking trap'],
    steps=[
        dict(title='Check the evidence', text='What facts support the thought? What facts don’t, or show it isn’t completely true? Facts, not feelings.',
             art=svg(card(40, 50, 110, 100, '#FFFFFF', 14) + card(170, 50, 110, 100, '#FFFFFF', 14) + t(95, 76, 'supports', 12, C['clay'], 800) + t(225, 76, 'doesn’t', 12, A, 800)
                     + lines(58, 96, 74, 2, 18, '#F2D9CF', 6) + lines(188, 96, 74, 3, 16, '#D3E6DA', 6), 'Two columns: evidence for and evidence against', S)),
        dict(title='Look from another angle', text='Is there another way to explain what happened? What else might be going on?',
             art=svg(person(100, 186, 0.86, None, 'open', 'content') + eye(224, 70, 1.3) + curve_arrow('M 190 120 Q 224 150 262 120', (262, 120), -40, A), 'A drop looking at things from another angle', S)),
        dict(title='Worst, best and most likely', text='If the worst happened, how could you cope? What’s the best that could happen? What’s most likely, somewhere in between?',
             art=svg(meter(40, 92, 240, 5, 10, A, False) + t(40, 132, 'worst', 12, C['clay'], 800, 'start') + t(160, 132, 'most likely', 12, A, 900) + t(280, 132, 'best', 12, C['moss'], 800, 'end'),
                     'A line from worst to best with most likely in the middle', S)),
        dict(title='Notice the effect', text='What happens when you tell yourself this thought? How do you feel, what do you do? What might change if you saw it differently?',
             art=svg(person(100, 186, 0.86, None, 'hold', 'frustrated') + arrow(150, 120, 196, 120, A, 3) + person(240, 186, 0.86, None, 'open', 'content'), 'A frustrated drop becoming a content one', S)),
        dict(title='What would you tell a friend?', text='Picture someone you care about with this exact thought. What would you say to them? Can you say it to yourself?',
             say='“If my friend thought this, I’d tell her…”',
             art=svg(person(96, 186, 0.84, None, 'reach', 'loving') + person(220, 186, 0.78, None, 'heart', 'insecure', flip=True) + heart(160, 64, 0.8, A), 'A caring drop reassuring a friend', S)),
        dict(title='Decide what to do', text='Ask: what would be good to do about this now? Sometimes it’s a step to solve a problem. Sometimes it’s rest.',
             art=svg(person(110, 186, 0.9, None, 'point', 'content') + check(236, 96, 2.2, A), 'A drop pointing to a tick', S)),
        dict(title='Make a coping card', text='Write your best answer on a card or in your phone. Read it before hard moments, and whenever the old thought comes back.',
             art=svg(card(70, 46, 180, 112, '#FFFFFF', 16) + t(160, 74, 'my coping card', 13, A, 900) + lines(96, 98, 128, 3, 18, '#D3E6DA', 6), 'A coping card', S)),
    ],
    together='We’ll practise the questions out loud on one thought, so you can hear your own answers.',
    home=['Pick one thought a day and try two of the questions', 'Make a coping card for your most common thought', 'Read it before hard moments'],
    extra=section('qs', 'Work through a thought', 'Answer the questions that help. This stays on this device.', writer('socratic', QS), CREDIT)
          + section('card', 'My coping card', 'Write it in your own words, then print it or screenshot it.', writer('copecard', CARD, 'My coping card', ' '), ''),
)

# ───────────────────────── 4. Testing a prediction
S, A = '#F3ECE2', '#A8683F'
EXP = [
    ('pred', 'My prediction', 'What do you expect will happen? How much do you believe it, 0 to 100?', 'e.g. If I ask a question in class, people will laugh. 80%'),
    ('test', 'My experiment', 'What will you do, when and where?', 'e.g. Ask one question in Tuesday’s class'),
    ('drop', 'What I’ll do without my safety habits', 'What would you usually do to feel safer? Can you try without it?', 'e.g. not rehearse it ten times in my head'),
    ('ifnot', 'If it doesn’t go well, I’ll tell myself…', '', 'e.g. It was an experiment. It doesn’t mean anything bad about me'),
    ('happened', 'What actually happened', '', 'e.g. The teacher said good question. Nobody laughed'),
    ('learned', 'What I learned, and how much I believe the prediction now', '', 'e.g. People are mostly thinking about themselves. 30%'),
]
page(
    slug='testing-a-prediction', accent=A, soft=S, tags=['CBT', 'Thoughts', 'Getting things done'],
    title='Testing a Prediction', short='Find out what really happens, with a small, planned experiment.',
    tagline='Our minds make predictions all the time: “They’ll say no.” “I won’t be able to.” A behavioural experiment lets you test one out in real life, like a scientist.',
    time='Planning: 10 minutes. The experiment: up to you', best='When a fear or a “can’t” is stopping you from doing something',
    hero=svg(person(100, 186, 0.86, None, 'hold', 'content') + f'<path d="M 212 60 h 24 v 30 l 26 50 a 8 8 0 0 1 -7 12 h -62 a 8 8 0 0 1 -7 -12 l 26 -50 z" fill="#FFFFFF" stroke="{A}" stroke-width="3"/>'
             + f'<path d="M 196 130 h 56 l 10 18 a 4 4 0 0 1 -4 5 h -68 a 4 4 0 0 1 -4 -5 z" fill="{A}" opacity=".5"/>', 'A curious water drop with a science flask', S),
    what='Thinking a thought through helps. Testing it in real life often helps even more, because you feel the difference, not just know it. You plan a small experiment together with me, decide what you’ll tell yourself if it goes badly, try it, and look at what happened. Whatever the result, you learn something.',
    when=['You’re avoiding something because of what you think will happen', 'You think “I can’t” and you’re not sure that’s true', 'You’ve questioned a thought but still feel it in your gut'],
    steps=[
        dict(title='Name the prediction', text='What exactly do you expect will happen? Make it specific enough to check. Rate how strongly you believe it.',
             say='“If I…, then…”',
             art=svg(person(100, 186, 0.86, None, 'heart', 'anxious') + cloud(228, 66, 140, 50, '#FFFFFF', None, 'they’ll laugh', 12) + t(228, 124, 'I believe it 80%', 12, A, 800), 'An anxious drop predicting they will laugh, 80%', S)),
        dict(title='Design a small test', text='Choose something doable, with a when and a where. Start small. One question, one phone call, one message.',
             art=svg(calendar(56, 48, 96, 86, (2, 1), A) + chip(226, 80, 'Tue: one question', '#FFFFFF', A, 12), 'A calendar with a planned experiment', S)),
        dict(title='Drop the safety habits', text='Safety habits are things we do to feel safer: over-rehearsing, avoiding eye contact, bringing someone along. They make it hard to learn what really happens. Try without them, or with fewer.',
             art=svg(person(110, 186, 0.9, None, 'open', 'awed') + chip(222, 70, 'rehearsing', '#FFFFFF', C['grey'], 12) + f'<line x1="186" y1="70" x2="258" y2="70" stroke="{C["clay"]}" stroke-width="3"/>', 'A brave drop letting go of a safety habit', S)),
        dict(title='Prepare a kind backup thought', text='Before you start, decide what you’ll tell yourself if it doesn’t go well. Write it down and read it afterwards if you need it.',
             say='“It was an experiment. It doesn’t mean anything bad about me.”',
             art=svg(card(64, 50, 192, 100, '#FFFFFF', 14) + t(160, 84, 'it was an experiment', 13, A, 900) + t(160, 112, 'it doesn’t define me', 12), 'A backup card that says it was an experiment', S)),
        dict(title='Do it, and notice', text='Go ahead. Notice what actually happens, around you and inside you. Look for signs of safety, not just signs of threat.',
             art=svg(person(110, 186, 0.9, None, 'up', 'joyful') + eye(236, 90, 1.4), 'An excited drop doing the experiment and noticing', S)),
        dict(title='Look back: outcome, feelings, thoughts, summary', text='What did you predict, and what happened? How strong was the feeling, before, during and after? What thoughts came up? What did you learn?',
             art=svg(chips(110, 46, 36, ['outcome', 'anxiety level', 'thoughts', 'summary'], A, 12) + person(244, 186, 0.8, None, 'point', 'content', flip=True), 'A drop reviewing outcome, anxiety, thoughts and summary', S)),
        dict(title='Re-rate the prediction', text='How much do you believe it now? And what does it say about you that you tried?',
             say='“I did that. What does that say about me?”',
             art=svg(meter(40, 80, 240, 3, 10, A, False) + t(160, 126, 'was 80, now 30', 14, A, 900), 'A meter that dropped from 80 to 30', S)),
    ],
    together='We’ll design the experiment together and choose something that feels like a stretch but not a leap.',
    home=['Try one experiment this week', 'Read your backup thought before and after', 'Write what happened while it’s fresh'],
    extra=section('exp', 'Plan my experiment', 'Fill in the top before, and the bottom after. This stays on this device.', writer('experiment', EXP), CREDIT),
)

# ───────────────────────── 5. Facing fears step by step
S, A = '#E3EDF3', '#3C6E91'
LAD = [
    ('fear', 'What I’m working on', '', 'e.g. Feeling okay in busy places'),
    ('s1', 'Step 1, a small one (about 20 out of 100)', '', 'e.g. Walk past the café at a quiet time'),
    ('s2', 'Step 2 (about 35)', '', 'e.g. Buy a drink there at a quiet time'),
    ('s3', 'Step 3 (about 50)', '', 'e.g. Sit inside for 15 minutes'),
    ('s4', 'Step 4 (about 70)', '', 'e.g. Sit inside at lunchtime'),
    ('s5', 'Step 5, the top (about 90)', '', 'e.g. Meet a friend at the busy food court'),
    ('safe', 'Safety habits I’ll let go of', '', 'e.g. sitting by the door, keeping headphones in'),
]
page(
    slug='facing-fears-step-by-step', accent=A, soft=S, tags=['CBT', 'Emotions', 'Body'],
    title='Facing Fears, Step by Step', short='Climb a ladder of small steps so your brain can learn it’s safer than it feels.',
    tagline='Avoiding what scares us brings quick relief, but the fear grows. Facing it gently, one rung at a time, teaches your brain something new.',
    time='A few weeks of small practices', best='Fears and worries that are making your life smaller',
    hero=svg(stairs(70, 168, 5, 34, 24, A) + flag(236, 48, C['clay']) + person(98, 150, 0.5, None, 'up', 'joyful'), 'A small water drop starting up a staircase with a flag at the top', S),
    what='Anxiety rises when we think a danger is big and likely, and our ability to cope is small. Avoiding helps for a moment but means we never find out we could handle it, so the fear stays. A fear ladder lets you face things in small, planned steps, without your usual safety habits, so your brain gets new information.',
    when=['You avoid places, people or feelings because of fear', 'Worry is keeping your world small', 'Together with me, after we’ve talked about the plan'],
    steps=[
        dict(title='Risk versus resources', text='Anxiety grows when we overestimate the risk (how likely, how bad) and underestimate our resources (how well we could cope). Both sides are worth checking.',
             art=svg(card(40, 56, 110, 84, '#FFFFFF', 14) + card(170, 56, 110, 84, '#FFFFFF', 14) + t(95, 86, 'risk', 13, C['clay'], 900) + t(95, 112, 'seems huge', 11)
                     + t(225, 86, 'resources', 13, A, 900) + t(225, 112, 'seem tiny', 11), 'Risk seems huge and resources seem tiny', S)),
        dict(title='See the avoidance loop', text='Fear shows up, you avoid, you feel relief. But you never learn whether your prediction was right, so next time the fear is just as strong.',
             art=svg(curve_arrow('M 100 60 Q 160 20 220 60', (220, 60), 30, A) + curve_arrow('M 220 140 Q 160 180 100 140', (100, 140), 210, A)
                     + chip(80, 100, 'fear', '#FFFFFF', C['clay'], 12) + chip(240, 100, 'avoid', '#FFFFFF', A, 12) + t(160, 104, 'relief… for now', 11, C['grey'], 700), 'A loop from fear to avoiding to relief and back', S)),
        dict(title='List what you avoid', text='Write down 10 or so situations linked to this fear, from mildly uncomfortable to really hard.',
             art=svg(card(80, 36, 160, 128, '#FFFFFF', 14) + lines(100, 62, 120, 5, 20, '#D2E2EC', 6), 'A written list', S)),
        dict(title='Rate and order them', text='Give each one a number from 0 to 100 for how anxious you think you’d feel. Put them in order, easiest at the bottom.',
             art=svg(stairs(80, 170, 5, 34, 24, A) + ''.join(t(80 + 34 * i + 17, 160 - 24 * i, str(v), 11, '#FFFFFF', 900) for i, v in enumerate([20, 35, 50, 70, 90])), 'Stairs numbered 20, 35, 50, 70, 90', S)),
        dict(title='Start low, stay a while', text='Pick a step that feels challenging but doable. Stay long enough to learn something, often 20 to 30 minutes or more. Rate your anxiety at the start, along the way and at the end.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'anxious') + clock(236, 92, 36, '#FFFFFF', A, slice_=(0, 0.5, '#D2E2EC')), 'An anxious drop with a clock showing time passing', S)),
        dict(title='Let go of safety habits', text='Things like sitting near the exit, holding your phone, or bringing someone along can block the learning. Drop them, or phase them out gradually.',
             art=svg(person(110, 186, 0.9, None, 'open', 'awed') + chip(224, 80, 'sit by the door', '#FFFFFF', C['grey'], 12) + f'<line x1="174" y1="80" x2="274" y2="80" stroke="{C["clay"]}" stroke-width="3"/>', 'A drop letting go of a safety habit', S)),
        dict(title='Notice what you learned', text='What did you expect? What happened? What does it say about you that you did it? Repeat a step until it feels easier, then climb to the next.',
             say='“I thought I couldn’t, and I did.”',
             art=svg(stairs(70, 168, 5, 34, 24, A) + person(172, 96, 0.5, None, 'up', 'joyful') + flag(236, 48, C['clay']), 'A water drop halfway up the stairs, cheering', S)),
    ],
    together='We’ll build your ladder together and plan the first step, so it’s a stretch and not a leap. If a step feels too big, we break it down. Go at a pace that feels like a stretch, not panic, and if you have a health condition or a trauma history, plan each step with me first.',
    home=['Practise one step several times this week', 'Rate your anxiety at the start and end', 'Write down what you learned each time'],
    extra=section('ladder', 'My fear ladder', 'Fill in your steps from easiest to hardest. This stays on this device.', writer('ladder', LAD), CREDIT),
)

# ───────────────────────── 6. Growing a new belief
S, A = '#EEF0E2', '#6B7A3A'
BEL = [
    ('old', 'An old belief about myself', 'and how much I believe it, in my head and in my gut (0 to 100)', 'e.g. I’m not good enough. Head 50, gut 90'),
    ('new', 'A new, fairer belief', 'Not extremely positive, just more balanced', 'e.g. I’m good enough in most ways that matter'),
    ('ev', 'Evidence for the new belief', 'Add to this all week, even tiny things', 'e.g. my friend asked my advice; I finished the report'),
    ('reframe', 'Things that seem to support the old belief, and another way to see them', '', 'e.g. I made a mistake at work → everyone makes mistakes, and I fixed it'),
    ('began', 'Where did the old belief begin?', 'Optional, we can explore this together', 'e.g. always being compared with my sister'),
]
page(
    slug='growing-a-new-belief', accent=A, soft=S, tags=['CBT', 'Thoughts', 'Values'],
    title='Growing a New Belief', short='Gently loosen an old, harsh belief and help a fairer one grow.',
    tagline='Deep down, many of us carry an old belief like “I’m not good enough” or “I’m unlovable”. It felt true for a long time. A fairer belief can grow, one piece of evidence at a time.',
    time='A few minutes a day, over weeks', best='The same painful theme keeps showing up in your thoughts',
    hero=svg(person(110, 186, 0.9, None, 'hold', 'content') + sprig(232, 150, 2.2, A) + flower(236, 72, 14, '#F2C9C0', C['sun']), 'A water drop caring for a growing sprout with a flower', S),
    what='Core beliefs are big ideas about ourselves, others and the world, often formed early on. Under stress, they colour how we see everything. They tend to feel 100% true even when they aren’t. We don’t try to flip them to something extremely positive. We grow a fairer, more balanced belief and keep collecting evidence for it.',
    when=['Different thoughts all lead back to the same painful idea', 'You notice a belief feels much truer in your gut than in your head', 'After some practice questioning thoughts'],
    steps=[
        dict(title='Name the old belief', text='What’s the theme underneath your hardest thoughts? “I’m a failure.” “I’m unlovable.” “I’m helpless.” Write it as simply as you can.',
             art=svg(person(100, 186, 0.86, None, 'heart', 'ashamed') + cloud(228, 70, 140, 50, '#FFFFFF', None, 'not good enough', 12), 'An ashamed drop with an old belief', S)),
        dict(title='Rate it, head and gut', text='How much do you believe it right now, 0 to 100? Your head might say 50 while your gut says 90. Notice too how much it changes across a week.',
             art=svg(t(70, 76, 'head', 12, A, 800, 'start') + meter(120, 70, 160, 5, 10, A, False) + t(70, 126, 'gut', 12, C['clay'], 800, 'start') + meter(120, 120, 160, 9, 10, C['clay'], False), 'Two meters, head at 50 and gut at 90', S)),
        dict(title='Facts stay put, beliefs move', text='How sure are you that you’re sitting on a chair? 100%, today and tomorrow. If your old belief goes up and down from day to day, it’s more like an opinion than a fact.',
             art=svg(f'<rect x="64" y="96" width="70" height="12" rx="4" fill="{A}"/><rect x="64" y="40" width="12" height="68" rx="4" fill="{A}"/><rect x="66" y="108" width="8" height="50" fill="{A}"/><rect x="124" y="108" width="8" height="50" fill="{A}"/>'
                     + t(100, 180, 'chair: 100%, always', 11, A, 800) + f'<path d="M 180 120 Q 195 60 210 100 T 240 90 T 270 130 T 296 80" fill="none" stroke="{C["clay"]}" stroke-width="4" stroke-linecap="round"/>' + t(236, 180, 'belief: up and down', 11, C['clay'], 800), 'A chair beside a wavy line showing a belief changing', S)),
        dict(title='Choose a fairer belief', text='Not “I’m perfect”, just more balanced. “I’m good enough in most ways.” “I’m a likeable person with flaws, like everyone.”',
             say='“I’m generally okay, and I’m still growing.”',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + chip(232, 86, 'I’m good enough', '#FFFFFF', A, 13), 'A calm drop with a new belief', S)),
        dict(title='Collect evidence every day', text='Write down anything, however small, that fits the new belief. A kind thing you did. A task you finished. Someone who was glad to see you.',
             art=svg(card(60, 40, 120, 128, '#FFFFFF', 14) + ''.join(check(84, 70 + 26 * i, 0.7, A) + f'<rect x="100" y="{64 + 26 * i}" width="62" height="10" rx="5" fill="#E2E7CC"/>' for i in range(4)) + person(244, 186, 0.74, None, 'point', 'joyful', flip=True), 'A list of ticks with a happy drop', S)),
        dict(title='Use a scale, not a box', text='Draw a line from 0 to 100. Who would be 100% “not good enough”? Who would be 0? When you think about real people on that line, where do you really sit?',
             art=svg(f'<line x1="40" y1="100" x2="280" y2="100" stroke="{A}" stroke-width="5" stroke-linecap="round"/>' + t(40, 130, '0', 12, A, 800) + t(280, 130, '100', 12, A, 800)
                     + f'<circle cx="112" cy="100" r="9" fill="{C["clay"]}"/>' + t(112, 76, 'me, really', 11, C['clay'], 800) + f'<circle cx="250" cy="100" r="6" fill="#FFFFFF" stroke="{A}" stroke-width="2"/>' + t(250, 76, 'where I thought', 11, C['grey'], 700),
                     'A line from 0 to 100 with a marker closer to the middle', S)),
        dict(title='Let your head and heart talk', text='Write a short conversation between the part of you that knows the new belief and the part that still feels the old one. Let the kinder voice answer each “yes, but…”.',
             art=svg(person(96, 186, 0.8, None, 'open', 'content') + person(224, 186, 0.8, None, 'heart', 'insecure', flip=True) + cloud(96, 44, 90, 34, '#FFFFFF', None, 'and yet…', 11) + cloud(224, 44, 90, 34, '#FFFFFF', None, 'yes, but…', 11), 'Two drops talking: yes but, and yet', S)),
    ],
    together='We’ll look at where the old belief came from and look at that history with fresh eyes. Some of this deeper work is best done together.',
    home=['Add one piece of evidence each day', 'Re-rate the old and new beliefs each week', 'Notice when the old belief shows up, and name it'],
    extra=section('belief', 'My belief worksheet', 'Come back to this over a few weeks. This stays on this device.', writer('belief', BEL), CREDIT),
)

# ───────────────────────── 7. Action plan and credit
S, A = '#F4EBE6', '#B0604A'
PLAN = [
    ('step', 'My step', 'Small and specific', 'e.g. Watch one lecture video'),
    ('why', 'Why it matters to me', '', 'e.g. I want to pass this course and feel on top of things'),
    ('when', 'When and where', '', 'e.g. Wednesday, 4 pm, at the library'),
    ('likely', 'How likely am I to do it? (0 to 100)', 'If it’s under 90, make it smaller or easier', 'e.g. 70 → I’ll just watch 10 minutes: 95'),
    ('block', 'What might get in the way, and my plan', '', 'e.g. Tired → get a coffee first; I usually feel better once I start'),
    ('credit', 'How I’ll give myself credit', '', 'e.g. “That’s good, I did it.”'),
]
CREDITS = [('', [
    ('“That’s good.”', ''), ('“It’s good that I did that.”', ''), ('“I deserve credit for this.”', ''),
    ('“That was hard, and I did it anyway.”', ''), ('“Step by step.”', ''), ('“I showed up for myself.”', ''),
])]
page(
    slug='action-plan-and-credit', accent=A, soft=S, tags=['CBT', 'Getting things done'],
    title='Action Plans and Giving Yourself Credit', short='Plan one small step, rehearse it in your mind, then notice that you did it.',
    tagline='Change happens between sessions, in small steps. A good plan is small, specific and likely to happen. And when you do it, you give yourself credit, because that makes the next step easier.',
    time='5 minutes to plan', best='Turning what we talk about into real life, and quieting your inner critic',
    hero=svg(person(100, 186, 0.86, None, 'up', 'joyful') + card(176, 50, 112, 100, '#FFFFFF', 14) + ''.join(check(198, 76 + 26 * i, 0.7, A) + f'<rect x="214" y="{70 + 26 * i}" width="56" height="10" rx="5" fill="#F0DCD3"/>' for i in range(3)),
             'A cheering water drop next to a checklist', S),
    what='An action plan is a small step to try between sessions. Before you leave, we imagine you doing it (a covert rehearsal), so we can spot what might get in the way: no time, low energy, forgetting, or an unhelpful thought like “I’d rather just lie down”. Afterwards, you give yourself credit. It counters the inner critic and builds confidence.',
    when=['At the end of a session', 'You keep meaning to do something and it doesn’t happen', 'Your inner critic says nothing you do counts'],
    steps=[
        dict(title='Pick one small step', text='Choose something specific and connected to what matters to you. Smaller is better. “Ten minutes” beats “the whole thing”.',
             art=svg(person(100, 186, 0.86, None, 'point', 'content') + chip(232, 88, 'just 10 minutes', '#FFFFFF', A, 13), 'A drop pointing to just 10 minutes', S)),
        dict(title='Decide when and where', text='Link it to a time, a place, or something you already do. “After lunch on Wednesday, at the library.”',
             art=svg(calendar(56, 48, 96, 86, (3, 1), A) + clock(236, 92, 36, '#FFFFFF', A), 'A calendar and a clock', S)),
        dict(title='Picture yourself doing it', text='Close your eyes and run through it like a movie. Where are you? How are you feeling? What might get in the way?',
             art=svg(person(100, 186, 0.86, None, 'heart', 'tranquil') + cloud(228, 70, 140, 64, '#FFFFFF', None, '', 12) + person(228, 96, 0.36, None, 'up', 'content'), 'A drop imagining itself doing the step', S)),
        dict(title='Plan for the obstacles', text='No time, low energy, forgot, or “I’d rather not”? Plan an answer: set a reminder, make it smaller, remember that starting usually helps.',
             say='“Does it usually get easier or harder once I start?”',
             art=svg(person(110, 186, 0.9, None, 'hold', 'content') + chips(236, 60, 38, ['set a reminder', 'make it smaller', 'coffee first'], A, 11), 'A drop with plans for obstacles', S)),
        dict(title='Check: how likely, 0 to 100?', text='If it’s under about 90, make the step smaller or easier until it feels very likely. Success builds on success.',
             art=svg(meter(40, 92, 240, 9.5, 10, A, False) + t(160, 136, '95: very likely', 13, A, 900), 'A meter at 95', S)),
        dict(title='Do it, then give yourself credit', text='Afterwards, say something like “That’s good, I did it.” Credit even the small and partial steps. It builds confidence and makes the next time easier.',
             say='“That’s good. I did it.”',
             art=svg(person(110, 186, 0.9, None, 'heart', 'joyful') + heart(232, 70, 1.1, A) + chip(232, 132, 'that’s good!', '#FFFFFF', A, 13), 'A joyful drop giving itself credit', S)),
        dict(title='Bring it back', text='Whatever happened, it’s useful. If it didn’t happen, we get curious about what got in the way, not critical.',
             art=svg(person(96, 186, 0.84, None, 'open', 'content') + person(220, 186, 0.84, None, 'point', 'content', flip=True), 'Two drops talking it through', S)),
    ],
    together='At the end of each session we’ll choose one step together and rehearse it in our minds before you go.',
    home=['Do your step', 'Give yourself credit every time, even for part of it', 'Jot down what got in the way, if anything'],
    extra=section('plan', 'My action plan', 'Fill this in before you leave. This stays on this device.', writer('actionplan', PLAN, 'My plan', ' · '), CREDIT)
          + section('credit', 'Credit phrases', 'Tick the ones that feel natural to say to yourself.', pick('credit', CREDITS, 'My credit phrases', 'Tick a phrase or two.', 'Add my own', 'e.g. “Nice one, me.”'), ''),
)

# ───────────────────────── register
for p in PAGES:
    if any(s['slug'] == p['slug'] for s in SKILLS):
        continue
    TAGS[p['slug']] = p['tags']
    SKILLS.append(p)
if 'CBT' not in TAG_ORDER:
    TAG_ORDER.insert(TAG_ORDER.index('DBT') + 1 if 'DBT' in TAG_ORDER else 2, 'CBT')
APPROACH.add('CBT')
