# Armería: yelmos, hombreras, codales, rodilleras, escarpes y piezas de únicos. Referencias: arneses góticos de Augsburgo y Landshut, bacinetes con visor de pico, celadas con barbote,
# brigantinas italianas y capas pluviales bordadas (Met, Wallace Collection, KHM). Medidas en metros sobre el hueso; se esculpe a escala 5 y se estampa a .2 (piece() en armadura.js)
from base import *
E5=5.
esc=lambda f:(lambda p,d:f(p/E5,None if d is None else d/E5)*E5)
B5=lambda a,b:[tuple(v*E5 for v in a),tuple(v*E5 for v in b)]
cas=lambda d,g:np.abs(d+g*.5)-g*.5   # cáscara hacia dentro
gz=lambda x,w:np.exp(-(x/w)**2)
ae=lambda a:(a+np.pi)%(2*np.pi)-np.pi
def P_(n,a,b,res,tri,f,c,pl=36,agr=4,**k): return Pieza(n,Cuerpo(B5(a,b),res,tri,[esc(q) for q in f],c,pliegue=pl,suelo=0,suelto=.0006,agr=3),largo=k.get('largo',.9))
# acero con desgaste: claro en los cantos, óxido y mugre en los huecos. oro(P) da la parte de latón; otro(P) otra materia
def acero(base='#8d8b88',osc='#2c2624',ox='#5a3018',lat='#c08a3c',oro=None,otra=None,k_ox=.35,ru=.32,s=3):
    B,O_,X,LA,L2=tono(base),tono(osc),tono(ox),tono(lat),tono('#4a2c12')
    def f(P,N,ao,cx,cv):
        P=P/E5;n=ruido(P,16,4,s);n2=ruido(P,60,3,s+4);c=mez(B[None]*(1+.35*n2)[:,None],O_[None],np.clip(.12-.55*n+.55*cv+.55*(1-ao),0,1));kx=np.clip(sm(.05,.5,n+.45*cv-.4*cx+.35*(1-ao)-.35+k_ox),0,1);c=mez(c,X[None]*(.8+.5*n2)[:,None],kx*.8);i=np.zeros(len(P),int);r=ru+.32*kx+.10*n2;m=np.full(len(P),.90)-.55*kx;g=np.zeros(len(P))
        if oro is not None:
            q=np.clip(oro(P),0,1);la=mez(LA[None]*(1+.3*n2)[:,None],L2[None],np.clip(.05-.6*n+.8*cv+.7*(1-ao),0,1));c=mez(c,la,q);j=q>.5;i[j]=14;r=r*(1-q)+.28*q;m=m*(1-q)+.95*q
        c=c*(.26+.84*ao**1.15)[:,None]*(1+.75*sm(.45,.85,cx))[:,None];o=sal(c,i,np.clip(r,.16,.95),np.clip(m,0,1),g)
        if otra: o={k:np.array(v) for k,v in o.items()};otra(P,N,ao,cx,cv,o)
        return o
    return f
def pon(o,j,c,i,ru,me=0,gl=0):
    o['C'][j]=np.clip(c[j] if getattr(c,'ndim',1)==2 else c,0,1);o['id'][j]=i;o['ru'][j]=ru;o['me'][j]=me;o['gl'][j]=gl
hueso_c=lambda P,ao,cx,s=2:mez(tono('#cbb88e')[None],tono('#4a3520')[None],np.clip(.30-.9*ruido(P,18,4,s,(1,.4,1))+.8*(1-ao),0,1))*(.35+.75*ao)[:,None]*(1+.3*sm(.4,.8,cx))[:,None]
CZ=.040
def cr(p,cy,rx,ry,rz,cz=CZ): return elip(p,(0,cy,cz),(rx,ry,rz))
an=lambda p,cz=CZ:np.arctan2(p[:,0],p[:,2]-cz) # 0 al frente
def remaches(p,d,Q,r): 
    for q in Q: d=une(d,np.linalg.norm(p-np.float32(q),axis=1)-r,.001)
    return d
def aro(p,cy,rx,rz,g,h,cz=CZ): q=L(p[:,0]/rx,(p[:,2]-cz)/rz);return np.maximum(np.abs(q-1)*min(rx,rz)-g,np.abs(p[:,1]-cy)-h)
# ==== capacete: copa con cresta, ala ancha caída y aro remachado ====
def ca1(p,d):
    x,y,z=p.T;c=cas(cr(p,.150,.104,.112,.127),.007);return np.maximum(c,.160-y)
def ca2(p,d):
    x,y,z=p.T;a=an(p);q=L(x/.104,(z-CZ)/.127);yb=.166-.062*np.clip((q-1)/.72,0,1.3)**1.25+.012*np.cos(a*2);al=np.maximum(np.abs(y-yb)-.0035,np.maximum(q-1.70,.97-q)*.10);bo=L((q-1.70)*.115,y-yb)-.0055;return une(une(d,al*.8,.012),bo,.003)
def ca3(p,d):
    x,y,z=p.T;q=L(x/.104,(z-CZ)/.127);d=une(d,aro(p,.182,.106,.129,.0035,.010),.002);k=cr(p,.150,.104,.112,.127);d=une(d,np.maximum(np.maximum(np.abs(k)-.006+.5*np.abs(x),np.abs(x)-.010),.185-y),.004);a=an(p);return remaches(p,d,[(np.sin(t)*.1095,.182,CZ+np.cos(t)*.1325) for t in np.arange(14)/14*6.283],.0042)
def ca4(p,d):
    x,y,z=p.T
    for q,r in(((.085,.232,.115),.026),((-.02,.268,-.02),.030)): d=resta(d,elip(p,np.float32(q)*1.13+np.float32((0,-.02,-.004)),(r,r*.7,r)),.012)
    return d+.0011*ruido(p,38,3,2)
capacete=P_('aq_capacete',(-.20,.085,-.19),(.20,.275,.27),0.0145,3600,[ca1,ca2,ca3,ca4],acero('#8a8580',k_ox=.52,ru=.42),40)
# ==== bacinete con visor de pico (el Yelmo de Verdugo) ====
def bacin(p):
    x,y,z=p.T;c=(L(x/.106,(z-CZ+.006)/.128)-1)*.106;q=np.float32(p).copy();k=np.clip((y-.15)/.17,0,1);e=(np.sqrt((x/.106)**2+(np.maximum(y-.15,0)/.150)**2+((z-CZ+.006+.050*k**1.6)/(.128-.012*k))**2)-1)*.095;return np.where(y<.15,c*.9,e)
def ba1(p,d):
    x,y,z=p.T;s=bacin(p);s=np.maximum(cas(s,.007),y-.40);a=an(p);s=np.maximum(s,(-.012+.050*gz(a,.9)-y)*.9);ab=np.maximum(np.maximum(np.abs(x)-.082,y-.172),.05-z);return np.maximum(s,-ab)
def vis(p):
    x,y,z=p.T;t=np.clip((z-.045)/.205,0,1);r=.116*(1-t)**.62+.012;yc=.112-.040*t;h=.088*(1-t)**.70+.014;return (L(x/r,(y-yc)/h)-1)*np.minimum(r,h)*.75
def ba2(p,d):
    x,y,z=p.T;v=cas(vis(p),.006);v=np.maximum(v,.052-z);v=np.maximum(v,z-.252);v=np.maximum(v,(y-.176-.010*gz(x,.03))*.9);v=np.maximum(v,(-.004-y)*.9);k=np.abs(x);co=gz(x,.010)*.006*sm(.07,.12,z);v=v-co
    # labios de la vista, muy salientes, y su hendidura
    for s in(1,):
        lx=np.clip((np.abs(x)-.016)/.066,0,1);yl=.146-.006*lx;q=vis(p);la=np.maximum(np.abs(q-.004)-.007,np.abs(np.abs(y-yl)-.0085)-.0032);la=np.maximum(la,np.maximum(.013-k,k-.090));v=une(v,la,.003);v=np.maximum(v,-np.maximum(np.maximum(np.abs(y-yl)-.0052,np.abs(q)-.03),np.maximum(.017-k,k-.086)))
    return np.minimum(d,v)
