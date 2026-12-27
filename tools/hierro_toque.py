# Prueba táctil de la interfaz nueva: tamaño de cada botón (44 px), que nada lo tape, arrastres y equipar con el dedo. En horizontal y con el móvil en vertical.
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import play2,hierro_srv as Z
from playwright.sync_api import sync_playwright
MID="""()=>{const L=[],r2=__g.rot;for(const b of document.querySelectorAll('#hud:not([hidden]) button,#panel:not([hidden]) button,#modal:not([hidden]) button')){if(!b.offsetParent||b.closest('#modal[hidden]'))continue;const o=getComputedStyle(b);if(o.pointerEvents=='none'||!document.querySelector('#modal').hidden&&!b.closest('#modal')&&!document.querySelector('#modal').classList.contains('hA')||b.closest('.ab')&&parseFloat(o.opacity)==0)continue;const r=b.getBoundingClientRect(),w=r2?r.height:r.width,h=r2?r.width:r.height,x=r.x+r.width/2,y=r.y+r.height/2;if(x<0||y<0||x>innerWidth||y>innerHeight)continue;const t=document.elementFromPoint(x,y),n=(b.getAttribute('aria-label')||b.textContent).trim().slice(0,22),ro=o.clipPath!='none'?w/1.41421:0;if(Math.min(ro||w,ro||h)<43.8)L.push('PEQUEÑO '+n+' '+Math.round(w)+'x'+Math.round(h));if(!t||!b.contains(t)){if(!(b.closest('.bal')))L.push('TAPADO '+n+' por '+(t?.className||t?.id))}}return L}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for v in('a','b'):
        for W,H in((660,360),(844,390),(360,660)):
            c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,service_workers='block');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(Z.U+'?ui='+v);g.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);g.evaluate(play2.SETUP);g.evaluate("async c=>{const V=await import('./src/save.js');__g.st=V.importCode(c);__g.start(__g.st.heroes[0]);__g.go({...D.ACT[2],id:'q'});run(4)}",Z.COD);cd=c.new_cdp_session(g);rot=H>W
            P=lambda x,y:(W-y,x) if rot else (x,y);T=lambda t,q=None:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':q[0],'y':q[1],'id':1}] if q else []})
            def tap(s): r=g.evaluate("s=>{const e=document.querySelector(s),r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}",s);T('touchStart',r);T('touchEnd');g.wait_for_timeout(250);g.evaluate("run(2)")
            print(v,W,H,'HUD',g.evaluate(MID));tap('#bmenu');g.wait_for_timeout(300);print('  equipo',g.evaluate("__g.ui.tab"),g.evaluate(MID))
            r=g.evaluate("()=>{const r=document.querySelector('.bal').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
            for k in range(0,130,10):
                dx,dy=(-k,0) if v=='a' else (0,-k)
                if rot: dx,dy=-dy,dx
                T('touchStart' if k==0 else 'touchMove',(r[0]+dx,r[1]+dy));g.wait_for_timeout(16)
            T('touchEnd');g.wait_for_timeout(400);print('  arrastre',g.evaluate("(()=>{const e=document.querySelector('.bal');const s=[e.scrollLeft,e.scrollTop];e.scrollLeft=e.scrollTop=0;return [s,document.querySelector('#modal').hidden]})()"));g.wait_for_timeout(200)
            tap('.ob:nth-child(3)');g.wait_for_timeout(300);print('  ficha',g.evaluate("[__g.ui.cur?.it.u===__g.h.inv[2].u,document.querySelector('.cu2').scrollHeight-document.querySelector('.cu2').clientHeight]"),g.evaluate(MID));u=g.evaluate("__g.h.inv[2].u")
            if v=='a': tap('.ob:nth-child(4)');print('  otra sin cerrar',g.evaluate("__g.ui.cur?.it.u===__g.h.inv[3].u"));tap('.ob:nth-child(3)')
            tap('[data-a=equip]');print('  equipado',g.evaluate("u=>Object.values(__g.h.eq).some(e=>e?.u===u)",u),'modal cerrado',g.evaluate("document.querySelector('#modal').hidden"))
            tap('#panel [data-a=filtro]');print('  filtro viejo',g.evaluate("!!document.querySelector('#modal .fil')&&document.querySelector('#modal').className"));g.evaluate("__g.ui.mclose()")
            tap('#panel [data-v=sk]');print('  a habilidades',g.evaluate("[__g.ui.tab,document.querySelector('#panel').className,__g.R.mode]"));tap('#panel [data-a=close]');print('  cierra',g.evaluate("[__g.ui.tab,__g.R.mode,__g.R.nk]"),er[:3]);c.close()
    b.close()
