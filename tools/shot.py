import sys,asyncio,http.server,threading,functools,json
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def end_headers(s): s.send_header('Cache-Control','no-store'); super().end_headers()
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='/home/claude/bajamar'));threading.Thread(target=srv.serve_forever,daemon=True).start()
def run(url,out,w=1200,h=560,js=None,wait=1500,touch=False,errs=True,exe=None):
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=b.new_context(viewport={'width':w,'height':h},has_touch=touch);pg=c.new_page()
        pg.on('console',lambda m:print('LOG',m.text[:900]) if m.type in('error','warning','log') and 'GPU stall' not in m.text else None);pg.on('pageerror',lambda e:print('ERR',str(e)[:900],(e.stack or '')[:500]))
        pg.goto(f'http://127.0.0.1:{srv.server_port}/{url}');pg.wait_for_timeout(wait)
        if js: js(pg)
        elif 'an.html' in url or 'mob.html' in url or 'gal.html' in url: pg.wait_for_function('window.done',timeout=60000);pg.screenshot(path=out)
        elif out: pg.screenshot(path=out)
        b.close()
if __name__=='__main__': run(sys.argv[1],sys.argv[2],int(sys.argv[3]) if len(sys.argv)>3 else 1200,int(sys.argv[4]) if len(sys.argv)>4 else 560,wait=int(sys.argv[5]) if len(sys.argv)>5 else 2500)
