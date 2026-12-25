// Ataques enemigos: lo que se rompe, brota, cae o vuela cuando te atacan. Todo es materia con volumen; nada se dibuja como aviso.
import * as T from '../lib/three.module.js';
import { hex, mix, noise } from './geo.js';
import { PROPS, SKEL, arcoMob, mundoHueso } from './mobs.js';
import { EC } from './fx.js';
import { Trails } from './trail.js';
import { sfx } from './audio.js';
const TAU = Math.PI * 2, H = Math.PI / 2, R1 = Math.random, _p = new T.Vector3(), _q = new T.Quaternion(), _e = new T.Euler(0, 0, 0, 'YXZ'), _s = new T.Vector3(), M = new T.Matrix4(), O = [0, 0, 0, 0];
const BON = 5, WOO = 6, ENG = 8, RUS = 9, POL = 11, HAI = 12, SMO = 13, CLO = 2;

// ---------- piezas ----------
// esquirla tallada a caras: base irregular, hombro y punta. Cada cara lleva su normal, así corta la luz como piedra o hielo
const esq = (g, x, z, h, r, dx, dz, n, sd, cf, ro) => { const P = (i, y, k) => { const a = (i % n) / n * TAU + sd, q = r * k * (.75 + .5 * noise(i % n * 1.7 + sd * 3, y * 3, sd)); return [x + dx * y * h + Math.cos(a) * q, y * h - (y === 0 ? .3 : 0), z + dz * y * h + Math.sin(a) * q]; }, S = ro ? [[0, 1.05], [.5, 1], [.86, .8]] : [[0, 1], [.5, .86], [.78, .5]], ap = ro ? [x + dx * h + r * .25, h * .97, z + dz * h - r * .2] : [x + dx * h, h, z + dz * h]; for (let i = 0; i < n; i++) { for (let k = 0; k < 2; k++) g.grid(1, 1, (u, v) => P(u ? i : i + 1, S[k + v][0], S[k + v][1]), { cf }); g.grid(1, 1, (u, v) => v ? [ap[0] + (u - .5) * .004, ap[1], ap[2]] : P(u ? i : i + 1, S[2][0], S[2][1]), { cf }); } };
const corona = (n, h, r, col, m, ro, id, cf, rom) => g => { g.mat(col, m, ro, 0, id); esq(g, 0, 0, h, r, .06, .03, rom ? 5 : 6, 1, cf, rom); for (let i = 0; i < n; i++) { const a = i / n * TAU + .6, k = .45 + .35 * noise(i * 2.3, 1, h); esq(g, Math.cos(a) * r * .95, Math.sin(a) * r * .95, h * k, r * (.5 + .2 * k), Math.cos(a) * .42, Math.sin(a) * .42, 5, i + 2, cf, rom); } };
Object.assign(PROPS, {
  fx_roca: corona(3, .85, .4, '#8a857c', 0, .92, RUS, (x, y, z, u, v, q) => { const k = (.3 + .75 * Math.max(0, y)) * (.7 + .6 * noise(x * 6, y * 5, z * 6)), t = y < .25 ? .55 : 1; return [q[0] * k, q[1] * k * (.9 + .1 * t), q[2] * k * t]; }, 1),
  fx_hielo: corona(5, 1, .22, '#9fd4f2', .05, .12, SMO, (x, y, z) => { const k = Math.max(0, y); return [...mix([.05, .16, .30], [.62, .88, 1], k * k), .05 + .22 * k]; }),
  fx_sal: corona(5, 1, .25, '#e8e4dc', 0, .4, SMO, (x, y, z) => { const k = Math.max(0, y); return [...mix([.42, .36, .34], [.92, .88, .84], k), 0]; }),
  fx_brasa: corona(4, 1, .27, '#2c2224', 0, .8, RUS, (x, y, z) => { const k = Math.max(0, 1 - y * 1.7), h = k * k * (.35 + .65 * noise(x * 9, y * 7, z * 9)); return [...mix([.04, .032, .034], [1, .22, .02], h), 1.15 * h]; }),
  fx_astro: corona(5, 1, .22, '#4a3aa0', .1, .15, SMO, (x, y, z) => { const k = Math.max(0, y); return [...mix([.10, .05, .30], [.75, .72, 1], k * k), .1 + .5 * k]; }),
  // moneda de cobro: canto estriado, busto borrado y sello
  fx_moneda: g => { const c = (x, y, z, u, v, q) => { const k = .55 + .6 * noise(x * 14, y * 14, z * 14); return [q[0] * k, q[1] * k, q[2] * k]; }; g.mat('#d8a244', .95, .28, 0, SMO).grid(36, 1, (u, v) => { const a = u * TAU, r = .5 - .012 * (Math.round(u * 36) % 2); return [Math.cos(a) * r, Math.sin(a) * r, (v - .5) * .1]; }, { close: 1, flip: 1, cf: c }); for (const s of [1, -1]) { g.grid(30, 6, (u, v) => { const a = u * TAU, r = .5 * (1 - v), z = v < .1 ? .05 : v < .24 ? .062 : .036; return [Math.cos(a) * r, Math.sin(a) * r, s * z]; }, { close: 1, flip: s > 0 ? 1 : 0, cf: c }); g.mat('#8a120d', 0, .3, .04, SMO).ball(0, 0, s * .036, .19, .19, .045, { seg: 12, sh: a => 1 + .12 * Math.sin(a * 3 + 1) }); g.mat('#6a0d0a', 0, .35, 0, SMO).ball(0, 0, s * .07, .1, .1, .02, { seg: 9 }); g.mat('#d8a244', .95, .28, 0, SMO); } },
  // pluma del Escribano: caña, barbas con ranuras y la punta empapada en tinta
  fx_pluma: g => { g.mat('#cfc3a4', 0, .5, 0, BON).tube([[0, 0, 0], [.03, .8, 0], [0, 1.6, 0], [-.12, 2.5, 0]], [.012, .045, .035, .006], { seg: 7, sub: 3 }); for (const s of [1, -1]) for (const f of [1, 0]) g.mat('#15131c', 0, .6, 0, HAI).grid(5, 18, (u, v) => { const y = .62 + v * 1.9, w = .3 * Math.pow(Math.sin(Math.min(1, v * .9 + .06) * Math.PI), .6) * (Math.round(v * 18) % 5 === 2 ? .7 : 1); return [.03 - .15 * v * v + s * u * w, y - u * .22, .05 * u * u + (f ? .006 : 0)]; }, { flip: f ^ (s > 0 ? 1 : 0), cf: (x, y, z, u, v, q) => { const k = .7 + .5 * (Math.sin(v * 60 + u * 4) * .5 + .5); return mix([q[0] * k, q[1] * k, q[2] * k], [.45, .62, .75], Math.pow(u, 3) * .6); } }); g.mat('#06070c', .1, .12, 0, SMO).tube([[0, -.16, 0], [0, .1, 0], [.02, .42, 0]], [.002, .05, .046], { seg: 7, sub: 2 }); },
  // grillete del Alguacil: bola de hierro remachada con su argolla y tres eslabones
  fx_grillete: g => { g.mat('#4a4442', .85, .5, 0, RUS).ball(0, 0, 0, .55, undefined, undefined, { seg: 18, sh: (a, b) => 1 + .03 * Math.sin(a * 5) * Math.sin(b * 6), cf: (x, y, z, u, v, q) => Math.abs(y) < .06 ? [q[0] * .4, q[1] * .36, q[2] * .34] : q }); g.mat('#6a605a', .9, .4, 0, RUS); for (let i = 0; i < 9; i++) { const a = i / 9 * TAU; g.ball(Math.cos(a) * .53, .14, Math.sin(a) * .53, .05, undefined, undefined, { seg: 6 }); g.ball(Math.cos(a) * .53, -.14, Math.sin(a) * .53, .05, undefined, undefined, { seg: 6 }); } for (let i = 0; i < 6; i++) g.at(.05 * Math.sin(i * 2), .66 + i * .26, .04 * i, 0, H * (i & 1), .12, k => k.grid(12, 5, (u, v) => { const a = u * TAU, b = v * TAU; return [Math.cos(a) * (.1 + Math.cos(b) * .035), Math.sin(a) * (.17 + Math.cos(b) * .035), Math.sin(b) * .035]; }, { close: 1 })); },
  fx_eslabon: g => { g.mat('#6d645e', .9, .38, 0, RUS).grid(14, 6, (u, v) => { const a = u * TAU, b = v * TAU; return [Math.cos(a) * (.07 + Math.cos(b) * .026), Math.sin(b) * .026, Math.sin(a) * (.13 + Math.cos(b) * .026)]; }, { close: 1, flip: 1 }); },
  fx_garfio: g => { g.mat('#7a706a', .9, .34, 0, RUS); for (const s of [1, -1]) g.tube([[0, 0, -.1], [s * .04, 0, .1], [s * .2, 0, .24], [s * .24, 0, .06], [s * .16, 0, -.04]], [.03, .04, .035, .025, .003], { seg: 6, sub: 3 }); },
  fx_canto: g => { g.mat('#6e655a', 0, .9, 0, RUS).ball(0, 0, 0, .62, .52, .56, { seg: 16, sh: (a, b) => { const x = Math.cos(a) * Math.sin(b), y = Math.cos(b), z = Math.sin(a) * Math.sin(b); return .78 + .5 * noise(x * 1.8 + 4, y * 1.8, z * 1.8) + .12 * noise(x * 6, y * 6, z * 6); }, cf: (x, y, z, u, v, q) => { const k = .55 + .7 * noise(x * 5, y * 5, z * 5); return [q[0] * k, q[1] * k, q[2] * k]; } }); },
  // horca de labriego y lanza de mármol: el arma que de verdad lleva en la mano
  fx_horca: g => { g.mat('#6b5236', 0, .82, 0, WOO).tube([[0, 0, -.85], [.012, 0, 0], [0, 0, .5]], .024, { seg: 6 }); g.mat('#8a8680', .85, .36, 0, RUS).tube([[-.17, 0, .58], [0, 0, .5], [.17, 0, .58]], .02, { seg: 6, sub: 3 }); for (const x of [-.17, 0, .17]) g.tube([[x, 0, .56], [x * 1.05, .02, .78], [x * .95, 0, 1.02]], [.018, .015, .002], { seg: 5 }); },
  fx_lanza: g => { g.mat('#e8dcc8', 0, .4, 0, SMO).tube([[0, 0, -.8], [0, 0, .5]], .02, { seg: 7 }); g.mat('#d8a850', .95, .22).tube([[0, 0, .46], [0, 0, .56], [0, 0, .92]], [.02, .062, .001], { seg: 6, fl: .3 }); g.mat('#a8384a', 0, .8, 0, CLO).tube([[0, 0, .44], [.05, -.04, .3], [.02, -.06, .1]], [.02, .03, .004], { seg: 5, fl: .4 }); },
  fx_alma: g => { g.mat('#cfd6c4', 0, .5, .35, BON).ball(0, .02, 0, .13, .15, .16, { seg: 12 }); g.ball(0, -.1, .07, .075, .05, .07, { seg: 8 }); g.mat('#04100e', 0, .9); for (const s of [1, -1]) g.ball(s * .055, .02, .13, .038, .044, .034, { seg: 7 }); g.ball(0, -.05, .155, .016, .024, .012, { seg: 5 }); },
});
// piezas que puede necesitar cada enemigo: se construyen al entrar en la zona para que no haya tirón
const EL = { p: 'fx_roca', f: 'fx_brasa', c: 'fx_hielo', l: 'fx_astro' };
const USA = { arponero: ['fx_horca'], lancera: ['fx_lanza'], medusa: ['fx_alma'], rapero: ['fx_pluma', 'fx_hielo'], ascuero: ['fx_canto', 'fx_brasa'], coralino: ['fx_roca'], coloso: ['fx_roca'], geodo: ['fx_astro'], basalto: ['fx_brasa'], errante: ['fx_astro'], almirante: ['fx_grillete', 'fx_eslabon', 'fx_garfio', 'fx_roca'], cangreja: ['fx_sal'], serafin: ['fx_brasa', 'fx_roca'], rape: ['fx_moneda', 'fx_hielo'], leviatan: ['fx_astro', 'fx_roca'] };
export const piezas = k => USA[k] || [];
// material con el que responde el suelo a cada uno
const brote = (k, e) => k === 'cangreja' ? 'fx_sal' : EL[e] || 'fx_roca';
const FOE = { arponero: 'fx_horca', lancera: 'fx_lanza', medusa: 'fx_alma', rape: 'fx_moneda' }, CAE = { almirante: 'fx_grillete', rapero: 'fx_pluma', rape: 'fx_moneda', ascuero: 'fx_canto' };
const ACERO = [.62, .66, .68], HUESO = [.62, .5, .38];
const FILO = { marmol: [.8, .62, .3], almirante: ACERO, serafin: [1, .68, .28], cangrejo: [.6, .5, .42], cangreja: [.7, .66, .6], calcinado: [1, .36, .08], encerado: [.95, .62, .24], delator: ACERO };

