// El Osario de Gigantes por dentro: los huesos del gigante a medio montar (tools/escultor/gigante.py), el derrumbe que cierra el paso y composiciones con sus piezas.
import './piezas.js';
import './deco7.js';
import { CIERRE, PIEDRA } from './relieve.js';
import { SCENES } from './deco.js';
const PI = Math.PI, H = PI / 2, R = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
const pon = (g, k, x, y, z, s = 1, ry = 0, rx = 0, rz = 0) => g.at(x, y, z, rx, ry, rz, () => g.pieza(k, { s }));
const roca = (g, x, y, z, w, h, d, i) => g.at(x, y, z, .25 * (R(i, 5) - .5), i * 2.4, .3 * (R(i, 6) - .5), () => g.encaja('canto' + (1 + i % 4), 0, 0, 0, w, h, d, { pal: PIEDRA.costillar, mu: .3 }));
const derrumbe = (g, X, sd = 0) => X.forEach(([x, z, h], i) => { roca(g, x, h * .36, z, 1.5 + .5 * R(i, sd), h, 1.35 + .4 * R(i, sd + 1), i + sd); for (let j = 0; j < 2; j++) roca(g, x + (R(i, j + 9) - .5) * 1.7, .12, z + .7 + .5 * R(i, j + 12), .45 + .3 * R(i, j), .34, .45, i * 3 + j); });
const DECO = {
  // mano enorme que asoma del suelo, abierta hacia arriba
  mano_g: g => { g.at(0, 1.35, -.1, PI - .22, .5, .16, () => g.pieza('gi_ante', { s: .92 })); derrumbe(g, [[-.5, .1, .55], [.55, -.1, .7], [.1, .5, .4]], 3); },
  // dos húmeros de pie, clavados como columnas, y uno caído
  humeros: g => { pon(g, 'gi_humero', -.75, 2.35, -.2, 1.15, .4, .06, .05); pon(g, 'gi_humero', .72, 1.95, -.35, 1.0, 2.2, -.10, -.14); g.at(1.3, .22, .75, H, .3, H + .55, () => g.pieza('gi_humero', { s: .8 })); derrumbe(g, [[-.7, .15, .5], [.75, 0, .6]], 7); },
  c_torso: g => { g.at(0, -1.25, .1, -.30, .5, .10, () => g.pieza('gi_torso', { s: 1.02 })); derrumbe(g, [[-1.2, .7, .6], [1.25, .6, .8], [.2, 1.3, .45], [-.9, -.9, .7]], 11); },
  v_mandi: g => { g.at(-.2, .16, -.1, -.1, .7, .08, () => g.pieza('gi_mandi', { s: .95 })); },
  v_craneo: g => g.at(0, -.18, 0, -.35, .6, .42, () => g.pieza('gi_craneo', { s: .95 })),
  // ---- misión: el gigante se dibuja aparte (osario.js); aquí, el montón de piedra del que sale
  q_gigante: g => derrumbe(g, [[-2.2, .1, .9], [2.25, .2, .8], [-1.2, 1.1, .55], [1.3, 1.15, .6], [.1, 1.45, .42], [-2.0, -1.0, 1.3], [2.0, -1.1, 1.2]], 21),
  q_huesob: g => { g.at(-.85, .24, 0, 0, .15, H, () => g.pieza('gi_humero', { s: .78 })); derrumbe(g, [[-.9, -.6, .3]], 5); }, q_huesob_: g => derrumbe(g, [[-.9, -.6, .3]], 5),
  q_huesom: g => { g.at(0, .05, 0, -.08, .4, 0, () => g.pieza('gi_mandi', { s: .98 })); }, q_huesom_: g => derrumbe(g, [[.3, -.2, .22]], 6),
  q_derrumbe: g => { derrumbe(g, [[-4.6, 0, 1.9], [-3.1, .1, 2.3], [-1.6, -.1, 2.0], [-.1, .1, 2.5], [1.4, -.1, 2.1], [2.9, .1, 2.4], [4.5, 0, 1.9]], 31); g.at(-1.2, 1.5, .5, .5, .3, H + .35, () => g.pieza('gi_humero', { s: 1.05 })); g.at(2.5, 1.2, .75, -.2, .9, -.5, () => g.pieza('gi_mandi', { s: 1.0 })); },
  q_derrumbe_: g => derrumbe(g, [[-4.9, .1, 2.0], [-3.9, .6, 1.0], [3.9, .5, 1.1], [4.9, 0, 2.0]], 31),
};
CIERRE.costillar.n = ['muro_h', 'costillas', 'humeros', 'risco1', 'muro_h', 'mano_g', 'risco2']; CIERRE.costillar.x = ['c_craneo', 'c_torso', 'c_costillar']; CIERRE.costillar.v.unshift('v_mandi', 'v_craneo');
SCENES.costillar.push([['humeros', -1.9, -1.6, 1, .2], ['mano_g', 1.5, -1.5, 1, -.3], ['bones', 0, -.2, 1, 1]]);
export const OSARIO_DECO = { DECO, PIE: { mano_g: 1.0, humeros: 1.3, c_torso: 1.9, q_gigante: 2.4, q_huesob: .9, q_huesom: .7, q_derrumbe: 0, q_derrumbe_: 0, v_craneo: .7, v_mandi: .6 }, alto: ['humeros', 'mano_g'], grande: ['humeros'] };
