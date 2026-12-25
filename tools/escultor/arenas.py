# Piezas únicas de las arenas de los jefes
from base import *
def tierra(a='#5d4a37',b='#2a2018',g='#44502c'):
    def f(P,N,ao,cx,cv): n=ruido(P,4,4,2);c=mez(tono(a),tono(b),np.clip(.4-.8*n+.5*(1-ao),0,1));c=mez(c,tono(g),.7*sm(.05,.3,ruido(P,2,3,8))*sm(.5,.9,N[:,1])*sm(.10,.2,P[:,1]));h=(P[:,1]<.03)&(np.abs(P[:,0])<.62)&(np.abs(P[:,2])<1.2);c=c*(.25+.85*ao)[:,None];c[h]=[.004,.003,.003];return sal(c,21,.95)
    return f
# ---- fosa abierta: hoyo con reborde de tierra removida y el montón a un lado
def fo1(p,d): x,y,z=p.T;r=(np.abs(x/1.05)**3+np.abs(z/1.70)**3)**(1/3);h=.30*np.exp(-((r-.98)/.17)**2)+.06*sm(1.35,.9,r);d=(y-h)*.7;return une(d,elip(p,(1.30,-.05,.10),(.62,.62,1.25)),.12)
def fo2(p,d): x,y,z=p.T;d=resta(d,caja(p,(0,.1,0),(.57,.5,1.18),.05),.03);d=np.minimum(d,caja(p,(0,-.10,0),(.8,.10,1.4),0));return d+.05*ruido(p,4,3,3)+.03*(celda(p,5,4)[:,0]-.4)
def fo3(p,d):
    r=al(4)
    for i in range(26): a=r.uniform(0,6.28);q=np.array([np.cos(a)*1.12,.24,np.sin(a)*1.75]) if i<16 else np.array([1.3+r.normal()*.3,.50,r.uniform(-.8,.9)]);k=r.uniform(.11,.19);d=une(d,elip(p,tuple(q),(k*1.3,k*.9,k)),.02)
    x,y,z=p.T;return np.maximum(d,np.maximum(-y-.02,L(x/1.95,z/2.1)*2-2))
tumbab=Pieza('tumbab',Cuerpo([(-1.6,-.05,-2.1),(2.05,.75,2.1)],.030,640,[fo1,fo2,fo3],tierra(),pliegue=48,suelo=0),largo=.9)
# ---- ahorcado: cuerpo amortajado y atado; la soga sube desde el cuello. Cuello en y=0, cuelga hacia abajo
def ah1(p,d): d=elip(p,(.03,.13,.05),(.115,.145,.135));d=une(d,cono(p,(0,-.10,0),(0,-.55,.0),.20,.18),.09);d=une(d,cono(p,(0,-.55,0),(.02,-1.42,.02),.175,.085),.06);return une(d,elip(p,(.03,-1.52,.08),(.075,.07,.14)),.05)
def ah2(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);d=d+.010*np.sin(a*7+y*9+3*ruido(p,3,2,2))*sm(.0,-.3,y)
    for yy,k in((-.02,.05),(-.34,.2),(-.62,.18),(-.92,.13),(-1.24,.10)): d=d+.022*np.exp(-((y-yy-.05*np.sin(a+yy*7))/.035)**2);u=np.abs(y-yy-.05*np.sin(a+yy*7));d=np.minimum(d,np.maximum(np.abs(d-.004)-.013,u-.018))
    return d
