# Árboles: el esqueleto de ramas se calcula, pero la madera se esculpe por pasos sobre él. Las puntas (pts) van con la pieza y el juego cuelga ahí el follaje.
from base import *
@nb.njit(cache=True,parallel=True,fastmath=True)
def _ramas(P,A,B,ra,rb,l0,k):
    N=len(P);R=np.empty((N,4),np.float32)
    for q in nb.prange(N):
        x,y,z=P[q];d=9.;bd=9.;bi=0;bt=0.
        for i in range(len(A)):
            ax,ay,az=A[i];ux=B[i,0]-ax;uy=B[i,1]-ay;uz=B[i,2]-az;t=((x-ax)*ux+(y-ay)*uy+(z-az)*uz)/(ux*ux+uy*uy+uz*uz);t=min(1.,max(0.,t));r=ra[i]+(rb[i]-ra[i])*t;e=((x-ax-t*ux)**2+(y-ay-t*uy)**2+(z-az-t*uz)**2)**.5-r;kk=max(.004,min(k*.45,r*.42))
            if e<bd: bd=e;bi=i;bt=t
            h=max(kk-abs(d-e),0.)/kk;d=min(d,e)-h*h*kk*.25
        R[q,0]=d;R[q,1]=bi;R[q,2]=ra[bi]+(rb[bi]-ra[bi])*bt;R[q,3]=l0[bi]+bt*((A[bi,0]-B[bi,0])**2+(A[bi,1]-B[bi,1])**2+(A[bi,2]-B[bi,2])**2)**.5
    return R
class Esq:
    def __init__(s,sem): s.r=al(sem);s.A=[];s.B=[];s.ra=[];s.rb=[];s.l=[];s.pts=[];s.niv=[]
    def curva(s,p,d,l,r0,r1,n=4,cod=.35,sube=.0,l0=0,niv=0,punta=1):
        """rama con codos: cada tramo tuerce un poco y la gravedad o la luz la llevan abajo o arriba"""
        p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d)
        for i in range(n):
            d=d+s.r.normal(0,cod,3)*np.array([1,.6,1]);d[1]+=sube;d/=np.linalg.norm(d);q=p+d*l/n;a,b=[r0+(r1-r0)*(t/n)**.8 for t in(i,i+1)];s.A.append(p);s.B.append(q);s.ra.append(a);s.rb.append(b);s.l.append(l0+l*i/n);s.niv.append(niv);p=q
        if punta: s.pts.append(p)
        return p,d,l0+l
    def crece(s,p,d,l,r,niv,k=3,abre=.8,sube=.12,cod=.3,l0=0,merma=.68):
        e,d2,l1=s.curva(p,d,l,r,r*.70 if niv else .011,4 if niv>1 else 3,cod,sube,l0,niv,punta=niv==0)
        if niv:
            f=s.r.uniform(0,6.28)
            for i in range(k):
                a=f+i*6.283/k+s.r.normal(0,.35);v=d2*.75+np.array([np.cos(a),s.r.uniform(.0,.6),np.sin(a)])*abre;s.crece(e,v,l*merma*s.r.uniform(.8,1.15),r*.70*s.r.uniform(.72,.98),niv-1,max(2,k-1) if niv<3 else k,abre,sube,cod,l1,merma)
        return e
    def raices(s,n,l,r,alto=.35):
        f=s.r.uniform(0,6)
        for i in range(n):
            a=f+i*6.283/n+s.r.normal(0,.2);c=np.array([np.cos(a),0,np.sin(a)]);p=c*r*.35+np.array([0,alto,0]);q=c*l*.42+np.array([0,alto*.18,0]);t=a+s.r.normal(0,.5);e=q+np.array([np.cos(t),-.35,np.sin(t)])*l*.62;m=(p+q)/2+np.array([0,-alto*.12,0])
            for x,y,g,h in((p,m,r*.62,r*.5),(m,q,r*.5,r*.34),(q,e,r*.34,.015)): s.A.append(x);s.B.append(y);s.ra.append(g);s.rb.append(h);s.l.append(0);s.niv.append(-1)
    def quita(s,n): # muñones: ramas gordas cortadas de cuajo
        s.mun=n
