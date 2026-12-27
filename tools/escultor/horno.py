# Horno de detalle: la malla que va al juego es ligera y el relieve fino, el color y la sombra de la escultura se guardan en una textura propia (capas 35 en adelante del atlas).
# python3 horno.py familia [prueba.jpg] -> site/data/mNN.webp y sus piezas en la caché; luego `esculpe.py junta`
import sys,importlib,pickle;from base import *
import xatlas
S=512
# familia -> (primera capa, texeles por metro). Cada familia puede ocupar varias capas seguidas: apunta aquí las que gasta y sube CAPAS en mat.js
HORNO={'marmol':(35,3,96),'obra':(38,5,120),'enseres':(43,3,120),'casas':(46,4,120),'restos':(50,5,115),'forja':(55,4,120),'tejado':(59,5,120),'gigante':(64,2,110),'escalera':(66,4,125)}
TEX={}
def grano(k,P,G):
    """la textura repetida que llevaba el material, para no perder su grano: (tono, rugosidad, normal inclinada)"""
    if k not in TEX: im=cv2.imread(f'{AQUI}/../../site/data/m{k}.webp',0).astype(np.float32)/255;n=im.shape[0]//2;im=cv2.GaussianBlur(im[:n,:n],(0,0),1),cv2.GaussianBlur(im[:n,n:],(0,0),1),cv2.GaussianBlur(im[n:,:n],(0,0),1),cv2.GaussianBlur(im[n:,n:],(0,0),1);TEX[k]=im
    T=TEX[k];n=T[0].shape[0];u,v,ax=uvde(P,G);t=TAM.get(k,1);U=np.int32((u/t%1)*n)%n;V=np.int32((v/t%1)*n)%n;nx=(T[0][V,U]*2-1)*1.25;ny=(T[1][V,U]*2-1)*1.25;A=np.where(ax[:,None]==0,[[0,0,1.]],[[1.,0,0]]);B=np.where(ax[:,None]==1,[[0,0,1.]],[[0,1.,0]]);g=G+(A*nx[:,None]+B*ny[:,None])*.55;b=T[2][V,U]**2;return b.mean()+(b-(T[2]**2).mean())*(.42 if k in(23,24,29) else .8)+((T[2]**2).mean()-b.mean()),(T[3][V,U]-.5)*.7,g/np.linalg.norm(g,axis=1,keepdims=True)
def marcha(c,P,N,h):
    """busca la superficie esculpida a lo largo de la normal de la malla ligera"""
    p=P+N*h;t=np.zeros(len(P));vivo=np.ones(len(P),bool)
    for _ in range(46):
        i=np.where(vivo)[0]
        if not len(i): break
        d=c.d(np.float32(p[i]));t[i]+=d*.75;p[i]-=N[i]*(d*.75)[:,None];vivo[i]=(np.abs(d)>.0006)&(t[i]<h*2.4)
    d=c.d(np.float32(p));mal=np.abs(d)>.004
    if mal.any():   # no la encuentra: al punto más cercano
        q=P[mal].copy()
        for _ in range(8): g=grad(c,q,.004);q-=g*c.d(np.float32(q))[:,None]*.8
        p[mal]=q
    return p
def grad(c,p,e): g=np.stack([c.d(np.float32(p+u*e))-c.d(np.float32(p-u*e)) for u in np.eye(3)],1);return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
def sin_base(m):
    # la cara apoyada en el suelo no se ve nunca
    k=(m.face_normals[:,1]<-.9)&(m.vertices[m.faces][:,:,1].max(1)<.03);m.update_faces(~k);m.remove_unreferenced_vertices();return m
