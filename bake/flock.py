# Who lives on the farm: sheep, a hen, and a cow who wants to know what you taste like. Soft bodies with bones, made as in beasts.py. python3 bake/flock.py [name ...] writes public/data/farm_<name>.bin and .json
# Own frame: looks along +x, z is up, right is -y. 1 unit = 1.75 cm
from beasts import *
def sheep():      # 62 long, 40 high at the back, more wool than sheep
    s=Beast('farm_sheep'); W,W2,F,L='#efe2c6','#d8c6a2','#3a2f28','#2c241f'; q=np.random.RandomState(3); s.bone('body',(0,0,25)); s.bone('neck',(17,0,32)); s.bone('head',(25,0,38)); s.bone('jaw',(31,0,33.6)); s.bone('tail',(-24,0,27))
    for sg,n in((-1,'R'),(1,'L')): s.bone('ear'+n,(23.5,sg*4,41)); s.bone('fore'+n,(12,sg*6.4,16)); s.bone('hind'+n,(-13,sg*6.4,16)); s.bone('eye'+n,(28.6,sg*3.5,40))
    P=[(ell((0,0,27),(21.5,13.2,12.6)),W,'body'),(ell((-9,0,28),(14,13.4,12.8)),W,'body'),(ell((13,0,29.5),(11,10.5,11)),W,'neck')]
    for i in range(130):
        t=q.uniform(0,2*math.pi); u=q.uniform(-1,1); v=math.sqrt(1-u*u); n=np.array((u,v*math.cos(t),v*math.sin(t)))
        if n[2]<-.55: continue
        c=np.array((-2,0,27.4))+n*np.array((21,12.2,11.8)); P.append((ell(c,(4.2,4.2,4.2)*q.uniform(.75,1.15,3)),(W,W,W2)[i%3],'neck' if c[0]>12 else 'body',1.1))
    P+=[(ell((22,0,45.5),(4.4,4.2,3.4)),W,'head',.8),(cap((17,0,32),(23,0,38),7.4,5.2),W,'neck',2.)]+[(ell((-24.5,0,24),(3,3,5.6)),W2,'tail',1.)]
    g=s.grow(P,1.7,2.2,.95,1,3.2,1.2)
    P=[(ell((25.5,0,39.5),(5.2,4.3,4.6)),F,'head'),(cap((27,0,38),(34,0,33.6),4.0,2.7),F,'head',1.6),(cap((28,0,35),(33.4,0,31.8),2.4,1.7),'#4a3c33','jaw',.8),(ell((36,0,33.8),(1.2,1.9,1.2)),'#6a4a42','head',.5)]
    for sg,n in((-1,'R'),(1,'L')):
        P+=[(cap((23.5,sg*3.6,41.4),(21.6,sg*11.4,39.2),1.7,1.3),F,'ear'+n,.7),(ell((22.2,sg*8.6,39.9),(2.0,3.6,.9)),'#5a463c','ear'+n,.5)]
        for x,b in((12,'fore'),(-13,'hind')): P+=[(cap((x*.8,sg*5.8,17),(x+.4,sg*6.6,4),2.7,2.0),F,b+n,.6),(cap((x+.4,sg*6.6,3.4),(x+1.4,sg*6.6,1.6),2.3,2.4),L,b+n,.4)]
    s.grow(P,.85,1.0,.7,2,1.4,.4)
    for sg,n in((-1,'R'),(1,'L')): s.ball((28.4,sg*3.35,40.2),1.25,'#d9a441','eye'+n,.05,2); s.ball((29.1,sg*3.95,40.3),.82,'#0c0806','eye'+n,.03,2,(1.3,.8,.6),8,6)
    s.write()
def hen():      # 26 high
    s=Beast('farm_hen'); B,B2,T='#b4572a','#7c3416','#2c3a34'; s.bone('body',(0,0,11)); s.bone('neck',(5,0,15)); s.bone('head',(7.5,0,21.5)); s.bone('tail',(-8,0,15))
    for sg,n in((-1,'R'),(1,'L')): s.bone('wing'+n,(2.5,sg*5.4,14)); s.bone('leg'+n,(0,sg*2.6,7)); s.bone('foot'+n,(.4,sg*2.6,1)); s.bone('eye'+n,(8.8,sg*1.8,22.2))
    P=[(ell((0,0,12),(9.2,6.2,6.8),(0,-.18,0)),B,'body'),(ell((4.4,0,11.4),(5.4,5.0,5.6)),'#c9713a','body'),(cap((5,0,14),(7.2,0,20.5),4.2,2.6),'#d08a48','neck',1.2),(ell((7.6,0,21.6),(2.7,2.3,2.5)),'#c9713a','head',.7)]+[(cap((-6.5,y*.5,14),(-12.5+abs(y)*.5,y*1.3,21-abs(y)*1.2),2.2,1.3),(T,B2,T,B2,T)[i],'tail',.8) for i,y in enumerate((-2,-1,0,1,2))]
    P+=[(ell((9.0,sg*.0,24.2+0*sg),(.1,.1,.1)),None,None) for sg in()]+[(ell((6.6+i*1.2,0,24.2+(.5,.9,.2)[i]),(.8,.42,1.15)),'#c8211a','head',.25) for i in range(3)]+[(ell((9.4,sg*.7,19.0),(.5,.4,1.1)),'#c8211a','head',.2) for sg in(1,-1)]+[(cap((9.8,0,21.6),(12.0,0,20.9),.85,.2),'#e0a02c','head',.15)]
    for sg,n in((-1,'R'),(1,'L')): P+=[(ell((-1.2,sg*5.9,13),(6.0,1.3,4.2),(0,.25,0)),B2,'wing'+n,.5),(ell((-4.4,sg*6.0,12.2),(4.6,1.0,2.9),(0,.35,0)),T,'wing'+n,.4),(cap((0,sg*2.6,8),(.3,sg*2.6,6),1.6,1.0),B,'leg'+n,.6)]
    s.grow(P,.62,.9,.75,2,1.,.35)
    P=[]
    for sg,n in((-1,'R'),(1,'L')): P+=[(cap((.2,sg*2.6,6.6),(.4,sg*2.6,1.0),.48,.42),'#d99a30','leg'+n,.1)]+[(cap((.4,sg*2.6,.7),(.4+3.0*math.cos(a),sg*2.6+3.0*math.sin(a),.35),.42,.22),'#d99a30','foot'+n,.15) for a in(-.55,0,.55,math.pi)]
    s.grow(P,.24,.2,.6,1,.5,.2)
    for sg,n in((-1,'R'),(1,'L')): s.ball((8.9,sg*1.75,22.1),.55,'#e08a1c','eye'+n,.05,2); s.ball((9.15,sg*2.05,22.15),.36,'#0c0806','eye'+n,.03,2,(1,.7,1),8,6)
    s.write()
