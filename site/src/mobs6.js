// Acto III de la 1.0: Esquilador y Carnero de Nube.
import { hex, mix, noise } from './geo.js';
import './piezas.js';
const PI = Math.PI, H = PI / 2, TAU = PI * 2, LEA = 1, CLO = 2, HAI = 12, SMO = 13;
const sh = (c, k) => (typeof c === 'string' ? hex(c) : c).map(v => v * k);
export function mobs6(MODEL, SKEL, { M, cuello, cinta, jiron, puno, sst }) {
  // ---- Esquilador: forzudo de brazos desnudos con mandil de cuero, calavera de carnero por máscara y cuello de vellón. Las tijeras se dibujan aparte (acto3.js) porque se abren y se cierran
  M('esquilador', { lig: 1, body: 'rompe', thin: 1.2, tapa: 1, piel: '#a08470', labio: '#5a3a34', tela: null, ojo: '#c8c8b8', ceja: '#1a1512', cejaG: 1.2, vieja: 1, ojera: 1, pant: '#4a4238', boot: '#1c1713', shin: '#2e241c', man: s => 'agarre', pinta: (c, x, v, z) => sh(mix(c, hex('#6a5a50'), .45 * sst(.5, .7, noise(x * 18, v * 5, z * 18))), .68 + .45 * noise(x * 60, v * 20, z * 60)),
    head: g => { g.at(0, .055, .035, .12, 0, 0, 1.02, () => g.pieza('crn_craneo')); g.mat('#0a0706', 0, 1, 0, SMO); for (const s of [1, -1]) g.ball(s * .064, .082, .118, .020, .017, .012, { seg: 7 }); g.mat('#bfe4ff', 0, .1, 1.5); for (const s of [1, -1]) g.ball(s * .066, .082, .131, .0062, .0055, .004, { seg: 6 }); cuello(g, '#3a2e26', 3, .7); for (let i = 0; i < 9; i++) { const a = H + .55 + i * .64; g.at(Math.cos(a) * .155, -.115 + .03 * Math.max(0, -Math.sin(a)), -.02 + Math.sin(a) * .115, 0, i * 2, 0, () => g.pieza('vellon3', { s: .30, c: sh('#f4f4f0', .42) })); } },
    arm: (g, s, l) => { cinta(g, (a, t, off) => [Math.cos(a) * (.070 + off), -l * .58, Math.sin(a) * (.066 + off)], .5, .0, '#3a2a1e', LEA, .013); },
    hand: (g, s) => { puno(g, '#4a3626', .052, .07, '#2a1d14'); },
    body2: (g, P) => { jiron(g, P, '#7a6c58', .28, .50, .014, { l: .06, fl: .015, s: 3 }); for (const f of [1, 0]) g.mat('#4e3424', 0, .6, 0, LEA).grid(16, 18, (u, v) => { const a = H + (u - .5) * (1.35 + .75 * v), t = .86 - v * .70, p = P(a, Math.max(.05, t), .034 + .02 * v + .006 * Math.sin(u * 9)); return [p[0] * (1 + .12 * v), p[1] - .30 * v * v, p[2] + (f ? 0 : -.006)]; }, { flip: f ^ 1 ? 0 : 1, cf: (x, y, z, u, v, q) => { const n = noise(x * 16, y * 16, z * 16), k = (f ? 1 : .4) * (.5 + .6 * n) * (u < .06 || u > .94 || v < .04 || v > .96 ? .5 : 1); return mix(sh(q, k), sh('#d8d8d4', k), .55 * sst(.6, .78, noise(x * 9 + 3, y * 7, z * 9))); } });
      cinta(g, P, .40, .046, '#241811', LEA, .013); g.mat('#8a7f74', .75, .4, 0, 31).tube(Array.from({ length: 9 }, (_, i) => { const a = i / 8 * TAU, p = P(H, .40, .062); return [p[0] + Math.cos(a) * .036, p[1] + Math.sin(a) * .03, p[2]]; }), .007, { seg: 5, sub: 1, cap: 0 }); for (const s of [1, -1]) g.mat('#3a281c', 0, .65, 0, LEA).grid(3, 12, (u, v) => { const a = H + s * (.36 + .55 * Math.sin(v * PI) + v * (PI - .72)), t = .84 + .13 * Math.sin(v * PI), p = P(a, t, .028); return [p[0] + (u - .5) * .035, p[1], p[2]]; }, { flip: s > 0 ? 0 : 1 }); } });
  SKEL.esquilador = { ...SKEL.arponero, k: 1.13, idle: ['idP'], walk: ['runP', 2.55], run: ['runP', 2.55], atk: [['fish', 1.18, 1.50, 2.05]] };
  // ---- Carnero de Nube: el cuerpo se hincha antes de embestir (id 12.3), la cabeza baja (7) y las patas van en diagonal (1 y 2)
  MODEL.carnero = g => {
    const k = 1.12, W = sh('#f4f8ff', .46); g.at(0, 0, 0, 0, 0, 0, k, () => {
      g.limb(12.3, 0, .74 * k, 0, () => { g.pieza('crn_cuerpo', { c: W }); });
      for (const [x, z, id] of [[.17, .40, 1], [-.17, .40, 2], [.17, -.46, 2], [-.17, -.46, 1]]) g.limb(id, x * k, .62 * k, z * k, () => g.at(x, .625, z, 0, 0, 0, () => g.pieza('crn_pata')));
      g.limb(7, 0, 1.12 * k, .62 * k, () => { g.at(0, 1.13, .80, .42, 0, 0, 1.18, () => { g.pieza('crn_cabeza'); g.mat('#bfe4ff', 0, .1, 1.5); for (const s of [1, -1]) g.ball(s * .098, .026, .092, .013, .012, .014, { seg: 6 }); }); g.at(0, 1.33, .66, .2, 1, 0, () => g.pieza('vellon3', { s: .42, c: W })); });
    });
  };
}
