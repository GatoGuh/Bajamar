# Adapta los clips (Mesh2Motion / Quaternius, CC0) al esqueleto del juego -> site/data/anims.bin
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
from glb import *
D='/home/claude/dl/an/h/'
B=['hips','chest','head','armL','foreL','handL','armR','foreR','handR','thighL','shinL','footL','thighR','shinR','footR']
PAR=[-1,0,1,1,3,4,1,6,7,0,9,10,0,12,13]
SRC=['pelvis','spine_03','head','upperarm_l','lowerarm_l','hand_l','upperarm_r','lowerarm_r','hand_r','thigh_l','calf_l','foot_l','thigh_r','calf_r','foot_r']
# nombre: (archivo, t0, t1, paso) — t en segundos del original
C={'sw2':('two-handed-horizontal-swing',0,1.6),'sl2':('two-handed-overhead-slam',0,1.77),'saA':('sword-regular-a',0,.4),'saB':('sword-regular-b',0,.53),'saC':('sword-regular-c',0,1.67),'comb':('one-hand-slash-combo',0,1.73),
'jump':('jump-attack',0,2.4),'pound':('attack-ground-pound',0,2.2),'throw':('spear-throw',0,1.33),'cast':('overhandthrow',0,1.27),'fish':('fishing-cast',0,2.1),'burst':('power-burst',.3,2.9),'cheer':('cheer-two-arms',0,1.57),'yell':('zombie-yell',0,3.6),
'idS':('idle-sword',0,2.04),'idP':('polearm-idle',0,2.57),'idL':('spell-simple-idle',0,2.6),'run':('jog',0,1.17),'spr':('sprint',0,.79),'runP':('polearm-run',0,.79),'walk':('walk',0,1.62),'roll':('roll',0,1.4),
'zw':('zombie-walk',0,1.33),'zw3':('zombie-walk-3',0,2.04),'zr':('zombie-run',0,.75),'zs':('zombie-scratch',0,1.73),'zi':('zombie-idle',0,2.96),'zu':('zombie-rise',1.2,3.4),'wl':('walk-large',0,1.42),
'hit':('hit-chest',0,.37),'kb':('hit-knockback',0,.79),'dB':('death-b',0,1.6),'dC':('death-c',0,2.0),'dD':('death-d',.9,1.95),'plant':('farm-plantseed',0,2.7),'hurt':('idle-hurt',0,1.62)}
nz=lambda v:v/np.linalg.norm(v)
def frame(up,z):
    up=nz(up);x=nz(np.cross(up,z));return np.stack([x,up,np.cross(x,up)],1)
g=Glb(D+'rest-pose.glb');ix={k:i for i,k in enumerate(g.name)};
_,M=g.sample();R0=M[0];P0=R0[:,:3,3];p=lambda n:P0[ix[n]]
print('reposo: brazo',nz(p('lowerarm_l')-p('upperarm_l')),'cadera',p('pelvis'),'mano izq x',p('hand_l')[0])
Z=np.array([0,0,1.]);O={}
for i,b in enumerate(B):
    s=SRC[i];sd=s[-1]
    if b in('hips','chest','head') or b.startswith('foot'): F=np.eye(3)
    elif b.startswith('arm'): F=frame(p('upperarm_'+sd)-p('lowerarm_'+sd),Z)
    elif b.startswith('fore'): F=frame(p('lowerarm_'+sd)-p('hand_'+sd),Z)
    elif b.startswith('hand'):
        up=nz(p('lowerarm_'+sd)-p('hand_'+sd));z=p('index_01_'+sd)-p('pinky_01_'+sd);F=frame(up,z-up*(z@up))
    elif b.startswith('thigh'): F=frame(p('thigh_'+sd)-p('calf_'+sd),Z)
    elif b.startswith('shin'): F=frame(p('calf_'+sd)-p('foot_'+sd),Z)
    rs=R0[ix[s],:3,:3];rs=rs/np.linalg.norm(rs,axis=0);O[b]=rs.T@F
hip=p('pelvis')[1];ch=ix['spine_03'];cR=R0[ch,:3,:3];sh0={s:O['chest'].T@cR.T@(p('upperarm_'+s)-p('spine_03')) for s in'lr'}
head={};data=[];n0=0
for k,(f,a,b) in C.items():
    q=Glb(D+f+'.glb');assert q.name==g.name,(f);t,M=q.sample();i0=round(a*30);i1=min(len(t)-1,round(b*30));M=M[i0:i1+1];n=len(M)
    W=[]
    for i,bn in enumerate(B): r=M[:,ix[SRC[i]],:3,:3];r=r/np.linalg.norm(r,axis=1,keepdims=True);W.append(r@O[bn])
    row=np.zeros((n,69))
    for i in range(15):
        L=W[i] if PAR[i]<0 else np.swapaxes(W[PAR[i]],1,2)@W[i];Q=matq(L)
        for j in range(1,n):
            if Q[j]@Q[j-1]<0: Q[j]=-Q[j]
        row[:,i*4:i*4+4]=Q
    row[:,60:63]=(M[:,ix['pelvis'],:3,3]-p('pelvis'))/hip
    for j,s in enumerate('lr'):
        d=np.einsum('nji,nj->ni',W[1],M[:,ix['upperarm_'+s],:3,3]-M[:,ch,:3,3]);row[:,63+j*3:66+j*3]=(d-sh0[s])/hip
    # huella: velocidad de los pies en contacto -> zancada (m/ciclo para cadera 1)
    fl=M[:,ix['ball_l'],:3,3]/hip;st=np.ptp(fl[:,2])*2
    head[k]=[n0,n,round(float(st),3)];n0+=n;data.append(row)
A=np.concatenate(data);print('frames',n0,'max',np.abs(A[:,60:]).max());I=np.round(np.clip(A[:,:60],-1,1)*32767).astype('<i2');T=np.round(np.clip(A[:,60:],-3.9,3.9)*8192).astype('<i2')
h=json.dumps({'bones':B,'clips':head},separators=(',',':')).encode();h+=b' '*((4-len(h)%4)%4)
open('/home/claude/bajamar/site/data/anims.bin','wb').write(struct.pack('<I',len(h))+h+np.concatenate([I,T],1).tobytes());print({k:v for k,v in head.items()})
