# Todas las pantallas a 660x360 (doble densidad) con la partida de Jan: python3 hierro.py carpeta [hud,jefe,pueblo,eq,item,…|todo] ; T=844x390 cambia el tamaño, ESP=ms lo que espera
import sys,os;sys.path.insert(0,'/home/claude/bajamar/tools')
import play2,http.server,threading,functools
from playwright.sync_api import sync_playwright
COD=open('/home/claude/bajamar/notas/partida-jan-24-12.txt').read().strip()
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/bajamar/site')
def srv():
    S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start();return f'http://127.0.0.1:{S.server_port}/index.html'
LIM="document.querySelector('#big').innerHTML='';document.querySelector('#toast').innerHTML='';"
P=lambda t,x='',st='':"()=>{const u=__g.ui,h=__g.h;u.mclose();u.tab&&u.close();if(!__g.w.z.hub){__g.town(1);run(4)}__g.talk=null;u.open('%s','%s');%s;run(5);LIM}"%(t,st,x)
J={'hud':"()=>{__g.ui.tab&&__g.ui.close();__g.go({...D.ACT[2],lv:9,boss:undefined,id:'q'});const w=__g.w,m=w.mobs.find(m=>m.el==2)||w.mobs[0];w.p.x=m.x+2.4;w.p.z=m.z;__g.R.cx=w.p.x;__g.R.cz=w.p.z;w.calm=0;stepOnly(14,w=>{w.p.life=w.C.life*.7;w.p.inv=.1});run(14,(w,I)=>{I.held[0]=1;w.p.life=w.C.life*.72;w.p.br=w.C.breath*.6;w.p.cds[2]=1.2;w.p.foam=3;w.p.inv=.1});__g.inp.held.fill(0);LIM}",
 'jefe':"()=>{__g.go({id:'x',n:'Camposanto',b:'camposanto',lv:10,size:0,boss:'almirante'});const w=__g.w;w.p.z=1;w.bossM.awake=1;stepOnly(40,w=>{w.p.life=w.C.life;w.p.inv=.1});run(12,w=>{w.p.life=w.C.life*.3;w.p.inv=.1;w.bossM.hp=w.bossM.mx*.58});LIM}",
 'pueblo':"()=>{__g.town(1);const w=__g.w,n=w.npc[0];w.p.x=n.x+1.4;w.p.z=n.z+1;run(20);LIM}",
 'eq':P('eq'),'item':P('eq',"const i=h.inv.findIndex(x=>x.r==2&&!x.q&&x.b.startsWith('body')),k=i<0?0:i;u.show(h.inv[k],'inv',k)"),
 'uni':P('eq',"let i=h.inv.findIndex(x=>x.q);if(i<0){h.inv.unshift(I.makeUnique('colmillo',24));i=0;u.draw()}u.show(h.inv[i],'inv',i)"),
 'sk':P('sk','u.sk0=0;u.draw()'),'skel':P('sk','u.pickSkill(0)'),'sup':P('sk','u.pickSup(0,0)'),'tr':P('tr'),'trn':P('tr',"const own=new Set(h.tree),T=D.TREE,n=T.find(n=>n.k==1&&!own.has(n.i)&&(u.path(n.i)||[]).length==3)||T.find(n=>!own.has(n.i)&&(u.path(n.i)||[]).length);u.ts=n.i;u.tpaint()"),
 'as0':P('as',"window.as0=h.asc;h.asc=null;u.draw();h.asc=as0"),'as':P('as',"h.asc=h.asc||D.CLASSES[h.cls].asc[0].id;h.ascP=Math.max(1,h.ascP);if(!h.ascN.length)h.ascN=[0];u.draw();__g.view()"),
 'mi':P('mi'),'via':P('ca',"u.cmode='viaje';u.draw()"),'ca':P('ca',"u.cmode='carta';u.hx=undefined;u.draw()"),'caf':P('ca',"u.cmode='carta';if(!h.sondas.length)for(let i=0;i<4;i++)h.sondas.push(I.makeSonda(1));u.hx='1,0';u.hs=0;u.draw()"),'priv':P('ca',"u.cmode='priv';u.draw()"),
 'cf':P('cf',"if(!h.stash.length)h.stash=h.inv.slice(0,24).map(x=>({...x,u:x.u+'c'}));u.draw()",'cofre'),'yq':P('yq',"u.sel=h.eq.body;for(const k in D.SALTS)h.salts[k]=h.salts[k]||3;u.draw()",'yq'),
 'ra':"()=>{const u=__g.ui;u.mclose();u.tab&&u.close();__g.town(1);run(4);u.talk((__g.w.npc.find(n=>n.k=='npc5')),1);u.mclick?0:0;document.querySelector('[data-a=trade]').click();run(8);LIM}",
 'habla':"()=>{const u=__g.ui;u.mclose();u.tab&&u.close();__g.town(1);run(4);__g.w.npc[0].f();run(8);LIM}",
 'elige':P('eq',"u.close();u.ask2('El alma en la jaula','Lleva cien años pagando la deuda de otro. Puedes soltarla o cobrar lo suyo.',[['Soltarla','+12 de vida para siempre',()=>{}],['Cobrar','+4% de daño para siempre',()=>{}]])"),
 'fil':P('eq','u.filtro()'),'aj':P('eq','u.close();u.options()'),'muere':P('eq',"u.close();__g.died()"),
 'menu':"()=>{__g.ui.tab&&__g.ui.close();__g.title('title');for(let i=0;i<60;i++)__g.step(.05)}",'menusel':"()=>{__g.title('sel');for(let i=0;i<60;i++)__g.step(.05)}",'menucls':"()=>{__g.title('cls');for(let i=0;i<60;i++)__g.step(.05)}"}
if __name__=='__main__':
    O=sys.argv[1];a=sys.argv[2] if len(sys.argv)>2 else 'todo';Q=list(J) if a=='todo' else a.split(',');os.makedirs(O,exist_ok=True);W,A=map(int,os.environ.get('T','660x360').split('x'));U=srv()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':W,'height':A},device_scale_factor=2,has_touch=True,is_mobile=True,service_workers='block');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:500]));g.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' else None);g.goto(U);g.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);g.evaluate(play2.SETUP);g.evaluate("async c=>{const V=await import('./src/save.js'),g=__g;g.st=V.importCode(c);g.start(g.st.heroes[0]);run(4)}",COD)
        for t in Q:
            try: g.evaluate(J[t].replace('LIM',LIM))
            except Exception as e: er.append(t+': '+str(e)[:400])
            g.wait_for_timeout(int(os.environ.get('ESP','1200')));g.evaluate('()=>{__g.w&&__g.pause&&!__g.menu&&!__g.hide&&run(2)}');g.wait_for_timeout(200);g.screenshot(path=f'{O}/{t}.png')
            if er: print(t,er[:3]);er.clear()
        b.close()