export class Ataques {
  constructor(R) { this.R = R; this.tr = new Trails(R.S, 5); this.b = []; this.j = []; }
  clear() { this.b.length = this.j.length = 0; this.tr.clear(); }
  // algo brota del suelo: h alto, w ancho, a hacia dónde se inclina, ti cuánto, dl retardo, L vida
  brota(k, x, z, o = {}) { if (this.b.length > 220 || Math.abs(x - this.R.cx) > 19 || Math.abs(z - this.R.cz) > 17) return; this.b.push({ k, x, z, t: -(o.dl || 0), h: 1, w: 1, a: R1() * TAU, ti: .1, L: .9, g: R1() * TAU, ...o }); }
  // estela del arma: recorre el arco que de verdad hace la mano en el esqueleto
  filo(o) { const A = arcoMob(o, o.boss ? .17 : .15, o.boss ? .12 : .08); if (!A) return; const m = o.mods || [], c = m.includes('helado') ? [.45, .8, 1] : m.includes('volatil') ? [1, .4, .1] : FILO[o.k] || HUESO, q = this.tr.go(A, _p.set(o.x, 0, o.z), H - o.a, c, 0, 0, A.dur, o.boss ? .62 : .7); if (q) { q.s = o; q.l = o.boss ? .36 : .5; q.y = this.R.env.hgt(o.x, o.z); } }

