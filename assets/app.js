(() => {
  const d = document, root = d.documentElement;
  root.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // theme
  d.querySelectorAll('[data-theme-toggle]').forEach(b => b.addEventListener('click', () => {
    const t = root.dataset.theme === 'dark' ? 'light' : 'dark';
    root.dataset.theme = t;
    try { localStorage.setItem('ntt-theme', t); } catch (e) {}
  }));

  // mobile menu
  const mb = d.querySelector('.menu-btn'), mn = d.getElementById('mnav');
  if (mb && mn) mb.addEventListener('click', () => {
    const open = mb.getAttribute('aria-expanded') === 'true';
    mb.setAttribute('aria-expanded', String(!open));
    mn.hidden = open;
    mb.innerHTML = open ? '<i class="ph ph-list" aria-hidden="true"></i>' : '<i class="ph ph-x" aria-hidden="true"></i>';
  });

  // reveal on scroll
  const rv = d.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('in'));

  // departures board
  const board = d.querySelector('.board');
  if (board) {
    const data = JSON.parse(d.getElementById('board-data').textContent);
    const W = { city: Math.max(...data.map(r => r[0].length)), code: 3 };
    const AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
    const paint = (el, text, w, animate) => {
      const s = text.toUpperCase().padEnd(w, ' ');
      if (!el.children.length || el.children.length !== w) {
        el.textContent = '';
        el.setAttribute('aria-label', text);
        for (let i = 0; i < w; i++) { const c = d.createElement('span'); c.className = 'ch'; c.setAttribute('aria-hidden', 'true'); el.appendChild(c); }
      }
      el.setAttribute('aria-label', text);
      [...el.children].forEach((c, i) => {
        const target = s[i];
        const set = ch => { c.textContent = ch === ' ' ? ' ' : ch; c.classList.toggle('sp', ch === ' '); };
        if (!animate) return set(target);
        if (target === ' ' && c.classList.contains('sp')) return;
        let n = target === ' ' ? 2 : 3 + Math.min(i, 6) + Math.floor(Math.random() * 3);
        const tick = () => {
          if (n-- <= 0) return set(target);
          set(AZ[Math.floor(Math.random() * 26)]);
          setTimeout(tick, 45);
        };
        tick();
      });
    };
    const rows = [...board.querySelectorAll('.b-row')];
    rows.forEach((r, i) => {
      paint(r.querySelector('.b-city'), data[i][0], W.city, false);
      paint(r.querySelector('.b-code'), data[i][1], W.code, false);
    });
    const clock = board.querySelector('.b-clock');
    const tz = () => { try { clock.textContent = 'POS ' + new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'America/Port_of_Spain' }).format(new Date()); } catch (e) {} };
    tz(); setInterval(tz, 20000);
    if (!reduce) {
      let next = rows.length, slot = 0;
      const shown = rows.map((_, i) => i);
      setInterval(() => {
        if (d.hidden) return;
        while (shown.includes(next % data.length)) next++;
        const k = next % data.length; next++;
        const r = rows[slot]; shown[slot] = k;
        const [city, code, why] = data[k];
        paint(r.querySelector('.b-city'), city, W.city, true);
        paint(r.querySelector('.b-code'), code, W.code, true);
        r.querySelector('.b-why').textContent = why;
        r.querySelector('a').href = 'contact.html?to=' + encodeURIComponent(city) + '#quote';
        slot = (slot + 1) % rows.length;
      }, 3200);
    }
  }

  // rail buttons
  const rail = d.querySelector('.rail');
  d.querySelectorAll('[data-rail]').forEach(b => b.addEventListener('click', () => {
    const card = rail.querySelector('.rail-card');
    rail.scrollBy({ left: (card.offsetWidth + 16) * +b.dataset.rail, behavior: reduce ? 'auto' : 'smooth' });
  }));

  // trip filters
  const chips = d.querySelectorAll('.chip');
  chips.forEach(c => c.addEventListener('click', () => {
    chips.forEach(x => x.setAttribute('aria-pressed', String(x === c)));
    let shown = 0;
    d.querySelectorAll('.trip-grid .trip').forEach(t => {
      const on = c.dataset.f === 'all' || t.dataset.region === c.dataset.f;
      t.hidden = !on; if (on) shown++;
    });
    d.querySelector('.empty').hidden = shown > 0;
  }));

  // quote form
  const f = d.getElementById('quote');
  if (f) {
    const q = new URLSearchParams(location.search);
    if (q.get('to')) f.to.value = q.get('to');
    if (q.get('type')) { const r = f.querySelector(`input[name=type][value="${q.get('type')}"]`); if (r) r.checked = true; }
    const today = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 10);
    f.d1.min = today; f.d2.min = today;
    f.d1.addEventListener('change', () => { f.d2.min = f.d1.value || today; });

    const syncStep = o => {
      const v = +o.value, row = o.parentElement;
      row.querySelector('[data-step="-1"]').disabled = v <= +o.dataset.min;
      row.querySelector('[data-step="1"]').disabled = v >= 9;
    };
    f.querySelectorAll('.stepper').forEach(s => {
      const o = s.querySelector('output');
      syncStep(o);
      s.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
        o.value = Math.min(9, Math.max(+o.dataset.min, +o.value + +b.dataset.step));
        syncStep(o);
      }));
    });

    const setErr = (id, msg) => {
      const el = d.getElementById(id + '-e'), box = el.closest('.f');
      el.textContent = msg || '';
      box.classList.toggle('bad', !!msg);
      f[id].setAttribute('aria-invalid', msg ? 'true' : 'false');
      if (msg) f[id].setAttribute('aria-describedby', id + '-e'); else f[id].removeAttribute('aria-describedby');
      return !msg;
    };
    const check = () => {
      let ok = true, first = null;
      const v = (id, msg) => { const good = setErr(id, msg); if (!good && !first) first = id; ok = ok && good; };
      v('to', f.to.value.trim() ? '' : 'Tell us where you want to go.');
      v('d1', !f.d1.value ? 'Pick a departure date.' : (f.d1.value < today ? 'That date has already passed.' : ''));
      v('d2', f.d2.value && f.d1.value && f.d2.value < f.d1.value ? 'Return must be after departure.' : '');
      v('n', f.n.value.trim().length > 1 ? '' : 'Please add your name.');
      v('p', (f.p.value.replace(/\D/g, '').length >= 7) ? '' : 'Add a phone number we can call.');
      v('e', !f.e.value || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.e.value) ? '' : 'That email does not look right.');
      if (first) f[first].focus();
      return ok;
    };
    ['to', 'd1', 'd2', 'n', 'p', 'e'].forEach(id => f[id].addEventListener('input', () => { if (f[id].getAttribute('aria-invalid') === 'true') check(); }));

    const done = d.querySelector('.done');
    f.parentElement.insertBefore(done, f);
    f.addEventListener('submit', ev => {
      ev.preventDefault();
      if (!check()) return;
      const btn = f.querySelector('[type=submit]');
      btn.disabled = true; btn.firstChild.textContent = 'Sending ';
      setTimeout(() => {
        const type = f.querySelector('input[name=type]:checked').parentElement.textContent.trim();
        const pax = ['ad', 'ch', 'inf'].map(id => +d.getElementById(id).value);
        const fmt = s => s ? new Date(s + 'T12:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'short' }) : '';
        done.querySelector('.ref').textContent = 'NTT-' + Math.floor(10000 + Math.random() * 89999);
        done.querySelector('.sum').textContent = `${type}: ${f.from.value.trim() || 'Port of Spain'} to ${f.to.value.trim()}, ${fmt(f.d1.value)}${f.d2.value ? ' to ' + fmt(f.d2.value) : ' one way'}. ${pax[0]} adult${pax[0] > 1 ? 's' : ''}${pax[1] ? ', ' + pax[1] + ' child' + (pax[1] > 1 ? 'ren' : '') : ''}${pax[2] ? ', ' + pax[2] + ' infant' + (pax[2] > 1 ? 's' : '') : ''}.`;
        done.hidden = false;
        f.hidden = true;
        btn.disabled = false; btn.firstChild.textContent = 'Send request ';
        done.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
        done.querySelector('h2').setAttribute('tabindex', '-1'); done.querySelector('h2').focus({ preventScroll: true });
      }, 700);
    });
    done.querySelector('.again').addEventListener('click', () => {
      f.reset(); f.querySelectorAll('output').forEach(o => { o.value = o.id === 'ad' ? 2 : 0; syncStep(o); });
      done.hidden = true; f.hidden = false; f.to.focus();
    });
  }
})();
