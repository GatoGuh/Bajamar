# Los Pararrayos: los tejados del Claustro. Pizarra a escamas, piedra negra mojada y cobre con verdín: faldón, buhardilla, chapitel, pretil, gárgola, mástil con su torno, botella de rayos,
# puerta repujada, chimenea, campana rajada, carrete de cable, montón de lajas, torre de la sala y la vara y el yelmo del Sacristán
from base import *
from obra import paso_labra
from marmol import perfil,cuad
B3=lambda p,c,h:np.max(np.abs(p-np.float32(c))-np.float32(h),1)
hor=lambda y,Y,w:sum(np.exp(-((y-a)/w)**2) for a in Y)
def azar(i,j,s=0): v=np.sin(i*127.1+j*311.7+s*74.7)*43758.5453;return v-np.floor(v)
def cobre(ver='#79aa95',osc='#34564d',bru='#5e3a26',s=1,kv=.75,me=.42):
    """cobre viejo: verdín en lo llano, chorreones oscuros hacia abajo y el metal pardo asomando en los cantos rozados"""
    V,O_,B=tono(ver),tono(osc),tono(bru)
    def f(P,N,ao,cx,cv):
        n=ruido(P,3.2,4,s);ch=ruido(P*np.float32([9,.9,9]),1,3,s+4);c=mez(V[None],O_[None],np.clip(.30-.5*n+.6*cv+.55*sm(.0,.5,ch)*(1-np.abs(N[:,1])),0,1));k=np.clip(sm(.72,1.,cx)*.55*sm(-.25,.2,n)+sm(.22,.55,ruido(P,2.2,3,s+9))*(1.15-kv),0,1)
        c=mez(c,B[None]*(1.15+.5*n)[:,None],k);return sal(c*(.32+.78*ao**1.1)[:,None],31,.62-.25*k,me+.4*k)
    return f
NEGRA=lambda s=1,cl=1.5:piedra('#858a92','#464a52','#4a5a48',mu=.30,s=s,cl=cl)
def pizarra(s=1):
    A,B,C=tono('#6f757d'),tono('#363a41'),tono('#8d939a')
    def f(P,N,ao,cx,cv): n=ruido(P,2.6,3,s);c=mez(A[None],B[None],np.clip(.38-.7*n+.6*cv,0,1));c=mez(c,C[None],sm(.5,.85,cx)*.7);return sal(c*(.30+.78*ao**1.1)[:,None],23,.50)
    return f
def escama(u,v,h=.19,w=.24,s=1,g=.020,falta=.05):
    """relieve de las lajas (positivo hacia fuera): cada hilera monta sobre la de abajo"""
    j=np.floor(v/h);x=u/w+.5*(j%2)+.18*azar(j,0,s);i=np.floor(x);fx=x-i;fv=v/h-j;r=azar(i,j,s);bo=np.minimum(fx,1-fx)*w;dob=.03*(r-.5);e=g*(1-fv)*(.75+.6*r)-.030*np.exp(-(bo/.007)**2)-.004*(fx-.5)*(azar(j,i,s+3)-.5)*4;e=e-.018*sm(.05,.0,fv+dob-.0*fx)*0
    return np.where(azar(i,j,s+7)<falta,-.028,e)
des=lambda k=1,s=3:lambda p,d:d+k*(.004*ruido(p,11,3,s)+.008*sm(.25,.6,ruido(p,5,2,s+2)))
chapa=lambda s=1,k=1:lambda p,d:d+k*(.0035*ruido(p,9,3,s)+.005*sm(.2,.6,ruido(p,4,2,s+3)))
# ---- faldón de tejado, 2,9 × 2,45 × 1,5: murete y cornisa, agua de pizarra a dos lados, caballete de cobre con su crestería
Y0,YT,ZB,ZT=.74,2.18,.62,-.10
_v=np.array([YT-Y0,ZT-ZB]);_L=np.hypot(*_v);_c,_s=_v[0]/_L,-_v[1]/_L
def agua(p,lado=1):
    x,y,z=p.T;z=(z-ZT)*lado+ZT;return (y-Y0)*_s+(z-ZB)*_c,(y-Y0)*_c-(z-ZB)*_s
def fa1(p,d): x,y,z=p.T;o=perfil(y,[0,.10,.12,.16,.50,.54,.62,.64,.74],[.06,.06,.03,0,0,.05,.09,.13,.13]);return np.maximum((np.maximum(np.abs(x)-1.42,np.abs(z-ZT)-.52-o))*.8,np.maximum(-y,y-.76))
def fa2(p,d): x,y,z=p.T;j=np.floor((y-.12)/.21);u=((x+.33*(j%2))/.66)%1;u=np.minimum(u,1-u)*.66;f=(y>.13)&(y<.53);d=d+np.where(f,.014*np.exp(-(u/.012)**2)+.014*hor(y,[.33],.010),0);m=np.maximum(np.maximum(np.abs(((x*2.8)%1)-.5)/2.8-.075,np.abs(y-.575)-.045),np.abs(z-ZT)-.655);return np.minimum(d,np.maximum(m,np.abs(x)-1.38))
def fa3(p,d):
    x,y,z=p.T;a,_=agua(p);b,_=agua(p,-1);return np.maximum(np.maximum(np.maximum(a,b),np.abs(x)-1.44),.70-y)*.95
def fa4(p,d):
    x,y,z=p.T;a,v=agua(p);b,w=agua(p,-1);q=a>b;return d-np.where(q,escama(x,v,s=2),escama(x+.1,w,s=5))*(np.abs(x)<1.43)+.004*ruido(p,14,2,4)
def fa5(p,d):
    x,y,z=p.T;r=L((y-YT-.01)*1.,z-ZT)-.075;e=np.maximum(r,np.abs(x)-1.47);r2=np.minimum.reduce([np.abs(x-c)-.035 for c in(-1.42,-.72,0,.72,1.42)]);e=np.minimum(e,np.maximum(L(y-YT-.01,z-ZT)-.098,r2))
    u=((x/.36+.5)%1-.5)*.36;h=y-YT-.06;f=np.minimum(np.maximum(np.abs(u)-.016,np.abs(h-.12)-.14),L(u,h-.17)-.052);f=np.minimum(f,L(np.abs(u)-.062,h-.115)-.034);f=np.minimum(f,np.maximum(np.abs(u)*.9+(h-.27)*.42-.028,.20-h));f=np.maximum(np.maximum(f,np.abs(z-ZT)-.020),np.abs(x)-1.40)
    for s in(1,-1): zz=(z-ZT)*s+ZT;g=np.maximum(np.abs(L(y-.80,zz-(ZB+.10))-.075)-.013,y-.815);g=np.minimum(g,L(y-.815,zz-(ZB+.182))-.020);e=np.minimum(e,np.maximum(g,np.abs(x)-1.45))
    return np.minimum(e,f)
