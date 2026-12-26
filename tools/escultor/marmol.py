# Mármol labrado del Reloj de Sol: pilar, arcos, paño, peana, tambor con sus horas, obelisco, losas de hora, lápida, baranda y estatua velada.
# Pulido y a franjas blancas y negras: las juntas son un rebaje de verdad, así el color cambia justo en el canto
from base import *
from reloj import oro,pol,gn4
BL,BO,NG,NO=tono('#cbc1ae'),tono('#83745d'),tono('#38333c'),tono('#17141a')
def marmol(negro,s=1,cl=1.25):
    """negro(P) -> dónde va la piedra negra. Vetas largas, canto gastado más claro y mugre en los rincones"""
    def f(P,N,ao,cx,cv):
        n=ruido(P,1.6,4,s);v=np.exp(-(ruido(P,2.1,5,s+3)/.022)**2)*sm(-.15,.35,ruido(P,1.3,2,s+8));k=np.asarray(negro(P),bool)[:,None]
        b=mez(BL[None],BO[None],np.clip(.22-.5*n+.45*v+.5*cv+.35*sm(.35,0,P[:,1]),0,1));g=mez(NG[None],NO[None],np.clip(.4-.6*n+.3*cv,0,1))+v[:,None]*.20*np.array([1,.86,.70])
        c=np.where(k,g,b);c=c*(1+(cl-1)*sm(.4,.85,cx))[:,None]*(.26+.82*ao**1.2)[:,None];return sal(c,13,.46+.3*(1-ao)+.15*cv)
    return f
franja=lambda y0,h,i=0:lambda P:(np.floor((P[:,1]-y0)/h).astype(int)+i)%2==1
cuad=lambda x,z,k=1.34:np.maximum(np.maximum(np.abs(x),np.abs(z)),(np.abs(x)+np.abs(z))/k)
def perfil(y,Y,R): return np.interp(y,Y,R)
junta=lambda y,y0,h,a=.010,w=.016:a*np.exp(-(((y-y0+h/2)%h-h/2)/w)**2)
desg=lambda k=1,s=3:lambda p,d:d+k*(.004*ruido(p,11,3,s)+.007*sm(.28,.6,ruido(p,5,2,s+2)))
def mella(L_,s=5,r=.02): return lambda p,d:rompe(p,d,L_,s,r,8)
# ---- pilar de 2,30: 1 perfil, 2 baquetones y hojas del capitel, 3 juntas, 4 golpes
def pi1(p,d): x,y,z=p.T;return np.maximum((cuad(x,z)-perfil(y,[0,.13,.15,.19,.23,.27,1.93,1.95,1.99,2.0,2.17,2.19,2.30],[.375,.375,.35,.345,.30,.265,.265,.30,.30,.262,.365,.40,.40]))*.75,np.maximum(-y,y-2.30))
def pi2(p,d):
    x,y,z=p.T
    for a in(-1,1):
        for b in(-1,1): d=une(d,cono(p,(a*.235,.26,b*.235),(a*.235,1.94,b*.235),.052,.052),.008)
    X,Z=np.abs(x),np.abs(z);
    for u,w in((x,Z),(z,X)):
        for c in(-.17,0,.17): t=(y-2.0)/.17;d=une(d,np.maximum(elip(np.stack([u,y,w],1),(c,2.06,.315),(.075,.13,.05)),y-2.18),.012)
    return d
