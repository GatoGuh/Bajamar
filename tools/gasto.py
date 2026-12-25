# Qué piezas gastan más triángulos en cada zona (media de varias salas): python3 gasto.py n3,a8
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    for z in sys.argv[1].split(','):
        print(z,pg.evaluate("""z=>import('./src/story.js').then(S=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};__g.st.heroes.push(h);__g.start(h);let q=77;Math.random=()=>{q=q*16807%2147483647;return q/2147483647};__g.go({...S.ZONE[z]});const w=__g.w,R=__g.R,A={};run(1);const n=6;for(const r of w.ter.rooms.slice(0,n)){R.env.cull(r.x,r.z);w.p.x=r.x;w.p.z=r.z;R.cx=r.x;R.cz=r.z;R.env.t=0;run(1);for(const p of R.env.pools){const t=p.m.geometry.index.count/3*p.m.count/n;A[p.k]=(A[p.k]||0)+t}}return Object.entries(A).sort((a,b)=>b[1]-a[1]).slice(0,12).map(([k,v])=>k+' '+(v/1000).toFixed(1)+'k('+R.env.pools.filter(p=>p.k===k).map(p=>p.m.geometry.index.count/3)+')').join('  ')})""",z))
shot.run('site/index.html',None,660,360,js,1000)
