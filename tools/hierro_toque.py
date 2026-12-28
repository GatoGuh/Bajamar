# Prueba táctil de toda la interfaz: en cada pantalla, que cada botón mida 44 px y nada lo tape ni se corte su texto; y arrastres, ficha y equipar con el dedo. En horizontal y con el móvil en vertical.
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import play2,hierro as Z
from playwright.sync_api import sync_playwright
MID="""()=>{const L=[],r2=__g.rot,M=document.querySelector('#modal'),cub=!M.hidden&&!M.classList.contains('lado');for(const b of document.querySelectorAll('#hud:not([hidden]) button,#panel:not([hidden]) button,#modal:not([hidden]) :is(button,select)')){if(!b.offsetParent||cub&&!b.closest('#modal'))continue;const o=getComputedStyle(b);if(o.pointerEvents=='none'||b.disabled||o.visibility=='hidden')continue;const r=b.getBoundingClientRect(),w=r2?r.height:r.width,h=r2?r.width:r.height,x=r.x+r.width/2,y=r.y+r.height/2,n=(b.getAttribute('aria-label')||b.textContent).trim().slice(0,22);if(Math.min(w,h)<43.8)L.push('PEQUEÑO '+n+' '+Math.round(w)+'x'+Math.round(h));const S=b.closest('[data-sc],.cuh');if(S){const s=S.getBoundingClientRect();if(x<s.x+4||y<s.y+4||x>s.right-4||y>s.bottom-4)continue}if(x<0||y<0||x>innerWidth||y>innerHeight){L.push('FUERA '+n);continue}const t=document.elementFromPoint(x,y);if(!t||!b.contains(t))L.push('TAPADO '+n+' por '+(t?.className||t?.id))}
for(const e of document.querySelectorAll('#panel:not([hidden]) :is(b,small,em,span,h2,h3),#modal:not([hidden]) :is(b,small,em,span,h2,h3)'))if(e.offsetParent&&e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!='inline')L.push('CORTADO '+e.textContent.slice(0,24));for(const e of document.querySelectorAll('#panel *,#modal *')){const f=getComputedStyle(e).fontSize;if(e.childNodes.length&&[...e.childNodes].some(n=>n.nodeType==3&&n.data.trim())&&parseFloat(f)<12)L.push('LETRA '+f+' '+e.textContent.slice(0,20))}return [...new Set(L)]}"""
U=Z.srv();mal=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for W,H in((660,360),(844,390),(360,660)):
        c=b.new_context(viewport={'width':W,'height':H},has_touch=True,is_mobile=True,service_workers='block');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U);g.wait_for_function("window.__g&&__g.R.icons&&__g.menu",timeout=90000);g.evaluate(play2.SETUP);g.evaluate("async c=>{const V=await import('./src/save.js');__g.st=V.importCode(c);__g.start(__g.st.heroes[0]);run(4)}",Z.COD);cd=c.new_cdp_session(g);rot=H>W;print('==',W,H)
        def mira(n):
            global mal
            L=g.evaluate(MID);mal+=len(L)
            if L: print('  ',n,L[:8])
        T=lambda t,q=None:cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':q[0],'y':q[1],'id':1}] if q else []})
        def tap(s): r=g.evaluate("s=>{const e=document.querySelector(s),r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}",s);T('touchStart',r);T('touchEnd');g.wait_for_timeout(250);g.evaluate("run(2)")
        g.evaluate(Z.J['hud'].replace('LIM',Z.LIM));mira('hud');tap('#bmenu');g.wait_for_timeout(300);print('  equipo',g.evaluate("__g.ui.tab"));mira('equipo')
        r=g.evaluate("()=>{const r=document.querySelector('.bal').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]}")
        for k in range(0,130,10):
            dx,dy=(-k,0)
            if rot: dx,dy=-dy,dx
            T('touchStart' if k==0 else 'touchMove',(r[0]+dx,r[1]+dy));g.wait_for_timeout(16)
        T('touchEnd');g.wait_for_timeout(400);print('  arrastre',g.evaluate("(()=>{const e=document.querySelector('.bal'),s=e.scrollLeft;e.scrollLeft=0;return [s,document.querySelector('#modal').hidden]})()"));g.wait_for_timeout(200)
        tap('.ob:nth-child(3)');g.wait_for_timeout(300);print('  ficha',g.evaluate("__g.ui.cur?.it.u===__g.h.inv[2].u"));mira('ficha');u=g.evaluate("__g.h.inv[2].u")
        tap('.ob:nth-child(4)');print('  otra sin cerrar',g.evaluate("__g.ui.cur?.it.u===__g.h.inv[3].u"));tap('.ob:nth-child(3)');tap('[data-a=equip]');print('  equipado',g.evaluate("u=>Object.values(__g.h.eq).some(e=>e?.u===u)",u),'ficha cerrada',g.evaluate("document.querySelector('#modal').hidden"));tap('#panel [data-a=close]');print('  cierra',g.evaluate("[__g.ui.tab,__g.R.mode]"))
        for t in Z.J:
            if t in('hud','jefe','menu'): continue
            g.evaluate(Z.J[t].replace('LIM',Z.LIM));g.wait_for_timeout(260);mira(t)
        print('  errores',er[:3]);c.close()
    b.close();print('BIEN' if not mal else f'{mal} avisos')
