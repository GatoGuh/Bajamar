# Escalinata Rota y Jardín Alto: tramos de escalera de mármol, muro con hornacina, columna y tambores acanalados, capitel, peldaño suelto; y el relicario con lo que guarda (espada y aureola)
from base import *
from obra import paso_labra
from marmol import perfil,cuad
from reloj import oro
B3=lambda p,c,h:np.max(np.abs(p-np.float32(c))-np.float32(h),1)
hor=lambda y,Y,w:sum(np.exp(-((y-a)/w)**2) for a in Y)
MAR=lambda s=1,A='#d9cfc0',B='#8f8272',mu=.42:piedra(A,B,'#7f9152',mu=mu,s=s,cl=1.3)
des=lambda k=1,s=3:lambda p,d:d+k*(.004*ruido(p,11,3,s)+.008*sm(.25,.6,ruido(p,5,2,s+2)))
veta=lambda s=1:lambda p,d:d+.006*np.exp(-(ruido(p,1.5,4,s)/.016)**2)
# ---- tramo de siete peldaños, 2,7 × 1,75 × 2,7: 1 cuerpo escalonado, 2 bocel de cada peldaño y zancas con su voluta, 3 juntas, 4 el rellano arrancado
N_=7;HU,CH=.25,.36
def tr1(p,d):
    x,y,z=p.T;i=np.clip(np.floor((1.30-z)/CH),0,N_-1);t=np.minimum.reduce([np.maximum.reduce([y-(k+1)*HU,z-(1.30-k*CH),-(z+1.30)]) for k in range(N_)]);d=np.maximum(np.maximum(t,-y),np.abs(x)-1.12)
    ya=.34+np.clip((1.30-z)/2.52,0,1)*1.75;za=np.maximum(np.maximum(np.abs(np.abs(x)-1.23)-.13,(y-ya)*.80),np.maximum(np.maximum(-y,z-1.36),-(z+1.30)));return np.minimum(d,za)
def tr2(p,d):
    x,y,z=p.T
    for k in range(N_): d=np.minimum(d,np.maximum(L(y-(k+1)*HU+.032,z-(1.30-k*CH)-.012)-.034,np.abs(x)-1.12))
    ya=.34+np.clip((1.30-z)/2.52,0,1)*1.75;m=np.maximum(np.maximum(np.abs(np.abs(x)-1.23)-.175,np.abs((y-ya)*.80+.03)-.045),np.maximum(z-1.40,-(z+1.30)));d=np.minimum(d,m);q=np.stack([np.abs(x),y,z],1);r=L(y-.32,z-1.36);a=np.arctan2(y-.32,z-1.36);v=np.maximum(np.minimum(np.abs(r-.055-.030*((a+np.pi)/6.283))-.022,r-.045),np.abs(np.abs(x)-1.23)-.155);d=np.minimum(d,np.maximum(np.maximum(r-.20,np.abs(np.abs(x)-1.23)-.135),-y));return np.minimum(d,np.where(r<.2,v,9))
def tr3(p,d): x,y,z=p.T;j=np.floor(y/HU);u=((x+.42*(j%2))/.84)%1;u=np.minimum(u,1-u)*.84;return d+.012*np.exp(-(u/.010)**2)*(np.abs(x)<1.09)
def tr4(p,d): r=ruido(p,2.4,4,6)*.16+ruido(p,8,3,7)*.05;x,y,z=p.T;d=np.maximum(d,np.minimum(-(z+.78+.35*x+r),y-.35+.0*x));d=np.maximum(d,np.minimum(-(z+.30-.9*(x-.6)+r),np.minimum(y-.75,x-.35)));return rompe(p-np.float32([0,.9,0]),d,[((1,.6,1.1),1.98),((-1,1.1,.1),1.42)],6,.04,7)
tra=Pieza('es_tramo',Cuerpo([(-1.46,-.02,-1.36),(1.46,2.20,1.58)],.0175,520,[tr1,tr2,tr3,tr4,des(1.2),veta(4),paso_labra(3,.8,.8)],MAR(3),pliegue=34),largo=.9);tra.c[0].bajo=[0,3];tra.c[0].px=.72;tra.c[0].hondo=.09
# ---- pedazo de escalera arrancado: cuatro peldaños con la zanca de un lado, para tumbarlo en cualquier postura. Centrado en el origen
def ro1(p,d): q=p+np.float32([0,.62,.12]);x,y,z=q.T;t=np.minimum.reduce([np.maximum.reduce([y-(k+1)*HU,z-(.80-k*CH),-(z+.70+.0*k)]) for k in range(4)]);b=(.80-z)*HU/CH-.42-y;d=np.maximum(np.maximum(t,b*.8),np.abs(x)-.85);ya=.30+np.clip((.80-z)/1.5,0,1)*1.04;return np.minimum(d,np.maximum(np.maximum(np.abs(x+.92)-.12,(y-ya)*.8),np.maximum(np.maximum(b*.8-.05,z-.86),-(z+.70))))
def ro2(p,d):
    q=p+np.float32([0,.62,.12]);x,y,z=q.T
    for k in range(4): d=np.minimum(d,np.maximum(L(y-(k+1)*HU+.032,z-(.80-k*CH)-.012)-.034,np.abs(x)-.84))
    return d
