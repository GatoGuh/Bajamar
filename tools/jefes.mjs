// Cuánto dura cada jefe con cada habilidad, en las mismas condiciones: pegado (o a 3 m si es a distancia), sin parar de pegar y sin morir.
//   [CATASTRO=1] node tools/jefes.mjs [jefe,jefe] [habilidad,habilidad]     N=3 repeticiones
// Es el tiempo más corto posible para esa build; jugando, entre esquivas y huidas, sale más. Sirve para comparar jefes entre sí.
import{build}from'./bot.mjs';import{World}from'../site/src/sim.js';import*as S from'../site/src/story.js';import{tierLv}from'../site/src/data.js';import{SKS}from'./dificultad.mjs';
const ENDG=process.env.CATASTRO,sima=(b,bi,t)=>[{id:'sima',b:bi,lv:tierLv(t),size:0,tier:t,mods:[],boss:b,sima:b,hpM:b==='leviatan'?1.5:1.2},tierLv(t)];
// CATASTRO=1: los jefes del Catastro, cada uno en su rango, con builds de endgame (juramento, únicos y apoyos completos)
const Z=ENDG?{almirante:sima('almirante','pecios',5),serafin:sima('serafin','jardin',6),cangreja:sima('cangreja','salinas',7),rape:sima('rape','cosmos',9),leviatan:sima('leviatan','fosa',12)}:{almirante:[S.ZONE.a3,7],cangreja:[S.ZONE.a6,11],serafin:[S.ZONE.a9,16],rape:[S.ZONE.a12,21]};
const FIN={tajo:{asc:'ancla'},maremoto:{asc:'ancla',u:['lastre']},remolino:{asc:'sangre'},paso:{asc:'sangre',u:['colmillo','perla']},arpon:{asc:'ballenera',u:['aguja']},abanico:{asc:'tramontana'},andanada:{asc:'ballenera'},sentencia:{asc:'tramontana'},haz:{asc:'lampara'},bengala:{asc:'lampara'},nova:{asc:'lampara',u:['faro']},cardumen:{asc:'coro'},pararrayos:{asc:'lampara'}};
const J=(process.argv[2]||Object.keys(Z).join()).split(','),Q=process.argv[3]?.split(','),N=+process.env.N||3,W={rompe:['anchor','plate'],arpon:['harpoon','scale'],farera:['lantern','veil']};
const md=a=>[...a].sort((x,y)=>x-y)[a.length>>1],R=Object.fromEntries(J.map(j=>[j,[]]));
if(ENDG)console.log('(jefes del Catastro)');console.log('habilidad'.padEnd(20)+J.map(j=>j.padStart(10)).join(''));
for(const c in SKS)for(const b of SKS[c]){if(Q&&!Q.includes(b[0]))continue;let L=`${c}/${b[0]}`.padEnd(20);for(const j of J){const[z,lv]=Z[j],T=[],mel=['tajo','maremoto','remolino','paso','nova'].includes(b[0]),dist=mel?.8:3;
 for(let n=0;n<N;n++){const h=build({cls:c,bar:[b,null,null,null],wep:b[0]==='paso'?'blade':W[c][0],fam:W[c][1],...(ENDG&&!(b[0]==='paso'&&c==='arpon')?FIN[b[0]]:{})},lv,ENDG?8:2),w=new World(h,{...z,mods:[]});w.step(1/30,{held:[]});if(!w.bossM)w.boss(j,w.ter.end);const o=w.bossM;o.awake=1;const hp0=o.mx;for(const m of w.mobs)if(m!==o)m.dead=1;let t=0,t0=-1;
  for(;t<30*(+process.env.TOPE||400)&&!o.dead;t++){if(t0<0&&o.hp<o.mx)t0=t;if(!o.hid&&!o.chg&&!w.p.flk){const a=Math.atan2(w.p.z-o.z,w.p.x-o.x)||0;w.p.x=o.x+Math.cos(a)*(o.r+dist);w.p.z=o.z+Math.sin(a)*(o.r+dist);w.ter.push(w.p,.55)}w.p.life=w.C.life;w.p.sh=w.C.shield;w.p.br=Math.max(w.p.br,w.C.breath*.5);w.p.dead=0;for(const m of w.mobs)if(m!==o&&!m.dead)m.dead=1;w.step(1/30,{mx:0,mz:0,held:[1,0,0,0]});w.ev.length=0}T.push((t-Math.max(0,t0))/30)}
 const m=md(T);R[j].push(m);L+=m.toFixed(0).padStart(10)}console.log(L)}
for(const[n,f]of[['la más rápida',a=>Math.min(...a)],['mediana',md],['la más lenta',a=>Math.max(...a)]])console.log(n.padEnd(20)+J.map(j=>f(R[j]).toFixed(0).padStart(10)).join(''));
