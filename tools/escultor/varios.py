# Enseres: barril, saco, colmena, cera, lacre, cofre, cubo y tabla recta de cuarterón
from base import *
pol=lambda p:(np.arctan2(p[:,2],p[:,0]),L(p[:,0],p[:,2]))
def dos(f,g,cual): # mezcla dos colores según una máscara (madera y hierro en el mismo volumen)
    def h(P,N,ao,cx,cv): a,b=f(P,N,ao,cx,cv),g(P,N,ao,cx,cv);k=cual(P);return {q:np.where(k[:,None] if a[q].ndim>1 else k,b[q],a[q]) for q in a}
    return h
# barril: 1 panza, 2 duelas y tapa hundida, 3 aros, 4 golpes
def b_r(y): return .27+.075*np.sin(np.clip(y/.86,0,1)*np.pi)
def b1(p,d): a,r=pol(p);return np.maximum((r-b_r(p[:,1]))*.95,np.abs(p[:,1]-.43)-.43)
def b2(p,d):
    a,r=pol(p);k=(a/6.2832*15+.5)%1-.5;d=d+.016*sm(.10,.0,.5-np.abs(k))+.006*np.sin(np.floor(a/6.2832*15+.5)*9.1);h=p[:,1]
    d=np.maximum(d,-np.maximum(r-(b_r(h)-.035),np.abs(h-.87)-.045));t=np.abs((p[:,0]+.02)%.13-.065);return np.maximum(d,-np.maximum(np.maximum(r-.24,.058-t),.822-.012-h))
AR=(.09,.27,.60,.77)
def b3(p,d):
    a,r=pol(p)
    for y in AR: d=np.minimum(d,np.maximum(np.abs(p[:,1]-y-.004*np.sin(a*2+y*9))-.027,np.abs(r-b_r(p[:,1])-.004)-.014))
    return d
