# Secuencia de combate en el juego real, fotograma a fotograma
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np,base64
CLS,FAM,WEP,SK,LV,K,OUT=(sys.argv[1:]+['rompe','plate','anchor','tajo','6','ahogado','q'][len(sys.argv)-1:])[:7]
N=int(sys.argv[8]) if len(sys.argv)>8 else 16;STEP=int(sys.argv[9]) if len(sys.argv)>9 else 3
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("""([c,f,w,sk,lv,k])=>{const h=mk(c,lv,[],f,w,[{s:sk,sup:[]},null,null,null]);for(const s in h.eq)if(h.eq[s]?.v)delete h.eq[s].v;__g.st.heroes.push(h);__g.start(h);__g.go({id:'x',n:'',b:'playa',lv:lv,size:5});const W=__g.w;W.mobs.length=0;W.ter.rooms;const r=W.ter.rooms[1];W.p.x=r.x;W.p.z=r.z;W.calm=0;W.p.a=.6;const n=k==='coralino'?1:4;for(let i=0;i<n;i++){const a=.6+(i-(n-1)/2)*.5,m=W.mob(k,r.x+Math.cos(a)*(2.6+i%2*.5),r.z+Math.sin(a)*(2.6+i%2*.5));m.awake=1;m.a=a+Math.PI;m.cd=k==='x'?0:1.5}__g.R.cx=W.p.x;__g.R.cz=W.p.z;document.querySelector('#hud').style.display='none';document.querySelector('#big').style.display='none';document.querySelector('#toast').style.display='none';run(2)}""",[CLS,FAM,WEP,SK,int(LV),K])
    ims=[]
    for i in range(N):
        pg.evaluate("n=>run(n,(w,I)=>{I.held[0]=1;w.p.life=w.C.life;w.p.br=w.C.breath})",STEP) if STEP>0 else None
        b=pg.screenshot(type='jpeg',quality=90);im=cv2.imdecode(np.frombuffer(b,np.uint8),1);h,w=im.shape[:2];ims.append(im[h//2-190:h//2+130,w//2-210:w//2+210])
    while len(ims)%4: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f'/home/claude/bajamar/tools/out/{OUT}.jpg',np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]));print('tris',pg.evaluate("[__g.R.R.info.render.triangles,__g.R.R.info.render.calls]"))
shot.run('site/index.html',None,960,540,js,1000)