def ba3(p,d):
    x,y,z=p.T;q=np.abs(vis(p))-.03 # respiraderos: hileras en el lado derecho y cruz en el izquierdo
    for i in range(4):
        for j in range(5-(i%2)):
            zz=.100+.024*j+.012*(i%2);yy=.106-.022*i-.10*(zz-.10);d=np.maximum(d,-np.maximum(q,np.maximum(L(y-yy,z-zz)-.0048,x)))
    d=np.maximum(d,-np.maximum(q,np.maximum(np.minimum(np.maximum(np.abs(y-.085)-.004,np.abs(z-.145)-.034),np.maximum(np.abs(z-.135)-.004,np.abs(y-.083)-.026)),-x)));return d
def ba4(p,d):
    x,y,z=p.T;s=bacin(p);d=une(d,np.maximum(np.maximum(np.abs(s)-.0055+.35*np.abs(x),np.abs(x)-.013),np.maximum(.176-y,y-.40)),.004)
    for g in(1,-1): d=une(d,np.maximum(L(y-.142,z-.052)-.021+.003*np.cos(8*np.arctan2(y-.142,z-.052)),np.abs(x-g*.108)-.007),.002);d=une(d,np.linalg.norm(p-np.float32((g*.116,.142,.052)),axis=1)-.008,.002)
    a=an(p);b=np.maximum(np.abs(s-.003)-.004,np.abs(y-(.006+.050*gz(a,.9)))-.0065);d=une(d,np.maximum(b,z-.10),.002);R=[(np.sin(t)*.1135,.006+.050*np.exp(-(t/.9)**2),CZ-.006+np.cos(t)*.1355) for t in list(np.arange(1.1,3.2,.23))+list(-np.arange(1.1,3.2,.23))];return remaches(p,d,R,.0036)+.0008*ruido(p,45,3,2)
def or_ba(P): x,y,z=P.T;a=an(P);b=(np.abs(y-(.006+.050*gz(a,.9)))<.0085)&(z<.10);return (b|((L(y-.142,z-.052)<.024)&(np.abs(x)>.098))|((np.abs(x)<.0065)&(z>.075)&(vis(P)>.002)&(y<.17))|((np.abs(x)<.0075)&(y>.18)&(bacin(P)>.0005)))*1.
def oj_ba(P,N,ao,cx,cv,o): pass
bacinete=P_('aq_bacinete',(-.135,-.035,-.125),(.135,.345,.265),0.0125,6800,[ba1,ba2,ba3,ba4],acero('#74726f',k_ox=.34,oro=or_ba),36,3)
# ==== celada gótica con barbote y corona de hierro (Condestable) ====
def cel(p,g=0): x,y,z=p.T;b=np.clip(-(z-.02),0,1);yy=y+.0*b;return (np.sqrt((x/(.106+g+.10*0*b))**2+((y-.140)/(.118+g))**2+((z-CZ)/(.130+g+.34*b*sm(.17,.05,y)))**2)-1)*.10
def ce1(p,d):
    x,y,z=p.T;a=an(p);s=cel(p);fl=.0042*np.abs(np.sin(a*7))*sm(.4,1.0,np.abs(a))*sm(.255,.19,y);s=cas(s-fl,.007);lo=.118-.062*sm(.9,2.5,np.abs(a));col=.030*sm(2.2,3.1,np.abs(a));return np.maximum(s,(lo-col-y)*.9)
def ce2(p,d): # visor corto con la vista y arista central
    x,y,z=p.T;a=an(p);s=cel(p,.007)-.010*gz(a,.16)*sm(.20,.12,y);v=np.maximum(cas(s,.006),np.maximum((.104-.014*gz(a,.25)-y)*.9,np.maximum(y-.178-.006*np.cos(a*3),np.abs(a)-1.62)));vi=np.maximum(np.abs(y-.1365-.0018*np.cos(a*2))-.0048,np.maximum(np.abs(a)-.86,-cel(p)-.03));la=np.maximum(np.abs(s-.003)-.004,np.maximum(np.abs(np.abs(y-.1365)-.0082)-.0026,np.abs(a)-.92));return np.maximum(np.minimum(d,une(v,la,.002)),-vi)
def ce3(p,d): # barbote: dos launas con quilla
    x,y,z=p.T;a=an(p,.030)
    for j,(y0,y1,g) in enumerate(((-.030,.062,.006),(.034,.112,.0))):
        q=(L(x/(.099+g+.10*np.clip(.04-y,0,.09)),(z-.030)/(.128+g+.16*np.clip(.05-y,0,.09)))-1)*.10-.013*gz(a,.13)-.0025*np.abs(np.sin(a*5))*sm(.25,.7,np.abs(a));t=np.maximum(cas(q,.006),np.maximum(np.maximum((y0+.026*sm(.3,1.5,np.abs(a))-y),y-y1-.008*gz(a,.25)),np.abs(a)-1.78));bo=np.maximum(np.abs(q-.002)-.0045,np.maximum(np.abs(y-y1-.008*gz(a,.25)+.004)-.004,np.abs(a)-1.76));d=np.minimum(d,une(t,bo,.002))
    for i in range(5): d=np.maximum(d,-np.maximum(L(np.abs(x)-.022-.013*i,y-.082+.003*i)-.0038,.08-z))
    return d
def ce4(p,d): # cresta, corona de puntas forjadas y roseta de los ejes
    x,y,z=p.T;s=cel(p);d=une(d,np.maximum(np.maximum(np.abs(s)-.011+.75*np.abs(x),np.abs(x)-.014),.17-y),.004);a=an(p,.030);rr=L(x/.103,(z-.030)/.125)
    c=np.maximum(np.abs(rr-1.0)*.10-.0045,np.abs(y-.196)-.0105);n=11;k=np.round(a/(2*np.pi/n));b=ae(a-k*2*np.pi/n);alt=.040+.030*(np.abs(k)%2==0)+.022*(k==0);h=np.clip((y-.200)/alt,0,1);w=.0135*(1-h)**.8*(1+.55*gz(h-.55,.16))+.0004;ri=1.0+.13*h-.05*h*h;t=np.maximum(np.maximum(np.abs(b*.112)-w,np.abs(rr-ri)*.10-.0042*(1-.6*h)+.10*np.abs(b*.112)),np.maximum(.196-y,y-.200-alt));d=np.minimum(d,une(c,t,.004))
    for g in(1,-1):
        q=p-np.float32((g*.112,.135,.030));r=L(q[:,1],q[:,2]);d=une(d,np.maximum(r-.0225-.0035*np.cos(6*np.arctan2(q[:,1],q[:,2])),np.abs(q[:,0])-.006),.002);d=une(d,L(q[:,0]-g*.005,q[:,1],q[:,2])-.0088,.002)
    return d+.0006*ruido(p,45,3,2)
def or_ce(P):
    x,y,z=P.T;a=an(P,.030);rr=L(x/.103,(z-.030)/.125);cor=(y>.1845)&(rr>.955);b=(np.abs(y-.108-.008*gz(a,.25))<.0045)&(z>0)&(rr<1.2);ej=(L(y-.135,z-.030)<.027)&(np.abs(x)>.105);lo=.118-.062*sm(.9,2.5,np.abs(an(P)))-.030*sm(2.2,3.1,np.abs(an(P)));bl=(np.abs(y-lo)<.007)&(np.abs(an(P))>1.6);cr_=(np.abs(x)<.006)&(y>.20)&(rr<.9)
    return (cor|b|ej|bl|cr_)*1.
