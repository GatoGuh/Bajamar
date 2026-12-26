# Lámina de todo lo que brilla: un recorte de cada tipo de objeto de zona y de pueblo, con su halo. python3 luces.py salida.jpg [zonas] [solo=k,k]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
O=sys.argv[1];Z=(sys.argv[2] if len(sys.argv)>2 else 'a1,n1,a2,n2,n3,a3,a4,n4,n5,a5,n6,a6,a7,a8,a9,a10,a11,a12').split(',');SO=next((a[5:].split(',') for a in sys.argv if a.startswith('solo=')),None)
def js(pg):
    er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""));V=set();L=[]
    pg.evaluate("()=>{const h=mk('farera',14,[],'veil','lantern',[{s:'bengala',sup:[]},null,null,null]);h.done={};h.name='J';__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{};for(const q of['#hud','#big','#toast'])document.querySelector(q).style.display='none'}")
    def caza(z):
        ks=pg.evaluate("()=>[...new Set(__g.w.obj.map(o=>o.k))]")
        for k in ks:
            if k in V or (SO and k not in SO): continue
            V.add(k);pg.evaluate("k=>{const w=__g.w,o=w.obj.find(o=>o.k===k);w.p.x=o.x+(Math.random()>9?1:2.2);w.p.z=o.z+1.6;w.p.inv=99;__g.R.cx=o.x;__g.R.cz=o.z;__g.R.env.t=0;__g.R.fade=1;w.nodrop=1;run(5,w=>{w.p.life=w.C.life});__g.R.cx=o.x}",k);pg.wait_for_timeout(90)
            im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=93),np.uint8),1);H,W=im.shape[:2];c=im[H//2-190:H//2+130,W//2-215:W//2+215].copy();cv2.putText(c,f'{z} {k}',(6,16),0,.45,(120,255,255),1);L.append(c)
    caza('pueblo')
    for z in Z:
        pg.evaluate("z=>import('./src/story.js').then(S=>{Math.random=(s=>()=>{s=s*16807%2147483647;return s/2147483647})(77);__g.go({...S.ZONE[z]});const w=__g.w;w.mobs.forEach(m=>{if(!m.boss){m.dead=1;m.dt=9}else m.hid=1})})",z);caza(z)
    while len(L)%6:L.append(L[0]*0)
    h=30
    for q in range(0,len(L),h): B=L[q:q+h];cv2.imwrite(O.replace('.jpg',f'_{q//h}.jpg'),np.vstack([np.hstack(B[i:i+6]) for i in range(0,len(B),6)]),[1,88])
    print(len(V),er[:3])
shot.run('site/index.html',None,960,540,js,500)
