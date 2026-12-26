# Arte de los paneles: marcos de casilla por rareza, bandeja de la bolsa, cabeceras de objeto, engarces y peana. Se modela en relieve (mapa de alturas) y se ilumina desde arriba a la izquierda.
# python3 panelart.py -> site/ui/{s0,s1,s2,s3,bandeja,cab0..3,engarce,peana}.webp y /tmp/panelart.jpg
import numpy as np,cv2
from scipy import ndimage as nd
O='/home/claude/bajamar/site/ui/';g=lambda a,s:nd.gaussian_filter(a,s);sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1));hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],np.float32)/255
def fbm(h,w,b=2.,s=1,lo=1):
    r=np.random.RandomState(s);f=np.fft.fft2(r.randn(h,w));ky,kx=np.meshgrid(np.fft.fftfreq(h)*h,np.fft.fftfreq(w)*w,indexing='ij');q=np.hypot(kx,ky);m=np.where(q>=lo,1/np.maximum(q,1)**(b/2),0);o=np.real(np.fft.ifft2(f*m));return (o-o.mean())/o.std()
def luz(H,base,metal,rug,k=1.,amb=.34,esp=1.):
    dy,dx=np.gradient(H*k);n=1/np.sqrt(1+dx*dx+dy*dy);nx,ny,nz=-dx*n,-dy*n,n;L=np.array([-.50,-.66,.56]);L/=np.linalg.norm(L);d=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1);V=np.array([0,0,1.]);Hh=(L+V)/np.linalg.norm(L+V);s=np.clip(nx*Hh[0]+ny*Hh[1]+nz*Hh[2],0,1);p=(2/np.maximum(rug,.08)**2);sp=s**p*(p+8)/60;r=np.clip(-ny*.8+.2,0,1)*.35
    ao=np.clip(1-.055*k*np.clip(g(H,5)-H,0,99),.25,1);c=base*((amb+1.05*d*(1-.35*metal))*ao)[...,None];return np.clip(c+(sp*esp)[...,None]*(base*metal[...,None]+.05*(1-metal[...,None]))*1.35+(r*metal)[...,None]*base*.5,0,1.4)
def voluta(H,cx,cy,r,s1,s2,a=2.6,w=2.2):
    h,wd=H.shape;im=np.zeros((h*4,wd*4),np.uint8);P=[]
    for i in range(60): t=i/59;an=.2+t*6.6;q=r*(1-.86*t);P.append((int(4*(cx+s1*(np.cos(an)*q))*1),int(4*(cy+s2*(np.sin(an)*q)))))
    cv2.polylines(im,[np.int32(P)],0,255,int(4*w),cv2.LINE_AA);m=cv2.resize(im,(wd,h),interpolation=cv2.INTER_AREA)/255.;m=g(m,.7);return np.where(m>.12,np.maximum(H,m*a),H)
def guarda(n,f,H,base,metal,rug,alpha=None,**k):
    c=luz(H,base,metal,rug,**k);c=np.clip(c,0,1)**(1/1.12);im=np.uint8(np.clip(c,0,1)*255)[:,:,::-1]
    if alpha is not None: im=np.dstack([im,np.uint8(np.clip(alpha,0,1)*255)])
    cv2.imwrite(O+n,im,[cv2.IMWRITE_WEBP_QUALITY,90]);return im
