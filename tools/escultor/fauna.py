# Enemigos: cangrejos reales (referencia: Lithodes maja y Paralomis granulosa). El juego pone el color; la pieza trae forma, sombra y suciedad
from base import *
pol=lambda p:(np.arctan2(p[:,2],p[:,0]),L(p[:,0],p[:,2]))
def quitina(s,id=13,ru=.42,cl=1.5,f0=.22):
    """gris claro en puntas y lomos, oscuro en surcos; c lo tiñe"""
    def f(P,N,ao,cx,cv): n=ruido(P,7,3,s);m=ruido(P,2.4,3,s+4);v=.58*(f0+(1-f0)*ao**1.3)*(1+.45*n+.35*m)*(1+(cl-1)*sm(.40,.85,cx))*(1-.5*sm(.35,.85,cv));g=1+.18*sm(.0,.5,m);return sal(np.stack([v,v*(.90+.10*g*sm(.4,.9,cx)),v*(.84+.16*sm(.4,.9,cx))],1),id,ru)
    return f
def espinas(L_,k=.02):
    def f(p,d):
        for a,b,r in L_: d=une(d,cono(p,a,b,r,r*.08),k)
        return d
    return f
# ---- caparazón, 2 m de ancho, frente a +z. 1 masa de cinco lados. 2 regiones y surcos. 3 púas. 4 gránulos y desgaste
def ca1(p,d):
    x,y,z=p.T;t=np.clip((z+.85)/1.6,0,1);w=.99*(1-.55*sm(.55,1.02,t))*(1-.22*sm(.30,.0,t));q=np.stack([x/w,(y-.05)/np.where(y>.05,.60-.10*sm(.6,1,t),.34),(z+.05)/.84],1);r=(np.abs(q[:,0])**2.4+np.abs(q[:,1])**2.2+np.abs(q[:,2])**2.6)**(1/2.4);return (r-1)*.36
def ca2(p,d):
    x,y,z=p.T;ax=np.abs(x);d=une(d,elip(p,(0,.50,.30),(.36,.22,.32)),.10);d=une(d,elip(p,(0,.50,-.36),(.30,.17,.26)),.08)
    for s in(1,-1): d=une(d,elip(p,(s*.56,.40,-.24),(.33,.22,.42)),.09);d=une(d,elip(p,(s*.60,.34,.28),(.22,.16,.22)),.07)
    g1=np.abs(ax-(.30+.10*np.cos(z*4)))-.0;g2=np.abs(z+.02+.18*ax);su=np.minimum(np.where(np.abs(z+.1)<.62,g1,9),np.where(ax<.62,g2,9));d=d+.055*sm(.075,.0,su)*sm(.1,.3,y)
    d=une(d,np.maximum(L(np.maximum(np.abs(ca1(p,None))-.012,0),y-.02)-.045,-9),.03);return resta(d,elip(p,(0,-.10,.80),(.34,.12,.16)),.03)
_r=al(5);_E=[]
for i in range(150):
    a=_r.uniform(0,6.28);q=_r.rand()**.55*.93;x=np.cos(a)*q;z=np.sin(a)*q*.80-.05;_E.append((x,z,q))
def _alto(x,z): # altura del lomo en x,z
    P=np.stack([np.full(90,x),np.linspace(1.,0,90),np.full(90,z)],1).astype(np.float32);d=ca2(P,ca1(P,None));k=np.argmax(d<0);return P[k,1] if d[k]<0 else None
PU=[]
for x,z,q in _E:
    y=_alto(x,z)
    if y is None or any((x-a[0])**2+(z-a[2])**2<.0155 for a,_,_ in PU): continue
    h=(.07+.12*_r.rand()**2)*(1.35 if q>.72 else 1);n=np.array([x*.62,1-.35*q,z*.62+.05]);n/=np.linalg.norm(n);a=np.array([x,y-.02,z]);PU.append((a,a+n*(h+.02),.030+.13*h))
for i in range(13): # borde: púas largas hacia fuera
    a=-.62+i*.365;x,z=np.cos(a),np.sin(a)
    P=np.stack([np.linspace(1.15,.2,70)*x,np.full(70,.04),np.linspace(1.15,.2,70)*z-.05],1).astype(np.float32);k=np.argmax(ca1(P,None)<0);q=P[k]*np.array([.97,1,.97]);PU.append((q,q+np.array([x*.20,.07,z*.20])*(.7+.6*_r.rand()),.055))
