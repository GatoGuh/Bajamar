import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot
W,H=390,844
def js(pg):
    pg.wait_for_function("window.__g&&__g.menu&&__g.R.icons",timeout=60000);pg.wait_for_timeout(1200);c=pg.context.new_cdp_session(pg)
    S=lambda x,y:(W-y,x);T=lambda t,p:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':S(x,y)[0],'y':S(x,y)[1],'id':i} for i,x,y in p]})
    def tapl(x,y): T('touchStart',[(1,x,y)]);T('touchEnd',[]);pg.wait_for_timeout(350)
    def tap(sel):
        r=pg.evaluate("s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2,t=document.elementFromPoint(x,y);return [x,y,e.contains(t)]}",sel);
        if not r: print('NO EXISTE',sel);return
        if not r[2]: print('TAPADO/FUERA',sel,r)
        c.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':r[0],'y':r[1],'id':1}]});c.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});pg.wait_for_timeout(400)
    st=lambda:pg.evaluate("[__g.menu,__g.h&&__g.h.cls,__g.w&&__g.w.z.id,__g.ui.tab,__g.st.heroes.length,__g.pause]")
    print('titulo',st());tapl(400,200);print('tras tocar',st());pg.wait_for_timeout(1500)
    x=pg.evaluate("__g.R.mn.proj(__g.R.mn.H[1].x,1,__g.R.mn.H[1].z)");tapl(x[0],x[1]);print('clase tocada',pg.evaluate("[__g.nc,document.querySelector('.sheet h2').innerText]"))
    pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/t1.png');tap('[data-c=make]');pg.wait_for_timeout(900);print('en zona',st())
    P=lambda:pg.evaluate("[__g.w.p.x,__g.w.p.z,__g.w.p.life/__g.w.C.life]");pg.wait_for_timeout(2500);print('quieto 2,5s vida',P()[2]);a=P();T('touchStart',[(1,130,270)]);T('touchMove',[(1,190,300)]);pg.wait_for_timeout(1300);T('touchEnd',[]);b=P();print('andado',round(((b[0]-a[0])**2+(b[1]-a[1])**2)**.5,2));pg.screenshot(path='/tmp/t2.png')
    print('audio',pg.evaluate("async()=>(await import('./src/audio.js')).state()"))
    tap('#bmenu');print('bolsa',st());pg.wait_for_timeout(500);t0=pg.evaluate("__g.R.turn");xg={'a':400,'b':215}.get(__import__('os').environ.get('UI','a'),250);T('touchStart',[(1,xg,200)]);T('touchMove',[(1,xg+60,200)]);T('touchEnd',[]);print('gira',t0,'->',pg.evaluate("__g.R.turn"))
    for t in('sk','tr','as'): tap(f'#panel [data-a=tab][data-v={t}]');print(st()[3],end=' ')
    tap('#panel [data-a=close]');print('cerrado',st());pg.evaluate("import('./src/story.js').then(S=>__g.go({...S.ZONE.a1}))");pg.wait_for_timeout(2500);print('zona',st());tap('#bopt');tap('#modal [data-a=fn][data-v="0"]');pg.wait_for_timeout(1500);print('pueblo',st());m=pg.evaluate("!document.querySelector('#modal').hidden&&document.querySelector('#modal').innerText.slice(0,40)");print('modal',m)
    tap('#bopt');tap('#modal [data-a=fn][data-v="1"]');pg.wait_for_timeout(1800);print('menu',st());pg.screenshot(path='/tmp/t3.png');tap('[data-c=del]');pg.screenshot(path='/tmp/t4.png');tap('#modal .bad');pg.wait_for_timeout(600);print('borrado',st())
    print(pg.evaluate("()=>{const i=__g.R.R.info;i.autoReset=false;i.reset();__g.R.menu().frame(.016,'cls');const r='menu draw '+i.render.calls+' tris '+i.render.triangles;i.autoReset=true;return r}"))
import os;shot.run('site/index.html?ui='+os.environ.get('UI','a'),None,W,H,js,500,touch=True)
