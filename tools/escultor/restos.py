# Lo que quedaba con modelo pobre: el faro, los cascos y su aparejo, el espantapájaros, la piedra tallada (menhir, hito, frontón, cubierta de losas) y las costillas gigantes.
# Todo a escala real y con el detalle horneado (horno.py)
from casas import *
from rocas import tinte
TAU=2*np.pi
def pieza(n,c,px=1.,hondo=.06,largo=.5):
    p=Pieza(n,c,largo=largo)
    for q in p.c: q.px=getattr(q,'px',px);q.hondo=hondo;q.quita=None
    return p
def K(q,px): q.px=px;return q
giro=lambda x,z:(L(x,z),np.arctan2(x,z))
azar=lambda i,j=0:(np.sin(i*12.9898+j*78.233)*43758.5453)%1
GR=TAU/6
# ---- anillo de sillería: un sexto de vuelta, radio 2 m, cuatro hiladas (1,2 m). Encalado y desconchado
def an1(p,d): x,y,z=p.T;r,a=giro(x,z);return np.maximum(np.maximum(r-2.0,1.70-r),np.maximum((np.abs(a)-GR/2)*r,np.abs(y-.6)-.6))
def aju(p):
    x,y,z=p.T;r,a=giro(x,z);j=np.floor(y/.30);f=y/.30-j;u=(a/GR+.5)*3+.5*(j%2);w=azar(np.floor(u)%3,j);u=u+.10*(w-.5);i=np.floor(u);du=np.minimum(u-i,1-u+i)*GR/3*2;dv=np.minimum(f,1-f)*.30;return i%3,j,du,dv
def an2(p,d):
    i,j,du,dv=aju(p);r=azar(i,j+7);b=np.minimum(du,dv);borde=.5-.5*np.cos(np.clip((giro(p[:,0],p[:,2])[1]/GR+.5)*12,0,1)*np.pi);n=ruido(p,3.1,4,5);return d+.030*np.exp(-(b/.013)**2)+.018*sm(.05,.0,b)-.030*(r-.5)+.022*n*borde+.006*ruido(p,16,3,6)+.030*sm(.30,.42,ruido(p,2.3,3,9))*sm(.10,.03,b)
def cal2(P):  # dónde sigue la cal
    return sm(-.06,.02,ruido(P,1.5,5,31)+.30*sm(.02,.10,np.minimum(*aju(P)[2:]))-.16)
def c_an(P,N,ao,cx,cv):
    i,j,du,dv=aju(P);k=cal2(P);n=ruido(P,5,4,3);v=ruido(P*np.float32([6,.6,6]),1.6,3,4);pi=tono('#8d897e')[None]*(.62+.5*azar(i,j)+.35*n)[:,None];ca=tono('#d8d2c2')[None]*(1+.12*n-.30*sm(.05,.5,v))[:,None];c=mez(pi,ca,k);c=mez(c,tono('#4a4c36')[None],.6*sm(.16,.4,ruido(P,2.1,4,8)+.25*sm(.03,.0,dv)));return sal(c*(1+.4*sm(.45,.85,cx))[:,None]*(.20+.9*ao**1.15)[:,None],23,.9-.1*k)
anillo=pieza('fa_anillo',[C([(-1.06,-.03,1.40),(1.06,1.23,2.08)],.0115,150,[an1,an2],c_an,[0],pliegue=44)],px=1.,hondo=.07)
# ---- ménsulas del balcón: un sexto. Canes en ese, imposta y solado de losas (radio 1,45 → 2,05; 0,62 de alto)
def me1(p,d):
    x,y,z=p.T;r,a=giro(x,z);pared=np.maximum(np.maximum(r-1.45,1.15-r),np.abs(y-.31)-.31);im=np.maximum(np.maximum(r-(1.53+.05*sm(.02,.09,y)),1.15-r),np.abs(y-.055)-.055);los=np.maximum(np.maximum(r-2.05,1.10-r),np.abs(y-.555)-.065);t=GR/3;b=(a+GR/2)%t-t/2;t_=np.clip((y-.10)/.39,0,1);sal_=1.45+.52*(.5-.5*np.cos(np.pi*t_**1.25));can=np.maximum(np.maximum(np.abs(b)*r-.095,r-sal_),np.maximum(np.abs(y-.30)-.20,1.2-r));return np.maximum(np.minimum(np.minimum(pared,im),np.minimum(los,can)),(np.abs(a)-GR/2)*r)
def me2(p,d):
    x,y,z=p.T;r,a=giro(x,z);k=np.abs((a/GR*3+.5)%1-.5)*GR/3*r;d=d+np.where(y>.49,.018*np.exp(-(k/.008)**2),0)+.016*np.exp(-((y-.12)/.012)**2)+.012*np.exp(-((y-.485)/.01)**2)*(r>1.5);return d+.012*ruido(p,4,4,3)+.005*ruido(p,17,3,4)+.05*sm(.34,.5,ruido(p,3.1,3,9))*(r>1.93)
mensula=pieza('fa_mensula',[C([(-1.08,-.03,.95),(1.08,.66,2.12)],.011,260,[me1,me2],piedra('#a39e90','#57524a','#5a5c40',mu=.45,s=4,cl=1.7),[0],pliegue=36)],px=1.05,hondo=.06)
# ---- cúpula de cobre verde: gallones, costillas remachadas, alero con goterón y bola de ventilación (radio 1,12; 1,25 de alto)
def cu_r(y): return np.interp(y,[0,.05,.10,.12,.30,.52,.72,.86,.92,.98],[1.12,1.13,1.10,1.0,.93,.74,.47,.20,.13,.11])
def cp1(p,d):
    x,y,z=p.T;r,a=giro(x,z);g=np.abs((a/TAU*8+.5)%1-.5)*2;R=cu_r(y)*(1-.030*(1-g)**2*0+.0);cas=np.maximum((r-R)*.8,np.maximum(-y,y-.98));bola=elip(p,(0,1.06,0),(.125,.115,.125));agu=cono(p,(0,1.10,0),(0,1.30,0),.035,.008);return np.minimum(np.minimum(cas,bola),agu)
