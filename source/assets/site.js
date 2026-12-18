// Understory · small enhancements: step-by-step guide, saved ticks and notes, print.
(function () {
  var store = {
    get: function (k) { try { return localStorage.getItem('understory:' + k); } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem('understory:' + k, v); } catch (e) {} }
  };

  // Saved checkboxes
  document.querySelectorAll('input[type=checkbox][data-key]').forEach(function (box) {
    box.checked = store.get(box.dataset.key) === '1';
    box.addEventListener('change', function () { store.set(box.dataset.key, box.checked ? '1' : '0'); });
  });

  // Saved notes
  document.querySelectorAll('textarea[data-key]').forEach(function (area) {
    var status = area.parentNode.querySelector('.saved');
    var timer;
    area.value = store.get(area.dataset.key) || '';
    area.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        store.set(area.dataset.key, area.value);
        if (status) { status.textContent = 'Saved on this device'; setTimeout(function () { status.textContent = ''; }, 1800); }
      }, 400);
    });
  });

  document.querySelectorAll('[data-print]').forEach(function (b) { b.addEventListener('click', function () { window.print(); }); });


  // Home page tag filters
  var filters = document.querySelectorAll('.filter');
  if (filters.length) {
    var status = document.querySelector('.filter-status');
    filters.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var f = btn.dataset.filter, shown = 0;
        filters.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        document.querySelectorAll('.skill-card').forEach(function (c) {
          var ok = f === 'all' || (' ' + c.dataset.tags + ' ').indexOf(' ' + f + ' ') > -1;
          c.hidden = !ok; if (ok) shown++;
        });
        document.querySelectorAll('.group').forEach(function (g) { g.hidden = !g.querySelector('.skill-card:not([hidden])'); });
        status.textContent = f === 'all' ? '' : 'Showing ' + shown + ' skill' + (shown === 1 ? '' : 's') + ' tagged “' + btn.firstChild.textContent.trim() + '”.';
      });
    });
  }

  // Emotion wheel
  var wheel = document.querySelector('svg.wheel');
  if (wheel) {
    var pathEl = document.querySelector('.wheel-path'), sayEl = document.querySelector('.wheel-say b');
    var pick = function (seg) {
      wheel.querySelectorAll('.seg.on').forEach(function (x) { x.classList.remove('on'); });
      var parts = seg.dataset.path.split(' › ');
      // light up the chosen slice and the slices it sits inside
      wheel.querySelectorAll('.seg').forEach(function (x) {
        var p = x.dataset.path;
        if (seg.dataset.path === p || seg.dataset.path.indexOf(p + ' › ') === 0) x.classList.add('on');
      });
      wheel.classList.add('has-pick');
      pathEl.textContent = parts.join(' → ');
      sayEl.textContent = parts[parts.length - 1].toLowerCase();
    };
    wheel.querySelectorAll('.seg').forEach(function (seg) {
      seg.addEventListener('click', function () { pick(seg); });
      seg.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(seg); } });
    });
    var clear = document.querySelector('[data-wheel-clear]');
    if (clear) clear.addEventListener('click', function () {
      wheel.classList.remove('has-pick');
      wheel.querySelectorAll('.seg.on').forEach(function (x) { x.classList.remove('on'); });
      pathEl.textContent = 'Nothing chosen yet'; sayEl.textContent = '…';
    });
  }

  // Guided step-by-step mode
  var guide = document.querySelector('.guide');
  var opener = document.querySelector('[data-guide]');
  if (!guide || !opener) return;
  var steps = Array.prototype.slice.call(document.querySelectorAll('.steps .step'));
  var stage = guide.querySelector('.guide-stage');
  var count = guide.querySelector('.guide-count');
  var bar = guide.querySelector('.guide-progress span');
  var prev = guide.querySelector('[data-prev]');
  var next = guide.querySelector('[data-next]');
  var close = guide.querySelector('.guide-close');
  var i = 0, lastFocus = null;

  function render() {
    var s = steps[i];
    stage.innerHTML = '';
    stage.appendChild(s.querySelector('.step-art').cloneNode(true));
    var body = s.querySelector('.step-body').cloneNode(true);
    var h = body.querySelector('h3'); if (h) h.id = 'guide-title';
    stage.appendChild(body);
    stage.classList.remove('anim'); void stage.offsetWidth; stage.classList.add('anim');
    count.textContent = 'Step ' + (i + 1) + ' of ' + steps.length;
    bar.style.width = ((i + 1) / steps.length * 100) + '%';
    prev.disabled = i === 0;
    next.textContent = i === steps.length - 1 ? 'Finish' : 'Next step';
  }
  function open() { lastFocus = document.activeElement; i = 0; render(); guide.hidden = false; document.body.style.overflow = 'hidden'; next.focus(); }
  function shut() { guide.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); }

  opener.addEventListener('click', open);
  close.addEventListener('click', shut);
  prev.addEventListener('click', function () { if (i > 0) { i--; render(); } });
  next.addEventListener('click', function () { if (i < steps.length - 1) { i++; render(); } else { shut(); } });
  guide.addEventListener('click', function (e) { if (e.target === guide) shut(); });
  document.addEventListener('keydown', function (e) {
    if (guide.hidden) return;
    if (e.key === 'Escape') shut();
    else if (e.key === 'ArrowRight') next.click();
    else if (e.key === 'ArrowLeft') prev.click();
    else if (e.key === 'Tab') { // keep focus inside the dialog
      var f = guide.querySelectorAll('button:not([disabled])');
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    }
  });
})();

