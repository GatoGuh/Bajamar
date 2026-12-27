# El gigante del Osario a medio montar: torso, cráneo con su mandíbula, húmero y antebrazo con la mano. Hueso viejo y ocre, con ataduras de soga y grapas de hierro de quien lo estaba armando
from base import *
def hueso(s=1,A='#d9c39a',B='#7a5f3e',C='#3e2c1c'):
    a,b,c=tono(A),tono(B),tono(C)
    def f(P,N,ao,cx,cv):
        n=ruido(P,1.6,4,s);n2=ruido(P*np.float32([3,.6,3]),2.2,3,s+3);q=mez(a[None],b[None],np.clip(.28-.6*n+.45*n2+.6*cv+.4*(1-ao),0,1));q=mez(q,c[None],np.clip(sm(.02,.0,np.abs(ruido(P*np.float32([2.2,.55,2.2]),1.7,4,s+6)))*.55+sm(.3,.62,n+.5*cv)*.4,0,1));q=q*(1+.35*sm(.4,.85,cx))[:,None];return sal(q*(.26+.84*ao**1.15)[:,None],30,.72)
    return f
grieta=lambda s=1,k=1,f=1.:lambda p,d:d+k*(.012*np.exp(-(ruido(p*np.float32([2.2,.55,2.2])*f,1.7,4,s+6)/.018)**2)+.007*ruido(p*f,7,3,s)+.014*sm(.2,.6,ruido(p*f,3,3,s+2)))
poro=lambda s=1,f=1.:lambda p,d:d+.010*sm(.33,.12,celda(p,9*f,s)[:,0])*sm(-.1,.3,ruido(p*f,1.6,2,s+4))
ROPE=lambda:madera('#8a7048','#4a3820',id=12,s=3,gris=0,cl=1.3)
# ---- torso, 3,6 de ancho y 4,1 de alto, sentado en el suelo por la cadera (enterrada). Mira a +z
SP=[(0,-.2,-.35),(0,.6,-.42),(0,1.4,-.55),(0,2.2,-.60),(0,3.0,-.48),(0,3.7,-.22),(0,4.05,-.05)]
def to1(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);s=np.interp(y,[a[1] for a in SP],[a[2] for a in SP]);k=np.abs(((y+.2)/.43)%1-.5)*2;R=.19+.07*k**2-.02;d=np.maximum((L(x,z-s)-R)*.85,np.maximum(-.25-y,y-4.1));j=((y+.2)/.43)%1;pr=np.maximum(np.maximum(np.abs(x)-.055,np.abs(z-s+.30)-.20),np.abs(j-.5)*.43-.10);d=une(d,pr,.05);tr=np.maximum(np.maximum(np.abs(z-s+.08)-.05,X-.42),np.abs(j-.5)*.43-.055);return une(d,tr,.05)
RI=[(3.42,.70,.62,.20),(3.12,1.05,.90,.30),(2.76,1.28,1.10,.42),(2.38,1.42,1.20,.52),(1.98,1.44,1.16,.60),(1.60,1.32,.92,.60)]
def costi(q,i,falta=0):
    y0,rx,rz,cae=RI[i];z0=np.interp(y0,[a[1] for a in SP],[a[2] for a in SP]);T=np.linspace(0,1,8);e=[]
    for t in T: a=-np.pi/2+t*np.pi*.93;e.append((rx*np.cos(a)*1.0+.04,y0+.16*np.sin(t*3)-cae*t**1.4,z0+.10+rz*(np.sin(a)+1)*.86))
    e=e[:8-falta];R=list(np.interp(np.linspace(0,1,len(e)),[0,.15,.6,1],[.085,.095,.080,.060 if not falta else .03]));return tubo(q,e,R,.02)
def to2(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);P_=None
    for i in range(6):
        e=np.where(x>0,costi(q,i,3 if i==4 else 0),costi(q,i,2 if i==2 else (4 if i==5 else 0)));d=une(d,e,.05)
    es=np.maximum(tubo(p,[(0,3.22,.62),(0,2.7,1.36),(0,2.05,1.62),(0,1.62,1.52)],[.15,.17,.15,.05],.05),-9);return une(d,es,.07)
def to3(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);d=une(d,tubo(q,[(.10,3.36,.60),(.62,3.62,.52),(1.12,3.60,.18),(1.55,3.52,-.12)],[.11,.085,.085,.12],.03),.05)
    n=np.float32([.30,.12,-1]);n/=np.linalg.norm(n);c=np.float32([1.02,3.02,-.78]);r=q-c;h=np.abs(r@n)-.045;u=r[:,0];v=r[:,1];t=np.maximum.reduce([v-.52,-(v+.95+.0*u)-.0,-(u*.92+v*.38)-.36,(u*.86+v*.42)-.50]);d=une(d,np.maximum(h,t)*.8,.05);d=une(d,tubo(q,[(.62,3.30,-.92),(1.10,3.46,-.62),(1.58,3.50,-.22)],[.05,.07,.12],.03),.05);d=une(d,elip(q,(1.60,3.42,-.12),(.17,.24,.20)),.06)
    pe=np.maximum(np.abs(L(X*.72,(y+.05)*.9)-.72)-.15,np.abs(z+.20)-.34+.3*np.clip(y,0,1));return une(d,np.maximum(pe,-y-.25),.08)