fal=Pieza('te_faldon',[Cuerpo([(-1.52,-.02,-.92),(1.52,.80,.72)],.0145,200,[fa1,fa2,des(),paso_labra(4,1.,1.)],NEGRA(4),pliegue=36),Cuerpo([(-1.48,.66,-.94),(1.48,2.32,.76)],.0140,150,[fa3,fa4],pizarra(3),pliegue=36,suelo=0),Cuerpo([(-1.50,.66,-1.02),(1.50,2.62,.84)],.0100,560,[fa5,chapa(3)],cobre(s=3),pliegue=44,suelo=0,suelto=0)],largo=.6)
fal.c[0].bajo=[0];fal.c[1].bajo=[0];fal.c[1].hondo=.06;fal.c[2].bajo=[0];fal.c[0].px=.8;fal.c[1].px=.9;fal.c[2].px=.6
# ---- buhardilla que se apoya en el faldón: hastial de piedra con óculo, tejadillo de pizarra y remate. Mira a +z
def bu1(p,d): x,y,z=p.T;t=np.maximum(np.abs(x)*.80+(y-1.18)*.60-.02,y-1.60);g=np.maximum(np.maximum(np.abs(x)-.44,t),np.maximum(-y,np.abs(z+.30)-.42));r=L(x,y-.62);g=np.maximum(g,-np.maximum(r-.235,.02-z));m=np.maximum(np.abs(r-.27)-.045,np.abs(z-.13)-.035);return np.minimum(np.minimum(g,m),np.maximum(np.maximum(np.abs(x)-.52,np.abs(y-.05)-.06),np.abs(z+.24)-.46))
def bu2(p,d): x,y,z=p.T;r=L(x,y-.62);a=np.arctan2(y-.62,x);k=np.abs((a/6.2832*12)%1-.5)/12*6.2832*r;d=d+.014*np.exp(-(k/.010)**2)*((r>.225)&(r<.32));return np.minimum(d,np.maximum(np.minimum(np.abs(x),np.abs(y-.62))-.016,np.maximum(r-.25,np.abs(z-.05)-.020)))
def bu3(p,d): x,y,z=p.T;q=np.abs(np.abs(x)*.80+(y-1.18)*.60-.075)-.040;return np.maximum(np.maximum(q,.62-y),np.abs(z+.26)-.56)
def bu4(p,d): x,y,z=p.T;v=(1.30-y)*.8+np.abs(x)*.6;return d-escama(z+(x>0)*.3,1.2-v,.15,.19,8,.015,.03)*(np.abs(x)*.80+(y-1.18)*.60>.08)
def bu5(p,d):
    x,y,z=p.T;c=np.float32([0,1.36,.26]);e=np.maximum(L(np.abs(x)*.8+(y-1.30)*.6-.02,0*x)-.0,0)*0+9;q=np.abs(np.abs(x)*.80+(y-1.18)*.60-.075)-.058;e=np.maximum(np.maximum(q,.56-y),np.abs(z-.31)-.025);e=np.minimum(e,np.maximum(L(np.abs(x)*.5,y-1.32)-.075,np.abs(z+.24)-.60));return np.minimum(e,une(tubo(p,[(0,1.34,.28),(0,1.72,.28)],[.035,.008]),elip(p,(0,1.52,.28),(.060,.055,.060)),.02))
buh=Pieza('te_buhardilla',[Cuerpo([(-.56,-.02,-.74),(.56,1.66,.26)],.0105,190,[bu1,bu2,des(),paso_labra(7,1.1,.9)],NEGRA(7),pliegue=38,suelo=0),Cuerpo([(-.92,.56,-.86),(.92,1.46,.34)],.0105,90,[bu3,bu4],pizarra(6),pliegue=38,suelo=0),Cuerpo([(-.96,.50,-.88),(.96,1.76,.40)],.0085,190,[bu5,chapa(5)],cobre(s=6),pliegue=44,suelo=0,suelto=0)],largo=.4)
buh.c[0].bajo=[0];buh.c[1].bajo=[0];buh.c[2].bajo=[0]
# ---- chapitel, 4,3 m: cuerpo de piedra con huecos de campanas, aguja de pizarra quebrada y remate de cobre
def cu8(x,z,k=1.42): return np.maximum(np.maximum(np.abs(x),np.abs(z)),(np.abs(x)+np.abs(z))/k)
def ch1(p,d): x,y,z=p.T;o=perfil(y,[0,.20,.24,.30,.95,.98,1.04,1.08,1.60,1.64,1.74,1.80],[.64,.64,.58,.52,.52,.58,.58,.50,.50,.58,.66,.66]);d=np.maximum((cuad(x,z,1.75)-o)*.8,np.maximum(-y,y-1.80));
def ch1(p,d):
    x,y,z=p.T;o=perfil(y,[0,.20,.24,.30,.95,.98,1.04,1.08,1.60,1.64,1.74,1.80],[.64,.64,.58,.52,.52,.58,.58,.50,.50,.58,.66,.66]);d=np.maximum((cuad(x,z,1.75)-o)*.8,np.maximum(-y,y-1.80))
    for u,w in((x,z),(z,x)): h=np.maximum(np.maximum(np.abs(np.abs(u)-.165)-.105,1.12-y),np.where(y>1.40,L(np.maximum(np.abs(np.abs(u)-.165)+.05,0),y-1.40)-.155,-9));d=np.maximum(d,-np.maximum(h,.33-np.abs(w)))
    return d
def ch2(p,d):
    x,y,z=p.T;j=np.floor(y/.24)
    for u in(x,z): k=((u+.17*(j%2))/.46)%1;k=np.minimum(k,1-k)*.46;d=d+.010*np.exp(-(k/.011)**2)*((y>.30)&(y<.95))
    d=d+.012*hor(y,[.46,.70],.010);X,Z=np.abs(x),np.abs(z);return np.minimum(d,np.maximum(L(np.minimum(X,Z)-0,np.maximum(X,Z)-.50)-.045,np.abs(y-1.32)-.26))
