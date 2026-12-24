# Arte de interfaz de Diezmo por mapa de alturas: logo, pergamino, lacre, cuero y hierro forjado -> site/ui
# Uso: python3 uiart.py [nombre ...]   (necesita /home/claude/w/gg8.ttf: Grenze Gotisch 800, sacada de site/ui/gg.woff2 con fontTools)
import numpy as np,cv2,sys
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
OUT='/home/claude/bajamar/site/ui/';FONT='/home/claude/w/gg8.ttf';rs=np.random.RandomState(4)
def fbm(h,w,b=2,lo=2,hi=200,sx=1,sy=1,s=1):
    n=max(h,w);r=np.random.RandomState(s);f=np.fft.fft2(r.randn(n,n));k=np.fft.fftfreq(n)*n;ky,kx=np.meshgrid(k,k,indexing='ij');q=np.hypot(kx*sx,ky*sy);m=np.where((q>=lo)&(q<=hi),1/np.maximum(q,1)**(b/2),0);o=np.real(np.fft.ifft2(f*m));o/=o.std()*2.6;return o[:h,:w]
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def light(H,alb,metal,rough,amb=.2,emit=None,ld=(-.45,-.62,.65)):
    gy,gx=np.gradient(H);n=np.stack([-gx,-gy,np.ones_like(H)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);l=np.array(ld)/np.linalg.norm(ld);d=np.clip(n@l,0,1);h=l+np.array([0,0,1.]);h/=np.linalg.norm(h);nh=np.clip(n@h,0,1);p=2/np.maximum(rough,.08)**2.2;sp=nh**p*(p+8)/40
    env=sm(-.9,.5,-n[...,1])[...,None]*np.array([.50,.52,.56])+sm(.1,.9,n[...,1])[...,None]*np.array([.36,.17,.08]);ao=np.clip(1-(nd.gaussian_filter(H,9)-H)*.055,.25,1.15)*np.clip(1-(nd.gaussian_filter(H,2.5)-H)*.10,.4,1.2)
    m=metal[...,None];c=alb*(amb*np.array([.86,.86,.95])+d[...,None]*np.array([1.18,1.0,.8])*1.05)*(1-m*.45)+(alb*m+.05*(1-m))*(sp[...,None]*np.array([1.2,1.05,.85])+env*1.15);c*=ao[...,None]
    if emit is not None:c=c+emit
    c=c/(1+.35*c);return np.clip(c*1.05,0,1)**(1/1.55)
def save(n,c,a=None,q=88):
    im=np.uint8(np.clip(c,0,1)*255)
    if a is not None:im=np.dstack([im,np.uint8(np.clip(a,0,1)*255)])
    Image.fromarray(im).save(OUT+n+'.webp',quality=q,method=6,exact=False);print(n,im.shape)
def half(c,a,W,H):return cv2.resize(np.dstack([c,a]),(W,H),interpolation=cv2.INTER_AREA)
def comp(c,al,extra):  # color solo donde hay materia; el resto es sombra negra
    a2=np.maximum(al,extra*(1-al));return np.where(al[...,None]>.02,c*al[...,None]/np.maximum(a2[...,None],.01),0),a2
GOLD=np.array([.40,.285,.135]);IRON=np.array([.115,.105,.10]);VERD=np.array([.085,.07,.06]);RUST=np.array([.26,.095,.035]);BONE=np.array([.62,.55,.42]);WAX=np.array([.235,.010,.012])
def corr(h,w,s,amt=.5):  # mugre, óxido y picado
    a=fbm(h,w,2.2,2,60,s=s);b=fbm(h,w,1.2,12,220,s=s+1);v=sm(.12,.75,a+b*.35)*amt;r=sm(.25,.8,fbm(h,w,2,3,70,s=s+2)+b*.3)*amt;pit=sm(.55,1.0,b);return v,r,pit,a,b
def aged(alb,v,r,pit):alb=alb*(1-v[...,None])+VERD*v[...,None];alb=alb*(1-r[...,None])+RUST*r[...,None];return alb*(1-.45*pit)[...,None]
def dome(d,w):return np.sqrt(np.clip(1-(1-np.clip(d/w,0,1))**2,0,1))*w
def band(d,a,b,h):t=np.clip((d-a)/(b-a),0,1);return np.sqrt(np.clip(1-(2*t-1)**2,0,1))*h*((d>a)&(d<b))
def grid(h,w):return np.mgrid[0:h,0:w].astype(float)
# ---------- lacre ----------
def crown(X,Y,s):  # corona rota: tres puntas, una caída
    u,v=X/s,Y/s;b=np.minimum(.16-np.abs(v-.42),.62-np.abs(u));pk=-9*np.ones_like(u)
    for c,h,w,t in((-.52,.62,.2,-.10),(0,.86,.24,0),(.5,.34,.2,.22)): q=(.30-v)/h;pk=np.maximum(pk,np.minimum(w*(1-q)-np.abs(u-c-t*q),np.minimum(q*h+.02,1)));pk=np.maximum(pk,.09-np.hypot(u-c-t,v-.30+h) if c<.4 else pk)
    return np.maximum(b,pk)*s
def seal(N,R,sd,mark=crown,ms=.60):
    y,x=grid(N,N);X,Y=x-N/2+.5,y-N/2+.5;r=np.hypot(X,Y);an=np.arctan2(Y,X);ed=R*(1.0+.038*np.sin(an*2+sd)+.034*np.sin(an*3+sd*1.7)+.026*np.sin(an*5+sd*2.1)+.012*np.sin(an*8+sd));d=ed-r;M=d>0
    H=dome(d,R*.24)*.95;ir=R*.72;H-=R*.085*sm(ir+R*.05,ir-R*.03,r);H+=R*.05*np.exp(-((r-ir*.90)/(R*.028))**2);dots=np.abs(((an*24/np.pi)%2)-1);H+=R*.03*sm(.55,.2,dots)*np.exp(-((r-ir*.80)/(R*.03))**2)
    if mark is not None:k=mark(X,Y,R*ms);H+=dome(np.clip(k,0,None),R*.075)*1.7
    H+=fbm(N,N,3.0,2,14,s=sd+7)*R*.035;H=nd.gaussian_filter(H,1.3);c=light(H*1.0,np.ones((N,N,1))*WAX*(1+.35*fbm(N,N,2,2,20,s=sd+9))[...,None],np.zeros((N,N)),np.full((N,N),.34),amb=.55,emit=WAX*.22*sm(R*.25,0,d)[...,None]);return c,nd.gaussian_filter(M.astype(float),.9),d
def sello():
    N=300;c,al,d=seal(N,118,2,None);sh=np.roll(nd.gaussian_filter((d>0).astype(float),9),(5,2),(0,1))*.8;c,a=comp(c,al,sh);im=half(c,a,150,150);save('sello',im[...,:3],im[...,3])
    N=400;c,al,d=seal(N,160,5);sh=np.roll(nd.gaussian_filter((d>0).astype(float),12),(7,3),(0,1))*.8;c,a=comp(c,al,sh);im=half(c,a,200,200);save('sello2',im[...,:3],im[...,3])
# ---------- logo: metal batido con la última décima parte cortada y sellada ----------
def logo():
    S=2;W,Hh=1600*S,860*S;f=ImageFont.truetype(FONT,430*S);im=Image.new('L',(W,Hh),0);d=ImageDraw.Draw(im);t='Diezmo';x=70*S;y0=60*S
    for ch in t:d.text((x,y0),ch,font=f,fill=255);x+=f.getlength(ch)+4*S
    A=np.asarray(im,float)/255;ys,xs=np.where(A>.5);L,Rr=xs.min(),xs.max();yy,xx=grid(Hh,W);cut=L+(Rr-L)*.9
    ln=(xx-cut)+(yy-ys.mean())*.30  # corte oblicuo
    dy,dx=19*S,17*S;B=np.roll(np.roll(np.where(ln>0,A,0),dy,0),dx,1);A=np.maximum(np.where(ln<-3*S,A,0),B)
    A=nd.gaussian_filter(A,1.1*S);M=A>.5;n1=fbm(Hh,W,1.6,20,420,s=11);n2=fbm(Hh,W,2.2,4,60,s=12);dt=nd.distance_transform_edt(M);bite=dt+n1*1.0*S-sm(1.05,1.5,n2)*6*S;M=(bite>1.0*S)&M;dt=nd.gaussian_filter(nd.distance_transform_edt(M),1.5*S);wb=17*S
    H=np.clip(dt/wb,0,1)*wb*1.2;inner=sm(wb,wb*1.2,dt);H-=inner*5*S;v,r,pit,a,b=corr(Hh,W,21,.9);ham=fbm(Hh,W,1.9,16,60,s=23);H+=nd.gaussian_filter(n1*1.2+b*.9,1.0*S)*S*(.35+1.4*inner)+ham*3.2*S*(.4+inner)-nd.gaussian_filter(pit,.8*S)*2*S*(.3+inner)
    alb=np.array([.52,.44,.31])*(1-.0*xx[...,None]);alb=aged(alb,np.clip(v*.7+inner*.42,0,.92),r*.45,pit);metal=np.clip(1-v*.5-r*.8-.25*inner,.1,1);rough=np.clip(.30+.3*v+.4*r+.1*b+.16*inner,.14,.95);c=light(H/1.1,alb,metal,rough*.85,amb=.17);al=nd.gaussian_filter(M.astype(float),.9*S)
    # el lacre une el corte, con una cinta
    cx=int(cut+4*S);cy=int(ys.max()+34*S);N=int(330*S);sc,sa,sd=seal(N,82*S,5);y1,x1=cy-N//2,cx-N//2;rib=np.zeros((Hh,W));q=Image.new('L',(W,Hh),0);qd=ImageDraw.Draw(q)
    for k,(ox,ex,ln2) in enumerate(((-26,-46,150),(20,40,118))):
        p=[(cx+(ox+(ex-ox)*u+10*np.sin(u*5+k))*S,cy+(40+ln2*u)*S) for u in np.linspace(0,1,24)];w=19*S;pl=[(a_-w,b_) for a_,b_ in p]+[(p[-1][0],p[-1][1]-22*S)]+[(a_+w,b_) for a_,b_ in p[::-1]];qd.polygon(pl,fill=255)
    rib=np.asarray(q,float)/255;rm=rib>.5;rh=np.sin((yy/S)*.09+xx/S*.03)*5*S+np.sin(xx/(3.2*S))*.8*S;rc=light(rh,np.ones((Hh,W,1))*np.array([.20,.018,.016]),np.zeros((Hh,W)),np.full((Hh,W),.7),amb=.3);ra=nd.gaussian_filter(rm.astype(float),1*S);c=c*(1-ra[...,None])+rc*ra[...,None];al=np.maximum(al,ra)
    sl=np.s_[y1:y1+N,x1:x1+N];sh=np.roll(nd.gaussian_filter(sa,9*S),(6*S,3*S),(0,1))*.7;c[sl]*=(1-sh*(1-sa))[...,None];c[sl]=c[sl]*(1-sa[...,None])+sc*sa[...,None];al[sl]=np.maximum(al[sl],sa)
    shd=np.roll(nd.gaussian_filter(al,13*S),(10*S,3*S),(0,1))*.9;c2,a2=comp(c,al,shd);ys,xs=np.where(a2>.03);im=np.dstack([c2,a2])[ys.min():ys.max(),xs.min():xs.max()];im=cv2.resize(im,(1000,int(1000*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA);save('logo',im[...,:3],im[...,3],90)
# ---------- pergamino ----------
def sheet(h,w,s):  # color sRGB de papel viejo que casa por los bordes
    a=fbm(h,w,2.4,1,24,s=s);b=fbm(h,w,1.7,6,120,s=s+1);f1=fbm(h,w,.9,20,256,sx=.25,s=s+2);f2=fbm(h,w,.9,20,256,sy=.25,s=s+3);k=.93+.055*a+.035*b+.022*(f1+f2);c=np.array([.835,.735,.545])*k[...,None];st=sm(.45,1.15,a+b*.4)[...,None];c=c*(1-.20*st*np.array([.55,.85,1.25]));fl=sm(.98,1.25,fbm(h,w,.6,60,256,s=s+4))[...,None];return np.clip(c*(1-.28*fl),0,1)
def papel():save('papel',sheet(512,512,71),None,80)
def hoja():  # 9 cortes: borde rasgado y quemado, hacia dentro transparente (el papel va debajo)
    N=720;y,x=grid(N,N);e=np.minimum(np.minimum(x,y),np.minimum(N-1-x,N-1-y));per=lambda t:5*np.sin(t*2*np.pi)+3*np.sin(t*2*np.pi*3+1)+1.2*np.sin(t*2*np.pi*11+2)+.9*np.sin(t*2*np.pi*23);B=96
    # el relieve del rasgado se repite en el tramo central para que el corte de 9 case
    s=np.where(np.minimum(x,N-1-x)<np.minimum(y,N-1-y),y,x);t=((s-B)/(N-2*B));n=fbm(N,N,1.1,20,300,s=33)*2.6;d=e-22-per(t)*.7-n;M=sm(-1,1.5,d);c=sheet(N,N,75)[:N,:N];burn=sm(30,0,d)[...,None];c=c*(1-burn*np.array([.22,.30,.38]));edge=np.exp(-((d-3)/3.0)**2)[...,None];c=c*(1-.25*edge)+.10*np.exp(-((d-7)/2.5)**2)[...,None]
    ink=np.exp(-((e-74+1.2*np.sin(s/19))/1.5)**2)+.8*np.exp(-((e-81+1.0*np.sin(s/23+2))/.9)**2);cn=np.minimum(np.minimum(np.hypot(x-77,y-77),np.hypot(x-N+78,y-77)),np.minimum(np.hypot(x-77,y-N+78),np.hypot(x-N+78,y-N+78)));k=np.clip(ink*(cn>17)+np.exp(-((cn-13)/1.6)**2)+(cn<5.5),0,1)*(.65+.35*sm(-.6,.4,fbm(N,N,1.4,8,160,s=38)));c=c*(1-k[...,None]*.80)+np.array([.36,.075,.045])*k[...,None]*.80
    al=M*sm(100,86,e);al=np.maximum(al,M*(e<86));sh=np.roll(nd.gaussian_filter((d>0).astype(float),11),(6,2),(0,1))*.75*(d<4);a=np.maximum(al,sh*(1-al));c=np.where(al[...,None]>.01,c*al[...,None]/np.maximum(a[...,None],.01),0);im=half(c,a,N//2,N//2);save('hoja',im[...,:3],im[...,3],90)
# ---------- cuero ----------
def cuero():
    N=512;a=cv2.imread('/home/claude/bajamar/site/data/m1.webp',0).astype(float)/255;nx,ny=a[:512,:512]*2-1,a[:512,512:]*2-1;al=a[512:,:512];s=fbm(N,N,2.4,1,30,s=71);l=np.clip(.62-nx*.24-ny*.30,0,1.6);c=np.array([.060,.026,.014])*(l*al*1.75)[...,None]*(1+.5*s)[...,None];save('skin',np.clip(c,0,1)**(1/1.9),None,74)
# ---------- botones ----------
def tag(n,base,sd,stitch):  # etiqueta de cuero cosida
    W,Hh=420,132;y,x=grid(Hh,W);cut=20;wob=1.6*np.sin(x/31+sd)+1.2*np.sin(x/13+sd*2)*(np.abs(y-Hh/2)>40)+fbm(Hh,W,1.4,10,120,s=sd)*1.6;dx=np.minimum(x-6,W-7-x);dy=np.minimum(y-6,Hh-7-y);d=np.minimum(np.minimum(dx,dy),(dx+dy-cut)/1.414)+wob;M=d>0;g=fbm(Hh,W,1.3,16,256,s=sd+3);H=dome(d,13)*.9+g*1.5*(d>3)
    q=np.minimum(np.minimum(dx,dy),(dx+dy-cut)/1.414)-17;s=np.where(dy<dx,x,y);st=(np.abs(q)<2.6)&(((s/13)%1)<.62);H=np.where(np.abs(q)<5,H-2.2*np.exp(-(q/3)**2),H)+st*3.0;alb=np.ones((Hh,W,1))*base*(1+.5*fbm(Hh,W,2,2,40,s=sd+5))[...,None];alb=np.where(st[...,None],stitch,alb);c=light(H/1.2,alb,np.zeros((Hh,W)),np.clip(.52+.12*g,.3,.9),amb=.32);al=nd.gaussian_filter(M.astype(float),.9);sh=np.roll(nd.gaussian_filter(M.astype(float),5),3,0)*.7;c,a=comp(c,al,sh);im=half(c,a,W//2,Hh//2);save(n,im[...,:3],im[...,3],90)
def wax(n,col,sd):  # barra de lacre vertido
    W,Hh=420,132;y,x=grid(Hh,W);X=np.abs(x-W/2);u=x/W*2*np.pi;top=9+2.2*np.sin(u*2+sd)+1.6*np.sin(u*5+sd*2);bot=Hh-12-2.6*np.sin(u*2+sd)-2.2*np.sin(u*3+sd*1.7)-1*np.sin(u*7);w0=W/2-9-2*np.sin(y/21+sd);d=np.minimum(np.minimum(y-top,bot-y),w0-X);cr=np.minimum(np.minimum(y-top,bot-y),w0-X);r0=34;cx=np.clip(r0-(w0-X),0,None);cy=np.clip(r0-np.minimum(y-top,bot-y),0,None);d=np.where((cx>0)&(cy>0),r0-np.hypot(cx,cy),d);M=d>0
    H=dome(d,20)*1.0;i=d-25;H-=5.5*sm(-3,2.5,i);H+=3.2*np.exp(-((i-6)/2.2)**2);H+=fbm(Hh,W,3,2,16,s=sd+4)*4;H=nd.gaussian_filter(H,1.3);c=light(H,np.ones((Hh,W,1))*col*(1+.4*fbm(Hh,W,2,2,24,s=sd+6))[...,None],np.zeros((Hh,W)),np.full((Hh,W),.34),amb=.55,emit=col*.22*sm(16,0,d)[...,None]);al=nd.gaussian_filter(M.astype(float),.9);sh=np.roll(nd.gaussian_filter(M.astype(float),6),4,0)*.75;c,a=comp(c,al,sh);im=half(c,a,W//2,Hh//2);save(n,im[...,:3],im[...,3],90)
# ---------- engastes de hierro ----------
def socket(n,N,kind,sd,teeth=8):
    y,x=grid(N,N);X,Y=x-N/2+.5,y-N/2+.5;R=np.hypot(X,Y);an=np.arctan2(Y,X);R0=N*.485;rw=N*(.095 if kind!='orb' else .085);ham=.010*np.cos(an*7+sd)+.008*np.cos(an*13+sd*2);d=R0*(1+ham)-R;H=dome(np.minimum(d,rw*1.02-d),rw*.42)*.85;M=(d>0)&(d<rw);H+=fbm(N,N,1.7,8,60,s=sd+9)*2.4
    for i in range(teeth):  # clavos de cabeza cuadrada
        a0=i*2*np.pi/teeth+np.pi/teeth;r1=R0-rw*.5;u=(X-np.cos(a0)*r1);v=(Y-np.sin(a0)*r1);p=u*np.cos(a0)+v*np.sin(a0);q=-u*np.sin(a0)+v*np.cos(a0);k=rw*.44-np.maximum(np.abs(p),np.abs(q));H=np.where(k>0,rw*.42+np.minimum(k,rw*.44)*.8,H);M|=k>0
    if kind=='orb':
        for a0 in(-np.pi/2,np.pi/2,0,np.pi):  # espinas hacia dentro
            da=np.abs((an-a0+np.pi)%(2*np.pi)-np.pi);w=.20*np.clip(1-(d-rw*.2)/(rw*2.3),0,1);K=(da<w)&(d>-2)&(d<rw*2.5);H=np.where(K,rw*.55*(1-da/np.maximum(w,1e-3))+2,H);M|=K
    v,r,pit,a,b=corr(N,N,sd,.75);alb=aged(np.ones((N,N,1))*IRON*1.75,v*.5,r*.55,pit);H+=nd.gaussian_filter(b,.9)*.4-pit*.7;c=light(H/1.2,alb,np.clip(.85-r*.7,.1,1),np.clip(.40+.2*v+.35*r+.1*b,.2,.95),amb=.26);al=nd.gaussian_filter(M.astype(float),.8);ins=np.clip(1-(d-rw)/(rw*1.1),0,1)*(d>=rw)*.75;c,a2=comp(c,al,ins);im=half(c,a2,N//2,N//2);save(n,im[...,:3],im[...,3],90)
def slot():
    N=192;y,x=grid(N,N);d=np.minimum(np.minimum(x,y),np.minimum(N-1-x,N-1-y))-2;v,r,pit,a,b=corr(N,N,61,.7);H=band(d,0,10,6)-np.clip(d-10,0,16)*.8*(d>10)+nd.gaussian_filter(b,1)*.5;w=np.sin(x*1.35)*np.sin(y*1.35)*.5;H+=w*(d>12)*.8;alb=np.where((d<10)[...,None],IRON*1.5,np.array([.055,.026,.018])*(1+.5*a)[...,None]);alb=aged(alb,v*.3,r*.5*(d<10),pit);c=light(H/1.2,alb,np.where(d<10,.8,0),np.clip(.5+.2*b,.25,.95),amb=.3);save('slot',cv2.resize(c,(96,96),interpolation=cv2.INTER_AREA),None,88)
def divider():  # rúbrica a pluma con un punto de lacre
    W,Hh=900,96;im=np.zeros((Hh,W));t=np.linspace(-1,1,5000);X=W/2+t*410;amp=(1-np.abs(t)**1.6);Y=Hh/2+np.sin(t*26)*15*amp*np.exp(-np.abs(np.abs(t)-.45)*2.2)+4*np.sin(t*3.1);w=1.0+3.4*np.abs(np.cos(t*26))**2*amp
    for a,b,c in zip(X,Y,w):cv2.circle(im,(int(a*8),int(b*8)),int(c*8*.5),1,-1,cv2.LINE_AA,3)
    a=nd.gaussian_filter(im,.7);c=np.ones((Hh,W,3))*np.array([.90,.82,.64]);sc,sa,_=seal(96,30,3,None);x0=W//2-48;c[:,x0:x0+96]=c[:,x0:x0+96]*(1-sa[...,None])+sc*sa[...,None];a[:,x0:x0+96]=np.maximum(a[:,x0:x0+96]*(1-sa),sa);sh=nd.gaussian_filter(a,4)*.8;c2,a2=comp(c,a,sh);o=half(c2,a2,W//2,Hh//2);save('div',o[...,:3],o[...,3])
def knob():
    N=200;c,al,d=seal(N,92,8,None);sh=(d>-8)*(1-al)*.5;c,a=comp(c,al,sh);im=half(c*.92,a,100,100);save('knob',im[...,:3],im[...,3])
ALL=dict(logo=logo,papel=papel,hoja=hoja,cuero=cuero,sello=sello,btn=lambda:tag('btn',np.array([.105,.045,.022]),41,np.array([.50,.38,.20])),btnp=lambda:wax('btnp',WAX,45),btnx=lambda:wax('btnx',np.array([.045,.035,.040]),52),ring=lambda:socket('ring',240,'s',51,8),orb=lambda:socket('orb',300,'orb',53,12),slot=slot,div=divider,knob=knob)
if __name__=='__main__':
    for k in(sys.argv[1:] or ALL):ALL[k]()
