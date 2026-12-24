# Convierte la malla CC0 de MakeHuman en los tres cuerpos del juego: morfos, dedos cerrados, pesos reducidos y mapas de radio por hueso.
import numpy as np, json, struct, sys
D='/home/claude/dl/mh/'
V=[];F=[];grp='';G={}
for l in open(D+'base.obj'):
    if l[0:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
    elif l[0]=='g':grp=l.split()[1]
    elif l[0]=='f':
        q=[int(a.split('/')[0])-1 for a in l.split()[1:]];G.setdefault(grp,[]).append(q)
V0=np.array(V)
def target(n):
    d=np.zeros_like(V0)
    for l in open(D+n+'.target'):
        if l[0]=='#' or not l.strip():continue
        a=l.split();d[int(a[0])]=[float(x) for x in a[1:4]]
    return d
sk=json.load(open(D+'default.mhskel'));W=json.load(open(D+'default_weights.mhw'))['weights']
def mapb(b):
    s='L' if b.endswith('.L') else 'R' if b.endswith('.R') else ''
    if b.startswith(('root','pelvis','spine05','spine04')):return [('hips',1)]
    if b.startswith('spine03'):return [('hips',.35),('chest',.65)]
    if b.startswith(('spine','breast','clavicle')):return [('chest',1)]
    if b.startswith('shoulder'):return [('chest',.6),('arm'+s,.4)]
    if b.startswith('neck01'):return [('chest',.6),('head',.4)]
    if b.startswith('upperarm'):return [('arm'+s,1)]
    if b.startswith('lowerarm'):return [('fore'+s,1)]
    if b.startswith('wrist'):return [('fore'+s,.45),('hand'+s,.55)]
    if b.startswith(('metacarpal','finger')):return [('hand'+s,1)]
    if b.startswith('upperleg'):return [('thigh'+s,1)]
    if b.startswith('lowerleg'):return [('shin'+s,1)]
    if b.startswith(('foot','toe')):return [('foot'+s,1)]
    return [('head',1)]
BN=['hips','chest','head','armL','armR','foreL','foreR','thighL','thighR','shinL','shinR','footL','footR','handL','handR'];BI={b:i for i,b in enumerate(BN)}
WM=np.zeros((len(V0),len(BN)))
for b,l in W.items():
    for t,k in mapb(b):
        for i,w in l:WM[i,BI[t]]+=w*k
WM/=np.maximum(WM.sum(1,keepdims=True),1e-9)
def fan(fs):
    o=[]
    for q in fs:
        for i in range(1,len(q)-1):o.append([q[0],q[i],q[i+1]])
    return np.array(o)
TB,TT=fan(G['body']),fan(G['helper-tights']);TE=np.concatenate([fan(G['helper-l-eye']),fan(G['helper-r-eye'])]);TS=fan(G['helper-skirt'])
def norms(P,T):
    n=np.zeros_like(P);a=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3):np.add.at(n,T[:,k],a)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
def rot(ax,a):
    ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def J(P,n):return P[sk['joints'][n]].mean(0)
def curl(P):
    P=P.copy()
    for s in 'LR':
        wr=J(P,'wrist.%s____head'%s);m2=J(P,'finger2-1.%s____head'%s);m5=J(P,'finger5-1.%s____head'%s);fw=(m2+m5)/2-wr;ac=m5-m2;pn=np.cross(fw,ac);pn/=np.linalg.norm(pn)
        # la palma mira hacia dentro/abajo
        th=J(P,'finger1-3.%s____tail'%s);
        if np.dot(pn,np.array([0,-1,0]))<0:pn=-pn
        for f in range(1,6):
            base=P.copy();A=np.eye(4);jt=[J(base,'finger%d-%d.%s____head'%(f,k,s)) for k in(1,2,3)]+[J(base,'finger%d-3.%s____tail'%(f,s))]
            out=P.copy();acc=np.zeros(len(P))
            for k in range(3):
                d=jt[k+1]-jt[k];ax=np.cross(d,pn);ang=[1.0,1.35,.95][k] if f>1 else [.35,.55,.55][k]
                if f==1:ax=np.cross(d,pn+.9*ac/np.linalg.norm(ac))
                R=rot(ax,ang);M=np.eye(4);M[:3,:3]=R;M[:3,3]=jt[k]-R@jt[k];A=A@M
                for i,w in W['finger%d-%d.%s'%(f,k+1,s)]:
                    out[i]+=w*((A[:3,:3]@base[i]+A[:3,3])-base[i])
            P=out
    return P
