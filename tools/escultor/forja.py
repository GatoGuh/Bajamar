# Piezas de misión y ruinas que quedaban sin horno: pilar y tablero de la compuerta, jaula con su puerta, frente y atril del estrado, y la ruina gótica del Firmamento
from base import *
from obra import paso_labra,paso_fibra
from marmol import perfil,cuad
B3=lambda p,c,h:np.max(np.abs(p-np.float32(c))-np.float32(h),1)
hor=lambda y,Y,w:sum(np.exp(-((y-a)/w)**2) for a in Y)
# ---- pilar de la compuerta, ,72 × 2,34 × ,94: 1 basa, fuste y cornisa; 2 cajeado con su sello y la guía del tablero; 3 hiladas y llagas; 4 cantos comidos; 5 puntero
CO=[.36,.72,1.08,1.45,1.82]
def pi1(p,d): x,y,z=p.T;o=np.interp(y,[0,.22,.25,.30,.33,1.98,2.01,2.06,2.09,2.14,2.17,2.27,2.34],[.07,.07,.045,.03,0,0,.02,.02,.06,.10,.12,.12,.05]);return np.maximum(np.maximum(np.abs(x)-.30-o,np.abs(z)-.40-o)*.85,np.maximum(-y,y-2.34))
def pi2(p,d):
    x,y,z=p.T;m=np.maximum(np.abs(x)-.19,np.maximum(.52-y,y-1.62-.19*0));m=np.maximum(m,L(np.maximum(np.abs(x)+.06,0),np.maximum(y-1.42,0))-.25);d=np.maximum(d,-np.maximum(m,.360-np.abs(z)))
    r=L(x,y-1.18);s=np.maximum(r-.135+.008*np.sin(np.arctan2(y-1.18,x)*7),np.abs(z)-.392);d=np.minimum(d,s);d=d+.012*np.exp(-((r-.098)/.008)**2)*(np.abs(z)>.37)
    b=np.minimum(np.maximum(np.abs(x)-.010,np.abs(y-1.18)-.07),np.maximum(np.abs(y-1.222)-.009,np.abs(x)-.062));b=np.minimum(b,L(np.abs(x)-.055,(y-1.175)*1.6)-.026);d=np.minimum(d,np.maximum(b,np.abs(z)-.404))
    return np.maximum(d,-np.maximum(np.abs(z-.06)-.075,.255-x))
def pi3(p,d):
    x,y,z=p.T;i=np.searchsorted(np.array(CO),y);f=((i%2)*.5-.25)*.34;return d+.022*hor(y,CO,.010)*((y>.33)&(y<1.97))+.016*np.exp(-((np.abs(z)-.13-f*.5)/.009)**2)*(np.abs(x)>.27)*((y>.36)&(y<1.95))+.006*ruido(np.stack([i*3.1+x*0,y*2,z*2],1),3,2,4)
def pi4(p,d): return rompe(p-np.float32([0,1.17,0]),d,[((-.7,1.1,.6),1.27),((.9,.75,-.8),1.17),((.8,-.6,1.),1.10),((-1,.1,1.05),.525)],7,.035,8)+.010*sm(.2,.6,ruido(p,3.2,3,8))
pilar=Pieza('fo_pilar',Cuerpo([(-.46,-.02,-.56),(.46,2.38,.56)],.0125,560,[pi1,pi2,pi3,pi4,paso_labra(4,1.2,1.1)],piedra('#c4c2bc','#76726c',None,s=4,cl=1.5),pliegue=34),largo=.6);pilar.c[0].bajo=[0,1,3];pilar.c[0].hondo=.05
# ---- tablero, 1,86 × 1,5: 1 siete tablas desiguales, 2 travesaños en Z por delante, 3 veta. Herrajes aparte: pletinas con cabeza de lanza, remaches y argolla
TA=[-.93,-.66,-.40,-.12,.15,.43,.68,.93]
def tb1(p,d):
    x,y,z=p.T;i=np.clip(np.searchsorted(np.array(TA),x)-1,0,6);r=al(12);h0=r.uniform(-.03,.03,7)[i];h1=(1.5+r.uniform(-.06,.05,7))[i];return np.maximum(np.maximum(np.abs(x)-.93,np.abs(z)-.045),np.maximum(h0-y,y-h1)*.8)
def tb15(p,d): x,y,z=p.T;return d+.030*hor(x,TA[1:-1],.008)+.02*sm(1.38,1.5,y)*(ruido(np.stack([x*14,0*x,0*x+z*2],1),1,2,4)+.3)
def tb2(p,d): x,y,z=p.T;q=np.abs((x*.62-(y-.75)*.93)/1.118)-.075;return np.minimum(d,np.maximum(np.maximum(q,np.abs(y-.75)-.40),np.maximum(np.abs(z-.070)-.034,np.abs(x)-.86)))
tb3=lambda p,d:rompe(p-np.float32([0,.75,0]),d,[((1,-.9,.4),1.08),((-1,-1.1,.2),1.13)],3,.05,9)+.0042*ruido(p*np.float32([1,.07,1]),38,3,5)+.006*np.exp(-(ruido(p*np.float32([1,.07,1]),17,2,8)/.05)**2)
def tb4(p,d):
    x,y,z=p.T;d=None
    for Y in(.24,1.26):
        l=.90-np.abs(x);w=.052*np.clip(np.interp(l,[0,.10,.12,.17,.26],[0,1.35,.9,.62,1.]),0,2);e=np.maximum(np.abs(y-Y)-w,np.abs(z-.058)-.016);d=e if d is None else np.minimum(d,e)
        for X in(-.79,-.53,-.27,0,.27,.53,.79): d=np.minimum(d,elip(p,(X,Y,.076),(.026,.026,.020)))
        d=np.minimum(d,np.maximum(np.abs(y-Y)-.045,np.maximum(np.abs(z+.056)-.012,np.abs(x)-.86)))
    return np.minimum(d,L(L(x,y-.70)-.085,z-.125)-.015)
