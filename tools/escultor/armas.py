# Lo que lanza el héroe, a lo largo de z con la punta hacia +z. Se esculpe a escala 4 (es muy fino) y se estampa a .25
from base import *
E4=4.
esc=lambda f:(lambda p,d:f(p/E4,None if d is None else d/E4)*E4)
B4=lambda a,b:[tuple(v*E4 for v in a),tuple(v*E4 for v in b)]
lam=lambda x,g:np.abs(x)-g
def poli(u,v,P): # distancia con signo a un polígono en el plano u,v
    P=np.float32(P);d=np.full(len(u),1e9);s=np.ones(len(u))
    for i in range(len(P)):
        a,b=P[i],P[i-1];e=b-a;wx,wy=u-a[0],v-a[1];t=np.clip((wx*e[0]+wy*e[1])/(e@e),0,1);d=np.minimum(d,(wx-e[0]*t)**2+(wy-e[1]*t)**2);c1=v>=a[1];c2=v<b[1];c3=e[0]*wy>e[1]*wx;f=(c1&c2&c3)|(~c1&~c2&~c3);s=np.where(f,-s,s)
    return s*np.sqrt(d)
# ---- Pararrayos: varilla de hierro retorcida de un campanario, bola de latón, volutas y veleta de flecha
def ra1(p,d): # barra cuadrada retorcida que acaba en aguja
    x,y,z=p.T;a=z*15*(z<.62);c,s=np.cos(a),np.sin(a);u=x*c-y*s;v=x*s+y*c;r=.024*np.clip((1.30-z)/.55,.12,1)+0*z;q=np.maximum(np.abs(u),np.abs(v))*.86+L(u,v)*.14-r*.92;return np.maximum(q,np.maximum(z-1.30,-1.02-z))
def ra2(p,d): # punta y cola de la veleta, de chapa recortada
    x,y,z=p.T;pu=poli(z,np.abs(y),[(1.10,-.02),(1.10,.018),(.90,.075),(.72,.165),(.755,.075),(.70,.020),(.70,-.02)]);d=une(d,np.maximum(pu,lam(x,.013+.012*np.clip(1-np.abs(y)/.12,0,1)))*.9,.012)
    co=poli(z,np.abs(y),[(-.52,-.02),(-.52,.03),(-.62,.10),(-.70,.185),(-1.12,.235),(-1.00,.120),(-1.10,.045),(-1.02,-.02)]);co=np.maximum(co,-(np.abs(poli(z,np.abs(y),[(-.74,.05),(-.70,.085),(-.80,.15),(-.96,.165),(-.90,.10)]))-.0)+0*z if 0 else co)
    for k in range(3): q=np.abs((np.abs(y)-.055-.05*k)-.42*(-z-.70-.03*k))-.009;co=np.maximum(co,-np.maximum(q,np.maximum(z+.76+.02*k,-1.06-z)))
    return une(d,np.maximum(co,lam(x,.012)),.012)
def ra3(p,d): # bola acanalada, anillas y cuatro volutas
    x,y,z=p.T;a=np.arctan2(y,x);d=une(d,elip(p,(0,0,.10),(.098,.098,.092))+.006*np.cos(a*8),.02)
    for zc,r,h in((.215,.045,.014),(-.015,.045,.014),(.66,.042,.018),(-.46,.042,.018),(-.06,.036,.010)): d=une(d,np.maximum(L(x,y)-r,np.abs(z-zc)-h),.012)
    for k in range(4):
        b=k*1.5708+.785;cx,sx=np.cos(b),np.sin(b);P=[(.02,-.10),(.10,-.16),(.155,-.25),(.135,-.345),(.075,-.36),(.055,-.31),(.085,-.285)];d=une(d,tubo(p,[(cx*r,sx*r,q) for r,q in P],[.013,.015,.014,.013,.012,.011,.014],.006),.008)
        P=[(.02,.27),(.075,.30),(.105,.36),(.085,.415),(.05,.405)];d=une(d,tubo(p,[(cx*r,sx*r,q) for r,q in P],[.011,.012,.011,.010,.012],.006),.008)
    return d
