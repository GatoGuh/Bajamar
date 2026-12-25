# El mar contra las rocas: python3 mar_ver.py salida.jpg [sitios] [segundos entre fotogramas] [zoom; negativo = solo rocas de la arena]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
o=sys.argv[1];z=float((sys.argv+[0]*9)[4] or 1);n=int((sys.argv+[0]*9)[2] or 3);dt=float((sys.argv+[0]*9)[3] or .9)
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    k=pg.evaluate("""async n=>{const S=await import('./src/story.js');const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};__g.st.heroes.push(h);__g.start(h);let q=77;Math.random=()=>{q=q*16807%2147483647;return q/2147483647};__g.go({...S.ZONE.a4});const w=__g.w,R=__g.R;w.mobs.forEach(m=>{m.dead=1;m.x=999});document.querySelector('#hud').style.display='none';run(1);
      const cam=[];for(const o of [...R.env.mar.pts].sort((a,b)=>b.ex-a.ex))if((window.ORI?w.ter.sdf(o.x,o.z)>-1.9:o.nz>.1)&&[0,.8,1.57,2.3,3.1,-.8,-2.3].some(a=>w.ter.sdf(o.x+Math.cos(a)*5,o.z+Math.sin(a)*5)>.8)&&!cam.some(q=>Math.hypot(q[0]-o.x,q[1]-o.z)<7))cam.push([o.x,o.z]);window.CAM=cam;return cam.length}""",n)
    pg.evaluate('z=>{window.ZOOM=Math.abs(z);window.ORI=z<0}',z);print('sitios',k);F=[]
    for i in range(min(n,k)):
        pg.evaluate("""i=>{const w=__g.w,R=__g.R,[x,z]=CAM[i];window.FIJA=()=>{w.p.x=x;w.p.z=z+1;R.cx=x;R.cz=z+1;w.p.life=w.C.life;if(R.hero)R.hero.root.scale.setScalar(.001)};FIJA();R.env.t=0;if(window.ZOOM)R.cam.zoom=ZOOM,R.cam.updateProjectionMatrix();R.fade=1;R.frame(1/12,w,__g.ui||{});document.querySelector('#big').innerHTML=''}""",i);f=[]
        for j in range(4):
            pg.evaluate("k=>{window.DT=1/12;for(let i=0;i<k;i++){FIJA();__g.R.frame(1/12,__g.w,__g.ui||{})}}",round(dt*12));pg.wait_for_timeout(80);f.append(cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1))
        F.append(np.vstack([np.hstack(f[:2]),np.hstack(f[2:])]))
    cv2.imwrite(o,np.vstack(F),[1,90])
shot.run('site/index.html',None,800,400,js,1000)