def cp2(p,d):
    x,y,z=p.T;r,a=giro(x,z);b=((a/TAU*8+.5)%1-.5)*TAU/8*r;q=(y>.115)&(y<.90);d=d-np.where(q,.034*sm(.040,.022,np.abs(b)),0);re=L(b,((y/.085)%1-.5)*.085)-.013;d=np.where(q&(np.abs(b)<.03),np.minimum(d,d-.012*sm(.004,-.004,re)),d);ch=np.abs(((y-.12)/.21)%1-.5);d=d+np.where(q,.010*sm(.46,.5,ch),0);return d+.012*ruido(p,3.4,3,2)-.018*sm(.25,.5,ruido(p,2.6,3,6))*q*0+.014*sm(.1,.5,ruido(p,2.6,3,6))*q+.003*ruido(p,20,2,4)
def c_cp(P,N,ao,cx,cv): x,y,z=P.T;n=ruido(P,3.2,4,3);v=ruido(P*np.float32([7,.7,7]),1.4,3,5);k=np.clip(sm(-.62,-.02,n+.4*cv-.40*cx+.25*v),0,1);c=mez(tono('#4e3324')[None],tono('#4d6c5e')[None],k);c=mez(c,tono('#7c988a')[None],.55*sm(.1,.5,v)*k);return sal(c*(1+.5*sm(.5,.9,cx))[:,None]*(.18+.9*ao**1.1)[:,None],31,.55+.25*k,.55*(1-.75*k))
cupula=pieza('fa_cupula',[C([(-1.18,-.03,-1.18),(1.18,1.34,1.18)],.0145,520,[cp1,cp2],c_cp,[0],pliegue=40)],px=.85,hondo=.06)
# ---- portada del faro: arco de dovelas, hoja de tablones con herrajes y dos escalones (1,9 de ancho, 2,75 de alto)
def ar_(x,y,R,y0): return np.where(y>y0,L(x,y-y0)-R,np.abs(x)-R)
def po1(p,d): x,y,z=p.T;o=ar_(x,y,.86,1.55);i=ar_(x,y,.54,1.55);m=np.maximum(np.maximum(o,-i),np.maximum(np.abs(z)-.30,-y));e=np.maximum(np.minimum(np.maximum(np.abs(y-.07)-.07,np.abs(z-.42)-.34),np.maximum(np.abs(y-.14)-.14,np.abs(z-.26)-.30)),np.abs(x)-.98);return np.minimum(m,e)
def po2(p,d):
    x,y,z=p.T;R=L(x,y-1.55);an=np.arctan2(x,y-1.55);du=np.where(y>1.55,np.abs((an/(np.pi/7)+.5)%1-.5)*np.pi/7*R,np.abs((y/.40)%1-.5)*.40);du=np.where(y>1.55,np.pi/14*R-du,.20-du);cl=(np.abs(an)<np.pi/14)&(y>1.55);return d+np.where(y>.29,.034*np.exp(-(du/.017)**2),0)-.035*sm(np.pi/14+.02,np.pi/14-.03,np.abs(an))*(y>1.55)+.012*ruido(p,4,4,5)+.005*ruido(p,17,3,6)+np.where(y<.3,.05*sm(.5,.0,np.abs(x))*sm(.0,.06,y%.14+.0)*0,0)
def ho1(p,d):
    x,y,z=p.T;h=np.maximum(ar_(x,y,.56,1.55),np.maximum(np.abs(z+.10)-.045,.10-y));u=np.abs((x/.18+.5)%1-.5)*.18;h=h+.020*np.exp(-(u/.007)**2);h=np.maximum(h,-9);return h+.004*sm(.05,.45,ruido(p*np.float32([1,.08,1]),22,3,3))
def hr1(p,d):
    x,y,z=p.T;b=np.minimum(np.abs(y-.62),np.abs(y-1.52))-.045;g=np.maximum(np.maximum(b,np.abs(x+.08)-.44),np.abs(z+.05)-.022);cl=np.minimum.reduce([elip(p,(x0,y0,-.03),(.024,.024,.022)) for x0 in(-.42,-.24,-.06,.12,.30) for y0 in(.62,1.52)]);an=np.maximum(np.abs(L(x-.36,y-1.05)-.075)-.014,np.abs(z+.025)-.016);return np.minimum(np.minimum(g,cl),an)+.003*ruido(p,18,3,2)
