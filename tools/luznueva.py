# «Luz nueva»: mismo punto con y sin ella, al tamaño del móvil. python3 luznueva.py salida.jpg a7,a3,a1=coral [puntos=1,3,5] [semilla=77] [calidad=media]
# Debajo de cada pareja imprime lo que tarda en hornear. Un punto con letras (blossom:0) se coloca junto a esa pieza; con blossom:0:3:1 se eligen los metros a la derecha y hacia la cámara.
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
# --solo: solo la luz nueva, en rejilla de dos columnas
SOLO='--solo' in sys.argv;A=[a for a in sys.argv[1:] if a[:2]!='--']+[None]*5;O=A[0];Z=A[1].split(',');N=(A[2] or '1,3,5').split(',');SE=int(A[3] or 77);Q=A[4] or 'media';I=[]
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("q=>{const h=mk('rompe',14,[],'plate','anchor',[{s:'tajo',sup:[]},{s:'salto',sup:[]},null,null]);for(const s in h.eq)delete h.eq[s].v;h.done={};h.name='J';__g.st.opt.q=q;__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{};const R=__g.R;R.setQ(q);R.auto=false;R.scale=1;R.applyQ();document.querySelector('#hud').style.display='none'}",Q)
    for z in Z:
        pg.evaluate("async([z,m])=>{const S=await import('./src/story.js'),r=await import('./src/rng.js');__g.R.opt=__g.st.opt;__g.st.opt.luz=0;Math.random=(s=>()=>{s=s*16807%2147483647;return s/2147483647})(m);r.R.f=()=>Math.random();const [z0,b]=z.split('=');__g.go({...S.ZONE[z0],...(b?{b,id:'x',boss:null}:{})});__g.w.step=function(d){this.t+=d}}",[z,SE])
        for i in N:
            pg.evaluate("""i=>{const w=__g.w,R=w.ter.rooms;if(isNaN(+i)){const [k,n,d,e]=i.split(':'),L=__g.R.env.pools.filter(p=>p.k===k).flatMap(p=>p.l).filter(e=>w.ter.sdf(e[0]-2,e[2]+4.6)>1).concat(w.obj.filter(o=>o.k===k).map(o=>[o.x,0,o.z])),q=L[(+n||0)%Math.max(1,L.length)]||[0,0,0];w.p.x=q[0]+(+d||-2);w.p.z=q[2]+(+e||4.6)}else{i=+i;const r=R[i%R.length],a=(i+(i/R.length|0))*2.4;w.p.x=r.x+Math.cos(a)*r.r*.35;w.p.z=r.z+Math.sin(a)*r.r*.3}for(let k=0;k<9;k++)w.ter.push(w.p,1);w.p.a=.6;w.loot=[];let n=0;w.mobs.forEach(m=>{if(m.boss)return;m.dead=1;m.dt=9;if(n<4){m.dead=0;m.dt=0;m.x=w.p.x+[3,-3.4,4.6,-1.6][n];m.z=w.p.z+[-2,-2.6,1.6,2.9][n];m.a=Math.atan2(w.p.z-m.z,w.p.x-m.x);m.w=0;m.hid=0;n++}});const G=__g.R,D=G.draw;G.env.t=0;G.cx=w.p.x+.2;G.cz=w.p.z+.2;G.draw=()=>{};run(3);G.env.t=0;run(14);G.draw=D;document.querySelector('#big').innerHTML=''}""",i)
            for m in((1,) if SOLO else (0,1)):
                pg.evaluate("m=>{const G=__g.R;G.opt.luz=m;G.cambiaLuz();G.shake=0;G.fade=1;run(2)}",m);pg.wait_for_timeout(60);im=cv2.imdecode(np.frombuffer(pg.screenshot(),np.uint8),1);cv2.putText(im,z+' '+i if SOLO else ['antes','luz nueva'][m],(8,18),0,.5,(230,240,250),1,16);I.append(im)
        print(z,'horneado',pg.evaluate("__g.R.env.msLuz|0"),'ms')
shot.run('site/index.html',None,660,360,js,500);I+=[I[-1]*0]*(len(I)%2);cv2.imwrite(O,np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]),[1,92])
