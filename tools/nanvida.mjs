// Personaje recién creado, sin tocar nada, atacando a lo que hay a la salida del pueblo: ni la vida ni la posición pueden dejar de ser números
import * as D from '../site/src/data.js';import * as S from '../site/src/story.js';import{newHero,compute}from'../site/src/stats.js';import{World}from'../site/src/sim.js';
const N=+process.env.N||30;let mal=0;
for(const c of['rompe','arpon','farera'])for(const id of['a1','n1','a2'])for(let n=0;n<N;n++){const h=newHero(c),z=S.ZONE[id],w=new World(h,{...z});w.t=0;let ult='';
 for(let i=0;i<30*45;i++){const m=w.mobs.filter(q=>!q.dead).sort((a,b)=>Math.hypot(a.x-w.p.x,a.z-w.p.z)-Math.hypot(b.x-w.p.x,b.z-w.p.z))[0];if(m&&i%60===0&&Math.hypot(m.x-w.p.x,m.z-w.p.z)>6){w.p.x=m.x+3;w.p.z=m.z}
  const ant=JSON.stringify({pi:w.pr?.length,l:w.p.life,x:w.p.x});w.step(1/30,{x:0,y:0,mx:0,mz:0,held:[i%4<2,i%50===0,i%70===0,0]});if(w.ev?.length)ult=w.ev.map(e=>Object.entries(e).map(([k,v])=>k+':'+(typeof v==='object'?v?.k:v)).join(' ')).join(' | ').slice(0,900);
  const p=w.p;if(![p.life,p.x,p.z,p.br].every(Number.isFinite)){mal++;if(mal<4)console.log(c,id,'t',(i/30).toFixed(1),{life:p.life,x:p.x,z:p.z,br:p.br},'antes',ant,'\n ',ult);break}w.ev.length=0;if(w.p.dead||w.over)break}}
console.log(mal?`MAL: ${mal} partidas con NaN`:'bien');process.exit(mal?1:0)
