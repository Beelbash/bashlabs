{
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const views = $$('.view'), nav = document.getElementById('nav'), menu = document.getElementById('menu');
const names = { home: 'Bash Labs website', work: 'Work, Bash Labs', services: 'Services, Bash Labs', about: 'About, Bash Labs', choose: 'Why choose us, Bash Labs', contact: 'Contact, Bash Labs' };

const closeMenu = () => { nav.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); };
menu.addEventListener('click', () => menu.setAttribute('aria-expanded', String(nav.classList.toggle('open'))));
addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); } });

function show(first) {
  const want = location.hash.slice(1);
  if (want === 'main') return;
  const name = names[want] ? want : 'home';
  for (const v of views) v.hidden = v.dataset.view !== name;
  for (const a of $$('nav a')) a.hash === '#' + name ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current');
  document.title = names[name];
  closeMenu();
  if (first !== true) { scrollTo(0, 0); document.querySelector('.view:not([hidden]) h1').focus({ preventScroll: true }); }
}
addEventListener('hashchange', show);
// A link to the view already open changes no hash, so take the visitor back to its top.
document.addEventListener('click', e => {
  const a = e.target.closest('a[href^="#"]');
  if (!a) return;
  if (a.dataset.need) document.getElementById('n-' + a.dataset.need).checked = true;
  if (a.hash === location.hash && a.hash !== '#main') { closeMenu(); scrollTo(0, 0); }
});
show(true);

// Home hero: a wire from each card to the mascot, redrawn whenever the layout moves.
const scene = document.querySelector('.scene'), wires = scene.querySelector('.wires'), seat = scene.querySelector('.seat .m');
// Offsets, not client rects, so a card that is mid-animation still gets its resting position.
const box = el => {
  let x = 0, y = 0, n = el;
  while (n && n !== scene) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; }
  return { x, y, w: el.offsetWidth, h: el.offsetHeight };
};
const cards = $$('.card', scene), wide = () => getComputedStyle(wires).display !== 'none';
wires.innerHTML = cards.map((c, i) => '<path fill="none" stroke="#206FFC" stroke-width="2.5"/>' +
  `<path class="pulse" pathLength="100" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="5 95" style="animation-delay:${-i * 1.3}s"/>` +
  '<rect width="12" height="12" fill="#206FFC"/>').join('');
const draw = () => {
  const s = box(seat);
  if (!s.w || !wide()) return;
  cards.forEach((c, i) => {
    const r = box(c), left = r.x + r.w / 2 < s.x + s.w / 2, [fx, fy] = c.dataset.to.split(',').map(Number);
    const x1 = left ? r.x + r.w : r.x - 5, y1 = r.y + r.h / 2, x2 = s.x + s.w * fx, y2 = s.y + s.h * fy, k = (x2 - x1) * .5;
    const [line, pulse, end] = [...wires.children].slice(i * 3), d = `M${x1} ${y1}C${x1 + k} ${y1} ${x2 - k} ${y2} ${x2} ${y2}`;
    line.setAttribute('d', d); pulse.setAttribute('d', d);
    end.setAttribute('x', x1 - 6); end.setAttribute('y', y1 - 6);
  });
};

// The cards can be picked up and moved. They stay inside the hero, below the buttons.
const hero = scene.closest('.hero'), acts = hero.querySelector('.acts');
const place = (c, x, y) => {
  c.style.left = c.style.top = '';
  if (!wide()) return;
  const r = box(c), top = Math.min(r.y, acts.offsetTop + acts.offsetHeight + 12 - scene.offsetTop);
  const edge = (hero.offsetWidth - scene.offsetWidth) / 2, low = hero.offsetHeight - scene.offsetTop;
  const keep = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
  c.pos = [keep(x, 24 - edge - r.x, scene.offsetWidth + edge - 24 - r.x - r.w), keep(y, top - r.y, low - 16 - r.y - r.h)];
  c.style.left = c.pos[0] + 'px'; c.style.top = c.pos[1] + 'px';
};
let stack = 0;
for (const c of cards) {
  let from = null;
  c.addEventListener('pointerdown', e => {
    if (e.button || !wide()) return;
    const [x, y] = c.pos || [0, 0];
    from = [e.pageX - x, e.pageY - y];
    c.setPointerCapture(e.pointerId); c.classList.add('held'); c.style.zIndex = ++stack;
  });
  c.addEventListener('pointermove', e => { if (from) { place(c, e.pageX - from[0], e.pageY - from[1]); draw(); } });
  c.addEventListener('lostpointercapture', () => { from = null; c.classList.remove('held'); });
}
const wireWatch = new ResizeObserver(() => { if (seat.offsetWidth) for (const c of cards) if (c.pos) place(c, ...c.pos); draw(); });
for (const el of [scene, seat, ...cards]) wireWatch.observe(el);

// Services: each one is a block of the logo, and the chosen block turns blue.
const picks = $$('.pick button'), lit = $$('.blocks .lit');
const pick = b => {
  for (const p of picks) p.setAttribute('aria-pressed', String(p.dataset.b === b));
  for (const l of lit) l.classList.toggle('on', l.dataset.b === b);
};
for (const p of picks) for (const ev of ['pointerenter', 'focus', 'click']) p.addEventListener(ev, () => pick(p.dataset.b));
pick('5');

const rules = {
  name: v => v.trim() ? '' : 'Enter your name.',
  email: v => /^\S+@\S+\.\S+$/.test(v.trim()) ? '' : 'Enter an email address like you@company.com.',
  msg: v => v.trim() ? '' : 'Tell us a little about the project.'
};
// The enquiry form sits on Contact and at the end of Home; both work the same way.
for (const form of $$('.enq')) {
  const note = form.querySelector('.note'), field = k => form.querySelector(`[name="${k}"]`);
  const check = k => {
    const el = field(k), err = document.getElementById(el.id.replace('f-', 'e-')), m = rules[k](el.value);
    err.textContent = m; el.setAttribute('aria-invalid', String(!!m)); el.setAttribute('aria-describedby', err.id);
    return m ? el : null;
  };
  for (const k in rules) field(k).addEventListener('input', e => { if (e.target.getAttribute('aria-invalid') === 'true') check(k); });
  form.addEventListener('submit', e => {
    e.preventDefault();
    const bad = Object.keys(rules).map(check).filter(Boolean);
    note.textContent = '';
    if (bad.length) return bad[0].focus();
    // Connect the real enquiry endpoint here.
    note.textContent = 'This is a design preview, so nothing was sent. The form will be connected when the site goes live.';
  });
}
}