def rch(y): return perfil(y,[1.76,1.84,2.05,2.4,3.0,3.7],[.78,.72,.52,.385,.20,.035])
def ch3(p,d): x,y,z=p.T;return np.maximum((cu8(x,z)-rch(y))*.82,np.maximum(1.76-y,y-3.7))
def ch4(p,d): x,y,z=p.T;a=np.arctan2(z,x);R=rch(y);u=a*np.maximum(R,.12);n=np.round(2*np.pi/ (.22/np.maximum(R,.12)));return d-escama(a/(2*np.pi)*14*.22,(y-1.76)*1.05,.165,.22,11,.018,.04)*sm(3.66,3.3,y)
def ch5(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);e=np.maximum((cu8(x,z)-rch(y)-.030)*.8,y-1.84);e=np.maximum(e,1.755-y);r=L(x,z);R=perfil(y,[3.50,3.56,3.62,3.68,3.74,3.80,3.90,3.98,4.04,4.10,4.55],[.085,.13,.13,.07,.05,.055,.115,.115,.05,.026,.006]);e=np.minimum(e,np.maximum(r-R,np.maximum(3.48-y,y-4.55))*.7);
    for i in range(8): t=i*np.pi/4;u=np.abs(-x*np.sin(t+np.pi/8)+z*np.cos(t+np.pi/8));v=x*np.cos(t+np.pi/8)+z*np.sin(t+np.pi/8);RR=rch(y)*1.0*(1/np.cos(np.pi/8))*.985;e=np.minimum(e,np.maximum(np.maximum(u-.022,np.abs(v-RR)-.022),np.maximum(1.80-y,y-3.52))*.8)
    return e
cha=Pieza('te_chapitel',[Cuerpo([(-.74,-.02,-.74),(.74,1.84,.74)],.0135,420,[ch1,ch2,des(),paso_labra(9,1.,1.)],NEGRA(9),pliegue=36),Cuerpo([(-.86,1.72,-.86),(.86,3.74,.86)],.0135,150,[ch3,ch4],pizarra(9),pliegue=30,suelo=0),Cuerpo([(-.88,1.72,-.88),(.88,4.58,.88)],.0115,420,[ch5,chapa(8)],cobre(s=9),pliegue=44,suelo=0,suelto=0)],largo=.8)
cha.c[0].bajo=[0];cha.c[1].bajo=[0];cha.c[2].bajo=[0];cha.c[0].px=.65;cha.c[1].px=.75;cha.c[2].px=.45
# ---- pretil bajo, 2,5 × ,82: tracería de cuadrifolios y albardilla de cobre que gotea
def pr1(p,d):
    x,y,z=p.T;o=perfil(y,[0,.12,.15,.19,.62,.66,.74],[.08,.08,.03,0,0,.04,.05]);d=np.maximum(np.maximum(np.abs(x)-1.25,np.abs(z)-.12-o),np.maximum(-y,y-.74));u=((x/.50+.5)%1-.5)*.50;Y=y-.405;q=np.minimum.reduce([L(u-a,Y-b)-.082 for a,b in((.075,0),(-.075,0),(0,.075),(0,-.075))]);q=np.maximum(q,np.abs(x)-1.22);return np.maximum(d,-q)
def pr2(p,d): x,y,z=p.T;u=((x/.50+.5)%1-.5)*.50;Y=y-.405;q=np.minimum.reduce([L(u-a,Y-b)-.082 for a,b in((.075,0),(-.075,0),(0,.075),(0,-.075))]);d=np.minimum(d,np.maximum(np.maximum(np.abs(q-.022)-.012,np.abs(z)-.142),np.abs(x)-1.24));return d+.012*np.exp(-((np.abs(u)-.25)/.010)**2)*(np.abs(q)>.03)
def pr3(p,d): x,y,z=p.T;c=np.maximum(np.maximum(np.abs(np.abs(z)*.35+(y-.775))-.020,np.abs(z)-.215),np.abs(x)-1.27);j=np.minimum.reduce([np.abs(x-c_)-.020 for c_ in(-1.24,-.62,0,.62,1.24)]);c=np.minimum(c,np.maximum(np.maximum(np.abs(np.abs(z)*.35+(y-.785))-.024,np.abs(z)-.222),j));g=np.maximum(np.maximum(np.abs(np.abs(z)-.205)-.010,np.abs(x)-1.27),np.abs(y-.672)-.040-.022*ruido(np.stack([x*7,0*x,z*2],1),1,2,5));return np.minimum(c,g)
pre=Pieza('te_pretil',[Cuerpo([(-1.30,-.02,-.24),(1.30,.78,.24)],.0095,460,[pr1,pr2,lambda p,d:rompe(p-np.float32([0,.4,0]),d,[((1,1,.4),1.20),((-1,-.1,1.),.93)],4,.03,8),des(),paso_labra(5,1.2,.9)],NEGRA(5),pliegue=36),Cuerpo([(-1.32,.60,-.26),(1.32,.86,.26)],.0080,130,[pr3,chapa(4)],cobre(s=4),pliegue=42,suelo=0,suelto=0)],largo=.4)
pre.c[0].bajo=[0];pre.c[1].bajo=[0];pre.c[1].px=.7
# ---- gárgola, 1,45 × 1,6 de largo: perro alado agazapado en su ménsula con la boca abierta y el caño. Mira a +z
def ga1(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);d=np.maximum(np.maximum(X-.30-.05*sm(.5,.62,y),np.abs(z+.22)-.40-.06*sm(.5,.62,y)),np.maximum(-y,y-.64))
    b=tubo(p,[(0,.88,-.46),(0,.98,-.18),(0,1.06,.12)],[.20,.205,.235],.06);b=une(b,tubo(p,[(0,1.10,.14),(0,1.26,.38),(0,1.28,.56)],[.18,.135,.13],.06),.08);b=une(b,elip(p,(0,1.32,.66),(.150,.140,.185)),.06);b=une(b,elip(p,(0,1.345,.86),(.095,.055,.15)),.05);b=une(b,elip(p,(0,1.175,.80),(.080,.038,.155)),.035)
    b=une(b,elip(q,(.21,.80,-.38),(.13,.20,.21)),.05);b=une(b,tubo(q,[(.25,.70,-.40),(.27,.70,-.12)],[.085,.07]),.03);b=une(b,tubo(q,[(.19,1.02,.10),(.235,.80,.20),(.225,.70,.26)],[.105,.075,.062],.03),.05);return une(d,b,.02)