/* ───────── Core values sort ───────── */
(function () {
  var root = document.querySelector('[data-vsort]');
  var dataEl = document.getElementById('vsort-data');
  if (!root || !dataEl) return;
  var KEY = 'understory:vsort';
  var BASE = JSON.parse(dataEl.textContent);
  var st;
  function fresh() { return { stage: 1, i: 0, custom: [], pile: {}, ten: [], top: [], notes: {} }; }
  try { st = JSON.parse(localStorage.getItem(KEY)) || fresh(); } catch (e) { st = fresh(); }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function all() { return BASE.concat(st.custom); }
  function desc(n) { var v = all().filter(function (x) { return x.n === n; })[0]; return v ? v.d : ''; }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]; }); }
  function inPile(p) { return all().filter(function (v) { return st.pile[v.n] === p; }).map(function (v) { return v.n; }); }
  function steps(n) {
    var labels = ['Sort', 'Narrow to 10', 'Top 5', 'My values'];
    return '<ol class="vs-steps">' + labels.map(function (l, k) { return '<li class="' + (k + 1 === n ? 'on' : k + 1 < n ? 'done' : '') + '">' + l + '</li>'; }).join('') + '</ol>';
  }
  function pool2() {
    var v = inPile('very');
    if (v.length < 5) v = v.concat(inPile('imp'));
    return v;
  }
  function go(stage) {
    st.stage = stage;
    if (stage === 2) {
      var p = pool2();
      st.ten = st.ten.filter(function (n) { return p.indexOf(n) > -1; });
      if (p.length <= 10) { st.ten = p.slice(); st.stage = 3; }
    }
    if (st.stage === 3) {
      st.top = st.top.filter(function (n) { return st.ten.indexOf(n) > -1; });
      if (st.ten.length <= 1) { st.top = st.ten.slice(); st.stage = 4; }
    }
    save(); render();
    root.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function render() {
    var list = all(), h = '';
    if (st.stage === 1) {
      if (st.i >= list.length) { go(2); return; }
      var v = list[st.i];
      h = steps(1) +
        '<div class="vs-progress"><span style="width:' + (st.i / list.length * 100) + '%"></span></div>' +
        '<p class="vs-count">Card ' + (st.i + 1) + ' of ' + list.length + '</p>' +
        '<div class="vs-card anim"><h3>' + esc(v.n) + '</h3><p>' + esc(v.d) + '</p></div>' +
        '<div class="vs-choices">' +
        '<button type="button" class="btn vs-very" data-pick="very">Very important</button>' +
        '<button type="button" class="btn vs-imp" data-pick="imp">Important</button>' +
        '<button type="button" class="btn vs-less" data-pick="less">Less important</button></div>' +
        '<div class="vs-foot"><button type="button" class="vs-link" data-back ' + (st.i === 0 ? 'disabled' : '') + '>← Back</button>' +
        '<form class="vs-add" data-add><label>Missing one? <input type="text" maxlength="30" placeholder="Add your own value"></label><button type="submit" class="vs-link">Add</button></form>' +
        '<button type="button" class="vs-link" data-skip>Finish sorting</button></div>';
    } else if (st.stage === 2) {
      var p = pool2();
      h = steps(2) + '<h3 class="vs-h">Keep the ten that feel most like you</h3><p class="muted">Tap to keep or let go. <b>' + st.ten.length + ' of 10</b> chosen.</p>' +
        '<div class="vs-chips">' + p.map(function (n) { var on = st.ten.indexOf(n) > -1; return '<button type="button" class="vs-chip' + (on ? ' on' : '') + '" aria-pressed="' + on + '" data-ten="' + esc(n) + '" title="' + esc(desc(n)) + '">' + esc(n) + '</button>'; }).join('') + '</div>' +
        '<div class="vs-foot"><button type="button" class="vs-link" data-goto="1">← Back to sorting</button><button type="button" class="btn btn-primary" data-goto="3" ' + (st.ten.length < 1 ? 'disabled' : '') + '>Next: pick my top 5</button></div>';
    } else if (st.stage === 3) {
      var need = Math.min(5, st.ten.length);
      h = steps(3) + '<h3 class="vs-h">Tap your values in order, most important first</h3><p class="muted"><b>' + st.top.length + ' of ' + need + '</b> chosen. Tap again to undo.</p>' +
        '<div class="vs-chips">' + st.ten.map(function (n) { var k = st.top.indexOf(n); return '<button type="button" class="vs-chip' + (k > -1 ? ' on' : '') + '" data-top="' + esc(n) + '">' + (k > -1 ? '<b>' + (k + 1) + '</b> ' : '') + esc(n) + '</button>'; }).join('') + '</div>' +
        '<div class="vs-foot"><button type="button" class="vs-link" data-goto="2">← Back</button><button type="button" class="btn btn-primary" data-goto="4" ' + (st.top.length < need ? 'disabled' : '') + '>See my core values</button></div>';
    } else {
      h = steps(4) + '<h3 class="vs-h">My core values</h3><p class="muted">For each one, write one small thing you could do this week that would show it.</p>' +
        '<ol class="vs-result">' + st.top.map(function (n, k) {
          return '<li><span class="vs-rank">' + (k + 1) + '</span><div><h4>' + esc(n) + '</h4><p>' + esc(desc(n)) + '</p>' +
            '<label class="vs-note">One small step this week<textarea rows="2" data-note="' + esc(n) + '">' + esc(st.notes[n] || '') + '</textarea></label></div></li>';
        }).join('') + '</ol>' +
        '<div class="vs-foot"><button type="button" class="vs-link" data-goto="3">← Change order</button>' +
        '<span><button type="button" class="btn btn-ghost" data-print>Print my values</button> <button type="button" class="btn btn-ghost" data-restart>Start again</button></span></div>';
    }
    root.innerHTML = h;
  }
  root.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b || b.disabled) return;
    var list = all();
    if (b.dataset.pick) { st.pile[list[st.i].n] = b.dataset.pick; st.i++; save(); render(); }
    else if (b.hasAttribute('data-back')) { if (st.i > 0) { st.i--; save(); render(); } }
    else if (b.hasAttribute('data-skip')) { go(2); }
    else if (b.dataset.goto) { var g = +b.dataset.goto; if (g === 1) { st.stage = 1; st.i = Math.min(st.i, list.length - 1); save(); render(); } else go(g); }
    else if (b.dataset.ten) {
      var n = b.dataset.ten, k = st.ten.indexOf(n);
      if (k > -1) st.ten.splice(k, 1); else if (st.ten.length < 10) st.ten.push(n);
      save(); render();
    }
    else if (b.dataset.top) {
      var m = b.dataset.top, j = st.top.indexOf(m), need = Math.min(5, st.ten.length);
      if (j > -1) st.top.splice(j, 1); else if (st.top.length < need) st.top.push(m);
      save(); render();
    }
    else if (b.hasAttribute('data-print')) { window.print(); }
    else if (b.hasAttribute('data-restart')) { st = fresh(); save(); render(); }
  });
  root.addEventListener('submit', function (e) {
    if (!e.target.hasAttribute('data-add')) return;
    e.preventDefault();
    var inp = e.target.querySelector('input'), n = inp.value.trim();
    if (!n || all().some(function (v) { return v.n.toLowerCase() === n.toLowerCase(); })) { inp.value = ''; return; }
    st.custom.push({ n: n, d: 'My own value' });
    save(); render();
  });
  root.addEventListener('input', function (e) {
    if (e.target.dataset && e.target.dataset.note) { st.notes[e.target.dataset.note] = e.target.value; save(); }
  });
  render();
})();

