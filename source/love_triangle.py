"""Triangle of Love page: Sternberg's three parts of love, with an interactive self-check."""
import json
import math
from illus import *
from skills import SKILLS, TAGS

SOFT = '#F7E3E6'
ACC = '#C9606E'
COL = {'I': '#5A9AD6', 'P': '#E8747A', 'C': '#3E9E62'}

TYPES = {
    '': ('Quiet for now', 'All three sides feel low at the moment. That can happen in tired, stressful or distant times. It’s a starting point, not a verdict.'),
    'I': ('Liking', 'Closeness and friendship. You can be yourselves and talk honestly, but there isn’t much spark or a plan for the long term.'),
    'P': ('Infatuation', 'A strong spark and lots of attraction, often early on, before you really know each other or have made plans. On its own it usually fades within months to a year.'),
    'C': ('Empty love', 'The commitment is there, but the closeness and the spark have faded, or were never strong. Couples sometimes stay together for children, faith, money or security.'),
    'IP': ('Romantic love', 'Closeness and spark, without a shared plan for the future yet. You enjoy each other but haven’t made, or aren’t ready for, a commitment.'),
    'IC': ('Companionate love', 'A deep friendship with a firm commitment. You love and respect each other; the physical spark may be quieter or have faded.'),
    'PC': ('Fatuous love', 'Strong attraction and a fast commitment, before real closeness has had time to grow. Sometimes the rush to commit comes from feeling insecure.'),
    'IPC': ('Consummate love', 'All three: closeness, spark and commitment. Many people see this as the ideal, though it takes care to keep all three alive over time.'),
}


def _tri(cx, cy, r, i=1, p=1, c=1):
    pts = []
    for v, ang in ((i, -90), (p, 150), (c, 30)):
        a = math.radians(ang)
        pts.append((cx + r * v * math.cos(a), cy + r * v * math.sin(a)))
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def tri_art(cx=160, cy=112, r=70, i=1, p=1, c=1, labels=True, fill=ACC):
    out = f'<polygon points="{_tri(cx, cy, r)}" fill="#FFFFFF" stroke="#E7C9CE" stroke-width="2"/>'
    out += f'<polygon points="{_tri(cx, cy, r, i, p, c)}" fill="{fill}" opacity=".35" stroke="{fill}" stroke-width="2.5" stroke-linejoin="round"/>'
    if labels:
        out += t(cx, cy - r - 10, 'Intimacy', 12, COL['I'], 800) + t(cx - r * 0.95, cy + r * 0.5 + 22, 'Passion', 12, COL['P'], 800) + t(cx + r * 0.95, cy + r * 0.5 + 22, 'Commitment', 12, COL['C'], 800)
    return out


