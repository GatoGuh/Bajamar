# El héroe andando contra las piezas, para ver si se para donde toca: python3 pegado_ver.py salida.jpg n8:q_gnomon,t1:pozo,...  (zona:pieza[:grados desde los que llega, 90 = desde la cámara])
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate("window.requestAnimationFrame=()=>0");pg.evaluate(play2.SETUP.replace("h.zone=6;",""));I=[]
    pg.evaluate("()=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};window.HH=h;__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{}}")
    for e in sys.argv[2].split(','):
        z,k,*g=e.split(':');g=float(g[0]) if g else 90
        r=pg.evaluate("""async([z,k,g])=>{const S=await import('./src/story.js'),C=await import('./src/choque.js');let q=77;Math.random=()=>{q=q*16807%2147483647;return q/2147483647};HH.done={};HH.qd={};const t0=performance.now();__g.go(z[0]=='t'?S.town(+z[1]):{...S.ZONE[z]});const ms=performance.now()-t0;run(1);const w=__g.w,T=w.ter;w.mobs=[];w.mis.forEach(m=>m.step=()=>{});
        const L=[...__g.R.env.dec0.filter(p=>p.k===k&&!p.fuera).map(p=>({x:p.q[0],z:p.q[2],L:p.L})),...w.obj.filter(o=>o.k===k).map(o=>({x:o.x,z:o.z,L:C.cajasObj(o)}))];L.sort((a,b)=>T.suelo(b.x,b.z)-T.suelo(a.x,a.z));const o=L[0];if(!o)return 'no hay';const a=g*Math.PI/180,R=4;w.p.x=o.x+Math.cos(a)*R;w.p.z=o.z+Math.sin(a)*R;
        run(70,(w,I)=>{w.p.life=w.C.life;const d=Math.hypot(o.x-w.p.x,o.z-w.p.z)||1;I.mx=(o.x-w.p.x)/d;I.mz=(o.z-w.p.z)/d});run(3,(w,I)=>{I.mx=I.mz=0});document.querySelector('#hud').style.display='none';document.querySelector('#big').innerHTML='';return [Math.min(...o.L.map(b=>C.lejos(b,w.p.x,w.p.z))).toFixed(2),'entrada ms',ms.toFixed(0)]}""",[z,k,g]);pg.wait_for_timeout(150);im=cv2.imdecode(np.frombuffer(pg.screenshot(timeout=120000,type='jpeg',quality=94),np.uint8),1);cv2.putText(im,e+' '+str(r),(6,20),0,.5,(255,255,255),1);I.append(im);print(e,r)
    while len(I)%3:I.append(I[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+3]) for i in range(0,len(I),3)]),[1,90])
shot.run('site/index.html',None,660,360,js,500)