def raymap(P,T,org,ax,xa,za,h0,h1,na=72,nh=56):
    # radio exterior en coordenadas cilíndricas (ángulo desde xa hacia za)
    A,B,C=P[T[:,0]],P[T[:,1]],P[T[:,2]];out=np.zeros((nh+1,na))
    e1,e2=B-A,C-A
    for j in range(nh+1):
        o=org+ax*(h0+(h1-h0)*j/nh);s=o-A
        for i in range(na):
            a=2*np.pi*i/na;d=np.cos(a)*xa+np.sin(a)*za;h=np.cross(d,e2);det=(e1*h).sum(1);f=1/np.where(abs(det)<1e-12,1e9,det);u=f*(s*h).sum(1);q=np.cross(s,e1);v=f*(q@d);t=f*(e2*q).sum(1);ok=(u>=-1e-4)&(v>=-1e-4)&(u+v<=1.0002)&(t>0);out[j,i]=t[ok].max() if ok.any() else 0
    # rellena huecos
    for j in range(nh+1):
        r=out[j];z=r==0
        if z.all():continue
        if z.any():
            ix=np.arange(na);g=ix[~z];r[z]=np.interp(ix[z],np.concatenate([g-na,g,g+na]),np.tile(r[g],3))
    gj=[j for j in range(nh+1) if out[j].any()]
    for j in range(nh+1):
        if not out[j].any():out[j]=out[min(gj,key=lambda k:abs(k-j))]
    return out
CH={'rompe':[('universal-male-young-maxmuscle-averageweight',.85),('caucasian-male-young',.45),('african-male-young',.35),('caucasian-male-old',.25),('male-young-maxmuscle-averageweight-idealproportions',1)],'arpon':[('universal-female-young-maxmuscle-averageweight',.55),('caucasian-female-young',1),('female-young-averagemuscle-averageweight-idealproportions',.8)],'farera':[('universal-female-young-maxmuscle-averageweight',.12),('caucasian-female-young',1.05),('female-young-averagemuscle-averageweight-idealproportions',1)]}
SC={'rompe':1.96,'arpon':1.8,'farera':1.78}
meta={'bones':BN,'chars':{}};blob=b''
def put(a,t):
    global blob
    while len(blob)%4:blob+=b'\0'
    o=len(blob);a=np.asarray(a,dtype=t);blob+=a.tobytes();return [o,int(a.size),t]
def sub(T):
    u=np.unique(T);m=-np.ones(len(V0),int);m[u]=np.arange(len(u));return u,m[T]
