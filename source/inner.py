"""Shame pages (from Renee's notes on Janina Fisher's and Patti Ashley's trainings) and IFS pages
(from her notes on Frank Anderson's IFS and trauma course). Written for clients in plain language."""
from illus import *
from skills import SKILLS, TAGS, G, TAG_ORDER, APPROACH
from widgets import section, writer

G['parts'] = ('Your inner parts', 'Getting to know the different sides of you, with curiosity and kindness')

SHAME_CREDIT = 'Ideas drawn from the work of Dr. Janina Fisher (Undoing Shame) and Dr. Patti Ashley (Shame-Informed Therapy), in plain language for our sessions.'
IFS_CREDIT = 'Internal Family Systems (IFS) was developed by Dr. Richard Schwartz. This page draws on Frank Anderson’s IFS and trauma training, in plain language for our sessions.'

SUPPORT = '''
  <section class="wrap helplines" aria-labelledby="help-h-{slug}">
    <div class="help-card">
      <div class="help-urgent">
        <h2 id="help-h-{slug}">If it gets too much</h2>
        <p>If shame or pain comes with thoughts of hurting yourself, call or text <a href="tel:988"><b>988</b></a> (24/7), or call <a href="tel:911"><b>911</b></a> if you’re in danger right now.</p>
        <p class="help-note">It’s okay to stop, drop anchor and come back to this another day, or in session with me.</p>
      </div>
      <div class="help-lines">
        <h3>Go gently</h3>
        <ul>
          <li><b>Take it slowly</b><span>A little at a time is how this kind of healing works.</span></li>
          <li><b>Come back to the room</b><span>Feel your feet, look around, name five things you can see.</span></li>
          <li><b>Bring it to session</b><span>The deeper parts of this work are best done together.</span></li>
        </ul>
      </div>
    </div>
  </section>'''

PAGES = []

# ───────────────────────── Understanding shame
S, A = '#F1E7EE', '#9A5C7C'
TRACK = [('trig', 'What happened just before?', 'Where were you, who was there, what was said?', 'e.g. my boss said “we need to talk”'),
         ('body', 'What did my body do?', 'Flushing, sinking stomach, wanting to hide, curling up?', 'e.g. hot face, looked at the floor'),
         ('words', 'What did the shame say?', 'The words that came with it.', 'e.g. you’re useless, you always mess up'),
         ('protect', 'What might it be protecting me from?', 'Be curious, not critical.', 'e.g. being criticised, being seen as too much')]
