# Cabezas de los tres héroes de cerca, sin casco: caras.py salida.jpg [clases]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import base64,shot,play2,cv2,numpy as np
O=sys.argv[1];CL=(sys.argv[2] if len(sys.argv)>2 else 'rompe,arpon,farera').split(',')
VI=[(-.45,.03,float(sys.argv[3])),(.5,.03,float(sys.argv[3]))] if len(sys.argv)>3 else [(-.5,.03,1.15),(.3,.03,1.15),(1.1,.03,1.15),(2.8,.05,1.25)]
def js(pg):
    er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP);R=[]
    pg.evaluate("""async()=>{const T=await import('./lib/three.module.js'),{Hero}=await import('./src/hero.js'),{newHero}=await import('./src/stats.js');const S=new T.Scene();S.background=new T.Color('#3a3632');S.add(new T.HemisphereLight('#b8b8c8','#4a3a30',1.5));const d=new T.DirectionalLight('#ffe8c8',2.6);d.position.set(2,3,3);S.add(d);const e=new T.DirectionalLight('#8090c0',1.2);e.position.set(-3,2,-3);S.add(e);const c=new T.PerspectiveCamera(22,1,.05,50);__g.loop=()=>{};
    window.cara=(k,a,y,z)=>{const h=newHero(k);for(const s in h.eq)if(s==='helm')h.eq[s]=null;const m=new Hero(k);m.equip({...h.eq,helm:null});m.root.rotation.y=a;for(let i=0;i<4;i++)m.pose(.02,0);S.children.filter(o=>o.isH).forEach(o=>S.remove(o));m.root.isH=1;S.add(m.root);m.root.updateMatrixWorld(true);const p=new T.Vector3().setFromMatrixPosition(m.b.head.matrixWorld);c.aspect=innerWidth/innerHeight;c.position.set(p.x,p.y+.1+y,p.z+z);c.lookAt(p.x,p.y+.07,p.z);c.updateProjectionMatrix();const q=__g.R.R;q.setRenderTarget(null);q.setPixelRatio(1);q.setSize(700,700,false);q.render(S,c);return q.domElement.toDataURL('image/jpeg',.93)};for(const q of document.querySelectorAll('body>*'))if(!q.querySelector('canvas')&&q.tagName!=='CANVAS')q.style.display='none'}""")
    for k in CL:
        L=[]
        for a,y,z in VI:
            u=pg.evaluate("([k,a,y,z])=>cara(k,a,y,z)",[k,a,y,z]);L.append(cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1))
        R.append(np.hstack(L))
    cv2.imwrite(O,np.vstack(R),[1,88]);print(er[:3])
if __name__=='__main__': shot.run('site/index.html',None,700,700,js,1000)
