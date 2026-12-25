# Primer plano de la Bandada y de las islas flotantes: python3 bandada.py -> out/bandada.png, out/isla.png
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""))
    pg.evaluate("""()=>{const h=mk('farera',14,[],'veil','lantern',[{s:'cardumen',sup:['banco']},null,null,null]);for(const s in h.eq)delete h.eq[s].v;h.done={};__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{};return import('./src/story.js').then(S=>{__g.go({...S.ZONE.a7});const w=__g.w;w.mobs.forEach(m=>{m.dead=1;m.dt=9});stepOnly(150,(w,I)=>{I.held[0]=1;w.p.br=99});__g.inp.held[0]=0;run(20);__g.R.fade=1;document.querySelector('#hud').style.display='none';document.querySelector('#big').innerHTML=''})}""")
    pg.wait_for_timeout(300);pg.evaluate("run(2)");print(pg.evaluate("[__g.w.al.length,D.SK.cardumen.num]"));pg.screenshot(path='out/bandada.png')
    pg.evaluate("()=>{const V=__g.R.env,P=V.pools.filter(p=>/isla/.test(p.k||p.key||''));return P.length}")
shot.run('site/index.html',None,1200,560,js,500)
