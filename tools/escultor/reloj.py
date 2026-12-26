# El Reloj de Sol: aguja de bronce, cara de sol, reloj de arena, estatua velada que señala, obelisco y trozo de esfera con sus horas
from base import *
from rocas import tinte
pol=lambda p:(np.arctan2(p[:,1],p[:,0]),L(p[:,0],p[:,1]))
def oro(a='#c89a3e',b='#4a2f12',ver='#3f6a58',s=2,kv=.5):
    """oro viejo: brilla en los cantos, negro en los huecos y verdín donde se queda el agua"""
    def f(P,N,ao,cx,cv): n=ruido(P,6,4,s);c=mez(tono(a),tono(b),np.clip(.30-.55*n+.7*cv+.5*(1-ao)-.35*cx,0,1));v=kv*sm(.05,.35,ruido(P,2.6,3,s+7)+.35*(1-ao))*(1-sm(.5,.9,cx));c=mez(c,tono(ver),v);return sal(c*(.35+.75*ao)[:,None],31,.38+.4*v,.85*(1-v))
    return f
# ---- aguja (gnomon): 1 cuña, 2 calados, 3 nervio y volutas, 4 golpes. Plano XY, un metro y medio de alto, espesor en z
def gn1(p,d): x,y,z=p.T;return np.maximum(np.maximum((x*.80+y*.60-.90)*1.,-x-.62),np.maximum(-y,np.abs(z)-.055))
def gn2(p,d):
    x,y,z=p.T
    for cx,cy,r in((-.28,.30,.21),(-.40,.80,.125),(.22,.22,.125)): d=np.maximum(d,-(L(x-cx,y-cy)-r))
    for a in range(3): t=a*2.094+.5;d=np.minimum(d,np.maximum(cono(p,(-.28,.30,0),(-.28+np.cos(t)*.23,.30+np.sin(t)*.23,0),.022,.030),np.abs(z)-.05))
    return d
def gn3(p,d):
    x,y,z=p.T;d=une(d,tubo(p,[(1.16,-.02,0),(-.66,2.33*.0+1.50,0)],.052,.01),.03);d=une(d,tubo(p,[(-.62,0,0),(-.62,1.46,0)],.050,.01),.02);d=une(d,cono(p,(-.62,1.45,0),(-.74,1.86,0),.075,.010),.03);d=une(d,elip(p,(-.63,1.50,0),(.095,.085,.095)),.02)
    v=[(.98,.10,0),(1.20,.16,0),(1.30,.32,0),(1.20,.44,0),(1.08,.38,0),(1.12,.28,0)];return une(d,tubo(p,v,[.055,.05,.045,.04,.034,.03],.01),.03)
def gn4(p,d): return d+.005*ruido(p,16,3,3)+.007*sm(.3,.6,ruido(p,7,2,5))
gnomon=Pieza('gnomon',Cuerpo([(-.84,-.02,-.14),(1.42,1.92,.14)],.0125,900,[gn1,gn2,gn3,gn4],oro('#c29552','#5a3a1c',kv=.42),pliegue=44),largo=.6)
# ---- cara de sol en relieve, de un metro: 1 disco, 2 rayos rectos y ondulados, 3 rostro dormido, 4 desgaste. Mira a +z
def so1(p,d): x,y,z=p.T;a,r=pol(p);return une(np.maximum(r-.255,np.abs(z)-.035),elip(p,(0,0,.02),(.235,.245,.10)),.03)
def so2(p,d):
    x,y,z=p.T;a,r=pol(p);k=(a/6.2832*16)%1-.5;i=np.floor(a/6.2832*16)%2;w=np.where(i>0,.030*np.sin(r*38)*sm(.27,.45,r),0);l=np.where(i>0,.50,.44);t=np.clip((r-.24)/(l-.24),0,1);h=np.abs(k*r*.3927-w)-(.052*(1-t)**.9+.001);return une(d,np.maximum(np.maximum(h*.75,np.abs(z)-.030*(1-.5*t)),np.maximum(r-l,.20-r)),.012)
def so3(p,d):
    x,y,z=p.T
    for s in(1,-1):
        d=resta(d,elip(p,(s*.088,.040,.128),(.052,.030,.034)),.02);d=une(d,elip(p,(s*.088,.034,.096),(.040,.022,.022)),.008);d=une(d,tubo(p,[(s*.040,.082,.118),(s*.090,.100,.106),(s*.142,.074,.080)],.011,.01),.014);d=une(d,elip(p,(s*.110,-.060,.075),(.055,.050,.045)),.035)
        d=np.minimum(d,tubo(p,[(s*.046,.024,.119),(s*.088,.016,.117),(s*.128,.030,.098)],.005,.004))
    d=une(d,tubo(p,[(0,.085,.112),(0,.0,.142),(0,-.030,.150)],[.013,.018,.024],.01),.02);d=une(d,elip(p,(0,-.105,.112),(.060,.016,.026)),.012);return une(resta(d,elip(p,(0,-.112,.142),(.052,.005,.022)),.006),elip(p,(0,-.172,.075),(.055,.036,.042)),.03)
