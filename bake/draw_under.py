# The storm drain as a child draws it: chalk on black, for bake/hoodmap.py: python3 bake/hoodmap.py under. Measured like bake/under.py, not like the streets above
import math, re, os
AREA=(-1060,510,-345,300)
SRC=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'under.py')).read()
WAY=[(float(a),float(b),c) for a,b,c in re.findall(r"\(([-0-9.]+),([-0-9.]+),[-0-9.]+,[0-9.]+,'(\w+)'\)",SRC)]      # the course, so that the drawing never tells anything else
SLATE=(.085,.112,.125); W_,YL,OR,RD,BL,GN,GY,PK='#f4f0e6','#ffd76a','#ff9a4a','#ff6a5a','#8fc4ee','#7fd07a','#8f979c','#ffb0c0'
def draw(g):
    np=g['np']; was=g['rgb']; g['rgb']=lambda h:1-was(h)       # wax darkens paper, chalk brightens slate: everything is drawn the other way round and turned over at the end
    line,shape,circ,rect,cur,ribbon=(g[k] for k in('line','shape','circ','rect','cur','ribbon')); L=lambda P,c=W_,w=2.6:line(P,c,w); S=lambda P,c,a=1,d=.55,lc=W_,w=2.6:shape(P,c,a,d,lc,w); R=np.random.RandomState(4)
    pts=lambda *k:[(x,y) for x,y,c in WAY if c in k]
    # ---- the long pipe, its rings, and what blows through it
    p=pts('pipe'); p=[(-236,-112)]+[q for q in p if q[0]<-250]; P=cur(p,10); ribbon([tuple(q) for q in P],17,GY,2,.30,True,W_,2.8)
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)
    for i in range(6,len(P)-3,9): a,t=P[i],T[i]; L([(a[0]-t[1]*17+4*t[0]*math.sin(u),a[1]+t[0]*17*math.cos(0)*0+t[0]*(17*math.cos(u*2))) for u in(0,)]+[(a[0]-t[1]*17*math.cos(u)+5*t[0]*math.sin(u),a[1]+t[0]*17*math.cos(u)+5*t[1]*math.sin(u)) for u in np.linspace(0,math.pi,9)],GY,2.2)
    for i in range(10,len(P)-6,13): a=P[i]+R.uniform(-7,7,2); r=R.uniform(3,7); L(circ(a[0],a[1],r,12)+[(a[0]+r,a[1])],(BL,PK,W_)[i%3],2.)
    e=P[-1]; S([(e[0]-34+24*math.cos(t),e[1]+44+24*math.sin(t)) for t in np.linspace(.5,5.2,18)]+[(e[0]-34+17*math.cos(t)+9,e[1]+44+17*math.sin(t)+5) for t in np.linspace(5.0,.7,12)],YL,0,.7)      # there is a moon
    for x,y in((-52,72),(-20,86),(6,60)): L([(e[0]+x-4,e[1]+y),(e[0]+x+4,e[1]+y)],W_,2); L([(e[0]+x,e[1]+y-4),(e[0]+x,e[1]+y+4)],W_,2)
    # ---- in: gully, chute, and the deep hole
    S(rect(404,-72,432,62),GY,0,.32); [L([(406,y),(430,y)],GY,2.) for y in range(-58,58,14)]; S(rect(396,-96,440,-72),GY,1,.5); [L([(402+i*8,-94),(402+i*8,-75)],W_,3) for i in range(5)]
    S(rect(372,66,462,172),BL,0,.16); [L([(376+i*30+R.uniform(-3,3),78+j*22),(394+i*30,78+j*22+R.uniform(-2,2))],GY,2.) for i in range(3) for j in range(4)]
    L([(418,60),(418,96)],YL,3.4); L([(409,86),(418,98),(427,86)],YL,3.4)       # down one goes
    for x,y in((440,90),(450,104),(432,82)): S([(x-7,y),(x,y+5),(x+7,y),(x,y-5)],OR,0,.8,OR,2)
    for y in range(92,122,6): L([(452,y),(461,y)],GY,2.4)
    # ---- the brick tunnel
    t=pts('tun'); t=cur([(374,125)]+[q for q in t if 246<q[0]<374]+[(238,-122)],9); ribbon([tuple(q) for q in t],13,OR,1,.22,True,W_,3)
    D=np.gradient(t,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True)
    for i in range(3,len(t)-2,4): a,d=t[i],D[i]; L([(a[0]-d[1]*12,a[1]+d[0]*12),(a[0]+d[1]*12,a[1]-d[0]*12)],OR,1.8)
    for x,y in((309,98),(303,20),(303,-62)): [L([(x+k*6,y+9-abs(k)*3),(x+k*6-1,y-3-abs(k)*3)],BL,2.4) for k in(-1,0,1)]     # it drips
    # ---- the hall with its pillars, and boats that carry lights
    S(rect(-240,-170,240,170),BL,0,.14,W_,3.6)
    for _ in range(34):
        x,y=R.uniform(-215,215),R.uniform(-150,150)
        if x<-150 and y>30: continue
        L([(x+k*5,y+2.2*math.sin(k*1.4)) for k in range(5)],BL,1.8)
    for i in range(1,6):
        for j in range(1,4): x,y=-240+80*i,-170+85*j; S(rect(x-9,y-9,x+9,y+9),RD,(i+j)%5,.55); L([(x-9,y),(x+9,y)],W_,1.8); L([(x,y),(x,y+9)],W_,1.8)
    def light(x,y,k=1.):
        S([(x-13*k,y+2*k),(x-6*k,y-7*k),(x+6*k,y-7*k),(x+13*k,y+2*k),(x+4*k,y),(x,y+11*k),(x-4*k,y)],W_,1,.75,W_,2.); S([(x-3*k,y+13*k),(x+3*k,y+13*k),(x,y+22*k)],YL,0,.95,YL,2.); [L([(x+math.cos(a)*13*k,y+17*k+math.sin(a)*13*k),(x+math.cos(a)*19*k,y+17*k+math.sin(a)*19*k)],YL,1.8) for a in(.3,1.0,2.1,2.8)]
    for x,y in((196,-84),(118,-128),(66,-30),(-104,-60),(30,128),(196,100),(128,44),(-60,-140)): light(x,y)
    # ---- somebody lives here: boards, a cake, flags
    S(rect(-237,87,-163,167),OR,2,.45); [L([(-235,87+i*13.3),(-165,87+i*13.3)],OR,2.) for i in range(1,6)]
    S([(-213,122),(-187,122),(-183,140),(-217,140)],RD,1,.85); S([(-200+19*math.cos(a),140+13*math.sin(a)) for a in np.linspace(0,math.pi,12)],'#c98a5a',0,.8); L([(-200,152),(-200,163)],W_,3.6); S([(-203,164),(-197,164),(-200,173)],YL,0,.95,YL,2.)
    f=[(-236+i*12,180-7*math.sin(i/6*math.pi)) for i in range(7)]; L(f,W_,2.); [S([(x-4,y),(x+4,y),(x,y-10)],c,0,.8,c,1.8) for (x,y),c in zip(f[1:-1],(RD,YL,GN,BL,PK))]
    # something green with a great many teeth
    B=[(-238,2),(-214,-4),(-204,20),(-206,46),(-203,72),(-209,86),(-226,86),(-233,72),(-232,46),(-236,22)]; S(B,GN,1,.7,W_,3.); [S([(-204+(2 if i%2 else 0),12+i*12),(-196,16+i*12),(-204,21+i*12)],GN,0,.8,W_,2.) for i in range(4)]; L([(-233,78),(-229,74),(-226,79),(-222,74),(-218,79),(-214,74),(-210,79)],W_,2.6)
    for x in(-226,-212): S(circ(x,66,5,12),W_,0,.95,W_,2.); L([(x,66),(x+1,67)],'#101010',4)
    # the wheel, and the gate it lifts
    L(circ(-200,-28,17,20)+[(-183,-28)],OR,3.4); [L([(-200,-28),(-200+17*math.cos(a),-28+17*math.sin(a))],OR,3.4) for a in(.4,1.97,3.54,5.11)]
    L([(-178+10*math.sin(a),-28+32*math.cos(a)) for a in np.linspace(.5,2.6,10)],YL,2.4)
    S(rect(-246,-131,-234,-93),GY,0,.6); [L([(-247,-128+i*8),(-233,-128+i*8)],W_,3.) for i in range(5)]
    # ---- a hole in the wall with somebody in it, and what is behind
    S(rect(-72,-252,-8,-204),GY,1,.28); S(rect(-48,-204,-32,-170),GY,0,.4); L([(-40,-176),(-36,-186),(-44,-194),(-37,-203)],PK,3.4); [S(circ(x,-161,4.5,10),PK,0,.8,W_,2.) for x in(-46,-34)]
    for x,y,c in((-58,-238,RD),(-48,-244,YL),(-60,-226,W_),(-26,-236,BL)): S(circ(x,y,6,12),c,0,.7,W_,2.)
    # warm air goes up here
    S(rect(93,176,147,230),OR,0,.34); [L([(106+i*14+4*math.sin(q*1.1),182+q*5) for q in range(9)],RD,3.) for i in range(3)]
    # ---- turned over: slate with some old chalk on it
    base=g['paper'].copy(); dust=(g['grain']-.5)*.030+(g['noise'](150,210,9)-.5)*.055; sl=np.clip(np.array(SLATE,np.float32)*(1+dust[...,None]*2.2)+dust[...,None]*.35,0,1); wipe=g['noise'](5,240,12,20); sl+=np.clip(wipe-.62,0,1)[...,None]*.10
    for k in('cray','pen','paper'): C=g[k]; x=np.clip(1-C/base,0,1); C[:]=np.clip(sl+(1-sl)*x*(1.0 if k!='pen' else .8),0,1)
