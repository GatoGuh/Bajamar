# Enseres y muebles esculpidos: armario, reloj de caja, mesa, silla, tinaja, caldero, linterna, eslabón y muro de osario. Todos con el detalle horneado (horno.py)
from base import *
from obra import paso_fibra,paso_labra,fino,anade
from marmol import perfil,cuad,ORO,romano
from reloj import pol
from tumbas import m_cal,r_cal,hueso
from rocas import tinte
B3=lambda p,c,h:np.max(np.abs(p-np.float32(c))-np.float32(h),1)
def rev(y,Y,R): return np.interp(y,Y,R)
NOG=lambda s:madera('#7a4c2e','#2c180d',s=s,gris=.08,cl=1.5)
def torn(p,x,z,y0,y1,r,rx=0):
    """pata torneada: bola, copa y anillos"""
    y=p[:,1];t=np.clip((y-y0)/(y1-y0),0,1);R=r*rev(t,[0,.06,.10,.16,.20,.24,.50,.74,.78,.82,.86,1],[.7,1.05,.7,.6,1.,.62,.95,.62,1.05,.65,1.1,1.1]);return np.maximum((L(p[:,0]-x,p[:,2]-z)-R)*.7,np.maximum(y0-y,y-y1))
# ---- armario de dos hojas, 1,25 × 2,05: 1 caja, zócalo y cornisa, 2 hojas con cuarterones de arco, 3 herrajes, juntas y veta
def am1(p,d): x,y,z=p.T;o=rev(y,[0,.10,.105,.14,.18,.19,1.80,1.81,1.86,1.92,1.94,2.0,2.02],[-.02,-.02,.045,.045,.02,0,0,.02,.03,.07,.095,.095,.07]);d=np.maximum(np.maximum(np.abs(x)-.56-o,np.abs(z)-.25-o)*.8,np.maximum(-y,y-2.02));return np.maximum(d,-np.maximum(.105-(.10-y)*0-1,1)*0+np.maximum(np.maximum(d,-9),-np.maximum(np.maximum(np.abs(x)-.40,y-.085),-9)))
def am2(p,d):
    x,y,z=p.T;X=np.abs(np.abs(x)-.275)
    d=np.maximum(d,-np.maximum(np.maximum(np.abs(np.abs(x)-.275)-.262,np.abs(y-1.0)-.79),.243-z)*1.)if 0 else d
    for cy,h,a in((.52,.22,0),(1.26,.42,1)):
        t=np.abs(y-cy)-h if not a else np.maximum(cy-h-y,y-(cy+h-.11)-.11*np.sqrt(np.clip(1-(X/.2)**2,0,1)));m=np.maximum(X-.20,t);d=np.maximum(d,-np.maximum(m,.225-z));d=une(d,np.maximum(np.maximum(m+.035,-9),z-.225-.030*sm(.0,.05,-(m+.035)))*1.,.004)*1. if 0 else np.minimum(d,np.maximum(np.maximum(m+.03,(z-.225-.55*np.clip(-(m+.03),0,.045))*.85),.15-z))
    j=np.exp(-(x/.007)**2)+np.exp(-((np.abs(x)-.535)/.006)**2);return d+.018*j*((y>.20)&(y<1.79)&(z>.2))
def am3(p,d):
    x,y,z=p.T;t=np.abs(((x+.02)/.19)%1-.5)*.19;d=d+.008*np.exp(-((.095-t)/.006)**2)*(z<.2)
    for yy in(.36,1.62): d=d-.006*(np.abs(np.abs(x)-.50)<.075)*(np.abs(y-yy)<.022)*(z>.22)
    return d+.0016*ruido(p*np.float32([1,.09,1]),46,3,4)+.004*sm(.3,.6,ruido(p,6,2,3))
