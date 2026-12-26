# Capa 34 del atlas: brocado gótico de granadas en malla de ojivas, bordado a hilo de oro. Hilo: rugosidad baja (el shader lo dora). python3 tools/bordado.py -> site/data/m34.webp y /tmp/bordado.jpg
import numpy as np,cv2,cairocffi as C
from scipy import ndimage as nd
N=512;S=2;W=N*S;su=C.ImageSurface(C.FORMAT_A8,W,W);c=C.Context(su);c.scale(W,W);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
def bez(P,w,cl=0):
    c.move_to(*P[0])
    for i in range(1,len(P),3): c.curve_to(*P[i],*P[i+1],*P[i+2])
    if cl: c.fill()
    else: c.set_line_width(w);c.stroke()
def sim(P,w=0,cl=0): bez(P,w,cl);bez([(-x,y) for x,y in P],w,cl)
def motivo():
    # malla de ojivas doble
    for d,w in((0,.0135),(.026,.0055)): sim([(0+0*d,-.5+d*1.7),(.02,-.36+d),(.25-d,-.27),(.25-d,0),(.25-d,.27),(.02,.36-d),(0,.5-d*1.7)],w)
    # granada: cuerpo, gajos, corona y tallo
    sim([(0,-.23),(.055,-.17),(.125,-.10),(.118,.005),(.112,.09),(.05,.125),(0,.135)],.0105);sim([(0,-.165),(.035,-.12),(.078,-.07),(.074,.0),(.07,.06),(.03,.085),(0,.09)],.006)
    for y in(-.09,-.045,0,.045):
        for k in(-1,0,1): c.save();c.translate(k*.034*(1-abs(y)*2.2),y+.012*(k!=0));c.scale(.0105,.0155);c.arc(0,0,1,0,6.3);c.restore();c.fill()
    for a,l in((0,.075),(.5,.065),(-.5,.065),(1.0,.05),(-1.0,.05)): c.save();c.translate(0,-.215);c.rotate(a);bez([(0,0),(.022,-.02),(.018,-l*.7),(0,-l),(-.018,-l*.7),(-.022,-.02),(0,0)],0,1);c.restore()
    bez([(0,.135),(.004,.20),(-.004,.27),(0,.36)],.010)
    # hojas de cardo que abrazan el tallo
    for t,(y,l,a) in enumerate(((.20,.135,.95),(.285,.10,.75),(.10,.10,1.9))):
        for s in(1,-1):
            c.save();c.translate(0 if t<2 else s*.108,y);c.scale(s,1);c.rotate(-(1.57-a))
            for i in range(4): u=.25+.22*i;c.save();c.translate(l*u,0);[(c.save(),c.scale(1,q),bez([(0,0),(.006,-.022),(.022,-.032),(.036,-.030),(.028,-.014),(.016,-.003),(0,0)],0,1),c.restore()) for q in(1,-1)];c.restore()
            bez([(0,0),(l*.4,-.004),(l*.7,.004),(l*1.15,0)],.008);c.restore()
for ox,oy in((.25,.5),(.75,0),(.75,1)):
    for dx in(-1,0,1): c.save();c.translate(ox+dx,oy);motivo();c.restore()
M=np.frombuffer(su.get_data(),np.uint8).reshape(W,su.get_stride())[:,:W].astype(np.float32)/255;M=cv2.resize(M,(N,N),interpolation=cv2.INTER_AREA)
y,x=np.mgrid[0:N,0:N]/N;T=2*np.pi;g=lambda a,s:nd.gaussian_filter(a,s,mode='wrap')
hil=.5+.5*np.sin((x*2+y)*T*42);tej=.5+.25*np.sin(x*T*64)+.25*np.sin(y*T*64);rs=np.random.RandomState(4);n=g(rs.randn(N,N),1.2);n/=n.std();roto=np.clip(g(rs.randn(N,N),9)*30+.9,0,1);M2=M*(.55+.45*roto)
h=g(M,1.3)*7+M*hil*1.1+(1-M)*tej*1.3;a=np.clip(M2*(.72+.22*hil)+(1-M2)*(.60+.10*tej)-.16*np.clip(g(M,3)-M,0,1)+.03*n,0,1);r=np.clip(.88-.62*M2+.02*n,0,1)
dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5;k=.55;q=np.sqrt(1+(dx*k)**2+(dy*k)**2);nx=-dx*k/q;ny=-dy*k/q
im=np.uint8(np.clip(np.vstack([np.hstack([nx*.5+.5,ny*.5+.5]),np.hstack([a,r])])*255,0,255));cv2.imwrite('site/data/m34.webp',im,[cv2.IMWRITE_WEBP_QUALITY,86]);cv2.imwrite('/tmp/bordado.jpg',np.uint8(np.tile(np.clip((nx*-.5+ny*-.5+.7/q)*a,0,1)*255,(2,2))))
