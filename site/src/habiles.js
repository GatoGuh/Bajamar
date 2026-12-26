// Efectos de las habilidades del héroe. Cada una responde con su propia materia: el tajo abre un surco, el salto levanta
// losas, la nova corre como escarcha por las grietas, la brea burbujea… Sin aros, conos ni líneas limpias.
// Se mezcla con la clase Ataques (ataques.js), de la que usa `brota`, `rompe`, `hiela`, `arde`, `cae`, `pon` y `trueno`.
import { hex, mix, noise } from './geo.js';
import { PROPS } from './mobs.js';
import { EC } from './fx.js';
import { sfx } from './audio.js';
const TAU = Math.PI * 2, H = Math.PI / 2, R1 = Math.random, lerp = (a, b, t) => a + (b - a) * t, r2 = v => (R1() - .5) * v;
const BON = 5, WOO = 6, RUS = 9, SMO = 13, CLO = 2;
const ORO = [1, .74, .30], TOR = [.50, .72, 1], VIO = [.52, .40, 1], TIERRA = [.36, .3, .24], ACERO = [.62, .74, .8];
const brillo = (n, c0, c1, g) => (x, y, z) => { const k = noise(x * n, y * n, z * n), h = Math.max(0, Math.min(1, (.47 - Math.abs(k - .5) * 5.4) * 2.2)); return [...mix(c0, c1, h), g * h]; };

// ---------- piezas ----------
Object.assign(PROPS, {
  // ascua: carbón partido con el fuego en las grietas
  fx_ascua: g => { g.mat('#241a18', 0, .85, 0, RUS).ball(0, 0, 0, .5, .44, .47, { seg: 13, sh: (a, b) => { const x = Math.cos(a) * Math.sin(b), y = Math.cos(b), z = Math.sin(a) * Math.sin(b); return .72 + .55 * noise(x * 2 + 9, y * 2, z * 2) + .16 * noise(x * 6, y * 6, z * 6); }, cf: brillo(5.2, [.035, .026, .024], [1, .27, .03], 1.7) }); },
  // terrón: suelo arrancado; la pieza (tallada a caras, como la roca) está en ataques.js
  // espina de zarza: base leñosa, curva y punta de hueso
  fx_puya: g => { g.mat('#4a2a1e', 0, .55, 0, BON).tube([[0, -.02, -.42], [0, .015, -.15], [0, .03, .14], [0, -.03, .5]], [.05, .062, .036, .001], { seg: 7, sub: 3, cf: (x, y, z, u, v) => mix([.13, .055, .04], [.74, .62, .46], Math.pow(v, 1.6) * (.8 + .4 * noise(u * 9, v * 14, 2))) }); g.tube([[0, .02, -.2], [.05, .1, -.3]], [.024, .001], { seg: 4 }); },
  // esquirla de hierro del cepo
  fx_metralla: g => { g.mat('#6b625c', .85, .42, 0, RUS); const P = [[-.22, 0, -.1], [.1, .03, -.16], [.26, 0, .04], [.02, .02, .2], [-.18, 0, .12]]; for (const s of [1, -1]) g.grid(5, 1, (u, v) => { const p = P[Math.round(u * 5) % 5]; return v ? [0, s * .05, 0] : p; }, { flip: s > 0 ? 1 : 0 }); },
  // burbuja de brea: domo espeso con el borde descolgado
  fx_brea: g => { g.mat('#0b0a10', 0, .3, 0, SMO).grid(20, 8, (u, v) => { const a = u * TAU, b = v * H, c = Math.cos(a), s = Math.sin(a), k = (.72 + .5 * noise(c * 1.4 + 3, v * 1.3, s * 1.4 + 3) + .14 * Math.sin(a * 5) * (1 - v)) * (1 + .5 * Math.pow(1 - v, 5)); return [c * Math.cos(b) * .5 * k + .05 * v, Math.pow(Math.sin(b), 1.3) * (.27 + .12 * noise(c + 2, 3, s + 2)), s * Math.cos(b) * .5 * k]; }, { close: 1, flip: 1, cf: (x, y, z) => { const n = noise(x * 5, y * 5, z * 5); return mix([.012, .012, .02], [.06, .05, .075], n * n); } }); },
  // pedazo de contrato: pergamino rasgado y combado con renglones y un resto de lacre
  fx_papel: g => { for (const f of [1, 0]) g.mat('#cdb98a', 0, .9, 0, CLO).grid(7, 6, (u, v) => { const x = (u - .5) * .5, y = (v - .5) * .62, r = 1 - .3 * noise(u * 5, v * 5, 3) * (Math.abs(u - .5) + Math.abs(v - .5)); return [x * r, y * r, .09 * Math.sin(u * 3 + 1) - .12 * (v - .4) * (v - .4) * 2 + (f ? .003 : 0)]; }, { flip: f ^ 1, cf: (x, y, z, u, v, q) => { const l = Math.round(v * 6) % 2 && u > .1 && u < .85 ? .45 : 1, e = Math.min(u, 1 - u, v, 1 - v) < .1 ? .55 : 1; return [q[0] * l * e, q[1] * l * e * .96, q[2] * l * e * .9]; } }); g.mat('#8a120d', 0, .3, .03, SMO).ball(.12, -.2, .02, .05, .05, .018, { seg: 8 }); },
});
// piezas que usa cada habilidad: se construyen al entrar en la zona para que el primer uso no dé un tirón
const DE = { tajo: ['fx_hielo'], maremoto: ['fx_terron', 'fx_canto'], remolino: ['fx_canto'], salto: ['fx_roca', 'fx_terron', 'fx_canto'], arpon: ['harpoon'], abanico: ['fx_puya'], vigia: ['fx_puya', 'turret'], boya: ['fx_metralla', 'mine'], bengala: ['fx_ascua', 'fx_brasa'], nova: ['fx_hielo'], orbe: ['fx_rayo'], tinta: ['fx_brea'], cardumen: ['fish'], bramido: ['fx_canto'], paso: ['fx_papel'], andanada: ['harpoon'], sentencia: ['fx_sentencia', 'fx_luz', 'fx_ala'], pararrayos: ['fx_rayo'] };
export const deHabil = C => (C.sk || []).flatMap(q => q ? [...(DE[q.s.id] || []), ...(q.el === 'f' ? ['fx_ascua', 'fx_brasa'] : q.el === 'c' ? ['fx_hielo'] : [])] : []);
const quad = (F, x, y, z, vx, vy, vz, o) => F.s({ x, y, z, vx, vy, vz, r: R1() * 6, ...o });
const polvo = (F, x, z, vx, vz, s, a = .32, c = [.42, .36, .29]) => quad(F, x, .22, z, vx, .5 + R1() * .5, vz, { dr: 2.8, L: .5 + R1() * .4, s0: s * .5, s1: s * 1.8, ty: 8, no: 1, c, a });

