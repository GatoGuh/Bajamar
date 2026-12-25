# Texturas de las piezas de entorno, capas 23 a 32 del atlas. python3 texturas.py [capa,capa] -> site/data/mNN.webp y vista en /tmp/tx.jpg
import sys,re,os,numpy as np,cv2
src=open('/home/claude/bajamar/tools/mats.py').read();exec(src[:src.index('# 0 metal')])
import cairocffi as ca
SOLO=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 else list(range(23,34))
def warp(a,dx,dy): return cv2.remap(np.float32(np.tile(a,(3,3))),np.float32(x*N+N+dx*N),np.float32(y*N+N+dy*N),cv2.INTER_LINEAR)
crest=lambda b,lo,hi,s,sx=1,sy=1:1-np.abs(fbm(b,lo,hi,sx,sy,s=s))*2.4            # crestas finas
def raja(s,lo=1,hi=24,w=.02,b=2.6): f=fbm(b,lo,hi,s=s);return 1-sm(0,w,np.abs(f))    # grietas: donde el ruido cruza cero
def cap(k): return k in SOLO
OUT={}
def pon(k,h,a,r):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5;q=np.sqrt(1+(dx*.55)**2+(dy*.55)**2);OUT[k]=(-dx*.55/q*.5+.5,-dy*.55/q*.5+.5,np.clip(a,0,1)*np.ones((N,N)),np.clip(r,0,1)*np.ones((N,N)),q)
# 23 piedra labrada: caliza vieja con picadas de cincel, poros, desconchones y líquenes
if cap(23):
    n=fbm(2.1,2,220,s=301);f=fbm(1.2,24,256,s=302);b=fbm(2.7,1,7,s=303);P=scr(1500,304,(5,14),1);P=g(P,.6)
    d1,d2,i=cells(700,s=305);por=(1-sm(.002,.0085,d1))*(np.random.RandomState(4).rand(999)[i]>.5)*sm(.0,.35,fbm(2.5,1,9,s=313));des=sm(.36,.5,fbm(2.3,2,40,s=306));gr=raja(307,1,30,.018)*sm(-.05,.25,fbm(2.5,1,6,s=308));gr2=raja(311,3,50,.03)*sm(.1,.4,fbm(2.5,1,8,s=312))
    liq=sm(.3,.42,fbm(1.9,5,60,s=309)+.25*b);h=n*5+f*1.5-P*1.5-por*4-des*4-gr*6-gr2*3+liq*1
    pon(23,h,.60+.16*n+.13*b+.05*f-.10*P-.20*por+.10*des-.38*gr-.18*gr2+.10*liq,.80+.1*n+.08*des)
# 24 roca viva: lascas planas con caras inclinadas a dos escalas, como piedra partida; sin juntas dibujadas
if cap(24):
    wx=.030*fbm(2.3,2,30,s=321);wy=.030*fbm(2.3,2,30,s=322);n=fbm(1.8,4,256,s=325);b=fbm(2.7,1,6,s=326)
    def lascas(k,sd,sq):
        r=np.random.RandomState(sd);p=r.rand(k,2);best=np.full((N,N),-1e9);X=(x+wx);Y=(y+wy)
        for a,c in p:
            dx=(X-a+.5)%1-.5;dy=(Y-c+.5)%1-.5;gx,gy=r.normal(0,.55,2);z=r.uniform(-.02,.02)+gx*dx+gy*dy-(np.hypot(dx,dy*sq)*1.15)**1.0;best=np.maximum(best,z)
        return (best-best.mean())/best.std()
    A=lascas(46,71,1.5);B=lascas(330,72,1.4);h=A*17+B*6+n*2.6;gr=raja(327,1,9,.010,3.2)*sm(-.05,.2,fbm(2.6,1,5,s=329));h=h-gr*5;ao=np.clip((h-g(h,7))/9,-1,1);ao2=np.clip((h-g(h,26))/26,-1,1)
    pon(24,h,.52+.20*ao+.14*ao2+.09*b+.09*n-.26*gr,.84+.08*n)
