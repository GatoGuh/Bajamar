// Friso del HUD: pretil, penitentes velados y cadenas, con las esculturas del propio juego en hierro oscuro. Lo lanza friso.py. Medidas en px a 660x360
import * as T from './lib/three.module.js';
import { G, noise } from './src/geo.js';
import { paint, U } from './src/mat.js';
import { PZ } from './src/piezas.js';
const S = .015, TAU = Math.PI * 2, RUS = 11, SMO = 13, IR = '#5b5957';
const pz = (g, k, x, y, z, w, h, o = {}) => { const P = PZ[k], e = w / P.e[0], f = h ? h / P.e[1] : e, d = o.d ?? e; return g.at(x * S, y * S, z * S, 0, o.ry || 0, o.rz || 0, 1, q => q.at(-(P.a[0] + P.e[0] / 2) * e * S * (o.m ? -1 : 1), -P.a[1] * f * S, -(P.a[2] + P.e[2] / 2) * d * S, 0, 0, 0, 1, r => r.pieza(k, { s: [e * S * (o.m ? -1 : 1), f * S, d * S], pal: [IR, '#2e2c2c', '#454241'], id: RUS, mu: .3, m: .82, r: .46 }))); };
const tubo = (g, P, r, c = '#6d6a67') => g.mat(c, .88, .4, 0, RUS).tube(P.map(p => p.map(v => v * S)), Array.isArray(r) ? r.map(v => v * S) : r * S, { seg: 9, sub: 6 });
export function friso(R0, ANCHO, ALTO, ORB) {
  const mt = paint({}); U.rim.value.set('#1a1512'); U.lk.value = 0; const g = new G(1), W2 = ANCHO / 2;
  // pretil que corre por todo el pie, con un pináculo de trecho en trecho
  for (const s of [-1, 1]) for (let i = 0; i < 9; i++) { const x = s * (133 + i * 48); if (x * s > W2 + 40) break; pz(g, 'te_pretil', x, -7, 0, 48.4, 25); if (i) pz(g, 'remate', x - s * 24, 15, 2, 7.5, 15); }
  // paño central, más alto, donde se asienta el nivel
  pz(g, 'te_pretil', -24, -7, -3, 48.4, 25); pz(g, 'te_pretil', 24, -7, -3, 48.4, 25);
  for (const s of [-1, 1]) {
    // penitente velado que tiende la mano sobre el orbe
    pz(g, 'te_pilar', s * 43, -34, 2, 25, 52); pz(g, 'velada', s * 47, 14, 6, 44, 72, { m: s < 0, ry: s * .12 });
    // cuna del orbe: aro forjado con púas y dos garras
    const cx = s * ORB[0], cy = ORB[1], r = ORB[2]; g.mat('#6d6a67', .88, .4, 0, RUS).grid(84, 10, (u, v) => { const a = u * TAU, b = v * TAU, k = 3.1 * (1 + .16 * noise(Math.cos(a) * 3, 1, Math.sin(a) * 3)); return [(cx + Math.cos(a) * (r + 3 + Math.cos(b) * k)) * S, (cy + Math.sin(a) * (r + 3 + Math.cos(b) * k)) * S, Math.sin(b) * k * S]; }, { close: 1, flip: 0 });
    for (let i = 0; i < 13; i++) { const a = -1.9 + i * .32 + (s < 0 ? Math.PI : 0) * 0, A = s > 0 ? a : Math.PI - a, h = 5 + 6 * Math.cos((i - 6) * .22) ** 3; if (A > Math.PI * .5 - .5 && A < Math.PI * .5 + .5) continue; const p = d => [cx + Math.cos(A) * d, cy + Math.sin(A) * d, -2]; tubo(g, [p(r + 4), p(r + 5 + h * .5), p(r + 5 + h)], [2.1, 1.3, .15]); }
    for (const a of [-.62, -2.52]) { const p = (d, da, z) => [cx + Math.cos(a + da) * d, cy + Math.sin(a + da) * d, z]; tubo(g, [p(r + 10, .1, -2), p(r + 5, .03, 5), p(r - 3, -.02, 8), p(r - 9, -.04, 5)], [3, 3.2, 2.3, .3], '#7b7774'); }
    pz(g, 'te_gargola', s * 157, 14, 5, 27, 30, { m: s < 0, ry: s * 1.0 });
    // cadena que cae del orbe hacia los lados
    for (let i = 0; i < 7; i++) { const t = i / 6, x = cx + s * (r + 6 + t * 30), y = 40 - 13 * Math.sin(t * Math.PI) - 8 * t; pz(g, 'e_eslabon', x, y, 4, 8.5, 0, { rz: s * (-Math.cos(t * Math.PI) * .75 - .1), d: i % 2 ? 9 : 5 }); }
  }
  const m = new T.Mesh(g.build(), mt), sc = new T.Scene(); sc.add(m, new T.HemisphereLight('#aeb8c6', '#241a16', .85)); const L = (c, i, x, y, z) => { const l = new T.DirectionalLight(c, i); l.position.set(x, y, z); sc.add(l); return l; }, s = L('#ffe0b8', 3.7, -5, 7, 5); s.castShadow = true; s.shadow.mapSize.set(4096, 2048); const q = s.shadow.camera; q.left = -8; q.right = 8; q.top = 4; q.bottom = -4; q.near = .1; q.far = 40; s.shadow.bias = -.002; m.castShadow = m.receiveShadow = true; L('#7f9ac0', 1.3, 6, 3, -2);
  const k = 5, W = ANCHO * k, H = ALTO * k, C = new T.OrthographicCamera(-W2 * S, W2 * S, ALTO * S, 0, .01, 40); C.position.set(0, 0, 12); const t = new T.WebGLRenderTarget(W, H, { type: T.HalfFloatType, samples: 4 }); R0.shadowMap.enabled = true; R0.shadowMap.autoUpdate = true; R0.setClearColor(0, 0); R0.setRenderTarget(t); R0.clear(); R0.render(sc, C); const px = new Uint16Array(W * H * 4); R0.readRenderTargetPixels(t, 0, 0, W, H, px); R0.setRenderTarget(null);
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const x = cv.getContext('2d'), im = x.createImageData(W, H), hf = T.DataUtils.fromHalfFloat, ac = v => { v *= .8; return Math.pow(Math.max(0, Math.min(1, (v * (2.51 * v + .03)) / (v * (2.43 * v + .59) + .14))), .4545) * 255; }; for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const a = ((H - 1 - j) * W + i) * 4, b = (j * W + i) * 4, al = hf(px[a + 3]); for (let n = 0; n < 3; n++) im.data[b + n] = ac(hf(px[a + n]) / Math.max(al, .001)); im.data[b + 3] = al * 255; } x.putImageData(im, 0, 0); return cv.toDataURL();
}