def am4(p,d):
    d=None
    for s in(1,-1): e=np.minimum(np.maximum(elip(p,(s*.055,1.02,.262),(.018,.052,.012)),-9),L(L((p[:,0]-s*.055)*1.,p[:,1]-.975)-.030,p[:,2]-.282)-.0085);d=e if d is None else np.minimum(d,e)
    for s in(1,-1):
        for yy in(.36,1.62): d=np.minimum(d,np.maximum(np.maximum(np.abs(p[:,0]-s*.47)-.085,np.abs(p[:,1]-yy)-.018*(1+.6*np.cos((p[:,0]-s*.47)*40))),np.abs(p[:,2]-.257)-.008))
    return d
FI=hierro('#6a5a48','#5a3420',3)
arm=Pieza('e_armario',[Cuerpo([(-.68,-.02,-.37),(.68,2.05,.37)],.0115,300,[am1,am2,am3],NOG(3),pliegue=36),Cuerpo([(-.6,.28,.23),(.6,1.70,.32)],.0062,130,[am4],FI,pliegue=50,suelto=0,suelo=0)],largo=.4)
# ---- reloj de caja, 2,1 m: 1 basamento, caja y capilla con frontón partido, 2 puerta con cuarterón, columnillas y esfera, 3 veta. Esfera de marfil con sus horas aparte
def rl1(p,d):
    x,y,z=p.T;o=rev(y,[0,.05,.055,.09,.10,.46,.47,.53,.58,1.34,1.38,1.44,1.45,1.78,1.79,1.84],[.225,.225,.24,.24,.215,.215,.235,.235,.165,.165,.20,.23,.21,.21,.24,.255]);d=np.maximum(np.maximum(np.abs(x)-o,np.abs(z)-o*.66)*.8,np.maximum(-y,y-1.84));f=np.maximum(np.maximum(y-(1.86+.20*np.exp(-((np.abs(x)-.10)/.085)**2)-.20*(np.abs(x)<.035)),1.80-y),np.maximum(np.abs(x)-.235,np.abs(z)-.13))*.8;return np.minimum(d,f)
def rl2(p,d):
    x,y,z=p.T;t=np.maximum(np.abs(x)-.105,np.maximum(.66-y,y-1.16-.07*np.sqrt(np.clip(1-(x/.105)**2,0,1))));d=np.maximum(d,-np.maximum(t,.092-z));d=np.minimum(d,np.maximum(np.maximum(t+.022,.05-z),z-.092-.5*np.clip(-(t+.022),0,.03)));d=np.maximum(d,-np.maximum(L(x,y-1.615)-.145,.125-z))
    for s in(1,-1): d=np.minimum(d,torn(p,s*.19,.135,1.45,1.79,.017))
    m=np.maximum(np.abs(x)-.15,np.abs(y-.28)-.12);d=np.maximum(d,-np.maximum(m,.128-z));d=np.minimum(d,np.maximum(np.maximum(m+.02,.05-z),z-.128-.5*np.clip(-(m+.02),0,.025)));return une(d,elip(p,(0,1.93,.10),(.03,.045,.03)),.01)