def ah3(p,d): d=une(d,tubo(p,[(0,-.0,-.10),(-.03,.12,-.13),(-.02,.45,-.05),(-.02,.80,-.05)],.021,.01),.01);return d+.006*ruido(p,14,2,3)
def mort(P,N,ao,cx,cv): n=ruido(P,4,4,2);y=P[:,1];c=mez(tono('#a89a80'),tono('#4f4536'),np.clip(.35-.8*n+.6*(1-ao)+.35*sm(-1.0,-1.6,y),0,1));c=mez(c,tono('#4a1c14'),.6*sm(.05,.25,ruido(P,3,2,9))*sm(-.2,.05,y));so=(y>.27);c[so]=tono('#6b5538');return sal(c*(.3+.8*ao)[:,None],2,.92)
ahorcado=Pieza('ahorcado',Cuerpo([(-.34,-1.68,-.32),(.34,.82,.36)],.0135,520,[ah1,ah2,ah3],mort,pliegue=50,suelo=0),largo=.5)
# ---- jaula de hierro con el que se quedó dentro. Cuelga de y=0
def ja(p,d):
    e=None
    for i in range(8): a=i*.7854+.2;c,s=np.cos(a),np.sin(a);t=tubo(p,[(0,-.10,0),(c*.30,-.24,s*.30),(c*.46,-.70,s*.46),(c*.42,-1.50,s*.42),(c*.26,-1.78,s*.26)],.022,.01);e=t if e is None else np.minimum(e,t)
    x,y,z=p.T;r=L(x,z)
    for yy,R in((-.36,.375),(-.98,.455),(-1.55,.405)): e=np.minimum(e,np.maximum(np.abs(r-R)-.016,np.abs(y-yy)-.034))
    e=np.minimum(e,np.maximum(r-.33,np.abs(y+1.76)-.028));e=np.minimum(e,np.maximum(np.abs(L(x,y+.03)-.075)-.02,np.abs(z)-.02));return e+.004*ruido(p,18,3,2)
jaula=Pieza('jaula',Cuerpo([(-.56,-1.86,-.56),(.56,.10,.56)],.0125,900,[ja],hierro(),pliegue=48,suelo=0,suelto=.0),largo=.4)
def hu1(p,d): # esqueleto encogido: columna, costillas, pelvis, brazos y piernas dobladas
    d=tubo(p,[(0,-1.64,-.12),(0,-1.38,-.18),(.03,-1.10,-.10),(.05,-.92,.02)],.030,.02);y=p[:,1]
    for i in range(6):
        yy=-1.36+.062*i;w=.115+.02*np.sin(i*.7)
        for s in(1,-1): d=np.minimum(d,tubo(p,[(.02,yy,-.17+.018*i),(s*w+.02,yy-.02,-.10+.018*i),(s*w*.8+.02,yy-.05,.02+.018*i),(.03,yy-.055,.06+.016*i)],.0105,.008))
    d=une(d,elip(p,(0,-1.66,-.08),(.13,.06,.085)),.03)
    for s in(1,-1): d=une(d,tubo(p,[(s*.09,-1.66,-.04),(s*.15,-1.36,.24),(s*.12,-1.70,.30),(s*.12,-1.72,.40)],[.030,.034,.020,.022],.015),.01);d=une(d,tubo(p,[(s*.15+.03,-1.01,-.06),(s*.23,-1.25,.04),(s*.12,-1.34,.26),(s*.10,-1.40,.32)],[.026,.022,.016,.018],.015),.01)
    return d
def hueso_(P,N,ao,cx,cv): n=ruido(P,6,3,2);return sal(mez(tono('#a89a78'),tono('#4a3c28'),np.clip(.3-.8*n+.8*(1-ao),0,1))*(.3+.8*ao)[:,None],32,.7)
preso=Pieza('preso',Cuerpo([(-.34,-1.80,-.30),(.34,-.86,.48)],.0085,620,[hu1],hueso_,pliegue=50,suelo=0,agr=4),largo=.3)
# ---- quilla: medio barco partido, tumbado sobre una banda y mordido por la sal. 8 m a lo largo de x
_r=al(6)
def Wq(t): return np.sqrt(np.clip(1-np.clip(t,0,1)**2.2,0,1)) # manga según avanza hacia proa
def cas(p):
    q=gira(p,.52,0,0,(0,.4,0));x,y,z=q.T;t=(x+4)/8;w=1.75*Wq(t)*(.55+.45*sm(-.3,.4,t))+.02;h=1.9+.55*sm(.6,1.05,t);u=(y+.55)/h;return q,x,y,z,t,w,h,u
def qu1(p,d):
    q,x,y,z,t,w,h,u=cas(p);r=(np.abs(z/w)**2.3+np.clip(1-u,0,2)**2.3)**(1/2.3);e=(r-1)*np.minimum(w,h)*.75;e=np.maximum(np.abs(e)-.05,np.maximum(y+.55-h,np.maximum(-x-4+.35*np.sin(y*3+z*4),x-4)));return e
