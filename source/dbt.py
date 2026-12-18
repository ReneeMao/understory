"""DBT skills pages, written for clients from Renee's DBT training notes (Lane Pederson, certified DBT training).
DBT was developed by Marsha Linehan."""
from illus import *
from skills import SKILLS, TAGS, G, TAG_ORDER, APPROACH
from widgets import section, pick, writer

G['dbt'] = ('DBT skills', 'Skills for big emotions, hard moments and relationships, from Dialectical Behaviour Therapy')
CREDIT = 'DBT (Dialectical Behaviour Therapy) was developed by Dr. Marsha Linehan. These skills are written in plain language for our sessions.'

HELP = '''
  <section class="wrap helplines" aria-labelledby="help-h-{slug}">
    <div class="help-card">
      <div class="help-urgent">
        <h2 id="help-h-{slug}">If you might act on thoughts of harming yourself</h2>
        <p>Call or text <a href="tel:988"><b>988</b></a> (Suicide &amp; Crisis Lifeline, 24/7), or call <a href="tel:911"><b>911</b></a> if you are in danger right now.</p>
        <p class="help-note">Use your safety plan if we’ve made one together, and reach out to someone you trust.</p>
      </div>
      <div class="help-lines">
        <h3>Between sessions</h3>
        <ul>
          <li><b>988 Suicide &amp; Crisis Lifeline</b><a href="tel:988">Call or text 988</a><span>Free, confidential, 24/7</span></li>
          <li><b>Crisis Text Line</b><a href="sms:741741">Text HOME to 741741</a><span>Free, 24/7</span></li>
        </ul>
        <p class="help-note">Bring what worked, and what didn’t, to our next session.</p>
      </div>
    </div>
  </section>'''

PAGES = []


def page(**k):
    k['group'] = 'dbt'
    PAGES.append(k)


# ───────────────────────── 1. Wise Mind
S, A = '#E6EEF0', '#3E7C8C'
page(
    slug='wise-mind', accent=A, soft=S, tags=['DBT', 'Mindfulness', 'Emotions'],
    title='Finding Your Wise Mind', short='Balance feelings and facts so you can respond, not react.',
    tagline='We all have an emotion mind and a reason mind. Wise mind is where they overlap: you feel your feelings and see the facts, and you know what to do.',
    time='2 to 10 minutes', best='Big decisions, strong emotions, feeling pulled in two directions',
    hero=svg(f'<circle cx="122" cy="96" r="62" fill="#E8A79A" opacity=".55"/><circle cx="198" cy="96" r="62" fill="#9CC1CF" opacity=".6"/>'
             + t(96, 96, 'emotion', 13, C['ink'], 800) + t(226, 96, 'reason', 13, C['ink'], 800) + t(160, 100, 'wise', 13, '#FFFFFF', 900)
             + t(160, 186, 'wise mind is where they meet', 12, A, 800),
             'Two overlapping circles, emotion mind and reason mind, with wise mind in the middle', S),
    what='Emotion mind is when feelings are in charge: everything feels urgent and you act on the urge. Reason mind is cool facts and logic, without your feelings or values. Both are useful, and neither is enough on its own. Wise mind brings them together. It’s the quiet sense of knowing what fits, even when it’s hard.',
    when=['You’re about to act on a strong urge', 'You’re overthinking and can’t decide', 'You feel torn between your head and your heart', 'You want to respond to someone, not react'],
    steps=[
        dict(title='Notice which mind is driving', text='Ask yourself: am I mostly in emotion mind, reason mind or wise mind right now? No judgement, just noticing.',
             art=svg(person(100, 184, 0.86, None, 'heart', 'confused') + chips(236, 60, 40, ['emotion mind?', 'reason mind?', 'wise mind?'], A, 12), 'A wondering water drop with three labels: emotion mind, reason mind, wise mind', S)),
        dict(title='Observe', text='Step back and just notice what’s happening, inside and around you: thoughts, feelings, urges, body sensations, sounds and sights. You don’t have to do anything with them.',
             art=svg(person(110, 184, 0.88, None, 'down', 'interested') + eye(236, 96, 1.6), 'An interested water drop next to a big eye', S)),
        dict(title='Describe', text='Put words to it, sticking to the facts. “I’m noticing my chest is tight. I’m having the thought that she’s ignoring me. I feel an urge to send an angry text.”',
             say='“I’m noticing…”',
             art=svg(person(100, 184, 0.86, None, 'point', 'content') + card(170, 44, 124, 104, '#FFFFFF', 14) + t(232, 72, 'I’m noticing…', 12, A, 800) + lines(188, 94, 88, 3, 18, '#D8E7EB', 6), 'A water drop pointing to a note that says I’m noticing', S)),
        dict(title='Without judging', text='Describe what is, without labelling it good or bad, should or shouldn’t. Judgements pour fuel on emotions. Facts help them settle.',
             art=svg(chip(90, 70, '“That’s awful”', '#FFFFFF', C['grey'], 12) + f'<line x1="40" y1="70" x2="140" y2="70" stroke="{C["clay"]}" stroke-width="3"/>' + chip(90, 124, '“That was loud”', '#FFFFFF', A, 12) + person(240, 184, 0.8, None, 'heart', 'tranquil'),
                     'A judgement crossed out and replaced with a plain fact, beside a calm water drop', S)),
        dict(title='One thing at a time', text='Bring your full attention to just this moment and this task. When your mind drifts, gently bring it back, again and again.',
             art=svg(person(110, 184, 0.88, None, 'hold', 'tranquil') + f'<circle cx="236" cy="96" r="30" fill="none" stroke="{A}" stroke-width="4"/><circle cx="236" cy="96" r="8" fill="{A}"/>', 'A calm water drop next to a target', S)),
        dict(title='Ask wise mind, then act effectively', text='Breathe in and ask “wise mind?”, breathe out and listen for the answer. Then do what works in this situation, keeping your goals in mind, rather than what proves a point.',
             say='Breathing in: “wise”. Breathing out: “mind”.',
             art=svg(person(110, 184, 0.88, None, 'heart', 'loving') + cloud(234, 80, 130, 54, '#FFFFFF', (150, 110), 'What would\nwork here?', 12), 'A water drop asking itself what would work here', S)),
    ],
    together='We’ll practise noticing which mind is in charge, and use observe, describe and wise-mind breathing on a real situation from your week.',
    home=['Three times a day, ask: which mind am I in?', 'Describe one moment using only facts', 'Do one everyday task one-mindfully', 'Before reacting, take one wise-mind breath'],
)