def ro3(p,d): return rompe(p,d,[((1,.2,.3),.76),((.8,-1,-.6),.74),((-.3,.8,-1.),.92),((.2,-1,.9),.66),((1,1,-.2),.98)],9,.09,4)
rot=Pieza('es_roto',Cuerpo([(-1.12,-.86,-1.0),(1.02,.72,.92)],.0135,330,[ro1,ro2,ro3,des(1.2),veta(6),paso_labra(7,1.,.9)],MAR(7,mu=.25),pliegue=34,suelo=0),largo=.6);rot.c[0].bajo=[0,2];rot.c[0].px=.8;rot.c[0].hondo=.08
# ---- muro de contención, 2,9 × 2,9: almohadillado, hornacina con concha y balaustrada a medio caer
def mu1(p,d): x,y,z=p.T;o=perfil(y,[0,.34,.40,.46,2.02,2.08,2.16,2.22,2.32],[.11,.11,.04,0,0,.05,.11,.13,.13]);d=np.maximum(np.maximum(np.abs(x)-1.44,np.abs(z)-.30-o),np.maximum(-y,y-2.32));n=np.maximum(np.maximum(np.abs(x)-.46,.56-y),np.where(y>1.32,L(x,y-1.32)-.46,-9));n=np.maximum(n,L(x,z-.42)-.50);return np.maximum(d,-n)
def mu2(p,d):
    x,y,z=p.T;j=np.floor((y-.46)/.39);u=((x+.36*(j%2))/.72)%1;u=np.minimum(u,1-u)*.72;h=((y-.46)/.39)%1;h=np.minimum(h,1-h)*.39;f=(y>.46)&(y<2.02);fr=np.where(y>1.32,L(x,y-1.32),np.abs(x));d=d+np.where(f&(fr>.60),.030*np.exp(-(np.minimum(u,h)/.020)**2),0);d=np.minimum(d,np.maximum(np.maximum(np.abs(fr-.53)-.065,np.abs(z-.30)-.045),np.maximum(.50-y,y-2.0)))
    a=np.arctan2(y-1.30,x);k=np.abs(((a/np.pi*9)%1)-.5);d=d+.045*np.clip(k*2,0,1)**2*((L(x,y-1.30)<.44)&(y>1.30)&(z<.28));kl=np.maximum(np.maximum(np.abs(x)-.085-.04*(y-1.8),np.abs(y-1.90)-.16),np.abs(z-.33)-.09);return np.minimum(d,kl)
def mu3(p,d):
    x,y,z=p.T
    for i,X in enumerate((-1.22,-.86,-.50,-.14)):
        r=L(x-X,z);h=[.62,.62,.62,.30][i];R=perfil(y-2.32,[0,.06,.08,.14,.26,.40,.50,.56,.62],[.09,.09,.055,.05,.095,.055,.045,.08,.08]);d=np.minimum(d,np.maximum((r-R)*.7,np.maximum(2.30-y,y-2.32-h)))
    d=np.minimum(d,np.maximum(np.maximum(np.abs(x+.90)-.54,np.abs(z)-.16),np.abs(y-3.0)-.07));return np.minimum(d,np.maximum(np.maximum(np.abs(x-1.22)-.20,np.abs(z)-.20),np.maximum(2.30-y,y-2.78)))
