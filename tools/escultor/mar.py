# Costa, claustro y firmamento: cristales, corales, estatua, huesos grandes, paca de paja
from base import *
pol=lambda p:(np.arctan2(p[:,2],p[:,0]),L(p[:,0],p[:,2]))
def gris(id,s=1,cl=1.5,ru=.3,oc=1.,gl=0,me=0,f0=.30):
    """valor en gris: el juego pone el color"""
    def f(P,N,ao,cx,cv): n=ruido(P,5,3,s);v=.62*(f0+(1-f0)*ao**oc)*(1+.35*n)*(1+(cl-1)*sm(.45,.85,cx))*(1-.45*sm(.4,.9,cv));return sal(np.stack([v]*3,1),id,ru,me,gl)
    return f
# racimo de cristales: 1 prismas de caras desiguales. 2 puntas en bisel. 3 escalones de crecimiento y puntas rotas
def racimo(nombre,s,n,R,hs,ws,tri,abre=.8,punta=1.,id=13,romo=0):
    r=al(s);K=[]
    for i in range(n):
        a=i*2.4+r.normal()*.2;q=R*(((i*.618)%1)**.7);c=np.array([np.cos(a)*q,-.12,np.sin(a)*q*.9]);d=np.array([np.cos(a)*q*abre/R*.8+r.normal()*.08,1,np.sin(a)*q*abre/R*.8+r.normal()*.08]);d/=np.linalg.norm(d);h=r.uniform(*hs)*(1.15-.6*q/R);w=r.uniform(*ws)*(.7+.5*h/hs[1]);u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);v=np.cross(d,u);f=r.uniform(0,1);K.append((c,d,u,v,h,w,[(np.cos(k*1.047+f),np.sin(k*1.047+f),r.uniform(.72,1.12)) for k in range(6)],r.uniform(.5,1.3,6),r.rand(),r.uniform(0,9)))
    def loc(p,k): q=p-np.float32(k[0]);return q@np.float32(k[2]),q@np.float32(k[1]),q@np.float32(k[3])
    def x1(p,d):
        o=None
        for k in K:
            x,y,z=loc(p,k);e=np.maximum(-y,y-k[4])
            for a,b,g in k[6]: e=np.maximum(e,x*a+z*b-k[5]*g)
            for (a,b,g),pe in zip(k[6],k[7]): e=np.maximum(e,(x*a+z*b)*.72+(y-k[4])*.62*pe*punta+k[5]*.05) if not romo else e
            if romo: e=np.maximum(e,(x*.4+z*.3)+(y-k[4]*.93))
            o=e if o is None else np.minimum(o,e)
        return o
    def x2(p,d): # escalones
        for k in K:
            x,y,z=loc(p,k);t=(y+k[9]*.1)/(.11+.05*k[8]);j=np.floor(t);st=(np.sin(j*7.3+k[9]*5)*.5+.5);near=(np.abs(d)<.05)&(L(x,z)<k[5]*1.35)&(y>0);d=np.where(near,d+.10*k[5]*st*sm(.95,.85,t-j),d)
        return d
    x3=lambda p,d:np.maximum(d,-(elip(p,(R*.4,hs[0]*.8,R*.2),(.10,.09,.10))+.03*ruido(p,11,2,s)))+.004*ruido(p,9,3,s)
    e=R+hs[1]*abre*.55+ws[1]*1.5;return Pieza(nombre,Cuerpo([(-e,-.10,-e),(e,hs[1]*1.2+.1,e)],max(.009,e/75),tri,[x1,x2,x3],gris(id,s,1.7,.22,1.6),pliegue=22,suelo=1,agr=4,suelto=.01),largo=.5)
# coral cerebro: surcos que serpentean
def ce1(p,d): return une(elip(p,(0,.12,0),(.62,.52,.58)),elip(p,(.58,.02,.32),(.32,.29,.31)),.05)+.05*ruido(p,1.8,3,3)
def ce2(p,d): q=p+.16*np.stack([ruido(p,2.6,2,11),ruido(p,2.6,2,12),ruido(p,2.6,2,13)],1);w=np.abs(ruido(q,3.6,2,21));return d+.045*(1-sm(.0,.14,w))-.012
cerebro=Pieza('cerebro',Cuerpo([(-.75,-.05,-.72),(1.0,.75,.78)],.0125,900,[ce1,ce2,lambda p,d:d+.006*ruido(p,16,2,3)],gris(23,4,1.5,.75),pliegue=60,agr=3),largo=.3)
# esponja de tubos: labios gruesos, costillas y tubos hijos
_r=al(7);TU=[(np.cos(i*2.4)*(.1+.32*((i*.618)%1)),np.sin(i*2.4)*(.1+.32*((i*.618)%1)),_r.uniform(.45,1.3),_r.uniform(.085,.14)) for i in range(8)]
def tu1(p,d):
    o=None
    for x,z,h,w in TU: a=(x*.6,-.05,z*.6);b=(x*1.3,h,z*1.3);e=cono(p,a,b,w*.7,w*1.12);e=np.maximum(e,plano(p,(x*.4,1,z*.4),h*.995+(x*x+z*z)*.4));o=e if o is None else une(o,e,.05)
    return o
