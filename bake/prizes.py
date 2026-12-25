# The nine prize cars that are no car from the start: each is a thing from its track, on wheels. Writes cars2.bin and cars2.json in the same form as cars.py does; cars.bin stays as it is.
# x to the front, z up. What is painted (material paint_*) gets its pattern in src/gfx/shader.js (paint(), uSty 9 and up), every other color stands in MT in src/gfx/cars.js.
import sys; sys.path.append('/home/user/race'); sys.path.append('/home/user/race/game/bake')
from cars import *
PI=math.pi; TAU=2*PI; MS={}
def M(n):
    if n not in MS or MS[n] not in list(D.materials): MS[n]=mat(n)
    return MS[n]
def fin(o,ang=.6): o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=ang); return o
def out(o):   # all faces look outwards
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def se(a,b,p,n=36): # a rounded rectangle: half sizes a, b; p 2 is an ellipse, 6 nearly a box
    return [(a*math.copysign(abs(math.cos(t))**(2/p),math.cos(t)),b*math.copysign(abs(math.sin(t))**(2/p),math.sin(t))) for t in np.linspace(0,TAU,n,endpoint=False)]
def rings(name,R,m,B,ang=.7,caps=True):
    P=np.array(R,float); v,f=grid(P,True); k=P.shape[1]
    if caps: f=f+[tuple(range(k))[::-1],tuple(range((len(R)-1)*k,len(R)*k))]
    return fin(out(mesh(name,v,f,M(m),True,B)),ang)
def hull(name,S,m,B,p=2.,n=36,ang=.7):   # along x: (x, middle height, half height, half width)
    return rings(name,[[(x,y,z0+z) for y,z in se(w,h,q[0] if q else p,n)] for x,z0,h,w,*q in S],m,B,ang)
def pot(name,S,m,B,p=3.,n=48,ang=.7,lift=None,x0=0,caps=True):   # upwards: (height, half length, half width)
    return rings(name,[[(x0+x,y,z+(lift(x,z) if lift else 0)) for x,y in se(a,b,p,n)] for z,a,b in S],m,B,ang,caps)
def ball(c,r,m,B,s=(1,1,1),u=16,v=10):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=r); me=D.meshes.new('b'); bm.to_mesh(me); bm.free(); me.materials.append(M(m)); me.shade_smooth(); o=D.objects.new('b',me); bpy.context.scene.collection.objects.link(o); o.parent=B; o.location=c; o.scale=s; return o
def bx(c,s,m,B,bev=.02,rot=(0,0,0),seg=2): return box('x',c,s,M(m),B,bev,rot,seg)
def cy(c,r,h,ax,m,B,n=28,bev=0,r2=None,rot=None):
    o=cyl('y',c,r,h,ax,M(m),B,n,bev,r2)
    if rot: o.rotation_euler=rot
    return o if bev else fin(o)
def tb(P,r,m,B,cyc=False,res=4): return tube('t',P,r,M(m),B,cyc,res)
def turned(prof,m,B,at=(0,0,0),rot=(0,0,0),n=40): o=lathe('l',prof,M(m),B,n); o.location=at; o.rotation_euler=rot; return fin(out(o),.7)   # round its own y
def plate(prof,y0,y1,m,B,bev=.012):   # an outline in x, z with a thickness in y
    k=len(prof); v=[(x,y,z) for y in(y0,y1) for x,z in prof]; o=out(mesh('p',v,[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]+[tuple(range(k))[::-1],tuple(range(k,2*k))],M(m),False,B)); bevel(o,bev,2); return o
def lampfront(B,x,y,z,r=.13,m='chr'):
    for s in(1,-1): cy((x-.05,s*y,z),r*.86,.16,'X',m,B,28,.01,r*1.12); cy((x+.035,s*y,z),r*.96,.02,'X','lens',B,28)
def lampback(B,x,y,z,s_=(.03,.16,.09)):
    for s in(1,-1): bx((x,s*y,z),s_,'red',B,.012)
def under(B,x0=-1.72,x1=1.72,w=.60,z=.33,m='blk'):   # what carries it all, and the plate for the stamp in the belly
    bx(((x0+x1)/2,0,z+.05),(x1-x0,w*2,.12),m,B,.03); bx((.005,0,z-.03),(1.62,1.14,.06),'paint_belly',B,.008)
    for ax in(1.24,-1.23): cy((ax,0,.37),.055,1.5,'Y','trim',B,12)