PU+=[(np.array([0,.22,.72]),np.array([0,.36,1.02]),.07),(np.array([.13,.24,.70]),np.array([.22,.42,.90]),.05),(np.array([-.13,.24,.70]),np.array([-.22,.42,.90]),.05)]
gran=lambda k,f,s:(lambda p,d:d-k*sm(.30,.05,celda(p,f,s)[:,0])+.4*k*ruido(p,f*.5,3,s+2))
B_=[(-1.28,-.40,-1.10),(1.28,1.05,1.12)]
def capa(nombre,res,tri,extra=[],pl=48): return Pieza(nombre,Cuerpo(B_,res,tri,[ca1,ca2,espinas(PU,.03)]+extra+[gran(.012,15,3)],quitina(3),pliegue=pl,suelo=0,agr=4),largo=.6)
# ---- tramos de pata, 1 m a lo largo de Y, prisma de cuatro cantos con púas
def tramo(nombre,s,r0,r1,tri,n=11,curva=.05,punta=0,pu=.13,res=.0095,cuello=1):
    r=al(s);Q=[]
    def eje(y): return curva*np.sin(np.clip(y,0,1)*3.14)
    def R(y): t=np.clip(y,0,1);k=r0+(r1-r0)*t;k=k*(1+.22*cuello*np.exp(-((t-.95)/.07)**2)+.20*cuello*np.exp(-((t-.06)/.08)**2)-.12*np.exp(-((t-.18)/.07)**2));return k if not punta else k*(1-t**2.2)+.006
    def m1(p,d): x,y,z=p.T;q=np.stack([x-0*y,z-eje(y)],1);a=np.arctan2(q[:,1],q[:,0]);ra=L(q[:,0],q[:,1]);return np.maximum((ra-R(y)*(1+.10*np.cos(a*4+.4)))*.85,np.abs(y-.5)-.5)
    for i in range(n): t=.10+.80*i/n+.03*r.normal();a=i*2.4+r.normal()*.3;k=float(R(np.float32([t]))[0]);c=np.array([np.cos(a)*k*.8,t,np.sin(a)*k*.8+float(eje(np.float32([t]))[0])]);v=np.array([np.cos(a),.45,np.sin(a)]);Q.append((c,c+v*pu*(.6+.7*r.rand())*(1-.5*t*punta),k*.30))
    def m2(p,d): y=p[:,1];return d+.012*np.sin(y*40+3*ruido(p,3,2,s))*sm(.75,.95,y)*(1-punta)+.02*ruido(p,4,3,s)
    e=max(r0,r1)*1.5+pu*1.2;return Pieza(nombre,Cuerpo([(-e,-.03,-e),(e,1.03,e+curva)],res,tri,[m1,m2,espinas(Q,.015),gran(.007,24,s)],quitina(s),pliegue=48,suelo=0,agr=4),largo=.5)
# ---- pinzas: palma con el dedo fijo y pulgar aparte. A lo largo de +Z. La gorda rompe, la fina corta
def pinza(nombre,s,g,tri):
    r=al(s);T_=[(np.array([0,.10*g-.02,.62+.12*i]),.030*g*(1.2-.08*i)) for i in range(6)]
    def p1(p,d): x,y,z=p.T;d=elip(p,(0,.02,.30),(.19*g,.27*g,.38));d=une(d,elip(p,(0,.02,.02),(.12*g,.14*g,.14)),.06);return une(d,tubo(p,[(0,-.10*g,.52),(0,-.16*g,.82),(0,-.06*g,1.10),(0,.03*g,1.26)],[.135*g,.105*g,.062*g,.012],.03),.08)
    def p2(p,d):
        for i in range(6): z=.66+.10*i;d=une(d,elip(p,(0,-.055*g-.05*g*np.sin((z-.5)*3.6),z),(.035*g,.045*g*(1.25-.12*i),.04)),.015)
        x,y,z=p.T;return d+.03*sm(.05,.0,np.abs(y-.02-.25*np.abs(x)))*sm(.5,.3,z)*sm(.05,.15,np.abs(x))
    Q=[]
    for i in range(16): a=.35+2.4*r.rand();z=.04+.52*r.rand();q=np.array([np.cos(a)*.18*g*(1-.3*abs(z-.3)),.02+np.sin(a)*.25*g*(1-.6*(z-.3)**2),z]);Q.append((q*np.array([.95,.95,1]),q+np.array([np.cos(a),np.sin(a),.25])*(.05+.07*r.rand()),.022+.012*g))
    return Pieza(nombre,Cuerpo([(-.36*g,-.40*g,-.16),(.36*g,.42*g,1.32)],.0105,tri,[p1,p2,espinas(Q),gran(.007,22,s)],quitina(s),pliegue=48,suelo=0,agr=4),largo=.5)