for c,L in CH.items():
    P=V0.copy()
    for n,k in L:P=P+target(n)*k
    P=curl(P);y0=P[np.unique(TB)][:,1].min();h=P[np.unique(TB)][:,1].max()-y0;P=(P-[0,y0,0])*(SC[c]/h)
    j=lambda n:J(P,n);jt={'hips':j('spine05____head'),'chest':j('spine03____head'),'head':j('neck02____head')}
    for s in 'LR':
        jt['arm'+s]=j('upperarm01.%s____head'%s);jt['fore'+s]=j('lowerarm01.%s____head'%s);jt['wr'+s]=j('wrist.%s____head'%s);jt['thigh'+s]=j('upperleg01.%s____head'%s);jt['shin'+s]=j('lowerleg01.%s____head'%s);jt['foot'+s]=j('foot.%s____head'%s);jt['toe'+s]=j('toe2-1.%s____tail'%s);jt['palm'+s]=(j('finger2-1.%s____head'%s)+j('finger5-1.%s____head'%s))/2
    for s in 'LR':
        # centro del puño cerrado y eje del agarre (meñique -> índice)
        q=lambda bs:np.concatenate([[i for i,w in W[b%s] if w>.5] for b in bs])
        mid=P[q(['finger%d-2.%%s'%f for f in(2,3,4,5)])].mean(0);pal=P[q(['metacarpal%d.%%s'%f for f in(1,2,3,4)]+['finger%d-1.%%s'%f for f in(2,3,4,5)])].mean(0);tip=P[q(['finger%d-3.%%s'%f for f in(2,3,4,5)])].mean(0)
        jt['grip'+s]=(mid+pal+tip)/3;jt['grax'+s]=P[q(['finger2-2.%s'])].mean(0)-P[q(['finger5-2.%s'])].mean(0)
    o={'j':{k:[round(float(x),4) for x in v] for k,v in jt.items()},'maps':{}}
    # cuerpo visible: cabeza, cuello, brazos y manos. El torso y las piernas siempre van vestidos.
    dom=WM.argmax(1);keep=np.isin(dom[TB],[BI[b] for b in('head','armL','armR','foreL','foreR','handL','handR')]).any(1)|((P[TB][:,:,1].mean(1)>jt['head'][1]-.12)&(dom[TB]==1).any(1));tb=TB[keep]
    # quita interior de la boca
    for nm,T in(('body',tb),('suit',TT),('eyes',TE),('skirt',TS)):
        u,t=sub(T);n=norms(P,T)[u];w=WM[u];ix=np.argsort(-w,axis=1)[:,:4];ww=np.take_along_axis(w,ix,1);ww/=ww.sum(1,keepdims=True)
        # cavidad: curvatura local
        nb=[[] for _ in u]
        for a,b,d in t:nb[a]+=[b,d];nb[b]+=[a,d];nb[d]+=[a,b]
        cav=np.array([np.clip(((P[u][l].mean(0)-P[u][i])@n[i])*55,-1,1) if l else 0 for i,l in enumerate(nb)])
        o[nm]={'p':put(np.round(P[u]*8000),'int16'),'n':put(np.round(n*127),'int8'),'i':put(t.ravel(),'uint16'),'bi':put(ix,'uint8'),'bw':put(np.round(ww*255),'uint8'),'cav':put(np.round(cav*127),'int8')}
        print(c,nm,len(u),len(t))
    X=np.array([1.,0,0]);Z=np.array([0,0,1.])
    def seg(nm,bs,org,ax,xa,za,h0,h1):
        T=TT[np.isin(dom[TT],[BI[b] for b in bs]).any(1)] if nm!='head' else TB[(dom[TB]==BI['head']).any(1)];r=raymap(P,T,org,ax,xa,za,h0,h1);o['maps'][nm]={'d':put(np.round(r*20000),'uint16'),'h0':h0,'h1':h1,'o':[round(float(x),4) for x in org]}
    zc=float((jt['chest'][2]+jt['hips'][2])/2)+.015
    seg('torso',['hips','chest'],np.array([0,0,zc]),np.array([0,1.,0]),X,Z,float(jt['thighL'][1]-.06),float(jt['armL'][1]+.075))
    hc=jt['head'].copy();hc[2]+=.02;seg('head',['head'],np.array([0,0,float(hc[2])]),np.array([0,1.,0]),X,Z,float(hc[1]-.02),SC[c]-.012)
    for a,b,nm,bs in(('armL','foreL','arm',['armL','chest']),('foreL','wrL','fore',['foreL']),('thighL','shinL','thigh',['thighL']),('shinL','footL','shin',['shinL','footL'])):
        d=jt[b]-jt[a];ln=np.linalg.norm(d);up=-d/ln;xa=np.cross(up,Z);xa/=np.linalg.norm(xa);za=np.cross(xa,up);seg(nm,bs if nm!='arm' else ['armL'],jt[a],up,xa,za,-ln*1.02,ln*.12 if nm in('arm','thigh') else .02)
    meta['chars'][c]=o
open('site/data/bodies.bin','wb').write(struct.pack('<I',len(json.dumps(meta)))+json.dumps(meta).encode().ljust((len(json.dumps(meta))+3)//4*4)+blob);print(len(blob))
