# The second place behind the arch as a child draws it, for bake/hoodmap.py: python3 bake/hoodmap.py town. Places as in bake/town.py. Everything there is small, so the sheet is three times as large (FINE in src/open/map.js)
import math
Q=3
AREA=(-260*Q,260*Q,-400*Q,60*Q)
def draw(g):
    from types import SimpleNamespace as N
    q=N(**{k:v for k,v in g.items() if not k.startswith('__')}); INK=q.INK; R=g['np'].random.RandomState(5); up=lambda P:[(x*Q,y*Q) for x,y in P]
    fill=lambda P,*a,**k:q.fill(up(P),*a,**k); line=lambda P,*a,**k:q.line(up(P),*a,**k); shape=lambda P,*a,**k:q.shape(up(P),*a,**k); S_=lambda P,c,a=1,d=.88,w=2.6:q.shape(up(P),c,a,d,INK,w); L=lambda P,*a,**k:q.L(up(P),*a,**k); rect,circ=q.rect,q.circ
    Y='#ffd65c'; C=('#c65a46','#d9a55c','#5f8fa3','#9a6aa0','#6fa36a','#e0a52c','#cf8a72','#4f7fb4')
    # ---- the floor, the walls round it, the arch, the water
    fill(rect(-241,-357,241,-36),'#a9b0bd',4,.5); fill(rect(-241,-377,241,-357),'#5fa5d6',1,.8); [L([(x+i*3.4,-367+2*math.sin(i*1.9)) for i in range(5)],'#2f6f9f',3) for x in(-214,-150,-88,-20,54,120,190)]
    B=[rect(-254,-390,-241,0),rect(241,-390,254,0),rect(-254,-36,-22,0),rect(22,-36,254,0)]
    for b in B: shape(b,'#b5533c',1,.75)
    [L([(x,-35+(i%2)*18),(x,-19+(i%2)*18)],'#7a2f22',2.2) for i,x in enumerate(range(-244,246,11)) if abs(x)>24]; [L([(a,-18),(b,-18)],'#7a2f22',2.2) for a,b in((-254,-22),(22,254))]; [L([(x-6,y),(x+6,y)],'#7a2f22',2.2) for x in(-247.5,247.5) for y in range(-384,-38,11)]
    [L([(e*22,-36),(e*22,0)],INK,4.5) for e in(1,-1)]
    # ---- streets, with stripes
    VS=((-210,14),(-100,14),(0,28),(62,13),(130,14),(212,14)); HS=((-84,16),(-180,18),(-264,14),(-340,34)); ST='#6f7480'
    for x,w in VS: fill(rect(x-w/2,-338,x+w/2,-76 if x else 40),ST,1,.72)
    for y,w in HS: fill(rect(-219,y-w/2,219,y+w/2),ST,4,.72)
    fill(rect(-236,-76,236,-68),ST,4,.6)
    # ---- blocks of houses: each is something else
    E=[-203,-107,-93,-14,14,55.5,68.5,123,137,205]; X=[(E[i],E[i+1]) for i in range(0,10,2)]; YB=[(-172,-92),(-257,-189),(-323,-271)]
    KEEP=[(-52,-14,-172,-92),(-93,-14,-257,-189),(-93,-40,-290,-271),(147,198,-245,-205),(-165,-139,-330,-92),(-203,-160,-323,-271),(-203,-158,-252,-212)]
    def hs(x,y,w,h,c,k):      # one house, seen from the front as everybody draws them
        S_(rect(x-w/2,y,x+w/2,y+h),c,k%5,.85,2.4)
        if k%3==0: S_([(x-w/2-1.5,y+h),(x+w/2+1.5,y+h),(x,y+h+w*.42)],C[(k*3+1)%8],1,.88,2.4)
        elif k%3==1: S_(rect(x-w/2-1.2,y+h,x+w/2+1.2,y+h+2.4),C[(k*5+2)%8],0,.9,2.4)
        fill(rect(x-1.6,y+.4,x+1.6,y+5),'#3a2f33',0,.95)
        for a in(-w*.28,w*.28): fill(rect(x+a-1.5,y+h*.58,x+a+1.5,y+h*.58+3.4),Y,0,1.)
    n=0
    for (x0,x1) in X:
        for (y0,y1) in YB:
            fill(rect(x0,y0,x1,y1),'#d8c8a6',2,.55); line(rect(x0,y0,x1,y1)+[(x0,y0)],INK,2,crayon=False)
            for y in(y1-19,(y0+y1)/2-8,y0+3) if y1-y0>60 else(y1-20,y0+3):
                x=x0+8
                while x<x1-6:
                    w=R.uniform(10,15); h=R.uniform(9,13); n+=1
                    if not any(x+w/2>a-1 and x-w/2<b+1 and y+h+5>c and y<d for a,b,c,d in KEEP): hs(x,y,w,h,C[R.randint(8)],n)
                    x+=w+R.uniform(4,8)
    for x in(-190,-160,-132,-70,-44,32,82,108,152,180): 
        w=R.uniform(12,16); n+=1; hs(x,-66 if abs(x+182)>14 else -60,w,R.uniform(10,14),C[R.randint(8)],n)
    # ---- the round course: chalk arrows along it, and the road over the roofs
    RO=[(-24,-338),(-88,-336.5),(-124,-325),(-146,-300),(-152,-256),(-152,-206)]; P=q.cur(RO); q.ribbon([(a*Q,b*Q) for a,b in P],7*Q,'#d9b07a',1,.85); q.ribbon([(-152*Q,y*Q) for y in(-164,-140,-118,-100)],7.5*Q,'#d9b07a',1,.85); [L([(-157,y),(-147,y)],'#c22f22',4) for y in(-206,-164)]
    for x,y,a in((60,-338,180),(130,-338,180),(-152,-240,90),(-152,-134,90),(-120,-84,0),(-40,-84,0),(40,-84,0),(62,-130,-90),(100,-180,0),(170,-181,0),(212,-240,-90),(212,-300,-90)):
        c,s_=math.cos(math.radians(a)),math.sin(math.radians(a)); L([(x-4*c-3.4*s_,y-4*s_+3.4*c),(x+2*c,y+2*s_),(x-4*c+3.4*s_,y-4*s_-3.4*c)],'#fbf3e0',5)
    # ---- the tracks down the middle, the platform with its clock, the notice wall, the house at their end
    T_=[(0,y) for y in range(38,-236,-6)]+[(-30+30*math.cos(t),-234-30*math.sin(t)) for t in(math.pi/2*i/8 for i in range(9))]+[(x,-264) for x in range(-34,-52,-6)]
    for i,(a,b) in enumerate(zip(T_,T_[1:])):
        d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/d*4.6,(b[0]-a[0])/d*4.6; L([(a[0]+nx,a[1]+ny),(a[0]-nx,a[1]-ny)],'#a8743c',3.6)
    for e in(3,-3): L([(e,y) for y in(38,-120,-236)]+[(-30+(30+e)*math.cos(t),-234-(30+e)*math.sin(t)) for t in(math.pi/2*i/8 for i in range(1,9))]+[(-50,-264-e)],'#4d5560',3.2,) or line([(e,38),(e,-120),(e,-236)],INK,2,crayon=False)
    S_(rect(-21,-163,-12,-101),'#d9a55c',1,.9); [L([(-14.5,y),(-12.4,y)],INK,2) for y in range(-160,-101,6)]; S_(circ(-37,-131,11.5),'#c63f34',1,.92); S_(circ(-37,-131,8.6),'#fbf6e6',0,.3); L([(-37,-126),(-37,-131),(-33,-133)],INK,4); [S_(circ(-37+e*7,-118,3.6,12),Y,0,.9,2) for e in(1,-1)]
    S_(rect(-21,-318,-17,-276),'#b98a5c',0,.9); [S_(rect(-16,y-3,-11.6,y+3),'#fbf6e6',0,.3,2) for y in(-311,-302,-293,-284)]
    S_(rect(-85,-276,-49,-252),'#8a5a30',1,.85); S_(circ(-67,-262,7),Y,0,1.); [L([(-67+9*math.cos(a),-262+9*math.sin(a)),(-67+13*math.cos(a),-262+13*math.sin(a))],'#f0a51e',3.4) for a in(i*math.pi/4+.2 for i in range(8))]
    # ---- the market under its umbrella, the wheel
    S_(rect(-90,-255,-28,-192),'#efe6cc',2,.5); [fill(rect(-90+i*7.75,-255+j*7.875,-82.25+i*7.75,-247.1+j*7.875),'#4a3a34',0,.7) for i in range(8) for j in range(8) if (i+j)%2]; A=[(-59+25*math.cos(t),-223+25*math.sin(t)) for t in(i*math.pi/4+.39 for i in range(9))]
    for i in range(8): S_([(-59,-223),A[i],A[i+1]],('#d6402c','#fbf3e0')[i%2],i%5,.92,2.4)
    S_(circ(172,-222,19),'#fbf3e0',2,.3); [L([(172,-222),(172+19*math.cos(a),-222+19*math.sin(a))],'#7d8a94',3) for a in(i*math.pi/4 for i in range(8))]; [S_(circ(172+19*math.cos(i*math.pi/4),-222+19*math.sin(i*math.pi/4),4.2,12),C[i],0,.95,2.2) for i in range(8)]; L([(160,-245),(172,-222),(184,-245)],INK,4)
    # ---- the trunk on the way up, the cardboard box at the end
    S_(rect(-196,-250,-161,-214),'#9a6238',1,.88); [L([(x,-250),(x,-214)],INK,3) for x in(-188,-169)]; S_(rect(-181,-232,-176,-226),Y,0,.9,2)
    S_(rect(-201,-356,-163,-324),'#d9b07a',1,.88); L([(-201,-340),(-163,-340)],INK,2.4); S_([(-163,-356),(-150,-362),(-150,-352),(-163,-346)],'#e6c594',0,.8); S_([(-163,-324),(-150,-318),(-150,-328),(-163,-334)],'#e6c594',0,.8)
    # ---- the three that are shut
    S_(rect(-190,-58,-174,-38),'#7a4a34',0,.92); S_(rect(-185,-54,-179,-48),Y,0,.95,2.2); L([(-184,-48),(-184,-44.4),(-180,-44.4),(-180,-48)],INK,3)
    S_(rect(226,-158,240,-142),'#c98a5e',0,.9); S_(circ(226,-150,8,16),'#2a2320',0,.98)
    L([(-182,-122),(-182,-108)],'#8a5a30',7); S_(rect(-189,-108,-175,-96),'#6fa36a',0,.92); S_([(-191,-96),(-173,-96),(-182,-86)],'#c63f34',0,.92); S_(circ(-182,-102,3,12),'#2a2320',0,.95,2)
    # ---- a few of the big ones, so that one finds the way: a pot, a boot, a horn, a pig
    S_(circ(98,-112,9,20,7.4),'#4f7fb4',1,.92); L([(107,-112),(113,-107)],'#4f7fb4',8); L([(89,-107),(84,-111),(89,-116)],INK,4); S_(circ(98,-103.6,2.2,10),'#fbf3e0',0,.6,2)
    S_([(22,-104),(29,-104),(29,-114),(38,-115),(38,-120),(22,-120)],'#7a4a34',0,.92); S_(circ(34,-151,9,18,6.4),'#f0a0a8',1,.95); S_(circ(43,-149,4,12),'#f0a0a8',0,.95); L([(44,-149),(44.6,-149)],INK,4)
    S_([(32,-246),(35,-240),(48,-232),(44,-248),(37,-246)],'#e0a52c',0,.95)
    # ---- lamps along the wide street, boats of paper
    for y in(-62,-104,-176): [L([(x,y),(x,y+9)],INK,3) or S_(circ(x,y+11,2.8,12),Y,0,1.,2) for x in(-10.5,10.5)]
    for x in(-34,-120,92,176): S_([(x-8,-366),(x+8,-366),(x+5,-371),(x-5,-371)],'#fbf6e6',0,.5,2.4); S_([(x-4,-366),(x+4,-366),(x,-359)],'#fbf6e6',0,.5,2.4)