def tu2(p,d):
    for x,z,h,w in TU: d=resta(d,np.maximum(cono(p,(x*1.1,h*.45,z*1.1),(x*1.34,h+.06,z*1.34),w*.5,w*.86),h*.5-p[:,1]),.02)
    return d
def tu3(p,d): a=np.arctan2(p[:,2],p[:,0]);return d+.005*np.sin(p[:,1]*30)+.010*np.abs(ruido(p*np.float32([1,.4,1]),8,2,5))-.004
tubos=Pieza('tubos',Cuerpo([(-.78,-.05,-.78),(.78,1.5,.78)],.0135,1000,[tu1,tu2,tu3],gris(23,8,1.6,.7,1.6,f0=.12),pliegue=55,agr=4),largo=.35)
# anémonas: pie carnoso y corona de tentáculos
_r=al(9);AN=[(np.cos(i*2.4)*(.12+.45*((i*.618)%1)),np.sin(i*2.4)*(.12+.45*((i*.618)%1)),_r.uniform(.14,.38),_r.uniform(.045,.08)) for i in range(7)]
def an1(p,d):
    o=None
    for x,z,h,w in AN: e=une(cono(p,(x,-.02,z),(x*1.05,h,z*1.05),w*1.15,w*.8),elip(p,(x*1.05,h,z*1.05),(w*1.5,w*.6,w*1.5)),.04);o=e if o is None else une(o,e,.03)
    return o
def an2(p,d):
    for i,(x,z,h,w) in enumerate(AN):
        for k in range(9): a=k*.698+i;c,s_=np.cos(a),np.sin(a);X,Z=x*1.05,z*1.05;d=une(d,tubo(p,[(X+c*w*1.0,h+w*.2,Z+s_*w*1.0),(X+c*w*2.1,h+w*1.5,Z+s_*w*2.1),(X+c*w*2.3,h+w*2.7+.02*(k%3),Z+s_*w*2.3)],[w*.30,w*.22,w*.13],.01),.012)
    return d
anem=Pieza('anemona',Cuerpo([(-.85,-.02,-.85),(.85,.68,.85)],.0105,1000,[an1,an2,lambda p,d:d+.003*ruido(p,18,2,3)],gris(13,5,1.5,.35),pliegue=70,agr=4,suelto=.0005),largo=.2)
# doliente velada: 1 masa. 2 brazos y cabeza. 3 pliegues del manto. 4 desgaste
def e1(p,d): x,y,z=p.T;t=np.clip(y/1.35,0,1);w=.27-.10*t+.05*np.sin(t*3.1)+.06*sm(.72,.88,t)-.10*sm(.86,1.,t);d=np.maximum((L(x/1.05,(z+.02*t)/.80)-w)*.8,np.abs(y-.67)-.67);return une(d,elip(p,(0,1.45,.03),(.105,.14,.125)),.10)
def e2(p,d):
    for s in(1,-1): d=une(d,tubo(p,[(s*.19,1.20,0),(s*.23,.94,.10),(s*.05,.98,.24)],[.075,.07,.05],.04),.05)
    d=une(d,elip(p,(0,1.0,.25),(.06,.09,.05)),.03);v=np.maximum(elip(p,(0,1.45,.0),(.145,.19,.165)),-elip(p,(0,1.41,.13),(.082,.125,.11)));d=une(d,v,.02);return une(d,np.maximum(L(p[:,0]/1.1,p[:,2]/.9)-(.24-.10*(p[:,1]-1.0)/.45),np.abs(p[:,1]-1.18)-.16),.06)
def e3(p,d): x,y,z=p.T;a=np.arctan2(z,x);k=sm(1.32,.2,y);return d+.030*k*np.sin(a*9+2.2*np.sin(y*3+1)+1.5*np.sin(a*2))+.012*k*np.sin(a*17+y*5)+.010*sm(.9,1.1,y)*sm(1.36,1.25,y)*np.sin(a*8+y*22)
estatua=Pieza('estatua',Cuerpo([(-.42,-.02,-.36),(.42,1.72,.42)],.0125,1500,[e1,e2,e3,lambda p,d:d+.007*ruido(p,8,3,4)+.008*sm(.3,.6,ruido(p,5,2,9))],gris(23,5,1.35,.75,1.3),pliegue=55),largo=.5)
# vértebra y costilla
def hu(s): 
    def f(P,N,ao,cx,cv): n=ruido(P*5,1,3,s);return sal(mez(tono('#c2b18c')[None],tono('#54432c')[None],np.clip(.28-.55*n+.45*cv+.6*(1-ao),0,1))*(.35+.75*ao)[:,None],32,.65)
    return f
