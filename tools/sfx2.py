# Segunda tanda de sonidos (26-12-2026): rehace golpes, habilidades, voces y mundo sobre el banco anterior.
# Fuentes, todas CC0, en /home/claude/dl (se bajan de GitHub):
#   git clone https://github.com/lavenderdotpet/CC0-Public-Domain-Sounds /home/claude/dl/lav
#   git clone https://github.com/sgossner/VCSL /home/claude/dl/vcsl
# Parte del banco de sfx.py tal y como quedó en el commit 15ae361: lo que no se rehace aquí se conserva igual.
# pip install pyworld scipy. `python3 sfx2.py` escribe site/data/sfx.mp3/json y deja una hoja de escucha en /tmp/sfx2/
import subprocess,glob,json,os,sys,numpy as np,pyworld as pw
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;R0='/home/claude/bajamar/';D=R0+'site/data/';L='/home/claude/dl/lav/';V='/home/claude/dl/vcsl/'
G=lambda c,p:subprocess.run(['git','-C',R0,'show',c+':'+p],capture_output=True).stdout
os.makedirs('/tmp/sfx2',exist_ok=True)
if not os.path.exists('/tmp/sfx2/base.mp3'): open('/tmp/sfx2/base.mp3','wb').write(G('15ae361','site/data/sfx.mp3'));open('/tmp/sfx2/base.json','wb').write(G('15ae361','site/data/sfx.json'))
def lee(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
BB=lee('/tmp/sfx2/base.mp3');BJ=json.load(open('/tmp/sfx2/base.json'))
def viejo(k,i=0): o,d=BJ[k][i%len(BJ[k])];return BB[int(o*SR):int((o+d)*SR)].copy()
cache={}
RU={'K':L+'kenney_impactsounds/Audio/','R':L+'kenney_rpgaudio/Audio/','P':L+'80-CC0-RPG-SFX/','C':L+'80-CC0-creature-SFX/','D':L+'80-CC0-creature-sfx-2/','B':L+'75-cc0-breaking-falling-hit-sfx/bfh1_','W':L+'Micro Pack - Organic Wooshes/','M':L+'Micro Pack - CaptSubtle - Melon/','N':L+'Micro Pack - Kitchen Knives/','A':L+'40-cc0-water-splash-slime-sfx/','F':L+'25-CC0-mud-sfx/','X':L+'25-CC0-bang-sfx/','S':L+'100-CC0-SFX/','T':L+'100-cc0-sfx-2/sfx100v2_','O':L+'100-CC0-wood-metal-SFX/','H':L+'MMRetroArcadeSoundsPack1_0_5/Vocal/ogg/','J':L+'warfork-cc0/sounds/players/','E':L+'beast_or_animal/','Q':L+'bb - Books, Paper, Writing (Jan 2021)/','Y':L+'30-cc0-sfx-loops/','I':L+'metal_interactions/','G':V+'Membranophones/Struck Membranophones/','U':V+'Idiophones/Struck Idiophones/','Z':V+'Membranophones/Other Membranophones/'}
def raw(f):
    if f in cache: return cache[f]
    if f.startswith('='): k,i=(f[1:].split('.')+['0'])[:2];d=viejo(k,int(i))
    else:
        g=sorted(glob.glob(glob.escape(RU[f[0]]+f[2:]).replace('[*]','*')+'*')) if not os.path.exists(RU[f[0]]+f[2:]) else [RU[f[0]]+f[2:]]
        g=[x for x in g if x.endswith(('.wav','.ogg','.mp3'))]
        if not g: raise SystemExit('falta '+f)
        d=lee(g[0])
    a=np.abs(d);t=np.argmax(a>a.max()*.03);cache[f]=d[max(0,t-60):]/(a.max()+1e-9);return cache[f]
def flt(x,lo=0,hi=0):
    if lo: x=sosfilt(butter(2,lo/(SR/2),'high',output='sos'),x)
    if hi: x=sosfilt(butter(2,min(.99,hi/(SR/2)),'low',output='sos'),x)
    return x
def ly(f,g=1,p=1,lo=0,hi=0,t=0,s=0,d=0,a=0,r=0,fo=.06):
    x=raw(f) if isinstance(f,str) else f;x=x[int(s*SR):]
    if d: x=x[:int(d*SR*p)]
    if p!=1: n=int(len(x)/p);x=np.interp(np.arange(n)*p,np.arange(len(x)),x)
    if r: x=x[::-1]
    x=flt(x,lo,hi);n=len(x);k=min(n,int(fo*SR));e=np.ones(n);e[n-k:]=np.linspace(1,0,k)**1.5
    if a: k=min(n,int(a*SR));e[:k]*=np.linspace(0,1,k)
    return np.concatenate([np.zeros(int(t*SR)),x*e*g])
def sub(f0,f1,d,g=1,t=0,c=22):
    n=int(d*SR);u=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-u*c);return np.concatenate([np.zeros(int(t*SR)),np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*(5/d))*np.minimum(1,u*400)*g])