celada=P_('aq_celada',(-.150,-.045,-.215),(.150,.320,.205),0.0125,8000,[ce1,ce2,ce3,ce4],acero('#4a494f','#141216',k_ox=.18,ru=.26,lat='#c9963f',oro=or_ce),36,3)
# ==== corona de cera: caperuza de cera derretida con cabos de vela (Corona de Cera, sobre la celada) ====
VEL=[(np.sin(a)*r,CZ-.012+np.cos(a)*r*1.12,h,w) for a,r,h,w in((0,.0,.120,.0165),(1.1,.040,.085,.0135),(2.3,.043,.105,.0145),(3.6,.040,.070,.013),(5.0,.043,.092,.0135),(.45,.078,.050,.0125),(1.55,.080,.066,.013),(2.7,.078,.040,.0125),(3.75,.082,.058,.0125),(4.7,.079,.036,.013),(5.8,.080,.060,.012))]
def ce_a(p,d):
    x,y,z=p.T;a=an(p);g=.010+.006*ruido(p,14,3,2);k=cr(p,.140,.108,.120,.132)-g;lo=.215-.055*np.clip(ruido(np.stack([np.sin(a)*2.2,a*0,np.cos(a)*2.2],1),1.7,3,5)+.15,0,1);d=np.maximum(k,lo-y)
    for i in range(17): # chorretones
        t=i*2.39996;l=.025+.075*((i*.618)%1)**1.6;A=np.float32((np.sin(t)*.108,.212,CZ+np.cos(t)*.131));d=une(d,cono(p,A,A*np.float32((1.045,1,1.03))+np.float32((0,-l,0)),.0085,.0042+.002*((i*.37)%1)),.018);B_=A*np.float32((1.045,1,1.03))+np.float32((0,-l,0));d=une(d,np.linalg.norm(p-B_,axis=1)-.0062,.008)
    return d
def ce_b(p,d):
    for x,z,h,w in VEL: y0=.225-.9*(x*x+(z-.03)**2)/.1;d=une(d,cono(p,(x,y0,z),(x*1.10,y0+h+.02,z*1.02),w*1.12,w)+.0016*ruido(p,60,2,3),.010);d=resta(d,np.linalg.norm(p-np.float32((x*1.10,y0+h+.02+w*1.05,z*1.02)),axis=1)-w*.72,.004)
    return d
def ce_c(p,d):
    for j,(x,z,h,w) in enumerate(VEL):
        y0=.225-.9*(x*x+(z-.03)**2)/.1
        for i in range(3): t=i*2.2+j;l=h*(.35+.6*((i*.618+j*.3)%1));A=np.float32((x*1.10+np.sin(t)*w*.95,y0+h+.018,z*1.02+np.cos(t)*w*.95));d=une(d,cono(p,A,A+np.float32((np.sin(t)*.003,-l,np.cos(t)*.003)),.0032,.0050),.004)
    return d
def c_cera(P,N,ao,cx,cv):
    P=P/E5;x,y,z=P.T;n=ruido(P,14,3,2);c=mez(tono('#e2cfa0')[None],tono('#8a5a2a')[None],np.clip(.15-.4*n+.9*(1-ao),0,1));ro=np.zeros(len(P))
    for j,(a,b,h,w) in enumerate(VEL):
        if j in(2,6,8): ro=np.maximum(ro,(L(x-a*1.05,z-b)<w*1.5)*(y>.19))
    c=mez(c,mez(tono('#a01c12')[None],tono('#3a0806')[None],np.clip(.9*(1-ao),0,1)),ro);tp=np.zeros(len(P))
    for a,b,h,w in VEL: y0=.225-.9*(a*a+(b-.03)**2)/.1;tp=np.maximum(tp,sm(.045,.0,np.abs(y-(y0+h+.02)))*(L(x-a*1.1,z-b*1.02)<w*1.4))
    return sal(c*(.4+.7*ao)[:,None]*(1+.55*tp)[:,None],13,.38,0,.10*tp)
cera=P_('aq_cera',(-.140,.085,-.125),(.140,.385,.205),0.0135,5200,[ce_a,ce_b,ce_c],c_cera,48,4)
# ==== celada de víbora ====
def vi1(p,d): x,y,z=p.T;a=an(p);s=cel(p);return np.maximum(cas(s,.007),(.128-.060*sm(1.0,2.4,np.abs(a))-y)*.9)
def hoc(p): x,y,z=p.T;t=np.clip((z-.10)/.115,0,1);return (L(x/(.094-.045*t**1.2),(y-.158+.020*t)/(.046-.016*t))-1)*.036
def vi2(p,d): # hocico: visera en cabeza de víbora, cejas y fosas
    x,y,z=p.T;q=np.maximum(hoc(p),np.maximum(z-.214+1.6*np.abs(x)**1.6,.075-z));q=np.maximum(q,(.134-.012*sm(.12,.2,z)-y));q=np.maximum(q,-(np.maximum(hoc(p)+.008,y-.150)));d=une(d,q,.012)
    for g in(1,-1): d=une(d,tubo(p,[(g*.022,.186,.170),(g*.056,.199,.140),(g*.088,.192,.095),(g*.110,.182,.040)],[.006,.0105,.010,.004],.01),.008);d=resta(d,elip(p,(g*.060,.170,.146),(.022,.0095,.016)),.004);d=resta(d,np.linalg.norm(p-np.float32((g*.017,.158,.206)),axis=1)-.0055,.003)
    return une(d,tubo(p,[(0,.186,.175),(0,.215,.125),(0,.262,.04),(0,.215,-.075),(0,.14,-.135)],[.004,.006,.008,.007,.003],.01),.008)
def vi3(p,d): # colmillos y carrilleras
    x,y,z=p.T
    for g in(1,-1): d=np.minimum(d,tubo(p,[(g*.040,.140,.178),(g*.044,.112,.180),(g*.040,.080,.168)],[.0085,.0062,.0006],.004));d=np.minimum(d,tubo(p,[(g*.066,.138,.150),(g*.070,.122,.150),(g*.067,.104,.143)],[.0065,.0045,.0006],.004))
    a=an(p);s=(L(x/.100,(z-CZ)/.120)-1)*.10;c=np.maximum(cas(s,.005),np.maximum(np.maximum(np.abs(np.abs(a)-1.28)-.40+.9*np.clip(.09-y,0,.1),y-.135),.018-y));return une(d,c,.003)
def vi4(p,d):
    x,y,z=p.T;a=an(p);u=a*.112/.0165;v=y/.0135;v0=np.floor(v);u=u+.5*(v0%2);f=np.stack([(u%1)-.5,(v%1)],1);e=np.maximum(np.abs(f[:,0])*1.6+(1-f[:,1])*.6,0);hoj=(y>.185)|(z<.02);return d-np.where(hoj&(np.abs(cel(p))<.012),.0030*np.clip(1-e,0,1)**.5,0)+.0006*ruido(p,45,3,2)
def or_vi(P): x,y,z=P.T;a=an(P);lo=.128-.060*sm(1.0,2.4,np.abs(a));return ((np.abs(y-lo)<.0065)&(np.abs(a)>1.3)&(np.abs(cel(P))<.012)|((np.abs(x)<.007)&(y>.19)&(cel(P)>.002)))*1.
def ot_vi(P,N,ao,cx,cv,o):
    x,y,z=P.T;j=(y<.141)&(z>.135)&(np.abs(x)>.028)&(np.abs(x)<.080);pon(o,j,hueso_c(P,ao,cx),13,.35);j=(L((np.abs(x)-.060)/.020,(y-.170)/.0085,(z-.146)/.022)<1.0);pon(o,j,tono('#ff9a20')*np.ones((len(P),1)),13,.2,0,.55)
