# Cabezas de los enemigos de la primera época, en coordenadas del hueso de la cabeza (metros). Ojos en y .12, barbilla en 0, coronilla en .23, frente hacia +z.
from armeria import *
def crn(p,mand=0.,an_=1.):
    x,y,z=p.T;X=np.abs(x);d=elip(p,(0,.150,.022),(.082*an_,.086,.108));d=une(d,elip(p,(0,.062-mand,.074),(.056*an_,.060,.058)),.030)
    d=une(d,elip(np.stack([X,y,z],1),(.052,.098,.088),(.022,.018,.030)),.020);d=une(d,elip(np.stack([X,y,z],1),(.030,.144,.122),(.036,.013,.020)),.014)
    d=resta(d,elip(np.stack([X,y,z],1),(.034,.122,.142),(.021,.016,.024)),.010);d=resta(d,elip(np.stack([X,y,z],1),(.060,.066,.110),(.022,.030,.026)),.020);d=une(d,tubo(p,[(0,.140,.126),(0,.108,.146),(0,.092,.138)],[.008,.012,.007],.01),.008)
    return une(d,tubo(p,[(0,.05,.01),(0,-.06,-.002),(0,-.115,-.012)],[.058,.050,.056],.02),.02)
piel_=lambda a,b,s=2,ma=None:(lambda P,ao,cx,cv:(lambda n:mez(tono(a)[None],tono(b)[None],np.clip(.28-.9*n+.9*(1-ao)+.4*cv,0,1))*(.32+.78*ao)[:,None]*(1+.35*sm(.45,.85,cx))[:,None])(ruido(P,16,4,s)))
def colr(base,otra=None,i=7,ru=.6,me=0.):
    def f(P,N,ao,cx,cv):
        P=P/E5;c=base(P,ao,cx,cv);o={k:np.array(v) for k,v in sal(c,np.full(len(P),i),np.full(len(P),ru),np.full(len(P),me),np.zeros(len(P))).items()}
        if otra: otra(P,N,ao,cx,cv,o)
        return o
    return f
U1=lambda n:np.ones((n,1))
# ---- Colgado: saco de arpillera atado con la soga, con un ojo roto y la tela pegada a la cara
SO=lambda t:np.stack([np.cos(t)*.066,-.030+.010*np.sin(t*2),-.006+np.sin(t)*.074],-1)
def co_1(p,d):
    x,y,z=p.T;a=np.arctan2(x,z-.02);d=elip(p,(0,.118,.026),(.096,.128,.116));d=une(d,cono(p,(0,.03,.015),(0,-.03,-.004),.080,.052),.03);d=une(d,np.maximum(cono(p,(0,-.030,-.004),(0,-.105,-.006),.052,.112),-.100-y),.012);return d-.0062*np.sin(a*9+2*np.sin(y*22))*sm(.12,-.02,y)*sm(-.13,-.04,y)-.006*ruido(p,13,3,2)
def co_2(p,d):
    x,y,z=p.T;X=np.stack([np.abs(x),y,z],1);d=une(d,tubo(p,[(0,.146,.128),(0,.106,.148),(0,.090,.138)],[.006,.012,.006],.01),.014);d=une(d,elip(X,(.034,.150,.120),(.034,.012,.020)),.016);d=resta(d,elip(X,(.036,.122,.150),(.020,.014,.018)),.012);d=resta(d,elip(p,(.004,.052,.140),(.034,.016,.018)),.012);d=resta(d,elip(p,(.036,.122,.128),(.018,.013,.040)),.004);t=np.linspace(.2,2.2,4)
    for i in range(5): y0=.232-.010*i;d=une(d,tubo(p,[(-.012+.001*i,y0+.02,.05-.045*i),(.014,y0+.022,.045-.045*i)],[.0035,.0035],.002),.004)
    return d
def co_3(p,d):
    t=np.linspace(0,2*np.pi,15);A=SO(t);d=np.minimum(d,tubo(p,[tuple(v) for v in A],[.0125]*15,.004)+.0028*np.sin(np.arctan2(p[:,0],p[:,2])*34+p[:,1]*330));B=[(.062,-.026,.030),(.080,-.006,.026),(.088,.040,.006),(.080,.110,-.030),(.060,.205,-.060),(.052,.262,-.052)];d=np.minimum(d,tubo(p,B,[.016,.0195,.0165,.0115,.0110,.0100],.006)+.0026*np.sin(p[:,1]*330+np.arctan2(p[:,0]-.07,p[:,2])*3))
    for i in range(4): d=np.minimum(d,cono(p,(.052,.255,-.052),(.052+.018*np.sin(i*1.7),.292+.008*i,-.052+.018*np.cos(i*1.7)),.0048,.0014))
    return d
