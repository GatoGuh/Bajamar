# Ambiente de tierra firme (páramo, campos, camposanto): viento sintetizado en bucle exacto, con crujidos y una campana lejana -> site/data/ambC.mp3
import numpy as np,subprocess
SR=44100;D=48;N=SR*D;r=np.random.RandomState(7);t=np.arange(N)/SR
def lento(k,s):  # curva lenta y periódica 0..1
    q=np.random.RandomState(s);y=sum(q.uniform(.4,1)/np.sqrt(i)*np.sin(2*np.pi*i*t/D+q.uniform(0,6.28)) for i in range(1,k+1));return (y-y.min())/(y.max()-y.min())
def banda(f0,w,s):  # ruido circular en torno a f0
    q=np.random.RandomState(s);f=np.fft.rfftfreq(N,1/SR);m=np.exp(-(np.log(np.maximum(f,1)/f0)/w)**2);S=m*(q.normal(size=len(f))+1j*q.normal(size=len(f)));y=np.fft.irfft(S,N);return y/y.std()
def canal(o):
    g=lento(7,1);g2=lento(11,2+o);y=.55*banda(150,.75,10+o)*(.35+.65*g)+.34*banda(420,.45,20+o)*(.12+.88*g*g2)
    for j,(f,s) in enumerate(((540,3),(690,4),(880,5))): y+=.13*banda(f,.07,30+j*3+o)*(lento(13,s)**3)*g   # silbido entre piedras
    y+=.05*banda(3200,.6,60+o)*(g*g2)**2   # hierba seca
    return y
L,R=canal(0),canal(1);M=.4*(L+R);L,R=.6*L+M,.6*R+M
def suma(x,at,p):
    i=(int(at*SR)+np.arange(len(x)))%N;L[i]+=x*(1-p);R[i]+=x*p
for at,p in((9.3,.7),(27.8,.25),(39.1,.6)):   # madera que cruje
    n=int(.9*SR);u=np.arange(n)/SR;f=170+60*np.sin(u*5)+25*r.normal();puls=(np.cumsum(f/SR)%1<.06).astype(float);k=np.exp(-np.arange(900)/110)*np.sin(np.arange(900)*2*np.pi*620/SR);suma(np.convolve(puls,k)[:n]*np.sin(np.pi*u/.9)**2*.16,at,p)
n=int(9*SR);u=np.arange(n)/SR;b=sum(a*np.exp(-u/d)*np.sin(2*np.pi*f*u) for f,a,d in((196,.5,3.2),(233.5,.35,2.4),(392,.3,1.9),(588,.16,1.2),(784,.1,.8)));k=np.minimum(1,u/.02);suma(b*k*.16,18.5,.35)
y=np.stack([L,R],1);y*=.046/np.sqrt((y**2).mean());y=np.tanh(y*1.1)/1.1
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','72k','/home/claude/bajamar/site/data/ambC.mp3'],input=y.astype(np.float32).tobytes(),check=True);print('pico',abs(y).max().round(2),'rms',np.sqrt((y**2).mean()).round(3))
