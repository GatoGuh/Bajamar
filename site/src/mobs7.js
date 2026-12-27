// Los Pararrayos: Sacristán de Cobre. Hábito de hule negro con esclavina de escamas de cobre, yelmo de campana y la vara con la que llama al rayo.
import { hex, mix, noise } from './geo.js';
import './piezas.js';
const PI = Math.PI, H = PI / 2, TAU = PI * 2, LEA = 1, CLO = 2, SCA = 4, FE = 31;
const sh = (c, k) => (typeof c === 'string' ? hex(c) : c).map(v => v * k);
export function sacristan(MODEL, SKEL, { M, cinta, jiron, puno, falda, sst }) {
  const HULE = '#20242b', VER = '#4a8a74', BRU = '#8a5634';
  // esclavina: hileras de láminas de cobre que se montan, desde el cuello hasta medio brazo
  const esclavina = (g, P) => { for (const f of [1, 0]) g.mat(VER, .5, .5, 0, SCA).grid(44, 12, (u, v) => { const a = u * TAU, t = .985 - v * .20, e = Math.pow(Math.abs(Math.cos(a)), 3), l = (v * 4) % 1, p = P(a, t, .030 + .035 * v + .016 * l + e * (.030 + .055 * v) - (f ? 0 : .010)); return [p[0], p[1] - .02 * e * v - .012 * (((Math.round(u * 22) & 1) ? 1 : 0)) * l, p[2]]; }, { close: 1, flip: f ^ 1, cf: (x, y, z, u, v, q) => { const l = (v * 4) % 1, n = noise(x * 13, y * 13, z * 13); return sh(mix(q, hex(BRU), .75 * sst(.55, .8, n + .25 * l)), (f ? 1 : .35) * (.45 + .75 * l) * (.8 + .4 * noise(x * 40, y * 20, z * 40))); } }); };
  M('sacristan', { lig: 1, body: 'rompe', thin: .94, tapa: 1, piel: '#4a4440', labio: '#4a4440', tela: HULE, pliegue: .004, ojo: '#222', ceja: '#222', cejaG: 0, pant: '#15171b', boot: '#17130f', shin: '#1c1916', nail: '#2a2422', man: s => s < 0 ? 'agarre' : 'garra',
    head: g => { g.pieza('te_yelmo'); g.mat('#ffd890', 0, .1, 1.5, 13); for (const s of [1, -1]) g.ball(s * .046, .105, .118, .017, .0042, .004, { seg: 6 }); },
    arm: (g, s, l) => { cinta(g, (a, t, off) => [Math.cos(a) * (.066 + off), -l * .72, Math.sin(a) * (.062 + off)], .5, .0, BRU, FE, .012); },
    hand: (g, s) => { puno(g, HULE, .056, .096, VER); if (s < 0) g.at(0, -.09, .015, H, 0, 0, () => g.at(0, -.10, 0, 0, H, 0, () => g.pieza('te_vara', { s: .95 }))); },
    body2: (g, P) => { falda(g, P, HULE, { y: .05, fl: .70, b: '#3f7564' }); jiron(g, P, '#2b3038', .20, .62, .040, { l: .30, fl: .09, s: 4 }); cinta(g, P, .44, .050, BRU, FE, .014); cinta(g, P, .40, .048, '#3a2a20', LEA, .012); esclavina(g, P);
      // trozo de cable enrollado al cinto
      const p = P(H + .9, .36, .085); for (let i = 0; i < 3; i++) g.mat('#a0683c', .6, .4, 0, FE).tube(Array.from({ length: 11 }, (_, k) => { const a = k / 10 * TAU, r = .072 + .010 * i; return [p[0] + Math.cos(a) * r, p[1] - .05 + Math.sin(a) * r * 1.25, p[2] + .012 * i]; }), .010, { seg: 4, sub: 1, cap: 0 }); } });
  SKEL.sacristan = { ...SKEL.arponero, k: 1.07, idle: ['idL'], walk: ['zw3', 1.656], run: ['walk', 1.757], atk: [['throw', .05, .58, 1.25]] };
}