/* ───────── Triangle of love ───────── */
(function () {
  var root = document.querySelector('[data-love]');
  var dataEl = document.getElementById('love-data');
  if (!root || !dataEl) return;
  var TYPES = JSON.parse(dataEl.textContent);
  var KEY = 'understory:love';
  var st;
  try { st = JSON.parse(localStorage.getItem(KEY)); } catch (e) {}
  if (!st || !st.now) st = { mode: 'now', now: { i: 5, p: 5, c: 5 }, hope: null };
  var CX = 160, CY = 150, R = 110;
  function pts(v) {
    return [[v.i, -90], [v.p, 150], [v.c, 30]].map(function (q) {
      var a = q[1] * Math.PI / 180, r = R * Math.max(q[0], 0.15) / 10;
      return (CX + r * Math.cos(a)).toFixed(1) + ',' + (CY + r * Math.sin(a)).toFixed(1);
    }).join(' ');
  }
  function kind(v) { return (v.i >= 6 ? 'I' : '') + (v.p >= 6 ? 'P' : '') + (v.c >= 6 ? 'C' : ''); }
  var names = { i: 'intimacy', p: 'passion', c: 'commitment' };
  function render() {
    var cur = st.mode === 'hope' ? (st.hope || st.now) : st.now;
    root.querySelectorAll('input[data-k]').forEach(function (inp) { inp.value = cur[inp.dataset.k]; inp.nextElementSibling.textContent = cur[inp.dataset.k]; });
    root.querySelectorAll('.love-tab').forEach(function (b) { var on = b.dataset.mode === st.mode; b.classList.toggle('on', on); b.setAttribute('aria-selected', on); });
    root.querySelector('.tri-now').setAttribute('points', pts(st.now));
    var h = root.querySelector('.tri-hope');
    if (st.hope) { h.setAttribute('points', pts(st.hope)); h.style.display = ''; } else { h.style.display = 'none'; }
    var t = TYPES[kind(cur)];
    root.querySelector('.love-kind').textContent = (st.mode === 'hope' ? 'What I’d like: ' : 'Closest to: ') + t[0];
    root.querySelector('.love-desc').textContent = t[1];
    var gap = '';
    if (st.hope) {
      var best = null, d = 0;
      ['i', 'p', 'c'].forEach(function (k) { var g = st.hope[k] - st.now[k]; if (g > d) { d = g; best = k; } });
      gap = best ? 'The biggest gap is in ' + names[best] + ' (' + st.now[best] + ' now, ' + st.hope[best] + ' hoped for). That could be a good place to start.' : 'Your hoped-for shape is close to how things are now.';
    }
    root.querySelector('.love-gap').textContent = gap;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  root.addEventListener('input', function (e) {
    var k = e.target.dataset && e.target.dataset.k; if (!k) return;
    if (st.mode === 'hope') { if (!st.hope) st.hope = { i: st.now.i, p: st.now.p, c: st.now.c }; st.hope[k] = +e.target.value; }
    else st.now[k] = +e.target.value;
    save(); render();
  });
  root.addEventListener('click', function (e) {
    var b = e.target.closest('.love-tab'); if (!b) return;
    st.mode = b.dataset.mode;
    if (st.mode === 'hope' && !st.hope) st.hope = { i: st.now.i, p: st.now.p, c: st.now.c };
    save(); render();
  });
  render();
})();

/* ───────── Comfort, stretch and panic zones ───────── */
(function () {
  var root = document.querySelector('[data-zones]');
  if (!root) return;
  var KEY = 'understory:zones';
  var INFO = {
    comfort: ['Comfort zone', 'Familiar, safe and easy.', ['Calm, relaxed, maybe a bit bored', 'You know what to expect', 'Little effort needed'], 'Rest here on purpose to recharge. When you feel ready, look for one small step out into stretch.'],
    stretch: ['Stretch zone', 'New and a bit uncomfortable, but manageable. This is where growth happens.', ['Nervous, curious or excited', 'Heart a little faster, but you can still think', 'You can choose what to do next'], 'Make room for the wobble: breathe, name the feeling, and remember why it matters to you. Keep steps small and doable.'],
    panic: ['Panic zone', 'Too much at once. Your body’s alarm takes over.', ['Racing heart, shaky, short of breath', 'Mind goes blank or spins', 'Strong urge to escape or freeze'], 'Step back. Drop anchor and ground yourself, then return towards comfort. Next time, break the step into something smaller.']
  };
  var st;
  try { st = JSON.parse(localStorage.getItem(KEY)); } catch (e) {}
  if (!st || !st.items) st = { sel: 'stretch', items: [] };
  var lastTo = 'stretch';
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  function render() {
    var z = INFO[st.sel];
    root.querySelector('.zi-name').textContent = z[0];
    root.querySelector('.zi-feel').textContent = z[1];
    var ul = root.querySelector('.zi-signs'); ul.innerHTML = '';
    z[2].forEach(function (s) { var li = document.createElement('li'); li.textContent = s; ul.appendChild(li); });
    root.querySelector('.zi-help').textContent = z[3];
    root.querySelector('.zones-info').dataset.z = st.sel;
    root.querySelectorAll('.zr').forEach(function (c) { c.classList.toggle('dim', c.dataset.z !== st.sel); });
    ['comfort', 'stretch', 'panic'].forEach(function (k) {
      var list = root.querySelector('[data-list="' + k + '"] ul'); list.innerHTML = '';
      st.items.forEach(function (it, i) {
        if (it.z !== k) return;
        var li = document.createElement('li');
        var span = document.createElement('span'); span.textContent = it.t; li.appendChild(span);
        var b = document.createElement('button'); b.type = 'button'; b.className = 'zx'; b.dataset.i = i; b.setAttribute('aria-label', 'Remove ' + it.t); b.textContent = '×';
        li.appendChild(b); list.appendChild(li);
      });
      if (!list.children.length) { var e = document.createElement('li'); e.className = 'empty'; e.textContent = 'Nothing here yet'; list.appendChild(e); }
    });
  }
  root.addEventListener('click', function (e) {
    var c = e.target.closest('.zr'); if (c) { st.sel = c.dataset.z; save(); render(); return; }
    var p = e.target.closest('.zp'); if (p) { lastTo = p.dataset.to; return; }
    var x = e.target.closest('.zx'); if (x) { st.items.splice(+x.dataset.i, 1); save(); render(); }
  });
  root.addEventListener('keydown', function (e) {
    var c = e.target.closest && e.target.closest('.zr');
    if (c && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); st.sel = c.dataset.z; save(); render(); }
  });
  root.addEventListener('submit', function (e) {
    e.preventDefault();
    var to = (e.submitter && e.submitter.dataset.to) || lastTo;
    var inp = root.querySelector('.zones-add input'), v = inp.value.trim();
    if (!v) { inp.focus(); return; }
    st.items.push({ t: v, z: to }); st.sel = to; inp.value = ''; save(); render(); inp.focus();
  });
  render();
})();

