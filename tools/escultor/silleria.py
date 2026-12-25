# Sillares y remates de piedra. Los bloques van normalizados: el juego los estira al tamaño del hueco y los apila
from base import *
# paso 1: bloque descuadrado a mano. 2: esquinas y cantos partidos. 3: caras hundidas y desconchones. 4: erosión
def bloque(nombre,s,h,tri=58,n=5,q=(.80,.97),rug=.012):
    h=np.float32(h);r=al(s);E=r.uniform(-.045,.045,(3,3));C=[]
    for i in range(n):
        v=r.choice([-1,1],3)*np.array([1,1,1.]);k=r.randint(3)
        if r.rand()<.55: v[k]=v[k]*r.uniform(0,.25)
        v=v*r.uniform(.5,1.3,3);v/=np.linalg.norm(v);C.append((v,(np.abs(v)*h).sum()*r.uniform(*q)))
    D=[(r.uniform(-1,1,3)*h,r.uniform(.12,.3)*h.min()*2) for _ in range(5)]
    def masa(p,d): u=p-np.float32([0,h[1],0]);u=u+(u@np.float32(E));return caja(u,(0,0,0),h,.05*h.min())+.02*h.min()*ruido(p/h.min(),.8,2,s)
    cantos=lambda p,d:rompe(p-np.float32([0,h[1],0]),d,C,s+1,rug*2.2,7)
    def desconchones(p,d):
        u=p-np.float32([0,h[1],0]);
        for c,k in D: c=c.copy();j=np.argmax(np.abs(c)/h);c[j]=np.sign(c[j])*(h[j]+k*.72);d=resta(d,elip(u,c,(k*1.5,k,k*1.4))+.02*ruido(p,9,2,s+4),.02)
        return d
    erosion=lambda p,d:d+rug*.7*ruido(p,6,3,s+9)
    return Pieza(nombre,Cuerpo([(-h[0]*1.12,-.04,-h[2]*1.12),(h[0]*1.12,h[1]*2.1,h[2]*1.12)],float(h.max()/34),tri,[masa,cantos,desconchones,erosion],piedra('#b4b4b4','#7d7d7d',None,s=s,cl=1.45),pliegue=30,suelo=0),largo=.25,kit=2)
PIEZAS=[bloque('sillar1',3,(.5,.26,.30)),bloque('sillar2',8,(.5,.24,.32),n=7),bloque('sillar3',14,(.42,.28,.30),n=6),bloque('sillar4',22,(.5,.25,.28),n=8,q=(.72,.95)),bloque('sillar5',37,(.36,.30,.30),64,9,(.62,.93)),bloque('sillar6',44,(.5,.22,.36),n=4),
 bloque('losa1',51,(.6,.10,.5),56,7,(.80,.98),.008),bloque('losa2',57,(.6,.09,.5),56,9,(.72,.97),.008)]