# ───────────────────────── 2. Crisis survival
S, A = '#F4E6E1', '#B7634E'
KIT = [
    ('Distract (ACCEPTS)', [('Activities', 'A walk, a game, a podcast, tidy a drawer.'), ('Contributing', 'Help someone, send a kind message.'), ('Comparisons', '“I’ve got through hard nights before.”'),
                            ('Different emotions', 'Funny video, upbeat song, comforting film.'), ('Pushing away', 'Put the problem in a box on a shelf for now.'), ('Thoughts', 'Count backwards from 100, name blue things.'),
                            ('Sensations', 'Hold ice, a cold shower, sour sweets, a stress ball.')]),
    ('Improve the moment (IMPROVE)', [('Imagery', 'Picture a safe, calm place.'), ('Meaning', 'Find a reason or a purpose in this pain.'), ('Prayer or connection', 'To a higher power, nature or your wise self.'),
                                       ('Relaxation', 'Slow breathing, loosen your shoulders.'), ('One thing at a time', 'Just this minute. Just this step.'), ('A mini vacation', 'Ten minutes off: a bath, sit outside.'), ('Encouragement', '“I can do this. This will pass.”')]),
    ('Self-soothe with the senses', [('Sight', 'Photos, the sky, a candle.'), ('Sound', 'Calm music, rain sounds.'), ('Smell', 'Hand cream, coffee, a favourite scent.'), ('Taste', 'A warm drink, a mint.'), ('Touch', 'A soft blanket, a pet, a warm shower.')]),
]
page(
    slug='crisis-survival', accent=A, soft=S, tags=['DBT', 'Emotions', 'Body'],
    title='Getting Through a Crisis Moment', short='Survive the moment without making things worse.',
    tagline='Some moments are just too painful to solve right now. Distress tolerance skills help you ride them out safely, so you can deal with the problem later from a calmer place.',
    time='5 to 30 minutes, as needed', best='Overwhelming distress, strong urges, moments when you can’t think straight',
    hero=svg(storm(100, 34, 0.55) + person(90, 190, 0.72, None, 'heart', 'anxious') + card(176, 40, 120, 130, '#FFFFFF', 14) + t(236, 64, 'My crisis kit', 12, A, 800)
             + ''.join(check(196, 88 + k * 22, 0.9, A) + f'<line x1="208" y1="{88+k*22}" x2="278" y2="{88+k*22}" stroke="#F1DDD5" stroke-width="6" stroke-linecap="round"/>' for k in range(4)),
             'A worried water drop under a storm cloud, holding up a crisis kit checklist', S),
    what='The motto is simple: don’t make things worse. These skills won’t fix the problem, and that’s not their job. They help you get through the next few minutes or hours without doing something you’ll regret. Practise them when you’re calm, so they’re ready when you need them, and have lots of options, because one skill won’t work every time.',
    when=['Emotions feel unbearable', 'You have an urge to do something harmful', 'You can’t solve the problem right now', 'You’re too upset to think clearly'],
    steps=[
        dict(title='Check: can I solve it right now?', text='Ask three questions. Can I solve this problem? Is now a good time? Am I in wise mind enough to do it? If all three are yes, solve it. If any is no, use a crisis skill first.',
             art=svg(person(90, 184, 0.84, None, 'heart', 'confused') + chips(230, 56, 40, ['Can I solve it?', 'Is now the time?', 'Am I calm enough?'], A, 12), 'A water drop with three questions: can I solve it, is now the time, am I calm enough', S)),
        dict(title='Distract wisely', text='Turn your attention to something else for a while: an activity, helping someone, a different emotion (a funny show), counting, or a strong safe sensation like holding ice or a cold splash on your face.',
             art=svg(person(100, 184, 0.86, None, 'hold', 'content') + chips(236, 48, 36, ['activities', 'helping', 'funny video', 'ice in hand'], A, 11), 'A water drop with distraction ideas: activities, helping, funny video, ice in hand', S)),
        dict(title='Improve the moment', text='Picture a safe place, find some meaning, relax your body, take one small step at a time, give yourself a short break, and talk to yourself kindly.',
             say='“This is hard, and I can get through the next ten minutes.”',
             art=svg(person(100, 184, 0.86, None, 'heart', 'tranquil') + cloud(232, 76, 140, 60, '#FFFFFF', (150, 110), 'Just this\nminute.', 13), 'A calm water drop thinking just this minute', S)),
        dict(title='Soothe your senses', text='Comfort yourself through sight, sound, smell, taste and touch: a warm drink, soft music, a blanket, a favourite smell, looking at the sky.',
             art=svg(person(110, 184, 0.88, None, 'hold', 'loving') + chips(240, 44, 30, ['see', 'hear', 'smell', 'taste', 'touch'], A, 11), 'A water drop with the five senses listed', S)),
        dict(title='Weigh the pros and cons', text='When an urge is strong, quickly list the pros and cons of acting on it and of not acting on it. Think short term and long term. Then decide.',
             art=svg(card(40, 40, 110, 120, '#FFFFFF', 12) + t(95, 64, 'act on urge', 11, A, 800) + card(170, 40, 110, 120, '#FFFFFF', 12) + t(225, 64, 'ride it out', 11, A, 800)
                     + lines(56, 86, 78, 3, 20, '#F1DDD5', 6) + lines(186, 86, 78, 3, 20, '#F1DDD5', 6), 'Two cards: act on urge, and ride it out, each with notes', S)),
        dict(title='Build your kit before you need it', text='Pick your go-to skills from the list below and keep the list somewhere easy to find, like your phone. Add people you can call. Practise when you’re calm.',
             art=svg(person(100, 184, 0.84, None, 'hold', 'interested') + phone(230, 96, 1.4), 'A water drop next to a phone holding their crisis kit', S)),
    ],
    together='We’ll build your personal crisis kit together, practise a few skills in session, and link them to your safety plan.',
    home=['Pick five skills from the kit and save them on your phone', 'Practise one skill each day when you’re calm', 'Rate your distress from 0 to 10 before and after', 'Notice which skills work best for you'],
    extra=section('kit', 'Build your crisis kit', 'Tick the skills you want in your kit. Your list stays on this device, and you can print it.',
                  pick('crisis', KIT, 'My crisis kit', 'Tick a few skills to build your kit.', 'Someone I can call', 'e.g. my sister, 555-0100'), CREDIT) + HELP.replace('{slug}', 'crisis-survival'),
)

