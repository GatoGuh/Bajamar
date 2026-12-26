# Arquitectura de los pueblos a escala real. Paños de 2,4 × 2,4 con la cara en z=0 y x centrado; faldones de tejado de 2,4 de ancho × 3 de pendiente (y sube por la pendiente, z sale).
# Se montan en site/src/casas.js. Todo con el detalle horneado (horno.py)
from base import *
from marmol import perfil,cuad
from obra import paso_labra,fino
B3=lambda p,c,h:np.max(np.abs(p-np.float32(c))-np.float32(h),1)
def viga(p,a,b,w,z0=-.02,z1=.07,curva=0):
    """madero escuadrado en el plano del muro, de a hasta b; curva: cuánto se comba (las tornapuntas salían de ramas dobladas)"""
    a,b=np.float32(a),np.float32(b);ab=b-a;l=np.linalg.norm(ab);u=((p[:,0]-a[0])*ab[0]+(p[:,1]-a[1])*ab[1])/l;v=((p[:,1]-a[1])*ab[0]-(p[:,0]-a[0])*ab[1])/l-curva*np.sin(np.clip(u/l,0,1)*np.pi)-.012*np.sin(u*3.1+a[0]*7);return np.maximum(np.maximum(np.abs(v)-w/2,np.maximum(-u,u-l)),np.maximum(z0-p[:,2],p[:,2]-z1-.010*np.sin(u*2.3+a[1]*5)))
def veta(s): # fendas largas y azuela, en las dos direcciones del plano según hacia dónde corre el madero (aprox. por ruido estirado en ambas)
    return lambda p,d:d+.004*sm(.1,.5,ruido(p*np.float32([1,.12,1]),26,3,s))+.004*sm(.1,.5,ruido(p*np.float32([.12,1,1]),26,3,s+4))+.007*np.exp(-(ruido(p,3.2,3,s+7)/.03)**2)
ROB=lambda s,b='#5e4330',o='#22150d':madera(b,o,s=s,gris=.30,cl=1.7)
def cal(s,base='#c9b893',osc='#7d6a4c'):
    """revoco de cal: manchas de humedad que suben, churretes bajo las vigas y cañizo o ladrillo donde se cayó"""
    B,O=tono(base),tono(osc)
    def f(P,N,ao,cx,cv):
        n=ruido(P,1.5,4,s);n2=ruido(P*np.float32([1,.10,1]),7,3,s+2);y=P[:,1];c=mez(B[None],O[None],np.clip(.22-.5*n+.35*sm(.1,.5,n2)*sm(.6,2.3,y)+.65*sm(.55,.0,y+.25*n),0,1));c=mez(c,tono('#6d4c33')[None],sm(-.022,-.035,P[:,2])*.9);return sal(c*(1+.25*sm(.4,.8,cx))[:,None]*(.22+.86*ao**1.15)[:,None],29,.92)
    return f
def revoco(s,hueco=None,q=.44):
    def a(p,d): x,y,z=p.T;return np.maximum(np.maximum(np.abs(x)-1.2,np.abs(y-1.2)-1.2),np.maximum(z,-.16-z))
    def b(p,d):
        x,y,z=p.T;n=ruido(p*np.float32([1,1,.2]),1.25,3,s);h=sm(q,q+.02,n+.12*ruido(p,7,2,s+1));l=.014*np.abs(np.sin(y*52))+.006*np.sin(x*9+np.floor(y*16.5)*2);d=d+h*(.032+l);return d+.006*ruido(p,3,3,s+3)+.0022*ruido(p,18,2,s+5)+.006*np.exp(-(ruido(p,2.6,3,s+9)/.012)**2)
    return [a,b] if hueco is None else [lambda p,d:np.maximum(a(p,d),-hueco(p)),b]
def frente(m): k=(m.face_normals[:,2]<-.75);m.update_faces(~k);m.remove_unreferenced_vertices();return m
def casa(n,c,px=1.,hondo=.06,largo=.35):
    p=Pieza(n,c,largo=largo);k0=[len(q.pasos) for q in p.c]
    for q in p.c: q.px=px;q.hondo=hondo;q.quita=frente
    return p
