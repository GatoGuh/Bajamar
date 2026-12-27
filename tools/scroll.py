import sys;sys.path.insert(0,'/home/claude/bajamar/tools');sys.path.insert(0,'/home/claude/bajamar/tools')
# Arrastre táctil real en diálogos y paneles, con el móvil en horizontal y en vertical (interfaz girada)
import shot,play2
from playwright.sync_api import sync_playwright
import http.server,threading,functools
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a):super().__init__(*a,directory='/home/claude/bajamar/site')
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
S=play2.SETUP.replace("h.zone=6;","")
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for W,Hh in((660,360),(360,660)):
        c=b.new_context(viewport={'width':W,'height':Hh},has_touch=True,is_mobile=True,device_scale_factor=1,service_workers='block');pg=c.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.goto(f'http://127.0.0.1:{sv.server_port}/index.html?ui='+__import__('os').environ.get('UI','a'))
        pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate("__g.loop=()=>{}");pg.evaluate(S);cd=c.new_cdp_session(pg)
        pg.evaluate("()=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done={};h.way={a1:1};__g.st.heroes.push(h);__g.start(h)}")
        def drag(sel):
            q=pg.evaluate("s=>{const L=[...document.querySelectorAll(s)].filter(e=>e.offsetParent);const e=L.find(e=>e.scrollHeight>e.clientHeight+2)||L[0];if(!e)return null;window.EE=e;const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,e.scrollHeight,e.clientHeight,e.className]}",sel)
            if not q:return print(W,sel,'no existe')
            x,y=q[:2];rot=Hh>W;T=lambda t,k:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x+(k if rot else 0),'y':y-(0 if rot else k)}]})
            T('touchStart',-50)
            for k in range(-45,75,8):T('touchMove',k);pg.wait_for_timeout(16)
            T('touchEnd',0);pg.wait_for_timeout(500);print(W,'x',Hh,sel,'alto',q[2],'visible',q[3],'-> scroll',pg.evaluate("EE.scrollTop"))
        def z(j,sel):
            pg.evaluate("()=>{"+j+"}");pg.wait_for_timeout(400);pg.evaluate("run(3)");drag(sel)
        z("__g.town(1);run(20);__g.use(__g.w.npc[0]);run(5)",'#modal .card, #modal .dial, #modal *');pg.screenshot(path=f'/tmp/sc{W}.png')
        z("__g.ui.mclose();__g.use(__g.w.npc.find(n=>n.k==='npc5'))",'#modal .card, #modal .dial, #modal *')
        z("__g.ui.mclose();__g.ui.open('eq')",'#panel .bal, #panel .col, #panel *')
        for t in('sk','as','mi','ca','ra'):z(f"__g.ui.mclose();__g.ui.close();__g.ui.open('{t}')",'#panel .col, #panel *')
        z("__g.ui.close();__g.ui.options()",'#modal .card, #modal *');c.close()
    b.close()
