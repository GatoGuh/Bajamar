import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("()=>{const h=mk('rompe',12,[],'plate','anchor',[{s:'tajo',sup:[]},{s:'salto',sup:[]},null,null]);__g.st.heroes.push(h);__g.start(h);__g.go({id:'x',n:'',b:'cala',lv:9,size:6,num:42})}")
    print(pg.evaluate("""()=>{const g=__g,w=g.w,m=w.mobs[6];w.p.x=m.x+2;w.p.z=m.z;const R=g.R;const D=R.draw;R.draw=()=>{};const T={};const wrap=(o,k,n)=>{const f=o[k];o[k]=function(...a){const t=performance.now();const r=f.apply(this,a);T[n]=(T[n]||0)+performance.now()-t;return r}};
      wrap(w,'step','sim');wrap(R,'frame','frame');wrap(R,'overlay','overlay');wrap(g,'hud','hud');wrap(g,'mini','mini');wrap(R.env,'cull','cull');wrap(R.fx,'update','fxup');
      const t0=performance.now();for(let i=0;i<300;i++){w.p.life=w.C.life;g.inp.held[0]=1;g.step(1/60)}T.total=performance.now()-t0;for(const k in T)T[k]=+(T[k]/300).toFixed(3);R.draw=D;return T}"""))
shot.run('site/index.html',None,660,360,js,1000)