/* ───────── Feel-good boost menu ───────── */
(function () {
  var root = document.querySelector('[data-happy]');
  var dataEl = document.getElementById('happy-data');
  if (!root || !dataEl) return;
  var TAGS = JSON.parse(dataEl.textContent);
  var KEY = 'understory:happy';
  var st;
  try { st = JSON.parse(localStorage.getItem(KEY)); } catch (e) {}
  if (!st || !st.on) st = { on: [], own: '' };
  var boxes = root.querySelectorAll('input[data-b]'), own = root.querySelector('[data-own]');
  function render() {
    var n = { D: 0, O: 0, S: 0, E: 0 };
    boxes.forEach(function (b) { var i = +b.dataset.b; b.checked = st.on.indexOf(i) > -1; if (b.checked) TAGS[i].split('').forEach(function (c) { n[c]++; }); });
    var missing = [];
    root.querySelectorAll('.hb-bar').forEach(function (bar) {
      var c = bar.dataset.c, segs = bar.querySelectorAll('em');
      segs.forEach(function (s, j) { s.classList.toggle('on', j < n[c]); });
      bar.querySelector('small').textContent = n[c] + ' / ' + segs.length;
      if (!n[c]) missing.push(bar.querySelector('span').textContent);
    });
    var msg = '';
    if (!st.on.length) msg = 'Tick a few ideas to build your menu.';
    else if (!missing.length) msg = 'Lovely: your menu touches all four.';
    else msg = 'Nothing yet for ' + missing.join(' and ') + '. Want to add one?';
    root.querySelector('.hb-msg').textContent = msg;
    own.value = st.own || '';
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} }
  root.addEventListener('change', function (e) {
    if (!e.target.dataset.b) return;
    var i = +e.target.dataset.b, k = st.on.indexOf(i);
    if (e.target.checked && k < 0) st.on.push(i); else if (!e.target.checked && k > -1) st.on.splice(k, 1);
    save(); render();
  });
  own.addEventListener('input', function () { st.own = own.value; save(); });
  render();
})();