  // ---------- impactos ----------
  // el suelo se parte: losas que se levantan hacia fuera, grieta, cascotes y polvo
  rompe(x, z, r, k, e, o = {}) {
    const R = this.R, F = R.fx, hot = e === 'f' ? EC.f : e === 'l' ? [.6, .5, 1] : 0, n = Math.round(4 + r * 2.1), c = k === 'fx_sal' ? [.75, .7, .66] : e === 'f' ? [.12, .1, .1] : [.36, .3, .24];
    for (let i = 0; i < n; i++) { const a = i / n * TAU + R1() * .5, d = r * (.42 + .5 * R1()), h = (.5 + .55 * R1()) * Math.min(1.5, .5 + r * .22); this.brota(k, x + Math.cos(a) * d, z + Math.sin(a) * d, { h, w: h * .95, a, ti: .5 + .35 * R1(), dl: d / r * .07, L: (o.L || 1.1) + R1() * .4 }); }
    F.tierra(x, z, r * .8, c, hot); R.stain(x, z, r * 1.45, [.03, .028, .026], 8, 1);
    for (let i = 0; i < 9 * F.q; i++) { const a = R1() * TAU, v = 1.5 + r * 1.6 * R1(); F.s({ x: x + Math.cos(a) * r * .3, y: .4, z: z + Math.sin(a) * r * .3, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: 2 + R1() * 2.5, dr: 2.4, L: .8 + R1() * .7, s0: .6, s1: 1.7 + r * .35, ty: 8, no: 1, c: c.map(v => v * 1.2), a: .42, r: R1() * 6 }); }
  }
  // púas de hielo en corona alrededor de una grieta de escarcha
  hiela(x, z, r, k = 'fx_hielo', d1 = 1) { const F = this.R.fx, n = Math.round((3 + r * 2.2) * d1); F.hielo(x, z, r, 2, 0); this.brota(k, x, z, { h: .55 + r * .1, w: .6 + r * .1, ti: .05, L: .8 }); for (let i = 0; i < n; i++) { const a = i / n * TAU + R1() * .5, d = r * (.4 + .45 * R1()), h = (.6 + .6 * R1()) * (.6 + r * .2); this.brota(k, x + Math.cos(a) * d, z + Math.sin(a) * d, { h, w: h * .85, a, ti: .45, dl: .02 + d / r * .06, L: .8 + R1() * .4 }); } }
  // columna de fuego: lenguas altas, humo negro y brasas que tardan en caer
  arde(x, z, r, esc = 1) { const F = this.R.fx, q = F.q; F.fuego(x, z, r * .62); for (let i = 0; i < 4 * q * esc; i++) { const a = R1() * TAU, d = r * .5 * R1(); F.s({ x: x + Math.cos(a) * d, y: r * .75 + .3, z: z + Math.sin(a) * d, vy: 2.4 + R1() * 2, L: .4 + R1() * .35, s0: r * .95, s1: r * 1.7, ty: 21, c: EC.f, a: .62 }); } for (let i = 0; i < 10 * q * esc; i++) { const a = R1() * TAU, v = 1 + R1() * r * 2; F.s({ x, y: .6, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: 4 + R1() * 5, g: 9, dr: .7, L: .9 + R1() * .7, s0: .13, s1: .03, ty: 0, c: EC.f }); } F.smoke(x, 1.3 + r * .3, z, 2, [.04, .036, .036], r, .55); }
  cae(x, z, r) { const R = this.R; R.fx.rayo(x, z, r); (R.beams ||= []).push({ ax: x, az: z, bx: x, bz: z, up: 1, y: 0, t: 0, L: .24, w: 1.4, c: EC.l, s: R1() * 9 }); R.stain(x, z, r * .7, [.03, .03, .035], 5, 1); }
  tinta(x, z, r) { const F = this.R.fx; for (let i = 0; i < 16 * F.q; i++) { const a = R1() * TAU, v = 1.5 + R1() * r * 2; F.s({ x, y: .3, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: 2.5 + R1() * 4, g: 15, dr: .6, L: .6 + R1() * .3, s0: .16 + R1() * .22, s1: .08, ty: 12, no: 1, c: [.015, .016, .035], a: 1 }); } this.R.stain(x, z, r * .85, [.012, .013, .03], 9); }

