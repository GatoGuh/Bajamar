# Capturas del filtro de botín y de un cambio de fase de jefe, con la partida de Jan: out/fil0-3.png, out/fase0-3.png
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
COD=open('/home/claude/bajamar/notas/partida-jan-24-12.txt').read().strip()
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    print(pg.evaluate("""async c=>{const V=await import('./src/save.js'),g=__g;g.st=V.importCode(c);const h=g.st.heroes[0];g.start(h);run(4);g.ui.open('eq');run(3);return h.inv.length}""",COD));pg.wait_for_timeout(1200);pg.screenshot(path='out/fil0.png')
    pg.click('#panel [data-a=filtro]');pg.wait_for_timeout(400);pg.screenshot(path='out/fil1.png')
    pg.click('#modal [data-v="pre:duro"]');pg.click('#modal [data-v="no:blade"]');pg.wait_for_timeout(200);pg.screenshot(path='out/fil2.png');pg.evaluate("document.querySelector('.fil .cuh').scrollTop=9999");pg.wait_for_timeout(200);pg.screenshot(path='out/fil3.png');print(pg.evaluate("JSON.stringify(__g.h.fil)"))
    # con el filtro puesto, lo escondido ni se dibuja ni se recoge
    print(pg.evaluate("""async()=>{const S=await import('./src/story.js');__g.ui.mclose();__g.ui.close();__g.go({...S.ZONE.a5});const w=__g.w,n0=__g.h.inv.length;w.mobs.forEach(m=>{m.dead=1;m.dt=9});for(let i=0;i<30;i++)w.drops({x:w.p.x+2,z:w.p.z,el:2,id:1});const oc=w.loot.filter(l=>__g.oculto(l)).length,tot=w.loot.length;run(40,w=>{w.p.life=w.C.life});const r={tot,oc};w.p.x+=2;run(60,w=>{w.p.life=w.C.life});r.recogidos=__g.h.inv.length-n0;r.quedan=w.loot.length;return JSON.stringify(r)}"""));
    pg.evaluate("""async()=>{const S=await import('./src/story.js');__g.go({id:'x',n:'Camposanto',b:'camposanto',lv:10,size:0,boss:'almirante'});const w=__g.w,b=w.bossM;w.mobs.forEach(m=>{if(m!==b){m.dead=1;m.dt=9}});w.p.x=b.x+1;w.p.z=b.z+4;__g.R.cx=w.p.x;__g.R.cz=w.p.z;stepOnly(70,w=>{w.p.life=w.C.life;w.p.inv=.1});b.hp=b.mx*.67;w.hit(b,{...w.C.sk[0]},5);document.querySelector('#big').innerHTML=''}""")
    for i,n in enumerate((8,22,26,40)): pg.evaluate("n=>{run(n,w=>{w.p.life=w.C.life;w.p.inv=.1});document.querySelector('#big').innerHTML='';document.querySelector('#toast').innerHTML=''}",n);pg.wait_for_timeout(150);pg.screenshot(path=f'out/fase{i}.png');print(pg.evaluate("[__g.w.bossM.inv,__g.w.bossM.fa,__g.w.mobs.filter(m=>!m.dead).length]"))
shot.run('site/index.html',None,760,360,js,500)