def pulgar(nombre,s,g,tri):
    def p1(p,d): return tubo(p,[(0,0,0),(0,.10*g,.22),(0,.06*g,.50),(0,-.05*g,.72)],[.105*g,.10*g,.062*g,.010],.03)
    def p2(p,d):
        for i in range(5): z=.14+.105*i;d=une(d,elip(p,(0,-.035*g+.10*g*np.sin(z*4.2)-.04*g,z),(.03*g,.042*g*(1.2-.12*i),.036)),.014)
        return d
    Q=[(np.array([0,.10*g+.07*g,.12+.12*i]),np.array([.02*(i%2-.5),.10*g+.07*g+.09-.012*i,.16+.12*i]),.028*g) for i in range(4)]
    return Pieza(nombre,Cuerpo([(-.2*g,-.2*g,-.12),(.2*g,.38*g,.78)],.009,tri,[p1,p2,espinas(Q),gran(.006,24,s)],quitina(s),pliegue=48,suelo=0,agr=4),largo=.4)
# boca: mandíbulas y palpos que cuelgan
def bo1(p,d):
    o=None
    for s in(1,-1):
        for i,(x,h,w) in enumerate(((.07,.34,.06),(.17,.30,.055),(.27,.20,.045))): e=tubo(p,[(s*x,.10,0),(s*x*1.15,-.02,.10),(s*x*.9,-h*.6,.10),(s*x*.55,-h,.02)],[w,w*.95,w*.7,w*.3],.02);o=e if o is None else np.minimum(o,e)
    return o
boca=Pieza('boca',Cuerpo([(-.42,-.40,-.10),(.42,.20,.22)],.008,340,[bo1,lambda p,d:d+.012*np.sin(p[:,1]*60+p[:,0]*20),gran(.005,30,3)],quitina(7),pliegue=55,suelo=0,suelto=.001,agr=4),largo=.2)

# pata entera y brazo con pinza para el cangrejo común (sale a decenas): en una sola pieza y con pocos triángulos. Miran a +x
def pl1(p,d):
    q=[(0,0,0),(.42,.27,.0),(.52,.24,.02),(.84,-.10,.03),(.98,-.42,.0)];a=cono(p,np.array(q[0]),np.array(q[1]),.075,.072);a=une(a,cono(p,np.array(q[1]),np.array(q[2]),.082,.07),.02);a=une(a,cono(p,np.array(q[2]),np.array(q[3]),.068,.05),.012);return une(a,cono(p,np.array(q[3]),np.array(q[4]),.048,.004),.012)
_r=al(21);PL=[]
for a,b,n in(((0,0,0),(.42,.27,0),4),((.52,.24,.02),(.84,-.10,.03),4)):
    a,b=np.array(a),np.array(b)
    for i in range(n): t=(i+.7)/(n+.4);c=a+(b-a)*t;v=np.array([.25,.8,(-1)**i*.75]);PL.append((c+v*.04,c+v*(.13+.03*_r.rand()),.026))
patal=Pieza('patal',Cuerpo([(-.12,-.45,-.2),(1.02,.46,.2)],.0085,190,[pl1,espinas(PL,.012),gran(.006,24,2)],quitina(2),pliegue=48,suelo=0,agr=4),largo=.5)
def pil1(p,d):
    d=cono(p,np.array([0,0,0.]),np.array([.10,.06,.30]),.075,.09);d=une(d,elip(p,(.09,.05,.36),(.10,.11,.10)),.03);d=une(d,elip(p,(.03,.02,.62),(.13,.18,.26)),.02);return une(d,tubo(p,[(.02,-.07,.78),(0,-.10,.96),(-.02,-.04,1.12),(-.03,.02,1.20)],[.09,.07,.042,.008],.02),.05)
