"""Interactive core values sort: an original card sort, placed right after the Values page."""
import json
from html import escape
from illus import *
from skills import SKILLS, TAGS

SOFT = '#F6E4DA'

VALUES = [
    ('Acceptance', 'Making room for myself and others as we are'),
    ('Achievement', 'Working towards things and seeing them through'),
    ('Adventure', 'Seeking out new, exciting experiences'),
    ('Ambition', 'Aiming high and working towards big goals'),
    ('Authenticity', 'Being true to who I really am'),
    ('Balance', 'Keeping the different parts of life in proportion'),
    ('Beauty', 'Noticing and creating things that are beautiful'),
    ('Calmness', 'Being steady and peaceful inside'),
    ('Caring', 'Looking after others and myself'),
    ('Challenge', 'Stretching myself with hard things'),
    ('Commitment', 'Sticking with people and promises'),
    ('Community', 'Being part of something bigger than me'),
    ('Compassion', 'Being kind to suffering, including my own'),
    ('Connection', 'Being close and present with people'),
    ('Contribution', 'Making a difference to others or the world'),
    ('Courage', 'Facing fear and doing what matters anyway'),
    ('Creativity', 'Making, imagining and expressing new things'),
    ('Curiosity', 'Exploring, asking questions, staying open'),
    ('Determination', 'Keeping going when things get tough'),
    ('Discipline', 'Doing what I said I would, even when I don’t feel like it'),
    ('Excellence', 'Doing things really well'),
    ('Fairness', 'Treating people equally and justly'),
    ('Family', 'Spending time with and supporting my family'),
    ('Forgiveness', 'Letting go of grudges, with others and myself'),
    ('Free time', 'Having time that is truly my own'),
    ('Freedom', 'Choosing how I live and what I do'),
    ('Friendship', 'Being a good friend and having good friends'),
    ('Fun', 'Enjoying myself and making room for play'),
    ('Generosity', 'Giving my time, help or things to others'),
    ('Gratitude', 'Appreciating what I have'),
    ('Growth', 'Learning, changing and developing as a person'),
    ('Health', 'Looking after my body and mind'),
    ('Honesty', 'Being truthful with myself and others'),
    ('Humour', 'Seeing and sharing the funny side of life'),
    ('Independence', 'Doing things my own way and relying on myself'),
    ('Integrity', 'Living by my principles and morals'),
    ('Justice', 'Standing up for what is right'),
    ('Kindness', 'Being gentle, warm and considerate'),
    ('Knowledge', 'Learning and understanding things'),
    ('Love', 'Giving and receiving love'),
    ('Loyalty', 'Standing by the people I care about'),
    ('Meaningful work', 'Doing work that feels worthwhile'),
    ('Morals', 'Living by my sense of right and wrong'),
    ('Nature', 'Spending time in and caring for the natural world'),
    ('Passion', 'Throwing myself into what I love'),
    ('Patience', 'Waiting and going at a calm pace'),
    ('Peace', 'Living without conflict, inside and out'),
    ('Pleasure', 'Enjoying good things with my senses'),
    ('Popularity', 'Being liked and accepted by others'),
    ('Power', 'Having influence over what happens'),
    ('Privacy', 'Having space that is just mine'),
    ('Reason', 'Thinking things through clearly and logically'),
    ('Recognition', 'Being noticed and appreciated for what I do'),
    ('Relaxation', 'Resting and recharging'),
    ('Reliability', 'Being someone others can count on'),
    ('Respect', 'Treating others, and myself, with respect'),
    ('Responsibility', 'Owning my choices and doing my part'),
    ('Safety', 'Feeling secure and protected'),
    ('Self-care', 'Treating my own needs as important'),
    ('Simplicity', 'Keeping life uncluttered and clear'),
    ('Spirituality', 'Connecting with faith or something greater'),
    ('Stability', 'Having routine and things I can rely on'),
    ('Success', 'Doing well in what I set out to do'),
    ('Teamwork', 'Working well together with others'),
    ('Tolerance', 'Being open to people who are different from me'),
    ('Tradition', 'Honouring customs and where I come from'),
    ('Trust', 'Being trustworthy and trusting others'),
    ('Uniqueness', 'Being myself, different from the crowd'),
    ('Variety', 'Having change and different experiences'),
    ('Wealth', 'Having money and financial security'),
    ('Wisdom', 'Using experience to make good judgements'),
]

FAM_SOFT = ['#F3EBC2', '#F6C8A8', '#C9DDF4', '#E3D3F5', '#F5B8B0']


def cards_art(n=3, labels=('kind', 'brave', 'curious')):
    out = ''
    for i, lab in enumerate(labels[:n]):
        x = 56 + i * 78
        out += f'<g transform="rotate({(i-1)*6} {x} 100)"><rect x="{x-38}" y="62" width="76" height="96" rx="12" fill="#FFFFFF" stroke="#E7D7CB" stroke-width="2"/>' + t(x, 116, lab, 13, C['clay'], 800) + '</g>'
    return out


