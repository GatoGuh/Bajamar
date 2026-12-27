// Choque con los decorados: sale de lo que ocupa cada modelo (huellas.js), no de círculos puestos a ojo.
import { HUELLA } from './huellas.js';
// cajas de una pieza ya colocada: centro, medios lados, redondeo, giro y alto
export const cajas = (k, x, z, s = 1, a = 0) => (HUELLA[k] || []).map(([bx, bz, w, h, g, y, r]) => { const c = Math.cos(a), n = Math.sin(a), q = g - a; return { x: x + (bx * c + bz * n) * s, z: z + (bz * c - bx * n) * s, w: w * s, h: h * s, r: r * s, c: Math.cos(q), n: Math.sin(q), y: y * s }; });
// distancia al borde de una caja (negativa dentro); N recibe hacia dónde se sale
export const lejos = (b, x, z, N) => {
  const dx = x - b.x, dz = z - b.z, u = dx * b.c + dz * b.n, v = dz * b.c - dx * b.n, ex = Math.abs(u) - b.w + b.r, ez = Math.abs(v) - b.h + b.r, mx = Math.max(ex, 0), mz = Math.max(ez, 0), l = Math.hypot(mx, mz);
  if (N) { let nu, nv; if (l > 1e-6) { nu = mx / l * (u < 0 ? -1 : 1); nv = mz / l * (v < 0 ? -1 : 1); } else if (ex > ez) { nu = u < 0 ? -1 : 1; nv = 0; } else { nu = 0; nv = v < 0 ? -1 : 1; } N[0] = nu * b.c - nv * b.n; N[1] = nu * b.n + nv * b.c; }
  return l + Math.min(Math.max(ex, ez), 0) - b.r;
};
// piezas de misión: el mismo giro con el que se dibujan (addObj en env.js). Los restos de lo roto se pisan
const PISA = /^(q_cubierta|q_pena|q_canon|q_borda|portal|well)/, SOLIDO = /^(q_gnomon|q_carda|q_lote)/;
export const giroObj = o => o.a ?? (/^(portal|salida|q_|hito)/.test(o.k) ? .12 * Math.sin(o.x * 3) : Math.sin(o.x) * .5);
export const cajasObj = o => { const f = o.k + '|' + o.x + '|' + o.z + '|' + o.a; if (o.cj?.f !== f) o.cj = { f, L: PISA.test(o.k) || o.k.endsWith('_') && (HUELLA[o.k]?.length || 0) > 2 ? [] : cajas(o.k, o.x, o.z, o.es1 || 1, giroObj(o)) }; return o.cj.L; };
export const frena = o => !o.fuera && !o.atrav && HUELLA[o.k] && (SOLIDO.test(o.k) || o.k === 'chest' || !o.nb && !o.muda && (o.q || o.k === 'hito'));
const N = [0, 0];
export const aparta = (p, L, r) => { let t = 0; for (const b of L) { const d = lejos(b, p.x, p.z, N); if (d < r) { const k = Math.min(r - d, .6); p.x += N[0] * k; p.z += N[1] * k; t = 1; } } return t; };