vibora=P_('aq_vibora',(-.140,.010,-.215),(.140,.285,.225),0.0125,6800,[vi1,vi2,vi3,vi4],acero('#6d7455','#1c2014',k_ox=.22,ru=.34,lat='#b5803c',oro=or_vi,otra=ot_vi),38,3)
# ==== yelmo de guiverno: calavera de hierro con cuernos, pico nasal y mandíbula ====
def gu1(p,d): x,y,z=p.T;a=an(p);return np.maximum(cas(cel(p),.008),(.140-.070*sm(.9,2.4,np.abs(a))-y)*.9)
def gu2(p,d):
    x,y,z=p.T;q=tubo(p,[(0,.240,.115),(0,.195,.168),(0,.150,.192),(0,.108,.186)],[.012,.020,.0165,.003],.02);d=une(d,q,.016)
    for g in(1,-1):
        d=une(d,tubo(p,[(g*.012,.178,.178),(g*.046,.192,.158),(g*.085,.186,.110),(g*.116,.172,.045),(g*.128,.176,-.02)],[.007,.0135,.0135,.010,.001],.014),.010)
        # mandíbula: placas a los lados con dientes
        d=une(d,np.maximum(elip(p,(g*.093,.070,.070),(.013,.070,.056)),-elip(p,(g*.070,.090,.125),(.05,.040,.040))),.008);d=une(d,tubo(p,[(g*.102,.120,.03),(g*.100,.050,.045),(g*.082,.012,.095),(g*.044,.002,.138)],[.010,.012,.011,.003],.012),.008)
        for i in range(4): u=i/3;d=np.minimum(d,cono(p,(g*(.090-.030*u),.020+.0*u,.080+.045*u),(g*(.092-.030*u),.046+.006*(i%2),.088+.045*u),.0052,.0006))
    return d
def cuerno(p,g,P,R,n): 
    d=tubo(p,[(g*a,b,c) for a,b,c in P],R,.02);t=np.linalg.norm(p-np.float32((g*P[0][0],P[0][1],P[0][2])),axis=1);return d-.0016*np.cos(t*n)*sm(.26,.1,t)
def gu3(p,d):
    for g in(1,-1):
        d=une(d,cuerno(p,g,[(.080,.205,.040),(.128,.250,.020),(.158,.300,-.045),(.150,.352,-.125),(.118,.385,-.195)],[.023,.0205,.0165,.0105,.0008],300),.010);d=une(d,cuerno(p,g,[(.096,.160,.000),(.142,.172,-.035),(.166,.196,-.092),(.160,.222,-.145)],[.0155,.013,.0085,.0008],330),.008);d=une(d,cuerno(p,g,[(.098,.105,-.02),(.132,.100,-.055),(.146,.108,-.100)],[.011,.008,.0006],340),.006)
    for i in range(6): t=i/5;d=une(d,cono(p,(0,.236+.022*np.sin(t*2.4)-.060*t*t,.085-.17*t),(0,.275+.030*np.sin(t*2.6)-.075*t*t,.050-.19*t),.0105,.0006),.006)
    return d
def gu4(p,d): x,y,z=p.T;c=celda(p,46,3);k=np.abs(cel(p))<.014;return d+np.where(k,.0028*sm(.18,.0,c[:,1]-c[:,0]),0)+.0008*ruido(p,45,3,2)
def esc_gu(P):
    x,y,z=np.abs(P[:,0]),P[:,1],P[:,2];return x,y,z
def ot_gu(P,N,ao,cx,cv,o):
    x,y,z=esc_gu(P);d=np.minimum(np.minimum(tubo(P*np.float32([0,1,1])+np.stack([x,x*0,x*0],1),[(.080,.205,.040),(.128,.250,.020),(.158,.300,-.045),(.150,.352,-.125),(.118,.385,-.195)],[.023,.0205,.0165,.0105,.0008],.02),tubo(P*np.float32([0,1,1])+np.stack([x,x*0,x*0],1),[(.096,.160,.000),(.142,.172,-.035),(.166,.196,-.092),(.160,.222,-.145)],[.0155,.013,.0085,.0008],.02)),tubo(P*np.float32([0,1,1])+np.stack([x,x*0,x*0],1),[(.098,.105,-.02),(.132,.100,-.055),(.146,.108,-.100)],[.011,.008,.0006],.02));j=(d<.004)&(cel(P)>.006);c=hueso_c(P,ao,cx);pun=sm(.24,.37,y)+sm(-.06,-.15,z)*.6;c=mez(c,tono('#1c1411')[None],np.clip(pun,0,.92));pon(o,j,c,5,.42)
    j=(x<.014)&(y>.20)&(cel(P)>.010)&(z<.10);pon(o,j,hueso_c(P,ao,cx),5,.45);j=(x>.05)&(x<.10)&(y>.018)&(y<.056)&(z>.078)&(ao>.2)&(np.abs(N[:,0])>2);pon(o,j,hueso_c(P,ao,cx),13,.35)
guiverno=P_('aq_guiverno',(-.190,-.020,-.215),(.190,.400,.215),0.0135,8200,[gu1,gu2,gu3,gu4],acero('#5b4640','#1a1210',ox='#4a2214',k_ox=.22,ru=.36,otra=ot_gu),40,3)
# ==== corona de astas ====
AST=[([(.052,.186,.075),(.088,.235,.050),(.132,.300,.020),(.150,.385,-.010),(.128,.470,.005)],[.0125,.0115,.0105,.0085,.0008]),([(.075,.215,.060),(.088,.255,.105),(.080,.300,.130)],[.0095,.0070,.0006]),([(.116,.275,.030),(.165,.310,.050),(.190,.362,.055)],[.0090,.0068,.0006]),([(.148,.365,-.002),(.186,.410,-.020),(.200,.455,-.035)],[.0080,.0056,.0006]),([(.140,.420,-.002),(.112,.440,.040),(.098,.478,.052)],[.0070,.0050,.0006]),([(.140,.330,.005),(.130,.350,-.050),(.142,.395,-.085)],[.0078,.0056,.0006])]
def as1(p,d): # diadema con picos ojivales
    x,y,z=p.T;a=an(p);rr=L(x/.094,(z-CZ)/.121);yb=.172+.016*np.cos(a)*0+.010*gz(a,.5);h=.012+.016*np.abs(np.cos(a*6))**3+.020*gz(a,.18);return np.maximum(np.abs(rr-1.0)*.09-.0045,np.maximum(yb-.010-y,y-yb-h))
def as2(p,d):
    q=np.stack([np.abs(p[:,0]),p[:,1],p[:,2]],1);k=None
    for P,R in AST: e=tubo(q,P,R,.012);k=e if k is None else une(k,e,.010)
    k=k+.0016*ruido(p,55,3,3,(1,.35,1));o=une(np.float32(d),k,.006);o=une(o,np.linalg.norm(q-np.float32((.050,.184,.078)),axis=1)-.0175-.003*ruido(p,80,2,1),.004);return o
def as3(p,d): # cadenillas de cuentas de hueso y joya
    x,y,z=p.T;d=une(d,elip(p,(0,.198,CZ+.126),(.0125,.0175,.009)),.002);d=une(d,np.maximum(L(x/.0175,(y-.198)/.0235)-1,np.abs(z-CZ-.121)-.005),.002);return d
def ot_as(P,N,ao,cx,cv,o):
    q=np.stack([np.abs(P[:,0]),P[:,1],P[:,2]],1);k=np.min([tubo(q,a,b,.012) for a,b in AST],0);k=np.minimum(k,np.linalg.norm(q-np.float32((.050,.184,.078)),axis=1)-.018);j=k<.0045;c=mez(hueso_c(P,ao,cx),tono('#3a2416')[None],np.clip(.75*sm(.30,.19,P[:,1])+.4*ruido(P,20,3,4),0,.9));pon(o,j,c,5,.5);j=(L(P[:,0]/.0135,(P[:,1]-.198)/.0185)<1)&(P[:,2]>CZ+.1255);pon(o,j,tono('#8a4ad8')*np.ones((len(P),1)),13,.08,0,.35)