def guards(B,y=.80,r=.47,w=.30,m='paint_g',a=(-.05,PI+.05),axs=(1.24,-1.23),z=.37,t=.035):   # mudguards
    for ax in axs:
        for s in(1,-1):
            A=np.linspace(*a,18); R=[[(ax+q*math.cos(k),s*y+d,z+q*math.sin(k)) for q,d in((r,-w/2),(r+t,-w/2+.02),(r+t+.02,0),(r+t,w/2-.02),(r,w/2),(r+.004,0))] for k in A]; rings('g',R,m,B,.9)
def wheel(W,wr,kind,rim,tw=.20):
    h=tw/2; rr=wr*(.80 if kind=='pressed' else .66); n=36
    if kind=='ball':   # a bowling ball, cut off flat
        turned([(.001,-h),(wr*.72,-h),(wr*.95,-h*.62),(wr,0),(wr*.95,h*.55),(wr*.80,h*.95),(wr*.5,h*1.22),(.001,h*1.34)],rim,W); [cy((r*math.cos(a),h*1.13,r*math.sin(a)),.033,.10,'Y','blk',W,14) for r,a in((.10,.5),(.10,1.6),(.12,3.9))]; return
    turned([(rr-.01,-h*.85),(rr+.02,-h),(wr-.04,-h),(wr-.006,-h*.66),(wr,0),(wr-.006,h*.66),(wr-.04,h),(rr+.02,h),(rr-.01,h*.85)],'tyre',W,n=n)
    if kind=='white': turned([(rr+.012,h*1.005),(rr+.06,h*1.03),(rr+.07,h*.9),(rr+.01,h*.9)],'c_white',W,n=n)
    turned([(.001,-h*.4),(rr,-h*.6),(rr+.004,h*.88),(rr-.02,h*.90),(rr-.035,h*.35),(.001,h*.35)],rim if kind!='spoke' else 'blk',W,n=n)
    if kind=='spoke':
        turned([(rr+.004,h*.6),(rr+.006,h*.92),(rr-.03,h*.92),(rr-.035,h*.4)],rim,W,n=n); turned([(.001,h*.95),(.05,h*.9),(.06,h*.3)],rim,W,n=18)
        for i in range(5): a=TAU*i/5; bx((math.cos(a)*rr*.5,h*.6,math.sin(a)*rr*.5),(rr,h*.3,.05),rim,W,.008,(0,-a,0))
    elif kind=='wire':
        turned([(.001,h*1.1),(.045,h*1.05),(.055,h*.3)],'brass',W,n=18)
        for i in range(12): a=TAU*i/12; bx((math.cos(a)*rr*.5,h*.55,math.sin(a)*rr*.5),(rr*.98,.02,.022),'c_cream',W,0,(0,-a,0))
    elif kind=='pressed':   # one piece of tin or plastic with a dome
        turned([(rr-.03,h*.4),(rr*.72,h*.62),(rr*.55,h*.62),(rr*.42,h*1.0),(.001,h*1.12)],'chr' if rim!='c_yel' else 'c_yel',W,n=28)
    elif kind=='star':
        o=plate([(rr*(.92 if i%2==0 else .42)*math.cos(TAU*i/10),rr*(.92 if i%2==0 else .42)*math.sin(TAU*i/10)) for i in range(10)],h*.36,h*.75,'c_yel',W,.008)
