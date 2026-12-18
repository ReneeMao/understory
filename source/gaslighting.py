"""Gaslighting warning signs page, from the Therapist Aid worksheet, rewritten in plain words."""
from illus import *
from skills import SKILLS, TAGS

SOFT = '#EDE6F3'
ACC = '#8C6BB0'

SIGNS = [
    ('Denial', 'They say something didn’t happen, or didn’t happen the way you remember.', ['“That never happened.”', '“You’re remembering it wrong, as usual.”']),
    ('Changing the subject', 'They cut you off or steer the talk somewhere else when you raise a concern.', ['“Anyway, what do you want for dinner?”', '“Let’s not ruin the evening.”']),
    ('Ignoring or avoiding', 'They won’t engage with you or your worry at all.', ['Putting headphones on while you talk.', 'Walking out and not coming back for hours.']),
    ('Minimising', 'They make something serious sound small, or make you sound dramatic.', ['“You’re overreacting.”', '“It was just a joke. Relax.”']),
    ('Projection', 'They accuse you of the very thing they are doing.', ['“You’re the one being secretive.”', '“I think you’re the one lying.”']),
    ('Put-downs', 'They insult you until you start to doubt yourself.', ['“You have no idea what you’re talking about.”', '“You sound crazy right now.”']),
    ('Sabotage', 'They quietly make things go wrong so you look unreliable or can’t cope.', ['Hiding your keys, then saying you lost them.', '“Forgetting” to pass on an important message.']),
    ('Threats', 'They warn of something bad if you don’t accept their version.', ['“If you keep this up, I’m leaving.”', '“No one will believe you anyway.”']),
]


cards = ''.join(
    f'<li><label class="gs-card"><input type="checkbox" data-g="{i}"><span class="gs-body"><b>{n}</b><span>{d}</span>'
    f'<span class="gs-ex">{"".join(f"<q>{e}</q>" if e.startswith("“") else f"<i>{e}</i>" for e in ex)}</span></span>'
    f'<span class="gs-tick" aria-hidden="true">I’ve noticed this</span></label></li>'
    for i, (n, d, ex) in enumerate(SIGNS))

extra = f'''
  <section class="wrap gas-sec" id="signs" aria-labelledby="gas-h">
    <div class="section-head">
      <h2 id="gas-h">Warning signs check</h2>
      <p class="muted">Read each sign and tick the ones you’ve noticed, in any relationship. This is just for you: nothing is saved, and it clears when you close the page.</p>
    </div>
    <div class="gas card-soft" data-gas>
      <ul class="gs-list">{cards}</ul>
      <div class="gs-side">
        <h3>What you’ve noticed</h3>
        <p class="gs-count"><b>0</b> of {len(SIGNS)} signs</p>
        <p class="gs-msg" aria-live="polite"></p>
        <button type="button" class="btn btn-ghost" data-gas-clear>Clear</button>
      </div>
    </div>
    <p class="love-credit">Signs adapted from the “Gaslighting Warning Signs” worksheet (Therapist Aid, 2022). Examples written for this site.</p>
  </section>
  <section class="wrap helplines" aria-labelledby="help-h-gas">
    <div class="help-card">
      <div class="help-urgent">
        <h2 id="help-h-gas">If you don’t feel safe</h2>
        <p>Call <a href="tel:911"><b>911</b></a> if you are in danger right now, or if someone is threatening to hurt you, your children or themselves.</p>
        <p class="help-note">If someone checks your phone or computer, use a device they can’t see, and clear this page from your browser history.</p>
      </div>
      <div class="help-lines">
        <h3>People you can talk to</h3>
        <ul>
          <li><b>National Domestic Violence Hotline</b><a href="tel:18007997233">Call 1-800-799-7233</a><span>Or text START to 88788. Free, confidential, 24/7.</span></li>
          <li><b>988 Suicide &amp; Crisis Lifeline</b><a href="tel:988">Call or text 988</a><span>If you feel hopeless or overwhelmed, 24/7</span></li>
        </ul>
        <p class="help-note">You can also bring any of this to our next session, or contact me before then.</p>
      </div>
    </div>
  </section>'''

