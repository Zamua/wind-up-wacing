# The four prize cars of the tour Around Town: a pencil, an open book, a croissant and a swim ring, on wheels. Writes cars5.bin and cars5.json (as prizes.py does cars2). Patterns 16 to 19 in src/gfx/shader.js, colors in src/prizes5.js.
import prizes; from prizes import *
def scribble(B):   # classroom: a thick pencil, freshly sharpened, a ruler for a wing
    zc=.94; hexa=lambda r:[(r*math.cos(PI/6+k*PI/3+j*PI/3/4),r*math.sin(PI/6+k*PI/3+j*PI/3/4)) for k in range(6) for j in range(4)]
    def hx(r,round_=0.):      # six flat sides; round_ 1: a circle
        P=[]
        for k in range(6):
            a,b=[(math.cos(PI/6+q*PI/3),math.sin(PI/6+q*PI/3)) for q in(k,k+1)]
            for j in range(4): t=j/4; y,z=a[0]*(1-t)+b[0]*t,a[1]*(1-t)+b[1]*t; l=math.hypot(y,z); f=(1-round_)+round_/l; P.append((r*y*f,r*z*f))
        return P
    S=[(-1.34,.60,0),(-1.30,.635,0),(-.4,.635,0),(.5,.635,0),(1.00,.635,0),(1.06,.60,.35),(1.36,.43,1),(1.66,.26,1),(1.86,.145,1),(1.97,.08,1),(2.05,.03,1)]
    rings('pencil',[[(x,y,zc+z) for y,z in hx(r,q)] for x,r,q in S],'paint_p',B,.5)
    turned([(.001,-.24),(.53,-.24),(.555,-.21),(.53,-.17),(.56,-.12),(.53,-.07),(.56,-.02),(.53,.03),(.56,.08),(.53,.13),(.55,.17),(.001,.17)],'c_alu5',B,(-1.46,0,zc),(0,0,-PI/2),36); turned([(.001,-.40),(.30,-.40),(.44,-.36),(.50,-.24),(.51,.10),(.001,.10)],'c_rub5',B,(-1.70,0,zc),(0,0,-PI/2),32)
    # where the driver would sit: a window cut into the top
    hull('scr',[(-.62,1.44,.07,.24),(-.46,1.47,.18,.33),(-.12,1.50,.24,.36),(.22,1.47,.20,.34),(.52,1.41,.07,.24)],'glass',B,2.3,28); tb([(-.12,.375*math.cos(a),1.47+.285*math.sin(a)) for a in np.linspace(.1,PI-.1,14)],.028,'chr',B)
    # the ruler at the back, on two paper clips
    bx((-1.62,0,1.86),(.42,1.86,.05),'c_ruler5',B,.012,(0,-.12,0)); [bx((-1.47-(0 if k%5 else .035),-.86+k*.0906,1.868),(.07 if k%5 else .14,.012,.056),'c_ink5',B,0,(0,-.12,0)) for k in range(20)]; [tb([(-1.46,s*.44,1.36),(-1.66,s*.48,1.62),(-1.64,s*.52,1.84)],.032,'chr',B) for s in(1,-1)]
    under(B,-1.55,1.45,.50,.32); guards(B,.80,.45,.28,'c_ink5'); lampfront(B,1.34,.47,.62,.12); [tb([(1.0,s*.42,.62),(1.30,s*.47,.62)],.045,'chr',B) for s in(1,-1)]; lampback(B,-1.62,.56,.52,(.12,.12,.10)); bx((-1.50,0,.44),(.10,1.2,.12),'c_ink5',B,.03)
