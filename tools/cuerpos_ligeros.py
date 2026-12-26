# Versión aligerada de los cuerpos anatómicos para enemigos que salen en grupo: solo una lista nueva de triángulos sobre los mismos vértices.
# python3 tools/cuerpos_ligeros.py  (necesita fast-simplification y scipy) -> site/data/ligeros.bin
import json,struct,numpy as np,fast_simplification as fs
from scipy.spatial import cKDTree
D='/home/claude/bajamar/site/data/';b=open(D+'bodies.bin','rb').read();n=struct.unpack('<I',b[:4])[0];m=json.loads(b[4:4+n]);o0=4+-(-n//4)*4;TY={'int16':np.int16,'int8':np.int8,'uint16':np.uint16,'uint8':np.uint8}
g=lambda e:np.frombuffer(b,TY[e[2]],e[1],o0+e[0])
H={};out=b''
for c,k in m['chars'].items():
  H[c]={}
  for q,META in (('body',2900),('suit',1300)):
    P=g(k[q]['p']).reshape(-1,3)/8000.;N=g(k[q]['n']).reshape(-1,3)/127.;I=g(k[q]['i']).reshape(-1,3)
    U,inv=np.unique(np.round(P,5),axis=0,return_inverse=True);F=inv.reshape(-1)[I];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    v,f=fs.simplify(U.astype(np.float32)*10,F.astype(np.int32),target_count=META,agg=9);v=v/10
    # cada vértice nuevo pasa a ser el original más cercano que mire hacia el mismo lado
    fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);vn=np.zeros_like(v)
    for j in range(3): np.add.at(vn,f[:,j],fn)
    vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;d,ix=cKDTree(P).query(v,k=12);co=d-.02*np.einsum('ijk,ik->ij',N[ix],vn);R=ix[np.arange(len(v)),co.argmin(1)];T=R[f];T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])].astype(np.uint16)
    H[c][q]=[len(out),T.size];out+=T.tobytes();print(c,q,len(I),'->',len(T))
h=json.dumps(H,separators=(',',':')).encode();h+=b' '*(-(4+len(h))%4);open(D+'ligeros.bin','wb').write(struct.pack('<I',len(h))+h+out);print(len(out)//1024,'KB')