def qu2(p,d):
    q,x,y,z,t,w,h,u=cas(p);s=np.arctan2(np.clip(1-u,0,2)*h,np.abs(z)+.001);k=s*7.5;tr=np.abs(k-np.round(k))*2;d=d+.035*sm(.80,1,tr)+.014*np.sin(np.floor(k+.5)*2.3+np.floor(x*.55+np.floor(k+.5)*.37)*1.7)
    e=None
    for i in range(9): # cuadernas por dentro, más altas que la tablazón
        xx=-3.7+.82*i;tt=(xx+4)/8;ww=(1.75*float(Wq(np.float32(tt)))*(.55+.45*float(sm(-.3,.4,np.float32(tt))))+.02)*.93;hh=(1.9+.55*float(sm(.6,1.05,np.float32(tt))))*.95;r=(np.abs(z/ww)**2.3+np.clip(1-(y+.50)/hh,0,2)**2.3)**(1/2.3);b=np.maximum(np.abs((r-1)*min(ww,hh)*.75)-.075,np.maximum(np.abs(x-xx)-.075,y+.55-hh-[.55,.2,.7,.35,.1,.6,.3,.5,.2][i]));e=b if e is None else np.minimum(e,b)
    d=np.minimum(d,e);return np.minimum(d,np.maximum(np.maximum(np.abs(z)-.10,np.abs(y+.58)-.14),np.abs(x)-4.05))
def qu3(p,d):
    q,x,y,z,t,w,h,u=cas(p)
    for c,r in(((-1.4,.35,1.4),.62),((.9,.75,-1.3),.70),((2.3,.2,1.1),.45),((-2.9,1.1,-1.3),.75)): k=L(L((x-c[0])*.75,y-c[1]),(z-c[2])*.45)-r;m=np.abs(((x+4)/.82)%1-.36)<.10;d=np.where(m,d,np.maximum(d,-(k+.12*ruido(q*np.float32([.35,2,1]),2.4,2,5))))
    return d+.010*ruido(q*np.float32([.3,1.6,1.6]),7,3,4)
def qu4(p,d): # costra de sal: sube desde el suelo y se agarra a los lomos
    y=p[:,1];n=ruido(p,1.5,3,8);c=celda(p,3.2,9);k=.16*sm(1.3,.0,y+.9*n)*(1.05-c[:,0]);return np.minimum(d-k,1e9)
def cq(P,N,ao,cx,cv):
    n=ruido(P*np.float32([.4,2,2]),3,4,3);c=mez(tono('#5f4e3e'),tono('#261d16'),np.clip(.4-.8*n+.6*(1-ao),0,1));y=P[:,1];s=sm(.42,.62,.95*sm(1.35,.0,y+.9*ruido(P,1.5,3,8))+.35*sm(.4,.95,N[:,1])+.25*ruido(P,5,3,5));c=mez(c,tono('#cdd6d4')*(1+.25*ruido(P,9,2,6))[:,None],s)*(.28+.80*ao)[:,None];return sal(c,np.where(s>.5,32,25),np.where(s>.5,.45,.85))
quilla=Pieza('quilla',Cuerpo([(-4.2,-.25,-2.4),(4.2,3.2,2.6)],.045,2900,[qu1,qu2,qu3,qu4,lambda p,d:np.maximum(d,-p[:,1]-.2)],cq,pliegue=42,suelo=0,suelto=.02),largo=1.6)
# ---- nidal: cuenco de sal por escalones con la puesta dentro. Radio 1.2
_h=al(12);HU=[]
for i in range(17): a=i*2.4;q=.82*np.sqrt((i+.4)/17);HU.append((np.array([np.cos(a)*q,.20+.16*(1-q)+.05*_h.rand(),np.sin(a)*q]),.150+.045*_h.rand(),_h.uniform(-.4,.4)))
def ni1(p,d): x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);R=1+.09*np.sin(a*3+1)+.05*np.sin(a*7);h=.50*np.exp(-((r-R)/.17)**2)+.12*sm(1.5,.9,r);return (y-h)*.62
def ni2(p,d): x,y,z=p.T;t=(y+.02*ruido(p,5,2,3))/.085;d=d+.040*(sm(.6,1,t-np.floor(t))-.4)*sm(.03,.12,y);c=celda(p,6,6);return d-.05*(.5-c[:,0])*sm(.12,.4,y)
def hue(p):
    e=None
    for c,r,g in HU: u=(p-np.float32(c))/np.float32([r,r*1.25,r]);k=(np.linalg.norm(u,axis=1)-1)*r*.9;e=k if e is None else np.minimum(e,k)
    return e