portada=pieza('fa_puerta',[C([(-1.02,-.03,-.34),(1.02,2.50,.80)],.0125,430,[po1,po2],piedra('#a8a294','#5a554b','#5c5e42',mu=.5,s=7,cl=1.7),[0],pliegue=36),C([(-.62,.06,-.18),(.62,2.16,-.02)],.0095,60,[ho1],ROB(12,'#5a4634','#231810'),[0],pliegue=40),C([(-.58,.5,-.09),(.44,1.62,.02)],.008,70,[hr1],hierro('#4a4442','#5a3420',3),[0],pliegue=40)],px=1.,hondo=.05)
# ---- costado de barco: tracas solapadas, cinta gruesa, clavos, un boquete astillado y las cuadernas asomando (4,2 de largo)
def cz(x,y): return -.95+1.05*np.sin(np.clip(y,-.2,3.4)*.60+.02)-.10*(x/2.1)**2*(1+.3*y)
def tz(p): x,y,z=p.T;q=y-.10*(x/2.1)**2;j=np.floor(q/.25);return j,q/.25-j
def bo(p): x,y,z=p.T;return 1-L((x-.75)/.62,(y-1.30)/.46)+.34*ruido(p*np.float32([.7,2.4,0]),1.7,3,5)
def alto(x): return 2.55-.30*np.sin(x*1.7+.5)-.55*sm(.9,2.1,x)+.0*x
def cs1(p,d): x,y,z=p.T;g=z-cz(x,y);h=np.maximum(np.maximum(np.abs(g)*.78-.055,np.abs(x)-2.1),np.maximum(-.12-y,(y-alto(x)-.10*ruido(p*np.float32([1,0,0]),3.4,2,3))*.8));return np.maximum(h,bo(p)*.30)
def cs2(p,d):
    x,y,z=p.T;j,f=tz(p);g=z-cz(x,y);r=azar(j,3);ro=azar(j,9);e=np.minimum(np.abs(x-(r*2-1)*1.2),np.abs(x-(r*2-1)*1.2+2.0*np.sign(r-.5)));fu=g>0;d=d-np.where(fu,.034*(1-f)-.014,0)+.020*np.exp(-(np.minimum(f,1-f)*.25/.008)**2)+.022*np.exp(-(e/.008)**2);cl=np.minimum(L(((x+2.1)%.7-.35)*1.,(f-.22)*.25),9)-.016;d=np.where(fu,np.minimum(d,d-.014*sm(.005,-.005,cl)),d);ci=np.maximum(np.abs(y-1.92-.10*(x/2.1)**2)-.095,np.abs(g-.09)-.075);ci=np.maximum(ci,np.abs(x)-2.12);ci=np.maximum(ci,bo(p)*.3-.05);return np.minimum(d,ci)+.006*sm(.0,.45,ruido(p*np.float32([.09,1,1]),20,3,4))+.012*ruido(p,2.6,3,8)
def cs3(p,d):
    x,y,z=p.T;o=np.full(len(p),9.,np.float32)
    for i,(x0,t) in enumerate(((-1.75,3.25),(-.95,2.9),(-.12,3.35),(.70,2.55),(1.50,2.75))): c=cz(np.float32(x0),y)-.17;w=.085-.018*sm(1.5,3.2,y);q=np.maximum(np.maximum(np.abs(x-x0-.03*np.sin(y*2+i))-w,np.abs(z-c)*.8-.10),np.maximum(-.14-y,(y-t-.14*ruido(p*np.float32([1,0,1]),13,2,i))*.7));o=np.minimum(o,q)
    return np.minimum(d,o+.010*ruido(p,5,3,6)+.004*ruido(p*np.float32([1,.1,1]),22,3,2)) if d is not None else o
def c_cs(P,N,ao,cx,cv):
    x,y,z=P.T;j,f=tz(P);g=z-cz(x,y);n=ruido(P*np.float32([.3,1,1]),5,4,3);fu=g>-.06;c=tono('#6a5442')[None]*(.62+.55*azar(j,3)+.5*n)[:,None];pi=sm(-.02,.12,n+.10+.30*ruido(P,1.5,3,7));c=mez(c,tono('#7a2c1e')[None]*(.8+.5*n)[:,None],pi*((j>=5)&(j<=6))*fu*.9);c=mez(c,tono('#b8ab8c')[None]*(.8+.5*n)[:,None],pi*(j==8)*fu*.75);c=mez(c,tono('#3e4a30')[None],.75*sm(.55,.0,y+.35*ruido(P,2.2,3,9)));c=mez(c,tono('#8e8878')[None],.4*sm(.1,.4,ruido(P,9,3,12))*sm(1.1,.3,y));return sal(c*(1+.6*sm(.45,.85,cx))[:,None]*(.17+.92*ao**1.15)[:,None],25,.85)
casco=pieza('ba_casco',[C([(-2.18,-.16,-1.45),(2.18,3.55,.45)],.0185,1150,[cs1,cs2,cs3],c_cs,[0,1,2],pliegue=36)],px=.80,hondo=.05,largo=.7)
# ---- palo partido: tronco con zunchos, cuñas y la punta astillada (4,6 m)
def pa1(p,d): x,y,z=p.T;R=.175-.012*y;R=np.where(y>4.05,R*(1-.55*np.abs(np.sin(np.arctan2(x,z)*3+1))*sm(4.05,4.6,y)),R);return np.maximum(L(x,z)-R,np.maximum(-.25-y,y-4.28-.30*ruido(p*np.float32([1,0,1]),11,2,3)))
def pa2(p,d): x,y,z=p.T;a=np.arctan2(x,z);return d+.012*sm(.05,.4,ruido(np.stack([np.cos(a)*1.1,y*.10,np.sin(a)*1.1],1).astype(np.float32),13,3,2))+.010*np.exp(-(ruido(p*np.float32([1,.2,1]),3.4,3,7)/.03)**2)
def pz1(p,d):
    x,y,z=p.T;r=L(x,z);o=np.full(len(p),9.,np.float32)
    for y0 in(.55,1.9,3.15,3.75): R=.175-.012*y0+.020;o=np.minimum(o,np.maximum(np.abs(r-R)-.016,np.abs(y-y0)-.042));o=np.minimum(o,caja(p,(0,y0,R+.02),(.035,.034,.03),.008))
    return o+.003*ruido(p,17,3,4)
