# Iconos ilustrados y consola de la partida -> site/ui/{ico,cons,bossb,mring}.webp
import sys,base64;sys.path.insert(0,'/home/claude/bajamar/tools')
import re,numpy as np,cv2
from uiart import *
import shot
box={}
def js(pg): pg.wait_for_function('window.done');box['d']=pg.evaluate("document.getElementById('c').toDataURL()")
shot.run('tools/icons.html',None,300,300,js,500)
A=cv2.imdecode(np.frombuffer(base64.b64decode(box['d'].split(',')[1]),np.uint8),-1)[...,3].astype(float)/255
def js2(pg): pg.wait_for_function('window.done',timeout=90000);box['r']=pg.evaluate("document.getElementById('o').toDataURL()");box['k']=pg.evaluate('window.keys')
shot.run('tools/icr.html',None,300,300,js2,500)
RR=cv2.cvtColor(cv2.imdecode(np.frombuffer(base64.b64decode(box['r'].split(',')[1]),np.uint8),-1),cv2.COLOR_BGRA2RGBA).astype(float)/255
K='cleave,slam,spin,flicker,leap,harpoon,fan,rain,mine,arc,fire,nova,orb,ink,fish,turret,cry,dash,pot,sent,rod'.split(',')
# color de fondo, color de energía
P=dict(p=([.23,.10,.05],[1,.62,.28]),f=([.26,.06,.02],[1,.42,.08]),c=([.03,.13,.22],[.35,.85,1]),l=([.16,.11,.03],[1,.86,.3]),v=([.10,.04,.20],[.68,.38,1]),g=([.09,.13,.04],[.74,.92,.38]),r=([.22,.02,.02],[1,.25,.2]),s=([.07,.11,.13],[.75,.92,1]))
E=dict(cleave='p',slam='p',spin='s',flicker='v',leap='p',harpoon='s',fan='g',rain='s',mine='f',arc='l',fire='f',nova='c',orb='l',ink='v',fish='v',turret='g',cry='r',dash='s',pot='r',sent='l',rod='c')
AN=dict(cleave=-40,slam=90,spin=0,flicker=0,leap=-30,harpoon=-45,fan=90,rain=90,fire=90,fish=0,dash=0,arc=30,turret=90,cry=0,sent=135,rod=135)
def ico(i,k):
    N=256;m=A[:,i*256:i*256+256];rd=None
    if k in ('slam','leap','cry','mine','turret','rain','fan','sent','rod'): j=box['k'].index(k);rd=RR[:256,j*256:j*256+256];tr=RR[256:,j*256:j*256+256,:3].mean(2)*RR[256:,j*256:j*256+256,3];m=rd[...,3]
    bg,en=map(np.array,P[E[k]]);y,x=np.mgrid[0:N,0:N].astype(float);X,Y=(x-128)/128,(y-128)/128;R=np.hypot(X,Y);an=np.arctan2(Y,X)
    a=fbm(N,N,2.4,1,30,s=i*3+5);b=fbm(N,N,1.6,4,110,s=i*3+6);sw=fbm(N,N,2,2,40,s=i+90)
    # fondo pintado: humo del elemento, rayos desde el centro y viñeta
    c=bg*(.55+1.1*sm(-.8,1,a))[...,None]+en*.30*(sm(.9,.0,R)*sm(-.2,1,sw+.35*np.sin(an*3+R*5)))[...,None];c+=en*.12*(np.clip(np.sin(an*11+b*2.2),0,1)**3*sm(1.05,.25,R))[...,None]
    # estela de movimiento del motivo
    if k in AN:
        L=95;ker=np.zeros((2*L+1,2*L+1));t=np.radians(AN[k]);
        for j in range(L): ker[int(L+np.sin(t)*j),int(L+np.cos(t)*j)]=(1-j/L)
        st=cv2.filter2D(m,-1,cv2.GaussianBlur(ker,(0,0),1.2)/ker.sum());c+=en*(np.clip(st*1.9,0,1)*(.55+.45*b))[...,None]*.55
    gl=cv2.GaussianBlur(m,(0,0),15);gl2=cv2.GaussianBlur(m,(0,0),5);c+=en*gl[...,None]*.95+en*gl2[...,None]*.35
    # motivo: volumen forjado con filo claro y corazón de energía
    M=m>.5;dt=cv2.distanceTransform(M.astype(np.uint8),2,5);dt=cv2.GaussianBlur(dt,(0,0),1.1);mx=max(dt.max(),1);H=np.minimum(dt,15)*1.35+b*1.3
    al=np.array([.86,.80,.68])*(1-.0)+0*en;al=al*(.62+.38*sm(0,1,1-Y*.5+.3*a))[...,None];al=al*.62+en*.38;L1=light(H,al,np.full((N,N),.55),np.clip(.38+.12*b,.2,.8),amb=.22,emit=en*(sm(.25,1,dt/mx)*.55)[...,None])
    
    if rd is not None: q=rd[...,:3]/np.maximum(m[...,None],.02);q=np.clip(q,0,1);L1=np.clip(q*1.12+en*.10*sm(.2,.9,q.mean(2))[...,None],0,1)
    ol=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),3);c=c*(1-.78*ol[...,None]*(1-m[...,None]));tt=0 if rd is None else (tr*1.5+cv2.GaussianBlur(tr,(0,0),7)*1.6)[...,None]*(en*.8+.2);c=c+tt*.7;c=c/(1+.35*c);c=np.clip(c,0,1)**(1/1.6);ma=cv2.GaussianBlur(m,(0,0),.7)[...,None];c=c*(1-ma)+L1*ma
    if rd is not None: c=c+tt*.45*ma
    ed=np.zeros((N,N)) if rd is not None else np.clip(m-np.roll(np.roll(m,2,0),2,1),0,1);c+=ed[...,None]*.35*(en*.5+.5)
    # chispas y arañazos
    r=np.random.RandomState(i+3)
    for _ in range(26):
        px,py=r.randint(20,236,2);s=r.uniform(.8,2.6);c+=np.exp(-((x-px)**2+(y-py)**2)/(2*s*s))[...,None]*(en*.6+.4)*r.uniform(.3,.9)
    c*=(1-.62*sm(.55,1.02,R))[...,None];return cv2.resize(np.clip(c,0,1),(128,128),interpolation=cv2.INTER_AREA)