def es_(p,d): x,y,z=p.T;return np.maximum(L(x,y-1.615)-.143,np.abs(z-.128)-.008)
def c_es(P,N,ao,cx,cv):
    x,y=P[:,0],P[:,1]-1.615;r=L(x,y);a=np.arctan2(y,x);m=np.zeros(len(P))
    for k in range(12): b=np.pi/2-k*np.pi/6;u=-(x*np.sin(b)-y*np.cos(b));v=x*np.cos(b)+y*np.sin(b)-.108;m=np.maximum(m,(romano(-u*-1,v,['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][k],.030,.09)<0)*1.)
    for b,l,w in((2.35,.072,.0065),(1.15,.10,.0045)): u=x*np.cos(b)+y*np.sin(b);v=np.abs(-x*np.sin(b)+y*np.cos(b));m=np.maximum(m,((u>-.015)&(u<l)&(v<w*(1.2-u/l*.8)+.002))*1.)
    m=np.maximum(m,(np.abs(r-.130)<.0018)|(np.abs(r-.084)<.0014)|(r<.009));c=mez(tono('#c4b48c')[None],tono('#6d5a3a')[None],np.clip(.2-.6*ruido(P,9,3,2)+1.2*sm(.10,.145,r)*.5,0,1));return sal(mez(c,tono('#150f0b')[None],m*.94)*(.5+.5*ao)[:,None],13,.5)
rel=Pieza('e_reloj',[Cuerpo([(-.28,-.02,-.19),(.28,2.10,.20)],.0088,420,[rl1,rl2,am3],NOG(7),pliegue=38),Cuerpo([(-.16,1.45,.10),(.16,1.78,.15)],.006,34,[es_],c_es,pliegue=36,suelo=0)],largo=.3)
# ---- mesa de patas torneadas con travesaño, 1,2 × ,78 × ,72
def me1(p,d):
    x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x)-.60,np.abs(z)-.36)+.012*np.clip((y-.775)/.01,0,1),np.abs(y-.762)-.022);d=np.minimum(d,np.maximum(np.maximum(np.maximum(np.abs(np.abs(x)-.50)-.016,np.abs(z)-.27)*1,-9),np.abs(y-.685)-.058));d=np.minimum(d,np.maximum(np.maximum(np.abs(np.abs(z)-.27)-.016,np.abs(x)-.50),np.abs(y-.685)-.058+.02*np.cos(x*12)))
    for a in(-.50,.50):
        for b in(-.27,.27): d=np.minimum(d,torn(p,a,b,0,.74,.042))
    for a in(-.5,.5): d=np.minimum(d,B3(p,(a,.13,0),(.020,.022,.27)))
    return np.minimum(d,B3(p,(0,.13,0),(.5,.022,.020)))
me2=lambda p,d:d+.007*np.exp(-((((p[:,2]+.36)/.18+.5)%1-.5)*.18/.0045)**2)*(p[:,1]>.735)
vx=lambda p,d:d+.0016*ruido(p*np.float32([.09,1,1]),46,3,4)+.004*sm(.3,.6,ruido(p,6,2,3))
mesa=Pieza('e_mesa',Cuerpo([(-.64,-.02,-.40),(.64,.80,.40)],.0085,760,[me1,me2,vx],madera('#86603e','#3a2414',s=5,gris=.12,cl=1.5),pliegue=40),largo=.35)
# ---- silla de respaldo calado
def si1(p,d):
    x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x)-.215+.03*np.clip((z+.2)/-.4+.5,0,1)*0,np.abs(z)-.205),np.abs(y-.445)-.018)
    for s in(1,-1): d=np.minimum(d,torn(p,s*.175,.165,0,.43,.026));q=p-np.stack([0*y,0*y,-.09*np.clip((y-.44)/.6,0,1)**1.3-.0*y],1);d=np.minimum(d,torn(q,s*.185,-.175,0,1.06,.025));d=np.minimum(d,cono(p,(s*.178,.17,.165),(s*.183,.17,-.175),.012,.012))
    q=p-np.stack([0*y,0*y,-.09*np.clip((y-.44)/.6,0,1)**1.3],1);d=np.minimum(d,cono(p,(-.18,.23,.165),(.18,.23,.165),.013,.013));X=q[:,0]
    d=np.minimum(d,np.maximum(np.maximum(np.abs(X)-.185,np.abs(q[:,2]+.175)-.012),np.abs(y-.95-.03*np.cos(X*8.5))-.048));d=np.minimum(d,np.maximum(np.maximum(np.abs(X)-.185,np.abs(q[:,2]+.175)-.011),np.abs(y-.60)-.022));h=np.maximum(np.maximum(np.abs(X)-.055-.022*np.cos((y-.6)*22),np.abs(q[:,2]+.175)-.009),np.abs(y-.76)-.16);return np.minimum(d,h)