C=lambda box,res,tri,pasos,color,bajo,**k:(lambda c:(setattr(c,'bajo',bajo),c)[1])(Cuerpo(box,res,tri,pasos,color,suelo=0,**k))
BX=[(-1.24,-.04,-.18),(1.24,2.44,.12)]
def maderos(L_): return lambda p,d:np.minimum.reduce([viga(p,*v) for v in L_])
MARCO=[((-1.12,0),(-1.12,2.4),.17,-.05,.075),((1.12,0),(1.12,2.4),.17,-.05,.075),((-1.2,.08),(1.2,.08),.17,-.05,.09),((-1.2,2.31),(1.2,2.31),.18,-.05,.095)]
# ---- entramado: paño con aspa curva; paño con montantes; ventana con postigos; puerta
ent1=casa('ca_ent1',[C(BX,.0125,60,revoco(3),cal(3),[0],pliegue=36),C(BX,.0125,230,[maderos(MARCO+[((0,.1),(0,2.3),.15,-.05,.065),((-1.06,.16),(-.06,1.55),.15,-.05,.055,.16),((1.06,.16),(.06,1.55),.15,-.05,.055,-.16),((-1.05,1.62),(1.05,1.62),.13,-.05,.06)]),veta(3)],ROB(3),[0],pliegue=34)])
ent2=casa('ca_ent2',[C(BX,.0125,60,revoco(8,q=.36),cal(8),[0],pliegue=36),C(BX,.0125,230,[maderos(MARCO+[((-.40,.1),(-.40,2.3),.13,-.05,.06),((.36,.1),(.36,2.3),.13,-.05,.06),((-1.1,1.18),(1.1,1.18),.15,-.05,.07),((-1.05,.15),(-.46,1.12),.13,-.05,.05,.05),((1.05,.15),(.42,1.12),.13,-.05,.05,-.05)]),veta(9)],ROB(9),[0],pliegue=34)])
HV=lambda p:np.maximum(np.maximum(np.abs(p[:,0])-.40,np.abs(p[:,1]-1.36)-.46),-9)
def postigos(p,d):
    x,y,z=p.T;d=None
    for s,g in((1,.05),(-1,-.03)):
        c=s*.735;t=np.maximum(np.maximum(np.abs(x-c)-.20,np.abs(y-1.36-g*(x-c)*1.5)-.50),np.maximum(.012-z,z-.055));t=t+.012*np.exp(-((((x-c)/.133+.5)%1-.5)*.133/.006)**2)
        for yy in(1.04,1.68): t=np.minimum(t,np.maximum(np.maximum(np.abs(x-c)-.18,np.abs(y-yy)-.045),np.maximum(.03-z,z-.078)))
        d=t if d is None else np.minimum(d,t)
    return d
VEN=[((-.47,.80),(-.47,1.94),.12,-.13,.085),((.47,.80),(.47,1.94),.12,-.13,.085),((-.58,.84),(.58,.84),.12,-.13,.13),((-.56,1.90),(.56,1.90),.14,-.13,.11),((0,.88),(0,1.86),.055,-.13,.02),((-.42,1.46),(.42,1.46),.05,-.13,.01)]
entv=casa('ca_entv',[C(BX,.0125,90,revoco(13,HV),cal(13),[0],pliegue=36),C([(-1.24,-.04,-.18),(1.24,2.44,.16)],.0115,520,[maderos(MARCO+VEN+[((-1.05,.15),(-.55,.78),.12,-.05,.05,.03),((1.05,.15),(.55,.78),.12,-.05,.05,-.03)]),postigos_:=lambda p,d:np.minimum(d,postigos(p,d)),veta(14)],ROB(14),[0,1],pliegue=36)],px=1.05,hondo=.05)
# vidrio emplomado en rombos, ,84 × ,96; sus tonos cambian de pieza a pieza
def c_vi(P,N,ao,cx,cv):
    x,y=P[:,0]/.115,P[:,1]/.165;a,b=x+y,x-y;pl=np.minimum(np.abs(a%1-.5),np.abs(b%1-.5));pl=sm(.40,.46,np.maximum(np.abs(a%1-.5),np.abs(b%1-.5)));r=(np.sin(np.floor(a)*12.9+np.floor(b)*78.2)*43758.5)%1;v=(.35+.65*r)*(.45+.75*np.exp(-((P[:,0]+.08)**2*5+(P[:,1]+.12)**2*4)));return sal((np.array([1,.62,.26])[None]*v[:,None])*(1-.96*pl)[:,None]+.004,13,.25+.5*pl)
vid=casa('ca_vidrio',[C([(-.45,-.51,-.05),(.45,.51,.05)],.01,8,[lambda p,d:B3(p,(0,0,0),(.42,.48,.018)),lambda p,d:d+.006*ruido(p,6,2,3)],c_vi,[0],pliegue=30)],px=1.3)
HP=lambda p:np.maximum(np.abs(p[:,0])-.55,p[:,1]-2.02)
def puerta_(p,d):
    x,y,z=p.T;t=np.maximum(np.maximum(np.abs(x)-.53,np.abs(y-1.02)-1.0),np.maximum(-.14-z,z+.035));j=((x/.177+.5)%1-.5)*.177;return t+.014*np.exp(-(j/.007)**2)+.004*np.sin(np.floor(x/.177+.5)*5)