# ---- the nine
def tubby(B):   # bathroom: a bathtub, still running
    up=lambda x,z:.30*max(0,min(1,(-x-.75)/1.15))**2*max(0,(z-.45)/.65)
    pot('tub',[(.36,1.30,.44),(.40,1.46,.56),(.52,1.62,.66),(.72,1.76,.735),(.92,1.86,.78),(1.0,1.90,.80)],'paint_tub',B,2.5,56,lift=up)
    pot('rim',[(.99,1.89,.79),(1.0,1.97,.87),(1.04,2.0,.90),(1.09,1.97,.87),(1.095,1.90,.80),(1.06,1.86,.76),(.90,1.80,.72)],'c_white',B,2.5,56,lift=up)
    pot('foam0',[(.90,1.78,.71),(1.02,1.74,.69),(1.05,1.55,.55)],'c_foam',B,2.5,40)
    r=random.Random(4)
    for i in range(46):
        a=r.random()*TAU; q=r.random()**.5; x=q*1.55*math.cos(a)-.05; y=q*.55*math.sin(a); k=.13+.13*r.random()+.10*(1-q); ball((x,y,1.03+.24*(1-q)*(1 if x<.9 else .3)+up(x,1.0)*.6),k,'c_foam' if i%3 else 'c_foam2',B,u=12,v=8)
    # tap and handles at the front, a shower at the back
    cy((1.90,0,1.16),.07,.22,'Z','c_gold',B,20,.01); tb([(1.90,0,1.2),(1.90,0,1.42),(1.84,0,1.54),(1.72,0,1.59),(1.58,0,1.55),(1.51,0,1.44),(1.51,0,1.36)],.055,'c_gold',B)
    for s in(1,-1):
        cy((1.80,s*.30,1.15),.045,.16,'Z','c_gold',B,16); [bx((1.80,s*.30,1.25),(.24 if k else .05,.05 if k else .24,.045),'c_gold',B,.015) for k in(0,1)]; cy((1.80,s*.30,1.285),.035,.03,'Z','c_red' if s>0 else 'c_blue',B,14)
    tb([(-1.80,.0,1.0),(-1.93,0,1.5),(-1.86,0,1.95),(-1.62,0,2.14),(-1.30,0,2.12),(-1.18,0,2.02)],.035,'c_gold',B); cy((-1.16,0,1.95),.21,.09,'Z','c_gold',B,28,.01,.07)
    # the duck that lives in it
    ball((.72,.06,1.27),.20,'c_duck',B,(1.25,1,.8)); ball((.86,.06,1.50),.145,'c_duck',B); cy((1.03,.06,1.49),.055,.10,'X','c_beak',B,12,0,.02); ball((.47,.06,1.34),.09,'c_duck',B,(1.3,.8,.8)); [ball((.955,.06+s*.075,1.54),.024,'blk',B,u=8,v=6) for s in(1,-1)]
    under(B,-1.35,1.35,.46,.34); lampfront(B,1.93,.44,.76,.14,'c_gold'); lampback(B,-1.86,.40,.86,(.09,.15,.10))
    for ax in(1.24,-1.23):
        for s in(1,-1): tb([(ax,s*.52,.62),(ax,s*.70,.56),(ax,s*.72,.40)],.06,'c_gold',B); ball((ax,s*.60,.62),.12,'c_gold',B,(1,.6,1),12,8)
def crackle(B):   # attic: a gramophone in a wooden box, with a horn to look out from behind
    bx((0,0,.62),(3.66,1.40,.52),'paint_box',B,.06,seg=3); bx((0,0,.90),(3.78,1.50,.06),'c_dark',B,.02); bx((0,0,.37),(3.74,1.46,.06),'c_dark',B,.02); under(B,-1.7,1.7,.6,.30)
    cy((.82,0,.965),.70,.07,'Z','c_felt',B,48,.01); turned([(.001,.022),(.21,.022),(.22,.012)]+[(q,.012 if i%2 else .004) for i,q in enumerate(np.linspace(.24,.62,17))]+[(.64,.008),(.64,-.012)],'blk4',B,(.82,0,1.012),(PI/2,0,0),56); cy((.82,0,1.030),.205,.016,'Z','c_red',B,32); cy((.82,0,1.06),.022,.09,'Z','c_gold',B,12); bx((.94,0,1.041),(.05,.05,.006),'c_cream',B,0)
    tb([(-.18,-.52,.92),(-.18,-.52,1.16),(.10,-.44,1.20),(.52,-.28,1.13)],.032,'c_gold',B); cy((.56,-.265,1.11),.085,.05,'Y','c_gold',B,20,.008); cy((-.18,-.52,1.0),.075,.16,'Z','c_gold',B,20,.01)
    # the horn: a bent tube that opens like a flower
    C=[Vector(p) for p in((-1.28,0,.90),(-1.40,0,1.14),(-1.36,0,1.40),(-1.18,0,1.60),(-.92,0,1.72),(-.64,0,1.79),(-.38,0,1.85),(-.20,0,1.89))]; Rr=[.07,.08,.10,.14,.20,.30,.47,.72]; L=[]; I=[]
    T_=np.linspace(0,7,22)
    for t in T_:
        i=min(6,int(t)); f=t-i; c=C[i].lerp(C[i+1],f); d=(C[min(7,i+1)]-C[max(0,i)]).lerp(C[min(7,i+2)]-C[min(6,i+1)],f).normalized(); r=float(np.interp(t,range(8),Rr)); u=Vector((-d.z,0,d.x)); w=Vector((0,1,0))
        L.append([tuple(c+(u*math.sin(a)+w*math.cos(a))*r*(1+.045*math.cos(a*8)*min(1,max(0,t-4)/2))) for a in np.linspace(0,TAU,48,endpoint=False)]); I.append([tuple(Vector(p)-(Vector(p)-c)*.03+d*.004) for p in L[-1]])
    v,f=grid(np.array(L),True); fin(mesh('horn',v,f,M('c_horn'),True,B),1.2); v,f=grid(np.array(I),True); fin(mesh('hornin',v,[q[::-1] for q in f],M('c_hornin'),True,B),1.2); tb(L[-1],.026,'c_gold',B,True); cy((-1.28,0,.96),.15,.09,'Z','c_gold',B,24,.01)
    # a seat behind the record, mudguards, big lamps, steps
    bx((-.62,0,1.02),(.50,1.02,.18),'c_red',B,.07,seg=3); guards(B,.80,.46,.30,'c_dark'); lampfront(B,1.98,.46,.82,.19,'c_gold'); lampback(B,-1.90,.56,.66,(.05,.15,.12)); [bx((0,s*.80,.33),(1.5,.24,.045),'c_dark',B,.015) for s in(1,-1)]
    for i in range(7): bx((1.845,0,.46+i*.055),(.03,.66,.022),'c_gold',B,.004)
