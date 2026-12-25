# Tumbas y piedra tallada: lápidas, cruces, columnas, balaustres, menhir, calavera. Se tiñen con la piedra del bioma
from base import *
from rocas import tinte
def talla(nombre,s,masa,relieve,cortes,caja_,res,tri,mu=.55,desg=.012,des=6,largo=.7,pliegue=34,id=23,zona=.12):
    """1: bloque con su silueta. 2: relieve labrado. 3: roturas. 4: lluvia de siglos y desconchones"""
    r=al(s);lo,hi=np.float32(caja_);D=[(r.uniform(lo,hi),zona*r.uniform(.5,1.1)) for _ in range(des)]
    def roturas(p,d):
        g=ruido(p,9,3,s)*desg*2.4
        for n,o in cortes: n=np.float32(n);n=n/np.linalg.norm(n);d=np.maximum(d,p@n-o+g)
        return d
    def lluvia(p,d):
        for c,k in D: d=resta(d,np.maximum(elip(p,c,(k*1.6,k,k*1.4)),-(d+k*.30))+.012*ruido(p,12,2,s+4),.02)
        return d+desg*(.9*ruido(p,5,4,s+9)+.4*ruido(p*np.float32([1,.25,1]),16,2,s+3))
    return Pieza(nombre,Cuerpo([lo,hi],res,tri,[masa,relieve,roturas,lluvia],tinte(s,mu,id),pliegue=pliegue,suelo=1),largo=largo)
def losa_arco(w,h,t,pico=0,e=.02):
    def f(p,d):
        x,y,z=p.T;yy=np.maximum(y-(h-w),0);a=L(x,yy)-w if not pico else np.maximum(np.abs(x)-w,(np.abs(x)*.9+y-h)*.74);return corta(np.maximum(a,-y-.2),np.abs(z)-t*(1.12-.12*y/h),e)
    return f
def cruz2(p,cx,cy,a,b,g): x,y=p[:,0]-cx,p[:,1]-cy;return np.minimum(np.maximum(np.abs(x)-g,np.abs(y+(a-b)*.0)-a),np.maximum(np.abs(x)-b,np.abs(y-a*.35)-g))
def r_lap1(p,d): # marco hundido, cruz en relieve y renglones comidos
    x,y,z=p.T;m=np.maximum(np.abs(x)-.27,np.maximum(np.maximum(L(x,np.maximum(y-.66,0))-.27,-(y-.12)),-(z-.055)));d=resta(d,m,.012);d=une(d,np.maximum(cruz2(p,0,.68,.17,.12,.032),np.maximum(z-.085,-z)),.008)
    for i in range(4): k=.19-.05*(i%2);d=resta(d,np.maximum(np.maximum(np.abs(x-.02*(i%3-1))-k,np.abs(y-(.42-.075*i))-.013),-(z-.043)),.006)
    return d
def r_lap2(p,d): # frontón con calavera tosca y escalón
    x,y,z=p.T;d=une(d,caja(p,(0,.05,0),(.42,.09,.17),.02),.01);d=une(d,caja(p,(0,.72,0),(.38,.035,.13),.012),.01);d=une(d,elip(p,(0,.86,.07),(.085,.10,.06)),.02)
    for s in(1,-1): d=resta(d,elip(p,(s*.035,.86,.13),(.022,.026,.05)),.005);d=une(d,cono(p,(s*.16,.79,.08),(-s*.14,.76,.08),.016,.016),.01)
    for i in range(5): d=resta(d,np.maximum(np.maximum(np.abs(x)-.24+.05*(i%2),np.abs(y-(.62-.08*i))-.014),-(z-.05)),.006)
    return d
def r_lap3(p,d):
    x,y,z=p.T;d=resta(d,np.maximum(np.abs(np.abs(x)-.245)-.012,np.maximum(np.abs(y-.4)-.42,-(z-.06))),.005)
    for a in range(8): q=a*.785;d=resta(d,np.maximum(np.abs(x*np.cos(q)+(y-.62)*np.sin(q))-.010,np.maximum(L(x,y-.62)-.17,-(z-.065))),.006)
    return resta(d,np.maximum(np.abs(L(x,y-.62)-.18)-.012,-(z-.065)),.005)