PAGES.append(dict(
    slug='understanding-shame', group='feel', accent=A, soft=S, tags=['Emotions', 'Body', 'Thoughts'],
    title='Understanding Shame', short='Why shame sticks, how it once protected you, and how to loosen its grip.',
    tagline='Shame makes you want to shrink and hide. It feels like the truth about you, but it isn’t. It’s a very old way your body learned to keep you safe.',
    time='10 minutes to read, a few minutes to practise', best='Feeling “not good enough”, harsh self-talk, wanting to hide, cringing after being seen',
    hero=svg(person(100, 190, 0.8, None, 'heart', 'ashamed') + arrow(160, 130, 196, 130, A, 3) + person(240, 184, 0.86, None, 'open', 'content')
             + t(100, 40, 'small', 12, C['grey'], 800) + t(240, 40, 'tall', 12, A, 800),
             'A small, ashamed water drop next to the same drop standing taller', S),
    what='Shame isn’t only a feeling. It’s a survival response, a bit like fight or flight. When standing up for yourself wasn’t safe, shame helped you go quiet, look down and stay out of trouble. That kept you safe and connected to the people you depended on. The problem is that your body keeps running it long after the danger has passed. It can even show up when good things happen: success, being seen, feeling proud or happy.',
    when=['You often feel “not good enough” or like you’re too much', 'You cringe, freeze or hide when you’re noticed', 'Kind words bounce off, or make you feel worse', 'Your inner critic is loud and harsh'],
    steps=[
        dict(title='Shame lives in the body', text='It often shows up as a hot face, a sinking stomach, looking down, slumping, or wanting to disappear. The words come later.',
             art=svg(person(100, 190, 0.82, None, 'heart', 'ashamed') + chips(236, 54, 36, ['hot face', 'sinking stomach', 'looking down', 'want to hide'], A, 11), 'An ashamed water drop with body signs: hot face, sinking stomach, looking down, want to hide', S)),
        dict(title='It was trying to protect you', text='When you were small, being quiet and “good” may have been the safest option. Shame helped you do that. In a way, the shame saved you. It just hasn’t noticed that things are different now.',
             say='“This is an old way of keeping me safe.”',
             art=svg(person(110, 190, 0.86, None, 'heart', 'insecure') + f'<path d="M200,60 q36,-20 72,0 v40 q0,34 -36,50 q-36,-16 -36,-50 Z" fill="#FFFFFF" stroke="{A}" stroke-width="3"/>' + heart(236, 92, 0.8, A),
                     'An unsure water drop next to a shield with a heart on it', S)),
        dict(title='You’re not the only one', text='Shame always feels personal, like it’s only about you. In fact it’s one of the most common human experiences, especially for people who’ve been through hard things.',
             art=svg(''.join(person(46 + k * 76, 184, 0.56, None, 'heart', f) for k, f in enumerate(['ashamed', 'insecure', 'disappointed', 'ashamed'])) + t(160, 40, 'me too', 14, A, 800), 'Four water drops all feeling shame, under the words me too', S)),
        dict(title='Arguing with it rarely works', text='Telling yourself “but I’m fine!” or listening to reassurance often doesn’t land, because shame isn’t a logic problem. That’s not your fault. Try curiosity instead.',
             art=svg(person(100, 190, 0.82, None, 'stop', 'frustrated') + chip(232, 70, '“But I’m fine!”', '#FFFFFF', C['grey'], 12) + f'<line x1="180" y1="70" x2="284" y2="70" stroke="{A}" stroke-width="3"/>' + chip(232, 124, 'Huh, there it is.', '#FFFFFF', A, 12),
                     'Arguing crossed out, replaced with huh, there it is', S)),
        dict(title='Get curious', text='Notice it with interest, like a scientist. Is it more of a thought or a feeling? What set it off? Try “a part of me feels ashamed” instead of “I am shameful”.',
             say='“Isn’t that interesting. Shame showed up right when I asked for what I needed.”',
             art=svg(person(110, 190, 0.86, None, 'point', 'interested') + cloud(232, 80, 140, 60, '#FFFFFF', (150, 110), 'A part of me\nfeels ashamed.', 12), 'A curious water drop thinking a part of me feels ashamed', S)),
        dict(title='Change your posture, bit by bit', text='Shame pulls you into a slump. Gently do the opposite: feel your feet on the floor, lengthen your spine, slowly lift your chin and look around. If that feels like too much, do just a little.',
             art=svg(person(80, 190, 0.66, None, 'heart', 'ashamed') + person(160, 186, 0.74, None, 'down', 'content') + person(244, 184, 0.82, None, 'open', 'tranquil') + f'<line x1="40" y1="192" x2="290" y2="192" stroke="{A}" stroke-width="3" stroke-linecap="round"/>',
                     'Three water drops going from slumped to standing tall', S)),
        dict(title='Try the ABCs', text='Acknowledge the feeling, without judging it. Breathe slowly, with a longer out-breath. Then reach for a C: curiosity, courage, compassion or connection. It’s hard to be curious and ashamed at the same time.',
             art=svg(chips(70, 60, 44, ['Acknowledge', 'Breathe'], A, 13) + chips(226, 46, 34, ['curiosity', 'courage', 'compassion', 'connection'], A, 11), 'Acknowledge and breathe, then curiosity, courage, compassion and connection', S)),
        dict(title='Track it to understand it', text='Each time shame shows up, note what happened, what your body did, what the shame said, and what it might be protecting you from. Patterns help it make sense.',
             art=svg(card(80, 30, 160, 140, '#FFFFFF', 14) + t(160, 56, 'Shame tracker', 13, A, 800) + lines(100, 80, 120, 4, 22, '#EEDDE6', 6), 'A notebook page titled shame tracker', S)),
    ],
    together='We’ll go slowly. We’ll get curious about when shame shows up and what it’s trying to do for you, and practise small body shifts that help it loosen.',
    home=['Notice shame in your body, and name it', 'Say “a part of me feels…”', 'Feet on the floor, spine long, chin up a little', 'Fill in the tracker when it shows up'],
    extra=section('track', 'Shame tracker', 'Be curious, not critical. Write a little or a lot. This stays on this device.', writer('shame', TRACK), SHAME_CREDIT) + SUPPORT.replace('{slug}', 'understanding-shame'),
))