def comet(B):   # over the street: a rocket that came down
    hull('r',[(-1.72,.76,.24,.26),(-1.60,.76,.33,.35),(-1.2,.76,.43,.48),(-.6,.76,.50,.58),(0,.76,.52,.61),(.6,.76,.50,.58),(1.1,.75,.44,.50),(1.55,.73,.34,.38),(1.85,.71,.23,.25)],'paint_r',B,2,44)
    hull('n',[(1.84,.71,.235,.255),(1.98,.70,.175,.19),(2.10,.695,.10,.11),(2.16,.69,.03,.03)],'c_red',B,2,32); ball((2.19,0,.69),.05,'c_gold',B,u=12,v=8)
    turned([(.24,0),(.27,-.03),(.33,-.20),(.36,-.24),(.33,-.24),(.24,-.08),(.001,-.06)],'chr',B,(-1.70,0,.76),(0,0,-PI/2)); cy((-1.80,0,.76),.24,.02,'X','red',B,24)
    F=[(-.72,1.14),(-1.10,1.34),(-1.62,1.80),(-2.0,1.86),(-1.86,1.44),(-1.66,1.02),(-1.3,.98)]; plate(F,-.035,.035,'c_red',B,.015)
    for s in(1,-1):
        o=plate([(-.62,0),(-1.05,.30),(-1.78,.44),(-1.98,.40),(-1.78,.0)],-.03,.03,'c_red',B,.012); o.rotation_euler=(-s*1.95,0,0); o.location=(0,s*.40,.92)
    ball((.30,0,1.13),.46,'glass',B,(1.45,.90,.80),28,16); tb([(.30+.66*math.cos(a),.42*math.sin(a),1.17+.03*math.cos(2*a)) for a in np.linspace(0,TAU,32,endpoint=False)],.032,'chr',B,True); tb([(.30,.415*math.cos(a),1.13+.372*math.sin(a)) for a in np.linspace(.1,PI-.1,14)],.018,'chr',B)
    for x in(.95,1.25): [cy((x-1.9,s*.555,.80),.115,.10,'Y','chr',B,24,.01) for s in(1,-1)]; [cy((x-1.9,s*.60,.80),.085,.04,'Y','glass',B,20) for s in(1,-1)]
    under(B,-1.45,1.45,.40,.31); guards(B,.80,.45,.32,'c_red',(-.02,PI*.96)); lampfront(B,1.80,.42,.66,.13); lampback(B,-1.62,.44,.62,(.10,.10,.10)); [tb([(1.55,s*.30,.68),(1.72,s*.42,.66)],.05,'chr',B) for s in(1,-1)]
def kingpin(B):   # bowling alley: the pin in the middle, lying down
    P=[(-1.92,.36),(-1.90,.42),(-1.70,.52),(-1.35,.63),(-.95,.695),(-.55,.70),(-.15,.64),(.25,.52),(.65,.385),(.95,.315),(1.18,.305),(1.42,.345),(1.66,.39),(1.86,.375),(2.0,.29),(2.07,.17),(2.09,.05)]
    zc=lambda x:float(np.interp(x,[-1.9,-.6,1.0,2.1],[.90,.94,.90,.88])); hull('pin',[(x,zc(x),r,r) for x,r in P],'paint_pin',B,2,48)
    # crown, screen, lamps
    K=np.linspace(0,TAU,40,endpoint=False); cr=lambda r,z,sp:[(1.62+r*math.cos(a),r*math.sin(a),z+(sp*(.5+.5*math.cos(a*5)))) for a in K]; rings('crown',[cr(.27,1.20,0),cr(.275,1.32,0),cr(.33,1.34,.24),cr(.30,1.335,.24),cr(.245,1.32,0),cr(.24,1.21,0)],'c_gold',B,.9,False)
    for i in range(5): a=TAU*i/5; ball((1.62+.325*math.cos(a),.325*math.sin(a),1.60),.045,'c_red',B,u=10,v=8); ball((1.62+.27*math.cos(a+.63),.27*math.sin(a+.63),1.265),.036,'c_blue',B,u=8,v=6)
    hull('scr',[(-.10,1.36,.16,.30),(.06,1.38,.20,.36),(.30,1.28,.20,.34),(.62,1.14,.12,.24)],'glass',B,2.2,28); tb([(-.10,.36*math.cos(a),1.36+.22*math.sin(a)) for a in np.linspace(0,PI,14)],.03,'chr',B)
    under(B,-1.5,1.62,.50,.31); guards(B,.80,.45,.30,'c_red'); lampfront(B,1.93,.50,.70,.14); [tb([(1.5,s*.30,.72),(1.80,s*.50,.70)],.045,'chr',B) for s in(1,-1)]; lampback(B,-1.80,.52,.72,(.10,.13,.13)); [tb([(-1.95,s*.62,.44),(1.86,s*.62,.44)],.035,'chr',B) for s in(1,-1)]
