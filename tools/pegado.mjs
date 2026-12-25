// Cuánto dura un jefe según la distancia a la que se dispara (el bot de dificultad.mjs se queda lejos y no lo ve).
// node pegado.mjs clase habilidad,apoyos zona nivel
import{build}from'./bot.mjs';import{World}from'../site/src/sim.js';import*as S from'../site/src/story.js';import*as D from'../site/src/data.js';
const[c='arpon',b='abanico,multi',z='a3',lv='7']=process.argv.slice(2),W={rompe:'anchor',arpon:'harpoon',farera:'lantern'}[c],N=9;
for(const dist of[1,3,5,7]){const T=[],G=[];for(let n=0;n<N;n++){const h=build({cls:c,bar:[b.split(','),null,null,null],wep:W,fam:{rompe:'plate',arpon:'scale',farera:'cloth'}[c]},+lv,2),w=new World(h,{...S.ZONE[z]});w.step(1/30,{held:[]});if(!w.bossM)w.boss(S.ZONE[z].boss,w.ter.end);const o=w.bossM;o.awake=1;for(const m of w.mobs)if(m!==o)m.dead=1;let t=0;
 for(;t<30*300&&!o.dead;t++){if(!o.hid&&!o.chg){const a=Math.atan2(w.p.z-o.z,w.p.x-o.x)||0;w.p.x=o.x+Math.cos(a)*(o.r+dist);w.p.z=o.z+Math.sin(a)*(o.r+dist);w.ter.push(w.p,.55)}w.p.life=w.C.life;w.p.br=Math.max(w.p.br,w.C.breath*.5);w.p.dead=0;for(const m of w.mobs)if(m!==o&&!m.dead)m.dead=1;w.step(1/30,{mx:0,mz:0,held:[1,0,0,0]});w.ev.length=0}T.push(t/30)}
 T.sort((x,y)=>x-y);console.log(`${c}/${b} nv${lv} ${z} a ${dist} m: mediana ${T[N>>1].toFixed(0)} s (${T[0].toFixed(0)}–${T.at(-1).toFixed(0)})`)}
