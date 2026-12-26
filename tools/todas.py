# Construye todos los decorados en todos los biomas y dice cuáles fallan: python3 todas.py
import sys;sys.path.insert(0,'/home/claude/bajamar/tools')
import shot
def js(p): p.wait_for_function('window.done',timeout=280000);print(p.evaluate('window.done'))
shot.run('tools/todas.html',None,400,300,js,300)