/* ───────── Gaslighting signs check (nothing saved, on purpose) ───────── */
(function () {
  var root = document.querySelector('[data-gas]');
  if (!root) return;
  var boxes = root.querySelectorAll('input[data-g]');
  function render() {
    var n = 0; boxes.forEach(function (b) { if (b.checked) n++; });
    root.querySelector('.gs-count b').textContent = n;
    var msg = 'Tick any signs you’ve noticed.';
    if (n === 1 || n === 2) msg = 'Noticing is a good first step. One moment isn’t always gaslighting, so watch for whether it keeps happening.';
    else if (n >= 3) msg = 'Several signs together can point to a pattern. Your feelings make sense, and it isn’t your fault. This is worth talking through with someone you trust, or with me.';
    root.querySelector('.gs-msg').textContent = msg;
  }
  root.addEventListener('change', render);
  root.querySelector('[data-gas-clear]').addEventListener('click', function () { boxes.forEach(function (b) { b.checked = false; }); render(); });
  render();
})();

/* ───────── Generic pick list ("my list") ───────── */
document.querySelectorAll('[data-pick]').forEach(function (root) {
  var KEY = 'understory:pick:' + root.dataset.pick, save = root.dataset.save === '1';
  var st = null;
  if (save) { try { st = JSON.parse(localStorage.getItem(KEY)); } catch (e) {} }
  if (!st || !st.on) st = { on: [], own: '' };
  var boxes = root.querySelectorAll('input[data-p]'), mine = root.querySelector('.pk-mine'), own = root.querySelector('[data-own]');
  function store() { if (save) { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} } }
  function render() {
    mine.innerHTML = '';
    boxes.forEach(function (b) {
      b.checked = st.on.indexOf(+b.dataset.p) > -1;
      if (b.checked) { var li = document.createElement('li'); li.textContent = b.dataset.name; mine.appendChild(li); }
    });
    if (st.own) { var li = document.createElement('li'); li.textContent = st.own; li.className = 'pk-ownli'; mine.appendChild(li); }
    if (!mine.children.length) { var e = document.createElement('li'); e.className = 'pk-empty'; e.textContent = mine.dataset.empty; mine.appendChild(e); }
    own.value = st.own || '';
  }
  root.addEventListener('change', function (e) {
    if (!e.target.dataset.p) return;
    var i = +e.target.dataset.p, k = st.on.indexOf(i);
    if (e.target.checked && k < 0) st.on.push(i); else if (!e.target.checked && k > -1) st.on.splice(k, 1);
    store(); render();
  });
  own.addEventListener('change', function () { st.own = own.value.trim(); store(); render(); });
  render();
});