def herr(p,d):
    x,y,z=p.T;d=None
    for yy in(.42,1.55): t=np.maximum(np.maximum(np.abs(y-yy)-.032*(1+.5*np.cos((x+.5)*9)),np.maximum(-.52-x,x-.30)),np.abs(z+.028)-.014);k=np.abs(((x+.5)/.16)%1-.5)*.16;t=np.minimum(t,np.maximum(L(L(k,y-yy),(z+.015)*1.3)-.020,np.maximum(-.52-x,x-.28)));d=t if d is None else np.minimum(d,t)
    return np.minimum(d,L(L(x-.38,y-1.0)-.055,z+.008)-.012)
entp=casa('ca_puerta',[C(BX,.0125,80,revoco(21,HP),cal(21),[0],pliegue=36),C([(-1.24,-.04,-.18),(1.24,2.44,.16)],.0115,330,[maderos([MARCO[0],MARCO[1],MARCO[3],((-.64,0),(-.64,2.14),.19,-.15,.10),((.64,0),(.64,2.14),.19,-.15,.10),((-.82,2.09),(.82,2.09),.22,-.15,.14),((-1.1,1.18),(-.7,1.18),.14,-.05,.06),((1.1,1.18),(.7,1.18),.14,-.05,.06),((-1.1,.08),(-.7,.08),.16,-.05,.08),((1.1,.08),(.7,.08),.16,-.05,.08)]),lambda p,d:np.minimum(d,puerta_(p,d)),veta(22)],ROB(22,'#553a28'),[0,1],pliegue=36),C([(-.58,.3,-.06),(.5,1.65,.03)],.007,90,[herr],hierro('#4c4642','#5a3420',3),[0],pliegue=50,suelto=0)],px=1.05,hondo=.05)
# hastial de 4,4 × 2,6
def tri(p,g=0): x,y=p[:,0],p[:,1];return np.maximum((np.abs(x)*2.6+y*2.2-5.72)/3.406+g,-y)
hast=casa('ca_hast',[C([(-2.25,-.04,-.18),(2.25,2.66,.1)],.017,46,[lambda p,d:np.maximum(tri(p),np.maximum(p[:,2],-.16-p[:,2])),lambda p,d:revoco(31,q=.40)[1](p,d)],cal(31),[0],pliegue=36),C([(-2.25,-.04,-.18),(2.25,2.68,.14)],.0145,240,[lambda p,d:np.maximum(np.minimum.reduce([maderos([((-2.2,.09),(2.2,.09),.19,-.05,.10),((0,.1),(0,2.6),.17,-.05,.075),((-1.25,.95),(1.25,.95),.15,-.05,.07),((-.75,.1),(-.75,1.75),.14,-.05,.06),((.75,.1),(.75,1.75),.14,-.05,.06),((-1.5,.12),(-.8,.9),.13,-.05,.05,.05),((1.5,.12),(.8,.9),.13,-.05,.05,-.05)])(p,d),np.maximum(np.abs(tri(p)+.08)-.08,np.abs(p[:,2]-.02)-.075)]),tri(p,-.004)),veta(33)],ROB(33),[0],pliegue=34)],px=.8)
# ---- piedra irregular en hiladas flojas, con esquinales labrados; ventana y portón de arco
def mamp(s,hueco=None,arco=None,esq=1,W=1.2,H=2.4):
    def a(p,d):
        x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x)-W,np.abs(y-H/2)-H/2),np.maximum(z-.05,-.20-z));return d if hueco is None else np.maximum(d,-hueco(p))
    def b(p,d):
        x,y,z=p.T;q=p+.06*np.stack([ruido(p,2,2,s),ruido(p,2,2,s+1),0*x],1);c=celda(q*np.float32([1/.40,1/.235,1/.5]),1,s);m=c[:,1]-c[:,0];h=.055*sm(.02,.22,m)*(.55+.6*c[:,2])-.02
        if esq:
            j=np.floor(y/.30);lg=np.where(j%2==0,.42,.26);e=np.abs(x)>W-lg;u=np.minimum(np.abs(np.abs(x)-(W-lg)),np.minimum(y%.30,.30-y%.30));h=np.where(e,.045*sm(.008,.03,u)+.005,h)
        if arco is not None: r=arco(p);k=(r>0)&(r<.24);an=np.arctan2(y-1.2,x);t=np.where(y>1.2,np.abs((an/np.pi*9)%1-.5)*np.pi/9*.9,np.abs((y/.28)%1-.5)*.28);h=np.where(k,.060*sm(.135,.115,t)*sm(0,.02,np.minimum(r,.24-r))+.010,h)
        return d-h*sm(-.10,0,z)+.006*ruido(p,9,3,s+3)+.003*ruido(p,26,2,s+5)
    return [a,b]