def ra4(p,d): # abolladuras, un bocado en la cola y corrosión
    d=resta(d,elip(p,(.10,.03,.13),(.045,.05,.05)),.02);d=np.maximum(d,-(L(p[:,1]-.245,p[:,2]+.93)-.055-.02*ruido(p,20,2,3)));return d+.0022*ruido(p,32,3,2)
def c_ra(P,N,ao,cx,cv):
    P=P/E4;x,y,z=P.T;n=ruido(P,9,4,2);la=(L(x,y,z-.10)<.115)|((z>.695)&(z<1.12)&(np.abs(x)<.03));v=sm(.05,.35,n+.35*(1-ao));fe=mez(tono('#5b5c62'),tono('#5a3420'),.75*sm(.0,.4,n+.4*cv-.3*cx));lt=mez(tono('#c08a3c'),tono('#3e6a5e'),.55*v);c=np.where(la[:,None],lt,fe)*(.30+.80*ao)[:,None]*(1+.6*sm(.4,.8,cx))[:,None];o=sal(c,np.where(la,14,31),np.where(la,.30,.42)+.25*v);o['me']=np.where(la,.9,.75)-.35*v
    return o
# (sin usar en el juego desde que el Pararrayos es una descarga: ver chispa)
rayo=Pieza('ha_rayo',Cuerpo(B4((-.26,-.27,-1.16),(.26,.27,1.34)),.0285,1300,[esc(f) for f in(ra1,ra2,ra3,ra4)],c_ra,pliegue=42,suelo=0,suelto=.01),largo=.8)
# ---- Sentencia: jabalina de juramento, punta dorada con alas, asta forrada, tira de pergamino y lacre
def se1(p,d): # asta con cordel en la empuñadura y regatón
    x,y,z=p.T;r=.0185+.0045*sm(.02,0,np.abs(z+.12)-.17)*(.75+.25*np.cos(z*260+np.arctan2(y,x)));d=np.maximum(L(x,y)-r,np.maximum(z-.50,-1.02-z));d=une(d,cono(p,(0,0,-1.0),(0,0,-1.16),.026,.004),.01)
    for zc in(.10,-.34,-.96): d=une(d,np.maximum(L(x,y)-.029,np.abs(z-zc)-.012),.006)
    return une(d,cono(p,(0,0,.34),(0,0,.60),.030,.024),.01)
def se2(p,d): # hoja de laurel con nervio
    x,y,z=p.T;t=np.clip((z-.56)/.64,0,1);w=.088*np.clip(np.sin(np.pi*t**.62),0,1)**.85*(1-.12*t)+.004;h=np.maximum(np.abs(y)-w,np.maximum(z-1.20,.56-z));g=.019*(1-np.abs(y)/np.maximum(w,.004)).clip(0,1)+.003+.009*np.exp(-(y/.010)**2)*(1-t);return une(d,np.maximum(h*.7,np.abs(x)-g),.010)
def se3(p,d): # dos alas de cuatro plumas, cada una con su raquis, que nacen del cubo y miran a la punta
    y,z=np.abs(p[:,1]),p[:,2];x=p[:,0]
    for k,(a,l,w) in enumerate(((.40,.36,.030),(.72,.33,.030),(1.05,.27,.028),(1.42,.20,.025))):
        ca,sa=np.cos(a),np.sin(a);u=(z-.455+.012*k)*ca+(y-.012)*sa;v=-(z-.455+.012*k)*sa+(y-.012)*ca-.16*np.clip(u,0,1)**2*(-1);t=np.clip(u/l,0,1);W=w*(.45+.75*t)*np.clip((1-t)/.22,0,1)**.6+.001
        q=np.maximum(np.maximum(np.abs(v)-W,-u),u-l);g=.0075+.0030*(3-k)+.006*np.exp(-(v/.006)**2)-.004*np.abs(v)/np.maximum(W,.004);d=np.minimum(d,np.maximum(q*.8,np.abs(x)-g))
    return une(d,np.maximum(L(p[:,0],p[:,1])-.044,np.abs(z-.445)-.026),.012)
