import sys,glob,os
sys.path.insert(0,'/home/claude/bajamar/tools')
from glb import *
D='/home/claude/dl/an/m2m/static/assets/human/'
g=Glb(D+'skeleton.glb');print(g.name)
for f in sorted(glob.glob(D+'animations/*.glb')):
    g=Glb(f);a=g.j.get('animations',[])
    print(os.path.basename(f)[:-4],len(g.nodes),[(x['name'],round(max(g.j['accessors'][s['input']]['max'][0] for s in x['samplers']),2)) for x in a])
