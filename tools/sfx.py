# Monta los sonidos por capas a partir de grabaciones CC0 -> site/data/sfx.bin (mp3) + sfx.json
import subprocess,glob,json,os,sys,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;F='/home/claude/dl/sf/free-sfx-library/sounds/';L=F+'lavender-cc0-sounds/';X='/home/claude/dl/sf/x/';SG=F+'stargate-sample-pack/sgossner/'
R=L+'80-CC0-RPG-SFX/';C1=L+'80-CC0-creature-SFX/';C2=L+'80-CC0-creature-sfx-2/';BF=L+'75-cc0-breaking-falling-hit-sfx/bfh1_';S1=L+'100-CC0-SFX/';S2=L+'100-cc0-sfx-2/sfx100v2_';WM=L+'100-CC0-wood-metal-SFX/';WA=L+'40-cc0-water-splash-slime-sfx/';KR='/home/claude/dl/sf/x/kr/kenney_rpgaudio/Audio/';KI=X+'ki/Audio/';OW=L+'Micro Pack - Organic Wooshes/';ME=L+'Micro Pack - CaptSubtle - Melon/';BD=SG+'VCSL/Membranophones/Bass Drum 1/BDrumNew_hit_';PE=SG+'VCSO-2-CE/Percussion/';SK=F+'sfx-kit/';MG=X+'150-combat-sound-effects/04_magic_spells/';EX=X+'150-combat-sound-effects/03_explosions_destruction/';FM=X+'fresh-meat/Fresh Meat Audio/fresh_meat_'
cache={};miss=set()
def raw(f):
    if f not in cache:
        g=glob.glob(glob.escape(f).replace('[*]','*')+('' if f.endswith(('.wav','.ogg','.mp3')) else '*'))
        if not g: miss.add(f);cache[f]=np.zeros(2000,np.float32);return cache[f]
        d=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sorted(g)[0],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
        a=np.abs(d);t=np.argmax(a>a.max()*.03) if len(d) else 0;cache[f]=d[max(0,t-60):]/(a.max()+1e-9)
    return cache[f]
def flt(x,lo=0,hi=0):
    if lo: x=sosfilt(butter(2,lo/(SR/2),'high',output='sos'),x)
    if hi: x=sosfilt(butter(2,min(.99,hi/(SR/2)),'low',output='sos'),x)
    return x
# f archivo, g ganancia, p tono (velocidad), lo/hi filtros, t retardo, s inicio, d duración, a ataque, r reverso
def ly(f,g=1,p=1,lo=0,hi=0,t=0,s=0,d=0,a=0,r=0):
    x=raw(f);x=x[int(s*SR):];
    if d: x=x[:int(d*SR*p)]
    if p!=1: n=int(len(x)/p);x=np.interp(np.arange(n)*p,np.arange(len(x)),x) if n>1 else x
    if r: x=x[::-1]
    x=flt(x,lo,hi) if len(x)>50 else np.zeros(100);n=len(x);fo=min(n,int(.06*SR));e=np.ones(n);e[n-fo:]=np.linspace(1,0,fo)**1.5
    if a: k=min(n,int(a*SR));e[:k]*=np.linspace(0,1,k)
    return np.concatenate([np.zeros(int(t*SR)),x*e*g])
def sub(f0,f1,d,g=1,t=0):
    n=int(d*SR);u=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-u*22);return np.concatenate([np.zeros(int(t*SR)),np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*(5/d))*np.minimum(1,u*400)*g])
rng=np.random.default_rng(4);
def ir(d,hi):
    n=int(d*SR);u=np.arange(n)/SR;return flt(rng.standard_normal(n)*np.exp(-u*6.5/d),180,hi)
