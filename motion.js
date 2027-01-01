// Motion for the site. Every page is complete without this file, and nothing here
// runs for visitors who ask their device for reduced motion.
if (window.gsap && window.ScrollTrigger && matchMedia('(prefers-reduced-motion: no-preference)').matches) {
gsap.registerPlugin(ScrollTrigger);
gsap.defaults({ ease: 'power3.out', duration: .7 });
const all = (s, r) => [...r.querySelectorAll(s)];
const hidden = 'inset(0% -5% 105% -5%)', open = 'inset(-20% -5% -25% -5%)';
let ctx, stopFollow = () => {};

// Headline lines rise out of a mask, one after the other.
const lines = (els, extra = {}) => gsap.fromTo(els, { yPercent: 70, clipPath: hidden },
  { yPercent: 0, clipPath: open, duration: .85, stagger: .1, clearProps: 'transform,clipPath', ...extra });
const onEnter = (trigger, start = 'top 84%') => ({ trigger, start, once: true });
const rise = (els, trigger, extra = {}) => els.length &&
  gsap.from(els, { y: 32, autoAlpha: 0, stagger: .08, clearProps: 'transform,opacity,visibility', scrollTrigger: onEnter(trigger), ...extra });

function homeHero(v) {
  const wide = matchMedia('(min-width:1240px)').matches, seat = v.querySelector('.seat');
  const tl = gsap.timeline();
  tl.add(lines(all('h1 span', v)), .05)
    .from(all('.hero .lead, .acts', v), { y: 18, autoAlpha: 0, stagger: .08, duration: .6, clearProps: 'all' }, .4)
    .from(seat.querySelector('.m'), { y: 70, autoAlpha: 0, duration: .9 }, .35)
    .from(seat.querySelector('.cb'), { y: -150, autoAlpha: 0, duration: .8, ease: 'bounce.out' }, .75)
    .from(seat.querySelector('.cw'), { y: -190, autoAlpha: 0, duration: .8, ease: 'bounce.out' }, .9);
  const sides = all('.side', v);
  if (wide) {
    // The wires grow outward from the mascot and the cards arrive at their ends.
    tl.fromTo('.wires', { clipPath: 'inset(0% 50% 0% 50%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: .8, ease: 'power2.inOut', clearProps: 'clipPath' }, .9)
      .from(all('.card', sides[0]), { x: -50, autoAlpha: 0, stagger: .1, clearProps: 'transform,opacity,visibility' }, 1.15)
      .from(all('.card', sides[1]), { x: 50, autoAlpha: 0, stagger: .1, clearProps: 'transform,opacity,visibility' }, 1.15);
  } else rise(all('.card', v), sides[0], { scrollTrigger: onEnter(sides[0], 'top 96%') });

  // The scene leans gently after the pointer; nearer pieces travel further.
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
    const to = [['.m', 10], ['.cb', 26], ['.cw', -14]].map(([s, d]) => [gsap.quickTo(seat.querySelector(s), 'x', { duration: .9 }), d]);
    const follow = e => { const p = e.clientX / innerWidth * 2 - 1; for (const [f, d] of to) f(p * d); };
    addEventListener('pointermove', follow, { passive: true });
    stopFollow = () => removeEventListener('pointermove', follow);
  }
}

function start() {
  stopFollow(); stopFollow = () => {};
  if (ctx) ctx.revert();
  const v = document.querySelector('.view:not([hidden])');
  ctx = gsap.context(() => {
    if (v.dataset.view === 'home') homeHero(v);
    else {
      lines(all('.page h1 span', v), { duration: .7 });
      gsap.from(all('.page .lead, .talk .find, .talk form, .talk .duo>div>img', v), { y: 22, autoAlpha: 0, stagger: .08, delay: .2, duration: .6, clearProps: 'transform,opacity,visibility' });
    }
    for (const h of all('h2.big', v)) lines(all('span', h), { scrollTrigger: onEnter(h) });
    for (const p of all('.head .lead, .why .lead, .why .btn, .seen .wrap > .btn, .cta .lead, .reach .lead, .reach .find, .reach form, .cta .btn, .navy .lead, .navy .btn, .mid, .prose p, .tools h3, .work .wrap > .btn', v)) rise([p], p, { y: 20 });
    for (const s of ['.pick', '.proc ol', '.team ul', '.drive', '.list .wrap', '.stair', '.six ul'])
      for (const g of all(s, v)) rise([...g.children], g, { y: 32 });
    all('details', v).forEach(d => rise([d], d, { y: 16 }));

    // Projects: each block comes up, then its screen and object settle on the floor.
    for (const t of all('.tile, .row', v)) {
      const tl = gsap.timeline({ scrollTrigger: onEnter(t, 'top 88%') });
      tl.from(t, { y: 46, autoAlpha: 0, duration: .6, clearProps: 'transform,opacity,visibility' })
        .from(t.querySelector('.pic img'), { y: -44, autoAlpha: 0, duration: .7, ease: 'bounce.out', clearProps: 'transform,opacity,visibility' }, .18);
    }
    for (const g of all('.chips', v)) gsap.from(g.children, { y: -26, autoAlpha: 0, stagger: .04, duration: .5, ease: 'bounce.out', clearProps: 'transform,opacity,visibility', scrollTrigger: onEnter(g, 'top 90%') });
    for (const p of all('.made img', v)) gsap.from(p, { clipPath: 'inset(0% 100% 0% 0%)', duration: 1.3, ease: 'power2.inOut', clearProps: 'clipPath', scrollTrigger: onEnter(p, 'top 80%') });

    // Services: the logo assembles, floor first, as the section scrolls in.
    const blocks = v.querySelector('.blocks');
    if (blocks) {
      const from = [[-75, 0], [0, -14], [-75, 0], [0, -16], [-10, -12], [-50, 0]], order = [5, 4, 3, 2, 1, 0];
      const tl = gsap.timeline({ defaults: { ease: 'power2.out', duration: 1 }, scrollTrigger: { trigger: blocks, start: 'top 88%', end: 'center 58%', scrub: .7 } });
      tl.from(blocks.querySelector('.sh'), { autoAlpha: 0 }, 0);
      order.forEach((b, i) => {
        const el = blocks.querySelector(`[data-b="${b}"]`).parentElement;
        tl.from(el, { xPercent: from[b][0], yPercent: from[b][1], autoAlpha: 0 }, i * .32);
      });
    }
    for (const m of all('.sit .m', v)) gsap.from(m, { y: 90, scrollTrigger: { trigger: m, start: 'top bottom', end: 'top 45%', scrub: .6 }, ease: 'none' });
    // The other mascot poses: each arrives in its own way, then keeps a little life of its own.
    const awake = (trigger, tl) => ScrollTrigger.create({ trigger, onToggle: t => t.isActive ? tl.play() : tl.pause() });
    for (const s of all('.sit.lift', v)) {
      const slab = s.querySelector('.slab'), body = s.querySelector('.body'), sink = () => body.offsetHeight * .07;
      gsap.set(body, { transformOrigin: '50% 100%' });
      // One press: knees give, the blocks come down with the hands, then both go back up.
      const press = (tl, at) => tl.to(body, { scaleY: .93, duration: .16, ease: 'power2.out' }, at).to(slab, { y: sink, duration: .16, ease: 'power2.out' }, at)
        .to([body, slab], { scaleY: i => 1, y: 0, duration: .7, ease: 'back.out(2.2)' }, at + .16);
      const idle = press(gsap.timeline({ paused: true, repeat: -1, delay: 2.4, repeatDelay: 2.6 }), 0);
      press(gsap.timeline({ scrollTrigger: onEnter(s, 'top 74%'), onComplete: () => awake(s, idle) }).from(slab, { y: -300, rotation: -9, autoAlpha: 0, duration: .5, ease: 'power2.in' }, 0), .5);
    }
    for (const s of all('.sit.relax', v)) gsap.timeline({ scrollTrigger: onEnter(s, 'top 80%') })
      .from(s.querySelector('.bench'), { y: 50, autoAlpha: 0, duration: .6 }).from(s.querySelector('.body'), { y: -70, duration: .75, ease: 'bounce.out' }, .3).from(s.querySelector('.body'), { autoAlpha: 0, duration: .15, ease: 'none' }, .3);
    for (const s of all('.peek', v)) {
      const img = s.firstElementChild, over = 'inset(-10% -5% -8% -5%)', edge = 'inset(-10% -5% 0% -5%)';
      // Hidden behind the edge while it moves; the fingers hook over it at the end.
      const duck = gsap.timeline({ paused: true, repeat: -1, delay: 4, repeatDelay: 4.5 }).set(s, { clipPath: edge }).to(img, { yPercent: 62, duration: .32, ease: 'power2.in' }).to(img, { yPercent: 0, duration: .55, ease: 'power3.out' }, '+=.7').set(s, { clipPath: over });
      gsap.timeline({ scrollTrigger: onEnter(s.closest('section'), 'bottom 96%'), onComplete: () => awake(s, duck) }).set(s, { clipPath: edge }).from(img, { yPercent: 104, duration: .8 }).set(s, { clipPath: over });
    }
    for (const s of all('.nap', v)) gsap.from(s, { x: -60, autoAlpha: 0, duration: .8, scrollTrigger: onEnter(s, 'top 94%') });
    // Team: the 3D initials burst out of the top of each photo, then keep bouncing in turn.
    all('.ini', v).forEach((el, i) => {
      const swing = i % 2 ? -1 : 1;
      gsap.set(el, { transformOrigin: '50% 100%' });
      const beat = gsap.timeline({ paused: true, repeat: -1, repeatDelay: 1.1 })
        .to(el, { scaleY: .9, scaleX: 1.06, duration: .14, ease: 'power2.out' })
        .to(el, { y: -26, scaleY: 1.05, scaleX: .98, rotationY: 24 * swing, rotationX: -10, duration: .34, ease: 'power2.out' })
        .to(el, { y: 0, scaleY: 1, scaleX: 1, rotationY: 0, rotationX: 0, duration: .75, ease: 'bounce.out' });
      gsap.from(el, { y: 130, scale: .3, rotationY: -70 * swing, autoAlpha: 0, duration: 1, delay: .25 + i * .14, ease: 'back.out(1.9)', scrollTrigger: onEnter(el.parentElement, 'top 92%'),
        onComplete: () => gsap.delayedCall(i * .3, () => { beat.play(); ScrollTrigger.create({ trigger: el.parentElement, onToggle: t => t.isActive ? beat.play() : beat.pause() }); }) });
    });
    for (const p of all('.founder img', v)) gsap.fromTo(p, { clipPath: 'inset(100% 0% 0% 0% round 10px)' }, { clipPath: 'inset(0% 0% 0% 0% round 10px)', duration: 1, clearProps: 'clipPath', scrollTrigger: onEnter(p.parentElement, 'top 70%') });
  });
  lines(all('.tag span', document), { scrollTrigger: onEnter('.tag', 'top 96%') });
  ScrollTrigger.refresh();
}
addEventListener('hashchange', () => { if (location.hash !== '#main') start(); });
document.querySelectorAll('details').forEach(d => d.addEventListener('toggle', () => ScrollTrigger.refresh()));
start();
}