export const HABIL = {
  // ---------- cosas sueltas con peso: ruedan, rebotan o se quedan clavadas ----------
  suelta(k, x, y, z, o = {}) { const V = this.v ||= []; if (V.length > 90) V.shift(); V.push({ k, x, y, z, vx: 0, vy: 0, vz: 0, g: 16, rx: R1() * 6, ry: R1() * 6, wx: r2(16), wy: r2(16), s: 1, L: 1, t: 0, y0: this.R.env.hgt(x, z), ...o }); },
  luego(dl, fn) { (this.lu ||= []).push({ t: dl, fn }); },
  sueltos(dt, t) {
    const L = this.lu ||= []; let j = 0; const Q = L.slice(); L.length = 0; for (const q of Q) { q.t -= dt; if (q.t <= 0) q.fn(); else L.push(q); }
    const V = this.v ||= [], F = this.R.fx, p = this.R.w0.p; for (const b of V) { b.t += dt; if (b.t > b.L) continue; V[j++] = b; const f = Math.max(0, (b.t - b.L + .25) / .25), s = b.s * (b.fix ? 1 : 1 - f) * Math.min(1, b.t * 14 + .4);
      if (b.orb) { const q = b.t / b.L; b.an += b.w * dt; const R = b.R * (.55 + .6 * q); b.x = p.x + Math.cos(b.an) * R; b.z = p.z + Math.sin(b.an) * R; b.y = b.y0 + b.h * Math.sin(q * 2.6) + .15; }
      else if (!b.fix) { b.vy -= b.g * dt; b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt; if (b.y < b.y0 + .08 && b.vy < 0) { b.y = b.y0 + .08; b.vy *= -.34; b.vx *= .55; b.vz *= .55; b.wx *= .5; b.wy *= .5; } }
      if (!b.fix) { b.rx += b.wx * dt; b.ry += b.wy * dt; }
      this.pon(b.k, b.x, b.y - (b.fix ? f * f * .5 : 0), b.z, b.ry, b.rx + (b.fix ? .16 * Math.exp(-b.t * 10) * Math.sin(b.t * 75) : 0), b.rz || 0, s);
      if (b.es && dt > .001 && R1() < dt * b.es) b.fn(b); } V.length = j; },
  // rayo por un camino quebrado, con ramas si se piden
  quiebra(P, y, c, w, L, dl = 0) { const B = (this.R.beams ||= []); for (let i = 1; i < P.length; i++) B.push({ ax: P[i - 1][0], az: P[i - 1][1], bx: P[i][0], bz: P[i][1], y: P[i][2] ?? y, t: -dl * i, L, w: w * (1 - .4 * i / P.length), c, s: R1() * 9 }); },

  // ---------- Tajo Doble: la hoja levanta tierra a su paso y deja el surco ----------
  tajo(e) {
    const R = this.R, F = R.fx, dir = e.n % 2 ? 1 : -1, n = Math.round(7 + e.r * 1.6), ar = e.arc * .92, d = .1, el = e.el; if (e.gh) for (let i = 0; i < 3; i++) polvo(F, e.x, e.z, r2(3), r2(3), .8);
    let ant = null; for (let i = 0; i < n; i++) { const u = (i + .5) / n, b = e.a - dir * ar + dir * 2 * ar * u, k = Math.sin(u * Math.PI), rr = e.r * (.78 + .16 * k + r2(.06)), x = e.x + Math.cos(b) * rr, z = e.z + Math.sin(b) * rr, tg = b + dir * H, prev = ant; ant = [x, z];
      this.luego(u * d, () => { const c = Math.cos(tg), s = Math.sin(tg), co = Math.cos(b), si = Math.sin(b);
        R.stain(x, z, .17 + .2 * k, [.045, .036, .028], 5, 1);
        polvo(F, x, z, c * 4.4 + co * 1.4, s * 4.4 + si * 1.4, .55 + .5 * k, .30);
        for (let j = 0; j < 2 * F.q; j++) quad(F, x, .12, z, c * (3 + R1() * 4) + co * 2, 1.6 + R1() * 3.4, s * (3 + R1() * 4) + si * 2, { g: 16, dr: .8, L: .45 + R1() * .3, s0: .09 + R1() * .1, s1: .06, ty: 31, no: 1, c: TIERRA.map(v => v * (.7 + R1() * .6)), vr: r2(16) });
        if (i % 3 === 1) F.sparks(x, .2, z, 3, EC.p, tg, .7, 9);
        if (el === 'f') { for (let j = 0; j < 2; j++) quad(F, x + r2(.35), .35 + R1() * .4, z + r2(.35), c * (2 + R1() * 3), .8 + R1(), s * (2 + R1() * 3), { dr: 2, L: .26 + R1() * .3, s0: .5 + R1() * .4, s1: 1 + R1() * .9, ty: 20, c: EC.f, a: .85 }); if (R1() < .3) quad(F, x, .5, z, c, 1.2, s, { L: .4, s0: .5, s1: .8 + R1() * 1.1, ty: 21, c: EC.f, r: r2(.5) }); if (i % 2) this.suelta('fx_ascua', x, .3, z, { vx: c * 3 + co * 2, vz: s * 3 + si * 2, vy: 2 + R1() * 2, s: .16 + R1() * .12, L: .8 }); }
        else if (el === 'c') { this.brota('fx_hielo', x, z, { h: .32 + .35 * k * (.6 + R1()), w: .5, a: tg, ti: .75, L: .5 + R1() * .3 }); if (i % 2) quad(F, x, .4, z, c * 4, 2, s * 4, { g: 11, L: .5, s0: .22, s1: .1, ty: 25, no: 1, c: [.7, .9, 1], vr: 8 }); }
        else if (el === 'l' && prev) { this.quiebra([[prev[0], prev[1]], [x, z]], .35, ORO, .55, .16); if (i % 3 === 0) F.sparks(x, .3, z, 4, ORO, tg, 1.4, 8); } }); }
    if (el !== 'p') R.light(e.x + Math.cos(e.a) * 1.5, e.z + Math.sin(e.a) * 1.5, el === 'l' ? ORO : EC[el], 18, .22);
  },
  // ---------- Quebrantasuelos: la grieta abre el suelo como una zanja, losas a los dos lados ----------
  zanja(e) {
    const R = this.R, F = R.fx, p = R.w0.p, i = e.i || 0, el = e.el, a = i && this.zj ? Math.atan2(e.z - this.zj[1], e.x - this.zj[0]) : p.a; if (!i) this.zj = [e.x - Math.cos(p.a), e.z - Math.sin(p.a)];
    const c = Math.cos(a), s = Math.sin(a), g = 1 + i * .09, k = el === 'f' ? 'fx_brasa' : el === 'c' ? 'fx_hielo' : 'fx_roca';
    // los bordes de la zanja: terrones volcados hacia fuera, mayores cuanto más lejos; el elemento asoma por el centro
    const rr = Math.min(e.r, 2.3); for (const l of [1, -1]) for (let j = 0; j < 3; j++) { const u = (j - 1) * rr * .5 + r2(.3), d = rr * (.30 + .12 * R1()) * l, h = (.62 + .5 * R1()) * g; this.brota('fx_terron', e.x + c * u - s * d, e.z + s * u + c * d, { h, w: h * (.8 + .4 * R1()), a: a + l * H + r2(.5), g: H + r2(.5), ti: .5 + .35 * R1(), dl: (u + rr) * .02, L: 1 + R1() * .5 }); }
    if (k !== 'fx_roca') for (let j = 0; j < 2; j++) this.brota(k, e.x + c * (j - .5) * rr + r2(.3), e.z + s * (j - .5) * rr + r2(.3), { h: (.55 + .35 * R1()) * g, w: .5, a: a + r2(1.5), ti: .3, dl: .03, L: .8 + R1() * .3 });
    for (let j = 0; j < 3; j++) R.stain(e.x + c * (j - 1) * e.r * .7 + r2(.2), e.z + s * (j - 1) * e.r * .7 + r2(.2), e.r * (.42 + .2 * R1()), [.022, .019, .018], 8, 1);
    for (let j = 0; j < (5 + i) * F.q; j++) { const l = R1() < .5 ? 1 : -1, v = 2 + R1() * 3; polvo(F, e.x + r2(e.r), e.z + r2(e.r), -s * l * v + c * 1.5, c * l * v + s * 1.5, .8 * g, .42); }
    F.chunks(e.x, e.z, 7, TIERRA, e.r * .5, 3 + i * .4, 6, .19); if (i % 2 === 0) this.suelta('fx_canto', e.x, .4, e.z, { vx: r2(6) + c * 2, vz: r2(6) + s * 2, vy: 5 + R1() * 3, s: .2 + R1() * .2, L: 1.1 });
    if (el === 'f') { this.arde(e.x, e.z, e.r * .6, .5); } else if (el === 'l') { const d = e.r * .8; this.quiebra([[e.x - c * d, e.z - s * d], [e.x - s * .4, e.z + c * .4], [e.x + c * d, e.z + s * d]], .25, ORO, .9, .22, .02); F.sparks(e.x, .3, e.z, 8, ORO, 0, 6.3, 8); } else if (el === 'c') quad(F, e.x, .6, e.z, 0, .6, 0, { L: .9, s0: 1, s1: 2.6, ty: 8, no: 1, c: [.72, .85, .94], a: .3 });
    R.light(e.x, e.z, el === 'p' ? [1, .6, .3] : el === 'l' ? ORO : EC[el], el === 'p' ? 12 : 40, .35);
    if (!i) { R.shake = Math.max(R.shake, .42); R.ky -= .16; R.stop = Math.max(R.stop || 0, .055); } else R.shake = Math.max(R.shake, .14);
    sfx(i ? 'grietaS' : 'grietaH', { ...(i ? R.snd(e.x, e.z, p) : {}), v: i ? .5 : 1, gap: 60 });
  },
  // ---------- Remolino: el aire arrastra lo que hay en el suelo alrededor del cuerpo ----------
  remolino(e) {
    const R = this.R, F = R.fx, el = e.el, a0 = R1() * TAU; if (R1() < .8) { const k = el === 'f' ? 'fx_ascua' : 'fx_canto'; this.suelta(k, e.x, 0, e.z, { orb: 1, an: a0, w: -(7 + R1() * 3), R: e.r * (.75 + .3 * R1()), h: .5 + R1() * 1.1, s: el === 'f' ? .2 : .12 + R1() * .12, L: .9 }); }
    const n = Math.round(9 * F.q); for (let i = 0; i < n; i++) { const b = a0 + i / n * TAU + r2(.5), d = e.r * (.45 + .55 * R1()), x = e.x + Math.cos(b) * d, z = e.z + Math.sin(b) * d, v = 5 + R1() * 3, vx = Math.sin(b) * v - Math.cos(b) * 1.6, vz = -Math.cos(b) * v - Math.sin(b) * 1.6;
      quad(F, x, .15 + R1() * .5, z, vx, .7 + R1() * 1.1, vz, { dr: 1.8, L: .55 + R1() * .25, s0: .5, s1: 1.5, ty: 8, no: 1, c: el === 'c' ? [.7, .82, .9] : [.42, .36, .29], a: .3 });
      quad(F, x, .1 + R1(), z, vx * 1.2, 1.4 + R1() * 2.2, vz * 1.2, { g: 6, dr: .9, L: .6, s0: .1 + R1() * .08, s1: .06, ty: R1() < .4 ? 10 : 31, no: 1, c: R1() < .4 ? [.42, .40, .22] : TIERRA, vr: 12 });
      if (el === 'f' && i % 2) quad(F, x, .7, z, vx * .6, 1.2, vz * .6, { L: .35, s0: .7, s1: 1.3, ty: 20, c: EC.f, a: .75 }); else if (el === 'c' && i % 2) quad(F, x, .9, z, vx, .6, vz, { L: .5, s0: .26, s1: .1, ty: 25, no: 1, c: [.72, .9, 1], vr: 10 }); else if (el === 'l' && i % 3 === 0) this.quiebra([[x, z], [x + vx * .13, z + vz * .13]], .5 + R1() * .7, ORO, .5, .12); }
    R.stain(e.x + r2(e.r), e.z + r2(e.r), .5, [.06, .05, .04], 3, 1);
  },
  // el acero del Remolino: vetas finas que siguen la punta de verdad, cada una a su altura
  acero(h, p, dt, r, el) {
    const A = this.R.fx.ad, tip = { anchor: 1.22, blade: .98, harpoon: 1.1, lantern: 1 }[h.fam] || .9, W = this.ac ||= [], now = this.R.w0.t; h.root.updateMatrixWorld(true); const t = h.wp.localToWorld(this.v3 ||= h.root.position.clone().set(0, 0, 0)).clone(), q = h.wp.localToWorld(this.v3.clone().set(0, tip, 0)); this.v3.set(0, 0, 0);
    if (dt > .0005) W.push({ a: Math.atan2(q.z - p.z, q.x - p.x), y: q.y, y0: t.y, t: now }); while (W.length > 9 || W.length && (now - W[0].t > .24 || now < W[0].t)) W.shift(); const c = el === 'p' ? ACERO : el === 'l' ? ORO : EC[el];
    for (let i = 1; i < W.length; i++) { const u = W[i - 1], v = W[i]; let da = v.a - u.a; da = Math.atan2(Math.sin(da), Math.cos(da)); if (Math.abs(da) > 2) continue; const n = Math.max(1, Math.ceil(Math.abs(da) / .3)), f = Math.pow(i / W.length, 1.6); for (let j = 0; j < n; j++) { const a0 = u.a + da * j / n, a1 = u.a + da * (j + 1) / n; for (const [k, w, al] of [[1, .2, .95], [.86, .34, .34], [.7, .22, .28], [.52, .3, .16]]) { const R = r * k * (.97 + .05 * Math.sin(a0 * 3 + k * 9)), y = lerp(u.y0, u.y, k) + (1 - k) * .1, x0 = p.x + Math.cos(a0) * R, z0 = p.z + Math.sin(a0) * R, dx = p.x + Math.cos(a1) * R - x0, dz = p.z + Math.sin(a1) * R - z0; A.add(x0 - dx * .35, y, z0 - dz * .35, 1, w * (.4 + f * .6), 1, 2, ...c, al * f * (.65 + .35 * Math.sin(a0 * 7 + k * 20)), dx * 1.7, dz * 1.7); } } }
  },
  // ---------- Salto del Verdugo: cae a plomo; el suelo se hunde y las losas se abren hacia fuera ----------
  aplasta(e) {
    const R = this.R, F = R.fx, el = e.el; this.rompe(e.x, e.z, Math.min(3.4, e.r), 'fx_terron', el, { L: 1.4 }); for (let i = 0; i < 7; i++) { const b = i * .9 + r2(.5), d = e.r * (.55 + .3 * R1()); this.brota('fx_roca', e.x + Math.cos(b) * d, e.z + Math.sin(b) * d, { h: .45 + R1() * .4, w: .5, a: b, ti: .8, dl: .03, L: 1.2 + R1() * .4 }); }
    for (let i = 0; i < 6 * F.q; i++) { const b = R1() * TAU, v = 2.5 + R1() * 4; this.suelta('fx_canto', e.x + Math.cos(b) * .6, .4, e.z + Math.sin(b) * .6, { vx: Math.cos(b) * v, vz: Math.sin(b) * v, vy: 5 + R1() * 4, s: .16 + R1() * .22, L: 1 + R1() * .5 }); }
    if (el === 'f') this.arde(e.x, e.z, e.r * .75, .8); else if (el === 'c') this.hiela(e.x, e.z, e.r * .9, 'fx_hielo', .6); else if (el === 'l') { this.trueno(e.x, e.z, 1.5, 1); F.sparks(e.x, .3, e.z, 14, ORO, 0, 6.3, 9); }
    R.light(e.x, e.z, el === 'p' ? [1, .6, .3] : EC[el], el === 'p' ? 26 : 50, .35); R.shake = Math.max(R.shake, .5); R.ky -= .2; R.stop = Math.max(R.stop || 0, .06); sfx('salto', { gap: 120 });
  },
  // ---------- lo que vuela: jabalina, púas de zarza, brasas y el nudo de tormenta ----------
  dardo(q, dt, t) {
    const R = this.R, F = R.fx, A = F.ad, N = F.no, k = q.mdl, c = Math.cos(q.a), s = Math.sin(q.a), an = dt > .001, y = 1; if (q.foe) return 0;
    if (q.orb) { this.nube(q, dt, t); return 1; }
    if (k === 'harpoon' || k === 'spine') { const j = k === 'harpoon', el = q.el; if (j) this.pon('harpoon', q.x, y, q.z, H - q.a, .03, t * 11 + q.id, 1.5); else this.pon('fx_puya', q.x, y, q.z, H - q.a, 0, q.id * 1.7 + t * 14, 1.25);
      N.add(q.x - c * (j ? 1.7 : .95), y, q.z - s * (j ? 1.7 : .95), 1, j ? .26 : .13, 1, 2, .82, .8, .74, j ? .5 : .34, c * (j ? 3 : 1.6), s * (j ? 3 : 1.6));
      if (an) { if (j && R1() < .7) polvo(F, q.x - c, q.z - s, c * 3 + r2(2), s * 3 + r2(2), .45, .17); if (!j && R1() < .25) quad(F, q.x, y, q.z, c * 3 + r2(2), .6, s * 3 + r2(2), { g: 7, L: .4, s0: .07, s1: .05, ty: 31, no: 1, c: [.30, .2, .12], vr: 12 });
        if (el === 'f') quad(F, q.x - c * .3, y, q.z - s * .3, c * 3, .7, s * 3, { L: .3, s0: j ? .6 : .38, s1: .12, ty: 20, c: EC.f, a: .9 }); else if (el === 'c') { if (R1() < .6) quad(F, q.x, y, q.z, c * 2 + r2(1.5), .5, s * 2 + r2(1.5), { g: 4, L: .45, s0: .2, s1: .08, ty: 25, no: 1, c: [.72, .9, 1], vr: 8 }); quad(F, q.x - c * .4, y, q.z - s * .4, 0, .2, 0, { L: .4, s0: .3, s1: .7, ty: 8, no: 1, c: [.75, .88, .96], a: .25 }); } else if (el === 'l' && R1() < .5) this.quiebra([[q.x, q.z], [q.x - c * 1.1 + r2(.7), q.z - s * 1.1 + r2(.7)]], y, ORO, .4, .1); } return 1; }
    if (k === 'fire') { const T2 = t * 9 + q.id, B = q.el === 'f' ? EC.f : q.el === 'l' ? ORO : EC[q.el] || EC.f; this.pon(q.el === 'c' ? 'fx_hielo' : 'fx_ascua', q.x, y - (q.el === 'c' ? .4 : 0), q.z, T2, T2 * .8, 0, q.el === 'c' ? .8 : .82 + .05 * Math.sin(t * 31)); for (let i = 0; i < 3; i++) { const b = t * 13 + i * 2.1 + q.id; this.pon('fx_ascua', q.x - c * (.35 + .16 * i) - s * Math.sin(b) * .3, y + Math.cos(b) * .28, q.z - s * (.35 + .16 * i) + c * Math.sin(b) * .3, b, b, 0, .2 - .03 * i); }
      A.add(q.x, y, q.z, 1.8, 1.8, 20, 0, ...B, .85, 0, t * .7, q.id % 9, .05); A.add(q.x, .1, q.z, 4, 4, 0, 1, ...B, .2);
      if (an) { for (let i = 0; i < 2; i++) quad(F, q.x - q.vx * dt * i * .5 + r2(.2), y + r2(.25), q.z - q.vz * dt * i * .5 + r2(.2), c * 2.5, .9, s * 2.5, { L: .36 + R1() * .22, s0: 1.05, s1: .25, ty: 20, c: B, a: .9 }); if (R1() < .5) quad(F, q.x - c * .5, y + .2, q.z - s * .5, c, 1.1, s, { dr: 1, L: .8, s0: .5, s1: 1.4, ty: 8, no: 1, c: [.05, .045, .045], a: .42 }); if (R1() < .5) quad(F, q.x, y, q.z, r2(3), 1.4, r2(3), { g: 6, L: .7, s0: .09, s1: .02, ty: 0, c: B }); } return 1; }
    if (k === 'wave') { q.sw = (q.sw || 0) - Math.hypot(q.vx, q.vz) * dt; const w = Math.sin(Math.min(1, q.life * 4) * H); if (q.sw <= 0 && an) { q.sw = .75; for (const l of [-1, 0, 1]) this.brota(q.el === 'c' ? 'fx_hielo' : q.el === 'f' ? 'fx_brasa' : 'fx_roca', q.x - s * l * .8 + r2(.25), q.z + c * l * .8 + r2(.25), { h: (.5 + .4 * R1()) * w * (l ? .8 : 1.15), w: .62, a: q.a + r2(.7), ti: .6, L: .42 }); polvo(F, q.x, q.z, c * 3, s * 3, 1, .36); F.chunks(q.x, q.z, 3, TIERRA, .6, 3, 5, .13); } return 1; }
    return 0;
  },
  // Orbe de Tormenta: un nubarrón que cabe en una habitación, con el rayo dentro y buscando el suelo
  nube(q, dt, t) {
    const R = this.R, F = R.fx, A = F.ad, N = F.no, an = dt > .001, c = q.el === 'l' ? TOR : EC[q.el] || TOR, f = Math.floor(t * 18 + q.id), h = n => { const v = Math.sin(f * 12.9898 + n * 78.233) * 43758.5; return v - Math.floor(v); }, u = Math.min(1, q.life * 2.5) * Math.min(1, ((q.nt = (q.nt || 0) + dt)) * 5), y = 1.55 + .08 * Math.sin(t * 2 + q.id), fl = h(1) > .62 ? 1 : h(2) * .35;
    for (let i = 0; i < 15; i++) { const b = i * 2.4 + t * (.5 + .13 * (i % 4)), r = (.2 + .62 * ((i * .618) % 1)) * u, l = .035 + .022 * (i % 3) + .13 * fl * (i % 3 === 1); N.add(q.x + Math.cos(b) * r * 1.15, y + (((i * .37) % 1) - .4) * .75 * u, q.z + Math.sin(b) * r * .9, 1.15 * u, .95 * u, 8, 0, l * .85, l * .9, l * 1.2, .95, b * .3, i * .31, i * .17); }
    A.add(q.x + (h(3) - .5) * .5, y + (h(4) - .5) * .4, q.z, 1.7 * u, 1.4 * u, 0, 0, ...VIO, .05 + .6 * fl); if (fl > .5) { this.pon('fx_rayo', q.x + (h(5) - .5) * .4, y, q.z, h(6) * TAU, h(7) - .5, h(8) * TAU, .85 * u); A.add(q.x, y, q.z, 1.5, 1.5, 14, 0, ...c, .55, 0, h(9) * 9, h(8) * 9); }
    const x2 = q.x + (h(10) - .5) * 1.5, z2 = q.z + (h(11) - .5) * 1.5; if (h(12) < .55) A.add(x2, 0, z2, 1.5, y + .1, 30, 3, ...c, .85 * u, 0, 0, h(13) * 9);
    if (an) { if (R1() < dt * 30) quad(F, q.x + r2(1.5), y - .3, q.z + r2(1.3), -.4, -7, 0, { L: .19, s0: .03, s1: .03, sx: .035, sy: .34, ty: 12, no: 1, c: [.55, .65, .8], a: .6, r: 0 }); if (R1() < dt * 8) { F.s({ x: x2, y: .06, z: z2, L: .2, s0: .7, s1: 1.2, ty: 26, md: 1, c, a: .8, r: R1() * 6 }); F.sparks(x2, .15, z2, 5, c, 0, 6.3, 6); R.stain(x2, z2, .34, [.03, .03, .04], 4, 1); } if (R1() < dt * 7) { const b = R1() * TAU; this.quiebra([[q.x, q.z], [q.x + Math.cos(b) * .8, q.z + Math.sin(b) * .8], [q.x + Math.cos(b + r2(1)) * 1.7, q.z + Math.sin(b + r2(1)) * 1.7]], y - .2, c, .6, .12, .01); } if (R1() < dt * 6) R.light(q.x, q.z, c, 30, .18); if (R1() < dt * 9) quad(F, q.x + r2(.8), y, q.z + r2(.8), r2(1), .1, r2(1), { L: .9, s0: .6, s1: 1.5, ty: 8, no: 1, c: [.1, .11, .16], a: .4 }); }
  },
  // el proyectil acaba: la jabalina se queda clavada, la púa se astilla, la nube se deshace en agua
  acaba(e) {
    const R = this.R, F = R.fx, k = e.mdl, c = Math.cos(e.a), s = Math.sin(e.a), S = R.snd(e.x, e.z, R.w0.p), a = H - e.a;
    if (k === 'harpoon') { this.suelta('harpoon', e.x - c * .25, (e.y0 = R.env.hgt(e.x, e.z)) + .62, e.z - s * .25, { fix: 1, ry: a, rx: .72, s: 1.5, L: 1.5 }); F.chunks(e.x, e.z, 5, TIERRA, .2, 3, 4, .12); polvo(F, e.x, e.z, r2(2), r2(2), .8, .36); sfx('clavaJ', { ...S, v: S.v * .55, gap: 70 }); }
    else if (k === 'spine') { if (R1() < .6) this.suelta('fx_puya', e.x, R.env.hgt(e.x, e.z) + .2, e.z, { fix: 1, ry: a + r2(.8), rx: .85, s: 1.2, L: .9 }); for (let i = 0; i < 4; i++) quad(F, e.x, .8, e.z, -c * 2 + r2(4), 1.5 + R1() * 2, -s * 2 + r2(4), { g: 13, L: .4, s0: .11, s1: .06, ty: 31, no: 1, c: i % 2 ? [.3, .19, .12] : [.72, .6, .45], vr: 14 }); }
    else if (e.orb) { for (let i = 0; i < 8; i++) quad(F, e.x, 1.4, e.z, r2(5), -.2, r2(5), { dr: 2, L: .8, s0: .8, s1: 2, ty: 8, no: 1, c: [.12, .13, .19], a: .5 }); this.trueno(e.x, e.z, .9, 0); }
  },
  // ---------- Bola de Brasas: el carbón revienta y las ascuas ruedan ----------
  brasas(e) {
    const R = this.R, F = R.fx, el = e.el; if (el === 'c') this.hiela(e.x, e.z, e.r); else if (el === 'l') { this.cae(e.x, e.z, e.r); } else this.arde(e.x, e.z, e.r, .9);
    if (el === 'f') { for (let i = 0; i < 7 * F.q; i++) { const b = R1() * TAU, v = 2.5 + R1() * 4; this.suelta('fx_ascua', e.x, .7, e.z, { vx: Math.cos(b) * v, vz: Math.sin(b) * v, vy: 3 + R1() * 4, s: .14 + R1() * .2, L: .9 + R1() * .7, es: 22, fn: q => quad(F, q.x, q.y, q.z, 0, 1, 0, { L: .35, s0: .32, s1: .06, ty: 20, c: EC.f, a: .8 }) }); }
      for (let i = 0; i < 3; i++) { const b = i * 2.1 + R1(); this.brota('fx_brasa', e.x + Math.cos(b) * e.r * .42, e.z + Math.sin(b) * e.r * .42, { h: .5 + .3 * R1(), w: .62, a: b, ti: .7, L: 1.1 }); } }
    R.stain(e.x, e.z, e.r * .75, [.03, .024, .02], 9, 1); R.shake = Math.max(R.shake, .2); R.ky -= .05; R.light(e.x, e.z, EC[el] || EC.f, 60, .35, 1.6); sfx(el === 'c' ? 'escarcha' : el === 'l' ? 'bolt' : 'brasaB', { ...R.snd(e.x, e.z, R.w0.p), v: .8, gap: 80 });
  },
  // ---------- Cepo de Pólvora: fogonazo seco, metralla y una humareda blanca que se queda ----------
  polvora(e) {
    const R = this.R, F = R.fx; F.s({ x: e.x, y: .6, z: e.z, L: .12, s0: e.r * .7, s1: e.r * 1.6, ty: 14, c: [1, .8, .45], a: 1 }); F.fuego(e.x, e.z, e.r * .36); for (let i = 0; i < 9 * F.q; i++) { const b = R1() * TAU, v = 4 + R1() * 6; this.suelta('fx_metralla', e.x, .5, e.z, { vx: Math.cos(b) * v, vz: Math.sin(b) * v, vy: 2 + R1() * 5, s: .55 + R1() * .5, L: .8 + R1() * .5, es: 14, fn: q => quad(F, q.x, q.y, q.z, 0, .5, 0, { L: .4, s0: .18, s1: .5, ty: 8, no: 1, c: [.6, .58, .54], a: .3 }) }); }
    for (let i = 0; i < 24 * F.q; i++) { const b = R1() * TAU, v = e.r * (.5 + R1() * 2), g = .27 + R1() * .2; quad(F, e.x, .5 + R1() * .5, e.z, Math.cos(b) * v, .7 + R1() * 1.5, Math.sin(b) * v, { dr: 2.6, L: 1.1 + R1() * .9, s0: e.r * .3, s1: e.r * (.8 + R1() * .5), ty: 8, no: 1, c: [g, g * .95, g * .88], a: .62 }); }
    for (let i = 0; i < 6; i++) { const b = i * 1.05 + r2(.5), d = e.r * (.3 + .45 * R1()); R.stain(e.x + Math.cos(b) * d, e.z + Math.sin(b) * d, .4 + R1() * .4, [.02, .018, .017], 9, 1); } F.sparks(e.x, .5, e.z, 20, EC.f, 0, 6.3, 12); F.chunks(e.x, e.z, 8, TIERRA, .5, 4, 6, .16);
    const el = e.el; if (el === 'c') this.hiela(e.x, e.z, e.r * .8, 'fx_hielo', .5); else if (el === 'l') this.cae(e.x, e.z, e.r * .8);
    R.shake = Math.max(R.shake, .3); R.ky -= .08; R.light(e.x, e.z, [1, .7, .35], 90, .22, 1.6); sfx('polvora', { ...R.snd(e.x, e.z, R.w0.p), gap: 80 });
  },
  // ---------- Nova Gélida: la escarcha corre por las grietas del suelo y el hielo revienta detrás ----------
  escarcha(e) {
    const R = this.R, F = R.fx, n = 8, r = e.r; F.s({ x: e.x, y: .05, z: e.z, L: 2.2, s0: r * .4, s1: r * 1.95, ez: 1, ty: 24, md: 1, no: 1, c: [.62, .84, 1], a: .8, r: R1() * 6 });
    for (let i = 0; i < n; i++) { let b = i / n * TAU + r2(.55), x = e.x + Math.cos(b) * .5, z = e.z + Math.sin(b) * .5; const R0 = r * (.78 + .28 * R1()), m = Math.round(R0 / .62); for (let j = 1; j <= m; j++) { const u = j / m; b += r2(.5); x += Math.cos(b) * .62; z += Math.sin(b) * .62; const h = (.35 + 1.05 * u * (.6 + .5 * R1())) * (j === m ? .8 : 1); this.brota('fx_hielo', x + r2(.2), z + r2(.2), { h, w: .42 + h * .42, a: b + r2(.7), ti: .28 + .35 * u, dl: .02 + u * .15, L: .85 + .55 * R1() }); if (j % 2) { const X = x, Z = z, c = Math.cos(b), s = Math.sin(b); this.luego(u * .15, () => { quad(F, X, .5, Z, c * 3.4, .8, s * 3.4, { dr: 2.4, L: .7 + R1() * .4, s0: .6, s1: 1.9, ty: 8, no: 1, c: [.74, .86, .95], a: .34 }); for (let q = 0; q < 2; q++) quad(F, X, .6, Z, c * 4 + r2(3), 2 + R1() * 2.4, s * 4 + r2(3), { g: 12, dr: .8, L: .55, s0: .26, s1: .1, ty: 25, no: 1, c: [.72, .92, 1], vr: 9 }); }); } } }
    for (let i = 0; i < 12 * F.q; i++) { const b = R1() * TAU, d = R1() * r; quad(F, e.x + Math.cos(b) * d, 1.6 + R1(), e.z + Math.sin(b) * d, .3, -.5, 0, { L: 1.4, s0: .06, s1: .05, ty: 0, c: [.7, .9, 1], a: .7, fi: 1 }); }
  },
  nova(e) {
    const R = this.R, F = R.fx, el = e.el, r = e.r; if (el === 'c') this.escarcha(e);
    else if (el === 'f') { for (let i = 0; i < 9; i++) { let b = i / 9 * TAU + r2(.5); for (let j = 1; j < 5; j++) { b += r2(.3); const x = e.x + Math.cos(b) * r * j / 4.6, z = e.z + Math.sin(b) * r * j / 4.6; this.luego(j * .04, () => { for (let q = 0; q < 2; q++) quad(F, x + r2(.7), .35 + R1() * .5, z + r2(.7), Math.cos(b) * (3 + R1() * 4), .5 + R1() * 1.2, Math.sin(b) * (3 + R1() * 4), { dr: 2.6, L: .3 + R1() * .4, s0: .7 + R1() * .5, s1: 1.7 + R1() * 1.3, ty: 20, c: EC.f, a: .9 }); if (R1() < .35) quad(F, x, .7, z, Math.cos(b), 1.6, Math.sin(b), { L: .4 + R1() * .3, s0: .7, s1: 1.3 + R1() * 1.4, ty: 21, c: EC.f, r: r2(.5) }); if (j === 3) this.suelta('fx_ascua', x, .4, z, { vx: Math.cos(b) * 3, vz: Math.sin(b) * 3, vy: 2.5 + R1() * 2, s: .14 + R1() * .14, L: .9 }); if (j > 2 && i % 2) this.brota('fx_brasa', x, z, { h: .5, w: .55, a: b, ti: .7, L: .7 }); }); } } R.stain(e.x, e.z, r * .8, [.03, .024, .02], 8, 1); F.smoke(e.x, .8, e.z, 4, [.05, .045, .045], r * .6, .4); }
    else if (el === 'l') { for (let i = 0; i < 8; i++) { let b = i / 8 * TAU + r2(.5); const P = [[e.x, e.z]]; for (let j = 1; j < 5; j++) { b += r2(.55); P.push([e.x + Math.cos(b) * r * j / 4.4, e.z + Math.sin(b) * r * j / 4.4, .9 - j * .17]); } this.quiebra(P, .7, i % 3 ? ORO : [1, .92, .7], 1, .2, .022); const q = P[4]; this.luego(.1, () => { F.sparks(q[0], .3, q[1], 6, ORO, b, 2, 8); R.stain(q[0], q[1], .4, [.03, .03, .035], 5, 1); }); } }
    else this.rompe(e.x, e.z, r * .85, 'fx_roca', 'p'); R.light(e.x, e.z, el === 'l' ? ORO : EC[el], 60, .45, 1.6); R.shake = Math.max(R.shake, .16); sfx(el === 'c' ? 'escarcha' : el === 'f' ? 'brasaB' : el === 'l' ? 'bolt' : 'grietaH', { gap: 90 });
  },
  // ---------- Latigazo de Luz: una tralla de oro que serpentea, chasquea en cada cuerpo y gotea ----------
  latigo(e) {
    const R = this.R, F = R.fx, A = (R.beams ||= []), c = e.el === 'l' ? ORO : EC[e.el] || ORO; e.pts.forEach((q, i) => { if (!i) return; const [ax, az] = e.pts[i - 1], [bx, bz] = q, L = Math.hypot(bx - ax, bz - az) || 1, nx = -(bz - az) / L, nz = (bx - ax) / L, n = Math.max(6, Math.min(16, Math.round(L * 2.2))), am = Math.min(1.1, .22 + L * .13) * (i % 2 ? 1 : -1), P = []; for (let j = 0; j <= n; j++) { const u = j / n, w = Math.sin(u * Math.PI * 1.9) * am * (1 - u * .6) + r2(.07); P.push([ax + (bx - ax) * u + nx * w, az + (bz - az) * u + nz * w, 1.15 + .35 * Math.sin(u * Math.PI) * (i % 2 ? 1 : .4)]); }
      const d0 = (i - 1) * .045; this.luego(d0, () => { for (let j = 1; j <= n; j++) { const p = P[j - 1], z = P[j], g = 1 - .45 * j / n; A.push({ ax: p[0], az: p[1], bx: z[0], bz: z[1], y: z[2], t: -j * .006, L: .2, w: .5 * g, c, s: R1() * 9 }); const dx = z[0] - p[0], dz = z[1] - p[1]; (this.tl ||= []).push({ x: p[0], z: p[1], dx, dz, y: z[2], t: -j * .006, L: .26, w: .42 * g, c }); if (R1() < .8 * F.q) quad(F, z[0], z[2], z[1], nx * am * 2, .4, nz * am * 2, { g: 5, dr: 1, L: .5 + R1() * .4, s0: .11, s1: .02, ty: 0, c }); } });
      this.luego(d0 + .05, () => { F.sparks(bx, 1.1, bz, 10, c, Math.atan2(bz - az, bx - ax), 1.5, 11); F.s({ x: bx, y: 1.1, z: bz, L: .12, s0: .5, s1: 1.5, ty: 14, c, a: .9 }); for (let j = 0; j < 4 * F.q; j++) quad(F, bx, 1.1, bz, r2(5), 2 + R1() * 2, r2(5), { g: 13, L: .6, s0: .1, s1: .04, ty: 0, c: [1, .6, .2] }); quad(F, bx, 1.2, bz, 0, .8, 0, { L: .6, s0: .4, s1: 1.1, ty: 8, no: 1, c: [.2, .17, .13], a: .35 }); }); });
    R.light(e.pts[1][0], e.pts[1][1], c, 34, .2); sfx('latigo', { gap: 70 });
  },
  trallas(dt) { const L = this.tl ||= [], A = this.R.fx.ad; let j = 0; for (const b of L) { b.t += dt; if (b.t > b.L) continue; L[j++] = b; if (b.t < 0) continue; const f = 1 - b.t / b.L; // tramos solapados: juntos forman una tralla continua, más gruesa en la mano
    A.add(b.x - b.dx * .35, b.y, b.z - b.dz * .35, 1, b.w * (.4 + .8 * f), 1, 2, ...b.c, f, b.dx * 1.7, b.dz * 1.7); } L.length = j; },
  // ---------- Brea Viva: espesa, con burbujas que hinchan, revientan y salpican ----------
  brea(a, dt, t) {
    const R = this.R, F = R.fx, N = F.no, k = Math.min(1, .55 + a.t * .3), r = a.r * k, f = Math.min(1, a.t * 5, (a.dur - a.t) * 3); N.add(a.x, .08, a.z, r * 2.1, r * 2.1, 11, 1, .015, .02, .035, f, a.id, a.el === 'p' ? 1 : 0);
    const B = a.bu ||= Array.from({ length: 11 }, (_, i) => ({ a: i * 2.4, d: .22 + .68 * ((i * .618) % 1), T: .8 + (i * .37) % 1, t: (i * .53) % 1.4, s: .3 + .5 * ((i * .47) % 1) })); if (f > .1) for (const b of B) { b.t += dt; if (b.t > b.T) { if (dt > .001) { const x = a.x + Math.cos(b.a) * b.d * r, z = a.z + Math.sin(b.a) * b.d * r; for (let i = 0; i < 4 * F.q; i++) quad(F, x, .35, z, r2(3), 2 + R1() * 2.6, r2(3), { g: 14, L: .5, s0: .13, s1: .06, ty: 12, no: 1, c: [.015, .014, .022], a: 1 }); if (R1() < .5) quad(F, x, .4, z, 0, .9, 0, { L: .9, s0: .3, s1: 1, ty: 8, no: 1, c: a.el === 'f' ? [.12, .06, .04] : [.09, .085, .11], a: .45 }); } b.t = 0; b.a += 1.7 + R1(); b.d = .15 + R1() * .72; b.T = .7 + R1() * .9; }
      const u = b.t / b.T, g = u < .85 ? Math.pow(u / .85, .7) : 1 - (u - .85) / .15 * .8, s = b.s * g * f; this.pon('fx_brea', a.x + Math.cos(b.a) * b.d * r, .02 + R.env.hgt(a.x, a.z), a.z + Math.sin(b.a) * b.d * r, b.a, 0, 0, s * 1.15, s * (.75 + .5 * u), s * 1.15); }
    if (dt > .001) { const el = a.el, q = R1() * TAU, d = R1() * r * .8, x = a.x + Math.cos(q) * d, z = a.z + Math.sin(q) * d; if (el === 'f' && R1() < dt * 16) quad(F, x, .4, z, 0, 1.2, 0, { L: .5, s0: .5, s1: 1.1, ty: 21, c: EC.f, a: .85, r: 0 }); else if (el === 'c' && R1() < dt * 8) quad(F, x, .3, z, r2(1), .4, r2(1), { L: 1, s0: .4, s1: 1.2, ty: 8, no: 1, c: [.7, .85, .95], a: .3 }); else if (el === 'l' && R1() < dt * 10) this.quiebra([[x, z], [x + r2(1.6), z + r2(1.6)]], .22, ORO, .5, .12); }
  },
  vierte(e) { const F = this.R.fx; for (let i = 0; i < 18 * F.q; i++) { const b = R1() * TAU, v = 1 + R1() * e.r * 1.3; quad(F, e.x, .5, e.z, Math.cos(b) * v, 2.5 + R1() * 3.5, Math.sin(b) * v, { g: 15, dr: .5, L: .6 + R1() * .3, s0: .16 + R1() * .2, s1: .08, ty: 12, no: 1, c: [.015, .014, .022], a: 1 }); } for (let i = 0; i < 5; i++) { const b = i * 1.26 + r2(.6); this.R.stain(e.x + Math.cos(b) * e.r * .95, e.z + Math.sin(b) * e.r * .95, .3 + R1() * .3, [.012, .012, .02], 7); } sfx('brea'); },
  // ---------- Bandada: salen de tu sombra deshechos en plumas ----------
  bandada(e) { const F = this.R.fx; for (let i = 0; i < 9 * F.q; i++) { const b = R1() * TAU; quad(F, e.x + Math.cos(b) * .4, .3 + R1() * .5, e.z + Math.sin(b) * .4, Math.cos(b) * 2.4, 2 + R1() * 2, Math.sin(b) * 2.4, { dr: 1.6, L: .8 + R1() * .4, s0: .6, s1: 1.7, ty: 8, no: 1, c: [.03, .032, .045], a: .7 }); } this.sueltas(e.x, e.z, 26, .6, 5, [.035, .038, .055]); this.sueltas(e.x, e.z, 7, 1, 4, [.5, .72, .85]); this.R.stain(e.x, e.z, 1.1, [.015, .016, .022], 4); sfx('cuervos'); },
  // ---------- Espantajo y cepo: se plantan ----------
  planta(e) { const R = this.R, F = R.fx; F.chunks(e.x, e.z, 8, TIERRA, .35, 2.4, 4.6, .15); for (let i = 0; i < 4; i++) polvo(F, e.x, e.z, r2(4), r2(4), .8, .36); R.stain(e.x, e.z, .8, [.05, .042, .032], 8, 1); if (e.k === 'turret') { for (let i = 0; i < 26 * F.q; i++) { const b = R1() * TAU, v = 1 + R1() * 3; quad(F, e.x, .8 + R1() * 1.2, e.z, Math.cos(b) * v, 1.5 + R1() * 2.4, Math.sin(b) * v, { g: 6, dr: 1.5, L: .9 + R1() * .5, s0: .17, s1: .13, ty: 10, no: 1, c: [.72 * (.7 + R1() * .5), .55 * (.7 + R1() * .4), .22], vr: 8 }); } sfx('paja'); } else sfx('cepo'); },
  // ---------- Bramido: el grito empuja el aire; el polvo sale despedido y las piedras saltan en el sitio ----------
  brama(e) {
    const R = this.R, F = R.fx, p = R.w0.p, a = p.a, r = e.r; for (let k = 0; k < 3; k++) this.luego(k * .09, () => { const n = 20 * F.q; for (let i = 0; i < n; i++) { const b = i / n * TAU + r2(.7), de = .65 + .6 * Math.max(0, Math.cos(b - a)), v = (11 + R1() * 7) * de * (1 - k * .16), d = .6 + R1() * .8; quad(F, e.x + Math.cos(b) * d, .2 + R1() * (.5 + k * .3), e.z + Math.sin(b) * d, Math.cos(b) * v, .4 + R1() * .8, Math.sin(b) * v, { dr: 2.3, L: .55 + R1() * .5, s0: .5, s1: 2.2 + R1() * 1.4, ty: 8, no: 1, c: [.46, .39, .31], a: .46 }); if (i % 2) F.s({ x: e.x + Math.cos(b) * (d + .6), y: .4 + R1() * 1.1, z: e.z + Math.sin(b) * (d + .6), vx: Math.cos(b) * v * 1.3, vz: Math.sin(b) * v * 1.3, dr: 2, L: .26 + R1() * .14, s0: .5, s1: .1, ty: 1, st: 1, c: [.62, .55, .46], a: .5 }); } });
    // aliento: un chorro que sale de la boca
    for (let i = 0; i < 16 * F.q; i++) { const b = a + r2(.75), v = 5 + R1() * 7; quad(F, p.x + Math.cos(a) * .3, 1.62 + r2(.1), p.z + Math.sin(a) * .3, Math.cos(b) * v, r2(1.6), Math.sin(b) * v, { dr: 3, L: .3 + R1() * .35, s0: .18, s1: 1 + R1() * .7, ty: 8, no: 1, c: [.72, .68, .62], a: .3 }); if (i % 2) quad(F, p.x + Math.cos(a) * .3, 1.6, p.z + Math.sin(a) * .3, Math.cos(b) * v * .7, 1 + R1(), Math.sin(b) * v * .7, { g: 10, dr: 1.5, L: .5, s0: .07, s1: .03, ty: 12, no: 1, c: [.45, .05, .04], a: .9 }); }
    for (let i = 0; i < 26 * F.q; i++) { const b = R1() * TAU, d = 1 + R1() * (r - 1), x = e.x + Math.cos(b) * d, z = e.z + Math.sin(b) * d; this.luego(d * .022, () => { for (let j = 0; j < 2; j++) quad(F, x + r2(.4), .08, z + r2(.4), Math.cos(b) * 1.4, 2.4 + R1() * 2.6, Math.sin(b) * 1.4, { g: 15, L: .55, s0: .08 + R1() * .12, s1: .07, ty: 31, no: 1, c: TIERRA, vr: 10 }); if (i % 4 === 0) this.suelta('fx_canto', x, .2, z, { vx: Math.cos(b) * 1.6, vz: Math.sin(b) * 1.6, vy: 3.4 + R1() * 2, s: .12 + R1() * .13, L: .8 }); if (i % 3 === 0) quad(F, x, .2, z, Math.cos(b) * 5, 1.4, Math.sin(b) * 5, { g: 2, dr: 1.6, L: .9, s0: .2, s1: .15, ty: 10, no: 1, c: [.36, .32, .17], vr: 9 }); }); }
    for (let i = 0; i < 6; i++) { const b = i * 1.05 + r2(.6); R.stain(e.x + Math.cos(b) * .8, e.z + Math.sin(b) * .8, .55, [.04, .034, .028], 5, 1); } for (let i = 0; i < 10 * F.q; i++) { const b = R1() * TAU; quad(F, p.x + Math.cos(b) * .4, .3 + R1() * 1.2, p.z + Math.sin(b) * .4, 0, 1.6 + R1() * 1.6, 0, { L: .7 + R1() * .5, s0: .1, s1: .02, ty: 0, c: [1, .32, .12] }); }
    R.shake = Math.max(R.shake, .42); R.light(e.x, e.z, [1, .45, .2], 26, .5, 1.6); sfx(R.w0.h.cls === 'rompe' ? 'gritoM' : 'gritoF');
  },
  // ---------- Paso Hondo: por donde has pasado queda tinta en el aire y jirones del contrato ----------
  paso(e) {
    const R = this.R, F = R.fx, L = Math.hypot(e.x - e.ox, e.z - e.oz), a = Math.atan2(e.z - e.oz, e.x - e.ox), c = Math.cos(a), s = Math.sin(a), n = Math.max(3, Math.min(9, Math.round(L * 1.3))); for (let i = 0; i < n; i++) { const u = (i + R1() * .6) / n, x = lerp(e.ox, e.x, u), z = lerp(e.oz, e.z, u); quad(F, x + r2(.25), .75 + R1() * .8, z + r2(.25), c * 3.5 * u, .15, s * 3.5 * u, { dr: 3, L: .22 + .2 * u, s0: .95, s1: .5, ty: 17, no: 1, c: [.022, .017, .032], a: .8 }); if (i % 2) quad(F, x, 1, z, c * 2 + r2(2), .6 + R1(), s * 2 + r2(2), { g: 13, L: .5, s0: .13, s1: .05, ty: 12, no: 1, c: [.02, .015, .03], a: 1 }); if (i % 3 === 0) quad(F, x, .9 + R1() * .5, z, c * 3, .6, s * 3, { dr: 2, L: .4, s0: .1, s1: .02, ty: 0, c: [.75, .42, 1] }); }
    F.no.add(lerp(e.ox, e.x, .5), 1, lerp(e.oz, e.z, .5), 1, .5, 1, 2, .02, .015, .03, .7, c * L, s * L); if (e.lib) { for (let i = 0; i < 4; i++) polvo(F, e.ox, e.oz, r2(3) - c, r2(3) - s, .7); }
    for (let i = 0; i < (e.lib ? 1 : 2); i++) { const b = a + Math.PI + r2(1.6), v = 1.5 + R1() * 2; this.suelta('fx_papel', e.x - c * .4, 1.1 + R1() * .4, e.z - s * .4, { vx: Math.cos(b) * v, vz: Math.sin(b) * v, vy: 1.6 + R1() * 1.6, g: 4.2, wx: r2(9), wy: r2(9), s: .42 + R1() * .3, L: .8 + R1() * .5 }); }
  },
  pisa(e) { const R = this.R, F = R.fx; for (let i = 0; i < 6; i++) polvo(F, e.x, e.z, r2(5), r2(5), .9, .34, [.3, .28, .25]); F.chunks(e.x, e.z, 6, TIERRA, .4, 2, 3, .13); R.stain(e.x, e.z, .9, [.02, .016, .028], 5); R.shake = Math.max(R.shake, .16); },
};