def overdue(B):   # library: a book left open, spectacles in front, a green lamp to read by
    n=15; Y=np.linspace(-1,1,2*n+1); top=lambda u:.86+.30*math.sin(PI*min(1,abs(u))**.62)*(1-.35*abs(u))-.02*abs(u)
    up=[(.93*u,top(u)-.16*math.exp(-(u*11)**2)) for u in Y]; low=[(.93*u,.66+.10*abs(u)) for u in Y[::-1]]
    rings('pages',[[(x,y,z) for y,z in up+low] for x in(-1.72,-1.70,-.85,0,.85,1.70,1.72)],'paint_b',B,.6)
    cov=lambda x:[(x,.99*u,.60+.11*abs(u)) for u in Y]+[(x,.99*u,.655+.11*abs(u)) for u in Y[::-1]]; rings('cover',[cov(x) for x in(-1.86,-1.84,0,1.84,1.86)],'c_cov5',B,.6); hull('spine',[(-1.88,.60,.10,.15),(-1.86,.60,.12,.17),(1.86,.60,.12,.17),(1.88,.60,.10,.15)],'c_cov5',B,2.4,24)
    for s in(1,-1):
        for x in(1.78,-1.78): bx((x,s*.90,.76),(.20,.20,.075),'c_gold',B,.01,(s*.11,0,0))      # brass corners
    o=mesh('rib',[(-.2,.05,.99),(-.2,-.10,.99),(-1.70,.05,.98),(-1.70,-.10,.98),(-1.92,.08,.86),(-1.92,-.07,.86),(-2.06,.02,.56),(-2.06,-.13,.56)],[(0,1,3,2),(2,3,5,4),(4,5,7,6)],M('c_red2'),True,B); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02      # the ribbon
    # spectacles: round lamps in a wire
    for s in(1,-1): cy((1.93,s*.40,.72),.27,.05,'X','chr',B,34,.012); cy((1.95,s*.40,.72),.225,.05,'X','lens',B,34); tb([(1.93,s*.67,.76),(1.78,s*.97,.84),(1.20,s*1.0,.86),(1.02,s*1.0,.76)],.024,'chr',B)
    tb([(1.95,.15,.76),(1.98,0,.83),(1.95,-.15,.76)],.026,'chr',B)
    # the lamp
    tb([(-.62,0,.90),(-.66,0,1.30),(-.56,0,1.56)],.04,'brass',B); cy((-.62,0,.96),.18,.06,'Z','brass',B,28,.015); g=[]; 
    for x in(-.62,-.60,0,.60,.62): g.append([(-.36+.30*math.cos(a),x,1.50+.24*math.sin(a)) for a in np.linspace(-.12,PI+.12,16)]+[(-.36+.26*math.cos(a),x,1.49+.20*math.sin(a)) for a in np.linspace(PI+.12,-.12,16)])
    rings('shade',g,'c_green5',B,.7); cy((-.36,0,1.52),.07,1.0,'Y','c_glow5',B,16,.02); ball((-.36,0,1.76),.05,'brass',B,u=10,v=8)
    under(B,-1.72,1.72,.55,.33); guards(B,.80,.45,.27,'c_cov5'); lampback(B,-1.90,.74,.60,(.04,.18,.09))
def flaky(B):   # bakery: a croissant that is all bonnet, with butter on the roof
    n=13; X=np.linspace(-1.95,1.95,n*4+1); S=[]
    for i,x in enumerate(X):
        u=x/1.95; e=max(0,1-abs(u)**2.3)**.5; seg=(x+1.95)/3.9*9; f=seg-math.floor(seg); f=f if x<0 else 1-f; ridge=1-.13*(1-math.sin(PI*min(1,f*.55+.45))) - .05*(f>.92)
        h=(.14+.47*e)*ridge; w=(.14+.66*e)*ridge; zc=.70+.20*e-.10*abs(u)**3; S.append((x,zc,h,w))
    hull('roll',S,'paint_c',B,2.05,44,1.2)
    hull('scr',[(.12,1.34,.10,.30),(.26,1.36,.17,.42),(.50,1.28,.18,.43),(.74,1.16,.13,.34),(.86,1.07,.05,.20)],'glass',B,2.4,30); tb([(.14,.40*math.cos(a),1.24+.30*math.sin(a)) for a in np.linspace(.05,PI-.05,16)],.035,'chr',B)
    bx((-.34,0,1.56),(.62,.50,.20),'c_butter5',B,.05,(0,.05,.18),3); pot('melt',[(1.36,.50,.46),(1.42,.48,.44),(1.475,.40,.36),(1.49,.30,.26)],'c_butter5',B,2.2,36,x0=-.34)
    for s in(1,-1): pass
    cy((-1.02,0,1.62),.016,.72,'Z','c_wood5',B,8); o=mesh('flag',[(-1.02,0,1.98),(-1.02,0,1.70),(-1.50,.05,1.84)],[(0,1,2)],M('c_red'),False,B); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02; ball((-1.02,0,1.99),.04,'c_gold',B,u=8,v=6)
    # it lies on its baking tray
    pot('tray',[(.44,1.70,.72),(.46,1.78,.78),(.60,1.90,.90),(.62,1.92,.92),(.62,1.88,.88),(.48,1.74,.74)],'c_tray5',B,7,56,caps=False); bx((0,0,.47),(3.4,1.42,.05),'c_tray5',B,.01); under(B,-1.68,1.68,.56,.30); [tb([(s*1.88,-.34,.60),(s*2.04,-.30,.60),(s*2.04,.30,.60),(s*1.88,.34,.60)],.035,'chr',B) for s in(1,-1)]
    guards(B,.82,.45,.24,'c_tray5'); lampfront(B,1.90,.62,.60,.12); lampback(B,-1.92,.62,.56,(.05,.18,.08))