def c_ma(s,base='#8f8878',osc='#4d473e'):
    B,O=tono(base),tono(osc)
    def f(P,N,ao,cx,cv): x,y,z=P.T;q=P+.06*np.stack([ruido(P,2,2,s),ruido(P,2,2,s+1),0*x],1);c=celda(q*np.float32([1/.40,1/.235,1/.5]),1,s);t=c[:,2];k=mez(B[None],O[None],np.clip(.75*t-.4*ruido(P,3,3,s+2)+.4*sm(.5,0,y),0,1));k=mez(k,tono('#b7a98c')[None],sm(.10,.02,c[:,1]-c[:,0])*.5*(z<.06));return sal(k*(1+.45*sm(.4,.8,cx))[:,None]*(.24+.86*ao**1.1)[:,None],23,.92)
    return f
BM=[(-1.27,-.05,-.22),(1.27,2.46,.14)]
pie=casa('ca_piedra',[C(BM,.0135,190,[*mamp(41),],c_ma(41),[0,1],pliegue=40)],hondo=.05)
Rv=lambda p:np.where(p[:,1]>1.45,L(p[:,0],p[:,1]-1.45)-.34,np.maximum(np.abs(p[:,0])-.34,.72-p[:,1]))
Rp=lambda p:np.where(p[:,1]>1.2,L(p[:,0],p[:,1]-1.2)-.72,np.abs(p[:,0])-.72)
Rvv=lambda p:np.where(p[:,1]>1.45,L(p[:,0],p[:,1]-1.45)-.34,np.maximum(np.abs(p[:,0])-.34,np.abs(p[:,1]-1.09)-.37))
def mamv(s):
    a,b=mamp(s,Rv);return [a,b,lambda p,d:np.minimum(d,np.maximum(np.abs(Rv(p)-.07)-.072,np.abs(p[:,2])-.085+.0*p[:,0])),lambda p,d:np.minimum(d,np.minimum(np.maximum(np.abs(p[:,0])-.022,np.maximum(Rv(p)-.02,np.abs(p[:,2]+.06)-.022)),np.maximum(np.maximum(np.abs(np.abs(p[:,1]-1.25)-.18)-.02,Rv(p)-.02),np.abs(p[:,2]+.06)-.02))),fino(.004,14)]
piv=casa('ca_piedv',[C(BM,.0135,280,mamv(47),c_ma(47),[0,1,2],pliegue=40)],hondo=.05)
pip=casa('ca_piedp',[C(BM,.0135,250,mamp(53,Rp,Rp),c_ma(53),[0,1],pliegue=40),C([(-.76,-.04,-.2),(.76,1.96,-.02)],.0115,60,[lambda p,d:np.maximum(np.maximum(Rp(p)-.02,-p[:,1]),np.maximum(p[:,2]+.09,-.17-p[:,2]))+.014*np.exp(-((((p[:,0]/.18+.5)%1-.5)*.18)/.007)**2),veta(55)],ROB(55,'#5a3c28'),[0],pliegue=36),C([(-.76,.3,-.12),(.76,1.75,-.03)],.0085,110,[lambda p,d:np.maximum(np.minimum(herr(p-np.float32([.0,.12,-.06]),d),np.maximum(np.maximum(np.minimum(np.abs(p[:,1]-.54),np.abs(p[:,1]-1.67))-.034,np.abs(p[:,0])-.66),np.abs(p[:,2]+.088)-.014)),Rp(p)+.03)],hierro('#4c4642','#5a3420',5),[0],pliegue=50,suelto=0)],hondo=.05)
# ---- tablazón solapada con la pintura saltada; con ventana y contraventanas
def tabl(s,hueco=None):
    def a(p,d): x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x)-1.2,np.abs(y-1.2)-1.2),np.maximum(z-.02,-.14-z));return d if hueco is None else np.maximum(d,-hueco(p))
    def b(p,d): x,y,z=p.T;q=y+.010*np.sin(x*1.7+np.floor(y/.2)*3);j=np.floor(q/.2);f=q/.2-j;r=(np.sin(j*91.7+s)*43758.5)%1;w=np.abs(x-(r*2-1)*.8);return d-(.038*(1-f)-.012+.012*(r-.5))+.022*np.exp(-(w/.006)**2)+.0045*sm(.05,.45,ruido(p*np.float32([.08,1,1]),22,3,s))+.03*sm(.47,.50,ruido(p*np.float32([.5,1,1]),2.4,2,s+4))
    return [a,b]
def c_ta(s,pint,mad='#6f5c48'):
    A,M=tono(pint),tono(mad)
    def f(P,N,ao,cx,cv): x,y,z=P.T;n=ruido(P*np.float32([.35,1,1]),6,4,s+7)+.35*ruido(P,1.6,3,s+8);k=sm(.02,.10,n+.5*sm(.5,0,y)-.12+.35*sm(.6,.9,cx));v=ruido(P*np.float32([.1,1,1]),20,3,s);c=mez(A[None]*(.9+.3*ruido(P,2,3,s))[:,None],M[None]*(.75+.7*v)[:,None],k);return sal(np.clip(c,0,1)*(.22+.88*ao**1.15)[:,None],25,.75+.15*k)
    return f
