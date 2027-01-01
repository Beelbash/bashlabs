// Brings the mascot to life: the picture is stretched over a fine mesh, and springs move its
// head and body while both hands type. window.mascot lets the boxes bump it and make it look.
// Without WebGL 2, or with reduced motion on, the plain picture stays as it is.
if (window.MASCOT && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
const IW = 1000, IH = 1073, PAD = .16, NX = 58, NY = 62;
const cv = document.createElement('canvas'); cv.className = 'rig'; cv.setAttribute('aria-hidden', 'true');
const gl = cv.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: true });
const load = src => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
const step = (a, b, v) => { v = Math.max(0, Math.min(1, (v - a) / (b - a))); return v * v * (3 - 2 * v); };

// Springs: k is stiffness, c is damping. "to" is where each one wants to rest.
const spring = (k, c) => ({ v: 0, x: 0, to: 0, k, c });
const S = {
  lean: spring(95, 7), squash: spring(210, 9), nod: spring(120, 8), slide: spring(150, 10), drop: spring(170, 10),
  turnX: spring(70, 12), turnY: spring(70, 12), hop: spring(150, 9)
};
const move = dt => { for (const s of Object.values(S)) { s.v += ((s.to - s.x) * s.k - s.v * s.c) * dt; s.x += s.v * dt; } };

// How strongly each part follows its bone, for a point of the picture.
const weigh = (x, y) => {
  const side = x < 300 ? 1 - step(210, 330, y) * step(0, 60, 310 - x) : 1;
  const head = (1 - step(330, 420, y)) * (1 - step(664, 690, x)) * step(150, 300, x) * side;
  const hx = (x - 520) / 160, hy = (y - 190) / 185, bulge = Math.max(0, 1 - hx * hx - hy * hy);
  const chest = Math.exp(-(((x - 470) / 170) ** 2) - (((y - 520) / 130) ** 2));
  return [head, bulge ** .8, chest];
};
const turn = (x, y, px, py, a) => { const c = Math.cos(a) - 1, s = Math.sin(a); x -= px; y -= py; return [x * c - y * s, x * s + y * c]; };
let breath = 0;
// The beanbag is soft: the whole figure leans and squashes from the floor up.
const settleIn = (X, Y, out, o) => {
  const up = Math.max(0, 1000 - Y) / 1000, sq = S.squash.x;
  out[o] = 500 + (X - 500) * (1 + sq * .55) + S.lean.x * 1000 * up * Math.sqrt(up); out[o + 1] = 1000 - (1000 - Y) * (1 - sq) - S.hop.x;
};
const bend = (x, y, w, out, o) => {
  let X = x, Y = y, d;
  if (w[0]) {
    X += S.turnX.x * 26 * w[1]; Y += S.turnY.x * 20 * w[1];
    d = turn(X, Y, 480, 400, S.nod.x); X += (d[0] + S.slide.x) * w[0]; Y += (d[1] + S.drop.x - breath * 2.5) * w[0];
  }
  X += (x - 470) * .012 * breath * w[2]; Y -= breath * 3 * w[2];
  settleIn(X, Y, out, o);
};

let seen = null, placed = '', tapL = 0, tapR = 0, mood = 'happy', until = 0, blinkAt = 1500, live = false, holder = null, now = 0;
const feel = (m, ms) => { mood = m; until = now + ms; };

const api = window.mascot = {
  ready: false,
  // dx, dy: the way the box was flying. where: head or body. force: 0 to 1.
  hit(where, dx, dy, force) {
    const f = (.35 + force * .65) * .62;
    S.lean.v += dx * f * (where === 'body' ? .75 : .45); S.squash.v += Math.max(.25, dy) * f * .95;
    if (where === 'head') { S.nod.v += dx * f * 3.4; S.slide.v += dx * f * 330; S.drop.v += dy * f * 260; S.turnX.v += dx * f * 11; }
    else { S.nod.v -= dx * f * 1.6; S.turnY.v += f * 5; }
    feel('ouch', 520); setTimeout(() => { if (mood !== 'ouch') feel('laugh', 1300); }, 600);
  },
  scroll(px) {
    S.lean.v += Math.max(-.12, Math.min(.12, px * .0016)); S.squash.v += Math.max(-.22, Math.min(.22, px * .0035));
    S.drop.v -= Math.max(-60, Math.min(60, px * 1.1));
    if (Math.abs(px) > 60 && mood === 'happy') feel('wow', 450);
  },
  // Look towards a point in the window.
  look(x, y) {
    const r = api.rect(); if (!r) return;
    const cx = r.left + r.width * .52, cy = r.top + r.height * .18, k = Math.hypot(x - cx, y - cy) + 160;
    S.turnX.to = (x - cx) / k; S.turnY.to = (y - cy) / k; S.nod.to = S.turnX.to * .05;
  },
  rect: () => live ? seen : null
};