# ───────────────────────── A new story
S, A = '#F6EBDD', '#C27C4A'
NEW = [('old', 'My old story', '“To be lovable, I need to…”', 'e.g. never be a burden, take care of everyone'),
       ('new', 'My new story', '“I’m lovable when…” or “I am…”. Keep it short.', 'e.g. I’m lovable when I’m just me'),
       ('sense', 'How my new story feels in my senses', 'What it looks, sounds, smells, tastes or feels like.', 'e.g. sun on my face, my dog running in the snow'),
       ('song', 'My brave song', 'A song that makes you feel strong.', '')]
SEA = [('s', 'When…', 'What happened, in facts.', 'e.g. When you looked at your phone while I was talking,'),
       ('e', 'I feel…', 'Look beneath angry or sad. Unseen? Dismissed? Lonely?', 'e.g. I feel unseen.'),
       ('a', 'It would mean a lot to me if…', 'What you’d love to happen.', 'e.g. It would mean a lot to me if you put it away when we talk.')]
PAGES.append(dict(
    slug='a-new-story', group='feel', accent=A, soft=S, tags=['Emotions', 'Thoughts', 'Values'],
    title='Writing a New Story', short='Swap an old “not good enough” story for one that’s kinder and truer.',
    tagline='Many of us carry an old story about what we have to be to be loved. You can write a new one, and help your body learn it through practice.',
    time='15 minutes, then a minute three times a day', best='“Not good enough” stories, people-pleasing, perfectionism, feeling unseen',
    hero=svg(card(40, 44, 110, 120, '#FFFFFF', 12) + t(95, 68, 'old story', 12, C['grey'], 800) + lines(56, 90, 78, 3, 20, '#EEE6DA', 6)
             + arrow(156, 104, 176, 104, A, 3) + card(180, 44, 110, 120, '#FFFFFF', 12, A) + t(235, 68, 'new story', 12, A, 800) + heart(235, 116, 1.0, A),
             'An old story page with an arrow to a new story page with a heart', S),
    what='Early experiences can leave a quiet story like “to be lovable, I need to never be a burden” or “I have to be perfect”. These stories made sense once. But they can drive people-pleasing, perfectionism and shame today. A new story won’t feel true at first. That’s normal: your nervous system needs repetition to catch up.',
    when=['You often feel you have to earn love or approval', 'You apologise just for taking up space', 'You find it hard to say what you need', 'You want to practise being kinder to yourself'],
    steps=[
        dict(title='Find the old story', text='Notice the feelings that keep coming back. Where do you feel them in your body? When did you first feel that way? Then finish the sentence: “To be lovable, I need to…”',
             say='“To be lovable, I need to not be too much.”',
             art=svg(person(100, 190, 0.84, None, 'heart', 'insecure') + cloud(232, 76, 150, 64, '#FFFFFF', (150, 110), 'To be lovable,\nI need to…', 12), 'An unsure water drop thinking to be lovable, I need to', S)),
        dict(title='Write the new story', text='Find the opposite and keep it short: “I’m lovable when I’m just me.” “I am enough.” “I’m a blessing, not a burden.” Write it down.',
             say='“I’m lovable when I’m unapologetically me.”',
             art=svg(person(100, 190, 0.84, None, 'hold', 'loving') + card(176, 54, 120, 90, '#FFFFFF', 14, A) + t(236, 92, 'I am', 14, A, 900) + t(236, 114, 'enough.', 14, A, 900), 'A loving water drop next to a card saying I am enough', S)),
        dict(title='Say what you need', text='When something stings, try: “When ___, I feel ___. It would mean a lot to me if ___.” It’s mainly for you, to notice your own needs. The other person may not change, and you can still meet the need in other ways.',
             art=svg(chips(160, 54, 44, ['When…', 'I feel…', 'It would mean a lot to me if…'], A, 13), 'Three sentence starters: when, I feel, it would mean a lot to me if', S)),
        dict(title='Teach the shame puppy to sit', text='When the old story barks, picture it as a puppy. Say “sit”. Then say your new story, and give yourself a “good job”.',
             say='“Sit. I’m doing the best I can. Good job loving yourself.”',
             art=svg('<g transform="translate(96,150)">'
                     '<path d="M30,-6 q16,-14 14,-30" stroke="#C99A6B" stroke-width="6" fill="none" stroke-linecap="round"/>'
                     '<ellipse cx="6" cy="4" rx="34" ry="22" fill="#D9B48F"/>'
                     '<rect x="-20" y="12" width="10" height="16" rx="5" fill="#C99A6B"/><rect x="14" y="12" width="10" height="16" rx="5" fill="#C99A6B"/>'
                     '<circle cx="-18" cy="-26" r="24" fill="#E3C29E"/>'
                     '<ellipse cx="-38" cy="-22" rx="8" ry="16" fill="#B88A63" transform="rotate(14 -38 -22)"/><ellipse cx="2" cy="-22" rx="8" ry="16" fill="#B88A63" transform="rotate(-14 2 -22)"/>'
                     f'<circle cx="-26" cy="-30" r="3" fill="{C["ink"]}"/><circle cx="-10" cy="-30" r="3" fill="{C["ink"]}"/>'
                     f'<ellipse cx="-18" cy="-18" rx="5" ry="3.6" fill="{C["ink"]}"/><path d="M-22,-12 q4,4 8,0" stroke="{C["ink"]}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
                     '</g>'
                     + chip(150, 70, 'sit.', '#FFFFFF', A, 14) + person(236, 190, 0.84, None, 'point', 'content'), 'A small puppy sitting and a water drop saying sit', S)),
        dict(title='Practise three times a day', text='Morning, midday and bedtime: Affirm your new story, Connect it to something you can sense (a song, the sun, a soft blanket), and Trust that your body will catch up. Try it for a week.',
             art=svg(''.join(f'<circle cx="{70+k*90}" cy="90" r="26" fill="{c}"/>' for k, c in enumerate([C['butter'], C['sun'], '#B9C3D9'])) + ''.join(t(70 + k * 90, 140, w, 12, A, 800) for k, w in enumerate(['morning', 'midday', 'bedtime'])),
                     'Three circles for morning, midday and bedtime', S)),
        dict(title='Find your brave song', text='Music reaches the nervous system fast. Pick a song that makes you feel strong and play it often, especially before hard moments.',
             art=svg(person(110, 190, 0.86, None, 'up', 'joyful') + headphones(110, 128, 1.5, A) + ''.join(f'<path d="M{x},{y} v-22 l14,-4 v22" stroke="{A}" stroke-width="3" fill="none"/><circle cx="{x-3}" cy="{y}" r="4" fill="{A}"/><circle cx="{x+11}" cy="{y-4}" r="4" fill="{A}"/>' for x, y in ((230, 80), (264, 120))),
                     'A joyful water drop with headphones and music notes', S)),
        dict(title='Expect it to feel strange at first', text='Years of the old story won’t vanish in a week. Not quite believing the new one is normal. Keep repeating it, with patience and grace.',
             art=svg(person(110, 190, 0.86, None, 'heart', 'confused') + cloud(232, 80, 140, 56, '#FFFFFF', (150, 110), 'Not sure yet…\nand that’s okay.', 11), 'A water drop thinking not sure yet, and that’s okay', S)),
    ],
    together='We’ll find your old story together, gently, and shape a new one that fits you. Then we’ll link it to things you already love, so practising it feels natural.',
    home=['Read your new story three times a day', 'Pair it with something you can see, hear or feel', 'Use “When… I feel… It would mean a lot…” once this week', 'Play your brave song before a hard moment'],
    extra=section('story', 'My new story', 'Write your old story and your new one. This stays on this device.', writer('newstory', NEW, 'My new story, in short'), SHAME_CREDIT)
    + section('sea', 'When… I feel… It would mean a lot…', 'Practise putting a need into words.', writer('sea', SEA, 'What I’d say'), 'This sentence frame is adapted from Dr. Patti Ashley’s work.'),
))