def ni3(p,d): return np.maximum(une(d,hue(p),.025),np.maximum(-p[:,1]-.02,L(p[:,0],p[:,2])-1.45))
def cn(P,N,ao,cx,cv): h=hue(P)<.016;n=ruido(P,6,3,2);c=np.stack([np.ones(len(P))]*3,1)*tono('#d4dcda')*(.35+.7*ao)[:,None]*(1+.3*n)[:,None];hc=mez(tono('#c8743a'),tono('#5a1c14'),np.clip(.35-.9*n+.7*(1-ao),0,1))*(.5+.6*ao)[:,None];c[h]=hc[h];return sal(c,np.where(h,13,32),np.where(h,.18,.45),0,np.where(h,.10+.18*ao,0))
nidal=Pieza('nidal',Cuerpo([(-1.5,-.03,-1.5),(1.5,.70,1.5)],.0215,1900,[ni1,ni2,ni3],cn,pliegue=46,suelo=0),largo=.6)

from rocas import tinte
# ---- ventanal gótico del ábside: arco apuntado con tracería, roto por arriba. Base en y=0, 3 m de luz, 6.4 de alto. Se tiñe con la piedra del bioma
def ojiva(x,y,R,y0): # distancia al borde de un arco apuntado de semiluz R que arranca en y0
    return np.where(y<y0,np.abs(x)-R,L(np.abs(x)+R*.75,y-y0)-R*1.75)
def ve1(p,d): x,y,z=p.T;o=ojiva(x,y,1.95,3.1);i=ojiva(x,y,1.36,3.1);return np.maximum(np.maximum(o,-i),np.maximum(np.abs(z)-.34,-y))
def ve2(p,d):
    x,y,z=p.T;i=ojiva(x,y,1.36,3.1);d=np.minimum(d,np.maximum(np.abs(i+.03)-.10,np.maximum(np.abs(z)-.20,.9-y)));e=None
    for c in(-.68,.68):
        o=ojiva(x-c,y,.60,2.7);e=np.maximum(np.abs(o)-.060,np.maximum(np.abs(z)-.11,.9-y));d=np.minimum(d,e)
    ro=L(x,y-4.25);a=np.arctan2(y-4.25,x);d=np.minimum(d,np.maximum(np.abs(ro-.50)-.065,np.abs(z)-.12));d=np.minimum(d,np.maximum(np.abs(ro-(.27+.12*np.abs(np.cos(a*2.5))))-.045,np.abs(z)-.09))
    d=np.minimum(d,caja(p,(0,.80,0),(1.60,.11,.42),.03));m=np.maximum(np.maximum(np.abs(x)-1.4,np.abs(y-.42)-.40),np.abs(z)-.22);d=np.minimum(d,m)
    for s_ in(1,-1):
        d=np.minimum(d,cil(p,(s_*1.66,2.0,.36),.13,1.15));d=np.minimum(d,caja(p,(s_*1.66,3.18,.36),(.21,.11,.21),.03));d=np.minimum(d,caja(p,(s_*1.66,.42,.30),(.40,.44,.32),.04))
    return d
def ve3(p,d): # sillares e hiladas
    x,y,z=p.T;h=.46;f=np.floor(y/h);jy=np.abs(y/h-np.round(y/h))*h;an=np.where(y<3.1,9,np.arctan2(y-3.1,np.abs(x)+.01)*4.2);ja=np.where(y<3.1,jy,np.abs(an-np.round(an))*.42);fu=(ojiva(x,y,1.40,3.1)>.0);return d+np.where(fu,.030*sm(.030,.0,ja),0)
def ve4(p,d): # lo que se ha caído
    n=.28*ruido(p,1.1,3,4);d=corta(d,plano(p-np.float32([1.15,4.35,0]),(.62,.78,.10),0)+n,.02);d=np.maximum(d,-(L(p[:,0]+.70,p[:,1]-2.9,p[:,2])-.52+n));return d+.016*ruido(p,6,3,6)+.030*(celda(p,2.4,7)[:,2]-.5)
