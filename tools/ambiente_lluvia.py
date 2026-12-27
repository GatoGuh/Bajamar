# Ambiente de Los Pararrayos (site/data/ambL.mp3): lluvia sobre pizarra, canalones, viento y truenos lejanos. Todo sintetizado, en bucle exacto de 48 s; no necesita fuentes.
import subprocess,numpy as np
SR=44100;T0=48;N=SR*T0;t=np.arange(N)/SR;q=np.random.RandomState(9)
def lento(k,sd): r=np.random.RandomState(sd);y=sum(r.uniform(.4,1)/np.sqrt(i)*np.sin(2*np.pi*i*t/T0+r.uniform(0,6.28)) for i in range(1,k+1));return (y-y.min())/(y.max()-y.min())
def banda(f0,w,sd): r=np.random.RandomState(sd);f=np.fft.rfftfreq(N,1/SR);m=np.exp(-(np.log(np.maximum(f,1)/f0)/w)**2);y=np.fft.irfft(m*(r.normal(size=len(f))+1j*r.normal(size=len(f))),N);return y/y.std()
C=[np.zeros(N),np.zeros(N)]
for o in(0,1):
    ra=.55+.45*lento(9,30+o);C[o]+=.34*banda(2600,.85,1+o)*ra+.20*banda(6200,.45,5+o)*ra**2+.30*banda(520,.6,11+o)*(.5+.5*lento(6,33))+.42*banda(130,.6,15+o)*(.25+.75*lento(7,40+o))
def pon(x,at,p,g): i=(int(at*SR)+np.arange(len(x)))%N;np.add.at(C[0],i,x*g*(1-p));np.add.at(C[1],i,x*g*p)
# gotas sueltas en la pizarra y en el cobre
for _ in range(1500): n=int(.03*SR);u=np.arange(n)/SR;f=q.uniform(1200,5200);pon(np.sin(2*np.pi*f*u)*np.exp(-u*q.uniform(180,420)),q.rand()*T0,q.rand(),.9*q.rand()**2)
for _ in range(70): n=int(.22*SR);u=np.arange(n)/SR;f=q.uniform(620,1500);pon((np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.71*u))*np.exp(-u*22),q.rand()*T0,q.rand(),.30*q.rand())
# canalón que gorgotea
for _ in range(240): n=int(.09*SR);u=np.arange(n)/SR;f=q.uniform(260,620);pon(np.sin(2*np.pi*(f*u+f*3*u*u))*np.sin(np.pi*u/.09)**2,q.normal(14,4)%T0 if q.rand()<.5 else q.normal(37,3)%T0,.75,.22*q.rand())
# truenos lejos
for at,p,g in((7,.3,1.),(22.5,.7,.7),(35,.45,1.15)):
    n=int(7*SR);u=np.arange(n)/SR;x=q.normal(size=n);F=np.fft.rfftfreq(n,1/SR);x=np.fft.irfft(np.fft.rfft(x)*np.exp(-(F/85)**1.1)*(F>24),n);e=sum(a*np.clip((u-d)/.12,0,1)*np.exp(-np.clip(u-d,0,9)/k) for d,a,k in((0,1,.8),(.7,.7,1.1),(1.7,.9,1.3),(3.1,.4,1.4)))*np.clip((7-u)/1.5,0,1);x*=e;pon(x/abs(x).max(),at,p,1.9*g)
M=.4*(C[0]+C[1]);y=np.stack([.6*C[0]+M,.6*C[1]+M],1);y-=y.mean(0);y*=.05/np.sqrt((y**2).mean());y=np.tanh(y*1.2)/1.2
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','72k','/home/claude/bajamar/site/data/ambL.mp3'],input=y.astype(np.float32).tobytes(),check=True);print('pico',abs(y).max().round(2))
