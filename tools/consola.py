# Genera ui/cons.webp, ui/ring.webp y ui/mring.webp: python3 consola.py
import sys,base64,io,math;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot
from PIL import Image,ImageDraw,ImageFilter,ImageChops
U='/home/claude/bajamar/site/ui/';src=open('/home/claude/bajamar/tools/consola.js').read()
def js(pg):
    pg.wait_for_function("window.__g&&__g.R.icons",timeout=90000)
    base=pg.evaluate("document.baseURI").rsplit("/",1)[0]+"/";s=src.replace("'./lib/","'"+base+"lib/").replace("'./src/","'"+base+"src/")
    o=pg.evaluate("async s=>{const u=URL.createObjectURL(new Blob([s],{type:'text/javascript'}));const m=await import(u);__g.loop=()=>{};return m.piezas(__g.R.R)}",s)
    for k,v in o.items():
        im=Image.open(io.BytesIO(base64.b64decode(v.split(',')[1]))).convert('RGBA');im=im.resize((im.width//2,im.height//2),Image.LANCZOS)
        if k=='cons': im=vidrio(im)
        im.save(U+k+'.webp',quality=90,method=6);im.save('/tmp/'+k+'.png');print(k,im.size)
def vidrio(im):
    K=4;W,H=im.size;out=Image.new('RGBA',(W,H))
    for sx in (-1,1):
        cx,cy,r=(170+sx*123)*K,H-(45+2)*K,35*K
        disc=Image.new('L',(W,H));ImageDraw.Draw(disc).ellipse([cx-r,cy-r,cx+r,cy+r],fill=255)
        # sombra interior del cristal
        inn=Image.new('L',(W,H));ImageDraw.Draw(inn).ellipse([cx-r*.80,cy-r*.84,cx+r*.80,cy+r*.76],fill=255);inn=ImageChops.multiply(ImageChops.invert(inn.filter(ImageFilter.GaussianBlur(r*.13))),disc)
        out.alpha_composite(Image.merge('RGBA',[Image.new('L',(W,H),v) for v in (4,2,2)]+[inn.point(lambda v:int(v*.80))]))
        def luz(f,blur,al,c):
            m=Image.new('L',(W,H));f(ImageDraw.Draw(m));m=ImageChops.multiply(m.filter(ImageFilter.GaussianBlur(blur)),disc);out.alpha_composite(Image.merge('RGBA',[Image.new('L',(W,H),v) for v in c]+[m.point(lambda v:int(v*al))]))
        # reflejo de ventana arriba a la izquierda, contraluz abajo a la derecha y brillo puntual
        def ven(d):
            d.pieslice([cx-r*.86,cy-r*.86,cx+r*.86,cy+r*.86],204,262,fill=255);d.ellipse([cx-r*.60,cy-r*.58,cx+r*1.02,cy+r*1.04],fill=0)
        luz(ven,r*.075,.34,(255,246,230))
        def con(d):
            d.pieslice([cx-r*.95,cy-r*.95,cx+r*.95,cy+r*.95],18,92,fill=255);d.ellipse([cx-r*1.02,cy-r*1.02,cx+r*.84,cy+r*.84],fill=0)
        luz(con,r*.05,.42,(255,206,150))
        luz(lambda d:d.ellipse([cx-r*.50,cy-r*.60,cx-r*.30,cy-r*.46],fill=255),r*.03,.85,(255,255,255))
    # sombra suave del hierro sobre el cristal
    a=im.split()[3];sh=a.transform(a.size,Image.AFFINE,(1,0,-3,0,1,-7)).filter(ImageFilter.GaussianBlur(7));out.alpha_composite(Image.merge('RGBA',[Image.new('L',(W,H),0)]*3+[sh.point(lambda v:int(v*.6))]));out.alpha_composite(im);return out
shot.run('site/index.html',None,400,300,js,800)
