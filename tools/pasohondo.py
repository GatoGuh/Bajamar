# Paso Hondo en pantalla: ataque dirigido, golpes que se reciben y zancada libre -> out/ph0-5.png
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
COD=open('/home/claude/bajamar/notas/partida-jan-24-12.txt').read().strip()
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    print(pg.evaluate("""async c=>{const V=await import('./src/save.js'),S=await import('./src/story.js'),g=__g;g.st=V.importCode(c);const h=g.st.heroes[0];h.done={};g.start(h);g.ui.toast=()=>{};g.go({...S.ZONE.a5});const w=g.w;window.ip=h.bar.findIndex(b=>b?.s==='paso');w.mobs.forEach((m,i)=>{if(i>3){m.dead=1;m.dt=9}});const p=w.p;
      w.mobs.slice(0,4).forEach((m,i)=>{m.dead=0;m.el=0;m.x=p.x+4+i*1.7;m.z=p.z+(i%2?1.1:-.6);m.hp=m.mx=9e5;m.awake=1});stepOnly(2);g.R.cx=p.x;g.R.cz=p.z;run(2);window.lg=[];const o=w.hurt;w.hurt=function(v,e,s,m){const b=this.p.life;o.call(this,v,e,s,m);if(this.p.life<b)lg.push(+w.t.toFixed(2))};return ip}""",COD))
    pg.wait_for_timeout(150);pg.screenshot(path='out/ph0.png')
    x0=pg.evaluate("__g.w.p.x")
    for i,n in enumerate((2,5)): pg.evaluate("n=>run(n,(w,I)=>{I.mx=1;I.mz=0;I.held[ip]=1})",n);pg.wait_for_timeout(100);pg.screenshot(path=f'out/ph{i+1}.png')
    print('avance x',pg.evaluate("__g.w.p.x")-x0)
    print('20 s quieto atacando a cuatro cuerpo a cuerpo',pg.evaluate("""()=>{const w=__g.w,p=w.p,L=w.mobs.filter(m=>m.k==='ahogado'&&!m.el).slice(0,4);w.mobs=L;L.forEach((m,i)=>{m.dead=0;m.dt=0;m.x=p.x+(i%2?2.5:-2.5);m.z=p.z+(i>1?1.5:-1.5);w.ter.push(m,.5);m.hp=m.mx=9e5;m.awake=1});let at=0,da=0,ev=0;const o=w.hurt,e0=w.emit;w.hurt=function(v,e,s,m){if(s)p.inv>0?0:at++;const b=p.life;o.call(this,v,e,s,m);if(s&&p.life<b)da++};w.emit=function(t,d){if(t==='evade')ev++;return e0.call(this,t,d)};stepOnly(600,(w,I)=>{I.mx=I.mz=0;I.held[ip]=1;p.life=w.C.life;p.br=99;w.ev.length=0});w.hurt=o;w.emit=e0;return {enemigos:L.length,llegan:at,hieren:da,evasion:ev,distancia:L.map(m=>+Math.hypot(m.x-p.x,m.z-p.z).toFixed(1))}}"""));pg.evaluate("run(3)");pg.screenshot(path='out/ph3.png')
    print('zancada',pg.evaluate("""()=>{const w=__g.w,p=w.p;w.mobs.forEach(m=>{m.dead=1;m.dt=9});__g.inp.held[ip]=0;__g.inp.mx=0;stepOnly(100);p.foam=0;const R=w.ter.rooms[1];p.x=R.x-3;p.z=R.z;__g.R.cx=p.x;__g.R.cz=p.z;__g.R.env.t=0;run(6);window.zx=p.x;const q=[];for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]]){p.cds[ip]=0;p.flk=null;const x=p.x,z=p.z;w.p.dir=Math.atan2(b,a);w.use(ip,null);q.push(+Math.hypot(p.x-x,p.z-z).toFixed(2),+p.cds[ip].toFixed(2),+w.ter.sdf(p.x,p.z).toFixed(1))}p.x=x0=R.x-3;p.z=R.z;p.cds[ip]=0;return q}"""))
    pg.evaluate("run(3)");pg.wait_for_timeout(100);pg.screenshot(path='out/ph4.png');pg.evaluate("run(2,(w,I)=>{I.mx=1;I.mz=0;I.held[ip]=1})");pg.wait_for_timeout(100);pg.screenshot(path='out/ph5.png')
shot.run('site/index.html',None,760,360,js,500)
