# ELE=f|c|l fuerza el elemento. Tira de fotogramas de una habilidad del héroe en el juego. habil.py salida.jpg clase arma tela habilidad,apoyo zona [fotogramas,...] [zoom]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import os,shot,play2,cv2,numpy as np
O,CL,AR,TE,HA,ZO=sys.argv[1:7];FR=[int(v) for v in (sys.argv[7] if len(sys.argv)>7 else '8,3,3,3,4,5,6,8').split(',')];Z=float(sys.argv[8]) if len(sys.argv)>8 else 1
def js(pg):
    er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP);pg.evaluate('e=>{window.ELE=e}',os.environ.get('ELE',''));pg.evaluate('h=>{window.HOLD=h}',HA.startswith('remolino'))
    pg.evaluate("""async([cl,ar,te,ha,zo])=>{const S=await import('./src/story.js');const b=ha.split(',');const h=mk(cl,12,[],te,ar,[{s:b[0],sup:b.slice(1)},null,null,null]);if(!window.EL)for(const k in h.eq)if(h.eq[k]?.aff)h.eq[k].aff=[];h.done={};__g.st.heroes.push(h);__g.start(h);__g.go({...S.ZONE[zo]});const w=__g.w,p=w.p,R=w.ter.rooms[1];p.x=R.x-2.5;p.z=R.z+1;const E=w.mobs.slice(0,6);w.mobs=E;w.bossM=null;const q=[[4,0],[6,-2],[6.4,1.4],[2.4,-2.8],[4,2.6],[7.4,-.4]];E.forEach((m,i)=>{m.x=p.x+q[i][0];m.z=p.z+q[i][1];m.hp=m.mx=9e9;m.hid=0;m.el=0;m.mods=[];m.a=3.1});const P=E.map(m=>[m.x,m.z]);window.V=()=>{E.forEach((m,i)=>{m.st=9;[m.x,m.z]=P[i]});p.life=w.C.life;p.br=w.C.breath||99;if(window.HOLD)__g.inp.held[0]=1};for(const s of ['#hud','#big','#toast'])document.querySelector(s).style.display='none';__g.R.cx=p.x+2;__g.R.cz=p.z;run(20,V);if(window.ELE)w.mainEl=()=>ELE;w.use(0,null);__g.R.fade=1}""",[CL,AR,TE,HA,ZO])
    L=[]
    for n in FR:
        pg.evaluate("n=>run(n,V)",n);pg.wait_for_timeout(60);im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=92),np.uint8),1);H,W=im.shape[:2];w,h=int(330/Z),int(209/Z);cx,cy=W//2+70,H//2-80;L.append(cv2.resize(im[max(0,cy-h):cy+h,cx-w:cx+w],(800,507),interpolation=3))
    if len(L)%2: L.append(L[-1]*0)
    cv2.imwrite(O,np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]),[1,88]);print(er[:3])
if __name__=='__main__': shot.run('site/index.html',None,1280,720,js,1000)
