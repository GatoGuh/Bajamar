import * as D from '../site/src/data.js';import {newHero,compute} from '../site/src/stats.js';import {World} from '../site/src/sim.js';import {drop} from '../site/src/items.js';
const bad=(o,p='')=>{const r=[];for(const k in o){const v=o[k];if(typeof v==='number'&&!isFinite(v))r.push(p+k);else if(v&&typeof v==='object'&&!(v instanceof Set)&&p.length<14)r.push(...bad(v,p+k+'.'))}return r};
for(const n of D.TREE){const h=newHero('rompe');h.lv=11;h.tree=[h.tree[0],n.i];const C=compute(h),b=bad({...C,sk:C.sk.map(s=>s&&{...s,s:0,sup:0})});if(b.length)console.log('nodo',n.i,n.n,b)}
for(let i=0;i<4000;i++){const h=newHero('rompe');h.lv=20;const it=drop(20,{vest:50,rar:300});const s=D.BASE[it.b].slot;h.eq[s==='ring'?'ring1':s]=it;const C=compute(h),b=bad({...C,sk:C.sk.map(s=>s&&{...s,s:0,sup:0})});if(b.length){console.log('objeto',JSON.stringify(it),b);break}}
// zona 4 con ataque simple
const h=newHero('rompe');h.lv=11;h.asc='ancla';const w=new World(h,{...D.ACT[3]});const m=w.mobs[0];w.p.x=m.x+1;w.p.z=m.z;for(let i=0;i<120;i++)w.step(1/30,{held:[1,0,0,0]});console.log('kills',w.kills,'dmg',w.dmgT,w.p.life,w.p.br);
