# Captura de todos los paneles al tamaño del móvil (660x360 a doble densidad): python3 paneles.py salida.jpg [panel,panel] [clase]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import play2,cv2,numpy as np,http.server,threading,functools,shot
from playwright.sync_api import sync_playwright
O=sys.argv[1];T=(sys.argv[2] if len(sys.argv)>2 else 'eq,item,sk,sup,tr,as,mi,ra,ca,cofre').split(',');CL=sys.argv[3] if len(sys.argv)>3 else 'rompe'
def js(pg):
    er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP);A={'rompe':('plate','anchor',"[{s:'tajo',sup:[]},{s:'maremoto',sup:[]},{s:'salto',sup:[]},null]"),'arpon':('scale','harpoon',"[{s:'arpon',sup:[]},{s:'abanico',sup:[]},null,null]"),'farera':('veil','lantern',"[{s:'bengala',sup:[]},{s:'nova',sup:[]},null,null]")}[CL]
    pg.evaluate(f"()=>{{const h=mk('{CL}',34,['caldera','percebes'],'{A[0]}','{A[1]}',{A[2]});h.name='Jan';__g.st.heroes.push(h);__g.start(h);run(10)}}");I=[]
    for t in T:
        print(t,pg.evaluate("""t=>{const u=__g.ui;try{if(t==='item'){u.open('eq');const it=u.h.inv.find(x=>x&&!x.sonda&&x.r>1)||u.h.inv[0];u.show(it,'inv',u.h.inv.indexOf(it))}else if(t==='sup'){u.mclose();u.open('sk');u.pickSup(0,0)}else if(t==='fil'){u.mclose();u.open('eq');document.querySelector('[data-a=filtro]').click()}else{u.mclose();u.open(t)}return document.querySelector('#panel').innerHTML.length}catch(e){return String(e)}}""",t));pg.evaluate('()=>run(3)');pg.wait_for_timeout(int(__import__('os').environ.get('ESP','900')));I.append(cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=93),np.uint8),1))
    if len(I)%2:I.append(I[0]*0)
    cv2.imwrite(O,np.vstack([np.hstack(I[k:k+2]) for k in range(0,len(I),2)]),[1,88]);print(er[:3])
if __name__=='__main__':
    H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/bajamar/site');S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':660,'height':360},device_scale_factor=2,has_touch=True,is_mobile=True);pg=c.new_page();pg.goto(f'http://127.0.0.1:{S.server_port}/index.html');js(pg);b.close()
