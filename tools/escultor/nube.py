# La Esquila: vellón de nube, balas atadas, carnero y su calavera, hoja de tijera y púas de cardar. El color de la lana lo pone el juego (c)
from base import *
pol=lambda p:(np.arctan2(p[:,2],p[:,0]),L(p[:,0],p[:,2]))
def lana(s,cl=1.0,az=.10):
    """gris claro en lomos y casi azul en los huecos: se lee como nube y como lana"""
    def f(P,N,ao,cx,cv): n=ruido(P,9,3,s);v=.27*(.62+.80*ao**1.0)*(1+.10*n)*(1+.16*sm(.4,.9,cx))*(1-.18*sm(.3,.9,cv))*cl;b=(1-ao);return sal(np.stack([v*(1-az*b*1.6),v*(1-az*b*.5),v*(1+az*b)],1),12,.97)
    return f
# rizo: cada celda de ruido es un bulto redondo; dos tamaños encima, y el pelo fino al final
def rizo(k,f,s): return lambda p,d:d-k*np.sqrt(np.clip(1-(celda(p+.05*ruido(p,3,2,s)[:,None],f,s)[:,0]/.78)**2,0,1))+k*.45
def bolas(L_,k): 
    def f(p,d):
        for c,r in L_: e=elip(p,c,r);d=e if d is None else une(d,e,k)
        return d
    return f
def nubes(s,n,h,R): # montón de bolas: grandes abajo y al centro, pequeñas hacia los bordes
    r=al(s);O=[((0,h[1]*.36,0),(h[0]*.62,h[1]*.42,h[2]*.62))]
    for i in range(n): a=i*2.4+r.uniform(-.3,.3);q=(i+.6)/n;d=.80*q**.55;y=h[1]*(.20+.62*(1-q)*r.uniform(.5,1.1));k=R*(1.15-.55*q)*r.uniform(.85,1.2);O.append(((np.cos(a)*d*h[0],max(y,k*.45),np.sin(a)*d*h[2]),(k*1.12,k*.88,k)))
    return O
def vellon(n,s,h,tri,m=11,R=.26,res=.014): return Pieza(n,Cuerpo([(-h[0]*1.35,-.04,-h[2]*1.35),(h[0]*1.35,h[1]*1.45,h[2]*1.35)],res,tri,[bolas(nubes(s,m,h,R),.09),rizo(.085,4.2,s),rizo(.016,16,s+3),lambda p,d:np.maximum(d,-(p[:,1]+.015))],lana(s),pliegue=74,agr=3),largo=.8)
# bala: nube prensada, abombada entre las sogas. 1 masa, 2 sogas que muerden, 3 rizo que se escapa, 4 las sogas
SO=[(0,-.30),(0,.28),(2,-.02)]
def ba1(p,d): x,y,z=p.T;q=np.stack([x/.62,(y-.40)/.42,z/.44],1);return (np.sum(np.abs(q)**3.4,1)**(1/3.4)-1)*.40
def ba2(p,d):
    for e,o in SO: d=d+.085*np.exp(-((p[:,e]-o)/.055)**2)
    return d
def ba4(p,d):
    b=ba2(p,ba1(p,None))
    for e,o in SO: t=np.arctan2(p[:,1]-.4,p[:,2 if e==0 else 0]);d=np.minimum(d,L(p[:,e]-o-.006*np.sin(t*3),b-.012)-.024-.004*np.sin(t*42+p[:,e]*160))
    return d
def sogas(P): b=ba2(P,ba1(P,None));return np.any([L(P[:,e]-o,b-.012)<.040 for e,o in SO],0)
def c_bala(P,N,ao,cx,cv):
    a=lana(5)(P,N,ao,cx,cv);k=sogas(P);n=ruido(P,20,2,3);c=tono('#7a5c34')[None]*(.35+.9*ao)[:,None]*(1+.4*n)[:,None];a['C']=np.where(k[:,None],c*.9,a['C']);return a