pi3=lambda p,d:d+junta(p[:,1],.27,.277)*(p[:,1]<1.93)*(p[:,1]>.3)
pilar=Pieza('m_pilar',Cuerpo([(-.42,-.02,-.42),(.42,2.32,.42)],.0125,430,[pi1,pi2,pi3,desg(),mella([((1,.4,.7),.86),((-1,-.1,1),.50)])],marmol(lambda P:((P[:,1]>.27)&(P[:,1]<1.93)&franja(.27,.277,1)(P))|(P[:,1]<.14)|(P[:,1]>2.185),2),pliegue=42),largo=.5)
# ---- tramo de arcada de 2 m: 1 lienzo con el hueco, 2 dovelas en resalte y baquetones, 3 clave y cornisa con dentellones, 4 juntas y golpes. Apoya en y=0
NV=9
def ar1(p,d): x,y,z=p.T;return np.maximum(np.maximum(np.abs(x)-1.0,np.abs(z)-.225),np.maximum(np.maximum(-y,y-1.18),-(np.where(y>0,L(x,y),np.abs(x))-.70)))
def ar2(p,d):
    x,y,z=p.T;r=L(x,y);a=np.arctan2(y,x);ju=np.abs(((a/np.pi*NV)%1)-.0);ju=np.minimum(ju,1-ju)*np.pi/NV*r;b=np.maximum(np.maximum(np.abs(r-.875)-.170,np.abs(z)-.265+.012*np.exp(-(ju/.014)**2)),-y);d=np.minimum(d,b)
    for R_,q in((1.06,.030),(.725,.026)): d=une(d,np.maximum(L(r-R_,np.abs(z)-.262)-q,-y),.006)
    return d
def ar3(p,d):
    x,y,z=p.T;t=(y-.66)/.5;d=une(d,np.maximum(np.maximum(np.abs(x)-(.085+.055*t),np.abs(z)-.325+.05*(1-t)),np.maximum(.66-y,y-1.16)),.01)
    c=np.maximum(np.abs(x)-1.0,np.maximum(np.abs(z)-perfil(y,[1.16,1.20,1.235,1.24,1.31,1.33,1.40],[.24,.27,.27,.30,.36,.38,.38]),np.maximum(1.16-y,y-1.40)))*.8
    return np.minimum(d,c)
def ar4(p,d): x,y,z=p.T;dn=np.maximum(np.maximum(np.abs((x*7.5)%1-.5)/7.5-.036,np.abs(z)-.315),np.abs(y-1.205)-.032);return np.minimum(d,np.maximum(dn,np.abs(x)-.99))
def n_ar(P): x,y=P[:,0],P[:,1];r=L(x,y);i=np.floor(np.clip(np.arctan2(y,x)/np.pi,0,.999)*NV).astype(int);return np.where((r<1.075)&(y<1.17)&~((np.abs(x)<.14)&(y>.66)),i%2==0,(np.floor(y/.236).astype(int)%2==0)&(y<1.17))|(y>1.32)|((np.abs(x)<.14)&(y>.66)&(y<1.17)&False)
arco=Pieza('m_arco',Cuerpo([(-1.02,-.02,-.40),(1.02,1.42,.40)],.0145,640,[ar1,ar2,ar3,ar4,desg(),mella([((-1,1.1,.6),1.62)],7)],marmol(n_ar,4),pliegue=40,suelo=0),largo=.5)
# el mismo tramo caído: queda el arranque de la izquierda, con la rotura en escalón por las dovelas
ro=lambda p,d:np.maximum(d,np.maximum(p[:,0]*1.0+.38*p[:,1]+.20+.07*ruido(p,3.2,3,6)+.05*np.sign(np.sin(p[:,1]*13)),-9))
arcor=Pieza('m_arcor',Cuerpo([(-1.02,-.02,-.40),(1.02,1.42,.40)],.0145,420,[ar1,ar2,ar3,ro,ar4,ro,desg()],marmol(n_ar,4),pliegue=38,suelo=0),largo=.5)
# ---- paño ciego de 2,9 × 2,7: 1 lienzo con zócalo y cornisa, 2 óculo hundido con su moldura, 3 juntas a soga y dentellones, 4 golpes
def mu1(p,d): x,y,z=p.T;return np.maximum(np.maximum(np.abs(x)-1.42-.0*y,(np.abs(z)-perfil(y,[0,.30,.34,.37,2.32,2.36,2.42,2.43,2.55,2.57,2.68],[.33,.33,.29,.245,.245,.28,.28,.32,.38,.41,.41]))*.8),np.maximum(-y,y-2.68))
def mu2(p,d):
    x,y,z=p.T;r=L(x,y-1.36);d=np.maximum(d,-np.maximum(r-.76,.155-z));d=une(d,L(r-.80,z-.245)-.050,.008);d=une(d,L(r-.70,z-.165)-.022,.006);a=np.arctan2(y-1.36,x);k=np.abs((a/6.2832*24)%1-.5)/24*6.2832*r;return une(d,np.maximum(np.maximum(k-.030*(1-(r-.2)/.6),np.abs(z-.155)-.022),np.maximum(r-.68,.40-r)),.01)
