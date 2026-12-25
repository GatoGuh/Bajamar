# El Errante del Vacío, en metros del modelo (cuerpo farera: cuello 1.48, hombros 1.40). Manto con capucha, astrolabio roto y farol
from base import *
# 1 capucha honda con pico caído y esclavina. 2 hueco. 3 pliegues que cuelgan de los hombros y arrugas en la boca de la capucha. 4 bajo comido
def ma1(p,d):
    d=elip(p,(0,1.690,.010),(.150,.185,.180));d=une(d,cono(p,(0,1.80,-.05),(0,1.70,-.255),.105,.022),.07);d=une(d,elip(p,(0,1.475,-.005),(.150,.10,.135)),.07)
    for s in(1,-1): d=une(d,cono(p,(s*.07,1.455,-.005),(s*.225,1.385,.02),.098,.095),.06);d=une(d,cono(p,(s*.16,1.37,.02),(s*.245,1.12,.03),.115,.105),.07)
    return une(d,elip(p,(0,1.25,.0),(.205,.20,.165)),.08)
def ma2(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);w=ruido(p,3,2,4);d=d+.013*np.sin(a*13+w*3+2*np.sin(y*9))*sm(1.47,1.22,y)+.010*np.sin(a*6-w*4)*sm(1.50,1.3,y)
    r=L(x/.86,(y-1.665)/1.12);d=d-.024*np.exp(-((r-.138)/.022)**2)*sm(.03,.10,z)          # ribete grueso de la boca
    q=np.abs((y-1.43)+.035*np.sin(a*2+1)+.02*w);d=d+.016*np.exp(-(q/.018)**2);q=np.abs((y-1.50)-.02*np.sin(a*3));return d+.010*np.exp(-(q/.014)**2)
def ma3(p,d):
    x,y,z=p.T;d=resta(d,elip(p,(0,1.665,.115),(.098,.140,.175)),.012);b=1.085+.05*np.sin(np.arctan2(z,x)*3+.7)+.045*ruido(p*np.float32([1,.1,1]),8,3,7);d=np.maximum(np.maximum(d,-(d+.016)-0*y if 0 else d),(b-y)*.7)
    return np.maximum(d,-np.maximum(d+.017,y-1.36))
def ma4(p,d): # cordón y broche: media luna de bronce
    x,y,z=p.T;br=np.maximum(np.maximum(L(x,(y-1.415))-.040,-(L(x-.016,y-1.425)-.031)),np.abs(z-.150)-.012);d=np.minimum(d,br)
    for s in(1,-1): d=np.minimum(d,tubo(p,[(s*.02,1.40,.155),(s*.035,1.30,.185),(s*.028,1.16,.190)],[.0065,.0065,.0085],.004))
    return d+.0035*ruido(p*np.float32([1,.6,1]),17,3,3)
def lana(P,N,ao,cx,cv):
    x,y,z=P.T;n=ruido(P,6,4,2);h=ruido(P*np.float32([1,.2,1]),20,2,6);c=mez(tono('#5c5f70'),tono('#1f212b'),np.clip(.35-.8*n-.25*h+.7*(1-ao),0,1));c=mez(c,tono('#9a9aa4'),.55*sm(.55,.9,cx));r=L(x/.86,(y-1.665)/1.12);ri=(np.abs(r-.138)<.020)&(z>.06)&(y>1.48);c=np.where((ri&(np.sin(np.arctan2(y-1.665,x)*22)>-.2))[:,None],tono('#8a6a38')*(1+.6*n)[:,None],c);br=(z>.137)&(L(x,y-1.415)<.043);co=(z>.14)&(y<1.40)&(y>1.13)&(np.abs(np.abs(x)-.030)<.016);c[br]=tono('#a07434');c[co]=tono('#8a7648');de=(r<.128)&(z>-.04)&(ao<.42);c[de]=c[de]*.10
    o=sal(c*(.28+.80*ao)[:,None],np.where(br,14,2),np.where(br,.34,.9));o['me']=np.where(br,.85,0.);return o
