# Recorrido real con la partida: hablar, salir del pueblo, zona, misión, volver, mejorar y cambiar de acto. También migra una partida vieja.
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,json
OLD={"v":1,"t":1,"cur":0,"opt":{"q":"auto","snd":1,"filt":0,"num":1,"auto":1},"heroes":[]}
def js(pg):
    pg.on('pageerror',lambda e:print('ERR',e));pg.wait_for_function("window.__g&&__g.menu&&__g.R.icons",timeout=90000)
    print(pg.evaluate("""async()=>{const g=__g,S=await import('./src/story.js'),{newHero}=await import('./src/stats.js'),I=await import('./src/items.js'),V=await import('./src/save.js');g.loop=()=>{};const run=(n,f)=>{for(let i=0;i<n;i++){f&&f(g.w);const d=g.R.frame;g.R.frame=()=>{};g.step(1/30);g.R.frame=d}};window.run=run;const L=[],btn=()=>document.querySelector('#act').innerText;
 const h=newHero('rompe');h.name='Jan';h.eq.weapon=I.makeItem({base:'weapon_anchor0'});g.st.heroes.push(h);g.start(h);run(5);
 L.push(['pueblo',g.w.z.id,g.w.z.hub,document.querySelector('#trk').innerText]);
 const to=(o,k=1.2)=>{g.w.p.x=o.x;g.w.p.z=o.z+k;run(3)};
 to(g.w.npc[0]);L.push(['junto a npc',btn()]);document.querySelector('#act button').click();run(2);L.push(['modal',document.querySelector('#modal').innerText.slice(0,60),g.pause]);g.ui.mclose();run(2);L.push(['pausa',g.pause,g.R.mode]);
 to(g.w.obj.find(o=>o.k==='salida'));L.push(['puerta',btn()]);document.querySelector('#act button').click();run(3);L.push(['zona',g.w.z.id,g.w.mobs.length,document.querySelector('#trk').innerText]);
 const life=w=>{w.p.life=w.C.life};
 for(const o of g.w.obj.filter(o=>o.q)){to(o);const b=btn();document.querySelector('#act button')?.click();run(30,life);const lt=g.w.mobs.filter(m=>!m.dead).length;for(let i=0;i<8;i++){g.w.mobs.forEach(m=>{if(!m.dead&&Math.hypot(m.x-g.w.p.x,m.z-g.w.p.z)<16)g.w.kill(m)});run(40,life)}L.push(['misión',o.k,b,o.used,h.qs,h.qd,'vida',Math.round(g.w.C.life)])}
 g.leave();run(3);L.push(['vuelta',g.w.z.id,document.querySelector('#act').innerText]);const po=g.w.obj.find(o=>o.k==='portal');L.push(['portal',!!po]);if(po){to(po);L.push([btn()]);document.querySelector('#act button').click();run(3);L.push(['de vuelta en',g.w.z.id,'quedan',g.w.mobs.filter(m=>!m.dead).length])}
 const w=g.w;w.p.x=w.ter.end.x;w.p.z=w.ter.end.z;for(let i=0;i<12;i++){w.mobs.forEach(m=>{if(!m.dead&&Math.hypot(m.x-w.p.x,m.z-w.p.z)<16)m.life=0,w.kill?.(m)});run(20,life)}L.push(['final',w.done,h.done,h.way,document.querySelector('#trk').innerText]);const s=w.obj.find(o=>o.exit);L.push(['salida',!!s]);if(s){to(s);run(45,life);L.push([btn()]);document.querySelector('#act button')?.click();run(3);L.push(['ahora',g.w.z.id])}
 g.go({...S.ZONE.a3});const w3=g.w;h.done={a1:1,a2:1};const b=w3.bossM;w3.p.x=b.x;w3.p.z=b.z+5;run(60,life);b.life=1;for(let i=0;i<6&&!w3.done;i++){b.life=0;w3.kill?.(b);run(40,life)}L.push(['jefe',w3.done,document.querySelector('#big').innerText.slice(0,80)]);run(90,life);const s3=w3.obj.find(o=>o.exit);if(s3){to(s3);run(45,life);L.push([btn()]);document.querySelector('#act button')?.click();run(3);L.push(['acto',h.act,g.w.z.id])}
 // partida vieja
 const o=newHero('farera');delete o.v2;o.v=1;o.zone=4;o.done={z1:1,z2:1,z3:1};delete o.act;delete o.way;delete o.qd;delete o.qs;delete o.met;o.lv=17;o.name='Farera';o.pend=['sk','sup'];o.stars={dens:1};o.starP=1;const n0=o.sk.length+o.sup.length;const st={v:1,t:9,cur:0,opt:g.st.opt,heroes:[o]};const c=V.exportCode(st);const r=V.importCode(c).heroes[0];L.push(['vieja',r.name,r.act,Object.keys(r.done).join(),'gemas',n0,'->',r.sk.length+r.sup.length,r.pend,r.stars]);g.start(r);run(5);L.push(['arranca en',g.w.z.id,document.querySelector('#trk').innerText]);for(const t of['eq','sk','tr','as','mi','ca']){g.ui.open(t);g.ui.close()}
 return L.map(x=>JSON.stringify(x)).join('\\n')}"""))
shot.run('site/index.html',None,844,390,js,500)