palo=pieza('ba_palo',[C([(-.24,-.3,-.24),(.24,4.65,.24)],.0095,150,[pa1,pa2],ROB(5,'#6e5a46','#2e2218'),[0],pliegue=50),C([(-.25,.45,-.25),(.25,3.85,.28)],.0085,190,[pz1],hierro('#4a4442','#6a3c20',5),[0],pliegue=40)],px=.95)
# ---- vela rasgada colgada de su verga: 3,0 de ancho y hasta 2,3 de caída; paños cosidos, rizos, remiendos y jirones
def vz(x,y): t=np.clip(-y/2.2,0,1);return .12*np.sin(x*5.2+.6)*(.35+.9*t)+.05*np.sin(x*11+2+y*1.3)*(1-.5*t)+.34*np.sin(np.pi*np.clip(t*.85,0,1))*np.cos(x*.9)-.05*t
def vb(p): x,y,z=p.T;j=1.55-.55*np.abs(np.sin(x*2.1+.9))-.62*np.exp(-((x-.35)/.16)**2)-.5*np.exp(-((x+.95)/.10)**2)+.42*ruido(p*np.float32([1,.10,0]),4.5,3,4)+.45*(x<-.55);h=np.minimum(L((x+.42)/.20,(y+.95)/.13),L((x-.92)/.13,(y+.60)/.20))-1+.5*ruido(p*np.float32([1,1,0]),6,3,8);return np.maximum(-j-.15-y,-h*.12)
def ve1(p,d): x,y,z=p.T;g=z-vz(x,y);return np.maximum(np.maximum(np.abs(g)*.62-.0125,np.abs(x)-1.45-.02*np.sin(y*7)),np.maximum(y+.02*np.sin(x*21)**2,vb(p)*.7))
def ve2(p,d):
    x,y,z=p.T;s=np.abs((x/.48+.5)%1-.5)*.48;d=d-.006*sm(.022,.016,np.abs(s-.0))-.006*sm(.035,.028,np.abs(y+.06));pu=np.abs((y/.045)%1-.5);d=d+.004*(np.abs(np.abs(s)-.012)<.004)*(pu<.22);re=np.maximum(np.abs(x+1.0)-.17,np.abs(y+.62)-.15);d=d-.007*sm(.004,-.004,re)+.006*np.exp(-(re/.006)**2);return d+.0018*np.sin(x*190)*np.sin(y*190)+.005*ruido(p,7,3,3)
def c_ve(P,N,ao,cx,cv): x,y,z=P.T;n=ruido(P,1.8,4,3);n2=ruido(P*np.float32([3,.6,3]),2.6,3,6);re=np.maximum(np.abs(x+1.0)-.17,np.abs(y+.62)-.15);c=mez(tono('#b3a585')[None],tono('#6a5a42')[None],np.clip(.30-.7*n+.5*sm(.0,.5,n2)+.55*sm(-.9,-1.9,y),0,1));c=mez(c,tono('#7a6a4c')[None],.75*(re<0));c=mez(c,tono('#4a5038')[None],.45*sm(.15,.45,ruido(P,2.4,3,11)));return sal(c*(1+.35*sm(.5,.9,cx))[:,None]*(.25+.85*ao**1.1)[:,None],2,.95)
vela_=pieza('ba_vela',[C([(-1.52,-2.45,-.42),(1.52,.06,.62)],.0115,820,[ve1,ve2],c_ve,[0],pliegue=70)],px=.80,hondo=.03)
# ---- ancla de almirantazgo: caña facetada, cepo de roble zunchado, arganeo, uñas y costra de óxido (2,7 de alto)
def anc1(p,d):
    x,y,z=p.T;R=np.interp(y,[0,.3,1.6,2.35],[.115,.10,.080,.075]);ca=np.maximum(np.maximum(np.abs(x),np.abs(z))*.92+np.abs(np.abs(x)-np.abs(z))*0-R,np.abs(y-1.18)-1.20);ca=np.maximum(ca,(np.abs(x)+np.abs(z))*.707-R*1.08);t=np.linspace(-1,1,17);P_=[(1.05*np.sin(q*1.18),1.02-1.02*np.cos(q*1.18)+.02,0) for q in t];b=tubo(p,P_,[.055+.065*(1-abs(q))**.7 for q in t],.03);o=une(ca,b,.05)
    for s in(1,-1):
        q=gira(p-np.float32([s*.93,.66,0]),0,0,s*.72);u=np.maximum(np.maximum(np.abs(q[:,0]*1.)-.028,np.abs(q[:,1])-.21),np.abs(q[:,2])-.19*np.clip((.24-q[:,1])/.42,0,1)-.01);o=une(o,u,.03)
    return o
