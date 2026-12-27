# HUD, Equipo y ficha a 660x360 (doble densidad) con la partida de Jan: python3 hierro.py carpeta [a,b,0] [hud,jefe,pueblo,eq,item,uni,eq2]
import sys,os;sys.path.insert(0,'/home/claude/bajamar/tools')
import play2,http.server,threading,functools
from playwright.sync_api import sync_playwright
O=sys.argv[1];V=(sys.argv[2] if len(sys.argv)>2 else 'a,b').split(',');Q=(sys.argv[3] if len(sys.argv)>3 else 'hud,jefe,pueblo,eq,item,uni').split(',');os.makedirs(O,exist_ok=True)
COD=open('/home/claude/bajamar/notas/partida-jan-24-12.txt').read().strip()
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/bajamar/site');S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start()
LIM="document.querySelector('#big').innerHTML='';document.querySelector('#toast').innerHTML='';"
J={'hud':"()=>{__g.ui.tab&&__g.ui.close();__g.go({...D.ACT[2],lv:9,boss:undefined,id:'q'});const w=__g.w,m=w.mobs.find(m=>m.el==2)||w.mobs[0];w.p.x=m.x+2.4;w.p.z=m.z;__g.R.cx=w.p.x;__g.R.cz=w.p.z;w.calm=0;stepOnly(14,w=>{w.p.life=w.C.life*.7;w.p.inv=.1});run(14,(w,I)=>{I.held[0]=1;w.p.life=w.C.life*.72;w.p.br=w.C.breath*.6;w.p.cds[2]=1.2;w.p.inv=.1});__g.inp.held.fill(0);LIM}",
 'jefe':"()=>{__g.go({id:'x',n:'Camposanto',b:'camposanto',lv:10,size:0,boss:'almirante'});const w=__g.w;w.p.z=1;w.bossM.awake=1;stepOnly(40,w=>{w.p.life=w.C.life;w.p.inv=.1});run(12,w=>{w.p.life=w.C.life*.3;w.p.inv=.1;w.bossM.hp=w.bossM.mx*.58});LIM}",
 'pueblo':"()=>{__g.town(1);const w=__g.w,n=w.npc[0];w.p.x=n.x+1.4;w.p.z=n.z+1;run(20);LIM}",
 'eq':"()=>{__g.ui.mclose();__g.ui.tab&&__g.ui.close();__g.town(1);run(6);__g.ui.open('eq');run(8);LIM}",
 'eq2':"async()=>{const S=await import('./src/story.js');__g.ui.mclose();__g.ui.tab&&__g.ui.close();__g.go({...S.ZONE.a4});run(6);__g.ui.open('eq');run(8);LIM}",
 'item':"()=>{const u=__g.ui;if(u.tab!='eq'){__g.town(1);run(6);u.open('eq')}const i=u.h.inv.findIndex(x=>x.r==2&&!x.q&&x.b.startsWith('body'));u.show(u.h.inv[i<0?0:i],'inv',i<0?0:i);run(8);LIM}",
 'arma':"()=>{const u=__g.ui;const i=u.h.inv.findIndex(x=>x.b.startsWith('weapon'));u.show(u.h.inv[i],'inv',i);run(8)}",
 'uni':"()=>{const u=__g.ui;const it=I.makeUnique('colmillo',24);let i=u.h.inv.findIndex(x=>x.q);if(i<0){u.h.inv.unshift(it);i=0;u.draw()}u.show(u.h.inv[i],'inv',i);run(8);LIM}"}
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for v in V:
            c=b.new_context(viewport={'width':660,'height':360},device_scale_factor=2,has_touch=True,is_mobile=True,service_workers='block');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:400]));g.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' else None);g.goto(f'http://127.0.0.1:{S.server_port}/index.html?ui={v}{os.environ.get('MAS','')}');g.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);g.evaluate(play2.SETUP);g.evaluate("async c=>{const V=await import('./src/save.js'),g=__g;g.st=V.importCode(c);g.start(g.st.heroes[0]);run(4)}",COD)
            for t in Q: g.evaluate(J[t].replace('LIM',LIM));g.wait_for_timeout(int(os.environ.get('ESP','2500')));g.evaluate('()=>{__g.pause&&run(3)}');g.wait_for_timeout(250);g.screenshot(path=f'{O}/{v}_{t}.png');print(v,t,er[:3])
        b.close()