/* ───────── Generic fill-in writer ───────── */
document.querySelectorAll('[data-writer]').forEach(function (root) {
  var KEY = 'understory:write:' + root.dataset.writer, save = root.dataset.save === '1';
  var st = {};
  if (save) { try { st = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { st = {}; } }
  var fields = root.querySelectorAll('[data-w]'), pv = root.querySelector('[data-preview]');
  function render() {
    if (!pv) return;
    var parts = [];
    fields.forEach(function (f) { if (f.value.trim()) parts.push(f.value.trim()); });
    pv.textContent = parts.length ? parts.join(pv.dataset.join || ' ') : 'Your words will appear here as you write.';
    pv.classList.toggle('wr-empty', !parts.length);
  }
  fields.forEach(function (f) {
    f.value = st[f.dataset.w] || '';
    f.addEventListener('input', function () { st[f.dataset.w] = f.value; if (save) { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) {} } render(); });
  });
  render();
});

/* ───────── Breathe-along pacer ───────── */
document.querySelectorAll('[data-breathe]').forEach(function (root) {
  var circle = root.querySelector('.br-circle'), cue = root.querySelector('.br-cue'), btn = root.querySelector('[data-br-toggle]');
  var pace = root.querySelector('[data-pace]'), count = root.querySelector('.br-count b');
  var timer = null, n = 0;
  function phase(inhale) {
    var p = pace.value.split(','), secs = +(inhale ? p[0] : p[1]);
    circle.style.transitionDuration = secs + 's';
    circle.classList.toggle('br-in', inhale);
    cue.textContent = inhale ? 'Breathe in through your nose…' : 'Breathe out slowly through pursed lips…';
    timer = setTimeout(function () { if (!inhale) { n++; count.textContent = n; } phase(!inhale); }, secs * 1000);
  }
  function stop() { clearTimeout(timer); timer = null; circle.classList.remove('br-in'); circle.style.transitionDuration = '1s'; cue.textContent = 'Nice work. Breathe normally for a moment.'; btn.textContent = 'Start'; }
  btn.addEventListener('click', function () { if (timer) { stop(); } else { n = 0; count.textContent = 0; btn.textContent = 'Stop'; phase(true); } });
  pace.addEventListener('change', function () { if (timer) { clearTimeout(timer); phase(true); } });
});

