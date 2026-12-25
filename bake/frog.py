# The frog at the pond, twice: sitting, and stretched out in the middle of a leap. life/frogs.js shows one or the other.
# python3 frog.py writes public/data/park_frog.bin and .json.
from beasts import *
def frog():
    s=Beast('park_frog'); G,B,Y,D='#44591f','#b9b184','#5e6f28','#26330f'; mir=((-1,'R'),(1,'L')); s.bone('sit',(0,0,0)); s.bone('leap',(0,0,0)); s.bone('lids',(0,0,0)); s.bone('throat',(1.0,0,1.05))
    def eyes(o,b):
        for sg,_ in mir: e=np.array(o)+(0,sg*.62,0); s.ball(e,.34,'#c9962a',b,.05,0,(1,1,1),12,8); s.ball(e+(.12,sg*.17,.02),.24,'#0c0806',b,.05,2,(1.05,1,.62),10,7)
    # sitting: high in front, folded behind
    P=[(cap((-1.4,0,.95),(.9,0,1.75),.95,.92),G,'sit'),(ell((.2,0,.95),(1.6,1.0,.75),(0,-.30,0)),B,'sit'),(ell((1.35,0,1.85),(1.05,1.02,.62),(0,-.10,0)),G,'sit'),(ell((1.35,0,1.52),(.92,.92,.42)),B,'sit',.2)]
    for sg,_ in mir: P+=[(ell((1.25,sg*.62,2.30),(.42,.38,.40)),Y,'sit',.2),(cap((-1.5,sg*.75,1.0),(.25,sg*1.45,.85),.62,.40),G,'sit',.3),(cap((.25,sg*1.45,.78),(-1.4,sg*1.35,.32),.34,.24),Y,'sit',.15),(cap((-1.4,sg*1.35,.24),(.25,sg*1.75,.14),.22,.16),G,'sit',.12),(cap((.9,sg*.75,1.15),(1.0,sg*1.15,.55),.32,.24),G,'sit',.2),(cap((1.0,sg*1.15,.55),(1.15,sg*1.0,.14),.22,.17),Y,'sit',.12)]+[(cap((1.15,sg*1.0,.14),(1.15+.5*math.cos(a),sg*1.0+.5*math.sin(a),.09),.12,.09),Y,'sit',.06) for a in(-.7,0,.7)]+[(cap((.2,sg*1.75,.13),(.2+.55*math.cos(a),sg*1.75+.55*math.sin(a),.09),.13,.09),Y,'sit',.06) for a in(-.5,.05,.6)]
    def spots(g,i):
        v,t,N,C,W=g; k=np.sin(v[:,0]*3.1+1)*np.sin(v[:,1]*3.4+v[:,0])>.42; top=N[:,2]>.15; s.C[i]=np.where((k&top)[:,None],rgb(D),C)
    spots(s.grow(P,.20,.35,.28,2,.4,.12),0); eyes((1.28,0,2.34),'sit')
    s.grow([(ell((1.45,0,1.34),(.62,.66,.36)),'#ebe6b4','throat')],.2,.3,.3,2,.4); n=len(s.V); P=[(cap((-1.5,0,2.0),(1.2,0,2.2),.72,.88),G,'leap'),(ell((.1,0,1.75),(1.7,.80,.52)),B,'leap'),(ell((1.7,0,2.3),(1.05,1.0,.58),(0,.06,0)),G,'leap'),(ell((1.7,0,2.0),(.92,.9,.38)),B,'leap',.2)]
    for sg,_ in mir: P+=[(ell((1.6,sg*.62,2.72),(.42,.38,.38)),Y,'leap',.2),(cap((-1.6,sg*.45,1.95),(-3.2,sg*.95,1.75),.50,.34),G,'leap',.3),(cap((-3.2,sg*.95,1.75),(-4.9,sg*.62,1.55),.32,.20),Y,'leap',.15),(cap((-4.9,sg*.62,1.55),(-6.2,sg*.8,1.30),.19,.13),G,'leap',.12),(cap((1.0,sg*.75,1.85),(.1,sg*1.1,1.45),.28,.2),G,'leap',.2),(cap((.1,sg*1.1,1.45),(-.7,sg*1.0,1.35),.18,.13),Y,'leap',.12)]+[(cap((-6.2,sg*.8,1.30),(-6.2-.7*math.cos(a),sg*.8+.7*math.sin(a),1.2),.12,.08),Y,'leap',.06) for a in(-.4,0,.4)]
    spots(s.grow(P,.22,.35,.28,2,.4,.12),n); eyes((1.63,0,2.76),'leap'); s.write()
if __name__=='__main__': frog()
