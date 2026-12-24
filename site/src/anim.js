// Animación por clips capturados: muestreo, mezcla y secuencias de ataque con preparación, golpe y recuperación.
export const AN = { clips: {}, bones: [], par: [-1, 0, 1, 1, 3, 4, 1, 6, 7, 0, 9, 10, 0, 12, 13] }; export const NF = 69;
let D; export async function loadAnims(url) { const b = await (await fetch(url)).arrayBuffer(), n = new DataView(b).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, n))); D = new Int16Array(b, 4 + n); AN.clips = h.clips; AN.bones = h.bones; }
export const clipLen = k => (AN.clips[k][1] - 1) / 30;
// fotograma interpolado de un clip en segundos
export function sample(k, t, out, loop) {
  const c = AN.clips[k], n = c[1]; let f = t * 30; if (loop) { f %= n - 1; if (f < 0) f += n - 1; } else f = Math.max(0, Math.min(n - 1.001, f)); const i = f | 0, u = f - i, a = (c[0] + i) * NF, b = a + NF;
  for (let q = 0; q < 60; q += 4) { let x = 0; for (let j = 0; j < 4; j++) x += D[a + q + j] * D[b + q + j]; const s = x < 0 ? -u : u; for (let j = 0; j < 4; j++) out[q + j] = (D[a + q + j] * (1 - u) + D[b + q + j] * s) / 32767; } for (let q = 60; q < NF; q++) out[q] = (D[a + q] * (1 - u) + D[b + q] * u) / 8192; return out;
}
export function mixPose(a, b, w, out, from = 0, to = 15, root = 1) { // out = a·(1-w) + b·w en huesos [from,to)
  for (let q = from * 4; q < to * 4; q += 4) { let d = 0; for (let j = 0; j < 4; j++) d += a[q + j] * b[q + j]; const s = d < 0 ? -w : w; let l = 0; for (let j = 0; j < 4; j++) { const v = a[q + j] * (1 - w) + b[q + j] * s; out[q + j] = v; l += v * v; } l = 1 / Math.sqrt(l || 1); for (let j = 0; j < 4; j++) out[q + j] *= l; } if (root) for (let q = 60; q < 63; q++) out[q] = a[q] * (1 - w) + b[q] * w; if (to > 1) for (let q = 63; q < NF; q++) out[q] = a[q] * (1 - w) + b[q] * w; return out;
}
// Secuencias: c clip, s inicio, h impacto, e final (segundos del clip; s > e = hacia atrás), up solo tronco si te mueves, fl arma invertida, one mano izquierda libre
const Q = (c, s, h, e, o = {}) => ({ c, s, h, e, ...o });
export const MOVES = {
  anchor: { cone: [Q('sw2', .1, .56, 1.2), Q('sw2', 1.02, .5, .16)], slam: [Q('sl2', .08, .76, 1.45)], leap: [Q('sl2', .1, .76, 1.5)], cast: [Q('sl2', .1, .72, 1.4)], throw: [Q('sw2', .1, .56, 1.2, { up: 1 })], cry: [Q('cheer', .1, .8, 1.5, { up: 1, one: 1 })], burst: [Q('sl2', .1, .76, 1.4)], plant: [Q('sl2', .1, .76, 1.5)], flick: [Q('sw2', .36, .58, .8), Q('sw2', .95, .52, .3), Q('sl2', .55, .74, .9)] },
  blade: { cone: [Q('saA', 0, .24, .4), Q('saB', .02, .24, .5), Q('saC', .3, .66, 1.45)], slam: [Q('jump', .95, 1.27, 1.95, { one: 1 })], leap: [Q('jump', .5, 1.3, 2.1, { one: 1 })], cast: [Q('comb', 0, .5, .8, { up: 1, one: 1 })], throw: [Q('comb', 0, .5, .8, { up: 1, one: 1 })], cry: [Q('cheer', .1, .8, 1.5, { up: 1, one: 1 })], burst: [Q('burst', .1, 1.75, 2.5, { one: 1 })], plant: [Q('jump', .95, 1.27, 1.95, { one: 1 })], flick: [Q('saA', .1, .23, .4), Q('saB', .08, .24, .45), Q('comb', .62, .95, 1.2, { one: 1 })] },
};
const pole = { ...MOVES.anchor, throw: [Q('throw', 0, .56, 1.25, { up: 1, fl: 1, one: 1, hide: .1 })] }; MOVES.harpoon = pole;
MOVES.lantern = { ...MOVES.anchor, cast: [Q('fish', .3, 1.42, 2.0, { up: 1 })], throw: [Q('fish', .3, 1.42, 2.0, { up: 1 })], burst: [Q('burst', .1, 1.75, 2.5, { one: 1 })], cry: [Q('cheer', .1, .8, 1.5, { up: 1, one: 1 })] };
export const KIND = { cone: 'cone', slam: 'slam', leap: 'leap', proj: 'throw', rain: 'throw', mine: 'plant', turret: 'plant', chain: 'cast', orb: 'cast', pool: 'cast', nova: 'burst', summon: 'cry', cry: 'cry', flicker: 'flick' };
export const LOCO = { anchor: { i: ['sw2', 0], r: 'runP', st: 2.55 }, harpoon: { i: ['idP', 1], r: 'runP', st: 2.55 }, lantern: { i: ['idP', 1], r: 'runP', st: 2.55 }, blade: { i: ['idS', 1], r: 'run', st: 3.16 }, fist: { i: ['idS', 1], r: 'run', st: 3.16 } };
// tiempo de la acción (0..1, impacto en at) -> segundos del clip: carga lenta, golpe rápido, frenada
export function warp(m, u, at) { if (u < at) { const v = u / at, k = v < .62 ? .5 * Math.sin(v / .62 * 1.5708) : .5 + .5 * Math.pow((v - .62) / .38, 1.6); return m.s + (m.h - m.s) * k; } const v = (u - at) / (1 - at), k = 1 - Math.pow(1 - v, 2.1); return m.h + (m.e - m.h) * k; }
