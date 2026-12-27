# python3 esculpe.py ver familia pieza [salida.jpg] [yaw,alt] -> lámina paso a paso. python3 esculpe.py hornea [familia] -> guarda en caché. python3 esculpe.py junta -> site/data/piezas.bin
import sys,importlib,pickle,glob;from base import *
FAM=['rocas','silleria','carpinteria','arboles','tumbas','varios','mar','fauna','golems','espectros','arenas','manos','errante','armas','armeria','rostros','nube','reloj','marmol','enseres','casas','restos','forja','tejado','gigante','escalera']
def fam(f): return importlib.import_module(f).PIEZAS
def guarda(p): O=p.hornea();O[0]['pts']=getattr(p,'pts',None);[o.update(uvf=[o['uvf'](o['P'],o['N'],np.full(len(o['P']),i)) for i in range(3)] if o.get('uvf') else None) for o in O];pickle.dump((p.n,p.kit,O),open(f'{CACHE}/{p.n}.pk','wb'));return sum(len(o['F']) for o in O)
def une_piezas():
    H={};B=bytearray()
    for f in sorted(glob.glob(f'{CACHE}/*.pk')):
        n,kit,O=pickle.load(open(f,'rb'));PT=O[0].get('pts');V=[];I=[];k0=0
        for o in O:
            P,N,F=o['P'],o['N'],o['F'];
            if o.get('uv') is not None: ax=np.full(len(P),3);U=o['uv']
            else:
                # cada triángulo se proyecta por su cara dominante: se duplican los vértices que comparten caras de distinto eje
                a=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);a=np.abs(a)*np.array([1,1.0,1]);fx=np.argmax(a,1);key=F*3+fx[:,None];u,inv=np.unique(key,return_inverse=True);S=u//3;ax=u%3;F=inv.reshape(F.shape);P,N=P[S],N[S];o={k:(v[S] if isinstance(v,np.ndarray) and k in('C','id','ru','me','gl') else v) for k,v in o.items()};uf=o.get('uvf')
                U=np.stack([np.where(ax==0,P[:,2],P[:,0]),np.where(ax==1,P[:,2],P[:,1])],1)
                if uf: U=np.stack(uf)[ax,S];ax=np.full(len(P),3)
            V.append((P,N,ax,U,np.concatenate([np.sqrt(np.clip(o['C'],0,1)),np.zeros((len(P),1))],1),np.stack([o['me'],o['ru'],np.clip(o['gl'],0,2.5)/2.5,o['id']/255],1),1 if o.get('tinte') else 0));I.append(F+k0);k0+=len(P)
        P=np.concatenate([v[0] for v in V]);a=P.min(0)-1e-4;e=np.maximum((P.max(0)-a),1e-3);n_=len(P);assert n_<65536,n
        ps=np.uint16(np.round((P-a)/e*65535));nn=np.int8(np.round(np.concatenate([v[1] for v in V])*127));ax=np.int8(np.concatenate([v[2] for v in V]));uv=np.int16(np.clip(np.round(np.concatenate([v[3] for v in V])*2048),-32767,32767));co=np.uint8(np.round(np.concatenate([v[4] for v in V])*255));co[:,3]=np.concatenate([np.full(len(v[0]),v[6]) for v in V]);ma=np.uint8(np.round(np.concatenate([v[5] for v in V])*255));ix=np.uint16(np.concatenate(I)).ravel()
        while len(B)%4: B.append(0)
        X=dict(p=PT) if PT else {}
        H[n]=dict(**X,o=len(B),v=n_,i=len(ix),a=[round(float(q),4) for q in a],e=[round(float(q),4) for q in e]);B+=ps.tobytes()+uv.tobytes()+np.concatenate([nn,ax[:,None]],1).tobytes()+co.tobytes()+ma.tobytes()+ix.tobytes()
    # lo que ya está en piezas.bin y no se ha vuelto a hornear se conserva tal cual: no hace falta rehacer todas las familias
    f=f'{AQUI}/../../site/data/piezas.bin';b=open(f,'rb').read();k=int(np.frombuffer(b[:4],np.uint32)[0]);V_=json.loads(b[4:4+k]);b=b[4+k:]
    for n,q in V_.items():
        if n in H: continue
        while len(B)%4: B.append(0)
        l=q['v']*(6+4+4+4+4)+q['i']*2;H[n]={**q,'o':len(B)};B+=b[q['o']:q['o']+l]
    H=dict(sorted(H.items()));j=json.dumps(H,separators=(',',':')).encode();j+=b' '*((4-len(j)%4)%4);open(f'{AQUI}/../../site/data/piezas.bin','wb').write(np.uint32([len(j)]).tobytes()+j+bytes(B));print(len(H),'piezas',(len(B)+len(j))//1024,'KB')
if __name__=='__main__':
    c=sys.argv[1]
    if c=='ver':
        p=[q for q in fam(sys.argv[2]) if q.n in sys.argv[3].split(',')];o=sys.argv[4] if len(sys.argv)>4 else '/tmp/v.jpg';k={}
        if len(sys.argv)>5: k['ang']=tuple(float(a) for a in sys.argv[5].split(','))
        T=[]
        for q in p: t=time.time();ver(q,'/tmp/_v.jpg',**k);T.append(cv2.imread('/tmp/_v.jpg'));print(q.n,round(time.time()-t,1),'s')
        w=max(t.shape[1] for t in T);cv2.imwrite(o,np.vstack([np.pad(t,((0,0),(0,w-t.shape[1]),(0,0))) for t in T]),[1,86])
    if c=='hornea':
        for f in (sys.argv[2].split(',') if len(sys.argv)>2 else FAM):
            for p in fam(f):
                if len(sys.argv)>3 and p.n not in sys.argv[3].split(','): continue
                t=time.time();print(p.n,guarda(p),'tri',round(time.time()-t,1),'s',flush=True)
    if c in('junta','hornea'): une_piezas()