def m_cruz(p,d):
    x,y,z=p.T;w=.095*(1.25-.25*y/1.6);d=np.maximum(np.maximum(np.abs(x)-w,np.abs(z)-.085*(1.2-.2*y/1.6)),np.abs(y-.72)-.92);b=np.maximum(np.maximum(np.abs(y-1.18)-(.085+.05*np.abs(x)/.4),np.abs(z)-.075),np.abs(x)-.42);d=une(d,b,.02);r=L(x,y-1.18);return une(d,np.maximum(np.abs(r-.27)-.042,np.abs(z)-.05),.01)
def r_cruz(p,d):
    x,y,z=p.T;d=une(d,caja(gira(p,0,.1,0),(0,.04,0),(.36,.14,.30),.03),.02);d=une(d,caja(p,(0,.24,0),(.24,.08,.20),.02),.02);d=resta(d,np.maximum(np.abs(np.abs(x)-.052)-.008,np.maximum(np.abs(y-.72)-.36,-(np.abs(z)-.082))),.005);d=une(d,elip(p,(0,1.18,.075),(.055,.055,.04)),.01)
    for i in range(4): d=resta(d,elip(p,(0,.5+.15*i,.10),(.022,.05,.03)),.006)
    return d
def m_col(p,d): x,y,z=p.T;r=L(x,z);return np.maximum(r-(.155-.028*y/2.0+.014*np.sin(np.clip(y/2,0,1)*3.14)),np.abs(y-1.)-1.)
def r_col(p,d):
    x,y,z=p.T;r=L(x,z);a=np.arctan2(z,x);d=d+.014*np.abs(np.sin(a*8))**.7*sm(.24,.30,y)*sm(1.76,1.70,y)*1.0
    for c,h,w in((.05,.05,.235),(1.95,.05,.235)): d=une(d,caja(p,(0,c,0),(w,h,w),.012))
    for c,h,w in((.13,.035,.205),(.205,.022,.18),(1.76,.02,.165)): d=une(d,L(np.maximum(r-(w-h),0),y-c)-h,.008)
    return une(d,np.maximum(np.maximum(r-(.14+.09*sm(1.78,1.91,y)),1.78-y),y-1.92),.01)
def m_bal(p,d): x,y,z=p.T;t=np.clip(y/.7,0,1);R=.045+.055*np.exp(-((t-.30)/.17)**2)+.028*np.exp(-((t-.80)/.07)**2)+.03*sm(.10,.02,t)+.03*sm(.9,.98,t);return np.maximum((L(x,z)-R)*.7,np.abs(y-.35)-.35)
def r_bal(p,d): d=une(d,caja(p,(0,.03,0),(.095,.03,.095),.008));d=une(d,caja(p,(0,.67,0),(.095,.03,.095),.008));y=p[:,1];r=L(p[:,0],p[:,2]);return une(d,L(np.maximum(r-.055,0),y-.42)-.016,.008)
def m_men(p,d): x,y,z=p.T;q=gira(p,.05,.3,-.07);x,y,z=q.T;t=np.clip(y/2.4,0,1);return np.maximum(np.maximum(np.abs(x)*.93+np.abs(z)*.3-.50*(1-.42*t**1.6),np.abs(z)-.30*(1-.35*t)),y-2.38-.35*x)+.07*ruido(p,1.6,3,4)
def r_men(p,d): # espiral y surcos de cobro
    x,y,z=p.T;q=gira(p,.05,.3,-.07);r=L(q[:,0],q[:,1]-1.55);a=np.arctan2(q[:,1]-1.55,q[:,0]);w=np.abs((r-.045*a/6.283*1.)/.09%1-.5)*.09;d=np.where(r<.27,np.maximum(d,-(np.maximum(w-.0,0)*0+w-.016+np.maximum(-(q[:,2]-.17),-1)*0+np.where(d<-.035,1,0))),d)
    for i in range(5): d=resta(d,np.maximum(np.maximum(np.abs(q[:,1]-(1.0-.12*i)-.1*q[:,0])-.016,np.abs(q[:,0])-.24+.05*(i%3)),-(d+.035)),.008)
    return d