def tumble(B):   # laundromat: a washing machine in the middle of a wash
    bx((-.10,0,1.06),(2.60,1.50,1.44),'paint_w',B,.10,seg=4); bx((-.10,0,1.80),(2.66,1.56,.07),'c_white',B,.03); x=1.20
    turned([(.36,0),(.40,.05),(.50,.07),(.57,.05),(.59,0)],'chr',B,(x,0,.93),(0,0,-PI/2),48); cy((x-.01,0,.93),.42,.05,'X','c_drum',B,40)
    r=random.Random(2); W_=['c_red','c_blue','c_yel','c_cream','c_mint','c_ice1','c_blue','c_yel','c_red']
    for i,c in enumerate(W_): a=i*2.4; q=.09+.034*i; ball((x+.005,q*math.cos(a)*.9,.89+q*math.sin(a)*.75),.12,c,B,(.55,1.25,.8),12,8)
    for i in range(10): a=PI*1.12+i*.087*PI; ball((x+.03,.34*math.cos(a),.93+.33*math.sin(a)),.055+.02*(i%3),'c_foam',B,(.7,1,1),10,7)
    tb([(x+.10,.42*math.cos(a),.93+.42*math.sin(a)) for a in np.linspace(0,TAU,36,endpoint=False)],.022,'chr',B,True); bx((x+.10,-.55,.93),(.06,.07,.24),'chr',B,.02)
    bx((x+.012,0,1.63),(.04,1.36,.22),'c_dark2',B,.02); [cy((x+.05,y,1.63),.075,.07,'X','chr',B,24,.01) for y in(-.12,.10)]; bx((x+.035,.48,1.63),(.02,.34,.13),'c_white',B,.01); [cy((x+.04,-.34-.11*i,1.63),.032,.03,'X',('amb','c_mint','c_red')[i],B,14) for i in range(3)]
    # a bonnet for the powder, foam that comes out on top, one sock
    bx((1.52,0,.47),(.74,1.44,.26),'paint_w2',B,.07,seg=3); bx((1.90,0,.40),(.08,1.50,.13),'chr',B,.03); lampfront(B,1.90,.54,.55,.12); lampback(B,-1.42,.58,.78,(.04,.18,.14)); bx((-1.52,0,.44),(.40,1.40,.20),'paint_w2',B,.06)
    for i in range(24): a=r.random()*TAU; q=r.random(); ball((-.75+.42*q*math.cos(a),.18+.40*q*math.sin(a),1.86+.20*(1-q)),.10+.10*r.random(),'c_foam' if i%3 else 'c_foam2',B,u=12,v=8)
    tb([(-1.24,-.62,1.8),(-1.30,-.62,2.32)],.018,'chr',B); S=[(-1.30,2.28),(-1.30,2.02),(-1.36,1.94),(-1.62,1.93),(-1.68,2.00),(-1.62,2.07),(-1.50,2.09),(-1.48,2.28)]; plate(S,-.655,-.595,'c_ice1',B,.02); bx((-1.39,-.625,2.25),(.20,.075,.07),'c_white',B,.015)
    under(B,-1.5,1.5,.60,.31); guards(B,.80,.45,.30,'c_white')