def anc2(p,d): x,y,z=p.T;ar=L(L(x,y-2.52)-.175,z)-.030;d=np.minimum(d,ar);d=np.minimum(d,cil(p,(0,2.33,0),.045,.13,2));return d+.012*ruido(p,6,4,3)+.012*sm(.1,.4,ruido(p,14,3,5))
def cep(p,d): x,y,z=p.T;w=.085-.030*(np.abs(z)/.95)**2;return np.maximum(np.maximum(np.abs(x)-w,np.abs(y-2.05)-w*1.15),np.abs(z)-.95)
def cez(p,d): x,y,z=p.T;q=L(np.maximum(np.abs(x)-.03,0),np.maximum(np.abs(y-2.05)-.04,0));return np.minimum.reduce([np.maximum(np.abs(q-.058+.012*(abs(z0)>.5))-.012,np.abs(z-z0)-.030) for z0 in(-.72,-.30,.30,.72)])
ancla=pieza('ba_ancla',[C([(-1.22,-.10,-.24),(1.22,2.78,.24)],.0125,420,[anc1,anc2],hierro('#4a4340','#7a4522',8),[0,1],pliegue=42),C([(-.13,1.9,-1.0),(.13,2.2,1.0)],.010,40,[cep,veta(31)],ROB(31,'#5e4a38','#2a1e14'),[0],pliegue=40),C([(-.13,1.9,-.8),(.13,2.2,.8)],.0085,110,[cez],hierro('#443e3c','#6a3c20',9),[0],pliegue=40)],px=.95)
# ---- espantapájaros: gabán podrido relleno de paja, saco cosido por cabeza y sombrero vencido; brazos en cruz (2,55 de alto)
def ga1(p,d):
    x,y,z=p.T;a=np.arctan2(x,z);w=np.interp(y,[.55,.95,1.25,1.50,1.62],[.40,.31,.235,.265,.13]);t=np.interp(y,[.55,.95,1.25,1.5,1.62],[.27,.22,.165,.16,.11]);pl=1+.085*np.sin(a*7+1.2*np.sin(y*4))*sm(1.35,.7,y);r=L(x/(w*pl),(z-.015)/(t*pl));bajo_=.62+.20*np.abs(np.sin(a*2.5+.7))+.13*ruido(np.stack([np.cos(a),0*a,np.sin(a)],1).astype(np.float32),4,3,3);cu=np.maximum((r-1)*t*.75,np.maximum(bajo_-y,y-1.62));o=cu
    for s_ in(1,-1):
        P_=[(s_*.16,1.49,0),(s_*.45,1.50,.01),(s_*.70,1.44,.02),(s_*.90,1.30,.03)];m=tubo(p,P_,[.135,.115,.120,.135],.03);co=s_*x-.86-.07*np.abs(np.sin(np.arctan2(y-1.33,z)*3+s_));o=une(o,np.maximum(m,co),.05)
    return np.maximum(o,-np.maximum(np.maximum(np.abs(x-.02-.25*(1.62-y)*.35)-.10*sm(1.62,1.05,y)*0-.055*np.clip(1.62-y,0,.5)*2.2,-z),np.maximum(1.05-y,y-9)))
def ga2(p,d):
    x,y,z=p.T;a=np.arctan2(x,z);ar=sm(.30,.5,np.abs(x));d=d+.012*np.sin(y*24+3*np.sin(x*6)+np.abs(x)*20)*(.25+.75*ar)*ruido(p,2.2,2,4).clip(-.2,.5)*1.8+.014*ruido(p,4.5,3,5);so=np.minimum(np.abs(y-.98-.03*np.sin(x*9)),9);b=np.maximum(np.abs(np.abs(x)-.15)-.055,np.abs(y-1.02)-.030);d=d-.013*sm(.006,-.004,b)*(z>0);re=np.maximum(np.abs(x+.17)-.07,np.abs(y-1.30)-.07);d=d-.009*sm(.004,-.004,re)*(z>0)+.006*np.exp(-(re/.005)**2)*(z>0);return d+.0022*np.sin(x*150+y*20)*np.sin(y*150)
def c_ga(P,N,ao,cx,cv): x,y,z=P.T;n=ruido(P,2.4,4,3);n2=ruido(P*np.float32([4,.7,4]),2.5,3,6);re=(np.maximum(np.abs(x+.17)-.07,np.abs(y-1.30)-.07)<0)&(z>0);c=mez(tono('#5a4a3c')[None],tono('#2e2620')[None],np.clip(.35-.6*n+.4*sm(0,.5,n2),0,1));c=mez(c,tono('#6e2a20')[None],.85*re);c=mez(c,tono('#8a7a62')[None],.45*sm(.45,.85,cx));c=mez(c,tono('#4a4c30')[None],.5*sm(.1,.45,ruido(P,3,3,9))*sm(1.1,.6,y));return sal(c*(.16+.92*ao**1.15)[:,None],2,.96)
def hd1(p,d): x,y,z=p.T;q=gira(p-np.float32([.01,1.83,.02]),.10,0,.16);b=elip(q,(0,.01,0),(.170,.205,.180));b=une(b,elip(q,(0,-.10,.02),(.135,.13,.145)),.06);cu=tubo(p,[(0,1.60,.0),(0,1.69,.01)],[.085,.075],.02);vu=np.maximum(np.abs(L(x,z)-.115)*.6-.018,np.abs(y-1.615+.02*np.sin(np.arctan2(x,z)*5))-.05);return np.minimum(une(b,cu,.04),vu)
def hd2(p,d):
    q=gira(p-np.float32([.01,1.83,.02]),.10,0,.16);x,y,z=q.T;fr=z>0;d=d+.010*np.sin(np.arctan2(x,z)*9+y*6)*sm(-.05,-.17,y)+.010*ruido(q,7,3,3)
    for s_ in(1,-1): d=np.where(fr,d+.045*sm(.040,.018,L((x-s_*.068),(y-.035)*1.0)),d);t=np.minimum(np.abs((x-s_*.068)+(y-.035)),np.abs((x-s_*.068)-(y-.035)))
    yb=-.085-.022*np.cos(x*16);d=np.where(fr&(np.abs(x)<.095),d+.030*np.exp(-((y-yb)/.010)**2),d);pt=np.abs(((x+.095)/.032)%1-.5)*.032;d=np.where(fr&(np.abs(x)<.105)&(np.abs(y-yb)<.032),d-.012*sm(.008,.003,pt),d);d=d+.010*np.exp(-((x-.012)/.005)**2)*(y>.03)*fr;return d+.0022*np.sin(p[:,0]*230)*np.sin(p[:,1]*230)
