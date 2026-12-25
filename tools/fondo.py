# ¿Aparece o desaparece decorado dentro de la pantalla al moverse? Recorre las salas a pasos cortos y compara lo dibujado con lo que la cámara debería ver.
# python3 fondo.py jardin,firmamento [carpeta=site]  -> fallos por bioma y /tmp/fondo_*.png
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
Z=sys.argv[1].split(',');D=sys.argv[2] if len(sys.argv)>2 else 'site'
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("""()=>{const h=mk('rompe',14,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};h.name='J';__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{}}""")
    for z in Z:
        r=pg.evaluate("""async z=>{const T=await import(performance.getEntriesByType('resource').map(e=>e.name).find(n=>/three[^/]*\\.js/.test(n)));Math.random=(s=>()=>{s=s*16807%2147483647;return s/2147483647})(77);__g.go({id:'x',n:'',b:z,lv:9,size:6,num:20});const w=__g.w,R=__g.R,E=R.env;w.mobs.forEach(m=>{m.dead=1;m.dt=9});document.querySelector('#hud').style.display='none';R.fade=1;run(2);
          const D=R.draw;R.draw=()=>{};let mal={},n=0,max=0,t=0,C=0;const rm=w.ter.rooms;for(let i=0;i+1<rm.length;i++)for(let k=0;k<30;k++){const a=rm[i],b=rm[i+1];w.p.x=a.x+(b.x-a.x)*k/30;w.p.z=a.z+(b.z-a.z)*k/30;w.p.life=w.C.life;for(let j=0;j<4;j++){const q=performance.now();R.frame(1/30,w,{});t+=performance.now()-q;C++}
            R.cam.updateMatrixWorld();const F=new T.Frustum().setFromProjectionMatrix(new T.Matrix4().multiplyMatrices(R.cam.projectionMatrix,R.cam.matrixWorldInverse));let tot=0;for(const o of E.pools){const S=new Set(),M=o.m.instanceMatrix.array;tot+=o.m.count;for(let c=0;c<o.m.count;c++)S.add(M[c*16+12].toFixed(2)+','+M[c*16+14].toFixed(2));if((E.den??1)<1&&/^s_/.test(o.k))continue;const g=o.m.geometry;g.boundingBox||g.computeBoundingBox();const y=(g.boundingBox.min.y+g.boundingBox.max.y)/2;for(const e of o.l){const v=new T.Vector3(e[0],e[1]+y*e[3],e[2]);if(v.distanceTo(R.cam.position)<E.L.far&&F.containsPoint(v)){n++;if(!S.has(Math.fround(e[0]).toFixed(2)+','+Math.fround(e[2]).toFixed(2)))mal[o.k]=(mal[o.k]||0)+1}}}max=Math.max(max,tot)}
          R.draw=D;const q=rm[2];w.p.x=q.x;w.p.z=q.z-q.r*.6;w.ter.push(w.p,1);R.cx=w.p.x;R.cz=w.p.z;R.frame(1/30,w,{});return[mal,n,max,(t/C).toFixed(2)]}""",z)
        print(z,'faltan en pantalla',sum(r[0].values()),'de',r[1],dict(sorted(r[0].items(),key=lambda e:-e[1])[:6]),'· piezas a la vez',r[2],'· ms por fotograma',r[3]);pg.screenshot(path=f'/tmp/fondo_{D.strip("/").replace("/","_")}_{z}.png')
shot.run(D+'/index.html',None,804,360,js,500)