def se4(p,d): # tira de pergamino sujeta con lacre, ondeando hacia atrás
    x,y,z=p.T;t=np.clip((.42-z)/.52,0,1);yc=-.050-.045*np.sin(t*5.2)*t-.05*t;xc=.028*np.sin(t*4+1)*t;c=np.maximum(np.maximum(np.abs(y-yc)-.0085,np.abs(x-xc)-.042-.006*np.sin(z*40)),np.maximum(z-.42,(-.10+.03*np.sin(x*70))-z));d=c*.8
    q=(p-np.float32((0,-.050,.385)));r=L(q[:,0],q[:,2]);a=np.arctan2(q[:,2],q[:,0]);la=np.maximum(r-.043-.006*np.sin(a*5+1),np.abs(q[:,1])-.017);la=np.maximum(la,-(np.maximum(np.abs(r-.024)-.004,-.022-q[:,1])));return np.minimum(d,la)
def c_se(P,N,ao,cx,cv):
    P=P/E4;x,y,z=P.T;n=ruido(P,10,4,5);h=ruido(P*np.float32([1,1,.15]),40,3,2);t=np.clip((.42-z)/.52,0,1);yc=-.050-.045*np.sin(t*5.2)*t-.05*t;r=L(x,y);c=mez(tono('#6a4528'),tono('#38220f'),np.clip(.4+.7*h,0,1));i=np.full(len(P),25);ru=np.full(len(P),.8);me=np.zeros(len(P))
    em=(np.abs(z+.12)<.18);c=np.where(em[:,None],tono('#3a1c18')*(1+.5*n)[:,None],c);i[em]=2
    au=(z>.325)|(z<-.94)|((np.abs(z-.10)<.014)|(np.abs(z+.34)<.014))&(r>.024);c=np.where(au[:,None],mez(tono('#e0a848'),tono('#7a4a1a'),np.clip(.15-.6*n+.6*cv,0,1)),c);tw=np.clip((z-.56)/.64,0,1);ho=(z>.60)&(np.abs(y)>.016)&(np.abs(y)<.088*np.clip(np.sin(np.pi*tw**.62),0,1)**.85*(1-.12*tw)+.008);c=np.where(ho[:,None],mez(tono('#e8e6de'),tono('#a8926a'),np.clip(.25-.7*n,0,1)),c);i[au]=14;i[ho]=13;ru[au]=.26;ru[ho]=.2;me[au]=.95;me[ho]=.85
    pe=(np.abs(y-yc)<.012)&(z<.425)&(z>-.14)&(r>.034);li=np.sin(z*150)>.35;c=np.where(pe[:,None],tono('#dcc79a')*(1+.4*n)[:,None]*np.where(li&(np.abs(x)<.030),.42,1)[:,None],c);i[pe]=2;ru[pe]=.9;me[pe]=0
    lc=(L(x,z-.385)<.053)&(np.abs(y+.050)<.022);c[lc]=tono('#a01820');i[lc]=13;ru[lc]=.34;me[lc]=0
    o=sal(c*(.35+.75*ao)[:,None]*(1+.45*sm(.4,.8,cx))[:,None],i,ru);o['me']=me;return o
sent=Pieza('ha_sentencia',[Cuerpo(B4((-.10,-.34,-1.18),(.10,.34,1.22)),.0225,1150,[esc(f) for f in(se1,se2,se3)],c_se,pliegue=40,suelo=0,suelto=.001,agr=4),Cuerpo(B4((-.11,-.22,-.16),(.11,.02,.46)),.0165,240,[esc(se4)],c_se,pliegue=45,suelo=0,suelto=.001,agr=4)],largo=.8)
# ---- lanza de luz: hoja larga tallada a facetas con dos filos menores; sirve de proyectil y de pluma
def lu1(p,d): x,y,z=p.T;t=np.clip((z+.5)/1.0,0,1);w=.062*np.minimum(t/.62,1)**.8*np.clip((1-t)/.38,0,1)**.75+.0;return np.maximum(np.abs(y)/1.0+np.abs(x)*2.1-w,np.maximum(z-.5,-.5-z))*.42
def lu2(p,d):
    for s in(1,-1): q=poli(p[:,2],s*p[:,1],[(-.16,.015),(.10,.075),(.045,.030),(.16,.02),(.05,.0)]);d=np.minimum(d,np.maximum(q,np.abs(p[:,0])-.012)*.8)
    return d
