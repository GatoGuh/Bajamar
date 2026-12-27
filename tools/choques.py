# ¿Choca lo que se ve? Compara la planta de los decorados con el sitio donde de verdad puede estar el héroe: python3 choques.py [zonas|pueblos] [mapa.jpg]
# «atraviesas»: m² pisables dentro de algo sólido. «muro invisible»: parte del límite sin nada a la vista a menos de 0,9 m (ni pieza, ni talud, ni agua o vacío)
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,json,cv2,numpy as np
A=sys.argv+['']*3;Z=A[1] or 'a1,n1,a2,n2,n3,a3,a4,n4,n5,a5,n6,a6,a7,n7,n8,a8,a9,a10,a11,a12,t1,t2,t3,t4'
JS="""async z=>{const S=await import('./src/story.js'),C=await import('./src/choque.js');let q=77;Math.random=()=>{q=q*16807%2147483647;return q/2147483647};
if(!window.HH){const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);window.HH=h;__g.st.heroes.push(h);__g.start(h)}HH.done={};HH.qd={};__g.go(z[0]=='t'?S.town(+z[1]):{...S.ZONE[z]});run(1);
const w=__g.w,T=w.ter,E=__g.R.env,O=w.obj.filter(C.frena),P=[];for(const p of E.dec0)if(!p.fuera)P.push(...p.L);for(const o of O)P.push(...C.cajasObj(o));
const st=.25,X0=-88,n=704,med=(viejo)=>{const d=T.dec,g=T.g;if(viejo){T.dec=null;T.g=E.g0||g}
 const libre=(x,z)=>{const p={x,z};T.push(p,.55);if(viejo){for(const o of O)if(!(o.nb||o.muda)&&o.k!='chest'){const r=o.rs??(o.k==='q_granero'?2.6:o.k==='hito'?.6:.95);if(Math.hypot(p.x-o.x,p.z-o.z)<r)return 0}}else for(const o of O)if(Math.abs(o.x-x)+Math.abs(o.z-z)<12)C.aparta(p,C.cajasObj(o),.42);return Math.hypot(p.x-x,p.z-z)<.03};
 const v=new Uint8Array(n*n),id=(x,z)=>((z-X0)/st|0)*n+((x-X0)/st|0),Q=[id(T.start.x,T.start.z)];v[Q[0]]=1;let den=0,lim=0,inv=0;const LI=[];for(let i=0;i<Q.length;i++){const k=Q[i],x=(k%n+.5)*st+X0,z=((k/n|0)+.5)*st+X0;if(P.some(b=>Math.abs(b.x-x)<9&&C.lejos(b,x,z)<-.05))den++;let b=0;for(const o of [k-1,k+1,k-n,k+n]){if(v[o])continue;if(!libre((o%n+.5)*st+X0,((o/n|0)+.5)*st+X0)){b=1;continue}v[o]=1;Q.push(o)}
 if(b){lim++;const y=E.hgt(x,z);let ok=P.some(b=>Math.abs(b.x-x)<9&&C.lejos(b,x,z)<.9);if(!ok)for(let a=0;a<6.28&&!ok;a+=.5)ok=Math.abs(E.hgt(x+Math.cos(a)*1.25,z+Math.sin(a)*1.25)-y)>.42;if(!ok){inv++;LI.push([x,z])}}}
 T.dec=d;T.g=g;return{den:den*st*st,inv:100*inv/lim,v:z,LI,V:viejo?null:Array.from(Q)}};
const a=med(1),b=med(0),F={};for(const p of E.dec0)if(p.fuera)F[p.k]=(F[p.k]||0)+1;return{a:[a.den,a.inv],b:[b.den,b.inv],quita:F,dec:!!T.dec,P:P.map(b=>[b.x,b.z,b.w,b.h,Math.atan2(b.n,b.c),b.r]),V:b.V,LI:b.LI,O:w.obj.map(o=>[o.k,o.x,o.z])}}"""
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""));I=[]
    for z in Z.split(','):
        r=pg.evaluate(JS,z);print(z,'atraviesas %.1f → %.1f m²'%(r['a'][0],r['b'][0]),'· muro invisible %.0f → %.0f %%'%(r['a'][1],r['b'][1]),'· quitadas',r['quita'],'' if r['dec'] else 'SIN CHOQUES')
        if A[2]:
            s=6;m=np.zeros((176*s,176*s,3),np.uint8);k=np.array(r['V']);v=np.zeros(704*704,np.uint8);v[k]=90;m[...,1]=cv2.resize(v.reshape(704,704),(176*s,176*s),interpolation=0)
            for x,y,w,h,a,_ in r['P']: cv2.fillPoly(m,[np.int32(cv2.boxPoints((((x+88)*s,(y+88)*s),(2*w*s,2*h*s),np.degrees(a))))],(60,140,220))
            for x,y in r['LI']: cv2.circle(m,(int((x+88)*s),int((y+88)*s)),2,(60,60,255),-1)
            for o,x,y in r['O']: cv2.circle(m,(int((x+88)*s),int((y+88)*s)),3,(255,255,0),-1)
            cv2.putText(m,z,(10,40),0,1.2,(255,255,255),2);I.append(cv2.resize(m,(800,800),interpolation=3))
    if A[2]:
        while len(I)%2:I.append(I[0]*0)
        cv2.imwrite(A[2],np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
shot.run('site/index.html',None,660,360,js,500)
