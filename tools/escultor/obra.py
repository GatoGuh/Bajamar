# Todo lo construido (piedra labrada, madera, tumbas, enseres) con su detalle horneado en textura (horno.py). Las formas vienen de sus talleres; aquí se les añade
# lo que antes no cabía en los triángulos: labra a puntero, tirada de cincel, grietas, veta, nudos y clavos
from base import *
import silleria,carpinteria,tumbas,varios,arenas,reloj,mar
from rocas import tinte
from marmol import v1,v3,v4,cuad,perfil,desg,fold
def paso_labra(s=1,f=1.,g=1.):
    def q(p,d):
        c=celda(p,17*f,s);r=ruido(p,2.4*f,4,s+2);return d+g*(.0055*sm(.42,.12,c[:,0])+.010*np.exp(-(r/.016)**2)*sm(.0,.3,ruido(p,1.1*f,2,s+4))+.0035*ruido(p,26*f,2,s+6))
    return q
def paso_fibra(s=1,a=.1,l=2.):
    """veta honda a lo largo de Y, nudos y clavos de forja en las puntas"""
    r=al(s);K=[(r.uniform(-.6,.6)*a,r.uniform(.15,.85)*l,r.uniform(.012,.022)) for _ in range(3)]
    def q(p,d):
        x,y,z=p.T;w=sum(k*1.6*np.exp(-(L(x-u,(y-v)*.45)/(k*1.7))**2)*np.sign(x-u+1e-6) for u,v,k in K);P=np.stack([x+w,y*.07,z],1);n=ruido(P,34,3,s);d=d+.0036*n+.0060*np.exp(-(ruido(P,17,2,s+3)/.05)**2)
        for u,v,k in K: e=L(x-u,(y-v)*.7);d=d+.004*np.exp(-((e-k*.7)/.003)**2)-.003*np.exp(-(e/(k*.5))**2)
        return d
    return q
def anade(p,*pasos,px=None,hondo=.05,quita=0,tri=None):
    """la malla usa los pasos de siempre (menos los `quita` últimos); los nuevos van a la textura"""
    for c in p.c:
        n=len(c.pasos);c.bajo=list(range(n-quita));c.pasos=list(c.pasos)+list(pasos);c.hondo=hondo
        if px: c.px=px
        if tri: c.tri=int(c.tri*tri)
    return p
P={p.n:p for m in(silleria,carpinteria,tumbas,varios,arenas,reloj,mar) for p in m.PIEZAS}
# ---- sillares nuevos: escuadrados, con la tirada de cincel en los cantos y la cara a puntero, algo abombada. Se nota que alguien los labró
def sillar(n,s,h,tri,cor,q=(.86,1.0),tira=.055,bomb=.020):
    h=np.float32(h);r=al(s);E=r.uniform(-.022,.022,(3,3));C=[]
    for i in range(cor):
        v=r.choice([-1,1],3)*np.array([1.,1,1]);k=r.randint(3)
        if r.rand()<.5: v[k]*=r.uniform(0,.25)
        v=v*r.uniform(.6,1.2,3);v/=np.linalg.norm(v);C.append((v,(np.abs(v)*h).sum()*r.uniform(*q)))
    def u_(p): u=p-np.float32([0,h[1],0]);return u+(u@np.float32(E))
    masa=lambda p,d:caja(u_(p),(0,0,0),h*np.float32([1,1,1]),.018)
    def cara(p,d): e=np.sort(h-np.abs(u_(p)),1);k=sm(tira*.75,tira*1.5,e[:,1]);return d-bomb*k*(.55+.9*sm(-.4,.5,ruido(p,5,3,s+1)))+.004*np.sin(p@np.float32([90,55,70]))*(1-k)
    cantos=lambda p,d:rompe(p-np.float32([0,h[1],0]),d,C,s+1,.030,8)
    return anade(Pieza(n,Cuerpo([(-h[0]*1.12,-.04,-h[2]*1.12),(h[0]*1.12,h[1]*2.1+.02,h[2]*1.12)],float(h.max()/40),tri,[masa,cara,cantos],piedra('#bcbcbc','#7d7d7d',None,s=s,cl=1.5),pliegue=32,suelo=0),largo=.25,kit=2),paso_labra(s,1.2,1.25),px=1.15,hondo=.045)
SIL=[sillar('sillar1',3,(.5,.26,.30),54,2),sillar('sillar2',8,(.5,.24,.32),54,3),sillar('sillar3',14,(.42,.28,.30),54,3),sillar('sillar4',22,(.5,.25,.28),60,5,(.78,.97)),sillar('sillar5',37,(.36,.30,.30),64,7,(.68,.95)),sillar('sillar6',44,(.5,.22,.36),54,2)]
# losas y tapas: canto en bocel con su filete y la cara gastada; ya no salen hexágonos
def losa(n,s,h,tri,cor,q):
    h=np.float32(h);r=al(s);C=[]
    for i in range(cor): a=r.choice([.8,2.3,3.9,5.5])+r.uniform(-.35,.35);v=np.array([np.cos(a),r.uniform(-.2,.35),np.sin(a)]);v/=np.linalg.norm(v);C.append((v,(np.abs(v)*h).sum()*r.uniform(*q)))
    def masa(p,d): x,y,z=p.T;o=perfil(y/h[1]/2,[0,.22,.28,.40,.80,.95,1.],[.07,.07,.045,.0,.0,.012,.04]);return np.maximum(np.maximum(np.abs(x)-h[0]+o,np.abs(z)-h[2]+o)*.75,np.abs(y-h[1])-h[1])
    cantos=lambda p,d:rompe(p-np.float32([0,h[1],0]),d,C,s+1,.030,8)
    return anade(Pieza(n,Cuerpo([(-h[0]*1.06,-.03,-h[2]*1.06),(h[0]*1.06,h[1]*2+.03,h[2]*1.06)],.0125,tri,[masa,cantos],piedra('#bcbcbc','#7d7d7d',None,s=s,cl=1.5),pliegue=34,suelo=0),largo=.25,kit=2),paso_labra(s,1.1,1.1),lambda p,d:d+.006*sm(.1,.5,ruido(p,3,3,s+8)),px=1.1)