silla=Pieza('e_silla',Cuerpo([(-.24,-.02,-.31),(.24,1.10,.24)],.0066,520,[si1,lambda p,d:d-.010*sm(.02,.0,np.abs(L(p[:,0],p[:,2]-.02)-.13)-.0)*(p[:,1]>.455)*(p[:,1]<.5),am3],madera('#80573a','#38210f',s=9,gris=.1,cl=1.5),pliegue=42),largo=.25)
# ---- tinaja de barro de 1,7 (el mismo perfil que las de la misión): 1 torno, 2 asas y cordón, 3 huellas de dedos, desconchones y chorretones
PF=np.array([[0,.30],[.06,.36],[.25,.55],[.55,.74],[.85,.80],[1.1,.74],[1.34,.55],[1.48,.40],[1.56,.37],[1.66,.42],[1.70,.47]])
from scipy.interpolate import PchipInterpolator as _P
_pf=_P(PF[:,0],PF[:,1])
def tj1(p,d): x,y,z=p.T;r=L(x,z);R=_pf(np.clip(y,0,1.7)).astype(np.float32);d=np.maximum((r-R)*.62,np.maximum(-y,y-1.71));return np.maximum(d,-np.maximum((r-R+.06)*.62,1.42-y))
def tj2(p,d):
    y=p[:,1]
    for s in(1,-1): d=une(d,tubo(p,[(s*.41,1.50,0),(s*.58,1.545,0),(s*.725,1.42,0),(s*.735,1.25,0),(s*.66,1.10,0)],[.058,.050,.050,.052,.066],.02),.05);d=une(d,elip(p,(s*.665,1.07,0),(.05,.075,.075)),.04)
    a,r=np.arctan2(p[:,2],p[:,0]),L(p[:,0],p[:,2]);d=une(d,L(r-.735,(y-1.10))-.026-.010*np.sin(a*46),.02);return une(d,L(r-.50,y-1.40)-.016,.012)
def tj3(p,d): y=p[:,1];r=L(p[:,0],p[:,2]);n=ruido(p,3.4,4,5);d=d+.0065*np.sin(y*95+2*n)*sm(.05,.2,y)*sm(1.05,.95,y)+.004*np.sin(y*150)*sm(1.12,1.18,y)*sm(1.5,1.4,y);return d+.012*sm(.30,.36,n)+.003*ruido(p,20,3,3)
def c_ba(P,N,ao,cx,cv): n=ruido(P,3.4,4,5);y=P[:,1];b=mez(tono('#a05a33')[None],tono('#5e2f1a')[None],np.clip(.35-.9*ruido(P,2.2,3,8)+.4*cv+.25*np.sin(y*9+n*5),0,1));b=mez(b,tono('#d09a68')[None],sm(.29,.34,n)*.8);e=sm(1.18,1.32,y+.14*ruido(P*np.float32([1,.15,1]),7,3,4)+.10*np.sin(np.arctan2(P[:,2],P[:,0])*7));b=mez(b,tono('#4c5a48')[None],e*.62);b=mez(b,tono('#cfc6b4')[None],sm(.18,.5,ruido(P,4.5,4,12)+.45*sm(.35,0,y))*.55);return sal(b*(1+.35*sm(.4,.8,cx))[:,None]*(.3+.8*ao)[:,None],21,.82-.35*e)
tin=Pieza('e_tinaja',Cuerpo([(-.84,-.02,-.84),(.84,1.74,.84)],.0145,560,[tj1,tj2,tj3],c_ba,pliegue=60),largo=.6)
# ---- caldero de cobre, 1,28 de radio y ,9 de alto (y=0 en la panza): 1 cuenco batido, 2 aros roblonados, labio y asas, 3 martillado
def cd1(p,d): x,y,z=p.T;r=L(x,z);R=rev(y,[0,.08,.25,.45,.7,.82,.86,.90],[.62,.86,1.08,1.18,1.17,1.18,1.26,1.27]);d=np.maximum((r-R)*.7,np.maximum(-y,y-.90));return np.maximum(d,-np.maximum((r-1.13)*1.,.70-y))
def cd2(p,d):
    x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);d=une(d,L(r-1.255,y-.885)-.040,.01)
    for yy,R in((.36,1.145),(.66,1.18)):
        d=np.minimum(d,np.maximum(np.abs(r-R)-.022,np.abs(y-yy)-.045));k=np.abs(((a/6.2832*30)+.5)%1-.5)/30*6.2832*R;d=une(d,L(L(k,y-yy),(r-R-.020)*1.2)-.024,.004)
    for i in range(4): b=i*1.5708+.6;c,s=np.cos(b),np.sin(b);u=x*c+z*s;v=-x*s+z*c;d=np.minimum(d,L(L(v,y-.60)-.125,u-1.26-.05*(y-.6))-.027);d=np.minimum(d,np.maximum(np.maximum(np.abs(v)-.06,np.abs(y-.735)-.075),np.abs(u-1.20)-.045))
    return d