# ───────────────────────── IFS 1: Getting to know your parts
S, A = '#E4EEEA', '#4E8A78'
MAP = [('daily', 'Parts that run my day', 'The planner, the pleaser, the worrier, the critic…', 'e.g. a part that keeps lists, a part that wants everyone to be happy'),
       ('emerg', 'Parts that step in when things hurt', 'The ones that numb, distract or blow up.', 'e.g. a part that scrolls for hours, a part that snaps'),
       ('self', 'When I feel most like me', 'Calm, curious, kind, clear.', 'e.g. walking by the sea, painting, with my kids')]
PAGES.append(dict(
    slug='getting-to-know-your-parts', group='parts', accent=A, soft=S, tags=['IFS', 'Emotions', 'Mindfulness'],
    title='Getting to Know Your Parts', short='Everyone has different parts. Every part is trying to help.',
    tagline='“Part of me wants to go, and part of me wants to stay home.” We all have parts like this. Getting to know them with curiosity, instead of fighting them, changes how they act.',
    time='10 minutes', best='Inner conflict, harsh inner critic, habits you can’t stop, feeling pulled in different directions',
    hero=svg(person(160, 190, 0.9, None, 'open', 'tranquil') + ''.join(person(x, y, 0.34, None, a, f) for x, y, a, f in ((50, 90, 'hips', 'frustrated'), (92, 64, 'heart', 'anxious'), (232, 64, 'wave', 'excited'), (276, 96, 'heart', 'grieving'))),
             'A calm water drop in the middle with four small parts around it: frustrated, anxious, excited and sad', S),
    what='In Internal Family Systems (IFS), we see the mind as made of many parts, each with its own feelings, beliefs and jobs. Having parts is normal, not a sign that something is wrong. Even the parts that cause problems are trying to help in their own way. And underneath them all is your Self: the calm, curious, kind you, who can help your parts heal.',
    when=['You feel torn: part of you wants one thing, part another', 'Your inner critic won’t let up', 'You do things you later regret and don’t know why', 'You want a kinder relationship with yourself'],
    steps=[
        dict(title='Everyone has parts', text='Listen to how you talk: “part of me is excited, part of me is scared.” That’s parts. We’re born with them, and they’re a normal part of being human.',
             art=svg(person(110, 190, 0.86, None, 'heart', 'confused') + chips(236, 70, 44, ['part of me: go!', 'part of me: stay'], A, 12), 'A water drop torn between part of me: go, and part of me: stay', S)),
        dict(title='Every part has a good intention', text='Even a harsh critic or a part that binges or rages is trying to help you, often by protecting you from pain. Focus on what it’s trying to do, not just the effect.',
             say='“What are you trying to do for me?”',
             art=svg(person(100, 190, 0.84, None, 'stop', 'frustrated') + heart(232, 92, 1.4, A) + t(232, 150, 'trying to help', 12, A, 800), 'A frustrated water drop next to a heart and the words trying to help', S)),
        dict(title='Parts that run your day', text='Some parts work hard to prevent pain: planning, pleasing, worrying, perfecting, looking after everyone. They’re often exhausted and would love a break.',
             art=svg(person(100, 190, 0.84, None, 'hold', 'anxious') + chips(236, 50, 34, ['planner', 'pleaser', 'worrier', 'critic'], A, 12), 'A busy water drop with planner, pleaser, worrier and critic', S)),
        dict(title='Parts that step in when it hurts', text='Other parts jump in when pain breaks through, to make it stop fast: numbing out, scrolling, drinking, bingeing, raging. They act quickly and don’t think about tomorrow. If one of them puts you at risk, tell me, and use your safety plan.',
             art=svg(storm(110, 40, 0.6) + person(110, 190, 0.8, None, 'stop', 'resentful') + chips(236, 60, 36, ['numb out', 'scroll', 'snap'], A, 12), 'A water drop under a storm cloud with numb out, scroll and snap', S)),
        dict(title='Tender, younger parts', text='Some parts carry old hurts, often from when you were young. Protectors work hard to keep that pain away. We only get to know these parts slowly, with care, and in session.',
             art=svg(person(130, 190, 0.92, None, 'open', 'loving') + person(220, 190, 0.48, None, 'heart', 'grieving'), 'A big caring water drop beside a small sad one', S)),
        dict(title='You are more than your parts', text='Underneath them all is your Self: calm, curious, compassionate, clear, confident, creative, courageous and connected. You can’t lose it, though it can get crowded out. When are you most like that?',
             say='“When am I at my best? When do I feel most whole?”',
             art=svg(person(110, 190, 0.9, None, 'open', 'tranquil') + f'<circle cx="110" cy="128" r="66" fill="none" stroke="{A}" stroke-width="2" opacity=".4"/>' + chips(250, 50, 32, ['calm', 'curious', 'kind', 'clear', 'connected'], A, 11), 'A calm water drop with a soft glow, and words: calm, curious, kind, clear, connected', S)),
        dict(title='Make a map', text='Use the map below to jot down the parts you notice, in your own words. There are no right names, and you can change them any time.',
             art=svg(card(70, 30, 180, 140, '#FFFFFF', 14) + ''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="{A}" opacity=".55"/>' for x, y in ((110, 70), (160, 60), (210, 74), (130, 126), (196, 130))) + f'<circle cx="160" cy="100" r="10" fill="{C["sun"]}"/>',
                     'A map with several parts in circles and a gold centre', S)),
    ],
    together='We’ll get to know your parts with curiosity, at a pace that feels safe, and help them trust that you, your Self, can lead.',
    home=['Notice when you say “part of me…”', 'Ask one part: what are you trying to do for me?', 'Add to your parts map', 'Notice moments when you feel most like you'],
    extra=section('map', 'My parts map', 'Use your own words. This stays on this device.', writer('partsmap', MAP), IFS_CREDIT),
))

