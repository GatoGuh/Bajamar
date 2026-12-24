import json,struct,numpy as np
def qmul(a,b):
    x1,y1,z1,w1=np.moveaxis(a,-1,0);x2,y2,z2,w2=np.moveaxis(b,-1,0)
    return np.stack([w1*x2+x1*w2+y1*z2-z1*y2,w1*y2-x1*z2+y1*w2+z1*x2,w1*z2+x1*y2-y1*x2+z1*w2,w1*w2-x1*x2-y1*y2-z1*z2],-1)
def qmat(q):
    x,y,z,w=np.moveaxis(q/np.linalg.norm(q,axis=-1,keepdims=True),-1,0)
    return np.stack([np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],-1),np.stack([2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],-1),np.stack([2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],-1)],-2)
def matq(M):
    M=np.asarray(M);out=np.empty(M.shape[:-2]+(4,))
    for i in np.ndindex(M.shape[:-2]):
        m=M[i];K=np.array([[m[0,0]-m[1,1]-m[2,2],0,0,0],[m[0,1]+m[1,0],m[1,1]-m[0,0]-m[2,2],0,0],[m[0,2]+m[2,0],m[1,2]+m[2,1],m[2,2]-m[0,0]-m[1,1],0],[m[2,1]-m[1,2],m[0,2]-m[2,0],m[1,0]-m[0,1],m[0,0]+m[1,1]+m[2,2]]])/3
        w,v=np.linalg.eigh(K);out[i]=v[:,-1]
    return out
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class Glb:
    def __init__(s,f):
        b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];s.j=json.loads(b[20:20+n]);s.b=b[28+n:]
        N=s.nodes=s.j['nodes'];s.name=[x.get('name','') for x in N];s.par=[-1]*len(N)
        for i,x in enumerate(N):
            for c in x.get('children',[]): s.par[c]=i
        s.order=[];st=[i for i in range(len(N)) if s.par[i]<0]
        while st: i=st.pop();s.order.append(i);st+=N[i].get('children',[])
        s.T=np.array([x.get('translation',[0,0,0]) for x in N],float);s.R=np.array([x.get('rotation',[0,0,0,1]) for x in N],float);s.S=np.array([x.get('scale',[1,1,1]) for x in N],float)
    def acc(s,i):
        a=s.j['accessors'][i];v=s.j['bufferViews'][a['bufferView']];n=NC[a['type']];d=np.frombuffer(s.b,CT[a['componentType']],a['count']*n,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,n)
        if a.get('normalized'): d=np.maximum(d/np.iinfo(CT[a['componentType']]).max,-1)
        return d.astype(float)
    def sample(s,k=0,fps=30):
        a=s.j['animations'][k];dur=max(s.j['accessors'][x['input']]['max'][0] for x in a['samplers']);t=np.arange(0,dur+1e-4,1/fps);F=len(t);T=np.repeat(s.T[None],F,0);R=np.repeat(s.R[None],F,0);S=np.repeat(s.S[None],F,0)
        for c in a['channels']:
            sm=a['samplers'][c['sampler']];ti=s.acc(sm['input'])[:,0];v=s.acc(sm['output']);
            if sm.get('interpolation')=='CUBICSPLINE': v=v[1::3]
            n=c['target']['node'];p=c['target']['path'];i=np.clip(np.searchsorted(ti,t,'right')-1,0,max(0,len(ti)-2));u=np.zeros(F) if len(ti)<2 else np.clip((t-ti[i])/np.maximum(ti[i+1]-ti[i],1e-9),0,1);a0=v[i];a1=v[np.minimum(i+1,len(v)-1)]
            if p=='rotation': a1=np.where((a0*a1).sum(1,keepdims=True)<0,-a1,a1)
            r=a0+(a1-a0)*u[:,None]
            if p=='rotation': R[:,n]=r/np.linalg.norm(r,axis=1,keepdims=True)
            elif p=='translation': T[:,n]=r
            elif p=='scale': S[:,n]=r
        return t,s.world(T,R,S)
    def rest(s): return s.world(s.T[None],s.R[None],s.S[None])
    def world(s,T,R,S):
        F=len(T);M=np.zeros((F,len(s.nodes),4,4));L=np.zeros_like(M);L[...,:3,:3]=qmat(R)*S[...,None,:];L[...,:3,3]=T;L[...,3,3]=1
        for i in s.order: M[:,i]=L[:,i] if s.par[i]<0 else M[:,s.par[i]]@L[:,i]
        return M
