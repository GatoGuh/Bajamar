// Lo visual y lo sonoro de las misiones del acto III. Se mezcla en Render: acto3(e, w) atiende sus eventos y mundo3(dt, w, t) lo que cambia fotograma a fotograma.
import { deEnemigos } from './zonas/index.js';
import * as T from '../lib/three.module.js';
import { hex, mix, noise } from './geo.js';
import { sfx } from './audio.js';
import { PROPS, mundoHueso } from './mobs.js';
const [_d, _f, _u, _x, _y, _z, _r, _p] = Array.from({ length: 8 }, () => new T.Vector3()), _m = new T.Matrix4(), O4 = new T.Vector4();
const TAU = Math.PI * 2, H = Math.PI / 2, R1 = Math.random, r2 = v => (R1() - .5) * v, cl = (v, a, b) => Math.max(a, Math.min(b, v)), LAN = [.86, .89, .93], CLO = 2;
const sh = (c, k) => (typeof c === 'string' ? hex(c) : c).map(v => v * k), sst = (a, b, v) => { const t = cl((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const SK = { marmol: 1.0, lancera: 1.0, sombra: 1.02 };
const tij = s => g => g.at(0, 0, 0, -H, 0, 0, () => g.pieza('tijera', { s: [s, 1, 1] }));
Object.assign(PROPS, {
  fx_tijera: tij(1), fx_tijera2: tij(-1),
  // tambor de cardar, tres metros a lo largo de X, con púas curvas de hierro y borra enganchada
  fx_rodillo: g => {
    const q0 = g.q; g.q = 1; g.at(0, 0, 0, 0, 0, H, () => g.tonel([[-1.5, .285], [-.5, .30], [.5, .30], [1.5, .285]], { n: 13, aros: [-1.46, -.72, -.02, .66, 1.40], c: '#6a5038', aw: .06 })); g.q = q0;
    g.mat('#7d756e', .75, .4, 0, 31); for (let i = 0; i < 96; i++) { const a = i * 2.39996, x = -1.4 + 2.8 * ((i * .7548) % 1), c = Math.cos(a), s = Math.sin(a), P = (r, k) => [x, c * r - s * k, s * r + c * k]; g.tube([P(.27, 0), P(.42, .02), P(.53, .10)], [.021, .015, .002], { seg: 4, sub: 1, cap: 0 }); }
    for (let i = 0; i < 9; i++) { const a = i * 2.4, x = -1.25 + i * .31; g.at(x, Math.cos(a) * .30, Math.sin(a) * .30, a, 0, 0, () => g.pieza('vellon3', { s: [.34, .26, .34], c: sh('#f4f4f0', .42) })); } },
  // lona de vela: cuelga de la verga y embolsa hacia +z. Se escala en z según sopla
  fx_lona: g => { const P = (u, v) => { const w = 1.35 + .30 * v, b = Math.sin(v * Math.PI * .86) * (1 - Math.pow(Math.abs(u * 2 - 1), 2.4) * .75); return [(u - .5) * 2 * w, 4.32 - v * 2.75 - .10 * Math.sin(u * Math.PI), .10 + b]; };
    for (const f of [1, 0]) g.mat('#ffffff', 0, .95, 0, 12).grid(22, 18, (u, v) => { const p = P(u, v); return f ? p : [p[0], p[1], p[2] - .01]; }, { flip: f ^ 1, cf: (X, Y, Z, u, v) => { const cos = Math.abs((u * 6) % 1 - .5) > .455 ? .72 : 1, c = mix(hex('#dcd6c6'), hex('#8c8270'), .5 * sst(.55, .9, noise(u * 5, v * 5, 3) + .3 * v)); return sh(c, (f ? 1 : .6) * cos * (.72 + .35 * noise(X * 3, Y * 3, 2))); } });
    g.mat('#5a4634', 0, .9, 0, 25).tube([[-1.5, 4.34, .06], [0, 4.40, .06], [1.5, 4.34, .06]], [.05, .075, .05], { seg: 7, sub: 1 }); g.mat('#8a7048', 0, .95, 0, 12); for (let i = 0; i < 7; i++) { const x = -1.2 + i * .4; g.tube(Array.from({ length: 7 }, (_, j) => [x + .01 * j, 4.36 + Math.cos(j) * .085, .06 + Math.sin(j) * .085]), .013, { seg: 4, sub: 1, cap: 0 }); } },
});
// garra de sombra que sale del suelo: mano negra enorme con el antebrazo deshecho en jirones
Object.assign(PROPS, {
  fx_garrasom: g => { g.at(0, .34, 0, -.25, 0, 0, () => g.at(0, 0, 0, Math.PI, 0, 0, () => g.pieza('garra', { s: .50, c: '#0c0913', r: .8 }))); g.mat('#0b0811', 0, .95, 0, CLO).loft([{ y: -.05, x: .15, z: .13 }, { y: .12, x: .10, z: .09 }, { y: .36, x: .075, z: .06 }], { seg: 9 }); for (let i = 0; i < 7; i++) { const a = i * .9; g.mat(i % 2 ? '#0b0811' : '#221638', 0, .95, 0, CLO).tube([[Math.cos(a) * .10, .02, Math.sin(a) * .10], [Math.cos(a) * .17, .16, Math.sin(a) * .16], [Math.cos(a) * .15, .34 + .05 * (i % 3), Math.sin(a) * .15]], [.035, .022, .002], { seg: 4, sub: 1 }); } },
  // velo que le echan encima a un aliado: paño blanco con cenefa de oro, abierto por delante
  fx_velo: g => { for (const f of [1, 0]) g.mat('#d8cdb8', 0, .85, 0, CLO).grid(34, 16, (u, v) => { const a = H + .42 + u * (TAU - .84), s = Math.sin(Math.min(1, v * 2.6) * H), r = .17 * s + .20 * Math.pow(v, 1.4) + .022 * Math.sin(a * 9) * v - (f ? 0 : .006); return [Math.cos(a) * r * 1.12, 1.93 - v * 1.12 - .09 * Math.abs(Math.sin(a * 3.5)) * v * v + .04 * (1 - s), Math.sin(a) * r * (Math.sin(a) < 0 ? 1.1 : .95)]; }, { flip: f ^ 1, cf: (x, y, z, u, v, q) => v > .93 ? sh('#a87c38', f ? 1 : .4) : sh(mix(q, hex('#5a4a44'), .55 * sst(.45, .8, noise(u * 9, v * 5, 2)) * v), (f ? 1 : .42) * (.66 + .36 * (Math.sin(u * TAU * 9) * .5 + .5))) }); },
});
export const USA3 = { ...deEnemigos('usa'), sombra_farera: ['fx_garrasom'], esquilador: ['fx_tijera', 'fx_tijera2'] };
export const ACTO3 = {
  // jirones de lana arrastrados por el aire
  lana(x, z, a, n, v = 9, ab = 12, y0 = .15) { const F = this.fx, c = Math.cos(a), s = Math.sin(a); for (let i = 0; i < n; i++) { const u = r2(ab), l = r2(ab * 1.2), k = v * (.7 + .6 * R1()); F.s({ x: x - c * 3 + c * l - s * u, y: y0 + R1() * R1() * 2, z: z - s * 3 + s * l + c * u, vx: c * k + r2(1), vz: s * k + r2(1), vy: .1 + R1() * .9, g: .5, dr: .15, L: .9 + .6 * R1(), s0: .07 + .12 * R1(), s1: .05 + .10 * R1(), ty: 17, no: 1, c: LAN, a: .8, r: R1() * 6 }); } },
  borra(x, z, n = 12, y = .8) { const F = this.fx; for (let i = 0; i < n * F.q; i++) { const a = R1() * TAU, v = 1 + R1() * 4; F.s({ x, y: y + r2(.6), z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: 1 + R1() * 3, g: 4, dr: 2.2, L: .7 + .7 * R1(), s0: .10 + .16 * R1(), s1: .08, ty: 17, no: 1, c: LAN, a: .9, r: R1() * 6 }); } F.dust(x, z, .8, 5, LAN, .4); },
  // humo de sombra: jirones negros que se quedan pegados al suelo
  humo(x, z, n = 8, y = .8, v = 1.2, L = .8) { const F = this.fx; for (let i = 0; i < n * F.q; i++) { const a = R1() * TAU, d = R1() * .35; F.s({ x: x + Math.cos(a) * d, y: y * (.2 + 1.3 * R1()), z: z + Math.sin(a) * d, vx: Math.cos(a) * v * R1(), vz: Math.sin(a) * v * R1(), vy: -.3 + .9 * R1(), dr: 1.8, L: L * (.6 + .6 * R1()), s0: .35 + .3 * R1(), s1: 1.0 * v, ty: 8, no: 1, c: [.035, .02, .06], a: .55, r: R1() * 6 }); } },
  acto3(e, w) {
    const F = this.fx, p = w.p, S = () => this.snd(e.x, e.z, p);
    switch (e.t) {
      case 'racha': sfx('ola', { v: e.pre ? .28 : .6, p: e.pre ? 2.1 : 1.65, gap: 700 }); if (!e.pre) { this.lana(p.x, p.z, e.a, 26 * F.q | 0); sfx('swL', { v: .35, p: .42, gap: 900 }); this.shake = Math.max(this.shake, .07); } return 1;
      case 'lona': sfx('chain', { ...S(), v: .9 }); sfx('swH', { ...S(), v: .9, p: .5, dl: .22 }); F.dust(e.x, e.z, 1.2, 8, [.7, .68, .62], .4); this.shake = Math.max(this.shake, .2); return 1;
      case 'carda': sfx('gore', { ...S(), v: .7, gap: 90 }); sfx('crack', { ...S(), v: .5, p: 1.3, gap: 120 }); this.borra(e.x, e.z, 9); this.stain(e.x, e.z, e.r ? e.r * 1.1 : .6, [.095, .007, .01]); this.shake = Math.max(this.shake, e.yo ? .4 : .14); if (e.yo) this.hu = .5; return 1;
      case 'topa': sfx('slam', { ...S(), v: .8, p: 1.15 }); sfx('goAtk', { ...S(), v: .5, p: 1.5 }); this.borra(e.x + Math.cos(e.a) * .6, e.z + Math.sin(e.a) * .6, 16, 1); this.shake = Math.max(this.shake, .3); return 1;
      case 'arranca': this.humo(e.x, e.z, 34, .3, 3, 1.2); for (let i = 0; i < 7; i++) this.at.brota('fx_garrasom', e.x + Math.cos(i * .9) * .75, e.z + Math.sin(i * .9) * .75, { h: .55, w: .6, a: i * .9 + 2, ti: .16, dl: i * .03, L: .7 }); sfx('rise', { ...S(), v: 1, p: .55 }); sfx('swH', { ...S(), v: .9, p: .4 }); this.shake = Math.max(this.shake, .45); return 1;
      case 'vuelve': this.humo(e.x, e.z, 26, .9, 2.4, 1); sfx('swL', { ...S(), v: .7, p: .4 }); return 1;
      case 'ecogolpe': { const c = Math.cos(e.a), s = Math.sin(e.a), n = e.lj ? 11 : 5; for (let i = 0; i < n; i++) { const d = .8 + i * (e.lj ? .75 : .42); this.at.brota('fx_garrasom', e.x + c * d - s * r2(.5), e.z + s * d + c * r2(.5), { h: 1.1 + .4 * R1(), w: 1, a: H - e.a + r2(.8), ti: .09, dl: i * .022, L: .55 }); } this.humo(e.x + c, e.z + s, 12, .6, 2); sfx('swH', { ...S(), v: .9, p: .5 }); sfx('slam', { ...S(), v: .45, p: .7, dl: .08 }); return 1; }
      case 'ecotoca': this.humo(e.x, e.z, 18, 1, 2); sfx('freeze', { ...S(), v: .7, p: .55 }); this.hu = .5; this.shake = Math.max(this.shake, .3); return 1;
      case 'sellono': F.sparks(e.x, 1.1, e.z + .3, 7, [1, .75, .4], H, 1.4, 5); sfx('crack', { ...S(), v: .5, p: 1.7, dl: .2 }); return 1;
      case 'agrieta': F.dust(e.x, e.z + .3, 1.2, 9, [.3, .27, .28], .5); F.chunks(e.x, e.z + .4, e.n > 1 ? 26 : 10, [.10, .09, .11], .8, 4, 5, .2); this.humo(e.x, e.z, 14, 1, 2); sfx('slam', { ...S(), v: 1, p: e.n > 1 ? .7 : 1.1 }); sfx('crack', { ...S(), v: .9 }); if (e.n > 1) { sfx('chain', { ...S(), v: 1 }); F.sparks(e.x, 1.2, e.z + .3, 16, [1, .7, .3], H, 3, 7); } this.shake = Math.max(this.shake, e.n > 1 ? .5 : .28); return 1;
      case 'sombradash': this.humo(e.x, e.z, 16, .9, 1.6); sfx('swH', { ...S(), v: .7, p: .55 }); return 1;
      case 'velo': { sfx('swL', { ...S(), v: .7, p: .7 }); const o = w.mobs.find(m => m.id === e.id); if (o) o.vk = 0; return 1; }
      case 'velofin': for (let i = 0; i < 9 * F.q; i++) { const a = R1() * TAU; F.s({ x: e.x, y: 1.2 + r2(.6), z: e.z, vx: Math.cos(a) * 2.4, vz: Math.sin(a) * 2.4, vy: 1 + R1() * 2, g: 4.5, dr: 1.6, L: .9 + .4 * R1(), s0: .26, s1: .2, ty: 25, no: 1, c: [.80, .74, .62], r: a, vr: 6 }); } sfx('swL', { ...S(), v: .6, p: 1.3 }); return 1;
      case 'telehit': if (/^sombra/.test(e.src?.k)) { for (let i = 0; i < 6; i++) { const a = i * 1.05 + R1(), d = i ? e.r * .52 : 0; this.at.brota('fx_garrasom', e.x + Math.cos(a) * d, e.z + Math.sin(a) * d, { h: i ? 1.15 : 1.9, w: i ? 1 : 1.5, a: H - Math.atan2(-Math.sin(a), -Math.cos(a)), ti: .10, dl: i * .012, L: .75 }); } this.humo(e.x, e.z, 14, .5, 2.4); sfx('swH', { ...S(), v: .8, p: .6 }); sfx('slam', { ...S(), v: .5, p: .8, gap: 110 }); return 1; } return 0;
      case 'die': if (/^sombra/.test(e.k)) this.humo(e.x, e.z, 26, .9, 2.4, 1.1); if (e.k === 'carnero') this.borra(e.x, e.z, 26, .9); return 0;
      case 'anda': this.hr = .001; for (let i = 0; i < 4; i++) sfx('shrine', { v: .9, p: .8, dl: i * .7, gap: 0 }); sfx('chain', { v: .7, p: .6 }); sfx('slam', { v: .6, p: .5, dl: .3 }); this.shake = Math.max(this.shake, .5); return 1;
      case 'puerta': if (e.o.k === 'q_balas') for (let i = 0; i < 6; i++) { const a = e.o.a || 0, q = (i - 2.5) * 1.3; this.borra(e.x + Math.cos(a) * q, e.z - Math.sin(a) * q, 14, 1); } return 0;
    } return 0;
  },
  // brazo de sombra que corre por el suelo desde quien lo hunde hasta donde va a salir la garra
  presombra(a, u, dt) { const s = a.src, F = this.fx, dx = a.x - s.x, dz = a.z - s.z, L = Math.hypot(dx, dz) || 1, k = Math.min(1, u * 1.5), an = Math.atan2(dz, dx), q = L * k; F.no.add(s.x + dx / L * q / 2, .05, s.z + dz / L * q / 2, q * 1.25, .55, 12, 1, .01, .005, .02, .85, an); if (u > .5) F.no.add(a.x, .055, a.z, a.r * 1.9 * Math.min(1, (u - .5) * 2.6), a.r * 1.5 * Math.min(1, (u - .5) * 2.6), 12, 1, .01, .005, .02, .9, 0); if (R1() < dt * 34 * F.q) this.humo(s.x + dx / L * q, s.z + dz / L * q, 1.6, .25, .7, .6); },
  mundo3(dt, w, t) {
    // sin sombra propia mientras anda suelta
    const ss = !!(w.eco || w.duelo); if (ss !== !!this.sinS || ss && this.sinH !== this.hero) { this.sinS = ss; this.sinH = this.hero; this.hero?.root.traverse(m => { if (m.isMesh && (m.cs0 ??= m.castShadow ? 1 : 0)) m.castShadow = !ss; }); }
    const sd0 = this.sd.d, Hz = Math.hypot(sd0.x, sd0.z) || 1, lx = -sd0.x / Hz, lz = -sd0.z / Hz, la = Math.atan2(lz, lx), S9 = o => { if (o.hid || o.dead && o.dt > 1 || Math.abs(o.x - this.cx) > 19 || Math.abs(o.z - this.cz) > 16) return; const k = o.k === 'sombra' ? 1 : 1.5; this.fx.no.add(o.x + lx * k, .05, o.z + lz * k, k * 2.3, .8, 12, 1, .01, .006, .025, .62, la); if (dt > .001 && R1() < dt * (o.mv > 1 ? 20 : 6) * this.fx.q) this.humo(o.x, o.z, 1.6, .7, .5, .8); };
    for (const m of w.mobs) { if (/^sombra/.test(m.k)) S9(m); if (m.velo > 0 && !m.hid) { m.vk = Math.min(1, (m.vk || 0) + dt * 3); const k = m.sc * (SK[m.k] || 1), f = m.vk; this.at.pon('fx_velo', m.x, (1 - f) * 1.4 + .015 * Math.sin(t * 5 + m.id), m.z, H - m.a, 0, 0, k * (.5 + .5 * f), k, k * (.5 + .5 * f)); } } for (const g of w.gente) if (g.sombra) S9(g);
    // el reloj vuelve a andar: el sol cruza por el fondo y la tarde se hace noche violeta
    if (this.L && w.z?.b === 'reloj') { if (w.hora) this.hr = Math.min(1, (this.hr || .001) + dt / 6); else this.hr = 0; if (this.hr !== this.hr0) { const f = this.hr0 = this.hr, k = f * f * (3 - 2 * f), L = this.L, s0 = L.so, a0 = Math.atan2(s0[2], s0[0]), a1 = -.42, a = (a0 > 0 ? a0 - TAU : a0) + (a1 - (a0 > 0 ? a0 - TAU : a0)) * k, h0 = s0[1] / Math.hypot(s0[0], s0[2]), h = h0 * (1 - .15 * k) + .35 * Math.sin(k * Math.PI), d = new T.Vector3(Math.cos(a), h, Math.sin(a)).normalize(), q = new T.Vector3(0, 1, 0).cross(d).normalize(); this.sd = { d, r: q, u: d.clone().cross(q) }; const C = (o, x, y) => o.set(x).lerp(new T.Color(y), k); C(this.sun.color, L.sun, '#a99af0'); this.sun.intensity = L.si * (1 - .42 * k); C(this.hemi.color, L.hemi[0], '#6a68b8'); C(this.S.fog.color, L.fog, '#5e5288'); C(this.S.background, L.fog, '#5e5288').multiplyScalar(.8); } } else this.hr0 = undefined;
    const F = this.fx, p = w.p, V = w.viento, cerca = o => Math.abs(o.x - this.cx) < 19 && Math.abs(o.z - this.cz) < 16;
    if (V) { this.vk = (this.vk || 0) + ((V.on ? V.k : 0) - (this.vk || 0)) * Math.min(1, dt * 5);
      for (const z of V.Z) { const on = V.on === z && !V.quieto, k = on ? this.vk : 0; if (cerca(z.o)) { const a = z.o.va ?? z.a, b = .10 + .95 * k + (.03 + .07 * k) * Math.sin(t * (3 + 9 * k)) + .03 * Math.sin(t * 5.3); this.at.pon('fx_lona', z.o.x, this.env.hgt(z.o.x, z.o.z), z.o.z, H - a, 0, 0, 1, 1, b); }
        for (const q of z.rod) if (cerca(q)) { q.g = (q.g || 0) + dt * (V.quieto ? 0 : 2.4 + 9 * k); this.at.pon('fx_rodillo', q.x, .92 + this.env.hgt(q.x, q.z), q.z, Math.atan2(-q.uz, q.ux), q.g, 0, 1); } }
      if (dt > .001 && V.on && !V.quieto && V.k > .02 && R1() < dt * (V.k > .5 ? 42 : 13) * F.q) this.lana(this.cx, this.cz, V.a, 1, V.k > .5 ? 10 : 3.2, 17); }
    // tijeras: abren mientras prepara, aguantan abiertas y cierran de golpe
    for (const m of w.mobs) if (m.k === 'esquilador' && m.A && !m.hid && cerca(m) && !(m.dead && m.dt > 5.5)) { const u = m.w > 0 ? 1 - m.w / m.wm : m.rc > 0 && !m.dead ? 1.01 : 0, f = m.w > 0 ? (u < .38 ? .10 + .62 * Math.sin(u / .38 * H) : u < .84 ? .72 + .02 * Math.sin(u * 60) : .72 - .80 * Math.pow((u - .84) / .16, 1.6)) : u ? -.06 : .10; m.tj = m.w > 0 ? f : (m.tj ?? f) + (f - (m.tj ?? f)) * Math.min(1, dt * 14);
      // a dos manos, una en cada brazo de la tijera: en reposo va de mano a mano; al atacar apunta al frente
      const A = mundoHueso(m, 8, [0, -.09, .02]), B = mundoHueso(m, 5, [0, -.09, .02]); if (!A || !B) continue; const at = m.at_ = (m.at_ || 0) + ((m.w > 0 || m.rc > 0 ? 1 : 0) - (m.at_ || 0)) * Math.min(1, dt * 12), k = m.sc * 1.08, c = Math.cos(m.a), s = Math.sin(m.a), d = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], g = d[0] * c + d[2] * s < 0 ? -1 : 1; _d.set(d[0] * g, d[1] * g, d[2] * g).normalize(); if (m.dead) _f.copy(_d); else _f.set(c, -.10, s); _d.lerp(_f, at).normalize(); _u.set(-_d.x * _d.y, 1 - _d.y * _d.y, -_d.z * _d.y).normalize(); _x.crossVectors(_u, _d); const y0 = this.env.hgt(m.x, m.z), q = (.26 - .30 * at) * k;
      _p.set((A[0] + B[0]) / 2 - _d.x * q, (A[1] + B[1]) / 2 - _d.y * q + y0, (A[2] + B[2]) / 2 - _d.z * q);
      for (const l of [1, -1]) { const cs = Math.cos(m.tj), sn = Math.sin(m.tj) * l; _y.copy(_d).multiplyScalar(cs).addScaledVector(_x, sn); _z.copy(_u).negate(); _r.crossVectors(_y, _z); _m.makeBasis(_r.multiplyScalar(k), _y.multiplyScalar(k), _z.multiplyScalar(k)).setPosition(_p); this.I(l > 0 ? 'fx_tijera' : 'fx_tijera2').add(_m, O4, O4); } }
  },
};