if 'nuevos' in sys.argv: # solo añade los dos últimos al atlas que ya hay, sin volver a pintar los demás
    V=cv2.cvtColor(cv2.imread('/home/claude/bajamar/site/ui/ico.webp'),cv2.COLOR_BGR2RGB)[:,:19*128].astype(float)/255;save('ico',np.hstack([V]+[ico(i,k) for i,k in enumerate(K) if i>18]),None,92);sys.exit()
if 'solo' not in sys.argv: save('ico',np.hstack([ico(i,k) for i,k in enumerate(K)]),None,86)
# ---------- consola: placa forjada que une los dos orbes ----------
def console():
    S=2;W,Hh=760*S,190*S;y,x=np.mgrid[0:Hh,0:W].astype(float);X=np.abs(x-W/2)/S;Y=y/S
    top=96-34*np.exp(-(X/62)**2)+6*np.cos(X/26)*np.exp(-((X-150)/60)**2)+8*sm(150,250,X);ORB=265;Ro=np.hypot(X-ORB,Y-98)
    d=np.minimum(Y-top,250-X);d=np.maximum(d,np.minimum(96-Ro,99));wing=np.minimum(26*np.clip(1-(X-330)/46,0,1)-np.abs(Y-(120+.35*(X-330)+7*np.sin((X-330)/9))),X-322);d=np.maximum(d,wing);hole=74-Ro;d=np.minimum(d,Ro-74);d=d*S;M=d>0
    H=band(d,0,11*S,8*S)+np.where(d>11*S,2.5*S+dome(d-11*S,10*S)*.4,0);
    # arquería ciega en la placa y garras de hierro que sujetan los orbes
    w=(Y-top-20);P=23;u=((X+P/2)%P)-P/2;ar=np.maximum(np.abs(u)-P*.36,0);arc=np.hypot(np.abs(u)+P*.22,np.minimum(w-15,0))-P*.58;ins=np.where(w<15,arc,np.abs(u)-P*.36);arch=(X<166)*(w>1)*(d>13*S);H-=S*5*sm(1.2,-1.2,ins)*arch;H+=S*2.6*np.exp(-((ins-1.6)/1.1)**2)*arch
    an=np.arctan2(Y-98,X-ORB);rim=np.exp(-((Ro-77)/2.6)**2);H+=rim*5*S
    for a0 in(-2.62,-1.95,-1.19,-.52,.35,2.79): da=np.abs((an-a0+np.pi)%(2*np.pi)-np.pi);k=(.17*np.clip((99-Ro)/26,0,1)**.7-da)/.17;H=np.where((k>0)&(Ro<97)&(Ro>69),np.maximum(H,(6+9*np.clip(k,0,1))*S),H)
    v,r,pit,a,b=corr(Hh,W,131,.8);gold=(rim>.3);alb=np.where(gold[...,None],IRON*2.0,IRON*1.35);v*=.4;r*=.55;alb=aged(alb,v,r,pit);H+=nd.gaussian_filter(b,1)*.6-pit*1.2
    for sx in(-1,1):
        for px in(188,):
            q=np.hypot(x/S-(W/2/S+sx*px),Y-140);Kk=q<7;H=np.where(Kk,H+dome((7-q)*S,7*S),H)
    c=light(H/1.6,alb,np.clip(1-v*.7-r*.8,.1,1),np.clip(.36+.35*v+.4*r+.1*b,.16,.95));al=nd.gaussian_filter(M.astype(float),1.2);ins=np.clip(1-(hole)/16,0,1)*(hole>0)*.8;out=nd.gaussian_filter(M.astype(float),9)*.75;a2=np.maximum(al,np.maximum(ins,out*(hole<=0))*(1-al));c=np.where(al[...,None]>.02,c*al[...,None]/np.maximum(a2[...,None],.01),0);im=cv2.resize(np.dstack([c,a2]),(W//2,Hh//2),interpolation=cv2.INTER_AREA);save('cons',im[...,:3],im[...,3],90)
console()
# ---------- marco del jefe: listón con cabezas en punta ----------
def bossbar():
    S=2;W,Hh=640*S,84*S;y,x=np.mgrid[0:Hh,0:W].astype(float);X=np.abs(x-W/2)/S;Y=y/S-42;d=np.minimum(19-np.abs(Y),262-X);cap=30*np.clip(1-(X-262)/52,0,1)**.8*(1+.25*np.cos((X-262)/6))-np.abs(Y);cap=np.where(X>244,cap,-9);mid=16*(1.6-np.hypot(X/15,(Y+20)/9));d=np.maximum(np.maximum(d,cap),mid);hole=np.minimum(9.5-np.abs(Y),248-X);d=np.where(hole>0,-hole,np.minimum(d,np.maximum(-hole,0)+99*0+np.where(hole>-60,-hole,60)));d=d*S;M=d>0;H=dome(d,9*S)*.8+fbm(Hh,W,1.7,8,60,s=155)*2.2*S;v,r,pit,a,b=corr(Hh,W,151,.8);alb=aged(np.ones((Hh,W,1))*IRON*1.7,v*.4,r*.5,pit);H+=nd.gaussian_filter(b,1)*.5-pit;c=light(H/1.5,alb,np.clip(1-v*.7-r*.6,.1,1),np.clip(.36+.35*v+.4*r,.16,.95));al=nd.gaussian_filter(M.astype(float),1);out=nd.gaussian_filter(M.astype(float),7)*.8*(hole<=0);a2=np.maximum(al,out*(1-al));c=np.where(al[...,None]>.02,c*al[...,None]/np.maximum(a2[...,None],.01),0);im=cv2.resize(np.dstack([c,a2]),(W//2,Hh//2),interpolation=cv2.INTER_AREA);save('bossb',im[...,:3],im[...,3],90)
bossbar()
# ---------- aro del minimapa con rosa de los vientos ----------
def mring():
    N=400;y,x=np.mgrid[0:N,0:N].astype(float);X,Y=x-N/2+.5,y-N/2+.5;R=np.hypot(X,Y);an=np.arctan2(Y,X);da=np.minimum.reduce([np.abs((an-q+np.pi)%(2*np.pi)-np.pi) for q in(0,np.pi/2,np.pi,-np.pi/2)]);out=172+26*np.clip(1-da/.13,0,1);inn=150-16*np.clip(1-da/.09,0,1);d=np.minimum(out-R,R-inn);M=d>0;H=band(d,0,9,7)+np.where(d>9,2+dome(d-9,6)*.3,0);tk=np.abs(((an*36/np.pi)%2)-1);H-=3*(tk>.8)*(d>8);v,r,pit,a,b=corr(N,N,171,.8);alb=aged(np.ones((N,N,1))*IRON*1.7,v*.4,r*.5,pit);H+=nd.gaussian_filter(b,1)*.4-pit*.8;c=light(H/1.2,alb,np.clip(1-v*.7-r*.6,.1,1),np.clip(.36+.35*v+.4*r,.16,.95));al=nd.gaussian_filter(M.astype(float),.8);ins=np.clip(1-(inn-R)/22,0,1)*(R<inn)*.7;out2=nd.gaussian_filter(M.astype(float),6)*.7*(R>150);a2=np.maximum(al,np.maximum(ins,out2)*(1-al));c=np.where(al[...,None]>.02,c*al[...,None]/np.maximum(a2[...,None],.01),0);im=cv2.resize(np.dstack([c,a2]),(200,200),interpolation=cv2.INTER_AREA);save('mring',im[...,:3],im[...,3],90)
mring()
