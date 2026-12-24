import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
from glb import *;import cv2
D='/home/claude/dl/an/h/'
CH=[('pelvis','spine_01','spine_02','spine_03','neck_01','head','head_leaf')]+[(f'spine_03',f'clavicle_{s}',f'upperarm_{s}',f'lowerarm_{s}',f'hand_{s}',f'middle_03_{s}') for s in'lr']+[('pelvis',f'thigh_{s}',f'calf_{s}',f'foot_{s}',f'ball_{s}') for s in'lr']
def sheet(clips,out,n=10,W=150,H=170):
    rows=[]
    for c in clips:
        g=Glb(D+c+'.glb');t,M=g.sample();ix={k:i for i,k in enumerate(g.name)};P=M[:,:,:3,3];sc=1.7/(g.rest()[0,ix['head_leaf'],1,3]);P=P*sc
        for view in(0,1):
            row=np.full((H,W*n,3),24,np.uint8)
            for k in range(n):
                f=round(k*(len(t)-1)/(n-1));p=P[f]
                def pr(q):
                    if view==0: x,y=q[0],q[1]*.93-q[2]*.35   # frente algo elevado
                    else: x,y=q[0],-q[2]+.9
                    return (int(W*(k+.5)+x*58),int(H-22-y*72))
                for ch in CH:
                    s=ch[-1][-1]
                    col=(230,230,230) if 'spine_01' in ch else (90,170,255) if ch[-1].endswith('_r') else (255,190,90)
                    for a,b in zip(ch,ch[1:]): cv2.line(row,pr(p[ix[a]]),pr(p[ix[b]]),col,2,cv2.LINE_AA)
                h=(p[ix['index_02_r']]+p[ix['pinky_02_r']])/2;ax=p[ix['index_01_r']]-p[ix['pinky_01_r']];ax/=np.linalg.norm(ax);cv2.line(row,pr(h-ax*.15),pr(h+ax*.95),(80,80,255),2,cv2.LINE_AA)
                cv2.putText(row,f'{t[f]:.2f}',(W*k+4,12),0,.38,(150,150,150),1,cv2.LINE_AA)
            if view==0: cv2.putText(row,c,(4,H-4),0,.45,(120,255,200),1,cv2.LINE_AA)
            rows.append(row)
    cv2.imwrite(out,np.vstack(rows))
if __name__=='__main__': sheet(sys.argv[2:],sys.argv[1])