R={}
# ---- casillas: marco remachado y fondo de terciopelo; cuanto más raro, más trabajado
N=184;y,x=np.mgrid[0:N,0:N].astype(np.float32);dx=np.minimum(x,N-1-x);dy=np.minimum(y,N-1-y);e=np.minimum(dx,dy)
MAR=[('#4a3b2e','#1a1410',0.,.8),('#6f7886','#16233f',.9,.34),('#a8742c','#3a260a',.95,.28),('#a4502a','#3a1208',.95,.30)]
for r,(fr,fo,me,ru) in enumerate(MAR):
    n=fbm(N,N,1.7,3+r);n2=fbm(N,N,.9,9+r);W=[13,14,16,17][r];H=np.where(e<W,6*np.sqrt(np.clip(1-((e-W*.46)/(W*.56))**2,0,1)),-7.)
    H=H-1.6*np.exp(-((e-W*.46)/1.3)**2)*(r>0)
    if r>=2:
        for sx in(1,-1):
            for sy in(1,-1): H=voluta(H,(W*1.25 if sx>0 else N-1-W*1.25),(W*1.25 if sy>0 else N-1-W*1.25),19 if r==2 else 23,sx,sy,7.5,2.6)
        for q in(0,1):
            for t in np.linspace(.30,.70,9 if r==3 else 7): c=(t*N,W*.46) if q==0 else (W*.46,t*N);
            for t in np.linspace(.28,.72,9): 
                for (cx,cy) in((t*N,W*.46),(t*N,N-1-W*.46),(W*.46,t*N),(N-1-W*.46,t*N)): d=np.hypot(x-cx,y-cy);H=np.maximum(H,np.where(d<3.1,5+3*np.sqrt(np.clip(1-(d/3.1)**2,0,1)),-99))
    co=[(W*.55,W*.55),(N-1-W*.55,W*.55),(W*.55,N-1-W*.55),(N-1-W*.55,N-1-W*.55)];rr=[6.5,7.5,8.5,10][r]
    for cx,cy in co: d=np.hypot(x-cx,y-cy);H=np.maximum(H,np.where(d<rr,5+rr*.85*np.sqrt(np.clip(1-(d/rr)**2,0,1)),-99))
    m=(H>-2.)*1.;ter=.35*fbm(N,N,.4,20);H=H+m*(n2*(.13 if me else .4)-np.clip(n-1.3,0,2)*.8)+(1-m)*(ter*.35);H=np.where(m>0,H,H-2.2*sm(W+22,W,e))
    B=hx(fr)*(1+.16*n+.07*n2)[...,None];sucio=np.clip(.55*sm(1.5,-1.,n+.0*x)*0+.5*(n<-1.0),0,1)[...,None];B=B*(1-sucio*.45)+hx('#2a1408')*sucio*.45*(me>0);ce=np.clip(1-np.hypot(x-N/2,y-N/2)/(N*.60),0,1);F=hx(fo)*(.50+1.35*ce**1.1)[...,None]*(1+.10*ter)[...,None];B=np.where(m[...,None]>0,B,F)
    if r>=2:
        for cx,cy in co: d=np.hypot(x-cx,y-cy)<rr-2.2;B=np.where(d[...,None],hx('#6a0f0c' if r==2 else '#ff8a2a'),B)
    al=sm(-.5,1.5,e);R[f's{r}']=guarda(f's{r}.webp','',H,B,np.where(m>0,me,0.),np.where(m>0,ru,.95),al,k=.42,amb=.40)
# ---- bandeja: cofre abierto de roble herrado con fondo de cuero (9 trozos de 52)
N=360;y,x=np.mgrid[0:N,0:N].astype(np.float32);e=np.minimum(np.minimum(x,N-1-x),np.minimum(y,N-1-y));W=34;hor=np.minimum(y,N-1-y)<np.minimum(x,N-1-x);u=np.where(hor,x,y);v=np.where(hor,np.minimum(y,N-1-y),np.minimum(x,N-1-x));ve=fbm(N,N,1.6,31);veta=np.sin(v*1.15+2.2*g(fbm(N,N,2.6,32),2)+.02*u)+.6*fbm(N,N,1.,33)
fi=lambda a:fbm(N,N,1.,a);w1=np.random.RandomState(5).randn(N,N);gh=nd.gaussian_filter(w1,(.7,16));gv=nd.gaussian_filter(w1.T,(16,.7));gr=np.where(hor,gh/gh.std(),gv/gv.std())
H=np.where(e<W,7-.55*np.clip(3-e,0,3)**2-.9*np.clip(e-W+5,0,5)+.75*gr,-9.);B=np.where((e<W)[...,None],hx('#4a3020')*(1+.20*gr+.12*ve)[...,None],hx('#1d1410')*(1+.10*fi(35))[...,None]);me=np.zeros((N,N));ru=np.full((N,N),.72)
H=np.where(e>=W,-9+.45*fbm(N,N,1.2,36)-3.2*sm(W+26,W,e),H)
cx=np.minimum(x,N-1-x);cy=np.minimum(y,N-1-y);her=((cx+cy<62+5*np.sin((cx-cy)*.16))&(e<W+3))|((np.abs(np.where(hor,x,y)-N/2)<13+3*np.cos(v*.25))&(e<W+2)&(v<W+2));H=np.where(her,10.5+.35*fi(38)-.6*np.clip(2.5-e,0,3)**2,H);fe=hx('#554d48')*(1+.16*fi(39)+.10*fi(40))[...,None];ox=sm(.7,1.7,fbm(N,N,1.8,41))[...,None];fe=fe*(1-ox*.6)+hx('#5a2c16')*ox*.6;B=np.where(her[...,None],fe,B);me[her]=.85;ru[her]=.42
for ax,ay in[(17,17),(43,14),(14,43),(N/2-4,10),(N/2-4,27),(N/2+4,10)][:5]:
    for fx in(0,1):
        for fy in(0,1): px=ax if not fx else N-1-ax;py=ay if not fy else N-1-ay;[None];d=np.hypot(x-px,y-py);H=np.maximum(H,np.where(d<5.2,10+5*np.sqrt(np.clip(1-(d/5.2)**2,0,1)),-99))
