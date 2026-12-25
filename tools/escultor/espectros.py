# Ánima en pena, Zarza Reventona, polilla, máscara del Errante y ala del Serafín
from base import *
# ---- sudario, de pie, cara a +z, capucha arriba (y 0 cadera, 1 coronilla). 1 masa inclinada. 2 hueco de la cara. 3 pliegues que caen de la cabeza y los hombros. 4 bajo comido
def su1(p,d):
    d=elip(p,(0,.80,.02),(.165,.205,.175));d=une(d,elip(p,(0,.52,-.03),(.27,.17,.17)),.09);d=une(d,cono(p,(0,.50,-.03),(0,-.32,-.10),.20,.26),.08)
    for s in(1,-1): d=une(d,cono(p,(s*.20,.50,-.01),(s*.33,.22,.15),.085,.10),.05)
    return d
def su2(p,d):
    x,y,z=p.T;a=np.arctan2(z+.04,x);w=.04*ruido(p,2.6,2,3);f=np.sin(a*11+w*60+3*np.sin(y*3))*sm(.62,.1,y);g=np.sin(a*5+2.2*y+w*40)
    d=d+.020*f+.016*g*sm(.75,.3,y);q=np.abs(L(x*1.1,(y-1.02)*.8)-.30-.115*np.round((L(x*1.1,(y-1.02)*.8)-.30)/.115));return d-.013*sm(.045,.0,q)*sm(-.05,.1,z)*sm(.70,.55,y)*sm(.12,.3,y)
def su3(p,d):
    x,y,z=p.T;d=resta(d,elip(p,(0,.775,.155),(.105,.150,.155)),.018);h=np.maximum(np.abs(d+.0)-.014,.0*d-9);dentro=np.maximum(y-.36,-9)
    for s in(1,-1): h=resta(h,elip(p,(s*.355,.19,.185),(.085,.095,.10)),.01)
    b=-.20+.13*np.sin(np.arctan2(z+.05,x)*3+1)+.17*ruido(p*np.float32([1,.12,1]),6,3,7);return np.maximum(h,(b-y)*.6)
def su4(p,d):
    y=p[:,1];c=celda(p*np.float32([1,.42,1]),6.5,11);r=(.030+.06*ruido(p,5,2,5))-(c[:,0]-.10)*.16;return np.maximum(d,np.where(y<.24,(.065-c[:,0]*.18)*sm(.24,-.12,y)-.012*sm(-.1,.24,y),-1))
def lino(a='#8fa09a',b='#33433f'):
    def f(P,N,ao,cx,cv):
        n=ruido(P,3,4,2);h=ruido(P*np.float32([1,.25,1]),9,3,6);t=np.clip(.30+.55*(1-ao)+.5*n+.25*h+.35*sm(.1,-.3,P[:,1]),0,1);c=mez(tono(a),tono(b),t)*(.30+.75*ao)[:,None]*(1+.22*sm(.4,.8,cx))[:,None];return sal(c,2,.86)
    return f
sudario=Pieza('sudario',Cuerpo([(-.52,-.62,-.42),(.52,1.06,.42)],.0095,1150,[su1,su2,su3,su4],lino(),pliegue=62,suelo=0,suelto=.03),largo=.5)
# ---- zarza: ovillo de tallos con espinas; el ascua la pone el juego dentro. Radio 1
_r=al(8);TA=[];PI_=[]
for i in range(15):
    n=_r.normal(size=3);n/=np.linalg.norm(n);u=np.cross(n,[.3,1,.2]);u/=np.linalg.norm(u);v=np.cross(n,u);R0=_r.uniform(.66,.92);o=n*_r.uniform(-.38,.38);g=_r.uniform(0,6.28);la=_r.uniform(3.2,5.6);T_=[]
    for k in range(9): a=g+la*k/8;T_.append(o+(u*np.cos(a)+v*np.sin(a))*R0*(1+.08*np.sin(k*2.1+i)))
    if i<6: T_[-1]=T_[-1]*1.42;T_[-2]=T_[-2]*1.13
    ra=_r.uniform(.055,.095);TA.append((T_,[ra*(1-.45*k/8) for k in range(8)]+[ra*.12]))
    for k in range(1,8):
        for e in range(2): c=T_[k]+(T_[k-1]-T_[k])*(.5*e+.2);w=c/np.linalg.norm(c);t=(T_[k]-T_[k-1]);t/=np.linalg.norm(t);PI_.append((c+w*ra*.4,c+w*(ra+.13+.14*_r.rand())+t*.08+_r.normal(size=3)*.05,ra*.52))
def za1(p,d):
    for T_,r in TA: e=tubo(p,[tuple(q) for q in T_],r,.02);d=e if d is None else une(d,e,.012)
    return d
