// Materiales: un estándar ampliado con metal/rugosidad/brillo por vértice, desgaste, borde de luz, vestigios y animación por instancia.
import * as T from '../lib/three.module.js';
export const U = { time: { value: 0 }, tex: { value: null }, arr: { value: null }, bones: { value: null }, gt: { value: null }, gb: { value: 1 }, hv: { value: new T.Vector3() }, gc: { value: new T.Vector3(1e5, 1e5, 1 / 36) }, rim: { value: new T.Color('#8fd0e8') }, env: null, lm: { value: null }, lb: { value: new T.Vector4(0, 0, 0, 0) }, lk: { value: 0 }, ci: { value: new T.Vector4(0, 0, 0, 0) }, ma: { value: 0 }, hz: { value: new T.Vector4(0, 0, 0, 0) }, hs: { value: null } };
// luz del faro. uHz: posición (x, z), giro y fuerza; uHs: sombras ya calculadas en polares
export const HAZ = `uniform vec4 uHz; uniform sampler2D uHs; vec3 luzHaz(vec3 q){ if(uHz.w<.01) return vec3(0.); vec2 d=q.xz-uHz.xy; float r=length(d), a=atan(d.y,d.x), e=abs(mod(a-uHz.z+3.14159,6.28318)-3.14159)*r, an=.13*r+.25; float k=smoothstep(an*1.15,an*.55,e)+.16*smoothstep(an*2.6,an*.8,e); if(k<.004) return vec3(0.); k*=mix(1.,texture2D(uHs,vec2(a/6.28318,r/120.)).r,smoothstep(4.5,1.,q.y))*smoothstep(2.6,6.,r)*smoothstep(116.,74.,r)*(1.5-.5*smoothstep(8.,46.,r)); return vec3(1.,.80,.48)*k*uHz.w; }`;
export function detailTex() { const n = 128, d = new Uint8Array(n * n * 4), P = [8, 16, 32, 64], h = {}, H = (i, j, p) => h[p + ':' + ((i + p) % p) + ':' + ((j + p) % p)] ??= Math.random(), sm = t => t * t * (3 - 2 * t), V = (x, y, p) => { const a = x * p, b = y * p, i = a | 0, j = b | 0, u = sm(a - i), v = sm(b - j); return (H(i, j, p) * (1 - u) + H(i + 1, j, p) * u) * (1 - v) + (H(i, j + 1, p) * (1 - u) + H(i + 1, j + 1, p) * u) * v; }; const cells = [...Array(26)].map(() => [Math.random(), Math.random()]);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = i / n, y = j / n; let f = 0, a = .5; for (const p of P) { f += V(x, y, p) * a; a *= .5; } let d1 = 9, d2 = 9; for (const c of cells) { let dx = Math.abs(x - c[0]), dy = Math.abs(y - c[1]); dx = Math.min(dx, 1 - dx); dy = Math.min(dy, 1 - dy); const q = Math.hypot(dx, dy) + (f - .47) * .06; if (q < d1) { d2 = d1; d1 = q; } else if (q < d2) d2 = q; } const k = (j * n + i) * 4; d[k] = f * 270; d[k + 1] = Math.max(0, 255 - (d2 - d1) * 5200); d[k + 2] = V(x, y, 4) * 255; d[k + 3] = 255; }
  const t = new T.DataTexture(d, n, n); t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return U.tex.value = t; }
