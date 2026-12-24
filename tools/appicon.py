# Icono de la aplicación: el sello del Diezmo sobre cuero -> site/icon-{192,512}.png
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
from uiart import *
N=1024;y,x=grid(N,N);R=np.hypot(x-N/2,y-N/2)/(N/2)
n=fbm(N,N,1.7,6,200,s=31);n2=fbm(N,N,2.2,2,24,s=32);bg=light(n*5+n2*8,np.array([.075,.040,.026])*(1+.45*n2)[...,None],np.zeros((N,N)),np.full((N,N),.5),amb=.4)*(1.1-.75*sm(.35,1.2,R))[...,None]
c,al,d=seal(N,372,5);sh=nd.gaussian_filter(np.roll((d>0).astype(float),(26,12),(0,1)),26)*.9
im=bg*(1-sh[...,None]);im=im*(1-al[...,None])+c*al[...,None]
if im.max()<=1.5: im=np.clip(im,0,1)*255
im=np.clip(im,0,255).astype(np.uint8)[...,::-1]
for s in(192,512): cv2.imwrite(f'/home/claude/bajamar/site/icon-{s}.png',cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA))
