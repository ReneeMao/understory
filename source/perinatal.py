"""Perinatal pages: pregnancy and the first year after birth. Client-facing, plain language."""
from illus import *
from skills import G, add, TAGS, SKILLS, TAG_ORDER, APPROACH

G['peri'] = ('New parents', 'For pregnancy and the first year after birth')

SOFT = '#F3EBDD'


def baby(x, y, s=1.0, wrap='#F7E7B4'):
    """A small sleeping baby in a blanket, centred at (x, y)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="6" rx="26" ry="15" fill="{wrap}" stroke="{shade(wrap, .2)}" stroke-width="2"/>'
            f'<path d="M-24,4 Q-4,-4 20,10" stroke="{shade(wrap, .2)}" stroke-width="2" fill="none"/>'
            f'<circle cx="-14" cy="-4" r="11" fill="#F6D9C4" stroke="#D9A98A" stroke-width="2"/>'
            f'<path d="M-19,-4 Q-17,-2 -15,-4 M-12,-4 Q-10,-2 -8,-4" stroke="#6B4A3A" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="-20" cy="0" rx="2.5" ry="1.6" fill="#F2A7A0" opacity=".8"/>'
            f'<path d="M-16,-15 Q-12,-19 -10,-14" stroke="#6B4A3A" stroke-width="1.5" fill="none" stroke-linecap="round"/></g>')


def moon(x, y, r=16, fill='#F7E7B4'):
    return f'<path d="M{x},{y-r} A{r},{r} 0 1 0 {x+r*0.9},{y+r*0.5} A{r*0.8},{r*0.8} 0 1 1 {x},{y-r} Z" fill="{fill}"/>'


def stars(pts, fill='#FFFFFF'):
    return ''.join(f'<circle cx="{a}" cy="{b}" r="1.8" fill="{fill}" opacity=".8"/>' for a, b in pts)


def bottle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-9" y="-14" width="18" height="32" rx="6" fill="#FFFFFF" stroke="{C["sea"]}" stroke-width="2"/>'
            f'<rect x="-9" y="2" width="18" height="16" rx="5" fill="#F7F1E3"/><rect x="-6" y="-20" width="12" height="7" rx="2" fill="{C["sea"]}"/>'
            f'<path d="M-3,-20 Q0,-30 3,-20 Z" fill="#E9C9A8"/></g>')


def signal(x, y, color, label, sub):
    return (f'<rect x="{x-38}" y="{y-34}" width="76" height="92" rx="16" fill="#FFFFFF"/>'
            f'<circle cx="{x}" cy="{y}" r="18" fill="{color}"/>' + t(x, y + 36, label, 12, C['ink'], 800) + t(x, y + 50, sub, 10, C['grey'], 700))


def ring(cx, cy, r, color, dash='6 6'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="2.5" stroke-dasharray="{dash}"/>'


HELP = '''
  <section class="wrap helplines" aria-labelledby="help-h-{slug}">
    <div class="help-card">
      <div class="help-urgent">
        <h2 id="help-h-{slug}">If it’s an emergency</h2>
        <p>Call <a href="tel:911"><b>911</b></a> or go to the nearest emergency department if you or a new parent:</p>
        <ul>
          <li>is thinking about suicide and has a plan, or feels they might act on it</li>
          <li>is confused, seeing or hearing things others don’t, or saying things that don’t make sense</li>
          <li>has thoughts of harming the baby that feel true, right or hard to resist</li>
          <li>can’t look after themselves or the baby</li>
        </ul>
        <p class="help-note">Don’t leave them alone, or alone with the baby, until help arrives.</p>
      </div>
      <div class="help-lines">
        <h3>People you can talk to</h3>
        <ul>
          <li><b>National Maternal Mental Health Hotline</b><a href="tel:18338526262">Call or text 1-833-TLC-MAMA (1-833-852-6262)</a><span>Free, confidential, 24/7</span></li>
          <li><b>988 Suicide &amp; Crisis Lifeline</b><a href="tel:988">Call or text 988</a><span>For anyone in crisis, 24/7</span></li>
          <li><b>Postpartum Support International HelpLine</b><a href="tel:18009444773">1-800-944-4773</a><span>Support and local groups (postpartum.net). Not a crisis line.</span></li>
        </ul>
        <p class="help-note">You can also bring any of this to our next session, or contact me before then.</p>
      </div>
    </div>
  </section>'''


PSYCHOSIS = """
  <section class="wrap helplines" aria-labelledby="pp-h">
    <div class="pp-card">
      <p class="pp-eyebrow">Emergency</p>
      <h2 id="pp-h">Postpartum psychosis</h2>
      <p>Postpartum psychosis is a rare but serious illness that can start suddenly after having a baby. It is a medical emergency, and it is also very treatable.</p>
      <div class="pp-grid">
        <div>
          <h3>What to know</h3>
          <ul>
            <li><b>It’s rare.</b> It affects about 1 to 3 in every 1,000 births (0.89 to 2.6 per 1,000; VanderKruik 2017).</li>
            <li><b>It usually starts fast</b>, often within the first 2 weeks after birth, though it can start later (Osborne 2018).</li>
            <li><b>Bipolar disorder is the strongest risk factor.</b> A personal or family history of bipolar disorder or postpartum psychosis raises the risk, so tell your care team before the birth. Psychosis raises the risk of suicide and of harm to the baby, which is why it needs help straight away (ACOG CPG 4).</li>
            <li><b>It is very treatable.</b> When it’s spotted and treated, about 99% of people recover fully.</li>
          </ul>
        </div>
        <div>
          <h3>Signs to watch for</h3>
          <ul>
            <li>Not sleeping at all, or feeling no need to sleep</li>
            <li>Confusion, or seeming “there” one moment and not the next</li>
            <li>Mood swinging fast between very high and very low</li>
            <li>Feeling very suspicious or that others are against you</li>
            <li>Seeing or hearing things others don’t</li>
            <li>Saying things that seem strange or don’t make sense</li>
          </ul>
          <p class="pp-src">Signs from Osborne 2018.</p>
        </div>
      </div>
      <div class="pp-do">
        <h3>What to do</h3>
        <ol>
          <li><b>Call 911 or go to the nearest emergency department now.</b></li>
          <li>Don’t leave the person alone, or alone with the baby.</li>
          <li>Ask family or trusted people to come and help with the baby.</li>
          <li>Tell the hospital team the date of the birth and about any bipolar history.</li>
        </ol>
      </div>
    </div>
  </section>"""


def help_block(slug):
    return HELP.replace('{slug}', slug)


# ───────────────────────────── 1. Blues, depression or urgent
add(
    slug='baby-blues-or-more', group='peri', accent=C['clay'], soft=SOFT,
    title='Baby Blues, Depression or Something Urgent?', short='How to tell what you’re feeling, and when to wait, get help or call.',
    tagline='Lots of new parents feel very different from how they expected. Some of that is the normal “baby blues”. Some of it needs more care. This page helps you tell the difference.',
    time='5 minutes to read, then keep it handy', best='Tearfulness, low mood, worry or feeling “not yourself” in pregnancy or after birth',
    hero=svg(person(78, 178, 0.82, None, 'heart', 'insecure') + signal(190, 72, '#A9B486', 'wait', 'and rest') + signal(268, 72, '#EFAA70', 'get help', 'this week')
             + f'<rect x="150" y="146" width="156" height="40" rx="14" fill="#E38A82"/>' + t(228, 171, 'urgent: call now', 13, '#FFFFFF', 800),
             'A worried water drop next to three signs: wait and rest, get help this week, and urgent: call now', SOFT),
    what='There are three different things that can happen. The baby blues are very common and pass on their own. Depression and anxiety last longer and are very treatable with the right support. A few signs are an emergency. Knowing which is which helps you get the right care at the right time.',
    when=['You feel tearful, flat, on edge or overwhelmed', 'You’re not sure if what you feel is “normal”', 'Someone close to you seems not themselves after the birth', 'You want a plan in case things get harder'],
    steps=[
        dict(title='Baby blues: wait, rest and get support', text='The baby blues usually start a few days after birth. You might cry easily, feel moody or overwhelmed, but you can still get through your day. They usually pass within two weeks. Rest when you can, let people help, and check in with yourself again at two weeks.',
             say='“This is a lot. It makes sense I feel wobbly right now.”',
             art=svg(person(110, 184, 0.9, None, 'heart', 'tranquil') + calendar(190, 44, 100, 90, (1, 2), '#A9B486') + t(240, 160, 'check in at 2 weeks', 12, C['forest'], 800),
                     'A calm water drop next to a calendar marked at two weeks', SOFT)),
        dict(title='Longer or heavier: it may be depression', text='If low mood, emptiness, irritability or not enjoying things lasts more than two weeks, or makes it hard to get through the day, it may be depression. It can start in pregnancy or any time in the first year. Feelings like “I’m a bad parent” or feeling far away from the baby are common signs, not proof that you are failing.',
             say='“This has lasted more than two weeks. I deserve some help with it.”',
             art=svg(person(100, 184, 0.9, None, 'down', 'disappointed') + storm(220, 70, 0.8) + chip(226, 136, '2 weeks or more', C['white'], C['deep']) + chip(226, 162, 'hard to get through the day', C['white'], C['deep'], 10),
                     'A disappointed water drop under a grey cloud, with labels: two weeks or more, hard to get through the day', SOFT)),
        dict(title='Worry that won’t switch off', text='Sometimes anxiety comes first and sadness stays hidden. Constant worry about the baby, racing thoughts, panic, or not being able to rest even when you have the chance are all worth talking about. So are unwanted, frightening thoughts about the baby (see the Scary Thoughts page).',
             say='“My mind won’t let me rest. That’s something to bring to therapy.”',
             art=svg(person(110, 184, 0.9, None, 'down', 'anxious') + cloud(232, 60, 120, 40, C['white'], text='what if…', size=12) + cloud(236, 128, 130, 40, C['white'], text='is the baby okay?', size=11),
                     'An anxious water drop with worry clouds saying what if and is the baby okay', SOFT)),
        dict(title='Get help this week', text='If any of this sounds like you, you don’t have to wait until it gets worse. Tell me, your doctor, midwife or the baby’s doctor. Depression and anxiety around birth are common and very treatable. Therapy helps, and some people also choose medication with their prescriber.',
             say='“I haven’t felt like myself. Can we talk about it?”',
             art=svg(person(96, 184, 0.86, None, 'reach', 'insecure') + person(228, 184, 0.86, None, 'open', 'loving') + heart(162, 70, 1.2, C['clay']),
                     'One water drop reaching out to another who welcomes them, with a heart between', SOFT)),
        dict(title='Know the urgent signs', text='Call 911 or go to an emergency department right away if someone has a suicide plan or intent, has thoughts of harming the baby that feel true or hard to resist, or can’t care for themselves or the baby. Do the same for signs of postpartum psychosis: not sleeping or feeling no need to sleep, confusion, fast mood swings, strong suspicion, or seeing or hearing things others don’t. It is rare, it can come on fast, often in the first two weeks, and it is very treatable (see the Postpartum psychosis box above). Don’t leave the person alone. If there are suicidal thoughts without a plan, call or text 988 and contact your care team the same day.',
             say='“This is urgent. I’m calling now, and I’ll stay with you.”',
             art=svg(phone(92, 110, 1.3, '#F5B8B0') + t(92, 116, '911', 16, '#5A1C18', 900) + person(214, 184, 0.86, None, 'hold', 'guilty')
                     + person(266, 184, 0.7, None, 'reach', 'loving'),
                     'A phone showing 911, and a water drop staying close beside another', SOFT)),
        dict(title='Write your plan now', text='While you feel steady, write down who you would call at each level, and keep it on the fridge or in your phone. Include someone who can stay with you and help with the baby.',
             say='“If it’s the blues I rest. If it lasts, I call my therapist. If it’s urgent, I call 911.”',
             art=svg(card(70, 34, 180, 132, '#FFFFFF') + t(160, 58, 'My plan', 14, C['ink'], 800)
                     + f'<circle cx="94" cy="84" r="7" fill="#A9B486"/><circle cx="94" cy="112" r="7" fill="#EFAA70"/><circle cx="94" cy="140" r="7" fill="#E38A82"/>'
                     + lines(110, 84, 120, 3, 28, '#E6E1D6', 6),
                     'A written plan with green, orange and red rows', SOFT)),
    ],
    together='We’ll go through the three levels together and fill in your own plan: who you’ll call, who can stay with you, and what helps on hard days. We can also look at whether anything you’re feeling now needs more support.',
    home=['Keep your plan somewhere easy to find, and share it with someone you trust', 'Check in with yourself every week or two: mood, sleep, worry, enjoyment', 'Save the help-line numbers in your phone', 'If you’re unsure which level you’re at, reach out anyway'],
    extra=PSYCHOSIS + help_block('baby-blues-or-more'),
)

# ───────────────────────────── 2. Scary thoughts
add(
    slug='scary-thoughts', group='peri', accent=C['plum'], soft='#ECE5F3',
    title='When Scary Thoughts Show Up', short='Unwanted thoughts about the baby are common. Here’s how to handle them.',
    tagline='Many new parents get sudden, frightening thoughts or pictures of something bad happening to their baby. They feel awful, but having one doesn’t mean you want it or will act on it.',
    time='2 to 5 minutes, whenever a thought shows up', best='Unwanted images or thoughts of harm, checking, avoiding, needing reassurance',
    hero=svg(person(110, 184, 0.92, None, 'heart', 'anxious') + cloud(236, 64, 130, 46, '#E3D3F5', text='what if I…', size=13)
             + baby(236, 158, 1.1), 'A worried water drop with a scary thought cloud, next to a sleeping baby', '#ECE5F3'),
    what='These thoughts are often called intrusive thoughts. They pop up uninvited, feel “not like me”, and upset you because you love your baby. Around half of new parents have them. Fighting or pushing them away tends to make them louder. This practice helps you notice them, unhook, and come back to your baby and your life. It builds on the Unhooking page.',
    when=['A frightening picture or thought flashes into your mind', 'You avoid things like bathing the baby or being near knives', 'You keep checking or asking others if everything is okay', 'You feel ashamed and haven’t told anyone'],
    steps=[
        dict(title='Notice it’s a thought', text='When a scary thought or picture shows up, pause. Notice it is something your mind is producing, not something you are doing or choosing.',
             say='“There’s a scary thought.”',
             art=svg(person(110, 184, 0.9, None, 'down', 'insecure') + cloud(234, 80, 130, 46, '#E3D3F5', text='scary thought', size=12) + arrow(160, 104, 184, 92, C['plum'], 3),
                     'A water drop noticing a thought cloud', '#ECE5F3')),
        dict(title='Name it kindly', text='Put a little distance between you and the thought by naming it. The thought doesn’t have to disappear. You’re just seeing it for what it is.',
             say='“I’m having the thought that I might hurt my baby. That’s a scary-thought, not a plan.”',
             art=svg(card(36, 62, 248, 52, '#FFFFFF', 18) + t(160, 94, 'I’m having the thought that…', 15, C['plum'], 800) + chip(160, 150, 'a thought, not a plan', '#E3D3F5', '#3A2766', 12),
                     'A label reading: I’m having the thought that… and a chip: a thought, not a plan', '#ECE5F3')),
        dict(title='Remember it’s common', text='These thoughts show up because you care so much about keeping your baby safe. Your mind is over-doing its job of spotting danger. They are very common, and they don’t say anything about who you are.',
             say='“My mind is trying to protect my baby, in a very loud way.”',
             art=svg(person(84, 184, 0.62, None, 'down', 'insecure') + person(160, 184, 0.62, None, 'down', 'anxious') + person(236, 184, 0.62, None, 'down', 'insecure')
                     + t(160, 50, 'you are not the only one', 15, C['plum'], 800),
                     'Three water drops side by side under the words: you are not the only one', '#ECE5F3')),
        dict(title='Let the urge to check pass', text='You might feel a strong pull to check, avoid or ask for reassurance. Notice the urge, breathe, and see if you can let it rise and fall without obeying it. A little at a time is fine. This is something we can practise together.',
             say='“I notice the urge to check again. I can let it be there.”',
             art=svg(wave_chart(40, 170, 240, 120, C['plum'], 0.62, True, '#E3D3F5'), 'A wave showing an urge rising, peaking and falling', '#ECE5F3')),
        dict(title='Come back to now', text='Drop anchor: push your feet into the floor, notice your body, look around. Then bring your attention back to what you’re doing with your baby, and to the kind of parent you want to be.',
             say='“Feet on the floor. I’m here, holding my baby.”',
             art=svg(person(116, 184, 0.92, None, 'hold', 'tranquil') + baby(116, 172, 0.8) + anchor(236, 98, 1.1, C['plum']),
                     'A calm water drop holding a baby, with an anchor beside them', '#ECE5F3')),
        dict(title='Tell someone safe', text='Shame keeps these thoughts secret, and secrecy makes them heavier. Bring them to therapy. Talking about them is safe and is part of getting better. Get urgent help instead if a thought feels true or right, if you feel you might act on it, or if you feel confused or very unlike yourself (see the box above).',
             say='“I’ve been having thoughts that scare me. Can I tell you about them?”',
             art=svg(person(100, 184, 0.86, None, 'heart', 'ashamed') + person(220, 184, 0.86, None, 'open', 'loving') + cloud(160, 50, 120, 36, C['white'], text='I can tell you', size=12),
                     'One water drop sharing something with another who listens warmly', '#ECE5F3')),
    ],
    together='We’ll talk about the thoughts that show up for you, without judgement, and practise noticing and naming them. If checking or avoiding has crept in, we can plan small, gentle steps to take your life back from them.',
    home=['Name the thought each time: “I’m having the thought that…”', 'Notice the urge to check or avoid, and let it pass when you can', 'Drop anchor and come back to what you’re doing', 'Bring any thought that worries you to our next session'],
    extra=help_block('scary-thoughts'),
)

# ───────────────────────────── 3. Sleep plan
add(
    slug='sleep-plan', group='peri', accent=C['sea'], soft='#E1EDF2',
    title='A Night-Time Sleep Plan', short='Protect one longer stretch of sleep each night.',
    tagline='Sleep loss makes everything harder, including mood. A simple plan, shared with the people around you, can protect at least one longer stretch of sleep.',
    time='15 minutes to plan, then each night', best='Exhaustion, low mood, anxiety, broken nights with a new baby',
    hero=svg(f'<rect width="320" height="200" rx="18" fill="#3C5E78"/>' + moon(262, 48, 20) + stars([(40, 30), (90, 50), (150, 24), (200, 44), (300, 90)])
             + f'<rect x="40" y="128" width="150" height="40" rx="12" fill="#E1EDF2"/><rect x="40" y="114" width="44" height="22" rx="10" fill="#FFFFFF"/>'
             + person(128, 148, 0.5, None, 'down', 'tranquil') + person(250, 184, 0.78, None, 'hold', 'loving') + baby(250, 172, 0.62),
             'Night sky. One water drop sleeps while another holds the baby', '#3C5E78'),
    what='The goal is one protected stretch of sleep for the person who is struggling most, ideally four to five hours in a row. Someone else covers the baby during that time. It works best when it is written down and agreed in advance, not negotiated at 3 am.',
    when=['You’re running on broken sleep', 'You can’t sleep even when the baby sleeps', 'Your mood drops when you’re exhausted', 'You and your partner or helpers argue about nights'],
    steps=[
        dict(title='Pick your protected stretch', text='Choose a block of time for your longest sleep, for example 10 pm to 3 am. Try to keep it the same each night.',
             art=svg(clock(110, 100, 52, slice_=(300, 450, C['sky'])) + t(110, 176, '10 pm to 3 am', 13, C['deep'], 800) + moon(232, 80, 26) + t(232, 140, 'my stretch', 13, C['deep'], 800),
                     'A clock with a slice from 10 pm to 3 am, next to a moon', '#E1EDF2')),
        dict(title='Decide who covers the baby', text='Ask a partner, family member or friend to cover feeds and settling during your stretch. If it fits your feeding plan, they can give expressed milk or formula so you don’t need to wake.',
             say='“Could you take the 1 am feed so I get one longer sleep?”',
             art=svg(person(104, 184, 0.86, None, 'reach', 'loving') + person(222, 184, 0.86, None, 'hold', 'content') + baby(222, 172, 0.7) + bottle(162, 72, 1.1),
                     'One water drop handing over the night feed to another, with a bottle between them', '#E1EDF2')),
        dict(title='Make the handover easy', text='Get things ready before you go to bed: bottles or milk, nappies, a dim light. Sleep somewhere you won’t hear every sound, with earplugs or white noise if that helps.',
             art=svg(bottle(70, 100) + f'<rect x="110" y="82" width="46" height="40" rx="8" fill="#FFFFFF"/>' + t(133, 108, 'nappies', 9, C['deep'], 800)
                     + headphones(212, 96, 1.0, C['sea']) + f'<circle cx="272" cy="96" r="18" fill="#F7E7B4"/>'
                     + t(70, 150, 'milk', 11, C['deep'], 800) + t(212, 150, 'earplugs', 11, C['deep'], 800) + t(272, 150, 'dim light', 11, C['deep'], 800),
                     'Bottles, nappies, earplugs and a dim light set out for the night', '#E1EDF2')),
        dict(title='Add daytime top-ups', text='Rest when someone else can watch the baby, even if you don’t fall asleep. Lying down with your eyes closed still helps.',
             art=svg(f'<circle cx="250" cy="52" r="24" fill="#F7E7B4"/><rect x="50" y="128" width="170" height="40" rx="12" fill="#FFFFFF"/><rect x="50" y="114" width="44" height="22" rx="10" fill="#F3EBDD"/>'
                     + person(140, 150, 0.5, None, 'down', 'tranquil') + t(140, 70, 'a daytime rest', 14, C['deep'], 800),
                     'A water drop resting on a sofa in the daytime', '#E1EDF2')),
        dict(title='Write it down and review weekly', text='Put the plan on the fridge. Each week, ask: is it working? Does anyone need more rest? Babies change fast, so plans change too.',
             art=svg(card(70, 34, 180, 132, '#FFFFFF') + t(160, 58, 'Our night plan', 14, C['ink'], 800) + lines(92, 84, 136, 3, 26, '#DCE8F0', 6) + check(232, 146, 1, C['sea']),
                     'A night plan written on a card, with a tick', '#E1EDF2')),
        dict(title='Watch for warning signs', text='Tell me or your doctor if you can’t sleep even when you have the chance, or if you have gone a night or more without sleep and don’t feel tired. For some people, especially with a history of bipolar disorder, severe sleep loss can trigger a serious mood change and needs urgent attention.',
             say='“I couldn’t sleep even when the baby slept. I need to tell someone.”',
             art=svg(person(110, 184, 0.9, None, 'down', 'guilty') + moon(232, 64, 24) + chip(226, 126, 'awake even with the chance', C['white'], C['deep'], 10),
                     'A worried water drop awake under the moon', '#E1EDF2')),
    ],
    together='We’ll map out your nights, work out who can help and when, and write a plan you can share. If talking to your partner or family about it feels hard, we can practise what to say.',
    home=['Agree the plan with your helpers before bedtime', 'Protect your stretch: hand over the baby monitor too', 'Rest in the day when someone else is on duty', 'Review the plan once a week'],
    extra=help_block('sleep-plan'),
)

# ───────────────────────────── 4. Support map
add(
    slug='support-map', group='peri', accent=C['moss'], soft='#E6EEDD',
    title='My Support Map', short='See who and what can help, and ask for one thing this week.',
    tagline='Feeling alone is one of the strongest things that makes new parenthood harder. A support map helps you see who is around you and what each person could do.',
    time='15 to 20 minutes', best='Feeling isolated, doing everything alone, not knowing who to ask',
    hero=svg(ring(160, 104, 82, '#A9B486') + ring(160, 104, 52, '#A9B486') + person(160, 136, 0.5, None, 'heart', 'content')
             + person(92, 60, 0.36, None, 'wave', 'joyful') + person(236, 66, 0.36, None, 'wave', 'loving') + person(84, 176, 0.36, None, 'open', 'joyful') + person(244, 182, 0.36, None, 'open', 'content'),
             'A water drop in the middle of circles, surrounded by friendly drops', '#E6EEDD'),
    what='Most people have more support available than they realise, but asking is hard when you’re tired. The map has three rings: the people closest to you, other parents who understand, and practical and professional help.',
    when=['You feel like you’re doing it all on your own', 'You don’t know what to ask for', 'You feel you should be able to cope alone', 'Money, housing or childcare are adding stress'],
    steps=[
        dict(title='Put yourself in the middle', text='Draw a small circle with you in it. If you have a partner, you can do this together, as they need support too.',
             art=svg(ring(160, 100, 40, C['moss'], '0') + person(160, 128, 0.46, None, 'heart', 'content') + t(160, 172, 'me', 14, C['forest'], 800), 'A water drop inside a small circle labelled me', '#E6EEDD')),
        dict(title='Add your inner circle', text='Partner, family, close friends. Next to each name, write one thing they could realistically do: a meal, a night feed, a walk, a listening ear.',
             say='“Mum could do Tuesday afternoons. Sam could bring dinner.”',
             art=svg(ring(160, 100, 40, C['moss'], '0') + ring(160, 100, 72, '#A9B486') + person(160, 128, 0.42, None, 'heart', 'content')
                     + chip(64, 46, 'a meal', C['white'], C['forest']) + chip(258, 46, 'a night feed', C['white'], C['forest']) + chip(60, 160, 'a walk', C['white'], C['forest']) + chip(262, 160, 'listening', C['white'], C['forest']),
                     'An inner circle around the drop with labels: a meal, a night feed, a walk, listening', '#E6EEDD')),
        dict(title='Find other parents', text='Peer support from people who have been there really helps. Look for a local or online new-parent group, or a Postpartum Support International group (postpartum.net).',
             art=svg(person(70, 180, 0.6, None, 'open', 'joyful') + person(130, 180, 0.6, None, 'down', 'content') + person(190, 180, 0.6, None, 'heart', 'loving') + person(250, 180, 0.6, None, 'wave', 'joyful')
                     + t(160, 50, 'people who get it', 15, C['forest'], 800), 'A group of water drops together under the words: people who get it', '#E6EEDD')),
        dict(title='Add practical help', text='Think about what would take pressure off: food support such as WIC, benefits, housing help, childcare, health insurance or transport. If you don’t know where to start, we can look together.',
             art=svg(''.join(chip(80 + (i % 2) * 160, 60 + (i // 2) * 42, w, C['white'], C['forest'], 12) for i, w in enumerate(['food support', 'benefits', 'housing', 'childcare', 'insurance', 'transport']))
                     , 'Labels for practical help: food support, benefits, housing, childcare, insurance, transport', '#E6EEDD')),
        dict(title='Add your care team', text='Your therapist, doctor, midwife or nurse, the baby’s doctor, and the help lines below. Write their numbers on the map.',
             art=svg(phone(96, 100, 1.2, '#DCE8D5') + heart(176, 100, 1.2, C['clay']) + person(250, 180, 0.7, None, 'open', 'loving'),
                     'A phone, a heart and a welcoming water drop', '#E6EEDD')),
        dict(title='Ask for one thing this week', text='Choose one person and one small, specific ask. Specific asks are easier to say yes to. If home doesn’t feel safe, tell me or a help line. Your safety comes first.',
             say='“Could you come over on Thursday so I can have a nap?”',
             art=svg(person(100, 184, 0.86, None, 'reach', 'insecure') + person(226, 184, 0.86, None, 'open', 'joyful') + cloud(166, 52, 140, 40, C['white'], text='Thursday nap?', size=12),
                     'One water drop asking another for help, and the other saying yes happily', '#E6EEDD')),
    ],
    together='We’ll draw your map together, notice where the gaps are, and choose one ask for this week. If asking feels hard, we’ll practise the words.',
    home=['Keep your map somewhere you’ll see it', 'Make one specific ask each week', 'Try one parent group, even once', 'Add new people and services as you find them'],
    extra=help_block('support-map'),
)

# ───────────────────────────── 5. Feeding
add(
    slug='feeding-your-way', group='peri', accent=C['sun'], soft='#FBF1D9',
    title='Feeding on Your Own Terms', short='Make room for big feelings when feeding doesn’t go as planned.',
    tagline='Feeding can bring up a lot: pressure, pain, grief, guilt or relief. A fed baby and a parent who is coping both matter.',
    time='5 to 10 minutes', best='Guilt or grief about feeding, pressure from others, changing your plan',
    hero=svg(person(120, 184, 0.92, None, 'hold', 'loving') + baby(120, 174, 0.76) + heart(236, 70, 1.3, C['clay']) + bottle(240, 140, 1.0),
             'A loving water drop holding a baby, with a heart and a bottle', '#FBF1D9'),
    what='Everyone has their own feeding plan: breast or chest feeding, pumping, formula, or a mix. Plans often change. When they do, it’s normal to feel grief or guilt. This page helps you make room for those feelings and choose what works for you and your baby.',
    when=['Feeding hasn’t gone the way you hoped', 'You feel guilty about using formula or stopping', 'Other people’s opinions are getting to you', 'Feeding is painful or exhausting'],
    steps=[
        dict(title='Remember what matters', text='Ask yourself what you care about most underneath the plan. Usually it’s a fed, growing baby and a parent who can cope and connect.',
             say='“What matters is that my baby is fed and I’m okay too.”',
             art=svg(compass(110, 100, 44) + heart(220, 100, 1.5, C['clay']) + t(220, 164, 'fed baby, okay parent', 12, C['forest'], 800), 'A compass and a heart labelled fed baby, okay parent', '#FBF1D9')),
        dict(title='Name the feelings', text='Notice what’s here: grief, guilt, anger, disappointment, relief. More than one can be true at once. You don’t need to argue with them.',
             say='“I’m feeling grief and some relief. Both are okay.”',
             art=svg(person(110, 184, 0.86, None, 'down', 'disappointed') + chip(232, 70, 'grief', '#C9DDF4', '#1E3A63') + chip(232, 104, 'guilt', '#E3D3F5', '#3A2766') + chip(232, 138, 'relief', '#F3EBC2', '#3F4A28'),
                     'A water drop with feeling labels: grief, guilt, relief', '#FBF1D9')),
        dict(title='Unhook from “good parent” stories', text='Your mind may say things like “a good mother would keep going”. Notice it as a story, not a fact. Thank your mind and come back to what matters.',
             say='“I’m having the thought that I’ve failed. Thanks, mind.”',
             art=svg(hook(110, 40, 1.1, C['plum']) + cloud(110, 128, 150, 44, '#E3D3F5', text='“I’ve failed”', size=13) + person(250, 184, 0.7, None, 'down', 'content'),
                     'A hook holding the thought “I’ve failed”, and a calm water drop stepping away', '#FBF1D9')),
        dict(title='Get practical support', text='If feeding is painful or hard, a lactation consultant, feeding specialist, midwife or the baby’s doctor can help. Getting help is not giving up.',
             art=svg(person(100, 184, 0.86, None, 'reach', 'insecure') + person(222, 184, 0.86, None, 'point', 'interested') + chip(160, 50, 'feeding support', C['white'], C['deep']),
                     'A water drop getting help from a feeding supporter', '#FBF1D9')),
        dict(title='Choose your plan, and change it if you need to', text='Pick what works for you now: keep going, mix feeds, pump, or move to formula. You can revisit it. If you’re taking medication, check feeding questions with your prescriber rather than stopping on your own.',
             art=svg(chip(70, 70, 'keep going', C['white'], C['forest']) + chip(170, 70, 'mix feeds', C['white'], C['forest']) + chip(260, 70, 'pump', C['white'], C['forest']) + chip(120, 112, 'formula', C['white'], C['forest']) + chip(220, 112, 'revisit later', C['white'], C['forest'])
                     + bottle(160, 160, 0.9), 'Several feeding options as labels: keep going, mix feeds, pump, formula, revisit later', '#FBF1D9')),
        dict(title='Be kind to yourself', text='Put a hand on your heart and talk to yourself the way you would talk to a friend in the same spot.',
             say='“This is hard, and I’m doing my best for both of us.”',
             art=svg(person(160, 186, 1.0, None, 'heart', 'tranquil') + heart(236, 58, 0.7, '#F2A7A0') + heart(258, 84, 0.45, '#F2A7A0'), 'A water drop with hands over its heart', '#FBF1D9')),
    ],
    together='We’ll talk about what you hoped for, what has happened, and the feelings around it. Then we’ll look at what matters most to you and what plan fits right now.',
    home=['Notice “good parent” stories and name them as thoughts', 'Use a kind phrase when guilt shows up', 'Ask for feeding support early if it hurts or isn’t working', 'Remember plans can change'],
    extra=help_block('feeding-your-way'),
)

# ───────────────────────────── 6. Whole first year
add(
    slug='whole-first-year', group='peri', accent=C['deep'], soft='#E3ECEF',
    title='It’s the Whole First Year', short='Feelings can start before, during or long after birth, for parents and partners.',
    tagline='It isn’t only about the first few weeks. Mood and anxiety changes can start before pregnancy, during it, or months after the birth, and partners can struggle too.',
    time='5 minutes, once a month', best='Checking in on yourself and your family across pregnancy and the first year',
    hero=svg(f'<path d="M30,150 Q160,90 290,150" stroke="{C["deep"]}" stroke-width="4" fill="none" stroke-dasharray="2 10" stroke-linecap="round"/>'
             + person(52, 150, 0.36, None, 'down', 'content') + person(128, 116, 0.42, None, 'heart', 'loving') + person(200, 112, 0.42, None, 'hold', 'tranquil') + baby(200, 106, 0.34) + person(272, 150, 0.36, None, 'wave', 'joyful')
             + t(52, 176, 'before', 11, C['deep'], 800) + t(128, 176, 'pregnancy', 11, C['deep'], 800) + t(200, 176, 'birth', 11, C['deep'], 800) + t(272, 176, 'first year', 11, C['deep'], 800),
             'A path of water drops from before pregnancy, through pregnancy and birth, to the first year', '#E3ECEF'),
    what='Many people expect to feel low only in the first few weeks after birth. In reality, difficult feelings can show up at any point: before pregnancy, during it, or later in the first year, even after months of feeling fine. Partners can become depressed or anxious too. Regular check-ins help catch changes early.',
    when=['You’re planning a pregnancy and have struggled with mood before', 'You’re pregnant and not feeling like yourself', 'Your baby is months old and things have got harder', 'Your partner seems low, irritable or withdrawn'],
    steps=[
        dict(title='Before pregnancy: plan ahead', text='If you’ve had depression, anxiety or other mental health difficulties before, talk with your therapist and prescriber while planning a pregnancy. If you take medication, don’t stop suddenly when you find out you’re pregnant. Check with your prescriber first.',
             art=svg(person(110, 184, 0.86, None, 'point', 'interested') + calendar(186, 46, 104, 92, (0, 1), C['deep']) + t(238, 162, 'plan ahead', 13, C['deep'], 800),
                     'A water drop pointing to a calendar labelled plan ahead', '#E3ECEF')),
        dict(title='During pregnancy: notice early', text='Many difficult times start during pregnancy. Low mood or high anxiety in pregnancy is worth talking about straight away. It’s one of the best chances to get support in place before the baby arrives.',
             say='“I’m pregnant and I don’t feel like myself. Let’s talk about it now.”',
             art=svg(person(110, 184, 0.9, None, 'heart', 'anxious') + cloud(232, 76, 130, 44, C['white'], text='not like myself', size=12),
                     'An anxious water drop with a thought: not like myself', '#E3ECEF')),
        dict(title='After birth: all year long', text='Changes can come in the first days, or many months later. Feeling fine at two months doesn’t mean you’ll feel the same at nine. Keep checking in for the whole first year.',
             art=svg(''.join(f'<circle cx="{40+i*22}" cy="100" r="8" fill="{C["deep"] if i in (0, 2, 5, 8, 11) else "#C6D7DE"}"/>' for i in range(12))
                     + t(160, 140, 'check in every month', 14, C['deep'], 800) + t(40, 74, '1', 11, C['deep'], 800) + t(282, 74, '12', 11, C['deep'], 800),
                     'Twelve dots for the twelve months of the first year, with some highlighted for check-ins', '#E3ECEF')),
        dict(title='Partners struggle too', text='Partners, including dads and non-birthing parents, can become depressed or anxious too, often a few months in. They may show it as irritability, working all the time or pulling away. They deserve support as well.',
             say='“You’ve seemed stressed lately. How are you really doing?”',
             art=svg(person(110, 184, 0.86, None, 'down', 'lonely') + person(222, 184, 0.86, None, 'reach', 'loving') + baby(166, 160, 0.5),
                     'One water drop reaching out to a partner who looks low', '#E3ECEF')),
        dict(title='Do a monthly check-in', text='Once a month, ask yourself, and your partner: How is my sleep? My mood? My worry? Am I enjoying anything? Do I have support? Notice anything that has changed.',
             art=svg(card(70, 30, 180, 140, '#FFFFFF') + t(160, 54, 'Monthly check-in', 14, C['ink'], 800)
                     + ''.join(t(118, 82 + i * 20, w, 11, C['deep'], 700, 'start') + f'<rect x="96" y="{73+i*20}" width="12" height="12" rx="3" fill="none" stroke="{C["deep"]}" stroke-width="1.6"/>' for i, w in enumerate(['sleep', 'mood', 'worry', 'enjoyment', 'support'])),
                     'A monthly check-in card with boxes for sleep, mood, worry, enjoyment and support', '#E3ECEF')),
        dict(title='Act on what you notice', text='If something has changed and stayed changed for two weeks or more, bring it to therapy or your doctor. Use the Baby Blues page to decide how urgent it is.',
             art=svg(person(120, 184, 0.9, None, 'reach', 'content') + heart(232, 100, 1.4, C['clay']), 'A water drop reaching toward a heart', '#E3ECEF')),
    ],
    together='We’ll set up a simple check-in that suits you, and think about who else in your family might need support. If you’re planning a pregnancy, we can make a plan together with your other care providers.',
    home=['Put a monthly reminder in your phone for your check-in', 'Ask your partner how they’re really doing', 'Keep going with support even when you feel better', 'Reach out early if something changes'],
    extra=help_block('whole-first-year'),
)

for _slug, _tags in {
    'baby-blues-or-more': ['Perinatal', 'Emotions'],
    'scary-thoughts': ['Perinatal', 'Thoughts'],
    'sleep-plan': ['Perinatal', 'Body'],
    'support-map': ['Perinatal', 'Relationships'],
    'feeding-your-way': ['Perinatal', 'Emotions', 'Values'],
    'whole-first-year': ['Perinatal', 'Relationships'],
}.items():
    TAGS[_slug] = _tags

for _s in SKILLS:
    if _s['group'] == 'peri':
        _s['tags'] = TAGS[_s['slug']]
if 'Perinatal' not in TAG_ORDER:
    TAG_ORDER.insert(2, 'Perinatal')
APPROACH.add('Perinatal')
