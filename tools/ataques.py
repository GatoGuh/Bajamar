# Tira de fotogramas de un ataque enemigo. Uso: ataques.py salida.jpg "ahogado@paramo,rape:cross@cosmos,..." [cada=3] [n=8] [zoom=1]
# «enemigo@bioma» para uno normal; «jefe:patrón@bioma» para un patrón de jefe (añade ! para la segunda fase).
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
OUT=sys.argv[1];CASOS=sys.argv[2].split(',');CADA=int(sys.argv[3]) if len(sys.argv)>3 else 4;N=int(sys.argv[4]) if len(sys.argv)>4 else 8;Z=float(sys.argv[5]) if len(sys.argv)>5 else 1
PREP="""([k,pat,b,ph])=>{const g=__g,jefe=!!D.BOSSES[k];g.go({id:'x',n:'',b,lv:9,size:0,boss:jefe?k:'almirante'});const w=g.w,R=g.R;window.DRAW||=R.draw;R.draw=()=>{};g.inp.held=[0,0,0,0];
 for(const s of ['#hud','#big','#toast'])document.querySelector(s).style.display='none';
 let m;const bo=w.bossM;if(jefe)m=bo;else{bo.x+=60;bo.awake=0;w.bossM=null;w.mobs=w.mobs.filter(q=>q!==bo);m=w.mob(k,w.p.x+.1,w.p.z)}
 w.mobs=w.mobs.filter(q=>q===m);const T=w.ter;const s=w.ter.start;w.p.x=s.x;w.p.z=s.z;
 const dist=jefe?(['cleave','sweep','slam','ring','lure'].includes(pat)?4.2:6.5):({melee:1.7,slam:2.5,explode:1.5,charge:4.6}[m.d.k]||5.5);
 let best=null;for(let i=0;i<24;i++){const a=i/24*6.283,q={x:s.x+Math.cos(a)*7,z:s.z+Math.sin(a)*7};const d=T.d?T.d(q.x,q.z):0;const r={x:q.x,z:q.z};T.push(r,3);const e=Math.hypot(r.x-q.x,r.z-q.z);if(!best||e<best.e)best={e,x:r.x,z:r.z}}
 w.p.x=best.x;w.p.z=best.z;T.push(w.p,3);m.x=w.p.x-dist*.9;m.z=w.p.z-dist*.35;m.awake=1;m.cd=99;m.a=Math.atan2(w.p.z-m.z,w.p.x-m.x);w.p.a=m.a+Math.PI;R.cx=w.p.x;R.cz=w.p.z;R.zoom=jefe?1.24:1;window.MM=m;m.p2=ph;m.inv=0;
 const v=w=>{w.p.life=w.C.life;if(pat!='lure')w.p.pull=null;m.hp=m.mx;m.fa=9;if(!jefe)m.tk=1};window.VV=v;w.C.thorns=0;run(14,v);
 if(jefe){m.pi=0;m.cd=99;w.bossPat(m,pat,Math.atan2(w.p.z-m.z,w.p.x-m.x))}else m.cd=0;R.fade=1}"""
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("()=>{const h=mk('rompe',14,[],'plate','anchor',[{s:'tajo',sup:[]},null,null,null]);for(const s in h.eq)delete h.eq[s].v;h.name='J';__g.st.heroes.push(h);__g.start(h)}")
    filas=[]
    for c in CASOS:
        q,b=c.split('@');ph=1 if q.endswith('!') else 0;q=q.rstrip('!');k,_,pat=q.partition(':')
        pg.evaluate(PREP,[k,pat,b,ph]);ims=[]
        for i in range(N):
            pg.evaluate("n=>{run(n,w=>{VV(w);if(w.t>0)MM.cd=Math.max(MM.cd,MM.w>0?9:0)});const R=__g.R;DRAW.call(R)}",CADA)
            u=pg.evaluate("document.querySelector('canvas').id")
            d=pg.screenshot(type='jpeg',quality=88);im=cv2.imdecode(np.frombuffer(d,np.uint8),1);H,W=im.shape[:2];s=int(200/Z);ims.append(cv2.resize(im[H//2-int(s*.95):H//2+int(s*.85),W//2-int(s*1.15):W//2+int(s*1.15)],(460,360)))
        r=int(np.ceil(N/4));ims+= [np.zeros_like(ims[0])]*(r*4-N);f=np.vstack([np.hstack(ims[j*4:j*4+4]) for j in range(r)]);cv2.putText(f,c,(8,20),0,.6,(255,255,255),1);filas.append(f)
    cv2.imwrite(OUT,np.vstack(filas),[cv2.IMWRITE_JPEG_QUALITY,88])
if __name__=='__main__': shot.run('site/index.html',None,960,540,js,1000)