def ot_co(P,N,ao,cx,cv,o):
    x,y,z=P.T;t=np.linspace(0,2*np.pi,15);s=np.minimum(tubo(P,[tuple(v) for v in SO(t)],[.0125]*15,.004),tubo(P,[(.062,-.026,.030),(.080,-.006,.026),(.088,.040,.006),(.080,.110,-.030),(.060,.205,-.060),(.052,.262,-.052)],[.016,.0195,.0165,.0115,.0110,.0100],.006));j=(s<.0065)|((y>.25)&(x>.03)&(z<-.03));pon(o,j,mez(tono('#a48a58')[None],tono('#4a3720')[None],np.clip(1.2*(1-ao)-.6*ruido(P,20,3,3),0,1)),12,.95)
    b=np.clip(sm(.05,.018,L((x-.004)*.8,y-.046))*.8*(z>.08)+.55*sm(.06,-.02,y)*(ruido(P,20,3,8)>.0),0,1)*(~j);o['C'][:]=mez(o['C'],tono('#2a0f0a')[None],b*.72);h=(L((x-.036)/.0165,(y-.122)/.0115)<1)&(z<.140)&(z>.08);pon(o,h,tono('#0a0605')*U1(len(P)),2,.9)
colgado=P_('mo_colgado',(-.130,-.112,-.135),(.130,.312,.170),.0135,2700,[co_1,co_2,co_3],colr(piel_('#8f7a54','#3b2c1a'),ot_co,2,.94),50,3)
# ---- Labriego: cara de espantajo consumida, boca cosida y sombrero de paja comido por los bordes
def SOM(p): return gira(p-np.float32((0,.188,.006)),-.16,0,.10)
def la_1(p,d): x,y,z=p.T;return crn(p,.012,.94)+.0022*ruido(p,24,3,2)
def la_2(p,d):
    x,y,z=p.T;d=resta(d,elip(p,(0,.046,.138),(.034,.0045,.030)),.004)
    for i in range(6): xx=-.028+.0112*i;d=une(d,tubo(p,[(xx,.058,.128-abs(xx)*.5),(xx+.002,.046,.133-abs(xx)*.5),(xx-.001,.034,.124-abs(xx)*.5)],[.0022]*3,.002),.0015)
    return d
def la_3(p,d):
    q=SOM(p);x,y,z=q.T;r=L(x/1.04,z);a=np.arctan2(x,z);R=.232+.016*np.sin(a*3+1)+.012*ruido(np.stack([np.sin(a)*3,np.cos(a)*3,a*0],1),2.,3,5);yb=-.030*np.clip((r-.10)/.13,0,1.4)**1.5+.018*np.sin(a*2+.6)*np.clip((r-.10)/.13,0,1.3)+.010*np.sin(a*5)*np.clip((r-.14)/.10,0,1);al=np.maximum(np.maximum(np.abs(y-yb)-.0052,r-R),.080-r);al=np.maximum(al,-np.maximum(np.maximum(np.abs(ae(a-2.1))-.16-.5*(r-.17),.150-r),-1));c=elip(q,(0,.004,0),(.098,.098,.108));c=np.maximum(cas(np.maximum(c,y-.088-.010*np.cos(a*2)),.006),-y-.004);s=une(al,c,.010);b=np.maximum(np.maximum(np.abs(elip(q,(0,.004,0),(.098,.098,.108)))-.007,np.abs(y-.016)-.011),0*r-1);s=une(s,b,.002);return np.minimum(d,s+.0016*np.sin(r*620)*(y<.02)+.0010*np.sin(y*700+a*3)*(y>.02))
def ot_la(P,N,ao,cx,cv,o):
    q=SOM(P);x,y,z=q.T;r=L(x/1.04,z);a=np.arctan2(x,z);yb=-.030*np.clip((r-.10)/.13,0,1.4)**1.5+.018*np.sin(a*2+.6)*np.clip((r-.10)/.13,0,1.3)+.010*np.sin(a*5)*np.clip((r-.14)/.10,0,1);c=elip(q,(0,.004,0),(.098,.098,.108));j=((np.abs(y-yb)<.014)&(r>.088))|((c>-.012)&(y>-.006));n=ruido(np.stack([a*8,r*40+y*60,a*0],1),1.,3,3);pon(o,j,mez(tono('#a98a4c')[None],tono('#3f2d16')[None],np.clip(.35-.9*n+.9*(1-ao)+.4*sm(.19,.24,r),0,1))*(.35+.75*ao)[:,None],12,.95);b=j&(np.abs(y-.016)<.0125)&(c>.0015);pon(o,b,tono('#2c2216')*(.4+.7*ao)[:,None],2,.9)
    X=np.abs(P[:,0]);h=(~j)&(L((X-.034)/.019,(P[:,1]-.122)/.0135)<1)&(P[:,2]>.09);pon(o,h,tono('#080504')*U1(len(P)),2,.9);h=(~j)&(np.abs(P[:,1]-.046)<.0050)&(X<.034)&(P[:,2]>.10)&(cv>.2);pon(o,h,tono('#0a0504')*U1(len(P)),2,.9)