const VEST = {
  brasa: 'float k=smoothstep(.55,1.,dt.g)*(.7+.5*sin(uT*2.+vO.y*9.))*smoothstep(.36,.56,dt2.r); diffuseColor.rgb*=mix(.62,.3,k); gl+=vec3(1.,.3,.06)*k*3.;',
  coral: 'float k=smoothstep(.42,.6,dt2.r); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.5,.06,.08)*(.35+mp.b*1.1),k*.6); mt*=1.-k*.9; rg=mix(rg,.75,k);',
  nacar: 'float f=dot(normalize(vNormal),normalize(vViewPosition)); vec3 ir=.55+.45*cos(6.28*(f*1.3+dt2.b*.5+vec3(0.,.33,.62))); diffuseColor.rgb=mix(diffuseColor.rgb,ir*.75+.12,.72); mt=mix(mt,.35,.7); rg=.22;',
  escarcha: 'float k=smoothstep(.25,.75,vWN.y*.6+dt.r*.75); diffuseColor.rgb=mix(diffuseColor.rgb*vec3(.65,.85,1.05),vec3(.62,.86,1.),k); rg=mix(rg,.28,k); gl+=vec3(.12,.38,.6)*smoothstep(.6,1.,dt.g)*1.1;',
  tormenta: 'float k=smoothstep(.36,.58,dt2.r)*smoothstep(.72,1.,dt.g)*step(.35,fract(sin(floor(uT*7.)*12.9+floor(vO.y*3.))*43.)); diffuseColor.rgb*=vec3(.62,.66,.85); gl+=vec3(1.,.86,.3)*k*3.2+vec3(.1,.16,.5)*smoothstep(.55,1.,dt.g)*smoothstep(.36,.58,dt2.r);',
  abisal: 'float k=smoothstep(.36,.58,dt2.r)*smoothstep(.6,1.,dt.g)*(.55+.45*sin(uT*1.4+vO.y*6.+vO.x*4.)); diffuseColor.rgb*=vec3(.26,.42,.42); rg=mix(rg,.3,.6); gl+=vec3(.08,1.,.62)*k*1.5;',
  dorado: 'float k=smoothstep(.3,.62,dt2.r+dt.g*.25); diffuseColor.rgb=mix(diffuseColor.rgb*.8,vec3(1.,.6,.17)*(.35+mp.b*.9),k*.85); mt=mix(mt,1.,k); rg=mix(rg,.26,k);',
};
// atlas de 34 materiales: normal, albedo y rugosidad
export async function loadAtlas(base, size = 512, onp) {
  const n = 34, d = new Uint8Array(size * size * 4 * n), cv = document.createElement('canvas'); cv.width = cv.height = size * 2; const x = cv.getContext('2d', { willReadFrequently: true });
  for (let k = 0; k < n; k++) { const im = new Image(); im.src = base + 'm' + k + '.webp'; await im.decode(); x.drawImage(im, 0, 0, size * 2, size * 2); const p = x.getImageData(0, 0, size * 2, size * 2).data, W = size * 2; for (let j = 0; j < size; j++) for (let i = 0; i < size; i++) { const o = (k * size * size + j * size + i) * 4, a = (j * W + i) * 4, b = ((j + size) * W + i) * 4; d[o] = p[a]; d[o + 1] = p[a + size * 4]; d[o + 2] = p[b]; d[o + 3] = p[b + size * 4]; } onp?.((k + 1) / n); }
  const t = new T.DataArrayTexture(d, size, size, n); t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return U.arr.value = t;
}
const TILE = 'float tl(int i){return i==0?.34:i==1?.16:i==2?.13:i==3?.15:i==4?.26:i==5?.22:i==6?.3:i==7?.1:i==8?.15:i==9?.32:i==10?.2:i==11?.12:i==12?.11:i<14?.34:i==23?1.3:i==24?2.4:i==25?.9:i==26?1.:i==27||i==33?1.:i==28?2.:i==29?2.4:i==30?1.:i==31?.7:i==32?.6:i==15?1.3:i==21?2.:2.9;}';
export function paint({ inst, vest, sway, glowK = 1, skel, hoja, mar } = {}) {
  const m = new T.MeshStandardMaterial({ vertexColors: true, envMap: U.env, envMapIntensity: .9 });
  m.onBeforeCompile = s => {
    // hojas de una sola lámina: la luz viene de la forma de la copa, no de qué cara se ve
    if (hoja) s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', T.ShaderChunk.normal_fragment_begin.replace(/normal \*= faceDirection;/g, ''));
    s.uniforms.uT = U.time; s.uniforms.uD = U.tex; s.uniforms.uA = U.arr; s.uniforms.uRim = U.rim; s.uniforms.uLM = U.lm; s.uniforms.uLb = U.lb; s.uniforms.uLk = U.lk; s.uniforms.uHz = U.hz; s.uniforms.uHs = U.hs; if (sway !== undefined) s.uniforms.uH = U.hv; if (skel) s.uniforms.uB = U.bones; if (mar) { s.uniforms.uMar = mar.mapa; s.uniforms.uMarOn = mar.on; }
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
attribute vec4 aM; varying vec2 vU; flat varying float vI; varying vec3 vM; varying vec3 vO; varying vec3 vWN; varying vec4 vF; uniform float uT; varying vec3 vL;${mar ? ' varying vec3 vMa;' : ''} uniform sampler2D uLM; uniform vec4 uLb; uniform float uLk; ${HAZ}
${skel ? `attribute vec4 aL; attribute vec4 iA; attribute vec4 iB; precision highp sampler2D; uniform highp sampler2D uB;
mat4 bn(int b,int f){ return transpose(mat4(texelFetch(uB,ivec2(b*3,f),0),texelFetch(uB,ivec2(b*3+1,f),0),texelFetch(uB,ivec2(b*3+2,f),0),vec4(0.,0.,0.,1.))); }
vec3 pj(int j,int f0,int f1){ return mix(texelFetch(uB,ivec2(45+j,f0),0).xyz,texelFetch(uB,ivec2(45+j,f1),0).xyz,iA.z); }
// tela: a cada altura rodea las piernas por fuera, como una lona tensa; por encima se recoge hacia la cintura y por debajo cuelga
void falda(inout vec3 p,inout vec3 n,int f0,int f1,float ho,vec3 u){ vec3 H=pj(0,f0,f1);
// cuelga a plomo aunque la cadera se incline
vec3 l=p-H,v=cross(u,vec3(0.,1.,0.)),l2=l*u.y+cross(v,l)+v*dot(v,l)/(1.+max(u.y,-.5)),n2=n*u.y+cross(v,n)+v*dot(v,n)/(1.+max(u.y,-.5)); float de=smoothstep(.25,.7,u.y),cu=smoothstep(0.,.32,-l2.y)*de; p=H+mix(l,l2,cu); n=normalize(mix(n,n2,cu)); vec2 q=p.xz-H.xz; float r=length(q),R=0.,yw=H.y+.06; vec2 d=q/max(r,1e-3);
for(int j=1;j<9;j++){ int t=(j-1)%4; vec3 k=pj(j,f0,f1); float a=dot(k.xz-H.xz,d)+(t==0?.105:t==1?.085:.095)+ho; float g=p.y>k.y?clamp((yw-p.y)/max(yw-k.y,.08),0.,1.):1.-.30*smoothstep(0.,.55,k.y-p.y); R=max(R,a*sqrt(g)); }
R+=.024*sin(atan(d.y,d.x)*11.+p.y*2.)*cu*step(.01,R); float e=max(0.,R-r)*de; p.xz+=d*e; p.y=max(p.y,.03); float s=sign(dot(n.xz,d)+1e-4); n=normalize(mix(n,s*vec3(d.x,.2,d.y),clamp(e*3.,0.,.6))); }
void anim(inout vec3 p,inout vec3 n){ int a=int(aL.x+.5),b=int(aL.y+.5),f0=int(iA.x+.5),f1=int(iA.y+.5); mat4 m=bn(a,f0)*(1.-iA.z)+bn(a,f1)*iA.z; if(aL.z>.01) m=m*(1.-aL.z)+(bn(b,f0)*(1.-iA.z)+bn(b,f1)*iA.z)*aL.z; p=(m*vec4(p,1.)).xyz; n=normalize(mat3(m)*n); if(aL.w>20.2&&aL.w<20.5) p=mix(p,pj(0,f0,f1),smoothstep(.25,.7,normalize(bn(0,f0)[1].xyz).y)); // muslo bajo una falda: se recoge en la cadera salvo tumbado
 if(aL.w>20.5) falda(p,n,f0,f1,aL.w-21.,normalize(m[1].xyz)); }` : inst ? `attribute vec4 aL; attribute vec4 iA; attribute vec4 iB;
void rX(inout vec3 p,float a){float c=cos(a),s=sin(a);p.yz=vec2(p.y*c-p.z*s,p.y*s+p.z*c);} void rY(inout vec3 p,float a){float c=cos(a),s=sin(a);p.xz=vec2(p.x*c+p.z*s,-p.x*s+p.z*c);} void rZ(inout vec3 p,float a){float c=cos(a),s=sin(a);p.xy=vec2(p.x*c-p.y*s,p.x*s+p.y*c);}
void anim(inout vec3 p,inout vec3 n){ float k=aL.w,ph=iA.x,mv=iA.y,at=iA.z,sd=iA.w; vec3 q=p-aL.xyz; float w=at>0.?smoothstep(0.,.75,at)*(1.-smoothstep(.78,1.,at)):0., hit=smoothstep(.75,.9,at)*(1.-smoothstep(.95,1.2,at));
if(k>.5&&k<1.5){float a=sin(ph)*.75*mv;rX(q,a);rX(n,a);} else if(k<2.5&&k>1.5){float a=-sin(ph)*.75*mv;rX(q,a);rX(n,a);}
else if(k<3.5&&k>2.5){float a=-sin(ph)*.5*mv-w*2.3+hit*.9;rX(q,a);rX(n,a);} else if(k<4.5&&k>3.5){float a=sin(ph)*.45*mv-w*.7;rX(q,a);rX(n,a);}
else if(k<5.5&&k>4.5){float a=sin(ph*.5+sd)*.12-w*.35+hit*.3;rX(q,a);rX(n,a);rY(q,sin(uT*1.3+sd)*.12);}
else if(k<6.5&&k>5.5){float l=length(q);q.x+=sin(uT*2.6+sd+l*3.2)*l*.22;q.z+=cos(uT*2.1+sd+l*2.7)*l*.2;}
else if(k<7.5&&k>6.5){float a=w*.75+.06*sin(uT*3.+sd);rX(q,a);rX(n,a);}
else if(k<9.5&&k>7.5){float g=k<8.5?1.:-1.;float a=sin(ph*1.6+aL.z*6.+(g>0.?0.:3.1))*.38*mv;rY(q,a);q.y+=max(0.,cos(ph*1.6+aL.z*6.+(g>0.?0.:3.1)))*.14*mv;}
else if(k<10.5&&k>9.5){float a=-w*.9+hit*.5+sin(uT*2.+sd)*.08;rX(q,a);rX(n,a);}
else if(k<11.5&&k>10.5){q.x+=sin(uT*3.+ph*1.5+sd+q.z*2.4)*.26*(.3+smoothstep(-.2,-2.5,q.z)*1.2);}
else if(k>17.05){ // pulgar de pinza: 17 + escala/10. Gira en su bisagra y luego sigue al brazo
float K=(k-17.)*10.;vec3 j=vec3(0.,.045,.55)*K;float b=-.10-w*.62+hit*.30-.10*max(0.,sin(uT*1.7+sd))*max(0.,sin(uT*5.3+sd));q-=j;rX(q,b);rX(n,b);q+=j;float a=-w*.9+hit*.5+sin(uT*2.+sd)*.08;rX(q,a);rX(n,a);}
else if(k>14.5&&k<16.5){ // víbora: 15 cuerpo, 16 tapa de la cabeza (abre la boca y sigue al cuerpo). La onda va con la distancia recorrida, así el cuerpo pasa por donde pasó la cabeza
float de=max(0.,-at),vi=1.-de; if(k>15.5){float a=-(w*.55+hit*.35);vec3 j=vec3(0.,.33,.2);q-=j;rX(q,a);rX(n,a);q+=j;}
float z=q.z,cu=smoothstep(.55,-.75,z),K=3.5+w*1.6-hit*1.6,f=K*z+ph*1.67+sd,A=(.09+.17*cu)*(1.+w*.75-hit*.75),cz=1.-w*.22+hit*.1;
float dx=A*sin(f)+.035*cu*sin(uT*1.1+sd+z*1.7)*vi, sl=A*K*cos(f); q.x+=dx; q.z=(z+.5)*cz-.5-w*.16+hit*.22;
float cue=exp(-pow((z-.32)/.34,2.)); q.y+=cue*(w*.20-hit*.12+.018*sin(uT*1.6+sd)*vi)-de*.27*exp(-pow((z-.318)/.24,2.));
float an=atan(sl)*.8,ca=cos(an),sa=sin(an); n=vec3(n.x*ca+n.z*sa,n.y,-n.x*sa+n.z*ca); }
else if(k<12.5&&k>11.5){q*=1.+.1*sin(uT*2.4+sd);}
else if(k>12.5&&k<14.5){float g=k<13.5?1.:-1.,a=g*(.35+.75*sin(uT*13.+sd*3.)),c=cos(a),s=sin(a);q.xy=vec2(q.x*c-q.y*s,q.x*s+q.y*c);n.xy=vec2(n.x*c-n.y*s,n.x*s+n.y*c);}
p=q+aL.xyz; if(k>14.5&&k<17.)return; if(k<.5||k>2.5){float b=w*.22-hit*.3; p.z-=b*p.y*.5;} p.y+=abs(sin(ph))*.05*mv; }` : ''}`)
      .replace('#include <beginnormal_vertex>', inst ? 'vec3 objectNormal=normal; vec3 aP=position; anim(aP,objectNormal);' : '#include <beginnormal_vertex>')
      .replace('#include <begin_vertex>', (skel ? 'vec3 transformed=aP; transformed.y-=smoothstep(.5,1.,iB.z)*.35;' : inst ? 'vec3 transformed=aP; float dd=iB.z; if(dd>0.){transformed.y*=1.-dd*.75;transformed.xz*=1.+dd*.35;}' : '#include <begin_vertex>') + `
vM=aM.xyz; vI=aM.w; vU=uv; vO=position; ${inst ? 'vF=vec4(iB.x,iB.y,iB.z,iB.w);' : sway !== undefined ? 'vF=vec4(0.,0.,0.,smoothstep(-.6,-2.2,(modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).y));' : 'vF=vec4(0.);'} ${sway ? 'vec4 wp0=instanceMatrix*vec4(0.,0.,0.,1.); float sw=max(0.,position.y-.2); transformed.x+=sin(uT*1.1+wp0.x*.7+wp0.z*.4)*sw*sw*' + sway + ';' : ''}
mat3 wm=mat3(modelMatrix)${inst || sway !== undefined ? '*mat3(instanceMatrix)' : ''}; vWN=normalize(wm*objectNormal);
${mar ? 'vMa=(modelMatrix*instanceMatrix*vec4(transformed,1.)).xyz;' : ''}
vL=vec3(0.); if(uLk>0.){ vec4 wl=modelMatrix*${inst || sway !== undefined ? 'instanceMatrix*' : ''}vec4(transformed,1.); vec2 lu=(wl.xz-uLb.xy)*uLb.zw; vec3 l0=texture2D(uLM,lu).rgb,lq=vec3(.5,.4,.1); float a0=dot(l0,lq); vec3 dl=normalize(vec3((dot(texture2D(uLM,lu+vec2(uLb.z*.8,0.)).rgb,lq)-a0)*5.,.16,(dot(texture2D(uLM,lu+vec2(0.,uLb.w*.8)).rgb,lq)-a0)*5.)); vL=l0*l0*(.35+1.1*max(0.,dot(vWN,dl)))*exp(-max(0.,wl.y-.9)*.55)*uLk; if(uHz.w>.01) vL+=luzHaz(wl.xyz)*(.25+.95*max(0.,dot(vWN,normalize(vec3(uHz.x-wl.x,3.,uHz.y-wl.z))))); }`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', 'precision mediump sampler2DArray;\n#include <common>\nvarying vec2 vU; flat varying float vI; uniform sampler2DArray uA; vec4 mp; ' + TILE + '\nvarying vec3 vM; varying vec3 vO; varying vec3 vWN; varying vec4 vF; varying vec3 vL; uniform float uT; uniform sampler2D uD; uniform vec3 uRim; float mt,rg; vec3 gl;' + (sway !== undefined ? ' uniform vec3 uH;' : '') + (mar ? ' varying vec3 vMa; uniform vec4 uLb; ' + mar.ola : ''))
      .replace('#include <color_fragment>', `#include <color_fragment>
${sway !== undefined ? 'if(uH.z<0.&&vViewPosition.z<-uH.z-.9){ float o=length(-vViewPosition.xy/vViewPosition.z+uH.xy/uH.z); o=smoothstep(.19,.07,o)*.86; if(o>fract(52.98*fract(dot(floor(gl_FragCoord.xy),vec2(.0671,.00584))))) discard; }' : ''}
vec3 an=abs(vWN); vec2 uv0=an.y>max(an.x,an.z)?vO.xz:an.x>an.z?vO.zy:vO.xy; vec4 dt=texture2D(uD,uv0*2.5+vO.y*.1), dt2=texture2D(uD,uv0*.5+.3);
int mi=int(vI+.5); vec2 mu=vU/tl(mi); if(mi==12) mu=mu.yx; mp=texture(uA,vec3(mu,float(mi))); if(mi==27||mi==33){ if(mp.a<.42) discard; if(mi==33){ vec2 hb=fract(vU); if(hb.x<.5&&hb.y>.5&&mp.b>.62) diffuseColor.rgb=mix(vec3(.55,.035,.05),vec3(.75,.30,.05),step(.5,fract(vM.x*0.+hb.x*3.1))); } mp.a=.62; } mt=vM.x; rg=clamp(vM.y+(mp.a-.5)*.75,.14,1.); float gz=max(vM.z,0.); gl=diffuseColor.rgb*gz*${(2.2 * glowK).toFixed(2)}; diffuseColor.rgb*=mp.b*mp.b*1.75*(.78+dt.r*.44); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.5,.62,.55),(1.-smoothstep(.25,.5,dt2.b))*.35*(1.-gz));
if(vM.z<-.5){ vec4 ck=texture2D(uD,uv0*1.15+vO.y*.07); float c0=ck.g*smoothstep(.34,.52,dt2.r); if(vM.z>-1.5){ float h=smoothstep(.62,1.,c0),w0=smoothstep(0.,.75,ck.g)*smoothstep(.3,.55,dt2.r); gl=vec3(1.,.2,.02)*w0*.5+mix(vec3(1.3,.32,.03),vec3(1.9,1.1,.35),h)*h*(1.5+.5*sin(uT*1.8+vO.y*5.)); } else if(vM.z<-3.5){ vec2 q=vO.xz; vec2 f=vec2(texture2D(uD,q*.13+uT*.010).r,texture2D(uD,q*.13-uT*.012+.4).r)-.5; float e=texture2D(uD,q*.62+f*.5).r,a=texture2D(uD,q*.17+f*.35+uT*.008).r,b=texture2D(uD,q*.27+f*.45+uT*.006).g,b2=texture2D(uD,q*.61+f*.3-uT*.005+.3).g; float cr=smoothstep(.34,.45,a+(e-.5)*.42); vec3 hot=mix(vec3(1.25,.20,.02),vec3(2.0,.78,.12),smoothstep(.40,.24,a+(e-.5)*.3)); diffuseColor.rgb=vec3(.05,.032,.03)*(.5+e); rg=.8; mt=0.; gl=hot*(1.-cr)+(vec3(1.9,.42,.05)*pow(b,5.)+vec3(1.2,.2,.02)*pow(b2,7.)*.7)*cr; }
else if(vM.z>-2.5){ float st=smoothstep(.74,.86,texture2D(uD,uv0*3.7).r)*(.6+.6*sin(uT*2.+vO.y*30.+vO.x*17.)); gl=vec3(.75,.88,1.)*max(st,0.)*2.4+mix(vec3(.16,.05,.42),vec3(.05,.22,.5),dt2.b)*smoothstep(.4,.62,dt2.r)*.55+vec3(.4,.3,1.)*smoothstep(.8,1.,c0)*.9; } else { float h=smoothstep(.7,.95,c0); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.95,.58,.16),h); mt=mix(mt,.9,h); rg=mix(rg,.25,h); gl=vec3(.9,.5,.12)*h*.35; } }
${vest ? VEST[vest] : ''}
${mar ? `if(uMarOn>.5&&vMa.y<1.1){ // piedra bañada: la ola sube por la cara, escurre en hilos y deja la franja mojada
 vec4 mr=texture2D(uMar,(vMa.xz-uLb.xy)*uLb.zw); float ag=mr.a; if(ag>.02){ vec2 o=ola(vMa.xz,uT); float ex=mr.g, n1=texture2D(uD,vMa.xz*.55+vMa.y*.21).r, n2=texture2D(uD,vec2((vMa.x+vMa.z)*.9,vMa.y*.22-uT*.05)).r;
 float ni=-.26+alza(o)*.055+sube(o)*.30*mr.b, su=smoothstep(0.,.045,o.x)*exp(-o.x*3.6)*o.y*(.12+.75*ex), y=vMa.y-ni;
 float mo=smoothstep(.26+.66*ex+.35*(n1-.4),-.02+.45*ex*exp(-o.x*1.1)*o.y,y)*ag;
 diffuseColor.rgb*=mix(vec3(1.),vec3(.30,.33,.33),mo); diffuseColor.rgb=mix(diffuseColor.rgb,diffuseColor.rgb*vec3(.62,.86,.48),smoothstep(.22,.0,y+(n1-.45)*.4)*.7*ag); rg=mix(rg,.40,mo);
 float ho=su*(.55+1.1*n1), sa=smoothstep(ho,ho-.16,y)*step(.004,su)*smoothstep(.30,.62,n2+su*.75-y*.25), hi=smoothstep(.60,.74,n2)*smoothstep(ho+.45*ex,.0,y)*exp(-o.x*2.2)*ex*o.y*.55, bo=smoothstep(.075,.0,abs(y-.02)+(n1-.42)*.10)*.5;
 float bl=clamp(max(sa*(.62+.33*n1),max(hi,bo)),0.,1.)*ag; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.82,.90,.92),bl); rg=mix(rg,.6,bl); } }` : ''}
