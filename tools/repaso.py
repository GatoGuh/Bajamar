# Repaso visual de zonas de campaña: python3 repaso.py a7,a8 [puntos=6] [cls] -> out/r_a7.png (hoja con varias vistas por zona)
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np,time
Z=sys.argv[1].split(',');N=int(sys.argv[2]) if len(sys.argv)>2 else 6
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("()=>{const h=mk('arpon',14,[],'scale','harpoon',[{s:'arpon',sup:[]},{s:'cardumen',sup:['banco']},null,null]);for(const s in h.eq)delete h.eq[s].v;h.done={};h.name='J';__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{}}")
    for z in Z:
        t=time.time();pg.evaluate("z=>import('./src/story.js').then(S=>{Math.random=(s=>()=>{s=s*16807%2147483647;return s/2147483647})(77);__g.go({...S.ZONE[z]});const w=__g.w;w.mobs.forEach(m=>{if(!m.boss){m.dead=1;m.dt=9}})})",z);I=[]
        for i in range(N):
            pg.evaluate("([i,N])=>{const w=__g.w,R=w.ter.rooms,r=R[Math.min(R.length-1,Math.floor(i*R.length/N))],a=i*2.4;w.p.x=r.x+Math.cos(a)*r.r*.55;w.p.z=r.z+Math.sin(a)*r.r*.5;for(let k=0;k<9;k++)w.ter.push(w.p,1);w.p.inv=99;__g.R.env.t=0;__g.R.cx=w.p.x;__g.R.cz=w.p.z;document.querySelector('#hud').style.display='none';__g.R.fade=1;w.nodrop=1;w.loot=[];w.obj.forEach(o=>{if(o.k==='chest'&&Math.hypot(o.x-w.p.x,o.z-w.p.z)<4)w.p.x+=5});run(4,w=>{w.p.life=w.C.life});document.querySelector('#big').innerHTML=''}",[i,N]);pg.wait_for_timeout(120);I.append(cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=92),np.uint8),1))
        while len(I)%2:I.append(I[0]*0)
        cv2.imwrite(f'/home/claude/bajamar/tools/out/r_{z}.png',np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]));print(z,round(time.time()-t,1),'s')
shot.run('site/index.html',None,844,390,js,500)
