"""Feel-good chemicals page (dopamine, oxytocin, serotonin, endorphins) with a 'boost menu' activity."""
import json
from illus import *
from skills import SKILLS, TAGS

SOFT = '#FBF1DA'
ACC = '#D9932E'
CH = {
    'D': ('Dopamine', '#EFAA70', 'reward and motivation'),
    'O': ('Oxytocin', '#E8847E', 'connection and closeness'),
    'S': ('Serotonin', '#7FB56E', 'mood, sleep and appetite'),
    'E': ('Endorphins', '#5A9AD6', 'easing pain and stress'),
}
BOOSTS = [
    ('Move your body', 'A walk, a dance, a bike ride. Doing it outside with a friend is a bonus.', 'DOSE'),
    ('Cook and share a meal', 'Make something with someone you like, then enjoy eating it.', 'DS'),
    ('Get outside', 'Sunlight and green spaces. Even 10 minutes counts.', 'S'),
    ('Time with people you care about', 'A coffee, a call, a walk together.', 'O'),
    ('Cuddle a pet', 'Stroke a dog or cat, or any animal you love.', 'O'),
    ('Have a good laugh', 'A funny video, a silly joke, a friend who cracks you up.', 'DE'),
    ('Do a hobby', 'Music, crafts, gardening, sport, anything you enjoy.', 'DS'),
    ('Be mindful', 'A few slow breaths, a stretch, yoga or a short meditation.', 'SE'),
    ('Tick something off', 'Finish one small task and notice the little win.', 'D'),
    ('Be kind', 'A hug, a kind message, helping a neighbour.', 'O'),
]


def dose_art():
    out = ''
    for k, (key, (name, col, _)) in enumerate(CH.items()):
        x = 52 + k * 72
        out += f'<circle cx="{x}" cy="92" r="28" fill="{col}"/>' + t(x, 100, key, 22, '#FFFFFF', 900) + t(x, 142, name, 10, C['ink'], 800)
    return out


extra = f'''
  <section class="wrap happy-sec" id="boosts" aria-labelledby="boost-h">
    <div class="section-head">
      <h2 id="boost-h">Make your boost menu</h2>
      <p class="muted">Tick the things you’d like to try this week. Each idea you tick adds a block to every chemical it touches, so the bars build up as your menu grows. Your choices stay on this device.</p>
    </div>
    <div class="happy card-soft" data-happy>
      <ul class="hb-list">{''.join(f'<li><label><input type="checkbox" data-b="{i}"><span class="hb-txt"><b>{n}</b>{d}</span><span class="hb-tags">{"".join(f"<i style=--c:{CH[c][1]} title={CH[c][0]}>{c}</i>" for c in cs)}</span></label></li>' for i, (n, d, cs) in enumerate(BOOSTS))}</ul>
      <div class="hb-side">
        <h3>My menu touches</h3>
        {''.join(f'<div class="hb-bar" data-c="{k}" style="--c:{v[1]}"><span>{v[0]}</span><b>{"".join("<em></em>" for _ in range(sum(k in cs for _, _, cs in BOOSTS)))}</b><small>0</small></div>' for k, v in CH.items())}
        <p class="hb-msg" aria-live="polite"></p>
        <label class="hb-own">My own idea<input type="text" maxlength="60" data-own placeholder="e.g. singing in the car"></label>
      </div>
    </div>
    <script type="application/json" id="happy-data">{json.dumps([cs for _, _, cs in BOOSTS])}</script>
    <p class="love-credit">Based on “Happy Hormones: What They Are and How To Boost Them” (Cleveland Clinic Health Essentials, with psychologist Susan Albers, PsyD). Wording adapted for this site.</p>
  </section>'''