def mu3(p,d):
    x,y,z=p.T;f=(y>.37)&(y<2.32)&(L(x,y-1.36)>.86);j=np.floor((y-.37)/.325);u=((x+.36*(j%2))/.72)%1;u=np.minimum(u,1-u)*.72;d=d+np.where(f,junta(y,.37,.325,.011)+.010*np.exp(-(u/.014)**2),0)
    dn=np.maximum(np.maximum(np.abs((x*6)%1-.5)/6-.045,np.abs(z)-.345),np.maximum(np.abs(y-2.385)-.038,np.abs(x)-1.40));return np.minimum(d,dn)
muro=Pieza('m_muro',Cuerpo([(-1.46,-.02,-.44),(1.46,2.72,.44)],.0165,600,[mu1,mu2,mu3,desg(1.2),mella([((1,1,.2),2.75),((-1,.2,1),1.62)],9,.03)],marmol(lambda P:((P[:,1]>.37)&(P[:,1]<2.32)&(L(P[:,0],P[:,1]-1.36)>.75)&franja(.37,.325,1)(P))|(P[:,1]<.31)|((L(P[:,0],P[:,1]-1.36)<.70)&(P[:,2]>.1)),6),pliegue=40),largo=.6)
# ---- peana de 1 × 0,62: 1 molduras, 2 recuadro hundido con rombo, 3 golpes
def pe1(p,d): x,y,z=p.T;return np.maximum((cuad(x,z,1.9)-perfil(y,[0,.10,.12,.15,.17,.45,.47,.50,.52,.62],[.50,.50,.47,.46,.41,.41,.45,.45,.49,.49]))*.75,np.maximum(-y,y-.62))
def pe2(p,d):
    X,y,Z=np.abs(p[:,0]),p[:,1],np.abs(p[:,2])
    for u,w in((X,Z),(Z,X)): d=np.maximum(d,-np.maximum(np.maximum(u-.29,np.abs(y-.31)-.095),.388-w));d=une(d,np.maximum(u*.36+np.abs(y-.31)-.070,w-.408),.01)
    return d
peana=Pieza('m_peana',Cuerpo([(-.53,-.02,-.53),(.53,.64,.53)],.0115,230,[pe1,pe2,desg(),mella([((1,.8,1),1.18),((-1,1,.3),1.0)])],marmol(lambda P:(P[:,1]<.11)|(P[:,1]>.505),8),pliegue=40),largo=.35)
# ---- horas en números romanos: varillas en relieve
SEG={'I':(.30,[(0,-.5,0,.5)]),'V':(.56,[(-.22,.5,0,-.5),(.22,.5,0,-.5)]),'X':(.56,[(-.22,.5,.22,-.5),(.22,.5,-.22,-.5)])}
ROM=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']
def romano(u,v,s,k,g=.055):
    """distancia en el plano al número s, de alto k, con remates en las puntas"""
    t=sum(SEG[c][0] for c in s);x=-t/2;d=np.full(len(u),9.,np.float32);q=np.stack([u,v],1)/k
    for c in s:
        w,l=SEG[c]
        for a,b,e,f in l:
            A=np.array([a+x+w/2,b]);B=np.array([e+x+w/2,f]);ab=B-A;h=np.clip(((q-A)@ab)/(ab@ab),0,1);d=np.minimum(d,L(*(q-A-h[:,None]*ab).T)-g*(1+.45*(np.abs(h-.5)*2)**4))
        x+=w
    b=np.maximum(np.abs(q[:,0])-t/2+.03,np.abs(np.abs(q[:,1])-.52)-.035);return np.minimum(d,b)*k
