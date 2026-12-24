// Escultor procedural: superficies suaves, placas con grosor, tubos y espinas con color, metal, rugosidad y brillo por vértice.
import * as T from '../lib/three.module.js';
const _c = new T.Color(), cc = {}; export const hex = h => cc[h] ||= (_c.set(h), [_c.r, _c.g, _c.b]);
export const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const h3 = (x, y, z) => { const s = Math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return s - Math.floor(s); };
export const noise = (x, y, z) => { const i = Math.floor(x), j = Math.floor(y), k = Math.floor(z), f = x - i, g = y - j, h = z - k, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g), w = h * h * (3 - 2 * h), L = (a, b, t) => a + (b - a) * t; return L(L(L(h3(i, j, k), h3(i + 1, j, k), u), L(h3(i, j + 1, k), h3(i + 1, j + 1, k), u), v), L(L(h3(i, j, k + 1), h3(i + 1, j, k + 1), u), L(h3(i, j + 1, k + 1), h3(i + 1, j + 1, k + 1), u), v), w); };
const se = (a, p) => { const c = Math.cos(a), s = Math.sin(a); if (p === 2) return [c, s]; const k = Math.pow(Math.pow(Math.abs(c), p) + Math.pow(Math.abs(s), p), -1 / p); return [c * k, s * k]; };
export class G {
  constructor(q = 1) { this.q = q; this.p = []; this.n = []; this.c = []; this.m = []; this.l = []; this.i = []; this.t = []; this.M = new T.Matrix4(); this.S = []; this.L = [0, 0, 0, 0]; this.o = { c: '#888888', m: 0, r: .8, g: 0, id: 13 }; }
  mat(c, m = 0, r = .8, g = 0, id = m > .6 ? 0 : 13) { this.o = { c, m, r, g, id }; return this; }
  at(x, y, z, rx = 0, ry = 0, rz = 0, s = 1, fn) { if (typeof s === 'function') { fn = s; s = 1; } this.S.push(this.M.clone()); const q = new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz, 'YXZ')), Array.isArray(s) ? new T.Vector3(...s) : new T.Vector3(s, s, s)); this.M.multiply(q); fn(this); this.M = this.S.pop(); return this; }
  limb(k, x, y, z, fn) { const o = this.L; if (typeof o === 'function' || o[3] === 20) { fn(this); return this; } const v = new T.Vector3(x, y, z).applyMatrix4(this.M); this.L = [v.x, v.y, v.z, k]; fn(this); this.L = o; return this; }
  // hueso con piel: dibuja en el espacio del hueso; w opcional reparte peso con otro hueso
  bone(i, M, fn, w) { const o = this.L, m = this.M.clone(); this.M.multiply(M); this.L = w || [i, i, 0, 20]; fn(this); this.L = o; this.M = m; return this; }
  skin(w, fn) { const o = this.L; this.L = w; fn(this); this.L = o; return this; }
  // rejilla paramétrica con normales suaves
  grid(nu, nv, f, { close = 0, flip = 0, cf, ao = 0, uv, mf } = {}) {
    if (this.q !== 1) { nu = Math.max(Math.min(nu, 4), Math.round(nu * this.q)); nv = Math.max(Math.min(nv, 2), Math.round(nv * this.q)); }
    const P = [], b = this.p.length / 3, W = nu + 1, nm = new T.Matrix3().getNormalMatrix(this.M), v = new T.Vector3(), det = this.M.determinant() < 0, base = typeof this.o.c === 'string' ? hex(this.o.c) : this.o.c;
    for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) P.push(f(i / nu, j / nv)); const at = (i, j) => P[clampi(j, nv) * W + (close ? (i + nu) % nu : clampi(i, nu))];
    for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
      const p = P[j * W + i], a = at(i + 1, j), c = at(i - 1, j), d = at(i, j + 1), e = at(i, j - 1); let ux = a[0] - c[0], uy = a[1] - c[1], uz = a[2] - c[2], vx = d[0] - e[0], vy = d[1] - e[1], vz = d[2] - e[2]; if (ux * ux + uy * uy + uz * uz < 1e-9) { const q = at(i + 1, j ? j - 1 : 1), r = at(i - 1, j ? j - 1 : 1); ux = q[0] - r[0]; uy = q[1] - r[1]; uz = q[2] - r[2]; }
      let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const s = (flip ? -1 : 1) / (Math.hypot(nx, ny, nz) || 1); nx *= s; ny *= s; nz *= s; v.set(p[0], p[1], p[2]).applyMatrix4(this.M); this.p.push(v.x, v.y, v.z); const px = v.x, py = v.y, pz = v.z; v.set(nx, ny, nz).applyMatrix3(nm).normalize(); if (!(v.lengthSq() > .5)) v.set(0, 1, 0); this.n.push(v.x, v.y, v.z);
      let q = cf ? cf(p[0], p[1], p[2], i / nu, j / nv, base) : base, gl = this.o.g; if (q.length > 3) { gl = q[3]; } const k = (.84 + .32 * noise(px * 7, py * 7, pz * 7)) * (1 - ao * (1 - j / nv)) * (.86 + .14 * v.y); this.c.push(q[0] * k, q[1] * k, q[2] * k); const mm = mf && mf(i / nu, j / nv); this.m.push(mm ? mm[0] : this.o.m, mm ? mm[1] : this.o.r, gl, mm ? mm[2] : this.o.id); const lm = typeof this.L === 'function' ? this.L(px, py, pz, i / nu, j / nv) : this.L; this.l.push(lm[0], lm[1], lm[2], lm[3]);
    }
    { // uv en metros por longitud de arco
      const D = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), sc = Math.cbrt(Math.abs(this.M.determinant())), mj = nv >> 1, mi = nu >> 1, U = [0], V = [0]; for (let i = 1; i <= nu; i++) U.push(U[i - 1] + D(P[mj * W + i], P[mj * W + i - 1]) * sc); for (let j = 1; j <= nv; j++) V.push(V[j - 1] + D(P[j * W + mi], P[(j - 1) * W + mi]) * sc); const q = (b * .37) % 1; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) if (uv) { const e = uv(i / nu, j / nv, U[nu], V[nv]); this.t.push(e[0], e[1]); } else this.t.push(U[i] + q, V[j] + q); }
    const fl = !!flip !== det; for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = b + j * W + i, c = a + 1, d = a + W, e = d + 1; if (fl) this.i.push(a, d, c, c, d, e); else this.i.push(a, c, d, c, e, d); }
    return this;
  }
  // secciones apiladas en Y: {y, x, z, cx, cz, p}
  loft(S, { seg = 14, a0 = 0, a1 = 2 * Math.PI, th = 0, sub = 1, sh, cf, ao = 0, cap = 1 } = {}) {
    const full = a1 - a0 > 6.28, N = (S.length - 1) * sub, sec = t => { const f = t * (S.length - 1), i = Math.min(S.length - 2, f | 0), u = f - i, s = u * u * (3 - 2 * u) * .5 + u * .5, A = S[i], B = S[i + 1], L = (k, d = 0) => (A[k] ?? d) + ((B[k] ?? d) - (A[k] ?? d)) * s; return { y: (A.y + (B.y - A.y) * u), x: L('x'), z: L('z'), cx: L('cx'), cz: L('cz'), p: L('p', 2) }; };
    const pt = (u, v, o = 0) => { const s = sec(v), a = a0 + (a1 - a0) * u, e = se(a, s.p), k = sh ? sh(a, v) : 1; return [s.cx + e[0] * (s.x * k + o), s.y, s.cz + e[1] * (s.z * k + o)]; };
    this.grid(seg, N, (u, v) => pt(u, v), { close: full, flip: 1, cf, ao });
    if (th) { this.grid(seg, N, (u, v) => pt(u, v, -th), { close: full, cf, ao }); const rim = (f) => this.grid(f.n, 1, f.f, { flip: f.fl }); rim({ n: seg, fl: 1, f: (u, v) => pt(u, 1, -th * v) }); rim({ n: seg, fl: 0, f: (u, v) => pt(u, 0, -th * v) }); if (!full) { rim({ n: N, fl: 0, f: (u, v) => pt(1, u, -th * v) }); rim({ n: N, fl: 1, f: (u, v) => pt(0, u, -th * v) }); } }
    else if (cap && full) { for (const v of [0, 1]) { const s = sec(v); if (s.x > .012) this.grid(seg, 1, (u, w) => { const q = pt(u, v); return [s.cx + (q[0] - s.cx) * (1 - w), q[1], s.cz + (q[2] - s.cz) * (1 - w)]; }, { close: 1, flip: v ? 1 : 0 }); } }
    return this;
  }
  tube(pts, r, { seg = 7, fl = 1, sub = 2, cf, tw = 0, ph = 0, cap = 1 } = {}) {
    const V = pts.map(p => new T.Vector3(...p)), C = V.length > 2 ? new T.CatmullRomCurve3(V) : new T.LineCurve3(V[0], V[1]), N = Math.max(1, (V.length - 1) * sub), R = typeof r === 'function' ? r : Array.isArray(r) ? t => { const f = t * (r.length - 1), i = Math.min(r.length - 2, f | 0); return r[i] + (r[i + 1] - r[i]) * (f - i); } : () => r, fr = []; let up = null;
    for (let i = 0; i <= N; i++) { const t = i / N, p = C.getPoint(t), d = C.getTangent(t).normalize(); if (!up) up = Math.abs(d.y) < .9 ? new T.Vector3(0, 1, 0) : new T.Vector3(0, 0, 1); const s = new T.Vector3().crossVectors(d, up).normalize(); up = new T.Vector3().crossVectors(s, d).normalize(); fr.push([p, s, up.clone()]); }
    const f = (u, v) => { const i = Math.round(v * N), [p, s, q] = fr[i], a = u * 6.2832 + ph + tw * v, k = R(v), c = Math.cos(a) * k, e = Math.sin(a) * k * fl; return [p.x + s.x * c + q.x * e, p.y + s.y * c + q.y * e, p.z + s.z * c + q.z * e]; };
    this.grid(seg, N, f, { close: 1, cf }); if (cap) for (const v of [0, 1]) if (R(v) > .015) { const c = fr[v ? N : 0][0]; this.grid(seg, 1, (u, w) => { const q = f(u, v); return [c.x + (q[0] - c.x) * (1 - w), c.y + (q[1] - c.y) * (1 - w), c.z + (q[2] - c.z) * (1 - w)]; }, { close: 1, flip: v ? 0 : 1 }); } return this;
  }
  ball(x, y, z, rx, ry = rx, rz = rx, { seg = 10, sh, cf, v0 = 0, v1 = 1 } = {}) { return this.grid(seg, Math.max(4, seg * .7 | 0), (u, v) => { const a = u * 6.2832, b = (v0 + (v1 - v0) * v) * Math.PI, k = sh ? sh(a, b) : 1, s = Math.sin(b); return [x + Math.cos(a) * s * rx * k, y - Math.cos(b) * ry * k, z + Math.sin(a) * s * rz * k]; }, { close: 1, flip: 1, cf }); }
  spike(x, y, z, dx, dy, dz, r, { bend = 0, seg = 5, by = 1 } = {}) { return this.tube([[x, y, z], [x + dx * .5, y + dy * .5 + bend * by, z + dz * .5 + bend * (1 - by)], [x + dx, y + dy, z + dz]], [r, r * .62, .004], { seg, sub: 2, cap: 0 }); }
  slab(x, y, z, w, h, d, p = 6) { return this.loft([{ y: y - h / 2, x: w / 2 * .9, z: d / 2 * .9, cx: x, cz: z, p }, { y: y - h * .38, x: w / 2, z: d / 2, cx: x, cz: z, p }, { y: y + h * .38, x: w / 2, z: d / 2, cx: x, cz: z, p }, { y: y + h / 2, x: w / 2 * .9, z: d / 2 * .9, cx: x, cz: z, p }], { seg: 8 }); }
  // aleta: abanico plano con nervios
  fin(x, y, z, len, h, { a = 0, rays = 6, th = .02, c2, g = 0, rag = .25 } = {}) { const c = hex(this.o.c), d = c2 ? hex(c2) : c; for (const s of [1, -1]) this.grid(rays * 2, 4, (u, v) => { const an = a + u * 1.5, l = v * (h * (1 - rag * ((Math.round(u * rays * 2) & 1) ? 1 : 0)) * (.55 + .45 * Math.sin(u * 3.14))); return [x + s * (th * (1 - v) + ((Math.round(u * rays * 2) & 1) ? 0 : .008)), y + u * 0 + Math.sin(an) * l, z - u * len + Math.cos(an) * l * -.35]; }, { flip: s < 0, cf: (px, py, pz, u, v) => [...mix(c, d, v), g * v] }); return this; }
  build(limb) { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new T.Float32BufferAttribute(this.c, 3)); g.setAttribute('aM', new T.Float32BufferAttribute(this.m, 4)); if (limb) g.setAttribute('aL', new T.Float32BufferAttribute(this.l, 4)); g.setAttribute('uv', new T.Float32BufferAttribute(this.t, 2)); g.setIndex(this.i); g.computeBoundingSphere(); return g; }
}
export const tileOf = [.34, .16, .13, .15, .26, .22, .3, .1, .15, .32, .2, .12, .11, .34];
const clampi = (i, n) => i < 0 ? 0 : i > n ? n : i;
