import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.menu&&__g.R.icons",timeout=90000);pg.evaluate(play2.SETUP);pg.wait_for_timeout(500)
    S="(n)=>{for(let i=0;i<n;i++){__g.R.fade=1;const d=__g.R.draw;if(i<n-1)__g.R.draw=()=>{};__g.step(.045);__g.R.draw=d}}"
    pg.evaluate(S,60);pg.screenshot(path='/tmp/m1.png')
    pg.evaluate("document.querySelector('.ti').click()");pg.evaluate(S,70);pg.wait_for_timeout(1100);pg.screenshot(path='/tmp/m2.png')
    pg.evaluate("()=>{const a=mk('rompe',45,[],'plate','anchor',[{s:'maremoto',sup:['fuego']},{s:'tajo',sup:[]},null,null],'brasa');a.name='Jan';const b=mk('arpon',38,['temporal','colmillo','perla'],'scale','blade',[{s:'paso',sup:['critico','sangui']},{s:'boya',sup:[]},{s:'bramido',sup:[]},null]);const c=mk('farera',21,['rape'],'veil','lantern',[{s:'orbe',sup:[]},null,null,null],'abisal');__g.st.heroes.push(a,b,c);__g.st.cur=1;__g.pg=0;__g.title('sel')}");pg.evaluate(S,70);pg.wait_for_timeout(1000);pg.evaluate(S,2);pg.screenshot(path='/tmp/m3.png')
    pg.evaluate("document.querySelector('[data-c=play]').click()");pg.evaluate("()=>{__g.go({id:'x',n:'Cementerio de Quillas',b:'pecios',lv:22,size:7,tier:1});__g.w.calm=0;stepOnly(6);run(10)}");pg.wait_for_timeout(4400);pg.evaluate("run(6,(w,I)=>{I.held=[1,0,0,0]})");pg.screenshot(path='/tmp/m4.png')
    pg.evaluate("()=>{__g.inp.held=[0,0,0,0];__g.hub();run(3);__g.ui.open('eq');for(let i=0;i<4;i++)__g.step(.03)}");pg.wait_for_timeout(3500);pg.evaluate("for(let i=0;i<3;i++)__g.step(.03)");pg.screenshot(path='/tmp/m5.png')
    pg.evaluate("()=>{const i=__g.h.inv.findIndex(i=>i.r==2);__g.ui.show(__g.h.inv[i],'inv',i)}");pg.wait_for_timeout(400);pg.screenshot(path='/tmp/m6.png');pg.evaluate("__g.ui.mclose();__g.ui.open('sk')");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/m7.png')
    pg.evaluate("()=>{__g.ui.cmode='carta';__g.ui.hx='1,0';__g.ui.hs=2;__g.ui.open('ca','carta')}");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/m8.png')
if __name__=='__main__': shot.run('site/index.html',None,844,390,js,500)
