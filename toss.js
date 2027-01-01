// The mascot's boxes. They get thrown around the window on every page, always behind
// the text, pictures and buttons. A mouse can catch one and throw it too.
// Visitors who ask for reduced motion keep the two boxes sitting beside the mascot.
if (matchMedia('(prefers-reduced-motion: no-preference)').matches) {
const root = document.documentElement, layer = document.createElement('div');
layer.className = 'toss'; layer.setAttribute('aria-hidden', 'true'); document.body.append(layer);

// w and h are in box heights; span is how many box heights one picture frame covers.
const KIND = {
  cube: { w: 1, h: 1, span: 1.74, cols: 6, rows: 4, turn: 90 },
  brick: { w: 1.75, h: 1, span: 2.46, cols: 8, rows: 5, turn: 180 }
};
const G = 1700, rnd = (a, b) => a + Math.random() * (b - a), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
let W, H, unit, held = null, last = 0, seenY = scrollY;
const boxes = [['cube', 1], ['brick', .8], ['cube', .66], ['brick', .58]].map(([kind, size], i) => {
  const el = document.createElement('i'); el.className = kind; layer.append(el);
  return { ...KIND[kind], el, size, i, x: 0, y: 0, vx: 0, vy: 0, a: 0, spin: 0, ghost: 8, rest: 0, wait: rnd(.3, 1.1), on: false };
});

function measure() {
  W = root.clientWidth; H = innerHeight; unit = clamp(W * .052, 42, 76);
  boxes.forEach(b => {
    b.s = unit * b.size; b.f = b.s * b.span;
    b.el.style.width = b.el.style.height = b.f + 'px';
    b.el.style.backgroundSize = `${b.cols * b.f}px ${b.rows * b.f}px`;
    b.use = b.i < 2 || W >= 1000; b.el.hidden = !(b.use && b.on);
  });
}
// Half the width and height a box takes up at its current angle.
const reach = b => {
  const c = Math.abs(Math.cos(b.a * Math.PI / 180)), s = Math.abs(Math.sin(b.a * Math.PI / 180));
  return [(b.w * c + b.h * s) * b.s / 2, (b.w * s + b.h * c) * b.s / 2];
};
// The mascot on screen: the rough shapes a box can hit.
const guy = () => window.mascot && mascot.ready && mascot.rect();
const SHAPES = [['head', .485, .185, .19], ['body', .30, .62, .27], ['body', .73, .56, .14], ['body', .66, .82, .2]];
function strike(b) {
  const r = guy(); if (!r) return;
  let near = false;
  for (const [name, u, v, q] of SHAPES) {
    const cx = r.left + u * r.width, cy = r.top + v * r.height, dx = b.x - cx, dy = b.y - cy, d = Math.hypot(dx, dy) || 1, min = q * r.width + b.s * .5;
    if (d >= min) continue;
    near = true;
    if (b.ghost) continue;
    // Bounce off, and let the mascot feel it.
    const nx = dx / d, ny = dy / d, into = -(b.vx * nx + b.vy * ny);
    b.x += nx * (min - d); b.y += ny * (min - d);
    if (into > 0) {
      b.vx += nx * into * 1.6; b.vy += ny * into * 1.6; b.spin = b.vx * .8 + rnd(-90, 90);
      if (into > 170 && performance.now() - (b.told || 0) > 260) { b.told = performance.now(); mascot.hit(name, -nx, -ny, Math.min(1, into / 1100)); }
    }
  }
  // A box that starts inside the mascot, as when it is thrown, has to leave before it can hit.
  if (!near && b.ghost && (b.ghost -= 1) < 1) b.ghost = 0;
}

const busy = () => /^(INPUT|TEXTAREA)$/.test(document.activeElement.tagName) && document.activeElement.type !== 'checkbox';

function fling(b) {
  const way = b.x < W * .3 ? 1 : b.x > W * .7 ? -1 : Math.random() < .5 ? -1 : 1;
  b.vx = way * rnd(.35, .8) * clamp(W, 420, 1500);
  b.vy = -Math.sqrt(2 * G * Math.max(120, b.y - rnd(.02, .4) * H));
  b.spin = b.vx * rnd(.35, .6); b.rest = 0; b.wait = rnd(.5, 1.9); b.perch = null;
}
// Tops of cards, photos and panels: boxes land on them and ride along as the page scrolls.
let ledges = [];
const survey = () => {
  ledges = [...document.querySelectorAll('.view:not([hidden]) :is(.card,.tile,.row,.list a,.six li,.stair li,details,.ph,.proc li img,.founder img,form),footer')].map(e => {
    const r = e.getBoundingClientRect(); return { l: r.left, r: r.right, y: r.top + scrollY };
  }).filter(e => e.r > e.l);
};

function step(b, dt) {
  if (b === held) return;
  const was = b.y; b.vy += G * dt; b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.spin * dt;
  const [rx, ry] = reach(b);
  if (b.x < rx) { b.x = rx; b.vx = Math.abs(b.vx) * .78; b.spin = Math.abs(b.spin) * .8; }
  if (b.x > W - rx) { b.x = W - rx; b.vx = -Math.abs(b.vx) * .78; b.spin = -Math.abs(b.spin) * .8; }
  if (b.y < -160) b.vy = Math.max(b.vy, 0);
  // Floor: the bottom of the window, or a ledge the box has just come down on.
  let floor = H, ledge = null;
  if (b.vy >= 0) for (const e of ledges) {
    const y = e.y - scrollY;
    if (b.x > e.l && b.x < e.r && y > 100 && y < floor && b.y + ry >= y && was + ry <= y + 14) { floor = y; ledge = e; }
  }
  if (b.y > floor - ry) {
    b.y = floor - ry; b.perch = ledge;
    if (b.vy > 190) { b.vy *= -.6; b.vx *= .86; b.spin = b.vx * .75 + rnd(-40, 40); }
    else {
      // Slow enough to land: slide to a stop and tip onto the nearest flat side.
      b.vy = 0; b.vx *= Math.exp(-5 * dt); b.spin = 0;
      const flat = Math.round(b.a / 90) * 90; b.a += (flat - b.a) * (1 - Math.exp(-14 * dt));
      b.y = floor - reach(b)[1];
      if ((b.rest += dt) > b.wait && !busy()) fling(b);
    }
  }
}
function bump(a, b) {
  const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, min = (a.s * (a.w + 1) + b.s * (b.w + 1)) / 4;
  if (d >= min) return;
  const nx = dx / d, ny = dy / d, push = (min - d) / 2, v = (a.vx - b.vx) * nx + (a.vy - b.vy) * ny;
  if (a !== held) { a.x -= nx * push; a.y -= ny * push; }
  if (b !== held) { b.x += nx * push; b.y += ny * push; }
  if (v > 0) { a.vx -= v * nx * .9; a.vy -= v * ny * .9; b.vx += v * nx * .9; b.vy += v * ny * .9; }
}
function paint(b) {
  const n = b.cols * b.rows, k = Math.round((((b.a % b.turn) + b.turn) % b.turn) / b.turn * n) % n;
  b.el.style.backgroundPosition = `${-(k % b.cols) * b.f}px ${-Math.floor(k / b.cols) * b.f}px`;
  // The pictures are a few degrees apart; a tiny turn on top makes the rotation continuous.
  const turn = b.turn / n, off = ((b.a % turn) + turn * 1.5) % turn - turn / 2;
  b.el.style.transform = `translate3d(${b.x - b.f / 2}px,${b.y - b.f / 2}px,0) rotate(${off.toFixed(2)}deg)`;
}
// A blue box thins out while it passes behind words, so nothing gets harder to read.
let words = [], looked = 0;
const span = document.createRange();
const look = now => {
  looked = now;
  words = [...document.querySelectorAll('.view:not([hidden]) :is(h1,h2,h3,p,li,dt,dd,summary,strong)')].map(e => { span.selectNodeContents(e); return span.getBoundingClientRect(); }).filter(r => r.width && r.bottom > 0 && r.top < H);
};
const veil = b => {
  if (b.i % 2) return void (b.el.style.opacity = 1);
  const [rx, ry] = reach(b);
  b.el.style.opacity = words.some(r => b.x + rx > r.left && b.x - rx < r.right && b.y + ry > r.top && b.y - ry < r.bottom) ? .24 : 1;
};
const eye = { x: 0, y: 0, t: -1e4 };
addEventListener('pointermove', e => { eye.x = e.clientX; eye.y = e.clientY; eye.t = performance.now(); }, { passive: true });
function tick(now) {
  if (now - looked > 320 || (scrollY !== seenY && now - looked > 120)) { look(now); survey(); }
  const dt = Math.min((now - last) / 1000, .034); last = now;
  const live = boxes.filter(b => b.use && b.on);
  // Scrolling: boxes on a ledge ride with the page, loose ones get swept along and spun.
  let moved = scrollY - seenY; seenY = scrollY;
  if (Math.abs(moved) > 700) moved = 0;
  for (const b of live) {
    if (moved && b !== held) {
      if (b.perch) b.y -= moved; else b.y -= moved * .45;
      if (!b.perch || Math.abs(moved) > 34) {
        b.vy = clamp(b.vy - moved * 13, -1500, 1500); b.vx = clamp(b.vx + rnd(-5, 5) * Math.abs(moved), -900, 900); b.spin = clamp(b.spin + moved * 5, -900, 900); b.perch = null;
      }
      if (b.perch && b.y < 40) b.perch = null;
      // Swept up as far as the menu, they rattle along under it instead of leaving the window.
      if (moved > 0 && b.y < 130) { b.y = 130; b.vy = Math.max(b.vy, -120) * -.5; }
      b.y = Math.min(b.y, H + 60);
    }
    step(b, dt); if (b !== held) strike(b);
  }
  if (guy()) {
    if (Math.abs(moved) > 2) mascot.scroll(moved);
    // It watches the pointer when that has just moved, and otherwise the nearest flying box.
    if (now - eye.t < 1400) mascot.look(eye.x, eye.y);
    else { const r = guy(), f = live.filter(b => Math.hypot(b.vx, b.vy) > 60).sort((a, b) => Math.hypot(a.x - r.left - r.width / 2, a.y - r.top) - Math.hypot(b.x - r.left - r.width / 2, b.y - r.top))[0]; if (f) mascot.look(f.x, f.y); }
  }
  live.forEach((a, i) => live.slice(i + 1).forEach(b => bump(a, b)));
  live.forEach(b => { paint(b); veil(b); });
  requestAnimationFrame(tick);
}

const at = e => boxes.find(b => b.use && b.on && Math.abs(e.clientX - b.x) < b.s * b.w * .6 && Math.abs(e.clientY - b.y) < b.s * .65);
const free = e => e.pointerType === 'mouse' && !e.target.closest('a,button,input,textarea,label,summary,.card,.bar,.chat');
addEventListener('pointermove', e => {
  if (held) {
    const t = Math.max(e.timeStamp - held.t, 1) / 1000;
    held.vx = held.vx * .5 + (e.clientX - held.x) / t * .5; held.vy = held.vy * .5 + (e.clientY - held.y) / t * .5;
    held.x = e.clientX; held.y = e.clientY; held.t = e.timeStamp;
  } else root.classList.toggle('catch', free(e) && !!at(e));
}, { passive: true });
addEventListener('mousedown', e => { if (held) e.preventDefault(); });
addEventListener('pointerdown', e => {
  const b = !e.button && free(e) && at(e);
  if (b) { held = b; b.t = e.timeStamp; b.vx = b.vy = b.rest = 0; root.classList.add('held'); }
});
const drop = e => {
  if (!held) return;
  if (e.timeStamp - held.t > 90) held.vx = held.vy = 0;
  held.vx = clamp(held.vx, -2200, 2200); held.vy = clamp(held.vy, -2200, 1500); held.spin = held.vx * .5; held.rest = 0;
  held = null; root.classList.remove('held');
};
addEventListener('pointerup', drop); addEventListener('pointercancel', drop);
addEventListener('resize', measure);

// Opening: on Home the two boxes beside the mascot are the ones that get thrown.
measure();
const wake = (b, x, y) => { b.on = true; b.x = x; b.y = y; measure(); paint(b); };
setTimeout(() => {
  last = performance.now(); seenY = scrollY;
  const still = ['.cb', '.cw'].map(s => document.querySelector('.seat ' + s).getBoundingClientRect());
  boxes.forEach((b, i) => {
    const r = still[i];
    if (r && r.width && r.top < H) { wake(b, r.left + r.width / 2, r.top + r.height / 2); fling(b); }
    else setTimeout(() => { wake(b, rnd(.15, .85) * W, -90); b.vx = rnd(-260, 260); b.spin = b.vx * .6; }, i * 450);
  });
  root.classList.add('tossing');
  requestAnimationFrame(tick);
}, 2300);
}
