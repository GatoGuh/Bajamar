# Andanada en pantalla, tira de fotogramas -> out/lluvia.jpg
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("""async()=>{const S=await import('./src/story.js');const h=mk('arpon',12,[],'scale','harpoon',[{s:'andanada',sup:['multi']},null,null,null]);h.done={};__g.st.heroes.push(h);__g.start(h);__g.go({...S.ZONE.a2});const w=__g.w,p=w.p,R=w.ter.rooms[1];p.x=R.x-3;p.z=R.z+1.5;const E=w.mobs.slice(0,3);w.mobs=E;w.bossM=null;E.forEach((m,i)=>{m.x=p.x+5+(i-1)*1.7;m.z=p.z-1.5+(i%2);m.hp=m.mx=9e9;m.el=0;m.mods=[]});window.V=()=>{E.forEach(m=>m.st=9);p.life=w.C.life};for(const s of ['#hud','#big','#toast'])document.querySelector(s).style.display='none';__g.R.cx=p.x;__g.R.cz=p.z;run(20,V);w.fire(w.C.sk[0],{a:0,tx:E[1].x,tz:E[1].z},1);__g.R.fade=1}""")
    L=[]
    for n in (5,4,5,6,8,22):
        pg.evaluate("n=>run(n,V)",n);pg.wait_for_timeout(60);im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=90),np.uint8),1);H,W=im.shape[:2];L.append(cv2.resize(im[H//2-190:H//2+90,W//2-60:W//2+360],(840,560)))
    cv2.imwrite('out/lluvia.jpg',np.vstack([np.hstack(L[:2]),np.hstack(L[2:4]),np.hstack(L[4:])]))
if __name__=='__main__': shot.run('site/index.html',None,960,540,js,1000)