tab=Pieza('fo_tablero',[Cuerpo([(-.98,-.08,-.09),(.98,1.62,.13)],.0105,420,[tb1,tb15,tb2,tb3],madera('#7d6a54','#33261b',s=6,gris=.45,cl=1.5),pliegue=40,suelo=0,suelto=0),Cuerpo([(-.95,.14,-.08),(.95,1.38,.15)],.0085,420,[tb4,lambda p,d:d+.002*ruido(p,30,3,3)],hierro('#5e5148','#6a3a20',5),pliegue=45,suelto=0,suelo=0)],largo=.35);tab.c[0].bajo=[0,2];tab.c[0].hondo=.05
# ---- jaula, radio ,93 y 2,55 de alto. 1 tres cinchos anchos, 2 barrotes cuadrados retorcidos hasta la corona, 3 remaches y nudos, 4 martillo. Entre los barrotes 2 y 5 va la puerta
NB=14;AB=lambda i:i/NB*2*np.pi+.1
def barra(p,i,w=.021):
    x,y,z=p.T;a=AB(i);c,s=np.cos(a),np.sin(a);r=x*c+z*s;t=-x*s+z*c;R=np.interp(y,[0,1,1.95,2.12,2.28,2.36,2.40],[.90,.93,.90,.76,.46,.22,.10]);k=np.clip(np.abs(np.gradient([.90,.93,.90,.76,.46,.22,.10],[0,1,1.95,2.12,2.28,2.36,2.40])).max(),1,3) if 0 else np.interp(y,[1.9,2.0,2.2,2.4],[1,1.3,1.9,2.6])
    g=y*16*((y>.25)&(y<.85)|(y>1.15)&(y<1.75));u=(r-R)/k;U,V=u*np.cos(g)-t*np.sin(g),u*np.sin(g)+t*np.cos(g);return np.maximum(np.maximum(np.abs(U),np.abs(V))*.9+.1*L(u,t)-w,np.maximum(-y,y-2.40))*.8
def cincho(p,y0,h,R,puerta=0):
    x,y,z=p.T;r=L(x,z);d=np.maximum(np.abs(r-R)-.017,np.abs(y-y0)-h);return d if not puerta else np.maximum(d,-np.maximum(np.maximum(-(x*np.cos(AB(1.55)+np.pi/2)+z*np.sin(AB(1.55)+np.pi/2)),(x*np.cos(AB(5.45)+np.pi/2)+z*np.sin(AB(5.45)+np.pi/2))),-L(x,z)))
def ja1(p,d): d=np.minimum(cincho(p,.06,.060,.925),cincho(p,1.95,.055,.925));return np.minimum(d,cincho(p,1.0,.042,.955,1))
def ja2(p,d):
    for i in range(NB):
        if i in(2,3,4,5): x,y,z=p.T;e=np.maximum(barra(p,i),1.93-y);d=np.minimum(d,e);continue
        d=np.minimum(d,barra(p,i,.027 if i in(1,6) else .021))
    x,y,z=p.T;r=L(x,z);d=une(d,np.maximum((r-np.interp(y,[2.30,2.34,2.38,2.42,2.46,2.50],[.05,.13,.12,.06,.07,.03])),np.maximum(2.30-y,y-2.50))*.7,.02);return np.minimum(d,L(L(x,y-2.58)-.085,z)-.021)
def ja3(p,d):
    for i in range(NB):
        a=AB(i);c,s=np.cos(a),np.sin(a)
        for Y,R in((.06,.945),(1.95,.945),(1.0,.975)):
            if Y==1.0 and i in(2,3,4,5): continue
            d=np.minimum(d,elip(p,(c*R,Y,s*R),(.024,.024,.024)))
        if i not in(2,3,4,5):
            for Y in(.22,.88,1.12,1.78): d=np.minimum(d,elip(p,(c*np.interp(Y,[0,1,1.95],[.90,.93,.90]),Y,s*np.interp(Y,[0,1,1.95],[.90,.93,.90])),(.036,.022,.036)))
    return d
mart=lambda p,d:d+.0024*ruido(p,34,3,3)+.003*sm(.1,.5,ruido(p,11,2,4))
HI=hierro('#564b44','#7a4526',3)
jau=Pieza('fo_jaula',Cuerpo([(-1.02,-.01,-1.02),(1.02,2.70,1.02)],.0115,3000,[ja1,ja2,ja3,mart],HI,pliegue=44,suelto=0),largo=.35);jau.c[0].bajo=[0,1,2];jau.c[0].px=.55
def pu1(p,d):
    x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);A0,A1=AB(1.62),AB(5.38);se=np.maximum(A0-a,a-A1)*.93;d=None
    for Y,h in((.19,.032),(1.0,.034),(1.82,.032)): e=np.maximum(np.maximum(np.abs(r-.925)-.015,np.abs(y-Y)-h),se);d=e if d is None else np.minimum(d,e)
    for i in(2,3,4,5): d=np.minimum(d,np.maximum(barra(p,i,.019),np.maximum(.19-y,y-1.82)))
    for A in(A0+.02,A1-.02): d=np.minimum(d,np.maximum(np.maximum(np.abs((a-A)*.93)-.020,np.abs(r-.925)-.018),np.maximum(.16-y,y-1.85)))
    for Y in(.40,1.60): d=np.minimum(d,cil(p,(.945*np.cos(A0-.03),Y,.945*np.sin(A0-.03)),.030,.075))
    c=np.float32([.95*np.cos(A1-.05),1.0,.95*np.sin(A1-.05)]);return np.minimum(d,caja(p,c,(.075,.10,.075),.02))