# ───────────────────────── 3. Radical acceptance
S, A = '#E8EBF3', '#5B6FA8'
page(
    slug='radical-acceptance', accent=A, soft=S, tags=['DBT', 'Emotions', 'Thoughts'],
    title='Radical Acceptance', short='Stop fighting what you can’t change, so you can move forward.',
    tagline='Pain is part of life. Fighting a reality we can’t change turns pain into suffering. Accepting it isn’t giving up. It frees your energy for what you can do.',
    time='A few minutes, again and again', best='Things you can’t change, loss, unfairness, everyday frustrations',
    hero=svg(person(100, 184, 0.88, None, 'open', 'tranquil') + heart(236, 86, 1.5, A) + t(236, 160, 'it is what it is', 13, A, 800),
             'A calm water drop with open arms and the words it is what it is', S),
    what='When life is painful you have four choices: change the situation, change how you see it, radically accept it, or stay stuck and miserable. Radical acceptance means accepting reality fully, with your mind, heart and body, even when you don’t like it. Acceptance doesn’t mean approving, giving in or doing nothing. Many realities still need problem solving. But you solve problems better when you stop arguing with what is.',
    when=['Something happened that you can’t undo', 'You keep thinking “this shouldn’t be happening”', 'You’re stuck in traffic, waiting, or dealing with a mistake', 'You feel bitter or exhausted from fighting reality'],
    steps=[
        dict(title='Notice when you’re fighting reality', text='Signs: “It’s not fair”, “This shouldn’t be happening”, “Why me?”, tension, bitterness, replaying it over and over.',
             art=svg(person(100, 184, 0.86, None, 'stop', 'frustrated') + chips(236, 60, 40, ['It’s not fair!', 'Why me?', 'It shouldn’t be…'], A, 12), 'A frustrated water drop with thoughts: it’s not fair, why me, it shouldn’t be', S)),
        dict(title='Remind yourself: this is reality', text='The facts are the facts, even when they hurt. Things happened for a whole chain of reasons, many outside your control.',
             say='“This is what’s happening. I don’t like it, and it’s real.”',
             art=svg(person(110, 184, 0.88, None, 'heart', 'disappointed') + cloud(234, 80, 140, 56, '#FFFFFF', (150, 110), 'This is\nreal.', 13), 'A sad water drop thinking this is real', S)),
        dict(title='Accept with your body too', text='Unclench your jaw and hands, drop your shoulders, turn your palms up and soften your face. Willing hands and a half smile tell your body you’re not at war.',
             art=svg(person(110, 184, 0.9, None, 'open', 'tranquil') + chips(240, 70, 40, ['soft shoulders', 'open hands', 'half smile'], A, 12), 'A relaxed water drop with open hands', S)),
        dict(title='Turn your mind, again and again', text='Acceptance isn’t a one-off. Your mind will slide back to fighting. Each time, notice it and turn towards accepting again, like choosing a fork in the road.',
             art=svg(f'<path d="M160,190 L160,120 L90,50 M160,120 L230,50" stroke="{C["sand"]}" stroke-width="18" fill="none" stroke-linecap="round"/>' + chip(80, 36, 'fight it', '#FFFFFF', C['grey'], 12) + chip(240, 36, 'accept it', '#FFFFFF', A, 12) + person(160, 186, 0.46, None, 'point', 'interested'),
                     'A water drop at a fork in the road choosing accept it over fight it', S)),
        dict(title='Practise on small things', text='Everyday acceptance builds the muscle: traffic, queues, a forgotten lunch, a grumpy partner, someone else’s mistake. Each one is a chance to practise.',
             art=svg(person(100, 184, 0.86, None, 'down', 'content') + chips(236, 52, 36, ['traffic', 'queues', 'forgot my lunch', 'mistakes'], A, 11), 'A content water drop with everyday frustrations: traffic, queues, forgot my lunch, mistakes', S)),
        dict(title='Choose willingness', text='Willfulness is sitting on your hands, refusing, or trying to force things to be different. Willingness is doing what’s needed in the situation as it really is. Ask: what am I willing to do, given how things are?',
             say='“Where there’s willingness, there’s a way.”',
             art=svg(person(110, 184, 0.88, None, 'reach', 'excited') + arrow(190, 120, 280, 120, A, 4) + t(236, 104, 'next step', 13, A, 800), 'A willing water drop reaching towards an arrow labelled next step', S)),
        dict(title='Let grief be part of it', text='Accepting something painful often brings sadness, anger or grief. That’s normal. You may move back and forth. Wherever you are, you’re in the process.',
             art=svg(person(110, 184, 0.88, None, 'heart', 'grieving') + heart(232, 96, 1.4, A), 'A grieving water drop next to a heart', S)),
    ],
    together='We’ll practise turning the mind with something small, then gently look at something bigger you’re struggling to accept, at a pace that feels okay.',
    home=['Practise everyday acceptance once a day', 'Try willing hands when you feel tense', 'Notice “it shouldn’t be” thoughts', 'Ask: what am I willing to do?'],
)

