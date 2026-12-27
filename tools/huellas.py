# Qué ocupa de verdad cada decorado a la altura del cuerpo. Escribe site/src/huellas.js: python3 huellas.py [lámina.jpg pieza,pieza]
# Corta la malla entre 0,35 y 1,4 m, rellena la planta y la resume en pocas cajas giradas [x, z, medio ancho, medio fondo, giro, alto, redondeo]
import sys,base64,json;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,cv2,numpy as np
P=20.;Y0,Y1=.35,1.4   # píxeles por metro y franja
# nada de esto frena: hierba, flores, matas bajas, telas y restos sueltos
BLANDO=('fx_','ha_','grass','flowers','pasto','trigo','rastrojo','brezo','aulaga','mata','hibis','weed','palm2','s_','isla','colgante','portal','bones','ember','star','glyph','cuervo','q_cubierta','polyp','fan','sombra')
FINO=('farola',)   # postes de menos de 10 cm que sí frenan
def corta(T,y,s):
    out=[]
    for t in T:
        r=[]
        for i in range(len(t)):
            a,b=t[i-1],t[i];da,db=(a[1]-y)*s,(b[1]-y)*s
            if (da>=0)!=(db>=0): r.append(a+(b-a)*(da/(da-db)))
            if db>=0: r.append(b)
        if len(r)>2: out.append(np.array(r))
    return out
def planta(V,I,fino=0):
    T=V[I];lo,hi=T[:,:,1].min(1),T[:,:,1].max(1);T=T[(hi>Y0)&(lo<Y1)]
    if not len(T): return None
    mn=V[:,[0,2]].min(0)-.3;W=((V[:,[0,2]].max(0)+.3-mn)*P).astype(int)+2
    if max(W)>1500: return None
    M=np.zeros((W[1],W[0]),np.uint8);d=(T[:,:,1].min(1)<Y0)|(T[:,:,1].max(1)>Y1);L=list(T[~d])+corta(corta(list(T[d]),Y0,1),Y1,-1)
    for t in L: q=np.round((t[:,[0,2]]-mn)*P*16).astype(np.int32);cv2.fillConvexPoly(M,q,255,cv2.LINE_8,4);cv2.polylines(M,[q],True,255,1,cv2.LINE_8,4)
    M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));C,_=cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);F=np.zeros_like(M);cv2.drawContours(F,C,-1,255,-1)
    return (F,mn) if fino else (cv2.morphologyEx(F,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),mn)   # lo de menos de 10 cm (cuerdas, varas) no frena
def cajas(p,n=0):
    r=cv2.minAreaRect(p.astype(np.float32));(c,(w,h),a)=r;w+=1;h+=1;ar=w*h
    if n>=3 or len(p)/ar>.74 or max(w,h)<.8*P: return [(c,(w,h),a,len(p))],ar
    u=np.array([np.cos(np.radians(a)),np.sin(np.radians(a))]);best=None
    for ax,l in((u,w),(np.array([-u[1],u[0]]),h)):
        t=(p-np.array(c))@ax/l
        for f in(-.25,-.12,0,.12,.25):
            A,B=p[t<f],p[t>=f]
            if len(A)<12 or len(B)<12: continue
            s=sum(np.prod(np.array(cv2.minAreaRect(q.astype(np.float32))[1])+1) for q in(A,B))
            if best is None or s<best[0]: best=(s,A,B)
    if best is None or best[0]>.86*ar: return [(c,(w,h),a,len(p))],ar
    x,ax_=cajas(best[1],n+1);y,ay=cajas(best[2],n+1);return x+y,ax_+ay
def js(pg):
    pg.wait_for_function('window.done',timeout=90000);R={};D={}
    for k in pg.evaluate('claves'):
        if k.startswith(BLANDO) or k=='red': continue
        f,i=pg.evaluate('saca',k) if 0 else pg.evaluate('k=>saca(k)',k);V=np.frombuffer(base64.b64decode(f),np.float32).reshape(-1,3);I=np.frombuffer(base64.b64decode(i),np.uint32).reshape(-1,3) if i else np.arange(len(V)).reshape(-1,3)
        m=planta(V,I,k in FINO)
        if m is None: continue
        M,mn=m;n,L=cv2.connectedComponents(M);B=[]
        for j in range(1,n):
            z,x=np.nonzero(L==j)
            if len(x)<(.004 if k in FINO else .02)*P*P: continue
            p=np.stack([x,z],1);H=0
            for c,(w,h),a,A in cajas(p)[0]:
                c_=np.array(c)/P+mn;u=np.array([np.cos(np.radians(a)),np.sin(np.radians(a))]);q=V[:,[0,2]]-c_;e=(np.abs(q@u)<w/2/P)&(np.abs(q@np.array([-u[1],u[0]]))<h/2/P);y=float(V[e,1].max()) if e.any() else 1
                B.append([round(float(c_[0]),2),round(float(c_[1]),2),round(w/2/P,2),round(h/2/P,2),round(float(np.radians(a)),2),round(y,1),round(min(w/2,h/2,np.sqrt(max(0,w*h-A)/.858))/P,2)])
        if B: R[k]=B;D[k]=(M,mn)
    open('/home/claude/bajamar/site/src/huellas.js','w').write('// Generado por tools/huellas.py: lo que ocupa cada decorado a la altura del cuerpo, en cajas [x, z, medio ancho, medio fondo, giro, alto, redondeo]\nexport const HUELLA = {\n'+''.join(f"  {json.dumps(k)}: {json.dumps(v,separators=(',',':'))},\n" for k,v in R.items())+'};\n')
    print(len(R),'piezas',sum(map(len,R.values())),'cajas')
    if len(sys.argv)>2:
        O=[]
        for k in sys.argv[2].split(','):
            c=np.zeros((300,300,3),np.uint8)
            if k in R:
                M,mn=D[k];s=280/max(M.shape);m=cv2.resize(M,None,fx=s,fy=s,interpolation=0);c[:m.shape[0],:m.shape[1]]=m[...,None]//3
                for x,z,w,h,a,y,_ in R[k]: cv2.polylines(c,[np.int32(cv2.boxPoints((((x-mn[0])*P*s,(z-mn[1])*P*s),(2*w*P*s,2*h*P*s),np.degrees(a))))],True,(60,200,255),1)
            cv2.putText(c,k+(f' {max(b[5] for b in R[k])}m' if k in R else ' -'),(4,294),0,.45,(255,255,255),1);O.append(c)
        while len(O)%8:O.append(O[0]*0)
        cv2.imwrite(sys.argv[1],np.vstack([np.hstack(O[i:i+8]) for i in range(0,len(O),8)]))
shot.run('tools/huellas.html',None,300,200,js,300)