def c_hd(P,N,ao,cx,cv):
    q=gira(P-np.float32([.01,1.83,.02]),.10,0,.16);x,y,z=q.T;n=ruido(P,5,4,3);c=mez(tono('#a08a62')[None],tono('#5a4628')[None],np.clip(.35-.6*n+.5*cv,0,1));o=np.zeros(len(P))
    for s_ in(1,-1): o=np.maximum(o,sm(.040,.022,L(x-s_*.068,y-.035))*(z>0))
    yb=-.085-.022*np.cos(x*16);o=np.maximum(o,.9*np.exp(-((y-yb)/.012)**2)*(np.abs(x)<.10)*(z>0));c=mez(c,tono('#120b08')[None],o);c=mez(c,tono('#4a3018')[None],.5*sm(.1,.4,ruido(P*np.float32([3,.6,3]),3,3,8)));return sal(c*(.18+.92*ao**1.1)[:,None],2,.95)
def so1(p,d):
    q=gira(p-np.float32([.02,2.0,.0]),-.10,0,-.12);x,y,z=q.T;r=L(x,z);a=np.arctan2(x,z);on=.045*np.sin(a*2+.6)+.025*np.sin(a*5)-.10*(r-.15)*1.2;al_=np.maximum(np.abs(y-on*sm(.12,.33,r))*.8-.014,r-.345-.030*np.sin(a*3)-.02*np.sin(a*8));t=np.clip(y/.46,0,1);cx_=.16*sm(.45,1,t)*t;co=L(x-cx_,z)-(.178*(1-t)**.75+.012)*(1+.10*np.sin(y*30)*sm(.1,.2,y));co=np.maximum(co*.75,np.maximum(-y-.01,y-.47));return np.maximum(une(al_,co,.02),-np.maximum(L(x,z)-.14*(1-t),np.maximum(y-.12,-.2-y)))
def so2(p,d): q=gira(p-np.float32([.02,2.0,.0]),-.10,0,-.12);x,y,z=q.T;return d-.010*sm(.030,.024,np.abs(y-.055))*(L(x,z)<.2)+.010*ruido(p,6,4,3)+.022*sm(.32,.5,ruido(p,5,3,7))+.004*ruido(p,22,3,5)
def c_so(P,N,ao,cx,cv): q=gira(P-np.float32([.02,2.0,.0]),-.10,0,-.12);n=ruido(P,5,4,3);c=mez(tono('#4e3c2c')[None],tono('#241a14')[None],np.clip(.4-.7*n,0,1));c=mez(c,tono('#7a2a1c')[None],.8*sm(.030,.024,np.abs(q[:,1]-.055))*(L(q[:,0],q[:,2])<.2));c=mez(c,tono('#8a7658')[None],.5*sm(.5,.9,cx));return sal(c*(.18+.92*ao**1.1)[:,None],2,.9)
def pjs(p,d): # paja que se sale por puños, cuello y faldón
    o=np.full(len(p),9.,np.float32);R_=al(5)
    for (c0,di,n_,l,ab) in(((.84,1.33,.03),(1,-.42,0),13,.24,.42),((-.84,1.33,.03),(-1,-.42,0),13,.24,.42),((0,.84,.0),(0,-1,0),20,.26,.55),((.03,1.62,.08),(.1,.2,1),7,.13,.7),((.02,1.10,.12),(.05,-.6,1),6,.15,.6)):
        di=np.float32(di)/np.linalg.norm(di)
        for i in range(n_):
            v=di+R_.normal(size=3)*ab*.5;v/=np.linalg.norm(v);a=np.float32(c0)+R_.normal(size=3)*np.float32([.03,.03,.035])*(3.0 if n_==20 else 1.);o=np.minimum(o,cono(p,a-v*.05,a+v*l*R_.uniform(.7,1.15),.013,.005))
    return o
c_pjs=lambda P,N,ao,cx,cv:sal(mez(tono('#b8994f')[None],tono('#5e4722')[None],np.clip(.4+.9*ruido(P,14,3,3),0,1))*(.3+.8*ao)[:,None],30,.95)
def cr1(p,d): return np.minimum(caja(p,(0,.80,-.02),(.052,1.0,.045),.01),caja(gira(p,0,0,-.03,(0,1.50,-.03)),(0,1.50,-.03),(1.05,.042,.036),.01))
espanta=pieza('es_panta',[K(C([(-1.0,.42,-.46),(1.0,1.70,.46)],.0095,430,[ga1,ga2],c_ga,[0],pliegue=60),1.15),K(C([(-.24,1.52,-.24),(.24,2.08,.26)],.0065,210,[hd1,hd2],c_hd,[0],pliegue=60),2.1),K(C([(-.42,1.80,-.42),(.44,2.52,.42)],.0078,230,[so1,so2],c_so,[0],pliegue=50),1.3),K(C([(-1.22,.40,-.40),(1.22,1.80,.40)],.0085,330,[pjs],c_pjs,[0],pliegue=60),.6),K(C([(-1.10,-.24,-.12),(1.10,1.84,.08)],.0095,70,[cr1,veta(41)],ROB(41,'#6a5642','#2e2218'),[0],pliegue=40),.8)],hondo=.04)
# ---- piedra hincada: losa partida con tres espirales, cazoletas y líquenes (2,55 de alto)
def hom(p,d):
    x,y,z=p.T;w=np.interp(y,[-.2,.5,1.4,2.1,2.6],[.50,.52,.46,.36,.20])+.03*np.sin(y*3.1);cx_=.05*np.sin(y*1.3);t=np.interp(y,[-.2,1.0,2.5],[.255,.215,.13]);d=np.maximum(np.maximum(np.abs(x-cx_)-w,np.abs(z+.02*y)-t)*.92,np.maximum(-.2-y,.86*y+.42*x-2.12));return np.maximum(d,(np.abs(x-cx_)/w+np.abs(z)/t-1.62)*.16)