  // golpe de un ataque con zona. a: el ataque tal como lo lleva sim.js
  golpe(a, w) {
    const R = this.R, F = R.fx, s = a.src, k = s?.k, e = a.e || 'p', p = w.p, S = R.snd(a.x, a.z, p); if (a.vis || s?.d?.k === 'explode') return; const bk = brote(k, e), jefe = s?.boss;
    if (a.sh === 'circle') {
      const rompe = a.melee || jefe && (s.pose === 'slam' || s.pose === 'burrow') || k === 'almirante' || !s;
      if (rompe) { this.rompe(a.x, a.z, a.r, bk, e, { L: jefe ? 1.5 : 1.1 }); if (e === 'f') this.arde(a.x, a.z, a.r * .6, .7); else if (e === 'l') F.rayo(a.x, a.z, a.r); else if (e === 'c') F.hielo(a.x, a.z, a.r); if (k === 'coloso') this.petalos(a.x, a.z, 22, a.r); R.ky -= jefe ? .12 : .07; }
      else if (e === 'c') { this.hiela(a.x, a.z, a.r * (jefe ? .92 : 1), 'fx_hielo', jefe && a.r < 3 ? .6 : 1); if (k === 'rapero') this.tinta(a.x, a.z, a.r); }
      else if (e === 'f') { this.arde(a.x, a.z, a.r); for (let i = 0; i < 4; i++) { const b = i * 1.57 + R1(); this.brota('fx_brasa', a.x + Math.cos(b) * a.r * .5, a.z + Math.sin(b) * a.r * .5, { h: .6, w: .7, a: b, ti: .7 }); } R.stain(a.x, a.z, a.r * .9, [.03, .024, .02], 9, 1); }
      else if (e === 'l') { this.cae(a.x, a.z, a.r); if (bk === 'fx_astro' && k !== 'medusa' && R.inst.fx_astro) for (let i = 0; i < 3; i++) { const b = i * 2.1 + R1(); this.brota(bk, a.x + Math.cos(b) * .6, a.z + Math.sin(b) * .6, { h: .7, w: .7, a: b, ti: .6, L: .6 }); } }
      else { this.rompe(a.x, a.z, a.r, bk, e); }
      if (k === 'rape') this.monedas(a.x, a.z, a.r > 4 ? 26 : 9, a.r); if (k === 'almirante') F.sparks(a.x, .4, a.z, 10, EC.p, 0, 6.3, 8);
      R.light(a.x, a.z, e === 'p' ? [1, .6, .3] : EC[e], (e === 'p' ? 16 : 46) * (a.r > 4 ? 2 : 1), .35, 1.4);
    } else if (a.sh === 'line') { // una hilera que revienta desde el jefe hacia fuera
      const n = Math.round(a.len / 1.05), c = Math.cos(a.a), z = Math.sin(a.a); for (let i = 1; i < n; i++) { const d = a.len * i / n, l = (i % 2 ? .3 : -.3) + (R1() - .5) * .3, h = 1 + .9 * R1(); this.brota(bk, a.x + c * d - z * l, a.z + z * d + c * l, { h, w: .85 + .25 * R1(), a: a.a + (R1() - .5) * 1.2, ti: .32, dl: i * .016, L: .7 + .3 * R1(), fn: i % 2 ? (x, y) => { if (e === 'f') { F.s({ x, y: 1.1, z: y, vy: 2.4, L: .5 + R1() * .3, s0: 1.8, s1: 3, ty: 21, c: EC.f, a: 1 }); F.burst(x, .4, y, 3, EC.f, { sp: 2, up: 6, sz: .12, l: .9, g: 7 }); } else F.s({ x, y: .5, z: y, vy: 1.2, L: .8, s0: .6, s1: 1.8, ty: 8, no: 1, c: e === 'c' ? [.72, .86, .96] : [.4, .34, .3], a: .4, r: R1() * 6 }); F.chunks(x, y, 2, e === 'c' ? [.55, .78, .95] : [.3, .25, .22], .4, 3, 6, .17); } : 0 }); }
      if (k === 'rape') this.monedas(a.x + c * 4, a.z + z * 4, 4, 3); R.light(a.x + c * 3, a.z + z * 3, EC[e], 40, .4, 1.6);
    } else { // tajo: abanico de tierra arrancada por el filo y un surco
      const n = Math.round(a.r * 2.2), dir = (s?.atkN || 0) % 2 ? -1 : 1; for (let i = 0; i < n; i++) { const u = (i + .5) / n, b = a.a + (u - .5) * 1.7 * a.arc * dir, r = a.r * (.62 + .3 * R1()), x = a.x + Math.cos(b) * r, z = a.z + Math.sin(b) * r, tg = b + dir * 1.2; F.s({ x, y: .3, z, vx: Math.cos(tg) * 5, vz: Math.sin(tg) * 5, vy: 1.4, dr: 3, L: .6 + .3 * R1(), s0: .7, s1: 2.3, ty: 8, no: 1, c: [.42, .36, .29], a: .45, r: b }); F.chunks(x, z, 2, [.36, .3, .24], .3, 3.4, 6, .19); if (i % 3 === 0) { this.brota(bk, x, z, { h: .42 + .3 * R1(), w: .55, a: b, ti: .85, dl: u * .06, L: .8 }); F.sparks(x, .25, z, 4, e === 'f' || k === 'serafin' ? EC.f : EC.p, tg, .8, 11); } if (i % 2) R.stain(x, z, .7, [.03, .027, .024], 7, 1); }
    }
    const big = jefe ? .42 : .2, d = Math.hypot(a.x - p.x, a.z - p.z); R.shake = Math.max(R.shake, big * Math.max(.3, 1 - d / 14)); sfx(e === 'c' ? 'nova' : e === 'l' ? 'zap' : e === 'f' ? 'boom' : 'slam', { ...S, v: S.v * (jefe ? .85 : .65), gap: 110 }); if (e === 'c' || e === 'p') sfx(e === 'c' ? 'freeze' : 'crack', { ...S, v: S.v * .5, dl: .04, gap: 140 });
  }
  monedas(x, z, n, r) { const F = this.R.fx; for (let i = 0; i < n * F.q; i++) { const a = R1() * TAU, v = 1 + R1() * r * 1.1; F.s({ x, y: .5, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: 4 + R1() * 5, g: 16, dr: .4, L: 1.1 + R1() * .6, s0: .2, s1: .17, ty: 31, no: 1, c: [.95, .66, .2], vr: 12 }); } sfx('gold', { v: .35, gap: 200 }); }
  petalos(x, z, n, r) { const F = this.R.fx; for (let i = 0; i < n * F.q; i++) { const a = R1() * TAU, v = 1 + R1() * r * 1.6; F.s({ x, y: .8, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: 3 + R1() * 3, g: 2.4, dr: 1.5, L: 1.4 + R1(), s0: .2, s1: .14, ty: 25, no: 1, c: i % 3 ? [1, .55, .7] : [1, .93, .8], r: a, vr: 5 }); } }

