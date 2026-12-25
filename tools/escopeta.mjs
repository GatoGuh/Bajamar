// Comprueba la escopeta: cuánto hace cada proyectil de un mismo lanzamiento sobre un enemigo quieto (100, 60, 36, 22, 13, 10 %…), también a la vuelta
import{build}from'./bot.mjs';import{World}from'../site/src/sim.js';import*as S from'../site/src/story.js';
for(const[c,W,s,vuelta]of[['arpon','harpoon','arpon'],['arpon','harpoon','abanico'],['arpon','harpoon','abanico',1],['arpon','harpoon','andanada'],['arpon','harpoon','vigia'],['farera','lantern','bengala'],['farera','lantern','orbe']]){
 const h=build({cls:c,bar:[[s,'multi'],null,null,null],wep:W,fam:{arpon:'scale',farera:'veil'}[c]},12,2),w=new World(h,{...S.ZONE.a3});w.step(1/30,{held:[]});if(!w.bossM)w.boss('almirante',w.ter.end);const o=w.bossM;for(const m of w.mobs)if(m!==o)m.dead=1;w.C.F.delete('homing');if(vuelta)w.C.F.add('returning');else w.C.F.delete('returning');
 o.x=w.ter.end.x;o.z=w.ter.end.z;w.p.x=o.x+o.r+1.2;w.p.z=o.z;const G=[];w.hit=(m,sk,q)=>{G.push(+(q*100).toFixed(0))};const sk=w.C.sk[0];w.fire(sk,{a:Math.PI,tx:o.x,tz:o.z},1);
 const x=o.x,z=o.z;for(let t=0;t<30*(s==='vigia'?.6:s==='orbe'?.5:2.5);t++){o.st=9;o.x=x;o.z=z;w.p.life=w.C.life;w.p.x=x+o.r+1.2;w.p.z=z;w.world(1/30);w.t+=1/30}
 console.log(`${s}${vuelta?' con vuelta':''}: ${G.slice(0,18).join(' ')}`)}