pue=Pieza('fo_puerta',Cuerpo([(-.9,.10,.1),(.98,1.92,1.04)],.0105,900,[pu1,mart],HI,pliegue=44,suelto=0,suelo=0),largo=.35);pue.c[0].bajo=[0];pue.c[0].px=.55
# ---- frente del estrado, 3,66 × ,60: zócalo, cornisa y arquillos ciegos entre columnillas
def fr1(p,d): x,y,z=p.T;o=perfil(y,[0,.08,.09,.12,.48,.50,.53,.55,.60],[.035,.035,.02,0,0,.02,.02,.045,.045]);return np.maximum(np.maximum(np.abs(x)-1.83,np.abs(z)-.045-o),np.maximum(-y,y-.60))
def fr2(p,d):
    x,y,z=p.T;u=((x/.46+.5)%1-.5)*.46;t=np.maximum(np.maximum(np.abs(u)-.165,.15-y),np.where(y>.31,L(np.abs(u)+.05,(y-.31)*.95)-.215,-9));d=np.maximum(d,-np.maximum(t,.018-z));v=np.abs(np.abs(u)-.23);c=np.maximum(L(v,z-.045)-.020-.010*(hor(y,[.15,.31,.455],.012)),np.maximum(.12-y,y-.48));d=np.minimum(d,c)
    r=L(u,y-.27);a=np.arctan2(y-.27,u);f=np.maximum(r-.075-.022*np.cos(a*6),np.abs(z-.012)-.022);return np.minimum(d,f)
fr=Pieza('fo_frente',Cuerpo([(-1.88,-.01,-.10),(1.88,.62,.11)],.0088,360,[fr1,fr2,lambda p,d:rompe(p-np.float32([0,.3,0]),d,[((1,.8,.6),1.93),((-1,-.4,.8),1.86)],3,.03,9)+.0030*ruido(p*np.float32([.08,1,1]),40,3,4)+.005*sm(.3,.6,ruido(p,5,2,3))],madera('#74482c','#2a180d',s=5,gris=.10,cl=1.6),pliegue=40),largo=.22);fr.c[0].bajo=[0];fr.c[0].hondo=.06
# ---- atril de subastador, ,86 × 1,06 × ,56: caja con pilastras, cuarterón con la balanza y tapa inclinada
def at1(p,d): x,y,z=p.T;o=np.interp(y,[0,.09,.10,.14,.17,.84,.87,.92,.95],[.05,.05,.03,.02,0,0,.03,.03,.05]);d=np.maximum(np.maximum(np.abs(x)-.34-o,np.abs(z)-.18-o),np.maximum(-y,y-.95));q=p-np.float32([0,1.0,.02]);t=q[:,1]*np.cos(.24)+q[:,2]*np.sin(.24);s=-q[:,1]*np.sin(.24)+q[:,2]*np.cos(.24);return np.minimum(d,np.maximum(np.maximum(np.abs(x)-.43,np.abs(s)-.28),np.abs(t)-.030-.022*(s>.25)))
def at2(p,d):
    x,y,z=p.T;t=np.maximum(np.maximum(np.abs(x)-.22,np.abs(y-.50)-.27),.155-z);d=np.maximum(d,-t);m=np.maximum(np.abs(x)-.012,np.abs(y-.50)-.17);m=np.minimum(m,np.maximum(np.abs(y-.62-.12*np.abs(x)*0)-.011,np.abs(x)-.155));m=np.minimum(m,np.maximum(np.abs(x)-.075,np.abs(y-.325)-.016))
    for s in(1,-1): m=np.minimum(m,np.maximum(L(x-s*.14,(y-.49)*1.)-.060,y-.49));m=np.minimum(m,np.abs(np.abs(x-s*.14)-(.62-y)*.40)-.004+9*((y<.485)|(y>.62)))
    m=np.minimum(m,L(x,y-.69)-.028);d=np.minimum(d,np.maximum(np.maximum(m*.8,z-.180),.14-z))
    for s in(1,-1): d=np.minimum(d,np.maximum(L(x-s*.29,z-.185)-.026-.012*hor(y,[.19,.50,.81],.014),np.maximum(.15-y,y-.86)))
    return d
at=Pieza('fo_atril',Cuerpo([(-.48,-.01,-.32),(.48,1.14,.36)],.0085,460,[at1,at2,lambda p,d:d+.0026*ruido(p*np.float32([1,.08,1]),40,3,4)+.004*sm(.3,.6,ruido(p,6,2,3))],madera('#7d4c2c','#2a170c',s=8,gris=.08,cl=1.6),pliegue=40),largo=.3);at.c[0].bajo=[0];at.c[0].hondo=.07
# ---- ruina gótica del Firmamento, 3,5 × 3,6: 1 zócalo, jambas y medio arco apuntado; 2 baquetones y parteluz roto con el arranque de la tracería; 3 dovelas e hiladas; 4 roturas; 5 puntero
RO=2.02
def arc(p): # distancia al eje del arco apuntado (dos centros)
    x,y,z=p.T;return np.where(x>0,L(x+.62,y-1.75),L(x-.62,y-1.75))-RO
