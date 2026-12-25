// Comprueba la escopeta: % que hace cada proyectil de un mismo lanzamiento sobre dos enemigos quietos, pegados al héroe y en fila.
// Con la etiqueta «escopeta»: 100, 60, 36, 22, 13, 10… y la cuenta de cada enemigo es independiente. Sin ella (Andanada): siempre 100.
import{build}from'./bot.mjs';import{World}from'../site/src/sim.js';import*as S from'../site/src/story.js';
for(const[c,W,s,vuelta]of[['arpon','harpoon','arpon'],['arpon','harpoon','abanico'],['arpon','harpoon','abanico',1],['arpon','harpoon','andanada'],['arpon','harpoon','vigia'],['farera','lantern','bengala'],['farera','lantern','orbe']]){
 const h=build({cls:c,bar:[[s,'multi','perfora'],null,null,null],wep:W,fam:{arpon:'scale',farera:'veil'}[c]},12,2),w=new World(h,{...S.ZONE.a3});w.step(1/30,{held:[]});if(!w.bossM)w.boss('almirante',w.ter.end);const o=w.bossM,o2=w.mobs.find(m=>m!==o&&!m.dead);for(const m of w.mobs)if(m!==o&&m!==o2)m.dead=1;w.C.F.delete('homing');if(vuelta)w.C.F.add('returning');else w.C.F.delete('returning');
 const x=w.ter.end.x,z=w.ter.end.z,X=x+o.r+1.2,fija=()=>{o.st=o2.st=9;o.x=x;o.z=z;o2.x=x-1.9;o2.z=z;o2.hp=o2.mx=9e9;w.p.life=w.C.life;w.p.x=X;w.p.z=z};fija();const G=new Map([[o,[]],[o2,[]]]);w.hit=(m,sk,q)=>{G.get(m)?.push(+(q*100).toFixed(0))};w.fire(w.C.sk[0],{a:Math.PI,tx:x,tz:z},1);
 for(let t=0;t<30*(s==='vigia'?.6:s==='orbe'?.3:2.5);t++){fija();w.world(1/30);w.t+=1/30}
 console.log(`${s}${vuelta?' con vuelta':''}: jefe ${G.get(o).slice(0,16).join(' ')} | otro ${G.get(o2).slice(0,16).join(' ')}`)}
