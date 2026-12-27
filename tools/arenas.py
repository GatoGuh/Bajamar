# Arenas de los jefes: vista de juego con el jefe y vista abierta de la sala. python3 arenas.py salida_base -> _juego.jpg y _abierta.jpg
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
o=sys.argv[1];Z=['a3','a6','a9','a12'];J=[];A=[]
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("""async()=>{const S=await import('./src/story.js');window.S_=S;const h=mk('rompe',22,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};__g.st.heroes.push(h);__g.start(h)}""")
    for z in Z:
        print(z,pg.evaluate("""z=>{let q=4242;Math.random=()=>{q=q*16807%2147483647;return q/2147483647};__g.go({...S_.ZONE[z]});const w=__g.w,R=__g.R;if(z==='a3')w.mis[0]?.sigue?.();const b=w.bossM||w.mobs.find(m=>m.boss)||{x:w.ter.end.x,z:w.ter.end.z-3};w.mobs.forEach(m=>{if(m!==b){m.dead=1;m.x=999}});document.querySelector('#hud').style.display='none';window.B_=b;window.V=(dz,zoom,al)=>{const r=w.ter.rooms.reduce((a,c)=>Math.hypot(c.x-b.x,c.z-b.z)<Math.hypot(a.x-b.x,a.z-b.z)?c:a);w.p.x=al?r.x:b.x-1.6;w.p.z=al?r.z+dz:b.z+dz;w.p.a=-1.5;R.cx=w.p.x;R.cz=w.p.z;R.fade=1;for(let i=0;i<4;i++){w.p.life=w.C.life;R.env.t=0;R.frame(1/20,w,__g.ui||{})}document.querySelector('#big').innerHTML='';return r.r};w.ev&&(w.ev.length=0);run(2);return [b.x.toFixed(1),b.z.toFixed(1),V(4,1).toFixed(1)]+''}""",z))
        pg.wait_for_timeout(150);J.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1))
        # vista abierta: se aleja la cámara por el mismo eje
        pg.evaluate("""()=>{const R=__g.R,c=R.cam;c.zoom=.42;c.updateProjectionMatrix();R.S.fog.near*=2.2;R.S.fog.far*=2.2;V(2,1,1);V(2,1,1)}""");pg.wait_for_timeout(150);A.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1));pg.evaluate("()=>{__g.R.cam.zoom=1;__g.R.cam.updateProjectionMatrix()}")
shot.run('site/index.html',None,1000,500,js,1000)
for n,l in(('juego',J),('abierta',A)): cv2.imwrite(f'{o}_{n}.jpg',np.vstack([np.hstack(l[:2]),np.hstack(l[2:])]),[1,90])