# ---- tambor del gnomon, 2 m de radio: 1 tres gradas con bocel, 2 corona de las horas, 3 juntas y golpes; las horas y dos aros van en oro
def ta1(p,d): x,y,z=p.T;r=L(x,z);return np.maximum((r-perfil(y,[0,.15,.155,.20,.205,.35,.355,.40,.405,.56,.565,.62],[1.95,1.95,2.0,2.0,1.60,1.60,1.65,1.65,.98,.98,1.03,1.03]))*.6,np.maximum(-y,y-.62))
def ta2(p,d): x,y,z=p.T;r=L(x,z);d=np.maximum(d,-np.maximum(np.abs(r-1.33)-.235,.382-y));return np.maximum(d,-np.maximum(np.maximum(r-.86,.605-y),.0-r))
def ta3(p,d): x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);n=np.where(r>1.66,15,np.where(r>1.05,12,8));k=np.abs(((a/6.2832*n)%1)-.5);k=(.5-k)/n*6.2832*r;return d+.014*np.exp(-(k/.016)**2)
tR=lambda p:(np.arctan2(p[:,2],p[:,0]),L(p[:,0],p[:,2]))
def num(p,d):
    a,r=tR(p);i=np.round(a/6.2832*12);b=i*6.2832/12;u=r*np.sin(a-b);w=r*np.cos(a-b)-1.33;o=np.full(len(p),9.,np.float32);j=(i.astype(int)+9)%12
    for k in range(12):
        q=j==k
        if q.any(): o[q]=romano(-u[q],-w[q],ROM[k],.27,.075)
    return np.maximum(np.maximum(o,np.abs(p[:,1]-.385)-.022),0*o-9)
def aro_(p,d): a,r=tR(p);d=np.minimum(d,L((r-1.585)*.9,p[:,1]-.395)-.022);d=np.minimum(d,L((r-1.075)*.9,p[:,1]-.395)-.022);return np.minimum(d,L((r-.88)*.9,p[:,1]-.618)-.020)
ORO=oro('#cf9f4c','#5a3a18',kv=.25,s=6)
tambor=Pieza('m_tambor',[Cuerpo([(-2.03,-.02,-2.03),(2.03,.64,2.03)],.021,620,[ta1,ta2,ta3,desg(1.4)],marmol(lambda P:(L(P[:,0],P[:,2])>1.70)|((np.abs(L(P[:,0],P[:,2])-1.33)<.23)&(P[:,1]<.39)&(P[:,1]>.3)),10),pliegue=36,suelto=.0),Cuerpo([(-1.68,.34,-1.68),(1.68,.66,1.68)],.0125,820,[num,aro_],ORO,pliegue=50,suelto=0)],largo=.4)
# ---- aguja nueva: 1 marco en cuña, 2 roleos de hierro forjado y sol calado, 3 dragoncillo del extremo, 4 golpes. Plano XY
def esp(p,c,r0,r1,v,a0,g,z=.03):
    P=[(c[0]+(r0+(r1-r0)*t)*np.cos(a0+v*t*6.2832),c[1]+(r0+(r1-r0)*t)*np.sin(a0+v*t*6.2832),0) for t in np.linspace(0,1,15)];return tubo(p,P,list(np.linspace(g,g*.55,15)),.004)
def g1(p,d):
    x,y,z=p.T;A,B,C=(-.62,.05),(1.22,.05),(-.62,1.55);d=None
    for (a,b,w) in((A,B,.062),(A,C,.055),(C,B,.070)):
        A_,B_=np.float32(a),np.float32(b);q=p[:,:2];ab=B_-A_;t=np.clip(((q-A_)@ab)/(ab@ab),0,1);e=L(*(q-A_-t[:,None]*ab).T);e=np.maximum(e-w,np.abs(z)-.062);e=np.minimum(e,np.maximum(e*0+L(*(q-A_-t[:,None]*ab).T)-w*.55,np.abs(z)-.085));d=e if d is None else np.minimum(d,e)
    # filo de la hipotenusa: es el que da la hora
    return une(d,cono(p,(-.66,1.66,0),(1.30,.06,0),.030,.030),.02)
