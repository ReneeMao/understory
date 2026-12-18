import os, sys, json
from html import escape
sys.path.insert(0, os.path.dirname(__file__))
from illus import *
from skills import SKILLS, G, TAG_ORDER, APPROACH
import perinatal  # noqa: F401  adds the New parents pages
import values_sort  # noqa: F401  adds the interactive core values sort
import love_triangle  # noqa: F401  adds the Triangle of Love page
import zones  # noqa: F401  adds the Comfort, Stretch and Panic zones page
import grief  # noqa: F401  adds the grief page
import happy  # noqa: F401  adds the feel-good chemicals page
import gaslighting  # noqa: F401  adds the gaslighting warning signs page
import act_nd  # noqa: F401  adds the newer ACT for ADHD pages
import dbt  # noqa: F401  adds the DBT skills pages
import inner  # noqa: F401  adds the Shame and IFS pages
import breath  # noqa: F401  adds the belly breathing page
import cbt  # noqa: F401  adds the CBT skills pages
import exa  # noqa: F401  adds the Expressive Arts pages
import more  # noqa: F401  adds pages from the Toolbox playbooks
import draw  # noqa: F401  adds drawing activities

OUT = sys.argv[1]
os.makedirs(os.path.join(OUT, 'skills'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)

BRAND = 'Understory'

# Version tag for CSS/JS links, so browsers fetch new files after each change.
import hashlib
_HERE = os.path.dirname(os.path.abspath(__file__))
def _ver(name):
    with open(os.path.join(_HERE, 'assets', name), 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]
CSS_V, JS_V = _ver('styles.css'), _ver('site.js')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">')

LOGO = (f'<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="20" fill="{C["forest"]}"/>'
        f'<path d="M20,31 Q31,19 20,8 Q9,19 20,31 Z" fill="{C["fern"]}"/><path d="M20,30 L20,12" stroke="{C["cream"]}" stroke-width="1.6"/>'
        f'<path d="M20,22 L25,17 M20,26 L15,21" stroke="{C["cream"]}" stroke-width="1.4" stroke-linecap="round"/></svg>')


def head(title, desc, root):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{FONTS}
<link rel="stylesheet" href="{root}assets/styles.css?v={CSS_V}">
</head>'''


def header(root, current=''):
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{root}index.html">{LOGO}<span>{BRAND}<small>Skills we practise together</small></span></a>
    <nav class="top-nav" aria-label="Main">
      <a href="{root}index.html#skills"{' aria-current="page"' if current == 'home' else ''}>All skills</a>
      <a href="{root}index.html#how">How to use this</a>
    </nav>
  </div>
</header>'''


def footer(root):
    return f'''<footer class="site-footer">
  <div class="wrap footer-inner">
    <div>
      <a class="brand brand-small" href="{root}index.html">{LOGO}<span>{BRAND}</span></a>
      <p>These pages support the work we do together in session. They aren’t a substitute for therapy or emergency care.
      If you’re in crisis or feel unsafe, contact your local emergency number or crisis line straight away.</p>
    </div>
    <p class="credit">Skills drawn from Acceptance and Commitment Therapy (ACT), including the work of Dr. Russ Harris, adapted in plain language for our sessions.</p>
  </div>
</footer>
<script src="{root}assets/site.js?v={JS_V}"></script>
</body>
</html>'''


def slugify(tag):
    return tag.lower().replace(' ', '-')


def tag_pills(tags):
    return '<ul class="tags" aria-label="Tags">' + ''.join(
        f'<li class="tag-pill{" tag-approach" if tg in APPROACH else ""}">{escape(tg)}</li>' for tg in tags) + '</ul>'


def skill_page(i, s):
    n = len(SKILLS)
    prev_s = SKILLS[i - 1] if i > 0 else None
    next_s = SKILLS[i + 1] if i < n - 1 else None
    gname = G[s['group']][0]
    style = f"--accent:{s['accent']};--accent-soft:{s['soft']};--accent-text:{s.get('accent_text', '#fff')}"
    steps_html = ''
    for k, st in enumerate(s['steps'], 1):
        steps_html += f'''
      <li class="step" id="step-{k}">
        <figure class="step-art">{st['art']}</figure>
        <div class="step-body">
          <span class="step-num" aria-hidden="true">{k}</span>
          <h3><span class="sr-only">Step {k}: </span>{escape(st['title'])}</h3>
          <p>{escape(st['text'])}</p>
          {f'<p class="say"><span>Try saying</span>{escape(st["say"])}</p>' if st.get('say') else ''}
        </div>
      </li>'''
    home_items = ''.join(
        f'<li><label><input type="checkbox" data-key="{s["slug"]}-home-{k}"><span>{escape(h)}</span></label></li>'
        for k, h in enumerate(s['home']))
    when = ''.join(f'<li>{escape(w)}</li>' for w in s['when'])
    notes = ''
    if s.get('notes'):
        notes = f'''
    <section class="wrap notes card-soft" aria-labelledby="notes-h">
      <h2 id="notes-h">My notes</h2>
      <p class="muted">Jot down your answers here. They’re saved only in this browser on this device, and nobody else can see them.</p>
      <textarea data-key="{s['slug']}-notes" rows="7" placeholder="Write here…"></textarea>
      <div class="notes-actions"><button type="button" class="btn btn-ghost" data-print>Print this page</button><span class="saved" aria-live="polite"></span></div>
    </section>'''
    pager = '<nav class="wrap pager" aria-label="More skills">'
    pager += (f'<a class="pager-link prev" href="{prev_s["slug"]}.html"><span>Previous skill</span>{escape(prev_s["title"])}</a>' if prev_s else '<span></span>')
    pager += (f'<a class="pager-link next" href="{next_s["slug"]}.html"><span>Next skill</span>{escape(next_s["title"])}</a>' if next_s else
              '<a class="pager-link next" href="../index.html#skills"><span>Back to</span>All skills</a>')
    pager += '</nav>'
    return f'''{head(s['title'] + ' · ' + BRAND, s['short'], '../')}
<body class="skill" style="{style}">
{header('../')}
<main id="main">
  <section class="hero">
    <div class="wrap hero-inner">
      <div class="hero-text">
        <p class="eyebrow"><a href="../index.html#skills">All skills</a> <span aria-hidden="true">/</span> {escape(gname)}</p>
        <h1>{escape(s['title'])}</h1>
        {tag_pills(s['tags'])}
        <p class="lede">{escape(s['tagline'])}</p>
        <ul class="meta">
          <li><b>Time</b>{escape(s['time'])}</li>
          <li><b>Helpful for</b>{escape(s['best'])}</li>
        </ul>
        <div class="actions">
          <button type="button" class="btn btn-primary" data-guide>Walk me through it, step by step</button>
          <a class="btn btn-ghost" href="#steps">See all steps</a>
        </div>
      </div>
      <figure class="hero-art">{s['hero']}</figure>
    </div>
  </section>

  <section class="wrap intro">
    <div class="card-soft">
      <h2>What it is</h2>
      <p>{escape(s['what'])}</p>
    </div>
    <div class="card-soft">
      <h2>When to use it</h2>
      <ul class="ticks">{when}</ul>
    </div>
  </section>

{s.get('extra', '')}
  <section class="wrap" id="steps" aria-labelledby="steps-h">
    <div class="section-head">
      <h2 id="steps-h">Step by step</h2>
      <p class="muted">{len(s['steps'])} steps. Go at your own pace. It’s fine to come back to a step as many times as you need.</p>
    </div>
    <ol class="steps">{steps_html}
    </ol>
  </section>

  <section class="wrap practice">
    <div class="practice-card together">
      <p class="tag">In session</p>
      <h2>Let’s practise together</h2>
      <p>{escape(s['together'])}</p>
    </div>
    <div class="practice-card home">
      <p class="tag">Between sessions</p>
      <h2>Take it home</h2>
      <ul class="checklist">{home_items}</ul>
      <p class="muted small">Ticks are saved on this device only.</p>
    </div>
  </section>
{notes}
{pager}
</main>

<div class="guide" role="dialog" aria-modal="true" aria-labelledby="guide-title" hidden>
  <div class="guide-panel">
    <div class="guide-top">
      <p class="guide-count" aria-live="polite"></p>
      <button type="button" class="guide-close" aria-label="Close step-by-step view">×</button>
    </div>
    <div class="guide-progress" aria-hidden="true"><span></span></div>
    <div class="guide-stage"></div>
    <div class="guide-nav">
      <button type="button" class="btn btn-ghost" data-prev>Back</button>
      <button type="button" class="btn btn-primary" data-next>Next step</button>
    </div>
  </div>
</div>
{footer('../')}'''


def index_page():
    cards = ''
    for gk, (gname, gdesc) in G.items():
        items = [(i, s) for i, s in enumerate(SKILLS) if s['group'] == gk]
        cards += f'<div class="group"><div class="group-head"><h3>{escape(gname)}</h3><p>{escape(gdesc)}</p></div><div class="grid">'
        for i, s in items:
            cards += f'''<a class="skill-card" data-tags="{' '.join(slugify(x) for x in s['tags'])}" href="skills/{s['slug']}.html" style="--accent:{s['accent']};--accent-soft:{s['soft']}">
          <div class="skill-card-art">{s['hero']}</div>
          <div class="skill-card-body"><span class="num">{i+1:02d}</span><h4>{escape(s['title'])}</h4><p>{escape(s['short'])}</p>{tag_pills(s['tags'])}
          <span class="go">{len(s['steps'])} steps <span aria-hidden="true">→</span></span></div></a>'''
        cards += '</div></div>'

    hero_art = svg(
        f'<rect width="320" height="200" rx="18" fill="{C["mint"]}"/><circle cx="262" cy="48" r="24" fill="{C["butter"]}"/>'
        + tree(46, 150, 1.25, C['forest']) + tree(286, 150, 1.05, C['moss']) + tree(250, 150, 0.8, C['forest'])
        + ground(150, C['fern']) + f'<path d="M100,200 Q150,170 200,150 T300,128" stroke="{C["sand"]}" stroke-width="18" fill="none"/>'
        + sprig(84, 168, 1.1) + sprig(214, 178, 0.9, C['moss'])
        + person(118, 182, 0.62, C['clay'], 'wave', 'happy') + person(190, 172, 0.58, C['sea'], 'point', 'calm', flip=True),
        'Two people walking together along a forest path', C['mint'])

    ladder = svg(
        stairs(30, 180, 5, 52, 28, C['fern'])
        + ''.join(t(56 + i * 52, 172 - (i + 1) * 28 + 16, n, 10, C['white'], 800) for i, n in enumerate(('notice', 'move', 'eat', 'breathe', 'harder')))
        + person(82, 124, 0.42, C['clay'], 'wave', 'happy') + flag(290, 40, C['sun']),
        'A staircase of practice: start with easier exercises like noticing and moving, and build up over time', C['cream'])

    return f'''{head(BRAND + ' · Skills we practise together', 'Illustrated, step-by-step guides to the skills we practise together in session.', '')}
<body class="home" style="--accent:{C['moss']};--accent-soft:#E3ECDF;--accent-text:#fff">
{header('', 'home')}
<main id="main">
  <section class="hero home-hero">
    <div class="wrap hero-inner">
      <div class="hero-text">
        <p class="eyebrow">Your skills library</p>
        <h1>Small skills, practised together, that help you live the way you want to.</h1>
        <p class="lede">Each page walks through one skill we practise in session, one step at a time, with pictures to help it stick.
        Come back to them whenever you need a refresher.</p>
        <div class="actions"><a class="btn btn-primary" href="#skills">Browse the skills</a><a class="btn btn-ghost" href="skills/dropping-anchor.html">Start with Dropping Anchor</a></div>
      </div>
      <figure class="hero-art">{hero_art}</figure>
    </div>
  </section>

  <section class="wrap how" id="how" aria-labelledby="how-h">
    <h2 id="how-h">How to use these pages</h2>
    <ol class="how-list">
      <li><span>1</span><div><h3>We practise in session first</h3><p>We’ll try each skill together, so you know how it feels before you use it on your own.</p></div></li>
      <li><span>2</span><div><h3>Follow the pictures, step by step</h3><p>Use “Walk me through it” to see one step at a time, full screen. Handy when your mind feels busy.</p></div></li>
      <li><span>3</span><div><h3>Start small and build up</h3><p>Practise when things are calm first, then use the skills in harder moments. Small and often beats big and rare.</p></div></li>
    </ol>
  </section>

  <section class="wrap" id="skills" aria-labelledby="skills-h">
    <div class="section-head">
      <h2 id="skills-h">The skills</h2>
      <p class="muted">Grouped by what they help with. Start with the foundations, or jump to whatever you need today.</p>
    </div>
    <div class="filters" role="group" aria-label="Filter skills by tag">
      <span class="filters-label">Show:</span>
      <button type="button" class="filter" data-filter="all" aria-pressed="true">All <span>{len(SKILLS)}</span></button>
      {''.join(f'<button type="button" class="filter{" filter-approach" if tg in APPROACH else ""}" data-filter="{slugify(tg)}" aria-pressed="false">{escape(tg)} <span>{sum(tg in x["tags"] for x in SKILLS)}</span></button>' for tg in TAG_ORDER)}
    </div>
    <p class="filter-status muted small" aria-live="polite"></p>
    {cards}
  </section>

  <section class="wrap ladder-sec">
    <figure class="hero-art">{ladder}</figure>
    <div>
      <p class="eyebrow">A gentle reminder</p>
      <h2>Every brain is different</h2>
      <p>Some skills will click straight away, and others will take time. What’s easy for one person can be hard for another, and that’s okay.
      We’ll go slowly, adapt each skill to suit you, and build up one small step at a time. Kindness towards yourself is part of the practice.</p>
    </div>
  </section>
</main>
{footer('')}'''


open(os.path.join(OUT, 'index.html'), 'w').write(index_page())
for i, s in enumerate(SKILLS):
    open(os.path.join(OUT, 'skills', s['slug'] + '.html'), 'w').write(skill_page(i, s))
print('built', len(SKILLS) + 1, 'pages')