def c_lu(P,N,ao,cx,cv): P=P/E4;k=np.clip(1-np.abs(P[:,1])/.055,0,1);t=np.clip(P[:,2]+.5,0,1);c=mez(tono('#ff9a28'),tono('#fff2cc'),np.clip(k**1.4*.8+.3*sm(.45,.8,cx)+.25*t,0,1));o=sal(c,13,.3);o['gl']=(.35+.65*t)*(.55+.45*k);return o
luz=Pieza('ha_luz',Cuerpo(B4((-.05,-.10,-.53),(.05,.10,.53)),.0165,180,[esc(lu1),esc(lu2)],c_lu,pliegue=25,suelo=0,agr=2),largo=1.)
# ---- chispa: descarga viva del Pararrayos. Tronco en zigzag que se afila hacia la punta y ramas que se quiebran y se bifurcan
r_=al(11)
def quiebro(a,b,n,amp,r0,r1): # camino quebrado de a a b, con saltos bruscos como un relámpago
    a,b=np.float32(a),np.float32(b);P=[a]
    for i in range(1,n): t=i/n;P.append(a+(b-a)*(t+r_.uniform(-.25,.25)/n)+np.float32([*(r_.normal(size=2)*amp),0])*np.float32(min(1,4*t*(1-t)+.35)))
    P.append(b);return P,[r0+(r1-r0)*(i/n)**1.2 for i in range(n+1)]
TR=quiebro((0,0,-1.15),(0,0,1.05),11,.085,.012,.012);TR=(TR[0],[.005+.024*np.sin(np.pi*min(1,.10+i/11*.86))**.8 for i in range(12)]);RA=[]
for k,(i,lz,la) in enumerate(((2,-.42,.34),(3,-.36,-.30),(4,.34,.30),(5,.38,-.27),(6,-.30,.24),(7,.26,-.17),(5,-.40,.20))):
    a=TR[0][i];g=k*2.4;q=quiebro(a,a+np.float32((np.cos(g)*abs(la),np.sin(g)*abs(la),lz)),4,.035,.019,.002);RA.append(q);m=q[0][2];RA.append(quiebro(m,m+np.float32((np.cos(g+1.1)*.15,np.sin(g+1.1)*.15,lz*.45)),3,.02,.010,.0015))
def ch1(p,d): return tubo(p,*TR,.004)
def ch2(p,d):
    for P,R in RA: d=une(d,tubo(p,P,R,.002),.006)
    return d
def c_ch(P,N,ao,cx,cv):
    P=P/E4;d=np.min([L(*(P-q).T) for q in np.concatenate([np.linspace(TR[0][i],TR[0][i+1],10) for i in range(11)])],axis=0);k=np.clip(1-d/.16,0,1);c=mez(tono('#3f6cff'),tono('#eaf6ff'),k**1.5);o=sal(c,13,.3);o['gl']=.45+.55*k;return o
chispa=Pieza('ha_chispa',Cuerpo(B4((-.42,-.42,-1.22),(.42,.42,1.12)),.024,700,[esc(ch1),esc(ch2)],c_ch,pliegue=20,suelo=0,suelto=.001,agr=3),largo=1.)
# ==== únicos del Serafín ====
# ---- Filo del Guardián: mandoble a lo largo de z (z es la altura desde la mano; y, el ancho; x, el grueso)
AF=[(.10,.33,.034),(.38,.31,.034),(.66,.27,.032),(.94,.22,.030),(1.22,.16,.027)]
def an_h(z): t=np.clip((z-.20)/1.18,0,1);return (.066+.012*np.sin(t*np.pi*1.05)-.010*t)*np.clip((1-t)/.16,0,1)**.62+.0005,t
def fi1(p,d): # empuñadura forrada, pomo en forma de brasa cerrada y hoja ancha con vaceo
    x,y,z=p.T;r=.0205+.0032*np.cos(z*230+np.arctan2(y,x));d=np.maximum(L(x,y*.86)-r,np.maximum(z-.13,-.35-z));d=une(d,elip(p,(0,0,-.385),(.030,.040,.048)),.012);w,t=an_h(z);h=np.maximum(np.abs(y)-w,np.maximum(.17-z,z-1.38));e=np.clip(np.abs(y)/np.maximum(w,.004),0,1);g=.0165*(1-.45*t)*(1-e**2.4)+.0012-.0060*np.exp(-(y/.017)**2)*sm(.20,.26,z)*sm(1.02,.86,z);return np.minimum(d,np.maximum(h*.75,np.abs(x)-g))
