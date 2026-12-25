# Taller de escultura de piezas. Cada pieza es una lista de pasos que se aplican uno encima de otro sobre un volumen (campo de distancias):
# masa -> formas -> roturas -> desgaste, y al final color. `ver` saca una lámina con la pieza tras cada paso para revisarla antes de seguir.
import numpy as np,numba as nb,trimesh,cv2,json,os,sys,time
from skimage import measure
import fast_simplification as fs
AQUI=os.path.dirname(os.path.abspath(__file__));CACHE='/tmp/escultor';os.makedirs(CACHE,exist_ok=True)
@nb.njit(cache=True,fastmath=True)
def _h(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff;n=((n^(n>>13))*1274126177)&0xffffffff;return ((n^(n>>16))&0xffffff)/16777215.
@nb.njit(cache=True,parallel=True,fastmath=True)
def _ruido(P,s,o):
    N=P.shape[0];R=np.empty(N,np.float32)
    for q in nb.prange(N):
        a=1.;t=0.;w=0.;x,y,z=P[q,0],P[q,1],P[q,2]
        for m in range(o):
            i=int(np.floor(x));j=int(np.floor(y));k=int(np.floor(z));f=x-i;g=y-j;h=z-k;u=f*f*f*(f*(f*6-15)+10);v=g*g*g*(g*(g*6-15)+10);c=h*h*h*(h*(h*6-15)+10);S=s+m*17;r=0.
            for A in range(2):
                for B in range(2):
                    for C in range(2): r+=_h(i+A,j+B,k+C,S)*(u if A else 1-u)*(v if B else 1-v)*(c if C else 1-c)
            t+=a*(r*2-1);w+=a;a*=.5;x=x*2.03+5.1;y=y*2.03+1.7;z=z*2.03+9.2
        R[q]=t/w
    return R
def ruido(p,f=1.,o=4,s=1,e=(1,1,1)): return _ruido((np.asarray(p,np.float32)*np.float32(np.array(e)*f)),s,o)
@nb.njit(cache=True,parallel=True,fastmath=True)
def _celda(P,s):
    N=P.shape[0];R=np.empty((N,3),np.float32)
    for q in nb.prange(N):
        x,y,z=P[q,0],P[q,1],P[q,2];i=int(np.floor(x));j=int(np.floor(y));k=int(np.floor(z));a=9.;b=9.;d=0.
        for A in range(-1,2):
            for B in range(-1,2):
                for C in range(-1,2):
                    X=i+A+_h(i+A,j+B,k+C,s);Y=j+B+_h(i+A,j+B,k+C,s+1);Z=k+C+_h(i+A,j+B,k+C,s+2);e=((X-x)**2+(Y-y)**2+(Z-z)**2)**.5
                    if e<a: b=a;a=e;d=_h(i+A,j+B,k+C,s+3)
                    elif e<b: b=e
        R[q,0]=a;R[q,1]=b;R[q,2]=d
    return R
def celda(p,f=1.,s=1,e=(1,1,1)): return _celda(np.asarray(p,np.float32)*np.float32(np.array(e)*f),s)
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
L=lambda *v:np.linalg.norm(np.stack(v,-1),axis=-1)
# ---- volúmenes ----
def caja(p,c,h,r=0): q=np.abs(p-np.float32(c))-(np.float32(h)-r);return np.linalg.norm(np.maximum(q,0),axis=1)+np.minimum(q.max(1),0)-r
def elip(p,c,r): r=np.float32(r);q=(p-np.float32(c))/r;k=np.linalg.norm(q,axis=1);return (k-1)*r.min()*(.5+.5*np.clip(k,0,1.5))
def cil(p,c,r,h,eje=1): q=p-np.float32(c);o=[i for i in range(3) if i!=eje];a=L(q[:,o[0]],q[:,o[1]])-r;b=np.abs(q[:,eje])-h;return np.minimum(np.maximum(a,b),0)+L(np.maximum(a,0),np.maximum(b,0))
def cono(p,a,b,ra,rb): a,b=np.float32(a),np.float32(b);ab=b-a;t=np.clip(((p-a)@ab)/(ab@ab),0,1);return np.linalg.norm(p-a-t[:,None]*ab,axis=1)-(ra+(rb-ra)*t)
def tubo(p,P,R,k=.03):
    R=[R]*len(P) if np.isscalar(R) else R
    d=None
    for i in range(len(P)-1): e=cono(p,P[i],P[i+1],R[i],R[i+1]);d=e if d is None else une(d,e,k)
    return d
def plano(p,n,o): n=np.float32(n);n=n/np.linalg.norm(n);return p@n-o
def une(a,b,k=0):
    if k<=0: return np.minimum(a,b)
    h=np.clip(k-np.abs(a-b),0,None)/k;return np.minimum(a,b)-h*h*k*.25
def resta(a,b,k=0): return -une(-a,b,k)
def corta(a,b,k=0): return -une(-a,-b,k)
def gira(p,rx=0,ry=0,rz=0,c=(0,0,0)):
    c=np.float32(c);cx,sx,cy,sy,cz,sz=np.cos(rx),np.sin(rx),np.cos(ry),np.sin(ry),np.cos(rz),np.sin(rz);M=np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]]);return ((p-c)@np.float32(M))+c