def mu4(p,d): return rompe(p-np.float32([0,1.5,0]),d,[((1,1.2,.5),1.78),((-1,.1,1.),1.20)],7,.05,6)
mur=Pieza('es_muro',Cuerpo([(-1.52,-.02,-.50),(1.52,3.14,.50)],.0165,760,[mu1,mu2,mu3,mu4,des(1.2),veta(8),paso_labra(9,.8,.8)],MAR(9),pliegue=36),largo=.6);mur.c[0].bajo=[0,2,3];mur.c[0].px=.68;mur.c[0].hondo=.07
# ---- columna acanalada rota, 3,1; tambor caído (eje en z) y capitel de acanto
def acan(x,z,R,n=20): a=np.arctan2(z,x);r=L(x,z);k=((a/(2*np.pi)*n)%1-.5)*2*np.pi/n*R;return r-R+.030*np.clip(1-(k/(.42*2*np.pi/n*R))**2,0,1)**.5
def co1(p,d): x,y,z=p.T;b=np.maximum(cuad(x,z,1.95)-perfil(y,[0,.16,.17],[.52,.52,.0]),np.maximum(-y,y-.17));t=np.maximum(L(x,z)-perfil(y,[.16,.19,.24,.29,.31,.35,.40,.44,.47],[.47,.50,.51,.49,.43,.42,.455,.45,.40]),np.maximum(.15-y,y-.47));f=np.maximum(L(x,z)-.385+.012*y,np.maximum(.44-y,y-3.1));return np.minimum(np.minimum(b,t),f)
def co2(p,d): x,y,z=p.T;return np.where((y>.55),np.maximum(acan(x,z,.385-.012*y)*.8,np.maximum(.44-y,y-3.1)),d)+.014*hor(y,[1.30,2.16],.010)
def co3(p,d): n=ruido(p,2.6,4,5)*.24;x,y,z=p.T;return rompe(p-np.float32([0,1.5,0]),np.maximum(d,(y-2.62-.75*x+n)*.75),[((1,.2,.6),.44),((-1,-.6,.9),.86)],5,.03,7)
col=Pieza('es_columna',Cuerpo([(-.56,-.02,-.56),(.56,3.14,.56)],.0135,330,[co1,co2,co3,des(),veta(5)],MAR(5),pliegue=38),largo=.5);col.c[0].bajo=[0,2];col.c[0].px=.85
def ta1(p,d): x,y,z=p.T;return np.maximum(L(x,y)-.385,np.abs(z)-.44)
def ta2(p,d): x,y,z=p.T;d=np.maximum(acan(x,y,.385)*.8,np.abs(z)-.44);return np.maximum(d,-np.maximum(np.maximum(np.abs(x),np.abs(y))-.05,.38-np.abs(z)))
tam=Pieza('es_tambor',Cuerpo([(-.42,-.42,-.48),(.42,.42,.48)],.0105,120,[ta1,ta2,lambda p,d:rompe(p,d,[((1,.8,1.1),.52),((-1,.6,-.8),.50)],3,.04,7),des()],MAR(11),pliegue=38,suelo=0),largo=.4);tam.c[0].bajo=[0,2]
def cp1(p,d): x,y,z=p.T;r=L(x,z);v=np.maximum(r-perfil(y,[0,.05,.08,.40,.58,.60],[.41,.41,.36,.40,.54,.54]),np.maximum(-y,y-.60));ab=np.maximum(np.maximum(np.abs(x),np.abs(z))-.56+.10*(1-np.abs(np.abs(x)-np.abs(z))/.56),np.abs(y-.68)-.08);return np.minimum(v,ab)
def cp2(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);r=L(x,z)
    for h0,h1,n,o in((.07,.32,8,0),(.20,.50,8,.5)): k=(((a/(2*np.pi)*n+o)%1)-.5)*2*np.pi/n*.42;t=np.clip((y-h0)/(h1-h0),0,1);w=.135*np.sin(np.pi*(.22+.70*t))**.7*(1+.12*np.sin(t*24));R=.385+.10*t+.10*np.clip(t-.7,0,1)*3;f=np.maximum(np.abs(k)-w,np.abs(r-R)-.026+.02*np.abs(k)/.13);f=np.maximum(f,np.maximum(h0-y,y-h1-.02))*.8;d=une(d,f+.012*np.exp(-(k/.012)**2),.012)
    X,Z=np.abs(x),np.abs(z);u=(X+Z)/1.414;v=(X-Z)/1.414;q=L(u-.60,y-.52);s=np.arctan2(y-.52,u-.60);vo=np.maximum(np.minimum(np.abs(q-.035-.055*((s+np.pi)/6.283))-.020,q-.03),np.abs(v)-.075);return np.minimum(d,np.where(q<.14,vo,9))