entry = dict(
    slug='gaslighting-warning-signs', group='rel', accent=ACC, soft=SOFT,
    title='Gaslighting Warning Signs', short='Spot the patterns that make you doubt your own memory and judgement.',
    tagline='Gaslighting is a kind of manipulation that makes you question what you saw, heard or felt. Knowing the signs helps you trust yourself again.',
    time='10 minutes to read, then whenever you need it', best='Second-guessing yourself, feeling confused or “too sensitive” around someone',
    hero=svg(person(92, 184, 0.86, None, 'heart', 'confused')
             + cloud(212, 62, 150, 52, '#FFFFFF', None, 'That never\nhappened.', 13, C['ink'])
             + cloud(222, 138, 130, 44, '#FFFFFF', None, 'You’re too\nsensitive.', 12, ACC),
             'A confused water drop with two speech clouds: That never happened, and You’re too sensitive', SOFT),
    what='Everyone remembers things differently sometimes, and everyone gets defensive now and then. Gaslighting is different: it’s a repeated pattern that leaves you doubting your memory, your feelings or even your sanity, often so the other person can stay in control. It can happen with a partner, a family member, a friend or someone at work. If it’s happening, it isn’t your fault, and you aren’t “going crazy”.',
    when=['You often leave conversations feeling confused or doubting yourself', 'You find yourself apologising a lot without knowing why', 'You check your memory with others, or keep notes, because you’re not sure what’s real', 'Someone close to you seems to be in this pattern'],
    steps=[
        dict(title='Know what it is', text='Gaslighting works by making you doubt yourself, slowly, over time. One argument doesn’t make it gaslighting. Look for a pattern: does this keep happening, and do you usually end up feeling like the one who is wrong?',
             art=svg(person(100, 184, 0.86, None, 'heart', 'confused') + cloud(220, 80, 150, 60, '#FFFFFF', (130, 110), 'Did I get it\nwrong again?', 13),
                     'A confused water drop wondering, did I get it wrong again?', SOFT)),
        dict(title='Signs that deny or dodge', text='Denial: “That never happened.” Changing the subject: your concern gets pushed aside before it’s heard. Ignoring or avoiding: they won’t talk about it at all, or they leave.',
             art=svg(chip(240, 56, 'Denial', '#FFFFFF', ACC, 12) + chip(240, 96, 'Changing the subject', '#FFFFFF', ACC, 11) + chip(240, 136, 'Ignoring', '#FFFFFF', ACC, 12)
                     + person(70, 186, 0.62, None, 'open', 'insecure') + person(148, 186, 0.6, None, 'down', 'contemptuous', flip=True),
                     'Labels: denial, changing the subject, ignoring, above an unsure drop and a drop turning away', SOFT)),
        dict(title='Signs that shrink or flip', text='Minimising: what hurt you is called “nothing” or a joke. Projection: they accuse you of the very thing they’re doing, so the focus moves onto you.',
             art=svg(person(90, 184, 0.8, None, 'heart', 'ashamed') + cloud(220, 64, 150, 48, '#FFFFFF', None, 'It was nothing.', 13)
                     + cloud(220, 132, 160, 48, '#FFFFFF', None, 'You’re the one hiding\nsomething.', 11, ACC),
                     'An ashamed water drop with clouds: It was nothing, and You’re the one hiding something', SOFT)),
        dict(title='Signs that wear you down', text='Put-downs: insults that chip away at your confidence. Sabotage: things quietly go wrong so you look forgetful or unable to cope. Threats: something bad will happen if you don’t see it their way.',
             art=svg(person(90, 184, 0.8, None, 'heart', 'anxious') + chip(220, 58, 'Put-downs', '#FFFFFF', ACC, 13) + chip(220, 100, 'Sabotage', '#FFFFFF', ACC, 13) + chip(220, 142, 'Threats', '#FFFFFF', ACC, 13),
                     'An anxious water drop beside labels: put-downs, sabotage, threats', SOFT)),
        dict(title='Notice how you feel', text='Your feelings are useful information. Common signs you might be gaslit: feeling confused or foggy after talks, second-guessing small decisions, apologising all the time, feeling “too sensitive”, or hiding things from friends to avoid explaining.',
             say='“I keep feeling confused after we talk. That’s worth paying attention to.”',
             art=svg(person(110, 184, 0.9, None, 'heart', 'insecure') + heart(230, 90, 1.4, ACC) + t(230, 160, 'my feelings count', 13, ACC, 800),
                     'An unsure water drop next to a heart labelled my feelings count', SOFT)),
        dict(title='Anchor to what you know', text='Write down what happened soon after, with the date and what was said. You don’t need to show anyone. It’s for you, so you can trust your own memory. Keep notes somewhere private that the other person can’t get to.',
             art=svg(person(96, 184, 0.84, None, 'hold', 'interested') + card(170, 40, 120, 120, '#FFFFFF', 12) + t(230, 64, 'What happened', 12, C['ink'], 800) + lines(188, 82, 84, 4, 18, '#E6DDF0', 6),
                     'A focused water drop holding a notebook page titled what happened', SOFT)),
        dict(title='Check with someone you trust', text='Talk it through with a friend, family member or me. Someone outside the situation can help you see it clearly. Gaslighting often comes with being cut off from others, so reaching out is a strong step.',
             art=svg(person(110, 184, 0.84, None, 'reach', 'anxious') + person(220, 184, 0.84, None, 'open', 'loving', flip=True) + heart(165, 66, 1.0, ACC),
                     'An anxious water drop reaching towards a caring one, with a heart between them', SOFT)),
        dict(title='You don’t have to win the argument', text='Arguing about what “really” happened often goes in circles. You can use short, calm sentences and step away. Your memory is still valid even if they never agree.',
             say='“I remember it differently, and I’m going to trust that.” “I’m not going to keep arguing about this.”',
             art=svg(person(110, 184, 0.88, None, 'stop', 'content') + cloud(232, 84, 140, 56, '#FFFFFF', (150, 110), 'I remember it\ndifferently.', 12),
                     'A steady water drop with a hand up, saying I remember it differently', SOFT)),
        dict(title='Get support and stay safe', text='Gaslighting can be part of emotional abuse, and it can sit alongside other kinds of harm. If you feel unsafe, or there are threats about you, your children or money, please reach out. There are free, confidential people to talk to below, and we can make a safety plan together.',
             art=svg(person(100, 184, 0.84, None, 'heart', 'tranquil') + phone(240, 84, 1.4) + t(240, 150, 'help is there', 12, ACC, 800),
                     'A calmer water drop next to a phone, with the words help is there', SOFT)),
    ],
    together='We’ll go through the signs together, look at what you’ve noticed, and work on trusting your own memory and feelings again. If you want to, we can make a safety plan and practise what to say.',
    home=['Notice when you feel confused or doubt yourself after a talk', 'Write down what happened, somewhere private', 'Talk to one person you trust', 'Use a short sentence and step away instead of arguing'],
    extra=extra,
)

if not any(s['slug'] == entry['slug'] for s in SKILLS):
    idx = max(i for i, s in enumerate(SKILLS) if s['group'] == 'rel') + 1
    entry['tags'] = ['Relationships', 'Emotions']
    TAGS[entry['slug']] = entry['tags']
    SKILLS.insert(idx, entry)