def ve1(p,d): x,y,z=p.T;return np.maximum(L(y,z)-(.17+.06*(np.abs(x)/.17)**2),np.abs(x)-.17)
def ve2(p,d):
    d=une(d,tubo(p,[(0,.10,0),(-.05,.34,0),(-.15,.62,0)],[.085,.06,.03],.02),.06);d=une(d,np.maximum(np.abs(p[:,2])-.022,cono(p,(0,.12,0),(-.12,.56,0),.13,.05)),.04)
    for s in(1,-1): d=une(d,tubo(p,[(0,.05,s*.12),(-.03,.15,s*.32),(-.09,.11,s*.48)],[.075,.05,.035],.02),.05);d=une(d,elip(p,(.10,.14,s*.10),(.06,.045,.045)),.03)
    return resta(d,np.minimum(elip(p,(.20,0,0),(.05,.13,.13)),elip(p,(-.20,0,0),(.05,.13,.13))),.02)
vert=Pieza('vertebra',Cuerpo([(-.27,-.28,-.56),(.27,.72,.56)],.0115,200,[ve1,ve2,lambda p,d:d+.007*ruido(p,10,3,3)],hu(3),pliegue=50,suelo=0),largo=.3)
# calavera del gigante
from tumbas import m_cal,r_cal
def gr3(p,d): # grietas, cuencas hundidas y sienes comidas
    w=np.abs(ruido(p,14,3,5));d=d+.004*(1-sm(0,.10,w))*sm(-.1,.3,ruido(p,7,2,8));d=resta(d,elip(p,(-.055,.20,-.05),(.026,.02,.030))+.006*ruido(p,60,2,3),.006);return d+.0022*ruido(p,45,3,3)
gig=Pieza('gigante',Cuerpo([(-.13,-.02,-.17),(.13,.25,.17)],.0021,1900,[m_cal,r_cal,gr3],hu(6),pliegue=45,suelo=1),largo=.09)
# paca de paja atada
def pa1(p,d): return caja(p,(0,.30,0),(.35,.29,.45),.07)+.03*ruido(p,4,3,3)
def pa2(p,d):
    for z in(-.2,.2): d=d+.035*np.exp(-((p[:,2]-z)/.03)**2);d=np.minimum(d,np.maximum(np.abs(p[:,2]-z)-.013,caja(p,(0,.30,0),(.35,.29,.45),.07)-.0))
    return d
paca=Pieza('paca',Cuerpo([(-.45,-.03,-.55),(.45,.72,.55)],.0125,260,[pa1,pa2,lambda p,d:d+.014*ruido(p*np.float32([1,1,.4]),13,3,5)],lambda P,N,ao,cx,cv:sal(mez(tono('#c49a50')[None],tono('#6a4a1e')[None],np.clip(.3-.6*ruido(P,6,3,3)+.5*cv+.4*(1-ao),0,1))*(.3+.8*ao)[:,None],30,.95),pliegue=50),largo=.4)
# pie de sal: columna comida por el viento
def sp1(p,d): a,r=pol(p);y=p[:,1];R=.30+.42*np.exp(-y/.28)+.34*sm(1.6,2.2,y)-.02*np.sin(y*9);return np.maximum((r-R*(1+.10*np.sin(a*3+y*2)+.05*np.sin(a*7)))*.7,np.abs(y-1.15)-1.25+.05*ruido(p,5,3,3))
def sp2(p,d):
    for i in range(12): a=i*.55;q=.50+.10*np.sin(i*3);d=une(d,cono(p,(np.cos(a)*q,2.2,np.sin(a)*q),(np.cos(a)*q,2.2-.28-.35*((i*.618)%1),np.sin(a)*q),.055,.008),.06)
    return d+.035*np.sin(p[:,1]*21+3*ruido(p,2,2,4))*.5
salp=Pieza('salpilar',Cuerpo([(-.85,-.05,-.85),(.85,2.45,.85)],.02,760,[sp1,sp2,lambda p,d:d+.03*ruido(p,5,4,4)],gris(24,4,1.3,.45,1.),pliegue=50),largo=.7)
PIEZAS=[racimo('cristal',3,11,.52,(.55,2.0),(.10,.17),620),racimo('cristal2',8,8,.40,(.35,.95),(.055,.10),210),racimo('sal',12,12,.55,(.35,1.05),(.12,.20),420,.9,.55),
 cerebro,tubos,anem,estatua,vert,gig,paca,salp]