# 25 madera a la intemperie: veta larga (a lo largo de v), nudos, fendas abiertas
if cap(25):
    v=fbm(2.0,2,200,1,9,s=341);fi=fbm(1.3,20,256,1,16,s=342);b=fbm(2.6,1,6,1,3,s=343);K=np.zeros((N,N));W=np.zeros((N,N));r=np.random.RandomState(12)
    for _ in range(5):
        a,c=r.rand(2);s=r.uniform(.018,.034);dx=(x-a+.5)%1-.5;dy=(y-c+.5)%1-.5;d=np.hypot(dx,dy*.62)/s;K=np.maximum(K,np.exp(-d**2*.8));W+=np.sign(dx)*np.exp(-(d/3.0)**2)*s*1.1
    vv=warp(v,-W,0*W);an=np.sin((x+W)*T*17+vv*5+b*4);fen=np.zeros((N*3,N*3),np.float32)
    for _ in range(26):
        px,py=r.rand(2)*N+N;l=r.uniform(40,210);w=int(r.choice([1,1,2,3]));t=np.linspace(0,1,12);X=px+np.cumsum(r.normal(0,.9,12));Y=py+t*l
        for ox in(-N,0,N):
            for oy in(-N,0,N): cv2.polylines(fen,[np.int32(np.stack([X+ox,Y+oy],1)*8)],False,1.,w,cv2.LINE_AA,3)
    fen=g(fen[N:2*N,N:2*N],.5);h=vv*4+fi*2.4+an*1.0-fen*9+K*3;pon(25,h,.55+.12*vv+.10*fi+.05*an+.12*b-.45*fen-.30*K,.82+.1*fi)
# 26 corteza de roble: placas alargadas y surcos hondos
if cap(26):
    wx=.035*fbm(2.3,2,20,s=361);wy=.05*fbm(2.3,2,20,s=362);d1,d2,i=cells(230,s=363,sq=.26);sur=warp(sm(.001,.016,d2-d1),wx,wy);id_=np.random.RandomState(3).rand(300)[i];n=fbm(1.9,4,220,1,2.2,s=364);b=fbm(2.6,1,6,s=365);f=fbm(1.2,30,256,s=366)
    h=g(sur,.8)*13+n*4+f*1.4;pon(26,h,.17+.42*sur*(.75+.35*warp(id_,wx,wy))+.11*n*sur+.07*b,.90)
# 28 tejas de madera/pizarra: hiladas desiguales, con sombra bajo cada una y alguna rota. 8 hiladas por baldosa
if cap(28):
    H=np.zeros((N,N));A=H+.10;r=np.random.RandomState(41);K=8;gr=fbm(1.8,3,220,6,1,s=381);n=fbm(2,2,200,s=382)
    for k in range(K):
        y0=k/K;ws=np.cumsum(np.concatenate([[0],r.uniform(.055,.11,30)]));ws=ws[ws<.96];ws=np.append(ws,1.);sh=r.rand()
        for u0,u1 in zip(ws,ws[1:]):
            l=r.uniform(.90,1.0)/K;to=r.uniform(.28,1);sk=r.normal(0,.03);X=(x+sh)%1;w=u1-u0;c=(X-(u0+u1)/2)/w;
            for of in(-1,0,1):
                yy=y-of-y0;b_=l+sk*c/K+.007*n+(.02*(np.abs(c)>.36) if r.rand()<.4 else 0)*-1;m=(np.abs(c)<.5-.0025/w)&(yy>=0)&(yy<b_)
                hh=(k+2)*0+4+9*yy/l+ (1-np.abs(c*2)**8)*1.2-7*0;Z=np.where(m,hh+0*k,-1)
                nv=m&(True);H=np.where(nv,hh,H);A=np.where(nv,(.30+.42*to+.12*gr+.08*n)*(.45+.55*sm(0,.42,yy/l))*(1-.35*sm(.9,1.,yy/np.maximum(b_,1e-3))),A)
    pon(28,H*1.25+gr*2+n*1.5,A,.84+.08*n)