def cow():      # 118 long, 78 high at the shoulder. The tongue is a bone of its own
    s=Beast('farm_cow'); W,B,PK='#efe4d0','#5a2f1c','#d99a8c'; s.bone('body',(0,0,52)); s.bone('neck',(36,0,62)); s.bone('head',(56,0,72)); s.bone('jaw',(62,0,62)); s.bone('tongue',(70,0,61)); s.bone('tong2',(78,0,60)); s.bone('tail',(-46,0,72)); s.bone('tuft',(-49,0,44))
    for sg,n in((-1,'R'),(1,'L')):
        s.bone('ear'+n,(51,sg*8,76)); s.bone('eye'+n,(60,sg*7,75))
        for x,b in((25,'fore'),(-34,'hind')): s.bone(b+n,(x,sg*11,42)); s.bone(b+'S'+n,(x+(1 if x>0 else -3),sg*11,22))
    P=[(ell((-2,0,55),(44,19.5,20)),B,'body'),(ell((22,0,56),(20,16,21)),B,'body'),(ell((-30,0,58),(19,18.5,19)),B,'body'),(cap((26,0,62),(50,0,70),15,9.5),B,'neck',4.),(cap((-46,0,74),(-49,0,46),2.0,1.4),B,'tail',1.4),(ell((-49,0,41),(2.8,2.8,6.5)),'#e6d8bf','tuft',1.2),(ell((-20,0,36),(8.5,8,6)),PK,'body',2.),(cap((30,0,78),(-40,0,77),3,4),B,'body',4.)]
    P+=[(ell((-6,sg*15,58),(14,7,12)),W,'body',1.) for sg in(1,-1)]+[(ell((-34,12,52),(9,8,10)),W,'body',1.),(ell((24,-12,48),(9,6,12)),W,'body',1.),(ell((2,0,38),(30,11,5)),W,'body',2.)]
    for sg,n in((-1,'R'),(1,'L')):
        for x,b in((25,'fore'),(-34,'hind')): k=1 if x>0 else -3; P+=[(cap((x,sg*11,48),(x+k,sg*11,23),7.2,4.2),B,b+n,2.6),(cap((x+k,sg*11,23),(x+(1 if x>0 else 1),sg*11,8),4.2,3.2),W,b+'S'+n,1.2),(cap((x+1,sg*11,6.6),(x+3,sg*11,2.6),4.0,4.6),'#2a211c',b+'S'+n,.5)]
    s.grow(P,2.6,3.,.7,2,5.,.9)
    P=[(ell((54,0,73),(9.5,8.8,9.6)),B,'head',2.),(cap((57,0,71),(73,0,63),8.0,6.6),B,'head',2.4),(cap((58,0,76),(72,0,68),4.0,3.6),W,'head',1.),(ell((76,0,63.4),(4.6,7.2,5.2)),PK,'head',1.6),(cap((60,0,63),(74,0,57.4),4.6,4.4),W,'jaw',1.4),(cap((66,0,60.8),(77,0,59.8),2.5,2.4),'#c4606a','tongue',.5),(cap((77,0,59.8),(84,0,59.2),2.4,1.7),'#c4606a','tong2',.5)]+[(ell((80.0,sg*3.2,65),(1.4,1.5,1.7)),'#3a1f1c','head',.4) for sg in(1,-1)]
    for sg,n in((-1,'R'),(1,'L')): P+=[(cap((51,sg*7.6,76.6),(47.6,sg*18,75),2.6,2.2),B,'ear'+n,1.),(ell((49.4,sg*14,75.8),(3.4,5.6,1.4)),PK,'ear'+n,.6),(cap((52,sg*4.6,81),(53.6,sg*10,87),2.0,.7),'#e6dcc4','head',.4),(ell((59.4,sg*6.9,77.4),(3.4,1.9,1.5)),B,'head',.8)]
    s.grow(P,1.1,1.2,.6,2,1.8,.5)
    for sg,n in((-1,'R'),(1,'L')): s.ball((60.2,sg*7.0,75.0),2.3,'#1a100a','eye'+n,.04,2)
    s.write()
if __name__=='__main__': [globals()[k]() for k in(sys.argv[1:] or('sheep','hen','cow'))]