def ga2(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1)
    for i in(-1,0,1): d=une(d,tubo(q,[(.235+i*.040,.70,.24),(.245+i*.052,.69,.34),(.25+i*.055,.655,.39)],[.030,.026,.010]),.012);d=une(d,tubo(q,[(.27+i*.036,.70,-.12),(.275+i*.045,.685,-.02),(.28+i*.045,.655,.02)],[.027,.022,.008]),.012)
    d=une(d,tubo(q,[(.085,1.43,.58),(.15,1.57,.47),(.13,1.70,.33)],[.050,.036,.006],.02),.03);d=une(d,elip(q,(.075,1.415,.755),(.050,.026,.050)),.03);d=resta(d,elip(q,(.080,1.375,.790),(.026,.020,.030)),.012);d=une(d,elip(q,(.035,1.385,.985),(.030,.024,.026)),.02)
    d=resta(d,elip(p,(0,1.255,.90),(.062,.038,.20)),.02)
    for a in(.028,.058): d=np.minimum(d,cono(q,(a,1.320,.965-a*.6),(a,1.262,.970-a*.6),.013,.002));d=np.minimum(d,cono(q,(a,1.195,.925-a*.6),(a,1.240,.930-a*.6),.011,.002))
    return une(d,tubo(p,[(0,.84,-.60),(0,.74,-.72),(.16,.70,-.66),(.30,.72,-.50)],[.055,.045,.035,.022],.02),.03)
def ga3(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);H=np.float32([.13,1.18,-.05]);A=[(.40,1.62,-.42),(.52,1.40,-.70),(.50,1.12,-.78),(.40,.92,-.66)];w=tubo(q,[tuple(H),(.30,1.45,-.20),A[0]],[.052,.042,.026],.02)
    for a in A[1:]: w=np.minimum(w,tubo(q,[(.30,1.45,-.20),tuple((np.float32(a)+np.float32([.30,1.45,-.20]))/2+np.float32([.05,.03,0])),a],[.034,.022,.008],.01))
    n=np.cross(np.float32(A[1])-np.float32([.30,1.45,-.20]),np.float32(A[3])-np.float32([.30,1.45,-.20]));n/=np.linalg.norm(n);r=q-np.float32([.30,1.45,-.20]);h=np.abs(r@n+.02)-.014;e=[];V=[np.float32([.16,1.12,-.10]),np.float32([.30,1.45,-.20]),*map(np.float32,A)];m=np.full(len(p),-9.)
    for i in range(len(V)):
        a,b=V[i],V[(i+1)%len(V)];t=np.cross(b-a,n);t/=np.linalg.norm(t);c=(sum(V)/len(V)-a)@t;m=np.maximum(m,((q-a)@t)*(-np.sign(c)))
    return une(d,np.minimum(w,np.maximum(h,m+.02)*.8),.02)
def ga4(p,d): x,y,z=p.T;d=d+.009*np.sin(y*52+4*np.abs(x))*sm(.70,.95,y)*sm(1.2,1.0,y)*(np.abs(x)<.23)*(z>.0)+.006*np.abs(np.sin(z*26+x*8))*(y>.9)*(np.abs(x)<.26)*(z<.1);return d+.014*hor(y,[.12,.52],.010)*(y<.6)
gar=Pieza('te_gargola',Cuerpo([(-.66,-.02,-.92),(.66,1.80,1.10)],.0125,1150,[ga1,ga2,ga3,ga4,des(1.3),paso_labra(3,1.4,.8)],NEGRA(3,1.7),pliegue=52,agr=4),largo=.5);gar.c[0].bajo=[0,1,2];gar.c[0].px=.9
# ---- pie del mástil: dado de piedra ochavado, vaina de hierro y torno con su manivela, su trinquete y el cabo. El palo sube por el centro
def pm1(p,d): x,y,z=p.T;return np.maximum((cu8(x,z)-perfil(y,[0,.10,.13,.17,.44,.48,.54],[.66,.66,.60,.55,.55,.60,.60]))*.8,np.maximum(-y,y-.54))
def pm2(p,d): x,y,z=p.T;a=np.arctan2(z,x);k=((a/(np.pi/4)+.5)%1-.5)*np.pi/4*.56;m=np.maximum(np.maximum(np.abs(k)-.14,np.abs(y-.305)-.085),.525-cu8(x,z));return np.maximum(d,-m)
def pm3(p,d):
    x,y,z=p.T;r=L(x,z);d=np.maximum(np.abs(r-.135)-.030,np.abs(y-.92)-.42)
    for Y,h,R in((.55,.030,.25),(.72,.035,.185),(1.30,.045,.190)): d=np.minimum(d,np.maximum(np.maximum(r-R,.105-r),np.abs(y-Y)-h))
    for i in range(4): a=i*np.pi/2+np.pi/4;c,s=np.cos(a),np.sin(a);d=np.minimum(d,tubo(p,[(c*.16,1.12,s*.16),(c*.33,.82,s*.33),(c*.47,.54,s*.47)],[.028,.028,.036],.01));d=np.minimum(d,np.maximum(L(x-c*.47,z-s*.47)-.070,np.abs(y-.555)-.022))
    for s in(1,-1): d=np.minimum(d,np.maximum(np.maximum(np.abs(x-s*.255)-.022,np.abs(z-.50)-.10+.10*np.clip(y-.62,0,.5)),np.maximum(.52-y,y-.98)))
    d=np.minimum(d,np.maximum(L(y-.84,z-.50)-.028,np.abs(x-.06)-.44));d=np.minimum(d,np.maximum(np.maximum(L(y-.84,z-.50)-.150,-(L(y-.84,z-.50)-.115)),np.abs(x-.325)-.018));a=np.arctan2(y-.84,z-.50);k=np.abs((a/(2*np.pi)*3)%1-.5)*2*np.pi/3*L(y-.84,z-.50);d=np.minimum(d,np.maximum(np.maximum(k-.014,L(y-.84,z-.50)-.12),np.abs(x-.325)-.012))
    w=a+.0;t=np.maximum(np.abs((w/(2*np.pi)*18)%1-.5)*.05+L(y-.84,z-.50)-.172,np.abs(x-.325)-.018);d=np.minimum(d,t)
    d=np.minimum(d,tubo(p,[(.48,.84,.50),(.485,1.06,.56)],[.024,.020]));return np.minimum(d,tubo(p,[(.48,1.05,.56),(.66,1.05,.56)],[.018,.030]))
