import { Terrain, GN, CS, HALF } from '../site/src/world.js';
let bad=0,badr=0,N=600,end=0;for(let i=0;i<N;i++){const t=new Terrain(5+i%3,i%2,{holes:1});t.calcFlow(t.start.x,t.start.z,9999);const at=(x,z)=>t.flow[((z+HALF)/CS|0)*GN+((x+HALF)/CS|0)];let b=0;for(const r of t.rooms){let ok=0;for(let a=0;a<12;a++)for(const f of [0,.3,.6])if(at(r.x+Math.cos(a)*r.r*f,r.z+Math.sin(a)*r.r*f)<65535)ok=1;if(!ok){b++;if(r===t.end)end++}}badr+=b;bad+=b>0}
console.log('mapas con sala aislada',bad,'/',N,'salas',badr,'final inaccesible',end);
// zonas aisladas transitables
let iso=0,tot=0;for(let i=0;i<200;i++){const t=new Terrain(6,0,{holes:1});t.calcFlow(t.start.x,t.start.z,9999);for(let k=0;k<GN*GN;k++)if(t.g[k]>1.2){tot++;if(t.flow[k]===65535)iso++}}console.log('celdas aisladas',iso,tot);