rng=np.random.default_rng(9)
def ruido(d,lo,hi,env,g=1,t=0): n=int(d*SR);u=np.arange(n)/n;return np.concatenate([np.zeros(int(t*SR)),flt(rng.standard_normal(n),lo,hi)*env(u)*g*.5])
def ir(d,hi): n=int(d*SR);u=np.arange(n)/SR;return flt(rng.standard_normal(n)*np.exp(-u*6.5/d),180,hi)
IR={'s':ir(.5,3600),'l':ir(1.8,2600)}
def mix(*T,sat=1.6,peak=.9,room=0,big=0,dur=0,cola=.06):
    n=max(map(len,T));y=np.zeros(n)
    for x in T: y[:len(x)]+=x
    y=flt(y,42);lb=flt(y,0,170);m0=np.abs(y).max()+1e-9;ex=flt(np.tanh(lb/m0*5),230,1500);y=y-lb*.72+ex*m0*.5 # el altavoz de un móvil no baja de 200 Hz: el grave se refuerza con armónicos
    for w,k in((room,'s'),(big,'l')):
        if w: z=fftconvolve(y,IR[k]);z*=np.abs(y).max()/(np.abs(z).max()+1e-9)*w;z[:len(y)]+=y;y=z
    y=y/(np.abs(y).max()+1e-9);y=np.tanh(y*sat)/np.tanh(sat)
    if dur and len(y)>dur*SR: y=y[:int(dur*SR)];k=min(len(y),int(max(cola,dur*.35)*SR));y[-k:]*=np.linspace(1,0,k)**1.4
    a=np.abs(y);e=len(y)-np.argmax(a[::-1]>.004);y=y[:e];k=min(len(y),900);y[-k:]*=np.linspace(1,0,k);return (y/np.abs(y).max()*peak).astype(np.float32)
