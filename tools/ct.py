import cv2,numpy as np,sys
I=[cv2.imread(f'/home/claude/bajamar/tools/out/b_{b}.png') for b in sys.argv[1].split(',')]
if len(I)%2: I.append(I[0]*0)
cv2.imwrite('/tmp/c.png',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