extra = f'''
  <section class="wrap love-sec" id="triangle" aria-labelledby="tri-h">
    <div class="section-head">
      <h2 id="tri-h">Draw your triangle</h2>
      <p class="muted">Move each slider to show how strong that side feels right now. Then switch to “What I’d like” and draw the shape you hope for. Your answers stay on this device.</p>
    </div>
    <div class="love card-soft" data-love>
      <div class="love-tabs" role="tablist">
        <button type="button" role="tab" class="love-tab on" aria-selected="true" data-mode="now">How it is now</button>
        <button type="button" role="tab" class="love-tab" aria-selected="false" data-mode="hope">What I’d like</button>
      </div>
      <div class="love-body">
        <svg class="love-svg" viewBox="0 0 320 270" role="img" aria-label="Your triangle of love">
          <polygon class="tri-frame" points="{_tri(160, 150, 110)}"/>
          <polygon class="tri-hope" points="{_tri(160, 150, 0.01)}"/>
          <polygon class="tri-now" points="{_tri(160, 150, 0.01)}"/>
          <text x="160" y="26" class="tri-l" fill="{COL['I']}">Intimacy</text>
          <text x="52" y="230" class="tri-l" fill="{COL['P']}">Passion</text>
          <text x="268" y="230" class="tri-l" fill="{COL['C']}">Commitment</text>
        </svg>
        <div class="love-controls">
          <label class="love-sl" style="--c:{COL['I']}"><span><b>Intimacy</b> closeness, sharing, feeling known</span><input type="range" min="0" max="10" value="5" data-k="i"><output>5</output></label>
          <label class="love-sl" style="--c:{COL['P']}"><span><b>Passion</b> attraction, spark, desire</span><input type="range" min="0" max="10" value="5" data-k="p"><output>5</output></label>
          <label class="love-sl" style="--c:{COL['C']}"><span><b>Commitment</b> choosing to stay and build together</span><input type="range" min="0" max="10" value="5" data-k="c"><output>5</output></label>
          <div class="love-out" aria-live="polite"><p class="love-kind"></p><p class="love-desc"></p><p class="love-gap"></p></div>
        </div>
      </div>
      <p class="love-note">This isn’t a score or a test you can fail. Every relationship changes shape over time, and many good relationships don’t have all three sides strong at once.</p>
    </div>
    <script type="application/json" id="love-data">{json.dumps({k: list(v) for k, v in TYPES.items()})}</script>
    <p class="love-credit">Based on Sternberg’s triangular theory of love (1988), as described in Lally &amp; Valentine-French, <i>Developmental Psychology: A Canadian Perspective</i> (CC BY-NC-SA 4.0). Wording adapted for this site.</p>
  </section>'''

