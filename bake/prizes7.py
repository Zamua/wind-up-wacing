# The four prize cars of the tour On Holiday. Writes cars7.bin and cars7.json. How a shape is made: prizes.py. Patterns: src/gfx/shader.js, uSty 24 to 27.
import prizes; from prizes import *
def bobble(B,c,r,m,m2,seed=3):   # a woollen ball
    rr=random.Random(seed); ball(c,r*.86,m,B,u=14,v=10)
    for i in range(46): z=1-2*(i+.5)/46; a=i*2.39996; q=math.sqrt(1-z*z); ball((c[0]+r*.80*q*math.cos(a),c[1]+r*.80*q*math.sin(a),c[2]+r*.80*z),r*(.20+.08*rr.random()),m if i%3 else m2,B,u=7,v=5)
def sleeper(B):   # the night train: a sleeping carriage that has not had breakfast yet
    P=5.; hull('body',[(-1.98,.86,.36,.60,P),(-1.95,.86,.42,.68,P),(-1.86,.86,.445,.72,P),(1.80,.86,.445,.72,P),(1.91,.86,.42,.68,P),(1.95,.86,.36,.60,P)],'paint_sl',B,P,60)
    hull('roof',[(-2.0,1.285,.06,.58,2.4),(-1.94,1.30,.13,.70,2.4),(-1.80,1.31,.17,.745,2.4),(1.72,1.31,.17,.745,2.4),(1.88,1.30,.13,.70,2.4),(1.95,1.285,.06,.58,2.4)],'c_roof',B,2.4,44)
    [cy((x,0,1.50),.10,.10,'Z','c_roof2',B,20,.015) for x in(-1.45,-.75)]; [bx((0,s*.735,1.285),(3.70,.035,.05),'c_gold',B,.012) for s in(1,-1)]
    # berths: some still have the light on, some have the curtain drawn
    for s in(1,-1):
        for i in range(6):
            x=-1.52+i*.60; lit=(i+(s>0))%3!=0; bx((x,s*.717,1.00),(.44,.03,.335),'c_gold',B,.012); bx((x,s*.725,1.00),(.38,.03,.275),'amb' if lit else 'c_night',B,.004)
            if lit: [bx((x+k*.145,s*.742,1.00),(.09,.014,.27),'c_curt',B,.004) for k in(1,-1)]
            else: [bx((x-.16+k*.053,s*.742,1.00),(.036,.014,.27),'c_curt',B,.004) for k in range(7)]
            bx((x,s*.742,1.125),(.40,.016,.030),'c_gold',B,.004)
        [cy((x,s*.745,.575),.012,.012,'Y','c_gold',B,8) for x in np.linspace(-1.7,1.6,18)]
    # the front: a gangway bellows for a mouth, eyes that are nearly shut
    for i in range(4): bx((1.945+i*.026,0,.80),(.030,.56-.03*(i%2),.66-.03*(i%2)),'c_bell' if i%2 else 'c_dark',B,.02)
    for s in(1,-1):
        cy((1.93,s*.475,1.00),.150,.12,'X','c_gold',B,30,.012); cy((1.995,s*.475,1.00),.122,.02,'X','lens',B,28)
        A=np.linspace(-.18,PI+.18,18); rings('lid',[[(1.955,s*.475+r*math.cos(a),1.00+r*math.sin(a)) for a in A]+[(1.955,s*.475+.15*math.cos(A[-1])*.9,.985),(1.955,s*.475+.15*math.cos(A[0])*.9,.985)] for r in(.158,)][:1]+[[(2.035,s*.475+.150*math.cos(a),1.00+.150*math.sin(a)) for a in A]+[(2.035,s*.475-.13,.985),(2.035,s*.475+.13,.985)]],'paint_sl',B,.6)
        cy((1.98,s*.46,.545),.045,.20,'X','chr',B,16,.006); cy((2.07,s*.46,.545),.095,.03,'X','chr',B,24,.01); cy((-2.00,s*.46,.545),.045,.14,'X','chr',B,16); cy((-2.06,s*.46,.545),.095,.03,'X','chr',B,24,.01)
    lampback(B,-1.985,.48,.92,(.05,.15,.11)); bx((-1.985,0,.82),(.05,.50,.66),'c_dark',B,.02); cy((-2.01,0,1.02),.13,.02,'X','amb',B,24)
    # the nightcap: a long one, it falls to the side
    K=np.linspace(0,TAU,30,endpoint=False); C=[((1.12,0,1.44),.44,.40,0),((1.12,0,1.60),.43,.39,0),((1.09,.0,1.78),.36,.33,.12),((1.00,.02,1.95),.28,.26,.45),((.80,.05,2.06),.215,.20,1.1),((.55,.10,2.05),.165,.155,1.75),((.36,.17,1.93),.125,.12,2.2),((.25,.23,1.78),.09,.09,2.5)]
    rings('cap',[[(x+a*math.cos(k)*math.cos(t),y+b*math.sin(k),z+a*math.cos(k)*math.sin(t)) for k in K] for (x,y,z),a,b,t in C],'paint_cap',B,1.3); bobble(B,(.20,.26,1.66),.135,'c_white','c_wool')
    n=22
    for i in range(n): a=TAU*i/n; ball((1.12+.45*math.cos(a),.41*math.sin(a),1.485),.088,'c_white' if i%2 else 'c_wool',B,(1,1,1.05),10,7)
    under(B,-1.75,1.70,.58,.31); [bx((ax,s*.66,.46),(.62,.05,.12),'trim',B,.02) for ax in(1.24,-1.23) for s in(1,-1)]; [bx((0,s*.60,.40),(1.05,.16,.17),'c_dark',B,.02) for s in(1,-1)]