def ru1(p,d):
    x,y,z=p.T;e=arc(p);j=np.maximum(np.abs(np.abs(x)-1.40)-.30,y-1.76);d=np.where(y>1.74,np.maximum(np.abs(e)-.30,1.74-y),j);d=np.maximum(d,np.abs(z)-.31);d=np.maximum(d,-y)
    zo=np.maximum(np.maximum(np.abs(x)-1.80,np.abs(z)-.42-.05*(y<.16)),y-.34);d=np.minimum(d,zo);b=np.maximum(np.maximum(np.abs(np.abs(x)-1.40)-.36,np.abs(z)-.37),np.abs(y-1.72)-.055);return np.minimum(d,b)
def ru2(p,d):
    x,y,z=p.T;e=arc(p);u=np.where(y>1.75,e,-(1.40-np.abs(x))*1.)
    for r0,zz,w in((-.30,.13,.060),(-.18,.30,.050)): d=une(d,np.maximum(L(np.where(y>1.75,e,np.abs(x)-1.40)-r0,np.abs(z)-zz)-w,.30-y),.015)
    d=np.maximum(d,-np.maximum(L(np.where(y>1.75,e,np.abs(x)-1.40)+.245,np.abs(z)-.235)-.040,.34-y))
    m=np.maximum(np.maximum(np.abs(x)-.085+.0*y,np.abs(z)-.13),y-1.62);m=np.minimum(m,np.maximum(L(x,np.abs(z)-.13)-.05,y-1.62));d=une(d,m,.02);b=np.maximum(np.maximum(np.abs(x)-.15,np.abs(z)-.20),np.minimum(np.abs(y-.42)-.07,np.abs(y-1.52)-.045));d=np.minimum(d,b)
    t=np.abs(L(x-.62,y-1.62)-.60)-.055;t=np.maximum(np.maximum(t,np.abs(z)-.10),np.maximum(1.55-y,y-2.05));return une(d,np.maximum(t,.35-x),.02)
def ru3(p,d):
    x,y,z=p.T;e=arc(p);a=np.where(x>0,np.arctan2(y-1.75,x+.62),np.arctan2(y-1.75,-x+.62));k=np.abs(((a/.235)%1)-.5)*.235*RO;j=(.235*RO*.5-k);h=(y>1.80)*np.exp(-(j/.012)**2)+(y<1.66)*hor(y,[.34,.68,1.02,1.36],.012)*(np.abs(x)>1.0);h=h+(y<.34)*np.exp(-((np.abs(x)-.62)/.012)**2)+(y<.34)*np.exp(-((np.abs(x)-1.25)/.012)**2);return d+.022*h+.008*ruido(p,2.6,3,4)
def ru4(p,d):
    x,y,z=p.T;n=ruido(p,3.2,4,6)*.11+ruido(p,11,3,8)*.035
    d=np.maximum(d,np.minimum(-(x+.62),y-1.30-.55*(-x-1.4))-n*1.4)   # jamba izquierda partida
    d=np.maximum(d,np.minimum(np.minimum(np.minimum(.32-x,x+.70),y-1.12-.35*x),2.2-y)-n)   # parteluz tronchado
    d=np.maximum(d,np.minimum(.20-x+(y-2.6)*.35,y-1.62)-n*1.3)   # el arco se corta pasada la clave
    return rompe(p-np.float32([.2,1.2,0]),d,[((1,1.2,.7),2.02),((1,-.2,.9),1.62),((-1,.2,.9),1.90)],5,.05,6)
rui=Pieza('fo_ruina',Cuerpo([(-1.92,-.02,-.55),(1.92,3.75,.55)],.0185,1150,[ru1,ru2,ru3,ru4,paso_labra(6,.8,1.3)],piedra('#c2c0c4','#6e6a78',None,s=6,cl=1.5),pliegue=36),largo=.9);rui.c[0].bajo=[0,1,3];rui.c[0].hondo=.06;rui.c[0].px=.62
PIEZAS=[pilar,tab,jau,pue,fr,at,rui]
# ---- toldo de lona, 2,5 × 1,9 (z hacia fuera): 1 paño que embolsa entre los palos, con canto grueso y faldón de picos; 2 arrugas que tiran de las esquinas; 3 costuras, dobladillo y remiendo; 4 trama
def tal(x,z): v=z/1.9;u=x/1.25;return -v*.62-.17*np.sin(np.clip(v,0,1)*np.pi)*(1-u*u*.75)-.05*(1-np.abs(np.cos(u*np.pi*1.0)))*v
def to1(p,d):
    x,y,z=p.T;d=np.maximum(np.maximum(np.abs(y-tal(x,z))*.80-.013,np.abs(x)-1.25),np.maximum(-z,z-1.9));f=.17+.055*np.abs(np.sin(x*np.pi/.3125));yb=tal(x,z*0+1.9);q=1.895+.022*np.sin(x*15);return np.minimum(d,np.maximum(np.maximum(np.abs(z-q)-.013,np.abs(x)-1.25),np.maximum(y-yb-.005,yb-f-y)))
def to2(p,d): x,y,z=p.T;e=[(L(np.abs(x)-1.17,z-c),np.arctan2(z-c,1.17-np.abs(x))) for c in(.03,1.84)];return d+sum(.013*np.sin(a*15+c)*np.exp(-r/.42)*sm(.03,.12,r) for c,(r,a) in enumerate(e))+.010*ruido(p*np.float32([1.4,.5,.7]),3,3,4)*sm(0,.4,z)
def to3(p,d):
    x,y,z=p.T;u=np.abs(((x/.3125+.5)%1)-.5)*.3125;c=np.exp(-((.15625-u)/.007)**2)-.6*np.exp(-((.15625-u-.016)/.005)**2);h=np.exp(-((z-1.80)/.006)**2);r=np.maximum(np.abs(x-.52)-.17,np.abs(z-.98)-.14);return d-.006*c*(z<1.86)+.007*h-.007*sm(.004,-.004,r)+.006*np.exp(-((r+.016)/.006)**2)*(np.sin((x+z)*150)>0)
