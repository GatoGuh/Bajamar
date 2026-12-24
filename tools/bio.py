import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
B=sys.argv[1].split(',')
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("()=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);for(const s in h.eq)delete h.eq[s].v;__g.st.heroes.push(h);__g.start(h)}")
    for b in B:
        pg.evaluate("b=>{const hub=b==='hub';if(hub)__g.hub();else __g.go({id:'x',n:'',b,lv:9,size:6});const w=__g.w;w.calm=0;if(!hub){const r=w.ter.rooms[2]||w.ter.rooms[1],q=w.ter.rooms[1];w.p.x=r.x+(+(window.OX||r.r*.45));w.p.z=r.z-r.r*.1}__g.ui.toast=()=>{};document.querySelector('#big').innerHTML='';run(8,w=>{w.p.life=w.C.life;__g.R.fade=1});__g.R.fade=1;run(1);document.querySelector('#big').innerHTML=''}",b);pg.wait_for_timeout(300);pg.screenshot(path=f'/home/claude/bajamar/tools/out/b_{b}.png')
shot.run('site/index.html',None,844,390,js,1000)
