// El mar y lo que hay dentro: el contorno real de cada roca (casco, jaula…) a ras de agua, el oleaje que comparten agua y piedra, y las salpicaduras.
import * as T from '../lib/three.module.js';
import { U } from './mat.js';
export const NIVEL = -.26;                    // altura del agua en calma
const N = 512, AL = 2.4, DX = .6, DZ = -.8;   // malla del mapa, alcance en metros y hacia dónde va el oleaje (al noreste: rompe en las caras que mira la cámara)
export const TREPA = .30, orilla = s => { const f = (a, b) => { const t = Math.max(0, Math.min(1, (s - a) / (b - a))); return t * t * (3 - 2 * t); }; return f(-3.4, -1.3) * (1 - f(.1, 1.5)); }; // cuánto sube la lámina y en qué franja (s: distancia a tierra firme)
export const MAR = { mapa: { value: null }, on: { value: 0 } };
// el mismo oleaje para el agua, la roca mojada y las salpicaduras. fase 0 = llega la cresta; am: fuerza de esa ola (vienen por series)
export const OLA = `uniform sampler2D uMar; uniform float uMarOn;
vec2 ola(vec2 p,float t){ float c=(dot(p,vec2(.6,-.8))*.42+sin(p.x*.19+p.y*.11)*.9+sin(p.y*.23-p.x*.07)*.6-t*1.05)/6.2832; float k=floor(-c); float am=.45+.55*fract(sin(k*78.2+1.7)*437.5); return vec2(fract(-c),am); }
// lo que trepa la ola por la arena: sube deprisa y se retira despacio
float sube(vec2 o){ return smoothstep(0.,.24,o.x)*(1.-smoothstep(.30,.94,o.x))*(.5+.5*o.y); }
float alza(vec2 o){ float s=.5+.5*cos(o.x*6.2832); return (s*s-.35)*o.y; }`;
const fase = (x, z, t) => -(((x * DX + z * DZ) * .42 + Math.sin(x * .19 + z * .11) * .9 + Math.sin(z * .23 - x * .07) * .6 - t * 1.05) / 6.28318);
const fuerza = k => { const s = Math.sin(k * 78.2 + 1.7) * 437.5; return .45 + .55 * (s - Math.floor(s)); };
export class Mar {
  // pools: decorado ya repartido; caja: la del mapa de luz (U.lb)
  constructor(pools, objs, hgt, sd, x0, x1, z0, z1) {
    const sx = (x1 - x0) / N, sz = (z1 - z0) / N, D = new Float32Array(N * N).fill(AL), EX = new Float32Array(N * N), M = new T.Matrix4(), q = new T.Quaternion(), Y = new T.Vector3(0, 1, 0), p = new T.Vector3(), s = new T.Vector3(); this.pts = [];
    const corta = g => { // aristas de la pieza que cruzan el plano del agua, por pieza y altura: [ax,az,bx,bz,nx,nz]
      return (m, out, NV) => { const P = g.attributes.position.array, I = g.index.array, e = m.elements, n = P.length / 3, W = new Float32Array(n * 3); for (let i = 0; i < n; i++) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2]; W[i * 3] = e[0] * x + e[4] * y + e[8] * z + e[12]; W[i * 3 + 1] = e[1] * x + e[5] * y + e[9] * z + e[13] - NV; W[i * 3 + 2] = e[2] * x + e[6] * y + e[10] * z + e[14]; }
        for (let i = 0; i < I.length; i += 3) { const a = I[i] * 3, b = I[i + 1] * 3, c = I[i + 2] * 3, ya = W[a + 1], yb = W[b + 1], yc = W[c + 1]; if ((ya > 0) === (yb > 0) && (yb > 0) === (yc > 0)) continue; const r = []; for (const [u, v] of [[a, b], [b, c], [c, a]]) { const h = W[u + 1], k = W[v + 1]; if ((h > 0) !== (k > 0)) { const t = h / (h - k); r.push(W[u] + (W[v] - W[u]) * t, W[u + 2] + (W[v + 2] - W[u + 2]) * t); } } const ux = W[b] - W[a], uy = yb - ya, uz = W[b + 2] - W[a + 2], vx = W[c] - W[a], vy = yc - ya, vz = W[c + 2] - W[a + 2]; let nx = uy * vz - uz * vy, nz = ux * vy - uy * vx; const l = Math.hypot(nx, nz) || 1; out.push([...r, nx / l, nz / l]); } }; };
    // las que pisan la arena se cortan a la altura a la que las rodea la ola
    const pone = (g, m, rompe) => { const S = [], h0 = hgt(m.elements[12], m.elements[14]), NV = Math.max(NIVEL, Math.min(h0 + .05, NIVEL + TREPA * .8)); corta(g)(m, S, NV); for (const [ax, az, bx, bz, nx, nz] of S) {
      const cx = (ax + bx) / 2, cz = (az + bz) / 2; if (hgt(cx + nx * .35, cz + nz * .35) > NV + .04) continue;
      // da al mar abierto si delante hay fondo; las olas pegan algo más por donde vienen
      const ho = v => Math.max(0, Math.min(1, (NIVEL - .1 - v) / .9)), ex = Math.min(1, (.35 * ho(hgt(cx + nx, cz + nz)) + .65 * ho(hgt(cx + nx * 2.4, cz + nz * 2.4))) * (.85 - .3 * (nx * DX + nz * DZ))); if (rompe && ex > .25 && hgt(cx + nx * .6, cz + nz * .6) < NIVEL - .16 && !this.pts.some(o => Math.hypot(o.x - cx, o.z - cz) < .7)) this.pts.push({ x: cx, z: cz, nx, nz, ex, k: null });
      const i0 = Math.max(0, (Math.min(ax, bx) - AL - x0) / sx | 0), i1 = Math.min(N - 1, (Math.max(ax, bx) + AL - x0) / sx | 0), j0 = Math.max(0, (Math.min(az, bz) - AL - z0) / sz | 0), j1 = Math.min(N - 1, (Math.max(az, bz) + AL - z0) / sz | 0), dx = bx - ax, dz = bz - az, ll = dx * dx + dz * dz || 1e-6;
      for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) { const x = x0 + (i + .5) * sx, z = z0 + (j + .5) * sz, t = Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / ll)), ox = x - ax - dx * t, oz = z - az - dz * t, d = Math.hypot(ox, oz), o = j * N + i; if (d < D[o]) { D[o] = d; EX[o] = ex; } } } };
    for (const o of pools) { const g = o.m.geometry; if (g.hoja || /^(s_|shell|star|dune|plank)/.test(o.k)) continue; for (const e of o.l) { const s0 = sd(e[0], e[2]); if (s0 > 1.6 || s0 < -9 || hgt(e[0], e[2]) > .2) continue; q.setFromAxisAngle(Y, e[4]); pone(g, M.compose(p.set(e[0], e[1], e[2]), q, s.set(e[3], e[3] * e[5], e[3])), /^(ris|rock|farallon|islet|canto|terraza)/.test(o.k)); } }
    const m0 = new T.Matrix4(); for (const o of objs) if (o.mesh && sd(o.x, o.z) < 1.2) { o.mesh.getMatrixAt(0, m0); pone(o.mesh.geometry, m0, 0); }
    // r: distancia al contorno; g: cuánto da al mar abierto; b: franja que barre la ola; a: si ahí llega el mar
    const B = new Uint8Array(N * N * 4), H2 = N / 2, F = new Float32Array(H2 * H2), O = new Float32Array(H2 * H2); for (let j = 0; j < H2; j++) for (let i = 0; i < H2; i++) { const x = x0 + (i * 2 + 1) * sx, z = z0 + (j * 2 + 1) * sz, s = sd(x, z); O[j * H2 + i] = orilla(s); F[j * H2 + i] = s > 1.2 ? 0 : Math.min(Math.max(0, Math.min(1, (1.1 - s) / .8)), Math.max(0, Math.min(1, (.25 - hgt(x, z)) / .2))); }
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const o = j * N + i; B[o * 4] = Math.sqrt(D[o] / AL) * 255; B[o * 4 + 1] = EX[o] * 255; B[o * 4 + 2] = O[(j >> 1) * H2 + (i >> 1)] * 255; B[o * 4 + 3] = F[(j >> 1) * H2 + (i >> 1)] * 255; }
    const t = MAR.mapa.value = new T.DataTexture(B, N, N); t.minFilter = t.magFilter = T.LinearFilter; t.needsUpdate = true; MAR.on.value = 1;
  }
  // la cresta llega a una cara de roca: cortina de gotas, espuma en el aire y algo de bruma. Solo cerca de la cámara
  update(dt, x, z, F) {
    const t = U.time.value; let n = 0; for (const o of this.pts) { const dx = o.x - x, dz = o.z - z; if (Math.abs(dx) > 17 || dz < -17 || dz > 8) { o.k = null; continue; } const k = Math.floor(fase(o.x, o.z, t)); if (o.k === null) { o.k = k; continue; } if (k === o.k) continue; o.k = k; const a = fuerza(k) * o.ex; if (a < .28 || Math.random() > .35 + a * .6 || n++ > 5) continue; this.rompe(o, a, F); }
  }
  rompe(o, a, F) {
    const c = [.93, .98, 1], X = o.x + o.nx * .12, Z = o.z + o.nz * .12, tx = -o.nz, tz = o.nx, g = Math.ceil((6 + 15 * a) * F.q), up = 1.7 + 3.1 * a;
    for (let i = 0; i < g; i++) { const u = (Math.random() - .5) * 2, h = Math.random(); F.s({ x: X + tx * u * .5, y: NIVEL + .3, z: Z + tz * u * .5, vx: o.nx * (.3 + 1.1 * h) + tx * u * 1.1, vz: o.nz * (.3 + 1.1 * h) + tz * u * 1.1, vy: up * (.45 + .6 * Math.random()), g: 8.5, dr: .5, L: .45 + .4 * Math.random(), s0: .05 + .06 * h, s1: .03, ty: 17, no: 1, c, a: .9, r: Math.random() * 6 }); }
    for (let i = 0; i < Math.ceil((2 + 3.4 * a) * F.q); i++) { const u = (Math.random() - .5) * 1.5; F.s({ x: X + tx * u, y: NIVEL + .32 + .15 * Math.random(), z: Z + tz * u, vx: o.nx * .5 + tx * u, vz: o.nz * .5 + tz * u, vy: up * (.32 + .3 * Math.random()), g: 5, dr: 1.2, L: .5 + .3 * Math.random(), s0: .22, s1: .5 + .45 * a, ty: 8, no: 1, fi: 1, c, a: .75, r: Math.random() * 6 }); }
    if (a > .6) F.s({ x: X, y: .25, z: Z, vx: DX * .5, vz: DZ * .5, vy: .5, dr: .8, L: .9, s0: .5, s1: 1.2, ty: 8, no: 1, fi: 1, c, a: .13, r: Math.random() * 6 });
  }
  fuera() { MAR.mapa.value?.dispose(); MAR.mapa.value = null; MAR.on.value = 0; }
}