def kernel(B):   # movie theater: a bucket of popcorn
    pot('bk',[(.36,1.50,.56),(.40,1.54,.60),(.85,1.70,.70),(1.26,1.84,.79),(1.27,1.81,.76),(1.1,1.74,.70)],'paint_k',B,5,72)
    K=se(1.84,.79,5,72); L=[(x,y,1.27+.055*abs(math.sin(i*PI/4))) for i,(x,y) in enumerate(K)]; rings('sc',[[(x,y,1.20) for x,y,z in L],L,[(x*.985,y*.965,z) for x,y,z in L],[(x*.985,y*.965,1.2) for x,y,z in L]],'c_white',B,.9,False)
    pot('fill',[(1.12,1.74,.70),(1.28,1.62,.62),(1.42,1.25,.45),(1.50,.7,.25)],'c_corn',B,4,36)
    r=random.Random(7); n=0
    for i in range(125):
        a=i*2.39996; q=math.sqrt((i+.5)/125); x=1.72*q*math.cos(a); y=.68*q*math.sin(a); z=1.30+.34*(1-q*q)+r.random()*.05
        for j in range(4): d=Vector((r.random()-.5,r.random()-.5,r.random()*.8-.2)).normalized()*.075; ball((x+d.x,y+d.y,z+d.z),.062+.03*r.random(),'c_corn' if (i+j)%4 else 'c_corn2',B,u=7,v=5)
    under(B,-1.55,1.55,.55,.31); guards(B,.80,.45,.30,'c_red'); lampfront(B,1.86,.46,.66,.15); lampback(B,-1.74,.46,.70,(.06,.17,.12)); bx((1.72,0,.44),(.16,1.42,.12),'chr',B,.03); bx((-1.70,0,.44),(.14,1.42,.12),'chr',B,.03)
    for s in(1,-1): cy((0,s*.715,.84),.235,.05,'Y','c_white',B,36,.01,rot=(s*-.17,0,0)); plate([((.19 if i%2==0 else .08)*math.cos(TAU*i/10+PI/2),.84+(.19 if i%2==0 else .08)*math.sin(TAU*i/10+PI/2)) for i in range(10)],s*.725,s*.755,'c_yel',B,.006)
def brick(B):   # toy store: some assembly required
    U=.42; H=.30
    def br(i,j,z,nx,ny,m,h=1,studs=True):   # a brick: where its corner lies, counted in studs
        cx=(i+nx/2-4.5)*U; cy_=(j+ny/2-2)*U*.93; bx((cx,cy_,z+H*h/2),(nx*U-.012,ny*U*.93-.012,H*h-.008),m,B,.018)
        if studs: [cy(((i+a+.5-4.5)*U,(j+b+.5-2)*U*.93,z+H*h+.035),.118,.085,'Z',m,B,18,.012) for a in range(nx) for b in range(ny)]
    z=.42; br(0,0,z-.10,9,4,'c_gry',.34,False); z=.42
    br(0,0,z,2,4,'c_blue2',1,False); br(2,0,z,3,4,'c_red2',1,False); br(5,0,z,2,4,'c_yel2',1,False); br(7,0,z,2,4,'c_red2',1,False); z+=H
    br(0,0,z,2,4,'c_red2'); br(2,0,z,1,4,'c_yel2',1,False); br(6,0,z,3,2,'c_blue2'); br(6,2,z,3,2,'c_grn'); br(3,0,z,3,4,'c_gry',.34,False)
    for j in(0,3): br(3,j,z,2,1,'c_grn',1,False)
    z+=H; br(1,0,z,1,1,'c_yel2'); br(1,3,z,1,1,'c_yel2'); [bx(((1.5-4.5)*U,s*.585,z+.25),(.10,.10,.60),'c_gry',B,.01) for s in(1,-1)]
    # windscreen, roof
    plate([(.62,z-.0),(.30,z+.52),(.22,z+.52),(.22,z)],-.70,.70,'glass',B,.01); [bx((.44,s*.735,z+.25),(.05,.045,.62),'c_gry',B,.01,(0,-.55,0)) for s in(1,-1)]
    for a,b,m in((1,3,'c_red2'),): bx(((2.6-4.5)*U,0,z+.575),(3.2*U,4*U*.93,.12),m,B,.018); [cy(((2.6-4.5+k)*U,(j-1.5)*U*.93,z+.665),.118,.075,'Z',m,B,18,.012) for k in(-1.1,-.1,.9) for j in range(4)]
    [bx(((1.55-4.5)*U,s*.72,z+.25),(.16,.08,.55),'c_red2',B,.012) for s in(1,-1)]
    lampfront(B,1.93,.52,.57,.13,'c_yel2'); lampback(B,-1.90,.56,.57,(.05,.22,.14)); under(B,-1.8,1.8,.58,.29); [bx((x,0,.36),(.14,1.56,.14),'c_gry',B,.02) for x in(1.96,-1.92)]
    guards(B,.80,.45,.28,'c_gry')