ventanal=Pieza('ventanal',Cuerpo([(-2.15,-.02,-.5),(2.15,6.6,.72)],.036,2100,[ve1,ve2,ve3,ve4],tinte(4,.62,23),pliegue=36,suelto=.02),largo=1.2,kit=1)
# ---- altar partido en dos, con cruz y arquillos en el frente
def av1(p,d): d=caja(p,(0,.10,0),(2.05,.13,1.15),.03);d=np.minimum(d,caja(p,(0,.30,0),(1.75,.10,.90),.03));d=np.minimum(d,caja(p,(0,.85,0),(1.38,.48,.58),.03));return np.minimum(d,caja(p,(0,1.42,0),(1.62,.115,.76),.04))
def av2(p,d):
    x,y,z=p.T
    for i in range(5): c=-1.08+.54*i;o=ojiva(x-c,y,.19,.90);d=np.maximum(d,-np.maximum(np.maximum(o,.50-y),.50-np.abs(z)))
    return np.minimum(d,np.maximum(np.maximum(np.abs(y-1.27)-.05,np.abs(x)-1.48),np.abs(z)-.67))
def av3(p,d): x,y,z=p.T;n=.10*ruido(p,2.2,3,5);g=np.abs(x-.34+.30*(y-.8)+n)-.055;d=np.maximum(d,-g*np.float32(1));d=corta(d,plano(p-np.float32([-1.45,1.35,.55]),(-.6,.5,.62),0)+n,.01);return d+.012*ruido(p,8,3,3)
altar=Pieza('altar',Cuerpo([(-2.15,-.02,-1.25),(2.15,1.65,1.25)],.027,1100,[av1,av2,av3],tinte(8,.55,23),pliegue=36,suelto=.02),largo=.9,kit=1)
# ---- contrato: pliego larguísimo que cae del altar y baja por las gradas. z hacia fuera; ancho 1.5
_C=np.array([(-.62,1.60),(-.30,1.565),(.30,1.565),(.74,1.57),(.88,1.45),(.93,1.05),(.98,.62),(1.12,.45),(1.32,.36),(1.45,.22),(1.70,.13),(2.4,.075),(3.2,.10),(3.9,.05),(4.35,.09),(4.52,.24),(4.42,.36),(4.27,.31)])
def _cur(p):
    q=p[:,[2,1]];b=np.full(len(p),9.,np.float32);t=np.zeros(len(p),np.float32);la=0
    for i in range(len(_C)-1): a,c=np.float32(_C[i]),np.float32(_C[i+1]);v=c-a;l=float(np.hypot(*v));k=np.clip(((q-a)@v)/(l*l),0,1);e=L(*(q-a-k[:,None]*v).T);m=e<b;b[m]=e[m];t[m]=la+k[m]*l;la+=l
    return b,t,la
def ct1(p,d): b,t,l=_cur(p);w=.75-.05*np.sin(t*3)-.04*ruido(np.stack([p[:,0]*0,t,t*0],1),5,2,3);u=p[:,0]-.10*np.sin(t*1.1);return np.maximum(b-.020-.012*np.sin(u*8+t*2),np.abs(u)-w)
def ct2(p,d): b,t,l=_cur(p);u=p[:,0]-.10*np.sin(t*1.1);r=.09*sm(.1,.35,ruido(np.stack([np.sign(u),t,t*0],1),3.2,2,8));return np.maximum(d,np.abs(u)-.74+r*3)*.8
def ct(P,N,ao,cx,cv):
    b,t,l=_cur(P);u=P[:,0]-.10*np.sin(t*1.1);n=ruido(P,3,4,2);c=mez(tono('#c8b27c'),tono('#6e5428'),np.clip(.25-.8*n+.9*sm(.60,.74,np.abs(u)),0,1));ln=(np.abs((t*7.5)%1-.5)<.17)&(np.abs(u)<.56)&(t>.5)&(t<l-.9)&(ruido(np.stack([u*9,np.floor(t*7.5),u*0],1),1.6,1,4)>-.13);return sal(c*(.35+.75*ao)[:,None],13,.85)