labriego=P_('mo_labriego',(-.262,-.118,-.262),(.262,.305,.262),.0185,3300,[la_1,la_2,la_3],colr(piel_('#9a8460','#3c2a1a'),ot_la,7,.72),46,3)
# ---- Mármol: cabeza clásica rota, con laurel dorado; la lancera, con yelmo ático de cimera
def rizos(p,k=52): c=celda(p,k,5);return sm(.55,.0,c[:,0])*.012
def ma_1(p,d):
    x,y,z=p.T;d=crn(p,0,1.);d=resta(d,elip(np.stack([np.abs(x),y,z],1),(.034,.120,.150),(.0,.0,.0)+np.float32((.001,.001,.001))),.001);X=np.stack([np.abs(x),y,z],1);d=une(d,elip(X,(.033,.121,.118),(.0155,.0115,.0155)),.004);d=une(d,elip(p,(0,.056,.130),(.022,.0065,.010)),.004);d=une(d,elip(p,(0,.043,.127),(.017,.0070,.010)),.004);h=np.maximum(elip(p,(0,.152,.012),(.094,.092,.116)),np.minimum(.158-y,z-.075)*1.);h=np.maximum(elip(p,(0,.150,.010),(.093,.094,.116)),np.maximum(z-.100+.9*np.clip(.165-y,0,1),.060-y));return une(d,h-.0075*(.5+.5*np.sin(np.arctan2(x,z)*15+3.2*np.sin(y*58)))*sm(.05,.09,y),.006)
def grieta(p,d,k=1):
    x,y,z=p.T;c=celda(p,17,9);cr=np.abs(c[:,1]-c[:,0]);return d+.0012*sm(.035,.0,cr)*(ruido(p,7,2,4)>.05)
def ma_2(p,d):
    n=.010*ruido(p,22,3,3);x,y,z=p.T;tr=np.maximum(np.maximum(-x+.022+.35*(y-.12)+n,.055-y+n),.0-z-.05);hu=elip(p,(0,.140,.020),(.066,.070,.090));d=np.maximum(d,-np.maximum(tr,-(-tr)));d=grieta(p,d);return d
def lau(p):
    d=None
    for g in(1,-1):
        for i in range(9):
            t=.30+i*.29;c=np.float32((g*np.sin(t)*.100,.176+.010*np.cos(t),.014+np.cos(t)*.124));u=np.float32((g*np.cos(t),.35,-np.sin(t)));u/=np.linalg.norm(u);w=np.float32((g*np.sin(t),.2,np.cos(t)));w/=np.linalg.norm(w);l=np.cross(u,w)
            for s in(1,-1): v=u*.86+l*s*.5;v/=np.linalg.norm(v);n=np.cross(v,w);q=p-c;U=q@v;V=q@np.cross(w,v);W=q@w;k=np.clip(U/.040,0,1);e=np.maximum(np.maximum(np.abs(V)-.0115*np.sin(np.pi*k**.8)-.0004,np.abs(W-.004-.10*np.abs(V)-.25*U*.2)-.0022),np.maximum(-U,U-.040));d=e if d is None else np.minimum(d,e)
    return d
def ma_3(p,d): return np.minimum(d,lau(p))
MAR_=piel_('#c8c0b2','#6e675c',4)
def ot_ma2(P,N,ao,cx,cv,o):
    x,y,z=P.T;c=celda(P,17,9);j=sm(.075,.015,np.abs(c[:,1]-c[:,0]))*(ruido(P,7,2,4)>.05);o['C']*=(1-.6*j)[:,None];n=.010*ruido(P,22,3,3);tr=np.maximum(-x+.022+.35*(y-.12)+n,.055-y+n);h=(np.abs(tr)<.0035);pon(o,h,mez(tono('#8f8678')[None],tono('#3a342c')[None],np.clip(.5-ruido(P,40,3,2),0,1))*(.3+.7*ao)[:,None],0+9,.95)