def pm4(p,d): x,y,z=p.T;r=L(y-.84,z-.50);d=np.maximum(r-.082-.013*np.abs(np.cos(x*np.pi/.045)),np.abs(x)-.225);return np.minimum(d,tubo(p,[(.05,.91,.455),(.03,1.22,.22),(.02,1.32,.17)],[.016]*3))
pie=Pieza('te_pie',[Cuerpo([(-.70,-.02,-.70),(.70,.57,.70)],.0095,170,[pm1,pm2,des(),paso_labra(6,1.2,1.)],NEGRA(6),pliegue=34),Cuerpo([(-.56,.50,-.56),(.74,1.40,.74)],.0075,900,[pm3,lambda p,d:d+.0022*ruido(p,30,3,3)],hierro('#4c4a4c','#5a3a28',5),pliegue=44,suelo=0,suelto=0),Cuerpo([(-.25,.72,.10),(.25,1.36,.62)],.0070,170,[pm4,lambda p,d:d+.003*np.sin((p[:,0]*40+np.arctan2(p[:,1]-.84,p[:,2]-.5)*3))],cobre('#6d5a3c','#33281a','#9a6a38',2,.6,.2),pliegue=60,suelo=0,suelto=0)],largo=.35)
pie.c[0].bajo=[0];pie.c[1].bajo=[0];pie.c[2].bajo=[0];pie.c[1].px=.75
# ---- palo del mástil, 4,8 m: tramos de cobre enchufados, anillas, aislador de vidrio y punta de tridente sobre su bola
def rp(y): return perfil(y,[0,1.5,1.52,1.60,1.62,2.9,2.92,3.0,3.02,3.80,3.82,3.88,4.02,4.16,4.22,4.24,4.80],[.088,.082,.108,.108,.072,.068,.092,.092,.056,.050,.075,.075,.030,.030,.060,.034,.004])
def pa1(p,d):
    x,y,z=p.T;d=np.maximum(L(x,z)-rp(y),np.maximum(-y,y-4.80))*.8;d=np.minimum(d,elip(p,(0,4.09,0),(.150,.135,.150)))
    for i in range(3): a=i*2.0944+.5;c,s=np.cos(a),np.sin(a);d=np.minimum(d,tubo(p,[(0,4.20,0),(c*.16,4.26,s*.16),(c*.235,4.40,s*.235),(c*.215,4.70,s*.215)],[.026,.024,.020,.003],.01))
    for Y in(1.56,2.96): 
        for s in(1,-1): d=np.minimum(d,np.maximum(np.abs(L(x-s*.155,y-Y)-.045)-.012,np.abs(z)-.012))
    return d
pal=Pieza('te_palo',Cuerpo([(-.30,-.01,-.30),(.30,4.84,.30)],.0115,560,[pa1,lambda p,d:d-.006*np.abs(np.sin(np.arctan2(p[:,2],p[:,0])*4+p[:,1]*5))*(p[:,1]<3.8),chapa(6,.7)],cobre('#74ae98','#33564e','#9a5c30',5,.55,.5),pliegue=48,suelo=0),largo=.3);pal.c[0].bajo=[0];pal.c[0].px=.6
# ---- botella de rayos, 1,45: tonel de cobre con su jaula, cuello de vidrio y bola
def bo1(p,d):
    x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);d=np.maximum(r-perfil(y,[0,.07,.09,.13,.18,.62,.70,.76,.78,.82],[.40,.40,.36,.34,.37,.39,.34,.27,.29,.26]),np.maximum(-y,y-.82))*.8
    for i in range(6): t=i*np.pi/3;c,s=np.cos(t),np.sin(t);d=np.minimum(d,tubo(p,[(c*.38,.06,s*.38),(c*.425,.40,s*.425),(c*.37,.70,s*.37),(c*.235,.98,s*.235)],[.022,.018,.018,.016],.01))
    d=np.minimum(d,L(r-.235,y-.98)-.022);d=np.minimum(d,L(r-.425,y-.40)-.020);d=np.minimum(d,elip(p,(0,1.34,0),(.115,.115,.115)));return np.minimum(d,np.maximum(r-.030,np.abs(y-1.18)-.10))
def bo2(p,d): x,y,z=p.T;r=L(x,z);return np.maximum(r-perfil(y,[.76,.80,.90,1.00,1.08,1.14],[.20,.225,.215,.15,.085,.09]),np.maximum(.76-y,y-1.14))*.8
def cvid(P,N,ao,cx,cv): y=P[:,1];n=ruido(P,7,3,2);c=mez(tono('#3c5f60')[None],tono('#86a6a8')[None],np.clip(.35+.6*n+.4*sm(.8,1.05,y),0,1));return sal(c*(.55+.4*ao)[:,None],13,.10,0,0)
bot=Pieza('te_botella',[Cuerpo([(-.47,-.01,-.47),(.47,1.48,.47)],.0085,640,[bo1,lambda p,d:d+.010*hor(p[:,1],[.26,.54],.010),chapa(4)],cobre(s=12),pliegue=46,suelto=0),Cuerpo([(-.26,.74,-.26),(.26,1.16,.26)],.0085,90,[bo2],cvid,pliegue=70,suelo=0)],largo=.35);bot.c[0].bajo=[0]
# ---- hoja de la puerta, x 0–2,75, alto 2,75: bastidor, cuarterones con un rayo repujado, roblones y el aldabón
RY=[(1.42,2.50),(.86,1.36),(1.24,1.36),(.98,.34),(1.92,1.66),(1.52,1.66),(1.92,2.50)]
def pol2(x,y,P):
    d=np.full(len(x),1e9);s=np.ones(len(x));n=len(P)
    for i in range(n):
        a,b=np.array(P[i]),np.array(P[i-1]);e=b-a;wx,wy=x-a[0],y-a[1];t=np.clip((wx*e[0]+wy*e[1])/(e@e),0,1);d=np.minimum(d,(wx-e[0]*t)**2+(wy-e[1]*t)**2);c1,c2,c3=y>=a[1],y<b[1],e[0]*wy>e[1]*wx;f=(c1&c2&c3)|(~c1&~c2&~c3);s=np.where(f,-s,s)
    return s*np.sqrt(d)
