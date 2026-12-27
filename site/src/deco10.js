// Los Pararrayos (acto III): los tejados del Claustro. Todo son esculturas de tools/escultor/tejado.py; aquí solo se componen.
import { hex } from './geo.js';
import './piezas.js';
import { BAJO } from './relieve.js';
import { sacristan } from './mobs7.js';
const PI = Math.PI, H = PI / 2, R = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
const pon = (g, k, x, y, z, s = 1, ry = 0, rx = 0, rz = 0) => g.at(x, y, z, rx, ry, rz, () => g.pieza(k, { s }));
const PZR = ['#3a3f48', '#2b2f37', '#4c525c'];
// lascas de pizarra caídas: placas de cinco lados con su canto claro
const lascas = (g, n, r, sd = 1, s0 = .10) => { for (let i = 0; i < n; i++) { const a = i * 2.4 + sd, d = r * Math.sqrt(R(i, sd)), s = s0 * (.6 + .9 * R(i, sd + 1)), t = R(i, sd + 2) * 6.3, y = .02 + .03 * R(i, sd + 3), ti = .5 * (R(i, sd + 4) - .5); g.mat(PZR[i % 3], 0, .4, 0, 23).grid(2, 1, (u, v) => { const px = (u - .5) * s * (v ? 1.6 : 1.9), pz = (v - .5) * s * (1.5 + (u === .5 ? .5 : 0)); return [Math.cos(a) * d + px * Math.cos(t) - pz * Math.sin(t), y + px * ti + .012, Math.sin(a) * d + px * Math.sin(t) + pz * Math.cos(t)]; }, { flip: 1 }); } };
const jambas = g => { for (const s of [1, -1]) { pon(g, 'te_pilar', s * 3.28, 0, 0, 1.06); pon(g, 'te_pretil', s * 4.95, 0, 0, [.95, 1.25, 1.1]); } };
const mastil = g => { g.pieza('te_pie'); };
const DECO = {
  faldon: g => { g.pieza('te_faldon'); lascas(g, 4, .8, 3); },
  faldonb: g => { g.pieza('te_faldon'); pon(g, 'te_buhardilla', .28, .74, .36, .92); /* alguien vela dentro */ g.mat('#f09a4c', 0, .5, .5, 13).ball(.28, 1.31, .372, .205, .205, .012, { seg: 12, cf: (x, y, z, u, v, q) => q.map(k => k * (.45 + .55 * Math.max(0, 1 - Math.hypot(x - .24, y - 1.24) * 4.2))) }); },
  // fila de atrás: dos tejados cruzados con su chimenea
  faldona: g => { pon(g, 'te_faldon', 0, .55, -.6, [1.15, 1.25, 1.2], H); pon(g, 'te_faldon', 0, 0, .7, 1.05); },
  chapitel: g => g.pieza('te_chapitel'),
  chimen: g => { g.pieza('te_chimenea'); pon(g, 'te_lajas', .2, 0, .72, .72, .5); },
  pilarc: g => { g.pieza('te_pilar'); pon(g, 'te_gargola', 0, 1.72, .60, .52); },
  gargola: g => g.pieza('te_gargola'),
  pretil: g => g.pieza('te_pretil'),
  lajas: g => { g.pieza('te_lajas'); lascas(g, 7, 1.0, 5); },
  carrete: g => g.pieza('te_carrete'),
  botellas: g => { pon(g, 'te_botella', -.42, 0, 0, .86, .5); pon(g, 'te_botella', .50, 0, .16, .66, 1.8); g.at(.12, .24, .86, H, .4, .3, () => g.pieza('te_botella', { s: .52 })); lascas(g, 4, .9, 9); },
  c_torre: g => g.pieza('te_torre'),
  // ---- escenas bajas ----
  v_campana: g => { g.at(-.15, .44, 0, 1.28, .5, .12, () => g.at(0, -.45, 0, 0, .9, 0, () => g.pieza('te_campana', { s: .95 }))); lascas(g, 9, 1.2, 2, .13); },
  v_cable: g => { g.at(-.2, 0, -.1, 0, .6, 0, () => g.pieza('te_carrete')); g.at(.85, .20, .5, H, 0, .9, () => g.pieza('te_botella', { s: .55 })); lascas(g, 6, 1.1, 7); },
  s_lasca: g => lascas(g, 6, .42, 4, .085),
  // ---- misión: el palo va aparte (fx_palo, en tormenta.js) porque sube y baja ----
  q_mastil: mastil, q_mastil_: mastil,
  q_botella: g => g.pieza('te_botella', { s: 1.12 }),
  q_botella_: g => { g.pieza('te_botella', { s: 1.12 }); g.at(0, 0, 0, 0, 0, 0, 1.12, () => g.mat('#bfe8ff', 0, .1, 1.5, 13).loft([{ y: .80, x: .17, z: .17 }, { y: .90, x: .232, z: .232 }, { y: 1.0, x: .158, z: .158 }, { y: 1.08, x: .09, z: .09 }], { seg: 14, sub: 2 })); },
  q_puertarayo: g => { jambas(g); for (const s of [1, -1]) g.pieza('te_hoja', { s: [s * .985, 1, 1] }); },
  q_puertarayo_: g => { jambas(g); for (const s of [1, -1]) g.at(s * 2.72, 0, 0, 0, s * 1.38, 0, () => g.at(-s * 2.72, 0, 0, 0, 0, 0, () => g.pieza('te_hoja', { s: [s * .985, 1, 1] }))); },
};
BAJO.push('s_lasca');
export const TEJADO = { DECO, EMI: { faldonb: [4.2, [1, .52, .20], .55], q_botella_: [3.4, [.35, .62, 1], .9] }, PIE: { q_mastil: 1.0, q_mastil_: 1.0, q_botella: .7, q_botella_: .7, q_puertarayo: 0, q_puertarayo_: 0, c_torre: 2.1, faldon: 1.7, faldonb: 1.7, faldona: 2, chapitel: 1, chimen: 1.1, pretil: 0, gargola: .8, lajas: .9, carrete: .6, botellas: .8 },
  bajo: ['lajas', 'carrete', 'botellas', 'gargola', 'pretil'], alto: ['faldon', 'faldonb', 'chapitel', 'chimen', 'pilarc'], grande: ['faldon', 'faldonb', 'chapitel'], mobs: sacristan };