def g2(p,d):
    c=(-.17,.48,0)
    for (q,r0,r1,v,a,g) in(((-.40,.98),.19,.035,1.4,-.9,.034),((.42,.27),.17,.03,1.4,2.7,.034),((-.45,.22),.13,.03,1.2,.4,.028),((.72,.17),.10,.025,1.2,2.9,.024),((-.50,1.24),.10,.02,1.1,-1.2,.022)): d=une(d,esp(p,q,r0,r1,v,a,g),.012)
    for k in range(9): t=k*.698+.2;d=une(d,cono(p,(c[0]+.20*np.cos(t),c[1]+.20*np.sin(t),0),(c[0]+.36*np.cos(t),c[1]+.36*np.sin(t),0),.030,.006),.008)
    return une(d,np.maximum(L(L(p[:,0]-c[0],p[:,1]-c[1])-.215,p[:,2])-.034,-9),.01)
def g3(p,d):
    d=une(d,tubo(p,[(1.18,.05,0),(1.38,.10,0),(1.46,.26,0),(1.37,.39,0),(1.25,.34,0),(1.28,.24,0)],[.062,.058,.050,.044,.036,.045],.01),.03);d=une(d,elip(p,(-.64,1.68,0),(.085,.10,.085)),.02);d=une(d,cono(p,(-.64,1.74,0),(-.68,1.98,0),.045,.006),.02)
    return une(d,np.maximum(cuad(p[:,0]*.35,p[:,2]*1.4)-.26,np.abs(p[:,1]-.0)-.045),.02)
gnomon=Pieza('gnomon',Cuerpo([(-.80,-.06,-.24),(1.54,2.0,.24)],.0115,1500,[g1,g2,g3,gn4],oro('#c29552','#4e3118',kv=.45),pliegue=48,agr=4),largo=.5)
# ---- estatua velada: 1 masa y contrapposto, 2 brazo que señala con su mano, 3 manto y velo con pliegues hondos, 4 rostro bajo el velo, 5 mellas
def fold(a,n,f): t=(a*n+f)/6.2832;t=np.abs((t%1)-.5)*2;return t**1.6
def v1(p,d):
    x,y,z=p.T;q=p-np.stack([.045*np.sin(y*2.2),0*y,.02*np.sin(y*1.7)],1);d=cono(q,(0,.10,0),(0,.95,0),.335,.185);d=une(d,elip(q,(0,1.00,0),(.215,.17,.175)),.10);d=une(d,elip(q,(0,1.30,.0),(.215,.22,.155)),.08);d=une(d,cono(q,(-.17,1.46,0),(.17,1.46,0),.085,.085),.08);d=une(d,cono(q,(0,1.5,0),(0,1.62,.02),.07,.065),.05);return une(d,elip(q,(0,1.735,.025),(.098,.135,.118)),.03)
def v2(p,d):
    d=une(d,tubo(p,[(.17,1.46,.02),(.40,1.40,.13),(.64,1.46,.25)],[.088,.064,.044],.03),.05);d=une(d,elip(p,(.70,1.475,.28),(.055,.032,.040)),.03);d=une(d,tubo(p,[(.735,1.485,.297),(.80,1.492,.33),(.875,1.490,.367)],[.0155,.0145,.011],.006),.012)
    for i,(a,b) in enumerate(((.0,.0),(-.012,.024),(-.026,.046))): d=une(d,tubo(p,[(.73-a*.2,1.465-.012*i,.285-.018*i),(.765,1.450-.014*i,.292-.020*i),(.748,1.425-.010*i,.275-.018*i)],[.0145,.0140,.012],.004),.008)
    d=une(d,tubo(p,[(.690,1.50,.255),(.725,1.518,.262),(.755,1.512,.275)],[.017,.015,.012],.004),.012)
    return une(d,tubo(p,[(-.18,1.44,.02),(-.255,1.17,.09),(-.06,1.13,.215)],[.085,.066,.044],.03),.05)
