# Arte de «Hierro y sombra»: iconos tallados a cincel, filo de metal gastado, grano y engastes -> site/ui/h
# python3 talla.py [lamina.png]   Cada icono es una silueta; el relieve sale de la distancia al borde (corte en V, como a cincel).
import numpy as np,cv2,cairosvg,sys,math
from scipy import ndimage as nd
O='/home/claude/bajamar/site/ui/h/';N=256
def fbm(h,w,b=2,lo=2,hi=200,s=1):
    n=max(h,w);r=np.random.RandomState(s);f=np.fft.fft2(r.randn(n,n));k=np.fft.fftfreq(n)*n;ky,kx=np.meshgrid(k,k,indexing='ij');q=np.hypot(kx,ky);m=np.where((q>=lo)&(q<=hi),1/np.maximum(q,1)**(b/2),0);o=np.real(np.fft.ifft2(f*m));return (o/o.std()/2.6)[:h,:w]
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
P=lambda *L:'<path d="M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in L)+'Z"/>'
D=lambda d:f'<path fill-rule="evenodd" d="{d}"/>'
def ej(a,b): dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);u=(dx/l,dy/l);return lambda t,s:(a[0]+u[0]*t*l-u[1]*s,a[1]+u[1]*t*l+u[0]*s)
def hoja(a,b,w,pt=.16): f=ej(a,b);return P(f(0,-w*.8),f(1-pt,-w),f(1,0),f(1-pt,w),f(0,w*.8))
def vara(a,b,w): f=ej(a,b);return P(f(0,-w),f(1,-w),f(1,w),f(0,w))
def espada(pom,pt,w=5.5,g=.24,q=15):
    f=ej(pom,pt);l=math.hypot(pt[0]-pom[0],pt[1]-pom[1]);r=lambda t:t;c=f(0,0)
    return vara(f(.04,0),f(g,0),2.3)+f'<circle cx="{c[0]:.2f}" cy="{c[1]:.2f}" r="4.6"/>'+P(f(g-.028,-q),f(g+.012,-q*.95),f(g+.028,0),f(g+.012,q*.95),f(g-.028,q),f(g-.012,0))+hoja(f(g+.03,0),pt,w,.17)
def media(cx,cy,r,a0,a1,w,dx=0,dy=0,n=40):  # tajo: media luna afilada en las dos puntas
    A=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)];e=lambda i:w*math.sin(math.pi*(i/n)**.8)
    return P(*[(cx+math.cos(a)*(r+e(i)*.5),cy+math.sin(a)*(r+e(i)*.5)) for i,a in enumerate(A)],*[(cx+math.cos(a)*(r-e(i)*.5),cy+math.sin(a)*(r-e(i)*.5)) for i,a in reversed(list(enumerate(A)))])
def lanza(cola,pt,w=5.6,c=.27,pal=1.7): f=ej(cola,pt);return vara(cola,f(1-c,0),pal)+P(f(1-c-.02,-w*.5),f(1-c+.04,-w*1.05),f(1-c*.62,-w*.72),f(1,0),f(1-c*.62,w*.72),f(1-c+.04,w*1.05),f(1-c-.02,w*.5),f(1-c+.03,0))
def esq(x,b,h,w,t=0): return P((x-w,b),(x+t,b-h),(x+w,b))
def rayo(L,w): 
    n=len(L);a=[];b=[]
    for i,(x,y) in enumerate(L):
        p=L[max(0,i-1)];q=L[min(n-1,i+1)];dx,dy=q[0]-p[0],q[1]-p[1];l=math.hypot(dx,dy) or 1;k=w*(1-i/(n-1))**.6*(1 if i else .5);a.append((x-dy/l*k,y+dx/l*k));b.append((x+dy/l*k,y-dx/l*k))
    return P(*a,*b[::-1])