def telaraya(A,s=1):
    a=tono(A)
    def f(P,N,ao,cx,cv):
        x,y,z=P.T;n=ruido(P,3,4,s);n2=ruido(P,14,3,s+2);c=np.tile(a,(len(P),1))*np.where(np.maximum(np.abs(x-.52)-.17,np.abs(z-.98)-.14)<0,.72,1.)[:,None];c=c*(.88+.34*n+.16*n2)[:,None];c=c*(1-.55*sm(.05,.5,n+.55*sm(1.5,1.95,z)-.12+.4*cv))[:,None];return sal(c*(.34+.72*ao)[:,None],2,.95)
    return f
# el tono va por vértice: cada color de franja es un cuerpo aparte, solapado en la costura
def franja(m): return lambda p,d:np.maximum(d,(np.abs(((p[:,0]/.625+.5+m*.5)%1)-.5)-.25)*.625-.004)
def toldo(n,A,B,s):
    C=[]
    for m,c in((0,B),(1,A)):
        q=Cuerpo([(-1.30,-1.02,-.04),(1.30,.06,1.97)],.0115,330,[to1,to2,franja(m),to3,lambda p,d:d+.0014*ruido(p,30,2,s)],telaraya(c,s),pliegue=60,suelo=0,agr=3,suelto=0);q.bajo=[0,1,2];q.hondo=.02;q.px=.6;C.append(q)
    return Pieza(n,C,largo=.7)
# ---- cureña naval, 1,0 de ancho, 1,75 de largo (la boca a +z): 1 gualderas escalonadas, solera y ejes; 2 ruedas macizas; 3 cinchas, pernos y muñoneras
def cu1(p,d):
    x,y,z=p.T;top=np.where(z>.12,.80,np.where(z>-.18,.66,np.where(z>-.48,.53,.40)));g=np.maximum(np.maximum(np.abs(np.abs(x)-.30)-.065,np.abs(z)-.80),np.maximum(.20-y,(y-top)*.9));a=L(z-.36,y-.12);g=np.maximum(g,-(L(z-.0,y-.16)-.14));g=np.maximum(g,-(L(z-.40,y-.84)-.085));s=B3(p,(0,.27,-.10),(.30,.045,.62));g=np.minimum(g,s);g=np.minimum(g,B3(p,(0,.42,.62),(.28,.20,.05)));return np.minimum(g,B3(p,(0,.36,-.72),(.28,.14,.05)))
def cu2(p,d):
    x,y,z=p.T
    for c,r in((.52,.175),(-.52,.155)):
        d=np.minimum(d,B3(p,(0,r+.02,c),(.40,.060,.065)));q=L(y-r,z-c);d=np.minimum(d,np.maximum(q-r+.010*np.exp(-((np.abs(x)-.47)/.012)**2)*0,np.abs(np.abs(x)-.47)-.055));d=np.minimum(d,np.maximum(q-.055,np.abs(x)-.57));d=np.minimum(d,np.maximum(np.maximum(np.abs(y-r)-.05,np.abs(z-c)-.014),np.abs(np.abs(x)-.548)-.012))
    return d
cu3=lambda p,d:rompe(p-np.float32([0,.4,0]),d,[((1,1.,1.1),.84),((-1,.9,-1.),.77)],3,.02,9)+.004*ruido(p*np.float32([1,1,.08]),36,3,3)+.005*np.exp(-(ruido(p*np.float32([1,1,.08]),16,2,7)/.05)**2)
def cu4(p,d):
    x,y,z=p.T;d=None;X=np.abs(x)
    for Z,t in((.66,.80),(.0,.66),(-.62,.40)): e=np.maximum(np.maximum(np.abs(X-.30)-.077,np.abs(z-Z)-.028),np.maximum(.30-y,y-t-.012));e=np.maximum(e,-np.maximum(np.abs(X-.30)-.062,y-t+.0));d=e if d is None else np.minimum(d,e)
    q=L(z-.40,y-.84);d=np.minimum(d,np.maximum(np.maximum(np.abs(q-.105)-.018,.79-y),np.abs(X-.30)-.075))
    for Z,Y in((.66,.42),(.66,.70),(0,.42),(0,.58),(-.62,.34)): d=np.minimum(d,elip(np.stack([X,y,z],1),(.380,Y,Z),(.020,.022,.022)))
    r=L(y-.62,z+.36);R2=np.sqrt((L(y-.44,z+.36)-.06)**2+(X-.40)**2)-.013;return np.minimum(d,R2)