CE=[((-1.13,0),(-1.13,2.4),.15,-.05,.085),((1.13,0),(1.13,2.4),.15,-.05,.085)]
tab=casa('ca_tablas',[C(BX,.0125,120,tabl(61),c_ta(61,'#7f9aa0'),[0,1],pliegue=34),C(BX,.0125,60,[maderos(CE),veta(62)],ROB(62,'#7d6a54','#352a20'),[0],pliegue=34)])
tav=casa('ca_tablasv',[C(BX,.0125,150,tabl(67,HV),c_ta(67,'#7f9aa0'),[0,1],pliegue=34),C([(-1.24,-.04,-.18),(1.24,2.44,.16)],.0115,330,[maderos(CE+VEN),postigos_,veta(68)],ROB(68,'#8a5a44','#3a2018'),[0,1],pliegue=36)],px=1.05,hondo=.05)
# ---- faldón de paja: una sola piel gruesa peinada hacia abajo, con el alero redondo y comido y los repasos de otros años. Nada de tablones
def pj1(p,d):
    x,y,z=p.T;h=.24+.05*sm(1.2,0,y)+.030*ruido(p*np.float32([1,.6,0]),1.3,2,3)
    for y0 in(.95,1.95): h=h+.030*sm(y0+.10,y0-.03,y+.05*np.sin(x*2.2+y0)+.06*ruido(p*np.float32([1,.2,0]),4,2,int(y0*9)))*sm(y0-1.0,y0-.2,y)
    al_=.02+.045*np.sin(x*2.1+1)+.05*ruido(p*np.float32([1,0,.3]),6,2,5);e=np.maximum(np.abs(x)-1.2,y-3.0);r=.14;q=np.maximum(z-h,al_-y);k=np.clip(r-np.abs((z-h)-(al_-y)),0,None)/r;return np.maximum(np.maximum(q+k*k*r*.25*1.6,-z-.02),e)
def pj2(p,d): x,y,z=p.T;f=ruido(p*np.float32([1,.05,.6]),44,3,4);g_=ruido(p*np.float32([1,.10,.5]),14,3,6);return d+.016*sm(-.1,.55,f)+.018*sm(0,.5,g_)+.010*ruido(p,5,3,8)+(y<.30)*.012*celda(p*np.float32([1,.4,1]),44,3)[:,0]
def c_pj(P,N,ao,cx,cv): x,y,z=P.T;f=ruido(P*np.float32([1,.05,.6]),44,3,4);n=ruido(P,1.6,4,9);c=mez(tono('#9a8358')[None],tono('#4a3a22')[None],np.clip(.38+.75*f-.35*n+.5*cv,0,1));c=mez(c,tono('#6e6c58')[None],.55*sm(-.1,.4,ruido(P,1.1,3,12)));c=mez(c,tono('#4c5230')[None],.75*sm(.22,.42,ruido(P,2.2,4,15)+.12*sm(1.2,0,y)));return sal(c*(1+.5*sm(.45,.85,cx))[:,None]*(.18+.9*ao**1.1)[:,None],30,.97)
def fal(m): k=(m.face_normals[:,2]<-.75);m.update_faces(~k);m.remove_unreferenced_vertices();return m
paja=casa('ca_paja',[C([(-1.24,-.14,-.05),(1.24,3.04,.42)],.015,230,[pj1,pj2],c_pj,[0],pliegue=55)],px=.95,hondo=.05)
# caballete de paja con su costura de varas de avellano, 2,4 de largo; se apoya en la cumbre (y=0) con caída de 50 grados
S5,C5=.766,.643
def cb1(p,d): x,y,z=p.T;a=np.abs(z);n=y*C5+a*S5;t=a*C5-y*S5;b=.62+.07*np.abs(np.sin(x*5.236/2))*1.5;h=.10+.0*x;q=np.maximum(np.maximum(n-h,-.12-n),t-b);return np.maximum(une(q,cono(p,(-1.3,.03,0),(1.3,.03,0),.11,.11),.08),np.abs(x)-1.2)
def cb2(p,d):
    x,y,z=p.T;a=np.abs(z);n=y*C5+a*S5;t=a*C5-y*S5;f=ruido(np.stack([x,t*.05,n*.5],1).astype(np.float32),44,3,4);d=d+.012*sm(-.1,.5,f);u=np.minimum(np.abs(t-.16),np.abs(t-.50));k=np.abs((x/.4+t/.34+.5)%1-.5)*.26;k2=np.abs((x/.4-t/.34+.5)%1-.5)*.26;v=np.where((t>.16)&(t<.50),np.minimum(k,k2),9);return np.minimum(d,L(np.minimum(u,v),n-.108)-.014)