def ot_lau(P,N,ao,cx,cv,o): ot_ma2(P,N,ao,cx,cv,o);j=lau(P)<.0022;pon(o,j,mez(tono('#c4933c')[None],tono('#4a2c10')[None],np.clip(.1+1.1*(1-ao)-.5*ruido(P,30,3,3),0,1)),14,.3,.92)
marmol=P_('mo_marmol',(-.115,-.118,-.125),(.115,.262,.165),.0120,3000,[ma_1,ma_2,ma_3],colr(MAR_,ot_lau,13,.34),40,3)
def ln_1(p,d): x,y,z=p.T;d=crn(p,0,.94);X=np.stack([np.abs(x),y,z],1);d=une(d,elip(X,(.032,.121,.118),(.0150,.0115,.0155)),.004);d=une(d,elip(p,(0,.055,.130),(.020,.0062,.010)),.004);return une(d,elip(p,(0,.043,.127),(.016,.0066,.010)),.004)
def ln_2(p,d):
    x,y,z=p.T;a=an(p,.014);s=(np.sqrt((x/.098)**2+((y-.142)/.104)**2+((z-.014)/.128)**2)-1)*.10;lo=.150-.085*sm(1.0,1.5,np.abs(a))+.0*y;h=np.maximum(cas(s-.002,.008),(lo-y)*.9);b=np.maximum(np.abs(s-.004)-.0055,np.abs(y-lo-.004)-.0045);h=une(h,b,.002);pi=np.maximum(np.maximum(np.abs(s-.012-.5*np.clip(y-.152,0,.05))-.0040,np.abs(np.abs(a)*.12-.0)-.105),np.maximum(.150-y,y-.176-.018*np.cos(a*1.6)));h=une(h,pi,.004)
    for g in(1,-1): c=np.maximum(np.abs(s-.003)-.0045,np.maximum(np.abs(np.abs(a)-1.22)-.30+1.4*np.clip(.055-y,0,.1),np.maximum(y-.150,.006-y)));h=une(h,c,.004)
    return np.minimum(d,h)
def ln_3(p,d): # cimera de crin labrada en piedra, partida por detrás
    x,y,z=p.T;q=L(y-.135,z-.010);t=np.arctan2(z-.010,y-.135);R=.190+.016*np.cos(t*1.2);w=.013+.012*np.clip((q-.12)/.07,0,1);c=np.maximum(np.maximum(np.abs(x)-w-.0022*np.sin(t*50),q-R-.005*np.sin(t*25)),np.maximum(.106-q,np.maximum(t-.85,-2.05-t)*.12));ba=np.maximum(np.maximum(np.abs(x)-.0175,np.abs(q-.114)-.009),np.maximum(t-.90,-2.10-t)*.12);n=.012*ruido(p,20,2,3);c=np.maximum(c,-np.maximum(np.abs(t+1.15+n*20)-.09,.135-q));return np.minimum(d,une(c,ba,.003))
def ot_ln(P,N,ao,cx,cv,o):
    ot_ma2(P,N,ao,cx,cv,o);x,y,z=P.T;a=an(P,.014);s=(np.sqrt((x/.098)**2+((y-.142)/.104)**2+((z-.014)/.128)**2)-1)*.10;lo=.150-.085*sm(1.0,1.5,np.abs(a));q=L(y-.135,z-.010);j=((np.abs(y-lo-.004)<.0055)&(s>.001))|((np.abs(q-.118)<.0095)&(np.abs(x)<.0175)&(y>.12))|((np.abs(y-.176-.018*np.cos(a*1.6))<.004)&(z>.05)&(s>.006));pon(o,j,mez(tono('#c4933c')[None],tono('#4a2c10')[None],np.clip(.1+1.1*(1-ao)-.5*ruido(P,30,3,3),0,1)),14,.3,.92)
lancera=P_('mo_lancera',(-.120,-.118,-.215),(.120,.350,.165),.0125,3600,[ln_1,ln_2,ln_3],colr(MAR_,ot_ln,13,.34),40,3)
# ---- Encerado: cara derretida, boca abierta con hilos y cabos encendidos en la cabeza
VE=[(-.030,.022,.055,.0125),(.024,.040,.080,.0135),(.034,-.020,.045,.012),(-.022,-.036,.066,.013),(.002,.000,.100,.0145)]
def en_1(p,d): x,y,z=p.T;d=crn(p,.022,1.02);d=resta(d,elip(p,(0,.036,.138),(.025,.034,.034)),.010);return d-.004*ruido(p,14,3,2)
def en_2(p,d):
    x,y,z=p.T
    for i in range(22): t=i*2.39996;l=.05+.10*((i*.618)%1);r=np.float32((np.sin(t)*.084,.170+.03*((i*.37)%1),.022+np.cos(t)*.110));d=une(d,cono(p,r,(r[0]*1.06,r[1]-l,r[2]*1.04+.002),.0085,.0052+.003*((i*.77)%1)),.012)
    for g in(-.012,.004,.015): d=une(d,cono(p,(g,.066,.132),(g*.8,.010,.126),.0032,.0024),.004)
    return d
