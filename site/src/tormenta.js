// Lo que se ve y se oye de Los Pararrayos: lluvia, mástiles que suben y bajan, rayos y el cielo que al final escampa. Se mezcla en Render.
import * as T from '../lib/three.module.js';
import { sfx } from './audio.js';
import { EC } from './fx.js';
import { PROPS, mundoHueso } from './mobs.js';
import { AVISO } from './mision4.js';
const R1 = Math.random, TAU = Math.PI * 2, H = Math.PI / 2, AZ = [.55, .78, 1], r2 = v => (R1() - .5) * v;
PROPS.fx_palo = g => g.pieza('te_palo');
export const punta = o => .42 + 4.05 * o.h; // altura del pie del palo sobre la tejavana: la punta queda 4,75 m más arriba
const ALTO = o => 1.45 + 4.0 * o.h;
export const TORMENTA = {
  // arco entre dos puntos del suelo, a media altura
  arcoT(ax, az, bx, bz, y = 1, w = .8, L = .16, t = 0) { (this.beams ||= []).push({ ax, az, bx, bz, y, t: -t, L, w, c: AZ, s: R1() * 9 }); },
  relampago(k = 1) { this.rel = Math.max(this.rel || 0, k); },
  tormenta(e, w) {
    const F = this.fx, p = w.p, S = () => this.snd(e.x, e.z, p);
    switch (e.t) {
      case 'qobj': if (e.k !== 'q_botella') return 0; { const o = w.obj.find(o => o.x === e.x && o.z === e.z); if (o) this.env.swap(o); } return 1;
      // en esta zona el rayo es azul, también el de los sacristanes
      case 'telehit': if (e.e !== 'l' || w.z.b !== 'tejado') return 0; F.rayo(e.x, e.z, e.r, AZ); (this.beams ||= []).push({ ax: e.x, az: e.z, bx: e.x, bz: e.z, up: 1, y: 0, t: 0, L: .22, w: 1.1, c: AZ, s: R1() * 9 }); F.chunks(e.x, e.z, 6, [.16, .17, .20], e.r * .4, 3, 5, .15); this.stain(e.x, e.z, e.r * .7, [.02, .02, .025], 6, 1); this.light(e.x, e.z, AZ, 40, .3, 1.4); this.relampago(.35); this.shake = Math.max(this.shake, .22); sfx('bolt', { ...S(), v: .8, gap: 90 }); return 1;
      case 'torno': for (let i = 0; i < 4; i++) sfx('chain', { ...S(), v: .6, p: (e.sube ? 1.15 : .85) + i * .03, dl: i * .24, gap: 0 }); return 1;
      case 'mastiltope': sfx('slam', { ...S(), v: .55, p: e.h ? 1.6 : 1.1 }); sfx('martillo', { ...S(), v: .5, p: 1.3 }); F.dust(e.x, e.z, .9, 5, [.42, .45, .5], .3); return 1;
      case 'carga': sfx('zap', { ...S(), v: .35, p: .55, gap: 200 }); sfx('fuse', { ...S(), v: e.yo ? .6 : .3, p: 1.5, gap: 400 }); return 1;
      case 'rayocae': {
        (this.beams ||= []).push({ ax: e.x, az: e.z, bx: e.x, bz: e.z, up: 1, y: e.y, t: 0, L: .30, w: 1.5, c: AZ, s: R1() * 9 }, { ax: e.x, az: e.z, bx: e.x, bz: e.z, up: 1, y: e.y, t: -.09, L: .16, w: 1, c: [1, 1, 1], s: R1() * 9 });
        this.relampago(1); const c = Math.hypot(e.x - p.x, e.z - p.z); sfx('bolt', { v: 1, gap: 60 }); sfx('boom', { v: .8, p: .62, dl: .05 }); sfx('slam', { v: .5, p: .4, dl: .35, gap: 0 }); this.shake = Math.max(this.shake, c < 6 ? .55 : .3);
        if (e.y < .5) { F.rayo(e.x, e.z, 1.8, AZ); F.chunks(e.x, e.z, 12, [.16, .17, .20], .7, 4, 6, .18); this.stain(e.x, e.z, 1.5, [.02, .02, .025], 9, 1); F.smoke(e.x, .4, e.z, 4, [.30, .33, .38], 1.3, .4); }
        else { for (let i = 0; i < 16 * F.q; i++) { const a = R1() * TAU, v = 2 + 4 * R1(); F.s({ x: e.x, y: e.y, z: e.z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: 1 + 3 * R1(), g: 13, dr: .6, L: .5 + .5 * R1(), s0: .10, s1: .02, ty: 0, c: i % 3 ? [1, .72, .35] : AZ }); } F.smoke(e.x, e.y, e.z, 2, [.22, .24, .28], .7, .4); }
        if (e.o) for (let i = 0; i < 4; i++) { const a = i * 1.57 + R1(); this.arcoT(e.x, e.z, e.x + Math.cos(a) * (2 + R1()), e.z + Math.sin(a) * (2 + R1()), .5, .7, .16, .04 + .03 * i); }
        return 1; }
      case 'calambre': this.arcoT(e.x, e.z, e.bx, e.bz, 1.1, .9, .2, .03); F.sparks(e.bx, 1, e.bz, 8, AZ, 0, 6.3, 7); sfx('zap', { ...S(), v: .6, gap: 70 }); return 1;
      case 'llena': for (let i = 0; i < 5; i++) this.arcoT(e.bx, e.bz, e.x, e.z, 1.25, 1.1, .2, i * .07); F.sparks(e.x, 1.4, e.z, 18, AZ, 0, 6.3, 7); this.light(e.x, e.z, AZ, 40, .8, 1.5); sfx('shrine', { ...S(), v: .8, p: 1.3, dl: .1 }); sfx('zap', { ...S(), v: .8 }); return 1;
      case 'llama': this.arcoT(e.x, e.z, e.bx, e.bz, 1.9, .8, .3); sfx('chain', { ...S(), v: .8 }); sfx('ahAtk', { ...S(), v: .6, p: .8 }); return 1;
      case 'chispazo': for (let i = 0; i < 9; i++) this.arcoT(e.x + r2(5), e.z + r2(1.2), e.x + r2(5), e.z + r2(1.2), .5 + 2 * R1(), .9, .2, i * .05); F.sparks(e.x, 1.6, e.z, 24, AZ, 0, 6.3, 9); sfx('zap', { ...S(), v: 1, p: .7 }); return 1;
      case 'traga': for (let i = 0; i < 6; i++) this.arcoT(e.x + r2(1.6), e.z + r2(1.6), e.x, e.z, .5 + 2.2 * R1(), .7, .22, i * .04); sfx('orb', { ...S(), v: .9, p: .6 }); sfx('bossH', { ...S(), v: .5, p: 1.4 }); return 1;
      case 'suelta': for (let i = 0; i < 7; i++) this.arcoT(e.x, e.z, e.bx, e.bz, 1.2 + r2(.5), 1.2, .22, i * .05); F.sparks(e.x, 1.6, e.z, 26, AZ, 0, 6.3, 9); this.light(e.x, e.z, AZ, 60, .5, 2); sfx('zap', { ...S(), v: 1, p: .8 }); sfx('crack', { ...S(), v: .8 }); return 1;
      case 'escampa': this.relampago(.8); for (let i = 0; i < 3; i++) sfx('shrine', { v: .7, p: .75, dl: .6 + i * .9, gap: 0 }); sfx('boom', { v: .5, p: .4, dl: .4 }); return 1;
    } return 0;
  },
  // lluvia: rayas finas inclinadas alrededor de la cámara y salpicaduras en el suelo
  llueve(dt, k) {
    const F = this.fx, A = F.ad, G = this.agua_ ||= [], N = 150 * F.q * k | 0, cx = this.cx, cz = this.cz; while (G.length < N) G.push([cx + r2(26), R1() * 9, cz + r2(18), .75 + .5 * R1()]);
    for (let i = 0; i < N; i++) { const g = G[i], v = 17 * g[3]; g[1] -= v * dt; g[0] += v * .16 * dt; if (g[1] < .1) { if (dt > .001 && R1() < .5) { for (let j = 0; j < 2; j++) F.s({ x: g[0], y: .06, z: g[2], vx: r2(1.4), vz: r2(1), vy: .9 + R1(), g: 9, L: .22, s0: .045, s1: .03, ty: 0, c: [.5, .6, .72], a: .55 }); } g[0] = cx + r2(26) - 1.2; g[1] = 8 + R1() * 3; g[2] = cz + r2(18); } if (Math.abs(g[0] - cx) > 15) g[0] = cx + r2(26); if (Math.abs(g[2] - cz) > 10) g[2] = cz + r2(18); A.add(g[0], g[1], g[2], (.55 + .3 * g[1] / 9) * g[3], .05, 1, 0, .55, .64, .76, .42, H + .13); }
  },
  mundoT(dt, w, t) {
    if (!this.L || w.z?.b !== 'tejado') { this.esc0 = undefined; return; } const F = this.fx, W = w.torm, p = w.p, cerca = o => Math.abs(o.x - this.cx) < 19 && Math.abs(o.z - this.cz) < 17, k = n => dt > .001 && R1() < dt * n * F.q;
    const hecha = w.escampa || w.z.hub || w.z.act && w.h.done[w.z.id] && !w.mp; this.esc = hecha ? w.escampa ? Math.min(1, (this.esc || 0) + dt / 7) : 1 : 0; const e = this.esc, s = e * e * (3 - 2 * e); if (s < .98) this.llueve(dt, 1 - s);
    // relámpagos lejanos, sin rayo
    if (dt > .001 && s < .4 && (this.rlt = (this.rlt ?? 5) - dt) <= 0) { this.rlt = 7 + 9 * R1(); this.relampago(.35); sfx('boom', { v: .28, p: .34, dl: .7, pan: r2(1.4) }); }
    const rel = this.rel = Math.max(0, (this.rel || 0) - dt * 4.2), f = rel * (.75 + .25 * Math.sin(t * 70)); if (this.esc0 !== e || rel > 0 || this.rel0) { this.esc0 = e; this.rel0 = rel > 0; const L = this.L, C = (o, x, y) => o.set(x).lerp(new T.Color(y), s); C(this.sun.color, L.sun, '#ffe2b0'); this.sun.intensity = L.si * (1 + .55 * s) + f * 3.2; C(this.hemi.color, L.hemi[0], '#a8c4e8'); this.hemi.intensity = L.hi * (1 + .15 * s) + f * 3.4; C(this.S.fog.color, L.fog, '#9fb4c8'); C(this.S.background, L.fog, '#9fb4c8').multiplyScalar(.8 + f * .5); }
    if (!W) return;
    for (const o of W.M) if (cerca(o)) { const y = this.env.hgt(o.x, o.z), m = o.h !== o.hh ? .012 * Math.sin(t * 46) : 0; this.at.pon('fx_palo', o.x + m, y + 1.30 - 4.55 + ALTO(o) - .65, o.z, 0, 0, 0, 1); if (o.sala?.fin && k(5)) { const b = o.sala.bo; this.arcoT(o.x, o.z, b.x, b.z, 1.2, .45, .10); } }
    // lo que está a punto de recibir el rayo: chisporrotea cada vez más
    const b = W.b; if (b && dt > .001) { const u = Math.min(1, 1 - W.t / AVISO), o = b.o || p; if (b.k === 'mastil') { if (k(16 + 50 * u)) { const a = R1() * TAU, y = ALTO(o) + .1; F.s({ x: o.x + Math.cos(a) * .22, y: y + r2(.7), z: o.z + Math.sin(a) * .22, vx: Math.cos(a) * 2, vz: Math.sin(a) * 2, vy: 1 + R1(), L: .18, s0: .28, s1: .06, ty: 14, c: AZ, a: .9 }); this.arcoT(o.x, o.z, o.x + r2(1), o.z + r2(.3), y + r2(.6), .4, .07); } }
      else if (b.k === 'yo' && !p.dead) { const x = b.fijo ? b.x : p.x, z = b.fijo ? b.z : p.z; if (!b.fijo || 1) { if (k(26 + 60 * u)) { const a = R1() * TAU; F.s({ x: p.x + Math.cos(a) * .25, y: 1.2 + R1() * .8, z: p.z + Math.sin(a) * .2, vy: 2.4 + 2 * u, L: .22, s0: .05, s1: .02, sx: .03, sy: .30 + .3 * u, ty: 0, c: AZ, a: 1 }); } if (k(14 + 40 * u)) this.arcoT(p.x + r2(.7), p.z + r2(.5), p.x + r2(.7), p.z + r2(.5), .6 + 1.5 * R1(), .36, .07); } if (b.fijo && k(90)) this.arcoT(x + r2(2), z + r2(1.6), x + r2(2), z + r2(1.6), .12, .5, .08); } }
    // el Capellán: los rayos que se ha tragado le corren por el cuerpo y le arde la vara
    const m = W.cap; if (m && !m.dead && !m.hid && m.rayos > 0 && cerca(m)) { const n = m.rayos, K = m.sc; if (k(9 * n)) this.arcoT(m.x + r2(1), m.z + r2(.7), m.x + r2(1), m.z + r2(.7), K * (.3 + 1.5 * R1()), .5 + .12 * n, .09); const q = mundoHueso(m, 8, [0, -.09, 1.25]); if (q) { const y = q[1] + this.env.hgt(m.x, m.z); F.ad.add(q[0], y, q[2], .5 + .3 * n + .1 * Math.sin(t * 31), .5 + .3 * n, 14, 0, ...AZ, .5 + .15 * n, 0, (t * 3 | 0) * .37, .4); if (k(20)) F.sparks(q[0], y, q[2], 2, AZ, 0, 6.3, 4); } }
    if (this.ultB !== b?.k) this.ultB = b?.k;
  },
};
