# Toca con el dedo cada finca del Catastro y comprueba que se selecciona esa: en horizontal, en vertical (interfaz girada), con el mapa movido y ampliado
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import play2,http.server,threading
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a):super().__init__(*a,directory='/home/claude/bajamar/site')
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=sv.serve_forever,daemon=True).start()
bad=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for W,H in((660,360),(844,390),(360,660)):
        c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,service_workers='block');pg=c.new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.goto(f'http://127.0.0.1:{sv.server_port}/index.html')
        pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate("__g.loop=()=>{}");pg.evaluate(play2.SETUP)
        pg.evaluate("()=>{const h=mk('rompe',24,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);h.done=Object.fromEntries(D.ACT.map(z=>[z.id,1]));__g.st.heroes.push(h);__g.start(h);const c=__g.ui.chart();[['1,0','coral',2],['0,1','salinas',1]].forEach(([k,b,t])=>c.hex[k]={b,t,r:2})}")
        for n,V in(('normal',(0,0,1)),('movido',(60,-35,1)),('ampliado',(-40,30,2.1)),('reducido',(20,0,.7))):
            pg.evaluate("V=>{Object.assign(__g.ui.hv,{x:V[0],y:V[1],z:V[2]});__g.ui.hx=null;__g.ui.cmode='carta';__g.ui.open('ca','carta')}",V)
            ks=[(q,r) for q in range(-5,6) for r in range(-5,6) if (abs(q)+abs(r)+abs(q+r))/2<=5];ok=n2=0;err=[]
            for i,(q,r) in enumerate(ks):
                xy=pg.evaluate("i=>{const e=document.querySelectorAll('#hex g>g')[i].firstElementChild.getBoundingClientRect(),s=document.querySelector('.sea').getBoundingClientRect(),x=e.x+e.width/2,y=e.y+e.height/2;return x>s.left+3&&x<s.right-3&&y>s.top+3&&y<s.bottom-3&&[[0,0],[16,0],[-16,0],[0,16],[0,-16]].every(([a,b])=>document.elementFromPoint(x+a,y+b)?.closest('#hex'))?[x,y]:null}",i)
                if not xy: continue
                n2+=1;pg.touchscreen.tap(*xy);g=pg.evaluate("__g.ui.hx")
                if g==f'{q},{r}':ok+=1
                else: err.append((q,r,g))
            bad+=len(err);print(f'{W}x{H} {n}: {ok}/{n2}',err[:4])
            if n=='movido':pg.screenshot(path=f'out/cat{W}.png')
        c.close()
    b.close()
print('BIEN' if not bad else f'{bad} fallos')
