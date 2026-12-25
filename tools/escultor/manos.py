# Manos de enemigos, a escala 8. Espacio del hueso de la mano izquierda: muñeca en y=0, dedos hacia -y, índice en +z, palma hacia -x. La derecha se refleja.
# Una mano no es una bola con palos: palma en cuña con sus dos almohadillas, dorso con nudillos y tendones, falanges con articulación y pulgar que sale del lado
from base import *
from fauna import quitina
E8=8.
def falanges(P,r): # articulaciones más anchas que la caña
    def f(p):
        d=None
        for i in range(len(P)-1):
            a,b=np.float32(P[i])*E8,np.float32(P[i+1])*E8;ra,rb=r[i]*E8,r[i+1]*E8;m=(a+b)/2;e=une(cono(p,a,m,ra,(ra+rb)*.43),cono(p,m,b,(ra+rb)*.43,rb),.02);d=e if d is None else une(d,e,.018)
        return d
    return f
def palma(cx,giro):
    def f(p,d):
        q=p/E8;x,y,z=q.T;t=np.clip(-y/.088,0,1);w=.021+.022*t;h=.0165-.0035*t;u=x-cx(y) if callable(cx) else x-cx;z0=z-.002*t;e=((np.abs(u/h)**2.6+np.abs(z0/w)**2.8)**(1/2.7)-1)*.015;fin=-.084+5.*z*z;e=une(e*E8,0*e+np.maximum(y-.03,fin-y)*E8,0) if 0 else -une(-e*E8,-np.maximum(y-.03,fin-y)*E8,.10);return e
    return f
def mano(nombre,dedos,pulgar,cx,tri,ga=0):
    """dedos: 4 listas de puntos (de índice a meñique)"""
    FA=[falanges(P,r) for P,r in dedos];PU=falanges(*pulgar)
    def m1(p,d): return une(palma(cx,0)(p,d),cono(p,np.float32([cx(0)*.6,.045,0])*E8,np.float32([cx(-.02),-.02,0])*E8,.0225*E8,.021*E8),.10)
    def m2(p,d):
        for f in FA: d=une(d,f(p),.075)
        return une(d,PU(p),.07)
    def m3(p,d): # almohadillas del pulgar y del meñique, nudillos y tendones del dorso
        c=cx(-.045);d=une(d,elip(p,np.float32([c-.012,-.036,.021])*E8,np.float32([.012,.026,.014])*E8),.06);d=une(d,elip(p,np.float32([c-.010,-.045,-.022])*E8,np.float32([.010,.028,.011])*E8),.05)
        for P,r in dedos:
            k=np.float32(P[0]);d=une(d,elip(p,(k+np.float32([.004,0,0]))*E8,np.float32([.0105,.011,.0095])*E8),.035);d=une(d,cono(p,(k+np.float32([.006,.006,0]))*E8,np.float32([cx(-.01)+.013,-.012,k[2]*.45])*E8,.0036*E8,.003*E8),.03)
        return d
    def m4(p,d): # uñas y pliegues
        for P,r in dedos+[pulgar]:
            a,b=np.float32(P[-2]),np.float32(P[-1]);v=(b-a)/np.linalg.norm(b-a);L_=ga or .0055;n=np.cross(v,[0,0,1.]);n/=np.linalg.norm(n)+1e-6;n=n if n[0]>0 else -n
            if nombre!='agarre': d=une(d,cono(p,(b+n*r[-1]*.35-v*.004)*E8,(b+n*r[-1]*(.2 if not ga else -.6)+v*(L_+r[-1]*.6))*E8,r[-1]*.62*E8,.0012*E8),.008)
            for i in range(1,len(P)-1): k=np.float32(P[i]);d=d+.010*np.exp(-((np.linalg.norm(p-k*E8,axis=1)-r[i]*E8*1.02)/.02)**2)*(np.sin(p@np.float32(v)*60)>.4)
        return d+.006*ruido(p,5,3,2)
    T_=np.concatenate([np.float32(P) for P,_ in dedos+[pulgar]]);lo=np.minimum(T_.min(0),[-.03,-.09,-.05])-.022-ga*.6;hi=np.maximum(T_.max(0),[.05,.05,.05])+.022
    def col(P,N,ao,cx_,cv):
        o=quitina(3,13,.55,1.35,.30)(P,N,ao,cx_,cv);u=np.full(len(P),9.)
        for Q,r in dedos+[pulgar]: b=np.float32(Q[-1]);v=b-np.float32(Q[-2]);v/=np.linalg.norm(v);u=np.minimum(u,np.where((P/E8-b)@v>r[-1]*.1,np.linalg.norm(P/E8-b,axis=1),9))
        o['C']=np.where((u<(ga or .008)+.010)[:,None],o['C']*(.34 if ga else .72),o['C']);return o
    return Pieza(nombre,Cuerpo([tuple(lo*E8),tuple(hi*E8)],.0125,tri,[m1,m2,m3,m4],col,pliegue=58,suelo=0,agr=4),largo=.35)
Z=[.0305,.0105,-.0100,-.0290];LG=[.92,1.,.95,.76]
# relajada: los dedos caen algo recogidos, el meñique más
def rel(i,c=1.,ab=1.,lg=1.,r=1.):
    L_=LG[i]*lg;a=[.10,.42,.62];b=np.float32([.004,-.088-(0 if i<3 else -.006),Z[i]]);P=[b];th=.05
    for l,k in zip((.040,.026,.021),(.30,.42,.32)): th+=k*c*(1+.10*i);P.append(P[-1]+np.float32([-np.sin(th)*l*L_,-np.cos(th)*l*L_,(Z[i])*.20*ab*l/.04]))
    return P,[.0098*r,.0088*r,.0078*r,.0062*r]
cr=lambda y:.004
mano_=mano('mano',[rel(i) for i in range(4)],([(.0,-.022,.024),(-.010,-.052,.046),(-.016,-.080,.054),(-.022,-.102,.052)],[.0125,.0108,.0094,.0068]),cr,330)
garra=mano('garra',[rel(i,.95+.12*(i%2),1.9,1.30,.86) for i in range(4)],([(.0,-.022,.024),(-.010,-.054,.054),(-.020,-.088,.066),(-.034,-.112,.066)],[.0115,.0095,.0080,.0056]),cr,360,.030)
# puño cerrado sobre un mango que va a lo largo de z y pasa por x=0, y=-.09
def puno(i):
    R=.0315-.0015*(i==3);P=[(.034,-.074,Z[i]*.98)]
    for g in(-28,-92,-158,-222): a=np.radians(g);P.append((np.cos(a)*R,-.09+np.sin(a)*R,Z[i]*.98))
    return P,[.0112,.0106,.0100,.0094,.0078]
agarre=mano('agarre',[puno(i) for i in range(4)],([(.024,-.024,.028),(.012,-.046,.050),(-.014,-.055,.049),(-.036,-.074,.040)],[.0130,.0112,.0100,.0074]),lambda y:.004+.030*np.clip(-y/.05,0,1)**1.3,460)
PIEZAS=[mano_,garra,agarre]