bala=Pieza('bala',Cuerpo([(-.76,-.05,-.60),(.76,.96,.60)],.0125,820,[ba1,ba2,rizo(.055,5.2,4),rizo(.013,17,9),ba4,lambda p,d:np.maximum(d,-(p[:,1]+.01))],c_bala,pliegue=66,agr=3),largo=.7)
# cuerpo del carnero: tonel de lana, pecho hondo y grupa; mira a +z, lomo a 1,05 m
CU=[((0,.74,.02),(.36,.34,.56)),((0,.80,.40),(.33,.36,.30)),((0,.76,-.42),(.33,.33,.28)),((0,1.02,.44),(.24,.22,.24)),((0,1.10,.62),(.19,.20,.18)),((.24,.62,.38),(.17,.22,.18)),((-.24,.62,.38),(.17,.22,.18)),((.22,.62,-.42),(.17,.24,.19)),((-.22,.62,-.42),(.17,.24,.19)),((0,.84,-.70),(.11,.13,.12))]
cuerpo=Pieza('crn_cuerpo',Cuerpo([(-.60,.24,-1.0),(.60,1.50,1.0)],.0135,2100,[bolas(CU,.12),rizo(.085,4.6,7),rizo(.020,13,11),lambda p,d:d+.03*sm(.50,.36,p[:,1])],lana(7,1.0,.14),pliegue=74,suelo=0,agr=3),largo=.8)
# cuerno: espiral gruesa con anillos, pegada a la sien
def cuerno(p,s,g=1.):
    n=26;d=None
    for i in range(n-1):
        def q(t): a=-.75+t*5.7;R=.150*(1-.42*t);return np.array([s*(.070+.12*t+.10*t*t),.045+R*np.cos(a),-.085-R*np.sin(a)])*g
        t0,t1=i/(n-1),(i+1)/(n-1);r=lambda t:(.056*(1-t)**.70+.006)*g*(1+.13*abs(np.sin(t*34)));e=cono(p,q(t0),q(t1),r(t0),r(t1));d=e if d is None else une(d,e,.012)
    return d
CB=[((0,.03,-.02),(.105,.120,.13)),((0,-.02,.13),(.078,.085,.14)),((0,-.05,.25),(.062,.062,.075))]
def ca1(p,d): return bolas(CB,.05)(p,None)
def ca2(p,d):
    for s in(1,-1): d=une(d,elip(p,(s*.075,.055,.06),(.040,.026,.055)),.025);d=resta(d,elip(p,(s*.094,.025,.075),(.022,.020,.030)),.012);d=resta(d,elip(p,(s*.030,-.035,.315),(.013,.010,.020)),.008);d=une(d,elip(p,(s*.19,-.005,-.03),(.085,.030,.045)),.02)
    return une(resta(d,elip(p,(0,-.085,.29),(.055,.006,.07)),.006),elip(p,(0,.035,.17),(.040,.030,.12)),.03)
def ca3(p,d): return np.minimum(np.minimum(d,cuerno(p,1)),cuerno(p,-1))
def cu_(P): return np.minimum(cuerno(P,1),cuerno(P,-1))<.006
def c_cab(cara,cu):
    A,B,C,D_=tono(cara[0]),tono(cara[1]),tono(cu[0]),tono(cu[1])
    def f(P,N,ao,cx,cv): n=ruido(P,14,3,3);k=cu_(P);a=mez(A[None],B[None],np.clip(.35-.5*n+.5*cv,0,1));b=mez(C[None],D_[None],np.clip(.55-.8*sm(.3,.8,cx)+.7*cv-.3*n,0,1));return sal(np.where(k[:,None],b,a)*(.30+.80*ao)[:,None],np.where(k,5,1),np.where(k,.62,.85))
    return f
cabeza=Pieza('crn_cabeza',Cuerpo([(-.42,-.22,-.40),(.42,.40,.42)],.0072,900,[ca1,ca2,ca3,lambda p,d:d+.0035*ruido(p,30,2,4)],c_cab(('#2c2624','#14100f'),('#b89a68','#4a3822')),pliegue=56,suelo=0,agr=4),largo=.35)
# calavera de carnero con sus cuernos, hueca por debajo: se lleva de máscara
def cr1(p,d): d=bolas([((0,.055,-.01),(.105,.100,.125)),((0,.005,.12),(.070,.062,.14)),((0,-.030,.25),(.044,.036,.085))],.045)(p,None);return d
def cr2(p,d):
    for s in(1,-1): d=une(d,elip(p,(s*.082,.060,.075),(.040,.024,.050)),.02);d=resta(d,elip(p,(s*.082,.022,.095),(.036,.032,.040)),.012);d=resta(d,elip(p,(s*.024,-.022,.285),(.016,.022,.060)),.008);d=une(d,cono(p,(s*.085,-.01,.06),(s*.060,-.045,.19),.014,.012),.015)
    d=resta(d,elip(p,(0,-.065,-.02),(.088,.105,.115)),.012);return resta(d,elip(p,(0,-.105,.16),(.045,.07,.17)),.01)