def fi2(p,d): # guarda: dos alas de cinco plumas cada una, barridas hacia la punta
    x,y,z=p.T;Y=np.abs(y);d=une(d,np.maximum(np.maximum(L(x*1.35,y)-.046,np.abs(z-.150)-.038),-9),.012)
    for k,(a,l,w) in enumerate(AF):
        zz=.150-.013*k;ca,sa=np.cos(a+.42),np.sin(a+.42);u=(z-zz)*ca+(Y-.020)*sa;v=-(z-zz)*sa+(Y-.020)*ca+.20*np.clip(u,0,1)**2;t=np.clip(u/l,0,1);W=w*(.42+.80*t)*np.clip((1-t)/.20,0,1)**.6+.001;q=np.maximum(np.maximum(np.abs(v)-W,-u),u-l);g=.0085+.0030*(4-k)+.0060*np.exp(-(v/.006)**2)-.004*np.abs(v)/np.maximum(W,.004)-.0016*np.maximum(0,np.cos((t*l+np.abs(v)*.8)*260));d=np.minimum(d,np.maximum(q*.8,np.abs(x)-g))
    return d
def fi3(p,d): # plumas grabadas a lo largo de la hoja, bocados del filo y grietas
    x,y,z=p.T;w,t=an_h(z);H_=(z>.30)&(z<1.18);u=((z-.30)/.125)%1;q=np.abs(np.abs(y)-(.018+.034*u))+0*z;d=d+np.where(H_&(np.abs(x)>.002),.0028*np.exp(-(q/.0035)**2),0)
    for zz,sg,rr in((.52,1,.020),(.83,-1,.026),(1.10,1,.017),(.98,-1,.012)): d=np.maximum(d,-(L(y-sg*(.078),z-zz)-rr-.007*ruido(p,60,2,int(zz*100))))
    return d+.0008*ruido(p,45,3,2)
def c_fi(P,N,ao,cx,cv):
    P=P/E4;x,y,z=P.T;n=ruido(P,12,4,5);w,t=an_h(z);ho=(z>.205)&(np.abs(y)<w+.006)&(np.abs(x)<.024);gu=(z>.09)&(z<=.62)&~((np.abs(y)<w+.004)&(z>.205));e=np.clip(np.abs(y)/np.maximum(w,.004),0,1)
    c=mez(tono('#4a1c16'),tono('#23100c'),np.clip(.5+.8*n,0,1));i=np.full(len(P),2);ru=np.full(len(P),.85);me=np.zeros(len(P));gl=np.zeros(len(P))
    po=z<-.335;or_=gu|po;c=np.where(or_[:,None],mez(tono('#d9a450'),tono('#6d4418'),np.clip(.12-.6*n+.8*cv+.5*(1-ao),0,1)),c);i[or_]=14;ru[or_]=.28;me[or_]=.95
    ma=mez(tono('#d6cfc4'),tono('#7f766c'),np.clip(.30-.7*n+.6*cv,0,1))*(1+.5*sm(.80,1,e))[:,None];c=np.where(ho[:,None],ma,c);i[ho]=13;ru[ho]=.24;me[ho]=.72
    gr=ho*sm(.075,.0,np.abs(ruido(P*np.float32([1,1,.8]),13,3,9)))*sm(1.25,.5,z)*sm(.95,.4,e);va=ho*np.exp(-(y/.012)**2)*sm(1.02,.80,z)*sm(.21,.27,z);b=np.clip(gr*.9+va*.75,0,1);c=mez(c,tono('#ff6a1c'),b);gl=b*.55
    o=sal(c*(.35+.75*ao)[:,None]*(1+.35*sm(.4,.8,cx))[:,None],i,ru);o['me']=me*(1-b);o['gl']=gl;return o