if(vF.y>0.){diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.42,.72,.95)*(.22+2.2*dot(diffuseColor.rgb,vec3(.33))),.8*vF.y);rg=mix(rg,.2,vF.y);gl+=vec3(.05,.16,.25)*vF.y;}`)
      .replace('#include <normal_fragment_maps>', `{ vec2 nn=(mp.xy*2.-1.)*1.25; vec3 q0=dFdx(-vViewPosition),q1=dFdy(-vViewPosition); vec2 s0=dFdx(vU),s1=dFdy(vU); vec3 N=normal, q1p=cross(q1,N), q0p=cross(N,q0); vec3 Tt=q1p*s0.x+q0p*s1.x, Bb=q1p*s0.y+q0p*s1.y; float dd=max(dot(Tt,Tt),dot(Bb,Bb)); float k=dd==0.?0.:inversesqrt(dd); normal=normalize(Tt*(nn.x*k)+Bb*(nn.y*k)+N*sqrt(max(.1,1.-dot(nn,nn)*.6))); }`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=rg;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=mt;')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
float fr=pow(1.-clamp(dot(normalize(vNormal),normalize(vViewPosition)),0.,1.),3.); totalEmissiveRadiance+=diffuseColor.rgb*(1.-mt*.55)*vL; totalEmissiveRadiance+=gl+uRim*fr*(${sway !== undefined ? 'mi>=0?(mi==27||mi==33?0.:.09):' : ''}${skel ? 'mi==2?.22:' : ''}mi>=14?.12:mi==5?.4:(mi==7||mi==12)?.6*clamp(dot(diffuseColor.rgb,vec3(1.6)),.06,1.):1.)*(.28+.3*max(0.,vWN.y)); totalEmissiveRadiance=mix(totalEmissiveRadiance,vec3(.95,.8,.66),vF.x*.32);
${inst ? 'if(vF.z>0.){ if(dt.r+.02<vF.z) discard; totalEmissiveRadiance+=vec3(.1,.7,.7)*smoothstep(.14,0.,dt.r-vF.z)*1.6; } if(vF.w>0.){ vec3 ec=vF.w<1.5?vec3(.25,.5,1.):vec3(1.,.72,.15); totalEmissiveRadiance+=ec*fr*1.6; }' : ''}`);
    // lo que flota en el vacío se pierde hacia el color del cielo y sin borrarse del todo: con la niebla de la zona quedaba una silueta plana de otro color
    if (sway !== undefined) { s.uniforms.uCi = U.ci; s.fragmentShader = s.fragmentShader.replace('uniform vec3 uH;', 'uniform vec3 uH; uniform vec4 uCi;').replace('#include <fog_fragment>', '#ifdef USE_FOG\nfloat vz=vF.w*uCi.w; gl_FragColor.rgb=mix(gl_FragColor.rgb,mix(fogColor,uCi.rgb,vz),smoothstep(fogNear,fogFar,vFogDepth)*(1.-.4*vz));\n#endif'); }
  };
  m.customProgramCacheKey = () => ['p', inst ? 1 : 0, vest || '', sway ?? 'n', glowK, skel ? 1 : 0, hoja ? 1 : 0, mar ? 1 : 0].join(); return m;
}

// sombra de lo que lleva hojas recortadas: sin esto cada ramillete proyectaría un cuadrado
let SO; export const sombra = () => { if (SO) return SO; SO = new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking }); SO.onBeforeCompile = s => { s.uniforms.uA = U.arr; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aM; varying vec3 vH;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvH=vec3(uv,aM.w);').replace('void main() {', '#ifndef USE_UV\nattribute vec2 uv_;\n#endif\nvoid main() {').replace('#ifndef USE_UV\nattribute vec2 uv_;\n#endif\n', ''); s.fragmentShader = s.fragmentShader.replace('#include <common>', 'precision mediump sampler2DArray;\n#include <common>\nuniform sampler2DArray uA; varying vec3 vH;').replace('#include <map_fragment>', '#include <map_fragment>\nif(((vH.z>26.5&&vH.z<27.5)||vH.z>32.5)&&texture(uA,vec3(vH.xy,floor(vH.z+.5))).a<.4) discard;'); }; return SO; };
