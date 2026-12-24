import numpy as np,cv2
from scipy import ndimage as nd
N=512;rs=np.random.RandomState(7);y,x=np.mgrid[0:N,0:N]/N;T=2*np.pi
def fbm(b=2,lo=1,hi=256,sx=1,sy=1,s=None):
    r=np.random.RandomState(s) if s else rs;f=np.fft.fft2(r.randn(N,N));k=np.fft.fftfreq(N)*N;ky,kx=np.meshgrid(k,k,indexing='ij');q=np.hypot(kx*sx,ky*sy);m=np.where((q>=lo)&(q<=hi),1/np.maximum(q,1)**(b/2),0);o=np.real(np.fft.ifft2(f*m));o-=o.mean();return o/(o.std()*2.6)
g=lambda a,s:nd.gaussian_filter(a,s,mode='wrap')
def cells(n,j=1.,s=1,sq=1):
    r=np.random.RandomState(s);p=r.rand(n,2);d1=np.full((N,N),9.);d2=d1.copy();idm=np.zeros((N,N),int)
    for i,(a,b) in enumerate(p):
        dx=abs(x-a);dx=np.minimum(dx,1-dx);dy=abs(y-b);dy=np.minimum(dy,1-dy)*sq;d=np.hypot(dx,dy);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));d1=np.where(m,d,d1);idm=np.where(m,i,idm)
    return d1,d2,idm
def scr(n,s,ln=(20,120),w=1):
    r=np.random.RandomState(s);im=np.zeros((N*3,N*3),np.float32)
    for _ in range(n):
        a=r.rand()*T;l=r.uniform(*ln);px,py=r.rand(2)*N+N;c=float(r.uniform(.3,1))
        for ox in(-N,0,N):
            for oy in(-N,0,N):cv2.line(im,(int(px+ox),int(py+oy)),(int(px+ox+np.cos(a)*l),int(py+oy+np.sin(a)*l)),c,w,cv2.LINE_AA)
    return im[N:2*N,N:2*N]
sm=lambda a,b,v:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
L=[]
def add(h,k,a,r):L.append((h*k,np.clip(a,0,1)*np.ones((N,N)),np.clip(r,0,1)*np.ones((N,N))))
# 0 metal martillado
d1,d2,_=cells(90,s=3);dent=g(np.minimum(d1*9,1)**2,2);s=scr(130,1);pit=sm(.75,1.2,fbm(1.1,20,200,s=5));n=fbm(2.4,2,60,s=6)
add(dent*5-s*1.2-pit*2.2+n*2,1,.78+.14*n-.35*pit+.12*s-.12*(1-dent),.42+.22*n+.3*pit-.15*s)
# 1 cuero
d1,d2,i=cells(900,s=4);gr=sm(0,.018,d2-d1);cre=np.abs(fbm(2.2,2,40,s=9));cr=1-sm(0,.09,cre);add(gr*1.7-cr*3.2+fbm(2.4,2,30,s=8)*2.5,1,.62+.22*gr-.3*cr+.12*fbm(2,2,40,s=10),.55+.12*(1-gr)+.1*cr)
# 2 tela
k=40;u=np.sin(x*T*k/2);v=np.sin(y*T*k/2);wv=np.where((np.floor(x*k)+np.floor(y*k))%2==0,np.abs(np.sin(x*np.pi*k))*(.7+.3*np.abs(np.sin(y*np.pi*k))),np.abs(np.sin(y*np.pi*k))*(.7+.3*np.abs(np.sin(x*np.pi*k))));f=fbm(1,2,240,s=12);fold=fbm(3,1,8,s=13);add(wv*1.9+f*.8+fold*5,1,.5+.36*wv+.12*f+.12*fold,.9-.1*wv)
# 3 malla
k=12;H=np.full((N,N),0.)
for row in range(k*2):
    for ox in range(-1,k+1):
        cx=(ox+(.5 if row%2 else 0))/k;cy=row/(k*2);dx=(x-cx+.5)%1-.5;dy=(y-cy+.5)%1-.5;d=np.hypot(dx,dy*1.05)*k;ring=np.clip(1-((d-.44)/.15)**2,0,1)**.5;tilt=.55+.45*np.where(row%2,1,-1)*dx*k*1.5+dy*k*.5;H=np.maximum(H,ring*np.clip(tilt+.35,.1,1.3))
add(g(H,.7)*7,1,.12+.8*np.clip(H,0,1),.36+.3*(1-np.clip(H,0,1)))
# 4 escamas
k=7;H=np.zeros((N,N));ID=np.zeros((N,N));best=np.full((N,N),-9.)
for row in range(-1,k*2+2):
    for ox in range(-1,k+1):
        cx=(ox+(.5 if row%2 else 0))/k;cy=row/(k*2);dx=(x-cx)*k;dy=(y-cy)*k;dx=(dx+k/2)%k-k/2;r=np.hypot(dx/.54,np.where(dy>0,dy/.62,dy/1.1));m=(r<1)&(dy>-1)&(dy<.62);z=-row*0.02+dy*.75
        hh=np.sqrt(np.clip(1-r**2.6,0,1))*.55+dy*.5+.5+.05*np.cos(dx*26)*np.clip(dy+.6,0,1);pr=m&(row>best);H=np.where(pr,hh,H);ID=np.where(pr,np.sin((row%(k*2))*7.1+(ox%k)*3.7)*.5+.5,ID);best=np.where(pr,row,best)
