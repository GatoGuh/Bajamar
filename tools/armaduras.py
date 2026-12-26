# Lámina de armaduras a cuerpo entero sobre el héroe: armaduras.py salida.jpg clase:familia[grado][,únicos con +hueco=id][@vestigio] … [--atras] [--giro=rad] [--zoom=1.6 --alto=1.3] (de cerca)
# Ejemplo: armaduras.py /tmp/a.jpg rompe:plate0 rompe:plate2 rompe:plate1+body=caldera arpon:scale2@brasa
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import base64,shot,play2,cv2,numpy as np
O=sys.argv[1];GI=next((float(a[7:]) for a in sys.argv if a.startswith('--giro=')),None);ZO=next((float(a[7:]) for a in sys.argv if a.startswith('--zoom=')),1.);AL=next((float(a[7:]) for a in sys.argv if a.startswith('--alto=')),1.02);A=[a for a in sys.argv[2:] if a[:2]!='--'];AT='--atras' in sys.argv;COL=6
def js(pg):
    er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP);R=[]
    pg.evaluate("""async()=>{const T=await import('./lib/three.module.js'),{Hero}=await import('./src/hero.js'),I=await import('./src/items.js');const S=new T.Scene();S.background=new T.Color('#3a3632');S.add(new T.HemisphereLight('#b8b8c8','#4a3a30',1.5));const d=new T.DirectionalLight('#ffe8c8',2.8);d.position.set(2,3,3);S.add(d);const e=new T.DirectionalLight('#8090c0',1.4);e.position.set(-3,2,-3);S.add(e);const c=new T.PerspectiveCamera(20,.6,.05,50);__g.loop=()=>{};
    window.arm=(cl,f,t,un,v,a,zo,al)=>{const eq={weapon:{u:'w'+Math.random(),b:{rompe:'weapon_anchor',arpon:'weapon_harpoon',farera:'weapon_lantern'}[cl]+t,lv:30,r:0,aff:[]}};for(const s of['helm','body','gloves','boots']){eq[s]={u:'x'+Math.random(),b:s+'_'+f+t,lv:30,r:0,aff:[]};if(v)eq[s].v=v}for(const q of un){const[s,id]=q.split('=');eq[s]=I.makeUnique(id,30)}const m=new Hero(cl);m.equip(eq);m.root.rotation.y=a;for(let i=0;i<4;i++)m.pose(.02,0);S.children.filter(o=>o.isH).forEach(o=>S.remove(o));m.root.isH=1;S.add(m.root);m.root.updateMatrixWorld(true);c.zoom=zo;c.position.set(0,al+.13,6.3);c.lookAt(0,al,0);c.updateProjectionMatrix();const q=__g.R.R;q.setRenderTarget(null);q.setPixelRatio(1);q.setSize(420,700,false);q.render(S,c);let n=0;m.meshes.forEach(o=>n+=(o.geometry.index?.count||0)/3);const pp=m.meshes.map(o=>((o.geometry.index?.count||0)/3)|0);window.pp=pp;return[q.domElement.toDataURL('image/jpeg',.93),n|0]};for(const q of document.querySelectorAll('body>*'))if(!q.querySelector('canvas')&&q.tagName!=='CANVAS')q.style.display='none'}""")
    for s in A:
        s0=s;v=None
        if '@' in s: s,v=s.split('@')
        p=s.split('+');cl,ft=p[0].split(':')
        u,n=pg.evaluate("a=>arm(...a)",[cl,ft[:-1],int(ft[-1]),p[1:],v,GI if GI is not None else 3.6 if AT else .35,ZO,AL]);im=cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),1);cv2.putText(im,f'{s0} {n}',(8,20),0,.45,(120,255,255),1);R.append(im);print(s0,n,pg.evaluate('pp'))
    while len(R)%min(COL,len(A)):R.append(R[0]*0)
    k=min(COL,len(A));cv2.imwrite(O,np.vstack([np.hstack(R[i:i+k]) for i in range(0,len(R),k)]),[1,88]);print(er[:3])
if __name__=='__main__': shot.run('site/index.html',None,700,700,js,1000)