def za2(p,d):
    for a,b,r in PI_: d=une(d,cono(p,a,b,r,.004),.022)
    return d
def zar(P,N,ao,cx,cv): n=ruido(P,4,3,2);k=L(P[:,0],P[:,1],P[:,2]);c=mez(tono('#5b4028'),tono('#2a2016'),np.clip(.5-.8*n+.6*(1-ao),0,1));c=mez(c,tono('#54602c'),.55*sm(.05,.35,ruido(P,2,2,9)));c=mez(c,tono('#8a4a30'),sm(1.02,1.25,k))*(.30+.8*ao)[:,None];return sal(c,26,.75)
zarza=Pieza('zarza',Cuerpo([(-1.5,-1.5,-1.5),(1.5,1.5,1.5)],.0165,2300,[za1,za2,lambda p,d:d+.012*np.sin(L(p[:,0],p[:,2])*30+p[:,1]*34)*ruido(p,3,2,4)],zar,pliegue=48,suelo=0,agr=4,suelto=.02),largo=.6)
# ---- polilla: tórax peludo, abdomen anillado, ojos y antenas de peine. Cabeza a +z, 1 m de largo
def po1(p,d):
    d=elip(p,(0,.03,.12),(.135,.13,.19));d=une(d,elip(p,(0,.02,.335),(.082,.078,.080)),.03);d=une(d,cono(p,(0,.0,-.05),(0,-.13,-.56),.115,.022),.05)
    for s in(1,-1):
        d=une(d,elip(p,(s*.066,.035,.365),(.048,.052,.052)),.004)
        for i in range(3): z=.20-.11*i;d=une(d,tubo(p,[(s*.07,-.05,z),(s*.20,-.15,z+.06-.05*i),(s*.23,-.31,z+.02-.07*i),(s*.28,-.40,z+.06-.10*i)],[.022,.018,.013,.008],.008),.012)
        d=une(d,tubo(p,[(s*.03,.09,.38),(s*.10,.21,.50),(s*.23,.27,.60),(s*.35,.24,.66)],[.014,.012,.010,.006],.006),.008)
        for i in range(9): t=.18+.80*i/9;c=np.array([s*(.03+.32*t),.09+.30*t-.15*t*t,.38+.30*t]);l=.085*np.sin(.5+2.4*t);d=une(d,cono(p,c,c+np.array([s*.02,-l*.8,l*.7]),.0075,.004),.004)
    return d
def po2(p,d): x,y,z=p.T;pelo=ruido(p*np.float32([1,1,.22]),30,2,3);m=sm(-.10,-.02,z)*sm(.31,.24,z)*sm(-.12,-.03,y);return d-.030*m*np.maximum(0,pelo+.25)+.010*np.sin(z*62)*sm(-.06,-.14,z)
def pol(P,N,ao,cx,cv):
    x,y,z=P.T;n=ruido(P*np.float32([1,1,.3]),14,3,2);c=mez(tono('#a8927c'),tono('#4a3630'),np.clip(.4-.8*n+.4*(1-ao),0,1));ab=sm(-.05,-.12,z)*(np.sin(z*62)>.1);c=mez(c,tono('#3a1c26'),.8*ab);ojo_=np.minimum(L(x-.066,y-.035,z-.365),L(x+.066,y-.035,z-.365))<.062;c=c*(.35+.75*ao)[:,None];c[ojo_&(np.abs(x)>.05)]=[.03,.010,.014];pt=(np.abs(x)>.10)&(y<-.04)|(z>.42);c[pt]=c[pt]*.45;return sal(c,13,np.where(ojo_,.10,.85))
polilla=Pieza('polilla',Cuerpo([(-.40,-.45,-.62),(.40,.34,.74)],.0068,760,[po1,po2],pol,pliegue=50,suelo=0,agr=4),largo=.3)
# ---- máscara de porcelana rota, sin boca: el Errante no tiene cara detrás
def ma1(p,d): x,y,z=p.T;e=elip(p,(0,.0,-.06),(.105,.155,.125));e=une(e,cono(p,(0,.025,.055),(0,-.030,.086),.010,.017),.018);return e
def ma2(p,d):
    for s in(1,-1): d=une(d,cono(p,(s*.020,.040,.062),(s*.075,.050,.035),.010,.007),.016);q=gira(p,0,0,-s*.16,(s*.045,.018,.05));d=resta(d,np.maximum(elip(q,(s*.045,.018,.055),(.027,.0085,.06)),-9),.004)
    return np.maximum(d,-(p[:,2]+.035))