def esp(x,y,c,R,s=1,v=3.2): x=(x-c[0])*s;y=y-c[1];r=L(x,y);a=np.arctan2(y,x)/TAU;k=r/R*v-a;return np.where(r<R,np.abs((k+.5)%1-.5)*R/v,9.)
def gra(p): x,y,z=p.T;return np.minimum.reduce([esp(x,y,(.02,1.62),.215,1),esp(x,y,(-.17,1.17),.19,-1),esp(x,y,(.21,1.12),.17,1)])
def ho2(p,d):
    x,y,z=p.T;n=ruido(p,1.6,4,3);d=d+.050*n+.020*ruido(p,5,4,4)+.006*ruido(p,18,3,6);l=ruido(p*np.float32([.4,3.4,.6]),2.2,3,8);d=d+.022*sm(.18,.26,l)*(np.abs(z)<.5);f=z>0;d=d+np.where(f,.020*sm(.017,.005,gra(p)),0);cz_=np.minimum.reduce([L(x-a,y-b) for a,b in((-.28,1.46),(.30,1.42),(.02,.86),(-.12,.80),(.16,.80))]);return d+np.where(f,.022*sm(.034,.010,cz_),0)
menhir=pieza('me_menhir',[C([(-.62,-.24,-.34),(.66,2.72,.34)],.0125,280,[hom,ho2],tinte(4,.62,23),[0],pliegue=44)],px=1.05,hondo=.10)
# ---- mojón del camino: cabeza redonda, faja labrada, la mano que señala y las leguas (1,35 de alto)
def mo1(p,d): x,y,z=p.T;w=.29-.03*y;b=np.maximum(np.where(y>1.02,L(x,y-1.02)-w,np.abs(x)-w),np.maximum(np.abs(z)-.165+.02*y,-.15-y));z0=np.maximum(np.maximum(np.abs(x)-.36,np.abs(z)-.235),np.maximum(y-.20-.0*x,-.15-y));return np.minimum(b,z0)
def mo2(p,d):
    x,y,z=p.T;f=z>0;w=.29-.03*y;bo_=np.where(y>1.02,w-L(x,y-1.02),w-np.abs(x));d=d+np.where(f&(y>.26),.016*np.exp(-((bo_-.045)/.009)**2),0);s_=np.minimum.reduce([np.maximum(np.abs(np.abs(x-a)*k-(y-.60+.085)*.30*(k==1))-.010,np.abs(y-.60)-.085) if t=='V' else np.maximum(np.abs(x-a)-.011,np.abs(y-.60)-.085) for a,t,k in((-.09,'V',1),(.035,'I',1),(.095,'I',1))]);fl=np.minimum(np.maximum(np.abs(y-.90)-.018,np.abs(x+.01)-.13),np.maximum(np.abs(np.abs(y-.90)-(.145-x)*.9)-.016,np.abs(x-.10)-.05));lu=np.abs(L(x,y-1.09)-.075)-.011;g=np.minimum(np.minimum(s_,fl),lu);d=d+np.where(f,.016*sm(.005,-.005,g),0);return d+.016*ruido(p,3.5,4,3)+.005*ruido(p,17,3,4)+.05*sm(.34,.5,ruido(p,2.8,3,9))*sm(.03,.0,bo_)
hito=pieza('me_hito',[C([(-.40,-.16,-.27),(.40,1.36,.27)],.0085,210,[mo1,mo2],tinte(9,.55,23),[0],pliegue=40)],px=1.35,hondo=.06)
# ---- frontón de panteón: molduras, dentículos y en el tímpano un reloj de arena con alas (3,1 de ancho, 0,95 de alto)
PA=.52
def fr(p): x,y,z=p.T;return (1.55-np.abs(x))*np.sin(np.arctan(PA))-(y-.16)*np.cos(np.arctan(PA))  # hacia dentro del faldón
def fr1(p,d): x,y,z=p.T;q=fr(p);s0=.02+.17*sm(.0,.02,.14-y)*(y<.145)+.0;pr=np.where(y<.16,np.interp(y,[0,.04,.05,.10,.11,.16],[.09,.09,.14,.16,.20,.20]),np.where(q<.13,np.interp(q,[0,.05,.06,.13],[.20,.17,.12,.09]),.015));return np.maximum(np.maximum((z-pr)*.7,-.12-z),np.maximum(np.maximum(-y,np.abs(x)-1.55),np.where(y>.16,-q,-9)))
def fr2(p,d):
    x,y,z=p.T;q=fr(p);de=(np.abs(((x/.105)%1)-.5)<.27)&(y>.055)&(y<.10);d=d+np.where((y>.055)&(y<.10)&~de,.035,0);u=np.abs(x);v=y-.44
    re=np.maximum(np.maximum(u-.022-.085*np.abs(v)/.13,np.abs(v)-.14),-9);re=np.minimum(re,np.maximum(u-.125,np.abs(np.abs(v)-.15)-.018))
    al_=np.full(len(p),9.,np.float32)
    for i in range(5): a0=.22-.17*i;L_=.62-.075*i;cu=np.cos(a0);se=np.sin(a0);X=(u-.10)*cu+(v+.02+.028*i)*se;Y=-(u-.10)*se+(v+.02+.028*i)*cu;al_=np.minimum(al_,np.maximum(np.abs(Y-.05*np.sin(np.clip(X/L_,0,1)*np.pi))-.036*np.sqrt(np.clip(1-(X/L_)**4,0,1)),np.maximum(-X,X-L_)))
    rl=np.minimum(re,al_);d=d-np.where(q>.13,.050*sm(.012,-.022,rl)-.016*np.exp(-((al_+.004)/.006)**2)*(re>0),0);return d+.014*ruido(p,3.2,4,3)+.005*ruido(p,16,3,4)+.05*sm(.36,.5,ruido(p,2.5,3,9))*sm(.05,.0,q)