def ho1(p,d): x,y,z=p.T;return np.maximum(np.maximum(np.maximum(-x,x-2.75),np.maximum(-y,y-2.75-.10*np.sin(np.clip(x/2.75,0,1)*np.pi/2+np.pi/2))),np.abs(z)-.085)
def ho2(p,d):
    x,y,z=p.T;i=np.clip(np.floor((x-.10)/.86),0,2);j=np.clip(np.floor((y-.12)/.84),0,2);u=np.abs(x-.10-(i+.5)*.86)-.36;v=np.abs(y-.12-(j+.5)*.84)-.35;q=np.maximum(u,v);d=np.maximum(d,-np.maximum(q,.045-np.abs(z)));d=np.minimum(d,np.maximum(np.maximum(q+.05,-(q+.085)),np.abs(z)-.062))
    r=pol2(x,y,RY)*.9;d=np.minimum(d,np.maximum(r,np.abs(z)-.115+.10*sm(-.10,0,r)));return d
def ho3(p,d):
    x,y,z=p.T;u=((x-.10)/.215)%1-.5;v=((y-.12)/.21)%1-.5;mu=np.abs(((x-.10)/.86+.5)%1-.5)*.86;mv=np.abs(((y-.12)/.84+.5)%1-.5)*.84;r=pol2(x,y,RY)
    k=np.where(mu<.05,np.sqrt((mu)**2+(v*.21)**2),9);k=np.minimum(k,np.where(mv<.05,np.sqrt((mv)**2+(u*.215)**2),9));d=np.where(r>.05,np.minimum(d,np.maximum(L(k,(np.abs(z)-.082)*1.5)-.026,-np.ones(len(x)))),d)
    return np.minimum(d,L(L(x-.22,y-1.30)-.115,np.abs(z)-.125)-.022)
hoj=Pieza('te_hoja',Cuerpo([(-.02,-.01,-.16),(2.78,2.88,.16)],.0110,420,[ho1,ho2,ho3,chapa(9,1.2)],cobre('#689a88','#2b4d46','#8a5230',7,.85,.5),pliegue=40),largo=.35);hoj.c[0].bajo=[0,1];hoj.c[0].hondo=.05;hoj.c[0].px=.85
# ---- pilar de la puerta y de las esquinas, 2,9: haz de baquetones, capitel y caperuza de cobre
def pp1(p,d):
    x,y,z=p.T;d=np.maximum((cuad(x,z,1.7)-perfil(y,[0,.26,.30,.38,2.10,2.16,2.30,2.36,2.48],[.52,.52,.46,.38,.38,.45,.50,.52,.52]))*.8,np.maximum(-y,y-2.48));X,Z=np.abs(x),np.abs(z)
    for a,b in((.36,.36),(.0,.40),(.40,.0)): d=une(d,np.maximum(L(X-a,Z-b)-.075,np.maximum(.30-y,y-2.16)),.012)
    return d
def pp2(p,d): x,y,z=p.T;d=d+.013*hor(y,[.78,1.24,1.70],.011);X,Z=np.abs(x),np.abs(z);return une(d,np.minimum.reduce([elip(np.stack([np.minimum(X,Z),y,np.maximum(X,Z)],1),(c,2.23,.44),(.075,.11,.07)) for c in(0,.20,.38)]),.02)
def pp3(p,d): x,y,z=p.T;R=perfil(y,[2.46,2.50,2.56,2.74,2.80,2.86,2.94,3.02,3.06,3.44],[.60,.60,.52,.17,.10,.11,.13,.09,.035,.004]);return np.maximum((np.where(y<2.78,cuad(x,z,1.75),L(x,z))-R)*.65,np.maximum(2.46-y,y-3.44))
pil=Pieza('te_pilar',[Cuerpo([(-.62,-.02,-.62),(.62,2.52,.62)],.0125,430,[pp1,pp2,des(),paso_labra(2,1.,1.)],NEGRA(2),pliegue=38),Cuerpo([(-.64,2.42,-.64),(.64,3.48,.64)],.0100,160,[pp3,chapa(7)],cobre(s=7),pliegue=42,suelo=0)],largo=.5);pil.c[0].bajo=[0];pil.c[1].bajo=[0];pil.c[0].px=.8
# ---- chimenea, 2,5: cuerpo de piedra con imposta y tres cañones de cobre, uno torcido
def cm1(p,d): x,y,z=p.T;o=perfil(y,[0,.16,.20,.24,1.42,1.46,1.52,1.58,1.68],[.08,.08,.03,0,0,.04,.09,.12,.12]);return np.maximum(np.maximum(np.abs(x)-.58-o,np.abs(z)-.30-o)*.85,np.maximum(-y,y-1.68))
def cm2(p,d): x,y,z=p.T;j=np.floor((y-.22)/.20);u=((np.where(np.abs(z)>np.abs(x)-.28,x,z)+.21*(j%2))/.42)%1;u=np.minimum(u,1-u)*.42;f=(y>.24)&(y<1.42);h=((y-.22)/.20)%1;h=np.minimum(h,1-h)*.20;return d+np.where(f,.013*np.exp(-(u/.011)**2)+.013*np.exp(-(h/.011)**2),0)
def cm3(p,d):
    e=None
    for i,(X,h,rz) in enumerate(((-.40,.74,.04),(0,.56,0),(.40,.62,-.22))):
        q=gira(p,0,0,rz,(X,1.66,0));x,y,z=(q-np.float32([X,1.64,0])).T;r=L(x,z);t=y/h;R=np.interp(t,[0,.06,.10,.72,.76,.86,.90,1.],[.185,.185,.145,.120,.155,.155,.125,.135]);f=np.maximum(r-R,np.maximum(-y,y-h));f=np.maximum(f,-np.maximum(r-.095,h*.7-y));k=np.maximum(np.abs(((np.arctan2(z,x)/np.pi*3)%1)-.5)*.30-.050,np.abs(t-.60)-.06);f=np.maximum(f,-np.maximum(k,.07-r));e=f if e is None else np.minimum(e,f)
    return e*.85