def so1(p,d):
    x,y,z=p.T;s=np.interp(y,[a[1] for a in SP],[a[2] for a in SP]);e=None
    for Y in(1.02,2.62): r=L(x,z-s)-.265;k=np.abs(((y-Y+.10*x)/.055)%1-.5)*.055;f=np.maximum(L(r,k)-.026,np.abs(y-Y+.10*x)-.11);e=f if e is None else np.minimum(e,f)
    for Y,X_,Z in((3.52,1.28,.05),(3.50,-1.30,.03)): c=np.float32([X_,Y,Z]);r=L((y-Y),(z-Z))-.14;k=np.abs(((x-X_)/.055)%1-.5)*.055;e=np.minimum(e,np.maximum(L(r,k)-.026,np.abs(x-X_)-.11))
    e=np.minimum(e,tubo(p,[(1.30,3.40,.14),(1.34,2.95,.24),(1.26,2.55,.18)],[.024,.024,.028],.01));return np.minimum(e,tubo(p,[(-.10,2.60,-.30),(-.30,2.2,-.22),(-.22,1.9,-.18)],[.022,.022,.030],.01))
tor=Pieza('gi_torso',[Cuerpo([(-1.95,-.28,-1.35),(1.95,4.15,1.95)],.0265,2600,[to1,to2,to3,grieta(4,1.4),poro(4)],hueso(4),pliegue=62,agr=4),Cuerpo([(-1.55,.8,-1.0),(1.55,3.75,.36)],.0165,420,[so1,lambda p,d:d+.006*np.sin((p@np.float32([60,60,60])))],ROPE(),pliegue=70,suelo=0,suelto=0)],largo=1.2);tor.c[0].bajo=[0,1,2];tor.c[1].bajo=[0];tor.c[0].px=.50;tor.c[1].px=.4;tor.c[0].hondo=.08
# ---- cráneo de 1,6 de alto, la nuca en z=-.6 y la base del cuello en el origen. Corona partida, pómulos anchos y colmillos cortos
def cr1(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);d=elip(p,(0,1.00,-.06),(.56,.60,.68));d=une(d,elip(p,(0,.72,.34),(.42,.42,.40)),.14);d=une(d,tubo(q,[(.10,.98,.66),(.34,1.00,.60),(.50,.90,.40)],[.09,.095,.08],.04),.07);d=une(d,tubo(q,[(.20,.62,.60),(.42,.66,.44),(.52,.72,.12)],[.10,.10,.06],.04),.07);d=une(d,elip(p,(0,.44,.52),(.27,.20,.24)),.08);d=une(d,elip(p,(0,.30,-.18),(.22,.18,.24)),.12);return resta(d,elip(q,(.60,.92,.12),(.12,.28,.30)),.12)
def cr2(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);d=resta(d,elip(q,(.215,.785,.72),(.185,.150,.40)),.04);d=resta(d,elip(p,(0,.60,.82),(.090,.145,.26))+.03*(np.abs(x)<.02),.04);d=np.maximum(d,-np.maximum(np.maximum(X-.20,np.abs(y-.36)-.035),.25-z))
    for i in range(5):
        a=(i+.5)*.23;c=(.245*np.sin(a),.345,.50+.235*np.cos(a));h=.10 if i!=2 else .17
        d=une(d,np.maximum(elip(q,(c[0],c[1]-.04,c[2]),(.036,h*.75,.036)),-9),.008)
    return d
def cr3(p,d): # corona hundida de un golpe y sutura
    x,y,z=p.T;r=L(x-.20,z+.05);d=np.maximum(d,-np.maximum(np.minimum(y-1.44-.30*(r>.26)+.5*np.abs(r-.0)*0,.0)*0+(.23-r)*-1-.05*ruido(p,6,3,3),1.30-y));return d+.018*np.exp(-((x+.05*np.sin(z*22)+.02)/.014)**2)*(y>1.2)+.014*np.exp(-((z-.18-.05*np.sin(x*24))/.014)**2)*(y>1.15)
