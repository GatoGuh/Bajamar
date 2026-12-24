# Mira un sitio concreto: python3 punto.py zona indice_de_repaso total salida.png [zoom]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
z,i,N,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];Zm=float(sys.argv[5]) if len(sys.argv)>5 else 1
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("()=>{const h=mk('arpon',14,[],'scale','harpoon',[{s:'arpon',sup:[]},{s:'cardumen',sup:['banco']},null,null]);for(const s in h.eq)delete h.eq[s].v;h.done={};h.name='J';__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{}}")
    pg.evaluate("z=>import('./src/story.js').then(S=>{Math.random=(s=>()=>{s=s*16807%2147483647;return s/2147483647})(77);__g.go({...S.ZONE[z]});const w=__g.w;w.mobs.forEach(m=>{if(!m.boss){m.dead=1;m.dt=9}})})",z)
    pg.evaluate("([i,N,Z])=>{const w=__g.w,R=w.ter.rooms,r=R[Math.min(R.length-1,Math.floor(i*R.length/N))],a=i*2.4;w.nodrop=1;w.p.x=r.x+Math.cos(a)*r.r*.55;w.p.z=r.z+Math.sin(a)*r.r*.5;for(let k=0;k<9;k++)w.ter.push(w.p,1);document.querySelector('#hud').style.display='none';__g.R.cx=w.p.x;__g.R.cz=w.p.z;__g.R.env.t=0;__g.R.cam.zoom=Z;__g.R.cam.updateProjectionMatrix();run(12);__g.R.env.t=0;run(2);document.querySelector('#big').innerHTML=''}",[i,N,Zm]);pg.wait_for_timeout(200);pg.screenshot(path=out)
shot.run('site/index.html',None,1200,560,js,500)