def cuece(fam):
    capa,nc,tpm=HORNO[fam];M=[];A=xatlas.Atlas()
    for p in importlib.import_module(fam).PIEZAS:
        t=time.time();alta=[c.malla() for c in p.c];T=trimesh.util.concatenate(alta) if len(alta)>1 else alta[0];T=ligera(T,90000,7) if len(T.faces)>120000 else T
        for c,h in zip(p.c,alta):
            b=getattr(c,'bajo',None);full=c.pasos
            if b is not None: c.pasos=[full[i] for i in b];h=c.malla();c.pasos=full
            h.vertices+=al(7).normal(size=h.vertices.shape)*c.res*.05;m=ligera(h,c.tri,c.agr);m=ligera(m,c.tri,3);m=sin_base(m) if c.suelo else m;m=c.quita(m) if getattr(c,'quita',None) else m;V,N,F=parte_normales(m,c.pliegue);M.append(dict(p=p,c=c,V=V,N=N,F=F,T=T))
        print(p.n,sum(len(q['F']) for q in M if q['p'] is p),'tri',round(time.time()-t,1),'s',flush=True)
    # la mayor densidad que quepa en las capas reservadas
    co=xatlas.ChartOptions();co.max_cost=4.;co.normal_deviation_weight=1.4;co.normal_seam_weight=1.;co.straightness_weight=4.;co.max_iterations=3
    while 1:
        A=xatlas.Atlas()
        for q in M: A.add_mesh(np.float32(q['V']*getattr(q['c'],'px',1.)),np.uint32(q['F']),np.float32(q['N']))
        po=xatlas.PackOptions();po.resolution=S;po.padding=2;po.texels_per_unit=tpm;po.bilinear=True;po.rotate_charts=True;po.bruteForce=True;A.generate(co,po)
        if A.atlas_count<=nc: break
        tpm*=.95
    print('capas',A.atlas_count,'texeles por metro',round(tpm),'islas',A.chart_count,flush=True)
    I=np.zeros((nc,S,S,4),np.float32);I[...,:2]=.5;I[...,2]=.7;I[...,3]=.5;H=np.zeros((nc,S,S),bool);R={}
    for j,q in enumerate(M):
        vm,ix,uv=A[j];va=np.asarray(A.get_mesh_vertex_assignment(j)[0]).astype(int);t=time.time();V,N=q['V'][vm],q['N'][vm];F=ix.astype(int);UV=uv.astype(float);UV=UV if UV.max()>1.5 else UV*[A.width,A.height];ly=va[F[:,0]]
        # texel -> triángulo y peso, con un margen para que el filtrado no traiga el vecino
        tx=[]
        for f,(a,b,c_) in enumerate(F):
            A_=UV[[a,b,c_]];lo=np.floor(A_.min(0)-1.5).astype(int).clip(0,S-1);hi=np.ceil(A_.max(0)+1.5).astype(int).clip(0,S-1);X,Y=np.meshgrid(np.arange(lo[0],hi[0]+1),np.arange(lo[1],hi[1]+1));P2=np.stack([X.ravel()+.5,Y.ravel()+.5],1);e0,e1=A_[1]-A_[0],A_[2]-A_[0];D=e0[0]*e1[1]-e0[1]*e1[0]
            if abs(D)<1e-9: continue
            w=P2-A_[0];u=(w[:,0]*e1[1]-w[:,1]*e1[0])/D;v=(e0[0]*w[:,1]-e0[1]*w[:,0])/D;B=np.stack([1-u-v,u,v],1);al_=abs(D)/np.array([np.linalg.norm(A_[2]-A_[1]),np.linalg.norm(e1),np.linalg.norm(e0)]);dist=(B*al_).min(1);k=dist>-1.3
            if k.any(): tx.append(np.column_stack([np.full(k.sum(),f),X.ravel()[k],Y.ravel()[k],dist[k],np.maximum(B[k],0)/np.maximum(B[k],0).sum(1,keepdims=True)]))
        tx=np.concatenate(tx);tx=tx[np.argsort(tx[:,3])];key=tx[:,0]*0+ly[tx[:,0].astype(int)]*S*S+tx[:,2]*S+tx[:,1];_,last=np.unique(key[::-1],return_index=True);tx=tx[::-1][last]
        f=tx[:,0].astype(int);W=tx[:,4:7];x,y=tx[:,1].astype(int),tx[:,2].astype(int);L_=ly[f];P=(V[F[f]]*W[...,None]).sum(1);n=(N[F[f]]*W[...,None]).sum(1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;fn=np.cross(V[F[f,1]]-V[F[f,0]],V[F[f,2]]-V[F[f,0]]);fn/=np.linalg.norm(fn,axis=1,keepdims=True)+1e-12
        c=q['c'];Q=marcha(c,P,fn,getattr(c,'hondo',.05));G=grad(c,Q,c.res*.35);ao=oclusion(Q,G,q['T'],56,q['p'].largo,c.suelo);e=c.res*2.2;cx=np.clip((c.d(np.float32(Q-G*e*2))+2*e)/(2*e),0,1);cv=np.clip((2*e-c.d(np.float32(Q+G*e*2)))/(2*e),0,1)
        z=c.color(np.float32(Q),G,ao,cx,cv);C=np.nan_to_num(z['C']);assert np.isfinite(z['C']).all() or print('OJO: color sin valor en',q['p'].n);ti=bool(z.get('tinte'));lu=C[:,2] if ti else C@np.array([.3,.59,.11]);kk=int(np.bincount(np.int32(np.broadcast_to(z['id'],(len(P),)))).argmax());gb,gr,G=grano(kk,Q,G);lu=lu*gb;top=max(np.percentile(lu,99.7),1e-4)
        ne=N;zv=c.color(np.float32(V),ne,np.full(len(V),.8),np.full(len(V),.35),np.full(len(V),.1));cv_=np.nan_to_num(zv['C']);cr=np.column_stack([cv_[:,:2],np.full(len(V),top)]) if ti else cv_/np.maximum(cv_@np.array([.3,.59,.11]),1e-4)[:,None]*top
        if fam=='marmol': cr=np.tile(C.sum(0)/max((C@np.array([.3,.59,.11])).sum(),1e-6)*top,(len(V),1))   # tono medio: con el de cada vértice, el negro teñía de lila las franjas blancas
        # base tangente por derivadas, igual que en el sombreador: T hacia +u y B hacia +v
        a,b,d=[V[F[f,i]] for i in range(3)];ua,ub,ud=[UV[F[f,i]] for i in range(3)];s1,s2=ub-ua,ud-ua;D=s1[:,0]*s2[:,1]-s1[:,1]*s2[:,0];D=np.where(np.abs(D)<1e-9,1e-9,D)[:,None];Tt=((b-a)*s2[:,1:]-(d-a)*s1[:,1:])/D;Bb=((d-a)*s1[:,:1]-(b-a)*s2[:,:1])/D
        for O in(Tt,Bb): O-=n*(O*n).sum(1,keepdims=True);O/=np.linalg.norm(O,axis=1,keepdims=True)+1e-9
        gz=np.maximum((G*n).sum(1),.12);gx,gy=(G*Tt).sum(1)/gz,(G*Bb).sum(1)/gz;s=1/np.sqrt(1+.6*(gx**2+gy**2));nx,ny=gx*s/1.25,gy*s/1.25;l=np.maximum(np.hypot(nx,ny),1);I[L_,y,x,0]=.5+.5*nx/l;I[L_,y,x,1]=.5+.5*ny/l;I[L_,y,x,2]=np.sqrt(np.clip(lu/top,0,1));I[L_,y,x,3]=np.clip(.5+(z['ru']-z['ru'].mean())/.75+gr,0,1);H[L_,y,x]=1
        R.setdefault(q['p'].n,(q['p'],[]))[1].append(dict(P=V,N=N,F=F,uv=UV/S,C=cr,me=np.nan_to_num(zv['me']),ru=np.nan_to_num(zv['ru']),gl=np.nan_to_num(zv['gl']),**(dict(tinte=1) if ti else {}),id=np.float64(capa)+va))
        print(q['p'].n,len(tx),'texeles',round(time.time()-t,1),'s',flush=True)
    for n,(p,O) in R.items(): O[0]['pts']=None;pickle.dump((n,p.kit,O),open(f'{CACHE}/{n}.pk','wb'))
    for k in range(nc):
        im=I[k];h=np.uint8(~H[k]);_,lab=cv2.distanceTransformWithLabels(h,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);yy,xx=np.where(H[k]);tab=np.zeros((lab.max()+1,4),np.float32);tab[lab[yy,xx]]=im[yy,xx];im=np.where(H[k][...,None],im,tab[lab]);b=np.uint8(np.clip(im*255+.5,0,255));o=np.vstack([np.hstack([b[...,0],b[...,1]]),np.hstack([b[...,2],b[...,3]])]);cv2.imwrite(f'{AQUI}/../../site/data/m{capa+k}.webp',cv2.cvtColor(o,cv2.COLOR_GRAY2BGR),[cv2.IMWRITE_WEBP_QUALITY,90]);print('capa',capa+k,'ocupada al',round(H[k].mean()*100),'%',os.path.getsize(f'{AQUI}/../../site/data/m{capa+k}.webp')//1024,'KB')
if __name__=='__main__':
    for f in sys.argv[1].split(','): cuece(f)