astas=P_('aq_astas',(-.215,.150,-.110),(.215,.490,.185),0.0125,6000,[as1,as2,as3],acero('#b88a44','#3a220e',ox='#6a3a18',k_ox=.15,ru=.28,otra=ot_as),40,3)
# ==== halo de cadenas: rosetón de iglesia detrás de la cabeza ====
def ha1(p,d): # plano xy, centro 0; radio .2
    x,y,z=p.T;r=L(x,y);a=np.arctan2(x,y);d=np.minimum(L(r-.170,z)-.0085,L(r-.112,z)-.0060)
    k=12;b=ae(a-np.round(a/(2*np.pi/k))*2*np.pi/k);e=np.maximum(np.maximum(np.abs(b*r)-.0036,np.abs(z)-.005),np.maximum(.112-r,r-.170));d=une(d,e,.006)
    b2=ae(a-(np.floor(a/(2*np.pi/k))+.5)*2*np.pi/k);cx,cy=.146*np.sin(b2)*0+0,0;q=L(r*np.sin(b2),r*np.cos(b2)-.138);d=une(d,L(q-.0235,z)-.0036,.004);return d
def ha2(p,d):
    x,y,z=p.T;r=L(x,y);a=np.arctan2(x,y);k=24;n=np.round(a/(2*np.pi/k));b=ae(a-n*2*np.pi/k);l=np.where(n%2==0,.062,.026)+np.where(np.abs(n)<.5,.030,0);t=np.clip((r-.172)/l,0,1);on=np.where(n%2==0,.0,.006*np.sin(t*9)*(1-t));w=.0088*(1-t)**.8+.0004;d=une(d,np.maximum(np.maximum(np.abs(b*r-on)-w,np.abs(z)-.0045*(1-.6*t)),np.maximum(.170-r,r-.172-l)),.003)
    k=12;n=np.round(a/(2*np.pi/k));b=ae(a-n*2*np.pi/k);return une(d,L(b*r,r*np.cos(b)-.170,z)-.0125,.002)
def ot_ha(P,N,ao,cx,cv,o): x,y,z=P.T;r=L(x,y);a=np.arctan2(x,y);n=np.round(a/(2*np.pi/12));b=ae(a-n*2*np.pi/12);j=(L(b*r,r*np.cos(b)-.170)<.0085)&(z>.006);pon(o,j,tono('#a01a14')*np.ones((len(P),1)),13,.10,0,.06)
halo=P_('aq_halo',(-.275,-.250,-.018),(.275,.285,.018),0.011,5200,[ha1,ha2],acero('#b88a44','#2e1a0c',ox='#5a3018',k_ox=.22,ru=.28,otra=ot_ha),40,3)
# ==== máscara del Acreedor: rostro de oro con monedas en los ojos y una balanza en la frente ====
def ma1(p,d):
    x,y,z=p.T;s=cr(np.stack([x*(1+.55*sm(.085,.0,y)+.10*sm(.15,.21,y)),y,z],1),.105,.093,.122,.122)-.012*gz(x,.012)*gz(y-.105,.035)*1.6-.006*gz(L((np.abs(x)-.045)/1,(y-.080)),.022)-.007*gz(y-.150-.10*np.abs(x),.012)*sm(.078,.05,np.abs(x))+.008*gz(L((np.abs(x)-.037),(y-.128)*1.3),.022);k=np.maximum(cas(s,.006),np.maximum(.062-z,np.maximum(y-.205,-.002+.35*np.abs(x)*0-y)));bo=np.maximum(np.abs(y-.052-.004*np.cos(x*60))-.0028,np.maximum(np.abs(x)-.026,-s-.02));return np.maximum(k,-bo)
def ma2(p,d):
    x,y,z=p.T;X=np.abs(x);c=np.float32((.0375,.128,.139));q=np.stack([X,y,z],1)-c;n=np.float32((.30,.02,.954));n/=np.linalg.norm(n);h=q@n;r=np.sqrt(np.clip((q*q).sum(1)-h*h,0,None));m=np.maximum(r-.0275,np.abs(h)-.0045);m=np.minimum(m,np.maximum(np.abs(r-.0255)-.0028,np.abs(h)-.0065));m=np.maximum(m,-np.maximum(np.maximum(np.abs(q[:,0])-.0036,np.abs(q[:,1])-.0155),-h-.01));d=une(d,m,.002)
    d=une(d,np.minimum(np.maximum(np.maximum(np.abs(y-.196-.30*0*X)-.0030,X-.050),np.abs(cr(p,.105,.093,.122,.122)-.004)-.006),np.maximum(np.maximum(np.abs(X-.046)-.0016,np.abs(y-.186)-.010),np.abs(cr(p,.105,.093,.122,.122)-.004)-.006)),.002);return d
def ma3(p,d): n=.010*ruido(p,30,3,3);x,y,z=p.T;g=np.abs(x-.020-.28*(y-.10)-n)-.0011-.0016*sm(.10,.02,y);return np.maximum(d,-np.where((y<.118)&(x>0),g,1.))+.0006*ruido(p,50,3,2)
def ot_ma(P,N,ao,cx,cv,o): x,y,z=P.T;j=(np.abs(np.abs(x)-.0375)<.0050)&(np.abs(y-.128)<.0165)&(z>.10)&(cv>.2);pon(o,j,tono('#ffb030')*np.ones((len(P),1)),13,.2,0,.9)
mirada=P_('aq_mirada',(-.110,-.018,.050),(.110,.218,.185),0.0105,4200,[ma1,ma2,ma3],acero('#c9963f','#3a1f0c',ox='#6a3a18',k_ox=.10,ru=.24,otra=ot_ma),40,3)
# ==== hombreras: hombro izquierdo, x hacia fuera, brazo hacia -y ====
def launa(p,i,a0,R,ab,aco=0,g=.0055,pt=.0,qu=0.,c=(0,0,0)): # banda i girada a0 sobre z. R radios; ab ancho angular
    q=gira(p-np.float32(c),0,0,a0);x,y,z=q.T;s=(L(x/R[0],y/R[1],z/R[2])-1)*min(R);t=np.arctan2(-y,x);w=np.abs(z)/R[2];s=s-qu*gz(z,.012)-aco*np.abs(np.sin(np.arctan2(z,np.abs(x)+.03)*9));lo=t-ab[1]-pt*gz(z,.030)+.18*w*w;return np.maximum(cas(s,g),np.maximum(lo,ab[0]-t)*.08),np.maximum(np.abs(s-.0015)-.0050,np.abs(lo+.05)*.08-.0042),np.maximum(ab[0]-t,-9)*.08
def h1a(p,d):
    for i,(a0,R,ab) in enumerate(((.66,(.114,.106,.116),(-1.6,.58)),(.36,(.110,.104,.110),(-.35,.50)),(.10,(.104,.100,.104),(-.35,.52)),(-.10,(.098,.096,.098),(-.35,.54)))):
        k,b,c=launa(p,i,a0,R,ab,.0,.0055,.0,.004,(-.002*i,-.030*i,0));k=une(k,b,.002);d=k if d is None else np.minimum(d,k)
    return d
def h1b(p,d):
    Q=[]
    for i,(a0,R) in enumerate(((.66,.114),(.36,.110),(.10,.104),(-.10,.098))):
        for g in(1,-1): t=.28-a0;Q.append((np.cos(t)*R*.70-.002*i,-np.sin(t)*R*.70-.030*i,g*R*.74))
    x,y,z=p.T;q=p-np.float32((.045,.098,0));return remaches(p,d,Q,.0050)+.0010*ruido(p,40,3,2)
hombro1=P_('aq_hombro1',(-.095,-.215,-.130),(.135,.130,.130),0.0135,2600,[h1a,h1b],acero('#8a8580',k_ox=.50,ru=.40),40)
def h2a(p,d): # tejado grande acanalado en abanico y tres launas en punta
    for i,(a0,R,ab,pt,ac) in enumerate(((.66,(.128,.120,.136),(-1.75,.60),.10,.0046),(.36,(.122,.116,.126),(-.35,.50),.14,.0036),(.10,(.115,.110,.118),(-.35,.52),.18,.0032),(-.12,(.107,.104,.108),(-.35,.54),.24,.0028))):
        k,b,c=launa(p,i,a0,R,ab,ac,.0055,pt,.005,(-.003*i,-.032*i,0));k=une(k,b,.002);d=k if d is None else np.minimum(d,k)
    return d