contrato=Pieza('contrato',Cuerpo([(-.95,-.01,-.72),(.95,1.72,4.62)],.0165,900,[ct1,ct2],ct,pliegue=55,suelo=0,agr=5),largo=.5)
# ---- libro mayor abierto: 9.6 x 6.4 m, el suelo donde se pelea. Hojas que se comban hacia el lomo, cantos y cantoneras
def lb1(p,d): x,y,z=p.T;ax=np.abs(x);h=.17+.075*np.sin(np.clip(ax/4.7,0,1)*3.14)-.13*np.exp(-(ax/.22)**2)-.05*sm(3.6,4.7,ax);return np.maximum((y-h)*.8,np.maximum(ax-4.55-.03*np.sin(y*60),np.maximum(np.abs(z)-3.05-.02*np.sin(y*70+x),-y)))
def lb2(p,d):
    x,y,z=p.T;t=np.maximum(np.maximum(np.abs(x)-4.80,np.abs(z)-3.28),np.maximum(y-.075,-y));d=np.minimum(d,t)
    for a in(1,-1):
        for b in(1,-1): q=np.maximum(np.maximum(np.abs(x-a*4.42)-.46,np.abs(z-b*2.90)-.46),y-.13);k=a*(x-a*4.42)+b*(z-b*2.90);d=np.minimum(d,np.maximum(q,-k-.10-.08*np.sin((a*x-b*z)*9)));d=une(d,L(L(x-a*4.62,z-b*3.10),(y-.12)*1.2)-.10,.02)
    return d
def lb3(p,d): # hojas sueltas: una esquina levantada y un desgarro
    return d+.006*ruido(p,5,3,3)
def lbc(P,N,ao,cx,cv):
    x,y,z=P.T;ax=np.abs(x);n=ruido(P,1.6,4,2);c=mez(tono('#b8a274'),tono('#5c4524'),np.clip(.30-.8*n+.9*sm(3.6,4.55,ax)+.7*sm(2.4,3.05,np.abs(z))+.6*np.exp(-(ax/.35)**2),0,1));arr=(N[:,1]>.5)&(y>.12)&(ax<4.5)&(np.abs(z)<3.02)
    f=z*3.1;k=np.floor(f);u=np.where(x>0,x,x+4.7);pal=ruido(np.stack([u*3.2+k*7,k*3.7,k*0],1),1.4,1,5)>-.12;li=arr&(np.abs(f-k-.5)<.20)&(u>.75)&(u<3.05)&pal&(np.abs(z)<2.35);ci=arr&(np.abs(f-k-.5)<.23)&(u>3.35)&(u<4.1)&(np.abs(z)<2.35)&(ruido(np.stack([u*8,k*3.1,k*0],1),1.5,1,9)>-.05);ra=arr&((np.abs(u-3.2)<.018)|(np.abs(np.abs(z)-2.5)<.018));ta=arr&(np.abs(f-k-.5+.12*np.sin(u*9))<.05)&(u>.7)&(u<4.15)&(np.sin(k*5.3+np.sign(x))>.35)&(np.abs(z)<2.35);pass
    tp=(~arr)&((ax>4.57)|(np.abs(z)>3.08))&(y<.09);c[tp]=tono('#3a1614');k2=(ax>3.9)&(np.abs(z)>2.4)&(y<.24)&(np.abs(ax-4.42)+np.abs(np.abs(z)-2.9)<1.2)&(((ax-4.42)+(np.abs(z)-2.90))>-.12)&(N[:,1]>-.5)&~arr;c[k2]=tono('#a8762c');id=np.full(len(P),13);id[tp]=1;id[k2]=14;o=sal(c*(.35+.75*ao)[:,None],id,np.where(k2,.32,.85));o['me']=np.where(k2,.85,0.);return o