def cd3(p,d): c=celda(p,9,4);return d-.012*sm(.55,.0,c[:,0])*(np.abs(L(p[:,0],p[:,2])-1.1)<.5)+.006+.002*ruido(p,16,2,4)
def cobre(P,N,ao,cx,cv): n=ruido(P,3,4,6);v=sm(.12,.42,ruido(P,2.2,4,9)+.5*cv+.25*(1-ao));y=P[:,1];c=mez(tono('#b8683a')[None],tono('#4a2114')[None],np.clip(.35-.7*n+.7*cv,0,1));c=mez(c,tono('#3f7a68')[None],v*.55);k=sm(.32,.0,y+.10*n);c=mez(c,tono('#120c0a')[None],k*.85);return sal(c*(1+.7*sm(.4,.85,cx))[:,None]*(.3+.8*ao)[:,None],31,.36+.4*np.maximum(v*.6,k),.85*(1-.6*np.maximum(v,k)))
def ce1(p,d): x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);h=.755+.020*ruido(p*np.float32([1,0,1]),2.2,3,5)+.030*sm(1.0,1.13,r)*(1+.6*np.sin(a*9))+.012*np.sin(r*13-1.5+1.2*np.sin(a*2))*np.exp(-r*1.4);return np.maximum((y-h)*.8,np.maximum(r-1.16,.66-y))
def c_ce(P,N,ao,cx,cv): r=L(P[:,0],P[:,2]);n=ruido(P*np.float32([1,0,1]),3,4,3);c=mez(tono('#c09a54')[None],tono('#8a5f24')[None],np.clip(.5-n-.4*sm(.5,1.1,r),0,1));c=mez(c,tono('#e0cb96')[None],sm(.95,1.12,r+.10*n)*.7+.5*sm(.28,.36,n));return sal(c*(.45+.6*ao)[:,None],13,.30+.25*sm(.9,1.1,r),0,.03)
cal=Pieza('e_caldero',[Cuerpo([(-1.42,-.02,-1.42),(1.42,.96,1.42)],.0165,820,[cd1,cd2,cd3],cobre,pliegue=50,suelo=0),Cuerpo([(-1.18,.68,-1.18),(1.18,.86,1.18)],.0165,150,[ce1],c_ce,pliegue=70,suelo=0)],largo=.5)
# ---- linterna de hierro, ,62 de alto con la argolla (y=0 en la base): 1 base y tejadillo, 2 montantes y aros, 3 forja
def li1(p,d): x,y,z=p.T;q=cuad(x,z,1.35);b=np.maximum((q-rev(y,[0,.02,.03,.05],[.13,.13,.115,.10]))*.8,np.abs(y-.025)-.025);t=np.maximum((q-rev(y,[.36,.375,.38,.44,.47,.52],[.150,.150,.135,.075,.04,.028]))*.7,np.abs(y-.44)-.08);return np.minimum(b,t)
def li2(p,d):
    x,y,z=p.T
    for a in(1,-1):
        for b in(1,-1): d=np.minimum(d,cono(p,(a*.088,.03,b*.088),(a*.100,.38,b*.100),.0095,.0095))
    q=cuad(x,z,1.35)
    for yy in(.20,): d=np.minimum(d,L(q-.115,y-yy)-.0075)
    for a in(0,1): u=x if a else z;w=z if a else x;d=np.minimum(d,np.maximum(L(u,np.abs(w)-.108)-.006,np.abs(y-.20)-.17))
    d=np.minimum(d,L(L(x,y-.575)-.045,z)-.0095);return une(d,elip(p,(0,.525,0),(.02,.016,.02)),.006)