def h2b(p,d): # bufa: chapa de pie que guarda el cuello
    x,y,z=p.T;q=p-np.float32((-.030,.085,.004));u=np.arctan2(q[:,2],.10-q[:,0]*0+0*q[:,0]);xx=-.052+.55*(z-.004)**2/.12+.18*np.clip(y-.09,0,1);h=.118-3.0*(z-.004)**2+.022*np.cos(z*70)*0;s=np.maximum(np.abs(x-xx)-.0032,np.maximum(y-.070-h,.050-y)*.8);s=np.maximum(s,np.abs(z-.004)-.112);bo=np.maximum(L(x-xx,(y-.070-h)*.9)-.0062,np.abs(z-.004)-.110);s=s-.0016*np.abs(np.sin(z*85))*0;return une(d,une(s,bo,.002),.010)
def h2c(p,d): # roseta de latón en lo alto del brazo y remaches
    c=np.float32((.100,.052,.0));n=np.float32((.86,.51,0));q=p-c;h=q@n;v=q-h[:,None]*n;r=np.linalg.norm(v,axis=1);a=np.arctan2(v[:,2],v[:,1]*.86-v[:,0]*.51);d=une(d,np.maximum(r-.0275*(1+.14*np.cos(a*8)),np.abs(h-.012)-.0055),.002);d=une(d,np.linalg.norm(p-c-n*.017,axis=1)-.0105,.002);Q=[]
    for i,(a0,R) in enumerate(((.36,.122),(.10,.115),(-.12,.107))):
        for g in(1,-1): t=.28-a0;Q.append((np.cos(t)*R*.72-.003*i,-np.sin(t)*R*.72-.032*(i+1),g*R*.74))
    return remaches(p,d,Q,.0046)+.0005*ruido(p,45,3,2)
def or_h2(P):
    x,y,z=P.T;o=np.zeros(len(P))
    for i,(a0,R,ab,pt) in enumerate(((.66,(.128,.120,.136),.60,.10),(.36,(.122,.116,.126),.50,.14),(.10,(.115,.110,.118),.52,.18),(-.12,(.107,.104,.108),.54,.24))):
        q=gira(P-np.float32((-.003*i,-.032*i,0)),0,0,a0);s=(L(q[:,0]/R[0],q[:,1]/R[1],q[:,2]/R[2])-1)*min(R);t=np.arctan2(-q[:,1],q[:,0]);w=np.abs(q[:,2])/R[2];lo=t-ab-pt*gz(q[:,2],.030)+.18*w*w;o=np.maximum(o,(i==0)*(np.abs(s-.003)<.0055)*(np.abs(lo+.05)<.075))
    c=np.float32((.100,.052,.0));o=np.maximum(o,np.linalg.norm(P-c-np.float32((.86,.51,0))*.012,axis=1)<.033);h=.118-3.0*(z-.004)**2;return np.maximum(o,(np.abs(y-.070-h)<.0085)*(x<-.02))
hombro2=P_('aq_hombro2',(-.110,-.235,-.150),(.155,.200,.150),0.013,5200,[h2a,h2b,h2c],acero('#4a494f','#141216',k_ox=.18,ru=.26,lat='#c9963f',oro=or_h2),36,3)
def h3a(p,d): # guiverno: escudetes con quilla en tres filas
    x,y,z=p.T;d=np.maximum(cas(elip(p,(0,-.004,0),(.106,.104,.110)),.006),np.maximum(-.035-x,-.105-y))
    for f in range(4):
        n=(3,4,5,5)[f];t=.95-.55*f
        for i in range(n):
            u=(i-(n-1)/2)/max(1,(n-1)/2)*(.55+.14*f);o=np.float32((np.cos(t)*np.cos(u),np.sin(t),np.cos(t)*np.sin(u)+.35*np.sin(u)));o/=np.linalg.norm(o);c=o*.103;ab=np.float32((np.sin(t)*np.cos(u),-np.cos(t),np.sin(t)*np.sin(u)));ab=ab-o*(ab@o);ab/=np.linalg.norm(ab);la=np.cross(o,ab);q=p-c;U=q@la;V=q@ab;W=q@o;w=.034*np.clip(1-np.clip((V-.004)/.048,0,1)**2,0,1)**.7;e=np.maximum(np.maximum(np.abs(U)-w-.0005,V-.052),-.030-V);h=.010+.006*np.clip(V/.05,-.3,1)-.18*np.abs(U)*1.0-6*U*U*0+.0045*gz(U,.004);d=np.minimum(d,np.maximum(e*.75,np.abs(W-h)-.0034))
    return d
def h3b(p,d):
    for P,R in(([(.045,.090,.010),(.085,.150,-.010),(.100,.205,-.060)],[.019,.0135,.0008]),([(.080,.070,.046),(.130,.105,.055),(.160,.150,.040)],[.0145,.010,.0007]),([(.080,.070,-.046),(.130,.105,-.065),(.155,.145,-.105)],[.0145,.010,.0007]),([(.106,.015,.0),(.150,.030,.0),(.182,.066,-.012)],[.0125,.0085,.0006])): t=np.linalg.norm(p-np.float32(P[0]),axis=1);d=une(d,tubo(p,P,R,.02)-.0012*np.cos(t*300),.006)
    return d+.0008*ruido(p,45,3,2)
def ot_h3(P,N,ao,cx,cv,o):
    k=None
    for A,R in(([(.045,.090,.010),(.085,.150,-.010),(.100,.205,-.060)],[.019,.0135,.0008]),([(.080,.070,.046),(.130,.105,.055),(.160,.150,.040)],[.0145,.010,.0007]),([(.080,.070,-.046),(.130,.105,-.065),(.155,.145,-.105)],[.0145,.010,.0007]),([(.106,.015,.0),(.150,.030,.0),(.182,.066,-.012)],[.0125,.0085,.0006])):
        e=tubo(P,A,R,.02);k=e if k is None else np.minimum(k,e)
    n=ruido(P,14,4,6);r=np.linalg.norm(P,axis=1);c=mez(tono('#5a2a22')[None],tono('#1a0c0e')[None],np.clip(.35-.9*n+.8*(1-ao),0,1))*(.35+.8*ao)[:,None]*(1+.9*sm(.4,.8,cx))[:,None];pon(o,np.ones(len(P),bool),c,5,.42,.12);j=k<.0035;pon(o,j,mez(hueso_c(P,ao,cx),tono('#1c1411')[None],np.clip(sm(.13,.22,r),0,.9)),5,.42)
hombro3=P_('aq_hombro3',(-.075,-.145,-.150),(.195,.215,.150),0.013,5000,[h3a,h3b],acero(otra=ot_h3),38,3)
# ==== codal y rodillera con ala en concha (lado izquierdo: ala hacia x+). Codo hacia -z, rodilla hacia +z ====
def concha(p,c,sg,R,n,g=.004): # abanico en el plano yz, a x fijo, algo curvado
    q=p-np.float32(c);x,y,z=q.T;z=z*sg;r=L(y,z);a=np.arctan2(y,z);R_=R*(.74+.26*np.cos(a))*(1-.10*np.abs(np.cos(a*.5))**14)*(1+.05*np.abs(np.cos(a*n*.5)));xx=.022*(r/R)**2+.0045*np.cos(a*n)*np.clip(r/R,0,1);return np.maximum(np.abs(x-xx)-g*.5,(r-R_)*.8),np.maximum(np.abs(x-xx)-.0045,np.abs(r-R_+.004)*.8-.0045)
