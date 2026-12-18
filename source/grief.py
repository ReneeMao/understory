"""Grief page: there is no step-by-step process."""
from illus import *
from skills import SKILLS, TAGS

SOFT = '#E6ECF4'
ACC = '#5A7FB0'


def scribble_path():
    return (f'<path d="M30,170 C70,170 60,110 100,120 S120,60 150,90 S190,170 210,120 S230,40 260,70 S300,60 296,40" stroke="{ACC}" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="1 10"/>'
            + f'<circle cx="30" cy="170" r="7" fill="{ACC}"/>')


entry = dict(
    slug='grief-your-own-way', group='feel', accent=ACC, soft=SOFT,
    title='Grief Has No Step-by-Step', short='There’s no right order or timeline for grief. Here’s how to move with it in your own way.',
    tagline='You may have heard of the “five stages of grief”. They can help put words to what you feel, but they were never meant to be a map you have to follow. Your grief is your own.',
    time='Whenever you need it', best='Loss of a person, a pet, a relationship, a pregnancy, a hope or a way of life',
    hero=svg(scribble_path() + person(92, 186, 0.66, None, 'heart', 'grieving') + person(226, 186, 0.66, None, 'open', 'loving') + heart(160, 46, 0.8, ACC),
             'A winding, looping path, with one grieving water drop and another standing beside them with open arms', SOFT),
    what='The famous stages (denial, anger, bargaining, depression and acceptance) came from Dr. Elisabeth Kübler-Ross’s work with people who were dying. They describe some common reactions, but grief doesn’t move in a straight line, and you don’t have to go through each stage or in that order. Feelings can loop back, overlap, or arrive years later. One way to see it: there is who you were before the loss, and who you are after. This page is about making room for your own way of grieving.',
    when=['You feel you’re grieving “wrong” or too slowly', 'Feelings keep coming back when you thought you were past them', 'Others expect you to be “over it”', 'You want to support someone else who is grieving'],
    steps=[
        dict(title='Let go of the map', text='There’s no correct order and no finish line. If the stages help you name a feeling, use them. If they don’t fit, let them go.',
             say='“My grief doesn’t have to look like anyone else’s.”',
             art=svg(stairs(40, 170, 5, 22, 16, '#C9D6E8') + f'<path d="M30,40 L150,170" stroke="{C["clay"]}" stroke-width="4" opacity=".7"/><path d="M150,40 L30,170" stroke="{C["clay"]}" stroke-width="4" opacity=".7"/>'
                     + scribble_path().replace('M30,170', 'M170,170').replace('<circle cx="30"', '<circle cx="170"'),
                     'Neat stairs crossed out, next to a winding path', SOFT)),
        dict(title='Notice what’s here right now', text='Grief isn’t one feeling. It can be sadness, anger, guilt, relief, numbness, longing, even laughter, sometimes all in one day. Name what’s here without judging it. The Emotion Wheel can help.',
             say='“Right now I feel numb, and a bit guilty.”',
             art=svg(person(100, 184, 0.86, None, 'down', 'lonely') + chip(228, 56, 'sad', '#C9DDF4', '#1E3A63') + chip(228, 88, 'angry', '#F5B8B0', '#5A1C18') + chip(228, 120, 'numb', '#E9EEF2', '#1E3A63') + chip(228, 152, 'relieved', '#F3EBC2', '#3F4A28'),
                     'A water drop surrounded by different feeling words: sad, angry, numb, relieved', SOFT)),
        dict(title='Ride the waves', text='Grief often comes in waves: a song, a date, a smell, and suddenly it’s strong again. That isn’t going backwards. Let the wave rise and fall, and drop anchor if you need to.',
             art=svg(waves(120, ACC, 14, 60) + waves(150, '#8FB0D6', 10, 50, .7) + person(160, 112, 0.5, None, 'down', 'grieving') + anchor(268, 60, 0.8, ACC),
                     'A water drop floating on waves, with an anchor nearby', SOFT)),
        dict(title='Drop the “shoulds”', text='Notice thoughts like “I should be over this by now” or “I shouldn’t still cry.” Thank your mind, and come back to what you actually need today.',
             say='“I’m having the thought I should be over it. Thanks, mind.”',
             art=svg(hook(110, 70, 1.0, C['plum']) + cloud(110, 128, 170, 44, '#E3D3F5', text='“I should be over it”', size=12) + person(254, 184, 0.7, None, 'down', 'content'),
                     'A hook holding the thought “I should be over it”, and a calm water drop stepping away', SOFT)),
        dict(title='Carry what matters', text='Grief is love with nowhere to go. You don’t have to “let go” of the person or what you lost. Many people keep a bond: talking to them, keeping a ritual, living a value they shared.',
             say='“I’ll cook her recipe on Sunday.”',
             art=svg(person(110, 184, 0.9, None, 'heart', 'loving') + heart(226, 92, 1.6, ACC) + t(226, 152, 'what we shared', 12, '#2E4A70', 800),
                     'A loving water drop holding their heart, next to a big heart labelled what we shared', SOFT)),
        dict(title='Let people in, your way', text='Tell people what helps: listening, practical help, saying their name, or just sitting with you. You can also tell them what doesn’t help. Supporting someone else? Drop your own expectations of how their grief should look.',
             say='“You don’t need to fix it. Can you just sit with me?”',
             art=svg(person(110, 184, 0.86, None, 'down', 'grieving') + person(210, 184, 0.86, None, 'reach', 'loving'),
                     'One water drop sitting with another who is grieving', SOFT)),
        dict(title='Look after the basics', text='Grief is tiring. Small things count: water, food, a little sleep, a short walk, some time outside. Be as gentle with yourself as you would be with a friend.',
             art=svg(bottle(80, 104, 1.2) if False else (f'<circle cx="80" cy="96" r="26" fill="#FFFFFF"/>' + t(80, 101, 'water', 11, '#2E4A70', 800)
                     + f'<circle cx="160" cy="96" r="26" fill="#FFFFFF"/>' + t(160, 101, 'food', 11, '#2E4A70', 800)
                     + f'<circle cx="240" cy="96" r="26" fill="#FFFFFF"/>' + t(240, 101, 'rest', 11, '#2E4A70', 800)
                     + t(160, 160, 'small things count', 13, '#2E4A70', 800)),
                     'Three circles: water, food, rest, with the words small things count', SOFT)),
        dict(title='Know when to reach out for more', text='Grief isn’t something to fix, but you don’t have to carry it alone. Reach out if, months on, grief still stops you from living day to day, if you feel hopeless, or if you’re using alcohol or drugs to cope. If you’re thinking about ending your life, call or text 988 (or 911 in an emergency).',
             say='“It’s been a long time and I’m still stuck. I’d like some help.”',
             art=svg(phone(96, 100, 1.2, '#C9DDF4') + heart(176, 100, 1.2, ACC) + person(250, 184, 0.7, None, 'open', 'loving'),
                     'A phone, a heart and a welcoming water drop', SOFT)),
    ],
    together='We’ll make space for your grief as it is, without a timetable. We can name the feelings that come, work with the “shoulds”, and find ways to carry what matters to you.',
    home=['Notice and name what you feel, without judging it', 'Expect waves, especially around dates and reminders', 'Choose one small way to stay connected to what you lost', 'Tell one person what helps you'],
    extra='<p class="love-credit wrap">Inspired by Speaking Grief (speakinggrief.org), “There is no step-by-step process”, and the work of Dr. Elisabeth Kübler-Ross. Wording adapted for this site.</p>',
)

if not any(s['slug'] == 'grief-your-own-way' for s in SKILLS):
    idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == 'working-with-anger') + 1
    entry['tags'] = ['Emotions', 'Relationships']
    TAGS['grief-your-own-way'] = entry['tags']
    SKILLS.insert(idx, entry)
