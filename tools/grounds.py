# Suelos: arena, césped, roca, basalto, losas, guijarros y polvo lunar (mismas capas que mats.py, a partir de la 14)
import re,os
src=open('/home/claude/bajamar/tools/mats.py').read();exec(src[:src.index('# 0 metal')])
# 14 arena
w=x+.05*fbm(3,1,6,s=101)+.012*fbm(2,4,20,s=102);y2=y+.06*fbm(3,1,5,s=103);ph=(y2*11+.25*np.sin(w*T))*1.;t=ph%1;rp=np.where(t<.68,t/.68,(1-t)/.32);amp=sm(-.5,.6,fbm(2.6,1,5,s=104));gr=fbm(.4,30,256,s=105);add(g(rp,2.2)*9*(.25+.75*amp)+gr*.8+fbm(2.6,1,20,s=106)*6,1,.82+.1*rp*amp+.09*gr+.06*fbm(2.4,2,30,s=107),.88+.08*gr)
# 15 césped
def blades(n,seed,ln,wd,lo,hi):
    r=np.random.RandomState(seed);H=np.zeros((N*3,N*3),np.float32)
    for i in range(n):
        z=i/n;a=r.normal(-1.2,.9);l=r.uniform(*ln);px,py=r.rand(2)*N+N;mx=px+np.cos(a)*l*.5+r.normal()*2;my=py+np.sin(a)*l*.5;ex=px+np.cos(a+r.normal()*.5)*l;ey=py+np.sin(a)*l;v=float(lo+(hi-lo)*z*r.uniform(.7,1))
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                pts=np.array([[px+ox,py+oy],[mx+ox,my+oy],[ex+ox,ey+oy]]);
                if pts.max()<N-40 or pts.min()>2*N+40: continue
                cv2.polylines(H,[np.int32(pts*8)],False,v,wd,cv2.LINE_AA,3)
    return H[N:2*N,N:2*N]
b=blades(9000,111,(9,24),2,.12,1.);add(g(b,.6)*7+fbm(2.6,1,16,s=112)*6,1,.3+.62*b+.1*fbm(2.2,2,40,s=113),.85)
# 16 roca en lajas
d1,d2,i=cells(34,s=121);wx=fbm(2.4,2,30,s=122);cr=sm(.004,.03,d2-d1+wx*.012);r=np.random.RandomState(5).rand(99)[i];n=fbm(2.1,2,200,s=123);st=np.floor((n*.5+r)*5)/5;pit=sm(.8,1.2,fbm(1,16,200,s=124));add(g(cr,1.5)*9+st*5+n*5-pit*2,1,.42+.3*cr+.16*n+.14*(r-.5)-.2*pit,.8+.1*n)
# 17 escoria volcánica: cascotes angulosos medio enterrados en ceniza, sin dibujo regular
wx2=.02*fbm(2.2,2,24,s=131);d1,d2,i=cells(70,s=132);d3,d4,i2=cells(420,s=133);r=np.random.RandomState(9).rand(999);n=fbm(1.9,3,240,s=134);as_=sm(-.25,.55,fbm(2.5,1,14,s=135)+.25*n)
big=sm(.002,.022,d2-d1+.006*n)*(.35+.65*r[i]);fac=np.floor((n*.6+r[i])*4)/4;sml=sm(.001,.009,d4-d3)*(.4+.6*r[i2%999]);h=big*(1-as_)*9+fac*(1-as_)*4+sml*(2.2-1.0*as_)+n*2.6;por=sm(.9,1.5,fbm(.9,20,256,s=136));add(g(h,.7)-por*1.2,1,(.20+.20*big+.14*(fac-.4)+.10*sml)*(1-as_)+(.30+.10*sml+.07*n)*as_-.10*por,.88+.08*n)
# 18 losas pequeñas, gastadas y desiguales; alguna falta y deja ver la tierra
H=np.zeros((N,N));ID=np.zeros((N,N));TX=np.zeros((N,N));TY=np.zeros((N,N));rr=np.random.RandomState(14);n=fbm(2,2,200,s=142);wx3=.0055*fbm(2.2,2,26,s=141);wy3=.0055*fbm(2.2,2,26,s=144);X0=(x+wx3)%1;Y0=(y+wy3)%1;K=10;ys=np.cumsum([0]+list(rr.uniform(.8,1.2,K)));ys=ys/ys[-1]
for a,b in zip(ys,ys[1:]):
    w=rr.uniform(.7,1.5,7);xs=np.concatenate([[0],np.cumsum(w)/w.sum()]);sh=rr.rand();X=(X0+sh)%1
    for u0,u1 in zip(xs,xs[1:]):
        cx,cy=(u0+u1)/2,(a+b)/2;m=(X>=u0)&(X<u1)&(Y0>=a)&(Y0<b);dx=np.minimum(X-u0,u1-X);dy=np.minimum(Y0-a,b-Y0);R=.012;q=np.where((dx<R)&(dy<R),R-np.hypot(R-dx,R-dy),np.minimum(dx,dy));H=np.where(m,sm(.0022,.0085,q+.0022*n),H);v=rr.rand();ID=np.where(m,v,ID);TX=np.where(m,(X-cx)*rr.normal(),TX);TY=np.where(m,(Y0-cy)*rr.normal(),TY)