fronton=pieza('pa_fronton',[C([(-1.62,-.03,-.16),(1.62,1.02,.26)],.0118,300,[fr1,fr2],tinte(12,.5,23),[0],pliegue=34)],px=1.0,hondo=.06)
fronton.c[0].quita=frente
# ---- cubierta de losas solapadas con su tapajuntas: faldón de 1,55 de ancho × 1,85 de pendiente (y sube, z sale)
def lo1(p,d): x,y,z=p.T;f=(y/.46)%1;h=.10+.05*(1-f);return np.maximum(np.maximum((z-h)*.85,-.05-z),np.maximum(np.abs(x)-.775,np.maximum(-y,y-1.85)))
def lo2(p,d): x,y,z=p.T;j=np.floor(y/.46);f=y/.46-j;u=x/.775*1.5+.5*(j%2)+.5;i=np.floor(u);k=np.minimum(u-i,1-u+i)*.517;r=azar(i%3,j+3);d=d-.030*(r-.5)+.032*np.exp(-(k/.010)**2)+.026*sm(.07,.0,f)*(r>.4)*sm(.1,.0,k)*2;return d+.018*ruido(p,3,4,5)+.006*ruido(p,15,3,6)+.022*np.exp(-(ruido(p,1.9,3,12)/.012)**2)*(r>.55)
losas=pieza('pa_losas',[C([(-.80,-.03,-.07),(.80,1.90,.24)],.0125,90,[lo1,lo2],tinte(14,.75,23),[0,1],pliegue=30)],px=.95,hondo=.05)
losas.c[0].quita=frente
# ---- costilla de gigante: sección plana, canal por dentro, cabeza articular, punta partida y roída (3,2 de alto; arranca en 0 y se curva hacia +z)
CO=[(0,-.25,-.10),(0,.15,-.02),(0,.75,-.16),(0,1.45,-.12),(0,2.15,.20),(0,2.70,.72),(0,2.98,1.28)]
def co1(p,d): q=p*np.float32([.72,1,1]);P_=[(a*.72,b,c) for a,b,c in CO];d=tubo(q,P_,[.155,.115,.105,.105,.095,.080,.055],.04);d=une(d,elip(p,(0,-.05,-.12),(.23,.17,.20)),.09);return une(d,elip(p,(0,.12,-.24),(.12,.10,.13)),.07)
def co2(p,d): x,y,z=p.T;d=np.maximum(d,(.25*y+z-1.93+.16*ruido(p,6,3,4))*.8);g=np.exp(-(x/.022)**2);return d+.020*sm(.10,.45,ruido(p*np.float32([1,.12,.12]),13,3,3))+.012*ruido(p,4,4,5)+.030*sm(.30,.45,ruido(p,5.5,3,7))*(sm(.3,.0,y)+sm(2.4,2.9,y))+.010*np.exp(-(ruido(p*np.float32([1,.25,.25]),3.0,3,9)/.015)**2)
def c_co(P,N,ao,cx,cv): x,y,z=P.T;n=ruido(P,3,4,3);c=mez(tono('#c9b994')[None],tono('#7a6444')[None],np.clip(.30-.6*n+.6*cv+.5*sm(.5,-.1,y),0,1));c=mez(c,tono('#5a5a36')[None],.6*sm(.1,.42,ruido(P,2.0,4,8)+.3*sm(.7,.0,y)));return sal(c*(1+.25*sm(.45,.85,cx))[:,None]*(.20+.9*ao**1.15)[:,None],5,.75)
costilla=pieza('os_costilla',[C([(-.26,-.32,-.42),(.26,3.14,1.50)],.0125,210,[co1,co2],c_co,[0],pliegue=70)],px=.85,hondo=.06)
# ---- luna muerta del planetario: cráteres, mares y una grieta (radio 0,30)
def lu1(p,d): return np.linalg.norm(p,axis=1)-.30
def lu2(p,d):
    u=p/np.maximum(np.linalg.norm(p,axis=1,keepdims=True),1e-6);R_=al(11)
    for i in range(26): c=R_.normal(size=3);c/=np.linalg.norm(c);r=.05+.26*R_.uniform()**2.5;a=np.arccos(np.clip(u@np.float32(c),-1,1))/r;d=d+.95*r*(.16*sm(1,.55,a)-.10*np.exp(-((a-1.05)/.16)**2)*(.6+.4*(i%2)))*.55
    return d+.006*ruido(p,8,4,3)+.012*np.exp(-(ruido(p,3.2,2,5)/.02)**2)
def c_lu(P,N,ao,cx,cv): n=ruido(P,5,4,3);c=mez(tono('#f0dcae')[None],tono('#8a7450')[None],np.clip(.35-1.1*n+.5*cv,0,1));return sal(c*(.2+.95*ao**1.6)[:,None],23,.7,gl=.55)
luna=pieza('lu_luna',[C([(-.34,-.34,-.34),(.34,.34,.34)],.0068,180,[lu1,lu2],c_lu,[0],pliegue=80)],px=1.6,hondo=.04)
PIEZAS=[anillo,mensula,cupula,portada,casco,palo,vela_,ancla,espanta,menhir,hito,fronton,losas,costilla,luna]