def en_3(p,d):
    for x0,z0,h,w in VE: y0=.232-.9*(x0*x0+(z0-.02)**2)/.12;d=une(d,cono(p,(x0,y0-.02,z0),(x0*1.1,y0+h,z0),w*1.15,w),.010);d=resta(d,np.linalg.norm(p-np.float32((x0*1.1,y0+h+w,z0)),axis=1)-w*.75,.003)
    return d
def ot_en(P,N,ao,cx,cv,o): X=np.abs(P[:,0]);x,y,z=P.T;j=(L((X-.034)/.018,(y-.122)/.012)<1)&(z>.09)&(ao<.75)|((L(x/.022,(y-.036)/.030)<1)&(z<.128)&(z>.06)&(ao<.8));pon(o,j,tono('#120804')*U1(len(P)),13,.5)
encerado=P_('mo_encerado',(-.115,-.118,-.120),(.115,.352,.175),.0125,2900,[en_1,en_2,en_3],colr(piel_('#c9ae74','#6a4420',3),ot_en,13,.36),48,4)
# ---- Calcinado: calavera de carbón rajada por dentro, sin mandíbula entera y con restos de yelmo fundido
def ca_1(p,d): x,y,z=p.T;d=crn(p,.018,.92);X=np.stack([np.abs(x),y,z],1);d=resta(d,elip(X,(.034,.122,.134),(.0225,.0185,.034)),.005);d=resta(d,elip(p,(0,.094,.146),(.009,.014,.022)),.004);d=resta(d,elip(p,(0,.040,.142),(.036,.010,.030)),.005);
def ca_1(p,d):
    x,y,z=p.T;d=crn(p,.018,.92);X=np.stack([np.abs(x),y,z],1);d=resta(d,elip(X,(.034,.122,.134),(.0225,.0185,.034)),.005);d=resta(d,elip(p,(0,.094,.146),(.009,.014,.022)),.004);d=resta(d,elip(p,(0,.040,.142),(.038,.0095,.034)),.005)
    for i in range(7): xx=-.027+.009*i;zz=.130-1.6*xx*xx*3
    for i in range(7): xx=-.027+.009*i;zz=.128-5*xx*xx;d=une(d,elip(p,(xx,.053,zz),(.0040,.0080,.0050)),.002);d=une(d,elip(p,(xx,.027,zz-.004),(.0038,.0075,.0048)),.002)
    return d
def ca_2(p,d): c=celda(p,26,6);cr=np.abs(c[:,1]-c[:,0]);return d+.0040*sm(.09,.0,cr)-.0035*ruido(p,16,3,3)
def ca_3(p,d):
    x,y,z=p.T;a=an(p,.02);s=elip(p,(0,.150,.018),(.094,.094,.122));lo=.172+.030*np.sin(a*2+.8)+.020*np.sin(a*5)-.05*sm(1.8,2.8,np.abs(a));h=np.maximum(cas(s,.008),lo-y);d=np.minimum(d,h-.003*ruido(p,20,3,4))
    for t,l in((.35,.05),(-.6,.075),(1.5,.06),(-1.7,.04),(2.6,.055)): b=np.float32((np.sin(t)*.080,.205,.018+np.cos(t)*.100));d=une(d,cono(p,b,b+np.float32((np.sin(t)*l*.6,l,np.cos(t)*l*.5)),.0125,.0012),.008)
    return d
def ot_ca(P,N,ao,cx,cv,o):
    c=celda(P,26,6);cr=np.abs(c[:,1]-c[:,0]);x,y,z=P.T;s=elip(P,(0,.150,.018),(.094,.094,.122));h=(s>-.011)&(y>.150)&(crn(P,.018,.92)>.004);k=sm(.060,.0,cr)*(~h)*sm(-.09,-.03,y)*sm(-.10,.12,ruido(P,8,3,5)-.03);o['C'][:]=mez(o['C'],tono('#ff5a12')[None],k);o['gl'][:]=np.maximum(o['gl'],1.0*k**1.5);X=np.abs(x);j=(L((X-.034)/.020,(y-.122)/.016)<1)&(z>.07)&(ao<.7);pon(o,j,tono('#ff8a28')*U1(len(P)),13,.5,0,.55);pon(o,h,mez(tono('#4a4240')[None],tono('#170f0d')[None],np.clip(.4+.8*(1-ao)-.6*ruido(P,24,3,2),0,1)),9,.55,.7)