cap=Pieza('es_capitel',Cuerpo([(-.76,-.02,-.76),(.76,.80,.76)],.0110,420,[cp1,cp2,lambda p,d:rompe(p-np.float32([0,.4,0]),d,[((1,.9,.9),.92)],8,.03,8),des()],MAR(13,mu=.3),pliegue=46,suelo=0),largo=.35);cap.c[0].bajo=[0,1];cap.c[0].px=.9
# ---- peldaño suelto: lo que tira el coloso y lo que hay por el suelo
def pe1(p,d): x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x)-.62,np.abs(y)-.115),np.abs(z)-.22);return np.minimum(d,np.maximum(L(y-.082,z-.225)-.034,np.abs(x)-.62))
pel=Pieza('es_peldano',Cuerpo([(-.68,-.14,-.26),(.68,.14,.29)],.0085,70,[pe1,lambda p,d:rompe(p,d,[((1,.5,.4),.70),((1,-.6,-1),.69),((-1,1,.8),.72)],4,.03,8),des(),paso_labra(5,1.4,.8)],MAR(15,mu=.12),pliegue=34,suelo=0),largo=.25,kit=2);pel.c[0].bajo=[0,1]
# ================= Jardín Alto
# ---- relicario: arca gótica de oro sobre cuatro patas de león, con dos ventanales de vidrio y tejadillo crestado. 1,5 × 1,9 × ,8
def re1(p,d):
    x,y,z=p.T;X,Z=np.abs(x),np.abs(z);o=perfil(y,[.22,.30,.32,.38,1.22,1.27,1.34],[.07,.07,.03,0,0,.05,.06]);d=np.maximum(np.maximum(X-.66-o,Z-.30-o),np.maximum(.22-y,y-1.34));w=np.maximum(np.maximum(np.abs(X-.30)-.215,.46-y),np.where(y>.92,L(np.maximum(np.abs(X-.30)+.10,0),y-.92)-.315,-9));d=np.maximum(d,-np.maximum(w,.235-Z));te=np.maximum(np.maximum((y-1.32)*.62+(Z)*.78-.30,X-.72),1.30-y);d=np.minimum(d,te)
    for sx in(1,): q=np.stack([X,y,Z],1);d=np.minimum(d,une(elip(q,(.60,.07,.27),(.10,.07,.13)),cono(q,(.60,.08,.25),(.60,.26,.23),.055,.085),.05))
    return d
def re2(p,d):
    x,y,z=p.T;X,Z=np.abs(x),np.abs(z);q=np.stack([X,y,Z],1)
    for u in(.0,.62):
        d=une(d,np.maximum(L(X-u,Z-.335)-.040-.014*hor(y,[.42,.80,1.20],.022),np.maximum(.34-y,y-1.40)),.008);d=np.minimum(d,cono(q,(u,1.38,.335),(u,1.72,.335),.045,.004));d=np.minimum(d,elip(q,(u,1.50,.335),(.040,.018,.040)))
    r=np.where(y>.92,L(np.maximum(np.abs(X-.30)+.10,0),y-.92)-.315,np.abs(X-.30)-.215);d=np.minimum(d,np.maximum(np.maximum(np.abs(r-.012)-.016,np.abs(Z-.31)-.030),.44-y));u=((x/.18+.5)%1-.5)*.18;h=y-1.80;f=np.minimum(np.maximum(np.abs(u)-.010,np.abs(h-.03)-.09),L(L(u,h-.10)-.030,z)-.011);d=np.minimum(d,np.maximum(f,np.maximum(X-.70,Z-.020)));v=(y-1.34)/.62;k=np.abs(((x*6.5+np.floor(v*7.5)*.5)%1)-.5)/6.5;return d+.007*np.exp(-(((v*7.5)%1)/.12)**2)*((y>1.36)&(Z<.40)&(X<.70))+.005*np.exp(-(k/.007)**2)*((y>1.36)&(X<.70)&(Z<.40)&(Z>.03))