def flurry(B):   # the ski cabin: it clears the piste, and it dresses for it
    hull('body',[(-1.86,.74,.20,.60,4),(-1.78,.76,.27,.68,4),(-1.2,.78,.30,.74,4),(.55,.78,.30,.74,4),(1.15,.74,.255,.72,4),(1.44,.70,.20,.66,4),(1.50,.70,.14,.58,4)],'paint_fl',B,4,48)
    # cabin with big windows
    G=[(-.98,1.03),(-.92,1.52),(.18,1.52),(.52,1.03)]; plate(G,-.60,.60,'glass',B,.03); 
    for s in(1,-1):
        for a,b in zip(G,G[1:]): tb([(a[0],s*.60,a[1]),(b[0],s*.60,b[1])],.035,'c_orange',B)
        tb([(-.34,s*.61,1.03),(-.34,s*.61,1.52)],.030,'c_orange',B)
    bx((-.38,0,1.555),(1.30,1.32,.10),'c_orange',B,.045,seg=3); [tb([(x0,-.60,z0),(x0,.60,z0)],.035,'c_orange',B) for x0,z0 in((.52,1.03),(-.98,1.03))]
    # the hat, knitted, with a big bobble
    K=np.linspace(0,TAU,64,endpoint=False); rib=lambda k,d:1+d*math.cos(k*16)
    pot_=[(1.585,.56,.02),(1.62,.60,.025),(1.76,.60,.025),(1.80,.565,.02)]; rings('band',[[(-.38+r*1.04*rib(k,d)*math.cos(k),r*.93*rib(k,d)*math.sin(k),z) for k in K] for z,r,d in pot_],'c_white',B,.9)
    rings('hat',[[(-.38+r*1.04*rib(k,d)*math.cos(k),r*.93*rib(k,d)*math.sin(k),z) for k in K] for z,r,d in((1.77,.55,.012),(1.88,.54,.012),(2.0,.48,.014),(2.10,.37,.016),(2.17,.22,.016),(2.20,.06,.0))],'paint_hat',B,1.2); bobble(B,(-.38,0,2.29),.175,'c_white','c_wool',5)
    # the blade, with the snow it has pushed since breakfast
    A=np.linspace(-.95,.80,14); Q=[(2.09-.17*math.cos(a)-.0,.60+.29*math.sin(a)+.0) for a in A]; prof=[(x,z) for x,z in Q]+[(x-.045,z) for x,z in Q[::-1]]; plate(prof,-.90,.90,'c_yel',B,.006); bx((1.985,0,.335),(.07,1.78,.06),'chr',B,.012); [bx((1.88,y,.60),(.05,.05,.46),'c_dark',B,.01) for y in(-.62,0,.62)]
    for s in(1,-1): tb([(1.38,s*.36,.52),(1.90,s*.40,.52)],.045,'c_dark',B); tb([(1.42,s*.22,.80),(1.70,s*.22,.70)],.038,'chr',B); tb([(1.70,s*.22,.70),(1.90,s*.22,.62)],.055,'c_dark',B)
    r=random.Random(8)
    for i in range(30): y=(i/29-.5)*1.62; k=.09+.05*r.random(); ball((2.02+.035*r.random(),y,.40+.06*r.random()+.05*math.cos(y*3)),k,'c_snow',B,(.62,1.2,1),10,7)
    # snow that has settled on it
    hull('sn',[(.60,1.08,.02,.40),(.72,1.075,.06,.55),(1.0,1.03,.065,.58),(1.25,.975,.06,.54),(1.38,.93,.03,.38)],'c_snow',B,2.4,24); hull('sn2',[(-1.72,1.045,.015,.40),(-1.60,1.08,.055,.58),(-1.25,1.095,.06,.62),(-1.08,1.09,.03,.50)],'c_snow',B,2.4,24)
    for s in(1,-1):
        cy((1.46,s*.44,.80),.145,.12,'X','c_white',B,28,.015); cy((1.525,s*.44,.80),.122,.02,'X','lens',B,28)
        tb([(.42,s*.62,1.12),(.62,s*.84,1.20)],.018,'c_dark',B); bx((.63,s*.86,1.24),(.03,.14,.20),'c_dark',B,.02)
        tb([(-1.70,s*.50,1.05),(-1.72,s*.50,1.95)],.020,'c_orange',B)
        plate([(-1.76,1.88),(-1.70,1.88),(-1.68,.92),(-1.74,.92)],s*.33-.045,s*.33+.045,('c_blue','c_red')[s>0],B,.01); plate([(-1.76,1.87),(-1.70,1.87),(-1.63,1.98),(-1.67,2.0)],s*.33-.045,s*.33+.045,('c_blue','c_red')[s>0],B,.008); ball((-1.72,s*.50,1.96),.035,'c_orange',B,u=10,v=6)
    cy((-.98,0,1.70),.09,.09,'Z','c_dark',B,20,.01); ball((-.98,0,1.80),.085,'amb',B,(1,1,1.1),16,10)
    under(B,-1.7,1.5,.58,.31); guards(B,.80,.46,.34,'c_orange'); lampback(B,-1.86,.46,.80,(.05,.17,.11)); bx((-1.86,0,.46),(.10,1.30,.12),'c_dark',B,.03)