def co1(p,d): x,y,z=p.T;s=elip(p,(0,0,-.006),(.060,.066,.064));s=s-.010*gz(L(x,y),.020)*(z<0);return np.maximum(cas(s,.006),z-.030)
def co2(p,d): a,b=concha(p,(.056,0,.004),1,.074,9);return une(d,une(a,b,.002),.006)
def co3(p,d):
    x,y,z=p.T
    for g in(1,-1): s=elip(p,(0,g*.050,-.002),(.057,.046,.058));d=np.minimum(d,np.maximum(cas(s-.002,.005),np.maximum(np.maximum(.034-g*y,g*y-.070),z-.026)))
    return une(d,elip(p,(.060,0,.004),(.010,.015,.015)),.002)+.0005*ruido(p,45,3,2)
def or_co(sg,R): 
    def f(P): q=P-np.float32((.056,0,.004));y,z=q[:,1],q[:,2]*sg;r=L(y,z);a=np.arctan2(y,z);R_=R*(.74+.26*np.cos(a))*(1-.10*np.abs(np.cos(a*.5))**14)*(1+.05*np.abs(np.cos(a*4.5)));return ((r<.017)&(P[:,0]>.060))*1.
    return f
codal=P_('aq_codal',(-.070,-.095,-.095),(.105,.095,.095),0.011,2000,[co1,co2,co3],acero('#6a686a','#1c181a',k_ox=.22,ru=.28,lat='#c9963f',oro=or_co(1,.074)),36,3)
def ro1(p,d): x,y,z=p.T;s=elip(p,(0,0,.008),(.076,.082,.084));s=s-.010*gz(x,.012)*(z>0);return np.maximum(cas(s,.006),-.028-z)
def ro2(p,d): a,b=concha(p,(.070,0,.004),-1,.088,9);return une(d,une(a,b,.002),.006)
def ro3(p,d):
    x,y,z=p.T
    for g in(1,-1):
        for j in(0,1): s=elip(p,(0,g*(.056+.026*j),.004),(.074,.052,.078))-.010*gz(x,.012)*(z>0);d=np.minimum(d,np.maximum(cas(s-.002*(1-j),.005),np.maximum(np.maximum(g*.0+.040+.028*j-g*y,g*y-.080-.026*j-.016*gz(x,.025)),-.024-z)))
    return une(d,elip(p,(.075,0,.004),(.011,.017,.017)),.002)+.0005*ruido(p,45,3,2)
def or_ro(P): q=P-np.float32((.070,0,.004));y,z=q[:,1],-q[:,2];r=L(y,z);a=np.arctan2(y,z);R_=.088*(.74+.26*np.cos(a))*(1-.10*np.abs(np.cos(a*.5))**14)*(1+.05*np.abs(np.cos(a*4.5)));return ((r<.019)&(P[:,0]>.075))*1.
rodilla=P_('aq_rodilla',(-.085,-.140,-.115),(.125,.140,.110),0.0115,2400,[ro1,ro2,ro3],acero('#6a686a','#1c181a',k_ox=.22,ru=.28,lat='#c9963f',oro=or_ro),36,3)
# ==== escarpe: hueso del pie en el tobillo, suelo en y=-.078, punta hacia +z ====
def pie(p,L_,pu): 
    x,y,z=p.T;t=np.clip((z+.085)/(L_+.085),0,1);w=(.040+.019*np.clip(np.sin(np.clip(t*1.45,0,1)*np.pi),0,1)**1.2)*np.clip((1-t)/.42,0,1)**(.80 if pu else .45)*np.clip((t+.03)/.10,0,1)**.5+.0015;x0=.010*np.sin(t*3.1);h=.078+.034*sm(.36,.10,t)-.060*sm(.22,.95,t)+(.012*sm(.85,1,t) if pu else 0);y0=-.078;yy=(y-y0)/np.maximum(h,.012);return np.maximum(np.maximum((L((x-x0)/w,np.clip(yy,0,9)**1.15)-1)*np.minimum(w,h)*.75,(y-y0-h)*.8),np.maximum(y0-y,np.maximum(z-L_,-.092-z))),t
def es1(p,d): return pie(p,.310,1)[0]
def es2(p,d): # launas solapadas y quilla
    x,y,z=p.T;q,t=pie(p,.310,1);u=(z+1.1*np.abs(x)*.35-.030)/.0245;f=u%1;k=(z>.030)&(z<.215)&(y>-.070);return d-np.where(k,.0055*(1-f)**1.5-.001,0)-.0042*gz(x-.010*np.sin(t*3.1),.006)*(y>-.06)*sm(.02,.06,z)*sm(.27,.20,z)
def es3(p,d): # suela, vuelta del tobillo, hebilla
    x,y,z=p.T;q,t=pie(p,.310,1);d=une(d,np.maximum(q-.0045,np.maximum(y+.068,-.079-y)),.002);d=resta(d,elip(p,(0,.045,-.012),(.048,.055,.060)),.01);return remaches(p,d,[(g*(.050+.004*np.sin(i*1.2)),-.046,.045+.049*i) for g in(1,-1) for i in range(3)],.0044)+.0005*ruido(p,45,3,2)
def ot_es(P,N,ao,cx,cv,o): j=(P[:,1]<-.0665);pon(o,j,tono('#1c120c')*np.ones((len(P),1)),1,.8)
escarpe=P_('aq_escarpe',(-.085,-.085,-.100),(.085,.055,.320),0.0115,2400,[es1,es2,es3],acero('#6a686a','#1c181a',k_ox=.26,ru=.30,otra=ot_es),36,3)
# ==== bota de cuero: arrugas en el empeine y el tobillo, costura, correa y suela claveteada ====
def bo1(p,d): x,y,z=p.T;q,t=pie(p,.262,0);ca=np.maximum(L(x/(.050+.012*sm(.03,.16,y)),(z+.012+.10*np.clip(y-.03,0,1)*.2)/(.060+.010*sm(.03,.16,y)))-1,0)*0;c=(L(x/(.049+.014*sm(.03,.17,y)),(z+.014)/(.061+.010*sm(.03,.17,y)))-1)*.05;c=np.maximum(c,np.maximum(-.05-y,y-.165));return une(q-.004,c,.030)
def bo2(p,d):
    x,y,z=p.T;w=.0034*np.sin((y*1.0+z*.55)*170+2.2*np.sin(x*60)+2*ruido(p,9,2,3))*sm(-.055,-.02,y)*sm(.13,.05,y)*sm(-.075,-.01,z)*sm(.17,.08,z);d=d-w+.0016*ruido(p,26,3,2);pu=np.abs(z-.170-.35*x*x/.05)-.0012;return np.maximum(d,-np.maximum(pu,np.abs(d+.0)-.0022)) if 0 else d+.0022*gz(z-.172+2.2*x*x,.0035)*(y>-.066)
def bo3(p,d):
    x,y,z=p.T;q,t=pie(p,.268,0);d=une(d,np.maximum(q-.0085,np.maximum(y+.063,-.079-y)),.002);d=np.maximum(d,-(np.maximum(np.maximum(-.0-z,z-.052),np.maximum(y+.071,-1))*1.));k=np.maximum(np.abs(bo1(p,None)-.002)-.0040,np.abs(y+.012-(z-.02)*.62)-.0095);k=np.maximum(k,-.02-z);d=une(d,np.maximum(k,z-.115),.002);d=une(d,np.maximum(np.abs(L(y-.004,z-.028)-.0145)-.0028,np.abs(x-.054)-.0045),.002)
    return une(d,np.maximum(np.abs(bo1(p,None)-.002)-.0050,np.abs(y-.158)-.0085),.003)