def cannonball(B):   # swimming pool: a swim ring, goggles for headlights, a snorkel, flippers at the back
    A_=np.linspace(0,TAU,64,endpoint=False); r=.34; R=[]
    for a in A_:
        cx_,cy_=1.50*math.copysign(abs(math.cos(a))**.86,math.cos(a)),.63*math.copysign(abs(math.sin(a))**.86,math.sin(a)); nx,ny=math.cos(a)/1.0,math.sin(a)*1.0; l=math.hypot(nx,ny); nx/=l; ny/=l
        R.append([(cx_+nx*r*1.05*math.cos(t),cy_+ny*r*math.cos(t),.88+r*1.02*math.sin(t)) for t in np.linspace(0,TAU,18,endpoint=False)])
    R.append(R[0]); rings('ring',R,'paint_r',B,1.2,False)
    pot('tub',[(.50,1.20,.40),(.62,1.24,.42),(.80,1.24,.42),(.82,1.10,.34)],'c_aqua5',B,3,40); hull('seat',[(-.62,1.04,.20,.26),(-.52,1.10,.30,.30),(-.38,1.06,.26,.29),(-.32,.98,.12,.24)],'c_white',B,3,24); tb([(.42,.19*math.cos(a)*1.1,1.12+.19*math.sin(a)) for a in np.linspace(0,TAU,20,endpoint=False)],.03,'c_ink5',B,True); tb([(.42,0,1.12),(.70,0,.86)],.035,'chr',B)
    # goggles over the front of the ring
    for s in(1,-1): cy((1.80,s*.29,1.04),.245,.20,'X','c_ink5',B,34,.03,.215); cy((1.91,s*.29,1.04),.18,.03,'X','lens',B,30)
    tb([(1.86,.09,1.07),(1.90,0,1.11),(1.86,-.09,1.07)],.035,'c_ink5',B); [tb([(1.74,s*.50,1.05),(1.36,s*.80,1.12),(.70,s*.975,1.10),(.0,s*1.0,1.06),(-.7,s*.98,1.08)],.035,'c_red2',B) for s in(1,-1)]
    # the snorkel, held by the strap
    tb([(1.10,.92,.80),(.86,1.00,.92),(.50,1.02,1.20),(.30,1.0,1.60),(.16,.94,1.96)],.062,'c_org5',B,res=5); cy((.13,.93,2.02),.085,.16,'Z','c_red2',B,20,.02,None,(0,-.25,0))
    ball((-.95,-.72,1.18),.06,'c_white',B,u=12,v=8); cy((-.95,-.72,1.20),.035,.12,'Z','c_white',B,12)
    for s in(1,-1):      # flippers stand up like tail fins
        P=[(-1.46,s*.34,1.12),(-1.62,s*.46,1.12),(-1.52,s*.50,1.12),(-1.36,s*.40,1.12)]; rings('fin',[[(-1.50+a*.10,s*.44+b*.09,1.10) for a,b in se(1,1,2.4,20)],[(-1.62+a*.11,s*.46+b*.10,1.34) for a,b in se(1,1,2.6,20)],[(-1.86+a*.05,s*.50+b*.22,1.70) for a,b in se(1,1,4,20)],[(-2.02+a*.035,s*.53+b*.30,1.98) for a,b in se(1,1,5,20)],[(-2.04+a*.02,s*.53+b*.27,2.02) for a,b in se(1,1,5,20)]],'c_org5',B,.8); [tb([(-1.76,s*.49+d*.12,1.56),(-1.99,s*.53+d*.24,1.96)],.02,'c_red2',B) for d in(-1,0,1)]
    under(B,-1.55,1.55,.54,.34); guards(B,.80,.45,.27,'c_aqua5'); lampback(B,-1.86,.40,.80,(.05,.17,.09)); bx((1.70,0,.50),(.10,1.1,.10),'chr',B,.03); bx((-1.70,0,.50),(.10,1.1,.10),'chr',B,.03)
NEW={'scribble':(scribble,(.37,'pressed','c_red'),1.62,(-2.06,.94,1),2.05,-1.98),'overdue':(overdue,(.37,'spoke','c_gold'),1.50,(-1.92,.62,1),1.98,-1.90),'flaky':(flaky,(.37,'white','c_cream'),1.56,(-1.94,.72,1),1.98,-1.96),'cannonball':(cannonball,(.37,'star','c_blue2'),1.36,(-1.88,.88,1),1.95,-1.90)}
if __name__=='__main__': prizes.write('cars5',NEW)