# ───────────────────────── IFS 2: Befriending a protector (the 6 F's)
S, A = '#E7EDF4', '#55739E'
SIXF = [('find', 'Find it', 'Where do you notice it, in or around your body?', 'e.g. a tight knot in my chest'),
        ('focus', 'Focus on it', 'Turn your attention inward, towards it.', ''),
        ('flesh', 'Flesh it out', 'Does it have a shape, colour, sound, words, an age?', 'e.g. grey, buzzy, says “hurry up”'),
        ('feel', 'How do I feel towards it?', 'Curious, open, kind? If not, ask the part that doesn’t like it to step back a little.', 'e.g. curious, a bit tender'),
        ('friend', 'Befriend it', 'What is its job? How long has it been doing it? How does it try to help?', 'e.g. it keeps me busy so I don’t feel lonely'),
        ('fear', 'Its fear', 'What is it afraid would happen if it stopped doing this job?', 'e.g. that I’d fall apart'),
        ('thanks', 'Thank it', 'Let it know you see how hard it works.', 'e.g. thank you for looking after me')]
PAGES.append(dict(
    slug='befriending-a-protector', group='parts', accent=A, soft=S, tags=['IFS', 'Emotions', 'Mindfulness'],
    title='Befriending a Protective Part', short='Six gentle steps to get to know a part that’s working hard for you.',
    tagline='Instead of fighting the worry, the critic or the urge, you can turn towards it with curiosity and find out what it’s trying to do. Parts soften when they feel understood.',
    time='10 to 15 minutes', best='A part that won’t let up: worry, self-criticism, people-pleasing, procrastination',
    hero=svg(person(100, 190, 0.86, None, 'reach', 'loving') + person(230, 190, 0.6, None, 'stop', 'anxious', flip=True) + heart(166, 70, 1.0, A),
             'A kind water drop reaching gently towards a smaller worried one', S),
    what='This practice, often called the 6 F’s, helps you get to know a protective part: one of the parts that works hard to keep you safe, like a worrier, a critic or a part that keeps you busy. Go slowly. Nothing needs to happen without the part’s permission. If something big or painful comes up, stop, ground yourself, and bring it to our session, where we can go deeper together safely.',
    when=['A part keeps showing up and you want to understand it', 'Your inner critic is loud', 'You notice a strong urge or habit', 'You’ve practised this with me and want to try at home'],
    steps=[
        dict(title='Find it', text='Choose a part to get to know, like a worry or a critical voice. Where do you notice it, in or around your body?',
             say='“Where do I notice this in my body?”',
             art=svg(person(110, 190, 0.9, None, 'heart', 'interested') + f'<circle cx="110" cy="176" r="9" fill="none" stroke="{A}" stroke-width="3" stroke-dasharray="4 3"/>' + t(234, 100, 'in my chest', 13, A, 800), 'A water drop noticing something in its chest', S)),
        dict(title='Focus on it', text='Turn your attention inward, towards the part. You might close your eyes or soften your gaze.',
             art=svg(person(110, 190, 0.9, None, 'heart', 'tranquil') + arrow(240, 100, 180, 140, A, 3) + t(250, 86, 'inward', 13, A, 800), 'A calm water drop turning its attention inward', S)),
        dict(title='Flesh it out', text='Get to know it. Does it have a shape, colour, sound or words? How old does it seem? See if it can sit a little apart from you, so you can see it.',
             art=svg(person(90, 190, 0.8, None, 'open', 'interested') + f'<ellipse cx="236" cy="104" rx="40" ry="32" fill="{C["grey"]}" opacity=".55"/>' + t(236, 108, 'buzzy, grey', 11, C['ink'], 800), 'A curious water drop looking at a grey, buzzy shape', S)),
        dict(title='How do you feel towards it?', text='This is the key question. If you feel curious, open or kind, that’s your Self. If you feel annoyed or scared of it, that’s another part. Thank that part and ask it to step back a little, then check again.',
             say='“How do I feel towards this part?”',
             art=svg(person(110, 190, 0.86, None, 'open', 'loving') + chips(240, 60, 40, ['curious? ✓', 'kind? ✓', 'annoyed? step back'], A, 11), 'A loving water drop checking curious, kind, or annoyed', S)),
        dict(title='Befriend it', text='Ask it about its job. How long has it been doing this? How does it try to help you? Listen until you can really feel its good intention.',
             say='“How are you trying to help me?”',
             art=svg(person(96, 190, 0.84, None, 'reach', 'loving') + person(220, 190, 0.66, None, 'open', 'content', flip=True) + heart(160, 70, 0.9, A), 'Two water drops making friends', S)),
        dict(title='Ask about its fear', text='Ask: what are you afraid would happen if you stopped doing this job? Listen. Then let it know its fear makes sense.',
             say='“It makes sense you’re afraid of that.”',
             art=svg(person(96, 190, 0.84, None, 'open', 'loving') + person(220, 190, 0.66, None, 'heart', 'anxious', flip=True) + cloud(226, 54, 130, 44, '#FFFFFF', None, 'If I stop…?', 12), 'A worried part asking what if I stop, with a caring drop listening', S)),
        dict(title='Thank it and come back', text='Thank the part for working so hard. Let it know you’ll come back. Then come back to the room: feel your feet, look around, notice the sounds.',
             art=svg(person(110, 190, 0.88, None, 'heart', 'tranquil') + chip(236, 70, 'thank you', '#FFFFFF', A, 14) + ground(192, A), 'A calm water drop saying thank you, standing on the ground', S)),
    ],
    together='We’ll practise these steps together first, so you know how it feels and how to pause. In session we can go further, at a pace your parts are okay with.',
    home=['Pick a small, everyday part to practise with', 'Ask “how do I feel towards it?”', 'Thank the part before you finish', 'Ground yourself afterwards'],
    extra=section('steps6', 'My notes from the 6 steps', 'Jot down what you notice. This stays on this device.', writer('sixf', SIXF), IFS_CREDIT) + SUPPORT.replace('{slug}', 'befriending-a-protector'),
))

# ───────────────────────── register
for p in PAGES:
    if any(s['slug'] == p['slug'] for s in SKILLS):
        continue
    TAGS[p['slug']] = p['tags']
    if p['group'] == 'feel':
        idx = max(i for i, s in enumerate(SKILLS) if s['group'] == 'feel') + 1
        SKILLS.insert(idx, p)
    else:
        SKILLS.append(p)
if 'IFS' not in TAG_ORDER:
    TAG_ORDER.insert(TAG_ORDER.index('DBT') + 1 if 'DBT' in TAG_ORDER else 2, 'IFS')
APPROACH.add('IFS')
