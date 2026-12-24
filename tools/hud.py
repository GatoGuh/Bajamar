import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("()=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},{s:'maremoto',sup:['fuego']},{s:'salto',sup:[]},{s:'bramido',sup:[]}]);for(const s in h.eq)delete h.eq[s].v;__g.st.heroes.push(h);__g.start(h);__g.go({...D.ACT[2],lv:9,boss:undefined,id:'q'});const w=__g.w,m=w.mobs.find(m=>m.el==2)||w.mobs[0];w.p.x=m.x+2.4;w.p.z=m.z;w.calm=0;w.p.foam=2;stepOnly(12,w=>{w.p.life=w.C.life*.7});run(6,(w,I)=>{I.held[0]=1;w.p.life=w.C.life*.7;w.p.cds[2]=1.2})}")
    pg.wait_for_timeout(5200);pg.evaluate("run(3)");pg.screenshot(path='/home/claude/bajamar/tools/out/hud1.png')
    pg.evaluate("()=>{__g.inp.held=[0,0,0,0];__g.go({id:'x',n:'Bosque de Coral',b:'coral',lv:12,size:0,boss:'almirante'});const w=__g.w;w.p.z=1;stepOnly(40,w=>{w.p.life=w.C.life*.55});run(8,w=>{w.p.life=w.C.life*.55;w.bossM.hp=w.bossM.mx*.6;w.bossM.poi=.1})}");pg.wait_for_timeout(4500);pg.evaluate("run(2)");pg.screenshot(path='/home/claude/bajamar/tools/out/hud2.png')
    print(pg.evaluate("()=>{let t=0,c=0;__g.R.S.traverseVisible(o=>{if(o.isMesh){c++;const n=o.geometry.index?o.geometry.index.count/3:0;t+=n*(o.isInstancedMesh?o.count:1)}});return [t,c]}"))
shot.run('site/index.html',None,844,390,js,1000)