def c_cb(P,N,ao,cx,cv): x,y,z=P.T;a=np.abs(z);t=a*C5-y*S5;n=y*C5+a*S5;u=np.minimum(np.abs(t-.16),np.abs(t-.50));k=np.minimum(np.abs((x/.4+t/.34+.5)%1-.5),np.abs((x/.4-t/.34+.5)%1-.5))*.26;v=np.minimum(u,np.where((t>.16)&(t<.5),k,9));f=ruido(np.stack([x,t*.05,n*.5],1).astype(np.float32),44,3,4);c=mez(tono('#a08a5e')[None],tono('#4e3e26')[None],np.clip(.35+.7*f+.4*cv,0,1));c=mez(c,tono('#3a2a1a')[None],sm(.018,.010,v)*.8);return sal(c*(.2+.9*ao)[:,None],30,.96)
pajac=casa('ca_pajac',[C([(-1.24,-.62,-.66),(1.24,.2,.66)],.013,150,[cb1,cb2],c_cb,[0],pliegue=50)],px=.9)
for q in pajac.c: q.quita=None
# ---- faldón de teja de madera o pizarra: cada pieza con su grueso, su alabeo y su hueco
def tj(p):
    x,y,z=p.T;j=np.floor(y/.29);f=y/.29-j;o=.5*(j%2)+.13*np.sin(j*5.1);w=.27;i=np.floor(x/w+o);u=(x/w+o-i-.5)*w;r=(np.sin(i*12.9+j*78.2)*43758.5)%1;r2=(np.sin(i*39.3+j*11.1)*24634.6)%1;return j,f,u,r,r2,w
def tj1(p,d):
    x,y,z=p.T;e=np.maximum(np.abs(x)-1.2,y-3.0);h=.085+.040*(1-(y/.29)%1);return np.maximum(np.maximum((z-h)*.9,-z-.02),np.maximum(e,-.02-y+.02*np.sin(x*9)))
def tj2(p,d):
    x,y,z=p.T;j,f,u,r,r2,w=tj(p);falta=(r<.035)|((j<1)&(r<.16));h=.085+.050*(1-f)+.030*(r2-.5)+.09*u*(r-.5)+np.where(r>.93,.030*(1-f),0);ju=np.exp(-((w/2-np.abs(u))/.0075)**2);b=sm(.05+.05*r2,.0,f);h=np.where(falta,.060,h)-.040*ju-.030*b*(r2>.35)*sm(.02,.10,np.abs(u)*r*1.6);return np.maximum(np.maximum((z-h)*.8,-z-.02),np.maximum(np.abs(x)-1.2,np.maximum(y-3.0,-.02-y)))+.0035*sm(.05,.5,ruido(p*np.float32([1,.1,1]),30,3,4))
def c_tj(P,N,ao,cx,cv): x,y,z=P.T;j,f,u,r,r2,w=tj(P);t=.45+.75*r;c=mez(tono('#6a5545')[None],tono('#41362f')[None],np.clip(r2+.3*ruido(P*np.float32([1,.1,1]),24,3,3),0,1))*t[:,None];c=mez(c,tono('#8a8478')[None]*.8,.5*(r>.72));c=mez(c,tono('#565b34')[None],.8*sm(.16,.40,ruido(P,2.0,4,7)+.18*(1-f)-.05));return sal(c*(1+.6*sm(.45,.85,cx))[:,None]*(.15+.95*ao**1.1)[:,None],25,.88)
teja=casa('ca_teja',[C([(-1.24,-.06,-.04),(1.24,3.04,.22)],.0125,250,[tj1,tj2],c_tj,[0],pliegue=30)],px=.95,hondo=.05)
# cumbrera: tejas curvas a horcajadas, 2,4 de largo
def cu1(p,d): x,y,z=p.T;u=(x/.40)%1;R=.150+.020*(1-u);return np.maximum(np.maximum(L(y+.07,z)-R,-.16-y),np.abs(x)-1.2)
cumb=casa('ca_cumb',[C([(-1.24,-.18,-.2),(1.24,.14,.2)],.0125,110,[cu1,lambda p,d:d+.02*np.exp(-(((p[:,0]/.40)%1)/.03)**2)+.006*ruido(p,7,3,4)],c_tj,[0],pliegue=46)],px=.8)
for q in cumb.c: q.quita=None
# ---- chimenea de 3 m: 1 cañón que se estrecha con su hombro, 2 mampuesto, 3 repisa y dos caperuzas
def ch1(p,d): x,y,z=p.T;r=perfil(y,[0,1.1,1.35,2.55,2.57,2.62,2.72,2.74,2.80],[.50,.48,.36,.33,.33,.42,.42,.36,.35]);return np.maximum(np.maximum(np.abs(x)-r,np.abs(z)-r*.82)*.9,np.maximum(-y,y-2.8))
def ch2(p,d): x,y,z=p.T;c=celda(p*np.float32([1/.30,1/.19,1/.30]),1,71);return d-(.040*sm(.02,.2,c[:,1]-c[:,0])*(.5+.6*c[:,2])-.014)*((y<2.56)&1)+.004*ruido(p,16,3,5)
def ch3(p,d):
    x,y,z=p.T
    for s in(1,-1): d=np.minimum(d,np.maximum(np.abs(L(x-s*.16,z)-.10+.02*(y-2.8))-.018,np.abs(y-2.95)-.17))
    return d