cur=Pieza('fo_curena',[Cuerpo([(-.62,-.01,-.86),(.62,.88,.86)],.0105,900,[cu1,cu2,cu3],madera('#6b4a30','#28190e',s=7,gris=.3,cl=1.5),pliegue=40),Cuerpo([(-.44,.26,-.70),(.44,1.0,.74)],.0075,420,[cu4,mart],HI,pliegue=45,suelto=0,suelo=0)],largo=.4);cur.c[0].bajo=[0,1];cur.c[1].bajo=[0];cur.c[1].px=.8
# ---- cañón de bronce viejo, largo 2,5 por z, eje en el origen: 1 perfil torneado; 2 molduras, muñones y ánima; 3 escudo y delfines
ZC=[-1.12,-1.05,-.98,-.93,-.90,-.62,-.58,-.54,.05,.09,.13,1.05,1.10,1.16,1.27,1.34,1.38];RC=[.03,.075,.05,.12,.245,.232,.250,.215,.198,.215,.182,.142,.158,.142,.178,.186,.165]
def ca1(p,d): x,y,z=p.T;r=L(x,y);d=np.maximum(r-np.interp(z,ZC,RC),np.maximum(-1.15-z,z-1.38))*.8;d=np.minimum(d,np.maximum(L(y+.03,z-.0)-.075,np.abs(x)-.42));return np.maximum(d,-np.maximum(r-.088,1.02-z))
def ca2(p,d):
    x,y,z=p.T;r=L(x,y);k=sum(np.exp(-((z-a)/.012)**2) for a in(-.86,-.80,-.50,.17,.98,1.21));d=d-.010*k*(r>.12)
    for s in(1,-1): d=une(d,tubo(p,[(s*.07,.18,-.18),(s*.085,.29,-.10),(s*.075,.30,.0),(s*.065,.18,.06)],[.026,.022,.022,.03],.02),.02)
    q=L(x*1.2,z+.38);e=np.maximum(q-.105,np.abs(y-.215)-.018);e=np.minimum(e,np.maximum(np.maximum(np.abs(x)-.012,np.abs(z+.38)-.07),np.abs(y-.24)-.012));d=np.minimum(d,np.maximum(e,-y));return np.maximum(d,-np.maximum(L(x,z+.72)-.018,-y))
tuc=Pieza('fo_canon',Cuerpo([(-.45,-.28,-1.17),(.45,.34,1.41)],.0095,1000,[ca1,ca2,lambda p,d:d+.0022*ruido(p,26,3,3)+.005*sm(.25,.6,ruido(p,8,3,2))],hierro('#5f5a4c','#3d5448',9),pliegue=42,suelo=0),largo=.4);tuc.c[0].bajo=[0];tuc.c[0].hondo=.07
# ---- tambor de carda, r ,40 × 2,9 por x: 1 cilindro con testeros; 2 cuero en tiras en espiral; 3 púas de alambre
def ta1(p,d): x,y,z=p.T;r=L(y,z);d=np.maximum(r-.36,np.abs(x)-1.40);return np.minimum(np.minimum(d,np.maximum(np.abs(r-.36)-.055,np.abs(np.abs(x)-1.40)-.05)),np.maximum(r-.055,np.abs(x)-1.62))
def ta2(p,d):
    x,y,z=p.T;a=np.arctan2(z,y);u=((x+a*.05)/.31)%1;d=d+.014*np.exp(-(np.minimum(u,1-u)*.31/.010)**2)*(np.abs(x)<1.33);b=((a/(2*np.pi)*6)%1-.5);r=L(y,z);return np.maximum(d,-np.maximum(np.maximum(np.abs(np.abs(x)-1.44)-.03,np.abs(r-.21)-.085),.035-np.abs(b)*2*np.pi/6*r))
def ta3(p,d): x,y,z=p.T;a=np.arctan2(z,y);i=np.round(a/(2*np.pi)*40);j=(i%2)*.028;u=((x-j)/.056+.5)%1-.5;v=a-i*2*np.pi/40;r=L(y,z);q=L(u*.056,v*r);return np.where((np.abs(x)<1.32)&(r>.33),np.minimum(d,np.maximum(q-.012*np.clip((.425-r)/.06,.15,1),r-.425)*.8),d)
def coltam(P,N,ao,cx,cv):
    x,y,z=P.T;r=L(y,z);n=ruido(P,4,4,3);c=mez(tono('#5a3a26')[None],tono('#2a1a10')[None],np.clip(.5+.8*n,0,1));m=(r>.372)&(np.abs(x)<1.33);w=(np.abs(x)>1.33);c=np.where(w[:,None],mez(tono('#6e543a')[None],tono('#33241a')[None],np.clip(.4+.8*n,0,1)),c);c=np.where(m[:,None],tono('#a39c92')[None],c);return sal(c*(.3+.75*ao)[:,None],30,.8)
tam=Pieza('fo_tambor',Cuerpo([(-1.65,-.46,-.46),(1.65,.46,.46)],.0095,620,[ta1,ta2,ta3],coltam,pliegue=45,suelo=0),largo=.2);tam.c[0].bajo=[0];tam.c[0].hondo=.08;tam.c[0].px=.8
# ---- costado del bastidor de la carda, x-grosor ,2, z ±,72, alto 1,5: 1 dos pies en A y travesaños; 2 ensambles, cuñas y palomilla
def ba1(p,d):
    x,y,z=p.T;Z=np.abs(z);d=np.maximum(np.maximum(np.abs(Z-(.70-.26*y/1.5))*.985-.075,np.abs(x)-.085),np.maximum(-y,y-1.5));d=np.minimum(d,B3(p,(0,.09,0),(.12,.09,.86)));d=np.minimum(d,B3(p,(0,.62,0),(.07,.075,.68)));return np.minimum(d,B3(p,(0,1.42,0),(.105,.085,.58)))
def ba2(p,d):
    x,y,z=p.T;Z=np.abs(z);d=np.minimum(d,B3(np.stack([x,y,Z],1),(0,.62,.72),(.035,.045,.06)));d=np.minimum(d,cil(np.stack([np.abs(x),y,Z],1),(.09,1.42,.45),.026,.026,0));d=np.minimum(d,cil(np.stack([np.abs(x),y,Z],1),(.11,.10,.68),.030,.022,0));return np.minimum(d,np.maximum(np.maximum(L(z,y-1.02)-.15,np.abs(x)-.10),-(L(z,y-1.02)-.06)))