def c_bo(P,N,ao,cx,cv):
    P=P/E5;x,y,z=P.T;n=ruido(P,20,4,3);c=mez(tono('#5c3d27')[None],tono('#20130c')[None],np.clip(.40-.8*n+.8*(1-ao)+.4*cv,0,1));c=mez(c,tono('#8a6a4a')[None],np.clip(sm(.5,.9,cx)*.6,0,1));ba=sm(-.035,-.07,y)*np.clip(.5+n,0,1);c=mez(c,tono('#4a4034')[None],ba*.6);i=np.full(len(P),1);r=.55+.25*n;m=np.zeros(len(P));j=(np.abs(L(y-.004,z-.028)-.0145)<.0042)&(np.abs(x-.054)<.0065);o=sal(c*(.3+.8*ao)[:,None],i,np.clip(r,.35,.9),m);o={k:np.array(v) for k,v in o.items()};pon(o,j,tono('#a8803f')*np.ones((len(P),1)),13,.3,.9);j=y<-.0635;pon(o,j,tono('#1a110b')*np.ones((len(P),1)),1,.85);return o
bota=P_('aq_bota',(-.090,-.085,-.100),(.090,.175,.275),.0140,2000,[bo1,bo2,bo3],c_bo,44,3)
# ==== puerta de horno del Corazón de Fragua: sigue la curva del pecho. Origen en el centro, z hacia fuera ====
crv=lambda x:-x*x*2.7
def fo1(p,d): # marco ojival y puerta
    x,y,z=p.T;z=z-crv(x);h=np.where(y<.02,np.abs(x)-.082,L(np.abs(x)+.030,y-.02)-.112);h=np.maximum(h,-.105-y);ma=np.maximum(h,np.abs(z)-.013);ma=np.maximum(ma,-np.maximum(h+.020,-.004-z));bo=np.maximum(np.abs(h+.010)-.0105,np.abs(z-.008)-.0125);return une(ma,bo,.003)
def fo2(p,d): # rejilla de barrotes, travesaño y cerrojo
    x,y,z=p.T;zz=z-crv(x);h=np.where(y<.02,np.abs(x)-.082,L(np.abs(x)+.030,y-.02)-.112);h=np.maximum(h,-.105-y)
    for i in range(-2,3): d=np.minimum(d,np.maximum(L(x-i*.0265,zz-.010)-.0052,h+.012))
    for yy in(.030,-.045): d=une(d,np.maximum(np.maximum(np.abs(y-yy)-.0065,np.abs(zz-.0165)-.0040),h+.010),.002)
    for g,yy in((-1,.030),(-1,-.045)): d=une(d,cono(p,(-.094,yy-.016,crv(-.094)+.010),(-.094,yy+.016,crv(-.094)+.010),.0095,.0095),.003)
    d=une(d,np.maximum(np.maximum(np.abs(x-.090)-.020,np.abs(y+.008)-.0065),np.abs(zz-.020)-.006),.002);d=une(d,L(L(x-.104,y+.008)-.012,zz-.026)-.0036,.002);R=[(g*.0735,y0,crv(.0735)+.0205) for g in(1,-1) for y0 in(-.090,-.060,-.020,.015)]+[(np.sin(t)*.092*np.cos(0)-.0*t,.02+np.cos(t)*.098-.0,crv(np.sin(t)*.09)+.0205) for t in(-.62,-.28,.28,.62)];return remaches(p,d,R,.0052)
def fo3(p,d): # brasas
    x,y,z=p.T;zz=z-crv(x);c=celda(p,40,4);h=np.where(y<.02,np.abs(x)-.082,L(np.abs(x)+.030,y-.02)-.112);h=np.maximum(h,-.105-y);b=np.maximum(np.maximum(h+.012,np.abs(zz+.010)-.006),y-.010-.03*np.cos(x*50)*0)-.011*(1-sm(.0,.7,c[:,0]))*(h<-.014);return np.minimum(d,np.maximum(b*.8,h+.010))+.0006*ruido(p,45,3,2)
def ot_fo(P,N,ao,cx,cv,o):
    x,y,z=P.T;zz=z-crv(x);h=np.where(y<.02,np.abs(x)-.082,L(np.abs(x)+.030,y-.02)-.112);h=np.maximum(h,-.105-y);j=(h<-.0095)&(zz<.0045);c=celda(P,40,4);n=ruido(P,30,3,3);e=np.clip(sm(.32,.02,c[:,1]-c[:,0])+.45*n+.55*sm(.02,-.09,y),0,1);col=mez(tono('#1a0d0a')[None],tono('#ff6a14')[None],e);pon(o,j,col,13,.8);o['gl'][j]=(.12+1.5*e**1.6)[j];q=(~j)&(zz<.018)&(h<-.012);o['C'][q]=np.clip(o['C'][q]+tono('#ff5a10')*.10,0,1)
horno=P_('aq_horno',(-.120,-.120,-.065),(.130,.145,.040),0.0105,4600,[fo1,fo2,fo3],acero('#4f433d','#16100e',ox='#6a2c14',k_ox=.42,ru=.45,otra=ot_fo),38,3)
# ==== cuello de piel de lobo: aro abierto por delante, con mechones ====
def pi1(p,d): 
    x,y,z=p.T;a=np.arctan2(x,-z);r=L(x/1.45,z);u=np.abs(a)/np.pi;R=.118+.010*np.cos(a);yc=.012-.020*u**2-.020*np.abs(np.sin(a));g=.050*(1-.35*u**3)*sm(1.0,.80,u);h=L(r-R,(y-yc)*.95);n=ruido(np.stack([a*9,(y-yc)*18+r*30,r*0],1),1.,3,4)*.016+ruido(np.stack([a*30,(y-yc)*26+r*40,r*0],1),1.,2,6)*.009;return (h-g-n)*.7
def c_pi(P,N,ao,cx,cv): P=P/E5;x,y,z=P.T;a=np.arctan2(x,-z);r=L(x/1.45,z);n=ruido(np.stack([a*34,y*20+r*34,r*0],1),1.,3,6);c=mez(tono('#6a5744')[None],tono('#1c1410')[None],np.clip(.45-1.1*n+.5*(1-ao),0,1));c=mez(c,tono('#b8a68c')[None],np.clip(sm(.1,.5,n)*sm(.35,.8,cx)*.8,0,1));return sal(c*(.3+.8*ao)[:,None],12,.9)
piel=P_('aq_piel',(-.265,-.085,-.190),(.265,.080,.185),0.02,2600,[pi1],c_pi,60)
# ==== incensario que cuelga del cinto de la Bruja ====
def in1(p,d): x,y,z=p.T;a=np.arctan2(x,z);r=L(x,z);d=np.maximum(cas(elip(p,(0,0,0),(.036,.030,.036)),.0045),-np.maximum(np.abs(np.sin(a*4))*r-.0085,np.abs(y-.012)-.009));d=une(d,np.maximum(np.abs(r-.0365)-.0035,np.abs(y)-.0035),.002);d=une(d,tubo(p,[(0,.028,0),(0,.040,0),(0,.062,0)],[.018,.012,.002],.01),.004);return une(d,tubo(p,[(0,-.028,0),(0,-.040,0),(0,-.050,0)],[.012,.006,.008],.006),.004)
def in2(p,d):
    for k in range(3): t=k*2.094;d=np.minimum(d,tubo(p,[(np.sin(t)*.038,0,np.cos(t)*.038),(np.sin(t)*.030,.06,np.cos(t)*.030),(0,.125,0)],.0022,.002))
    return np.minimum(d,elip(p,(0,-.002,0),(.026,.020,.026)))
def ot_in(P,N,ao,cx,cv,o): j=np.linalg.norm(P-np.float32((0,-.002,0)),axis=1)<.0275;pon(o,j,tono('#ff7a24')*np.ones((len(P),1)),13,.6,0,.7)
incensario=P_('aq_incensario',(-.044,-.062,-.044),(.044,.132,.044),0.008,1400,[in1,in2],acero('#b88a44','#2e1a0c',ox='#5a3018',k_ox=.2,ru=.3,otra=ot_in),40,3)
PIEZAS=[capacete,bacinete,celada,cera,vibora,guiverno,astas,halo,mirada,hombro1,hombro2,hombro3,codal,rodilla,escarpe,bota,horno,piel,incensario]
