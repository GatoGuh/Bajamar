# Instala el juego, corta la red, comprueba que arranca y suena, y prueba una actualización.
import http.server,threading,functools,shutil,subprocess,os,sys,tempfile
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));T=tempfile.mkdtemp();shutil.copytree(R+'/site',T+'/site');shutil.copytree(R+'/tools',T+'/tools',ignore=shutil.ignore_patterns('out'))
G=[]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s): G.append(s.path); super().do_GET()
def serve(port=0): v=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=T+'/site'));threading.Thread(target=v.serve_forever,daemon=True).start();return v
v=serve();P=v.server_port;U=f'http://localhost:{P}/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']);c=b.new_context(viewport={'width':660,'height':360});g=c.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.goto(U);g.evaluate("navigator.serviceWorker.ready.then(()=>1)");print('instalado; peticiones',len(G))
    v.shutdown();v.server_close();g.close();g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(U)
    g.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);print('sin red arranca:',g.evaluate("__g.menu"))
    print('sonido sin red:',g.evaluate("""async()=>{const A=await import('./src/audio.js');A.initAudio();A.scene('ambA','musA');for(let i=0;i<60&&!(A.state().banco&&A.state().pistas.musA?.[2]>0);i++)await new Promise(r=>setTimeout(r,250));return A.state()}"""))
    g.evaluate("async()=>{const S=await import('./src/save.js'),{newHero}=await import('./src/stats.js');const h=newHero('rompe');h.lv=7;h.name='Prueba';__g.st.heroes.push(h);S.save(__g.st,1)}")
    f=T+'/site/src/rng.js';open(f,'a').write('\nwindow.__nueva=1;\n');subprocess.run(['node',T+'/tools/pwa.mjs']);G.clear();v=serve(P)
    g.reload();print('espera:',g.evaluate("(async()=>{for(let i=0;i<200;i++){const r=await navigator.serviceWorker.getRegistration();if(r?.waiting)return 'lista';await new Promise(q=>setTimeout(q,250))}return 'no llega'})()"));print('actualización bajada; archivos pedidos:',sorted(set(G)),'| en esta sesión:',g.evaluate("window.__nueva"))
    g.close();g=c.new_page();g.goto(U);g.wait_for_function("window.__nueva===1&&window.__g?.menu",timeout=90000);print('al reabrir: versión nueva; partida:',g.evaluate("__g.st.heroes.map(h=>h.name+' '+h.lv)"));b.close()