/* ── Colour your feelings: body map ── */
document.querySelectorAll('[data-bodymap]').forEach(function (root) {
  var key = 'understory:bodymap:' + root.dataset.bodymap, state = {}, active = null;
  try { state = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) { state = {}; }
  var sw = root.querySelectorAll('[data-feel]'), regions = root.querySelectorAll('[data-region]'), legend = root.querySelector('.bm-legend');
  function nameOf(b) { var i = b.querySelector('input'); return i ? (i.value.trim() || 'My own') : b.dataset.feel; }
  function colOf(f) { var c = null; sw.forEach(function (b) { if (b.dataset.feel === f) c = b.dataset.col; }); return c; }
  function render() {
    regions.forEach(function (r) { var f = state[r.dataset.region]; r.style.fill = f && colOf(f) ? colOf(f) : '#FFFFFF'; });
    var by = {};
    Object.keys(state).forEach(function (reg) { (by[state[reg]] = by[state[reg]] || []).push(reg); });
    legend.innerHTML = '';
    var any = false;
    sw.forEach(function (b) {
      var f = b.dataset.feel; if (!by[f]) return; any = true;
      var li = document.createElement('li'), dot = document.createElement('span');
      dot.className = 'bm-dot'; dot.style.background = b.dataset.col;
      li.appendChild(dot); li.appendChild(document.createTextNode(nameOf(b) + ': ' + by[f].join(', ')));
      legend.appendChild(li);
    });
    if (!any) { var li = document.createElement('li'); li.className = 'muted'; li.textContent = legend.dataset.empty; legend.appendChild(li); }
    try { localStorage.setItem(key, JSON.stringify(state)); } catch (e) {}
  }
  sw.forEach(function (b) {
    b.addEventListener('click', function (ev) {
      if (ev.target.tagName === 'INPUT') return;
      active = b.dataset.feel; sw.forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
    });
    var inp = b.querySelector('input');
    if (inp) {
      var k2 = key + ':own'; inp.value = localStorage.getItem(k2) || '';
      inp.addEventListener('focus', function () { b.click(); });
      inp.addEventListener('input', function () { try { localStorage.setItem(k2, inp.value); } catch (e) {} render(); });
    }
  });
  function paint(r) {
    if (!active) { root.querySelector('.bm-hint').textContent = 'First choose a feeling colour, then tap the body.'; return; }
    if (active === 'erase') delete state[r.dataset.region]; else state[r.dataset.region] = active;
    render();
  }
  regions.forEach(function (r) {
    r.addEventListener('click', function () { paint(r); });
    r.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); paint(r); } });
  });
  root.querySelector('[data-bm-clear]').addEventListener('click', function () { state = {}; render(); });
  render();
});

/* ── Doodle pad ── */
document.querySelectorAll('[data-doodle]').forEach(function (root) {
  var cv = root.querySelector('canvas'), ctx = cv.getContext('2d'), col = '#3E7C8C', drawing = false, last = null;
  var size = root.querySelector('[data-size]'), prompt = root.querySelector('.dd-prompt'), prompts = JSON.parse(root.dataset.prompts), pi = -1;
  function bg() { ctx.fillStyle = '#FFFFFF'; ctx.fillRect(0, 0, cv.width, cv.height); }
  bg();
  function pos(e) { var r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * cv.width / r.width, y: (e.clientY - r.top) * cv.height / r.height }; }
  cv.addEventListener('pointerdown', function (e) { drawing = true; last = pos(e); cv.setPointerCapture(e.pointerId); ctx.beginPath(); ctx.fillStyle = col; ctx.arc(last.x, last.y, size.value / 2, 0, 6.3); ctx.fill(); });
  cv.addEventListener('pointermove', function (e) {
    if (!drawing) return; var p = pos(e);
    ctx.strokeStyle = col; ctx.lineWidth = size.value; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    ctx.beginPath(); ctx.moveTo(last.x, last.y); ctx.lineTo(p.x, p.y); ctx.stroke(); last = p;
  });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (n) { cv.addEventListener(n, function () { drawing = false; }); });
  root.querySelectorAll('[data-col]').forEach(function (b) {
    b.addEventListener('click', function () { col = b.dataset.col; root.querySelectorAll('[data-col]').forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); }); });
  });
  root.querySelector('[data-dd-prompt]').addEventListener('click', function () { pi = (pi + 1) % prompts.length; prompt.textContent = prompts[pi]; });
  root.querySelector('[data-dd-clear]').addEventListener('click', bg);
  root.querySelector('[data-dd-save]').addEventListener('click', function () {
    var a = document.createElement('a'); a.download = 'my-doodle.png'; a.href = cv.toDataURL('image/png'); document.body.appendChild(a); a.click(); a.remove();
  });
});