filo=Pieza('ha_filo',Cuerpo(B4((-.06,-.36,-.46),(.06,.36,1.42)),.0235,1500,[esc(f) for f in(fi1,fi2,fi3)],c_fi,pliegue=38,suelo=0,suelto=.002,agr=3),largo=.8)
# ---- trozo de aureola: arco de 62 grados de radio 1, centrado en +y, con rayos y los extremos partidos
def au1(p,d): x,y,z=p.T;r=L(x,y);a=np.arctan2(x,y);return np.maximum(np.maximum(np.abs(r-1)-.075,np.abs(z)-.045+.10*np.abs(r-1)),(np.abs(a)-.54)*.9)
def au2(p,d):
    x,y,z=p.T;r=L(x,y);a=np.arctan2(x,y);d=np.maximum(d,-(np.maximum(np.abs(r-1)-.036,.022-np.abs(z))))
    for k,l in((-2,.20),(-1,.30),(0,.52),(1,.26),(2,.36)): c=np.float32((np.sin(k*.21),np.cos(k*.21),0));d=une(d,cono(p*np.float32([1,1,1.5]),c*1.04,c*(1.04+l),.040,.004),.03)
    for k in range(-4,5): c=(np.sin(k*.118)*.955,np.cos(k*.118)*.955,0);d=une(d,elip(p,c,(.028,.028,.050)),.01)
    return d
def au3(p,d): x,y,z=p.T;a=np.arctan2(x,y);n=.12*ruido(p,4,3,5);d=np.maximum(d,(np.abs(a+.03)-.46-n)*.9);return d+.006*ruido(p,8,3,2)
def c_au(P,N,ao,cx,cv): x,y,z=P.T;n=ruido(P,5,4,2);a=np.abs(np.arctan2(x,y)+.03);k=sm(.36,.47,a)*(L(x,y)<1.09);c=mez(tono('#f0c878'),tono('#7a4c1c'),np.clip(.15-.6*n+.7*(1-ao)+.4*cv,0,1))*(.45+.70*ao)[:,None]*(1+.4*sm(.4,.8,cx))[:,None];c=mez(c,tono('#ff7a20'),.85*k);o=sal(c,14,.28);o['me']=.92*(1-k);o['gl']=.10+.6*k;return o
aure=Pieza('ha_aureola',Cuerpo([(-.62,.80,-.12),(.66,1.62,.12)],.0125,300,[au1,au2,au3],c_au,pliegue=40,suelo=0,suelto=.02,agr=4),largo=.5)
# ---- pluma de brasa: cañón en z=-.5, barbas abiertas y punta quemándose
def pl1(p,d): x,y,z=p.T;t=np.clip((z+.34)/.84,0,1);y=y+.07*(z+.1)**2;W=(.085*np.sin(np.clip(t*2.75+.22,0,np.pi))**.7*(1+.25*np.sign(y)))*(z>-.36)+.0005;v=np.maximum(np.maximum(np.abs(y)-W,-.36-z),z-.5);v=np.maximum(v*.8,np.abs(x-.32*y*y*np.sign(1))-.0085+.004*np.abs(y)/np.maximum(W,.01));return np.minimum(v,tubo(np.stack([x,y,z],1),[(0,0,-.5),(0,0,0),(0,0,.42)],[.013,.011,.004],.004))
def pl2(p,d):
    x,y,z=p.T;y=y+.07*(z+.1)**2
    for zz,sg in((-.10,1),(.13,-1),(.27,1),(.02,-1)): d=np.maximum(d,-(np.maximum(np.abs((z-zz)-1.0*np.abs(y))-.012-.06*np.clip(np.abs(y)-.03,0,1),.016-y*sg)))
    return d
def c_pl(P,N,ao,cx,cv): P=P/E4;x,y,z=P.T;n=ruido(P,14,3,4);q=np.clip(sm(.0,.5,z+.5*n)+.5*sm(.05,.09,np.abs(y)),0,1);ra=np.abs(y+.07*(z+.1)**2)<.014;c=mez(tono('#efe2cc'),tono('#3a1c10'),q*.9);c=mez(c,tono('#ff7a22'),np.clip(sm(.35,.75,q)*sm(1,.8,q)*1.4,0,1));c[ra]=tono('#caa468');o=sal(c*(.5+.6*ao)[:,None],12,.6);o['gl']=.75*sm(.35,.75,q)*(1-.5*sm(.85,1,q));return o
plum=Pieza('ha_pluma',Cuerpo(B4((-.03,-.12,-.52),(.03,.12,.52)),.0165,150,[esc(pl1),esc(pl2)],c_pl,pliegue=30,suelo=0,suelto=.02,agr=2),largo=.6)
PIEZAS=[rayo,sent,luz,chispa,filo,aure,plum]
