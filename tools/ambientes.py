# Ambientes en bucle exacto, uno por clase de lugar -> site/data/amb?.mp3 (26-12-2026). Síntesis más grabaciones CC0 (ver sfx2.py)
#   C tierra (campo, camposanto)   M mar (playa, quillas, faro)   S sal (salina, almacén: calor quieto)
#   I piedra (claustro, osario, bóvedas)   F fragua (hornos)   V vacío (firmamento, jardín alto)
import sys,subprocess,numpy as np
sys.dont_write_bytecode=True;sys.path.insert(0,'/home/claude/bajamar/tools')
import sfx2 as s
SR=44100;T0=48;N=SR*T0;t=np.arange(N)/SR
def lento(k,sd): q=np.random.RandomState(sd);y=sum(q.uniform(.4,1)/np.sqrt(i)*np.sin(2*np.pi*i*t/T0+q.uniform(0,6.28)) for i in range(1,k+1));return (y-y.min())/(y.max()-y.min())
def banda(f0,w,sd): q=np.random.RandomState(sd);f=np.fft.rfftfreq(N,1/SR);m=np.exp(-(np.log(np.maximum(f,1)/f0)/w)**2);y=np.fft.irfft(m*(q.normal(size=len(f))+1j*q.normal(size=len(f))),N);return y/y.std()
class Am:
    def __init__(a): a.L=np.zeros(N);a.R=np.zeros(N)
    def fondo(a,f): a.L+=f(0);a.R+=f(1)
    def pon(a,x,at,p=.5,g=1,lej=0): # lej: cuánto de lejos (sala y sin agudos)
        x=np.asarray(x,float);x=x/(abs(x).max()+1e-9)
        if lej: x=s.flt(x,90,5200-4000*lej);z=s.fftconvolve(x,s.IR['l']);z/=abs(z).max()+1e-9;z[:len(x)]*=lej;z[len(x):]*=lej;z[:len(x)]+=x*(1-lej);x=z
        i=(int(at*SR)+np.arange(len(x)))%N;np.add.at(a.L,i,x*g*(1-p));np.add.at(a.R,i,x*g*p)
    def fin(a,n,rms=.05):
        M=.4*(a.L+a.R);y=np.stack([.6*a.L+M,.6*a.R+M],1);y-=y.mean(0);y*=rms/np.sqrt((y**2).mean());y=np.tanh(y*1.2)/1.2
        subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','72k','/home/claude/bajamar/site/data/amb%s.mp3'%n],input=y.astype(np.float32).tobytes(),check=True);print(n,'pico',abs(y).max().round(2))
q=np.random.RandomState(5)
def viento(k,gr=1,sil=1):
    def f(o): g=lento(7,1+k);g2=lento(11,2+o+k);y=.5*gr*banda(150,.75,10+o+k)*(.3+.7*g)+.36*banda(430,.45,20+o+k)*(.1+.9*g*g2);return y+sil*sum(.12*banda(fr,.06,30+j*3+o+k)*lento(13,x+k)**3*g for j,(fr,x) in enumerate(((540,3),(690,4),(910,5))))
    return f
def crujido(f0,d=.9): n=int(d*SR);u=np.arange(n)/SR;f=f0+.35*f0*np.sin(u*5);p=(np.cumsum(f/SR)%1<.06).astype(float);return np.convolve(p,np.exp(-np.arange(900)/110)*np.sin(np.arange(900)*2*np.pi*620/SR))[:n]*np.sin(np.pi*u/d)**2
def campana(P,d=9): n=int(d*SR);u=np.arange(n)/SR;return sum(a*np.exp(-u/k)*np.sin(2*np.pi*f*u) for f,a,k in P)*np.minimum(1,u/.015)
# ---- C: campo ----
a=Am();a.fondo(viento(0));a.fondo(lambda o:.16*banda(3000,.6,60+o)*(lento(7,1)*lento(11,2+o))**1.6*(.6+.8*lento(90,8+o)))
for at,p in((6.3,.7),(21.2,.25),(33.4,.6),(41,.35)): a.pon(crujido(150+30*q.rand()),at,p,.5)
a.pon(campana(((196,.5,3.2),(233.5,.35,2.4),(392,.3,1.9),(588,.16,1.2))),17.5,.35,.55,.5)
for at,p,k in((3.6,.8,3),(12.4,.2,2),(28.8,.75,3),(37.2,.3,1)):
    for j in range(k): a.pon(s.caw(430+40*q.rand(),.26,int(q.randint(99))),at+.42*j,p,.5,.72)