b4=lambda p,d:d+.006*ruido(p*np.float32([1,.4,1]),14,3,4)+.01*sm(.35,.6,ruido(p,5,2,9))
def esaro(P): a,r=pol(P);return np.any([np.abs(P[:,1]-y-.004*np.sin(a*2+y*9))<.031 for y in AR],0)&(r>b_r(P[:,1])+.003)
barril=Pieza('barril',Cuerpo([(-.40,-.03,-.40),(.40,.90,.40)],.0095,420,[b1,b2,b3,b4],dos(madera('#8a6a4c','#3e2c1e',s=4,gris=.2),hierro('#5c544e','#6a4228',4),esaro),pliegue=40,uv=lambda P,N,ax:np.stack([pol(P)[0]*.30,P[:,1]],1) if 0 else np.stack([np.where(ax==0,P[:,2],P[:,0]),np.where(ax==1,P[:,2],P[:,1])],1)),largo=.5)
# saco: masa caída, pliegues que salen de la atadura, costura y remiendo
def s1(p,d): q=p.copy();q[:,0]+=.05*p[:,1];return une(elip(q,(0,.20,0),(.27,.23,.22)),elip(q,(0,.42,0),(.13,.12,.11)),.16)
def s2(p,d): a,r=pol(p);y=p[:,1];k=sm(.10,.46,y);d=une(d,cono(p,(0,.50,0),(.03,.64,.01),.045,.10),.03);return d+.022*k*np.sin(a*9+2*np.sin(a*2))-.012*np.sin(a*4+y*7)*(1-k)
def s3(p,d): a,r=pol(p);d=np.minimum(d,L(np.maximum(r-.052,0)*0+r-.058,(p[:,1]-.515))-.014);return np.maximum(d,-(p[:,1]+.005))
s4=lambda p,d:d+.010*ruido(p,7,3,5)+.012*np.abs(ruido(p,3.4,2,8))
def c_saco(P,N,ao,cx,cv): n=ruido(P,6,4,3);c=mez(tono('#a08a62')[None],tono('#5a4830')[None],np.clip(.35-.5*n+.4*cv+.3*(1-ao),0,1))*(.3+.8*ao)[:,None];return sal(c,2,.95)
saco=Pieza('saco',Cuerpo([(-.36,-.03,-.30),(.36,.76,.30)],.0095,300,[s1,s2,s3,s4],c_saco,pliegue=70),largo=.5)
# colmena de paja: cordones enrollados, piquera y remate
def k1(p,d): a,r=pol(p);y=np.clip(p[:,1],0,.72);R=.30*np.sqrt(np.clip(1-(np.maximum(y-.16,0)/.56)**2.3,0,1))*(.93+.07*sm(0,.2,y));return np.maximum(np.maximum((r-R)*.72,p[:,1]-.71),-p[:,1])
def k2(p,d): a,r=pol(p);t=((p[:,1]+.055*a/6.2832)/.055)%1-.5;return d-.016*np.sqrt(np.clip(1-(2*t)**2,0,1))+.006
def k3(p,d): d=resta(d,elip(p,(0,.075,.29),(.055,.05,.14)),.012);d=une(d,np.abs(L(p[:,0]/1.1,p[:,1]-.075)-.058)*1-.012+np.maximum(np.abs(p[:,2]-.29)-.03,0)*9,.006);return une(d,cono(p,(0,.68,0),(.01,.78,0),.035,.02),.03)
k4=lambda p,d:d+.007*np.sin(pol(p)[0]*46+p[:,1]*60)*.5+.006*ruido(p,20,2,4)
def c_paja(P,N,ao,cx,cv): n=ruido(P,5,3,3);c=mez(tono('#c49a50')[None],tono('#6a4a1e')[None],np.clip(.3-.5*n+.55*cv+.4*(1-ao)-.2*cx,0,1))*(.3+.8*ao)[:,None];return sal(c,30,.95)
colmena=Pieza('colmena',Cuerpo([(-.36,-.03,-.36),(.36,.82,.36)],.0092,420,[k1,k2,k3,k4],c_paja,pliegue=60),largo=.4)
# cera: 1 vela, 2 borde derretido, 3 lágrimas que bajan y se engordan, 4 charco
def cera(nombre,s,h,R,tri,n=9,charco=1.9,res=None):
    r=al(s);G_=[(r.uniform(0,6.28),h*r.uniform(.35,.95),r.uniform(.16,.30)*R) for _ in range(n)];inc=r.normal(0,.02,2)
    def v1(p,d): y=p[:,1];rr=L(p[:,0]-inc[0]*y,p[:,2]-inc[1]*y);return corta(rr-R*(1.07-.12*y/h),np.abs(y-h/2)-h/2,R*.16)
    def v2(p,d): a,rr=pol(p);d=resta(d,elip(p,(inc[0]*h,h+R*.18,inc[1]*h),(R*.74,R*.42,R*.74)),R*.12);return np.maximum(d,p[:,1]-h*(1-.07*np.sin(a*2+s))+.0*rr)
    def v3(p,d):
        for a,l,w in G_:
            c,z=np.cos(a),np.sin(a);y0=h*(1-.07*np.sin(a*2+s))-R*.10;y1=max(h-l,R*.1);X=lambda y,k=1.0:(c*R*(1.05-.12*y/h)*k+inc[0]*y,y,z*R*(1.05-.12*y/h)*k+inc[1]*y);d=une(d,cono(p,X(y0),X(y1),w*.62,w*.80),R*.14);d=une(d,elip(p,X(y1,1.03),(w*1.15,w*1.5,w*1.15)),R*.10)
        return d
    def v4(p,d):
        if charco: a,rr=pol(p);b=R*charco*(.74+.20*np.sin(a*3+s)+.13*np.sin(a*5+2*s)+.07*np.sin(a*8));q=np.maximum(rr-b,0);d=une(d,L(q,np.maximum(p[:,1]-0,0)/.9)-R*.20*(1-.35*np.clip(rr/b,0,1)),R*.45)
        return np.maximum(d,-p[:,1]-.004)
    e=R*max(charco*1.25,1.5)
    def col(P,N,ao,cx,cv): n2=ruido(P/R,.8,3,s);f=sm(h*.35,h,P[:,1]);c=np.stack([(.62+.10*n2+.24*f)*(.45+.6*ao)*(1-.10*cv)]*3,1)*np.array([1,1-.10*(1-0),.94]);return sal(c,13,.42,0,.03+.10*f)
    return Pieza(nombre,Cuerpo([(-e,-.02,-e),(e,h+R*.3,e)],res or min(R/9,h/60) if h<R*9 else R/8,tri,[v1,v2,v3,v4],col,pliegue=70,suelo=1),largo=R*2.2)
def ch1(p,d):
    a,r=pol(p);b=.30+.07*np.sin(a*3+1)+.05*np.sin(a*5+2)+.03*np.sin(a*8);d=L(np.maximum(r-b,0),np.maximum(p[:,1],0))-.040*(1-.45*np.clip(r/b,0,1)**2)
    for q,R2,w in((.7,.44,.075),(2.6,.47,.055),(4.4,.45,.085),(5.5,.50,.04)): d=une(d,elip(p,(np.cos(q)*R2,0,np.sin(q)*R2),(w,.032,w)),.05)
    return d
