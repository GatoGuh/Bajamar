# Un único puesto en el héroe, visto por delante, por detrás y en juego. unicos.py salida.jpg clase arma tela "hueco:único,…"
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
O,CL,AR,TE,EQ=sys.argv[1:6];EQ2=EQ+' '.join(sys.argv[6:]) # al final se puede pedir otra escena: thorns (espinas)
def js(pg):
    er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP);L=[]
    pg.evaluate("""async([cl,ar,te,eq])=>{const S=await import('./src/story.js'),I=await import('./src/items.js');const h=mk(cl,16,[],te,ar,[{s:cl==='rompe'?'tajo':'arpon',sup:[]},null,null,null]);for(const s in h.eq)delete h.eq[s].v;for(const q of eq.split(',')){const[a,b]=q.split(':');h.eq[a]=I.makeUnique(b,30)}h.done={};__g.st.heroes.push(h);__g.start(h);__g.go({...S.ZONE.n2});const w=__g.w,p=w.p,R=w.ter.rooms[1];p.x=R.x-3;p.z=R.z+1;const E=w.mobs.slice(0,3);w.mobs=E;w.bossM=null;window.P=[[1.9,0],[3.4,-1],[5,.6]].map(q=>[p.x+q[0],p.z+q[1]]);E.forEach(m=>{m.hp=m.mx=9e9;m.el=0;m.mods=[];m.hid=m.bur=0});window.V=()=>{E.forEach((m,i)=>{m.st=9;[m.x,m.z]=P[i]});p.life=w.C.life};__g.R.cx=p.x;__g.R.cz=p.z;p.a=0;run(20,V);__g.R.fade=1;__g.ui.open('eq','eq')}""",[CL,AR,TE,EQ])
    def foto(): pg.evaluate('run(3,V)');pg.wait_for_timeout(500);im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=92),np.uint8),1);L.append(cv2.resize(im[:,60:600],(1280,int(720*1280/540)))[300:1020] if 0 else im)
    foto();pg.evaluate("()=>{__g.R.turn=3.3}");foto();pg.evaluate("()=>{__g.ui.close();for(const s of ['#hud','#big','#toast'])document.querySelector(s).style.display='none'}")
    ESP="()=>{const w=__g.w,p=w.p;w.C.thorns=50;w.espinas(w.mobs[0]);w.espinas(w.mobs[1]);run(%d,V)}"
    Q={'arrastre':[ESP%7,'()=>run(9,V)'],'thorns':[ESP%7,'()=>run(9,V)'],'lastre':["()=>{const w=__g.w,p=w.p;w.C.anula=1;w.C.evaCh=0;p.inv=0;w.hurt(50,'p',w.mobs[0],0);run(3,V)}","()=>run(5,V)"],'faro':["()=>{const w=__g.w,p=w.p;w.culpa(w.C.life*.05);run(12,V)}","()=>{const w=__g.w,p=w.p;w.culpa(w.C.life*.2);run(14,V)}","()=>{const w=__g.w;w.avivado(w.C.sk[0]);run(4,V)}"],'filo':["()=>{const w=__g.w;for(let i=0;i<4;i++)w.hit(w.mobs[0],w.C.sk[0],1);run(8,V)}","()=>{const w=__g.w;w.hit(w.mobs[0],w.C.sk[0],1);run(9,V)}"],'aureola':["()=>{run(12,V)}","()=>{const w=__g.w,p=w.p;p.inv=0;w.C.evaCh=0;w.hurt(200,'p',w.mobs[0]);run(5,V)}","()=>run(40,V)"],'alas':["()=>{run(10,V)}","()=>{const w=__g.w;w.p.dash=1;w.dash(1,0,1);run(9,V)}","()=>run(9,V)","()=>run(10,V)"]}
    for k in Q:
        if k in EQ2:
            for c in Q[k]:
                pg.evaluate(c);pg.wait_for_timeout(80);im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=92),np.uint8),1);H,W=im.shape[:2];L.append(cv2.resize(im[H//2-200:H//2+70,W//2-200:W//2+280],(1280,720)))
    if len(L)%2: L.append(L[0]*0)
    cv2.imwrite(O,cv2.resize(np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]),None,fx=.625,fy=.625,interpolation=3),[1,88]);print(er[:3])
if __name__=='__main__': shot.run('site/index.html',None,1280,720,js,1000)
