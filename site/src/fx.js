// Efectos: un único sistema de quads instanciados (aditivo + normal) con formas procedurales en el shader.
import * as T from '../lib/three.module.js';
import { U } from './mat.js';
const VS = `attribute vec3 iP; attribute vec4 iS; attribute vec4 iC; attribute vec4 iD; varying vec2 v; varying vec4 vC; varying vec4 vD; varying float vT; uniform float uT;
void main(){ v=uv*2.-1.; vC=iC; vD=iD; vT=iS.z; vec2 q=position.xy*iS.xy; vec3 w; float md=iS.w;
if(md<.5){ float c=cos(iD.x),s=sin(iD.x); q=vec2(q.x*c-q.y*s,q.x*s+q.y*c); vec4 mv=viewMatrix*vec4(iP,1.); mv.xy+=q; gl_Position=projectionMatrix*mv; return; }
if(md<1.5){ float c=cos(iD.x),s=sin(iD.x); w=iP+vec3(q.x*c-q.y*s,0.,q.x*s+q.y*c); }
else if(md<2.5){ vec3 d=vec3(iD.x,0.,iD.y); float L=length(d); d/=max(L,1e-4); vec3 vw=normalize(cameraPosition-iP); vec3 sd=normalize(cross(d,vw)); w=iP+vec3(iD.x,0.,iD.y)*(position.x+.5)+sd*q.y; }
else { w=iP+vec3(q.x,(position.y+.5)*iS.y,0.); }
gl_Position=projectionMatrix*viewMatrix*vec4(w,1.); }`;
const FS = `varying vec2 v; varying vec4 vC; varying vec4 vD; varying float vT; uniform float uT; uniform sampler2D uD;
float n(vec2 p){return texture2D(uD,p).r;} float g(vec2 p){return texture2D(uD,p).g;}
void main(){ float r=length(v),a=0.; vec3 c=vC.rgb; int t=int(vT+.5); float th=atan(v.y,v.x);
if(t==0){ a=pow(max(0.,1.-r),2.); c+=vec3(1.)*pow(max(0.,1.-r*2.2),2.)*.6; }
else if(t==1){ a=max(0.,1.-abs(v.y)*(1.+3.*abs(v.x)))*max(0.,1.-v.x*v.x); a*=a; }
else if(t==2){ float w=.05+.2*(1.-vC.a); a=smoothstep(w,0.,abs(r-.86))*(.55+.6*n(vec2(th*.32,uT*.4+vD.y))); a+=.25*smoothstep(.86,.3,r)*step(r,.86)*n(v*.4+uT*.2); }
else if(t==3){ float ar=vD.y,p=vD.z; float u=(th+ar)/(2.*ar); float f=smoothstep(p-.55,p,u)*step(u,p)*step(0.,u); float b=smoothstep(.35,.95,r)*smoothstep(1.,.93,r); a=f*b*(.5+.9*n(vec2(r*1.2,th*.25)))*1.5; c+=vec3(1.)*pow(b*f,3.)*.55; }
else if(t==4||t==5||t==6||t==7){ float p=vD.y,e,f=0.; if(t==4){ e=1.-r; f=step(r,p);} else if(t==5){ e=min(1.-r,r-vD.z); f=step((r-vD.z)/(1.-vD.z),p);} else if(t==6){ float q=vD.z-abs(th); e=min(1.-r,q*r); f=step(r,p);} else { e=min(min(1.-abs(v.y),1.-abs(v.x)),1.)*.35; f=step(v.x*.5+.5,p);} if(e<0.)discard; float k=smoothstep(.0,.02,e)*smoothstep(.09,.03,e); a=k*.95+.08+.17*f*(.6+.6*n(v*.5+uT*.15))+.16*smoothstep(.22,0.,e); c=mix(c,vec3(1.,.95,.85),k*.45); }
else if(t==8){ float q=n(v*.28+vD.yz)*.8+n(v*.7-vD.zy)*.5; a=smoothstep(.95,.1,r+.55-q*.75); }
else if(t==9){ float y=v.y+(n(vec2(v.x*.5+vD.z,uT*3.+vD.z))-.5)*1.5*(1.-v.x*v.x); a=smoothstep(.22,0.,abs(y))+.35*smoothstep(.8,0.,abs(y)); a*=vC.a; c+=vec3(1.)*smoothstep(.12,0.,abs(y))*.9; gl_FragColor=vec4(c,a); return; }
else if(t==10){ a=step(abs(v.x)*2.2+abs(v.y),1.)*(.6+.4*v.y); }
else if(t==11){ float q=n(v*.35+uT*.03)*.6+n(v*.8-uT*.05)*.4; float e=1.-r+(q-.5)*.45; a=smoothstep(.02,.12,e)*.93; float cr=g(v*.55+uT*.02)*smoothstep(.1,.5,e); c=mix(c,vD.y>.5?vec3(.45,.2,1.):vec3(.1,.8,.6),cr*.55+smoothstep(.16,.04,e)*.7); }
else if(t==12){ a=pow(max(0.,1.-r),1.3); }
else if(t==13){ a=pow(max(0.,1.-abs(v.x)),3.)*pow(max(0.,.5-v.y*.5),1.2); c+=vec3(1.)*pow(max(0.,1.-abs(v.x)*3.),2.)*.35; }
else if(t==14){ float k=abs(fract(th*1.75+vD.y)-.5)*2.; a=smoothstep(1.,.0,r/(.25+.75*pow(k,3.)*n(vec2(th,vD.y)*.7)*1.6)); c+=vec3(1.)*smoothstep(.45,0.,r)*.8; }
else if(t==15){ float s=th+r*5.-uT*2.2; a=smoothstep(1.,.75,r)*(.35+.75*n(vec2(s*.32,r*.7-uT*.25))); c+=vec3(1.)*pow(max(0.,1.-r*1.6),2.); }
else if(t==17){ float q=n(v*.42+vD.yz)*.75+n(v*1.1-vD.zy)*.45; float e=1.-r+(q-.62)*1.05; a=smoothstep(.0,.07,e); c*=.75+.5*smoothstep(.3,0.,e); }
else if(t==18){ vec2 q=v*.42+vD.yz, w2=(vec2(n(v*.9+vD.zy),n(v*.9-vD.yz))-.5)*.10; float fall=smoothstep(1.,.25,r+(n(v*.6+vD.zy)-.5)*.5); float k=.30+.62*r; float g2=smoothstep(k,k+.28,g(q+w2)), hi=smoothstep(k,k+.34,g(q+w2+vec2(-.011,-.014))); float dst=smoothstep(.62,.0,r)*.42*n(v*.8+vD.yz); hi=max(0.,hi-g2)*.6; a=fall*max(max(g2*.94,hi*.5),dst); c=mix(c*(1.+1.6*(1.-g2)),vec3(.95,.86,.70),step(g2,hi)*hi); }
else if(t==16){ a=smoothstep(.12,0.,abs(r-.88))+.35*pow(max(0.,1.-r),1.5); }
a*=vC.a; if(a<.004)discard; gl_FragColor=vec4(c,a); }`;
// efectos pegados al suelo: se pintan vistos desde arriba en una textura que lee el material del terreno, así siguen sus relieves
const FG = FS.replace(/gl_FragColor=vec4\(c,a\); \}$/, 'if(t>=4&&t<=7) a=min(1.,a*1.4); gl_FragColor=vec4(min(c*a*.5,vec3(1.)),vD.w>.5?0.:min(a,1.)); }');
export class Ground {
  constructor(n = 1024) { this.S = 36; this.n = n; this.rt = new T.WebGLRenderTarget(n, n, { depthBuffer: false }); U.gt.value = this.rt.texture; this.sc = new T.Scene(); this.q = new Quads(700, T.CustomBlending, 0, FG); const m = this.q.m.material; m.blendSrc = T.OneFactor; m.blendDst = T.OneMinusSrcAlphaFactor; m.blendSrcAlpha = T.OneFactor; m.blendDstAlpha = T.OneMinusSrcAlphaFactor; m.depthTest = false; this.sc.add(this.q.m); const h = this.S / 2; this.cam = new T.OrthographicCamera(-h, h, h, -h, 1, 40); this.cam.up.set(0, 0, -1); }
  render(R, x, z) { const k = this.S / this.n; x = Math.round(x / k) * k; z = Math.round(z / k) * k; this.cam.position.set(x, 20, z); this.cam.lookAt(x, 0, z); this.cam.updateMatrixWorld(); U.gc.value.set(x, z, 1 / this.S); this.q.flush(); const a = R.getClearAlpha(), au = R.shadowMap.autoUpdate, nu = R.shadowMap.needsUpdate; R.shadowMap.autoUpdate = false; R.shadowMap.needsUpdate = false; R.setClearColor(0, 0); R.setRenderTarget(this.rt); R.clear(); R.render(this.sc, this.cam); R.setClearColor(0, a); R.shadowMap.autoUpdate = au; R.shadowMap.needsUpdate = nu; }
  dispose() { this.rt.dispose(); this.q.g.dispose(); this.q.m.material.dispose(); }
}
class Quads { constructor(n, blend, order, fs = FS) { const g = new T.InstancedBufferGeometry(), b = new T.PlaneGeometry(1, 1); g.index = b.index; g.setAttribute('position', b.attributes.position); g.setAttribute('uv', b.attributes.uv); this.n = n; const A = (k, s) => { const a = new T.InstancedBufferAttribute(new Float32Array(n * s), s); a.setUsage(T.DynamicDrawUsage); g.setAttribute(k, a); return a; }; this.P = A('iP', 3); this.S = A('iS', 4); this.C = A('iC', 4); this.D = A('iD', 4); this.m = new T.Mesh(g, new T.ShaderMaterial({ vertexShader: VS, fragmentShader: fs, uniforms: { uT: U.time, uD: U.tex }, transparent: true, depthWrite: false, blending: blend, side: T.DoubleSide, toneMapped: false })); this.m.frustumCulled = false; this.m.renderOrder = order; this.i = 0; this.g = g; }
  add(x, y, z, sx, sy, t, md, r, g, b, a, d0 = 0, d1 = 0, d2 = 0, d3 = 0) { if (md === 1 && y < .25 && this.gd) return this.gd.add(x, y, z, sx, sy, t, md, r, g, b, a, d0, d1, d2, this.ad); const i = this.i; if (i >= this.n) return; this.i++; this.P.array[i * 3] = x; this.P.array[i * 3 + 1] = y; this.P.array[i * 3 + 2] = z; let o = i * 4; let A = this.S.array; A[o] = sx; A[o + 1] = sy; A[o + 2] = t; A[o + 3] = md; A = this.C.array; A[o] = r; A[o + 1] = g; A[o + 2] = b; A[o + 3] = a; A = this.D.array; A[o] = d0; A[o + 1] = d1; A[o + 2] = d2; A[o + 3] = d3; }
  flush() { this.g.instanceCount = this.i; for (const a of [this.P, this.S, this.C, this.D]) { a.clearUpdateRanges(); a.addUpdateRange(0, this.i * a.itemSize); a.needsUpdate = true; } this.i = 0; } }
