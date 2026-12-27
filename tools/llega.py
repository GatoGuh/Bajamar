# ¿Puede el héroe llegar a la salida, a todas las salas y a todo lo que se usa, con decorados y piezas de misión chocando? python3 llega.py [zonas] [mapas por zona]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
Z=sys.argv[1] if len(sys.argv)>1 else 'a1,n1,a2,n2,n3,a3,a4,n4,n5,a5,n6,a6,a7,n7,n8,a8,a9,a10,a11,a12';N=int(sys.argv[2]) if len(sys.argv)>2 else 12
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.set_default_timeout(0);pg.evaluate("window.requestAnimationFrame=()=>0");pg.evaluate(play2.SETUP.replace("h.zone=6;",""));T=0
    pg.evaluate("()=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);window.HH=h;__g.st.heroes.push(h);__g.start(h)}")
    for z in Z.split(','):
        r=pg.evaluate("""async([z,N])=>{const S=await import('./src/story.js'),C=await import('./src/choque.js'),{World}=await import('./src/sim.js');const F=[];HH.done={};HH.qd={};
        for(let m=0;m<N;m++){const w=new World(HH,{...S.ZONE[z]});__g.R.env.build(w);const T=w.ter,st=.25,n=704,v=new Uint8Array(n*n),id=(x,z)=>((z+88)/st|0)*n+((x+88)/st|0),O=w.obj.filter(C.frena),libre=(x,z)=>{const p={x,z};T.push(p,.55);for(const o of O)if(Math.abs(o.x-x)+Math.abs(o.z-z)<12)C.aparta(p,C.cajasObj(o),.42);return Math.hypot(p.x-x,p.z-z)<.03},Q=[id(T.start.x,T.start.z)];v[Q[0]]=1;
        for(let i=0;i<Q.length;i++){const k=Q[i];for(const o of [k-1,k+1,k-n,k+n]){if(v[o]||!libre((o%n+.5)*st-88,((o/n|0)+.5)*st-88))continue;v[o]=1;Q.push(o)}}
        const cerca=(x,z,r)=>{for(let a=0;a<6.28;a+=.2)for(let d=0;d<=r;d+=.25)if(v[id(x+Math.cos(a)*d,z+Math.sin(a)*d)])return 1;return 0};
        T.rooms.forEach((r,i)=>{if(!cerca(r.x,r.z,r.r*.5))F.push('sala '+i+(r.side?' lateral':''))});for(const o of w.obj)if(o.ask&&!cerca(o.x,o.z,o.r-.2))F.push(o.k)}return F}""",[z,N]);T+=len(r);print(z,N,'mapas','bien' if not r else 'NO LLEGA A '+' '.join(r),flush=True)
    print('fallos',T)
shot.run('site/index.html',None,320,200,js,500)
