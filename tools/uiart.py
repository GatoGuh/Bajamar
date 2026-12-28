# Logo del título por mapa de alturas -> site/ui/logo.webp ; el sello lo usa también appicon.py
# Uso: python3 uiart.py   (necesita /home/claude/w/gg8.ttf: Grenze Gotisch 800, sacada de site/ui/gg.woff2 con fontTools)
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
if __name__=='__main__': logo()