calcinado=P_('mo_calcinado',(-.140,-.118,-.140),(.140,.300,.170),.0125,2900,[ca_1,ca_2,ca_3],colr(piel_('#3a302d','#0f0a09',5),ot_ca,9,.85),46,3)
# ---- Rezador de Ascuas: capucha honda y sin cara, brasero de hierro por corona
def capu(p,al=0,pi_=.0): x,y,z=p.T;k=np.clip((y-.12)/.14,0,1);s=elip(p,(0,.118+al*.5,.020),(.106,.142+al,.128));s=une(s,cono(p,(0,.02,.0),(0,-.10,-.010),.100,.128),.05);a=np.arctan2(x,z-.02);return s-.0055*np.sin(a*7+y*26)*sm(.20,.0,y)-.005*ruido(p,11,3,2)
def boca_c(p,r=1.): x,y,z=p.T;return elip(p,(0,.092,.165),(.066*r,.092*r,.120))
def as_1(p,d): s=capu(p);h=resta(s,boca_c(p),.010);x,y,z=p.T;b=np.maximum(np.abs(boca_c(p)-.002)-.0060,np.abs(s)-.008);return une(h,b,.004)
def as_2(p,d):
    x,y,z=p.T;a=an(p,.020);r=L(x/.092,(z-.020)/.108)
    for yy,g in((.212,.0052),(.262,.0046)): d=np.minimum(d,L((r-1.0-.10*(yy-.212)*4)*.10,y-yy)-g)
    n=9;k=np.round(a/(2*np.pi/n));b=ae(a-k*2*np.pi/n);ri=1.0+.10*(y-.212)*4;h=.108-.022*(np.abs(k)%2);q=np.clip((y-.200)/h,0,1);d=np.minimum(d,np.maximum(np.maximum(L(b*.10,(r-ri)*.10)-.0072*(1-q)**.55-.0004,.196-y),y-.200-h));return np.minimum(d,elip(p,(0,.216,.020),(.082,.022,.096))-.010*celda(p,34,3)[:,0]*0-.008*ruido(p,30,3,4))
def ot_as2(P,N,ao,cx,cv,o):
    x,y,z=P.T;r=L(x/.092,(z-.020)/.108);h=(r>.90)&(y>.198)&(capu(P)>.004);pon(o,h,mez(tono('#4a4240')[None],tono('#1a1210')[None],np.clip(.3+.9*(1-ao)-.5*ruido(P,26,3,3),0,1)),9,.5,.8);e=(~h)&(elip(P,(0,.216,.020),(.082,.022,.096))<.012)&(y>.205)&(r<.95);n=np.clip(sm(-.1,.25,ruido(P,34,3,6)),0,1);o['C'][e]=mez(tono('#1a0d0a')[None],tono('#ff6418')[None],n)[e];o['gl'][e]=(.05+1.1*n)[e];o['id'][e]=9;o['ru'][e]=.85
    j=(boca_c(P)<.004)&(z<.142);o['C'][j]*=.10;b=(np.abs(boca_c(P)-.002)<.0085)&(z>.05);o['C'][b]=mez(o['C'][b],tono('#7a3a16')[None],np.full(b.sum(),.55))
ascuero=P_('mo_ascuero',(-.150,-.112,-.165),(.150,.325,.170),.0145,2900,[as_1,as_2],colr(piel_('#3a2420','#120a09',3),ot_as2,2,.92),48,3)
# ---- Escribano: capirote doblado, la sentencia clavada en la cara y un haz de plumas a la espalda
def pap(p,g=0): x,y,z=p.T;zz=.146-3.2*x*x-.5*np.clip(.05-y,0,.2)**1*0+.010*np.sin(y*40)*sm(.06,-.06,y);w=.062-.010*sm(.12,.19,y);e=.006*ruido(p,30,2,4);return np.maximum(np.abs(z-zz)-.0022,np.maximum(np.abs(x-.004)-w-e,np.maximum(y-.188-e,-.070-y-e*2)))
def ra_1(p,d):
    x,y,z=p.T;s=capu(p);c=tubo(p,[(0,.170,.015),(0,.250,.000),(.012,.318,-.030),(.030,.352,-.085),(.040,.330,-.130)],[.092,.066,.042,.026,.012],.03)-.004*np.sin(y*85+x*20);s=une(s,c,.03);h=resta(s,boca_c(p,.94),.010);return une(h,np.maximum(np.abs(boca_c(p,.94)-.002)-.0055,np.abs(s)-.008),.004)
def ra_2(p,d):
    d=np.minimum(d,pap(p))
    for x0,y0 in((-.040,.172),(.046,.170)): d=une(d,np.linalg.norm(p-np.float32((x0,y0,.150-3.2*x0*x0)),axis=1)-.0068,.001);d=np.minimum(d,cono(p,(x0,y0,.148-3.2*x0*x0),(x0*1.1,y0+.004,.172-3.2*x0*x0),.0040,.0052))
    d=np.minimum(d,elip(p,(.006,-.034,.150),(.0185,.0185,.0070))-.0025*np.sin(np.arctan2(p[:,0]-.006,p[:,1]+.034)*5));return d