H=np.roll(H,0);add(g(H,.8)*9,1,.38+.4*np.clip(H,0,1)+.2*(ID-.5),.3+.25*(1-np.clip(H,0,1)))
# 5 hueso
st=fbm(1.6,3,200,sx=.13,s=21);rg=np.sin((y+.05*fbm(2.5,1,8,s=22))*T*14);pr=sm(.7,1.1,fbm(1,20,140,s=23));add(st*2+rg*1.3-pr*3,1,.8+.14*st-.45*pr+.05*rg,.5+.2*st)
# 6 madera
wx=x+.03*fbm(3,1,10,s=31);gr=np.abs(np.sin((wx*9+.35*fbm(2.6,1,12,sy=.2,s=32))*np.pi));fb=fbm(1.3,4,250,sy=.06,s=33);ck=1-sm(0,.05,np.abs(fbm(2,2,60,sy=.08,s=34)));add(gr*2.2+fb*2.4-ck*4,1,.6+.22*gr+.16*fb-.4*ck,.8)
# 7 piel
d1,d2,_=cells(1500,s=41);po=sm(0,.012,d2-d1);b=fbm(1.9,2,60,s=42);add(po*.8+b*1.1,1,.88+.05*po+.07*b,.5+.12*b)
# 8 grabado: olas y volutas
im=np.zeros((N,N),np.float32)
def sp(cx,cy,r,dr,t0,n=1.7,w=9):
    t=np.linspace(0,1,70);a=t0+dr*t*T*n;q=r*(1-t*.86);P=np.stack([cx+np.cos(a)*q,cy+np.sin(a)*q],1)
    for ox in(-N,0,N):
        for oy in(-N,0,N):cv2.polylines(im,[np.int32((P+[ox,oy])*8)],False,1,w,cv2.LINE_AA,3)
for r in range(4):
    for c in range(4):
        cx=(c+.5*(r%2))*128+30;cy=r*128+58;dr=1 if r%2 else -1;sp(cx,cy,52,dr,0.4 if dr>0 else 2.7);sp(cx+58*dr,cy+34,24,-dr,1.2,1.3,6);
        for a in range(3):
            for ox in(-N,0,N):cv2.circle(im,(int(cx-40*dr+a*15*dr+ox),int(cy-54+a*4)),5-a,1,-1,cv2.LINE_AA)
e=g(im,1.3);add(e*7+fbm(1.8,4,80,s=51)*.7-scr(60,52)*.7,1,.42+.55*e+.06*fbm(1.5,2,60,s=53),.5-.24*e)
# 9 óxido y costra
c1=fbm(1.7,3,200,s=61);d1,d2,_=cells(70,s=62);bar=np.clip(1-d1*13,0,1);bar=np.sin(np.clip(bar,0,1)*np.pi)**.7*(d1<.077);hole=sm(.022,.008,d1);p=sm(.1,.55,c1);add(p*4+bar*5-hole*5+c1*2,1,.5+.24*c1+.3*bar-.5*hole-.12*p,.85-.1*bar)
# 10 acolchado
k=5;a=np.abs(np.sin((x+y)*np.pi*k));b=np.abs(np.sin((x-y)*np.pi*k));q=np.minimum(a,b);pu=np.sqrt(np.clip(q,0,1));st=(q<.09)*(np.sin((x-y)*T*k*9)*np.sin((x+y)*T*k*9)>-.05);w2=np.abs(np.sin(x*np.pi*110))*np.abs(np.sin(y*np.pi*110));add(g(pu,2)*9+w2*.5+st*1.,1,.42+.36*pu+.1*w2+.2*st,.9)
# 11 pólipos
d1,d2,_=cells(420,s=71);b=np.sqrt(np.clip(1-(d1*24)**2,0,1));h=sm(.016,.006,d1);add(g(b,.8)*5-h*3+fbm(2,2,50,s=72)*2,1,.5+.4*b-.35*h,.7)
# 12 fibra
fb=fbm(1.1,3,256,sy=.03,s=81);l2=fbm(1.8,2,30,sy=.1,s=82);add(fb*3.4+l2*4,1,.6+.26*fb+.2*l2,.55-.1*fb)
# 13 liso
s=scr(90,91,(10,70));b=fbm(2.2,2,60,s=92);add(b*.8-s*.5,1,.88+.08*b+.05*s,.3+.12*b-.08*s)
import os;os.makedirs('site/data',exist_ok=True);tot=0;pv=[]
for i,(h,a,r) in enumerate(L):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5;k=.55;q=np.sqrt(1+(dx*k)**2+(dy*k)**2);nx=-dx*k/q;ny=-dy*k/q;im=np.vstack([np.hstack([nx*.5+.5,ny*.5+.5]),np.hstack([a,r])]);im=np.uint8(np.clip(im*255,0,255));cv2.imwrite(f'site/data/m{i}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84]);tot+=os.path.getsize(f'site/data/m{i}.webp');lit=np.clip((nx*-.5+ny*-.5+.7/q)*a,0,1);pv.append(np.uint8(lit*255))
print(tot);cv2.imwrite('/tmp/mats.png',np.vstack([np.hstack([cv2.resize(p,(256,256),interpolation=cv2.INTER_AREA) for p in pv[j:j+7]]) for j in(0,7)]))
