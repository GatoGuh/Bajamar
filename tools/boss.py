import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("()=>{const h=mk('rompe',14,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);for(const s in h.eq)delete h.eq[s].v;h.done={};h.way={a1:1};h.name='J';__g.st.heroes.push(h);__g.start(h)}")
    for i,(b,k,n) in enumerate([('jardin','serafin',60),('jardin','serafin',95),('cosmos','rape',80)]):
        pg.evaluate("([b,k,n])=>{__g.go({id:'x',n:'',b,lv:9,size:0,boss:k});const w=__g.w;w.p.z=1;w.p.x=1;w.bossM.awake=1;stepOnly(n-40,w=>{w.p.life=w.C.life});w.p.z=w.bossM.z+4;run(40,w=>{w.p.life=w.C.life;__g.R.fade=1});const I=__g.R.R.info;I.autoReset=false;I.reset();__g.R.fade=1;run(1);window.nf=[I.render.calls,I.render.triangles];document.querySelector('#big').innerHTML=''}",[b,k,n]);pg.wait_for_timeout(300);pg.screenshot(path=f'out/b_z{i}.png');print(pg.evaluate("window.nf"))
    for b in ['cala','jardin','cosmos','ceniza','hub']:
        pg.evaluate("b=>{__g.go({id:'x',n:'',b,lv:9,size:6});if(b=='hub')__g.hub();const w=__g.w,m=w.mobs.find(m=>m.el)||w.mobs[4]||{x:0,z:3};w.p.x=m.x+3;w.p.z=m.z+1;run(14,(w,I)=>{w.p.life=w.C.life;I.held[0]=1;__g.R.fade=1});const J=__g.R.R.info;J.autoReset=false;J.reset();run(1);window.nf=[J.render.calls,J.render.triangles];document.querySelector('#big').innerHTML=''}",b);pg.wait_for_timeout(300);pg.screenshot(path=f'out/b_f{b}.png');print(b,pg.evaluate("window.nf"))
shot.run('site/index.html',None,844,390,js,1000)
