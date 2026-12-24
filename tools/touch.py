# Prueba con toques REALES (CDP), en vertical y horizontal
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot
def mk(W,H):
    def js(pg):
        pg.wait_for_function("window.__g&&__g.w&&__g.R.icons",timeout=60000);pg.wait_for_timeout(600)
        c=pg.context.new_cdp_session(pg);rot=H>W
        S=lambda x,y:(W-y,x) if rot else (x,y)   # local -> pantalla
        T=lambda t,pts:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':S(x,y)[0],'y':S(x,y)[1],'id':i} for i,x,y in pts]})
        pg.evaluate("()=>{const g=__g;if(!g.h){const h=g.st.heroes[0];}}")
        pg.evaluate("async()=>{const {newHero}=await import('./src/stats.js');const I=await import('./src/items.js');const h=newHero('arpon');h.eq.weapon=I.makeItem({base:'weapon_harpoon0'});__g.st.heroes.push(h);__g.start(h)}");pg.wait_for_timeout(500)
        P=lambda:pg.evaluate("[__g.w.p.x,__g.w.p.z,__g.inp.mx,__g.inp.mz,__g.w.t,__g.w.p.br]")
        a=P();lh=min(W,H);T('touchStart',[(1,120,lh-110)]);T('touchMove',[(1,180,lh-110)]);pg.wait_for_timeout(1500);b=P();
        # con el dedo en el joystick, segundo dedo ataca
        bx=pg.evaluate("()=>{const r=document.querySelector('#skills .main').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
        loc=(bx[1],W-bx[0]) if rot else tuple(bx)
        T('touchStart',[(1,180,lh-110),(2,*loc)]);pg.wait_for_timeout(700);d=P();held=pg.evaluate("__g.inp.held.slice()");T('touchEnd',[]);pg.wait_for_timeout(200);e=P()
        print(W,H,'mov dx',round(b[0]-a[0],2),'dz',round(b[1]-a[1],2),'stick',b[2:4],'2 dedos held',held,'aliento',round(b[5]),'->',round(d[5]),'suelta',e[2:4],'enemigo mas cerca al inicio',pg.evaluate("Math.min(...__g.w.mobs.map(m=>Math.hypot(m.x-__g.w.ter.start.x,m.z-__g.w.ter.start.z))).toFixed(1)"))
    return js
for W,H in((390,844),(844,390)): shot.run('site/index.html',None,W,H,mk(W,H),500,touch=True)
