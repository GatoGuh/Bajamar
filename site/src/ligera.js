// Versión ligera de una malla para la distancia de juego: junta los vértices que caerían en el mismo píxel. Comparte los datos con la original y solo cambia el índice, así que no gasta más memoria de vértices.
import * as T from '../lib/three.module.js';
// celda: tamaño en metros. sombra: 1 = solo importa la silueta (no mira material ni normal)
export function indice(geo, celda, sombra) {
  const P = geo.attributes.position, p = P.array, N = geo.attributes.normal, n = N?.array, M = geo.attributes.aM?.array, U = geo.attributes.uv?.array, Lb = geo.attributes.aL?.array, V = P.count, I = geo.index ? geo.index.array : null, nI = I ? I.length : V, k = 1 / celda;
  let H = 1; while (H < V * 2) H <<= 1; const tab = new Int32Array(H).fill(-1), rep = new Int32Array(V), anc = new Int32Array(V), cel = new Int32Array(V * 3), mk = new Uint32Array(V);
  for (let i = 0; i < V; i++) { const a = cel[i * 3] = Math.floor(p[i * 3] * k), b = cel[i * 3 + 1] = Math.floor(p[i * 3 + 1] * k), c = cel[i * 3 + 2] = Math.floor(p[i * 3 + 2] * k); let s = 0;
    if (!sombra) { const q = v => v > .5 ? 2 : v < -.5 ? 0 : 1, m = M ? Math.round(M[i * 4 + 3]) & 63 : 0; s = m | (n ? q(n[i * 3]) + q(n[i * 3 + 1]) * 3 + q(n[i * 3 + 2]) * 9 : 0) << 6 | (M && M[i * 4 + 2] > .3 ? 1 : 0) << 11; if (U && m > 34) s |= ((Math.floor(U[i * 2] * 24) & 31) << 12) | ((Math.floor(U[i * 2 + 1] * 24) & 31) << 17); }
    if (Lb) s ^= (Math.round(Lb[i * 4] * 7 + Lb[i * 4 + 1] * 13 + Lb[i * 4 + 3] * 3) & 1023) << 22; mk[i] = s;
    // primero, un ancla por celda: así las costuras (mismo sitio, distinto material) acaban en el mismo punto y no se abren
    let h = (Math.imul(a, 73856093) ^ Math.imul(b, 19349663) ^ Math.imul(c, 83492791)) & (H - 1); for (;;) { const j = tab[h]; if (j < 0) { tab[h] = i; anc[i] = i; break; } if (cel[j * 3] === a && cel[j * 3 + 1] === b && cel[j * 3 + 2] === c) { anc[i] = j; break; } h = (h + 1) & (H - 1); } }
  if (sombra) rep.set(anc); else { tab.fill(-1); const D = new Float32Array(V); const dist = i => { const j = anc[i] * 3, x = p[i * 3] - p[j], y = p[i * 3 + 1] - p[j + 1], z = p[i * 3 + 2] - p[j + 2]; return x * x + y * y + z * z; }; const pon = new Int32Array(V);
    for (let i = 0; i < V; i++) { let h = (Math.imul(anc[i] + 1, 73856093) ^ Math.imul(mk[i] | 0, 19349663)) & (H - 1); const d = dist(i); for (;;) { const j = tab[h]; if (j < 0) { tab[h] = i; pon[i] = i; rep[i] = i; D[i] = d; break; } if (anc[j] === anc[i] && mk[j] === mk[i]) { pon[i] = j; if (d < D[j]) { D[j] = d; rep[j] = i; } break; } h = (h + 1) & (H - 1); } } for (let i = 0; i < V; i++) rep[i] = rep[pon[i]]; }
  const O = V > 65535 ? new Uint32Array(nI) : new Uint16Array(nI); let o = 0; for (let t = 0; t < nI; t += 3) { const a = rep[I ? I[t] : t], b = rep[I ? I[t + 1] : t + 1], c = rep[I ? I[t + 2] : t + 2]; if (a === b || b === c || a === c) continue; O[o++] = a; O[o++] = b; O[o++] = c; } return O.slice(0, o);
}
export function ligera(geo, celda, sombra) { const I = indice(geo, celda, sombra), g = new T.BufferGeometry(); for (const k in geo.attributes) g.setAttribute(k, geo.attributes[k]); g.setIndex(new T.BufferAttribute(I, 1)); g.boundingSphere = geo.boundingSphere; g.boundingBox = geo.boundingBox; if (geo.hoja) g.hoja = geo.hoja; return g; }
// lo mismo, guardado junto a la malla original
export const liger = (g, c, s) => (g.lig ||= {})[c + (s ? 's' : '')] ||= ligera(g, c, s);
