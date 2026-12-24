import json,numpy as np
J=json.load(open('/home/claude/bajamar/site/data/sfx.json'));y=np.load('/tmp/sfx.npy');SR=44100
for k,v in J.items():
    o,d=v[0];x=y[int(o*SR):int((o+d)*SR)];S=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/SR);t=S.sum()+1e-9
    print(f"{k} {d:.1f}s <150:{S[f<150].sum()/t*100:.0f}% 200-3k:{S[(f>200)&(f<3000)].sum()/t*100:.0f}%",end=' | ')