def hueso(s,oc='#5a4830'):
    B,O_=tono('#c9b893'),tono(oc)
    def f(P,N,ao,cx,cv): n=ruido(P*8,1,3,s);return sal(mez(B[None],O_[None],np.clip(.25-.5*n+.5*cv+.55*(1-ao),0,1))*(.35+.75*ao)[:,None],32,.62)
    return f
def m_cal(p,d): d=elip(p,(0,.13,-.02),(.095,.095,.125));d=une(d,elip(p,(0,.075,.055),(.066,.062,.062)),.04);return une(d,elip(p,(0,.10,.075),(.082,.02,.045)),.02)
def r_cal(p,d):
    for s in(1,-1): d=resta(d,elip(p,(s*.036,.105,.115),(.026,.024,.045)),.012);d=une(d,cono(p,(s*.05,.075,.10),(s*.088,.085,.0),.012,.009),.012);d=resta(d,elip(p,(s*.10,.10,.02),(.022,.035,.045)),.02)
    d=resta(d,elip(p,(0,.072,.125),(.012,.018,.03)),.006)
    for i in range(-3,4): d=resta(d,np.maximum(np.abs(p[:,0]-i*.014)-.0018,np.maximum(p[:,1]-.045,.07-p[:,2])),.002)
    return une(d,np.maximum(elip(p,(0,.018,.045),(.055,.024,.06)),-elip(p,(0,.03,.03),(.04,.03,.05))),.004)
cal=Pieza('calav',Cuerpo([(-.13,-.02,-.17),(.13,.25,.17)],.0032,230,[m_cal,r_cal,lambda p,d:resta(d,cono(p,(.05,.23,-.06),(.02,.19,.03),.006,.003),.004)+.0025*ruido(p,30,3,3)],hueso(3),pliegue=50,suelo=0),largo=.12)
cal2=Pieza('calav2',Cuerpo(cal.c[0].caja,.0036,104,cal.c[0].pasos,hueso(5),pliegue=60,suelo=0),largo=.12)
PIEZAS=[cal2,talla('l_arco',3,losa_arco(.36,1.02,.10),r_lap1,[((1,.9,.1),.90),((-.3,1,-.6),1.02)],[(-.45,-.18,-.2),(.45,1.12,.22)],.0125,420),
 talla('l_front',7,losa_arco(.34,1.12,.09,1),r_lap2,[((-1,1.1,.2),.86)],[(-.48,-.18,-.24),(.48,1.22,.24)],.0125,520,.5),
 talla('l_rota',12,losa_arco(.33,1.0,.09),r_lap3,[((-.75,1,.12),.52),((.9,.35,0),.40)],[(-.42,-.18,-.2),(.42,1.05,.2)],.012,340,.7),
 talla('l_cruz',5,m_cruz,r_cruz,[((1,.75,.2),1.03),((-1,.2,0),.62)],[(-.52,-.2,-.40),(.52,1.7,.40)],.0165,560,.5,.010),
 talla('columna',9,m_col,r_col,[((1,1,.4),1.57)],[(-.27,-.02,-.27),(.27,2.02,.27)],.0145,460,.25,.006,4),
 talla('balaustra',4,m_bal,r_bal,[],[(-.12,-.01,-.12),(.12,.71,.12)],.0065,130,.2,.003,1,.3,zona=.02),
 talla('p_menhir',6,m_men,r_men,[((1,.6,.3),1.55)],[(-.75,-.2,-.6),(.75,2.75,.6)],.022,700,.75,.02,5,1.4,40,24),cal]