LOS=[losa('losa1',51,(.6,.10,.5),84,2,(.90,.98)),losa('losa2',57,(.6,.09,.5),88,3,(.78,.93))]
# ---- remate de pilar: bola sobre cuello moldurado, con sus gajos. Sustituye a las piedras sueltas que coronaban verjas y balaustradas
def re1(p,d): x,y,z=p.T;r=L(x,z);return np.minimum(np.maximum((r-perfil(y,[0,.07,.08,.11,.17,.20,.24],[.17,.17,.14,.12,.075,.10,.10]))*.7,np.maximum(-y,y-.24)),elip(p,(0,.42,0),(.205,.215,.205)))
def re2(p,d): x,y,z=p.T;a=np.arctan2(z,x);d=une(d,cono(p,(0,.60,0),(0,.72,0),.045,.012),.03);d=d+.012*np.abs(np.sin(a*5))**.35*sm(.25,.30,y)*sm(.62,.52,y)-.010;return une(d,L(np.maximum(L(x,z)-.200,0),y-.42)-.020,.006)
remate=anade(Pieza('remate',Cuerpo([(-.24,-.02,-.24),(.24,.76,.24)],.0085,230,[re1,re2,desg()],tinte(5,.5,23),pliegue=44),largo=.3),paso_labra(4,1.3,.6),px=1.2)
# ---- doliente: la misma mano que la estatua velada del reloj, con las manos juntas en el pecho
def do2(p,d):
    for s in(1,-1):
        d=une(d,tubo(p,[(s*.18,1.45,.02),(s*.265,1.18,.09),(s*.085,1.17,.235)],[.088,.070,.046],.03),.05);d=une(d,tubo(p,[(s*.028,1.17,.240),(s*.020,1.24,.262),(s*.012,1.33,.262)],[.026,.024,.011],.01),.012)
        for i in range(4): d=resta(d,tubo(p,[(s*(.018+.009*i),1.24,.292-.010*i),(s*(.010+.006*i),1.33,.283-.008*i)],.0025,.002),.004)
        d=une(d,elip(p,(s*.17,1.03,.13),(.085,.21,.075))+.012*np.sin(p[:,0]*60+p[:,1]*8),.04)
    return d
def do5(p,d): d=np.maximum(d,-p[:,1]);return rompe(p,d,[((1,.3,.4),.62)],5,.03,7)+.004*ruido(p,12,3,4)
esc=lambda f,k=.925:lambda p,d:f(p/k,None if d is None else d/k)*k
estatua=anade(Pieza('estatua',Cuerpo([(-.42,-.02,-.36),(.42,1.76,.42)],.0095,1500,[esc(f) for f in(v1,do2,v3,v4,do5)],mar.gris(23,5,1.35,.75,1.3),pliegue=55,agr=4),largo=.5),lambda p,d:d+.004*sm(.2,.5,ruido(p,9,3,2))+.002*ruido(p,30,2,8),px=1.25)
MAD=[]
for n,a,l in(('viga1',.10,2.),('viga2',.10,2.),('viga3',.10,2.),('tabla1',.12,1.6),('tabla2',.12,1.6),('tabla3',.11,1.6),('tabla4',.10,1.),('rollo1',.10,2.),('rollo2',.10,2.)):
    if n in P: MAD.append(anade(P[n],paso_fibra(len(n)+int(n[-1]),a,l),px=1.25,hondo=.035))
TUM=[anade(P[n],paso_labra(i,1.3,.8),px=x) for i,(n,x) in enumerate((('l_arco',1.1),('l_front',1.),('l_rota',1.),('l_cruz',1.),('columna',.9),('balaustra',1.1),('p_menhir',.6)))]
fino=lambda k=.002,f=30:lambda p,d:d+k*ruido(p,f,2,5)
ENS=[anade(P[n],fino(),px=x) for n,x in(('barril',1.),('saco',1.),('colmena',1.),('cubo',1.1),('cofre',1.1),('vela1',1.3),('vela2',1.3),('vela3',1.3),('cirio',.9),('jaula',.55),('cara_sol',1.2),('reloj_arena',1.)) if n in P]
GRA=[anade(P['ventanal'],paso_labra(3,.5,1.8),px=.30,hondo=.12),anade(P['altar'],paso_labra(5,.6,1.6),px=.45,hondo=.1),anade(P['libro'],fino(.004,8),px=.22,hondo=.12),anade(P['contrato'],fino(.002,14),px=.42),anade(P['tintero'],fino(.004,10),px=.45,hondo=.1)]
PIEZAS=[*SIL,*LOS,remate,estatua,*MAD,*TUM,*ENS,*GRA]
