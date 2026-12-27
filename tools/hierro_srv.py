import http.server,threading,functools
COD=open('/home/claude/bajamar/notas/partida-jan-24-12.txt').read().strip()
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory='/home/claude/bajamar/site');S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start();U=f'http://127.0.0.1:{S.server_port}/index.html'
