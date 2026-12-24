import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("()=>{const h=mk('rompe',3,[],'plate','anchor',[{s:'tajo',sup:[]},{s:'salto',sup:[]},null,null]);h.pend=['sk'];for(const s in h.eq)delete h.eq[s].v;__g.st.heroes.push(h);__g.start(h)}")
    for i,(b,n) in enumerate([('cala',34),('jardin',34),('ceniza',34),('cosmos',34)]):
        pg.evaluate("([b,n])=>{__g.go({id:'x',n:'',b,lv:2,size:6});const w=__g.w,m=w.mobs[4];w.p.x=m.x+4;w.p.z=m.z;w.p.a=3.1;let k=0;run(n,(w,I)=>{w.p.life=w.C.life;__g.R.fade=1;I.held[1]=k++<4?1:0});w.tele({sh:'circle',x:w.p.x+4,z:w.p.z-2,r:2.5,d:2,dmg:0,e:'p',vis:1});w.tele({sh:'cone',x:w.p.x-1,z:w.p.z,a:3.1,r:4,arc:.8,d:2,dmg:0,e:'f',vis:1});run(12,w=>{w.p.life=w.C.life});document.querySelector('#big').innerHTML='';document.querySelector('#toast').innerHTML=''}",[b,n]);pg.wait_for_timeout(300);pg.screenshot(path=f'out/b_d{i}.png')
shot.run('site/index.html',None,660,360,js,1000)
