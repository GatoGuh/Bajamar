# Animación de la víbora de surco de cerca: reposo, arranque, embestida, golpe recibido y muerte -> out/vib_<nombre>.jpg
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
OUT=sys.argv[1] if len(sys.argv)>1 else 'x'
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP)
    pg.evaluate("""()=>{const h=mk('arpon',4,[],'scale','harpoon',[{s:'arpon',sup:[]},null,null,null]);for(const s in h.eq)delete h.eq[s].v;__g.st.heroes.push(h);__g.start(h);return import('./src/story.js').then(S=>{h.done={};__g.go({...S.ZONE.a2});const W=__g.w,r=W.ter.rooms[1];W.mobs.length=0;W.p.x=r.x+4.5;W.p.z=r.z+3.4;W.calm=0;const m=window.vb=W.mob('morena',r.x-2.5,r.z);m.a=0;m.hp=m.mx=9e5;m.cd=99;for(const s of ['#hud','#big','#toast'])document.querySelector(s).style.display='none';__g.R.cam.zoom=2.3;__g.R.cam.updateProjectionMatrix();stepOnly(200,w=>{m.awake=0;w.p.life=w.C.life})})}""")
    ims=[]
    def foto(t):
        im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=92),np.uint8),1)[90:450,150:810];cv2.putText(im,t,(10,26),0,.8,(255,255,255),2);ims.append(cv2.resize(im,(440,240),interpolation=3))
    # la cámara sigue a la víbora; el héroe queda fuera de cuadro salvo en la embestida
    F="n=>{const o=__g.R,f=o.frame;run(n,(w,I)=>{o.cx=vb.x;o.cz=vb.z;w.p.life=w.C.life;w.p.inv=9;__SET__})}"
    def seq(t,s,n,st):
        for i in range(n): pg.evaluate(F.replace('__SET__',s),st);foto(f'{t} {i}')
    seq('reposo','vb.awake=0;vb.mv=0',4,8);seq('anda','vb.awake=1;vb.cd=9',8,2)
    pg.evaluate("()=>{const p=__g.w.p;vb.x=p.x-4.6;vb.z=p.z;vb.a=0;vb.cd=0;vb.tk=1}");seq('ataca','vb.awake=1',12,2)
    seq('golpe','vb.st=.2;vb.fl=.1;vb.w=0;vb.cd=9',4,1)
    pg.evaluate("()=>{__g.w.nodrop=1;__g.w.kill(vb,null)}");seq('muere','0',8,5)
    cv2.imwrite(f'/home/claude/bajamar/tools/out/vib_{OUT}.jpg',np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]))
shot.run('site/index.html',None,960,540,js,500)