/* ── Slow-down beat ── */
document.querySelectorAll('[data-pulse]').forEach(function (root) {
  var dot = root.querySelector('.pl-dot'), btn = root.querySelector('[data-pl-toggle]'), start = root.querySelector('[data-pl-start]');
  var snd = root.querySelector('[data-pl-sound]'), bpmOut = root.querySelector('.pl-bpm b'), cue = root.querySelector('.pl-cue');
  var timer = null, t0 = 0, from = 90, ac = null, TARGET = 60, MINS = 3;
  function tick() {
    if (snd.checked) {
      try {
        ac = ac || new (window.AudioContext || window.webkitAudioContext)();
        var o = ac.createOscillator(), g = ac.createGain(); o.type = 'sine'; o.frequency.value = 196;
        g.gain.setValueAtTime(0.0001, ac.currentTime); g.gain.exponentialRampToValueAtTime(0.12, ac.currentTime + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, ac.currentTime + 0.25);
        o.connect(g); g.connect(ac.destination); o.start(); o.stop(ac.currentTime + 0.3);
      } catch (e) {}
    }
    dot.classList.remove('pl-on'); void dot.offsetWidth; dot.classList.add('pl-on');
  }
  function beat() {
    var mins = (Date.now() - t0) / 60000, k = Math.min(1, mins / MINS), bpm = Math.round(from + (TARGET - from) * k);
    bpmOut.textContent = bpm;
    cue.textContent = k < 1 ? 'Tap, hum or sway along. Let your body follow as it slows.' : 'You’ve reached a slow, steady beat. Stay here as long as you like.';
    tick(); timer = setTimeout(beat, 60000 / bpm);
  }
  function stop() { clearTimeout(timer); timer = null; btn.textContent = 'Start'; cue.textContent = 'Notice how your body feels now.'; }
  btn.addEventListener('click', function () { if (timer) { stop(); } else { from = +start.value; t0 = Date.now(); btn.textContent = 'Stop'; beat(); } });
});

/* ── Importance / confidence rulers ── */
document.querySelectorAll('[data-ruler]').forEach(function (root) {
  var key = 'understory:ruler:' + root.dataset.ruler, st = {};
  try { st = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) { st = {}; }
  var what = root.querySelector('[data-rl-what]');
  if (st.what) what.value = st.what;
  var Q = {
    imp: function (v) { return v === 0 ? 'That’s okay. What would need to happen for it to matter even a little?' : 'Why a ' + v + ' and not a ' + Math.max(0, v - 3) + '? Those are your own reasons. And what might move it to ' + Math.min(10, v + 1) + '?'; },
    conf: function (v) { return v === 0 ? 'That’s okay. What would help you feel even a little more able?' : 'Why a ' + v + ' and not a ' + Math.max(0, v - 3) + '? What has helped you make a hard change before? What would move it to ' + Math.min(10, v + 1) + '?'; }
  };
  function save() { try { localStorage.setItem(key, JSON.stringify(st)); } catch (e) {} }
  root.querySelectorAll('[data-rl]').forEach(function (r) {
    var k = r.dataset.rl, out = root.querySelector('[data-rl-out="' + k + '"]'), q = root.querySelector('[data-rl-q="' + k + '"]');
    if (st[k] != null) r.value = st[k];
    function upd() { var v = +r.value; out.textContent = v; q.textContent = Q[k](v); st[k] = v; save(); }
    r.addEventListener('input', upd); upd();
  });
  what.addEventListener('input', function () { st.what = what.value; save(); });
});

/* ── Drawing prompt deck ── */
document.querySelectorAll('[data-deck]').forEach(function (root) {
  var P = JSON.parse(root.dataset.prompts), key = 'understory:deck:' + root.dataset.deck, mine = [], cur = -1, order = [];
  try { mine = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) { mine = []; }
  var n = root.querySelector('.dk-n'), t = root.querySelector('.dk-t'), p = root.querySelector('.dk-p'), q = root.querySelector('.dk-q'), list = root.querySelector('.dk-mine');
  function shuffle() { order = P.map(function (_, i) { return i; }); for (var i = order.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var x = order[i]; order[i] = order[j]; order[j] = x; } }
  function render() {
    list.innerHTML = '';
    if (!mine.length) { var e = document.createElement('li'); e.className = 'muted'; e.textContent = list.dataset.empty; list.appendChild(e); }
    mine.forEach(function (i) {
      var li = document.createElement('li'), b = document.createElement('b'), x = document.createElement('button');
      b.textContent = P[i].t; li.appendChild(b); li.appendChild(document.createTextNode(' ' + P[i].p));
      x.type = 'button'; x.className = 'dk-x'; x.setAttribute('aria-label', 'Remove'); x.textContent = '×';
      x.addEventListener('click', function () { mine = mine.filter(function (k) { return k !== i; }); save(); });
      li.appendChild(x); list.appendChild(li);
    });
  }
  function save() { try { localStorage.setItem(key, JSON.stringify(mine)); } catch (e) {} render(); }
  root.querySelector('[data-dk-next]').addEventListener('click', function () {
    if (!order.length) shuffle();
    cur = order.shift();
    n.textContent = 'Prompt ' + (P.length - order.length) + ' of ' + P.length;
    t.textContent = P[cur].t; p.textContent = P[cur].p; q.textContent = 'Afterwards: ' + P[cur].q;
    this.textContent = 'Another prompt';
  });
  root.querySelector('[data-dk-save]').addEventListener('click', function () { if (cur >= 0 && mine.indexOf(cur) < 0) { mine.push(cur); save(); } });
  render();
});