def arbol(nombre,s,arma,tri,col=('#8a7a68','#40362d'),musgo=.35,hueco=0,res=None,retor=1.,id=26):
    E=Esq(s);arma(E);A,B=np.float32(E.A),np.float32(E.B);ra,rb,l0=np.float32(E.ra),np.float32(E.rb),np.float32(E.l);D=(B-A)/np.linalg.norm(B-A,axis=1,keepdims=True);tr=float(ra.max());mem={}
    def esq(p):
        k=(len(p),float(p[0,0]),float(p[-1,2]),float(p[len(p)//2,1]))
        if mem.get('k')!=k: mem['k']=k;mem['v']=_ramas(np.float32(p),A,B,ra,rb,l0,np.float32(tr*.9))
        return mem['v']
    # 1: tronco, raíces y ramas fundidos entre sí
    masa=lambda p,d:esq(p)[:,0].copy()
    # 2: costillas que suben torcidas desde las raíces
    def costillas(p,d):
        R=esq(p);i=R[:,1].astype(int);u=np.float32([0,0,1])*np.ones((len(p),1),np.float32);c=A[i]+D[i]*((p-A[i])*D[i]).sum(1)[:,None];v=p-c;a=np.arctan2(v[:,2],v[:,0]+.3*v[:,1]);w=R[:,2];return d-w*(.13*np.sin(a*4+R[:,3]*2.6*retor+s)+.10*np.sin(a*7-R[:,3]*3.7*retor))*sm(.03,.10,w)
    # 3: nudos, bultos y un hueco podrido
    r=al(s+5);G_=[i for i in range(len(A)) if ra[i]>tr*.42 and E.niv[i]>=0];N_=[]
    for j in range(9):
        i=G_[r.randint(len(G_))];t=r.rand();q=A[i]+(B[i]-A[i])*t;v=r.normal(size=3);v-=D[i]*(v@D[i]);v/=np.linalg.norm(v);w=ra[i]+(rb[i]-ra[i])*t;N_.append((np.float32(q+v*w*.85),np.float32(v),w))
    def nudos(p,d):
        for j,(c,v,w) in enumerate(N_):
            if j%3==2: e=cono(p,c-v*w*.4,c+v*w*(1.1+.8*(j%2))+np.float32([0,w*.5,0]),w*.40,w*.26);e=np.maximum(e,plano(p-c,v+np.float32([0,.5,0]),w*(.75+.4*(j%2)))+.10*w*ruido(p,14/ (w*8),2,j));d=une(d,e,w*.35)
            else: d=une(d,elip(p,c,(w*.42,w*.5,w*.42)),w*.5);d=resta(d,elip(p,c+v*w*.42,(w*.2,w*.26,w*.2)),w*.15)
        if hueco: d=resta(d,elip(p,hueco[0],hueco[1])+.03*ruido(p,8,2,s),.05)
        return d
    # 4: corteza en placas
    def corteza(p,d): R=esq(p);w=np.minimum(R[:,2],.22);c=celda(p*np.float32([1,.38,1]),7,s+4);return d+w*(.22*sm(.25,.0,c[:,1]-c[:,0])-.06+.10*ruido(p,6,3,s+8))
    lo=np.minimum(A-ra[:,None],B-rb[:,None]).min(0)-.05;hi=np.maximum(A+ra[:,None],B+rb[:,None]).max(0)+.08;lo[1]=max(lo[1],-.22);m0=madera(*col,id=id,s=s,gris=.12,cl=1.35);Mu=tono('#4c5230')
    def color(P,N,ao,cx,cv):
        q=m0(P,N,np.clip(ao*1.15,0,1),cx,cv)
        if musgo: k=np.clip(sm(.1,.5,ruido(P,2.2,3,s+2)+.35*N[:,1]+.25*cv-.12*P[:,1])*musgo*1.8,0,.85);q['C']=mez(q['C'],Mu[None]*(.35+.75*ao)[:,None],k)
        return q
    def uv(P,N,ax):
        R=_ramas(np.float32(P),A,B,ra,rb,l0,np.float32(tr*.9));i=R[:,1].astype(int);d=np.abs(D[i]).copy();d[np.arange(len(P)),ax]=9;j=np.argmin(d,1);return np.stack([P[np.arange(len(P)),j]*1.15,R[:,3]],1)
    z=Pieza(nombre,Cuerpo([lo,hi],res or max(.011,tr/14),tri,[masa,costillas,nudos,corteza],color,pliegue=62,suelo=1,uv=uv,agr=5,suelto=.02),largo=.9);z.pts=[[round(float(c),3) for c in p] for p in E.pts];return z
def roble(E): E.raices(6,.95,.30,.42);e,d,l=E.curva((0,-.1,0),(.12,1,.05),1.35,.27,.20,5,.16,.05,punta=0);[E.crece(e,(np.cos(a),h,np.sin(a)),.85,.14,1,3,.75,.10,.28,l,.72) for a,h in((.3,.55),(2.3,.7),(4.3,.5),(5.4,1.3))]
def espino(E): E.raices(5,.6,.17,.25);e,d,l=E.curva((0,-.1,0),(.45,1,-.1),.8,.16,.12,5,.28,.04,punta=0);[E.crece(e,(np.cos(a),h,np.sin(a)),.58,.085,1,3,.7,.02,.36,l,.7) for a,h in((.1,.4),(1.9,.6),(3.4,.75),(5.0,.4))]
def tejo(E): E.raices(7,.8,.34,.38);e,d,l=E.curva((0,-.1,0),(.05,1,.08),.75,.33,.28,4,.12,.05,punta=0);[E.crece(e+np.array([np.cos(a)*.08,0,np.sin(a)*.08]),(np.cos(a)*.9,h,np.sin(a)*.9),.75,.15,1,2,.6,.14,.25,l,.8) for a,h in((.5,.7),(2.1,.9),(3.7,.7),(5.2,.9))];E.curva(e,(0,1,0),1.4,.17,.03,4,.15,.1,l)
def seco(E): E.raices(6,.95,.24,.36);E.crece((0,-.1,0),(.1,1,.05),1.35,.23,3,3,.72,.10,.24,merma=.66)
def seco2(E): E.raices(5,.65,.17,.28);E.crece((0,-.1,0),(-.38,1,.1),1.05,.165,2,3,.85,.04,.34,merma=.74)
def chopo(E): E.raices(5,.5,.17,.3);e,d,l=E.curva((0,-.1,0),(.02,1,0),4.2,.17,.03,9,.07,.08);[E.curva(np.array(E.A[-9+j])*1.0,(np.cos(j*2.4),1.5,np.sin(j*2.4)),.75,.05,.012,3,.12,.2) for j in range(2,8)]
def viena(E): E.raices(8,1.75,.62,.75);e,d,l=E.curva((0,-.15,0),(-.12,1,.05),1.9,.60,.44,6,.13,.03,punta=0);[E.crece(e+np.array([np.cos(a),0,np.sin(a)])*.12,(np.cos(a),h,np.sin(a)),1.75,.25*g,2,3,.78,.10,.26,l,.68) for a,h,g in((.1,.42,1.),(1.5,.8,.85),(3.0,.40,1.),(4.4,.95,.9),(5.5,.7,.8))]
PIEZAS=[arbol('t_roble',4,roble,720),arbol('t_espino',11,espino,560,('#786a5e','#342b27')),arbol('t_tejo',6,tejo,640,('#7e5f4e','#33231d'),.45),arbol('t_seco',9,seco,1100,('#9a8c7a','#453a31'),.25),arbol('t_seco2',19,seco2,620,('#a09280','#4a3f35'),.2),arbol('t_chopo',8,chopo,420,('#a89c86','#5a4f42'),.2),
 arbol('t_viena',23,viena,2600,('#8c7d6c','#382f28'),.4,hueco=((.12,1.0,.56),(.17,.30,.26)),res=.026)]