chi=Pieza('te_chimenea',[Cuerpo([(-.74,-.02,-.46),(.74,1.72,.46)],.0115,190,[cm1,cm2,des(),paso_labra(8,1.1,1.)],NEGRA(8),pliegue=36),Cuerpo([(-.66,1.60,-.24),(.84,2.44,.24)],.0085,440,[cm3,chapa(2)],cobre('#7ca892','#36564c','#7a4526',8),pliegue=46,suelo=0)],largo=.5);chi.c[0].bajo=[0];chi.c[1].bajo=[0];chi.c[1].px=.8
# ---- campana caída y rajada por un rayo, medio derretida por un lado. 1,15 de alta, tumbada
def ca1(p,d):
    x,y,z=p.T;r=L(x,z);R=perfil(y,[0,.05,.12,.24,.50,.78,.92,1.0,1.04],[.56,.565,.52,.44,.36,.31,.24,.12,.05]);o=np.maximum(r-R,np.maximum(-y,y-1.04));i=np.maximum(r-R+.055,y-.90);d=np.maximum(o,-i)*.8
    for s in(1,-1): d=np.minimum(d,np.maximum(np.abs(L(x-s*.055,y-1.09)-.07)-.024,np.abs(z)-.035))
    return d
def ca2(p,d): x,y,z=p.T;a=np.arctan2(z,x)-.9;w=.030+.055*(1-y)+.04*np.sin(y*19);k=np.maximum(np.abs(a+.10*np.sin(y*13)+.05*np.sin(y*31))*L(x,z)-w*.8,y-.80);d=np.maximum(d,-k);r=L(x,z);return d-.012*hor(y,[.13,.17,.62,.66,.82],.008)*(r>.2)
cam=Pieza('te_campana',Cuerpo([(-.62,-.02,-.62),(.62,1.24,.62)],.0110,560,[ca1,ca2,chapa(5,1.6)],cobre('#74a68f','#30524a','#8a5228',14,.6,.55),pliegue=46,suelo=0),largo=.4);cam.c[0].bajo=[0,1]
# ---- carrete de cable de cobre, eje en x, radio ,48
def cr1(p,d):
    x,y,z=p.T;r=L(y-.48,z);a=np.arctan2(y-.48,z);d=np.maximum(np.maximum(r-.48,.06-r),np.abs(np.abs(x)-.32)-.030);k=np.abs((a/(2*np.pi)*6)%1-.5)*2*np.pi/6*r;d=np.maximum(d,-np.maximum(np.maximum(.075-np.abs(k-.02),r-.36),.17-r));return np.minimum(d,np.maximum(r-.13,np.abs(x)-.34))
