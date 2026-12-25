// Enemigos rehechos con piezas esculpidas (tools/escultor/fauna.py, golems.py). Mandan sobre los del mismo nombre en mobs.js
import * as T from '../lib/three.module.js';
import { hex, mix, noise } from './geo.js';
import './piezas.js';
const sh = (c, k) => (typeof c === 'string' ? hex(c) : c).map(v => v * k), A = new T.Vector3(), B = new T.Vector3(), Y = new T.Vector3(0, 1, 0), Q = new T.Quaternion(), M = new T.Matrix4(), M1 = new T.Matrix4();
const R = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
// tramo entre dos puntos con una pieza de un metro a lo largo de Y
export const tramo = (g, k, a, b, r, o = {}) => { A.set(...a); B.set(...b).sub(A); const l = B.length(), S = g.M.clone(); Q.setFromUnitVectors(Y, B.divideScalar(l)); M.makeRotationFromQuaternion(Q).setPosition(A); g.M.multiply(M).multiply(M1.makeRotationY(o.gi || 0)); g.pieza(k, { s: [r, l, r], ...o }); g.M.copy(S); return g; };
// orienta el eje Z hacia una dirección
export const mira = (g, p, d, gi, fn) => { const S = g.M.clone(); A.set(...d).normalize(); M.makeRotationFromQuaternion(Q.setFromUnitVectors(new T.Vector3(0, 0, 1), A)).setPosition(...p); g.M.multiply(M).multiply(M1.makeRotationZ(gi)); fn(g); g.M.copy(S); return g; };
// repinta lo añadido desde el vértice i0: f(color, x, y, z, ny, i) devuelve el color nuevo
const pinta = (g, i0, f) => { for (let i = i0 / 3; i < g.c.length / 3; i++) { const c = f([g.c[i * 3], g.c[i * 3 + 1], g.c[i * 3 + 2]], g.p[i * 3], g.p[i * 3 + 1], g.p[i * 3 + 2], g.n[i * 3 + 1], i); g.c[i * 3] = c[0]; g.c[i * 3 + 1] = c[1]; g.c[i * 3 + 2] = c[2]; if (c.length > 3) g.m[i * 4 + 1] = c[3]; } };
const ss = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
// ojo pedunculado: caña, cápsula oscura con un punto de brillo húmedo
const ojo = (g, x, y, z, s, k, c) => { g.mat(c, 0, .5, 0, 13).tube([[x, y, z], [x + s * .03 * k, y + .05 * k, z + .05 * k], [x + s * .05 * k, y + .075 * k, z + .09 * k]], [.026 * k, .020 * k, .024 * k], { seg: 7, sub: 2 }); g.mat('#0c0806', .1, .08, 0, 13).ball(x + s * .055 * k, y + .085 * k, z + .105 * k, .030 * k, .026 * k, .034 * k, { seg: 9 }); };
// cangrejo rey: k escala; o.reina usa las piezas con todo el detalle. Pinza derecha gorda, para romper; la izquierda, fina
function cangrejo(g, k, o) {
  const h = .30 * k, w = .52 * k, C = sh(o.c, 1), D = sh(o.c2, 1), P = { c: C }, L = { c: D };
  g.limb(0, 0, 0, 0, () => {
    g.at(0, h, 0, -.10, 0, 0, () => { g.pieza(o.reina ? 'capa1' : 'capa2', { s: w, ...P }); if (o.reina) g.at(0, -.04 * k, .80 * w, .1, 0, 0, () => g.pieza('boca', { s: w * .95, ...L })); });
    for (const s of [1, -1]) ojo(g, s * .085 * k, h + .10 * k, .36 * k, s, k * (o.reina ? .8 : 1.15), o.c2);
  });
  // patas: tres pares, la de en medio más larga
  for (const s of [1, -1]) for (let i = 0; i < 3; i++) {
    const a = [.42, -.10, -.62][i], l = [.92, 1.04, .94][i] * k, ca = Math.cos(a), sa = Math.sin(a), x0 = .36 * k, z0 = [.17, -.02, -.19][i] * k, y0 = h + .02 * k, p = (r, y, d = 0) => [s * (x0 + (r * ca - d * sa) * l), y, z0 + (r * sa + d * ca) * l];
    g.limb((i + (s > 0 ? 0 : 1)) & 1 ? 8 : 9, s * x0, y0, z0, () => {
      if (!o.reina) { const f = (h + .02 * k) / .43; g.at(s * x0, y0, z0, 0, s > 0 ? -a : a, 0, () => g.pieza('patal', { s: [s * l * .94, f, l * .8], ...L })); return; }
      const H = (h + .24 * k), r = 1.02 * k * .62; tramo(g, 'pata1', p(-.04, y0), p(.40, H), r, { ...L, gi: i + s }); tramo(g, 'pata2', p(.385, H - .01 * k), p(.50, H - .045 * k, .015), r * .98, { ...L, gi: 2 + i }); tramo(g, 'pata2', p(.49, H - .04 * k, .015), p(.80, h * .62, .03), r * .92, { ...L, gi: i * 2 }); tramo(g, 'pata3', p(.79, h * .66, .03), p(.93, -.01 * k, .0), r * .98, { c: mix(D, [.03, .02, .02], .55), gi: s > 0 ? 1.57 : -1.57 });
    });
  }
  for (const s of [1, -1]) { const S = [s * .30 * k, h + .04 * k, .26 * k], gr = s > 0 ? 1 : .86;
    if (o.reina) {
      const e = [s * .50 * k, h + .20 * k, .46 * k], m = [s * .47 * k, h + .10 * k, .62 * k], d = [-s * .34, -.10, 1], E = .44 * k * gr;
      g.limb(10, ...S, () => { tramo(g, 'pata1', S, e, .62 * k, { ...L, gi: s }); tramo(g, 'pata2', e, m, .86 * k, { ...L, gi: 2 }); mira(g, m, d, s > 0 ? -.35 : .35, () => g.pieza(s > 0 ? 'pinza1' : 'pinza2', { s: [s * E, E, E], ...P })); });
      g.limb(17 + k * .1, ...S, () => mira(g, m, d, s > 0 ? -.35 : .35, () => g.at(0, (s > 0 ? .17 : .12) * E, .50 * E, -.10, 0, 0, () => g.pieza(s > 0 ? 'pulgar1' : 'pulgar2', { s: [s * E, E, E], ...P }))));
    } else {
      const E = .56 * k * gr, f = () => { }; g.limb(10, ...S, () => mira(g, S, [s * .30, .10, 1], 0, () => g.pieza('pinzal', { s: [s * E, E, E], ...P })));
      g.limb(17 + k * .1, ...S, () => mira(g, S, [s * .30, .10, 1], 0, () => g.at(s * .02 * E, .10 * E, .74 * E, -.22, 0, 0, () => g.pieza('pulgarl', { s: [s * E * .9, E * .9, E * .62], ...P }))));
    } }
}
// costra de sal: grumos y cristales que siguen el lomo
const costra = (g, k, n, f) => { for (let i = 0; i < n; i++) { const a = i * 2.4, r = f * Math.sqrt((i + .4) / n), x = Math.cos(a) * r, z = Math.sin(a) * r * .78 - .10, y = .60 * Math.sqrt(Math.max(.05, 1 - Math.min(.94, (x * x + z * z) * .95))); g.at(x * .52 * k, .30 * k + y * .52 * k - .03 * k, z * .52 * k, z * 1.1, i, -x * 1.1, () => g.pieza(i % 3 ? 'cristal2' : 'cristal', { s: k * (.05 + .06 * R(i, 4)) * [1, .7 + R(i, 2), 1][1], c: '#a8b0ae', id: 32, r: .28, gl: .02 })); } };
export function extend3(MODEL) {
  MODEL.cangrejo = g => { cangrejo(g, 1, { c: '#4c2413', c2: '#5a3520' }); pinta(g, 0, (c, x, y, z, ny) => { const n = noise(x * 5, y * 5 + 3, z * 5), l = (c[0] + c[1] + c[2]) / 3; c = mix(c, [l * .9, l * .86, l * .7], .30 + .5 * ss(.45, .7, n)); return mix(c, [.05, .04, .03], .55 * ss(.22, .0, y)); }); };
  MODEL.cangreja = g => { const k = 2.6; cangrejo(g, k, { reina: 1, c: '#3c1512', c2: '#48221c' });
    pinta(g, 0, (c, x, y, z, ny) => { const n = noise(x * 2.1, y * 2.1 + 3, z * 2.1), m = noise(x * 6, y * 6, z * 6 + 5), l = (c[0] + c[1] + c[2]) / 3; c = mix(c, [l * 1.05, l * .9, l * .78], .25 + .35 * ss(.4, .7, n)); c = mix(c, [.03, .024, .022], .5 * ss(.5, .0, y)); if (l < .012 && y > .8) return [...c, .1]; const s = ss(.66, .80, ny * .55 + .75 * n + .35 * m - .30 + (y > 1.15 ? .10 : -.12)); return [...mix(c, [.50, .52, .51].map(v => v * (.55 + 1.6 * l)), s), .34 + .4 * s]; });
    g.limb(0, 0, 0, 0, () => { costra(g, k, 14, .80); g.at(.02 * k, .665 * k, .08 * k, .16, .4, -.14, () => g.pieza('corona', { s: .20 * k })); }); };
}
// ---- gólems ----
// reparte las piezas por hueso: torso y cabeza rígidos, brazo, puño, muslo y pie. pr: prefijo del juego de piezas (g_ roca, m_ mármol)
const cuerpo = (g, k, sk2, pr, o) => { const Z = (h, f) => g.skin(sk2(h, h, 0), () => g.at(0, 0, 0, 0, 0, 0, f)); Z(1, () => g.pieza(pr + 'torso', { s: k, ...o })); Z(2, () => g.pieza(pr + 'cabeza', { s: k, ...o })); for (const s of [1, -1]) { const S = [s * k, k, k], b = s > 0 ? 3 : 6, m = s > 0 ? 9 : 12; Z(b, () => g.pieza(pr + 'brazo', { s: S, ...o })); Z(b + 1, () => g.pieza(pr + 'puno', { s: S, ...o })); Z(m, () => g.pieza(pr + 'muslo', { s: S, ...o })); Z(m + 1, () => g.pieza(pr + 'pie', { s: S, ...o })); } };
const brasas = (g, k, c, e = 1.8) => { g.mat(c, 0, .2, e); for (const s of [1, -1]) g.ball(s * .083 * k, 1.735 * k, .325 * k, .024 * k, .015 * k, .014 * k, { seg: 7 }); };
// hoja de hiedra con volumen (los enemigos no usan recortes): doblada por el nervio y con la punta caída
const hoja = (g, x, y, z, d, l, sd) => mira(g, [x, y, z], d, R(sd, 9) * 6.28, () => { const c = ['#46592c', '#5c6e34', '#33441f'][sd % 3]; for (const f of [0, 1]) g.mat(c, 0, .55, 0, 13).grid(2, 3, (u, v) => { const w = (u - .5) * 2, W = [.30, .62, .40, 0][Math.round(v * 3)]; return [w * W * l, Math.abs(w) * .14 * l - .25 * v * v * l, v * l]; }, { flip: f, cf: (X, Y, Z, u, v, q) => q.map(t => t * (Math.abs(u - .5) < .1 ? 1.35 : .85) * (.7 + .4 * v)) }); });
// rosa silvestre: cinco pétalos curvados y corazón
const flor = (g, x, y, z, r, sd) => g.at(x, y, z, -.5 + R(sd) * .9, sd, .4 - R(sd, 2) * .8, () => { const c = ['#c9808e', '#d9c4b4', '#a84a5c'][sd % 3]; for (let i = 0; i < 5; i++) { const a = i * 1.2566; g.at(0, 0, 0, 0, a, 0, () => g.mat(c, 0, .7, .03, 13).grid(4, 3, (u, v) => { const w = (u - .5) * 2; return [w * r * .62 * Math.sin(.5 + v * 2.1), r * (.10 + .42 * v * v - .16 * w * w * v), v * r]; }, { flip: 1, cf: (X, Y, Z, u, v, q) => mix([q[0] * .6, q[1] * .35, q[2] * .35], q, .3 + .7 * v) })); } g.mat('#b08a34', 0, .8).ball(0, r * .10, 0, r * .16, r * .12, r * .16, { seg: 5 }); });
export function golems(MODEL, { sk2 }) {
  const cr = (g, x, y, z, rx, rz, s, c, gl) => g.at(x, y, z, rx, x * 3, rz, () => g.pieza(s > .5 ? 'cristal' : 'cristal2', { s, c: sh(c, .42), r: .16, gl: gl * .28, sube: 1 }));
  // túmulo: la tierra de un cementerio puesta en pie, con sus lápidas, sus raíces y las velas que alguien le dejó encendidas
  MODEL.coralino = g => { const k = 1.12; cuerpo(g, k, sk2, 'g_', { pal: ['#a3a191', '#5f5d52', '#66753c'], mu: 1 });
    g.skin(sk2(2, 2, 0), () => brasas(g, k, '#ffcf7a'));
    g.skin(sk2(1, 1, 0), () => { const C = '#4b4d49'; for (const [p, x, y, z, w, h, d, rx, rz] of [['l_arco', -.26, 2.00, -.44, .44, .74, .13, -.42, .20], ['l_cruz', .24, 2.10, -.42, .46, .86, .12, -.34, -.16], ['l_rota', .02, 1.72, -.62, .46, .52, .13, -.85, .05]]) g.at(x * k, y * k, z * k, rx, 0, rz, () => g.encaja(p, 0, 0, 0, w * k, h * k, d * k, { c: C, pal: ['#a09f92', '#5d5c54', '#56633a'] }));
      g.at(.03 * k, 1.17 * k, .39 * k, -.15, .1, .1, () => g.pieza('calav', { s: .9 * k })); for (let i = 0; i < 9; i++) { const a = -.5 + i * .52, r = .50; g.mat('#33261a', 0, .9, 0, 26).tube([[Math.cos(a) * r * k, (1.62 - .1 * R(i)) * k, Math.sin(a) * r * .72 * k], [Math.cos(a + .2) * (r + .06) * k, (1.30 - .15 * R(i, 3)) * k, Math.sin(a + .2) * (r + .02) * .74 * k], [Math.cos(a + .1) * (r - .04) * k, (.98 - .2 * R(i, 5)) * k, Math.sin(a + .1) * r * .66 * k], [Math.cos(a + .35) * (r - .06) * k, (.70 - .2 * R(i, 7)) * k, Math.sin(a + .35) * r * .7 * k]], [.030 * k, .024 * k, .017 * k, .003], { seg: 5, sub: 3 }); } });
    g.skin(sk2(3, 3, 0), () => { for (const [x, z, h, r] of [[.60, .10, .17, .036], [.70, .02, .11, .042], [.58, -.06, .23, .032]]) g.vela(x * k, 1.80 * k, z * k, h * k, r * k, x * 9, 1); }); };
  // geoda: por fuera, piedra; por donde se ha partido, cristal
  MODEL.geodo = g => { const k = 1.12; cuerpo(g, k, sk2, 'g_', { pal: ['#7a749c', '#3a3658', '#6a5aa8'], mu: .35 });
    g.skin(sk2(2, 2, 0), () => { brasas(g, k, '#d8f0ff'); cr(g, .06 * k, 1.84 * k, .12 * k, -.3, -.2, .30 * k, '#5a3cc0', .35); });
    g.skin(sk2(1, 1, 0), () => { for (const [x, y, z, rx, rz, s, c] of [[-.24, 1.80, -.36, -.6, .35, .62, '#6a48d8'], [.20, 1.86, -.42, -.7, -.25, .74, '#4a6ae0'], [0, 1.62, -.52, -1.1, 0, .55, '#8a50d0'], [-.08, 1.16, .34, 1.35, .15, .34, '#7a5ae8'], [.10, 1.10, .33, 1.5, -.3, .28, '#4a86e8'], [.02, 1.25, .37, 1.2, .1, .24, '#a070f0']]) cr(g, x * k, y * k, z * k, rx, rz, s * k, c, .55); });
    for (const s of [1, -1]) { g.skin(sk2(s > 0 ? 3 : 6, s > 0 ? 3 : 6, 0), () => { cr(g, s * .66 * k, 1.76 * k, -.02, -.1, -s * .45, .48 * k, '#5a50d8', .5); cr(g, s * .80 * k, 1.60 * k, .02, .2, -s * 1.0, .34 * k, '#8a58e0', .5); }); g.skin(sk2(s > 0 ? 4 : 7, s > 0 ? 4 : 7, 0), () => cr(g, s * .90 * k, .90 * k, .10 * k, 0, -s * 1.2, .30 * k, '#4a78e8', .5)); } };
  // basalto: costra enfriada; en las juntas todavía corre lava
  MODEL.basalto = g => { const k = 1.16; cuerpo(g, k, sk2, 'g_', { pal: ['#6a5c5c', '#2c2427', '#5a4a44'], mu: .3 }); const N = g.c.length / 3; for (let i = 0; i < N; i++) { const l = g.c[i * 3] + g.c[i * 3 + 1] + g.c[i * 3 + 2], y = g.p[i * 3 + 1] / k, n = noise(g.p[i * 3] * 4, y * 4, g.p[i * 3 + 2] * 4); if (l < .030 + .022 * n && n > .36 || y > .3 && n > .70 && l < .08) { g.m[i * 4 + 2] = -1; g.m[i * 4 + 3] = 11; } }
    g.skin(sk2(2, 2, 0), () => brasas(g, k, '#fff0b0', 2.2)); g.skin(sk2(1, 1, 0), () => { for (const [x, y, z, w, h, rx, rz] of [[-.24, 1.92, -.36, .24, .62, -.5, .28], [.18, 2.02, -.42, .28, .78, -.42, -.2], [0, 1.74, -.56, .24, .56, -.95, .04]]) g.at(x * k, y * k, z * k, rx, x * 4, rz, () => g.encaja('p_menhir', 0, 0, 0, w * k, h * k, w * k, { pal: ['#4a4144', '#1a1518', '#5a4a44'], mu: .2, br: .28 })); }); };
  // coloso: la estatua que el Claustro remendó con oro; le ha crecido el jardín encima
  MODEL.coloso = g => { const k = 1.15; cuerpo(g, k, sk2, 'm_', {});
    const hiedra = (P, sd) => { g.mat('#3a3a22', 0, .9, 0, 26).tube(P.map(p => p.map(v => v * k)), [.014, .012, .010, .006].map(v => v * k), { seg: 4, sub: 3 }); P.forEach((p, i) => { for (let j = 0; j < 7; j++) { const q = P[Math.min(i + 1, P.length - 1)], t = j / 7, e = sd + i * 7 + j; hoja(g, ...[0, 1, 2].map(d => (p[d] + (q[d] - p[d]) * t + (R(e, d) - .5) * .09 + (d === 1 ? 0 : p[d] * .05)) * k), [p[0] + (R(e, 5) - .5), .25 + R(e, 6) * .5, p[2] + (R(e, 7) - .5)], (.075 + .05 * R(e, 8)) * k, e); } }); };
    g.skin(sk2(1, 1, 0), () => { hiedra([[-.44, 1.70, -.10], [-.28, 1.66, .16], [-.10, 1.44, .35], [.12, 1.16, .33], [.33, .98, .20]], 3); hiedra([[.38, 1.72, -.12], [.16, 1.68, -.26], [-.10, 1.46, -.36], [-.28, 1.12, -.28]], 9); });
    g.skin(sk2(3, 3, 0), () => hiedra([[.50, 1.74, -.02], [.72, 1.66, .13], [.82, 1.38, .13], [.76, 1.16, .20]], 5));
    g.skin(sk2(2, 2, 0), () => { for (let i = 0; i < 11; i++) { const a = -2.6 + i * .36 * (i % 2 ? 1 : 1.02) * 1.35, r = .155; flor(g, Math.cos(a) * r * k, (1.90 + .012 * (i % 3)) * k, (.10 + Math.sin(a) * r * 1.05) * k, .050 * k * (.8 + .5 * R(i)), i); for (let j = 0; j < 2; j++) hoja(g, Math.cos(a + .12) * r * k, 1.875 * k, (.10 + Math.sin(a + .12) * r * 1.05) * k, [Math.cos(a + j), .3, Math.sin(a + j)], .07 * k, i + j); } }); };
}
// ---- espectros, bichos y cristal ----
export function espectros(MODEL, { sk2, human, STAR }) {
  const ascua = (g, x, y, z, r, c, gl) => g.mat(c, 0, .3, gl, gl < 0 ? 11 : 13).ball(x, y, z, r, undefined, undefined, { seg: 9, sh: (a, b) => .8 + .4 * noise(Math.cos(a) * 3 + 9, b * 3, Math.sin(a) * 3) });
  // ánima: un sudario con alguien dentro. La luz es suya y le sale por los ojos y por el pecho
  MODEL.medusa = g => {
    g.at(0, .92, 0, 0, 0, 0, () => {
      g.limb(6, 0, .55, 0, () => { const N = g.c.length; g.pieza('sudario', { s: 1.02, c: '#5f7470' }); pinta(g, N, (c, x, y) => { const v = ss(1.15, .35, y); return mix(c, [.05, .20, .19], .45 * v).map((q, i) => q * (1 + .35 * v)); }); for (let i = N / 3; i < g.c.length / 3; i++) { const y = g.p[i * 3 + 1]; g.m[i * 4 + 2] = .03 + .16 * ss(1.0, .35, y); } });
      g.limb(0, 0, 0, 0, () => { g.at(0, .79, .055, .12, 0, 0, () => g.encaja('calav2', 0, 0, 0, .165, .215, .20, {})); g.mat('#a8ffe8', 0, .1, 2.2); for (const s of [1, -1]) g.ball(s * .036, .795, .150, .014, undefined, undefined, { seg: 6 }); });
      // manos de hueso que asoman de las mangas
      for (const s of [1, -1]) g.limb(s > 0 ? 3 : 4, s * .24, .46, 0, () => { g.mat('#a89e84', 0, .55, .04, 32); g.tube([[s * .30, .30, .10], [s * .335, .22, .18]], [.020, .017], { seg: 6, sub: 1 }); g.at(s * .335, .235, .165, -1.05, 0, s * .25, () => mano(g, s, ['garra', '#a89e84', 32, 1.12])); });
    });
  };
  // zarza: ovillo de tallos con un ascua dentro; camina sobre los que le sobran
  MODEL.erizo = g => {
    g.limb(12, 0, .46, 0, () => { g.at(0, .46, 0, .3, .6, 0, () => g.pieza('zarza', { s: .40 })); ascua(g, 0, .45, .02, .185, '#ff5a14', -1); for (let i = 0; i < 9; i++) { const a = i * 2.4, y = 1 - (i + .5) / 4.5, r = Math.sqrt(1 - y * y), P = [Math.cos(a) * r * .37, .46 + y * .36, Math.sin(a) * r * .37]; g.mat('#6a0f14', 0, .25, .06, 13); for (let j = 0; j < 3; j++) g.ball(P[0] + .03 * Math.sin(j * 2 + i), P[1] - .028 * j, P[2] + .03 * Math.cos(j * 3), .024, undefined, undefined, { seg: 6 }); } });
    for (const s of [1, -1]) for (let i = 0; i < 3; i++) { const a = (i - 1) * .75, c = Math.cos(a) * s, z = Math.sin(a), p = (r, y) => [c * r, y, z * r]; g.limb((i + (s > 0 ? 0 : 1)) & 1 ? 8 : 9, c * .28, .40, z * .28, () => { g.mat('#3a2a1a', 0, .75, 0, 26).tube([p(.26, .42), p(.46, .56), p(.60, .34), p(.70, .0)], [.036, .030, .022, .003], { seg: 6, sub: 4 }); for (let k = 0; k < 5; k++) { const t = .34 + k * .075; g.mat('#6a3826', 0, .5, 0, 26).spike(c * t, .50 - Math.max(0, t - .46) * 1.2, z * t, c * .03 + (k % 2 ? .05 : -.05) * z, .08, z * .03 - (k % 2 ? .05 : -.05) * c, .013, { seg: 4 }); } }); }
  };
  // polilla: cuerpo peludo y alas con el dibujo de una calavera que se deshace por el borde
  MODEL.polilla = g => g.at(0, 1.25, 0, 0, 0, 0, () => {
    g.limb(12, 0, 0, 0, () => g.pieza('polilla', { s: .92 }));
    for (const s of [1, -1]) g.limb(s > 0 ? 13 : 14, s * .06, .07, .10, () => { for (const [L, a0, w, sd] of [[1.02, .42, .40, 0], [.66, -.62, .36, 5]]) for (const f of [1, 0]) g.mat('#6e4a4c', 0, .8, .03, 13).grid(14, 14, (u, v) => {
      const t = (u - .5) * 2, W = w * Math.pow(Math.sin(Math.min(1, v * .80 + .13) * Math.PI * .80), .75), com = v > .55 ? .07 * noise(u * 9, sd, 2) + .05 * Math.abs(Math.sin(u * 16)) : 0, r = v * L * (1 - .12 * t * t) - com * L * ss(.55, 1, v), ca = Math.cos(a0), sa = Math.sin(a0), z = t * W; return [s * (.06 + ca * r - sa * z), (sd ? .02 : .05) + .07 * Math.sin(v * 3) - .10 * v * v * Math.abs(t) + .010 * Math.cos(u * 40) * v + (f ? .003 : 0), .05 + sa * r + ca * z]; }, { flip: f ^ (s > 0), cf: (X, Y, Z, u, v) => {
      const n = noise(u * 7 + sd, v * 9, 3), t = (u - .5) * 2, vena = Math.abs(Math.sin(u * 20 + v)) < .14, oj = Math.hypot(t * .9 + (sd ? 0 : .12), (v - .60) * 2.3), ban = Math.sin(v * 13 + n * 3) > .35; let c = mix(hex('#8a5a5c'), hex('#d0b49a'), ss(.1, .75, v) * (.5 + .6 * n)); if (ban) c = c.map(q => q * .62); if (vena) c = c.map(q => q * .60); if (oj < .34) c = hex('#e0cfa8'); if (oj < .24) c = hex('#1c1016'); if (oj < .09) return [.62, .40, .55, .35]; if (v > .90) c = hex('#38202a'); return c.map(q => q * (.62 + .5 * n)); } }); });
  });
  // prisma: un racimo que se sostiene solo, con lo que fue una estrella en medio
  MODEL.prisma = g => g.at(0, .95, 0, 0, 0, 0, () => {
    const cr = (k, p, d, s, c, gl) => mira(g, p, d, p[0] * 9, () => g.at(0, 0, 0, Math.PI / 2, 0, 0, () => g.pieza(k, { s, c: sh(c, .42), r: .12, gl, sube: 1 })));
    g.limb(12, 0, 0, 0, () => { cr('cristal', [0, 0, 0], [0, .12, 1], .82, '#5a6af0', .14); cr('cristal2', [0, 0, 0], [.35, .5, .35], .62, '#4aa8e8', .14); cr('cristal2', [0, 0, 0], [-.45, -.15, .5], .56, '#7a5ae8', .14); cr('cristal', [0, 0, .05], [.1, -.2, -1], .62, '#6a4ad0', .14); cr('cristal2', [0, 0, 0], [.6, -.3, -.4], .52, '#9a5ae0', .14); cr('cristal2', [0, 0, 0], [-.4, .5, -.5], .55, '#4a78e8', .14); ascua(g, 0, 0, .02, .12, '#e8f4ff', 2.4); });
    g.limb(6, 0, .1, 0, () => { for (let i = 0; i < 7; i++) { const a = i * .9 + R(i) * .4, r = .46 + .16 * R(i, 3); cr('cristal2', [Math.cos(a) * r, -.12 + .34 * R(i, 5), Math.sin(a) * r], [Math.cos(a), .5 - R(i, 7), Math.sin(a)], .15 + .10 * R(i, 9), i % 2 ? '#6ab8f0' : '#8a6af0', .3); } });
  });
}
// retoques sobre modelos con esqueleto: alas y cabeza del Serafín
export const alas = (g, s, x, y, z, k) => g.at(s * x, y, z, .10, s * .42, 0, () => g.pieza('ala', { s: [s * k, k, k] }));