entry = dict(
    slug='triangle-of-love', group='rel', accent=ACC, soft=SOFT,
    title='The Triangle of Love', short='Three sides of love: closeness, spark and commitment. What shape is yours?',
    tagline='Love can be pictured as a triangle with three sides: intimacy, passion and commitment. Different mixes make different kinds of love. Seeing your shape can help you talk about what you have and what you’d like more of.',
    time='10 minutes, alone or together', best='Understanding a relationship, talking with a partner, noticing change over time',
    hero=svg(tri_art(226, 104, 62, 0.9, 0.6, 0.8, labels=False) + person(54, 186, 0.58, None, 'down', 'loving') + person(104, 186, 0.58, None, 'down', 'joyful') + heart(80, 74, 0.9, ACC)
             + t(226, 30, 'intimacy', 10, COL['I'], 800) + t(176, 158, 'passion', 10, COL['P'], 800) + t(282, 158, 'commitment', 10, COL['C'], 800),
             'Two water drops under a heart next to a triangle with sides for intimacy, passion and commitment', SOFT),
    what='The psychologist Robert Sternberg suggested that love has three parts. Intimacy is feeling close and known. Passion is attraction and spark. Commitment is the choice to stay together. When some are strong and others are weaker, you get different kinds of love, such as friendship-like love, a rush of infatuation, or a steady companionship. None of these shapes is a verdict on your relationship. It’s a way to notice and talk.',
    when=['You want words for how a relationship feels', 'Something feels missing but you’re not sure what', 'You and a partner want to talk about your relationship', 'A relationship has changed over time'],
    steps=[
        dict(title='Meet the three sides', text='Intimacy: closeness, sharing thoughts and feelings, feeling known. Passion: attraction, spark and desire. Commitment: deciding to stay and build a life together.',
             art=svg(tri_art(160, 108, 64), 'A triangle labelled intimacy at the top, passion bottom left and commitment bottom right', SOFT)),
        dict(title='Know how they grow', text='Passion often comes first and fastest. Intimacy takes time, because it grows from really knowing each other. Commitment usually follows once closeness is there.',
             art=svg(t(70, 60, 'passion', 13, COL['P'], 800) + t(160, 60, 'intimacy', 13, COL['I'], 800) + t(250, 60, 'commitment', 13, COL['C'], 800)
                     + arrow(100, 56, 126, 56, C['ink'], 2) + arrow(194, 56, 212, 56, C['ink'], 2)
                     + f'<path d="M40,170 Q70,90 110,150" stroke="{COL["P"]}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                     + f'<path d="M110,170 Q170,150 220,110" stroke="{COL["I"]}" stroke-width="4" fill="none" stroke-linecap="round"/>'
                     + f'<path d="M200,170 Q240,160 290,120" stroke="{COL["C"]}" stroke-width="4" fill="none" stroke-linecap="round"/>',
                     'Three lines showing passion rising fast, intimacy growing slowly and commitment following', SOFT)),
        dict(title='Rate each side now', text='Use the sliders below to show how strong each side feels today, from 0 to 10. Go with your honest first answer.',
             say='“Closeness is a 7, spark is a 3, commitment is a 9.”',
             art=svg(''.join(f'<rect x="60" y="{54+k*40}" width="200" height="10" rx="5" fill="#FFFFFF"/><rect x="60" y="{54+k*40}" width="{w}" height="10" rx="5" fill="{c}"/><circle cx="{60+w}" cy="{59+k*40}" r="9" fill="#FFFFFF" stroke="{c}" stroke-width="3"/>'
                             + t(60, 46 + k * 40, n, 11, c, 800, 'start') for k, (n, w, c) in enumerate((('intimacy', 140, COL['I']), ('passion', 60, COL['P']), ('commitment', 180, COL['C'])))),
                     'Three sliders for intimacy, passion and commitment', SOFT)),
        dict(title='See your shape', text='Your answers draw a triangle and name the kind of love it’s closest to: liking, infatuation, empty, romantic, companionate, fatuous or consummate love. Notice the name with curiosity, not judgement.',
             art=svg(tri_art(110, 112, 56, 0.85, 0.35, 0.9, labels=False) + chip(236, 92, 'companionate', C['white'], ACC, 13) + t(236, 124, 'close + committed', 11, C['grey'], 700),
                     'A triangle with strong intimacy and commitment, labelled companionate', SOFT)),
        dict(title='Draw the shape you’d like', text='Switch to “What I’d like”. Which side would you like to grow? The gap between the two shapes is often a good place to start a conversation.',
             art=svg(tri_art(160, 112, 66, 0.85, 0.35, 0.9, labels=False) + f'<polygon points="{_tri(160, 112, 66, 0.95, 0.75, 0.95)}" fill="none" stroke="{ACC}" stroke-width="2.5" stroke-dasharray="6 5"/>'
                     + chip(160, 186, 'now  ·  what I’d like', C['white'], ACC, 11), 'A filled triangle for now and a dashed, larger triangle for what I would like', SOFT)),
        dict(title='Take one small step', text='Pick one small action for the side you want to grow. Intimacy: a 10-minute phone-free chat. Passion: a date, a touch, a playful moment. Commitment: making a plan together. Link it to your relationship values.',
             say='“This week I’ll ask about their day and really listen.”',
             art=svg(person(100, 184, 0.86, None, 'reach', 'loving') + person(220, 184, 0.86, None, 'open', 'joyful') + heart(160, 66, 1.2, ACC),
                     'Two water drops reaching towards each other with a heart between them', SOFT)),
    ],
    together='We can draw the triangle together, or each partner can draw their own and compare. We’ll look at what’s strong, what you’d like more of, and small, doable steps, guided by your values.',
    home=['Draw your triangle once a month and notice changes', 'If you have a partner, draw them separately and compare', 'Pick one small step for one side each week', 'Remember: shapes change, and that’s normal'],
    extra=extra,
)

if not any(s['slug'] == 'triangle-of-love' for s in SKILLS):
    idx = next(i for i, s in enumerate(SKILLS) if s['slug'] == 'relationship-values')
    entry['tags'] = ['Relationships', 'Values']
    TAGS['triangle-of-love'] = entry['tags']
    SKILLS.insert(idx, entry)
