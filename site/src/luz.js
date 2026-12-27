// «Luz nueva» (prototipo): luz indirecta horneada al entrar en la zona, bruma por altura teñida hacia el sol, hojas y telas a contraluz,
// nubes que tapan el sol, rayos entre las copas y reflejos propios de cada zona. Con el interruptor apagado nada de esto toca los sombreadores.
// Principios sacados de la documentación de Decima (Guerrilla): la indirecta se precalcula y la directa se compone encima; la bruma es una
// solución analítica con dos luces, la del sol y la del cielo. Aquí casi todo va por vértice, para que al píxel no le cueste.
import * as T from '../lib/three.module.js';
import { hex } from './geo.js';
import { por } from './zonas/index.js';
const sst = (a, b, v) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
// lo que cambia en cada bioma sobre su LOOK; lo que no se diga sale de `luzDe`
// pe: cuánta luz de cielo de más reciben los personajes, para que se lean
// lo: cuánto queda de la luz horneada de velas y lámparas
// na/ns: bruma del lado del cielo y del lado del sol. nk: densidad por altura, metros en que se deshace, dónde empieza, densidad por distancia
// nb: cuánto tapan las nubes. reb: fuerza del rebote. tr: luz a través de hojas y telas. con: contraluz. va: luz que devuelve el vacío. al: tinte de las luces altas
export const LUZ = {
  jardin: { so: [-11, 8.2, -7], sun: '#ffbf78', si: 9.5, hemi: ['#8c98f4', '#7d6f8c'], hi: 1.9, re: .35, li: 2, lo: .8, ex: 1.25, gr: [.94, .95, 1.14], al: [1.04, 1, .94], sat: 1.14, vi: .75,
    na: [.44, .36, .66], ns: [1.0, .62, .44], nk: [.012, 2.6, 15, .008], nb: .62, pe: 1.45, reb: 1.3, tr: 1.1, con: .15, va: [.80, .52, .72], rayos: .10, cielo: { ce: [.30, .36, .85], ho: [1.0, .62, .55], su: [.30, .26, .20], sol: [9, 5.4, 2.8] } },
  camposanto: { so: [7, 9.5, -8], sun: '#cddcf4', si: 6.6, hemi: ['#7696b0', '#3c3e3a'], hi: 2.5, re: .4, li: 9, lo: .55, ex: 1.3, gr: [.90, 1.0, 1.10], al: [1, 1, .99], sat: 1.12, vi: .85,
    na: [.036, .074, .096], ns: [.17, .27, .33], nk: [.075, 1.3, 12.5, .010], nb: .55, pe: 2.4, reb: 1.2, tr: .8, con: .20, va: [.02, .03, .05], rayos: 0, cielo: { ce: [.06, .11, .20], ho: [.13, .20, .26], su: [.03, .03, .03], sol: [2.8, 3.4, 4.2] } },
  // ---- acto I: mañana fría que se va calentando, siempre con sombra azul para que el oro no lo tiña todo ----
  paramo: { sat: 1.0, sun: '#ffdfb8', si: 7.8, hemi: ['#8fa8e0', '#5c5048'], hi: 2.0, ex: 1.18, gr: [.97, .99, 1.04], na: [.25, .28, .40], ns: [.82, .55, .34], nk: [.022, 2.2, 14, .009], nb: .6, rayos: 0 },
  portazgo: { sun: '#f6e0b8', si: 6.6, hemi: ['#86acd2', '#4a4a44'], hi: 2.2, ex: 1.12, gr: [.94, 1, 1.05], na: [.24, .33, .42], ns: [.64, .60, .50], nk: [.030, 2.4, 14, .010], nb: .75 },
  barbecho: { sun: '#ffdcaa', si: 8.2, hemi: ['#86a0ea', '#50443a'], hi: 2.3, ex: 1.14, gr: [.95, 1.0, 1.05], al: [1.02, 1, .96], sat: .94, na: [.30, .30, .46], ns: [.98, .66, .40], nk: [.016, 2.2, 15, .008], nb: .6, tr: 1.2 },
  aldea: { sat: 1.02, sun: '#ffd2a4', si: 7.8, hemi: ['#8ea6dc', '#4c4848'], hi: 2.0, ex: 1.18, gr: [.99, 1.0, 1.02], na: [.17, .23, .36], ns: [.74, .54, .42], nk: [.030, 1.8, 14, .009], nb: .5, li: 6 },
  cereria: { sat: 1.0, sun: '#ffe4c0', si: 4.8, hemi: ['#7484c8', '#40342c'], hi: 2.3, ex: 1.16, gr: [.97, .99, 1.03], na: [.055, .045, .075], ns: [.36, .20, .085], nk: [.040, 1.5, 13, .010], nb: .45, lo: .42, li: 8, pe: 1.8 },
  // ---- acto II ----
  cala: { reb: .55, sun: '#ffeecb', si: 4.9, hemi: ['#78bcff', '#d8b884'], hi: 1.15, ex: .96, gr: [.98, 1.0, 1.04], na: [.30, .56, .74], ns: [.72, .74, .70], nk: [.002, 2, 18, .005], nb: .5, lo: .8, pe: 1.3, tr: 1.2, vi: .7 },
  lonja: { sun: '#ffd49a', si: 7.6, hemi: ['#86b6d6', '#5a544a'], hi: 2.2, ex: 1.14, gr: [.97, 1, 1.04], na: [.17, .26, .33], ns: [.72, .56, .38], nk: [.030, 1.8, 14, .009], nb: .6, li: 6 },
  faro: { sat: 1.0, sun: '#a8c8f4', si: 4.8, hemi: ['#7ea0cc', '#2e3238'], hi: 2.9, ex: 1.36, gr: [.93, 1, 1.09], na: [.030, .062, .105], ns: [.10, .18, .27], nk: [.055, 1.5, 13, .010], nb: .5, lo: .8, li: 11, pe: 1.9 },
  pecios: { sat: .98, sun: '#ffb27e', si: 8.4, hemi: ['#7694e4', '#383240'], hi: 2.2, ex: 1.2, gr: [.94, 1.0, 1.06], na: [.13, .17, .32], ns: [.80, .47, .32], nk: [.030, 1.8, 14, .009], nb: .6, li: 6 },
  almacen: { sun: '#ffdc98', si: 7.0, hemi: ['#a4a0c4', '#6a5436'], hi: 1.8, ex: 1.02, gr: [1.0, 1, 1.0], na: [.30, .24, .24], ns: [1.0, .74, .42], nk: [.022, 2.0, 14, .008], nb: .4 },
  salinas: { sun: '#ffe2b4', si: 4.6, hemi: ['#96ccf2', '#8a969c'], hi: 1.7, ex: .98, gr: [.98, 1, 1.03], na: [.36, .52, .66], ns: [.94, .80, .62], nk: [.014, 1.6, 15, .009], nb: .6, li: 4, vi: .75, pe: 1.3 },
  // ---- acto III ----
  esquila: { sun: '#ffeac0', si: 7.6, hemi: ['#a8c4ff', '#9a9478'], hi: 2.0, ex: .98, gr: [.99, 1, 1.03], na: [.52, .66, .88], ns: [1.0, .92, .76], nk: [.010, 2.2, 16, .007], nb: .65, va: [.80, .84, .92], pe: 1.3, vi: .7, li: 2 },
  costillar: { lo: .5, sun: '#ffe0b6', si: 7.0, hemi: ['#8c88d8', '#4a3c30'], hi: 2.1, ex: 1.12, gr: [.98, .99, 1.04], na: [.11, .10, .17], ns: [.60, .41, .26], nk: [.040, 1.8, 13, .010], nb: .7 },
  // ---- acto IV ----
  ceniza: { sun: '#dcdcec', si: 5.6, hemi: ['#7a90d4', '#5a2418'], hi: 2.4, ex: 1.55, na: [.075, .050, .070], ns: [.30, .13, .09], nk: [.050, 1.6, 13, .010], nb: .4, lo: .9, li: 7, pe: 1.9 },
  fosa: { sat: 1.0, sun: '#a4d2ec', si: 4.8, hemi: ['#4e98c4', '#2c2444'], hi: 2.8, ex: 1.36, na: [.018, .052, .080], ns: [.055, .17, .22], nk: [.070, 1.5, 12.5, .011], nb: .4, lo: .8, li: 13, pe: 2.1 },
  cosmos: { sat: .96, sun: '#f4e8ff', si: 5.2, hemi: ['#8f9cd0', '#342e46'], hi: 2.4, ex: 1.24, gr: [.98, .99, 1.04], na: [.045, .030, .115], ns: [.26, .16, .42], nk: [.016, 2.2, 15, .008], nb: 0, va: [.10, .07, .22], lo: .8, li: 8, pe: 1.8 },
  // ---- solo en contratos ----
  playa: { sun: '#ffd09a', si: 8.0, hemi: ['#80b2e2', '#4a4034'], hi: 2.0, ex: 1.12, na: [.15, .25, .33], ns: [.74, .55, .38], nk: [.026, 1.9, 14, .009], nb: .6 },
  coral: { sun: '#ffd2b4', si: 5.4, hemi: ['#6cc8dc', '#5a3444'], hi: 2.2, ex: 1.2, na: [.075, .17, .23], ns: [.42, .38, .38], nk: [.040, 1.7, 13, .010], nb: .5 },
};
Object.assign(LUZ, por('luz'));
// valores de una zona: los suyos y, para lo que no diga, los de la casa. En los pueblos manda la dirección del sol de cada uno (`SOLP`)
const BASE = { re: .35, lo: .7, ex: 1.12, gr: [1, 1, 1.02], al: [1, 1, .98], sat: 1.1, vi: .85, nk: [.03, 2, 14, .009], nb: .5, pe: 1.5, reb: 1.25, tr: 1, con: .16, va: [.03, .04, .06], rayos: 0 };
export function luzDe(z, L0) {
  const q = LUZ[z.b]; if (!q) return null; const Q = { ...BASE, ...q }; if (z.hub || !Q.so) Q.so = L0.so; if (z.hub) Q.nb *= .45; const h = hex(Q.hemi[0]), s = hex(Q.sun);
  Q.cielo ||= { ce: h.map(v => v * .30 * Q.hi / 2), ho: Q.ns.map((v, i) => v * .55 + Q.na[i] * .45), su: hex(Q.hemi[1]).map(v => v * .8), sol: s.map(v => v * Q.si * .85) }; Q.li ??= L0.li ?? 6; Q.k = z.b + (z.hub ? 'p' : ''); return Q;
}
// estado y datos que comparten todos los materiales
export const LZ = { on: 0, nivel: 1, corta: 1, mats: new Set(), li: { value: null }, ln: { value: new T.Vector4(0, 1, 1, 0) }, le: { value: 1 }, na: { value: new T.Vector3() }, ns: { value: new T.Vector3() }, nk: { value: new T.Vector4() }, nd: { value: new T.Vector3(0, 1, 0) }, nu: { value: 0 }, pe: { value: 1 } };
export const clave = () => LZ.on ? 'L' + LZ.nivel + (LZ.corta ? 'c' : '') : '';
export const apunta = m => { LZ.mats.add(m); m.addEventListener('dispose', () => LZ.mats.delete(m)); return m; };
export function pon(on, nivel) { if (LZ.on === on && LZ.nivel === nivel) return; LZ.on = on; LZ.nivel = nivel; for (const m of LZ.mats) m.needsUpdate = true; }
export const refleja = t => { for (const m of LZ.mats) if (m.envMap !== t) m.envMap = t; };
const NUBE = 'float nube(vec2 p,float t){ return smoothstep(.27,.47,textureLod(uD,p*.0135+t*vec2(.0030,.0018),2.).r*.8+textureLod(uD,p*.031-t*vec2(.0012,.0026),2.).r*.2); }';
// Los datos se dan siempre, también con la luz apagada: three guarda un solo juego por material, y si se preparó sin ellos, al volver a encenderla se quedaban los de la zona anterior
export const datos = s => Object.assign(s.uniforms, { uLI: LZ.li, uLn: LZ.ln, uLe: LZ.le, uNa: LZ.na, uNs: LZ.ns, uNk: LZ.nk, uNd: LZ.nd, uNu: LZ.nu, uPe: LZ.pe });
// añade la luz a un material ya preparado por mat.js o por el suelo. q: suelo, hoja, heroe, skel, inst
export function viste(s, q) {
  const n = LZ.nivel;
  let v = s.vertexShader, f = s.fragmentShader; const pers = q.skel || q.inst || q.heroe;
  v = v.replace('#include <fog_pars_vertex>', `varying vec4 vNb; varying vec4 vLi; varying float vNu; uniform sampler2D uLI; uniform vec4 uLn,uNk; uniform float uLe,uNu,uPe; uniform vec3 uNa,uNs,uNd;${/uniform float uT;/.test(v) ? '' : ' uniform float uT;'}${/uniform vec4 uLb;/.test(v) ? '' : ' uniform vec4 uLb;'} uniform sampler2D uD; ${NUBE}`)
    .replace('#include <fog_vertex>', `vNb=vec4(0.); vLi=vec4(0.,0.,0.,1.); vNu=1.;
if(uLn.x>.5){ vec3 wp=worldPosition.xyz, vd=wp-cameraPosition; float ds=length(vd); vd/=ds; vec3 wn=${q.suelo ? 'normalize(normal)' : 'vWN'};
 // bruma: columna de aire que se espesa hacia abajo, más la distancia; del lado del sol se tiñe con su color
 float y=max(wp.y,-6.), od=uNk.x*uNk.y*(exp(-y/uNk.y)-exp(-cameraPosition.y/uNk.y))/max(.16,-vd.y)*smoothstep(uNk.z,uNk.z+13.,ds)+uNk.w*max(0.,ds-uNk.z);
 float a=(1.-exp(-od))*.9, ph=dot(normalize(vd.xz+1e-4),normalize(uNd.xz))*.5+.5; vNb=vec4(mix(uNa,uNs,ph*ph)*a,a);
 // indirecta: se mira hacia donde apunta la cara, así cada lado recibe lo que tiene enfrente
 vec2 lu=(wp.xz+wn.xz*${q.suelo ? '0.' : '.95'}-uLb.xy)*uLb.zw; vec4 li=texture2D(uLI,lu); float vi=.26+.74*li.a; ${q.suelo ? '' : 'vi=mix(vi,1.,smoothstep(.6,4.5,wp.y)*.85);'}
 vec3 e=li.rgb*li.rgb*uLe; float ab=.5-.5*wn.y; vLi=vec4(e*3.1416*uLn.y*((1.-vi)*.9+ab*(${q.suelo ? '.3' : '1.-.55*smoothstep(0.,5.,wp.y)'})),${q.suelo ? 'vi' : `vi*${pers ? 'uPe*' : ''}mix(${pers ? '.80' : '.50'},1.,smoothstep(-.05,${pers ? '.8' : '1.2'},wp.y))`});
 ${n || q.suelo ? 'vNu=mix(1.,nube(wp.xz,uT),uNu);' : ''} }`);
  const B = T.ShaderChunk.lights_fragment_begin, i0 = B.indexOf('#if ( NUM_DIR_LIGHTS > 0 )'), i1 = B.indexOf('#if ( NUM_RECT_AREA_LIGHTS > 0 )'), RD = 'RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );';
  // las luces de efectos apagadas no se calculan; la de contra pasa a ser difusa y barata, y ese hueco paga lo nuevo
  const antes = B.slice(0, i0).replace(RD, `if(directLight.visible){ ${RD} }`);
  const sol = B.slice(i0, i1).replace('i < NUM_DIR_LIGHTS;', 'i < 1;').replace(RD, `directLight.color*=vNu; solC=directLight.color; solD=directLight.direction; ${RD}`);
  const tela = q.suelo ? '0.' : q.hoja ? '(mi==27||mi==33?1.:0.)' : q.heroe || q.skel ? '(mi==2||mi==34?.55:0.)' : '0.';
  const tras = n && tela !== '0.' ? `{ float tl=${tela}*uLn.w; if(tl>0.){ float bk=saturate(${q.hoja ? '.62-.62*' : '-'}dot(geometryNormal,solD)), fw=pow(saturate(dot(geometryViewDir,-normalize(solD+geometryNormal*.4))),3.); vec3 cl=diffuseColor.rgb*(.75+.9*diffuseColor.rgb/(max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b))+.02)); reflectedLight.directDiffuse+=cl*${q.hoja ? 'mix(directionalLights[0].color*vNu,solC,.55)*(bk*.13+fw*.3)' : 'solC*(bk*.22+fw*.55)'}*tl; } }` : '';
  const con = n && !q.suelo ? `reflectedLight.directDiffuse+=solC*fr*uLn.z*${q.heroe ? '1.5' : pers ? '1.5' : q.hoja ? '0.' : '.30'}*(.25+.75*saturate(dot(geometryNormal,solD)*.6+.4))*(.35+diffuseColor.rgb);` : '';
  f = f.replace('#include <fog_pars_fragment>', 'varying mediump vec4 vNb; varying mediump vec4 vLi; varying mediump float vNu; uniform vec4 uLn;\n#ifdef USE_FOG\nuniform vec3 fogColor; uniform float fogNear,fogFar;\n#endif')
    .replace('#include <fog_fragment>', 'if(uLn.x>.5) gl_FragColor.rgb=gl_FragColor.rgb*(1.-vNb.a)+vNb.rgb;\n#ifdef USE_FOG\nelse gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,smoothstep(fogNear,fogFar,vViewPosition.z));\n#endif')
    .replace('#include <lights_fragment_begin>', `vec3 solC=vec3(0.),solD=vec3(0.,1.,0.);\n${antes}\n${sol}
#if NUM_DIR_LIGHTS > 1
if(uLn.x>.5){ reflectedLight.directDiffuse+=max(0.,dot(geometryNormal,directionalLights[1].direction))*directionalLights[1].color*diffuseColor.rgb*(1.-metalnessFactor)*.3183; ${tras} ${con} }
else { getDirectionalLightInfo( directionalLights[1], directLight ); ${RD} }
#endif\n${B.slice(i1)}`)
    .replace('#include <lights_fragment_maps>', 'if(uLn.x>.5){ irradiance=irradiance*vLi.a+vLi.rgb;' + (q.suelo ? ' irradiance*=1.-lz.a*.85;' : '') + ' } else irradiance+=getIBLIrradiance( geometryNormal );\n{ float ks=smoothstep(.62,.80,material.roughness)*(1.-smoothstep(.05,.2,metalnessFactor)); radiance+=irradiance*.16*ks; if(ks<.99) radiance+=getIBLRadiance( geometryViewDir, geometryNormal, material.roughness )*(1.-ks)*(uLn.x>.5?.25+.75*vLi.a:1.); }');
  if (LZ.corta && !q.heroe) f = corta(f, q, tras, con);
  // el suelo: la nube ya no ensucia el color, solo tapa el sol, y el pie de las piezas oscurece sobre todo la luz del cielo
  if (q.suelo) f = f.replace(/diffuseColor\.rgb\*=mix\(1\.,smoothstep\(\.36,\.6,texture2D\(uD,p\*\.017[^;]*;/, '').replace('diffuseColor.rgb*=1.-lz.a;', 'diffuseColor.rgb*=1.-lz.a*(uLn.x>.5?.40:1.);');
  s.vertexShader = v; s.fragmentShader = f;
}
// La luz de three, escrita corta: la misma cuenta (GGX del sol con su sombra, cielo, indirecta y reflejo) sin lo que a esta distancia no se ve: tabla de compensación, integral del cielo en el reflejo y brillo de las luces de efectos.
// En lo que da la espalda al sol ni se lee la sombra. El héroe sigue con la larga: en los paneles se ve de cerca y con las luces de antes
function corta(f, q, tras, con) {
  const pers = q.skel || q.inst, i = f.indexOf('vec3 solC=vec3(0.)'), k0 = '#include <lights_physical_fragment>', k1 = '#include <lights_fragment_end>', a = f.indexOf(k0), b = f.indexOf(k1); if (i < 0 || a < 0 || b < 0) { console.warn('corta: no encuentra su sitio'); return f; }
  return f.slice(0, a) + `vec3 geometryNormal=normal, geometryViewDir=normalize(vViewPosition), solD=directionalLights[0].direction, solC=directionalLights[0].color*vNu;
{ vec3 dn=max(abs(dFdx(nonPerturbedNormal)),abs(dFdy(nonPerturbedNormal))); float rf=min(max(roughnessFactor,.045)+max(max(dn.x,dn.y),dn.z),1.), nv=saturate(dot(geometryNormal,geometryViewDir)), nl=dot(geometryNormal,solD);
 mediump vec3 dif=diffuseColor.rgb*((1.-metalnessFactor)*.31831), sp=mix(vec3(.04),diffuseColor.rgb,metalnessFactor);
 vec4 r=rf*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04); float ro=min(r.x*r.x,exp2(-9.28*nv))*r.x+r.y; vec2 ab=vec2(-1.04,1.04)*ro+r.zw; mediump vec3 uno=sp*ab.x+ab.y;
#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
 if(${tras ? 'true' : 'nl>0.'}){ if(receiveShadow) solC*=getShadow(directionalShadowMap[0],directionalLightShadows[0].shadowMapSize,directionalLightShadows[0].shadowIntensity,directionalLightShadows[0].shadowBias,directionalLightShadows[0].shadowRadius,vDirectionalShadowCoord[0]); }${tras ? '' : ' else solC*=.5;'}
#endif
 if(nl>0.){ vec3 h=normalize(solD+geometryViewDir); float nh=saturate(dot(geometryNormal,h)), vh=saturate(dot(geometryViewDir,h)), al=rf*rf, a2=al*al, d=nh*nh*(a2-1.)+1., fz=exp2((-5.55473*vh-6.98316)*vh), v=.5/max(mix(2.*nl*nv,nl+nv,al),1e-5);
  reflectedLight.directSpecular+=solC*nl*mix(sp,vec3(1.),fz)*(v*.31831*a2/(d*d))*(1.+sp*(1./(ab.x+ab.y)-1.)); reflectedLight.directDiffuse+=solC*dif*(nl*(1.-mix(.04,1.,fz))); }
 // farol del héroe y destellos de los golpes: solo difusa
 #if NUM_POINT_LIGHTS > 0
 #pragma unroll_loop_start
 for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) { if(pointLights[ i ].color.r+pointLights[ i ].color.b>0.){ vec3 lv=pointLights[ i ].position+vViewPosition; float d2=dot(lv,lv), c2=pointLights[ i ].distance*pointLights[ i ].distance; if(d2<c2){ float li=inversesqrt(d2), w=1.-d2*d2/(c2*c2); reflectedLight.directDiffuse+=pointLights[ i ].color*dif*(max(0.,dot(geometryNormal,lv)*li)*w*w*.96/max(pow(d2,.5*pointLights[ i ].decay),.01)${q.suelo ? '*1.' : ''}); } } }
 #pragma unroll_loop_end
 #endif
 #if NUM_DIR_LIGHTS > 1
 reflectedLight.directDiffuse+=max(0.,dot(geometryNormal,directionalLights[1].direction))*directionalLights[1].color*dif; if(uLn.x>.5){ ${tras} ${con} }
 #endif
 mediump vec3 cie=hemisphereLights[0].skyColor, tie=hemisphereLights[0].groundColor, he=ambientLightColor+mix(tie,cie,.5*dot(geometryNormal,hemisphereLights[0].direction)+.5), irr=he*vLi.a+vLi.rgb;${q.suelo ? ' irr*=1.-lz.a*.85;' : ''}
 mediump float ks=smoothstep(.62,.80,rf)*(1.-smoothstep(.05,.2,metalnessFactor)); mediump vec3 ra=he*.31831+irr*.16*ks;
 if(ks<.99) ra+=getIBLRadiance(geometryViewDir,geometryNormal,rf)*((1.-ks)*(.25+.75*vLi.a));
 mediump float mu=1.-ab.x-ab.y; mediump vec3 fa=sp+(1.-sp)*.047619; uno+=uno*fa/(1.-mu*fa)*mu; reflectedLight.indirectDiffuse+=irr*dif*(1.-uno); reflectedLight.indirectSpecular+=ra*uno; }
` + f.slice(b + k1.length);
}
// reflejos de la zona: cielo, horizonte, suelo y el sol donde está de verdad
const EN = {}; export function entorno(R, k, c, so) {
  if (EN[k]) return EN[k]; const s = new T.Scene(), g = new T.SphereGeometry(20, 32, 20), d = new T.Vector3(...so).normalize(), V = a => ({ value: new T.Vector3(...a) }), m = new T.ShaderMaterial({ side: T.BackSide, uniforms: { ce: V(c.ce), ho: V(c.ho), su: V(c.su), so: V(c.sol), d: { value: d } }, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 p;uniform vec3 ce,ho,su,so,d;void main(){vec3 q=normalize(p);float s=max(0.,dot(q,d)),l=dot(normalize(q.xz+1e-4),normalize(d.xz))*.5+.5;vec3 c=mix(ho*(.35+.9*l*l),ce,smoothstep(-.02,.62,q.y));c=mix(c,su,smoothstep(.02,-.18,q.y));c+=so*(pow(s,90.)+.10*pow(s,7.));gl_FragColor=vec4(c,1.);}' });
  s.add(new T.Mesh(g, m)); const p = new T.PMREMGenerator(R), t = p.fromScene(s, .02).texture; p.dispose(); g.dispose(); m.dispose(); return EN[k] = t;
}
// huella de una pieza vista desde arriba: por cada casilla, hasta dónde sube y de qué color es
const HU = new WeakMap(), PA = .4; function huella(g) {
  let h = HU.get(g); if (h) return h; const P = g.attributes.position, C = g.attributes.color, m = new Map(), st = Math.max(1, P.count / 5000 | 0);
  for (let i = 0; i < P.count; i += st) { const y = P.getY(i); if (y < .22) continue; const a = Math.round(P.getX(i) / PA), b = Math.round(P.getZ(i) / PA), k = a * 4096 + b; let o = m.get(k); if (!o) m.set(k, o = [a * PA, b * PA, 0, 0, 0, 0, 0]); o[2] = Math.max(o[2], y); o[3] += C.getX(i); o[4] += C.getY(i); o[5] += C.getZ(i); o[6]++; }
  h = [...m.values()].map(o => [o[0], o[1], o[2], o[3] / o[6], o[4] / o[6], o[5] / o[6]]); HU.set(g, h); return h;
}
// Indirecta de la zona en una textura de 160×160: rgb, lo que devuelven suelo y paredes de alrededor ya iluminados; a, cuánto cielo se ve
export function hornea(L, Q, geo, piezas, hgt, sdf, [x0, x1, z0, z1]) {
  const N = 160, NN = N * N, sx = (x1 - x0) / N, sz = (z1 - z0) / N, B = new Float32Array(NN), A = new Float32Array(NN), Al = new Float32Array(NN * 3), cn = new Uint16Array(NN), S = new Float32Array(NN), V = new Float32Array(NN), R = new Float32Array(NN * 3), dentro = new Uint8Array(NN);
  const g0 = L.g.map(hex), pv = L.pv ? L.pv.c : g0[0];
  for (let j = 0, k = 0; j < N; j++) for (let i = 0; i < N; i++, k++) { const x = x0 + (i + .5) * sx, z = z0 + (j + .5) * sz, s = sdf(x, z); B[k] = A[k] = Math.max(-3, hgt(x, z)); dentro[k] = s > -10 ? 1 : 0; const e = sst(.4, -1.6, s), t = sst(3, 6, s) * .5; for (let c = 0; c < 3; c++) Al[k * 3 + c] = ((g0[0][c] * .5 + g0[1][c] * .5) * (1 - e) + g0[2][c] * e) * .62 * (1 - t) + pv[c] * .62 * t; }
  const G0 = Al.slice();
  for (const [k, l] of piezas) { const H = huella(geo(k)); for (const e of l) { const c = Math.cos(e[4]), s = Math.sin(e[4]), q = e[3], h = q * (e[5] || 1); for (const o of H) { const i = (e[0] + (o[0] * c + o[1] * s) * q - x0) / sx | 0, j = (e[2] + (-o[0] * s + o[1] * c) * q - z0) / sz | 0; if (i < 0 || j < 0 || i >= N || j >= N) continue; const n = j * N + i, y = e[1] + o[2] * h; if (y > A[n]) A[n] = y; const w = cn[n]++; for (let d = 0; d < 3; d++) Al[n * 3 + d] = ((w ? Al[n * 3 + d] * w : 0) + o[3 + d] * .55) / (w + 1); } } }
  const so = new T.Vector3(...Q.so).normalize(), hz = Math.hypot(so.x, so.z), tg = so.y / hz, dx = so.x / hz, dz = so.z / hz, at = (x, z) => { const i = x | 0, j = z | 0; return i < 0 || j < 0 || i >= N || j >= N ? -9 : A[j * N + i]; };
  const DI = Array.from({ length: 10 }, (_, i) => [Math.cos(i * .6283) / sx, Math.sin(i * .6283) / sz]), PS = [.8, 1.5, 2.5, 4, 6.2, 9.5];
  for (let j = 0, k = 0; j < N; j++) for (let i = 0; i < N; i++, k++) { if (!dentro[k]) { V[k] = S[k] = 1; continue; } const y = B[k] + .12; let l = 1; for (let t = .9; t < 15; t *= 1.22) { const d = at(i + .5 + dx * t / sx, j + .5 + dz * t / sz) - (y + t * tg); if (d > -.35) { l = Math.min(l, sst(.25, -.35, d)); if (l < .02) break; } } S[k] = l; let v = 0; for (const [a, b] of DI) { let m = 0; for (const p of PS) m = Math.max(m, (at(i + .5 + a * p, j + .5 + b * p) - y) / p); v += 1 / (1 + m * m); } V[k] = v / DI.length; }
  const sun = hex(L.sun).map(v => v * Q.si / 3.1416), sky = hex(Q.hemi[0]).map(v => v * Q.hi / 3.1416), va = Q.va;
  for (let k = 0; k < NN; k++) { const pz = A[k] > B[k] + .3, i = k % N, j = k / N | 0, hueco = L.void && B[k] < -1.6; for (let c = 0; c < 3; c++) R[k * 3 + c] = hueco ? va[c] : Al[k * 3 + c] * (sun[c] * (pz ? .62 : S[k] * so.y) + sky[c] * V[k]); }
  // se extiende unos metros alrededor (tres pasadas de caja ≈ campana)
  const tmp = new Float32Array(N), borra = (F, st, c, r, ps) => { for (let p = 0; p < ps; p++) for (const [u, v] of [[1, N], [N, 1]]) for (let a = 0; a < N; a++) { let s = 0; const o = a * v; for (let b = -r; b <= r; b++) s += F[(o + Math.max(0, Math.min(N - 1, b)) * u) * st + c]; for (let b = 0; b < N; b++) { tmp[b] = s / (2 * r + 1); s += F[(o + Math.min(N - 1, b + r + 1) * u) * st + c] - F[(o + Math.max(0, b - r) * u) * st + c]; } for (let b = 0; b < N; b++) F[(o + b * u) * st + c] = tmp[b]; } };
  const r = Math.max(1, Math.round(1.1 / sx)); for (let c = 0; c < 3; c++) borra(R, 3, c, r, 3); borra(V, 1, 0, 1, 1);
  let mx = .05; for (let k = 0; k < NN * 3; k++) mx = Math.max(mx, R[k]); const D = new Uint8Array(NN * 4); for (let k = 0; k < NN; k++) { for (let c = 0; c < 3; c++) D[k * 4 + c] = Math.sqrt(R[k * 3 + c] / mx) * 255; D[k * 4 + 3] = V[k] * 255; }
  LZ.li.value?.dispose(); const t = LZ.li.value = new T.DataTexture(D, N, N); t.minFilter = t.magFilter = T.LinearFilter; t.needsUpdate = true; LZ.le.value = mx; return { D, N };
}
// rayos entre las copas: láminas muy tenues, inclinadas como el sol, que se apagan antes de tocar el suelo. Una sola llamada
export function rayos(Q, L, l, uD, uT, cam) {
  if (!Q.rayos || !l.length) return null; const d = new T.Vector3(...Q.so).normalize(), sd = new T.Vector3().crossVectors(d, new T.Vector3(0, .77, .64)).normalize(), P = [], U2 = [], I = []; let n = 0;
  for (const [x, y, z, s] of l) for (let i = 0; i < 4; i++) { const h = Math.abs(Math.sin(x * 12.9 + z * 78.2 + i * 37.7) * 43758.5) % 1, w = (.16 + .30 * h) * s, o = (i - 1.5) * .95 * s + (h - .5) * .8, c = 2.3 * s / d.y, L0 = (4.6 + 1.6 * h) * s; for (const [a, b] of [[-1, 0], [1, 0], [-1, 1], [1, 1]]) { const q = b * L0 - c + .3; P.push(x + d.x * q + sd.x * (o + a * w), y + 2.5 * s + d.y * q + sd.y * (o + a * w), z + d.z * q + sd.z * (o + a * w)); U2.push(a, b, h, x * .1 + z * .07); } I.push(n, n + 1, n + 2, n + 2, n + 1, n + 3); n += 4; }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('q', new T.Float32BufferAttribute(U2, 4)); g.setIndex(I);
  const m = new T.Mesh(g, new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: T.AdditiveBlending, side: T.DoubleSide, uniforms: { uD, uT, uLn: LZ.ln, uNu: LZ.nu, c: { value: new T.Color(L.sun).multiplyScalar(Q.rayos * Q.si * .3) } }, vertexShader: `attribute vec4 q; varying vec4 v; varying float k; uniform float uT,uNu; uniform sampler2D uD; ${NUBE} void main(){ v=q; k=mix(1.,nube(position.xz,uT),min(1.,uNu*1.5))*smoothstep(1.,3.4,position.y); gl_Position=projectionMatrix*viewMatrix*vec4(position,1.); }`, fragmentShader: 'varying vec4 v; varying float k; uniform float uT; uniform vec3 c; uniform sampler2D uD; void main(){ float x=1.-abs(v.x), a=x*x*(3.-2.*x)*smoothstep(0.,.42,v.y)*smoothstep(1.,.5,v.y); a*=.45+.9*texture2D(uD,vec2(v.x*.11+v.w,v.z+uT*.006)).r; gl_FragColor=vec4(c*a*k,1.); }' }));
  m.frustumCulled = false; m.renderOrder = 3; return m;
}
