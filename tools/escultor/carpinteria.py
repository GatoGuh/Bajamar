# Madera: vigas labradas a hacha, tablas rajadas y troncos. A lo largo de Y; el juego las estira al largo que toque
from base import *
# paso 1: escuadría torcida. 2: planos de hacha y cantos comidos. 3: testas astilladas. 4: fendas a lo largo. 5: veta
def viga(nombre,s,a,b,l,tri,fend=2,col=('#8d8578','#4f473c'),ast=.10,hach=.010):
    r=al(s);cu=r.normal(0,.013*l,4)
    def cen(p): t=p[:,1]/l;return cu[0]*np.sin(t*3.1)+cu[1]*np.sin(t*6.3),cu[2]*np.sin(t*3.1)+cu[3]*np.sin(t*6.3)
    def u_(p): x,z=cen(p);tw=.10*(r2)*(p[:,1]/l-.5);q=p.copy();X=p[:,0]-x;Z=p[:,2]-z;q[:,0]=X*np.cos(tw)-Z*np.sin(tw);q[:,2]=X*np.sin(tw)+Z*np.cos(tw);return q
    r2=r.normal()
    masa=lambda p,d:caja(u_(p),(0,l/2,0),(a,l/2,b),.10*min(a,b))
    def hacha(p,d): q=u_(p);c=celda(p*np.float32([1/a*.5,2.4/l*2,1/b*.5]),1.,s+3);return d+hach*(c[:,2]-.5)*2.2*(min(a,b)/.08)+.35*min(a,b)*sm(.22,.55,ruido(p,2.2/ max(l,1)*2,2,s+5))*sm(.72,1.0,np.minimum(np.abs(q[:,0])/a,np.abs(q[:,2])/b))
    def testas(p,d):
        n=ruido(p*np.float32([1/a,0,1/b]),1.6,2,s+7);n2=ruido(p*np.float32([1/a,0,1/b]),4.5,2,s+8);e=ast*(.6+.9*n+.6*n2);return np.maximum(d,np.maximum(p[:,1]-(l-e.clip(0)),(e*.7).clip(0)-p[:,1]))
    F=[(r.randint(4),r.uniform(-.6,.6),r.uniform(0,1),r.uniform(.25,.6)) for _ in range(fend)]
    def fendas(p,d):
        q=u_(p)
        for k,o,c,g in F:
            i,j,m,n=(0,2,a,b) if k<2 else (2,0,b,a);sg=1 if k%2 else -1;w=q[:,i]-o*m-.10*m*np.sin(p[:,1]*7+k);y=np.abs(p[:,1]/l-c)/g;an=.13*m*(1-y).clip(0);d=np.maximum(d,-np.maximum(np.abs(w)-an,(sg*(-q[:,j])+n*.35)))
        return d
    veta=lambda p,d:d+.02*min(a,b)*ruido(p*np.float32([1/a,.8,1/b]),3.5,2,s+11)
    return Pieza(nombre,Cuerpo([(-a*1.45-.02*l,-.03,-b*1.45-.02*l),(a*1.45+.02*l,l+.03,b*1.45+.02*l)],min(a,b)/7.5,tri,[masa,hacha,testas,fendas,veta],madera(*col,s=s,gris=.25),pliegue=36,suelo=0,agr=4),largo=.3,kit=2)
# tronco con su corteza saltada
def rollo(nombre,s,R,l,tri):
    r=al(s);cu=r.normal(0,.02*l,4)
    def masa(p,d): t=p[:,1]/l;X=p[:,0]-cu[0]*np.sin(t*3.1);Z=p[:,2]-cu[1]*np.sin(t*4);a=np.arctan2(Z,X);return np.maximum(L(X,Z)-R*(1.05-.12*t+.10*np.sin(a*3+s)+.06*np.sin(a*5+t*4)),np.abs(p[:,1]-l/2)-l/2)
    def nudos(p,d):
        for i in range(3): y=l*r3[i];a=i*2.3+s;c=np.float32([np.cos(a)*R*.95,y,np.sin(a)*R*.95]);d=une(d,cono(p,c*np.float32([.5,1,.5]),c*np.float32([1.35,1,1.35])+np.float32([0,.06,0]),R*.34,R*.22),.05)
        return d
    r3=r.uniform(.15,.85,3)
    def testas(p,d): e=.07*(.6+1.2*ruido(p*np.float32([1/R,0,1/R]),1.7,3,s+7));return np.maximum(d,p[:,1]-(l-e.clip(0)))
    corteza=lambda p,d:d+.10*R*ruido(p*np.float32([1/R,.9,1/R]),1.8,3,s+3)
    return Pieza(nombre,Cuerpo([(-R*1.7,-.03,-R*1.7),(R*1.7,l+.05,R*1.7)],R/8,tri,[masa,nudos,testas,corteza],madera('#8d8578','#4a4238',s=s,gris=.2),pliegue=48,suelo=0),largo=.35,kit=2)
PIEZAS=[viga('viga1',3,.10,.10,2.0,52,1),viga('viga2',9,.10,.085,2.0,52,1),viga('viga3',15,.09,.10,2.0,58,1,ast=.2),
 viga('tabla1',21,.12,.028,1.6,60,0,ast=.10,hach=.004),viga('tabla2',27,.12,.026,1.6,70,0,ast=.22,hach=.004),viga('tabla3',33,.11,.028,1.6,56,0,ast=.06,hach=.004),
 rollo('rollo1',5,.10,2.0,120),rollo('rollo2',12,.10,2.0,120)]
