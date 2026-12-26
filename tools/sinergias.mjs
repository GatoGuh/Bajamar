// Las builds raras de los únicos con sinergia, jugando un contrato, al lado de builds normales y con una pieza menos (para ver qué aporta cada una).
//   [T=9] [N=5] node tools/sinergias.mjs [parte del nombre]       BOSS=1: además, cuánto dura la Reina del Catastro sin poder morir
import{build}from'./bot.mjs';import{World}from'../site/src/sim.js';import{tierLv}from'../site/src/data.js';import{makeUnique}from'../site/src/items.js';
const T=+process.env.T||9,N=+process.env.N||5,lv=tierLv(T),md=a=>[...a].sort((x,y)=>x-y)[a.length>>1],ln=Math.log;
const esp=C=>ln(1+C.thorns/60)*1.6-ln(1-C.anula)*1.5,plo=C=>-ln(1-C.anula)*1.5,min=C=>C.vel?C.vel.m*1:0;
const cu=['cardumen','critico','banco','frio','corros'],ho=['tajo','critico','area','veloz','sangui'],S=(b,u,o)=>({cls:'arpon',wep:'blade',fam:'plate',b,u,zarza:1,f:esp,ks:['Pulso Firme'],asc:'ballenera',...o});
const Q=(u,o)=>({cls:'farera',wep:'lantern',fam:'plate',b:['nova','area','frio','eco','sangui'],asc:'lampara',u,...o}),M=(b,u)=>({cls:'farera',wep:'lantern',fam:'veil',b,asc:'coro',u});
export const B={
 'saco: completo, con cuervos':S(cu,['lastre','arrastre','rape']),
 'saco: completo, con hoja':S(ho,['lastre','arrastre','rape']),
 'saco: sin atacar':S(ho,['lastre','arrastre','rape'],{pasa:1}),
 'saco: cuervos, sin Sortija':S(cu,['arrastre','rape']),
 'saco: cuervos, sin Manos':S(cu,['lastre','rape']),
 'saco: cuervos, sin únicos':S(cu,[]),
 'quemado: completo':Q(['faro','caldera','aliento']),
 'quemado: con Sangre por Voluntad':Q(['faro','caldera','aliento'],{ks:['Sangre por Voluntad']}),
 'quemado: eso mismo sin Candil':Q(['caldera','aliento'],{ks:['Sangre por Voluntad']}),
 'quemado: solo Candil':Q(['faro']),
 'quemado: Candil y Temporal':Q(['faro','temporal'],{fam:'scale',esq:1}),
 'desnudo: completo':{cls:'farera',wep:'lantern',fam:'plate',b:['bengala','area','critico','eco','frio'],asc:'lampara',u:['brujula','lastre'],nudo:1,f:plo},
 'desnudo: solo Veleta':{cls:'farera',wep:'lantern',fam:'plate',b:['bengala','area','critico','eco','frio'],asc:'lampara',u:['brujula'],nudo:1},
 'desnudo: sin únicos':{cls:'farera',wep:'lantern',fam:'plate',b:['bengala','area','critico','eco','frio'],asc:'lampara',u:[]},
 'pastor: completo':{cls:'farera',wep:'lantern',fam:'veil',b:['cardumen','banco','frio','critico','corros'],u:['arrastre','campana'],asc:'coro'},
 'pastor: sin Manos':{cls:'farera',wep:'lantern',fam:'veil',b:['cardumen','banco','frio','critico','corros'],u:['campana'],asc:'coro'},
 'brea: con Manos':M(['tinta','area','frio','corros','eco'],['arrastre']),
 'brea: sin Manos':M(['tinta','area','frio','corros','eco'],[]),
 'espantajo: con Manos':M(['vigia','multi','critico','veloz','banco'],['arrastre']),
 'espantajo: sin Manos':M(['vigia','multi','critico','veloz','banco'],[]),
 'cepos: con Manos':M(['boya','area','critico','veloz','eco'],['arrastre']),
 'cepos: sin Manos':M(['boya','area','critico','veloz','eco'],[]),
 'normal: tajo':{cls:'rompe',wep:'anchor',fam:'plate',b:['tajo','brutal','area','critico','veloz'],u:[],asc:'ancla'},
 'normal: remolino':{cls:'rompe',wep:'anchor',fam:'plate',b:['remolino','brutal','veloz','critico','sangui'],u:[],asc:'sangre'},
 'normal: nova':{cls:'farera',wep:'lantern',fam:'veil',b:['nova','area','frio','critico','eco'],u:[],asc:'lampara'},
 'normal: brasas':{cls:'farera',wep:'lantern',fam:'veil',b:['bengala','area','critico','eco','frio'],u:[],asc:'lampara'},
};
export const arma=(d,n=lv,k=6)=>{const h=build({cls:d.cls,bar:[d.b,null,null,null],wep:d.wep,fam:d.fam,asc:d.asc||'ancla',u:d.u,ks:d.ks,bonus:d.f,tree:d.f},n,k);if(d.zarza)for(const s of['helm','body','boots','weapon','gloves'])if(h.eq[s]&&!h.eq[s].q)h.eq[s].v='coral';if(d.nudo)for(const s in h.eq)if(h.eq[s])for(const a of h.eq[s].aff)for(const k of['resF','resAll'])if(a.m&&k in a.m)a.m[k]=0; // sin resistencia al fuego, para que la Veleta apunte ahí
 return h};