sol=Pieza('cara_sol',Cuerpo([(-.54,-.54,-.06),(.54,.54,.20)],.0068,1250,[so1,so2,so3,gn4],oro('#b0843c','#3a2410',kv=.35,s=5),pliegue=50,suelo=0,agr=3),largo=.25)
# ---- reloj de arena de un metro: 1 tapas, 2 montantes torneados, y aparte el vidrio con su arena parada
def ra1(p,d):
    x,y,z=p.T;r=L(x,z);d=None
    for y0 in(.05,.95): e=np.maximum(r-.30,np.abs(y-y0)-.045);e=np.minimum(e,np.maximum(r-.255,np.abs(y-(y0+(.06 if y0<.5 else -.06)))-.028));d=e if d is None else np.minimum(d,e)
    return d
def ra2(p,d):
    y=p[:,1]
    for i in range(4): a=i*1.571+.4;c=(np.cos(a)*.245,np.sin(a)*.245);r=L(p[:,0]-c[0],p[:,2]-c[1]);d=np.minimum(d,np.maximum(r-(.021+.013*np.exp(-((y-.5)/.05)**2)+.010*np.exp(-((y-.25)/.03)**2)+.010*np.exp(-((y-.75)/.03)**2)),np.abs(y-.5)-.45))
    return d
def vi(p,d): x,y,z=p.T;r=L(x,z);h=np.clip(np.abs(y-.5)/.39,0,1);R=.018+.185*np.sin(np.clip(h,0,1)**.8*2.35)**1.0*sm(-.05,.35,h);return np.maximum((r-R)*.6,np.abs(y-.5)-.385)
def c_vi(P,N,ao,cx,cv): y=P[:,1];r=L(P[:,0],P[:,2]);a=((y<.36-.5*r)|((y>.52)&(y<.70)));c=np.where(a[:,None],tono('#c08a34')*(.55+.5*ao)[:,None],tono('#8fa6ac')*(.35+.45*ao)[:,None]);return sal(c,13,np.where(a,.9,.08),0)
arena=Pieza('reloj_arena',[Cuerpo([(-.33,-.01,-.33),(.33,1.01,.33)],.0085,760,[ra1,ra2,gn4],oro('#8a6432','#2e1c0e',kv=.4,s=8),pliegue=46),Cuerpo([(-.23,.10,-.23),(.23,.90,.23)],.0085,300,[vi],c_vi,pliegue=80)],largo=.4)
# ---- estatua velada que señala la hora con el brazo: 1 masa, 2 brazo, 3 pliegues, 4 roturas. 1,95 m
def es1(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);d=cono(p,(0,.02,0),(0,1.10,0),.36,.21);d=une(d,elip(p,(0,1.28,-.01),(.225,.26,.17)),.12);d=une(d,elip(p,(0,1.66,.015),(.125,.165,.145)),.07);return une(d,elip(p,(0,1.50,-.06),(.20,.20,.14)),.09)
def es2(p,d): d=une(d,tubo(p,[(.16,1.36,.02),(.40,1.33,.14),(.66,1.40,.26)],[.095,.075,.050],.03),.06);d=une(d,tubo(p,[(.64,1.395,.25),(.76,1.42,.30),(.90,1.44,.355)],[.040,.030,.014],.01),.02);d=une(d,tubo(p,[(.38,1.32,.13),(.42,1.05,.12),(.36,.72,.10)],[.085,.060,.020],.04),.07);return une(d,tubo(p,[(-.18,1.34,.02),(-.24,1.08,.12),(-.06,1.04,.20)],[.085,.070,.050],.03),.05)
def es3(p,d):
    x,y,z=p.T;a=np.arctan2(z,x);k=sm(1.25,.55,y);d=d+.026*k*np.sin(a*9+2.4*np.sin(a*2)+y*1.2)+.012*k*np.sin(a*19+y*3);d=d+.012*np.sin(y*34+7*np.abs(x)+3*z)*sm(1.02,1.12,y)*sm(1.46,1.36,y)*sm(.0,.1,z)
    d=d+.010*np.sin(a*13+1)*sm(1.46,1.56,y);f=elip(p,(0,1.625,.135),(.072,.105,.060));d=resta(d,f,.03);d=une(d,elip(p,(0,1.635,.085),(.066,.095,.065)),.02);d=une(d,elip(p,(0,1.625,.150),(.012,.030,.016)),.012);return np.maximum(d,-y)
def es4(p,d): d=rompe(p,d,[((-1,.6,.3),1.28),((.3,-.2,1),.46)],5,.025,8);return resta(d,elip(p,(-.10,1.78,.06),(.08,.05,.07)),.03)+.006*ruido(p,12,3,4)
estatua=Pieza('velada',Cuerpo([(-.44,-.02,-.44),(.96,1.88,.46)],.0145,1150,[es1,es2,es3,es4],tinte(4,mu=.35) if 0 else piedra('#a8a298','#4c4848',None,s=4,cl=1.45),pliegue=52),largo=.8)
# ---- trozo de esfera: laja curva de un cuarto de vuelta entre r=1.0 y 1.9, partida por un lado
PIEZAS=[sol,arena]  # la aguja y la estatua velada están en marmol.py