charco=Pieza('charco',Cuerpo([(-.62,-.005,-.62),(.62,.08,.62)],.008,240,[ch1,lambda p,d:np.maximum(d,-p[:,1]),lambda p,d:d-.010*np.exp(-((pol(p)[1]-.22)/.03)**2),lambda p,d:d+.004*ruido(p,8,2,3)],lambda P,N,ao,cx,cv:sal(np.stack([.80*(.6+.4*ao)*(1+.12*ruido(P,6,2,2))]*3,1)*np.array([1,.90,.80]),13,.32,0,.02),pliegue=80,suelo=0,suelto=.0005,agr=3),largo=.2)
gotas=Pieza('gotas',Cuerpo([(-.62,-.005,-.62),(.62,.08,.62)],.008,84,[ch1,lambda p,d:np.maximum(d,-p[:,1])],charco.c[0].color,pliegue=80,suelo=0,suelto=.0005,agr=3),largo=.2)
# lacre: gota aplastada con el sello del Acreedor: balanza en hueco
def l1(p,d): x,y,z=p.T;a=np.arctan2(y,x);r=L(x,y);b=.105+.010*np.sin(a*3+1)+.008*np.sin(a*5)+.012*np.exp(-((a+1.5)/.35)**2);return L(np.maximum(r-b,0)*1.,np.maximum(np.abs(z),0))-.028
def l2(p,d): x,y,z=p.T;r=L(x,y);return resta(d,np.maximum(r-.082,.010-z),.006)
def l3(p,d):
    x,y,z=p.T;e=np.minimum(np.maximum(np.abs(x)-.006,np.abs(y)-.055),np.maximum(np.abs(y-.035)-.005,np.abs(x)-.052))
    for s in(1,-1): e=np.minimum(e,np.maximum(L(x-s*.045,y+.005)-.021,y+.005));e=np.minimum(e,np.maximum(np.abs(np.abs(x-s*.045)-(.038-y)*.42)-.003,np.maximum(y-.036,-y-.004)))
    return une(d,np.maximum(e,np.abs(z-.008)-.012),.004)
lacre=Pieza('lacre',Cuerpo([(-.16,-.17,-.012),(.16,.16,.045)],.0032,230,[l1,l2,l3,lambda p,d:une(np.maximum(d,-p[:,2]-.008),elip(p,(.012,-.135,.0),(.016,.026,.013)),.03)+.0014*ruido(p,22,2,3)],lambda P,N,ao,cx,cv:sal(np.stack([.42*(.45+.6*ao)*(1+.3*sm(.4,.8,cx))]*3,1)*np.array([.64,.64,.64]),13,.30,0,.02),pliegue=60,suelo=0),largo=.06)
# cofre: arca de tablas, tapa de tonel, herrajes y cerradura
def f1(p,d): x,y,z=p.T;return np.minimum(caja(p,(0,.29,0),(.475,.25,.30),.012),np.maximum(np.maximum(L((y-.55)*1.15,z)-.305,np.abs(x)-.485),.555-y))
def f2(p,d): x,y,z=p.T;t=np.abs((y+.02)%.13-.065);d=np.maximum(d,-np.maximum(.060-t,np.where(y<.54,-(d+.010),1)));b=np.arctan2((y-.55),z)*.30;t=np.abs((b+.01)%.118-.059);d=np.maximum(d,-np.maximum(.054-t,np.where(y>.56,-(d+.010),1)));return np.maximum(d,-np.maximum(np.abs(y-.55)-.007,-(d+.02)))
def ft(P): x,y,z=P.T;return (np.abs(np.abs(x)-.34)<.045)|((np.abs(x)>.445)&((np.abs(np.abs(z)-.27)<.05)|(np.abs(y-.07)<.03)))|((np.abs(x)<.075)&(np.abs(y-.52)<.10)&(z>.25))|((np.abs(y-.505)<.022))
def f3(p,d): # flejes
    k=ft(p);x,y,z=p.T;d0=f1(p,None);d=np.where(k,np.minimum(d,d0-.014),d)
    for sx in(-.34,.34):
        for yy in(.12,.28,.42): d=une(d,elip(p,(sx,yy,.315),(.016,.016,.012)),.004)
    d=resta(d,np.minimum(L(x,y-.52)-.013,np.maximum(np.abs(x)-.006,np.abs(y-.495)-.022))+np.where(z>.27,0,1),.002);return une(d,np.maximum(np.maximum(np.abs(np.abs(x)-.40)-.06,y-.05),np.maximum(-y,np.abs(z)-.29)),.01)
