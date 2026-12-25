// Arenas: siempre se llega al jefe, el centro queda libre y los pasos dan para el héroe. node arenas.mjs [N]
import * as S from '../site/src/story.js';import{newHero}from'../site/src/stats.js';import{World}from'../site/src/sim.js';
const N=+process.argv[2]||60;let mal=0;
for(const id of['a3','a6','a9','a12']){let q=0,lib=0,quit=0,tot=0,mn=9;for(let n=0;n<N;n++){const w=new World(newHero('rompe'),{...S.ZONE[id]}),T=w.ter,e=T.end;if(!T.ar){console.log(id,'SIN ARENA');mal++;break}tot++;quit+=T.ar.p.length;if(!T.fits())q++;let m=9;for(let a=0;a<6.28;a+=.3)m=Math.min(m,T.sdf(e.x+Math.cos(a)*2.6,e.z+Math.sin(a)*2.6));mn=Math.min(mn,m);if(m<.8)lib++;T.calcFlow(T.start.x,T.start.z,9999);if(!T.dir(e.x,e.z))q++}
 console.log(id,'mapas',tot,'sin paso',q,'centro tapado',lib,'hueco mínimo',mn.toFixed(1),'piezas de media',(quit/tot).toFixed(1));mal+=q+lib}
process.exit(mal?1:0)