def ra_3(p,d):
    for i in range(7): t=(i-3)*.20;b=np.float32((t*.10,.045,-.112));v=np.float32((t*.9,1,-.22-.05*(i%2)));v/=np.linalg.norm(v);l=.22+.05*((i*.618)%1);q=p-b;U=q@v;s=np.cross(v,np.float32((0,0,1)));s/=np.linalg.norm(s);w=np.cross(s,v);V=q@s;W=q@w;k=np.clip((U-.05)/(l-.05),0,1);f=np.maximum(np.maximum(np.abs(V)-.019*np.sin(np.pi*k**.7)-.0004-.0012*np.sin(U*420),np.abs(W-.10*np.abs(V))-.0020),np.maximum(.05-U,U-l));d=np.minimum(d,np.minimum(f,cono(p,b,b+v*l*.95,.0034,.0010)))
    return d
def ot_ra(P,N,ao,cx,cv,o):
    x,y,z=P.T;j=pap(P)<.0030;n=ruido(P,20,3,4);r=((y+.07)*30)%1;ln=(r<.34)&(y>-.012)&(y<.150)&(np.abs(x-.004)<.048)&(ruido(np.stack([x*160,np.floor((y+.07)*30)*3.3,x*0],1),1.,2,7)>-.25)&(z>.10);c=mez(tono('#c2aa78')[None],tono('#5a4222')[None],np.clip(.25-.9*n+.7*(1-ao),0,1));c[ln]=tono('#1a0e08');pon(o,j,c*(.4+.7*ao)[:,None],2,.92);X=x
    for x0,rr in((-.026,1),(.034,.8)): e=j&(L((x-x0)/(.013*rr),(y-.116)/(.0085*rr))<1)&(z>.10);pon(o,e,tono('#050303')*U1(len(P)),2,.9)
    s=(L((x-.006)/.020,(y+.034)/.020)<1)&(z>.1465);pon(o,s,tono('#6a140c')*(.5+.6*ao)[:,None],13,.25);g=(~j)&(~s)&(boca_c(P,.94)<.004)&(z<.140);o['C'][g]*=.12;f=(z<-.085)&(np.abs(capu(P))>.010)&(y>.02);pon(o,f&(z<-.10-.0*y),mez(tono('#8a8276')[None],tono('#1c1714')[None],np.clip(.55-1.2*ruido(np.stack([x*30,y*8,z*0],1),1.,3,3)+.5*(1-ao),0,1)),12,.85);q=(L(x,y-.171)<.055)&(z>.150-3.2*x*x)&(y>.16)&(np.abs(np.abs(x)-.043)<.010);pon(o,q,tono('#4a4240')*U1(len(P)),9,.45,.8)
rapero=P_('mo_rapero',(-.150,-.112,-.200),(.150,.372,.182),.0145,3300,[ra_1,ra_2,ra_3],colr(piel_('#3a2f38','#120d12',3),ot_ra,2,.92),46,3)
# ---- El Alguacil: sombrero de ala vencida con sellos de plomo, y careta de hierro remachada donde iría la cara
def SOA(p): return gira(p-np.float32((0,.178,.004)),-.10,0,-.07)
def careta(p): return crn(p,.004,1.02)-.004
def al_1(p,d): x,y,z=p.T;c=careta(p);d=crn(p,0,1.)-.0015;m=np.maximum(cas(c-.004,.006),np.maximum(.030-z,np.maximum(y-.190,-.022-y+.25*np.abs(x))));k=np.maximum(np.abs(y-.121-.10*np.abs(x)*.5)-.0060,np.maximum(np.abs(np.abs(x)-.036)-.021,.09-z));m=np.maximum(m,-k);m=np.maximum(m,-np.maximum(np.maximum(np.abs(np.abs(x)-.0)-.0022,np.abs(y-.045)-.032),.09-z));n=np.maximum(np.abs(c-.005)-.0045,np.maximum(np.abs(np.abs(x)-.050+.0*y)-.0050,np.maximum(.03-z,np.maximum(y-.18,-.012-y))));m=une(m,n,.002);f=np.maximum(np.abs(c-.005)-.0050,np.maximum(np.abs(y-.151)-.0060,.03-z));return np.minimum(d,une(m,f,.002))
def al_2(p,d):
    q=SOA(p);x,y,z=q.T;r=L(x/1.05,z);a=np.arctan2(x,z);R=.258+.008*np.sin(a*2+1)+.006*ruido(np.stack([np.sin(a)*3,np.cos(a)*3,a*0],1),2.,3,5);u=np.clip((r-.095)/.16,0,1.3);yb=.030*u**1.6*np.cos(a*2+3.3)-.030*u**1.3+.040*u**2*sm(.6,1.,np.cos(a-1.9))+.006*np.sin(a*7+1)*u;al=np.maximum(np.maximum(np.abs(y-yb)-.0060,r-R),.076-r);bo=np.maximum(L(y-yb,(r-R))-.0088,.1-r);c=elip(q,(0,.010,0),(.098,.128,.112));c=resta(c,elip(q,(0,.150,.012),(.026,.034,.120)),.022);c=np.maximum(c,-.004-y);return np.minimum(d,une(une(al,bo,.003),c,.012)+.0012*ruido(p,40,3,2))