chi=casa('ca_chim',[C([(-.56,-.04,-.48),(.56,3.16,.48)],.013,330,[ch1,ch3,ch2],c_ma(71,'#8a7f70','#40382f'),[0,1],pliegue=40)],px=.75)
for q in chi.c: q.quita=None
# ---- rueda de carro, 1,3 m: pinas, radios torneados y maza; el aro de hierro aparte. Eje en z
def ru1(p,d):
    x,y,z=p.T;r=L(x,y);a=np.arctan2(y,x);d=np.maximum(np.abs(r-.565)-.055,np.abs(z)-.042);d=np.minimum(d,np.maximum(r-perfil(np.abs(z),[0,.06,.10,.17],[.115,.115,.085,.075]),np.abs(z)-.17));k=(a/6.2832*10)%1-.5;u=k/10*6.2832*r;return np.minimum(d,np.maximum(L(u,(z-.0)*.8)-.030+.008*np.cos(r*14),np.maximum(r-.55,.08-r)))
rue=casa('ca_rueda',[C([(-.65,-.65,-.19),(.65,.65,.19)],.0085,520,[ru1,lambda p,d:d+.012*np.exp(-((((np.arctan2(p[:,1],p[:,0])/6.2832*5)%1)-.5)*.7/.006)**2)*(L(p[:,0],p[:,1])>.5),fino(.004,22)],ROB(73,'#6e5238'),[0],pliegue=42),C([(-.67,-.67,-.07),(.67,.67,.07)],.0085,130,[lambda p,d:np.minimum(np.maximum(np.abs(L(p[:,0],p[:,1])-.632)-.013,np.abs(p[:,2])-.046),np.maximum(np.abs(L(p[:,0],p[:,1])-.112)-.012,np.abs(np.abs(p[:,2])-.075)-.016))],hierro('#5a504a','#6a3a20',4),[0],pliegue=50,suelto=0)],largo=.2)
for q in rue.c: q.quita=None
# ---- barca de pesca de 4,2 m, a tingladillo
def ba(p):
    x,y,z=p.T;t=np.clip(x/2.1,-1,1);b=.74*np.sqrt(np.clip(1-np.abs(t)**(2.6),0,1))+.02;fo=.12+.42*np.abs(t)**4;bo=.66+.26*np.abs(t)**2.2+.10*np.clip(t,0,1)**3;v=np.clip((y-fo)/(bo-fo),0,1);return t,b*(.28+.72*v**.55),fo,bo,v
def ba1(p,d): x,y,z=p.T;t,w,fo,bo,v=ba(p);o=np.maximum(np.maximum((np.abs(z)-w)*.75,(fo-y)*.8),np.maximum(y-bo,np.abs(x)-2.1));i=np.maximum(np.maximum((np.abs(z)-w+.075)*.75,(fo+.09-y)*.8),np.abs(x)-1.98);d=np.maximum(o,-i);return d
def ba2(p,d):
    x,y,z=p.T;t,w,fo,bo,v=ba(p);d=np.minimum(d,np.maximum(np.maximum(np.abs(np.abs(z)-w+.02)-.055,np.abs(y-bo+.02)-.040),np.abs(x)-2.08))
    for X in(-1.05,-.05,.95): d=np.minimum(d,np.maximum(np.maximum(np.abs(x-X)-.13,np.abs(y-.52)-.022),np.abs(z)-w+.03))
    d=np.minimum(d,np.maximum(np.maximum(np.abs(z)-.035,np.abs(y-fo+.02)-.07),np.abs(x)-2.06));return np.minimum(d,tubo(p,[(1.95,.42,0),(2.10,.85,0),(2.14,1.16,0)],[.06,.055,.05]))