ro=lambda g,s:f'<g transform="rotate({g} 50 50)">{s}</g>'
pol=lambda r,a,cx=50,cy=50:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
llama=lambda k=1,x=50,y=92:f'<g transform="translate({x} {y}) scale({k})">'+D('M0 0C-20 -2-28 -17-24 -34C-22 -44-14 -50-13 -62C-6 -56-3 -50-3 -43C4 -52 5 -66-1 -80C16 -70 27 -50 25 -30C24 -12 15 -1 0 0ZM0 -8C8 -9 12 -16 11 -24C10 -31 5 -35 4 -41C-1 -34-10 -29-11 -20C-11 -13-7 -8 0 -8Z')+'</g>'
ala=lambda s:''.join(media(50+s*4,30+i*7,30-i*4,(200+i*4) if s<0 else (340-i*4),(110+i*3) if s<0 else (430-i*3),8-i*.6) for i in range(0))+''.join(hoja((50+s*(5+i*.6),58-i*7),(50+s*(44-i*7),40-i*10+ (6-i)*1.2),4.4-i*.25,.4) for i in range(5))
# capa: (svg, altura). La última manda donde se pisa.
M=dict(
 cleave=[(media(44,60,40,-100,35,17),.55),(espada((14,86),(84,16),6.4),1)],
 slam=[(esq(22,92,26,8,-8)+esq(37,93,17,7,-2)+esq(63,93,17,7,2)+esq(78,92,26,8,8),.8),(P((4,95),(18,90),(50,93),(82,90),(96,95)),.5),(espada((50,6),(50,90),7,.25,19),1)],
 spin=[(media(50,50,39,20,170,17)+media(50,50,39,200,350,17),.85),(espada((33,67),(69,31),4.6,.26,10),1)],
 flicker=[(espada((8,62),(56,14),3.6,.25,9),.35),(espada((20,75),(72,23),4.6,.25,11),.6),(espada((32,90),(92,30),6.2,.24,14),1)],
 leap=[(media(56,70,47,185,320,15),.6),(espada((70,20),(76,88),6,.27,14),1),(esq(58,95,16,6,-5)+esq(92,95,16,6,3),.7)],
 harpoon=[(D('M40 66C30 60 22 66 8 58C16 70 12 78 20 84C28 80 36 78 44 70Z'),.5),(lanza((8,92),(93,7),9,.33,2.6),1)],
 fan=[(ro(-52,lanza((50,92),(50,10),7,.4,1.8))+ro(52,lanza((50,92),(50,10),7,.4,1.8)),.6),(ro(-26,lanza((50,92),(50,6),7,.4,1.8))+ro(26,lanza((50,92),(50,6),7,.4,1.8)),.8),(lanza((50,95),(50,3),8,.4,2.2),1)],
 rain=[(lanza((30,4),(16,72),6.6,.36,1.9),.7),(lanza((86,6),(74,78),6.6,.36,1.9),.7),(lanza((60,2),(45,95),8.4,.34,2.4),1)],
 mine=[(D('M50 20C22 20 8 38 6 58L16 58C18 42 30 30 50 30C70 30 82 42 84 58L94 58C92 38 78 20 50 20Z')+D('M6 66C8 84 26 92 50 92C74 92 92 84 94 66L84 66C82 76 68 82 50 82C32 82 18 76 16 66Z'),.8),(''.join(P(pol(35,a-7,50,58),pol(35,a+7,50,58),pol(15,a,50,58)) for a in(200,226,253,287,314,340))+''.join(P(pol(33,a-7,50,56),pol(33,a+7,50,56),pol(14,a,50,58)) for a in(40,67,113,140)),1),('<circle cx="50" cy="60" r="7"/>',.8)],
 arc=[(rayo([(48,46),(66,50),(74,64),(92,66)],4)+rayo([(42,56),(26,62),(24,78),(10,88)],4),.7),(rayo([(70,3),(44,34),(58,40),(34,66),(48,70),(30,98)],8.5),1)],
 fire=[(hoja((40,58),(92,10),9,.5)+hoja((30,46),(58,3),7,.5)+hoja((54,68),(97,44),7,.5)+hoja((44,50),(80,2),5,.5)+hoja((50,62),(98,26),5,.5),.7),('<circle cx="36" cy="64" r="29"/>',1),(rayo([(20,52),(34,60),(30,72),(44,84)],3.4)+rayo([(34,60),(48,54),(56,60)],2.6),.1)],
 nova=[(''.join(hoja(pol(12,a),pol(33,a),5,.5) for a in range(30,390,60)),.6),(''.join(hoja(pol(9,a),pol(47,a),6.4,.34) for a in range(0,360,60)),1),('<circle cx="50" cy="50" r="9"/>',1)],
 orb=[(media(50,50,42,150,300,9)+media(50,50,42,330,480,9),.6),('<circle cx="50" cy="50" r="27"/>',1),(rayo([(38,34),(52,46),(44,54),(64,68)],4),.4)],
 ink=[(hoja((22,40),(16,82),5,.6)+hoja((40,50),(36,99),6,.6)+hoja((62,50),(64,92),5.4,.6)+hoja((80,40),(84,74),4.6,.6),.8),(D('M8 34C10 14 30 4 52 6C76 6 92 18 92 36C90 50 74 54 60 53C48 60 34 58 26 50C16 50 8 44 8 34Z'),1),(media(50,30,26,190,300,6)+media(52,32,14,10,120,4),.3)],
 fish=[(D('M4 34C22 26 36 32 46 46C52 40 58 38 64 40C70 20 82 12 97 10C90 20 92 28 84 38C80 46 74 52 72 58L90 60L74 68C66 80 50 82 36 74L16 88L24 68C30 60 34 58 36 54C28 44 16 40 4 34Z'),1)],
 turret=[(vara((50,40),(50,97),3.4)+vara((8,46),(92,46),3),.8),(D('M24 48L40 44L60 44L76 48L70 62L74 80L62 74L56 86L48 74L36 84L36 72L26 78L32 62Z'),.7),('<ellipse cx="50" cy="33" rx="12" ry="13"/>',.8),(D('M20 26C32 20 38 20 40 18L52 1L60 18C64 20 70 21 80 26C64 31 36 31 20 26Z'),1)],
 cry=[(media(52,40,41,32,140,3),.4),(D('M4 40C10 66 34 84 62 78L58 64C42 68 24 58 16 34Z'),.9),(D('M56 58C66 56 72 46 72 28L98 62C92 84 78 92 60 84Z'),1.1),(P((22,52),(31,46),(39,59),(31,67)),1.5),(P((2,30),(14,24),(19,36),(6,43)),1.3)],
 dash=[(media(30,56,34,130,235,9)+media(16,58,26,130,235,7),.5),(P((44,4),(72,8),(68,30),(46,28)),1),(P((45,31),(68,33),(66,50),(44,50)),.95),(P((43,53),(66,53),(74,66),(38,72)),.95),(D('M38 75L75 68L98 90L84 93L38 93Z'),1.05),(rayo([(62,80),(74,88),(97,92)],2.4),.4)],
 pot=[(P((41,3),(59,3),(57,14),(43,14)),.9),(D('M42 17L58 17L58 34C76 40 86 53 86 68C86 86 70 96 50 96C30 96 14 86 14 68C14 53 24 40 42 34ZM24 64C32 58 40 66 50 62C60 58 68 64 76 62C73 51 64 44 52 42L52 40L48 40L48 42C36 44 27 53 24 64Z'),1)],
 sent=[(ala(-1)+ala(1),.7),(lanza((50,97),(50,3),8.6,.42,2.6),1)],
 rod=[(vara((50,30),(50,97),2.8)+hoja((50,32),(50,8),4.6,.7),.8),(rayo([(92,4),(66,24),(74,34),(38,50),(62,60),(34,76),(46,82),(26,98)],6),1)],
 # ---- interfaz
 bolsa=[(D('M34 30C16 44 6 60 10 76C14 92 32 96 50 96C70 96 88 90 91 74C93 58 80 42 66 30Z'),1),(media(58,64,26,120,215,7)+media(40,60,24,-40,30,6),.45),(D('M36 24C30 14 24 12 22 6C34 8 38 4 46 6C54 2 62 8 78 4C74 14 68 16 64 24Z'),.8),(P((31,22),(69,22),(67,31),(33,31)),1.3),(vara((62,28),(70,48),2.4),1.2)],
 ajustes=[('<path fill-rule="evenodd" d="M'+' L'.join('%.1f %.1f'%pol(r,a) for k in range(10) for r,a in((36,k*36-10),(49,k*36-4),(49,k*36+4),(36,k*36+10)))+'Z M50 24 A26 26 0 1 0 50.1 24Z"/>',1),(''.join(vara((50,50),pol(28,a),3.4) for a in(-90,30,150))+'<circle cx="50" cy="50" r="9"/>',.9)],
 pueblo=[(P((8,95),(8,52),(26,30),(44,52),(44,95)),.7),(D('M38 95L38 40L62 12L86 40L86 95L70 95L70 74C70 62 54 62 54 74L54 95Z'),1),(vara((62,14),(62,1),1.8),.8)],
 cerrar=[(ro(45,P((43,2),(57,2),(56,10),(53,11),(53,72),(50,98),(47,72),(47,11),(44,10))),.75),(ro(-45,P((43,2),(57,2),(56,10),(53,11),(53,72),(50,98),(47,72),(47,11),(44,10))),1)],
 todo=[(P((8,44),(92,44),(92,90),(8,90)),.8),(D('M8 40C8 20 20 12 50 12C80 12 92 20 92 40Z'),.9),(P((22,12),(32,12),(32,90),(22,90))+P((68,12),(78,12),(78,90),(68,90))+P((42,36),(58,36),(58,56),(50,62),(42,56)),1.25)],
 arma=[(espada((14,88),(90,10),7,.25,17),1)],
 armadura=[(D('M28 8L40 14C44 20 56 20 60 14L72 8L94 24L84 46L78 42L76 66C76 80 64 90 50 96C36 90 24 80 24 66L22 42L16 46L6 24Z'),1),(P((47,30),(53,30),(53,90),(47,90)),1.2)],
 joya=[(D('M50 34A30 30 0 1 0 50.1 34ZM50 43A21 21 0 1 1 49.9 43Z'),.9),(P((36,22),(42,8),(58,8),(64,22),(50,40)),1.2)],
 contrato=[(D('M20 6L72 6L84 18L84 94L20 94Z'),.7),(P((30,24),(66,24),(66,29),(30,29))+P((30,38),(74,38),(74,43),(30,43))+P((30,52),(58,52),(58,57),(30,57)),.2),('<circle cx="62" cy="76" r="14"/>',1.2)],
 vacio=[(D('M50 30L70 50L50 70L30 50Z'),.6)],
)
# metal por elemento: siempre hierro; solo cambia un poco el tono
MET=dict(p=(.62,.60,.57),f=(.86,.44,.20),c=(.46,.60,.70),l=(.78,.68,.42),v=(.56,.48,.62),g=(.55,.56,.40),r=(.66,.28,.22))
E=dict(fire='f',mine='f',nova='c',arc='l',orb='l',ink='v',fish='v',turret='g',pot='r',sent='l',rod='c',flicker='v')
def ras(s): return cv2.resize(cv2.imdecode(np.frombuffer(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 112 112" width="{N*2}" height="{N*2}">{s}</svg>'.encode()),np.uint8),-1)[...,3],(N,N),interpolation=cv2.INTER_AREA).astype(float)/255
Lz=np.array([-.52,-.66,.54]);Lz/=np.linalg.norm(Lz)
def talla(k,i,met=None):
    H=np.zeros((N,N));A=np.zeros((N,N));so=np.ones((N,N))
    for s,h in M[k]:
        m=ras(s);d=nd.distance_transform_edt(m>.5);t=min(max(d.max(),1),30);bis=np.minimum(d,30)**.86*1.55;h1=(h*9+bis)*(m>.5);sh=np.roll(cv2.GaussianBlur(m,(0,0),4),(4,3),(0,1))*(1-m);so*=1-.72*sh;so=np.where(m>.5,1,so);H=np.where(m>.5,h1,H);A=np.maximum(A,m)
    r=fbm(N,N,2.2,4,30,i*7+3);ra=nd.gaussian_filter(np.random.RandomState(i).randn(N,N),(.7,7));ra/=ra.std();go=sm(.8,1.15,fbm(N,N,1.8,8,60,i*7+5));H=cv2.GaussianBlur(H,(0,0),1.0)+r*1.1+ra*.13-go*1.6
    gy,gx=np.gradient(H);n=np.stack([-gx*1.05,-gy*1.05,np.ones_like(H)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);d=np.clip(n@Lz,0,1);hv=Lz+[0,0,1];hv/=np.linalg.norm(hv);sp=np.clip(n@hv,0,1);con=np.clip(n@np.array([.62,.60,.12]),0,1)**2
    hue=np.clip((cv2.GaussianBlur(H,(0,0),7)-H)*.10,0,.7);me=np.array(met or MET[E.get(k,'p')]);a=me*.62*(1+.15*r)[...,None]*(1-.55*go)[...,None]
    c=a*(.055+1.25*d[...,None]**1.9*np.array([1.16,1.02,.88]))+(sp[...,None]**9*.20+sp[...,None]**60*.42)*(me*.55+np.array([.42,.40,.36]))+con[...,None]*np.array([.030,.050,.075])
    c*=(1-hue)[...,None];ed=np.clip(1-nd.distance_transform_edt(A>.5)/2.2,0,1)*(A>.5);c*=(1-.45*ed)[...,None]
    c*=so[...,None];Y=np.linspace(1.12,.72,N)[:,None,None];c=np.clip(c*Y,0,1)**(1/1.55);al=A;sm2=cv2.GaussianBlur(A,(0,0),7)*.8;a2=np.maximum(al,sm2*(1-al));c=c*(al/np.maximum(a2,.01))[...,None];return np.dstack([c[...,::-1],a2])
def pon(n,im,q=90): cv2.imwrite(O+n+'.webp',np.uint8(np.clip(im,0,1)*255),[cv2.IMWRITE_WEBP_QUALITY,q])
K='cleave,slam,spin,flicker,leap,harpoon,fan,rain,mine,arc,fire,nova,orb,ink,fish,turret,cry,dash,pot,sent,rod'.split(',');Ui='bolsa,ajustes,pueblo,cerrar,todo,arma,armadura,joya,contrato'.split(',')
red=lambda im,n:cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    T=[red(talla(k,i),144) for i,k in enumerate(K)];pon('talla',np.hstack(T));U=[red(talla(k,i+40),96) for i,k in enumerate(Ui)];pon('uso',np.hstack(U))
    # grano: casi negro, apenas visible
    g=fbm(256,256,.7,4,128,5)*.5+fbm(256,256,2,1,9,6)*.5;pon('grano',np.dstack([.052+g*.012,.050+g*.012,.054+g*.012]),92)
    # filo: una línea de metal gastado que se pierde a trozos (borde de 9 piezas, esquinas achaflanadas)
    S=144;y,x=np.mgrid[0:S,0:S].astype(float);d=np.minimum.reduce([x,y,S-1-x,S-1-y]);cx=np.minimum(x,S-1-x);cy=np.minimum(y,S-1-y);d=np.minimum(d,(cx+cy-13)*.72);w=fbm(S,S,1.6,2,40,9)
    li=np.clip(1.5-np.abs(d-3.2),0,1);br=np.clip(.62+w*.75,.10,1)*(1-.35*(y/S));c=np.array([.50,.56,.62])[None,None]*br[...,None];pon('filo',np.dstack([c,li*np.clip(.55+w*.9,.18,1)]),95)
    # engastes de los botones: disco y rombo hundidos, con su canto
    for n,f in(('aro',lambda X,Y:1-np.hypot(X,Y)),('rombo',lambda X,Y:(1-np.abs(X)-np.abs(Y))*.7071)):
        S=224;y,x=np.mgrid[0:S,0:S].astype(float);X=(x-S/2+.5)/(S/2-3);Y=(y-S/2+.5)/(S/2-3);d=f(X,Y)*(S/2-3);w=fbm(S,S,1.7,2,50,31);an=(-X*.5-Y*.8)/np.maximum(np.hypot(X,Y),.05)
        al=np.clip(d+.5,0,1);can=np.clip(1-np.abs(d-3)/2.1,0,1);dep=sm(4,40,d);fo=np.array([.030,.028,.030])[None,None]*(1.0+dep[...,None]*1.3+w[...,None]*.3);c=fo+can[...,None]*np.array([.30,.34,.38])*np.clip(.45+.75*an+w*.6,.10,1.35)[...,None];c+=(np.clip(1-np.abs(d-7)/2,0,1)*np.clip(-an,0,1))[...,None]*np.array([.07,.08,.09])
        pon(n,np.dstack([c,al*np.where(d<5,.92,.68)]),93)
    # ampolla partida: cerco de hierro forjado con cuatro uñas, tabique y sombra del cristal; y los dos líquidos
    S=252;y,x=np.mgrid[0:S,0:S].astype(float);X=(x-S/2+.5)/(S/2);Y=(y-S/2+.5)/(S/2);R=np.hypot(X,Y);A=np.arctan2(Y,X);r0=.752;u=np.zeros_like(R)
    for a0 in(-2.42,-.72,.72,2.42): da=np.abs((A-a0+np.pi)%(2*np.pi)-np.pi);u=np.maximum(u,np.clip(1-da/.20,0,1)**1.4)
    out=.835+u*.10;inn=r0+.012-u*.055;d=np.minimum(out-R,R-inn)*S/2;tb=(3.0*(.75+.5*np.abs(Y))-np.abs(x-S/2+.5))+np.where(R<.80,0,-99);d=np.maximum(d,tb);h=np.minimum(np.maximum(d,0),7)*1.5+fbm(S,S,1.7,5,70,41)*1.1;h=cv2.GaussianBlur(h,(0,0),.7);gy,gx=np.gradient(h);n=np.stack([-gx,-gy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);l=np.clip(n@Lz,0,1);hv=Lz+[0,0,1];hv/=np.linalg.norm(hv);sp=np.clip(n@hv,0,1)**18;c=np.array([.30,.32,.34])*(.05+1.1*l[...,None]**1.8)+sp[...,None]*.24;c=np.clip(c,0,1)**(1/1.5)
    al=np.clip(d+.5,0,1);vi=sm(.30,.80,R)**1.5*.86*(R<.82);gl=np.clip(1-np.hypot((X+.27)/.30,(Y+.44)/.15),0,1)**1.5*.34;ext=np.clip(1-(R-.80)/.2,0,1)*.45*(R>=.80);a2=np.maximum(vi,ext);aa=al+(1-al)*a2;cc=c*al[...,None];cc=cc/np.maximum(aa,.01)[...,None];cc=np.clip(cc+(gl*(1-al))[...,None]*np.array([.95,.97,1.]),0,1);aa=np.maximum(aa,gl*(1-al));pon('anillo',np.dstack([cc,aa]),93)
    W2,H2=192,204;L=[]
    for k,(o,m,b2) in enumerate((((.05,.05,.14),(.07,.08,.42),(.16,.26,.74)),((.12,.06,.04),(.34,.21,.12),(.58,.42,.27)))):
        f1=fbm(H2,W2,2.4,2,24,60+k);f2=1-np.abs(fbm(H2,W2,2.0,3,40,70+k))*3.2;t=np.linspace(1,0,H2)[:,None];v=np.clip(.40+.35*t+f1*.45,0,1)[...,None];q=np.array(o)*(1-v)+np.array(m)*v;q=q+np.array(b2)*np.clip(f2,0,1)[...,None]**3*.42;q[:7]=q[:7]*.4+np.array(b2)*.8;q[7:10]*=.75;L.append(q)
    pon('liquido',np.hstack(L),90)
    if len(sys.argv)>1:
        F=lambda im:np.uint8(np.clip(im[...,:3]*im[...,3:]+np.array([.06,.055,.06])*(1-im[...,3:]),0,1)*255);R1=np.hstack([F(t) for t in T[:11]]);R2=np.hstack([F(t) for t in T[11:]]+[np.full((144,144,3),14,np.uint8)]);R3=np.hstack([F(cv2.resize(u,(144,144))) for u in U]+[np.full((144,288,3),14,np.uint8)]);R4=np.hstack([F(red(t,44)) for t in T]+[F(red(t,24)) for t in U]and[np.pad(F(red(t,44)),((0,0),(0,8),(0,0))) for t in T]);Z=np.full((60,R1.shape[1],3),14,np.uint8);Z[8:52,:R4.shape[1]]=R4;cv2.imwrite(sys.argv[1],np.vstack([R1,R2,R3,Z]))
