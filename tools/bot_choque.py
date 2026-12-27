# Las misiones con el bot dentro del navegador, con los decorados puestos y chocando (los .mjs van sin ellos): python3 bot_choque.py [zonas] [N] [0 = sin decorados]
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2
Z=(sys.argv[1] if len(sys.argv)>1 else 'a1,n1,a2,n2,n3,a3,a4,n4,n5,a5,n6,a6,a7,n7,n8,a8,a9,a10,a11,a12').split(',');N=int(sys.argv[2]) if len(sys.argv)>2 else 3;DEC=sys.argv[3] if len(sys.argv)>3 else '1'
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.set_default_timeout(0);pg.evaluate("window.requestAnimationFrame=()=>0;__g.loop=()=>{}")
    for z in Z:
        print(z,pg.evaluate("""async([z,N,dec])=>{const B=await import('/tools/bot.mjs'),D=await import('./src/data.js');if(+dec)globalThis.DECORA=w=>__g.R.env.build(w);const BU=[['rompe','tajo','plate','anchor'],['rompe','paso','plate','anchor'],['arpon','abanico','scale','harpoon'],['farera','bengala','veil','lantern']],o=[];
        for(const [c,s,f,wp] of BU){let ok=0,t=0,d=0;const P=[];for(let i=0;i<N;i++){const Z=D.ACT.find(q=>q.id===z),h=B.build({cls:c,bar:[[s]],fam:f,wep:wp},Z.lv,1);h.done={};h.ojo=.7;const r=B.play(h,{...Z},600);ok+=r.ok;t+=r.t/N;d+=r.deaths/N;if(!r.ok){const m=r.w.mis.find(m=>!m.fin),T=r.w.ter;P.push((m?m.q.id+'.'+m.i+m.f.k:'sin misión')+'@'+[r.w.p.x,r.w.p.z,T.sdf(r.w.p.x,r.w.p.z)].map(v=>v.toFixed(1))+' g '+r.w.gente.map(g=>g.x.toFixed(1)+','+g.z.toFixed(1))+' vivos '+r.w.mobs.filter(q=>!q.dead&&(q.awake||Math.hypot(q.x-r.w.p.x,q.z-r.w.p.z)<20)).slice(0,5).map(q=>q.k+' '+q.x.toFixed(1)+','+q.z.toFixed(1)+' s'+T.sdf(q.x,q.z).toFixed(1)+' f'+T.flow[(q.z+88>>1)*88+(q.x+88>>1)]+' v'+(+T.los(q.x,q.z,r.w.p.x,r.w.p.z))).join('|')+' meta '+(m?[m.meta()].map(q=>q?.x?.toFixed(1)+','+q?.z?.toFixed(1)):''))}}o.push(s+' '+ok+'/'+N+' '+(t/60).toFixed(1)+'min †'+d.toFixed(1)+(P.length?' PARADO '+P.join(' ; '):''))}return o.join(' · ')}""",[z,N,DEC]),flush=True)
shot.run('site/index.html',None,320,200,js,500)
