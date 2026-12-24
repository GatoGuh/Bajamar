// Esculpe las piezas de hierro, hueso y cuero de la interfaz con el mismo constructor y materiales del juego. Lo lanza consola.py.
import * as T from './lib/three.module.js';
import { G, noise, hex, mix } from './src/geo.js';
import { paint, U } from './src/mat.js';
const S = .015, PI = Math.PI, TAU = PI * 2, CLO = 2, BON = 5, ENG = 8, RUS = 11, SMO = 13;
const R = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); }, sh = (c, k) => c.map(v => v * k), sst = (a, b, v) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
const gast = (X, Y, Z, u, v, q) => { const n = .6 * noise(X * 9, Y * 9, Z * 9) + .4 * noise(X * 26, Y * 26, Z * 26), o = noise(X * 3.1 + 5, Y * 3.1, Z * 3); return mix(sh(q, .80 + .55 * n), hex('#7a3d1c'), .42 * sst(.60, .78, o)); };
const aro = (g, x, y, z, r, t, c, m = .85, ro = .42, id = RUS, k = () => 1, n = 72) => g.mat(c, m, ro, 0, id).grid(n, 10, (u, v) => { const a = u * TAU, b = v * TAU, w = t * k(a); return [(x + Math.cos(a) * (r + Math.cos(b) * w)) * S, (y + Math.sin(a) * (r + Math.cos(b) * w)) * S, (z + Math.sin(b) * w) * S]; }, { close: 1, flip: 0, cf: id === RUS ? gast : undefined });
const tubo = (g, P, r, o = {}) => g.tube(P.map(p => p.map(v => v * S)), Array.isArray(r) ? r.map(v => v * S) : typeof r === 'function' ? t => r(t) * S : r * S, { seg: 9, sub: 8, cf: gast, ...o });
const bola = (g, x, y, z, a, b = a, c = a, o = {}) => g.ball(x * S, y * S, z * S, a * S, b * S, c * S, { seg: 10, ...o });
const HU = (X, Y, Z, u, v, q) => { const n = noise(X * 11, Y * 11, Z * 11), g = noise(X * 34, Y * 34, Z * 34); return mix(sh(q, .5 + .6 * n), hex('#3a2614'), .7 * sst(.5, .75, g)); };
// dedo: sale de detrás del aro, pasa por encima y se clava en el cristal
function dedo(g, C, r, f, th, w, hueso, sd, giro = 0) {
  const pt = (R0, z, a) => [C[0] + Math.cos(a) * R0, C[1] + Math.sin(a) * R0, z], gl = (q, h, a) => pt(Math.sin(q) * (r + h), Math.cos(q) * (r + h) * .55 + 3, a);
  const P = [pt(r + 11, -2, f), pt(r + 7.5, 8, f + giro * .2), gl(1.08, 4, f + giro * .5), gl(th, 3.2, f + giro)], J = [[0, 1], [1, 2], [2, 3]];
  J.forEach(([a, b], i) => { const A = P[a], B = P[b], k = w * (1 - i * .13), M = A.map((v, n) => (v + B[n]) / 2 + (n === 2 ? 1.2 : 0)), D = B.map((v, n) => v - A[n]);
    if (hueso) { g.mat('#e0cfa4', 0, .5, 0, BON); tubo(g, [A, M, B], q => k * (1.18 - .42 * Math.sin(q * PI)), { cf: HU, seg: 12 }); if (i < 2) { bola(g, ...B, k * 1.16, k * 1.16, k * 1.2, { cf: HU, seg: 14 }); } }
    else { for (let j = 0; j < 3; j++) { const u = (j + .5) / 3, Q = A.map((v, n) => v + D[n] * u + (n === 2 ? 1.2 * Math.sin(u * PI) : 0)); g.mat(j & 1 ? '#8c8782' : '#7b7671', .9, .34, 0, RUS); tubo(g, [Q.map((v, n) => v - D[n] * .2), Q.map((v, n) => v + D[n] * .2)], [k * 1.22, k * 1.42], { seg: 14, sub: 2 }); } if (i < 2) { g.mat('#a59e97', .9, .3, 0, SMO); bola(g, ...B, k * 1.3, k * 1.3, k * 1.3, { seg: 14 }); g.mat('#c79d50', .95, .28, 0, SMO); bola(g, B[0], B[1], B[2] + k * 1.15, k * .42, k * .42, k * .3, { seg: 8 }); } } });
  const B = P[3], E = gl(th - .30, 1.4, f + giro * 1.15); g.mat(hueso ? '#8d7a50' : '#a19b95', hueso ? 0 : .9, .32, 0, hueso ? BON : RUS); tubo(g, [B, B.map((v, n) => (v + E[n]) / 2 + (n === 2 ? 1 : 0)), E], [w * .95, w * .7, .25], { cf: hueso ? HU : gast });
}
function mano(g, C, r, s, hueso) {
  const base = s > 0 ? -PI * .16 : -PI * .84; [-.50, -.17, .16, .49].forEach((d, i) => dedo(g, C, r, base - s * d, [.80, .62, .64, .84][i], [2.3, 2.6, 2.5, 2.2][i], hueso, i, s * d * .25)); dedo(g, C, r, base - s * 1.22, .84, 2.6, hueso, 7, s * .16);
  const px = C[0] + Math.cos(base - s * .2) * (r + 13), py = C[1] + Math.sin(base - s * .2) * (r + 13);
  if (hueso) { g.mat('#5c1f1a', 0, .95, 0, CLO); for (let i = 0; i < 8; i++) { const x = px + (i - 3.5) * 4.2; tubo(g, [[x, py + 2 + 4 * R(i, 3), -8], [x + 1, py - 14, -5], [x + 2 * Math.sin(i), py - 34, -6]], [1.6, 4.2, 5], { cf: (X, Y, Z, u, v, q) => sh(q, .4 + 1.2 * noise(X * 14, Y * 4, Z * 14)) }); } }
  else { g.mat('#1d2430', 0, .95, 0, CLO); for (let i = 0; i < 8; i++) { const x = px + (i - 3.5) * 4.2; tubo(g, [[x, py + 2 + 4 * R(i, 3), -8], [x + 1, py - 14, -5], [x + 2 * Math.sin(i), py - 34, -6]], [1.6, 4.2, 5], { cf: (X, Y, Z, u, v, q) => sh(q, .5 + 1.2 * noise(X * 14, Y * 4, Z * 14)) }); } }
}
const cadena = (g, A, B, sag, n, w = 1) => { for (let i = 0; i < n; i++) { const t = (i + .5) / n, x = A[0] + (B[0] - A[0]) * t, y = A[1] + (B[1] - A[1]) * t - sag * 4 * t * (1 - t), dx = B[0] - A[0], dy = B[1] - A[1] - sag * 4 * (1 - 2 * t), an = Math.atan2(dy, dx); g.mat('#8a827c', .9, .4, 0, RUS).at(x * S, y * S, (4 + (i & 1)) * S, 0, 0, an, q => q.at(0, 0, 0, i & 1 ? 1.25 : 0, 0, 0, k => k.grid(16, 6, (u, v) => { const a = u * TAU, b = v * TAU; return [Math.cos(a) * (2.7 * w + Math.cos(b) * .75 * w) * S, Math.sin(a) * (1.7 * w + Math.cos(b) * .75 * w) * S, Math.sin(b) * .75 * w * S]; }, { close: 1, flip: 0, cf: gast }))); } };
const bisel = (g, x, y, r, s) => {
  aro(g, x, y, -2, r + 3.6, 4.4, '#7d7672', .85, .46, RUS, a => 1 + .10 * noise(Math.cos(a) * 3, 1, Math.sin(a) * 3)); aro(g, x, y, 2.6, r + .9, 1.0, '#c79d50', .95, .28, SMO); aro(g, x, y, 1.4, r + 6.9, .9, '#9a7a42', .95, .36, SMO);
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + .1; g.mat(i % 4 ? '#938b85' : '#c79d50', .9, .35, 0, i % 4 ? RUS : SMO); bola(g, x + Math.cos(a) * (r + 3.9), y + Math.sin(a) * (r + 3.9), 2.6, i % 4 ? 1.1 : 1.9, i % 4 ? 1.1 : 1.9, 1.2, { seg: 8 }); }
  // corona de púas por arriba
  for (let i = 0; i < 7; i++) { const a = PI / 2 + (i - 3) * .23, h = 5.4 + 6.5 * Math.pow(Math.cos((i - 3) * .42), 2); g.mat('#7d7672', .85, .42, 0, RUS); tubo(g, [[x + Math.cos(a) * (r + 5), y + Math.sin(a) * (r + 5), -3], [x + Math.cos(a) * (r + 5 + h * .55), y + Math.sin(a) * (r + 5 + h * .55), -2.4], [x + Math.cos(a + (i - 3) * .03) * (r + 5 + h), y + Math.sin(a + (i - 3) * .03) * (r + 5 + h), -3]], [2.3, 1.5, .15]); }
};
export function piezas(R0) {
  const mt = paint({}), out = {}; U.rim.value.set('#1a1512'); U.lk.value = 0;
  const foto = (f, w, h, k, cam) => { const g = new G(1); f(g); const m = new T.Mesh(g.build(), mt), sc = new T.Scene(); sc.add(m, new T.HemisphereLight('#d9dde6', '#4a3020', 1.7)); const L = (c, i, x, y, z) => { const l = new T.DirectionalLight(c, i); l.position.set(x, y, z); sc.add(l); return l; }; const s = L('#ffe2b4', 3.4, -4, 7, 5.5); s.castShadow = true; s.shadow.mapSize.set(2048, 2048); const q = s.shadow.camera; q.left = -3.2; q.right = 3.2; q.top = 2.4; q.bottom = -2.4; q.near = .1; q.far = 24; s.shadow.bias = -.002; m.castShadow = m.receiveShadow = true; L('#9db2d6', 1.2, 6, 2, 3); L('#ff7a3a', .8, 0, -6, 4);
    const W = w * k, H = h * k, C = new T.OrthographicCamera(cam[0] * S, cam[1] * S, cam[3] * S, cam[2] * S, .01, 40); C.position.set(0, 0, 12); const rt = new T.WebGLRenderTarget(W * 2, H * 2, { type: T.HalfFloatType, samples: 4 }); R0.shadowMap.autoUpdate = true; R0.setClearColor(0, 0); R0.setRenderTarget(rt); R0.clear(); R0.render(sc, C); const px = new Uint16Array(W * H * 16); R0.readRenderTargetPixels(rt, 0, 0, W * 2, H * 2, px); R0.setRenderTarget(null); const cv = document.createElement('canvas'); cv.width = W * 2; cv.height = H * 2; const x = cv.getContext('2d'), im = x.createImageData(W * 2, H * 2), hf = T.DataUtils.fromHalfFloat, ac = v => { v *= .8; return Math.pow(Math.max(0, Math.min(1, (v * (2.51 * v + .03)) / (v * (2.43 * v + .59) + .14))), .4545) * 255; };
    for (let j = 0; j < H * 2; j++) for (let i = 0; i < W * 2; i++) { const a = ((H * 2 - 1 - j) * W * 2 + i) * 4, b = (j * W * 2 + i) * 4, al = hf(px[a + 3]); for (let n = 0; n < 3; n++) im.data[b + n] = ac(hf(px[a + n]) / Math.max(al, .001)); im.data[b + 3] = al * 255; } x.putImageData(im, 0, 0); return cv.toDataURL(); };
  // consola: la balanza del acreedor. Dos ampollas de cristal agarradas por una mano de hueso y un guantelete, colgadas de la misma cruz
  const r = 35, cy = 45, cx = 123;
  out.cons = foto(g => {
    for (const s of [-1, 1]) { bisel(g, s * cx, cy, r, s); mano(g, [s * cx, cy], r, s, s < 0);
      // brazo de la balanza
      g.mat('#7d7672', .85, .42, 0, RUS); tubo(g, [[0, 55, -4], [s * 26, 59, -4], [s * 54, 55, -5], [s * 82, 57, -6]], t => 4.2 - 1.6 * t + 1.1 * Math.sin(t * PI * 3) ** 2, { seg: 12, sub: 10 });
      g.mat('#c79d50', .95, .3, 0, SMO); for (const t of [22, 40, 58, 72]) g.at(s * t * S, (t < 30 ? 58.6 : t < 50 ? 57 : 55.4) * S, -4 * S, 0, 0, PI / 2, q => q.tube([[0, -1.1 * S, 0], [0, 1.1 * S, 0]], 4.5 * S, { seg: 14, sub: 1 }));
      // voluta
      g.mat('#7d7672', .85, .42, 0, RUS); tubo(g, Array.from({ length: 22 }, (_, i) => { const t = i / 21, a = -.4 + t * 7.6, d = 11 * (1 - t * .86); return [s * (62 - Math.cos(a) * d), 43 + Math.sin(a) * d, -4]; }), t => 2.3 * (1 - t * .55), { sub: 2 }); tubo(g, [[s * 52, 38, -4], [s * 40, 27, -4], [s * 22, 17, -4]], [2.3, 1.9, 1.4]);
      cadena(g, [s * 14, 54], [s * 84, 27], 7, 20, .9);
      // etiqueta de deuda con su lacre
      g.mat('#cdb88a', 0, .85, 0, CLO).grid(6, 8, (u, v) => { const X = (u - .5) * 13, Y = -v * 19; return [(s * 50 + X * Math.cos(.18 * s) - Y * Math.sin(.12 * s)) * S, (27 + Y + X * .14 * s + (v > .95 ? 1.4 * Math.sin(u * 17) : 0)) * S, (7 + 1.6 * Math.sin(v * 4 + u * 2)) * S]; }, { flip: 1, cf: (X, Y, Z, u, v, q) => v > .32 && v < .86 && u > .16 && u < .84 && ((v * 8.5) % 1) < .32 ? sh(q, .42) : sh(q, .65 + .5 * noise(u * 5, v * 5, 1)) }); g.mat('#a31f15', 0, .3, .02, SMO); bola(g, s * 50.5, 25.5, 9.5, 3.4, 3.2, 1.2);
    }
    // riel de experiencia
    g.mat('#6b6561', .85, .5, 0, RUS); for (const y of [2.2, 11.4]) tubo(g, [[-76, y, -1], [0, y, 1], [76, y, -1]], 1.7, { sub: 14 }); for (const s of [1, -1]) { g.mat('#c79d50', .95, .3, 0, SMO); bola(g, s * 77, 6.8, 1, 3.6, 6.2, 3); g.mat('#7d7672', .85, .42, 0, RUS); tubo(g, [[s * 78, 7, 0], [s * 92, 7, -3]], [3, 1.4]); }
    // fiel de la balanza: hoja que apunta arriba y peana del sello
    g.mat('#a29c97', .92, .3, 0, ENG).loft([{ y: 58 * S, x: 5.2 * S, z: 1.8 * S, p: 1.3 }, { y: 74 * S, x: 3.9 * S, z: 1.5 * S, p: 1.3 }, { y: 93 * S, x: .25 * S, z: .2 * S, p: 1.3 }], { seg: 12, sub: 3 }); g.mat('#c79d50', .95, .3, 0, SMO); tubo(g, [[-15, 59, 1], [-6, 62.5, 2], [6, 62.5, 2], [15, 59, 1]], [1.1, 2.4, 1.1]); aro(g, 0, 35, -1, 25.5, 3.4, '#7d7672', .85, .44, RUS, a => 1 + .12 * Math.cos(a * 12)); aro(g, 0, 35, 2.2, 23, .9, '#c79d50', .95, .28, SMO);
  }, 340, 104, 4, [-170, 170, -2, 102]);
  // aros sueltos: botones y minimapa
  const ring = (n, r1, pu) => foto(g => { aro(g, 0, 0, 0, r1, 5.2, '#7d7672', .85, .44, RUS, a => 1 + .12 * noise(Math.cos(a) * 3, 2, Math.sin(a) * 3)); aro(g, 0, 0, 3.4, r1 - 4.4, 1.0, '#c79d50', .95, .28, SMO); aro(g, 0, 0, 2.6, r1 + 3.6, .8, '#9a7a42', .95, .36, SMO); for (let i = 0; i < pu; i++) { const a = i / pu * TAU + PI / 2; g.mat('#938b85', .9, .36, 0, RUS); bola(g, Math.cos(a) * r1, Math.sin(a) * r1, 4.2, 1.5, 1.5, 1.2, { seg: 8 }); if (i % (pu / 4) === 0) { g.mat('#c79d50', .95, .3, 0, SMO); g.at(Math.cos(a) * r1 * S, Math.sin(a) * r1 * S, 3.6 * S, 0, 0, a - PI / 2, q => q.loft([{ y: -6 * S, x: .3 * S, z: 1.4 * S, p: 1.2 }, { y: 0, x: 3 * S, z: 2.2 * S, p: 1.2 }, { y: 7 * S, x: .3 * S, z: 1.2 * S, p: 1.2 }], { seg: 10, sub: 2 })); } } }, 2 * n, 2 * n, 2, [-n, n, -n, n]);
  out.ring = ring(60, 50, 16); out.mring = ring(100, 88, 32); return out;
}