def ba3(p,d): x,y,z=p.T;t,w,fo,bo,v=ba(p);f=(v*5.0)%1;k=(np.abs(z)>w-.12);cu=np.abs(((x/.42)+.5)%1-.5)*.42;return d+.022*f*k-.012*k*sm(.03,.018,cu)*(np.abs(z)<w-.03)+.004*sm(.05,.5,ruido(p*np.float32([.1,1,1]),22,3,5))
def c_bar(P,N,ao,cx,cv): x,y,z=P.T;t,w,fo,bo,v=ba(P);fu=np.abs(z)>w-.028;n=ruido(P*np.float32([.35,1,1]),6,4,3)+.3*ruido(P,1.5,3,6);k=sm(.02,.12,n+.45*sm(.35,.05,v)-.10);A=np.where((v>.80)[:,None],tono('#c9bd9c')[None],tono('#4d7f86')[None]);c=np.where(fu[:,None],mez(A,tono('#6b5845')[None],k),tono('#7a644c')[None]*(.8+.6*ruido(P*np.float32([.1,1,1]),20,3,4))[:,None]);return sal(np.clip(c,0,1)*(.2+.9*ao)[:,None],25,.8)
bar=casa('ca_barca',[C([(-2.16,-.02,-.86),(2.22,1.22,.86)],.0165,900,[ba1,ba2,ba3],c_bar,[0,1],pliegue=44)],px=.8,hondo=.05)
for q in bar.c: q.quita=None
# ---- tapia de piedra en seco, 2,6 × 1,05: hiladas flojas, albardilla de canto y algún derrumbe
def tp0(p): x=p[:,0];return .88+.05*np.sin(x*1.3+.6)+.025*np.sin(x*3.7+2)-.17*np.exp(-((x-.62)/.34)**2)
def tp1(p,d): x,y,z=p.T;h=tp0(p);return np.maximum(np.maximum(np.abs(x)-1.30,(np.abs(z)-.30+.085*y)*.95),np.maximum(-y,(y-h)*.85))
def tp2(p,d):
    x,y,z=p.T;q=p+.05*np.stack([ruido(p,2,2,81),ruido(p,2,2,82),0*x],1);c=celda(q*np.float32([1/.34,1/.17,1/.36]),1,83);h=.065*sm(.02,.24,c[:,1]-c[:,0])*(.45+.75*c[:,2])-.028;H_=tp0(p);i=np.floor(x/.20);r=(np.sin(i*12.9)*43758.5)%1;e=np.maximum(np.maximum(np.abs(x-(i+.5)*.20)-.088,np.abs(z)-.21-.05*r),np.abs(y-H_-.045-.05*r)-.115);d=np.minimum(d-h,np.where((r>.16)&(np.abs(x)<1.28),e,9)-.012);return d+.006*ruido(p,11,3,84)
tap=casa('ca_tapia',[C([(-1.36,-.04,-.42),(1.36,1.28,.42)],.0125,420,[tp1,tp2],piedra('#a39a88','#5a5347','#5a5c38',mu=.5,s=5,cl=1.6),[0,1],pliegue=40)],px=1.)
for q in tap.c: q.quita=None
# ---- cajón de tablas con bastidor y aspa (,64 de lado, base en y=0) y caja de pescado abierta (,94 × ,25 × ,62)
def cajon(p,d):
    x,y,z=p.T;q=np.stack([x,y-.32,z],1);a=np.abs(q);e=B3(q,(0,0,0),(.285,.285,.285))
    for i in range(3):
        o=[k for k in range(3) if k!=i];u=q[:,o[0]];j=np.abs(((u/.145+.5)%1)-.5)*.145;e=e+.012*np.exp(-((.0725-j)/.006)**2)*(a[:,i]>.24)
    r=[]
    for i in range(3): # aristas: listones que sobresalen
        o=[k for k in range(3) if k!=i];b=.036+.004*np.sin(i*3+q[:,i]*9);r.append(np.maximum(np.maximum(np.abs(a[:,o[0]]-.278)-b,np.abs(a[:,o[1]]-.278)-b),a[:,i]-.312))
    for i,k in((2,0),(0,2)): r.append(np.maximum(np.maximum(np.abs(q[:,k]*np.sign(q[:,i])-q[:,1])*.707-.040,a[:,i]-.303),np.maximum(a[:,k],a[:,1])-.27)) # aspa en las cuatro caras
    return np.minimum(e,np.minimum.reduce(r))
caj=casa('ca_caja',[C([(-.36,-.03,-.36),(.36,.67,.36)],.0075,150,[cajon,veta(71)],ROB(71,'#8a6c4c','#33241a'),[0],pliegue=36)],px=1.2)
def bandeja(p,d):
    x,y,z=p.T;t=lambda c,b:B3(p,c,b)-.004;L_=[t((0,.025,0),(.45,.02,.29))]
    for s in(1,-1): L_+=[t((0,.075,s*.29),(.46,.045,.014)),t((0,.185,s*.293),(.455,.045,.014)),t((s*.455,.13,0),(.014,.105,.29)),t((s*.42,.13,.268),(.024,.12,.024)),t((s*.42,.13,-.268),(.024,.12,.024))]
    return np.minimum.reduce(L_)
bnd=casa('ca_bandeja',[C([(-.52,-.03,-.35),(.52,.29,.35)],.007,150,[bandeja,veta(73)],ROB(73,'#8c7a60','#3a3026'),[0],pliegue=36)],px=1.2)
for z_ in(caj,bnd):
    for q in z_.c: q.quita=None
PIEZAS=[caj,bnd,tap,ent1,ent2,entv,vid,entp,hast,pie,piv,pip,tab,tav,paja,pajac,teja,cumb,chi,rue,bar]