(async () => {
  if (!gl) return;
  const M = window.MASCOT, faces = ['happy', 'blink', 'wow', 'ouch', 'laugh'];
  const [base, left, right, front, arm, ...looks] = await Promise.all([M.base, M.left, M.right, M.front, M.arm, ...faces.slice(1).map(f => M[f])].map(load));
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; };
  const pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, `#version 300 es
in vec2 p; in vec2 t; out vec2 uv;
void main(){ uv = t; gl_Position = vec4(p, 0., 1.); }`));
  gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, `#version 300 es
precision highp float; in vec2 uv; out vec4 c; uniform sampler2D base, face; uniform vec4 box; uniform float on; uniform float fade;
void main(){ c = texture(base, uv); vec2 q = (uv - box.xy) / box.zw;
  vec4 f = texture(face, q);
  if (on > .5 && q.x > .02 && q.x < .98 && q.y > .02 && q.y < .98) c = vec4(f.rgb * c.a, c.a); c *= fade; }`));
  gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
  gl.useProgram(pr);
  const tex = img => {
    const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); gl.generateMipmap(gl.TEXTURE_2D);
    for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
    return t;
  };
  const armT = tex(arm), leftT = tex(left), rightT = tex(right), frontT = tex(front), baseT = tex(base), faceT = Object.fromEntries(looks.map((l, i) => [faces[i + 1], tex(l)]));
  const u = n => gl.getUniformLocation(pr, n);
  gl.uniform1i(u('base'), 0); gl.uniform1i(u('face'), 1); gl.uniform4f(u('box'), ...M.box);
  const N = (NX + 1) * (NY + 1), rest = [], W = [], uv = new Float32Array(N * 2), pos = new Float32Array(N * 2), idx = [];
  for (let j = 0, n = 0; j <= NY; j++) for (let i = 0; i <= NX; i++, n++) {
    const x = i / NX * IW, y = j / NY * IH; rest.push([x, y]); W.push(weigh(x, y)); uv[n * 2] = i / NX; uv[n * 2 + 1] = j / NY;
    if (i < NX && j < NY) idx.push(n, n + 1, n + NX + 1, n + 1, n + NX + 2, n + NX + 1);
  }
  // Each piece keeps its own corners, picture positions and triangles.
  const piece = (uv, pos, idx) => {
    const vao = gl.createVertexArray(); gl.bindVertexArray(vao);
    const buf = (name, data, use) => { const b = gl.createBuffer(), l = gl.getAttribLocation(pr, name); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, data, use); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0); return b; };
    buf('t', uv, gl.STATIC_DRAW); const pb = buf('p', pos, gl.DYNAMIC_DRAW);
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(idx), gl.STATIC_DRAW);
    // Positions arrive in picture pixels and leave in clip space.
    return (t, fade, again) => {
      if (fade < .01) return;
      if (!again) for (let n = 0; n < pos.length; n += 2) { pos[n] = ((pos[n] / IW + PAD) / (1 + PAD * 2)) * 2 - 1; pos[n + 1] = 1 - ((pos[n + 1] / IH + PAD) / (1 + PAD * 2)) * 2; }
      gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, pb); gl.bufferSubData(gl.ARRAY_BUFFER, 0, pos);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t); gl.uniform1f(u('fade'), fade); gl.drawElements(gl.TRIANGLES, idx.length, gl.UNSIGNED_SHORT, 0);
    };
  };
  const drawBody = piece(uv, pos, idx);
  const quad = () => { const p = new Float32Array(8); return [p, piece(new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), p, [0, 1, 2, 1, 3, 2])]; };
  const [armPos, drawArm] = quad(), [leftPos, drawLeft] = quad(), [rightPos, drawRight] = quad();
  // A hand picture, pinned at its wrist, turned by "a" and sized by "z".
  const place = (out, box, px, py, x, y, a, z) => [[0, 0], [1, 0], [0, 1], [1, 1]].forEach(([i, j], n) => {
    const X = (box[0] + i * box[2] - px) * z, Y = (box[1] + j * box[3] - py) * z, c = Math.cos(a), s = Math.sin(a);
    settleIn(x + X * c - Y * s, y + X * s + Y * c, out, n * 2);
  });
  const poseHands = () => {
    // The typing hands: quick taps, taking turns.
    const L = M.leftBox, A = M.armBox;
    place(armPos, A, A[0], A[1], A[0], A[1], 0, 1);
    place(leftPos, L, L[0] + 30, 628, L[0] + 30, 628, tapL * .085, 1);
    place(rightPos, [0, 0, L[2], L[3]], L[2] - 30, 42, 657, 596, -.06 - tapR * .1, 1);
  };
  gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  // One canvas serves whichever mascot is on screen.
  const pics = [...document.querySelectorAll('.seat .m,.sit .m,.talk .duo>div>img')];
  const settle = () => {
    let best = null, most = 40;
    for (const m of pics) { const r = m.getBoundingClientRect(), see = r.width ? Math.min(r.bottom, innerHeight) - Math.max(r.top, 0) : 0; if (see > most) { most = see; best = m; } }
    if (best !== holder) {
      if (holder) holder.classList.remove('rigged');
      holder = best; live = false; placed = '';
      if (best) best.after(cv); else cv.remove();
    }
  };
  const fit = () => {
    const w = holder.offsetWidth, h = holder.offsetHeight, d = Math.min(devicePixelRatio || 1, 2);
    const cw = Math.round(w * (1 + PAD * 2) * d), ch = Math.round(h * (1 + PAD * 2) * d);
    if (cv.width !== cw || cv.height !== ch) { cv.width = cw; cv.height = ch; gl.viewport(0, 0, cw, ch); }
    const s = cv.style, key = [w, h, holder.offsetLeft, holder.offsetTop, holder.style.transform].join();
    if (key !== placed) { placed = key; s.width = w * (1 + PAD * 2) + 'px'; s.height = h * (1 + PAD * 2) + 'px'; s.left = holder.offsetLeft - w * PAD + 'px'; s.top = holder.offsetTop - h * PAD + 'px'; s.transform = holder.style.transform; }
    seen = holder.getBoundingClientRect();
  };
  let last = performance.now(), checked = 0;
  const born = last;
  const frame = t => {
    requestAnimationFrame(frame);
    now = t; const dt = Math.min((t - last) / 1000, .034); last = t;
    // The page's opening animation plays on the plain picture first.
    if (t - born < 1700) return;
    if (t - checked > 200) { checked = t; settle(); }
    if (!holder) return;
    breath = Math.sin(t / 900);
    if (mood !== 'happy' && t > until) mood = 'happy';
    if (mood === 'happy' && t > blinkAt) { feel('blink', 130); blinkAt = t + 1800 + Math.random() * 3200; }
    // Bursts of typing with short pauses to think.
    const busy = Math.sin(t / 1500) > -.72 ? 1 : 0, key = t / 62;
    tapL += ((busy && Math.sin(key) > .1 ? 1 : 0) - tapL) * Math.min(1, dt * 34); tapR += ((busy && Math.sin(key * .83 + 2.4) > .1 ? 1 : 0) - tapR) * Math.min(1, dt * 34);
    for (let i = 0; i < 3; i++) move(dt / 3);
    S.nod.x = Math.max(-.2, Math.min(.2, S.nod.x));
    S.slide.x = Math.max(-34, Math.min(34, S.slide.x)); S.drop.x = Math.max(-24, Math.min(24, S.drop.x)); S.lean.x = Math.max(-.085, Math.min(.085, S.lean.x)); S.squash.x = Math.max(-.07, Math.min(.1, S.squash.x));
    fit();
    for (let n = 0; n < N; n++) bend(rest[n][0], rest[n][1], W[n], pos, n * 2);
    poseHands();
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform1f(u('on'), 0); drawArm(armT, 1);
    gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, faceT[mood] || faceT.blink); gl.uniform1f(u('on'), faceT[mood] ? 1 : 0);
    drawBody(baseT, 1); gl.uniform1f(u('on'), 0);
    drawRight(rightT, 1); drawLeft(leftT, 1); drawBody(frontT, 1, true);
    if (!live) { live = api.ready = true; holder.classList.add('rigged'); }
  };
  cv.addEventListener('webglcontextlost', () => { if (holder) holder.classList.remove('rigged'); cv.remove(); live = api.ready = false; holder = null; pics.length = 0; });
  requestAnimationFrame(frame);
})();
}
