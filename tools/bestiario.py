# python3 bestiario.py enemigo,enemigo salida.jpg [columnas] [giro] [altura] [zoom] [ataque 0-1]. enemigo:clip:0.3 fija un gesto (clips en SKEL). Sexto dato: hueso que se mira de cerca (8 mano derecha, 5 izquierda)
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot
k,o=sys.argv[1:3];x=sys.argv[3:]+[None]*6;n=int(x[0] or 4);f=-(-len(k.split(','))//n)
def js(p): p.wait_for_function('window.done',timeout=90000);p.wait_for_timeout(200);p.screenshot(path=o,type='jpeg',quality=90)
shot.run(f'tools/bestiario.html?k={k}&n={n}&a={x[1] or .6}&e={x[2] or .45}&z={x[3] or 1}&at={x[4] or 0}&h={x[5] or ""}',None,400*n,400*f,js,500)