# roturas: planos de corte que se llevan esquinas y cantos, con la cara rugosa
def rompe(p,d,cortes,s=1,rug=.02,f=9):
    r=ruido(p,f,3,s)*rug
    for n,o in cortes: d=np.maximum(d,plano(p,n,o)+r)
    return d
def al(s): return np.random.RandomState(s)
def cortes_al(s,h,n=6,q=(.72,.95)):
    r=al(s);o=[]
    for _ in range(n): v=r.normal(size=3);v/=np.linalg.norm(v);o.append((v,(np.abs(v)*np.array(h)).sum()*r.uniform(*q)))
    return o
# ---- cuerpos ----
class Cuerpo:
    """una parte de la pieza con un solo material. caja=(min,max), res en metros, tri=presupuesto, pliegue=ángulo a partir del cual el canto queda vivo"""
    def __init__(s,caja,res,tri,pasos,color,pliegue=38,lados=None,suelo=1,uv=None,agr=5,suelto=.004): s.suelto=suelto; s.caja,s.res,s.tri,s.pasos,s.color,s.pliegue,s.suelo,s.uv,s.agr=np.float32(caja),res,tri,pasos,color,pliegue,suelo,uv,agr
    def d(s,p,hasta=99):
        d=None
        for f in s.pasos[:hasta]: d=f(p,d)
        return np.float32(d)
    def malla(s,hasta=99):
        a,b=s.caja;n=np.int32(np.ceil((b-a)/s.res))+1;g=[a[i]+np.arange(n[i])*s.res for i in range(3)];X,Y=np.meshgrid(g[0],g[1],indexing='ij');V=np.empty(n,np.float32);K=max(1,int(1.5e6/(n[0]*n[1])))
        for k in range(0,n[2],K): z=g[2][k:k+K];P=np.stack([np.repeat(X[...,None],len(z),2),np.repeat(Y[...,None],len(z),2),np.broadcast_to(z,X.shape+(len(z),))],-1).reshape(-1,3).astype(np.float32);V[:,:,k:k+K]=s.d(P,hasta).reshape(n[0],n[1],-1)
        V[[0,-1]]=np.maximum(V[[0,-1]],s.res*.5);V[:,[0,-1]]=np.maximum(V[:,[0,-1]],s.res*.5);V[:,:,[0,-1]]=np.maximum(V[:,:,[0,-1]],s.res*.5)
        v,f,_,_=measure.marching_cubes(V,0,spacing=(s.res,)*3);v+=a;m=trimesh.Trimesh(v,f[:,::-1],process=False)
        if m.volume<0: m.invert()
        T=m.split(only_watertight=False) if len(f)<9e5 else [m]
        if len(T)>1: a=max(abs(t.volume) for t in T);T=[t for t in T if abs(t.volume)>a*s.suelto];m=trimesh.util.concatenate(T) if len(T)>1 else T[0]
        return m
def ligera(m,tri,agr=5):
    f=1-tri/len(m.faces)
    if f<=0: return m
    v,c=fs.simplify(np.float32(m.vertices),np.int32(m.faces),target_reduction=float(f),agg=agr)
    for a in(8,10,10):
        if len(c)<=tri*1.12: break
        v,c=fs.simplify(v,c,target_count=int(tri),agg=a,lossless=False)
    m=trimesh.Trimesh(v,c,process=True);m.update_faces(m.nondegenerate_faces());m.remove_unreferenced_vertices();return m