def al_3(p,d):
    q=SOA(p);x,y,z=q.T;c=elip(q,(0,.010,0),(.098,.128,.112));a=np.arctan2(x,z);b=np.maximum(np.abs(c-.003)-.0058,np.abs(y-.024)-.0125);d=une(d,b,.002)
    for t,s in((.55,1.),(1.05,.85),(1.5,1.05),(-.9,.9)): o=np.float32((np.sin(t)*.104,.022,np.cos(t)*.118));n=np.float32((np.sin(t),0,np.cos(t)));v=q-o;h=v@n;w=v-h[:,None]*n;rr=np.linalg.norm(w,axis=1);d=np.minimum(d,np.maximum(rr-.0165*s,np.abs(h-.004)-.0042))
    for i,(t,l) in enumerate(((-1.7,.16),(-1.9,.13))): # pluma de cuervo rota
        A=np.float32((np.sin(t)*.102,.03,np.cos(t)*.112));v=np.float32((-.25,.75,-.95+.4*i));v/=np.linalg.norm(v);w=np.float32((1,.2,0));w-=v*(w@v);w/=np.linalg.norm(w);m=np.cross(v,w);e=q-A;U=e@v;V=e@m;W=e@w;k=np.clip(U/l,0,1);d=np.minimum(d,np.maximum(np.maximum(np.abs(V)-.021*np.sin(np.pi*k**.6)-.0006-.0014*np.sin(U*380),np.abs(W-.1*np.abs(V))-.0024),np.maximum(-U,U-l)))
    return remaches(p,d,[(g*.050,yy,.118-.5*abs(yy-.09)) for g in(1,-1) for yy in(.012,.045,.080)]+[(xx,.152,.140-3*xx*xx) for xx in(-.06,-.03,0,.03,.06)],.0048)
def ot_al(P,N,ao,cx,cv,o):
    q=SOA(P);x,y,z=q.T;r=L(x/1.05,z);c=elip(q,(0,.010,0),(.098,.128,.112));h=((r>.088)&(y>-.070)&(P[:,1]>.10))|((c>-.013)&(y>-.004));n=ruido(P,18,4,3);pon(o,h,mez(tono('#3a2c24')[None],tono('#0f0a08')[None],np.clip(.35-.9*n+.8*(1-ao)+.3*cv,0,1))*(.35+.75*ao)[:,None]*(1+.8*sm(.5,.85,cx))[:,None],1,.72);b=h&(np.abs(y-.024)<.0145)&(np.abs(c-.004)<.0065);pon(o,b,tono('#3e0c08')*(.4+.8*ao)[:,None],2,.85)
    a=np.arctan2(x,z)
    for t,s in((.55,1.),(1.05,.85),(1.5,1.05),(-.9,.9)): oo=np.float32((np.sin(t)*.104,.022,np.cos(t)*.118));j=(np.linalg.norm(q-oo-np.float32((np.sin(t),0,np.cos(t)))*.005,axis=1)<.0185*s)&(c>.0075);pon(o,j,mez(tono('#8d8a86')[None],tono('#2a2624')[None],np.clip(.2+1.*(1-ao),0,1)),14,.4,.85)
    m=(~h)&(careta(P)>-.0015)&(P[:,2]>.026)&(P[:,1]<.194)&(P[:,1]>-.03);pon(o,m,mez(tono('#6a6462')[None],tono('#1c1412')[None],np.clip(.22-.8*n+.9*(1-ao)+.4*cv,0,1))*(.35+.8*ao)[:,None]*(1+.8*sm(.45,.85,cx))[:,None],9,.42,.85);X=np.abs(P[:,0]);e=(~h)&(np.abs(P[:,1]-.121-.05*X)<.0070)&(np.abs(X-.036)<.022)&(P[:,2]>.09)&(careta(P)<.0022);pon(o,e,tono('#030202')*U1(len(P)),2,.95)
alguacil=P_('mo_alguacil',(-.285,-.118,-.285),(.285,.345,.285),.0165,5200,[al_1,al_2,al_3],colr(piel_('#6a5a4c','#2a1f18'),ot_al,7,.7),42,3)
PIEZAS=[colgado,labriego,marmol,lancera,encerado,calcinado,ascuero,rapero,alguacil]
