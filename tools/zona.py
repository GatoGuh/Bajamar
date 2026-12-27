# Revisión de una zona de un tirón: la construye, comprueba que se llega a todo, juega la misión con el bot (sin y con decorados), mide lo que cuesta y saca las capturas.
# python3 zona.py n9 [n8 …] [--rapida: sin pruebas de todo el juego] [--capturas: solo las capturas]   ->  /tmp/zona_n9.jpg y una línea por prueba; acaba con «LISTA» o con lo que falla
import re,subprocess as S,sys,time,os,concurrent.futures as F
import cv2,numpy as np
os.chdir('/home/claude/bajamar/tools');A=sys.argv[1:];Z=[a for a in A if a[:2]!='--'];RA='--rapida' in A;CA='--capturas' in A
num=lambda p,t,d=0:int(m[1]) if (m:=re.search(p,t)) else d
def bot(t):  # cada línea «hechas/N»: se admite que el bot falle una de cada cuatro
    if not t.strip(): return True,'todavía no tiene misión por fases'
    M=[tuple(map(int,m)) for m in re.findall(r' (\d+)/(\d+) ',t)];return bool(M) and sum(a for a,_ in M)>=.75*sum(b for _,b in M),' '.join(f'{a}/{b}' for a,b in M)
def carga(t): T=[int(v) for v in re.search(r'sombra\) ([\d ]+)·',t)[1].split()];C=[int(v) for v in re.search(r'llamadas ([\d ]+)',t)[1].split()];return max(T)<=800,f'{min(T)}–{max(T)} mil triángulos, {max(C)} llamadas'
def pruebas(z): return [
 ('piezas que faltan',f'python3 faltan.py {z}',lambda t:('faltan 0' in t,re.findall(r'FALTAN.*',t))),
 ('se llega a todo',f'python3 llega.py {z} 12',lambda t:('fallos 0' in t,re.findall(r'NO LLEGA.*',t))),
 ('choques',f'python3 choques.py {z}',lambda t:(float(re.search(r'→ ([\d.]+) m²',t)[1])<.5,re.search(r'atraviesas.*?%',t)[0])),
 ('misión, bot',f'node misiones.mjs {z} 4',bot),
 ('misión con decorados',f'python3 bot_choque.py {z} 2',lambda t:bot(t.replace('·',' '))),
 ('coste',f'python3 carga.py {z}',carga)]
TODO=[('nombres','node nombres.mjs',lambda t:('bien' in t,t[-200:])),('piezas tras su reja','node rejas.mjs 200',lambda t:(not re.search(r'cerrada [1-9]',t),re.findall(r'.*cerrada [1-9].*',t))),
 ('mapas unidos','node conn.mjs',lambda t:('aislada 0' in t and 'inaccesible 0' in t,t[:120])),('hueco para pasar','node paso.mjs 60',lambda t:('cortados 0' in t,t[:120])),
 ('decorados en todos los biomas','python3 todas.py',lambda t:("'F': {}" in t,t[-300:])),('morir en cada fase','node morir.mjs',lambda t:(', 0 con fallo' in t,t[-200:]))]
def corre(p):
    n,c,f=p;t0=time.time()
    try: t=S.run(c.split(),capture_output=True,text=True,timeout=900);t=t.stdout+t.stderr
    except S.TimeoutExpired: return n,False,'más de 15 minutos',900
    try: ok,d=f(t)
    except Exception as e: ok,d=False,f'{e!r}: {t[-300:]}'
    if re.search(r'^ERR ',t,re.M): ok,d=False,re.search(r'^ERR .*',t,re.M)[0][:300]
    return n,ok,d if isinstance(d,str) else ' '.join(d),time.time()-t0
def capturas(z):
    S.run(['python3','luznueva.py',f'/tmp/_z1.jpg',z,'0,1,2,3,4,5','--solo'],capture_output=True);a=cv2.imread('/tmp/_z1.jpg')
    if os.path.exists('/tmp/c.png'): os.remove('/tmp/c.png')
    S.run(['python3','misiones.py',z],capture_output=True);b=cv2.imread('/tmp/c.png') if os.path.exists('/tmp/c.png') else None;L=[a]
    if b is not None: L.append(cv2.resize(b,(a.shape[1],b.shape[0]*a.shape[1]//b.shape[1])))
    cv2.imwrite(f'/tmp/zona_{z}.jpg',np.vstack(L),[1,90])
mal=[]
for z in Z:
    print(f'== {z}',flush=True)
    if not CA:
        with F.ThreadPoolExecutor(2) as X:
            for n,ok,d,t in X.map(corre,pruebas(z)):
                print(('  bien ' if ok else '  MAL  ')+f'{n}: {d} [{t:.0f} s]',flush=True);ok or mal.append(f'{z}: {n}')
    capturas(z);print(f'  capturas en /tmp/zona_{z}.jpg',flush=True)
if not RA and not CA:
    print('== todo el juego',flush=True)
    with F.ThreadPoolExecutor(2) as X:
        for n,ok,d,t in X.map(corre,TODO): print(('  bien ' if ok else '  MAL  ')+f'{n}'+('' if ok else ': '+d)+f' [{t:.0f} s]',flush=True);ok or mal.append(n)
print('LISTA' if not mal else 'FALLA: '+' · '.join(mal))