  // ---------- golpe y disparo de los normales ----------
  pega(e, o) {
    const R = this.R, F = R.fx, a = o?.a || 0, c = Math.cos(a), s = Math.sin(a), x = e.x + c * 1.05, z = e.z + s * 1.05, q = F.q, tira = (n, v, up, ex) => { for (let i = 0; i < n * q; i++) { const b = a + (R1() - .5) * 1.7, k = v * (.4 + R1()); F.s({ x: x + (R1() - .5) * .5, y: .7 + R1() * .7, z: z + (R1() - .5) * .5, vx: Math.cos(b) * k, vz: Math.sin(b) * k, vy: up * (.3 + R1()), g: 14, dr: .9, L: .5 + R1() * .35, s0: .14, s1: .08, ty: 31, no: 1, vr: 10, ...ex }); } }, polvo = (n, col, al = .3) => { for (let i = 0; i < n * q; i++) { const b = a + (R1() - .5) * 1.4; F.s({ x, y: .15, z, vx: Math.cos(b) * 3, vz: Math.sin(b) * 3, vy: .6, dr: 3, L: .5 + R1() * .3, s0: .4, s1: 1.3, ty: 8, no: 1, c: col, a: al, r: R1() * 6 }); } };
    switch (e.m) {
      case 'calcinado': for (let i = 0; i < 6; i++) { const b = a + (i / 5 - .5) * 1.7; F.s({ x: e.x + Math.cos(b) * 1.2, y: 1, z: e.z + Math.sin(b) * 1.2, vx: Math.cos(b) * 2.4, vz: Math.sin(b) * 2.4, vy: .7, dr: 2, L: .3 + R1() * .2, s0: .6, s1: 1.4, ty: 20, c: EC.f, a: .95 }); } F.sparks(x, 1, z, 10, EC.f, a, 1.5, 9); R.light(x, z, EC.f, 16, .2); break;
      case 'encerado': tira(13, 4, 3.5, { ty: 12, c: [.86, .62, .26], s0: .22, s1: .12, a: 1 }); F.s({ x, y: 1, z, vy: 1, L: .35, s0: .5, s1: 1.2, ty: 20, c: EC.f, a: .8 }); R.stain(x, z, .55, [.6, .44, .2], 7); break;
      case 'marmol': tira(8, 4, 3, { c: [.82, .78, .7] }); F.sparks(x, 1, z, 9, [1, .75, .3], a, 1.4, 10); break;
      case 'cangrejo': polvo(4, [.6, .52, .38]); tira(7, 3, 4, { c: [.66, .56, .4], y: .2 }); F.sparks(x, .7, z, 5, EC.p, a, 1.4, 7); break;
      default: tira(8, 4.5, 2.4, { c: [.62, .5, .32], s0: .11 }); polvo(3, [.4, .35, .28]); }
  }
  dispara(e, o) {
    const F = this.R.fx, a = o?.a || 0, c = Math.cos(a), s = Math.sin(a), x = e.x + c * .8, z = e.z + s * .8; if (e.m === 'arponero') { for (let i = 0; i < 9; i++) F.s({ x, y: 1.4, z, vx: c * 3 + (R1() - .5) * 3, vz: s * 3 + (R1() - .5) * 3, vy: 1 + R1() * 2, g: 5, dr: 1.6, L: .8, s0: .1, s1: .08, ty: 31, no: 1, c: [.78, .6, .26], vr: 9 }); F.s({ x, y: 1.2, z, vx: c * 2, vz: s * 2, dr: 3, L: .4, s0: .5, s1: 1.3, ty: 8, no: 1, c: [.5, .43, .33], a: .35 }); }
    else if (e.m === 'medusa') { for (let i = 0; i < 5; i++) F.s({ x: x + (R1() - .5) * .6, y: 1.1, z: z + (R1() - .5) * .6, vx: c * 3, vz: s * 3, vy: .6, dr: 2.5, L: .6, s0: .5, s1: 1.2, ty: 20, c: [.12, .4, .33], a: .35 }); }
    else if (e.m === 'polilla') this.petalos(x, z, 9, 1.5); else if (e.m === 'lancera') F.sparks(x, 1.3, z, 8, [1, .75, .3], a, .9, 9);
  }
  clava(e) { // el proyectil termina: se clava, se rompe o se deshace
    const R = this.R, F = R.fx, S = R.snd(e.x, e.z, R.w0.p), k = e.mk; if (k === 'arponero' || k === 'lancera') { F.sparks(e.x, .8, e.z, 7, EC.p, e.a + Math.PI, 1.7, 8); F.chunks(e.x, e.z, 5, k === 'lancera' ? [.8, .76, .68] : [.42, .32, .2], .2, 3, 4, .13); F.smoke(e.x, .3, e.z, 2, [.42, .36, .29], .8, .3); sfx('stick', { ...S, v: S.v * .6, gap: 60 }); }
    else if (k === 'medusa') { for (let i = 0; i < 4; i++) F.s({ x: e.x, y: 1, z: e.z, vx: (R1() - .5) * 4, vz: (R1() - .5) * 4, vy: 1.4, dr: 2, L: .5, s0: .5, s1: 1.4, ty: 20, c: [.25, .72, .6], a: .8 }); F.sparks(e.x, 1, e.z, 6, EC.l, 0, 6.3, 7); }
    else if (k === 'rape') { F.sparks(e.x, .9, e.z, 6, [1, .8, .4], 0, 6.3, 8); F.burst(e.x, .8, e.z, 6, [.7, .9, 1], { sp: 4, up: 3, ty: 25, sz: .3, l: .5 }); this.monedas(e.x, e.z, 3, 1.4); R.light(e.x, e.z, EC.c, 22, .2); }
    else if (k === 'polilla') this.petalos(e.x, e.z, 5, 1.2); else { F.burst(e.x, .9, e.z, 7, EC[e.el] || EC.p, { sp: 3.4, up: 3, sz: .15, l: .35 }); F.s({ x: e.x, y: .9, z: e.z, L: .12, s0: .7, s1: 1.5, ty: 14, c: EC[e.el] || EC.p, a: .8 }); } }