# ───────────────────────── 4. Emotional base: PLEASED, mastery, positive experiences
S, A = '#E7F0E2', '#5D8A4E'
PL = [('Treat physical illness', 'See a doctor when you need to, take medication as prescribed.'), ('Balanced eating', 'Three regular meals, not too much or too little.'),
      ('Avoid mood-altering drugs', 'Go easy on alcohol and avoid non-prescribed drugs.'), ('Balanced sleep', 'Aim for 7 to 9 hours, at regular times.'), ('Exercise', 'Move for at least 20 minutes.'),
      ('Build mastery', 'Do one thing that makes you feel capable.'), ('Positive experience', 'Plan one pleasant thing, and be present for it.'), ('Attend to relationships', 'Reach out to one person who matters.')]
page(
    slug='emotional-base', accent=A, soft=S, tags=['DBT', 'Emotions', 'Body'],
    title='Looking After Your Emotional Base', short='Small daily habits that make big feelings less likely to knock you over.',
    tagline='When you’re tired, hungry, ill or stressed, everything feels bigger. Taking care of your body, doing things that make you feel capable, and adding pleasant moments all build a steadier base.',
    time='A few minutes a day', best='Feeling fragile, irritable, low or easily overwhelmed',
    hero=svg(person(110, 184, 0.9, None, 'up', 'joyful') + chips(240, 44, 32, ['sleep', 'meals', 'movement', 'a small win', 'a nice moment'], A, 11), 'A joyful water drop with daily habits: sleep, meals, movement, a small win, a nice moment', S),
    what='DBT calls this reducing emotional vulnerability. The PLEASED skills look after your body: treat physical illness, eat in a balanced way, avoid mood-altering drugs, sleep well and exercise. Build mastery means doing things that make you feel capable. Building positive experiences means planning pleasant moments now and building a life you value over time. None of this needs to be perfect. Small steps count.',
    when=['Little things set you off more than usual', 'You’re running on empty', 'Your mood has been low or up and down', 'You want to prevent crises, not just survive them'],
    steps=[
        dict(title='PLEASED: look after your body', text='Treat physical illness, balanced eating, avoid mood-altering drugs, balanced sleep, and exercise. Pick one area to strengthen this week.',
             art=svg(''.join(f'<circle cx="{40+k*40}" cy="96" r="17" fill="{A}" opacity="{0.55 + k*0.06:.2f}"/>' + t(40 + k * 40, 102, l, 15, '#FFFFFF', 900) for k, l in enumerate('PLEASED')) + t(160, 150, 'one small change at a time', 13, A, 800),
                     'Seven circles spelling PLEASED', S)),
        dict(title='Notice your barriers', text='What gets in the way? Shift work, money, pain, low energy, kids waking at night? Name the barriers and plan around them, kindly.',
             art=svg(person(100, 184, 0.86, None, 'heart', 'insecure') + chips(236, 60, 40, ['night shifts', 'low energy', 'no time'], A, 12), 'A water drop with barriers: night shifts, low energy, no time', S)),
        dict(title='Build mastery', text='Do one thing each day that makes you feel capable: a chore you’ve been avoiding, a step towards a goal, learning something new. Make it just a bit challenging. Then give yourself credit.',
             say='“I did that. Well done me.”',
             art=svg(stairs(60, 180, 4, 40, 26, A) + person(186, 76, 0.42, None, 'up', 'joyful') + flag(250, 100, C['sun']), 'A joyful water drop at the top of a few steps next to a flag', S)),
        dict(title='Add a positive experience today', text='Plan one pleasant thing that’s possible now: a walk, a call, a favourite song. Then be fully there for it. If thoughts like “I don’t deserve this” show up, notice them and stay.',
             art=svg(person(110, 184, 0.88, None, 'hold', 'content') + f'<circle cx="236" cy="80" r="22" fill="{C["sun"]}"/>' + t(236, 150, 'be there for it', 13, A, 800), 'A content water drop in the sunshine', S)),
        dict(title='Build a life worth living', text='Longer term, invest in relationships and goals that matter to you, one step at a time. A fuller life makes painful moments easier to bear.',
             art=svg(tree(160, 176, 1.0) + person(84, 184, 0.6, None, 'wave', 'joyful') + person(240, 184, 0.6, None, 'open', 'loving'), 'Two happy water drops beside a growing tree', S)),
        dict(title='Track it', text='Use the daily check below. Notice how your mood shifts on days you tick more boxes.',
             art=svg(card(90, 30, 140, 140, '#FFFFFF', 14) + t(160, 56, 'Today', 13, C['ink'], 800) + ''.join(check(112, 82 + k * 24, 1.0, A, k != 2) + f'<line x1="126" y1="{82+k*24}" x2="206" y2="{82+k*24}" stroke="#E2ECDB" stroke-width="6" stroke-linecap="round"/>' for k in range(4)),
                     'A daily checklist with most items ticked', S)),
    ],
    together='We’ll look at which parts of your base are strongest and which need care, and choose one realistic step for each.',
    home=['Tick the daily check each evening', 'Do one mastery task and one pleasant thing each day', 'Pick one PLEASED area to work on this week', 'Notice the link between your base and your mood'],
    extra=section('daily', 'My daily check', 'Tick what you managed today. Even one is worth noticing. This stays on this device.',
                  pick('pleased', [('', PL)], 'Done today', 'Nothing ticked yet. That’s okay.', 'Something else that helped', 'e.g. sat in the sun'), CREDIT),
)

