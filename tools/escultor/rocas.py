# Rocas: cantos, lascas y riscos. Se tiñen con la piedra de cada bioma: r = mezcla clara/oscura, g = lo que crece encima, b = luz horneada
from base import *
def tinte(s=1,mu=.6,id=24):
    def f(P,N,ao,cx,cv):
        n=ruido(P,1.7,4,s);n2=ruido(P,7,3,s+4);a=np.clip(.40-.7*n+.30*n2+.40*cv-.30*sm(.4,.85,cx),0,1);up=sm(.35,.85,N[:,1]);m=np.clip(sm(.02,.40,ruido(P,1.3,4,s+9)+.34*up-.27+(mu-.6))*up,0,1);q=sal(np.stack([a,m,np.clip((.22+.80*ao**1.3)*(1+.28*sm(.4,.85,cx))*.80,0,1)],1),np.where(m>.80,15,id));q['tinte']=1;return q
    return f
# paso 1: masa irregular. paso 2: planos de fractura. paso 3: estratos y lascas sueltas. paso 4: erosión y picado
def canto(nombre,s,h,tri,nc=13,est=0,mu=.6,res=None,suave=.03):
    h=np.float32(h);C=cortes_al(s,h,nc,(.50,.86));r=al(s+50);inc=r.normal(0,.22,2)
    masa=lambda p,d:elip(p,(0,h[1]*.42,0),h*1.12)+.16*h.min()*ruido(p/h.max(),1.6,2,s)
    def fractura(p,d):
        q=p-np.float32([0,h[1]*.42,0])
        for n,o in C: d=corta(d,plano(q,n,o)+.02*h.min()*ruido(p,3/h.max(),3,s+3),suave*h.min())
        return d
    # capas: cada estrato sobresale más o menos que el de arriba; en las rocas macizas, saltos grandes de lasca
    capa=al(s+60).uniform(-1,1,40);K=(.21 if est else .42)*h[1]*2
    def lascas(p,d):
        y=p[:,1]+inc[0]*p[:,0]+inc[1]*p[:,2]+.07*h.min()*ruido(p/h.max(),2,2,s+7);t=y/K+20;i=np.clip(np.int32(t),0,38);f=sm(.86,1,t-i);c=celda(p/h.max()+.06*ruido(p/h.max(),3,2,s+21)[:,None],1.5,s+20,(1,1.3,1))
        return d+(.105 if est else .045)*h.min()*(capa[i]*(1-f)+capa[i+1]*f)+.10*h.min()*(c[:,2]-.5)
    erosion=lambda p,d:d+.022*h.min()*ruido(p/h.max(),5,3,s+11)
    e=h*1.35;return Pieza(nombre,Cuerpo([(-e[0],-.25*h[1]-.02,-e[2]),(e[0],e[1]*1.25,e[2])],res or float(h.max()/38),tri,[masa,fractura,lascas,erosion],tinte(s,mu),pliegue=34),largo=float(h.max()*1.6),kit=1)
# risco: pared de bloques que se empujan unos a otros. paso 1: pilares; 2: repisas; 3: grietas; 4: desplome al pie; 5: erosión
def risco(nombre,s,w,h,tri,fondo=1.9,n=6,mu=.7):
    r=al(s);B=[];
    for i in range(n): x=((i+.5)/n-.5)*w*.92+r.normal()*.08*w/n;k=r.uniform(.62,1.0);B.append((x,h*k*(1-.25*abs(x/w*2)**2),r.uniform(-1.05,-.55),w/n*r.uniform(.55,.80),r.uniform(.55,.8),r.uniform(-.28,.28),r.uniform(-.10,.10)))
    for i in range(n-1): x=((i+1)/n-.5)*w*.86;B.append((x,h*r.uniform(.25,.52),r.uniform(-.45,-.1),w/n*r.uniform(.5,.75),r.uniform(.35,.55),r.uniform(-.5,.5),r.uniform(-.14,.14)))
    P_=[cortes_al(s+i*3,(b[3],b[1]/2,b[4]),9,(.62,.93)) for i,b in enumerate(B)]
    def pilares(p,d):
        for i,(x,y,z,a,c,g,t) in enumerate(B): q=gira(p,t*.6,g,t,(x,0,z));e=caja(q,(x,y/2-.2,z),(a,y/2+.2,c),.05);d=e if d is None else une(d,e,.05)
        return d
    def cortes(p,d):
        o=None
        for i,(x,y,z,a,c,g,t) in enumerate(B):
            q=gira(p,t*.6,g,t,(x,0,z));e=caja(q,(x,y/2-.2,z),(a,y/2+.2,c),.03);u=q-np.float32([x,y/2,z])
            for n_,k in P_[i]: e=corta(e,plano(u,n_,k)+.03*ruido(p,2.2,3,s+i),.02)
            o=e if o is None else une(o,e,.03)
        return o
    capa=al(s+60).uniform(-1,1,60)
    def repisas(p,d): y=p[:,1]+.14*p[:,0]+.10*ruido(p,.9,2,s+7);t=y/.52+15;i=np.clip(np.int32(t),0,58);f=sm(.88,1,t-i);return d+.115*(capa[i]*(1-f)+capa[i+1]*f)
    def grietas(p,d): c=celda(p+.12*ruido(p,1.5,2,s+30)[:,None],.85,s+31,(1.15,.7,1));return d+.20*(c[:,2]-.5)
    Q=[(r.uniform(-w*.46,w*.46),r.uniform(-.05,.55),r.uniform(.12,.42)) for _ in range(13)];QC=[cortes_al(s+90+i,(q[2],q[2]*.75,q[2]),9,(.5,.85)) for i,q in enumerate(Q)]
    def pie(p,d):
        for (x,z,a),K in zip(Q,QC):
            u=p-np.float32([x,a*.30,z]);e=elip(u,(0,0,0),(a*1.15,a*.85,a*1.1))
            for n_,k in K: e=np.maximum(e,plano(u,n_,k))
            d=une(d,e,.03)
        return d
    erosion=lambda p,d:d+.028*ruido(p,2.6,3,s+11)
    return Pieza(nombre,Cuerpo([(-w/2-.5,-.3,-fondo-.35),(w/2+.5,h*1.12,1.05)],.050,tri,[pilares,cortes,repisas,grietas,pie,erosion],tinte(s,mu),pliegue=33),largo=2.0,kit=1)
PIEZAS=[canto('canto1',3,(.95,.72,.80),197),canto('canto2',17,(.80,.62,.95),190,est=1),canto('canto3',29,(1.0,.55,.72),174),canto('canto4',41,(.62,.95,.60),197,est=1),
 canto('china1',53,(.9,.7,.8),36,9),canto('china2',61,(.8,.62,.9),36,9),canto('laja1',71,(1.05,.30,.8),150,10,est=1),
 risco('risco1',5,3.7,3.1,1900),risco('risco2',13,3.9,2.4,1700,n=5),risco('risco3',23,3.5,4.1,2000,n=5)]