def parte_normales(m,ang):
    """duplica vértices en los cantos vivos: cada grupo de caras con ángulo suave comparte normal ponderada por área"""
    F=m.faces;N=m.face_normals;A=m.area_faces;inc=[[] for _ in range(len(m.vertices))]
    for i,f in enumerate(F):
        for k in range(3): inc[f[k]].append((i,k))
    ca=np.cos(np.radians(ang));V=[];NN=[];F2=np.zeros_like(F)
    for v,l in enumerate(inc):
        g=[]
        for i,k in sorted(l,key=lambda q:-A[q[0]]):
            for e in g:
                if N[i]@e[0]/(np.linalg.norm(e[0])+1e-12)>ca: e[0]+=N[i]*A[i];e[1].append((i,k));break
            else: g.append([N[i]*A[i],[(i,k)]])
        for n,l2 in g:
            for i,k in l2: F2[i,k]=len(V)
            V.append(m.vertices[v]);NN.append(n/(np.linalg.norm(n)+1e-12))
    return np.array(V),np.array(NN),F2
def oclusion(P,N,m,rayos=72,largo=1.6,suelo=1,s=3):
    from trimesh.ray.ray_pyembree import RayMeshIntersector
    M=m
    if suelo: q=trimesh.creation.box((30,.02,30));q.apply_translation((0,-.012,0));M=trimesh.util.concatenate([m,q])
    R=RayMeshIntersector(M);r=al(s);u=r.rand(rayos);t=r.rand(rayos)*6.283;D=np.stack([np.sqrt(u)*np.cos(t),np.sqrt(u)*np.sin(t),np.sqrt(1-u)],1);a=np.where(np.abs(N[:,1:2])<.9,[[0,1,0]],[[1,0,0]]);T=np.cross(a,N);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;B=np.cross(N,T);o=np.zeros(len(P))
    for d in D:
        w=T*d[0]+B*d[1]+N*d[2];O=P+N*.012;t_=np.full(len(P),1e9);l,i,_=R.intersects_location(O,w,multiple_hits=False);t_[i]=np.linalg.norm(l-O[i],axis=1);o+=np.clip(t_/largo,0,1)**.6
    return o/rayos
class Pieza:
    def __init__(s,nombre,cuerpos,largo=1.4,kit=0): s.n,s.c,s.largo,s.kit=nombre,cuerpos if isinstance(cuerpos,list) else [cuerpos],largo,kit
    def hornea(s,hasta=99,fin=1):
        H=[c.malla(hasta) for c in s.c];T=trimesh.util.concatenate(H) if len(H)>1 else H[0];O=[];sombra=ligera(T,60000,7) if len(T.faces)>90000 else T
        for c,h in zip(s.c,H):
            m=ligera(h,c.tri,c.agr) if fin else ligera(h,30000,7);V,N,F=parte_normales(m,c.pliegue if fin else 50);P=np.float32(V);e=c.res*2.2;ao=oclusion(P,N,sombra,64,s.largo,c.suelo)
            nd=np.stack([c.d(P+np.float32(u)*c.res,hasta)-c.d(P-np.float32(u)*c.res,hasta) for u in np.eye(3)],1);nd/=np.linalg.norm(nd,axis=1,keepdims=True)+1e-9
            cx=np.clip((c.d(P-np.float32(nd)*e*2,hasta)+2*e)/(2*e),0,1);cv=np.clip((2*e-c.d(P+np.float32(nd)*e*2,hasta))/(2*e),0,1)   # canto vivo / hueco
            q=c.color(P,N,ao,cx,cv);O.append(dict(P=P,N=N,F=F,uvf=c.uv,**q))
        return O
def tono(c): 
    c=c.lstrip('#');v=np.array([int(c[i:i+2],16)/255 for i in(0,2,4)]);return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