def bucket(B):   # the beach: a castle, and the bucket it came out of
    pot('base',[(.36,1.80,.62),(.40,1.86,.70),(.60,1.84,.72),(.80,1.76,.68),(.82,1.70,.63)],'paint_sand',B,5,64)
    def tower(x,y,z0,z1,r,n=6):
        turned([(.001,z0),(r*1.10,z0),(r,z1-.10),(r*1.10,z1-.06),(r*1.12,z1),(r*.80,z1),(r*.78,z1-.07),(.001,z1-.07)],'paint_sand',B,(x,y,0),(PI/2,0,0),28)
        for i in range(n): a=TAU*(i+.5)/n; bx((x+r*.95*math.cos(a),y+r*.95*math.sin(a),z1+.045),(r*.38,r*.42,.12),'paint_sand',B,.02,(0,0,a))
    for x in(1.50,-1.50):
        for s in(1,-1): tower(x,s*.48,.70,1.22 if x>0 else 1.36,.235)
    for s in(1,-1):   # walls with teeth
        bx((0,s*.56,.92),(2.6,.16,.36),'paint_sand',B,.03); [bx((-1.08+i*.27,s*.56,1.135),(.15,.16,.12),'paint_sand',B,.02) for i in range(9)]
    bx((1.50,0,.90),(.16,.62,.30),'paint_sand',B,.03); [bx((1.50,y,1.09),(.16,.13,.10),'paint_sand',B,.02) for y in(-.17,.17)] ; bx((-1.50,0,.94),(.16,.62,.40),'paint_sand',B,.03)
    # a gate at the front with a bridge of a lolly stick, shells for lamps
    A=np.linspace(0,PI,14); g=[(.15*math.cos(a),.86+.15*math.sin(a)) for a in A]+[(-.15,.60),(.15,.60)]; v=[(x_,y,z) for x_ in(1.50,1.60) for y,z in g]; k=len(g); out(mesh('gate',v,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[tuple(range(k))[::-1],tuple(range(k,2*k))],M('c_sandd'),False,B)); bx((1.80,0,.60),(.44,.20,.03),'c_stick',B,.012,(0,.22,0))
    for s in(1,-1):
        fan=[(0,-.12)]+[(.185*(1+.05*(i%2))*math.cos(a),-.05+.20*(1+.05*(i%2))*math.sin(a)) for i,a in enumerate(np.linspace(-.35,PI+.35,15))]; v=[(x_,s*.46+y,.60+z) for x_ in(1.80,1.90) for y,z in fan]; k=len(fan); o=out(mesh('sh',v,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[tuple(range(k))[::-1],tuple(range(k,2*k))],M('c_shell' if s>0 else 'c_shell2'),False,B)); bevel(o,.015,2); cy((1.925,s*.46,.61),.115,.06,'X','lens',B,28)
    # the bucket, upside down on the keep
    pot('keep',[(.80,.62,.40),(1.12,.58,.38)],'paint_sand',B,2.2,40,x0=-.10); K=44
    turned([(.001,1.86),(.30,1.86),(.335,1.84),(.345,1.80),(.475,1.13),(.50,1.12),(.515,1.09),(.50,1.05),(.46,1.05),(.455,1.12),(.001,1.12)],'paint_bk',B,(-.10,0,0),(PI/2,0,0),K)
    tb([(-.10+.12*math.sin(a)+.52*math.sin(a)*.62,-.50*math.cos(a),1.10+.10*math.sin(a)*0+.02) for a in np.linspace(0,PI,20)],.024,'c_white',B)
    [cy((-.10,s*.49,1.11),.045,.05,'Y','c_white',B,16,.008) for s in(1,-1)]
    # flag on the bucket, spade at the back
    cy((-.10,0,2.06),.015,.42,'Z','c_stick',B,10); F=[(-.10,2.26),(-.10,2.06),(-.44,2.16)]; plate(F,-.008,.008,'c_yel',B,.002)
    tb([(-1.70,.0,.84),(-1.86,0,1.42),(-1.94,0,1.72)],.035,'c_blue',B); tb([(-1.94,-.12,1.72),(-1.97,-.12,1.86),(-1.985,0,1.90),(-1.97,.12,1.86),(-1.94,.12,1.72)],.028,'c_blue',B,True); hull('sp',[(-1.80,.86,.20,.17),(-1.76,.86,.22,.19)],'c_blue',B,3,20)
    r=random.Random(5)
    for i in range(16): a=r.random()*TAU; x=1.80*math.cos(a); s=1 if i%2 else -1; ball((-1.5+i*.2,s*.715,.62+.10*r.random()),.032+.02*r.random(),('c_shell','c_white','c_shell2')[i%3],B,(1,.6,1),8,6)
    S=[((.17 if i%2==0 else .075)*math.cos(TAU*i/10+PI/2),.94+(.17 if i%2==0 else .075)*math.sin(TAU*i/10+PI/2)) for i in range(10)]; [plate([(x+dx,z) for x,z in S],s*.64,s*.675,'c_star',B,.012) for s,dx in((1,.55),(-1,-.62))]
    under(B,-1.65,1.65,.56,.31); guards(B,.80,.45,.28,'c_blue'); lampback(B,-1.84,.46,.60,(.06,.15,.11))