def v3(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);k=sm(1.12,.70,y);w=.5*np.sin(a*2+y*1.3)+.25*np.sin(y*3+a);f=fold(a,11,4*w)*.62+fold(a,19,6*w+1)*.38;d=d-.085*k*(f-.55)*(.6+.4*sm(.9,0,y))
    # manto cruzado sobre el pecho, en ondas que cuelgan del hombro
    u=y*1.0+.55*x;d=d-.016*fold(u*15+2.0*np.abs(z),1,0)*sm(.98,1.06,y)*sm(1.52,1.42,y)*sm(.32,.2,x)
    # manga que cuelga del brazo tendido
    t=np.clip((x-.26)/.30,0,1);yy=1.41-.10*np.sin(t*3.14)*0;h=.62*np.sin(t*2.6+.35);m=np.maximum(np.maximum(np.abs(z-(.05+.42*(x-.17))-.016*np.sin(y*3+x*34))-.022-.012*np.sin(x*40),.26-x),np.maximum(x-.56,np.maximum(y-1.43,1.40-h-y)));d=une(d,m,.03)
    # velo desde la coronilla hasta la espalda
    v=np.abs(L(x*1.0,np.where(z>-.015,(z+.015)*1.25,(z+.015)*.92))-perfil(y,[.72,1.0,1.3,1.5,1.62,1.74,1.84,1.90],[.36,.315,.285,.25,.165,.140,.105,.02]))-.013;v=v-.020*(fold(a,15,3*w)-.5)*sm(1.62,1.35,y);ab=np.maximum(v,np.maximum(np.maximum(.74+.66*sm(-.08,.12,z)+.05*np.abs(x)/.2*sm(0,.1,z)-y+.05*np.sin(a*3),y-1.90),-elip(p,(0,1.738,.17),(.074,.108,.12))));return une(d,ab,.012)
def v4(p,d):
    c=(0,1.735,.02);d=resta(d,elip(p,(.040,1.752,.148),(.026,.017,.022)),.012);d=resta(d,elip(p,(-.040,1.752,.148),(.026,.017,.022)),.012);d=une(d,tubo(p,[(0,1.775,.128),(0,1.722,.158)],[.010,.017],.01),.012)
    for s in(1,-1): d=une(d,elip(p,(s*.040,1.747,.130),(.020,.011,.013)),.004);d=une(d,tubo(p,[(s*.016,1.776,.136),(s*.045,1.784,.128),(s*.074,1.768,.104)],.0075,.004),.010)
    d=une(d,elip(p,(0,1.690,.138),(.026,.0085,.013)),.006);return une(d,elip(p,(0,1.652,.115),(.030,.022,.026)),.02)
def v5(p,d): d=np.maximum(d,-p[:,1]);d=rompe(p,d,[((-1,.25,.5),.60)],5,.03,7);return resta(d,elip(p,(-.13,1.87,.03),(.06,.05,.07))+.02*ruido(p,14,2,4),.01)+.003*ruido(p,14,3,4)
velada=Pieza('velada',Cuerpo([(-.44,-.02,-.44),(.92,1.95,.46)],.0095,1700,[v1,v2,v3,v4,v5],marmol(lambda P:P[:,1]<-1,12,1.35),pliegue=50,agr=4),largo=.45)
# ---- obelisco de 3 m: 1 fuste, 2 recuadros y anillos, 3 golpes; punta de oro
of=lambda y:.30-.125*y/3
def ob1(p,d): x,y,z=p.T;return np.maximum((np.maximum(np.abs(x),np.abs(z))-of(y))*.95,np.maximum(-y,y-2.72))
def ob2(p,d):
    X,y,Z=np.abs(p[:,0]),p[:,1],np.abs(p[:,2]);R_=of(y)
    for u,w in((X,Z),(Z,X)): d=np.maximum(d,-np.maximum(np.maximum(u-R_*.62,np.abs(np.abs(y-1.36)-.60)-.46),R_-.026-w));d=une(d,np.maximum(np.abs(np.abs((y*5.2)%1-.5)-u*1.5)-.05,np.maximum(w-R_+.010,np.maximum(u-R_*.56,np.abs(np.abs(y-1.36)-.60)-.42))),.004)
    for a in(.10,1.36,2.62): d=une(d,np.maximum(np.maximum(X,Z)-of(a)-.030,np.abs(y-a)-.045),.012)
    return d