def ma3(p,d): d=corta(d,plano(p-np.float32([.066,.100,0]),(.7,.72,.0),.0)+.012*ruido(p,16,2,3),.001);c=celda(p,8,5);return d+.0025*sm(.05,.01,c[:,1]-c[:,0])
def por(P,N,ao,cx,cv): n=ruido(P,8,3,2);c=celda(P,8,5);g=sm(.05,.012,c[:,1]-c[:,0])*(P[:,0]+.4*P[:,1]>.02);k=mez(tono('#d6d0c8'),tono('#8f8aa0'),np.clip(.25-.5*n+.6*(1-ao),0,1))*(.4+.65*ao)[:,None];k=k*(1-.85*g)[:,None];lag=np.exp(-((np.abs(P[:,0])-.045)/.0055)**2)*sm(.012,-.0,P[:,1])*(P[:,1]>-.11+.05*(P[:,0]>0));k=mez(k,tono('#1a1230'),np.clip(lag,0,1)*(P[:,2]>.0));return sal(k,13,.24)
# a escala 5: el simplificado trabaja en metros y aplanaba la cara
_e=lambda f:(lambda p,d:f(p/5,None if d is None else d/5)*5)
mascara=Pieza('mascara',Cuerpo([(-.68,-.95,-.25),(.68,.95,.6)],.0145,620,[_e(ma1),_e(ma2),_e(ma3)],lambda P,*a:por(P/5,*a),pliegue=45,suelo=0,agr=4),largo=.6)
# ---- ala: brazo óseo de mármol y tres órdenes de plumas; faltan algunas y otras son de chapa remendada. Raíz en 0, se abre hacia +x y arriba
_r=al(17);PL=[]
def _eje(t): return np.array([.05+.62*t+.10*np.sin(t*3.1),.02+.62*t-.42*t**2.4+.18*np.sin(t*3.1),-.02])
for fila,(n,l0,l1,w,zz) in enumerate(((11,.62,1.42,.088,.030),(12,.40,.72,.078,-.004),(12,.22,.36,.064,-.036))):
    for i in range(n):
        t=(i+.5)/n
        if fila==0 and i in(4,8): continue
        a=-1.62+1.05*t**1.3+.05*_r.normal();b=_eje(t);L0=(l0+(l1-l0)*np.sin(min(1,t*1.12)*1.57))*(.94+.10*_r.rand())*(.55 if fila==0 and i==9 else 1);PL.append((b,np.array([np.cos(a),np.sin(a),0]),L0,w*(1+.25*t),zz+.006*(i%2),(fila,i)))
def pluma(p,b,u,l,w,zz):
    q=p-np.float32(b);t=q@np.float32(u);n=np.float32([-u[1],u[0],0]);s=q@n;v=t/l;W=w*(.55+.45*np.sin(np.clip(v,0,1)*2.6+.3))*np.sqrt(np.clip(1-np.clip(v,0,1)**5,0,1));z=q[:,2]-zz-.10*np.clip(v,0,1.1)**2;e=np.maximum(np.abs(s+.02*np.sin(v*3))-W,np.maximum(-t,t-l));c=np.abs(z+.35*s*s/w)-.010-.007*np.exp(-(s/.012)**2);return np.maximum(e*.8,c)
def al1(p,d):
    d=tubo(p,[tuple(_eje(t)) for t in np.linspace(0,1,7)],[.085,.080,.070,.068,.055,.045,.020],.02)
    return d
def al2(p,d):
    for b,u,l,w,zz,_ in PL: d=une(d,pluma(p,b,u,l,w,zz),.004)
    return d
def al3(p,d): return d+.0045*ruido(p,9,3,4)
def pal_(P,N,ao,cx,cv):
    n=ruido(P,4,3,3);c=mez(tono('#cfc5b4'),tono('#85786a'),np.clip(.3-.5*n+.8*(1-ao),0,1))*(.35+.75*ao**1.2)[:,None]*(1+.25*sm(.4,.8,cx))[:,None];id=np.full(len(P),13);ru=np.full(len(P),.5);me=np.zeros(len(P));D=np.stack([pluma(P,b,u,l,w,zz) for b,u,l,w,zz,_ in PL],1);k=D.argmin(1);ch=np.array([f in((0,2),(0,6),(1,5),(1,9),(2,3),(0,9)) for *_,f in PL])[k]&(D.min(1)<.012);g=tono('#8a5a26')*(.35+.75*ao)[:,None]*(1+.5*n)[:,None];c[ch]=g[ch];id[ch]=14;ru[ch]=.34;me[ch]=.85;o=sal(c,id,ru);o['me']=me;return o
ala=Pieza('ala',Cuerpo([(-.10,-1.30,-.16),(1.95,.62,.24)],.0105,2100,[al1,al2,al3],pal_,pliegue=42,suelo=0,agr=5,suelto=.03),largo=.3)
PIEZAS=[sudario,zarza,polilla,mascara,ala]