# 29 enlucido viejo: cal agrietada, desconchada hasta el mampuesto
if cap(29):
    b=fbm(2.6,1,7,s=401);n=fbm(2,3,200,s=402);f=fbm(1.1,30,256,s=403);wx=.012*fbm(2.2,2,40,s=404);dc=sm(.30,.34,b*.75+.32*fbm(2.1,3,60,s=405));d1,d2,i=cells(150,s=406,sq=1.7);la=sm(.004,.022,d2-d1);id_=np.random.RandomState(8).rand(200)[i]
    gr=raja(407,1,36,.016)*sm(-.1,.2,fbm(2.5,1,6,s=408));gr2=raja(409,2,60,.014)*sm(.0,.3,fbm(2.5,1,6,s=410));cho=fbm(2.2,2,90,7,.6,s=411)
    h=(n*2.4+f*1+7-gr*5-gr2*3)*(1-dc)+(la*6*(.6+.5*id_)+n*2)*dc;pon(29,g(h,.4),(.74+.07*n+.10*b+.06*cho-.34*gr-.18*gr2+.02*f)*(1-dc)+(.16+.32*la*(.6+.6*id_)+.08*n)*dc,.88+.05*n)
# 30 paja: tallos finos en manojos (a lo largo de v)
if cap(30):
    A=np.zeros((N*3,N*3),np.float32);H=A.copy();r=np.random.RandomState(51)
    for i in range(5200):
        z=i/5200;a=np.pi/2+r.normal(0,.20);l=r.uniform(40,120);px,py=r.rand(2)*N+N;to=float((.22+.70*z)*r.uniform(.55,1.1));q=[(px,py),(px+np.cos(a)*l*.5+r.normal()*3,py+np.sin(a)*l*.5),(px+np.cos(a+r.normal()*.15)*l,py+np.sin(a)*l)]
        for ox in(-N,0,N):
            for oy in(-N,0,N): P=np.int32((np.array(q)+[ox,oy])*8);cv2.polylines(A,[P],False,to,2,cv2.LINE_AA,3);cv2.polylines(H,[P],False,float(z),2,cv2.LINE_AA,3)
    A=A[N:2*N,N:2*N];H=H[N:2*N,N:2*N];b=fbm(2.5,1,8,s=421);pon(30,g(H,.6)*9,A*(.9+.2*b)+.04,.92)
# 31 hierro forjado: martillado, con orín en capas
if cap(31):
    n=fbm(2,3,220,s=431);b=fbm(2.5,1,8,s=432);m=fbm(2,6,26,s=433);ox=sm(.02,.34,b*.7+fbm(1.8,5,80,s=434)*.6);f=fbm(1,30,256,s=435);pon(31,m*5+n*2+ox*(f*2.4+2),.62+.10*m+.08*n-.26*ox+.09*ox*f,.42+.42*ox+.08*n)
# 32 hueso viejo: fibra, poros y grietas finas
if cap(32):
    n=fbm(2,2,200,1,3.5,s=441);b=fbm(2.6,1,7,s=442);gr=raja(443,2,40,.018)*sm(-.1,.25,b);d1,d2,i=cells(500,s=444);por=(1-sm(.003,.010,d1))*sm(.05,.4,fbm(2.4,1,9,s=445));pon(32,n*3.4-gr*4-por*3,.68+.12*n+.12*b-.34*gr-.3*por,.62+.1*n)
