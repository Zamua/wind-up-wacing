# OVER THE STREET: out of your window, over the road, through the neighbour's dining room and home along the phone wires.
# The road is in course_street.py, what stands there in street_art.py, houses, lamps and parked cars in crossing.py, textures from tex3.py and art3.py.
import sys, os; sys.path[:0]=['/home/user/race','/home/user/race/game/bake']
from common import *; from course_street import *
s=Room('street',(-320,320,-128,128,330)); r=s.rng; A=s.ART
s.course([[*RUN]])
# a whole street is a lot to draw: plain boxes across the road, simple edges near by, round things only as round as they are big
box0,lathe0=s.box,s.lathe
def box(c,d,m,col='wood',bev=.3,rot=(0,0,0),lm='near',seg=1): return box0(c,d,m,col,0 if lm=='far' else bev,rot,lm,seg)
def lathe(c,prof,m,col=None,n=48,lm='near',scale=None): return lathe0(c,prof,m,col,min(n,10 if lm=='far' else int(12+3.2*max(abs(r) for r,z in prof))),lm,scale)
s.box,s.lathe=box,lathe
exec(open('/home/user/race/game/bake/street_art.py').read())
if __name__=='__main__':
    if os.environ.get('LOOK'): [look(s,f'/tmp/look{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(0,10,168),2048,4096,2048,96)