def fossil(B):   # museum: the very long one, a size smaller
    bx((-.05,0,.44),(3.3,1.12,.14),'c_slate',B,.04); bx((-.05,0,.53),(3.1,.98,.04),'c_felt',B,.01); under(B,-1.65,1.6,.55,.30)
    sp=lambda x:float(np.interp(x,[-2.0,-1.6,-1.0,-.3,.4,.9,1.2],[1.62,1.34,1.22,1.36,1.38,1.26,1.20])); X=np.linspace(-2.0,1.12,17)
    for i,x in enumerate(X):
        k=float(np.interp(x,[-2,-1.2,-.3,1.1],[.45,.8,1.1,.9])); s_=(sp(x+.05)-sp(x-.05))/.1; bx((x,0,sp(x)),(.135,.17*k,.16*k),'c_bone',B,.035,(0,-math.atan(s_),0)); bx((x-.03,0,sp(x)+.12*k),(.07,.045,.17*k),'c_bone2',B,.018,(0,-.35-math.atan(s_),0)); bx((x,0,sp(x)),(.10,.34*k,.045),'c_bone2',B,.015)
    tb([(x,0,sp(x)) for x in X],.05,'c_bone2',B)
    for i,x in enumerate(np.linspace(-1.16,.78,8)):
        w=float(np.interp(x,[-1.2,-.3,.8],[.46,.70,.52])); z1=sp(x)-.02; z0=.62
        for s in(1,-1): tb([(x+.10*math.sin(a*.5),s*w*math.sin(a)**.8,z0+(z1-z0)*(.5+.5*math.cos(a))) for a in np.linspace(.12,PI*.86,14)],.042,'c_bone' if i%2 else 'c_bone2',B)
    # skull: brow, snout, jaw, teeth, a lamp in each eye
    hull('sk',[(1.02,1.22,.10,.14),(1.10,1.23,.21,.27),(1.28,1.25,.27,.355),(1.50,1.22,.24,.34),(1.72,1.14,.175,.27),(1.95,1.09,.145,.245),(2.10,1.06,.11,.20),(2.16,1.05,.05,.10)],'c_bone',B,2.8,32); hull('jw',[(1.12,.93,.06,.27),(1.5,.80,.055,.285),(1.95,.78,.055,.22),(2.08,.79,.03,.12)],'c_bone2',B,2.8,24); [bx((1.16,s*.25,1.02),(.13,.07,.26),'c_bone2',B,.025) for s in(1,-1)]
    for s in(1,-1):
        cy((1.44,s*.335,1.27),.135,.10,'Y','blk',B,24,0,rot=(0,0,s*-.42)); cy((1.475,s*.385,1.27),.085,.03,'Y','lens',B,20,rot=(0,0,s*-.42)); ball((1.40,s*.27,1.45),.11,'c_bone',B,(1.7,.8,.5),12,8); cy((2.10,s*.09,1.15),.035,.06,'X','blk',B,10)
        for i in range(6): cy((1.50+i*.10,s*(.27-.012*i),.945),.012,.11,'Z','c_white',B,8,0,.032); cy((1.55+i*.09,s*(.24-.012*i),.875),.028,.08,'Z','c_white',B,8,0,.008)
    [cy((x,0,(.5+sp(x))/2),.022,sp(x)-.5,'Z','c_gold',B,10) for x in(-1.3,.95)]
    [bx((ax,s*.62,.60),(.12,.30,.10),'c_bone2',B,.04,(s*.35,0,0)) for ax in(1.24,-1.23) for s in(1,-1)]; guards(B,.80,.45,.26,'c_bone'); lampback(B,-1.72,.42,.46,(.05,.17,.09)); bx((1.72,0,.42),(.10,1.2,.12),'c_gold',B,.03); lampfront(B,1.76,.44,.50,.10,'c_gold')