def banda(p):
    x,y,z=p.T;a=np.abs(np.abs(x)-.34)-.045;b=np.maximum(np.maximum(.44-np.abs(x),np.abs(np.abs(z)-.265)-.05),y-.56);c=np.maximum(np.maximum(np.abs(x)-.075,np.abs(y-.52)-.10),.2-z);e=np.maximum(np.abs(y-.505)-.022,-9);f=np.maximum(np.abs(y-.07)-.03,.40-np.abs(x));return np.minimum(np.minimum(np.minimum(a,b),np.minimum(c,e)),f)
def g1(p,d): return np.maximum(np.maximum(f1(p,None)-.015,banda(p)),-(f1(p,None)+.012))
def g2(p,d):
    x,y,z=p.T
    for sx in(-.34,.34):
        for yy in(.12,.28,.42): d=une(d,elip(p,(sx,yy,.318),(.020,.020,.014)),.004)
    return resta(d,np.minimum(L(x,y-.53)-.016,np.maximum(np.abs(x)-.008,np.abs(y-.50)-.026))+np.where(z>.27,0,1),.002)
B_=[(-.53,-.02,-.36),(.53,.90,.36)]
cofre=Pieza('cofre',[Cuerpo(B_,.0098,560,[f1,f2,lambda p,d:d+.005*ruido(p*np.float32([.4,1,1]),13,3,4)+.008*sm(.35,.6,ruido(p,6,2,8))],madera('#7a5a3e','#36251a',s=6,gris=.1),pliegue=36),Cuerpo(B_,.0075,760,[g1,g2,lambda p,d:d+.003*ruido(p,16,3,4)],hierro('#7c736a','#70462a',6),pliegue=40,agr=3,suelto=.0001)],largo=.5)
# cubo de duelas con asa
def u1(p,d): a,r=pol(p);y=p[:,1];R=.17+.06*y/.36;return np.maximum(np.maximum(np.abs(r-R)-.018,np.abs(y-.18)-.18)*1,-9)
def u2(p,d): a,r=pol(p);y=p[:,1];d=np.minimum(d,np.maximum(r-.18,np.abs(y-.03)-.02));k=np.abs((a/6.2832*12)%1-.5);d=d+.010*sm(.42,.5,k);return np.minimum(d,np.maximum(np.maximum(np.abs(np.abs(p[:,0])-.225)-.02,np.abs(p[:,2])-.035),np.abs(y-.36)-.05))
def u3(p,d):
    a,r=pol(p)
    for y in(.08,.28): d=np.minimum(d,np.maximum(np.abs(p[:,1]-y)-.017,np.abs(r-(.17+.06*y/.36)-.017)-.010))
    x,y,z=p.T;return np.minimum(d,L(L(x,(y-.37)*1.0)-.225,z)-.010+np.where(y>.37,0,1)*.2)
cubo=Pieza('cubo',Cuerpo([(-.27,-.01,-.27),(.27,.63,.27)],.0075,420,[u1,u2,u3,lambda p,d:d+.004*ruido(p,14,2,4)],dos(madera('#86684a','#3c2a1c',s=9),hierro('#5c544e','#6a4228',9),lambda P:((np.abs(P[:,1]-.08)<.02)|(np.abs(P[:,1]-.28)<.02)|(P[:,1]>.42))&(pol(P)[1]>.0)),pliegue=40),largo=.35)
# tabla recta: para cuarterones, cajones y puertas
def t1(p,d): return caja(p,(0,.5,0),(.10,.497,.022),.004)
tabla=Pieza('tabla4',Cuerpo([(-.12,-.02,-.035),(.12,1.02,.035)],.0062,44,[t1,lambda p,d:d+.012*sm(.35,.6,ruido(p,5,2,3)),lambda p,d:np.maximum(d,np.abs(p[:,1]-.5)-.485+.02*ruido(p*np.float32([1,0,1]),22,2,4)),lambda p,d:d+.0025*ruido(p*np.float32([1,.12,1]),40,2,5)],madera('#8d8578','#4f473c',s=7,gris=.25),pliegue=34,suelo=0,agr=2),largo=.2,kit=2)
PIEZAS=[saco,cera('vela1',3,.62,.085,120,8),cera('vela2',8,.30,.10,104,8,2.2),cera('vela3',14,.95,.075,130,10,1.7),cera('cirio',21,2.1,.36,620,15,1.75,.024),charco,gotas,lacre,cofre]