# ---------- voz: se analiza un grito de verdad y se vuelve a cantar con otra melodía, garganta y duración ----------
VC={}
def voz(f,dur,f0c,garg=1,ronco=.4,tiembla=0,s=0,d=0,sd=1,ata=.05,sol=.25,abre=0):
    # f0c: puntos (0..1, Hz); garg <1 alarga la garganta (más grande); ronco: aire y rotura; tiembla: modulación de rugido en Hz
    k=(f,s,d)
    if k not in VC:
        x=raw(f)[int(s*SR):];x=x[:int(d*SR)] if d else x;x=np.concatenate([x,np.zeros(400)]).copy();f0,t=pw.harvest(x,SR,f0_floor=70,f0_ceil=800);sp=pw.cheaptrick(x,f0,t,SR);VC[k]=(f0,sp,pw.d4c(x,f0,t,SR))
    f0,sp,ap=VC[k];e=np.sqrt(sp.sum(1));q=np.random.default_rng(sd);nf=int(dur/.005);u=np.linspace(0,1,nf)
    v=np.where((e>.35*e.max())&(f0>0))[0];v=v if len(v)>6 else np.where(e>.35*e.max())[0];i0,i1=v[0],v[-1];pk=int(np.argmax(np.convolve(e,np.ones(9)/9,'same')))
    # el arranque va como en la toma; luego se queda paseando por la zona más fuerte, sin repetir en bucle; al final, la salida
    na=min(int(ata/.005)+pk-max(0,i0-6),nf//3);nr=int(nf*sol);idx=np.empty(nf);idx[:na]=np.linspace(max(0,i0-6),pk,na);lo,hi=max(i0,pk-14),min(i1,pk+14);w=pk;paso=np.cumsum(q.normal(0,.5,nf));paso-=np.linspace(paso[0],paso[-1],nf);paso=(paso-paso.mean())/(np.abs(paso).max()+1e-9)
    idx[na:nf-nr]=np.clip(pk+paso[na:nf-nr]*(hi-lo)*.5,lo,hi);idx[nf-nr:]=np.linspace(idx[nf-nr-1],min(len(f0)-1,i1+4),nr);j=np.clip(idx.round().astype(int),0,len(f0)-1);S=sp[j].copy();A=ap[j].copy()
    e2=np.sqrt(S.sum(1,keepdims=True));env=np.minimum(1,u/(ata/dur))**.7*np.where(u>1-sol,np.maximum(0,(1-u)/sol)**.8,1)*(1+.10*np.convolve(q.normal(0,1,nf),np.ones(12)/12,'same'));S=S/(e2**2)*(env[:,None]**2)*e.max()**2
    nb=S.shape[1];b=np.arange(nb)
    if garg!=1:
        for i in range(nf): S[i]=np.interp(b/garg,b,S[i]);A[i]=np.interp(b/garg,b,A[i])
    fr=b*SR/2/(nb-1);A=np.clip(A+ronco*(.25+.75*np.clip((fr-700)/2500,0,1)),0,1)**(1-.4*ronco)
    if abre: S*=np.exp(-.5*((fr-2900)/900)**2)*abre+1  # brillo de quien grita con todo
    F=np.interp(u,[p[0] for p in f0c],[p[1] for p in f0c])*(1+.012*np.convolve(q.normal(0,1,nf),np.ones(5)/5,'same')+.012*np.sin(2*np.pi*5.4*u*dur+sd));S=np.maximum(np.nan_to_num(S),1e-13);A=np.clip(np.nan_to_num(A,nan=.9),.001,.999);y=np.nan_to_num(pw.synthesize(F,S.copy(order='C'),A.copy(order='C'),SR))
    n=np.arange(len(y))/SR
    if tiembla: y*=1-.42*(.5+.5*np.sign(np.sin(2*np.pi*tiembla*n+2.5*np.sin(2*np.pi*3.1*n+sd)))*np.abs(np.sin(2*np.pi*tiembla*n+2.5*np.sin(2*np.pi*3.1*n+sd)))**.5)
    return y/(np.abs(y).max()+1e-9)
Z={}
def add(n,*v): Z.setdefault(n,[]).extend(v)
BD=lambda v,r=1:'G:Bass Drum 1/BDrumNew_hit_v%d_rr%d_Sum.wav'%(v,r)
TI=lambda n,v=4,r=1:'G:Timpani 1/Hit/Timpani%d_Hit_v%d_rr%d_Sum.wav'%(n,max(v,4) if n==1 else v,r)
MA=lambda n,v=3,r=1:'G:Frame Drum/HDrum%s_HitMuted_v%d_rr%d_Sum.wav'%(n,v,r)
YU=lambda i:'U:Anvil/'+['Anvil_Hit1_v1','Anvil_Hit1_v2','Anvil_Hit2_v1','Anvil_Hit2_v2'][i%4]

# ================= GRITO DE GUERRA =================
# pecho: rugido ancho que sube y se planta; coro de compañeros una fracción después; tambor y suelo debajo
def grito(srcs,hz,garg,coro,dur=1.75,sd=1):
    c=[(0,hz*.62),(.07,hz*.9),(.16,hz*1.06),(.55,hz*1.0),(.78,hz*.9),(1,hz*.55)]
    p=[ly(voz(srcs[0],dur,c,garg,.42,66,sd=sd,ata=.045,sol=.3,abre=5),1.15,lo=170),ly(voz(srcs[1],dur*.96,[(a,b*.5) for a,b in c],garg*.86,.6,48,sd=sd+1,ata=.06,sol=.32,abre=2),.55,lo=150,hi=5000)]
    for i,s in enumerate(srcs[2:]): k=1+.045*((i*37%7)-3);p.append(ly(voz(s,dur*(.82+.05*i),[(a,b*k*coro) for a,b in c],garg*(1+.05*((i*23%5)-2)),.5,0,sd=sd+5+i,ata=.07,sol=.4,abre=3),.3,lo=220,hi=6500,t=.07+.035*i))
    return mix(*p,ly(BD(7,1),.5,.95,0,320,d=1.2),ly(TI(1),.4,.9,0,900,d=1.4),ly('D:stomp_01.ogg',.4,.8),sub(95,45,.6,.4),ruido(1.3,250,2400,lambda u:np.minimum(1,u*14)*(1-u)**1.6,.16),sat=2.3,big=.2,room=.08,peak=.98,dur=2.5)
add('gritoM',grito(['H:Attack3.ogg','H:Attack4.ogg','H:Attack5.ogg','H:Attack2.ogg','H:Death5.ogg','H:Attack7.ogg'],248,.9,1.0,sd=3),grito(['H:Attack4.ogg','H:Attack3.ogg','H:Death4.ogg','H:Attack7.ogg','H:Attack2.ogg','H:Attack5.ogg'],232,.88,1.05,1.6,sd=12))
add('gritoF',grito(['H:Attack11.ogg','H:Attack3.ogg','H:Death11.ogg','H:Attack10.ogg','H:Attack5.ogg','H:Attack4.ogg'],430,1.0,.62,1.6,sd=5),grito(['H:Attack9.ogg','H:Attack4.ogg','H:Attack11.ogg','H:Death3.ogg','H:Attack3.ogg','H:Attack2.ogg'],405,.98,.64,1.5,sd=17))

# ================= GOLPES =================
cu=['M:Slap the Melon 1.wav','M:Slap the Melon 2.wav','M:Slap the Melon 3.wav','M:Knock the Melon 1.wav','M:Knock the Melon 2.wav']
for i in range(5): # contundente: pegada seca, hueso y peso
    add('hitF',mix(ly('K:impactPunch_heavy_00%d'%i,.8,.9,70),ly('M:Hammer Strike.wav',.75,.82+.05*i,60,5200,d=.3),ly(cu[i],.55,.72,110,4200),ly('B:wood_breaking_0%d'%(1+i%4),.34,1.25,900,7500,.008,d=.16),ly('F:mud_%02d'%(3+i*3),.4,.9,150,4200,.018,d=.25),ly(MA('L',3,1+i%2),.45,.95,0,420,d=.3),sub(150,60,.2,.45),sat=2.6,room=.07,dur=.55))
for i in range(5): # filo: entra, abre y sale
    add('hitB',mix(ly('R:knifeSlice%s'%('' if i%2 else '2'),.55,.8+.05*i,900,9000),ly('N:Big Knife - Scrape %d.wav'%(1+i),.4,1.25,1800,9500,d=.14),ly('M:Rip and Tear %d.wav'%(1+i%2),.75,1.05,220,6500,.012,s=.1+.13*i,d=.2),ly(cu[i],.7,.9,140,5200),ly('F:mud_%02d'%(2+i*4),.5,1.1,200,5000,.03,d=.22),ly('K:impactPunch_medium_00%d'%i,.7,.85),sub(135,58,.15,.5),sat=2.2,room=.06,dur=.48))
for i in range(4): # armadura: chapa que cede, no campana
    add('hitM',mix(ly('K:impactPlate_heavy_00%d'%i,1,.72),ly('B:metal_hit_0%d'%(1+i),.55,.75,200,6000,d=.35),ly(YU(i),.28,.66+.05*i,500,6500,d=.4),ly('P:chain_0%d'%(1+i%3),.22,1.05,900,0,.03,d=.3),ly('K:impactPunch_heavy_00%d'%(i+1),.75,.8),ly(MA('L',3,1+i%2),.6,.9,0,380,d=.3),sub(120,50,.2,.6),sat=2.3,room=.1,dur=.62))
for i in range(3): # crítico: el mismo golpe con el mundo debajo
    add('crit',mix(ly(TI(2+i),.5,.95,90,1400,d=.8),ly(BD(7,1+i%2),.45,1.05,0,420,d=.6),ly('M:Hammer Strike.wav',1,.66+.05*i,60,6000),ly('B:wood_breaking_0%d'%(1+i),.7,.78,250,7500,.006),ly('M:Rip and Tear %d.wav'%(1+i%2),.7,.8,120,6000,.02,s=.35+.2*i,d=.45),ly('X:shot_0%d'%(1+i),.3,.75,300,5000,d=.14),sub(120,42,.4,.5),sat=2.7,room=.12,big=.05,peak=.97,dur=.95))
for i in range(4): add('gore',mix(ly('M:Rip and Tear %d.wav'%(1+i%2),.9,.72,80,6000,s=.15*i,d=.6),ly('F:mud_%02d'%(7+i*4),.8,.7,60,5000,.01),ly('A:slime_%02d'%(2+i*3),.6,.7,80,5000,.03),ly('B:wood_breaking_0%d'%(1+i),.55,.7,250,6500,.01),ly('K:impactSoft_heavy_00%d'%i,.9,.7),ly('M:Unimaginably Uncomfortable Gooshy Sounds %d.wav'%(1+i),.35,.8,150,5000,.12,d=.5),sub(95,38,.28,.7),sat=2.1,room=.08,dur=.95))
for i in range(4): add('stick',mix(ly('W:Thunk %d.wav'%(1+i%2),.8,.8+.07*i),ly('R:chop',.7,.8+.05*i),ly('K:impactWood_heavy_00%d'%i,.45,.9),ly('M:Knock the Melon %d.wav'%(1+i%3),.6,1),ly('F:mud_%02d'%(5+i*5),.4,1.2,250,6000,.012,d=.18),sub(150,62,.12,.45),sat=2,room=.05,dur=.42))
W=['Swish 1','Swish 2','Swish 5','Classic Swish 1','Classic Swish 2','Swish 6']
for i in range(3): add('swH',mix(ly('W:Swish %d.wav'%(3+i),1,.52+.04*i,45,3400),ly('W:Classic Swish 3.wav',.7,.5,40,1500,.03),ruido(.42,90,700,lambda u:np.sin(np.pi*u)**2.2,.9),ly('N:Big Knife - Sheath %d.wav'%(1+i%2),.10,.6,1200,6000,.1),sat=1.5,peak=.66,dur=.75))
for i in range(5): add('swL',mix(ly('W:'+W[i]+'.wav',1,.9+.05*i,220,8000),ruido(.2,900,6500,lambda u:np.sin(np.pi*u**.8)**3,.4,.02),ly('N:Small Knife - Unsheath %d.wav'%(1+i%2),.13,1.1,2500,0,.02,d=.16),sat=1.3,peak=.52,dur=.36))
for i in range(4): add('hurt',mix(ly('K:impactPunch_heavy_00%d'%i,.8,.8,80),ly('K:impactPlate_medium_00%d'%i,.6,.75,200,5500),ly('M:Slap the Melon %d.wav'%(1+i%3),.5,.6,90,2600),ly('R:cloth%d'%(1+i),.25,.8,300,5000,.03),ly(TI(3),.25,.9,90,700,d=.3),sub(130,55,.2,.45),sat=2.3,room=.07,dur=.5))

# ================= HABILIDADES =================
rock=lambda i:'B:rock_breaking_0%d'%(1+i%3)
for i in range(3): add('grietaH',mix(ly(BD(7,1+i%2),1,.8,0,380,d=1.4),ly(TI(1,4,1+i%2),.6,.72,0,700,d=1.4),ly(rock(i),.85,.66,80,6500),ly('B:rock_falling_0%d'%(2+i),.6,.7,120,6000,.10),ly('K:impactMining_00%d'%i,.8,.55,60),ly('X:cannon_0%d'%(1+i),.35,.7,50,1800,d=.7),ly('F:mud_%02d'%(10+i),.4,.6,60,3000,.05),sub(80,27,.75,1),sat=2.6,room=.14,big=.1,peak=.98,dur=1.8))
for i in range(5): add('grietaS',mix(ly('B:rock_falling_0%d'%(1+i),.9,.82+.04*i,120,7000,d=.6),ly(rock(i),.6,.9,150,6500,d=.4),ly('P:item_stone_0%d'%(1+i%4),.4,.7),ly(MA('L',3,1+i%2),.7,.75,0,300,d=.4),sub(95,40,.22,.6),sat=1.9,peak=.62,dur=.65))
for i in range(2): add('salto',mix(ly(BD(7,1+i),1,.7,0,340,d=1.6),ly(TI(1,4,1+i),.8,.62,0,620,d=1.8),ly('M:Hammer Strike.wav',.6,.5,40,3000),ly(rock(i),1,.58,60,6000,.01),ly(rock(i+1),.6,.8,300,7500,.05),ly('B:rock_falling_0%d'%(4+i*2),.7,.62,90,5500,.16),ly('B:metal_hit_0%d'%(3+i),.3,.6,200,4000),sub(72,24,.95,1.1),sat=2.8,room=.14,big=.14,peak=.99,dur=2.1))
for i in range(3): add('polvora',mix(ly('X:cannon_0%d'%(2+i),1,.82),ly('X:bang_0%d'%(3+i*2),.6,.8,200,7000),ly('S:explosion',.5,.8,60,5000,.02),ly(BD(7,1+i%2),.8,.85,0,360,d=1),ly('B:metal_falling_0%d'%(1+i),.32,1.15,900,8000,.12),ruido(1.3,300,2600,lambda u:np.minimum(1,u*20)*(1-u)**2.6,.35,.03),sub(90,26,.6,1),sat=2.8,big=.18,peak=.98,dur=1.9))
def crepita(d,n,g,t=0,sd=1): # brasas que saltan
    q=np.random.default_rng(sd);y=np.zeros(int(d*SR))
    for _ in range(n): k=int(q.integers(20,160));o=int(q.uniform(0,1)**1.5*(len(y)-400));y[o:o+k]+=q.normal(0,1,k)*np.exp(-np.arange(k)/k*4)*q.uniform(.2,1)
    return np.concatenate([np.zeros(int(t*SR)),flt(y,900,9000)*g])
llama=lambda d,g,t=0,at=8,fo=2:ruido(d,70,900,lambda u:np.minimum(1,u*at)*(1-u)**fo*(1+.5*np.sin(u*61+3*np.sin(u*23))),g,t)
for i in range(3): add('brasa',mix(llama(.8,1.5,at=10),ly('P:spell_fire_0%d'%(1+i),.7,.8,60,6000),ly('W:Swish %d.wav'%(3+i),.5,.6,60,2200),crepita(.8,34,.5,.04,i),ly('=fire.%d'%i,.35,.9),sat=1.7,peak=.62,dur=.85))
for i in range(3): add('brasaB',mix(ly('X:cannon_0%d'%(1+i),.6,.7,0,2600,d=.9),llama(1.7,2.2,at=30,fo=1.8),ly('P:spell_fire_0%d'%(4+i),.7,.66,50,6500),ly('=boom.%d'%i,.55,.9),crepita(1.7,95,.7,.08,i+5),ly(BD(7,1+i%2),.8,.8,0,340,d=1),ly('B:rock_falling_0%d'%(5+i),.3,1.2,700,8000,.3),sub(78,27,.6,.9),sat=2.3,big=.14,peak=.92,dur=1.9))
gl=['B:glass_breaking_0%d'%i for i in range(1,7)]
for i in range(3): add('escarcha',mix(ly('=nova.%d'%i,.6,.82),*[ly('K:impactGlass_heavy_00%d'%((i+j)%5),.42-.04*j,.5+.1*j,250,8500,.03*j+.02) for j in range(5)],ly(gl[i],.45,.62,500,9000,.13),ly(gl[i+3],.3,.85,900,10000,.24),ly('O:wood_cracking_0%d'%(1+i),.5,.6,200,5000,.02),ruido(1.4,2200,9500,lambda u:np.minimum(1,u*18)*(1-u)**3.2,.16),ly(BD(5,1+i%2),.7,.7,0,300,d=.9),sub(90,34,.35,.6),sat=1.9,big=.18,peak=.88,dur=1.8))
for i in range(3): # tralla: silba, chasquea y deja un zumbido
    ch=np.zeros(1400);ch[:90]=rng.normal(0,1,90)*np.exp(-np.arange(90)/22);ch=flt(ch,900,11000);ch/=abs(ch).max()
    add('latigo',mix(ruido(.16,700,7500,lambda u:u**2.4,.7),ly('W:Whistle %d.wav'%(1+i),.35,1.6,900,9000,d=.16),ly(ch,1.1,1,t=.10),ly(ch,.6,.8,t=.145),ly(ch,.4,1.2,t=.19),ly('X:shot_0%d'%(1+i),.35,1.3,900,8000,.1,d=.1),ly('=zap.%d'%i,.5,1.15,600,9000,.10,d=.35),ly(BD(3,1+i%2),.45,1.1,0,280,.1,d=.35),sat=2.2,room=.12,peak=.78,dur=.85))
trueno=ly('T:thunder_01',1,.8,35,2600,d=2.6)
for i in range(2): add('bolt',mix(ly('T:thunder_01',1,1.25+.15*i,60,9000,d=1.8),ly('X:shot_0%d'%(1+i),.6,.9,500,9000,d=.12),ly('=zap.%d'%i,.6,.85),ly('X:cannon_0%d'%(3+i),.5,.6,0,900,d=1.2),sub(84,28,.6,.8),sat=2.5,big=.16,peak=.96,dur=2.3))
for i in range(3): add('zap',mix(ly('=zap.%d'%i,1,.95+.06*i,120,9000,d=.5),ly('X:shot_0%d'%(1+i),.35,1.2,1200,10000,d=.07),crepita(.4,40,.6,.02,i+30),sat=2.2,room=.08,peak=.66,dur=.55))
for i in range(2): add('orb',mix(ly('T:thunder_01',.9,.62,35,700,s=.25,d=1.6,a=.1),ruido(1.7,90,520,lambda u:np.sin(np.pi*u)**1.4,1),ly('=zap.%d'%i,.35,.7,200,5000,.18),crepita(1.3,30,.35,.2,i+40),ly('Y:rain',.12,1,800,6000,.1,d=1.4,a=.3),sat=1.7,big=.18,peak=.74,dur=1.9))
for i in range(2): add('brea',mix(ly('F:mud_%02d'%(17+i),1,.55,50,2600),ly('A:slime_%02d'%(9+i*4),.8,.5,50,3000,.05),ly('A:loop_bubbles_1',.5,.5,60,2200,.15,s=i,d=1),ly('A:bubble_0%d'%(1+i),.7,.45,0,0,.42),ly('A:bubble_0%d'%(2+i),.5,.4,0,0,.72),sub(70,40,.4,.5),sat=1.8,big=.08,peak=.72,dur=1.4))
# cuervos: garganta de grito agudo, corta y muy rota
def caw(hz,d,sd): return voz('H:Attack11.ogg',d,[(0,hz*.86),(.2,hz*1.08),(.6,hz),(1,hz*.78)],1.32,.95,41,sd=sd,ata=.015,sol=.35)
alas=lambda n,t0,g,sd:[ly('R:cloth%d'%(1+(j+sd)%4),g*(1-.07*j),1.7,250,5000,t0+j*.085,d=.09) for j in range(n)]
for i in range(3): add('cuervos',mix(ly(caw(500+40*i,.26,i+1),.8,lo=600,hi=6500,t=.03),ly(caw(560-30*i,.22,i+7),.55,lo=600,hi=6500,t=.33),ly(caw(470,.2,i+11),.35,lo=600,hi=5200,t=.55+.05*i),*alas(8,0,.75,i),ly('W:Gentle Swish.wav',.5,.8,80,3000),ruido(.6,60,420,lambda u:(1-u)**1.5*np.minimum(1,u*12),.5),sat=1.7,big=.1,peak=.62,dur=1.2))
add('paja',mix(ly('R:cloth1',.9,.7,200),ly('Q:Riffle Pages 1.wav',.5,.75,500,7000,d=.5),ly('O:wood_hammer_01',.8,.7),ly('K:impactWood_heavy_001',.7,.6,0,0,.02),ly('K:footstep_grass_002',.8,.7,100,0,.12),ly('F:mud_05',.6,.7,60,3000,.03),ly(MA('L'),.5,.7,0,300,d=.3),sat=1.8,room=.06,peak=.62,dur=.9))
add('cepo',mix(ly('O:metal_spring_01',.6,.7,200),ly('I:metal_button_press1',.8,.7),ly('K:impactPlate_medium_001',.6,.65),ly('P:chain_02',.4,.9,400,0,.05),ly('F:mud_08',.6,.7,60,3500,.04),sat=1.7,room=.05,peak=.58,dur=.8))
for i in range(3): add('lanza',mix(ly('W:Swish %d.wav'%[1,2,5][i],1,.78,120,6500),ly('W:Twirl Smol %d.wav'%(1+i),.3,.8,300,5000,.02),ruido(.3,160,1400,lambda u:u**.7*(1-u)**2.2*4,.8),ly('R:cloth%d'%(i+1),.35,.9,200,5000),ly('R:drawKnife%d'%(1+i),.12,1.2,1500,0,.02,d=.2),sat=1.5,peak=.54,dur=.6))
for i in range(3): add('puas',mix(*[ly('W:Swish 4.wav',.7-.09*j,1.15+.13*j+.05*i,400,9000,.022*j,d=.18) for j in range(4)],ly('P:item_wood_0%d'%(1+i),.45,1.25,500,8000),ly('B:wood_breaking_0%d'%(1+i),.3,1.5,900,8000,d=.12),sat=1.6,peak=.52,dur=.42))
for i in range(3): add('clavaJ',mix(ly('W:Thunk %d.wav'%(1+i%2),1,.7+.06*i),ly('F:mud_%02d'%(12+i),.6,.8,80,4000),ly('O:metal_spring_02',.12,1.3,300,3000,.03,d=.4),ly('K:impactWood_heavy_00%d'%i,.5,.7),sub(120,55,.14,.5),sat=1.8,peak=.5,dur=.5))
for i in range(4): add('flick',mix(ly('W:Swish 4.wav',.8,.72+.08*i,150,8000),ruido(.17,200,2800,lambda u:u**3,.9),ly('Q:Page Turn Fast.wav',.45,1.3+.1*i,900,9000,.04,d=.14),ly('N:Small Knife - Unsheath %d.wav'%(1+i%2),.25,1.2,1800,0,.08,d=.12),ly(MA('S',2,1+i%2),.5,.7,0,500,.10,d=.2),sat=1.8,peak=.52,dur=.34))
add('summon',mix(ly('=summon',.8,.9),ly('R:cloth2',.4,.6,150,3000),peak=.6))
for i in range(3): add('fire',mix(llama(.7,1.2,at=14),ly('P:spell_fire_0%d'%(5+i),.8,.85),crepita(.7,24,.4,.05,60+i),sat=1.6,peak=.58,dur=.8))
for i in range(3): add('slam',mix(ly('=slam.%d'%i,.8,.95),ly(TI(1,4,1+i%2),.6,.7,0,600,d=1.2),ly(rock(i),.6,.62,80,6000,.01),ly('F:mud_%02d'%(20+i),.4,.6,60,3000,.03),sub(74,26,.6,.7),sat=2.4,room=.12,peak=.96,dur=1.6))

# ================= ENEMIGOS =================
mu=[('H:InhumanMoan2.ogg',1.5,[(0,92),(.4,118),(1,74)]),('H:Death7.ogg',1.3,[(0,104),(.3,126),(1,70)]),('H:InhumanMoan.ogg',1.2,[(0,80),(.5,98),(1,66)]),('H:Death2.ogg',1.4,[(0,120),(.25,96),(1,62)])]
for i,(f,d,c) in enumerate(mu): add('ahIdle',mix(ly(voz(f,d,c,.86,.55,27+4*i,sd=20+i,ata=.18,sol=.4,abre=1),1,lo=170,hi=4500),ly('C:breath',.25,.6,200,3000,.1),ly('F:mud_%02d'%(4+i),.12,.6,100,2500,.3),sat=1.8,room=.1,big=.08,peak=.5))
at=[('H:InhumanAttack2.ogg',.75,[(0,96),(.25,190),(.7,165),(1,90)]),('H:Attack8.ogg',.7,[(0,110),(.2,205),(1,95)]),('H:InhumanAttack4.ogg',.8,[(0,100),(.3,178),(1,84)]),('H:Attack6.ogg',.65,[(0,120),(.25,220),(1,100)])]
for i,(f,d,c) in enumerate(at): add('ahAtk',mix(ly(voz(f,d,c,.84,.7,52+5*i,sd=30+i,ata=.05,sol=.35,abre=2.5),1,lo=210,hi=6500),ly('D:attack_0%d'%(1+i),.35,.75,200,5000),sat=2.1,room=.1,peak=.62,dur=1))
for i,(f,h) in enumerate([('H:Hit18.ogg',150),('H:Hit14.ogg',130),('H:Hit21.ogg',165),('H:Hit2.ogg',140)]): add('ahHurt',mix(ly(voz(f,.34,[(0,h*1.15),(.3,h),(1,h*.6)],.86,.6,44,sd=40+i,ata=.02,sol=.45),1,lo=110,hi=4500),sat=2,room=.08,peak=.5,dur=.5))
for i,(f,d,h) in enumerate([('H:Death8.ogg',1.0,128),('H:Death10.ogg',1.1,140),('H:Death6.ogg',1.2,150),('H:InhumanDeath1.ogg',1.1,170)]): add('ahDie',mix(ly(voz(f,d,[(0,h*1.2),(.18,h*1.35),(.5,h),(1,h*.42)],.84,.65,34,sd=50+i,ata=.03,sol=.55,abre=1),1,lo=160,hi=5500),ly('C:breath',.4,.55,150,2600,.55),ly('F:mud_%02d'%(9+i),.25,.6,100,3000,.5),sat=1.9,room=.1,big=.08,peak=.62))
for i in range(3): add('crAtk',mix(ly('O:wood_cracking_0%d'%(1+i),.9,.7,200,7000,d=.35),ly('K:impactWood_heavy_00%d'%i,.8,.55),ly('N:Serrated Knife - Scrape %d.wav'%(1+i),.35,.7,900,7000,d=.25),ly('C:bug_0%d'%(1+i),.4,.5,150,4000),ly('K:impactPlank_medium_00%d'%i,.6,.7,0,0,.09),sat=2.1,room=.06,peak=.6,dur=.6))
for i in range(3): add('crDie',mix(ly('B:wood_breaking_0%d'%(1+i),1,.58,150,7500),ly('F:mud_%02d'%(14+i),.8,.65,60,4500,.04),ly('O:wood_cracking_0%d'%(2+i%3),.6,.6,150,6000,.05),ly('A:slime_%02d'%(4+i*4),.6,.55,60,4000,.1),ly('D:bug_0%d'%(5+i),.5,.42,120,3500),sat=2,room=.07,peak=.7,dur=1))
for i in range(2): add('meAtk',mix(ly(voz('H:Falling%d.ogg'%(2+i),1.1,[(0,330),(.4,415),(1,250)],1.12,.8,0,sd=60+i,ata=.25,sol=.5),1,lo=350,hi=4800),ly(voz('H:Falling3.ogg',1.0,[(0,248),(.4,311),(1,188)],1.0,.9,0,sd=70+i,ata=.3,sol=.5),.5,lo=250,hi=3500),ruido(1.1,500,3500,lambda u:np.sin(np.pi*u)**2,.3),sat=1.4,big=.35,peak=.5,dur=1.7))
for i in range(2): add('moAtk',mix(ruido(.55,2200,9500,lambda u:np.minimum(1,u*16)*(1-u)**1.3*(1+.4*np.sin(u*190)),1),ly('D:monster_1%d'%(0+2*i),.4,.9,200,5000),ly('W:Swish 5.wav',.6,.8,150,6000,.05),ly('F:mud_0%d'%(6+i),.4,1,150,4000,.12),sat=1.6,peak=.52,dur=.75))
for i in range(3): add('goAtk',mix(ly('E:Growl%s.wav'%['',' 1',' 2'][i],.7,.8,90,2200,s=.3,d=1.1),ly('H:InhumanAttack1.ogg',.9,.75,90,4000,d=1.1),ly('B:rock_falling_0%d'%(2+i*2),.7,.55,60,5500),ly('P:stones_0%d'%(1+i),.4,.6,80,5000,.2),ly(TI(1,3),.4,.6,0,400,d=1),sat=2.1,room=.12,big=.08,peak=.76,dur=1.5))
for i in range(2): add('goDie',mix(ly(rock(i),1,.5,50,6500),ly('B:rock_falling_0%d'%(3+i*2),.9,.55,60,6000,.14),ly('B:rock_falling_0%d'%(6+i),.6,.7,100,7000,.5),ly('H:InhumanDeath3.ogg',.45,.4,50,2000),ly(BD(7,1+i),.8,.65,0,300,.2,d=1.2),sub(70,26,.6,.7),sat=2.2,room=.13,big=.08,dur=2.1))
for i in range(2): add('raAtk',mix(*[ly(voz('H:Laugh1.ogg' if j%2 else 'H:Death7.ogg',.9+.1*j,[(0,118+9*j),(.5,104+9*j),(1,82)],.9+.06*j,1,0,sd=80+i*5+j,ata=.08,sol=.4,s=.2*i),.7,lo=700,hi=6500,t=.05*j) for j in range(3)],ly('Q:Pen Writing %d.wav'%(1+i),.4,1.1,900,9000,d=.8),ly('Q:Page Turn %d.wav'%(1+i),.4,.8,400,7000,.5),sat=1.5,big=.3,peak=.55,dur=1.7))
for i in range(2): add('boss',mix(ly(voz('H:InhumanAttack2.ogg',2.6,[(0,60),(.18,104),(.5,92),(1,48)],.68,.65,31,sd=90+i,ata=.12,sol=.4,abre=1),1,lo=45,hi=4200),ly(voz('H:Attack3.ogg',2.4,[(0,82),(.18,150),(.5,132),(1,70)],.72,.7,43,sd=95+i,ata=.12,sol=.4),.6,lo=80,hi=3800),ly('E:Growl %d.wav'%(1+i),.7,.55,40,1200,d=2.4),ly(TI(1),.8,.6,0,600,d=3),ly('G:Bass Drum 2/bassdrum_hit_ff.wav',.8,.8,0,300,d=2.5),ly('U:Gong 1/*',.3,.6,40,1800,d=3.5),sat=2.5,big=.32,peak=.97,dur=3.8))
for i in range(3): add('bossH',mix(ly(voz(['H:InhumanAttack4.ogg','H:InhumanAttack2.ogg','H:Attack4.ogg'][i],1.3,[(0,70),(.2,128-9*i),(.55,112),(1,56)],.7,.65,36+4*i,sd=110+i,ata=.07,sol=.42,abre=.9),1,lo=55,hi=4500),ly('E:Growl%s.wav'%['',' 1',' 2'][i],.6,.6,40,1300,s=.2,d=1.2),ly(TI(1,3),.5,.7,0,500,d=1.4),sat=2.3,big=.22,peak=.8,dur=2))
add('rise',mix(ly('F:mud_16',.9,.5,50,3500),ly('B:falling_04',.7,.7,60,3500),ly('F:mud_22',.7,.6,60,4000,.3),ly('B:rock_falling_08',.4,.8,150,6000,.15),ly(voz('H:Death9.ogg',.8,[(0,80),(.5,112),(1,70)],.84,.7,30,sd=120,ata=.2,sol=.4),.45,lo=90,hi=3000,t=.4),room=.1,peak=.62,dur=1.6))

# ================= ACTO II Y MUNDO =================
for i in range(2): add('martillo',mix(ly('O:wood_hammer_0%d'%(1+i),1,.72),ly('K:impactWood_heavy_00%d'%(2+i),.8,.62),ly('Q:Hardcover Tap %d.wav'%(1+i),.5,.6),sub(140,62,.12,.5),sat=2.2,room=.3,big=.22,peak=.85,dur=1.1))
for i in range(3): add('puja',mix(ly(voz(['H:Attack5.ogg','H:Attack7.ogg','H:Hit4.ogg'][i],.42,[(0,190+20*i),(.35,265+20*i),(1,205)],.98,.25,0,sd=130+i,ata=.03,sol=.35,abre=2),1,lo=240,hi=5000),sat=1.8,room=.2,big=.12,peak=.62,dur=.8))
for i in range(3): add('sal',mix(ly('B:rock_breaking_0%d'%(1+i),.8,1.15,300,9000,d=.5),ly('K:impactGlass_heavy_00%d'%i,.4,.55,300,6000),ly('P:item_stone_0%d'%(1+i),.7,1),ruido(.5,2500,9500,lambda u:np.minimum(1,u*30)*(1-u)**2.4,.4,.02),ly('K:impactMining_00%d'%i,.6,.8),sat=1.9,room=.07,peak=.66,dur=.75))
for i in range(2): add('tinaja',mix(ly('B:glass_breaking_0%d'%(1+i),.4,.5,150,5000),ly('S:pot_0%d'%(1+i),.8,.55),ly('S:dishes_0%d'%(1+i),.5,.55,150,5000,.04),ly('B:rock_breaking_0%d'%(1+i),.6,.85,150,6000),ruido(1.6,120,1400,lambda u:np.minimum(1,u*9)*(1-u)**1.6,.8,.06),ly(BD(5,1),.7,.8,0,300,d=.8),sat=2,room=.12,big=.12,peak=.85,dur=1.8))
add('compuerta',mix(ly('O:wood_squeak_01',.5,.5,80,4000),ly('P:chain_03',.7,.7),ly('P:chain_01',.6,.65,0,0,.35),ly('O:metal_slam_01',.7,.55,50,4000,.8),ly('A:loop_water_02',.7,.7,80,4500,.75,d=1.8,a=.3,fo=.7),ly(BD(5,1),.7,.7,0,280,.8,d=.9),sat=1.9,big=.16,peak=.8,dur=2.6))
for i in range(2): add('ola',mix(ruido(2.6,90,1700,lambda u:(np.sin(np.pi*u**.55))**2*1.2,1),ruido(2.4,1400,8000,lambda u:np.clip((u-.28)*5,0,1)*(1-u)**1.7,.5,.1),ly('A:splash_0%d'%(1+i),.5,.55,80,5000,.75),sat=1.5,big=.12,peak=.72,dur=2.8))
for i in range(2): add('canon',mix(ly('X:cannon_0%d'%(4+i),1,.72),ly('X:cannon_01',.7,.55,0,2000),ly(BD(7,1+i),.9,.7,0,320,d=1.5),ly('X:bang_0%d'%(5+i),.4,.7,200,6000),sub(76,23,.8,1),sat=2.9,big=.28,peak=.99,dur=2.4))
add('faro',mix(ly('O:metal_open_01',.5,.5,80,3500),ly('O:wood_squeak_02',.35,.45,80,3000,.1),ly('Y:machine_03',.4,.6,60,1800,d=1.6,a=.3),ly('P:chain_02',.35,.7,200,0,.3),sat=1.5,big=.2,peak=.55,dur=2))
def gav(h,sd): return voz('H:Attack10.ogg',.34,[(0,h*.8),(.25,h*1.12),(1,h*.72)],1.35,.35,0,sd=sd,ata=.03,sol=.5)
for i in range(3): add('gaviota',mix(*[ly(gav(760-34*j+30*i,140+i*7+j),.8-.12*j,lo=700,hi=7000,t=.36*j+.04*i) for j in range(4)],sat=1.2,big=.4,peak=.36,dur=2.4))
add('garfioT',mix(ly('W:Twirl Smol 3.wav',.6,.8,200,6000),ly('P:chain_01',.6,.9,300),ly('O:metal_hit_03',.4,.9,300,7000,.16),ly('W:Swish 3.wav',.6,.8,100,5000),sat=1.7,peak=.62,dur=.8))
# mismo volumen percibido que antes (como mucho 2,5 dB más): lo que cambia es el sonido, no la mezcla
for k in Z:
    if k in BJ and k not in('hitF','hitB','hitM','crit'):
        ob=20*np.log10(np.sqrt((viejo(k)**2).mean())+1e-9)+2.5
        for i,x in enumerate(Z[k]): r=20*np.log10(np.sqrt((x**2).mean())+1e-9);Z[k][i]=(x*min(1,10**((ob-r)/20))).astype(np.float32)
if __name__=='__main__':
    SOLO=sys.argv[1:];J={};out=[np.zeros(2000,np.float32)];o=2000;K=list(BJ)+[k for k in Z if k not in BJ];K=[k for k in K if k not in('cry','ink','spike')] # sustituidos por grito, brea y púas
    K+=['spike','ink'];Z['spike']=Z['puas'];Z['ink']=Z['brea']
    for k in K:
        J[k]=[]
        for x in (Z[k] if k in Z else [viejo(k,i).astype(np.float32) for i in range(len(BJ[k]))]):
            if k in('spike','ink'): continue
            J[k].append([round(o/SR,4),round(len(x)/SR,4)]);out+=[x.astype(np.float32),np.zeros(2600,np.float32)];o+=len(x)+2600
    J['spike']=J['puas'];J['ink']=J['brea'];y=np.concatenate(out)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','96k',D+'sfx.mp3'],input=y.tobytes());json.dump(J,open(D+'sfx.json','w'),separators=(',',':'))
    print('sonidos',len(J),'nuevos o rehechos',len(Z),'seg',round(o/SR,1),os.path.getsize(D+'sfx.mp3')//1024,'KB')