extra = f'''
  <section class="wrap vsort-sec" id="sort" aria-labelledby="sort-h">
    <div class="section-head">
      <h2 id="sort-h">Do the values sort</h2>
      <p class="muted">There are no right answers. Go with your gut, and choose what matters to you, not what you think should matter. Your answers stay on this device.</p>
    </div>
    <div class="vsort card-soft" data-vsort aria-live="polite">
      <noscript>This activity needs JavaScript turned on.</noscript>
    </div>
    <script type="application/json" id="vsort-data">{json.dumps([{'n': n, 'd': d} for n, d in VALUES])}</script>
  </section>'''

entry = dict(
    slug='core-values-sort', group='found', accent=C['clay'], soft=SOFT,
    title='Core Values Sort', short='An interactive card sort to find your top five values.',
    tagline='Go through a deck of value cards, sort them by how much they matter to you, and narrow down to your five core values. Then turn each one into a small action.',
    time='10 to 15 minutes', best='Finding direction, hard choices, feeling stuck or flat',
    hero=svg(cards_art() + person(272, 184, 0.62, None, 'point', 'interested') + f'<circle cx="284" cy="40" r="16" fill="{C["sun"]}" opacity=".6"/>',
             'Three value cards fanned out, kind, brave and curious, with a curious water drop pointing at them', SOFT),
    what='This is a quick way to find the values that matter most to you right now. You sort every card into very important, important or less important, then narrow down to ten, and then to your top five. Values can change over time, so it’s worth doing again every few months. It goes well with the Connecting With Your Values page.',
    when=['You’re not sure what matters most to you', 'You’re facing a decision and want a compass', 'Life feels busy but not meaningful', 'You want to start values work in therapy'],
    steps=[
        dict(title='Sort every card', text='For each value, choose very important, important or less important. Go quickly and trust your first reaction. You can add your own values if something is missing.',
             art=svg(card(110, 40, 100, 120, '#FFFFFF', 14) + t(160, 96, 'Curiosity', 15, C['clay'], 800) + t(160, 118, 'exploring, asking', 10, C['grey'], 700)
                     + chip(56, 176, 'very', '#F6C8A8', '#6A3512') + chip(160, 176, 'important', '#F3EBC2', '#3F4A28') + chip(264, 176, 'less', '#E9EEF2', '#1E3A63'),
                     'A value card with three choices underneath: very, important, less', SOFT)),
        dict(title='Narrow to ten', text='From your very important pile, keep the ten that feel most like you. If you have fewer than ten, that’s fine.',
             art=svg(''.join(f'<rect x="{34+(i%5)*52}" y="{50+(i//5)*56}" width="44" height="46" rx="8" fill="{"#FFFFFF" if i < 10 else "#EFE3DA"}" stroke="#E7D7CB" stroke-width="1.5"/>' for i in range(10))
                     + t(160, 180, 'keep ten', 13, C['clay'], 800), 'A grid of ten kept cards', SOFT)),
        dict(title='Pick your top five, in order', text='Tap the value that matters most first, then the next, until you have five. This is your core values list for now.',
             art=svg(''.join(f'<circle cx="{50+i*55}" cy="96" r="20" fill="{C["clay"]}" opacity="{1-i*0.14:.2f}"/>' + t(50 + i * 55, 102, str(i + 1), 15, '#FFFFFF', 900) for i in range(5))
                     + t(160, 160, 'my top five', 14, C['clay'], 800), 'Five numbered circles from one to five', SOFT)),
        dict(title='Turn each one into action', text='For each of your five, write one small thing you could do this week that would show it. Small is good: a text to a friend for connection, ten minutes outside for nature.',
             say='“For kindness, I’ll make my partner a cup of tea tomorrow.”',
             art=svg(person(100, 184, 0.86, None, 'heart', 'loving') + arrow(150, 110, 196, 110, C['clay'], 3) + card(204, 70, 92, 80, '#FFFFFF', 12) + t(250, 104, 'one small', 11, C['clay'], 800) + t(250, 120, 'step', 11, C['clay'], 800),
                     'A loving water drop with an arrow to a card that says one small step', SOFT)),
        dict(title='Bring it to session', text='Print or save your results and bring them along. We can look at where your life already fits your values, and where you’d like it to fit better.',
             art=svg(card(80, 36, 160, 128, '#FFFFFF', 14) + t(160, 62, 'My core values', 13, C['ink'], 800) + lines(104, 84, 112, 5, 16, '#F0E2D8', 6),
                     'A printed list titled My core values', SOFT)),
    ],
    together='We’ll look at your top five together, talk about what each one means to you, and notice which ones are getting squeezed out of your life at the moment. Then we’ll pick small ways to bring them back in.',
    home=['Do the sort again in a few months and notice what changes', 'Keep your top five somewhere you’ll see them', 'Each week, choose one small action for one value', 'Use your values when you face a hard choice'],
    extra=extra,
)

if not any(s['slug'] == 'core-values-sort' for s in SKILLS):
    idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == 'values') + 1
    entry['tags'] = ['ACT', 'Values']
    TAGS['core-values-sort'] = entry['tags']
    SKILLS.insert(idx, entry)
