// El Reloj de Sol (acto III): mármol a franjas blancas y negras, oro viejo y un atardecer parado. Arcadas, cuadrantes, obeliscos, estatuas que señalan la hora y las piezas de su misión.
import { hex, mix, noise } from './geo.js';
import { PZ } from './piezas.js';
import { SCENES, DECO2_SMALL, DECO2_TALL, DECO2_BIG } from './deco.js';
import { CIERRE, PIEDRA } from './relieve.js';
const PI = Math.PI, H = PI / 2, TAU = PI * 2, HAI = 12, FE = 31;
const R = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); }, sh = (c, k) => (typeof c === 'string' ? hex(c) : c).map(v => v * k);
PIEDRA.reloj = ['#d6ccba', '#8d8274', '#8a8a56'];
const BLA = '#d8cebc', NEG = '#3a363a', ORO = '#b08a40';
const oro = (g, c = ORO, r = .36) => g.mat(c, .85, r, 0, FE), sillar = (g, x, y, z, w, h, d, i, c) => g.encaja('sillar' + (1 + (i * 7 + 3) % 6), x, y, z, w, h, d, { c: sh(c, .85 + .25 * R(i, 5)) });
// lienzo de muro por hiladas alternas blancas y negras, con las juntas a soga
const franjas = (g, x, y, z, w, h, d, sd = 1, hi = .42) => { const n = Math.max(1, Math.round(h / hi)), H0 = h / n; for (let j = 0; j < n; j++) { const c = (j + sd) & 1 ? NEG : BLA, m = Math.max(1, Math.round(w / .95)), o = (j & 1) && m > 1 ? .5 / m : 0; for (let i = 0; i < m + (o ? 1 : 0); i++) { const a = Math.max(0, i / m - o), b = Math.min(1, (i + 1) / m - o); sillar(g, x - w / 2 + (a + b) / 2 * w, y + (j + .5) * H0, z, (b - a) * w * 1.02, H0 * 1.03, d * (.97 + .05 * R(i, j + sd)), i + j * 9 + sd, c); } } };
// número romano en varillas de oro, tumbado (y arriba) o de pie; centrado
const ROM = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'];
const numero = (g, s, k, y = 0) => { const W = { I: .34, V: .62, X: .62 }, L = [...s], t = L.reduce((a, c) => a + W[c], 0); let x = -t / 2; oro(g, '#c39a4a', .32); for (const c of L) { const w = W[c], m = x + w / 2, b = (a, e) => g.tube([[a * k, y, -.5 * k], [e * k, y, .5 * k]], .058 * k, { seg: 5, sub: 1, fl: .6 }); if (c === 'I') b(m, m); else if (c === 'V') { b(m - .24, m); b(m + .24, m); } else { b(m - .24, m + .24); b(m + .24, m - .24); } x += w; } };
const dor = (g, k, x, y, z, s, ry = 0, rx = 0, rz = 0) => g.at(x, y, z, rx, ry, rz, () => g.pieza(k, { s }));
const seto = (g, x, z, w, h, sd) => { const n = Math.max(2, Math.round(w / .30)); for (let i = 0; i < n; i++) for (const k of [0, 1]) g.follaje(x + ((i + .5 * k) / (n - .5) - .5) * (w - .3), h - .10 * k, z + (k ? .13 : -.08), .27, { n: 10, q: 0, sd: sd + i + k * 7, l: .62, C: ['#1a2412', '#4a5c2c', '#8a8a48'], yk: .9, cen: [x, h - .25, z] }); };
const peana = (g, w, h, d, sd) => { sillar(g, 0, .10, 0, w * 1.16, .22, d * 1.16, sd, NEG); sillar(g, 0, .2 + h / 2, 0, w, h, d, sd + 2, BLA); sillar(g, 0, .24 + h, 0, w * 1.12, .12, d * 1.12, sd + 4, NEG); return .30 + h; };
const torres = g => { for (const s of [1, -1]) { g.encaja('m_pilar', s * 3.42, 1.6, 0, 1.35, 3.2, 1.35); g.at(s * 3.42, 3.18, 0, 0, 0, 0, .42, () => g.pieza('m_obelisco', { s: [1.7, .75, 1.7] })); g.encaja('m_muro', s * 4.9, 1.0, 0, 1.9, 2.0, .7); } };
export const DECO9 = {
  // arcada: dos tramos sobre pilares; el segundo se partió y solo le queda el arranque
  arcada: g => { for (const [x, a] of [[-2, 0], [0, H], [2, PI]]) dor(g, 'm_pilar', x, 0, 0, .96, a); dor(g, 'm_arco', -1, 2.2, 0, 1); dor(g, 'm_arcor', 1, 2.2, 0, 1); g.at(1.35, .14, .85, .5, .9, 1.1, () => g.encaja('sillar5', 0, 0, 0, .40, .32, .36, { c: sh(NEG, .9), id: 13, r: .6 })); g.encaja('sillar2', 1.85, .10, 1.05, .34, .22, .3, { c: sh(BLA, .8), id: 13, r: .6 }); dor(g, 'cara_sol', -1, 2.98, .34, .40); },
  // paño ciego con el sol dormido en su óculo
  murosol: g => { dor(g, 'm_muro', 0, 0, 0, 1); dor(g, 'cara_sol', 0, 1.36, .20, 1.18); seto(g, -1.0, .62, 1.0, .28, 3); },
  // nicho: un arco sobre dos pilares y dentro una lápida negra con sus horas
  cuadrante: g => { for (const s of [1, -1]) dor(g, 'm_pilar', s, 0, .02, .96, s * H); dor(g, 'm_arco', 0, 2.2, 0, 1); g.encaja('m_peana', 0, .22, -.02, 1.5, .44, .7); dor(g, 'm_lapida', 0, .42, -.06, .98); dor(g, 'cara_sol', 0, 1.45, .08, .62); },
  obelisco: g => { g.at(0, 0, 0, 0, 0, 0, 1.12, () => g.pieza('m_peana')); dor(g, 'm_obelisco', 0, .68, 0, .98); dor(g, 'cara_sol', 0, 1.12, .27, .40); },
  // estatuas que señalan una hora que ya no llega
  velada1: g => { g.pieza('m_peana', { s: 1.02 }); g.at(0, .62, 0, 0, .3, 0, 1.03, () => g.pieza('velada')); },
  velada2: g => { g.at(0, 0, 0, 0, .2, 0, () => g.encaja('m_peana', 0, .2, 0, 1.0, .40, 1.0)); g.at(0, .39, 0, 0, -2.4, 0, 1.0, () => g.pieza('velada', { s: [-1, 1, 1] })); dor(g, 'm_hora_IV', .85, 0, .6, .5, .7); },
  relojes: g => { g.at(-.3, 0, 0, 0, .4, 0, () => { g.encaja('m_peana', 0, .23, 0, .72, .46, .72); dor(g, 'reloj_arena', 0, .45, 0, .92); }); dor(g, 'reloj_arena', .62, .0, .22, .62, 1); g.at(.35, .16, .72, H, 0, .5, () => g.pieza('reloj_arena', { s: .5 })); g.encaja('gotas', .1, .012, 1.0, .9, .045, .6, { c: '#6e4e22', r: .95, id: 14 }); },
  reloja: g => { dor(g, 'reloj_arena', 0, .1, 0, .72, 1); g.encaja('m_peana', 0, .06, 0, .62, .12, .62); g.encaja('gotas', .3, .012, .34, .5, .04, .4, { c: '#6e4e22', r: .95, id: 14 }); },
  setob: g => { g.encaja('m_peana', 0, .23, 0, 2.3, .46, .66); seto(g, 0, 0, 2.1, .60, 5); },
  setoa: g => { g.encaja('m_peana', 0, .23, 0, 1.6, .46, .66); for (let j = 0; j < 3; j++) seto(g, 0, 0, 1.35 - j * .22, .62 + j * .44, 3 + j * 5); },
  balaus: g => { g.encaja('m_peana', .1, .13, 0, 2.7, .26, .52); for (let i = 0; i < 7; i++) if (i !== 5) g.encaja('balaustra', -.95 + i * .35, .55, 0, .27, .62, .27, { pal: PIEDRA.reloj }); g.encaja('m_baranda', -.18, .95, 0, 2.0, .20, .50); g.encaja('m_peana', -1.38, .60, 0, .58, 1.20, .58); g.at(-1.38, 1.20, 0, 0, 0, 0, .30, () => g.pieza('m_obelisco', { s: [1.5, .8, 1.5] })); dor(g, 'cara_sol', -1.38, .62, .26, .30); g.at(1.0, .10, .5, .1, .5, .05, () => g.encaja('m_baranda', 0, 0, 0, .8, .16, .4)); },
  // centro de sala: la aguja calada sobre su tambor de tres gradas, con las horas de oro en la corona
  c_reloj: g => { g.pieza('m_tambor'); g.at(-.28, .64, 0, 0, .35, 0, 1.30, () => g.pieza('gnomon')); },
  c_armilar: g => { const y = .76; g.at(0, 0, 0, 0, 0, 0, 1.24, () => g.pieza('m_peana')); const Y = y + 1.35; oro(g).loft([{ y, x: .30, z: .30 }, { y: y + .08, x: .26, z: .26 }, { y: y + .2, x: .09, z: .09 }, { y: y + .40, x: .07, z: .07 }, { y: y + .46, x: .12, z: .12 }, { y: y + .52, x: .05, z: .05 }], { seg: 14, sub: 2 }); const aro = (r, rx, ry, rz, w = .035) => g.at(0, Y, 0, rx, ry, rz, () => { for (const f of [0, 1]) oro(g, '#a87c38').grid(34, 1, (u, v) => { const a = u * TAU, q = r + (v - .5) * w * 2.4; return [Math.cos(a) * q, (f ? 1 : -1) * w * .5, Math.sin(a) * q]; }, { close: 1, flip: f }); oro(g, '#c39a4a').tube(Array.from({ length: 29 }, (_, i) => { const a = i / 28 * TAU; return [Math.cos(a) * (r + w * 1.2), 0, Math.sin(a) * (r + w * 1.2)]; }), w * .55, { seg: 4, sub: 1, cap: 0 }); }); aro(.86, 0, 0, .42); aro(.80, H, .2, 0); aro(.80, H, 1.6, 0); aro(.62, .5, 0, -.3); aro(.42, -.7, .3, .4, .028); oro(g, '#8a6a34').tube([[.38, Y - .84, 0], [-.38, Y + .84, 0]], .024, { seg: 6 }); g.at(0, Y, 0, 0, .3, .2, () => g.pieza('cara_sol', { s: .42 })); seto(g, 0, .85, 1.1, .22, 9); },
  // escenas bajas
  v_horas: g => { dor(g, 'm_hora_II', -.62, .0, .1, 1.05, .4); g.at(.42, .03, -.4, .05, -.7, .06, () => g.pieza('m_hora_IX')); g.at(.5, .02, .72, 0, 1.9, .05, () => g.pieza('m_hora_IV', { s: .86 })); },
  v_rota: g => { g.at(-.2, .26, .1, 0, .5, 1.45, 1, () => g.pieza('velada', {})); dor(g, 'm_hora_IX', .85, .0, -.5, .8, .5); for (let i = 0; i < 5; i++) g.at(.3 + .8 * R(i), .05, .5 + .5 * R(i, 3), R(i), i, 0, () => g.pieza('china' + (1 + i % 2), { s: .25, pal: PIEDRA.reloj, mu: .1 })); },
  v_arena: g => { g.at(.1, .2, -.1, H, .3, .4, () => g.pieza('reloj_arena', { s: .8 })); for (let i = 0; i < 9; i++) { const a = i * 2.4, r = .2 + .55 * R(i, 2); g.at(-.4 + Math.cos(a) * r, .012, .4 + Math.sin(a) * r * .7, 0, i, 0, () => g.encaja('gotas', 0, 0, 0, .6, .045, .5, { c: '#6e4e22', r: .95, id: 14 })); } },
  // ---- misión ----
  q_gnomon: g => DECO9.c_reloj(g), q_gnomon_: g => DECO9.c_reloj(g),
  // sello de la hora: losa negra de pie, atada con cadenas a dos pilones y con el sol dormido en medio
  q_hora: g => { for (const s of [1, -1]) { g.encaja('m_pilar', s * 1.12, .84, 0, .62, 1.68, .62); g.at(s * 1.12, 1.66, 0, 0, 0, 0, .26, () => g.pieza('m_obelisco', { s: [1.5, .7, 1.5] })); } g.encaja('m_peana', 0, .15, 0, 1.75, .30, .80); dor(g, 'm_lapida', 0, .29, 0, 1); dor(g, 'cara_sol', 0, 1.34, .16, .82); for (const [y0, y1] of [[1.3, 1.95], [.5, .75]]) for (const s of [1, -1]) for (let i = 0; i < 6; i++) { const u = (i + .5) / 6, x = s * (.92 - .8 * u), y = y0 + (y1 - y0) * u - .12 * Math.sin(u * PI); g.at(x, y, .22 + .03 * (i & 1), (i & 1) * H, 0, s * .5, () => g.mat('#5c5048', .7, .5, 0, FE).tube(Array.from({ length: 9 }, (_, k) => { const a = k / 8 * TAU; return [Math.cos(a) * .105, Math.sin(a) * .058, 0]; }), .020, { seg: 4, sub: 1, cap: 0 })); } g.sello(0, .55, .24, .15); },
  q_hora_: g => { g.encaja('m_pilar', 1.12, .84, 0, .62, 1.68, .62); g.at(-1.12, 0, 0, 0, 0, 0, () => g.encaja('m_peana', 0, .3, 0, .62, .60, .62)); g.encaja('m_peana', 0, .15, 0, 1.75, .30, .80); dor(g, 'm_lapida1', 0, .29, 0, 1); g.at(.1, .13, .75, 1.45, 0, .25, () => g.pieza('m_lapida2', { s: .9 })); g.at(.05, .20, 2.05, -1.35, .3, .2, () => g.pieza('cara_sol', { s: .8 })); },
  // puerta de bronce con un sol partido por el cierre, entre pilares
  q_puertasol: g => { torres(g); for (const s of [1, -1]) g.at(0, 0, 0, 0, 0, 0, () => g.pieza('m_hoja', { s: [s, 1, 1] })); dor(g, 'cara_sol', 0, 1.6, .09, 1.95); },
  q_puertasol_: g => { torres(g); for (const s of [1, -1]) g.at(s * 2.8, 0, 0, 0, s * 1.35, 0, () => g.at(-s * 2.8, 0, 0, 0, 0, 0, () => g.pieza('m_hoja', { s: [s, 1, 1] }))); },
};
Object.assign(CIERRE, { reloj: { v: ['v_horas', 'v_rota', 'v_arena', 'relojes'], n: ['arcada', 'murosol', 'setoa', 'arcada', 'cuadrante', 'velada1'], s: ['balaus', 'setob', 'balaus'], b: ['obelisco', 'cipres2', 'cipres2'], bs: .55, p: 3.7, c: 1, x: ['c_reloj', 'c_armilar'], m: { s_hoja: .30, s_china: .22, s_mata: .18 } } });
Object.assign(SCENES, { reloj: [[['murosol', 0, -1.7, 1, 0], ['velada1', -2.6, -.6, 1, .4], ['velada2', 2.6, -.6, 1, -.4]], [['arcada', 0, -1.7, 1.05, 0], ['relojes', 0, .1, 1, .3], ['setoa', 3.3, -.9, 1, 0]], [['cuadrante', 0, -1.6, 1.1, 0], ['obelisco', -2.4, -1.2, 1, 0], ['obelisco', 2.4, -1.2, 1, 0]]] });
DECO2_SMALL.push('relojes', 'reloja', 'v_horas', 'setob'); DECO2_TALL.push('arcada', 'murosol', 'cuadrante', 'obelisco', 'velada1', 'velada2', 'setoa'); DECO2_BIG.push('arcada', 'murosol', 'cuadrante');
export const EMI9 = {}, PIE9 = { q_puertasol: 0, q_puertasol_: 0, q_gnomon: 2.1, q_gnomon_: 2.1, q_hora: 1.4, q_hora_: 1.2, arcada: 1.7, murosol: 1.6, cuadrante: 1.3, obelisco: .8, velada1: .8, velada2: .8 };
