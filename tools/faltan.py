# ¿Se dibuja todo lo que se puede usar? Pueblos (puestos y piezas de TOWNS) y objetos de cada zona: python3 faltan.py [zonas]. Pásalo tras tocar Env.build o los choques
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
Z=sys.argv[1] if len(sys.argv)>1 else 't1,t2,t3,t4,a1,n1,a2,n2,n3,a3,a4,n4,n5,a5,n6,a6,a7,n7,n8,a8,a9,a10,a11,a12'
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate("window.requestAnimationFrame=()=>0");pg.evaluate(play2.SETUP.replace("h.zone=6;",""));mal=0
    pg.evaluate("()=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);window.HH=h;__g.st.heroes.push(h);__g.start(h)}")
    for z in Z.split(','):
        r=pg.evaluate("""async z=>{const S=await import('./src/story.js'),{TOWNS}=await import('./src/deco.js');HH.done={};HH.qd={};if(z[0]=='t'){__g.town(+z[1])}else __g.go({...S.ZONE[z]});run(2);const w=__g.w,E=__g.R.env,F=[];const hay=(k,x,z)=>E.pools.some(p=>p.k.replace(/_[23]$/,'')===k&&p.l.some(q=>Math.hypot(q[0]-x,q[2]-z)<3));
        let n=0;if(z[0]=='t'&&(w.z.act!==+z[1]||w.obj.filter(o=>o.k.startsWith('st_')).length<4||!w.npc.length))F.push('no se ha entrado bien: acto '+w.z.act+' puestos '+w.obj.length);for(const o of w.obj){n++;if(o.k.startsWith('st_')?!hay(o.k,o.x,o.z):!o.mesh&&!o.fuera)F.push(o.k)}if(w.z.hub)for(const [k,x,z] of TOWNS[w.z.act]){n++;if(!hay(k,x,z)&&k!=='palm')F.push(k+'@'+x+','+z)}if(z[0]=='t'){const C=await import('./src/choque.js'),T=w.ter,st=.25,N=200,v=new Set(),Q=[[0,6]],O=w.obj.filter(o=>o.k.startsWith('st_'));v.add('0,6');for(let i=0;i<Q.length;i++){const [a,b]=Q[i];for(const [u,q] of [[1,0],[-1,0],[0,1],[0,-1]]){const A=a+u,B=b+q,k=A+','+B;if(v.has(k)||Math.abs(A)>N||Math.abs(B)>N)continue;const p={x:A*st,z:B*st};T.push(p,.55);for(const o of O)C.aparta(p,C.cajasObj(o),.42);if(Math.hypot(p.x-A*st,p.z-B*st)>.03)continue;v.add(k);Q.push([A,B])}}
        for(const o of [...w.obj.filter(o=>o.ask),...w.npc.map(n=>({...n,k:n.name,r:2.2}))])if(!Q.some(([a,b])=>Math.hypot(a*st-o.x,b*st-o.z)<o.r-.2))F.push('no se llega a '+o.k)}return[n,F]}""",z);mal+=len(r[1]);print(z,r[0],'piezas','FALTAN '+' '.join(r[1]) if r[1] else 'bien',flush=True)
    print('faltan',mal)
shot.run('site/index.html',None,660,360,js,500)