bas=Pieza('fo_bastidor',Cuerpo([(-.16,-.01,-.90),(.16,1.54,.90)],.0095,420,[ba1,ba2,cu3],madera('#6d543c','#2e2115',s=4,gris=.4,cl=1.5),pliegue=40),largo=.4);bas.c[0].bajo=[0]
# ---- paño de barricada, 2,0 × 1,75: tablas de cubierta atravesadas y clavadas con prisa sobre dos puntales
def bb(p,c,h,rz,s):
    q=gira(p,0,0,rz,c)-np.float32(c);r=al(s);x,y,z=q.T;return np.maximum(np.maximum(np.abs(y)-h[1],np.abs(z)-h[2]),np.abs(x)-h[0]-.07*ruido(np.stack([0*x+s,y*13,z*3],1),1,2,s)*2)
BT=[((-.05,.16,.02),(1.02,.135,.040),.03),((.06,.47,.05),(.98,.120,.035),-.06),((-.08,.78,.015),(1.04,.130,.040),.045),((.03,1.10,.06),(.92,.115,.035),-.09),((-.02,1.42,.02),(.99,.125,.040),.05),((.05,.86,.115),(1.12,.095,.030),.62)]
def br1(p,d):
    d=np.minimum(B3(p,(-.66,.86,-.07),(.085,.88,.065)),B3(p,(.64,.80,-.07),(.080,.84,.065)))
    for i,(c,h,r) in enumerate(BT): d=np.minimum(d,bb(p,c,h,r,i+2))
    return d
def br2(p,d):
    x,y,z=p.T;e=d*0
    for i,(c,h,r) in enumerate(BT): q=gira(p,0,0,r,c)-np.float32(c);k=(np.abs(q[:,1])<h[1])&(np.abs(q[:,2])<h[2]+.02);e=np.where(k,.005*ruido(q*np.float32([.08,1,1])+i*3,34,3,i)+.008*np.exp(-(ruido(q*np.float32([.08,1,1])+i*3,15,2,i+4)/.05)**2),e)
    return d+e
def br3(p,d):
    for i,(c,h,r) in enumerate(BT[:5]):
        for X in(-.69,-.62,.60,.67):
            for Y in(-.045,.05): d=np.minimum(d,elip(p,(X,c[1]+Y-(X-c[0])*np.sin(r)*-1*(-1),c[2]+h[2]+.002),(.017,.017,.012)))
    return d
bar=Pieza('fo_barrera',Cuerpo([(-1.22,-.03,-.16),(1.22,1.80,.18)],.0115,780,[br1,br2,br3],madera('#75624c','#2f2318',s=11,gris=.5,cl=1.5),pliegue=40,agr=3),largo=.35);bar.c[0].bajo=[0];bar.c[0].hondo=.05
PIEZAS+=[toldo('fo_toldor','#8c2f22','#c9b083',2),toldo('fo_toldov','#2f5054','#c4b48c',5),cur,tuc,tam,bas,bar]
# ---- barco de la Reina, 8,4 m por x, tumbado hacia la cámara: 1 casco abierto con su regala, quilla y roda; 2 cuadernas y baos; 3 boquetes por las tracas; 4 sal que trepa, redonda; 5 tablazón, clavos y veta
_IN=.46
def cas2(p):
    q=gira(p,_IN,0,0,(0,.4,0));x,y,z=q.T;t=np.clip((x+4)/8,0,1.08);w=1.85*np.sqrt(np.clip(1-np.clip(t,0,1)**2.6,0,1))*(.62+.38*sm(-.25,.4,t))+.03;h=1.75+.75*sm(.55,1.05,t)+.25*sm(.25,0,t);u=(y+.55)/h;return q,x,y,z,t,w,h,u
def rq(z,w,u): return (np.abs(z/w)**2.4+np.clip(1-u,0,2)**2.4)**(1/2.4)
def bq1(p,d):
    q,x,y,z,t,w,h,u=cas2(p);e=(rq(z,w,u)-1)*np.minimum(w,h)*.72;tope=y+.55-h;d=np.maximum(np.abs(e)-.060,np.maximum(tope,np.maximum(-x-4,x-4)));g=np.maximum(np.abs(e)-.115,np.maximum(np.abs(tope+.06)-.065,np.maximum(-x-3.9,x-3.98)));d=np.minimum(d,g)
    d=np.minimum(d,np.maximum(np.maximum(np.abs(z)-.09,np.abs(y+.60)-.14),np.abs(x)-4.0));ro=np.maximum(np.maximum(np.abs(z)-.085,np.abs(x-3.98-.10*sm(.5,2.6,y))-.11),np.maximum(-.65-y,y-2.45));return np.minimum(d,ro)
XQ=[-3.62+.80*i for i in range(9)];AQ=[.42,.10,.55,.05,-.25,.38,.12,.45,.08]
def bq2(p,d):
    q,x,y,z,t,w,h,u=cas2(p)
    for X,a in zip(XQ,AQ):
        n=np.abs(x-X)-.080
        k=(rq(z,w*.90,(y+.50)/h)-1)*np.minimum(w,h)*.72;d=np.minimum(d,np.maximum(np.maximum(np.abs(k)-.085,n),y+.55-h-a*np.where(z<0,1,.35)))
    for X in(-1.2,1.98): d=np.minimum(d,np.maximum(np.maximum(np.abs(x-X)-.10,np.abs(y-.80)-.07),np.abs(z)-w*.93))
    return d
