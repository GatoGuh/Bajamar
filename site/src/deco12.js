// Escalinata Rota y Jardín Alto: composiciones con las esculturas de tools/escultor/escalera.py, setos y rosales, relicarios y las rejas de sus misiones.
import { hex } from './geo.js';
import './piezas.js';
import './deco7.js';
let CUERPO = {}; // los modelos de enemigos, que llegan por `mobs` (importarlos aquí cerraría un círculo)
const PI = Math.PI, H = PI / 2, TAU = PI * 2, R = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); }, sh = (c, k) => hex(c).map(v => v * k);
const pon = (g, k, x, y, z, s = 1, ry = 0, rx = 0, rz = 0) => g.at(x, y, z, rx, ry, rz, () => g.pieza(k, { s }));
const VER = ['#152012', '#3c5428', '#7c8f44'];
// rosa abierta: tres vueltas de pétalos acopados
const rosa = (g, x, y, z, s, c, i = 0) => g.at(x, y, z, .5 * Math.sin(i * 3), i * 1.7, .5 * Math.cos(i * 5), () => { for (const [r, h, n, k] of [[1, .25, 5, .85], [.62, .55, 4, 1.05], [.3, .72, 3, .7]]) g.mat(sh(c, k), 0, .7, 0, 2).grid(n * 3, 1, (u, v) => { const a = u * TAU + r * 3, q = s * r * (.25 + v) * (1 + .22 * Math.abs(Math.sin(a * n / 2)) * v); return [Math.cos(a) * q, s * h * v * v * 1.1, Math.sin(a) * q]; }, { close: 1, flip: 0 }); });
const ROS = ['#a8202c', '#c8404a', '#e8b8b0', '#8a1424'];
// lienzo de seto: hojas en la cara y en el canto de arriba, sobre un interior oscuro para que no se vea el otro lado
const seto = (g, w, h, d, sd, ros = 8, y0 = 0, dos = 0) => { if (dos) g.at(0, 0, 0, 0, PI, 0, () => seto(g, w, h, d, sd + 50, ros, y0)); for (const f of [1, 0]) g.mat('#141d0e', 0, 1, 0, 26).grid(1, 1, (u, v) => [(u - .5) * w * .88, y0 + v * h * .86, (f ? 1 : -1) * d * .10], { flip: f ? 0 : 1 }); const nx = Math.max(2, Math.round(w / .56)), ny = Math.max(1, Math.round(h / .56)); for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const x = ((i + .5 + (j & 1 ? .2 : -.1)) / nx - .5) * w, y = y0 + (j + .55) / ny * h; g.follaje(x, y, d * .20, .50, { n: 13, q: 0, sd: sd + i * 3 + j * 11, l: .66, C: VER, yk: .95, cen: [x * .8, y - .15, -d * .5] }); } for (let i = 0; i < nx; i++) { const x = ((i + .5) / nx - .5) * w; g.follaje(x, y0 + h, -.02, .44, { n: 10, q: 0, sd: sd + i * 7 + 2, l: .64, C: VER, yk: .7, cen: [x, y0 + h - .5, 0] }); } for (let i = 0; i < ros; i++) rosa(g, (R(i, sd) - .5) * w * .92, y0 + h * (.18 + .78 * R(i, sd + 1)), d * .22 + .36, .085 + .035 * R(i, sd + 2), ROS[i % 4], i); };
const zocalo = (g, w, d = .8) => g.encaja('m_peana', 0, .17, 0, w, .34, d, { pal: 0 });
const arca = (g, key, rota) => { g.encaja('m_peana', 0, .30, 0, 2.2, .60, 1.25); g.at(0, .60, 0, 0, 0, 0, 1.06, () => { if (!rota) g.pieza('re_arca'); else { g.at(-.28, .34, .1, .25, .3, 1.25, () => g.pieza('re_arca', { s: [.9, .9, .9] })); } });
  // lo que guarda: encima del arca, a la vista
  const y = rota ? .62 : 2.66; if (key === 'ala') g.at(rota ? .9 : -.05, y + (rota ? .06 : .12), rota ? .7 : .05, rota ? H : -.15, rota ? .8 : 0, rota ? .3 : .55, () => g.pieza('ala', { s: rota ? .7 : 1.15 }));
  if (key === 'espada') { const hoja = (a, b) => g.mat('#c4c8cc', .9, .25, 0, 31).loft([{ y: a, x: .055, z: .012, p: 2.4 }, { y: (a + b) / 2, x: .050, z: .011, p: 2.4 }, { y: b, x: b > 1.4 ? .003 : .046, z: .006, p: 2.4 }], { seg: 8 }); if (!rota) g.at(0, y + 1.42, .10, .16, 0, PI, [1.75, 1.5, 1.75], () => { g.pieza('re_espada'); hoja(.10, 1.5); }); else { g.at(.8, .10, .85, H, 0, .9, () => { g.pieza('re_espada'); hoja(.10, .55); }); g.at(1.3, .05, .4, H, 0, -.4, () => hoja(.8, 1.5)); } }
  if (key === 'aureola') { if (!rota) g.at(0, y + .66, .05, -.35, 0, 0, 1.9, () => g.pieza('re_aureola')); else g.at(.95, .10, .8, H - .15, 0, .5, 1.0, () => g.pieza('re_aureola')); } };
