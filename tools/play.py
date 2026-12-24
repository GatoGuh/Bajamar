import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot
def js(pg):
    pg.wait_for_function("window.__g&&__g.w&&__g.R.icons",timeout=90000);pg.wait_for_timeout(2500);pg.screenshot(path='/tmp/s1.png')
    pg.evaluate("__g.loop=()=>{}")
    pg.click('#new');pg.evaluate("__g.step(.05);for(let i=0;i<30;i++)__g.R.fade=1;__g.step(.016)");pg.screenshot(path='/tmp/s2.png')
    pg.click('[data-c=arpon]');pg.evaluate("__g.R.fade=1;__g.step(.05)");pg.click('[data-c=go]')
    pg.evaluate("__g.R.fade=1;for(let i=0;i<20;i++){__g.inp.held[0]=1;__g.step(.05)}");pg.screenshot(path='/tmp/s3.png')
shot.run('site/index.html',None,844,390,js,1000)