def bq3(p,d):
    q,x,y,z,t,w,h,u=cas2(p);b=np.min([np.abs(x-X) for X in XQ],0)
    for c,r in(((-2.0,.75,-1.5),.62),((1.15,1.05,-1.6),.52),((-3.0,.55,1.4),.50),((.55,.45,1.6),.46)): k=L(L((x-c[0])*.62,y-c[1]),(z-c[2])*.35)-r+.16*ruido(q*np.float32([.5,2.6,.5]),2.2,2,5);d=np.where(b<.10,d,np.maximum(d,-k))
    return np.maximum(d,-p[:,1]-.16)
def bq4(p,d):
    y=p[:,1];n=ruido(p,1.1,3,8);return d-.15*sm(.62,-.1,y+.55*n)*(.62+.9*ruido(p,3.0,2,9).clip(-.5,.6))
def bq5(p,d):
    q,x,y,z,t,w,h,u=cas2(p);s=np.arctan2(np.clip(1-u,0,2)*h,np.abs(z)+.001);k=s*8.5;f=np.abs(k-np.round(k)-.0);i=np.floor(k+.5);m=sm(.62,-.1,p[:,1]+.55*ruido(p,1.1,3,8));j=np.abs(((x*.42+i*.37)%1)-.5)/.42;c=(d*0+1)*(1-m*.9)
    d=d+c*(.020*np.exp(-((.5-f)/8.5/.010)**2)+.014*np.exp(-(j/.010)**2)+.0045*ruido(q*np.float32([.10,1,1]),26,3,4)+.007*np.exp(-(ruido(q*np.float32([.10,1,1]),11,2,8)/.05)**2))
    return d+(1-c)*(.012*ruido(p,9,3,2)+.007*celda(p,14,3)[:,0])
def cbq(P,N,ao,cx,cv):
    y=P[:,1];n=ruido(P*np.float32([.4,2,2]),3,4,3);c=mez(tono('#66503c'),tono('#291d14'),np.clip(.42-.8*n+.5*cv,0,1));m=np.clip(sm(.30,.62,sm(.62,-.1,y+.55*ruido(P,1.1,3,8))+.30*sm(.5,.95,N[:,1])*sm(2.2,.9,y)+.20*ruido(P,5,3,5)),0,1);c=mez(c,tono('#c3cfcf')*(1+.2*ruido(P,9,2,6))[:,None],m)*(1+.4*sm(.4,.9,cx)*(1-m))[:,None]*(.30+.76*ao)[:,None];return sal(c,25,.85-.3*m)
bq=Pieza('fo_barco',Cuerpo([(-4.25,-.2,-2.5),(4.35,3.1,2.9)],.034,1900,[bq1,bq2,bq3,bq4,bq5],cbq,pliegue=46,suelo=0,suelto=.004),largo=1.4);bq.c[0].bajo=[0,1,2,3];bq.c[0].px=.40;bq.c[0].hondo=.07
# ---- nido: cuenco de sal que la Reina ha ido levantando por capas, radio 1,35. Los huevos van aparte y enteros
def nd1(p,d): x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);R=1.02+.08*np.sin(a*3+1)+.04*np.sin(a*7);h=(.56+.07*np.sin(a*5+2))*np.exp(-(np.abs(r-R)/.27)**4)+.10*sm(1.45,.8,r);return np.maximum((y-h)*.6,np.maximum(-y-.02,r-1.46))
nd2=lambda p,d:d-.035*sm(.0,.4,ruido(p,3.2,3,6))*sm(.02,.15,p[:,1])
def nd3(p,d): x,y,z=p.T;t=(y+.025*ruido(p,4,2,3))/.075;f=t-np.floor(t);return d+.016*sm(.55,1,f)*sm(.06,.14,y)+.004*ruido(p,24,3,2)
def cnd(P,N,ao,cx,cv): n=ruido(P,5,3,2);c=mez(tono('#c9d2d0'),tono('#6f8286'),np.clip(.25-.6*n+.7*cv,0,1))*(1+.35*sm(.4,.9,cx))[:,None]*(.32+.75*ao)[:,None];return sal(c,32,.5)
nd=Pieza('fo_nido',Cuerpo([(-1.55,-.03,-1.55),(1.55,.80,1.55)],.0175,760,[nd1,nd2,nd3],cnd,pliegue=70,suelo=0),largo=.6);nd.c[0].bajo=[0,1];nd.c[0].px=.62;nd.c[0].hondo=.05
# huevo de cangrejo: piel tirante, con venas y la cría a contraluz
def hu1_(p,d): x,y,z=p.T;return (L(L(x,z),y*.80*(1-.10*y))-1)*.9
hu2_=lambda p,d:d-.020*np.exp(-(ruido(p,2.6,3,4)/.045)**2)+.012*ruido(p,5,2,7)
def chu(P,N,ao,cx,cv): v=np.exp(-(ruido(P,2.6,3,4)/.05)**2);b=sm(.95,.35,L(L(P[:,0]-.25,P[:,1]+.15),P[:,2]-.55));c=mez(tono('#c9682c'),tono('#6a2212'),np.clip(.15+.75*b+.45*v-.4*ruido(P,2,2,3),0,1));return sal(c*(.55+.5*ao)[:,None],13,.24)
hv=Pieza('fo_huevo',Cuerpo([(-1.15,-1.42,-1.15),(1.15,1.42,1.15)],.05,150,[hu1_,hu2_],chu,pliegue=180,suelo=0,agr=2),largo=.6);hv.c[0].bajo=[0];hv.c[0].px=.10
PIEZAS+=[bq,nd,hv]