def mez(a,b,t): t=np.asarray(t)[:,None];return a*(1-t)+b*t
def sal(rgb,id,ru=.9,me=0,gl=0): n=len(rgb);f=lambda v:np.broadcast_to(np.asarray(v,float),(n,));return dict(C=np.clip(rgb,0,1),id=np.broadcast_to(np.asarray(id),(n,)),ru=f(ru),me=f(me),gl=f(gl))
# color de piedra: claro en los cantos gastados, sucio en los huecos, musgo donde mira al cielo y hay humedad
def piedra(base,osc,musgo=None,mu=.5,id=23,s=1,cl=1.35,uni=0):
    B,O_=tono(base),tono(osc);Mu=tono(musgo) if musgo else None
    def f(P,N,ao,cx,cv):
        n=ruido(P,2.1,4,s);n2=ruido(P,8,3,s+5);c=mez(B[None],O_[None],np.clip(.42-.55*n+.25*n2*.6+.35*cv,0,1));c=c*(1+(cl-1)*sm(.35,.8,cx)*(.6+.8*n2.clip(-.5,.5)))[:,None];c=c*(.28+.80*ao**1.25)[:,None]
        i=np.full(len(P),id)
        if Mu is not None:
            up=sm(.15,.75,N[:,1]);k=np.clip(sm(-.10,.34,ruido(P,1.5,4,s+9)+.35*up+.28*cv-.22+(mu-.5))*(.25+.75*up+.3*sm(.35,0,P[:,1])),0,1);c=mez(c,Mu[None]*(.62+.55*n2.clip(-.7,.7)+.2)[:,None]*(.35+.7*ao)[:,None],k*.88)
        return sal(c,i,.92-.08*sm(.4,.8,cx))
    return f
def madera(base='#5b4733',osc='#33261b',id=25,s=1,gris=.35,cl=1.3):
    B,O_,G=tono(base),tono(osc),tono('#7d766b')
    def f(P,N,ao,cx,cv): n=ruido(P,2.3,4,s);n2=ruido(P,9,3,s+3,(1,.25,1));c=mez(B[None],O_[None],np.clip(.40-.6*n+.3*n2+.45*cv,0,1));c=mez(c,G[None]*(.8+.4*n2)[:,None],gris*sm(-.2,.5,n2+.6*N[:,1]));c=c*(1+(cl-1)*sm(.4,.85,cx))[:,None];return sal(c*(.25+.82*ao**1.2)[:,None],id,.88)
    return f
def hierro(base='#4a4442',ox='#5a3420',s=1):
    B,O_=tono(base),tono(ox)
    def f(P,N,ao,cx,cv): n=ruido(P,5,4,s);k=sm(-.05,.45,n+.5*cv-.35*cx);c=mez(B[None]*(1+.5*sm(.4,.9,cx))[:,None],O_[None],k);return sal(c*(.3+.75*ao)[:,None],31,.5+.35*k,.78*(1-.7*k))
    return f
# ---- vista previa ----
TX={}
def _tex(k):
    if k not in TX: im=cv2.imread(f'{AQUI}/../../site/data/m{k}.webp',0).astype(np.float32)/255;n=im.shape[0]//2;TX[k]=(im[:n,:n]*2-1,im[:n,n:]*2-1,im[n:,:n])
    return TX[k]
TAM={13:.34,23:1.3,24:2.4,25:.9,26:1.0,28:2.0,29:2.4,30:1.0,31:.7,32:.6,15:2.9,16:2.9}
def uvde(P,N,k=None):
    a=np.abs(N);ax=np.where((a[:,1]>a[:,0])&(a[:,1]>a[:,2]),1,np.where(a[:,0]>a[:,2],0,2));u=np.where(ax==0,P[:,2],P[:,0]);v=np.where(ax==1,P[:,2],P[:,1]);return u,v,ax
PAL=('#8b8072','#5d5348','#6c6a36')
def tinta(o):
    if not o.get('tinte'): return o['C']
    A,B,C=[tono(c) for c in PAL];c=mez(mez(A[None],B[None],o['C'][:,0]),C[None]*1.0,o['C'][:,1]);return c*(o['C'][:,2:3]*1.25)