e4=4.
esc=lambda f:(lambda p,d:f(p/e4,None if d is None else d/e4)*e4)
manto=Pieza('er_manto',Cuerpo([(-.40*e4,1.0*e4,-.32*e4),(.40*e4,1.93*e4,.30*e4)],.026,1250,[esc(ma1),esc(ma2),esc(ma3),esc(ma4)],lambda P,*a:lana(P/e4,*a),pliegue=58,suelo=0,suelto=.03),largo=1.0)
# ---- astrolabio partido: aro graduado al que le falta un tercio, aro menor cruzado, regla y remaches. Radio 1, en el plano xy
def as1(p,d):
    x,y,z=p.T;r=L(x,y);a=np.arctan2(y,x);d=np.maximum(np.abs(r-1)-.085,np.abs(z)-.035);d=np.maximum(d,-(np.maximum(np.abs(r-1)-.045,.012-z)));q=gira(p,.0,1.0,.35);r2=L(q[:,0],q[:,1]);d=np.minimum(d,np.maximum(np.abs(r2-.70)-.032,np.abs(q[:,2])-.032));u=gira(p,0,0,.62);d=np.minimum(d,np.maximum(np.maximum(np.abs(u[:,1])-.045+.02*np.abs(u[:,0]),np.abs(u[:,0])-1.16),np.abs(z-.05)-.022));return np.minimum(d,cil(p,(0,0,.03),.13,.07,2))
def as2(p,d):
    x,y,z=p.T;r=L(x,y);a=np.arctan2(y,x);t=np.abs((a*24/6.283)%1-.5);d=np.minimum(d,np.maximum(np.maximum(np.abs(r-1.10)-.05,np.abs(z)-.022),(.40-t)*.26))
    for k in range(7): g=-.9+k*.62;c=(np.cos(g)*1.02,np.sin(g)*1.02,0);d=une(d,elip(p,c,(.075,.075,.060)),.02)
    n=.10*ruido(p,3,3,5);co=np.maximum(np.maximum(np.abs(a+2.05+n)-.62,.45-r),np.abs(z)-.4);d=np.maximum(d,-co*1.0);return d+.006*ruido(p,9,3,2)
def bron(P,N,ao,cx,cv): n=ruido(P,4,4,2);v=sm(.0,.3,ruido(P,2.4,3,8)+.35*(1-ao));c=mez(tono('#8a6230'),tono('#3e6a5e'),.75*v)*(.25+.85*ao)[:,None]*(1+.5*n+.5*sm(.4,.8,cx))[:,None];o=sal(c,14,.38+.3*v);o['me']=.85-.5*v;return o
astro=Pieza('er_astro',Cuerpo([(-1.3,-1.3,-.80),(1.3,1.3,.80)],.0245,720,[as1,as2],bron,pliegue=40,suelo=0,suelto=.02),largo=.6)
# ---- farol: jaula de seis varillas torcidas con tejadillo; cuelga de y=0, 1 de alto
def fa1(p,d):
    x,y,z=p.T;r=L(x,z);d=np.maximum(r-(.30*np.clip((-.18-y)/.20,0,1)+.05),np.maximum(y+.18,-.40-y));d=np.minimum(d,np.maximum(r-.30,np.abs(y+.98)-.045));d=np.minimum(d,np.maximum(np.abs(r-.27)-.03,np.abs(y+.42)-.035))
    for i in range(6): a=i*1.047;b=a+.35;d=np.minimum(d,tubo(p,[(np.cos(a)*.27,-.42,np.sin(a)*.27),(np.cos((a+b)/2)*.34,-.70,np.sin((a+b)/2)*.34),(np.cos(b)*.25,-.96,np.sin(b)*.25)],.024,.01))
    return np.minimum(d,np.maximum(np.abs(L(x,y+.09)-.085)-.022,np.abs(z)-.022))
farol=Pieza('er_farol',Cuerpo([(-.42,-1.06,-.42),(.42,.04,.42)],.0125,380,[fa1,lambda p,d:d+.006*ruido(p,11,3,2)],bron,pliegue=42,suelo=0),largo=.4)
PIEZAS=[manto,astro,farol]