def cr3(p,d): x,y,z=p.T;d=d+.007*sm(.012,.0,np.abs(x+.008*np.sin(z*50)))*sm(.0,.05,y);r=ruido(p,7,3,8);return resta(d,elip(p,(.045,.150,.03),(.020,.03,.028)),.008)+.004*r
craneo=Pieza('crn_craneo',Cuerpo([(-.42,-.22,-.40),(.42,.40,.42)],.0072,1000,[cr1,cr2,cr3,ca3],c_cab(('#cdbf9c','#54432c'),('#7d6a4c','#2c2116')),pliegue=50,suelo=0,agr=4),largo=.30)
# pata: 0,62 m desde la cadera (y=0) hasta la pezuña
def pt1(p,d): return une(tubo(p,[(0,.02,0),(0,-.24,.02),(0,-.52,-.01)],[.085,.040,.030],.04),elip(p,(0,-.27,.01),(.046,.055,.050)),.03)
def pt2(p,d): d=une(d,cono(p,(0,-.52,.0),(0,-.62,.035),.032,.052),.02);return np.maximum(resta(d,elip(p,(0,-.62,.07),(.010,.07,.06)),.006),-(p[:,1]+.625))
def c_pata(P,N,ao,cx,cv): n=ruido(P,14,3,5);c=mez(tono('#2c2624')[None],tono('#120f0e')[None],np.clip(.4-.4*n+sm(-.50,-.56,P[:,1]),0,1));l=sm(-.13,-.02,P[:,1]+.05*n);return sal(mez(c,(tono('#c8ccd2')*.55)[None],l)*(.4+.7*ao)[:,None],1,.8)
pata=Pieza('crn_pata',Cuerpo([(-.12,-.65,-.12),(.12,.12,.15)],.0075,190,[pt1,pt2],c_pata,pliegue=55,suelo=0),largo=.3)
# media tijera de esquilar: hoja triangular con filo vaciado y brazo que se curva hasta el muelle. A lo largo de +z, el corte mira a -x
def tj1(p,d): x,y,z=p.T;t=np.clip((z-.42)/.88,0,1);w=.115*(1-t)**.80+.004;h=np.maximum(np.abs(x-.055*(1-t)+0*z)-w,np.abs(z-.86)-.44);e=.017*(1-.45*t)+.0;return np.maximum(h*.8,np.abs(y)-e)
def tj2(p,d): x,y,z=p.T;t=np.clip((z-.42)/.88,0,1);c=.055*(1-t)-.115*(1-t)**.80;d=np.maximum(d,(np.abs(y)-.002-.42*(x-c))*.9);return d+.005*sm(.03,.0,np.abs(x-.075*(1-t)-.02))
def tj3(p,d): return une(d,tubo(p,[(.050,0,.50),(.075,0,.36),(.085,0,.16),(.062,0,-.02),(.0,0,-.10)],[.026,.024,.022,.024,.026],.01),.02)
def tj4(p,d): return d+.0035*ruido(p,24,3,6)+.004*sm(.30,.6,ruido(p,9,2,3))
def c_tij(P,N,ao,cx,cv):
    x,y,z=P.T;t=np.clip((z-.42)/.88,0,1);c=.055*(1-t)-.115*(1-t)**.80;f=sm(.055,.012,x-c)*(z>.44);n=ruido(P,7,4,4);q=mez(tono('#6a6460')[None],tono('#4a2c1c')[None],np.clip(.35+1.1*n+.5*cv-.4*cx,0,1));q=mez(q,tono('#d4d6d6')[None],f*.9)*(.45+.65*ao)[:,None];return sal(q,31,.52-.28*f,.75)
tijera=Pieza('tijera',Cuerpo([(-.12,-.05,-.16),(.22,.05,1.34)],.0065,430,[tj1,tj2,tj3,tj4],c_tij,pliegue=40,suelo=0,agr=4),largo=.3)
PIEZAS=[vellon('vellon1',3,(.62,.62,.52),560),vellon('vellon2',11,(.95,.46,.60),600,13,.25),vellon('vellon3',19,(.34,.26,.30),150,6,.17,.010),bala,cuerpo,cabeza,craneo,pata,tijera]