def op(p,d): x,y,z=p.T;m=np.maximum(np.abs(x),np.abs(z));return np.maximum(np.maximum((m*1+(y-3.22)*.42)*.9,m-.205),2.70-y)
obel=Pieza('m_obelisco',[Cuerpo([(-.36,-.02,-.36),(.36,2.74,.36)],.0125,260,[ob1,ob2,desg(),mella([((1,.15,1),.62)],4,.02)],marmol(lambda P:(np.abs(P[:,1]-.10)>.05)&(np.abs(P[:,1]-1.36)>.05)&(np.abs(P[:,1]-2.62)>.05),14,1.5),pliegue=36),Cuerpo([(-.24,2.66,-.24),(.24,3.26,.24)],.0125,60,[op,gn4],ORO,pliegue=30)],largo=.4)
# ---- losas de hora, tiradas: marco, número de oro y una esquina rota
def losa(n,s,cor,neg):
    def a(p,d): x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x),np.abs(z))-.50+.35*np.clip(y-.085,0,1),np.maximum(-y,y-.115));return np.maximum(d,-np.maximum(np.maximum(np.abs(x),np.abs(z))-.405,.092-y))
    q=lambda p,d:np.maximum(np.maximum(romano(p[:,0],-p[:,2],n,.44,.062),np.abs(p[:,1]-.095)-.020),(p@np.float32(cor[0])/np.linalg.norm(cor[0])-cor[1]))
    return Pieza('m_hora_'+n,[Cuerpo([(-.53,-.02,-.53),(.53,.13,.53)],.0105,90,[a,mella([cor],s,.03),desg()],marmol(lambda P:np.full(len(P),neg),s),pliegue=36),Cuerpo([(-.5,.06,-.5),(.5,.13,.5)],.0088,120,[q],ORO,pliegue=45,suelto=0)],largo=.25)
HOR=[losa('II',21,((1,0,.7),.46),0),losa('IX',23,((-1,0,1),.44),1),losa('IV',27,((.3,0,-1),.40),0)]
# ---- lápida negra del sello: arco apuntado con marco, rayos hundidos y las doce marcas; y partida en dos
def la1(p,d): x,y,z=p.T;ar=np.where(y>1.25,L(np.abs(x)+.30,y-1.25)-1.0,np.abs(x)-.70);return np.maximum(np.maximum(ar,np.abs(z)-.125),-y)
def la2(p,d): x,y,z=p.T;ar=np.where(y>1.25,L(np.abs(x)+.30,y-1.25)-1.0,np.abs(x)-.70);d=np.maximum(d,-np.maximum(np.maximum(ar+.10,.080-z),.14-y));d=une(d,np.maximum(L(ar+.05,z-.125)-.028,.0-y),.006);r=L(x,y-1.05);a=np.arctan2(y-1.05,x);k=np.abs((a/6.2832*16)%1-.5)/16*6.2832*r;return une(d,np.maximum(np.maximum(k-.012-.02*(1-r/1.2),np.abs(z-.08)-.020),np.maximum(ar+.13,np.maximum(.52-r,.18-y))),.008)
def m12(p,d):
    x,y,z=p.T;r=L(x,y-1.05);a=np.arctan2(y-1.05,x);k=np.abs((a/6.2832*12)%1-.5)/12*6.2832*r;return np.minimum(np.maximum(np.maximum(k-.022,np.abs(r-.50)-.045),np.abs(z-.085)-.030),L(r-.42,z-.085)-.018)