def pinta(O,ang=(.5,.62),W=460,alto=None,cen=None,zoom=1.):
    P=np.concatenate([o['P'] for o in O]);ofs=np.cumsum([0]+[len(o['P']) for o in O]);F=np.concatenate([o['F']+k for o,k in zip(O,ofs)]);N=np.concatenate([o['N'] for o in O]);C=np.concatenate([tinta(o) for o in O]);I=np.concatenate([o['id'] for o in O]);G_=np.concatenate([o['gl'] for o in O])
    from trimesh.ray.ray_pyembree import RayMeshIntersector
    m=trimesh.Trimesh(P,F,process=False);a,b=P.min(0),P.max(0);c=(a+b)/2 if cen is None else np.array(cen);r=np.linalg.norm(b-a)/2/zoom if alto is None else alto;y,e=ang;d=np.array([np.sin(y)*np.cos(e),np.sin(e),np.cos(y)*np.cos(e)]);ri=np.array([np.cos(y),0,-np.sin(y)]);up=np.cross(d,ri);g=np.linspace(-r,r,W);X,Y=np.meshgrid(g,g[::-1]);Q=c+d*20+X.reshape(-1,1)*ri+Y.reshape(-1,1)*up;R=RayMeshIntersector(m);l,i,t=R.intersects_location(Q,np.broadcast_to(-d,Q.shape),multiple_hits=False);im=np.full((W*W,3),.045)
    # suelo
    ts=Q[:,1]/d[1];S=Q-d*ts[:,None];sol=np.array([-.62,.62,.35]);sol/=np.linalg.norm(sol);oc=R.intersects_any(S+sol*.01,np.broadcast_to(sol,S.shape));im[:]=np.where(oc[:,None],.035,.12)*np.array([1,.93,.82])
    if len(l):
        w=trimesh.triangles.points_to_barycentric(m.triangles[t],l);n=(N[F[t]]*w[...,None]).sum(1);n/=np.linalg.norm(n,axis=1,keepdims=True);co=(C[F[t]]*w[...,None]).sum(1);gl=(G_[F[t]]*w).sum(1);u,v,ax=uvde(l,m.face_normals[t]);al_=np.zeros(len(l));nx=np.zeros(len(l));ny=nx.copy();ID=I[F[t][:,0]]
        for k in np.unique(ID):
            q=ID==k;T=_tex(int(k));z=T[0].shape[0];U=np.int32((u[q]/TAM.get(int(k),1)%1)*z)%z;Vv=np.int32((v[q]/TAM.get(int(k),1)%1)*z)%z;nx[q]=T[0][Vv,U];ny[q]=T[1][Vv,U];al_[q]=T[2][Vv,U]
        A=np.where(ax[:,None]==0,[[0,0,1.]],[[1.,0,0]]);B=np.where(ax[:,None]==1,[[0,0,1.]],[[0,1.,0]]);n=n+(A*nx[:,None]+B*ny[:,None])*1.1;n/=np.linalg.norm(n,axis=1,keepdims=True);so=~R.intersects_any(l+m.face_normals[t]*.01,np.broadcast_to(sol,l.shape));lam=np.clip(n@sol,0,1)*so
        im[i]=co*(al_**2*1.75)[:,None]*(lam[:,None]*np.array([3.6,3.1,2.5])+np.array([.55,.65,.85])*(.6+.5*n[:,1:2])+.35*np.clip(n@np.array([.7,.2,.6]),0,1)[:,None]*np.array([.5,.6,.9]))+co*gl[:,None]*2.2
    im=np.clip((im*(2.51*im+.03))/(im*(2.43*im+.59)+.14),0,1)**(1/2.2);return np.uint8(im.reshape(W,W,3)[...,::-1]*255)
def ver(pz,f,pasos=None,W=430,**k):
    """lámina: una columna por paso y, al final, la versión simplificada que irá al juego (delante y detrás)"""
    n=max(len(c.pasos) for c in pz.c);T=[]
    for j in (pasos or range(1,n+1)): t=pinta(pz.hornea(j,0),W=W,**k);cv2.putText(t,f'paso {j}',(8,18),0,.5,(255,255,255),1);T.append(t)
    O=pz.hornea();t=pinta(O,W=W,**k);cv2.putText(t,f"{pz.n}: {sum(len(o['F']) for o in O)} tri",(8,18),0,.5,(120,230,255),1);T.append(t);k2=dict(k);k2['ang']=(k.get('ang',(.5,.62))[0]+2.6,.9);T.append(pinta(O,W=W,**k2));cv2.imwrite(f,np.hstack(T),[1,88]);return O