const DECO = {
  tramo: g => g.pieza('es_tramo'),
  tramor: g => { pon(g, 'es_roto', -.35, .62, -.2, 1.15, .35, -.35, .12); pon(g, 'es_roto', .85, .42, .55, .85, 2.2, .95, .3); pon(g, 'es_peldano', -.5, .14, 1.15, 1, .5, 0, .06); },
  muroe: g => g.pieza('es_muro'),
  columnae: g => { g.pieza('es_columna', { s: 1.05 }); },
  tambores: g => { pon(g, 'es_tambor', -.35, .40, 0, 1.05, .4); pon(g, 'es_tambor', .62, .38, .35, .98, 1.3); g.at(.25, .44, -.75, H, 0, 0, () => g.pieza('es_tambor', { s: .95 })); },
  capitel: g => { g.at(0, .42, -.2, 1.15, .5, .16, () => g.pieza('es_capitel')); },
  peldanos: g => { pon(g, 'es_peldano', 0, .12, 0, 1.1, .2); pon(g, 'es_peldano', .15, .36, -.05, 1.0, -.25, .05); pon(g, 'es_peldano', -.55, .16, .62, .95, 1.1, .25); pon(g, 'es_peldano', .85, .10, .5, .9, 2.1); },
  c_escalera: g => { pon(g, 'es_tramo', 0, 0, 1.15, 1.02); pon(g, 'es_tramo', 0, 0, -1.25, [1.02, .96, 1.02], PI); pon(g, 'es_columna', -1.75, 0, .1, .95); pon(g, 'es_tambor', 1.85, .4, -.4, 1.1, .3); },
  v_tramo: g => { pon(g, 'es_roto', 0, .34, 0, .95, .6, -.62, .1); pon(g, 'es_peldano', 1.15, .10, .35, .9, 1.4); pon(g, 'es_peldano', -.95, .10, .75, .85, .3); },
  v_capitel: g => { g.at(-.2, .40, -.2, 1.2, .4, .3, () => g.pieza('es_capitel', { s: .95 })); pon(g, 'es_tambor', .95, .36, .4, .92, .9); },
  // ---- jardín
  setoalto: g => { zocalo(g, 2.7); seto(g, 2.6, 2.35, .85, 3, 10, .28); },
  setobajo: g => { zocalo(g, 2.3, .7); seto(g, 2.2, .55, .7, 9, 6, .28); },
  rosal: g => { for (let i = 0; i < 5; i++) { const a = i * 1.3; g.mat('#3c2a20', 0, .9, 0, 26).tube([[Math.cos(a) * .06, 0, Math.sin(a) * .06], [Math.cos(a) * .20, .35, Math.sin(a) * .18], [Math.cos(a) * .42, .72, Math.sin(a) * .36]], [.045, .03, .012], { seg: 5, sub: 2 }); g.follaje(Math.cos(a) * .32, .62, Math.sin(a) * .28, .42, { n: 13, sd: 5 + i, l: .6, C: VER, cen: [0, .3, 0] }); } for (let i = 0; i < 12; i++) { const a = i * 2.4, r = .18 + .42 * R(i, 4); rosa(g, Math.cos(a) * r, .66 + .34 * R(i, 5), Math.sin(a) * r, .075 + .035 * R(i, 6), ROS[i % 4], i); } },
  // arco de hierro cubierto de rosas
  pergola: g => { for (const z of [-.34, .34]) for (const s of [1, -1]) g.encaja('m_peana', s * 1.05, .14, z, .42, .28, .42); for (const z of [-.34, .34]) g.mat('#3a3c3e', .75, .5, 0, 31).tube(Array.from({ length: 11 }, (_, i) => { const a = i / 10 * PI; return i === 0 ? [1.05, .2, z] : i === 10 ? [-1.05, .2, z] : [Math.cos(a) * 1.05, 1.55 + Math.sin(a) * 1.0, z]; }), .035, { seg: 6, sub: 2 }); for (let i = 1; i < 10; i++) { const a = i / 10 * PI; g.mat('#3a3c3e', .75, .5, 0, 31).tube([[Math.cos(a) * 1.05, 1.55 + Math.sin(a), -.34], [Math.cos(a) * 1.05, 1.55 + Math.sin(a), .34]], .018, { seg: 4 }); g.follaje(Math.cos(a) * 1.10, 1.58 + Math.sin(a) * 1.05, 0, .44, { n: 13, sd: 21 + i, l: .62, C: VER, cen: [0, 1.4, 0] }); } for (const s of [1, -1]) for (let j = 0; j < 3; j++) g.follaje(s * 1.1, .5 + j * .45, .1, .38, { n: 11, sd: 40 + j + s, l: .6, C: VER, cen: [s * .9, .9, -.2] }); for (let i = 0; i < 15; i++) { const a = R(i, 2) * PI, z = .34 + .16 * R(i, 3); rosa(g, Math.cos(a) * 1.2, 1.6 + Math.sin(a) * 1.15, z, .08 + .035 * R(i, 4), ROS[i % 4], i); } },
  // ---- misiones
  q_arca_ala: g => arca(g, 'ala', 0), q_arca_ala_: g => arca(g, 'ala', 1), q_arca_espada: g => arca(g, 'espada', 0), q_arca_espada_: g => arca(g, 'espada', 1), q_arca_aureola: g => arca(g, 'aureola', 0), q_arca_aureola_: g => arca(g, 'aureola', 1),
  q_rosal: g => { for (let i = 0; i < 4; i++) g.at(-3.9 + i * 2.6, 0, .12 * (i & 1), 0, 0, 0, () => seto(g, 2.7, 2.1, .9, 31 + i * 5, 8, 0, 1)); for (let i = 0; i < 9; i++) { const x = -4.6 + i * 1.15; g.mat('#2e2018', 0, .9, 0, 26).tube([[x, 0, .5], [x + .5 * Math.sin(i), .8, .62], [x + .3, 1.6, .5], [x + .9, 2.2, .3]], [.075, .06, .045, .015], { seg: 6, sub: 3 }); } },
  q_rosal_: g => { for (const s of [1, -1]) g.at(s * 4.6, 0, 0, 0, 0, 0, () => seto(g, 2.0, 1.7, .9, 31 + s, 4, 0, 1)); for (let i = 0; i < 6; i++) { const x = -2.6 + i * 1.05; g.mat('#2e2018', 0, .9, 0, 26).tube([[x, .03, .5 * Math.sin(i * 2)], [x + .5, .10, .1], [x + 1.0, .03, .4 * Math.cos(i)]], [.05, .045, .01], { seg: 5, sub: 2 }); } },
  // el tramo que falta: dos arranques de escalera y, en medio, un escalón de piedra que no se puede subir
  q_tramo: g => { for (const s of [1, -1]) pon(g, 'es_tramo', s * 3.9, 0, .2, 1, .06 * s); g.encaja('es_muro', 0, .62, -.75, 5.2, 1.9, .9); pon(g, 'es_roto', -1.3, .30, .75, .95, .3, -.5, .2); pon(g, 'es_roto', 1.4, .28, .85, .85, 2.6, -.7, -.1); for (let i = 0; i < 5; i++) pon(g, 'es_peldano', -1.9 + i * .95, .12 + .1 * (i & 1), 1.5 + .4 * Math.sin(i * 2), .9, i * 1.3, .1 * i); },
  // el coloso, tumbado de espaldas sobre el hueco, con el tramo que cargaba encima
  q_tramo_: g => { for (const s of [1, -1]) pon(g, 'es_tramo', s * 4.1, 0, .2, 1, .06 * s); g.at(0, .20, 2.1, -H, 0, 0, [1.35, 1.35, .42], () => CUERPO.coloso(g)); pon(g, 'es_peldano', -1.9, .10, 1.4, .9, .4); pon(g, 'es_peldano', 2.0, .10, -.9, .9, 1.4); },
};
export const CLAUSTRO_DECO = { DECO, mobs: M => { CUERPO = M; }, EMI: {}, PIE: { tramo: 1.6, tramor: 1.3, muroe: 1.5, columnae: .7, tambores: 1.1, capitel: .8, peldanos: .8, c_escalera: 2.4, v_tramo: 1, setoalto: 1.5, setobajo: 1.2, rosal: .6, pergola: 1.1, q_arca_ala: 1.4, q_arca_espada: 1.4, q_arca_aureola: 1.4, q_rosal: 0, q_rosal_: 0, q_tramo: 0, q_tramo_: 0 },
  bajo: ['peldanos', 'tambores', 'capitel', 'setobajo', 'rosal'], alto: ['muroe', 'columnae', 'tramo', 'tramor', 'setoalto', 'pergola'], grande: ['muroe', 'tramo', 'setoalto'] };
