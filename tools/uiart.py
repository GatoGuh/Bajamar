# Arte de interfaz forjado por mapa de alturas: logo, marcos, placas, engastes y texturas.
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
OUT='/home/claude/bajamar/site/ui/';rs=np.random.RandomState(4)
def fbm(h,w,b=2,lo=2,hi=200,sx=1,sy=1,s=1):
    n=max(h,w);r=np.random.RandomState(s);f=np.fft.fft2(r.randn(n,n));k=np.fft.fftfreq(n)*n;ky,kx=np.meshgrid(k,k,indexing='ij');q=np.hypot(kx*sx,ky*sy);m=np.where((q>=lo)&(q<=hi),1/np.maximum(q,1)**(b/2),0);o=np.real(np.fft.ifft2(f*m));o/=o.std()*2.6;return o[:h,:w]
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def light(H,alb,metal,rough,alpha=None,amb=.2,emit=None,ld=(-.45,-.62,.65)):
    gy,gx=np.gradient(H);n=np.stack([-gx,-gy,np.ones_like(H)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);l=np.array(ld)/np.linalg.norm(ld);d=np.clip(n@l,0,1);h=l+np.array([0,0,1.]);h/=np.linalg.norm(h);nh=np.clip(n@h,0,1);p=2/np.maximum(rough,.08)**2.2;sp=nh**p*(p+8)/40
    # entorno falso: cielo frío arriba, tierra cálida abajo
    env=sm(-.9,.5,-n[...,1])[...,None]*np.array([.42,.58,.66])+sm(.1,.9,n[...,1])[...,None]*np.array([.34,.2,.1]);ao=np.clip(1-(nd.gaussian_filter(H,9)-H)*.055,.25,1.15)*np.clip(1-(nd.gaussian_filter(H,2.5)-H)*.10,.4,1.2)
    m=metal[...,None];c=alb*(amb*np.array([.72,.86,1.])+d[...,None]*np.array([1.18,1.0,.8])*1.05)*(1-m*.45)+(alb*m+.05*(1-m))*(sp[...,None]*np.array([1.2,1.05,.85])+env*1.15);c*=ao[...,None]
    if emit is not None:c=c+emit
    c=c/(1+.35*c);return np.clip(c*1.05,0,1)**(1/1.55)
def save(n,c,a=None,q=88):
    im=np.uint8(np.clip(c,0,1)*255);
    if a is not None:im=np.dstack([im,np.uint8(np.clip(a,0,1)*255)])
    Image.fromarray(im).save(OUT+n+'.webp',quality=q,method=6,exact=False);print(n,im.shape)
GOLD=np.array([.56,.35,.11]);IRON=np.array([.17,.18,.185]);VERD=np.array([.16,.38,.33]);RUST=np.array([.30,.12,.05]);BONE=np.array([.62,.55,.42])
def corr(h,w,s,amt=.5):  # corrosión: pátina, óxido y picado
    a=fbm(h,w,2.2,2,60,s=s);b=fbm(h,w,1.2,12,220,s=s+1);v=sm(.12,.75,a+b*.35)*amt;r=sm(.25,.8,fbm(h,w,2,3,70,s=s+2)+b*.3)*amt;pit=sm(.55,1.0,b);return v,r,pit,a,b
# ---------- logo ----------
def logo():
    S=2;W,Hh=1500*S,640*S;f=ImageFont.truetype('/tmp/gg8.ttf',335*S);im=Image.new('L',(W,Hh),0);d=ImageDraw.Draw(im);t='Bajamar';x=90*S;y=48*S;pos=[]
    for ch in t:
        d.text((x,y),ch,font=f,fill=255);b=f.getlength(ch);pos.append((ch,x,b));x+=b+6*S
    A=np.asarray(im,float)/255;tw=x;
    # la j se alarga y termina en ancla
    jx=pos[2][1]+pos[2][2]*.50;yb=y+345*S;D=Image.new('L',(W,Hh),0);q=ImageDraw.Draw(D);cx=jx;top=yb-50*S;bot=yb+142*S
    q.line([(cx,top),(cx,bot)],fill=255,width=25*S);
    P=[(cx+np.sin(u)*122*S,bot-108*S+np.cos(u)*108*S) for u in np.linspace(-1.32,1.32,60)];
    for i in range(59):
        w=int((29-15*abs(i-29)/29)*S);q.line([P[i],P[i+1]],fill=255,width=w);q.ellipse([P[i][0]-w/2,P[i][1]-w/2,P[i][0]+w/2,P[i][1]+w/2],fill=255)
    for s in(-1,1):
        e=(cx+s*122*S,bot-137*S);q.polygon([(e[0]+s*30*S,e[1]+30*S),(e[0]-s*36*S,e[1]+18*S),(e[0]+s*1*S,e[1]-46*S)],fill=255)
    q.polygon([(cx-22*S,bot-2*S),(cx+22*S,bot-2*S),(cx,bot+38*S)],fill=255);A=np.maximum(A,np.asarray(D,float)/255)
    # horizonte: una línea de agua atraviesa las letras
    yy,xx=np.mgrid[0:Hh,0:W].astype(float);wl=y+262*S+9*S*np.sin(xx/(46*S))+5*S*np.sin(xx/(17*S)+1.3);gap=np.exp(-((yy-wl)/(3.6*S))**2)
    A=nd.gaussian_filter(A,1.1*S);M=(A>.5);n1=fbm(Hh,W,1.6,20,420,s=11);n2=fbm(Hh,W,2.2,4,60,s=12);dt=nd.distance_transform_edt(M);bite=dt+n1*1.1*S-(sm(.95,1.4,n2)*7*S);M=(bite>1.0*S)&M;dt=nd.distance_transform_edt(M);
    dt=nd.gaussian_filter(dt,1.6*S);wb=15*S;H=np.clip(dt/wb,0,1)*wb*1.15;inner=sm(wb*1.0,wb*1.22,dt);H-=inner*5*S;v,r,pit,a,b=corr(Hh,W,21,.95);H+=nd.gaussian_filter(n1*1.3+b*1.0,1.0*S)*S*(.35+1.5*inner)-nd.gaussian_filter(pit,.8*S)*2*S*(.3+inner);H-=gap*13*S*M
    below=sm(-14*S,30*S,yy-wl);v=np.clip(v*.35+below*(.55+.5*a),0,.95);r=np.clip(r*.55*(1-below*.5),0,.8);alb=GOLD*(1-v[...,None])+VERD*v[...,None]*1.15;alb=alb*(1-r[...,None])+RUST*r[...,None];alb*=(1-.5*inner*0.7)[...,None]*(1-.6*pit)[...,None];metal=np.clip(1-v*.75-r*.8,.1,1);rough=np.clip(.34+.35*v+.4*r+.1*b-.18*below*sm(.1,.7,b),.14,.95)
    # percebes en la mitad sumergida
    for i in range(210):
        px,py=rs.randint(60*S,int(tw)),rs.randint(int(y+250*S),int(bot+30*S))
        if not M[min(py,Hh-1),min(px,W-1)] or dt[py,px]<5*S or py<wl[0,px]+12*S:continue
        R=rs.uniform(3.5,11)*S;x0,x1,y0,y1=int(px-R*1.4),int(px+R*1.4),int(py-R*1.4),int(py+R*1.4);sl=np.s_[y0:y1,x0:x1];q2=np.hypot(xx[sl]-px,yy[sl]-py)/R;an=np.arctan2(yy[sl]-py,xx[sl]-px);k=np.clip(1.15-q2,0,1)**.65*R*1.05*(1+.07*np.cos(an*7));hole=sm(.42,.26,q2);H[sl]+=k-hole*R*.95;w=sm(1.15,.95,q2)[...,None];alb[sl]=alb[sl]*(1-w)+(BONE*(.55+.35*rs.rand()))*w*(1-.85*hole[...,None]);metal[sl]*=1-w[...,0];rough[sl]=rough[sl]*(1-w[...,0])+.75*w[...,0]
    c=light(H/1.1,alb,metal,rough*.8,amb=.16);al=nd.gaussian_filter(M.astype(float),.9*S);
    # espuma y brillo de agua en la línea
    foam=np.exp(-((yy-wl-2*S)/(2.4*S))**2)*M*sm(-.2,.5,b+a*.5);c=c*(1-foam[...,None]*.75)+np.array([.75,.93,.95])*foam[...,None]*.75
    sh=nd.gaussian_filter(M.astype(float),11*S);sh=np.roll(sh,(9*S,3*S),(0,1))*.85;a2=np.maximum(al,sh*(1-al));c=c*al[...,None]
    im=np.dstack([c,a2]);im[...,:3]=np.where(a2[...,None]>1e-3,c/np.maximum(a2[...,None],1e-3)*np.where(al[...,None]>0,1,0),0);im[...,:3]=np.where(al[...,None]>.02,np.clip(c/np.maximum(al[...,None],.02),0,1)*al[...,None]/np.maximum(a2[...,None],1e-3),0)
    ys,xs=np.where(a2>.03);im=im[max(0,ys.min()):ys.max(),max(0,xs.min()):xs.max()];im=cv2.resize(im,(1000,int(1000*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA);save('logo',im[...,:3],im[...,3],90)
# ---------- utilidades de forma ----------
def rr(h,w,i,rad):  # distancia con signo hacia dentro de un rectángulo con esquinas cóncavas
    y,x=np.mgrid[0:h,0:w].astype(float);dx=np.minimum(x-i,w-1-i-x);dy=np.minimum(y-i,h-1-i-y);d=np.minimum(dx,dy)
    if rad>0:d=np.minimum(d,np.hypot(np.maximum(dx,0),np.maximum(dy,0))-rad)
    return d
def dome(d,w):return np.sqrt(np.clip(1-(1-np.clip(d/w,0,1))**2,0,1))*w
def band(d,a,b,h):  # moldura redondeada entre a y b
    t=np.clip((d-a)/(b-a),0,1);return np.sqrt(np.clip(1-(2*t-1)**2,0,1))*h*((d>a)&(d<b))
# ---------- marco grande 9 cortes ----------
def frame(n='frame',N=720,B=96,seed=31,gold=1.):
    y,x=np.mgrid[0:N,0:N].astype(float);d=rr(N,N,10,0);H=np.zeros((N,N));edge=np.minimum(np.minimum(x,y),np.minimum(N-1-x,N-1-y));s=np.where((np.abs(y-N/2)>np.abs(x-N/2)),x,y)
    ring=(d>0)&(d<62);H+=band(d,0,13,9)+band(d,47,61,9)*1.0;fl=(d>=12)&(d<=48);per=(N-2*B)/6;u=(s-N/2)/per*2*np.pi;m=(d-30)
    # olas grabadas que corren por el listón
    wave=6.5*np.sin(u)+3*np.sin(2*u);l1=np.exp(-((m-wave)/3.1)**2);l2=np.exp(-((m-wave-10)/2.2)**2)*.75;l3=np.exp(-((m-wave+10)/2.2)**2)*.75;dots=np.exp(-(((u+np.pi/2)%(2*np.pi)-np.pi)**2*(per/6.28)**2+(m+11)**2)/14)+np.exp(-(((u-np.pi/2)%(2*np.pi)-np.pi)**2*(per/6.28)**2+(m-11)**2)/14);H+=fl*(-3+6*np.clip(l1+l2+l3,0,1)+5*np.clip(dots,0,1))
    M=(d>0)&(d<62);alb=np.where(((d<13)|(d>47)|(l1+l2+l3+dots>.5))[...,None],GOLD*gold,IRON*.55)
    v,r,pit,a,b=corr(N,N,seed,.8);metal=np.ones((N,N))
    # esquinas: cantonera con roseta de brújula
    for cx,cy in((46,46),(N-47,46),(46,N-47),(N-47,N-47)):
        X,Y=x-cx,y-cy;R=np.hypot(X,Y);an=np.arctan2(Y,X);sx=1 if cx<N/2 else -1;sy=1 if cy<N/2 else -1;diag=(X*sx+Y*sy)/1.414
        plate=52*(1+.10*np.cos(an*8))-R;K=plate>0;h=dome(plate,9)+6;st=np.clip(1-np.abs(((an*4/np.pi)%2)-1)*1.0,0,1);star=(R<44*(.42+.58*st**1.6))&(R>9);h=np.where(star,h+5*(1-np.abs(((an*8/np.pi)%2)-1)),h);h=h-4*np.exp(-((R-46)/2.2)**2)+dome(12-R,12)*1.1*(R<12);H=np.where(K,h,H);M|=K;al=np.where((star|(R>40))[...,None],GOLD*gold,IRON*.8);al=np.where((R<11)[...,None],np.array([.05,.34,.30]),al);alb=np.where(K[...,None],al,alb);metal=np.where(K&(R<11),.2,metal)
    for k in range(7):  # remaches
        for t in(B+ (N-2*B)*k/6,):
            for px,py in((t,54),(t,N-55),(54,t),(N-55,t)):
                R=np.hypot(x-px,y-py);H=np.where(R<6.5,H+dome(6.5-R,6.5)*.9,H)
    v*=.7;r*=.7;alb=alb*(1-v[...,None])+VERD*v[...,None];alb=alb*(1-r[...,None])+RUST*r[...,None];alb*=(1-.5*pit)[...,None];metal*=np.clip(1-v*.7-r*.8,.1,1);H+=nd.gaussian_filter(b,.9)*.5-pit*.9
    c=light(H/1.3,alb,metal,np.clip(.36+.35*v+.4*r+.1*b,.16,.95));al=nd.gaussian_filter(M.astype(float),.8);ins=np.clip(1-(d-60)/34,0,1)*(d>=60)*.75;out=nd.gaussian_filter(M.astype(float),6)*(d<4)*.8;a2=np.maximum(al,np.maximum(ins,out)*(1-al));c=np.where(al[...,None]>.02,c*al[...,None]/np.maximum(a2[...,None],.01),0);im=cv2.resize(np.dstack([c,a2]),(N//2,N//2),interpolation=cv2.INTER_AREA);save(n,im[...,:3],im[...,3],90)
# ---------- placas de botón ----------
def plate(n,base,rim,seed,W=420,Hh=132,glow=None):
    y,x=np.mgrid[0:Hh,0:W].astype(float);cut=17;dx=np.minimum(x-4,W-5-x);dy=np.minimum(y-4,Hh-5-y);d=np.minimum(np.minimum(dx,dy),(dx+dy-cut)/1.414);M=d>0;H=band(d,0,12,8)+np.where(d>12,2+dome(d-12,8)*.35,0)-3.5*np.exp(-((d-16)/2)**2);v,r,pit,a,b=corr(Hh,W,seed,.8);g=fbm(Hh,W,1.4,6,240,sx=.18,s=seed+7);H+=nd.gaussian_filter(b,1)*.45+nd.gaussian_filter(g,(.6,2))*.8*(d>13)-pit*.8;alb=np.where((d<13)[...,None],rim,base);v=v*.55;r=r*.6;alb=alb*(1-v[...,None])+VERD*.8*v[...,None];alb=alb*(1-r[...,None])+RUST*r[...,None]
    for px in(30,W-31):
        for py in(Hh/2,):
            q=(np.abs(x-px)+np.abs(y-py)*.62);K=q<13;H=np.where(K,H+(13-q)*.62,H);alb=np.where(K[...,None],rim*1.1,alb)
    metal=np.clip(1-v*.7-r*.8,.1,1)*np.where(d<13,1,.75);e=None
    if glow is not None:e=(np.exp(-((y-Hh*.92)/34)**2)*sm(10,26,d))[...,None]*glow
    c=light(H/1.2,alb,metal,np.clip(.42+.3*v+.35*r+.1*b,.18,.95),emit=e);al=nd.gaussian_filter(M.astype(float),.8);im=cv2.resize(np.dstack([c,al]),(W//2,Hh//2),interpolation=cv2.INTER_AREA);save(n,im[...,:3],im[...,3],90)
# ---------- engastes circulares ----------
def socket(n,N,kind,seed,teeth=8):
    y,x=np.mgrid[0:N,0:N].astype(float);X,Y=x-N/2+.5,y-N/2+.5;R=np.hypot(X,Y);an=np.arctan2(Y,X);R0=N*.485;rw=N*(.095 if kind!='orb' else .085);d=R0-R;out=R0*(1+.018*np.cos(an*teeth*2));d=out-R;H=band(d,0,rw*.42,rw*.26)+band(d,rw*.62,rw,rw*.24)-(d>rw*.4)*(d<rw*.64)*rw*.06;M=(d>0)&(d<rw)
    s=an*teeth/np.pi;t=np.abs((s%2)-1);cl=(t>.80)&(d>-1)&(d<rw*1.3);H=np.where(cl,rw*.36*np.sqrt(np.clip(1-((1-t)/.2)**2,0,1))+rw*.05,H);M|=cl
    if kind=='orb':
        for a0 in(-np.pi/2,np.pi/2,0,np.pi):
            da=np.abs((an-a0+np.pi)%(2*np.pi)-np.pi);w=.23*np.clip(1-(d-rw*.2)/(rw*2.4),0,1);K=(da<w)&(d>-2)&(d<rw*2.5);H=np.where(K,rw*.5*np.sqrt(np.clip(1-(da/np.maximum(w,1e-3))**2,0,1))+2,H);M|=K
    v,r,pit,a,b=corr(N,N,seed,.75);v*=.75;r*=.6;alb=np.ones((N,N,1))*GOLD;dk=(d>rw*.42)&(d<rw*.62)&~cl;alb=np.where(dk[...,None],IRON*.6,alb);alb=alb*(1-v[...,None])+VERD*v[...,None];alb=alb*(1-r[...,None])+RUST*r[...,None];H+=nd.gaussian_filter(b,.9)*.4-pit*.7;c=light(H/1.25,alb,np.clip(1-v*.7-r*.8,.1,1),np.clip(.34+.35*v+.4*r+.1*b,.16,.95));al=nd.gaussian_filter(M.astype(float),.8);ins=np.clip(1-(d-rw)/(rw*1.1),0,1)*(d>=rw)*.7;a2=np.maximum(al,ins*(1-al));c=np.where(al[...,None]>.02,c*al[...,None]/np.maximum(a2[...,None],.01),0);im=cv2.resize(np.dstack([c,a2]),(N//2,N//2),interpolation=cv2.INTER_AREA);save(n,im[...,:3],im[...,3],90)
# ---------- hueco de objeto, fondo, separador, pomo ----------
def slot():
    N=192;d=rr(N,N,2,0);v,r,pit,a,b=corr(N,N,61,.7);H=band(d,0,11,7)-np.clip(d-11,0,14)*.75*(d>11);H+=nd.gaussian_filter(b,1)*.4;alb=np.where((d<11)[...,None],GOLD*.62,np.array([.045,.055,.06]));alb=alb*(1-v[...,None]*.6)+VERD*v[...,None]*.35;c=light(H/1.2,alb,np.where(d<11,.9,.2),np.clip(.45+.2*b,.2,.9));save('slot',cv2.resize(c,(96,96),interpolation=cv2.INTER_AREA),None,88)
def leather():
    N=512;a=cv2.imread('/home/claude/bajamar/site/data/m1.webp',0).astype(float)/255;nx,ny=a[:512,:512]*2-1,a[:512,512:]*2-1;al=a[512:,:512];s=fbm(N,N,2.4,1,30,s=71);l=np.clip(.62-nx*.22-ny*.28,0,1.6);c=np.array([.020,.028,.032])*(l*al*1.7)[...,None]*(1+.55*s)[...,None];st=sm(.3,.9,fbm(N,N,2.2,2,40,s=72))[...,None];c=c*(1-st*.4)+np.array([.012,.026,.024])*l[...,None]*st*.4;save('skin',np.clip(c,0,1)**(1/1.9),None,72)
def divider():
    W,Hh=900,72;y,x=np.mgrid[0:Hh,0:W].astype(float);X=np.abs(x-W/2);Y=y-Hh/2;t=np.clip(1-X/(W/2-6),0,1);w=2.2+3.6*t;d1=w-np.abs(Y-5*np.sin(X/21)*np.clip((X-44)/60,0,1)*t);d2=w*.8-np.abs(Y+5*np.sin(X/21)*np.clip((X-44)/60,0,1)*t);R=np.hypot(X,Y);an=np.arctan2(Y,x-W/2);st=1-np.abs(((an*4/np.pi)%2)-1);d3=33*(.34+.66*st**1.7)-R;d=np.maximum(np.maximum(d1,d2)*(X>26),d3);M=d>0;H=np.where(d3>0,np.minimum(d3,12)*.95+4*(1-np.abs(((an*8/np.pi)%2)-1)),dome(np.maximum(d1,d2),5));v,r,pit,a,b=corr(Hh,W,81,.7);alb=GOLD*(1-v[...,None])+VERD*v[...,None];c=light((H+b*.25)/1.2,alb,np.clip(1-v*.7,.2,1),np.clip(.35+.3*v,.2,.9));al=nd.gaussian_filter(M.astype(float),.8);im=cv2.resize(np.dstack([c,al]),(W//2,Hh//2),interpolation=cv2.INTER_AREA);save('div',im[...,:3],im[...,3])
def knob():
    N=200;y,x=np.mgrid[0:N,0:N].astype(float);X,Y=x-N/2+.5,y-N/2+.5;R=np.hypot(X,Y);an=np.arctan2(Y,X);d=N*.47-R;M=d>0;H=dome(d,34)*.8;st=1-np.abs(((an*4/np.pi)%2)-1);s=R<N*.33*(.3+.7*st**1.6);H=np.where(s,H+6*(1-np.abs(((an*8/np.pi)%2)-1))+2,H)-5*np.exp(-((R-N*.375)/2.5)**2);v,r,pit,a,b=corr(N,N,91,.7);alb=np.where((s|(R>N*.375))[...,None],GOLD,IRON*.8);alb=alb*(1-v[...,None])+VERD*v[...,None];c=light((H+b*.25)/1.2,alb,np.clip(1-v*.7,.2,1),np.clip(.36+.3*v,.2,.9));al=nd.gaussian_filter(M.astype(float),.8);im=cv2.resize(np.dstack([c,al]),(N//2,N//2),interpolation=cv2.INTER_AREA);save('knob',im[...,:3],im[...,3])
import sys
for f in(logo,frame,lambda:plate('btn',IRON*.34,GOLD*.62,41),lambda:plate('btnp',np.array([.018,.115,.105]),GOLD,45,glow=np.array([.02,.20,.16])),lambda:plate('btnx',np.array([.13,.018,.015]),IRON*1.3,49),lambda:socket('ring',240,'s',51,10),lambda:socket('orb',300,'orb',53,16),slot,leather,divider,knob):f()