def cr2(p,d): x,y,z=p.T;r=L(y-.48,z);h=.335+.018*np.sin(x*9)+.014*np.sin(np.arctan2(y-.48,z)*2);d=np.maximum(np.maximum(r-h-.012*np.abs(np.cos(x*np.pi/.038)),.14-r),np.abs(x)-.285);return np.minimum(d,tubo(p,[(.12,.16,.13),(.16,.04,.42),(-.02,.03,.70),(-.34,.03,.80),(-.62,.03,.62)],[.022]*5,.01))
car=Pieza('te_carrete',[Cuerpo([(-.40,-.02,-.52),(.40,1.0,.52)],.0085,360,[cr1,lambda p,d:d+.0035*ruido(p*np.float32([1,.12,1]),36,3,4)+.007*np.exp(-(((p[:,1]/.155)%1-.5)*.155/.007)**2)*(np.abs(p[:,0])>.28)],madera('#5e5145','#28211c',s=5,gris=.45,cl=1.4),pliegue=42),Cuerpo([(-.68,-.0,-.40),(.32,.90,.86)],.0075,560,[cr2],cobre('#8a5c34','#3a2214','#c07a40',6,.5,.55),pliegue=60,suelto=0)],largo=.3);car.c[0].bajo=[0];car.c[1].bajo=[0]
# ---- montón de lajas de pizarra apiladas, 1,2 × ,5
def lj(p,d):
    e=None
    for i in range(17):
        r=al(i+3);s=i%2;c=(-.30+.62*s+r.uniform(-.03,.03),.028+.046*(i//2)+.004,r.uniform(-.04,.04));q=gira(p,0,r.uniform(-.22,.22),r.uniform(-.02,.02),c)-np.float32(c);f=np.maximum(np.maximum(np.abs(q[:,0])-.25,np.abs(q[:,2])-.34),np.abs(q[:,1])-.018);f=f+.010*ruido(q+i,9,2,i);e=f if e is None else np.minimum(e,f)
    for c,h,rz,ry in(((.74,.22,.06),(.23,.018,.32),1.15,.2),((-.70,.02,.42),(.22,.018,.30),0,.6),((.36,.02,.60),(.20,.016,.16),0,1.)): q=gira(p,0,ry,rz,c)-np.float32(c);e=np.minimum(e,np.max(np.abs(q)-np.float32(h),1)+.010*ruido(q,9,2,4))
    return np.maximum(e,-p[:,1])*.85
laj=Pieza('te_lajas',Cuerpo([(-1.0,-.01,-.50),(1.05,.52,.86)],.0095,330,[lj,lambda p,d:d+.003*ruido(p,28,2,3)],pizarra(12),pliegue=34,suelto=0),largo=.25);laj.c[0].bajo=[0]
# ---- torre de la sala, 4,4: tambor de piedra con gradas, cuatro costillas de cobre que abrazan una esfera armada y la aguja
def to1(p,d): x,y,z=p.T;return np.maximum((cu8(x,z)-perfil(y,[0,.17,.18,.35,.36,.54,.55,.60],[1.75,1.75,1.42,1.42,1.10,1.10,1.02,1.02]))*.9,np.maximum(-y,y-.60))
def to2(p,d): x,y,z=p.T;a=np.arctan2(z,x);r=L(x,z);j=np.floor(np.clip(y,0,.59)/.18);k=((a/(2*np.pi)*16+.5*(j%2))%1);k=np.minimum(k,1-k)*2*np.pi/16*r;return d+.014*np.exp(-(k/.012)**2)*(r>.7)
def to3(p,d):
    x,y,z=p.T;r=L(x,z);d=None
    for i in range(4):
        a=i*np.pi/2+np.pi/4;c,s=np.cos(a),np.sin(a);u=x*c+z*s;w=np.abs(-x*s+z*c);q=np.stack([u,y,w],1);e=tubo(q,[(.98,.58,0),(1.02,.95,0),(.78,1.55,0),(.70,2.10,0),(.74,2.60,0),(.50,3.05,0),(.14,3.22,0)],[.085,.075,.060,.052,.050,.045,.05],.02);e=np.maximum(e,w-.040);e=np.minimum(e,np.maximum(np.maximum(np.abs(u-.98)-.13,w-.11),np.abs(y-.62)-.05));e=np.minimum(e,np.maximum(np.abs(L(u-.86,y-1.12)-.12)-.018,w-.020));d=e if d is None else np.minimum(d,e)
    R=L(r,y-2.18);d=np.minimum(d,np.abs(R-.50)-.020+9*0*(y>9));g=np.abs(((np.arctan2(z,x)/(2*np.pi)*8+.5)%1)-.5)*2*np.pi/8*r;d2=np.maximum(np.abs(R-.51)-.030,np.minimum(g-.030,np.abs(y-2.18)-.040));d=np.minimum(np.maximum(d,-(np.maximum(np.maximum(R-.60,.40-R),-np.minimum(g-.030,np.abs(y-2.18)-.040)))) if 0 else np.minimum(d,d2),d2)
    for Y,Q in((1.12,.90),(3.02,.55)): d=np.minimum(d,np.maximum(np.abs(r-Q)-.018,np.abs(y-Y)-.035))
    T=perfil(y,[2.66,2.72,2.80,3.10,3.18,3.30,3.36,3.44,3.50,4.55],[.10,.16,.07,.07,.14,.14,.06,.09,.045,.004]);d=np.minimum(d,np.maximum(r-T,np.maximum(2.62-y,y-4.55))*.7);return np.minimum(d,np.maximum(r-perfil(y,[.58,.64,.78,1.2,1.6,1.68],[.34,.30,.14,.10,.13,.20]),np.maximum(.58-y,y-1.70))*.7)
tor=Pieza('te_torre',[Cuerpo([(-1.82,-.02,-1.82),(1.82,.64,1.82)],.0185,330,[to1,to2,des(1.2),paso_labra(1,.8,1.2)],NEGRA(11),pliegue=30),Cuerpo([(-1.12,.54,-1.12),(1.12,4.58,1.12)],.0150,1900,[to3,chapa(3)],cobre(s=15),pliegue=46,suelo=0,suelto=0)],largo=.8);tor.c[0].bajo=[0];tor.c[1].bajo=[0];tor.c[0].px=.55;tor.c[1].px=.42
# ---- yelmo del Sacristán, en el espacio de la cabeza: campana de cobre cerrada, con su rejilla, su costura de roblones y un aislador por cresta
def ye1(p,d):
    x,y,z=p.T;z=z-.022;r=L(x,z*.90);R=perfil(y,[-.115,-.10,-.075,-.02,.10,.18,.235,.265,.275],[.165,.172,.150,.128,.130,.116,.080,.045,.03]);d=np.maximum(r-R,np.maximum(-.115-y,y-.275))*.75
    T=perfil(y,[.26,.275,.285,.30,.312,.325,.337,.35,.36,.46],[.035,.050,.050,.028,.044,.044,.024,.034,.020,.002]);d=np.minimum(d,np.maximum(L(x,z)-T,np.maximum(.255-y,y-.46))*.7);c=np.maximum(np.abs(x)-.011-.010*sm(.20,.06,y),np.maximum(L(z*.90,(y-.06)*.62)-.146,-.04-y));return une(d,np.maximum(c,-z-.09),.008)
def ye2(p,d):
    x,y,z=p.T;z=z-.022;a=np.arctan2(z,x)-np.pi/2;X=a*.13;d=np.maximum(d,-np.maximum(np.maximum(np.abs(np.abs(X)-.052)-.034,np.abs(y-.105)-.0075),-z+.03))
    for i in range(-3,4):
        if i: d=np.maximum(d,-np.maximum(np.maximum(np.abs(X-i*.020)-.0052,np.abs(y-.015)-.038+.004*abs(i)),-z+.03))
    k=np.abs(((a/(2*np.pi)*22)%1)-.5)*2*np.pi/22*.15;e=L(k,(y+.088));d=np.where(e<.03,np.minimum(d,np.maximum(e-.0085,L(x,z*.9)-.172)),d);return d+.004*hor(y,[-.055,.165],.004)
yel=Pieza('te_yelmo',Cuerpo([(-.19,-.13,-.19),(.19,.48,.23)],.0040,560,[ye1,ye2,lambda p,d:d+.0012*ruido(p,40,3,3)+.0022*sm(.2,.6,ruido(p,16,2,4))],cobre('#7ab09a','#2c4c44','#8a5634',21,.6,.6),pliegue=48,suelo=0),largo=.12);yel.c[0].bajo=[0];yel.c[0].hondo=.016;yel.c[0].px=2.1
# ---- vara: 2,3 a lo largo de Y con la mano en el origen; tres aisladores de vidrio y horquilla con dos bolas y púa
def va1(p,d):
    x,y,z=p.T;r=L(x,z);d=np.maximum(r-perfil(y,[-.95,-.90,-.80,-.78,.80,.84,.90,1.20],[.004,.022,.024,.015,.015,.028,.018,.016]),np.maximum(-.95-y,y-1.20))*.8
    for s in(1,-1): d=np.minimum(d,tubo(p,[(0,1.10,0),(s*.085,1.14,0),(s*.115,1.24,0),(s*.085,1.36,0)],[.014,.014,.013,.012],.008));d=np.minimum(d,elip(p,(s*.085,1.385,0),(.032,.032,.032)))
    return np.minimum(d,cono(p,(0,1.18,0),(0,1.52,0),.017,.002))
def va2(p,d): x,y,z=p.T;t=((y-.915)/.062)%1;return np.maximum(L(x,z)-.022-.034*np.clip(np.sin(np.pi*np.clip(t*1.15,0,1)),0,1)**.6,np.abs(y-1.008)-.093)*.7
var=Pieza('te_vara',[Cuerpo([(-.17,-.97,-.06),(.17,1.54,.06)],.0062,300,[va1,lambda p,d:d-.003*np.abs(np.sin(np.arctan2(p[:,2],p[:,0])+p[:,1]*30))*(p[:,1]<.78)],cobre('#7fb29a','#33544b','#a06030',23,.35,.65),pliegue=50,suelo=0,suelto=0),Cuerpo([(-.07,.90,-.07),(.07,1.12,.07)],.0045,130,[va2],cvid,pliegue=60,suelo=0)],largo=.2);var.c[0].bajo=[0];var.c[0].px=.8;var.c[1].px=.6
PIEZAS=[yel,var,fal,buh,cha,pre,gar,pie,pal,bot,hoj,pil,chi,cam,car,laj,tor]
