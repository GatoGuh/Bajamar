// Lo que se ve y se oye de la Escalinata (el coloso y sus peldaños, los centinelas) y del Jardín Alto (relicarios y la pasada del Serafín). Se mezcla en Render.
import { sfx } from './audio.js';
import { EC } from './fx.js';
import { PROPS, mundoHueso } from './mobs.js';
const R1 = Math.random, TAU = Math.PI * 2, H = Math.PI / 2, r2 = v => (R1() - .5) * v, MA = [.62, .58, .52], ORO = [1, .72, .30], PL = [.90, .87, .82];
PROPS.fx_peldano = g => g.pieza('es_peldano'); PROPS.fx_tramoc = g => g.pieza('es_roto');
export const CLAUSTRO = {
  plumas(x, z, n, y = 1.4, v = 3) { const F = this.fx; for (let i = 0; i < n * F.q; i++) { const a = R1() * TAU, k = v * R1(); F.s({ x: x + r2(.8), y: y + r2(.8), z: z + r2(.8), vx: Math.cos(a) * k, vz: Math.sin(a) * k, vy: .6 + 2 * R1(), g: 1.7, dr: 1.5, L: 1.5 + R1(), s0: .20, s1: .17, ty: 25, no: 1, c: PL, r: a, vr: 5 }); } },
  claustro(e, w) {
    const F = this.fx, p = w.p, S = () => this.snd(e.x, e.z, p);
    switch (e.t) {
      case 'golpearca': sfx('hitM', { ...S(), v: .9, p: .8 }); sfx('shrine', { ...S(), v: .35, p: 1.8, gap: 200 }); F.sparks(e.x + r2(.6), 1.5, e.z + .5, 9, ORO, H, 1.6, 6); F.chunks(e.x, e.z + .5, 3, [.80, .55, .18], .5, 3, 4, .09); this.shake = Math.max(this.shake, .13); return 1;
      case 'qobj': if (!/^q_arca/.test(e.k)) return 0; { const o = w.obj.find(o => o.x === e.x && o.z === e.z); if (o) this.env.swap(o); } return 1;
      case 'reliquia': sfx('crack', { ...S(), v: 1, p: 1.2 }); sfx('hitM', { ...S(), v: 1, p: .5 }); sfx('bossH', { v: .8, p: 1.25, dl: .35 }); F.chunks(e.x, e.z + .3, 26, [.80, .55, .18], .9, 4, 7, .14); F.dust(e.x, e.z, 1.8, 10, [.7, .62, .5], .35); this.plumas(e.x, e.z, e.key === 'ala' ? 30 : 8, 1.8); this.shake = Math.max(this.shake, .5); return 1;
      case 'sellado': sfx('chain', { v: .5, p: .7 }); return 1;
      case 'sobrevuela': sfx('swH', { v: .9, p: .4 }); sfx('swL', { v: .7, p: .35, dl: .5 }); return 1;
      case 'telehit': if (!e.brasa) return 0; F.fuego(e.x, e.z, e.r * .8); this.stain(e.x, e.z, e.r * .8, [.03, .024, .02], 6, 1); this.light(e.x, e.z, EC.f, 26, .3, 1.2); this.shake = Math.max(this.shake, .10); sfx('brasaB', { ...S(), v: .7, gap: 90 }); return 1;
      case 'arrodilla': sfx('goDie', { ...S(), v: 1, p: .7 }); sfx('slam', { ...S(), v: 1, p: .6, dl: .15 }); F.dust(e.x, e.z, 2.6, 16, MA, .5); this.shake = Math.max(this.shake, .4); return 1;
      case 'bossup': sfx('goAtk', { ...S(), v: 1, p: .7 }); F.dust(e.x, e.z, 2.2, 12, MA, .4); return 1;
      case 'derriba': sfx('goDie', { ...S(), v: 1, p: .55 }); sfx('boom', { v: 1, p: .5, dl: .12 }); F.tierra(e.tx, e.tz, 4.5, MA); F.chunks(e.tx, e.tz, 40, MA, 3, 6, 9, .34); F.dust(e.tx, e.tz, 5.5, 34, MA, .55); this.shake = 1; this.slow = .45; return 1;
      case 'despierta': { const n = e.n; F.chunks(e.x, e.z, n > 1 ? 26 : 5, MA, .5, 3, n > 1 ? 7 : 4, .12); F.dust(e.x, e.z, n > 1 ? 1.8 : .8, n > 1 ? 12 : 3, MA, .4); sfx('crack', { ...S(), v: n > 1 ? 1 : .5, p: 1.2 - .3 * Math.min(1, n) }); if (n > 1) { sfx('goAtk', { ...S(), v: .9 }); sfx('shrine', { ...S(), v: .7, p: 1.2 }); this.shake = Math.max(this.shake, .35); } return 1; }
    } return 0;
  },
  // peldaño lanzado: sale de las manos del coloso, hace su parábola y su sombra lo espera abajo
  prepeld(a, u, dt) { const s0 = Math.max(0, (u - .28) / .72), x = a.x0 + (a.x - a.x0) * s0, z = a.z0 + (a.z - a.z0) * s0, y = 3.0 * (1 - s0) + 4.6 * 4 * s0 * (1 - s0) * .62 + .2; this.at.pon('fx_peldano', x, y + (u < .28 ? .5 * Math.sin(u / .28 * H) : 0), z, a.id + s0 * 4, s0 * 11, s0 * 3, 1.05); if (s0 > 0) this.fx.no.add(a.x, .05, a.z, a.r * (1.9 - .8 * s0), a.r * (1.6 - .7 * s0), 12, 1, 0, 0, 0, .12 + .5 * s0 * s0, 0); if (s0 > 0 && R1() < dt * 34 * this.fx.q) this.fx.s({ x, y, z, vy: .3, L: .6, s0: .25, s1: .8, ty: 8, no: 1, c: MA, a: .35, r: R1() * 6 }); },
  mundoC(dt, w, t) {
    const an = dt > .001, F = this.fx;
    for (const m of w.mobs) if (m.carga === 1 && !m.dead && !m.hid && m.k === 'coloso') { const K = m.sc, b = mundoHueso(m, 1, [0, .25, -.62]) || [m.x - Math.cos(m.a) * .8 * K, 1.6 * K, m.z - Math.sin(m.a) * .8 * K]; this.at.pon('fx_tramoc', b[0], b[1] + this.env.hgt(m.x, m.z), b[2], H - m.a, -1.15, 0, .92 * K); }
    for (const g of w.gente) if (g.k === 'serafin' && g.alt) { if (an) { for (let i = 0; i < 2; i++) if (R1() < dt * 34 * F.q) F.s({ x: g.x + r2(2.4), y: 3.6 + r2(1), z: g.z + r2(2.4), vx: r2(1), vz: r2(1), vy: -1, g: 1.4, dr: 1.2, L: 1.6, s0: .2, s1: .16, ty: 25, no: 1, c: PL, r: R1() * 6, vr: 5 }); if (R1() < dt * 40 * F.q) F.s({ x: g.x + r2(2), y: 3.6 + r2(1), z: g.z + r2(2), vy: -3, g: 5, L: .9, s0: .16, s1: .04, ty: 0, c: EC.f }); } F.no.add(g.x + 1.2, .06, g.z + .8, 4.6, 2.0, 12, 1, 0, 0, 0, .55, g.a + H); F.no.add(g.x + 1.2, .06, g.z + .8, 1.6, 3.4, 12, 1, 0, 0, 0, .5, g.a + H); }
  },
};
