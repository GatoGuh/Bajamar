# Friso y orbes del HUD -> site/ui/h/{friso,cristal,sangre,tinta}.webp : python3 friso.py
import sys,base64;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,numpy as np,cv2
from talla import fbm,sm,pon
AN,AL,ORB=900,96,(89,37,29);src=open('/home/claude/bajamar/tools/friso.js').read();B={}
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons",timeout=90000);b=pg.evaluate("document.baseURI").rsplit("/",1)[0]+"/";s=src.replace("'./lib/","'"+b+"lib/").replace("'./src/","'"+b+"src/")
    B['f']=pg.evaluate("async([s,a,h,o])=>{const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));const m=await import(u);__g.loop=()=>{};return m.friso(__g.R.R,a,h,o)}",[s,AN,AL,list(ORB)])
shot.run('site/index.html',None,400,300,js,800)
im=cv2.imdecode(np.frombuffer(base64.b64decode(B['f'].split(',')[1]),np.uint8),-1);im=cv2.resize(im,(AN*2,AL*2),interpolation=cv2.INTER_AREA).astype(float)/255;H,W=im.shape[:2];y,x=np.mgrid[0:H,0:W].astype(float);X=np.abs(x-W/2)/2;Y=(H-y)/2;a=im[...,3];c=im[...,:3]
g=c.mean(2,keepdims=True);g=np.where(g>.26,.26+(g-.26)*.30,g)*.98;g=g*(1+.10*fbm(H,W,1.6,6,300,3)[...,None]);c=g*np.array([1.02,1.0,.97]);c=np.clip(c,0,1)*np.clip(.62+Y/120,.6,1.15)[...,None]   # hierro sin color, más oscuro al pie
fa=1-sm(205,430,X)*.85;so=cv2.GaussianBlur(a,(0,0),7)*.62;pie=np.clip(1-Y/26,0,1)**1.4*.72*fa;a2=np.maximum(a*fa,np.maximum(so*fa,pie)*(1-a*fa));pon('friso',np.dstack([c*(a*fa/np.maximum(a2,.01))[...,None],a2]),91)
# cristal: sombra de los bordes, reflejo de una ventana, contraluz y brillo. Encima del líquido
S=232;y,x=np.mgrid[0:S,0:S].astype(float);X=(x-S/2+.5)/(S/2);Y=(y-S/2+.5)/(S/2);R=np.hypot(X,Y);D=np.clip((1-R)*S/2+.5,0,1);K=np.zeros((S,S,3));A=np.zeros((S,S))
def capa(c,a):
    global K,A
    a=np.clip(a,0,1)*D;n=a+A*(1-a);K=(np.array(c[::-1])*a[...,None]+K*(A*(1-a))[...,None])/np.maximum(n,1e-4)[...,None];A=n
capa((.01,.008,.012),sm(.52,1.0,np.hypot(X+.05,Y+.10))**1.7*.94)
capa((.62,.70,.80),np.clip(1-np.abs(R-.955)/.035,0,1)*np.clip(.28-.6*Y-.35*X,.03,.55))
w=np.clip(1-np.abs(np.hypot(X-.02,Y-.02)-.76)/.13,0,1)**.8*sm(.30,.0,np.abs(np.arctan2(Y,X)+2.22)-.42);w*=1-.9*(np.abs(np.arctan2(Y,X)+2.14)<.022);capa((.96,.97,1.),w*.40)
capa((1.,.80,.58),np.clip(1-np.abs(R-.84)/.075,0,1)**1.5*sm(.55,.0,np.abs(np.arctan2(Y,X)-.90)-.12)*.42)
capa((1,1,1),np.exp(-(((X+.36)/.075)**2+((Y+.50)/.05)**2))*.92);pon('cristal',np.dstack([K,A]),94)
# líquidos: humo que se repite en horizontal, para desplazarlo sin costuras
def cic(s,b,lo,hi,h=128,w=256): return fbm(w,w,b,lo,hi,s)[:h]
for n,o,m,h in(('sangre',(.10,.004,.006),(.50,.028,.020),(.98,.24,.12)),('tinta',(.010,.018,.050),(.045,.115,.30),(.34,.60,.95))):
    a1=cic(11,2.6,1,14);b1=1-np.abs(cic(12,2.1,2,30))*3.4;b2=1-np.abs(cic(14,1.8,5,60))*3.6;t=np.linspace(1,0,128)[:,None];v=np.clip(.62*t+.18+a1*.55,0,1)[...,None];q=np.array(o)*(1-v)+np.array(m)*v;q=q+np.array(h)*(np.clip(b1,0,1)**3*.34+np.clip(b2,0,1)**5*.22)[...,None]*(.35+.65*t[...,None]);pon(n,np.clip(q[...,::-1],0,1)[...,:3],92)