export const EC = { p: [1, .86, .68], f: [1, .42, .1], c: [.35, .8, 1], l: [1, .85, .25], x: [.3, 1, .75], v: [.62, .36, 1], r: [1, .2, .12], w: [1, 1, 1] };
export class FX {
  constructor(scene) { this.ad = new Quads(1500, T.AdditiveBlending, 12); this.no = new Quads(420, T.NormalBlending, 5); scene.add(this.no.m, this.ad.m); this.ad.ad = 1; this.no.ad = 0; this.p = []; this.q = 1; }
  // partícula: posición, velocidad, vida, tamaño inicial/final, tipo, color
  s(o) { if (this.p.length < 1300) this.p.push({ t: 0, vx: 0, vy: 0, vz: 0, g: 0, dr: 0, r: 0, md: 0, a: 1, d1: Math.random(), d2: Math.random(), ...o }); }
  burst(x, y, z, n, c, { sp = 5, up = 3, l = .5, sz = .16, ty = 0, g = 9, sp2 = 0 } = {}) { n = Math.ceil(n * this.q); for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, v = sp * (.3 + Math.random() * .8); this.s({ x, y, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: up * (.2 + Math.random()), g, dr: 2, L: l * (.6 + Math.random() * .7), s0: sz * (.6 + Math.random() * .8), s1: sp2, ty, c, r: Math.random() * 6 }); } }
  sparks(x, y, z, n, c, a0, w = 1.2, sp = 9) { n = Math.ceil(n * this.q); for (let i = 0; i < n; i++) { const a = a0 + (Math.random() - .5) * w, v = sp * (.4 + Math.random()); this.s({ x, y, z, vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: Math.random() * 4, g: 14, dr: 3, L: .16 + Math.random() * .2, s0: .3, s1: .1, ty: 1, st: 1, c }); } }
  smoke(x, y, z, n, c, s = 1, a = .4) { for (let i = 0; i < n * this.q; i++) { const b = Math.random() * 6.283, v = Math.random() * 1.6; this.s({ x, y, z, vx: Math.cos(b) * v, vz: Math.sin(b) * v, vy: .5 + Math.random() * .8, dr: 1.5, L: .6 + Math.random() * .6, s0: s * .5, s1: s * 1.6, ty: 8, c, a, no: 1, r: Math.random() * 6 }); } }
  ring(x, z, r, c, L = .4, y = .12, r0 = .2) { this.s({ x, y, z, L, s0: r * 2 * r0, s1: r * 2 / .86, ty: 2, md: 1, c, ez: 1 }); }
  update(dt) { const P = this.p; let j = 0; for (let i = 0; i < P.length; i++) { const p = P[i]; p.t += dt; if (p.t >= p.L) continue; P[j++] = p; const d = Math.exp(-p.dr * dt); p.vx *= d; p.vz *= d; p.vy = p.vy * d - p.g * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt; if (p.y < .05 && p.g) { p.y = .05; p.vy *= -.35; } const u = p.t / p.L, e = p.ez ? 1 - Math.pow(1 - u, 2.5) : u, s = p.s0 + (p.s1 - p.s0) * e, a = p.a * (p.fi ? Math.min(1, u * 6) : 1) * (1 - u * u), Q = p.no ? this.no : this.ad; if (p.st) { const v = Math.hypot(p.vx, p.vy, p.vz); Q.add(p.x, p.y, p.z, Math.min(1.3, .06 + v * .045), .05 + s * .12, 1, 0, ...p.c, a, Math.atan2(p.vy * .75 - p.vz * .55, p.vx)); } else Q.add(p.x, p.y, p.z, p.sx ? p.sx : s, p.sy ? p.sy : s, p.ty, p.md, ...p.c, a, p.r, p.ty === 3 ? p.d1 : p.d1, p.ty === 3 ? Math.min(1.5, u * 2.1) : p.d2); } P.length = j; }
  flush() { this.ad.flush(); this.no.flush(); }
}