const juega=(w,d,max,eterno)=>{let t=0,vi=0,an=0,go=0;for(;t<max*30&&!w.p.dead&&!w.done;t++){const p=w.p,m=w.near(p.x,p.z,60),I={mx:0,mz:0,held:[0,0,0,0]};const o=m||w.ter.end,dd=Math.hypot(o.x-p.x,o.z-p.z),a=Math.atan2(o.z-p.z,o.x-p.x),R=d.zarza||['tajo','nova','remolino'].includes(d.b[0])?1.2:6,ver=m&&w.ter.los(p.x,p.z,m.x,m.z);
  if(!m||dd>R+m.r||!ver){if(ver){I.mx=Math.cos(a);I.mz=Math.sin(a)}else{w.ter.calcFlow(o.x,o.z,400,1);const f=w.ter.dir(p.x,p.z);w.fl=0;if(f){I.mx=f[0];I.mz=f[1]}else{I.mx=Math.cos(a);I.mz=Math.sin(a)}}}
  if(ver&&dd<R+3&&!d.pasa)I.held[0]=d.b[0]==='cardumen'?+(w.al.filter(q=>q.k==='fish').length<w.C.sk[0].max):1;if(d.esq&&ver&&dd<5&&p.life>w.C.life*.4)I.dash=1;const v=p.life/w.C.life;if(v<.45)I.pot=1;vi+=v;if(eterno){p.life=w.C.life;p.sh=w.C.shield;p.br=Math.max(p.br,w.C.breath*.5)}w.step(1/30,I);for(const e of w.ev){if(e.t==='anula')an++;if(e.t==='hurt')go++}w.ev.length=0}return{t:t/30,vi:vi/t,an:an/Math.max(1,an+go)}};
if(process.argv[1]?.endsWith('sinergias.mjs')){console.log(`rango ${T}, nivel ${lv}: enemigos por minuto · vida media · golpes anulados · muere a los (tope 60 s)`);
 for(const n in B){if(process.argv[2]&&!n.includes(process.argv[2]))continue;const d=B[n],K=[],V=[],A=[],M=[],J=[],E=[];for(let r=0;r<N;r++){const h=arma(d),w=new World(h,{id:'sonda',b:'pecios',lv,size:7,tier:T,mods:[]});w.nodrop=1;const q=juega(w,d,60);K.push(w.kills/q.t*60);V.push(q.vi*100);A.push(q.an*100);M.push(w.p.dead?q.t.toFixed(0)+'s':'no');E.push(w.C);
  if(process.env.BOSS){const w2=new World(arma(d),{id:'sima',b:'salinas',lv,size:0,tier:T,mods:[],boss:'cangreja',sima:'cangreja',hpM:1.2});w2.step(1/30,{held:[]});if(!w2.bossM)w2.boss('cangreja',w2.ter.end);const o=w2.bossM;w2.mobs=[o];o.awake=1;w2.p.x=o.x-3;w2.p.z=o.z;w2.ter.push(w2.p,.55);const g=juega(w2,d,400,1);J.push(g.t)}}
  const c=E[0];console.log(n.padEnd(34),md(K).toFixed(0).padStart(4),(md(V).toFixed(0)+'%').padStart(5),(md(A).toFixed(0)+'%').padStart(4),' muere',M.join(' '),`· ficha: vida ${c.life} espinas ${c.thorns.toFixed(0)} crít ${(c.sk[0].crN).toFixed(0)}% anula ${(c.anula*100).toFixed(0)}% dps ${c.sk[0].dps.toFixed(0)}${c.vel?` veleta ${c.vel.e} +${(c.vel.m*100).toFixed(0)}%`:''}`,J.length?`· jefe ${md(J).toFixed(0)} s`:'')}
 process.exit(0)}