for a in(10,27):
    for s in(a,N-1-a): d=np.hypot(x-s,y-N/2);H=np.maximum(H,np.where(d<5.2,10+5*np.sqrt(np.clip(1-(d/5.2)**2,0,1)),-99))
st=(np.abs(e-W-7)<1.2)&((u%9)<5.5);H=np.where(st,-6.2,H);B=np.where(st[...,None],hx('#7a6242'),B)
R['bandeja']=guarda('bandeja.webp','',H,B,me,ru,sm(-.5,1.,e),k=.36,amb=.40)
# ---- cabecera de la ficha: chapa grabada del color de la rareza
Hh,Wd=112,560;y,x=np.mgrid[0:Hh,0:Wd].astype(np.float32);e=np.minimum(np.minimum(x,Wd-1-x),np.minimum(y,Hh-1-y))
for r,(c,o_) in enumerate((('#3a2c20','#6a5236'),('#1c2f5c','#7f8ba0'),('#54390c','#c08c3c'),('#6a2408','#d07a34'))):
    H=np.where(e<9,5*np.sqrt(np.clip(1-((e-4.3)/5)**2,0,1)),-2.);D=np.full((Hh,Wd),-9.)
    for sx in(1,-1):
        for i in range(6): ox_=30+i*25;D=voluta(D,ox_ if sx>0 else Wd-1-ox_,Hh/2+(11 if i%2 else -11),22-i*2.4,sx*(1 if i%2 else -1),(1 if i%2 else -1),2.4,1.7)
    H=np.maximum(H,D);n=fbm(Hh,Wd,1.7,60+r);m=(H>.3);H=H+.07*fbm(Hh,Wd,1.2,70+r);B=np.where(m[...,None],hx(o_)*(1+.15*n)[...,None],hx(c)*(1+.12*n)[...,None]*(1.15-.5*np.abs(y/Hh-.5)*2)[...,None]);al=sm(-.5,1,e);R[f'cab{r}']=guarda(f'cab{r}.webp','',H,B,np.where(m,.92,0.),np.where(m,.34,.8),al,k=.5,amb=.42)
# ---- engarce vacío para los apoyos
N=132;y,x=np.mgrid[0:N,0:N].astype(np.float32);d=np.hypot(x-N/2+.5,y-N/2+.5);a=np.arctan2(y-N/2,x-N/2);R0=52+2.2*np.cos(a*6);H=np.where(d<R0,np.where(d>34,7*np.sqrt(np.clip(1-((d-43.5)/11)**2,0,1)),-10+0*d),-20.);
for i in range(6): t=i*np.pi/3+.52;q=np.hypot(x-N/2-np.cos(t)*44,y-N/2-np.sin(t)*44);H=np.maximum(H,np.where(q<6.2,6+5.5*np.sqrt(np.clip(1-(q/6.2)**2,0,1)),-99))
m=d>34;B=np.where(m[...,None],hx('#5e5148')*(1+.18*fbm(N,N,1.6,80))[...,None],hx('#120b08')*(.5+1.2*np.clip(d/34,0,1))[...,None]);H=H+.12*fbm(N,N,1.1,81);R['engarce']=guarda('engarce.webp','',H,B,np.where(m,.85,0.),np.where(m,.4,.9),sm(R0+.8,R0-.8,d),k=.45,amb=.42)
# ---- lámina
bg=lambda im,s:cv2.resize((im[:,:,:3]*(im[:,:,3:]/255.)+np.array([90,130,165])*(1-im[:,:,3:]/255.)).astype(np.uint8),s,interpolation=cv2.INTER_AREA)
A=np.hstack([bg(R[f's{i}'],(300,300)) for i in range(4)]);C=np.vstack([bg(R[f'cab{i}'],(560,112)) for i in range(4)]);D=np.full((448,1200,3),(90,130,165),np.uint8);D[:448,:560]=C;D[:360,580:940]=bg(R['bandeja'],(360,360));D[:200,960:1160]=bg(R['engarce'],(200,200));cv2.imwrite('/tmp/panelart.jpg',np.vstack([A,D]),[1,92])