def ahoy(B):   # the cruise ship: everything on board but the sea
    S=[]   # sections from the stern to the bow: x, half width at the deck, at the waterline, height of the deck, keel, how pointed
    for x,wd,ww,zd,zk,rake in((-1.92,.48,.36,1.02,.50,-.06),(-1.84,.62,.52,1.01,.42,-.03),(-1.60,.72,.64,.99,.38,0),(-1.0,.76,.71,.97,.36,0),(0,.77,.73,.97,.36,0),(.7,.76,.71,.985,.36,0),(1.15,.69,.60,1.02,.36,.02),(1.50,.54,.42,1.07,.38,.05),(1.78,.33,.20,1.13,.42,.10),(1.95,.14,.05,1.175,.48,.13),(2.00,.03,.012,1.19,.54,.14)):
        R=[]; pr=[(1.0,1.0),(.985,.86),(.955,.70),(.92,.55),(.88,.42),(.80,.26),(.62,.10),(.30,0.),(0,0.)]; f=lambda t:wd if t>=1 else ww+(wd-ww)*max(0,(t-.3)/.7)**1.6
        side=[(f(u)*min(1,k/ .88 if u<.42 else 1),zk+(zd-zk)*u) for k,u in pr]
        for y,z in side: R.append((x+rake*((z-zk)/(zd-zk)-.5)*2*.5+rake*.0,y,z))
        for y,z in side[-2::-1]: R.append((x+rake*((z-zk)/(zd-zk)-.5),-y,z))
        S.append(R)
    rings('hull',S,'paint_sea',B,.7); L=lambda x:float(np.interp(x,[-1.6,0,.7,1.15,1.5,1.78,1.95],[.99,.97,.985,1.02,1.07,1.13,1.175])); Wd=lambda x:float(np.interp(x,[-1.90,-1.84,-1.6,-1,0,.7,1.15,1.5,1.78,1.95,2.0],[.48,.62,.72,.76,.77,.76,.69,.54,.33,.14,.03]))
    # rail round the deck
    X=np.linspace(-1.84,1.92,24); 
    for s in(1,-1):
        tb([(x,s*(Wd(x)-.02),L(x)+.13) for x in X],.014,'c_white',B,res=2); tb([(x,s*(Wd(x)-.01),L(x)+.005) for x in X],.026,'c_gold',B,res=2); [tb([(x,s*(Wd(x)-.02),L(x)),(x,s*(Wd(x)-.02),L(x)+.13)],.009,'c_white',B,res=2) for x in X[::2]]
    # decks, each a bit shorter than the one below
    for i,(x0,x1,w,z,h) in enumerate(((-1.42,1.12,.58,.98,.22),(-1.20,.88,.50,1.20,.19),(-.50,.66,.42,1.39,.18))):
        q=(x0+x1)/2; pot('dk',[(z,(x1-x0)/2,w),(z+h-.035,(x1-x0)/2-.02,w-.01),(z+h-.03,(x1-x0)/2+.03,w+.03),(z+h,(x1-x0)/2+.03,w+.03)],'c_white',B,6,48,x0=q)
        if i<2:
            for s in(1,-1): [bx((x,s*(w+.0),z+.095),(.115,.03,.095),'amb' if (k*7+i*3+(s>0))%5 else 'c_night',B,.004) for k,x in enumerate(np.arange(x0+.16,x1-.1,.19))]
    bx((.615,0,1.485),(.12,.78,.10),'glass',B,.02); [bx((.44,s*.415,1.485),(.22,.03,.09),'glass',B,.01) for s in(1,-1)]; bx((.60,0,1.575),(.40,1.16,.035),'c_white',B,.012)   # the bridge
    # two funnels, one of them has something to say
    for x,z0 in((.02,1.55),(-.80,1.38)):
        n=30; F=lambda z,r:[(x-(z-z0)*.22+r*1.25*math.cos(a),r*math.sin(a),z) for a in np.linspace(0,TAU,n,endpoint=False)]
        rings('fu',[F(z0,.215),F(z0+.30,.205),F(z0+.47,.20)],'paint_fun',B,.8); rings('fu2',[F(z0+.37,.208),F(z0+.50,.206),F(z0+.52,.17),F(z0+.46,.16)],'c_dark',B,.8)
    [ball((x,y,z),r,'c_puff',B,u=14,v=10) for x,y,z,r in((-1.02,0,2.04,.13),(-1.20,.05,2.13,.16),(-1.43,-.02,2.18,.18),(-1.66,.04,2.14,.12),(-1.32,.0,2.29,.12))]
    # lifebuoys, boats, a wheel at the stern, anchor
    def buoy(x,y,z,ax='Y',R_=.135,r=.045):
        for q in range(8):
            A=np.linspace(q*TAU/8,(q+1)*TAU/8,7); tb([((x+R_*math.cos(a),y,z+R_*math.sin(a)) if ax=='Y' else (x,y+R_*math.cos(a),z+R_*math.sin(a))) for a in A],r,'c_red' if q%2 else 'c_white',B,res=6)
    for s in(1,-1): buoy(-1.44,s*.30,1.14,'X',.12,.04)
    for s in(1,-1):
        buoy(.30,s*.775,.80); 
        for x in(-.98,-.38):
            K=np.linspace(0,TAU,16,endpoint=False); rings('lb',[[(x+dx,s*.655+w*math.cos(a),1.27+h*math.sin(a)) for a in K] for dx,w,h in((-.24,.02,.02),(-.18,.075,.06),(0,.095,.075),(.18,.075,.06),(.24,.02,.02))],'c_orange',B); [tb([(x+k,s*.655,1.33),(x+k,s*.62,1.43),(x+k,s*.52,1.43)],.012,'c_white',B,res=2) for k in(-.14,.14)]
    for s in(1,-1):
        cy((1.62,s*.375,.86),.035,.10,'Y','c_dark',B,14); tb([(1.62,s*.45,.88),(1.62,s*.47,.66)],.020,'c_dark',B); tb([(1.50,s*.50,.74),(1.54,s*.49,.67),(1.62,s*.47,.645),(1.70,s*.44,.67),(1.74,s*.42,.74)],.022,'c_dark',B)
    cy((1.45,0,1.42),.018,.74,'Z','c_stick',B,10); L_=[(1.45,1.78),(.62,1.62)]; 
    for i in range(8): t=(i+.5)/8; x=1.45+(.62-1.45)*t; z=1.78+(1.60-1.78)*t-.10*math.sin(t*PI); plate([(x-.045,z),(x+.045,z),(x,z-.11)],-.006,.006,('c_red','c_yel','c_blue')[i%3],B,.001)
    tb([(1.45+(.62-1.45)*t,0,1.78+(1.60-1.78)*t-.10*math.sin(t*PI)) for t in np.linspace(0,1,12)],.007,'c_white',B,res=2)
    lampfront(B,1.66,.36,.56,.105,'c_gold'); lampback(B,-1.90,.32,.72,(.05,.14,.10)); under(B,-1.55,1.45,.50,.31); guards(B,.80,.45,.28,'c_white')
NEW={'sleeper':(sleeper,(.37,'spoke','c_gold'),1.52,(-1.99,.84,1),2.0,-2.0),'flurry':(flurry,(.37,'pressed','c_orange'),1.64,(-1.88,.80,1),2.05,-1.88),'bucket':(bucket,(.37,'pressed','c_yel'),1.60,(-1.86,.74,1),1.95,-1.88),'ahoy':(ahoy,(.37,'white','c_red'),1.60,(-1.93,.78,1),2.05,-1.92)}
if __name__=='__main__': prizes.write('cars7',NEW)
