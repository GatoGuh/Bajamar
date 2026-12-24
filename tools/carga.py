# Triángulos y llamadas de dibujo por zona, en varias salas (aproxima lo que le cuesta a la gráfica): python3 carga.py a1,n1,n2
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    for z in sys.argv[1].split(','):
        print(z,pg.evaluate("""z=>import('./src/story.js').then(S=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};__g.st.heroes.push(h);__g.start(h);let q=77;Math.random=()=>{q=q*16807%2147483647;return q/2147483647};__g.go({...S.ZONE[z]});const w=__g.w,R=__g.R,G=R.R,L=[];run(1);G.info.autoReset=false;for(const r of w.ter.rooms.slice(0,6)){w.p.x=r.x;w.p.z=r.z;R.cx=r.x;R.cz=r.z;R.env.t=0;run(1);G.info.reset();run(1);L.push([G.info.render.triangles/1000|0,G.info.render.calls])}return 'miles de triángulos (con sombra) '+L.map(l=>l[0]).join(' ')+' · llamadas '+L.map(l=>l[1]).join(' ')})""",z))
shot.run('site/index.html',None,660,360,js,1000)