def pil2(p,d):
    for i in range(4): d=une(d,elip(p,(-.005,-.045-.02*(i in(1,2)),.86+.07*i),(.025,.032,.03)),.01)
    return d
_r=al(31);PI_=[]
for i in range(9): a=.4+2.3*_r.rand();z=.48+.30*_r.rand();c=np.array([.03+.12*np.cos(a),.02+.165*np.sin(a),z]);PI_.append((c,c+np.array([np.cos(a),np.sin(a),.2])*(.06+.05*_r.rand()),.028))
pinzal=Pieza('pinzal',Cuerpo([(-.25,-.22,-.10),(.32,.34,1.24)],.0085,330,[pil1,pil2,espinas(PI_,.012),gran(.006,24,8)],quitina(8),pliegue=48,suelo=0,agr=4),largo=.5)
pulgarl=pulgar('pulgarl',9,.72,86)
# corona real: aro martillado con cenefa, ocho florones, uno partido y otro doblado. Radio 1
def co1(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);r=L(x,z);R=1+.03*np.cos(a*2+.6);h=.17+.02*np.sin(a*3);d=np.maximum(np.abs(r-R)-.055,np.abs(y-.02)-h)
    for yy in(.17,-.15): d=une(d,L(r-R,y-yy)-.052,.02)
    return d
def co2(p,d):
    for i in range(8):
        a=i/8*6.283+.2;c,s=np.cos(a),np.sin(a);H=[.62,.5,.62,.16,.6,.5,.58,.46][i];b=np.array([c,.16,s]);do=.22 if i==6 else .05;t=np.array([c*(1+do),.16+H*(.8 if i==6 else 1),s*(1+do)]);d=une(d,cono(p,b,t,.075,.03),.03)
        if i!=3:
            m=b+(t-b)*.62
            for e in(1,-1): d=une(d,cono(p,m,m+np.array([-s*e*.15,.07,c*e*.15]),.045,.022),.025)
            d=une(d,L(p[:,0]-t[0],p[:,1]-t[1],p[:,2]-t[2])-.058,.02)
        g=a+.3927;q=np.array([np.cos(g)*1.05,.02,np.sin(g)*1.05]);d=une(d,L(p[:,0]-q[0],(p[:,1]-q[1])*.8,p[:,2]-q[2])-.085,.012)
    return d
def oro(P,N,ao,cx,cv):
    n=ruido(P,6,3,4);v=.27*(.25+.75*ao)*(1+.5*n)*(1+.6*sm(.35,.8,cx))*(1-.55*sm(.35,.85,cv));a=np.arctan2(P[:,2],P[:,0])-.2;k=np.round((a-.3927)/.7854)*.7854+.3927;gem=(L(P[:,0]-np.cos(k+.2)*1.05,(P[:,1]-.02)*.8,P[:,2]-np.sin(k+.2)*1.05)<.092);c=np.stack([v,v*.70,v*.30],1);c[gem]=np.stack([.30*ao,.012*ao,.02*ao],1)[gem];return sal(c,14,np.where(gem,.12,.36),np.where(gem,.1,.85))
corona=Pieza('corona',Cuerpo([(-1.4,-.25,-1.4),(1.4,.95,1.4)],.0145,1300,[co1,co2,lambda p,d:d+.012*ruido(p,5,3,2)],oro,pliegue=45,suelo=0,agr=4),largo=.5)
PIEZAS=[capa('capa1',.0115,2600),capa('capa2',.016,760,pl=52),tramo('pata1',3,.10,.078,250),tramo('pata2',9,.078,.055,220,10,.03),tramo('pata3',14,.058,.03,130,6,.09,1,.07),pinza('pinza1',5,1.28,620),pinza('pinza2',8,.92,440),pulgar('pulgar1',5,1.28,260),pulgar('pulgar2',8,.92,190),boca,patal,pinzal,pulgarl,corona]