LC=[(-.76,-.02,-.17),(.76,2.24,.19)];negra=marmol(lambda P:P[:,1]>-1,31,1.6);parte=lambda s:lambda p,d:np.maximum(d,s*(p[:,1]-.62-.45*p[:,0]+.12*ruido(p,3,3,8)))
lap=[Pieza('m_lapida',[Cuerpo(LC,.0125,300,[la1,la2,desg()],negra,pliegue=40),Cuerpo([(-.6,.4,.0),(.6,1.7,.17)],.0095,330,[m12],ORO,pliegue=50,suelto=0)],largo=.4),Pieza('m_lapida1',Cuerpo(LC,.0135,200,[la1,la2,parte(1),desg()],negra,pliegue=38),largo=.4),Pieza('m_lapida2',Cuerpo(LC,.0135,230,[la1,la2,parte(-1),desg()],negra,pliegue=38,suelo=0),largo=.4)]
# ---- pasamanos de 2 m, moldurado
def ba1(p,d): x,y,z=p.T;return np.maximum(np.abs(x)-1.0,np.maximum((np.abs(z)-perfil(y,[0,.05,.055,.09,.10,.17,.20],[.17,.17,.20,.20,.235,.235,.19]))*.8,np.maximum(-y,y-.20)))
baranda=Pieza('m_baranda',Cuerpo([(-1.03,-.02,-.27),(1.03,.22,.27)],.0125,190,[ba1,lambda p,d:d+.012*np.exp(-((np.abs(p[:,0])-.33)/.014)**2),desg(),mella([((1,.8,.5),.96)],6)],marmol(lambda P:np.ones(len(P),bool),33,1.5),pliegue=36,suelo=0),largo=.3)
# ---- hoja de la puerta del sol, 2,8 × 2,85: 1 tablero con bastidor, 2 medio sol de rayos y casetones, 3 roblones y golpes. El canto del cierre es x=0
def ho1(p,d): x,y,z=p.T;d=np.maximum(np.maximum(np.abs(x-1.40)-1.40,np.abs(z)-.075),np.maximum(-y,y-2.85));return np.maximum(d,-np.maximum(np.maximum(np.abs(x-1.40)-1.22,np.abs(y-1.42)-1.25),.045-np.abs(z)))
def ho2(p,d):
    x,y,z=p.T;Z=np.abs(z);r=L(x,y-1.6);a=np.arctan2(y-1.6,x);m=np.maximum(np.abs(x-1.40)-1.22,np.abs(y-1.42)-1.25);k=np.abs((a/6.2832*28)%1-.5)/28*6.2832*r
    d=une(d,np.maximum(np.maximum(k-.055*np.clip(1.15-(r-1.0)/2.2,.3,1.1)*r**.5,Z-.072),np.maximum(m,1.12-r)),.008)
    for R_ in(1.08,1.70): d=une(d,np.maximum(L(r-R_,Z-.060)-.036,m),.01)
    return une(d,np.maximum(np.maximum(np.abs(np.abs(((a/6.2832*14)%1)-.5)/14*6.2832*r-.10)-.028,Z-.068),np.maximum(np.maximum(m,1.70-r),r-1.72*2)),.004)*1.
def ho3(p,d):
    x,y,z=p.T;Z=np.abs(z);u=np.minimum(np.abs(x-.09),np.abs(x-2.71));v=np.abs((y/.285+.5)%1-.5)*.285;d=une(d,L(np.maximum(u,0),v,(Z-.075)*1.3)-.036,.006);w=np.minimum(np.abs(y-.09),np.abs(y-2.76));t=np.abs((x/.28+.5)%1-.5)*.28;return une(d,L(w,t,(Z-.075)*1.3)-.036,.006)+.003*ruido(p,14,3,4)
hoja=Pieza('m_hoja',Cuerpo([(-.03,-.02,-.13),(2.83,2.88,.13)],.014,90,[ho1,ho2,ho3,desg(1.2)],oro('#8f6a38','#2c1b0e',kv=.6,s=9),pliegue=36),largo=.35)
def hor(p,*b,px=1.,hondo=.05):
    """qué pasos dan la silueta de cada cuerpo (el resto va a la textura), densidad de textura y cuánto se busca hacia dentro"""
    for c,i in zip(p.c,b): c.bajo=i
    for c in p.c: c.px=px;c.hondo=hondo
hor(pilar,[0,1,4]);hor(arco,[0,1,2,5],px=.95,hondo=.07);hor(arcor,[0,1,2,3],px=.8,hondo=.07);hor(muro,[0,1,4],px=.92,hondo=.07);hor(peana,[0,1,3],px=1.1);hor(tambor,[0,1],[0,1],px=.72);hor(gnomon,[0,1,2],px=.8);hor(velada,[0,1,2,3],px=1.15);hor(obel,[0,3],[0],hondo=.06)
for h in HOR: hor(h,[0,1],[0],px=1.1)
for l in lap: hor(l,[0,1] if l is lap[0] else [0,1,2],[0],hondo=.05)
hor(baranda,[0,3],px=.8)
hor(hoja,[0],px=.62)
PIEZAS=[pilar,arco,arcor,muro,peana,tambor,gnomon,velada,obel,*HOR,*lap,baranda,hoja]