# ───────────────────────── 5. Opposite action
S, A = '#F5ECDD', '#C08A3E'
OPP = [('emo', 'The emotion', 'Name it.', 'e.g. sad and flat'), ('urge', 'What it urges me to do', '', 'e.g. stay in bed, cancel plans'),
       ('fit', 'Does acting on it help me here?', 'Does it fit the facts, and does it move me towards what matters?', 'e.g. no, it makes me feel worse'),
       ('opp', 'The opposite action', 'Do it all the way, including your face, posture and voice.', 'e.g. get up, shower, text a friend for a walk')]
page(
    slug='opposite-action', accent=A, soft=S, tags=['DBT', 'Emotions'],
    title='Opposite Action', short='When an emotion pushes you the wrong way, gently do the opposite.',
    tagline='Every emotion comes with an urge. Sometimes following it keeps you stuck. Acting opposite to the urge can change the emotion itself.',
    time='Minutes to plan, a little courage to do', best='Low mood, avoidance, anger, unhelpful guilt or shame',
    hero=svg(person(80, 184, 0.76, None, 'down', 'disappointed') + arrow(130, 120, 190, 120, A, 4) + person(240, 184, 0.76, None, 'wave', 'joyful'),
             'A low water drop on the left and an upbeat one on the right, with an arrow between them', S),
    what='Emotions work in a chain: something happens, you interpret it, you feel an emotion, you get an urge, you act, and there are consequences. Acting on the urge often makes the emotion grow. When the urge doesn’t fit the facts or doesn’t help you, doing the opposite, fully, can break the cycle and bring a different feeling.',
    when=['Low mood is keeping you in bed or alone', 'Fear makes you avoid things that are actually safe', 'Anger pushes you to attack', 'Guilt or shame shows up when you haven’t done anything wrong'],
    steps=[
        dict(title='See the chain', text='Event, then interpretation, then emotion, then urge, then action, then consequences. You can step in at any link.',
             art=svg(''.join(chip(52 + (k % 3) * 108, 70 + (k // 3) * 60, w, '#FFFFFF', A, 11) for k, w in enumerate(['event', 'interpretation', 'emotion', 'urge', 'action', 'consequence'])), 'Six chips in a chain: event, interpretation, emotion, urge, action, consequence', S)),
        dict(title='Name the emotion and the urge', text='“I feel scared, and the urge is to cancel.” “I feel angry, and the urge is to shout.”',
             art=svg(person(100, 184, 0.86, None, 'heart', 'anxious') + cloud(232, 76, 140, 60, '#FFFFFF', (150, 110), 'Scared. Urge:\ncancel.', 12), 'An anxious water drop thinking scared, urge: cancel', S)),
        dict(title='Check: does it fit, does it help?', text='Does the emotion fit the facts? Would acting on the urge move you towards what matters? If not, opposite action is a good choice.',
             art=svg(person(100, 184, 0.86, None, 'point', 'interested') + chips(236, 70, 44, ['fits the facts?', 'helps me?'], A, 12), 'A water drop checking: fits the facts, helps me', S)),
        dict(title='Pick the opposite', text='Low and flat: get active and reach out. Afraid of something safe: approach it, bit by bit. Angry: gently step away, or be kind instead of attacking. Guilty when you did nothing wrong: keep doing it. Guilty when you did: make a sincere apology and repair.',
             art=svg(chips(90, 46, 36, ['low → get moving', 'fear → approach', 'anger → step back'], A, 11) + chips(232, 64, 36, ['guilt (no) → keep going', 'guilt (yes) → repair'], A, 11), 'Pairs of emotions and opposite actions', S)),
        dict(title='Go all the way', text='Do the opposite action fully: your posture, face, voice and thoughts too. Half-hearted opposite action doesn’t work as well.',
             art=svg(person(110, 184, 0.9, None, 'up', 'excited') + t(232, 100, 'all in', 16, A, 900), 'An excited water drop going all in', S)),
        dict(title='Keep going', text='The feeling may not change straight away. Repeat the opposite action and notice what shifts over time.',
             art=svg(''.join(person(50 + k * 72, 184, 0.5 + k * 0.05, None, a, f) for k, (a, f) in enumerate([('down', 'disappointed'), ('open', 'content'), ('wave', 'joyful'), ('up', 'joyful')])), 'A water drop growing more cheerful across four steps', S)),
    ],
    together='We’ll walk through one emotion chain from your week, check whether the urge fits, and plan an opposite action you can try.',
    home=['Notice one strong urge each day', 'Ask: does it fit, does it help?', 'Try one opposite action, all the way', 'Notice how you feel an hour later'],
    extra=section('plan', 'Plan an opposite action', 'Write it out for one emotion. This stays on this device.', writer('opposite', OPP), CREDIT),
)

# ───────────────────────── 6. DEAR MAN
S, A = '#E3ECF5', '#3D6FA3'
DM = [('d', 'Describe', 'The facts, without judgement.', 'e.g. You’ve picked me up late three times this week.'),
      ('e', 'Express', 'How you feel or what you think, using “I”.', 'e.g. I feel stressed when I’m waiting and don’t know when you’ll come.'),
      ('a', 'Assert', 'Ask clearly for what you want, or say no.', 'e.g. Could you text me if you’ll be more than 10 minutes late?'),
      ('r', 'Reinforce', 'Why it’s good for them too, or thank them.', 'e.g. That way I can wait inside and I won’t be grumpy when you arrive.')]
page(
    slug='dear-man', accent=A, soft=S, tags=['DBT', 'Relationships'],
    title='Asking for What You Need (DEAR MAN)', short='A step-by-step way to ask for something or say no.',
    tagline='Nobody can read your mind. DEAR MAN helps you ask clearly and kindly, stay on track, and still respect yourself, whatever the answer.',
    time='5 minutes to prepare', best='Making requests, saying no, setting boundaries, hard conversations',
    hero=svg(person(90, 184, 0.84, None, 'point', 'content') + person(234, 184, 0.84, None, 'open', 'interested', flip=True) + cloud(160, 48, 160, 50, '#FFFFFF', None, 'Could you…?', 14),
             'One water drop asking another, could you…?', S),
    what='DEAR MAN stands for Describe, Express, Assert, Reinforce, and stay Mindful, Appear confident, Negotiate. Use words, not hints or behaviours. Be clear about your goal and think about timing. Remember, asking well doesn’t guarantee a yes, but it gives you the best chance and helps you keep your self-respect.',
    when=['You need to ask for help or a change', 'You want to say no', 'You keep hinting and hoping they’ll notice', 'Conversations turn into arguments'],
    steps=[
        dict(title='Describe', text='Stick to the facts of the situation, like a camera would see them. No blame, no “you always”.',
             say='“You’ve picked me up late three times this week.”',
             art=svg(t(70, 100, 'D', 48, A, 900) + card(120, 60, 170, 70, '#FFFFFF', 14) + t(205, 92, 'just the facts', 13, C['ink'], 800) + t(205, 112, '(what a camera sees)', 11, C['grey'], 700), 'The letter D with just the facts', S)),
        dict(title='Express', text='Share how you feel or what you think, using “I” statements. Don’t assume they know.',
             say='“I feel stressed when I don’t know when you’ll come.”',
             art=svg(t(70, 100, 'E', 48, A, 900) + person(200, 184, 0.84, None, 'heart', 'anxious') + chip(200, 40, 'I feel…', '#FFFFFF', A, 13), 'The letter E with a water drop saying I feel', S)),
        dict(title='Assert', text='Ask clearly for what you want, or say no clearly. Keep it short.',
             say='“Could you text me if you’ll be more than ten minutes late?”',
             art=svg(t(70, 100, 'A', 48, A, 900) + person(200, 184, 0.84, None, 'point', 'excited') + chip(200, 40, 'Could you…?', '#FFFFFF', A, 13), 'The letter A with a water drop asking', S)),
        dict(title='Reinforce', text='Tell them what’s in it for them, or thank them when they do it. Rewards work better than punishment.',
             say='“That way I won’t be grumpy when you get here. Thank you.”',
             art=svg(t(70, 100, 'R', 48, A, 900) + person(200, 184, 0.84, None, 'open', 'joyful') + heart(200, 48, 1.0, A), 'The letter R with a happy water drop and a heart', S)),
        dict(title='Stay Mindful', text='Keep your focus on your goal. If they change the subject or attack, calmly repeat your request like a broken record, and ignore the side tracks.',
             art=svg(t(60, 100, 'M', 44, A, 900) + chips(200, 50, 40, ['Could you text me?', 'I hear you. Could you text me?', 'Could you text me?'], A, 11), 'The letter M with the request repeated calmly three times', S)),
        dict(title='Appear confident', text='Steady voice, upright posture, eye contact if that’s comfortable for you. Act “as if” you’re confident, even when you’re not.',
             art=svg(t(60, 100, 'A', 44, A, 900) + person(200, 184, 0.9, None, 'hips', 'content'), 'The letter A with a confident water drop', S)),
        dict(title='Negotiate', text='Be willing to give to get. Offer an alternative, or ask them what they’d suggest.',
             say='“What if you text me when you leave work instead?”',
             art=svg(t(60, 100, 'N', 44, A, 900) + person(170, 184, 0.7, None, 'reach', 'content') + person(256, 184, 0.7, None, 'reach', 'interested', flip=True), 'The letter N with two water drops meeting halfway', S)),
    ],
    together='We’ll write your DEAR MAN script together and role-play it, including what to do if the other person pushes back.',
    home=['Write a DEAR MAN for one small request', 'Practise it out loud', 'Use the broken record if needed', 'Notice how you feel, whatever the answer'],
    extra=section('script', 'Write your DEAR MAN', 'Fill in each part. Your script builds on the right, so you can practise it. It stays on this device.',
                  writer('dearman', DM, 'My script'), CREDIT),
)

# ───────────────────────── 7. GIVE & FAST
S, A = '#F3E6EE', '#A0577E'
page(
    slug='give-and-fast', accent=A, soft=S, tags=['DBT', 'Relationships', 'Values'],
    title='Keeping Relationships and Self-Respect (GIVE and FAST)', short='Be kind to the relationship and true to yourself at the same time.',
    tagline='Good conversations balance three things: getting what you need, caring for the relationship, and keeping your self-respect. GIVE looks after the relationship. FAST looks after you.',
    time='5 minutes to learn, a lifetime to practise', best='Arguments, people-pleasing, over-apologising, staying connected while disagreeing',
    hero=svg(f'<path d="M60,150 L260,150" stroke="{C["ink"]}" stroke-width="5" stroke-linecap="round"/><path d="M160,150 L146,176 L174,176 Z" fill="{A}"/>'
             + person(84, 148, 0.5, None, 'open', 'loving') + person(236, 148, 0.5, None, 'hips', 'content') + chip(84, 40, 'GIVE: us', '#FFFFFF', A, 12) + chip(236, 40, 'FAST: me', '#FFFFFF', A, 12),
             'A balanced see-saw with a loving water drop for GIVE and a confident one for FAST', S),
    what='GIVE stands for Gentle, Interested, Validate, Easy manner. FAST stands for Fair, no unnecessary Apologies, Stick to your values, Truthful. Together with DEAR MAN, they help you ask for what you need while staying kind and staying yourself.',
    when=['You want to keep a relationship strong during conflict', 'You give in to keep the peace and feel bad later', 'You apologise for everything', 'You want people to feel heard'],
    steps=[
        dict(title='G: be Gentle and Genuine', text='No attacks, threats or judging. Be real, and come from your true self.',
             art=svg(t(64, 106, 'G', 48, A, 900) + person(200, 184, 0.86, None, 'open', 'loving'), 'The letter G with a gentle water drop', S)),
        dict(title='I: act Interested', text='Listen, ask questions, and let the conversation go both ways. Give them space to talk.',
             art=svg(t(64, 106, 'I', 48, A, 900) + person(200, 184, 0.86, None, 'down', 'interested') + ear(260, 70, 0.9), 'The letter I with a listening water drop', S)),
        dict(title='V: Validate', text='Show you understand their feelings and point of view, without needing to agree or fix it. Ask, listen, reflect back, and try to see it through their eyes.',
             say='“I can see why that upset you.”',
             art=svg(t(64, 106, 'V', 48, A, 900) + cloud(210, 80, 150, 56, '#FFFFFF', None, 'That makes\nsense.', 13), 'The letter V with the words that makes sense', S)),
        dict(title='E: Easy manner', text='A little warmth and lightness goes a long way: a smile, some humour, a relaxed tone.',
             art=svg(t(64, 106, 'E', 48, A, 900) + person(200, 184, 0.86, None, 'wave', 'joyful'), 'The letter E with a smiling water drop', S)),
        dict(title='F: be Fair', text='Be fair to them, and fair to yourself. Your needs count too.',
             art=svg(t(64, 106, 'F', 48, A, 900) + f'<path d="M150,120 L270,120" stroke="{C["ink"]}" stroke-width="4"/><path d="M210,120 L198,146 L222,146 Z" fill="{A}"/><circle cx="160" cy="104" r="14" fill="{A}" opacity=".6"/><circle cx="260" cy="104" r="14" fill="{A}" opacity=".6"/>', 'The letter F with a balanced scale', S)),
        dict(title='A: no unnecessary Apologies', text='Apologise when you’ve done something wrong. Don’t apologise for having a need, an opinion, or for being you.',
             say='Not: “Sorry, sorry, I know I’m annoying…” Try: “I’d like to talk about something.”',
             art=svg(t(64, 106, 'A', 48, A, 900) + chip(210, 70, 'sorry sorry sorry', '#FFFFFF', C['grey'], 12) + f'<line x1="150" y1="70" x2="270" y2="70" stroke="{C["clay"]}" stroke-width="3"/>' + chip(210, 124, 'I’d like to talk', '#FFFFFF', A, 12), 'The letter A with over-apologising crossed out', S)),
        dict(title='S: Stick to your values', text='Know what matters to you and what you won’t compromise on. Don’t give up your values just to be liked.',
             art=svg(t(64, 106, 'S', 48, A, 900) + compass(210, 100, 40, '#FFFFFF', A), 'The letter S with a compass', S)),
        dict(title='T: be Truthful', text='No exaggerating, excuses or lies. Being honest with others and yourself builds self-respect.',
             art=svg(t(64, 106, 'T', 48, A, 900) + person(200, 184, 0.86, None, 'heart', 'content') + check(262, 70, 1.6, A), 'The letter T with a water drop and a tick', S)),
    ],
    together='We’ll look at which of these come easily to you and which are harder, and practise them in a role-play of a real conversation.',
    home=['Validate one person each day', 'Notice every unnecessary “sorry”', 'Name one value you won’t trade away', 'Use GIVE and FAST alongside DEAR MAN'],
)

# ───────────────────────── 8. Seeing both sides (dialectics)
S, A = '#E9EEE4', '#6A8456'
DI = [('right', 'What’s going right?', 'However small.', 'e.g. I failed the test, but extra credit is on offer'),
      ('res', 'What resources do I have?', 'People, skills, help.', 'e.g. my therapist, my friend, my DBT skills'),
      ('silver', 'Is there a silver lining?', 'Few things are all good or all bad.', ''),
      ('control', 'What can I control here?', 'And what is outside my control?', ''),
      ('some', 'All or something', 'If I can’t do it all, what’s one thing I can do?', 'e.g. tidy one corner of one room'),
      ('comp', 'Compassion for others', 'Can I be understanding and still hold them accountable?', 'e.g. the driver who cut me off might be having an awful day'),
      ('scale', 'Rate it from 0 to 10', 'What would I be doing if it were one or two points better? Do that.', 'e.g. it’s an 8. At a 6, I’d be calling a friend.')]
page(
    slug='seeing-both-sides', accent=A, soft=S, tags=['DBT', 'Thoughts', 'Emotions'],
    title='Seeing Both Sides', short='Move out of all-or-nothing thinking with “both… and”.',
    tagline='Two things can be true at once. You can be doing your best and need to do better. A situation can be painful and still have something good in it.',
    time='5 to 10 minutes', best='All-or-nothing thinking, feeling stuck, black-and-white arguments',
    hero=svg(f'<circle cx="160" cy="96" r="60" fill="#FFFFFF"/><path d="M160,36 A60,60 0 0 1 160,156 A30,30 0 0 1 160,96 A30,30 0 0 0 160,36 Z" fill="{A}"/>'
             + f'<circle cx="160" cy="66" r="9" fill="#FFFFFF"/><circle cx="160" cy="126" r="9" fill="{A}"/>' + t(160, 186, 'both… and', 14, A, 900),
             'A balanced circle with two halves and the words both… and', S),
    what='Dialectics means looking for the truth on both sides. A hard problem doesn’t mean you’re hopelessly stuck, and seeing another side doesn’t mean your pain isn’t real. Swapping “but” for “and” is a small change that opens up more options.',
    when=['You’re thinking in all-or-nothing terms', 'You feel completely stuck', 'An argument has become you-versus-me', 'You’re being very hard on yourself'],
    steps=[
        dict(title='Swap “but” for “and”', text='“I’m trying my best, but I keep messing up” becomes “I’m trying my best, and I’m still learning.” Both parts stay true.',
             say='“I’m doing my best, and I can do better.”',
             art=svg(chip(160, 70, 'I’m trying, BUT I fail', '#FFFFFF', C['grey'], 12) + f'<line x1="86" y1="70" x2="234" y2="70" stroke="{C["clay"]}" stroke-width="3"/>' + chip(160, 124, 'I’m trying, AND I’m learning', '#FFFFFF', A, 12), '“But” crossed out and replaced with “and”', S)),
        dict(title='Look for what’s going right', text='Even on a bad day, something small is working. Name it.',
             art=svg(person(110, 184, 0.88, None, 'heart', 'content') + check(232, 96, 2.2, A), 'A content water drop next to a big tick', S)),
        dict(title='Count your resources', text='List the people, skills and support you have, even when the problem feels huge.',
             art=svg(person(100, 184, 0.86, None, 'hold', 'interested') + chips(236, 60, 40, ['my friend', 'my skills', 'my therapist'], A, 12), 'A water drop with resources: my friend, my skills, my therapist', S)),
        dict(title='All or something', text='If you can’t throw yourself fully into change, do something. Clean one corner. Send one email.',
             art=svg(card(60, 50, 100, 100, '#FFFFFF', 10) + f'<rect x="60" y="110" width="40" height="40" rx="8" fill="{A}"/>' + t(216, 100, 'one corner', 14, A, 800), 'A square with one corner filled in', S)),
        dict(title='Compassionate and accountable', text='You can understand why someone did something and still expect better. Same for yourself.',
             art=svg(person(100, 184, 0.84, None, 'open', 'loving') + person(220, 184, 0.84, None, 'hips', 'content', flip=True), 'A caring water drop and a firm one side by side', S)),
        dict(title='Move one notch on the scale', text='Rate the problem from 0 to 10. Ask: what would I be doing if it were just one or two points better? Then do that.',
             art=svg(meter(40, 96, 240, 8, 10, A, False) + f'<line x1="{40+240*0.6:.0f}" y1="86" x2="{40+240*0.6:.0f}" y2="120" stroke="{C["ink"]}" stroke-width="3" stroke-dasharray="4 3"/>' + t(160, 150, 'from 8 to 6: what would I be doing?', 12, A, 800), 'A scale at 8 with a marker at 6', S)),
    ],
    together='We’ll take one situation where you feel stuck and look at it from both sides using these questions.',
    home=['Catch one “but” a day and swap it for “and”', 'List three resources when you feel stuck', 'Do one “something” instead of nothing', 'Use the scale when a problem feels huge'],
    extra=section('both', 'Look at it from both sides', 'Pick a situation and answer the questions that help. This stays on this device.', writer('dialectics', DI), CREDIT),
)


# ───────────────────────── register
_anchor = max(i for i, s in enumerate(SKILLS) if s['group'] in ('peri', 'rel'))
for p in PAGES:
    if any(s['slug'] == p['slug'] for s in SKILLS):
        continue
    TAGS[p['slug']] = p['tags']
    SKILLS.append(p)
if 'DBT' not in TAG_ORDER:
    TAG_ORDER.insert(TAG_ORDER.index('ADHD') + 1, 'DBT')
APPROACH.add('DBT')