libro=Pieza('libro',Cuerpo([(-4.95,-.02,-3.42),(4.95,.80,3.42)],.036,1900,[lb1,lb2,lb3],lbc,pliegue=45,suelo=0,agr=3),largo=.8)
# ---- torres de monedas de reyes distintos. mo(n,...) apila n monedas de radio 1 ladeándose
def monedas(nombre,s,L_,tri,B,res=.026):
    r=al(s);K=[]
    for x0,z0,R,n,lad in L_:
        x,z,y=x0,z0,.0
        for i in range(n): g=R*(.11+.03*r.rand());K.append((x,y+g,z,R*r.uniform(.90,1.04),g,r.normal(0,.030+lad*i/n,2),r.uniform(0,6.28)));y+=g*2*.985;x+=r.normal()*.05*R+lad*.11*R;z+=r.normal()*.05*R
    def loc(p,k): x,y,z,R,g,t,a=k;q=p-np.float32([x,y,z]);yy=q[:,1]+t[0]*q[:,0]+t[1]*q[:,2];return L(q[:,0],q[:,2]),yy,q
    def m1(p,d):
        for k in K: ra,yy,q=loc(p,k);e=np.maximum(ra-k[3],np.abs(yy)-k[4]);e=e+.018*k[3]*sm(.4,.9,np.cos(np.arctan2(q[:,2],q[:,0])*34))*sm(.05,.0,np.abs(ra-k[3]));e=np.maximum(e,-np.maximum(np.abs(ra-k[3]*.80)-k[3]*.05,k[4]*.80-np.abs(yy)));d=e if d is None else np.minimum(d,e)
        return d
    def m2(p,d): # efigie: perfil coronado y borrado por el uso
        for k in K:
            ra,yy,q=loc(p,k);c,s_=np.cos(k[6]),np.sin(k[6]);u=(q[:,0]*c+q[:,2]*s_)/k[3];v=(-q[:,0]*s_+q[:,2]*c)/k[3];f=np.minimum(np.minimum(L(u/.95,(v-.02)/1.15)-.28,L(u-.05,(v+.42)*1.2)-.24),np.maximum(np.abs(u)-.26,np.abs(v-.36)-.05-.06*np.abs(np.sin(u*14))));d=np.minimum(d,np.maximum(f*k[3]*.8,np.maximum(yy-k[4]*1.16,k[4]*.5-yy)))
        return d+.006*ruido(p,8,3,s)
    def col(P,N,ao,cx,cv):
        D=np.stack([np.maximum(loc(P,k)[0]-k[3],np.abs(loc(P,k)[1])-k[4]) for k in K],1).argmin(1);T_=[tono('#a87a30'),tono('#7c7672'),tono('#8a4c28'),tono('#b08a3c')];c=np.stack([T_[(i*7+s)%4] for i in range(len(K))])[D];n=ruido(P,4,3,2);c=c*(.22+.85*ao**1.2)[:,None]*(1+.5*n+.5*sm(.4,.8,cx)-.4*sm(.4,.85,cv))[:,None];o=sal(c,14,.32);o['me']=np.full(len(P),.88);return o
    return Pieza(nombre,Cuerpo(B,res,tri,[m1,m2],col,pliegue=40,suelo=0),largo=.7)
mon1=monedas('monedas1',3,[(0,0,1.0,12,.16),(1.35,.75,.82,6,.0),(-1.1,1.0,.7,3,0),(.3,1.75,.62,2,0)],2600,[(-2.0,-.01,-1.4),(2.6,4.3,2.6)],.034)
mon2=monedas('monedas2',8,[(0,0,.95,7,.12),(-1.25,.6,.8,3,.0),(1.0,1.15,.75,2,0)],1500,[(-2.2,-.01,-1.2),(2.0,2.4,2.1)],.030)
mon3=monedas('monedas3',5,[(0,0,.95,5,.1),(-1.3,.5,.8,2,.0),(1.1,1.0,.75,1,0)],190,[(-2.2,-.01,-1.2),(2.0,1.8,2.1)],.045)
# ---- pluma de ganso clavada en el suelo, 6 m
def pl_(p):
    P_=[(0,-.2,0),(.10,1.2,0),(.36,2.6,0),(.86,4.2,0),(1.62,5.7,0),(2.1,6.35,0)];b=np.full(len(p),9.,np.float32);t=np.zeros(len(p),np.float32);s=np.zeros(len(p),np.float32);la=0
    for i in range(5): a=np.float32(P_[i]);v=np.float32(P_[i+1])-a;l=float(np.linalg.norm(v));k=np.clip(((p-a)@v)/(l*l),0,1);q=p-a-k[:,None]*v;e=np.linalg.norm(q,axis=1);m=e<b;b[m]=e[m];t[m]=la+k[m]*l;s[m]=(q[:,0]*v[1]-q[:,1]*v[0])[m]/l;la+=l
    return b,t/la,s
