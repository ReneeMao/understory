"""Reusable interactive blocks: a pick list ('my list') and a fill-in writer."""
from html import escape


def section(sid, title, intro, inner, credit=''):
    cr = f'<p class="love-credit">{credit}</p>' if credit else ''
    return f'''
  <section class="wrap pick-sec" id="{sid}" aria-labelledby="{sid}-h">
    <div class="section-head">
      <h2 id="{sid}-h">{title}</h2>
      <p class="muted">{intro}</p>
    </div>
    {inner}
    {cr}
  </section>'''


def pick(pid, groups, side_title='My list', empty='Tick a few to build your list.', own_label='Add my own', own_ph='e.g. …', save=True):
    """groups: list of (heading or '', [(name, desc), ...])."""
    i = 0
    cols = ''
    for head, items in groups:
        lis = ''
        for name, desc in items:
            d = f'<span>{desc}</span>' if desc else ''
            lis += f'<li><label><input type="checkbox" data-p="{i}" data-name="{escape(name)}"><span class="pk-txt"><b>{name}</b>{d}</span></label></li>'
            i += 1
        h = f'<h3 class="pk-h">{head}</h3>' if head else ''
        cols += f'{h}<ul class="pk-list">{lis}</ul>'
    return f'''<div class="pick card-soft" data-pick="{pid}" data-save="{1 if save else 0}">
      <div class="pk-main">{cols}</div>
      <div class="pk-side">
        <h3>{side_title}</h3>
        <ol class="pk-mine" data-empty="{escape(empty)}"></ol>
        <label class="hb-own">{own_label}<input type="text" maxlength="80" data-own placeholder="{escape(own_ph)}"></label>
        <button type="button" class="btn btn-ghost pk-print" data-print>Print my list</button>
      </div>
    </div>'''


def writer(wid, fields, preview_title='', preview_join=' ', save=True):
    """fields: list of (key, label, hint, placeholder). A preview stitches the answers together."""
    rows = ''.join(
        f'<label class="wr-row"><span class="wr-l"><b>{label}</b>{f"<small>{hint}</small>" if hint else ""}</span>'
        f'<textarea rows="2" data-w="{key}" placeholder="{escape(ph)}"></textarea></label>'
        for key, label, hint, ph in fields)
    pv = (f'<div class="wr-preview"><h3>{preview_title}</h3><p data-preview data-join="{escape(preview_join)}">'
          f'Your words will appear here as you write.</p><button type="button" class="btn btn-ghost" data-print>Print</button></div>') if preview_title else ''
    return f'<div class="writer card-soft" data-writer="{wid}" data-save="{1 if save else 0}"><div class="wr-rows">{rows}</div>{pv}</div>'