lin=Pieza('e_linterna',Cuerpo([(-.17,-.01,-.17),(.17,.64,.17)],.0052,380,[li1,li2,lambda p,d:d+.0015*ruido(p,30,3,3)],hierro('#57504c','#6a3a20',4),pliegue=44,suelto=0,agr=3),largo=.12)
# ---- eslabón de cadena gorda, 1 m a lo largo de X
el1=lambda p,d:L(L(np.maximum(np.abs(p[:,0])-.24,0),p[:,2])-.175,p[:,1]*1.0)-.075+.010*np.sin(p[:,0]*14)
esl=Pieza('e_eslabon',Cuerpo([(-.52,-.10,-.28),(.52,.10,.28)],.0125,120,[el1,lambda p,d:d+.009*sm(.2,.5,ruido(p,9,3,3))+.005*ruido(p,20,2,5)],hierro('#5c5450','#7a4022',8),pliegue=60,suelo=0),largo=.2)
# ---- muro de osario, 3,3 × 2,3: 1 paño entre pilastras con su cornisa, 2 hiladas de calaveras y cabezas de fémur, 3 huecos y desgaste
def os1(p,d): x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x)-1.60,np.abs(z+.05)-.28),np.maximum(-y,y-2.2));d=np.minimum(d,np.maximum(np.maximum(np.abs(x)-1.72,np.abs(z)-rev(y,[0,.16,.20,.24],[.46,.46,.40,.36])),np.maximum(-y,y-.24))*.85);return np.minimum(d,np.maximum(np.maximum(np.abs(x)-1.72,np.abs(z)-rev(y,[2.10,2.16,2.17,2.30],[.34,.42,.46,.44]))*.8,np.abs(y-2.20)-.10))
_FC=[(.24+.47*k,.27) for k in range(4)]
def os2(p,d):
    x,y,z=p.T;q=(z>.02)&(y>.18)&(y<2.18);
    if not q.any(): return d
    P=p[q];X,Y,Z=P.T;D=d[q].copy()
    for j,(y0,h) in enumerate(_FC):
        w=.262;o=.5*(j&1);i=np.floor(X/w+o);cx=(i+.5-o)*w;r=(np.sin(i*12.9+j*7.7)*43758.5)%1;ok=(np.abs(cx)<1.5)&(r>.10);a=(r-.5)*.8;U=(X-cx)*np.cos(a)-(Z-.22)*np.sin(a);W=(X-cx)*np.sin(a)+(Z-.22)*np.cos(a);C=np.stack([U,(Y-y0-.012*np.sin(i*5)),W],1).astype(np.float32)/1.13;e=r_cal(C,m_cal(C,None))*1.13;e=np.where(ok,e,.05+0*e);D=np.minimum(D,np.where((Y>y0-.05)&(Y<y0+.30),e,.05))
        # dos hiladas de cabezas de fémur sobre cada fila de calaveras
        for m in(0,1):
            yy=y0+.285+m*.115;w=.128;o=.5*((j+m)&1);i=np.floor(X/w+o);cx=(i+.5-o)*w;r=(np.sin(i*7.3+m*3.1+j*9.9)*43758.5)%1;zz=.205+.05*r;b=np.minimum(elip(np.stack([X-cx+.026,Y-yy-.008,Z-zz],1),(0,0,0),(.036,.046,.05)),elip(np.stack([X-cx-.026,Y-yy+.004,Z-zz],1),(0,0,0),(.036,.044,.05)));b=une(b,L(L(X-cx,Y-yy),np.maximum(Z-zz,0))-.030,.02);D=np.minimum(D,np.where((np.abs(cx)<1.54)&(r>.06),b,.05))
    d=d.copy();d[q]=D;return d
os3=lambda p,d:d+.003*ruido(p,22,3,4)+.006*sm(.3,.6,ruido(p,5,2,7))
_h=hueso(4)
def c_os(P,N,ao,cx,cv):
    x,y,z=P.T;b=(z>.236)&(y>.22)&(y<2.10)&(np.abs(x)<1.62)|((z>.2)&(y>.22)&(y<2.1)&(np.abs(x)<1.6)&(ao<.9));H=_h(P,N,ao,cx,cv)['C'];n=ruido(P,2.4,4,3);S=mez(tono('#8a8078')[None],tono('#3a343a')[None],np.clip(.45-.7*n+.4*cv,0,1))*(.25+.85*ao)[:,None];return sal(np.where(b[:,None],H*(.55+.55*ao)[:,None],S),23,.85)