for at in(9,25,44): a.pon(s.ly('R:creak%d'%(1+int(at)%3),1,.6),at,q.rand(),.3,.4)
a.fin('C',.046)
# ---- M: mar ----
a=Am();a.fondo(viento(40,.6,.35));olas=np.arange(6)*8.0
for i,o0 in enumerate(olas):
    for o,ch in((0,a.L),(1,a.R)):
        d=7.4+.6*q.rand();n=int(d*SR);u=np.arange(n)/n;x=s.flt(q.normal(0,1,n),60,1200)*np.sin(np.pi*u**.62)**2*.55+s.flt(q.normal(0,1,n),900,7000)*np.clip((u-.30)*7,0,1)*(1-u)**1.8*.5+s.flt(q.normal(0,1,n),2500,9000)*np.clip((u-.5)*5,0,1)*(1-u)**1.2*.12
        j=(int((o0+.5*q.rand()+.25*o)*SR)+np.arange(n))%N;np.add.at(ch,j,x*2.6*(.7+.5*q.rand()))
for at,p in((5,.8),(19.5,.2),(31,.65),(43,.4)): a.pon(s.Z['gaviota'][int(at)%3],at,p,.9,.6)
for at,p in((11.5,.3),(26,.75),(38.4,.5)): a.pon(crujido(95+20*q.rand(),1.5),at,p,.9,.3)
a.pon(campana(((311,.5,1.6),(466,.3,1.1),(702,.2,.6)),4),23,.7,.5,.6);a.pon(campana(((311,.5,1.6),(466,.3,1.1),(702,.2,.6)),4),24.1,.7,.35,.6)
a.fin('M',.06)
# ---- S: sal y calor. Chicharras que suben y callan, zumbido de sol y granos que caen ----
a=Am();a.fondo(viento(80,.45,.8))
def chich(o): am=np.maximum(0,np.sin(2*np.pi*(46+5*o)*t))**3;return .30*banda(4700+300*o,.05,90+o)*am*np.clip(lento(9,50+o)*2.4-1.0,0,1)+.12*banda(6100,.04,95+o)*np.maximum(0,np.sin(2*np.pi*71*t))**2*np.clip(lento(11,55+o)*2.6-1.3,0,1)
a.fondo(chich);a.fondo(lambda o:.35*np.sin(2*np.pi*(98+.25*o)*t)*(.3+.7*lento(5,60+o))+.18*np.sin(2*np.pi*(147+.5*o)*t)*(.2+.8*lento(6,63+o)))
for i in range(11): a.pon(s.crepita(1.6,40,1,sd=200+i),q.rand()*T0,q.rand(),.45)
for at in(8,29): a.pon(s.ly('B:rock_falling_0%d'%(2+at%5),1,1.2,400),at,q.rand(),.5,.5)
a.fin('S',.045)
# ---- I: piedra bajo techo. Aire por un corredor, gotas y un coro que no está ----
a=Am();a.fondo(lambda o:.9*banda(85,.5,100+o)*(.4+.6*lento(5,70))+.4*banda(310,.18,104+o)*lento(9,72+o)**2+.22*banda(620,.07,107+o)*lento(12,75+o)**3)
for i in range(16): f=900+1100*q.rand();n=int(.35*SR);u=np.arange(n)/SR;a.pon(np.sin(2*np.pi*(f*u+90*u*u))*np.exp(-u*26),q.rand()*T0,q.rand(),.5*q.rand()+.25,.72)
for k,(f,at) in enumerate(((110,6),(130.8,14),(98,27),(110,37))): a.pon(sum(s.voz('H:Falling3.ogg',6,[(0,f*m),(.5,f*m*1.01),(1,f*m*.99)],.95,.75,0,sd=300+k*5+j,ata=2,sol=.45) for j,m in enumerate((1,1.5,2))),at,.3+.1*k,.7,.85)
for at,p in((20,.8),(43,.25)): a.pon(s.ly('P:chain_0%d'%(1+int(at)%3),1,.6),at,p,.3,.6)
a.fin('I',.05)
# ---- F: fragua ----
a=Am();a.fondo(lambda o:1.1*banda(62,.5,120+o)*(.6+.4*lento(16,80+o))+.5*banda(210,.6,123+o)*(.4+.6*lento(30,83+o)**1.5)+.10*banda(1500,.7,126+o)*lento(60,86+o)**2)
for i in range(26): a.pon(s.crepita(1.2,36,1,sd=240+i),q.rand()*T0,q.rand(),.5*q.rand()+.2)
for i in range(8): a.pon(s.Z['tinaja'][0] if 0 else s.ly('K:impactMetal_heavy_00%d'%(i%5),1,.5),i*6+1.2+.4*q.rand(),.2+.6*q.rand(),.45,.75)
for at in(10,31): a.pon(s.ly('B:rock_falling_0%d'%(3+at%4),1,.5),at,q.rand(),.7,.5)
a.fin('F',.055)
# ---- V: vacío, muy alto ----
a=Am();a.fondo(viento(140,.35,1.8));a.fondo(lambda o:sum(.16*np.sin(2*np.pi*(f+.13*o)*t+j)*lento(6+j,90+j+o*7)**2 for j,f in enumerate((146.83,220,293.66,329.63,440))))
for at,p in((4,.3),(16,.7),(29,.45),(40,.2)): f=[587.3,440,659.3,493.9][int(at)%4];a.pon(campana(((f,.4,4),(f*2.01,.2,2.6),(f*2.98,.08,1.4))),at,p,.4,.8)
a.fin('V',.045)