entry = dict(
    slug='feel-good-chemicals', group='feel', accent=ACC, soft=SOFT,
    title='Your Feel-Good Chemicals', short='Small everyday actions that give your mood a gentle lift.',
    tagline='Your brain and body make chemical messengers that help you feel good. Four are often called “happy hormones”. Simple things like moving, laughing, being outside and connecting with others can give them a nudge.',
    time='5 minutes to plan, then a few minutes a day', best='Low mood, stress, a rough day, feeling flat or stuck',
    hero=svg('<g transform="translate(14,-6) scale(0.82)">' + dose_art() + '</g>' + person(272, 188, 0.52, None, 'up', 'joyful'), 'Four coloured circles for dopamine, oxytocin, serotonin and endorphins, with a joyful water drop', SOFT),
    what='There’s no magic switch for happiness, and these chemicals don’t work like a recipe. But some everyday activities reliably help your body release feel-good chemicals, and they add up. Think of this page as a menu: pick a few that suit you, and use them on purpose, especially on harder days. If you’ve tried these and your mood still won’t shift, that’s a sign to get more support, not a sign you’ve failed.',
    when=['You’re having a rough day and want something to try right now', 'Your mood has been flat for a while', 'You want small, healthy habits to lean on', 'Stress is building up in your body'],
    steps=[
        dict(title='Meet the four messengers', text='Dopamine: reward and motivation, the little “yes!” when you finish something. Oxytocin: feeling close and bonded. Serotonin: helps steady mood, sleep and appetite. Endorphins: ease pain and stress, like after a good workout or a big laugh.',
             art=svg(dose_art() + t(160, 180, 'D · O · S · E', 13, ACC, 900), 'Four coloured circles labelled dopamine, oxytocin, serotonin and endorphins', SOFT)),
        dict(title='Move your body', text='Exercise is the single best all-rounder: it nudges all four. It doesn’t have to be intense. A brisk walk, dancing in the kitchen or a bike ride all count, and doing it outside with a friend is even better.',
             say='“I’ll walk round the block with my sister after dinner.”',
             art=svg(ground(170, C['fern']) + person(120, 172, 0.8, None, 'up', 'joyful') + person(214, 172, 0.7, None, 'wave', 'excited') + f'<circle cx="270" cy="44" r="20" fill="{C["sun"]}" opacity=".7"/>',
                     'Two happy water drops moving outside in the sun', SOFT)),
        dict(title='Connect and be kind', text='Time with people you care about, a hug, cuddling a pet or doing something kind for someone all release oxytocin and help you feel close.',
             art=svg(person(100, 184, 0.86, None, 'reach', 'loving') + person(220, 184, 0.86, None, 'open', 'joyful') + heart(160, 70, 1.2, '#E8847E'),
                     'Two water drops reaching towards each other with a heart', SOFT)),
        dict(title='Get outside and eat well', text='Sunlight and green spaces support serotonin. Cooking a meal with someone and then enjoying it is a lovely double: dopamine and serotonin together.',
             art=svg(f'<circle cx="80" cy="70" r="26" fill="{C["sun"]}"/>' + tree(160, 170, 0.8) + person(250, 184, 0.7, None, 'hold', 'content'),
                     'The sun, a tree, and a content water drop holding something', SOFT)),
        dict(title='Laugh, play and create', text='A funny video, a joke with a friend or time on a hobby you enjoy can lift dopamine and endorphins. Play isn’t a waste of time. It’s good for you.',
             art=svg(person(110, 184, 0.86, None, 'up', 'joyful') + chip(230, 70, 'ha ha!', C['white'], ACC, 16) + chip(230, 120, 'music', C['white'], ACC) + chip(230, 150, 'crafts', C['white'], ACC),
                     'A laughing water drop with labels: ha ha, music, crafts', SOFT)),
        dict(title='Pause and notice', text='Mindful breathing, stretching or yoga bring you back into your body and can calm stress. Finishing one small task and noticing the win gives a little dopamine boost too.',
             art=svg(person(110, 186, 0.9, None, 'heart', 'tranquil') + check(230, 100, 2.0, ACC), 'A calm water drop next to a big tick', SOFT)),
        dict(title='Build your menu', text='Use the boost menu below to pick a few things for this week. Try to cover all four colours. On a hard day, choose just one.',
             art=svg(card(80, 30, 160, 140, '#FFFFFF', 14) + t(160, 56, 'My boost menu', 13, C['ink'], 800) + ''.join(f'<rect x="100" y="{72+k*22}" width="12" height="12" rx="3" fill="{c[1]}"/>' for k, c in enumerate(CH.values())) + lines(122, 78, 100, 4, 22, '#F0E6D2', 6),
                     'A boost menu card with four coloured boxes', SOFT)),
        dict(title='If it’s not shifting, reach out', text='Long-term stress, poor sleep, not moving much and eating poorly can all knock these chemicals off balance. If you’ve tried these ideas and your mood still won’t lift, talk to me or your doctor. New or worsening physical symptoms are worth a check-up too.',
             art=svg(person(110, 184, 0.86, None, 'reach', 'disappointed') + person(226, 184, 0.86, None, 'open', 'loving'), 'A low water drop reaching out to a welcoming one', SOFT)),
    ],
    together='We’ll look at what already lifts your mood, notice which colours are missing, and build a small, realistic boost menu that fits your energy and your life.',
    home=['Pick one boost each day, even a tiny one', 'Try to touch all four colours across the week', 'Notice how you feel before and after', 'On hard days, choose the easiest thing on your menu'],
    extra=extra,
)

if not any(s['slug'] == 'feel-good-chemicals' for s in SKILLS):
    idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == 'comfort-stretch-panic') + 1
    entry['tags'] = ['Body', 'Emotions', 'Mindfulness']
    TAGS['feel-good-chemicals'] = entry['tags']
    SKILLS.insert(idx, entry)