osa=Pieza('e_osario',Cuerpo([(-1.76,-.02,-.50),(1.76,2.33,.50)],.0165,1500,[os1,os2,os3],c_os,pliegue=48),largo=.35)
tin2=Pieza('e_tinajita',Cuerpo([(-.84,-.02,-.84),(.84,1.74,.84)],.020,130,[tj1,lambda p,d:tj2(p,d) if 0 else d,tj3],lambda P,*a:c_ba(P+np.float32([3,0,5])*0+np.float32([0,0,0]),*a),pliegue=70),largo=.6)
# ---- muro de ladrillo de la cerería, 3,5 × 2,7, con el coronamiento caído en escalones de ladrillo
def _hil(p,h=.30,w=.60): j=np.floor(p[:,1]/h);o=.5*(j%2);i=np.floor(p[:,0]/w+o);return j,i,(i+.5-o)*w,(j+.5)*h,(np.sin(i*12.9+j*78.2)*43758.5)%1
def la1_(p,d):
    x,y,z=p.T;j,i,cx,cy,r=_hil(p);to=7.2+1.6*np.sin(cx*1.7+.6)+.9*np.sin(cx*4.3+2)-1.1*(np.abs(cx)>1.45);v=np.where((j<np.clip(to,3,8.9))&(np.abs(cx)<1.72)&(j>=0),0,1)
    # un ladrillo existe o no; la distancia al vecino que falta se aproxima con su propia caja
    b=np.maximum(np.maximum(np.abs(x-cx)-.30,np.abs(y-cy)-.15),np.abs(z)-.205-.03*(r-.5));m=np.maximum(np.abs(z)-.19,-y);return np.where(v==0,np.maximum(m,b),np.minimum(.30-np.abs(x-cx),.15-np.abs(y-cy)).clip(.003,.1))
def la2_(p,d): x,y,z=p.T;j,i,cx,cy,r=_hil(p);e=np.minimum(.30-np.abs(x-cx),.15-np.abs(y-cy));return d+.022*sm(.030,.008,e+.008*ruido(p,14,2,3))*(np.abs(z)>.1)-.030*(r-.5)*sm(.01,.03,e)*(np.abs(z)>.1)+.004*ruido(p,14,3,4)+.014*sm(.25,.5,ruido(p,7,3,6))
def c_la(P,N,ao,cx,cv):
    j,i,X,Y,r=_hil(P);e=np.minimum(.30-np.abs(P[:,0]-X),.15-np.abs(P[:,1]-Y));c=mez(tono('#8a5238')[None],tono('#54301f')[None],r)*(.8+.5*ruido(P,4,3,2)+.1)[:,None];c=mez(c,tono('#7d7060')[None],sm(.030,.010,e)*(np.abs(P[:,2])>.1));return sal(c*(1+.4*sm(.4,.8,cx))[:,None]*(.28+.8*ao)[:,None],23,.9)
lad=Pieza('e_ladrillo',Cuerpo([(-1.95,-.02,-.27),(1.95,2.75,.27)],.017,460,[la1_,la2_],c_la,pliegue=40),largo=.35)
def hor(p,b,px,hondo=.045):
    for c in p.c: c.px=px;c.hondo=hondo;c.bajo=list(range(min(b,len(c.pasos))))
hor(arm,2,1.05);hor(rel,2,1.35);hor(mesa,1,1.);hor(silla,1,1.3);hor(tin,2,.85);hor(cal,2,.62);hor(lin,2,2.2,.02);hor(esl,1,1.1);hor(osa,2,.95,.09)
arm.c[1].bajo=rel.c[1].bajo=cal.c[1].bajo=[0]
hor(tin2,2,.42);hor(lad,1,.8)
PIEZAS=[lad,tin2,arm,rel,mesa,silla,tin,cal,lin,esl,osa]
