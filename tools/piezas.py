# Galería de decorados con la cámara y la luz del juego: python3 piezas.py zona pieza,pieza,... salida.png
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("""([z,K])=>import('./src/story.js').then(async S=>{const E=await import('./src/env.js');const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};h.way={a1:1};h.name='J';__g.st.heroes.push(h);__g.start(h);__g.go({...S.ZONE[z]});const w=__g.w,T=w.ter;w.mobs.forEach(m=>{m.dead=1;m.x=999});w.obj.forEach(o=>{if(o.mesh)o.mesh.visible=false});run(2);const V=__g.R.env;for(const p of V.pools){p.l=[]}const r=w.p;const n=Math.min(4,K.length);K.forEach((k,i)=>{const p=V.pool(k,[[r.x-7.5+(i%n)*(15/(n-1||1)),0,r.z-4.6+(i/n|0)*5.6,1,0,1]]);V.pools.push(p)});V.cull(r.x,r.z);__g.R.env.gg.attributes.position.array.forEach((v,i,a)=>{if(i%3===1)a[i]=0});V.gg.attributes.position.needsUpdate=true;document.querySelector('#hud').style.display='none';document.querySelector('#big').innerHTML='';__g.R.cx=r.x;__g.R.cz=r.z;run(3);document.querySelector('#big').innerHTML='';window.TR=K.map(k=>k+' '+(E.decoGeo(k,V.L,'').index.count/3|0)).join(', ')})""",[sys.argv[1],sys.argv[2].split(',')])
    print(pg.evaluate("TR"));pg.wait_for_timeout(250);pg.screenshot(path=sys.argv[3])
shot.run('site/index.html',None,1100,520,js,500)