cra=Pieza('gi_craneo',Cuerpo([(-.68,.05,-.82),(.68,1.66,.98)],.0135,1500,[cr1,cr2,cr3,grieta(7,.8,1.5),poro(7,1.4)],hueso(7,'#dcc8a2'),pliegue=60,suelo=0,agr=4),largo=.5);cra.c[0].bajo=[0,1,2];cra.c[0].px=.85
# mandíbula: gira en las orejas (0,.62,.05)
def ma1(p,d):
    x,y,z=p.T;X=np.abs(x);q=np.stack([X,y,z],1);d=tubo(q,[(.47,.64,.08),(.44,.36,.10),(.37,.16,.26),(.20,.09,.58),(0,.10,.70)],[.055,.095,.095,.095,.105],.04)
    for i in range(5): a=(i+.5)*.23;h=.10 if i!=2 else .15;d=une(d,elip(q,(.235*np.sin(a),.205,.47+.225*np.cos(a)),(.034,h*.75,.034)),.008)
    return d
man=Pieza('gi_mandi',Cuerpo([(-.60,-.03,-.06),(.60,.74,.86)],.0115,560,[ma1,grieta(9,.7,1.5),poro(9,1.4)],hueso(9,'#d4bd92'),pliegue=60,suelo=0),largo=.35);man.c[0].bajo=[0];man.c[0].px=.8
# ---- húmero, 2,2 colgando de la cabeza (origen) hacia -y
def hm1(p,d):
    x,y,z=p.T;R=perfil_(y,[-2.25,-2.1,-1.85,-1.2,-.6,-.3,0,.1],[.10,.17,.135,.105,.115,.15,.12,.05]);d=np.maximum((L(x+.05*np.sin(y*1.4),z)-R)*.85,np.maximum(-2.2-y,y-.02));d=une(d,elip(p,(.04,.0,.03),(.235,.225,.235)),.08);d=une(d,elip(p,(-.17,-.10,.0),(.13,.17,.15)),.06)
    for s,r in((1,.17),(-1,.20)): d=une(d,cil(p,(s*.15,-2.17,0),r,.085,0)-.03,.05)
    return resta(d,elip(p,(0,-2.0,-.18),(.13,.17,.08)),.05)
perfil_=lambda y,Y,R:np.interp(y,Y,R)
hum=Pieza('gi_humero',Cuerpo([(-.44,-2.46,-.36),(.44,.30,.36)],.0150,520,[hm1,grieta(12,1.),poro(12,1.2)],hueso(12),pliegue=62,suelo=0),largo=.5);hum.c[0].bajo=[0];hum.c[0].px=.8
# ---- antebrazo y mano entreabierta, del codo (origen) a -y: cúbito, radio, carpo y cinco dedos de tres falanges
def ce1(p,d):
    d=tubo(p,[(.10,.12,-.04),(.13,-.8,-.03),(.09,-1.95,0)],[.15,.085,.10],.03);d=une(d,elip(p,(.08,.12,-.12),(.13,.17,.12)),.05);d=une(d,tubo(p,[(-.13,-.02,.05),(-.17,-1.0,.06),(-.10,-1.98,.02)],[.105,.080,.135],.03),.03);return une(d,elip(p,(0,-2.14,0),(.25,.16,.12))+.02*np.abs(ruido(p,6,2,3)),.05)
def ce2(p,d):
    for i in range(4):
        x0=-.21+.14*i;l=[.95,1.08,1.02,.82][i];a=(x0,-2.22,.01);b=(x0*1.5,-2.70,.03);g=(x0*1.65,-2.70-.36*l,.16);h=(x0*1.6,-2.70-.56*l,.36);k=(x0*1.5,-2.70-.62*l,.55)
        for A,B,R in((a,b,.060),(b,g,.054),(g,h,.046),(h,k,.036)): A_,B_=np.float32(A),np.float32(B);t=np.clip(((p-A_)@(B_-A_))/((B_-A_)@(B_-A_)),0,1);r=R*(.72+.55*(2*np.abs(t-.5))**2.2);d=une(d,np.linalg.norm(p-A_-t[:,None]*(B_-A_),axis=1)-r,.012)
    for A,B,R in(((.20,-2.14,.04),(.42,-2.42,.16),.065),((.42,-2.42,.16),(.50,-2.70,.32),.054),((.50,-2.70,.32),(.46,-2.88,.50),.042)): A_,B_=np.float32(A),np.float32(B);t=np.clip(((p-A_)@(B_-A_))/((B_-A_)@(B_-A_)),0,1);r=R*(.72+.55*(2*np.abs(t-.5))**2.2);d=une(d,np.linalg.norm(p-A_-t[:,None]*(B_-A_),axis=1)-r,.012)
    return d
ante=Pieza('gi_ante',Cuerpo([(-.55,-3.50,-.30),(.66,.36,.68)],.0150,1500,[ce1,ce2,grieta(15,.8,1.3),poro(15,1.4)],hueso(15),pliegue=62,suelo=0,suelto=0,agr=4),largo=.4);ante.c[0].bajo=[0,1];ante.c[0].px=.75
PIEZAS=[tor,cra,man,hum,ante]