def cvr(P,N,ao,cx,cv): n=ruido(P,6,3,2);return sal(mez(tono('#2a0a10')[None],tono('#5c1a24')[None],np.clip(.35+.7*n,0,1))*(.55+.4*ao)[:,None],13,.12,0,.10)
ar1=lambda p,d:np.maximum(np.abs(np.abs(p[:,2])-.262)-.010,np.maximum(np.abs(p[:,0])-.62,np.abs(p[:,1]-.84)-.45))
arc=Pieza('re_arca',[Cuerpo([(-.80,-.02,-.46),(.80,1.98,.46)],.0085,1500,[re1,re2,lambda p,d:d+.0018*ruido(p,30,3,3)],oro('#c79a42','#4a2c12','#4f7360',4,.18),pliegue=44),Cuerpo([(-.66,.36,-.30),(.66,1.32,.30)],.0100,90,[ar1],cvr,pliegue=40,suelo=0,suelto=0)],largo=.4);arc.c[0].bajo=[0,1];arc.c[0].px=.95;arc.c[1].px=.3
# ---- espada ceremonial, 1,75: hoja con vaceo y letras, guarda de alas y pomo. La punta hacia +y, la mano en el origen
def es1(p,d): x,y,z=p.T;w=.074*(1-.32*np.clip((y-.12)/1.4,0,1))*(1-np.clip((y-1.30)/.26,0,1)**1.6);h=np.maximum(np.abs(x)*.30+np.abs(z)*1.0-np.maximum(w,0)*.30,np.maximum(.08-y,y-1.56));return np.maximum(h,-(L(x,(np.abs(z)-.030))-.016-(y>1.15)*-.05))
def es2(p,d):
    q=np.stack([np.abs(p[:,0]),p[:,1],p[:,2]],1);d=tubo(p,[(0,-.20,0),(0,.08,0)],.019);d=d-.004*np.abs(np.sin(p[:,1]*90));d=np.minimum(d,elip(p,(0,-.235,0),(.042,.036,.030)));g=tubo(q,[(0,.09,0),(.10,.085,0),(.20,.13,0),(.25,.20,0)],[.026,.022,.016,.004],.01)
    for i in range(3): g=une(g,tubo(q,[(.06+.05*i,.09,0),(.11+.05*i,.055-.01*i,0),(.16+.045*i,.075-.01*i,0)],[.014,.012,.003],.005),.01)
    return np.minimum(d,g)
esp=Pieza('re_espada',[Cuerpo([(-.28,-.29,-.05),(.28,.23,.05)],.0050,330,[es2],oro('#cfa24a','#4a2c12',kv=.1,s=6),pliegue=48,suelo=0)],largo=.15);esp.c[0].px=1.3
# ---- aureola de medio metro, partida por un lado: aro doble con rayos rectos y ondulados. Plano XY
def au1(p,d):
    x,y,z=p.T;a=np.arctan2(y,x);r=L(x,y);d=np.minimum(L(r-.34,z)-.022,L(r-.27,z)-.012);k=((a/(2*np.pi)*20)%1)-.5;i=np.floor(a/(2*np.pi)*20)%2;l=np.where(i>0,.56,.47);w=np.where(i>0,.012*np.sin(r*46),0);t=np.clip((r-.34)/(l-.34),0,1);h=np.abs(k*2*np.pi/20*r-w)-.030*(1-t)**.8;d=np.minimum(d,np.maximum(np.maximum(h*.8,np.abs(z)-.012),np.maximum(.33-r,r-l)));k2=np.abs(((a/(2*np.pi)*20+.5)%1)-.5)*2*np.pi/20*r;d=np.minimum(d,np.maximum(np.maximum(k2-.007,np.abs(z)-.008),np.abs(r-.305)-.035));return np.maximum(d,-(np.abs(a+1.35)-.34)*r+.012*np.sin(r*70))
aur=Pieza('re_aureola',Cuerpo([(-.60,-.60,-.04),(.60,.60,.04)],.0060,520,[au1,lambda p,d:d+.0015*ruido(p,30,3,3)],oro('#d2a64c','#5a3614',kv=.08,s=9),pliegue=46,suelo=0,suelto=0),largo=.12);aur.c[0].bajo=[0]
PIEZAS=[tra,rot,mur,col,tam,cap,pel,arc,esp,aur]
