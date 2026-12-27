# Capturas de las misiones por fases en su momento clave: python3 misiones.py [n1,n2] -> out/m_*.png y /tmp/c.png con todas
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot,play2,cv2,numpy as np
Z=(sys.argv[1] if len(sys.argv)>1 else 'a1,n1,a2,n2,n3,a3').split(',');W,Hh=(660,360) if '--movil' in sys.argv else (844,390);I=[]
PRE="""()=>{const h=mk('rompe',5,[],'plate','anchor',[{s:'tajo',sup:[]},{s:'maremoto',sup:[]},null,null]);for(const s in h.eq){delete h.eq[s].v;h.eq[s].b=h.eq[s].b.replace(/2$/,'0')}h.asc=null;h.done={};h.qd={};h.qs={};h.way={a1:1};h.name='J';__g.st.heroes.push(h);__g.start(h);__g.ui.toast=()=>{};window.H=h;
window.zona=(z,s)=>import('./src/story.js').then(S=>{let q=s||77;Math.random=()=>{q=q*16807%2147483647;return q/2147483647};H.done={};H.qd={};__g.go({...S.ZONE[z]});const w=__g.w;w.nodrop=1;for(const m of w.mobs)if(!m.ms){m.dead=1;m.dt=9}document.querySelector('#big').innerHTML='';run(2)});
window.ir=(x,z)=>{const w=__g.w;w.p.x=x;w.p.z=z;for(let k=0;k<9;k++)w.ter.push(w.p,1);__g.R.cx=w.p.x;__g.R.cz=w.p.z;__g.R.env.t=0;run(2)};
window.vivo=(n,f)=>{const g=(w,I)=>{w.calm=0;w.p.life=w.C.life;w.p.inv=.3;I.mx=I.mz=0;f&&f(w,I)},R=__g.R,e=R.event,k=Math.min(n,9);if(n>k){R.event=function(a,w){if(['quitar','qobj','puerta'].includes(a.t))e.call(R,a,w)};stepOnly(n-k,g);R.event=e}run(k,g)};window.mata=()=>{for(const m of __g.w.mobs)if(!m.dead&&!m.boss){m.inv=0;__g.w.kill(m,null)}};
window.P=()=>__g.w.mis.find(m=>m.q.main);window.Q=()=>__g.w.mis.find(m=>!m.q.main)}"""
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);pg.evaluate(play2.SETUP.replace("h.zone=6;",""));pg.evaluate(PRE)
    def f(n,c):
        pg.evaluate(c if c.startswith('()') or c.startswith('async') else '()=>{'+c+'}');pg.evaluate("()=>{document.querySelector('#big').innerHTML=''}");pg.wait_for_timeout(120);p=f'/home/claude/bajamar/tools/out/m_{n}.png';pg.screenshot(path=p);im=cv2.imread(p);cv2.putText(im,n,(300,20),0,.6,(90,255,255),2);I.append(im);print(n,pg.evaluate("document.querySelector('#trk').innerText"))
    if 'a1' in Z:
        pg.evaluate("zona('a1')");f('a1_pregonero',"const m=P().meta();ir(m.x-1,m.z+4.5);vivo(30);const c=P().st.co;c.forEach(q=>__g.w.kill(q,null));vivo(70);__g.w.ev.length=0;P().st.tc=0;vivo(9)");f('a1_levanta',"vivo(36)")
        f('a1_colgado',"mata();const o=Q().st.L[Q().st.tr];ir(o.x+.4,o.z+2.6);vivo(3);__g.w.useObj(o);vivo(66)")
    if 'n1' in Z:
        pg.evaluate("zona('n1')");f('n1_torno',"const o=P().st.L[0];ir(o.x+1.2,o.z+1.9);__g.w.useObj(o);vivo(110)");f('n1_reja',"const p=P().st.pu;ir(p.x-p.nx*4,p.z-p.nz*4+1.5);vivo(4)");f('n1_abierta',"mata();P().st.L.forEach(o=>{o.gira=0;P().f.dur=0;P().usa(o)});vivo(20)")
        f('n1_cruzar',"mata();const o=P().st.o,M=P().st.M,r=M[M.length-2];ir(r.x,r.z);vivo(20);P().st.tp=0;vivo(29,(w,I)=>{I.mx=.3})");f('n1_torre',"const o=P().st.o;ir(o.x+.5,o.z+4.4);vivo(4)");f('n1_cae',"P().usa(P().st.o);vivo(26)")
    if 'a2' in Z:
        pg.evaluate("zona('a2')");f('a2_buscar',"const L=P().st.L,c={x:L.reduce((a,o)=>a+o.x,0)/L.length,z:L.reduce((a,o)=>a+o.z,0)/L.length};ir(c.x,c.z+1);vivo(3)");f('a2_fallo',"P().usa(P().st.L.find(o=>!o.bueno));vivo(40)");f('a2_mayoral',"mata();P().usa(P().st.L.find(o=>o.bueno));vivo(56)")
        f('a2_granero',"mata();const o=Q().st.L[0];ir(o.x+1,o.z+4.4);__g.w.useObj(o);vivo(100)")
    if 'n2' in Z:
        pg.evaluate("zona('n2')");f('n2_precinto',"const o=P().st.L[0];ir(o.x+1.6,o.z+3);vivo(3)");f('n2_fermin',"__g.w.useObj(P().st.L[0]);vivo(50)");f('n2_anda',"mata();vivo(60,(w,I)=>{const g=P().st.g;w.p.x=g.x+2;w.p.z=g.z+1.5;w.ter.push(w.p,1)})");f('n2_caido',"__g.w.golpeaP(P().st.g,9999);vivo(40)")
        f('n2_verja',"const g=P().st.g;g.ca=0;g.dead=0;g.hp=g.mx;const d=P().st.de;g.x=d.x;g.z=d.z;ir(d.x+2,d.z+2);vivo(90)");f('n2_evaristo',"mata();const g=Q().st.g;ir(g.x+1,g.z+2.4);vivo(4)");f('n2_elegir',"Q().st.g.f();run(30)");f('n2_perdon',"__g.ui.fns[0]();vivo(110)")
        pg.evaluate("zona('n2',91)");f('n2_cobrar',"const g=Q().st.g;ir(g.x+1,g.z+2.8);vivo(3);__g.w.elegir(Q(),1);vivo(48)")
    if 'n3' in Z:
        pg.evaluate("zona('n3')");f('n3_cuba',"const o=P().st.L[0];ir(o.x+1.4,o.z+2.8);vivo(3);__g.w.useObj(o);vivo(56)");f('n3_cirio',"mata();P().usa(P().st.L[1]);vivo(30);mata();const o=P().st.L[0];ir(o.x+1.5,o.z+2.6);vivo(3)");f('n3_noche',"__g.w.useObj(P().st.L[0]);__g.R.nk=1;vivo(150)");f('n3_mengua',"P().st.r=5.2;__g.R.lr=5.2;const c=P().st.c;ir(c.x+2.4,c.z+1.5);vivo(60)");f('n3_frio',"__g.R.lr=4;const c=P().st.c;P().st.r=4;ir(c.x+6.5,c.z+1);vivo(50)");f('n3_dia',"P().st.ola=99;mata();__g.R.nk=0;vivo(90)")
    if 'a3' in Z:
        pg.evaluate("zona('a3')");f('a3_sangre',"const h=P().st.h[0],o=h.st.o;ir(o.x+1,o.z+3.2);vivo(20)");f('a3_piedra',"const h=P().st.h[1],o=h.st.o;ir(o.x+1.5,o.z+2.6);vivo(66)");f('a3_velas',"mata();const h=P().st.h[2];ir(h.st.o.x+1,h.st.o.z+3);h.usa(h.st.L[0]);h.usa(h.st.L[1]);vivo(40)");f('a3_verja',"const p=P().st.pu;ir(p.x-p.nx*4,p.z-p.nz*4);vivo(3)")
        f('a3_jefe',"mata();const M=P();M.sigue();const b=__g.w.bossM;ir(b.x-1,b.z+6);vivo(60)")
    # acto II
    if 'a4' in Z:
        pg.evaluate("zona('a4')");f('a4_pena',"P().on=1;const o=P().st.L[0];ir(o.x+1,o.z+1.5);vivo(3)");f('a4_sube',"__g.w.marea.t=.1;const o=P().st.L[0];ir(o.x+6,o.z+4);vivo(80,(w,I)=>{w.p.inv=9})");f('a4_alta',"const o=P().st.L[0];ir(o.x+.5,o.z+1.5);vivo(95)")
        f('a4_jaula',"__g.w.marea.f='baja';__g.w.marea.k=0;__g.w.marea.t=99;mata();const o=Q().st.L[0];ir(o.x+1.5,o.z+2.4);vivo(5)");f('a4_marineros',"mata();Q().st.L.forEach(o=>Q().usa(o));Q().st.G.forEach((g,i)=>{g.x=__g.w.p.x+i*1.2-1;g.z=__g.w.p.z+1.4});vivo(50);mata();vivo(12,(w,I)=>{I.mx=.6})")
    if 'n4' in Z:
        pg.evaluate("zona('n4')");f('n4_entrada',"const r=__g.w.ter.rooms[1];ir(r.x,r.z);vivo(4)");f('n4_estrado',"const c=P().st.c;ir(c.x,c.z+1.5);vivo(4)");f('n4_puja',"vivo(60)");f('n4_rematante',"P().st.go=2;P().st.tg=.1;vivo(34)");f('n4_campana',"mata();vivo(4);P().st.ro=1;P().st.es=0;vivo(100)")
    if 'n5' in Z:
        pg.evaluate("zona('n5')");f('n5_noche',"P().on=1;const o=__g.w.obj.find(o=>o.sm),H=__g.w.haz;ir(o.x+1,o.z+3);H.a=Math.atan2(o.z-H.z,o.x-H.x);H.v=0;vivo(40)");f('n5_visto',"const H=__g.w.haz,p=__g.w.p;H.a=Math.atan2(p.z-H.z,p.x-H.x);vivo(20)");f('n5_faro',"mata();const o=P().st.o;ir(o.x+1,o.z+7);__g.w.haz.a=1.2;vivo(12)");f('n5_lente',"mata();if(P().f.k==='haz')P().sigue();P().usa(P().st.o);__g.R.hzk=1;const o=P().st.o;ir(o.x+2,o.z+4);vivo(80)")
    if 'a5' in Z:
        pg.evaluate("zona('a5')");f('a5_cubierta',"const c=P().st.c;ir(c.x-__g.w.cub.nx*4,c.z-__g.w.cub.nz*4);vivo(12);mata();vivo(20)");f('a5_fuego',"mata();const C=__g.w.cub;for(let k=0;k<300&&Math.abs(C.can.s)>.4;k++)vivo(1);P().usa(P().st.o);vivo(5)");f('a5_barricada',"mata();const p=P().st.pu;ir(p.x-p.nx*4,p.z-p.nz*4);vivo(3)");f('a5_abierta',"P().n=2;P().st.cd=0;P().w.cub.can.s=0;P().suma();vivo(12)");f('a5_partebarcas',"mata();const m=Q().st.L[0];ir(m.x+3,m.z+2);vivo(14)");f('a5_rastro',"const m=Q().st.L[0];m.inv=0;m.hp=m.mx*.3;vivo(8);mata();const o=Q().st.L[2];o&&ir(o.x+.5,o.z+2);vivo(6)")
    if 'n6' in Z:
        pg.evaluate("zona('n6')");f('n6_tinaja',"const o=P().st.L[0];ir(o.x+1.5,o.z+3.6);vivo(4)");f('n6_rota',"P().usa(P().st.L[0]);vivo(7)");f('n6_salados',"vivo(50)");f('n6_pelados',"for(const m of __g.w.mobs)if(m.cor>0&&!m.dead)__g.w.descorteza(m);vivo(8)");f('n6_calor',"mata();P().usa(P().st.L[1]);P().usa(P().st.L[2]);vivo(30);mata();__g.w.calor.t=.05;vivo(26)");f('n6_ultima',"mata();const g=P().st.g;ir(g.x+1,g.z+4);vivo(5)")
    if 'a6' in Z:
        pg.evaluate("zona('a6')");f('a6_compuerta',"const o=P().st.L[0];ir(o.x+1,o.z+3);__g.w.useObj(o);vivo(60)");f('a6_abierta',"P().st.L[0].pr=9;vivo(9)");f('a6_muro',"mata();const p=P().st.pu;ir(p.x-p.nx*4,p.z-p.nz*4);vivo(3)");f('a6_reina',"mata();P().sigue();const b=__g.w.bossM;ir(b.x-1,b.z+6);vivo(60)")
    # acto III
    if 'n7' in Z:
        pg.evaluate("zona('n7')");f('n7_lona',"const o=P().st.L[0];ir(o.x+1.5,o.z+4);__g.w.viento.Z[0].t=3.9;vivo(30)");f('n7_suelta',"P().usa(P().st.L[0]);vivo(75)")
        f('n7_rodillos',"mata();P().st.L.slice(1).forEach(o=>P().usa(o));const c=P().st.c;ir(c.x,c.z+2);P().st.to=99;vivo(6)");f('n7_racha',"const c=P().st.c,Z=P().st.Z;ir(c.x,c.z+1);P().on=1;P().st.to=0;vivo(20);const L=__g.w.mobs.filter(m=>!m.dead&&m.ms);L.forEach((m,i)=>{m.x=c.x+Math.cos(Z.a)*(1+i)-Math.sin(Z.a)*(i-1)*1.2;m.z=c.z+Math.sin(Z.a)*(1+i)+Math.cos(Z.a)*(i-1)*1.2;m.rise=0;m.awake=1});Z.t=3.9;vivo(26)")
        f('n7_maestro',"P().n=7;P().suma();vivo(30);const m=P().st.m;m.x=__g.w.p.x+2.2;m.z=__g.w.p.z-1;m.rise=0;m.cd=0;for(let k=0;k<60&&!(m.w>0&&m.w<m.wm*.35);k++)vivo(1)");f('n7_balas',"mata();vivo(5);const p=__g.w.obj.find(o=>/^q_balas/.test(o.k));const M=__g.w.ter.rooms.filter(r=>!r.side),r=M[M.length-2],d=Math.hypot(r.x-p.x,r.z-p.z);ir(p.x+(r.x-p.x)/d*4,p.z+(r.z-p.z)/d*4+1);vivo(3)")
    if 'n8' in Z:
        pg.evaluate("zona('n8')");f('n8_gnomon',"const c=P().st.c;ir(c.x-3.5,c.z+3.6);__g.w.calm=1;run(3)");f('n8_arranca',"const c=P().st.c;vivo(9)");f('n8_sigue',"const p=__g.w.p;vivo(150,(w,I)=>{w.p.inv=9;I.mx=.9;I.mz=-.1})")
        f('n8_sello',"mata();const o=P().st.L[0];ir(o.x+.6,o.z+2);P().usa(o);vivo(6)");f('n8_golpe',"const o=P().st.L[0];ir(o.x+4.5,o.z+3.5);const E=__g.w.eco;E.T=E.T.filter(q=>Math.hypot(q.x-o.x,q.z-o.z)<4);vivo(400,(w,I)=>{});".replace('400','108'))
        f('n8_enemigos',"mata();const c=P().st.c;ir(c.x+4,c.z+3);P().salen(__g.w.p,['sombra','hermana','marmol','marmol'],3,4.5);vivo(100)")
        f('n8_puerta',"mata();const p=P().st.pu;ir(p.x-p.nx*4.5,p.z-p.nz*4.5+1);vivo(3)");f('n8_duelo',"mata();P().n=2;P().suma();const m=P().st.m;ir(m.x-2,m.z+2.6);vivo(40)")
        f('n8_anda',"mata();vivo(20);__g.R.hr=.999;vivo(6)")
    if 'n9' in Z:
        pg.evaluate("zona('n9')");f('n9_yo',"const o=P().st.L[0].o;ir(o.x-3,o.z+3.6);P().on=1;__g.w.torm.t=1.75;vivo(42,(w,I)=>{w.p.inv=0})");f('n9_cae',"__g.w.torm.t=.05;vivo(4)");f('n9_sube',"const o=P().st.L[0].o;ir(o.x+1.2,o.z+2.4);P().usa(o);vivo(40)")
        f('n9_mastil',"mata();const o=P().st.L[0].o;o.h=o.hh=1;ir(o.x+3.6,o.z+3);__g.w.torm.t=.05;__g.w.torm.b=null;__g.w.torm.t=.6;vivo(20)");f('n9_llena',"vivo(16)");f('n9_varios',"mata();const S=P().st.L[2];ir(S.o.x+1,S.o.z+5);vivo(6)")
        f('n9_enemigos',"mata();const c=P().st.L[1].c;ir(c.x,c.z+2);P().salen(__g.w.p,['sacristan','sacristan','carnero','hermana'],3,4.5);vivo(92)");f('n9_puerta',"mata();const p=P().st.pu;ir(p.x-p.nx*4.5,p.z-p.nz*4.5+1);vivo(3)");f('n9_abierta',"P().n=2;P().suma();vivo(9)")
        f('n9_capellan',"const S=P().st,m=S.m;m.dead=0;m.hp=m.mx;S.hp=m.hp;ir(m.x-2.5,m.z+3);m.awake=1;m.rayos=3;__g.w.torm.t=9;m.cd=0;for(let k=0;k<70&&!(m.w>0&&m.w<m.wm*.6);k++)vivo(1)");f('n9_traga',"const S=P().st;__g.w.torm.b=null;__g.w.torm.t=.6;S.m.hp=S.m.mx;vivo(20)");f('n9_suelta',"const S=P().st,o=S.P[0];o.h=o.hh=1;S.m.x=o.x+3;S.m.z=o.z+1.5;ir(o.x+1,o.z+5);__g.w.torm.t=.6;__g.w.torm.b=null;vivo(20)")
        f('n9_escampa',"const S=P().st;S.m.rayos=0;mata();vivo(20);__g.R.esc=.995;mata();vivo(8)")
    if 'a8' in Z:
        pg.evaluate("zona('a8')");f('a8_hueso',"const o=P().st.L[0];ir(o.x+1.4,o.z+2.4);vivo(4)");f('a8_carga',"const o=P().st.L[0];P().usa(o);vivo(40,(w,I)=>{I.mx=.7;I.mz=.2})");f('a8_mazazo',"mata();P().salen(__g.w.p,['ahogado','ahogado','rapero'],1.8,2.4);vivo(36);__g.w.p.act=null;vivo(16,(w,I)=>{I.held[0]=1})")
        f('a8_dormido',"mata();const G=__g.w.gig;ir(G.x+1,G.z+6);vivo(6)");f('a8_encaja',"P().usa(__g.w.gig.o);vivo(24)");f('a8_mandi',"mata();const o=P().st.L[2];ir(o.x+1,o.z+2);P().usa(o);vivo(20,(w,I)=>{I.mx=-.5});mata()")
        f('a8_despierta',"const G=__g.w.gig;__g.w.p.hueso={i:2};P().usa(G.o);__g.w.p.hueso={i:1};ir(G.x-1,G.z+6);P().usa(G.o);vivo(75)");f('a8_alza',"const G=__g.w.gig;P().st.to=99;P().salen(P().st.c,['ahogado','coralino','ahogado','rapero'],1.5,3);vivo(36);G.b=null;P().st.tb=0;vivo(20)");f('a8_barre',"vivo(9)")
        f('a8_paga',"mata();P().st.ola=9;vivo(40)");f('a8_marcha',"mata();const m=P();m.elige(m.f,1);vivo(48)");f('a8_paso',"mata();const p=__g.w.obj.find(o=>/^q_derrumbe/.test(o.k));const M=__g.w.ter.rooms.filter(r=>!r.side),r=M[M.length-2],d=Math.hypot(r.x-p.x,r.z-p.z);ir(p.x+(r.x-p.x)/d*5,p.z+(r.z-p.z)/d*5+1);vivo(3)")
        pg.evaluate("zona('a8')");f('a8_arbol',"const o=Q().st.o;ir(o.x+Math.cos(Q().st.a)*2.5,o.z+Math.sin(Q().st.a)*2.5);vivo(4)");f('a8_tala',"Q().usa(Q().st.o);vivo(70);");f('a8_raiz',"mata();Q().st.tr=0;vivo(33)");f('a8_corte',"mata();Q().st.ta=1;Q().st.pr=3.4;vivo(8)");f('a8_talado',"mata();Q().n=2;Q().st.ta=1;Q().st.pr=3.4;const o=Q().st.o;ir(o.x+Math.cos(Q().st.a)*2.5,o.z+Math.sin(Q().st.a)*2.5);vivo(10)")
    if 'a7' in Z:
        pg.evaluate("zona('a7')");f('a7_estatua',"const o=Q().st.L[0];ir(o.x+1.4,o.z+2.2);Q().usa(o);vivo(40)");f('a7_centinela',"mata();Q().st.L[0].pr=3.7;vivo(50)")
        f('a7_coloso',"mata();const m=P().st.m;m.dead=0;m.hp=m.mx;m.nomuere=1;ir(m.x-2.5,m.z+4);m.awake=1;vivo(30)");f('a7_lanza',"const m=P().st.m;ir(m.x-5,m.z+4);P().st.tp=0;vivo(20)");f('a7_rodilla',"const m=P().st.m;m.hp=1;vivo(20)");f('a7_tramo',"const p=P().st.pu;ir(p.x-p.nx*4.5,p.z-p.nz*4.5+1);vivo(3)")
        f('a7_cae',"const S=P().st,m=S.m;S.tr=0;m.inv=0;m.x=S.pie.x+2;m.z=S.pie.z-1;m.hp=1;vivo(23)");f('a7_puente',"vivo(60)")
    if 'a9' in Z:
        pg.evaluate("zona('a9')");f('a9_ala',"const o=P().st.L[0];ir(o.x+1.2,o.z+2.8);vivo(4)");f('a9_vuela',"mata();P().on=1;P().st.tv=0;vivo(36)");f('a9_brasas',"vivo(13)");f('a9_rompe',"const o=P().st.L[0];ir(o.x+1,o.z+2.4);P().usa(o);o.pr=3.1;vivo(8)")
        f('a9_espada',"mata();const o=P().st.L[1];ir(o.x+1.2,o.z+2.8);vivo(4)");f('a9_aureola',"const o=P().st.L[2];ir(o.x+1.2,o.z+2.8);vivo(4)");f('a9_rosal',"const p=P().st.pu;ir(p.x-p.nx*4.5,p.z-p.nz*4.5+1);vivo(3)");f('a9_abierto',"const o=P().st.L[2];ir(o.x+1,o.z+2.4);P().usa(o);o.pr=3.1;vivo(4);const p=__g.w.obj.find(o=>/^q_rosal/.test(o.k));const M=__g.w.ter.rooms.filter(r=>!r.side),r=M[M.length-2],d=Math.hypot(r.x-p.x,r.z-p.z);ir(p.x+(r.x-p.x)/d*4.5,p.z+(r.z-p.z)/d*4.5+1);vivo(3)")
        f('a9_jefe',"mata();const b=__g.w.bossM;ir(b.x-1,b.z+6);vivo(60)")
    while len(I)%3:I.append(I[0]*0)
    cv2.imwrite('/tmp/c.png',np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]))
shot.run('site/index.html',None,W,Hh,js,500)