IR={'s':ir(.5,3600),'l':ir(1.7,2600)}
def mix(*L,sat=1.6,peak=.9,room=0,big=0,dur=0):
    n=max(map(len,L));y=np.zeros(n)
    for x in L: y[:len(x)]+=x
    y=flt(y,45);lb=flt(y,0,170);m0=np.abs(y).max()+1e-9;ex=flt(np.tanh(lb/m0*5),230,1500);y=y-lb*.7+ex*m0*.42
    for w,k in((room,'s'),(big,'l')):
        if w: z=fftconvolve(y,IR[k]);z*=np.abs(y).max()/(np.abs(z).max()+1e-9);z[:len(y)]*=w;z[len(y):]*=w;z[:len(y)]+=y;y=z
    y=y/(np.abs(y).max()+1e-9);y=np.tanh(y*sat)/np.tanh(sat)
    if dur: y=y[:int(dur*SR)]
    a=np.abs(y);e=len(y)-np.argmax(a[::-1]>.004);y=y[:e];k=min(len(y),900);y[-k:]*=np.linspace(1,0,k);return (y*peak).astype(np.float32)
Z={}
def add(n,*v): Z.setdefault(n,[]).extend(v)
BDh=['v7_rr1_Sum','v7_rr2_Sum','v5_rr1_Sum','v5_rr2_Sum'];BDm=['v3_rr1_Sum','v3_rr2_Sum','v2_rr1_Sum']
# --- armas ---
for i,(a,b,p) in enumerate([('Swish 3','Swish 6',.62),('Swish 6','Classic Swish 3',.58),('Classic Swish 3','Swish 3',.66)]): add('swH',mix(ly(OW+a+'.wav',1,p,60,3800),ly(OW+b+'.wav',.6,p*.72,40,1400,.03),ly(R+'chain_0%d.ogg'%(i+1),.12,.9,900,0,.12),sat=1.3,peak=.62))
for i,a in enumerate(['Swish 2','Swish 5','Classic Swish 1','Classic Swish 2']): add('swL',mix(ly(OW+a+'.wav',1,.92,150,7000),ly(X+'battle-sound-effects/battle_sound_effects/swish_%d.wav'%(2+i%3),.45,1,400),sat=1.2,peak=.55))
for i in range(5): add('hitF',mix(ly(KI+'impactPunch_heavy_00%d.ogg'%i,1,.82),ly(BD+BDm[i%3],.75,1.25,0,240,d=.35),ly(ME+'Slap the Melon %d.wav'%(1+i%3),.5,.8,120,5200),ly(FM+'00%d.ogg'%(1+i),.34,1.15,300,6500,.012,s=.1*i,d=.3),sub(120,48,.2,.55),sat=2.2,room=.1,dur=.62))
for i in range(4): add('hitB',mix(ly(R+'blade_0%d.ogg'%(1+i%3),.55,.95,500),ly(KR+('knifeSlice.ogg' if i%2 else 'knifeSlice2.ogg'),.6,.9,300),ly(KI+'impactPunch_medium_00%d.ogg'%i,.85,.88),ly(FM+'00%d.ogg'%(5+i),.45,1.2,300,7000,.01,s=.15,d=.26),sub(130,60,.14,.4),sat=2,room=.08,dur=.5))
for i in range(4): add('hitM',mix(ly(PE+'Anvil_Hit1_v%d_Sum.wav'%(1+i%2),.4,.62+.07*i,200,6500,d=.7),ly(KI+'impactPlate_heavy_00%d.ogg'%i,.8,.8),ly(KI+'impactPunch_heavy_00%d.ogg'%(i+1),.7,.8),ly(X+'10-impactshield-blocks/impact.%d.ogg'%(i+1),.4,.85),sub(110,50,.2,.5),sat=2,room=.12,dur=.8))
for i in range(3): add('crit',mix(ly(BD+BDh[i],1,1.05,0,420,d=.8),ly(ME+'Hammer Strike.wav',.75,.72+.06*i,60,6000),ly(BF+'wood_breaking_0%d.ogg'%(1+i),.5,.72,200,6500,.01),ly(FM+'00%d.ogg'%(2+i),.45,.85,150,5000,.02,s=.3,d=.4),sub(95,34,.42,.8),sat=2.4,room=.14,peak=.95,dur=1))
for i in range(4): add('gore',mix(ly(ME+('Rip and Tear 1.wav' if i%2 else 'Rip and Tear 2.wav'),.8,.85,90,6000,s=.12*i,d=.5),ly(WA+'slime_0%d.ogg'%(1+i*2),.6,.72,80,4500,.02),ly(BF+'wood_breaking_0%d.ogg'%(1+i),.4,.62,200,5000,.015),ly(KI+'impactSoft_heavy_00%d.ogg'%i,.9,.7,.0),sub(90,40,.25,.6),sat=1.9,room=.1,dur=.9))
for i in range(3): add('fall',mix(ly(KI+'impactSoft_heavy_00%d.ogg'%(i+1),1,.62,0,1600),ly(KR+'cloth%d.ogg'%(i+1),.4,.8,200,5000),ly(KI+'footstep_snow_00%d.ogg'%i,.35,.6,150,4000,.04),sat=1.4,peak=.5))
for i in range(3): add('slam',mix(ly(BD+BDh[i],1,.86,0,380,d=1.3),ly(SK+'booms-and-bass/boom-hit-medium.wav',.55,1,0,500,d=1),ly(KI+'impactMining_00%d.ogg'%i,.75,.62,60),ly(BF+'rock_breaking_0%d.ogg'%(1+i),.6,.72,90,6000,.02),ly(MG+'Earth Spell Impact %d_s07.wav'%(1+i),.45,.85,50,5000),sub(75,28,.6,.9),sat=2.3,room=.2,big=.1,peak=.98,dur=1.7))
for i in range(4): add('crack',mix(ly(BF+'rock_falling_0%d.ogg'%(1+i),.8,.78,70,6000),ly(KI+'impactMining_00%d.ogg'%i,.5,.75,80),ly(BD+BDm[i%3],.6,.95,0,260,d=.4),sat=1.6,peak=.55,dur=.6))
for i in range(3): add('boom',mix(ly(EX+'explosion_crunch_00%d'%(i+1),.8,.8,0,6500),ly(BD+BDh[i],.8,.8,0,350,d=1.2),ly(MG+'Fire Spell Impact %d_s06.wav'%(1+i),.55,.85),ly(R+'spell_fire_0%d.ogg'%(1+i),.4,.7,0,5000,.05),sub(80,28,.55,.8),sat=2.2,big=.14,peak=.95,dur=1.8))
for i in range(3): add('throw',mix(ly(OW+['Swish 5','Swish 2','Swish 1'][i]+'.wav',1,.85,120,6000),ly(R+'chain_0%d.ogg'%(1+i),.25,1.05,700,0,.03),ly(KR+'cloth%d.ogg'%(i+1),.3,1,200),sat=1.3,peak=.5))
for i in range(4): add('stick',mix(ly(KR+'chop.ogg',.8,.75+.05*i),ly(KI+'impactWood_heavy_00%d.ogg'%i,.5,.8),ly(KI+'impactPunch_medium_00%d.ogg'%i,.75,.9),ly(FM+'00%d.ogg'%(3+i),.35,1.3,300,0,.01,s=.2,d=.22),sub(140,60,.12,.35),sat=1.9,room=.07,dur=.45))
for i in range(2): add('spike',mix(ly(OW+'Swish 4.wav',.8,1.1,300),ly(R+'item_wood_0%d.ogg'%(2+i),.4,1.3,400),sat=1.2,peak=.4))
# --- elementos ---
for i in range(3): add('fire',mix(ly(R+'spell_fire_0%d.ogg'%(5+i),.9,.85),ly(OW+'Swish 3.wav',.5,.6,60,2500),ly(MG+'Fire Spell Impact %d_s06.wav'%(3+i),.35,1),sat=1.5,peak=.6,dur=.9))
for i in range(4): add('hitf',mix(ly(MG+'Fire Spell Impact %d_s06.wav'%(1+i),.9,.95),ly(KI+'impactPunch_medium_00%d.ogg'%i,.7,.8),sub(110,45,.18,.4),sat=1.9,room=.08,dur=.6))
for i in range(4): add('hitc',mix(ly(MG+'Ice Spell Impact %d_s06.wav'%(1+i),.8,.9),ly(KI+'impactGlass_heavy_00%d.ogg'%i,.3,.7,300),ly(KI+'impactPunch_medium_00%d.ogg'%i,.65,.8),sat=1.8,room=.12,dur=.6))
for i in range(4): add('hitl',mix(ly(MG+'Lightning Spell Impact %d_s06.wav'%(1+i),.9,.9),ly(KI+'impactPunch_medium_00%d.ogg'%i,.6,.85),sub(120,50,.15,.4),sat=1.9,room=.1,dur=.6))
for i in range(3): add('nova',mix(ly(MG+'Ice Spell Impact %d_s06.wav'%(3+i),1,.62),ly(X+'ice-spells/coldsnap.wav',.7,.85,0,8000,d=1.1),ly(EX+'BreakGlass_0%d_s01.wav'%(1+i),.35,.6,200),ly(BD+BDm[i],.7,.7,0,260),sat=1.8,big=.16,peak=.85,dur=1.6))
for i in range(3): add('zap',mix(ly(S2+'thunder_01.ogg',.7,1.7,80,7000,s=.05+.5*i,d=.6),ly(MG+'Lightning Spell Impact %d_s06.wav'%(1+i),1,.8),ly(BD+BDm[i],.45,1.1,0,260,d=.4),sat=2,room=.12,peak=.75,dur=.85))
add('bolt',mix(ly(S2+'thunder_01.ogg',1,1.05,40,8000,d=2.2),ly(MG+'Lightning Spell Impact 5_s06.wav',.6,.7),ly(BD+BDh[0],.7,.8,0,300,d=1),sat=2,big=.12,dur=2.2))
add('ink',mix(ly(WA+'slime_09.ogg',.8,.5),ly(WA+'loop_bubbles_1.ogg',.4,.6,0,2500,d=1),ly(MG+'Water Spell Impact 2_s06.wav',.7,.6),sat=1.5,big=.15,peak=.7,dur=1.4))
add('summon',mix(ly(MG+'Water Spell Impact 4_s06.wav',.9,.75),ly(PE+'BellTree_Stroke1_v1_Sum.wav',.18,.7,600,d=1.4),ly(C2+'breath_02.ogg',.4,.6),big=.25,peak=.6,dur=1.7))
add('orb',mix(ly(MG+'Lightning Spell Impact 3_s06.wav',.8,.55),ly(MG+'Wind Spell Impact 2_s07.wav',.8,.7),ly(BD+BDm[1],.5,.8,0,240),big=.15,peak=.65,dur=1.3))
add('flick',mix(ly(OW+'Swish 4.wav',.9,.8),ly(MG+'Wind Spell Impact 4_s07.wav',.5,1.4,200),ly(R+'blade_02.ogg',.35,1.1,800),sat=1.4,peak=.5,dur=.35),mix(ly(OW+'Swish 5.wav',.9,.95),ly(MG+'Wind Spell Impact 1_s07.wav',.5,1.5,200),ly(R+'blade_01.ogg',.35,1.2,800),sat=1.4,peak=.5,dur=.35))
add('freeze',mix(ly(MG+'Ice Spell Impact 5_s06.wav',.9,1.1),ly(KI+'impactGlass_medium_002.ogg',.5,.8),room=.15,peak=.5,dur=.8))
# --- héroe ---
for i in range(5): add('step',mix(ly(KI+'footstep_snow_00%d.ogg'%i,.9,.85,90,5000),ly(KI+'footstep_grass_00%d.ogg'%i,.3,.8,150,4000,d=.2),sat=1.1,peak=.2,dur=.24))
for i in range(4): add('stepM',mix(ly(KI+'footstep_snow_00%d.ogg'%i,.9,.7,60,4000),ly(WM+'metal_sheet_0%d.ogg'%(1+i),.16,.7,300,5000,.02),ly(KR+'beltHandle2.ogg',.2,.9,300,0,.01),sat=1.1,peak=.26,dur=.3))
add('roll',mix(ly(KR+'cloth1.ogg',.9,.85),ly(OW+'Gentle Swish.wav',.7,.8,80,4000),ly(KI+'footstep_snow_002.ogg',.6,.6,60,3500,.24),ly(KR+'beltHandle2.ogg',.4,.9,200,0,.1),peak=.5),mix(ly(KR+'cloth3.ogg',.9,.8),ly(OW+'Swish 6.wav',.6,.7,80,4000),ly(KI+'footstep_snow_001.ogg',.6,.6,60,3500,.22),ly(KR+'clothBelt2.ogg',.4,.9,200),peak=.5))
for i in range(4): add('hurt',mix(ly(KI+'impactPunch_heavy_00%d.ogg'%i,1,.72),ly(KI+'impactPlate_medium_00%d.ogg'%i,.35,.75,200,5000),sub(100,40,.22,.7),sat=2,room=.08,dur=.5))
add('dead',mix(ly(BD+BDh[1],1,.6,0,300,d=2),ly(S1+'gong_01.ogg',.5,.42,0,1800),ly(KI+'impactSoft_heavy_002.ogg',.7,.5,0,1500,.35),sat=1.7,big=.35,peak=.85,dur=3.4))
add('potion',mix(ly(WA+'bubble_01.ogg',.8,.8),ly(WA+'bubble_03.ogg',.6,.7,0,0,.16),ly(KI+'impactGlass_light_001.ogg',.3,.8),ly(MG+'Healing Spell Impact 3_s08.wav',.35,.75,0,5000,.1),room=.12,peak=.55,dur=1.1))
add('cry',mix(ly(C2+'roar_05.ogg',.9,.72,0,4500),ly(C2+'human_04.ogg',.7,.7),ly(BD+BDh[2],.8,.8,0,300,.05,d=1),sat=2,big=.22,peak=.85,dur=1.9))
add('foam',mix(ly(WA+'splash_10.ogg',.6,1.2,300),ly(WA+'bubble_02.ogg',.5,1.1),peak=.28,dur=.3))
add('nob',mix(ly(C1+'breath.ogg',.8,.8,150),peak=.35))
# --- criaturas ---
def cr(f,p,ex=(),g=1,**k): return mix(ly(f,g,p,60,5200),*ex,sat=1.7,room=.12,**k)
for i,(f,p) in enumerate([(C1+'monster_01.ogg',.74),(C1+'monster_04.ogg',.8),(C2+'monster_17.ogg',.72),(C2+'monster_19.ogg',.8)]): add('ahIdle',cr(f,p,(ly(WA+'loop_bubbles_1.ogg',.12,.7,0,2000,s=.3*i,d=.6),),peak=.5))
for f,p in [(C2+'attack_02.ogg',.72),(C2+'attack_04.ogg',.8),(C2+'monster_18.ogg',.85),(C1+'roar_02.ogg',.8)]: add('ahAtk',cr(f,p,peak=.6,dur=1))
for f,p in [(C1+'hurt_01.ogg',.68),(C1+'hurt_03.ogg',.7),(C2+'grunt_06.ogg',.7),(C1+'grunt_05.ogg',.72)]: add('ahHurt',cr(f,p,peak=.5,dur=.6))
for f,p in [(C2+'die_02.ogg',.7),(C2+'die_04.ogg',.7),(R+'creature_die_01.ogg',.75),(C2+'die_03.ogg',.62)]: add('ahDie',cr(f,p,peak=.62))
for f,p in [(C1+'bug_01.ogg',.55),(C2+'bug_07.ogg',.55),(C2+'bug_06.ogg',.5)]: add('crAtk',cr(f,p,(ly(KI+'impactWood_heavy_001.ogg',.5,.7),ly(WM+'wood_cracking_03.ogg',.4,.8)),peak=.55,dur=.8))
for i in range(3): add('crDie',mix(ly(BF+'wood_breaking_0%d.ogg'%(2+i%2),.9,.62),ly(WA+'slime_0%d.ogg'%(3+i),.7,.65),ly(C2+'bug_0%d.ogg'%(5+i),.6,.5),ly(KI+'impactPlank_medium_00%d.ogg'%i,.5,.6),sat=1.8,room=.1,peak=.7,dur=.9))
add('meAtk',mix(ly(MG+'Water Spell Impact 3_s06.wav',.7,1.1),ly(C1+'alien_02.ogg',.3,.6,0,3000),big=.15,peak=.5,dur=1),mix(ly(MG+'Water Spell Impact 5_s06.wav',.7,1),ly(C2+'alien_09.ogg',.3,.6,0,3000),big=.15,peak=.5,dur=1))
add('moAtk',cr(C2+'monster_12.ogg',.9,(ly(OW+'Swish 5.wav',.6,.9),),peak=.55),cr(C2+'monster_10.ogg',.8,(ly(OW+'Swish 2.wav',.6,.9),),peak=.55))
for i,f in enumerate(['roar_04','roar_06']): add('goAtk',mix(ly(C2+f+'.ogg',.9,.5,0,2600),ly(BF+'rock_falling_0%d.ogg'%(3+i*2),.6,.6),sat=1.8,room=.15,peak=.75,dur=1.6))
for i in range(2): add('goDie',mix(ly(BF+'rock_breaking_0%d.ogg'%(1+i),1,.6),ly(BF+'rock_falling_0%d.ogg'%(1+i*2),.8,.6,0,0,.15),ly(C2+'roar_05.ogg',.6,.45,0,2000),ly(BD+BDh[i],.8,.7,0,260,d=1),sat=2,room=.15,dur=2))
add('raAtk',mix(ly(C1+'burble_01.ogg',.8,.55),ly(C2+'human_07.ogg',.5,.55),big=.3,peak=.6,dur=2),mix(ly(C1+'burble_02.ogg',.8,.6),ly(C2+'human_03.ogg',.5,.5),big=.3,peak=.6,dur=2))
add('fuse',mix(ly(R+'spell_fire_07.ogg',.8,1.3,300),ly(C2+'bug_10.ogg',.5,.8),peak=.5))
add('boss',mix(ly(C2+'roar_05.ogg',.9,.42,0,3200),ly(C1+'roar_02.ogg',.7,.5,0,3500,.08),ly(BD+BDh[0],1,.6,0,300,d=2.5),ly(S1+'gong_02.ogg',.5,.4,0,2500),sat=2.2,big=.4,peak=.95,dur=4))
add('bossH',mix(ly(C2+'roar_06.ogg',.9,.5,0,3200),ly(BD+BDm[0],.6,.8,0,300),sat=2,big=.25,peak=.75,dur=2),mix(ly(C2+'roar_04.ogg',.9,.52,0,3200),ly(BD+BDm[1],.6,.8,0,300),sat=2,big=.25,peak=.75,dur=2))
add('stag',mix(ly(PE+'Anvil_Hit1_v2_Sum.wav',.5,.5,100,4500),ly(BD+BDh[2],1,.9,0,360,d=1),ly(BF+'wood_breaking_01.ogg',.6,.6),ly(C2+'grunt_09.ogg',.5,.55),sub(85,30,.5,.8),sat=2.3,big=.2,peak=.95,dur=1.7))
add('rise',mix(ly(BF+'falling_04.ogg',.7,.7,60,3500),ly(KI+'footstep_snow_003.ogg',.8,.45,50,3000),ly(C1+'monster_07.ogg',.6,.7,0,3500,.25),room=.12,peak=.6,dur=1.6))
# --- mundo y botín ---
add('gold',mix(ly(R+'item_coins_01.ogg',.9,.92),room=.1,peak=.3),mix(ly(R+'item_coins_03.ogg',.9,.95),room=.1,peak=.3))
add('dropL',mix(ly(KR+'dropLeather.ogg',.9,.85),ly(KR+'beltHandle1.ogg',.5,.9),peak=.4));add('dropM',mix(ly(KI+'impactPlate_light_001.ogg',.8,.8),ly(KR+'metalPot3.ogg',.35,.9),room=.12,peak=.42,dur=.8))
add('item',mix(ly(KR+'handleSmallLeather.ogg',.9,.9),ly(KR+'metalLatch.ogg',.4,.9),peak=.4));add('magic',mix(ly(R+'item_gem_04.ogg',.6,.8),ly(KR+'clothBelt.ogg',.5,1),room=.2,peak=.4))
add('rare',mix(ly(S1+'bell_01.ogg',.55,.72,0,5000),ly(KR+'metalPot2.ogg',.35,.7),ly(BD+BDm[2],.5,1,0,260),big=.3,peak=.6,dur=2.2))
add('uniq',mix(ly(S1+'gong_01.ogg',.8,.6),ly(S1+'bell_03.ogg',.6,.5,0,4000,.05),ly(PE+'BellTree_Stroke2_v1_Sum.wav',.3,.75,500,0,.15,d=3),ly(BD+BDh[0],1,.7,0,320,d=2),sat=1.5,big=.45,peak=.95,dur=4.5))
add('level',mix(ly(S1+'gong_02.ogg',.6,.75),ly(PE+'BellTree_Stroke1_v1_Sum.wav',.3,.9,500,0,.05,d=2.5),ly(MG+'Healing Spell Impact 6_s08.wav',.5,.7),ly(BD+BDh[3],.9,.8,0,320,d=1.5),big=.35,peak=.8,dur=3))
add('ui',mix(ly(KI+'impactWood_light_001.ogg',.7,.8),ly(KR+'bookPlace1.ogg',.5,.9),peak=.22,dur=.2),mix(ly(KI+'impactWood_light_002.ogg',.7,.8),ly(KR+'bookPlace3.ogg',.5,.9),peak=.22,dur=.2))
add('equip',mix(ly(KR+'beltHandle2.ogg',.9,.9),ly(KI+'impactPlate_medium_002.ogg',.4,.85,0,5000,.08),ly(KR+'cloth2.ogg',.5),peak=.5));add('craft',mix(ly(PE+'Anvil_Hit1_v1_Sum.wav',.8,.8,100,7000),ly(KI+'impactGlass_light_003.ogg',.3,.8,0,0,.06),room=.2,peak=.6,dur=1.6))
add('chest',mix(ly(KR+'creak2.ogg',.7,.8),ly(KR+'metalLatch.ogg',.8,.7),ly(R+'item_coins_04.ogg',.5,.9,0,0,.35),ly(BD+BDm[1],.5,.9,0,250),room=.15,peak=.65))
add('shrine',mix(ly(S1+'bell_03.ogg',.6,.45,0,3500),ly(MG+'Healing Spell Impact 9_s08.wav',.6,.6),big=.4,peak=.65,dur=3))
add('warn',mix(ly(BD+BDm[2],.8,1.1,0,400,d=.3),peak=.3,dur=.35));add('chain',mix(ly(R+'chain_03.ogg',.8,.75),peak=.35))
if miss: print('FALTAN',len(miss),*sorted(miss)[:12],sep='\n ')
out=[np.zeros(2000,np.float32)];o=2000;J={}
for k,v in Z.items():
    J[k]=[]
    for x in v: J[k].append([round(o/SR,4),round(len(x)/SR,4)]);out+= [x,np.zeros(2600,np.float32)];o+=len(x)+2600
y=np.concatenate(out);print('sonidos',len(Z),'tomas',sum(map(len,Z.values())),'seg',round(o/SR,1))
D='/home/claude/bajamar/site/data/';subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','96k',D+'sfx.mp3'],input=y.tobytes());json.dump(J,open(D+'sfx.json','w'),separators=(',',':'));np.save('/tmp/sfx.npy',y);print(os.path.getsize(D+'sfx.mp3')//1024,'KB')