def pm1(p,d): b,t,s=pl_(p);return b-(.095*(1-t)+.012)*(.35+.65*sm(.0,.05,t))
def pm2(p,d):
    b,t,s=pl_(p);W=np.where(s>0,.50,.72)*np.sqrt(np.clip(np.sin(np.clip((t-.20)/.80,0,1)**.8*3.14),0,1));mella=.10*sm(.55,1,np.sin(t*61+np.abs(s)*7+3*ruido(p,1.2,2,3)))+.24*sm(.2,.42,ruido(np.stack([np.sign(s),t*7,t*0],1),1.5,2,6));z=p[:,2]-.16*np.abs(s)**1.5-.05*np.sin(t*9)*np.abs(s);e=np.maximum(np.abs(z)-.026+.010*np.sin(t*220+np.abs(s)*26),np.maximum(np.abs(s)-W*(1-mella),np.maximum(.20-t,t-.995)));return np.minimum(d,e*.7)
def pmc(P,N,ao,cx,cv): b,t,s=pl_(P);n=ruido(P,3,3,2);c=mez(tono('#9a948c'),tono('#2c2a34'),np.clip(.15-.5*n+1.0*sm(.55,1.,t)+.25*(np.sin(t*220+np.abs(s)*26)>.2),0,1));k=b<.10*(1-t)+.02;c[k]=tono('#b59a68');c=np.where((t<.05)[:,None],tono('#120d12'),c);return sal(c*(.4+.7*ao)[:,None],13,.6)
pluma=Pieza('pluma',Cuerpo([(-.8,-.05,-.35),(2.75,6.5,.75)],.030,1500,[pm1,pm2],pmc,pliegue=50,suelo=0,agr=4),largo=.8)
# ---- tintero de hierro y vidrio, volcado; la tinta la pone el suelo
def ti1(p,d): q=gira(p,0,0,.0);x,y,z=q.T;r=L(x,z);a=np.arctan2(z,x);R=.95-.10*np.cos(a*4)*sm(1.4,.2,y);d=np.maximum(r-R*(1-.45*sm(1.0,1.5,y)),np.abs(y-.75)-.75);d=une(d,np.maximum(r-.50,np.abs(y-1.68)-.24),.05);d=une(d,np.maximum(np.abs(r-.52)-.10,np.abs(y-1.92)-.08),.02);return np.maximum(d,-np.maximum(r-.38,1.30-y))
def ti2(p,d):
    x,y,z=p.T;a=np.arctan2(z,x)
    for k in range(4): g=k*1.5708+.785;d=une(d,tubo(p,[(np.cos(g)*1.02,0,np.sin(g)*1.02),(np.cos(g)*.98,.7,np.sin(g)*.98),(np.cos(g)*.62,1.40,np.sin(g)*.62)],[.12,.075,.06],.02),.02);d=une(d,elip(p,(np.cos(g)*1.08,.07,np.sin(g)*1.08),(.19,.10,.19)),.03)
    return d+.006*ruido(p,7,3,3)
def tic(P,N,ao,cx,cv): r=L(P[:,0],P[:,2]);a=np.arctan2(P[:,2],P[:,0]);h=(P[:,1]>1.42)|(np.abs(((a+.785)/1.5708)%1-.0)<.10)|(np.abs(((a+.785)/1.5708)%1-1)<.10);n=ruido(P,5,3,2);c=np.where(h[:,None],tono('#6e5530')*(1+.7*n)[:,None],tono('#10131c'));den=(r<.40)&(P[:,1]>1.2);c[den]=[.004,.004,.008];o=sal(c*(.3+.8*ao)[:,None],np.where(h,14,13),np.where(h,.38,.10));o['me']=np.where(h,.8,.1);return o
tintero=Pieza('tintero',Cuerpo([(-1.35,-.01,-1.35),(1.35,2.05,1.35)],.027,1100,[ti1,ti2],tic,pliegue=42,suelo=0),largo=.7)
PIEZAS=[tumbab,ahorcado,jaula,preso,quilla,nidal,ventanal,altar,contrato,libro,mon1,mon2,mon3,pluma,tintero]