// mano esculpida (tools/escultor/manos.py) en el hueso de la muñeca; nunca una bola con palos. q: pieza, o [pieza, color, material, escala] si va enguantada o calzada en metal
export const mano = (g, s, q, sk, cf, k = 1) => { const [p, c, id, e = 1] = Array.isArray(q) ? q : [q], K = (.94 + .16 * k) * e / 8, i0 = g.c.length, b = hex(c || sk), metal = id === 8; g.pieza(p, { s: [s * K, K, K], id: id ?? 7, m: metal ? .9 : 0, r: metal ? .3 : .6 }); for (let i = i0 / 3; i < g.c.length / 3; i++) { const l = Math.min(1.35, (g.c[i * 3] + g.c[i * 3 + 1] + g.c[i * 3 + 2]) / 3 / .36), x = g.p[i * 3], y = g.p[i * 3 + 1], z = g.p[i * 3 + 2], u = (x * 7 + z * 5) % 1, C = c || !cf ? b : cf(x, y, z, u, (y * 6) % 1, b); g.c[i * 3] = C[0] * l; g.c[i * 3 + 1] = C[1] * l; g.c[i * 3 + 2] = C[2] * l; if (C.length > 3) g.m[i * 4 + 2] = C[3]; } };
// Errante del Vacío: peregrino al que se le llevaron el cielo. Lleva la noche dentro de la capucha, medio astrolabio a la espalda y la última estrella en un farol
export function errante(MODEL, { sk2, human, falda }) {
  const venda = (x, y, z, u, v, q) => { const n = noise(x * 30, y * 30, z * 30), b = Math.abs(Math.sin(y * 95 + x * 22)); return q.map(t => t * (.55 + .5 * n) * (b < .22 ? .45 : 1)); };
  const lana = (c, borde) => (x, y, z, u, v, q) => { const n = noise(x * 7, y * 5, z * 7), p = .5 + .5 * Math.sin(u * 56.5), e = v + .10 * (noise(u * 14, 3, 1) - .5), k = .50 + .45 * p * (.5 + .5 * (1 - v)) + .30 * n; if (borde && e < .12) return [.10 * k, .13 * k, .26 * k, .10]; return mix(q, hex(c), ss(.55, .05, v) * .6).map(t => t * k); };
  MODEL.errante = g => human(g, { falda: 1, man: s => s > 0 ? 'agarre' : 'garra', skin: '#5e6074', body: 'farera', cf: venda, thin: .84, boot: '#1c1a22',
    head: (g, B) => { const y0 = -1.551; // el manto viene en metros del modelo; la noche va detrás de la máscara
      g.mat('#04040c', 0, 1, -2, 13).ball(0, 1.675 + y0, .012, .118, .150, .120, { seg: 14 }); g.at(0, 1.668 + y0, .118, .10, 0, .07, () => g.pieza('mascara', { s: .118 })); g.mat('#a8d0ff', 0, .1, 2.0); for (const s of [1, -1]) g.ball(s * .030, 1.678 + y0, .128, .010, .0045, .010, { seg: 6 }); },
    arm: (g, s, l) => { for (const f of [1, 0]) g.mat('#4a4c5e', 0, .9, 0, 2).grid(18, 8, (u, v) => { const a = u * 6.2832, r = (.070 + .062 * Math.pow(1 - v, 1.5)) * (1 + .10 * Math.sin(a * 5 + v * 4) * (1.1 - v)) - (f ? 0 : .006); return [Math.cos(a) * r, .04 - (1 - v) * (l + .15) - .07 * (1 - v) * Math.max(0, -Math.sin(a)), Math.sin(a) * r]; }, { close: 1, flip: f, cf: (x, y, z, u, v, q) => { const k = (f ? 1 : .25) * (.45 + .4 * (.5 + .5 * Math.sin(u * 31 + v * 4)) + .35 * noise(u * 9, v * 6, 4)); return v < .08 ? [.40 * k, .27 * k, .11 * k] : q.map(t => t * k); } }); },
    hand: (g, s) => { if (s < 0) return; g.at(0, -.095, .004, 0, 1.57, 0, () => { g.pieza('er_farol', { s: .30 }); g.at(0, -.292, 0, 0, 0, 0, () => g.pieza('cristal2', { s: .16, c: [.34, .42, .60], r: .1, gl: 1.5 })); }); },
    body2: (g, P) => {
      g.skin((x, y) => sk2(1, 2, ss(1.47, 1.60, y)), () => g.pieza('er_manto', { s: .25, k: 1.25 }));
      for (const [c, c2, t1, off, fl, y0, sd] of [['#3a3b46', '#1d1e28', .5, .020, .62, .05, 0], ['#55576a', '#2c2e3c', .93, .045, .40, .56, 2]]) falda(g, .015 + sd * .02, () => { for (const f of [1, 0]) g.mat(c, 0, .9, 0, 2).grid(40, 14, (u, v) => { const a = u * 6.2832, p = P(a, .28 + v * (t1 - .28), off + .012 * Math.sin(a * 9)), k = Math.pow(1 - v, 1.2), ro = .07 * noise(u * 13, sd, 3) + .05 * Math.abs(Math.sin(u * 19)), y = p[1] + (y0 + ro - p[1]) * k; return [p[0] * (1 + fl * k), y, p[2] * (1 + fl * k) - .05 * k]; }, { close: 1, flip: f, cf: (x, y, z, u, v, q) => { const e = lana(c2, 1)(x, y, z, u, v, q); return f ? e : [e[0] * .35, e[1] * .35, e[2] * .35, e[3] || 0]; } }); });
      g.skin(sk2(1, 1, 0), () => { g.at(.03, 1.50, -.235, -.22, 0, .30, () => g.pieza('er_astro', { s: .37 })); g.mat('#2a2018', 0, .8, 0, 1); for (const s of [1, -1]) g.tube([[s * .05, 1.46, -.20], [s * .15, 1.47, -.10], [s * .17, 1.40, .09], [s * .06, 1.24, .19]], .012, { seg: 5, sub: 3 }); });
      g.mat('#6a5630', 0, .9, 0, 2); for (let k = 0; k < 2; k++) g.tube(Array.from({ length: 13 }, (_, i) => { const p = P(i / 12 * 6.2832, .27 + .022 * k, .085); return [p[0], p[1] + .008 * Math.sin(i), p[2]]; }), .015, { seg: 5, sub: 2 });
    } });
}
