import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.w&&__g.R.icons",timeout=60000);pg.evaluate(play2.SETUP)
    pg.evaluate("()=>{const h=mk('rompe',50,['colmillo','perla'],'scale','blade',[{s:'paso',sup:['critico','sangui','brutal','veloz']},{s:'tajo',sup:[]},null,null]);h.pend=['sk'];h.sk=['paso','tajo'];__g.st.heroes.push(h);__g.start(h);__g.ui.chart().frag={almirante:1,cangreja:1,rape:1};__g.ui.hx='5,-5';__g.ui.goHex();stepOnly(40,w=>{w.p.life=w.C.life});run(12,(w,I)=>{I.held=[1,0,0,0];w.p.life=w.C.life})}");pg.wait_for_timeout(200);pg.screenshot(path='/tmp/q1.png')
    print(pg.evaluate("()=>{const g=__g,m=g.w.bossM;g.inp.held=[0,0,0,0];g.w.kill(m,null);const fr=g.R.frame;g.R.frame=()=>{};let i=0;for(;i<900&&!g.fin;i++){const p=g.w.obj.find(o=>o.k=='portal');if(p){g.w.p.x=p.x;g.w.p.z=p.z}g.step(.03)}g.R.frame=fr;return [i,g.fin,g.pause,g.w.t,g.w.done]}"))
    pg.wait_for_timeout(1600);print(pg.evaluate("()=>{const s=document.querySelector('#modal').innerText.slice(0,50);const b=document.querySelector('[data-a=star]');b&&b.click();return s+JSON.stringify(__g.h.stars)+JSON.stringify(__g.h.chart)+__g.h.inv.filter(i=>i.r==3).map(i=>i.q)}"))
    pg.wait_for_timeout(100);print(pg.evaluate("document.querySelector('#modal').innerText.slice(0,60)"));print(pg.evaluate("JSON.parse(localStorage.getItem('bajamar.v1')).heroes[0].lv"))
    pg.evaluate("__g.ui.mclose()")
    print(pg.evaluate("()=>{const g=__g;g.go({id:'x',n:'C',b:'coral',lv:20,size:7,tier:1});const w=g.w,m=w.mobs[10];w.p.x=m.x+2;w.p.z=m.z;run(14);const i=g.R.R.info;i.autoReset=false;i.reset();g.step(.02);const r='draw '+i.render.calls+' tris '+i.render.triangles;i.autoReset=true;return r}"));pg.screenshot(path='/tmp/q2.png')
    pg.evaluate("()=>{const g=__g;g.go({id:'x',n:'S',b:'salinas',lv:20,size:7,tier:1});const w=g.w,m=w.mobs.filter(m=>m.el)[0];w.p.x=m.x+3;w.p.z=m.z;run(22,(w,I)=>{I.held=[1,0,0,0]})}");pg.screenshot(path='/tmp/q3.png')
    pg.evaluate("()=>{const g=__g;g.inp.held=[0,0,0,0];g.go({id:'x',n:'K',b:'costillar',lv:20,size:7,tier:1});run(6)}");pg.screenshot(path='/tmp/q4.png')
shot.run('site/index.html',None,844,390,js,1000,touch=True)