# 27 hojas con recorte (la cuarta parte es la opacidad): 0 roble, 1 ciprés/tejo, 2 mata menuda y brezo, 3 espigas y hierba
# 33 más hojas: 0 palma, 1 gorgonia, 2 hibisco (hoja y flor), 3 hiedra colgante
if cap(27) or cap(33):
    Q=N//2;SS=4;S=Q*SS;al=np.zeros((N,N),np.float32);tn=np.zeros((N,N),np.float32);hh=np.zeros((N,N),np.float32)
    def hoja(c,px,py,a,l,w,to,lob=0,z=0,ve=1):
        c.save();c.translate(px,py);c.rotate(a);t=np.linspace(0,1,26);pf=np.sin(np.pi*np.minimum(1,t*.96+.04)**.85)*(1+lob*np.cos(t*np.pi*8)) ;pf[-1]=0
        c.move_to(0,0)
        for u,p in zip(t,pf): c.line_to(u*l,-p*w)
        for u,p in zip(t[::-1],pf[::-1]): c.line_to(u*l,p*w)
        c.close_path();c.set_source_rgba(to,z,1,1);c.fill_preserve();c.set_source_rgba(to*.55,z*.8,1,1);c.set_line_width(l*.018);c.stroke()
        c.move_to(0,0);
        for u,p in zip(t,pf): c.line_to(u*l,0)
        for u,p in zip(t[::-1],pf[::-1]): c.line_to(u*l,p*w)
        c.close_path();c.set_source_rgba(to*.78,z*.86,1,1);c.fill()
        if ve:
            c.set_line_width(l*.022);c.set_source_rgba(min(1,to*1.3),min(1,z*1.1),1,1);c.move_to(0,0);c.line_to(l*.96,0);c.stroke();c.set_line_width(l*.012)
            for k in range(1,6):
                u=k/6.5;p=np.interp(u+.1,t,pf)*w
                for s in(1,-1): c.move_to(u*l,0);c.line_to((u+.13)*l,s*p*.85);c.stroke()
        c.restore()
    def lienzo(fn):
        su=ca.ImageSurface(ca.FORMAT_ARGB32,S,S);c=ca.Context(su);fn(c);a=np.frombuffer(su.get_data(),np.uint8).reshape(S,S,4).astype(np.float32)/255;A=a[...,3];m=np.maximum(A,1e-3);return [cv2.resize(k,(Q,Q),interpolation=cv2.INTER_AREA) for k in (A,a[...,2]/m*(A>0),a[...,1]/m*(A>0))]
    def ramo(c,P,w,to=.28): c.set_line_cap(1);c.set_source_rgba(to,.35,1,1);c.set_line_width(w);c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.stroke()
    def roble(c):
        r=np.random.RandomState(61);cx=S*.5
        L=[]
        for k in range(5):
            a=-np.pi/2+(k-2)*.62;P=[(cx,S*.97),(cx+np.cos(a)*S*.2,S*.72+np.sin(a)*S*.10),(cx+np.cos(a)*S*.40,S*.62+np.sin(a)*S*.42)];ramo(c,P,S*.011)
            for j in range(17):
                u=.12+.88*j/16;i0=min(1,int(u*2));f=u*2-i0;px=P[i0][0]*(1-f)+P[i0+1][0]*f;py=P[i0][1]*(1-f)+P[i0+1][1]*f;L.append((r.rand(),px,py,a+r.normal(0,.95),))
        for z,px,py,a in sorted(L): l=S*r.uniform(.13,.21);l=min(l,.5*S);ex=px+np.cos(a)*l;ey=py+np.sin(a)*l;a=a if (S*.03<ex<S*.97 and S*.03<ey<S*.97) else np.arctan2(S*.5-py,S*.5-px);hoja(c,px,py,a,l,l*.27,.36+.5*r.rand()*(.5+.5*z),.13,.3+.7*z)
    def cipres(c):
        r=np.random.RandomState(62);T_=[]
        def rm(px,py,a,l,n,z):
            ex,ey=px+np.cos(a)*l,py+np.sin(a)*l
            if not(S*.04<ex<S*.96 and S*.04<ey<S*.96): return
            T_.append((z,px,py,ex,ey,n))
            if n<=0: return
            for k in range(5 if n>1 else 6):
                u=(k+1)/(5.4 if n>1 else 6.4)
                for s in(1,-1): rm(px+np.cos(a)*l*u,py+np.sin(a)*l*u,a+s*(.62+.12*r.normal()),l*(.52-.25*u)*r.uniform(.85,1.2),n-1,z+.12*r.normal())
        for k in range(4): rm(S*.5,S*.96,-np.pi/2+(k-1.5)*.42,S*r.uniform(.68,.86),2,.5+.15*r.normal())
        for z,a,b,e,f,n in sorted(T_): to=np.clip(.30+.5*r.rand()*(.4+z),0,1);c.set_line_cap(1);c.set_line_width(S*(.013 if n==0 else .016 if n==1 else .013));c.set_source_rgba(to if n<2 else .2,np.clip(z,.1,1),1,1);c.move_to(a,b);c.line_to(e,f);c.stroke()
    def menuda(c):
        r=np.random.RandomState(63);L=[]
        for k in range(15):
            a=-np.pi/2+(k-7)*.155+r.normal()*.05;l=S*r.uniform(.55,.9);b=r.normal()*.25;P=[(S*.5+(k-7)*S*.012,S*.98)]
            for j in range(1,9): u=j/8;P.append((np.clip(P[0][0]+np.cos(a+b*u)*l*u,S*.05,S*.95),np.clip(P[0][1]+np.sin(a+b*u)*l*u,S*.05,S)))
            ramo(c,P,S*.007,.22)
            for j in range(26): u=.22+.78*j/25;q=u*8;i0=min(7,int(q));f=q-i0;L.append((r.rand(),P[i0][0]*(1-f)+P[i0+1][0]*f,P[i0][1]*(1-f)+P[i0+1][1]*f,a+(1 if j%2 else -1)*r.uniform(.4,1.2),1-u*.45))
        for z,px,py,a,k in sorted(L): l=S*.062*k*r.uniform(.8,1.3);hoja(c,px,py,a,l,l*.30,.34+.52*r.rand()*(.5+.5*z),0,.3+.7*z,0)
    def espigas(c):
        r=np.random.RandomState(64)
        for k in sorted(range(34),key=lambda _:r.rand()):
            z=r.rand();x0=S*r.uniform(.30,.70);a=-np.pi/2+(x0/S-.5)*1.0+r.normal()*.10;l=S*r.uniform(.5,.93);b=(x0/S-.5)*.7+r.normal()*.16;P=[]
            for j in range(10): u=j/9;P.append((np.clip(x0+np.cos(a+b*u)*l*u,S*.03,S*.97),np.clip(S*.99+np.sin(a+b*u*.8)*l*u,S*.03,S)))
            for j in range(9): c.set_line_cap(1);c.set_line_width(S*.0135*(1-.75*j/9));c.set_source_rgba(.32+.5*z*(.5+.5*j/9),.3+.6*z,1,1);c.move_to(*P[j]);c.line_to(*P[j+1]);c.stroke()
            if k%3==0:
                for j in range(9):
                    u=j/8;px=P[-1][0]*(1-u*.0)+(P[-3][0]-P[-1][0])*u;py=P[-1][1]+(P[-3][1]-P[-1][1])*u;d=np.arctan2(P[-1][1]-P[-3][1],P[-1][0]-P[-3][0]);hoja(c,px,py,d+(.5 if j%2 else -.5),S*.045,S*.010,.75+.2*r.rand(),0,.9,0)
    def palma(c):
        r=np.random.RandomState(71);P=[(S*(.5+.03*np.sin(u*3)),S*(.985-.95*u)) for u in np.linspace(0,1,30)]
        for lado in(1,-1):
            for k in range(34):
                u=.07+.9*k/33;q=u*29;i0=min(28,int(q));f=q-i0;px=P[i0][0]*(1-f)+P[i0+1][0]*f;py=P[i0][1]*(1-f)+P[i0+1][1]*f;l=S*.47*np.sin(np.pi*min(1,u*.86+.13))**.6*r.uniform(.86,1.04);a=-np.pi/2+lado*(1.18-.62*u+r.normal()*.05)
                if r.rand()<.05: l*=.5
                hoja(c,px,py,a,l,S*.0135,.42+.42*r.rand(),0,.35+.6*r.rand(),0)
        ramo(c,P,S*.014,.62)
    def gorgonia(c):
        r=np.random.RandomState(72);T_=[]
        def rm(x,y,a,l,w,n):
            P=[(x,y)];
            for j in range(4): a2=a+r.normal()*.10;x+=np.cos(a2)*l/4;y+=np.sin(a2)*l/4;P.append((x,y))
            T_.append((w,P,n));
            if n<=0 or not(S*.05<x<S*.95 and S*.05<y<S*.95): return
            for q in((-.42,.30) if n%2 else (-.30,.42)): rm(x,y,a+q*r.uniform(.6,1.3),l*r.uniform(.74,.92),w*.76,n-1)
        for a in(-.55,0,.55): rm(S*.5,S*.98,-np.pi/2+a,S*.22,S*.024,7)
        for w,P,n in T_: c.set_line_join(1);ramo(c,P,max(w,S*.0065),.45+.05*(7-n))
    def hibisco(c):
        r=np.random.RandomState(73)
        for k in range(9): a=-np.pi/2+(k-4)*.40+r.normal()*.08;l=S*r.uniform(.36,.47);b=S*r.uniform(.0,.22);hoja(c,S*.5+np.cos(a)*b,S*.93+np.sin(a)*b*1.2,a,l,l*.30,.30+.18*r.rand(),0,.3+.4*r.rand())
        for fx,fy,fr in((.36,.36,.15),(.66,.28,.17),(.56,.56,.12)):
            for k in range(5): a=k*1.2566+fx*9;hoja(c,S*fx,S*fy,a,S*fr,S*fr*.42,.92,.03,.9)
            c.set_source_rgba(.62,1,1,1);c.arc(S*fx,S*fy,S*fr*.17,0,7);c.fill()
    def hiedra(c):
        r=np.random.RandomState(74);L_=[]
        for k in range(7):
            x=S*(.16+.68*k/6);y=S*.99;P=[(x,y)];a=-np.pi/2+r.normal()*.12;n=int(r.uniform(9,16))
            for j in range(n): a=a*.8-np.pi/2*.2+r.normal()*.26;x=np.clip(x+np.cos(a)*S*.06,S*.07,S*.93);y=max(S*.07,y+np.sin(a)*S*.06);P.append((x,y))
            ramo(c,P,S*.007,.25)
            for j,(x,y) in enumerate(P[1:]):
                for s_ in(1,-1): L_.append((r.rand(),x,y,-np.pi/2+s_*r.uniform(.5,1.5)))
        for z,x,y,a in sorted(L_): l=S*r.uniform(.055,.085);x=np.clip(x,S*.1,S*.9);y=np.clip(y,S*.1,S*.99);hoja(c,x,y,a,l,l*.52,.34+.5*r.rand()*(.4+.6*z),.16,.3+.7*z,0)
    def lamina(K,F):
        for k,f in enumerate(F):
            A,to,z=lienzo(f);oy,ox=(k//2)*Q,(k%2)*Q
            # el color se extiende bajo la zona transparente para que los bordes no se oscurezcan de lejos
            w=A.copy();t2=to*A;z2=z*A
            for s in(1.5,4,12): ww=nd.gaussian_filter(A,s);t3=nd.gaussian_filter(to*A,s)/np.maximum(ww,1e-4);z3=nd.gaussian_filter(z*A,s)/np.maximum(ww,1e-4);m=(w<.02)&(ww>.004);t2=np.where(m,t3,t2);z2=np.where(m,z3,z2);w=np.where(m,1,w)
            t2=np.where(A>.02,to,t2);al[oy:oy+Q,ox:ox+Q]=A;tn[oy:oy+Q,ox:ox+Q]=np.where(t2>0,t2,.4);hh[oy:oy+Q,ox:ox+Q]=z2
        pon(K,g(hh,.7)*9,tn.copy(),al.copy())
    if cap(27): lamina(27,[roble,cipres,menuda,espigas])
    if cap(33): lamina(33,[palma,gorgonia,hibisco,hiedra])
pv=[];tot=0
for k in SOLO:
    nx,ny,a,r,q=OUT[k];im=np.uint8(np.clip(np.vstack([np.hstack([nx,ny]),np.hstack([a,r])])*255,0,255));f=f'/home/claude/bajamar/site/data/m{k}.webp';cv2.imwrite(f,im,[cv2.IMWRITE_WEBP_QUALITY,82]);tot+=os.path.getsize(f)
    lit=np.clip(((nx-.5)*-1.1+(ny-.5)*-1.1+.75/q)*a*1.3,0,1);
    if k in(27,33): lit=lit*(r>.5)
    t=np.uint8(lit*255);cv2.putText(t,str(k),(8,30),0,1,255,2);pv.append(t)
while len(pv)%5: pv.append(pv[0]*0)
cv2.imwrite('/tmp/tx.jpg',np.vstack([np.hstack(pv[i:i+5]) for i in range(0,len(pv),5)]));print(tot)
