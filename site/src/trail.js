// Estela del arma: cinta que sigue el recorrido real de la hoja, muestreado del propio esqueleto.
import * as T from '../lib/three.module.js';
import { U } from './mat.js';
const N = 40;
const VS = 'attribute vec2 aU; varying vec2 v; void main(){ v=aU; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }';
const FS = `varying vec2 v; uniform float h,l,o,uT; uniform vec3 c; uniform sampler2D uD;
void main(){ float d=h-v.x; if(d<0.||v.x>h) discard; float e=v.y,k=clamp(1.-d/l,0.,1.); float st=texture2D(uD,vec2(v.x*.22,e*1.9)).r, st2=texture2D(uD,vec2(v.x*.10+.4,e*4.6)).r, tn=texture2D(uD,vec2(v.x*1.6-uT*.4,e*.8)).r; float rot=smoothstep(.0,.35,k-tn*.55*(1.-e*.6)); float body=smoothstep(.10,.80,e)*rot*k*(.12+1.25*st*st2*1.7); float edge=smoothstep(.90,.985,e)*smoothstep(1.01,.985,e)*pow(k,1.2); float lead=smoothstep(.10,0.,d)*smoothstep(.25,.9,e); vec3 q=c*c*body*1.1+c*body*.75+mix(c,vec3(1.),.6)*edge*1.7+mix(c,vec3(1.),.75)*lead*.9; float z=(body+edge+lead*.7)*o; if(z<.004) discard; gl_FragColor=vec4(q*o,1.); }`;
class One {
  constructor(sc) { const g = this.g = new T.BufferGeometry(); this.P = new T.BufferAttribute(new Float32Array(N * 3 * 3), 3); this.P.setUsage(T.DynamicDrawUsage); const u = new Float32Array(N * 6), ix = []; for (let i = 0; i < N; i++) for (let j = 0; j < 3; j++) { u[(i * 3 + j) * 2] = i / (N - 1); u[(i * 3 + j) * 2 + 1] = j / 2; } for (let i = 0; i < N - 1; i++) for (let j = 0; j < 2; j++) { const a = i * 3 + j; ix.push(a, a + 1, a + 3, a + 1, a + 4, a + 3); } g.setAttribute('position', this.P); g.setAttribute('aU', new T.BufferAttribute(u, 2)); g.setIndex(ix); this.m = new T.Mesh(g, new T.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, uniforms: { h: { value: 0 }, l: { value: .7 }, o: { value: 1 }, c: { value: new T.Vector3(1, 1, 1) }, uT: U.time, uD: U.tex }, transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.AdditiveBlending, toneMapped: false })); this.m.frustumCulled = false; this.m.visible = false; this.m.renderOrder = 11; sc.add(this.m); this.t = 9; }
}
const cr = (a, b, c, d, t) => .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t * t * t);
export class Trails {
  constructor(sc, n = 4) { this.L = Array.from({ length: n }, () => new One(sc)); this.i = 0; }
  // A: arco del héroe; reach: radio horizontal que debe alcanzar la punta; dl: segundos hasta que empieza; d: duración del barrido
  go(A, pos, ry, c, reach, dl, d, w = 1) {
    const o = this.L[this.i++ % this.L.length], n = A.t.length; if (n < 3) return; let mr = 0; for (const p of A.t) mr = Math.max(mr, Math.hypot(p[0], p[2])); const k = reach ? Math.max(1, Math.min(2.6, reach / mr)) : 1, a = o.P.array;
    for (let i = 0; i < N; i++) { const f = i / (N - 1) * (n - 1), q = Math.min(n - 2, f | 0), u = f - q, g = (L, j) => cr(L[Math.max(0, q - 1)][j], L[q][j], L[q + 1][j], L[Math.min(n - 1, q + 2)][j], u); for (let j = 0; j < 3; j++) { const b = g(A.b, j), t = g(A.t, j), e = j === 1 ? t : t * k; a[(i * 3) * 3 + j] = b; a[(i * 3 + 1) * 3 + j] = b + (e - b) * .55; a[(i * 3 + 2) * 3 + j] = j === 1 ? Math.max(.08, e) : e; } }
    o.P.needsUpdate = true; o.m.position.copy(pos); o.m.rotation.y = ry; o.m.material.uniforms.c.value.set(...c).multiplyScalar(w); o.t = -dl; o.d = d; o.m.visible = false; o.f = 1; o.s = null; o.l = 0; return o;
  }
  update(dt, pos, ry) { for (const o of this.L) { if (o.t > o.d + .2) { o.m.visible = false; continue; } o.t += dt; if (o.s) { if (o.s.dead || o.s.st > 0) { o.t = 99; o.m.visible = false; continue; } o.m.position.set(o.s.x, o.y, o.s.z); o.m.rotation.y = Math.PI / 2 - o.s.a; } if (o.t < 0) { if (o.f && pos) { o.m.position.copy(pos); o.m.rotation.y = ry; } continue; } const u = o.m.material.uniforms, x = Math.min(1, o.t / o.d); u.h.value = x * 1.02; u.l.value = o.l || .85; u.o.value = o.t > o.d ? Math.max(0, 1 - (o.t - o.d) / .17) : 1; o.m.visible = true; } }
  clear() { for (const o of this.L) { o.t = 99; o.m.visible = false; } }
}