  // ---------- por fotograma ----------
  pon(k, x, y, z, ry, rx, rz, sx, sy = sx, sz = sx) { M.compose(_p.set(x, y, z), _q.setFromEuler(_e.set(rx, ry, rz, 'YXZ')), _s.set(sx, sy, sz)); this.R.I(k).add(M, O, O); }
  // proyectil enemigo; devuelve true si lo ha dibujado
  vuela(q, dt, t) {
    const R = this.R, F = R.fx, A = F.ad, k = q.src?.k, m = FOE[k], c = Math.cos(q.a), s = Math.sin(q.a), y = .95, an = dt > .001; if (!q.foe) return 0;
    if (k === 'arponero' || k === 'lancera') { const u = Math.min(1, q.life / 1.5); this.pon(m, q.x, y + .35 * Math.sin(u * 3.1) - .1, q.z, H - q.a, 0, t * 9, 1.12); F.no.add(q.x - c * 1.25, y + .1, q.z - s * 1.25, 1, .2, 1, 2, .8, .76, .68, .3, c * 2, s * 2); if (an && R1() < .5) F.s({ x: q.x - c, y, z: q.z - s, vx: c * 2, vz: s * 2, vy: .3, g: 3, L: .5, s0: .09, s1: .06, ty: 31, no: 1, c: k === 'lancera' ? [1, .8, .4] : [.78, .6, .26], vr: 9 }); return 1; }
    if (k === 'rape') { this.pon(m, q.x, y, q.z, t * 13 + q.id, 0, .35, 1.05); A.add(q.x, y, q.z, 1.7, 1.7, 0, 0, ...EC.c, .34); if (an) { F.s({ x: q.x, y: y + (R1() - .5) * .3, z: q.z, vx: q.vx * .15, vz: q.vz * .15, vy: .5, L: .45, s0: .7, s1: .2, ty: 20, c: [.1, .34, .72], a: .42 }); if (R1() < .4) F.s({ x: q.x, y, z: q.z, vx: (R1() - .5) * 2, vz: (R1() - .5) * 2, vy: 1, g: 5, L: .5, s0: .22, s1: .1, ty: 25, no: 1, c: [.75, .92, 1], r: R1() * 6 }); } return 1; }
    if (k === 'medusa') { const b = .12 * Math.sin(t * 9 + q.id); this.pon(m, q.x, y + .15 + b, q.z, H - q.a, .15, b, 1.25); if (an) for (let i = 0; i < 2; i++) F.s({ x: q.x - q.vx * dt * i * .5, y: y + .15 + b, z: q.z - q.vz * dt * i * .5, vx: q.vx * .2, vz: q.vz * .2, vy: .4, L: .5, s0: .62, s1: .15, ty: 20, c: [.12, .42, .34], a: .42 }); if (an && R1() < .2) (R.beams ||= []).push({ ax: q.x, az: q.z, bx: q.x - c + (R1() - .5), bz: q.z - s + (R1() - .5), y: y + .1, t: 0, L: .08, w: .35, c: EC.l, s: R1() * 9 }); return 1; }
    if (k === 'polilla') { A.add(q.x, y, q.z, .9, .9, 0, 0, 1, .74, .35, .9); if (an) for (let i = 0; i < 2; i++) F.s({ x: q.x + (R1() - .5) * .5, y: y + (R1() - .5) * .5, z: q.z + (R1() - .5) * .5, vx: q.vx * .2, vz: q.vz * .2, vy: .2, L: .6, s0: R1() < .4 ? .2 : .09, s1: .03, ty: R1() < .4 ? 25 : 0, c: [1, .7, .4], a: .9, vr: 5 }); return 1; }
    return 0;
  }
  // objeto que cae del cielo; h altura que le queda
  caida(a, u, dt) { const k = a.src?.k, h = (1 - u) * a.d * 15, F = this.R.fx; if (h > 13) return 1; const y = h + .4, x = a.x + h * .22, z = a.z, an = dt > .001, est = (c, n, s0) => { if (an && R1() < dt * n) F.s({ x: x + (R1() - .5) * .3, y: y + 1, z, vx: .6, vy: 2, L: .45, s0, s1: s0 * 2.1, ty: 8, no: 1, c, a: .34, r: R1() * 6 }); };
    if (a.roca) { this.pon('fx_canto', x, y, z, u * 5 + a.id, u * 7, 0, 1.35); est([.4, .35, .3], 34, .5); return 1; }
    const m = CAE[k]; if (!m) return 0; if (k === 'rapero') { this.pon(m, x, y, z, a.id, 0, -.2, 1.15); est([.05, .05, .09], 46, .35); } else if (k === 'rape') { this.pon(m, x, y + .5, z, a.id, u * 9 + a.id, .2, 1.75); F.ad.add(x, y + .5, z, 2.4, 2.4, 0, 0, ...EC.c, .16); est([.72, .87, .97], 40, .7); if (an && R1() < dt * 40) F.s({ x, y: y + 1.2, z, vy: 2.4, L: .4, s0: 1, s1: .3, ty: 20, c: [.1, .32, .7], a: .42 }); } else if (k === 'almirante') { this.pon(m, x, y + .3, z, a.id, .25, -.2, 1.25); est([.34, .3, .27], 30, .5); } else { this.pon(m, x, y, z, u * 5 + a.id, u * 8, 0, .85); return 0; } return 1; }
  // Andanada: jabalina de verdad que baja, se clava donde ha herido, vibra un momento y acaba venciéndose
  jabalina(e) { if (this.j.length > 80) this.j.shift(); this.j.push({ x: e.x, z: e.z, d: e.d, el: e.el, t: 0, a: R1() * TAU, ti: .1 + R1() * .16, L: 1.5 + R1() * .5, y: this.R.env.hgt(e.x, e.z) }); }
  lluvia(dt) {
    const R = this.R, F = R.fx, B = this.j; let j = 0; for (const b of B) { const t0 = b.t; b.t += dt; if (b.t > b.d + b.L) continue; B[j++] = b; const u = Math.min(1, b.t / b.d), h = (1 - u) * 6.5, q = b.t - b.d, c = EC[b.el] || EC.p, f = Math.max(0, (q - b.L + .3) / .3), vi = q > 0 ? .13 * Math.exp(-q * 9) * Math.sin(q * 70) : 0, k = Math.tan(b.ti);
      this.pon('harpoon', b.x - Math.sin(b.a) * k * (h + .7), b.y + h + .88 - f * f * 1.3, b.z - Math.cos(b.a) * k * (h + .7), b.a, H - b.ti + vi, 0, 1.5, 1.5, 1.5);
      if (u < 1) F.ad.add(b.x - Math.sin(b.a) * k * h, b.y + h + 2.1, b.z - Math.cos(b.a) * k * h, .2, 2.6, 13, 3, ...c, .4);
      if (t0 < b.d && b.t >= b.d) { if (b.el !== 'p') F.burst(b.x, .2, b.z, 5, c, { sp: 3, up: 4, sz: .16, l: .3 }); F.chunks(b.x, b.z, 4, [.36, .3, .24], .15, 2, 4, .11); F.dust(b.x, b.z, .5, 3, [.42, .36, .29], .34); sfx('stick', { ...R.snd(b.x, b.z, R.w0.p), v: .5, gap: 50 }); } } B.length = j;
  }
  // cadena entre la mano del jefe y tú mientras tira
  cadena(o, p, t, oro) { const h = mundoHueso(o, 5, [0, -.12, .02]) || [o.x, 2, o.z], L = Math.hypot(p.x - h[0], p.z - h[2]), n = Math.min(60, Math.max(4, Math.round(L / .235))), a = Math.atan2(p.x - h[0], p.z - h[2]); for (let i = 0; i <= n; i++) { const u = i / n, sag = Math.sin(u * Math.PI), tb = .07 * Math.sin(t * 46 + u * 11) * sag, x = h[0] + (p.x - h[0]) * u + Math.cos(a) * tb, z = h[2] + (p.z - h[2]) * u - Math.sin(a) * tb, y = h[1] + (1.15 - h[1]) * u - .28 * sag, sl = Math.atan2(h[1] - 1.15, L); if (i === n) this.pon('fx_garfio', x, y, z, a + Math.PI, 0, 0, 1.2); else this.pon('fx_eslabon', x, y, z, a, sl, i & 1 ? H : 0, 1.12); } }
  tirando(o, w, dt, t) { const p = w.p, q = p.pull, F = this.R.fx; if (!q || q.t <= 0 || o.dead) return; if (o.k === 'almirante') { this.cadena(o, p, t); if (dt > .001 && R1() < dt * 30) F.s({ x: p.x, y: .15, z: p.z, vx: (o.x - p.x) * .2, vz: (o.z - p.z) * .2, vy: .5, dr: 2, L: .5, s0: .4, s1: 1.1, ty: 8, no: 1, c: [.42, .36, .29], a: .4, r: R1() * 6 }); return; }
    if (o.k !== 'rape' || dt < .001) return; for (let i = 0; i < 4; i++) if (R1() < .7 * F.q) { const L = .75, x = p.x + (R1() - .5) * .8, z = p.z + (R1() - .5) * .8, y = .7 + R1() * .9; F.s({ x, y, z, vx: (o.x - x) / L, vz: (o.z - z) / L, vy: 2.8 + R1(), g: 3.4, L, s0: .26, s1: .2, ty: 31, no: 1, c: i % 3 ? [.98, .7, .22] : [.88, .8, .6], vr: 11 }); } }
  // cuerpo lanzado: surco, polvo y piedras a los lados
  embiste(o, dt) { const F = this.R.fx, g = o.boss ? 1.6 : 1, c = Math.cos(o.a), s = Math.sin(o.a); if (dt < .001) return; for (const l of [1, -1]) { F.s({ x: o.x - s * l * o.r * .7, y: .15, z: o.z + c * l * o.r * .7, vx: -s * l * 2.6 * g - c, vz: c * l * 2.6 * g - s, vy: .6 + R1() * 1.6, dr: 2.2 + R1() * 2, L: .4 + R1() * .6, s0: .3 * g + R1() * .4, s1: (1 + R1()) * g, ty: 8, no: 1, c: o.k === 'prisma' ? [.6, .7, .95] : [.42, .36, .28], a: .42, r: R1() * 6 }); if (R1() < .5) F.s({ x: o.x - s * l * o.r * .5, y: .1, z: o.z + c * l * o.r * .5, vx: -s * l * 3 * g, vz: c * l * 3 * g, vy: 2.5 + R1() * 3 * g, g: 17, L: .6, s0: .13 * g, s1: .1, ty: o.k === 'prisma' ? 25 : 31, no: 1, c: o.k === 'prisma' ? [.7, .8, 1] : [.36, .29, .22], vr: 9 }); } o.surco = (o.surco || 0) - dt; if (o.surco <= 0) { o.surco = .055; this.R.stain(o.x, o.z, o.boss ? 1.5 : .6, [.03, .026, .022], 6, 1); if (o.boss) { this.R.shake = Math.max(this.R.shake, .22); if (R1() < .6) this.brota('fx_roca', o.x - c * o.r, o.z - s * o.r, { h: .5, w: .6, ti: .8, a: o.a + Math.PI + (R1() - .5) * 2, L: .7 }); } } }
  // la onda: una muralla de esquirlas que corre hacia fuera
  onda(a, u) { const R = a.r0 + (a.r - a.r0) * u, i = Math.floor(R / .85); if (a.ani === i) return; a.ani = i; const k = brote(a.src?.k, a.e), n = Math.round(R * TAU / 1.75), F = this.R.fx, f = R1(); for (let j = 0; j < n; j++) { const b = (j + f) / n * TAU, h = .75 + .5 * R1(); this.brota(k, a.x + Math.cos(b) * R, a.z + Math.sin(b) * R, { h, w: .8, a: b, ti: .55, L: .34 + .1 * R1() }); if (a.e === 'f' && j % 2) F.s({ x: a.x + Math.cos(b) * R, y: .7, z: a.z + Math.sin(b) * R, vx: Math.cos(b) * 3, vz: Math.sin(b) * 3, vy: 1, L: .4, s0: 1, s1: 1.9, ty: 20, c: EC.f, a: .85 }); } this.R.shake = Math.max(this.R.shake, .12); }
  // brotes vivos: suben de golpe con un poco de rebote, aguantan y se hunden
  frame(dt, t) {
    const R = this.R, B = this.b; let j = 0; for (const b of B) { const t0 = b.t; b.t += dt; if (b.t > b.L) continue; B[j++] = b; if (b.t < 0) continue; if (t0 <= 0 && !b.on) { b.on = 1; b.y = R.env.hgt(b.x, b.z); if (b.fn) b.fn(b.x, b.z); } const u = Math.min(1, b.t / .1), g = 1 + 1.9 * Math.pow(u - 1, 3) + .9 * (u - 1) * (u - 1), f = Math.max(0, (b.t - b.L + .32) / .32), y = b.y - f * f * b.h * 1.05;
      M.makeRotationY(H - b.a); _M.makeRotationX(b.ti); M.multiply(_M); _M.makeRotationY(b.g); M.multiply(_M); M.scale(_s.set(b.w, Math.max(.02, b.h * g), b.w)); M.setPosition(b.x, y, b.z); R.I(b.k).add(M, O, O); } B.length = j; this.lluvia(dt); this.tr.update(dt);
  }
}
const _M = new T.Matrix4();
