# python3 galeria.py bioma pieza,pieza,... salida.jpg [columnas] [giro] [altura] [zoom]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot
b,k,o=sys.argv[1:4];x=sys.argv[4:]+[None]*4;n=int(x[0] or 4);f=-(-len(k.split(','))//n)
def js(p): p.wait_for_function('window.done',timeout=60000);p.wait_for_timeout(200);p.screenshot(path=o,type='jpeg',quality=90)
shot.run(f'tools/galeria.html?b={b}&k={k}&n={n}&a={x[1] or .5}&e={x[2] or .6}&z={x[3] or 1}',None,400*n,370*f,js,500)