falta=(ID>.972);H=np.where(falta,H*0,H);crk=1-sm(0,.035,np.abs(fbm(2.4,1,60,s=143)));crk*=sm(.62,.74,ID)*H;chip=sm(.75,1.2,fbm(1.6,6,90,s=145))*H;d3,d4,i2=cells(500,s=146);gv=sm(.001,.008,d4-d3)
add(g(H,.8)*6.5+ID*1.6*H+(TX+TY)*26*H+n*1.3-crk*2.6-chip*2+(1-H)*gv*1.5,1,(.33+.05*n+.10*gv)*(1-H)+H*(.60+.20*(ID-.5)+.08*n-.22*crk-.12*chip),.62+.2*(1-H)+.10*n)
# 19 guijarros
d1,d2,i=cells(330,s=151);h=np.sqrt(np.clip(1-(d1*27)**2,0,1))*sm(0,.012,d2-d1);r=np.random.RandomState(6).rand(999)[i];add(g(h,.9)*8+fbm(1.6,5,200,s=152),1,.22+.5*h*(.7+.6*r)+.08*fbm(1.5,8,200,s=153),.7-.2*h)
# 20 polvo lunar con cráteres
rr=np.random.RandomState(21);H=fbm(2.3,1,120,s=161)*7;A=np.zeros((N,N))
for _ in range(34):
    a,c=rr.rand(2);R=rr.uniform(.012,.075)**1.0*(1 if rr.rand()<.3 else .5);dx=abs(x-a);dx=np.minimum(dx,1-dx);dy=abs(y-c);dy=np.minimum(dy,1-dy);d=np.hypot(dx,dy)/R;bowl=np.where(d<1,(d*d-1),0)+np.exp(-((d-1.05)/.22)**2)*.55;H+=bowl*R*190;A+=np.exp(-((d-1.05)/.25)**2)*.12-np.where(d<.9,.1,0)
gr=fbm(.5,30,256,s=162);add(H+gr*.7,1,.62+.09*fbm(2.2,2,60,s=163)+A+.07*gr,.85)
# 21 tierra removida con hojarasca y charcos secos
r=np.random.RandomState(31);LF=np.zeros((N*3,N*3),np.float32);LA=LF.copy()
for i in range(1500):
    a=r.uniform(0,6.28);l=r.uniform(7,17);w=l*r.uniform(.3,.46);px,py=r.rand(2)*N+N;t=np.linspace(0,np.pi*2,14);u=np.cos(t)*l*.5;v2=np.sin(t)*w*.5*(1-.35*np.cos(t));P=np.stack([px+u*np.cos(a)-v2*np.sin(a),py+u*np.sin(a)+v2*np.cos(a)],1);tone=float(r.uniform(.28,.95))
    for ox in(-N,0,N):
        for oy in(-N,0,N):
            Q=P+[ox,oy]
            if Q.max()<N-20 or Q.min()>2*N+20: continue
            cv2.fillPoly(LF,[np.int32(Q*8)],.55+.45*i/1500,cv2.LINE_AA,3);cv2.fillPoly(LA,[np.int32(Q*8)],tone,cv2.LINE_AA,3)
LF=LF[N:2*N,N:2*N];LA=LA[N:2*N,N:2*N];cl=np.clip(fbm(2.5,1,20,s=171)+.1,-.2,1);k=(LF>0)*sm(-.35,.35,fbm(2.4,1,8,s=172));n=fbm(1.7,8,220,s=173);d1,d2,i=cells(260,s=174);pb=np.sqrt(np.clip(1-(d1*34)**2,0,1))*(np.random.RandomState(8).rand(999)[i]>.72);add(g(n*4+pb*5+cl*5,.7)+g(LF*k,.6)*5,1,(.33+.11*n+.10*cl+.12*pb)*(1-k)+(.20+.52*LA)*k,.86-.1*k)
# 22 surcos de labranza con rastrojo
ph=(y*9+.10*np.sin(x*T*2)+.05*np.sin(x*T*5+1));rg=.5+.5*np.cos(ph*T);n=fbm(1.8,6,220,s=181);c2=fbm(2.2,3,60,s=182);ST=np.zeros((N,N),np.float32);r=np.random.RandomState(33)
for i in range(2600):
    px=r.uniform(0,N);py=(np.round(r.uniform(0,9))/9*N+r.normal()*11)%N;l=r.uniform(7,22);a=r.normal(0,.7);cv2.line(ST,(int(px),int(py)),(int(px+np.cos(a)*l),int(py+np.sin(a)*l)),float(r.uniform(.4,1)),2,cv2.LINE_AA)
add(g(rg,1.2)*13+n*4+c2*3+g(ST,.6)*3,1,(.27+.20*rg+.12*n+.06*c2)*(1-sm(.1,.4,ST))+(.35+.5*ST)*sm(.1,.4,ST),.9)
tot=0;pv=[]
for i,(h,a,r) in enumerate(L):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5;k=.55;q=np.sqrt(1+(dx*k)**2+(dy*k)**2);nx=-dx*k/q;ny=-dy*k/q;im=np.vstack([np.hstack([nx*.5+.5,ny*.5+.5]),np.hstack([a,r])]);im=np.uint8(np.clip(im*255,0,255));f=f'/home/claude/bajamar/site/data/m{14+i}.webp';cv2.imwrite(f,im,[cv2.IMWRITE_WEBP_QUALITY,78]);tot+=os.path.getsize(f);lit=np.clip((nx*-.5+ny*-.5+.7/q)*a,0,1);pv.append(np.uint8(lit*255))
print(tot);cv2.imwrite('/tmp/gr.png',np.hstack([cv2.resize(p,(270,270),interpolation=cv2.INTER_AREA) for p in pv]))
