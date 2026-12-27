# Los pueblos como se ven en el juego (844×390): python3 pueblos.py salida.jpg [1,2,3,4] [x:z,x:z] [solo código JS antes de dibujar]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
A=sys.argv+['']*4;Z=[int(a) for a in (A[2] or '1,2,3,4').split(',')];P=[tuple(map(float,q.split(':'))) for q in (A[3] or '0:-3,-9:-3,9:-4,13:1').split(',')];X=A[4]
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("()=>{const h=mk('arpon',14,[],'scale','harpoon',[{s:'arpon',sup:[]},null,null,null]);for(const s in h.eq)delete h.eq[s].v;h.done={};h.name='J';__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{}}")
    H=[]
    for z in Z:
        pg.evaluate("z=>import('./src/story.js').then(S=>{let w0;Math.random=(s=>()=>{s=s*16807%2147483647;return s/2147483647})(77);__g.town(z);w0=__g.w})",z);pg.wait_for_timeout(300);I=[]
        if X: pg.evaluate("async()=>{"+X+"}")
        for x,y in P:
            pg.evaluate("([x,z])=>{const w=__g.w;w.p.x=x;w.p.z=z;for(let k=0;k<9;k++)w.ter.push(w.p,1);__g.R.env.t=0;__g.R.cx=w.p.x;__g.R.cz=w.p.z;document.querySelector('#hud').style.display='none';__g.R.fade=1;run(4,w=>{});document.querySelector('#big').innerHTML='';const i=__g.R.r?.info?.render;window.__tri=i?i.triangles:0}",[x,y]);pg.wait_for_timeout(120);I.append(cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=94),np.uint8),1))
        while len(I)%2:I.append(I[0]*0)
        H+=[np.hstack(I[k:k+2]) for k in range(0,len(I),2)];print('pueblo',z,pg.evaluate('window.__tri'))
    cv2.imwrite(A[1],np.vstack(H),[1,90])
shot.run('site/index.html',None,844,390,js,500)