def layover(B):   # airport: gate closed
    hull('f',[(-2.05,1.10,.07,.07),(-1.8,1.05,.17,.17),(-1.4,.97,.32,.34),(-.9,.90,.44,.50),(-.3,.86,.49,.58),(.7,.86,.49,.58),(1.2,.85,.47,.54),(1.6,.82,.39,.44),(1.86,.78,.28,.31),(2.02,.75,.16,.18),(2.08,.74,.05,.06)],'paint_f',B,2.1,48)
    # cockpit glass laid on the nose
    for s in(1,-1):
        for a,b in((.05,.33),(.38,.66)): P=[]; [P.append([(x,s*(w*1.012)*math.sin(t),.82+(z-.82)+h*1.012*math.cos(t)) for t in np.linspace(a*PI*.62,b*PI*.62,6)]) for x,z,h,w in((1.36,.837,.445,.50),(1.48,.829,.419,.471),(1.60,.82,.39,.44),(1.69,.806,.352,.395))]; v,f=grid(np.array(P)); o=out(mesh('cw',v,f,M('glass'),True,B)); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.03; m.offset=0
    plate([(-1.18,1.22),(-1.60,1.94),(-2.02,1.94),(-1.92,1.12)],-.04,.04,'c_red',B,.02); [bx((-1.66,s*.42,1.12),(.36,.66,.05),'c_white',B,.02,(0,0,s*.25)) for s in(1,-1)]
    for s in(1,-1):
        o=mesh('wg',[(.55,s*.42,.66),(-.62,s*.42,.66),(-.72,s*1.0,.80),(-.20,s*1.0,.80),(.55,s*.42,.76),(-.62,s*.42,.74),(-.72,s*1.0,.84),(-.20,s*1.0,.84)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],M('c_white'),False,B); out(o); bevel(o,.012,2)
        turned([(.001,-.20),(.13,-.24),(.17,-.10),(.185,.12),(.175,.24),(.15,.25),(.145,.10),(.001,.10)],'c_red',B,(.12,s*.83,.62),(0,0,-PI/2),28); cy((.345-.12,s*.83,.62),.135,.02,'X','blk',B,20); ball((.25,s*.83,.62),.045,'chr',B,(1.6,1,1),10,8); cy((-.46,s*1.0,.82),.03,.03,'X','c_mint' if s<0 else 'red',B,8)
    under(B,-1.45,1.45,.44,.31); guards(B,.80,.45,.28,'c_white'); lampfront(B,1.86,.42,.56,.12); lampback(B,-1.60,.44,.62,(.10,.10,.10)); [tb([(1.5,s*.28,.60),(1.78,s*.42,.56)],.045,'chr',B) for s in(1,-1)]; ball((-.2,0,1.36),.05,'red',B,u=10,v=8)
# name: what builds it, wheels (radius, kind, rim), height of the box it bumps with, where the key goes (x, height; third: 1 sticks out at the back), where the nose and the tail end
NEW={'tubby':(tubby,(.37,'spoke','c_gold'),1.34,(-1.98,.86,1),1.96,-1.95),'crackle':(crackle,(.37,'wire','c_dark'),1.40,(-1.90,.72,1),1.92,-1.90),'comet':(comet,(.37,'star','c_blue2'),1.36,(-.62,1.24),2.05,-1.95),
 'kingpin':(kingpin,(.37,'ball','c_ball'),1.55,(-.78,1.62),2.0,-1.92),'tumble':(tumble,(.37,'pressed','c_white'),1.86,(-1.40,1.15,1),1.92,-1.62),'kernel':(kernel,(.37,'white','c_red'),1.55,(-1.78,.98,1),1.84,-1.84),
 'brick':(brick,(.37,'pressed','c_yel'),1.72,(-.84,1.72),1.95,-1.93),'fossil':(fossil,(.37,'spoke','c_bone'),1.40,(-.42,1.42),2.0,-1.95),'layover':(layover,(.33,'spoke','c_white'),1.35,(-.62,1.36),2.0,-1.95)}
def make(k):
    global MS
    reset(); MS={}; f,(wr,kind,rim),roof,key,nose,tail=NEW[k]; root=D.objects.new('car',None); bpy.context.scene.collection.objects.link(root); B=D.objects.new('body',None); bpy.context.scene.collection.objects.link(B); B.parent=root; f(B); W=D.objects.new('wheel',None); bpy.context.scene.collection.objects.link(W); wheel(W,wr,kind,rim); bpy.context.view_layer.update()
    return dump(B),dump(W),dict(hubs=[[x,wr,-s*.80] for x in(1.24,-1.23) for s in(1,-1)],wr=wr,roof=roof,nose=nose,tail=tail,zr=.95,key=key,lamp=[nose-.1,.62])
def write(name,new):   # the later tours have their own list of cars and their own file: bake/prizes5.py and so on
    global NEW
    NEW=new; out_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../public/data/'); J={}; blob=b''; used=set()
    for k in NEW:
        b,w,rec=make(k); used|=set(b)|set(w); g={}
        for n,L in b.items(): g.setdefault(n.split('.')[0],[]).extend(L)
        j1,b1=pack(g); j2,b2=pack(w); J[k]=dict(body=j1,wheel=j2,o=len(blob),wo=len(blob)+len(b1),**rec); blob+=b1+b2
        A=np.concatenate([p for L in b.values() for p,_ in L]); print('MADE',k,sum(x['i'] for x in j1)//3,sum(x['i'] for x in j2)//3,len(b1)+len(b2),A.min(0).round(2),A.max(0).round(2),flush=True)
    open(out_+name+'.bin','wb').write(blob); json.dump(J,open(out_+name+'.json','w'),separators=(',',':')); print('MADE total',len(blob),sorted(used))

if __name__=='__main__': write('cars2',NEW)
