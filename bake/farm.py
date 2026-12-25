# THE OPEN STORY, the fields south of the park on a golden afternoon: a lane from the field gate to the level crossing, wheat as high as a house, a meadow, a farmyard with a barn, a field that is being cut, and the big railway. What happens here: src/open/farm/README.md (spoilers).
# Coordinates are those of bake/button.py: x east, y north, 1 unit = 1.75 cm. The park ends at the hedge at y -1290. Crops, grass, animals, trains and the harvester are drawn in the page.
from country import *
import country as C, button_kit as BK
Room.tube=BK.tube_; Room.box=BK.box_(Room.box)
X0,X1,Y0,Y1=876,2508,-2484,-1284; KH=6.; GX,GY=1640,-1290; RX,RY=1640,-2270; AX,AY=1180,-2480      # the gate, the crossing, the arch
s=Room('farm',(X0,X1,Y0,Y1,470)); r=s.rng; SUN=(-.78,.30,.42); s.meta.update(zs=[-6,3,8,14,24,40,66,100,160,240],baseSurf='tile',base=-20.,probes=(100,76),far=3200)
hour(s,SUN,'#6f9fd2','#f3dcae','#ffcf86',1.7,1.6,6); sun=light('SUN',(0,0,0),6.4,(1.,.80,.52),.022); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
M('lawn','lawn','#e6ee94',1,0,46,'#66752f',surf='grass'); M('lane','concrete','#e9c795',.95,0,64,'#a88a60',surf='tile'); M('earth','soil','#d9b27c',1,0,40,'#7d5f3c',surf='rug'); M('barnb','wood','#a3402c',.8,0,46,'#7c2f20'); M('barnk','wood','#5a4638',.85,0,46,'#4a392d'); M('barnf','wood','#c39a6c',.8,0,44,'#9a7650'); M('timd','wood','#8a6440',.75,0,40); M('timb','wood','#c99a66',.7,0,40); M('grey','wood','#a59a8a',.9,0,40,'#8d8375')
M('bkP','brick','#e2a184',.9,0,30,'#915840'); M('bkD','brick','#b98672',.9,0,30,'#6f4a3c'); M('step','stone','#e6d8c2',.8,0,60,'#a89a84'); M('rock','stone','#cfc3b0',.85,0,50,'#8f8574'); M('ball','stone','#a89d90',.95,0,26,'#7c7268'); M('conc','concrete','#d3cab8',.9,0,70,'#968b7a'); M('hedg','lawn','#b6b478',1,0,30,'#46562a',ns=2.4); M('hedg2','paint','#74863a',.7,0,14)
M('lg0','paint','#87983a',.62,0,14); M('lg1','paint','#66822f',.62,0,14); M('ly0','paint','#e8b030',.62,0,14); M('ly1','paint','#d98f26',.62,0,14); M('aut0','paint','#d2561a',.62,0,14); M('aut1','paint','#e39230',.62,0,14); M('barkt','wood','#94775c',1,0,24,'#6d543e',ns=3.2); M('straw','soil','#ffe2a0',1,0,18,'#c9a552',ns=2.); M('strw2','paint','#e8c468',.8,0,12); M('strw3','paint','#c99a3e',.8,0,12); M('muck','soil','#8a6238',1,0,22,'#4d3520',ns=2.4)
M('trim','paint','#f3ead6',.5,0,40); M('tin','plain','#b8b4aa',.45,.7,16); M('rust','plain','#8a4a2a',.8,.2,16); M('steel','plain','#c2bdb2',.28,1,16); M('iron','plain','#33312e',.6,.4,16); M('rfR','shingle','#e88a68',.85,0,84,'#8a4a34'); M('rfS','shingle','#b9a7a0',.85,0,84,'#6a605a'); M('sigR','paint','#d6301e',.35,0,24); M('sigW','paint','#f6efdf',.4,0,24); M('blackh','plain','#07080a',1,0,16); M('tyre','rubber','#26272b',.8,0,10); M('grn','plastic','#2f7a3a',.3,0,30); M('plY','plastic','#f2b62c',.25,0,30); M('drB','paint','#2f5f86',.4,0,40); M('glassd','plain','#28323c',.05,0,16,'#28323c'); M('wat','plain','#4c6a72',.03,0,16,'#3a4c50'); M('mumY','paint','#f2b62c',.6,0,14); M('mumR','paint','#c23a5a',.6,0,14); M('mumW','paint','#f4eee2',.6,0,14); M('poppy','paint','#d8281a',.5,0,14); M('stem','paint','#6b7a3a',.7,0,14)
for k,c in dict(sidB='#e8d6a6',sidE='#ebe6d8').items(): M(k,'paint',c,.6,0,40,c)
# ---------------------------------------------------------------- where everything goes
SC=(1180,-1740); BAY=(1572,-1806); BARN=(1860,2120,-1990,-1810); HEN=(1884,-2092); HEAP=(1996,-2050); PEN=(1702,1834,-2112,-2008); WHEAT=(894,1548,-2108,-1326); CUT=(2146,2486,-2108,-1326); MEAD=(1702,2116,-1764,-1318)
PATHS=[]
def path(P,w,wob=1.): Q=spl(P,10.); PATHS.append((w/2-1,Q,wob)); return Q
LANE=path([(GX,-1240),(GX,-1300),(1640,-1400),(1612,-1500),(1606,-1640),(1600,-1780),(1612,-1960),(1628,-2080),(RX,-2180),(RX,-2370),(1634,-2430),(1570,-2450)],52); path([(1610,-2448),(1500,-2452),(1300,-2452),(1200,-2450),(AX,-2466),(AX,-2500)],50)
ROUND=[(1600,-1512),(1520,-1420),(1400,-1395),(1240,-1392),(1090,-1400),(1010,-1450),(990,-1560),(1000,-1700),(990,-1850),(1000,-1980),(1060,-2050),(1180,-2070),(1340,-2066),(1480,-2060),(1610,-2020)]; path(ROUND,34,.5)
path([(1292,-1392),(1300,-1500),(1288,-1700),(1296,-1900),(1290,-2066)],22,.4); path([(1376,-1395),(1384,-1500),(1372,-1700),(1380,-1900),(1374,-2064)],22,.4)
ringp=lambda R_:[(SC[0]+R_*math.cos(t),SC[1]+R_*math.sin(t)) for t in np.linspace(0,2*math.pi,13)]; path(ringp(44),17,.3); path(ringp(80),17,.3); path([(1000,-1690),(1050,-1700),(1104,-1722)],20,.4); path([(1258,-1758),(1272,-1790),(1294,-1800)],20,.4); path([(1294,-1600),(1340,-1590),(1380,-1604)],20,.4)
path([(1606,-1470),(1700,-1452),(1780,-1470),(1900,-1540),(2000,-1600),(2080,-1590),(2160,-1560)],24)      # over the meadow to the other field
s.meta['paths']=[[round(w-0,1),[[round(float(a),1),round(float(b),1)] for a,b in Q[::3]]] for w,Q,_ in PATHS]
rect=lambda x,y,q,o=0:np.maximum(np.maximum(q[0]-o-x,x-q[1]-o),np.maximum(q[2]-o-y,y-q[3]-o))      # below 0 inside
YARDS=[(1650,2140,-2060,-1792),(1700,1850,-2116,-1990),(1850,2140,-2112,-1990)]
def fields(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); e=.55*np.sin(x*.31+y*.13)+.45*np.sin(y*.37-x*.09+1); p=np.hypot(x-BAY[0],(y-BAY[1]))-32+e
    for w,Q,wob in PATHS: p=np.minimum(p,pd(x,y,Q)-w+e*wob)
    big=3.4*np.sin(x*.05+1)*np.sin(y*.043)+e
    for q in YARDS: p=np.minimum(p,rect(x,y,q)+big)
    p=np.where((np.abs(x-RX)>46)&(np.abs(y-RY)<96),9,p); return p,np.minimum(rect(x,y,WHEAT),rect(x,y,CUT))+e*1.4
def Hx(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); g=4.2*np.sin(x*.0125+1)*np.sin(y*.0135+.5)+2.4*np.sin(x*.027+y*.019+2)+.6*np.sin(x*.055+.4)*np.sin(y*.05)+2.4; g=g+11*np.exp(-((x-SC[0])**2+(y-SC[1])**2)/130.**2); g=g+13*np.exp(-((x-1960)**2+(y+1480)**2)/150.**2)
    m=1-ss((GY-60-y)/90.)
    for q in((1650,2140,-2116,-1790),(PEN[0]-20,PEN[1],PEN[2],PEN[3]),(BAY[0]-20,BAY[0]+40,BAY[1]-20,BAY[1]+20)): m=np.maximum(m,1-ss(rect(x,y,q)/60.))
    m=np.maximum(m,1-ss((y+2140)/60.)); m=np.maximum(m,np.maximum(1-ss((x-X0-20)/50),1-ss((X1-20-x)/50.))); z=KH+g*(1-m); d=np.abs(y-RY); far_=ss((np.abs(x-RX)-46)/14.); z=z+18*(1-ss((d-86)/62.)); z=z-9*far_*(1-ss((d-68)/14.)); z=np.where((np.abs(x-RX)<48)&(d<82),z-5,z); return z-2*(1-ss((np.hypot(x-AX,(y-AY)*1.)-40)/30.))
gx,gy,HG,ground,LAND=heights(X0,X1,Y0,Y1,Hx); s.meta['land']=LAND; use(s,KH,ground); skin(gx,gy,fields,(('lawn','mown'),('lane','tile'),('earth','mown')))
q=np.random.RandomState(3); G=lambda x,y:float(ground(x,y))
def frame_(x0,x1,y0,y1,z,m,n=6): flat(x0,x1,y0,y1,z,m,'far',None,n)
# ---------------------------------------------------------------- the edges: hedges all round, a gate one drives under, the wall of the old embankment
def ends_(x0,x1): hedge(x0,x1,GY-7,GY+12,60,7+int(x0)%5,thick=40.)
ends_(X0+16,GX-92); ends_(GX+92,X1-14); hedge(X0-2,X0+17,Y0+4,GY,66,9,thick=44.); hedge(X1-17,X1+2,Y0+4,GY,64,11,thick=44.); [solid(*b,-30,300) for b in((X0-6,X0+3,Y0,Y1),(X1-3,X1+6,Y0,Y1),(X0,GX-88,GY-4,GY+8),(GX+88,X1,GY-4,GY+8))]
fieldgate(s,GX,GY,KH,'timd','grey',solid); frame_(X0-200,GX-60,Y1-1,-700,KH,'lawn'); frame_(GX+60,X1+200,Y1-1,-700,KH,'lawn'); frame_(GX-60,GX-26,Y1-1,-700,KH,'lawn',2); frame_(GX+26,GX+60,Y1-1,-700,KH,'lawn',2); flat(GX-26,GX+26,Y1-1,-1100,KH,'lane','floor','tile',4); solid(GX-120,GX+120,-1200,-1284,KH-4,KH)
for x0,x1,y0,y1,m in((X0-2600,X0,-3600,1200,'earth'),(X1,X1+2600,-3600,1200,'lawn'),(X0,X1,-5200,Y0-60,'lawn')): frame_(x0,x1,y0,y1,KH-1 if x0!=X0 else 128,m,8)
WZ=118.      # how high the old wall is. Arches, bricked up long ago, all but one
def archface(x0,x1,ax,r_,spring,top,y,m='bkP'):      # a wall that looks north, with a round arch left out
    n=18; V_=[(x0,y,0),(ax-r_,y,0),(ax-r_,y,spring)]; A=[(ax-r_*math.cos(math.pi*i/n),y,spring+r_*math.sin(math.pi*i/n)) for i in range(n+1)]; T_=[(ax-r_*math.cos(math.pi*i/n),y,top) for i in range(n+1)]; V=[*A,*T_,(x0,y,-4),(ax-r_,y,-4),(x0,y,top),(ax+r_,y,-4),(x1,y,-4),(x1,y,top)]; k=2*(n+1); F=[(i,i+1,i+n+2,i+n+1) for i in range(n)]+[(k,k+1,0,n+1,k+2),(k+3,k+4,k+5,2*n+1,n)]
    o=mesh('af',V,F,None,False); o.data.polygons[0].normal.y<0 and o.data.flip_normals(); s.add(o,m,None,'near'); [s.box((ax-(r_+4)*math.cos(t),y+.8,spring+(r_+4)*math.sin(t)),(8.4,3,(r_+4)*math.pi/13-.5),'bkD',None,.3,(0,t,0)) for t in (np.arange(13)+.5)*math.pi/13]
for i in range(14):
    x0=X0+i*(X1-X0)/14; x1=x0+(X1-X0)/14; ax=(x0+x1)/2
    if x0<AX<x1: ax=AX
    open_=x0<AX<x1; r_,sp=(23.5,24.) if open_ else (34.,38.); archface(x0,x1,ax,r_,sp,WZ,-2474.)
    if not open_: bx(ax-r_-2,ax+r_+2,-2481,-2479,-4,sp+r_+2,'bkD',None,0); [bx(ax-r_-.2,ax+r_+.2,-2480,-2478.5,z,z+.6,'step',None,0) for z in(30,)]
    else:
        n=18; V=[(AX-r_*math.cos(math.pi*k/n),y,sp+r_*math.sin(math.pi*k/n)) for y in(-2474,-2520) for k in range(n+1)]; V+=[(AX-r_,-2474,0),(AX-r_,-2520,0),(AX+r_,-2474,0),(AX+r_,-2520,0)]; k=n+1; F=[(i_,i_+1,i_+1+k,i_+k) for i_ in range(n)]+[(0,k,2*k+1,2*k),(n,2*k+2,2*k+3,n+k)]; o=mesh('bar',V,F,None,False); s.add(o,'bkD',None,'near'); [o.data.flip_normals() for _ in(1,) if o.data.polygons[n//2].normal.z>0]
        flat(AX-24,AX+24,-2530,-2483,4.,'lane','floor','tile',4); solid(AX-60,AX-r_+.4,-2530,-2474,-4,WZ); solid(AX+r_-.4,AX+60,-2530,-2474,-4,WZ)
    bx(x0-7,x0+7,-2478,-2468,-4,WZ,'bkP','prop',.6)
bx(X0,X1,-2481,-2467,WZ,WZ+6,'step',None,1.); solid(X0,AX-22,-2500,-2474,-10,320); solid(AX+22,X1,-2500,-2474,-10,320); solid(AX-23,AX+23,-2500,-2474,48,320)
hedge(X0,1090,-2500,-2476,20,31,WZ+3,'far',None,(4,7),44.); hedge(1270,X1,-2500,-2476,22,33,WZ+3,'far',None,(4,7),44.)
# what stands up there: the goods shed with its long roof, a signal and some birches
for x0,x1,m in((940,1420,'bkD'),): bx(x0,x1,-2900,-2640,120,330,m,None,0,'far'); [s.add(fix(mesh('gr',[(a,-2912,330),(a+120,-2912,330),(a+60,-2912,392),(a,-2628,330),(a+120,-2628,330),(a+60,-2628,392)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],None,False)),'rfS',None,'far') for a in range(x0,x1,120)]; [bx(a+24,a+96,-2641,-2637,170,290,'glassd',None,0,'far') for a in range(x0,x1,120)]
for i,x in enumerate((1560,1700,1850,2010,2260,2420,980)): tree_(x,-2560-(i*37)%90,130,6,62,900,('lg0','ly0'),60+i,(6,10),None,124)
# ---------------------------------------------------------------- the big railway: ballast, sleepers, two rails, and planks where the lane goes over
def slab_(x0,x1,y0,y1,z0,z1,m,lm='near',col=None,bev=.4): return bx(x0,x1,y0,y1,z0,z1,m,col,bev,lm)
RZ=24.; CW=44
for a,b,lm in((X0-1900,X0,'far'),(X0,RX-CW,'near'),(RX+CW,X1,'near'),(X1,X1+1900,'far')):
    for e in(1,-1): bx(a,b,RY+e*41-2.6,RY+e*41+2.6,RZ-4,RZ,'steel',None,.8,lm); bx(a,b,RY+e*41-1.1,RY+e*41+1.1,RZ-9,RZ-3,'rust',None,0,lm); bx(a,b,RY+e*41-6,RY+e*41+6,RZ-9.6,RZ-8,'rust',None,.3,lm)
    if lm=='near': n=int((b-a)/36); [bx(a+(i+.5)*(b-a)/n-7,a+(i+.5)*(b-a)/n+7,RY-72,RY+72,RZ-13,RZ-8.6-.5*((i*7)%3),'timd',None,.6) for i in range(n)]
    else: flat(a,b,RY-90,RY+90,RZ-10,'ball','far',None,3)
X_,Y_=np.meshgrid(np.arange(X0,X1+1,16.),np.linspace(-90,90,19)+RY,indexing='ij')
for a,b in((X0,RX-CW-1),(RX+CW+1,X1)): X_,Y_=np.meshgrid(np.linspace(a,b,int((b-a)/9)),np.linspace(-93,93,23)+RY,indexing='ij'); d_=np.abs(Y_-RY); Z_=RZ-10+10.5*np.exp(-((d_-84)/9.)**2)+q.uniform(-.8,.8,X_.shape); s.sheet(X_,Y_,Z_,'ball',None,'near')
def stones(P,m,seed):      # many small stones in one piece
    z_=np.random.RandomState(seed); V_=[];F=[]
    for x,y,z,R in P:
        n=len(V_); a=z_.uniform(0,6.28); k=z_.uniform(.7,1.25,6); D6=[(k[0],0,0),(0,k[1],0),(-k[2],0,0),(0,-k[3],0),(0,0,k[4]*.8),(0,0,-k[5]*.6)]; V_+=[(x+R*(u*math.cos(a)-v*math.sin(a)),y+R*(u*math.sin(a)+v*math.cos(a)),z+R*(w+.25*u)) for u,v,w in D6]; F+=[tuple(n+i for i in f) for f in((0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5))]
    s.add(mesh('sts',V_,F,None,False),m,None,'near')
P=[]
for _ in range(3000):
    x=RX+q.choice((-1,1))*(CW+2+abs(q.normal(0,330))); y=RY+q.choice((-1,1))*q.choice((84,60,20),p=(.6,.24,.16))+q.normal(0,8)
    if X0<x<X1 and abs(abs(y-RY)-41)>7: d_=abs(y-RY); P.append((x,y,RZ-9+10.*math.exp(-((d_-84)/9.)**2)+q.uniform(-.5,1.5),q.uniform(2.,4.6)))
stones(P[:1500],'ball',1); stones(P[1500:],'rock',2)
for e in(1,-1):      # nobody gets onto the line but by the lane
    for a,b in((X0,RX-CW),(RX+CW,X1)): solid(a,b,RY+e*84-5,RY+e*84+5,0,RZ+6)
    solid(RX+e*(CW+1)-1.5,RX+e*(CW+1)+1.5,RY-92,RY+92,0,RZ+5); bx(RX+e*(CW+2)-4,RX+e*(CW+2)+4,RY-94,RY+94,RZ-9,RZ+5,'timd',None,.9)
for a,b in((-88,-47),(-35,35),(47,88)): n=max(3,int((b-a)/11.6)); [bx(RX-CW,RX+CW,RY+a+i*(b-a)/n+.3,RY+a+(i+1)*(b-a)/n-.3,RZ-5,RZ+.04,'grey',None,.35) for i in range(n)]
for e in(1,-1): bx(RX-CW,RX+CW,RY+e*41-2.6,RY+e*41+2.6,RZ-4,RZ+.05,'steel',None,.3); [bx(RX-CW,RX+CW,RY+e*41+o-3.1,RY+e*41+o+3.1,RZ-4,RZ-.10,'iron',None,0) for o in(-5.8,5.8)]
flat(RX-CW,RX+CW,RY-94,RY+94,RZ,None,'phys','wood',3) if False else solid(RX-CW,RX+CW,RY-90,RY+90,RZ-6,RZ,'wood')
for e in(1,-1):      # St Andrew's cross, two lamps, a bell, and the box beside it
    x,y=RX+e*62,RY+e*112; z=G(x,y); s.cyl((x,y,z+70),3.2,144,'sigW','Z','prop',14,.4); s.box((x,y,z+3),(18,18,10),'conc','prop',1.); f=e
    for a_ in(.5,-.5): s.box((x,y+f*4,z+134),(66,2.4,11),'sigW',None,.3,(0,a_,0)); [s.box((x+u*math.cos(a_)*25,y+f*5.4,z+134-u*math.sin(a_)*25),(14,.6,11.2),'sigR',None,0,(0,a_,0)) for u in(1,-1)]
    s.box((x,y+f*4,z+100),(44,3,22),'blackh',None,.6); s.cyl((x,y,z+146),9,5,'steel','Z',None,22,.8)
    s.box((x+e*18,y,z+20),(24,20,40),'tin','prop',1.2); s.box((x+e*18,y,z+41),(27,23,3),'tin',None,.8)
s.meta['lamps']=[[round(RX+e*62+u*13,1),round(RY+e*112+e*6,1),round(G(RX+e*62,RY+e*112)+100,1),e] for e in(1,-1) for u in(1,-1)]
# ---------------------------------------------------------------- a railway for toys: from the bay down the lane, over the crossing, and into the arch. Level with the ground
TRK=spl([(1560,-1788),(1578,-1822),(1596,-1880),(1612,-1960),(1628,-2080),(RX,-2180),(RX,-2370),(1630,-2428),(1590,-2450),(1500,-2455),(1300,-2454),(1220,-2452),(1188,-2462),(AX,-2484),(AX,-2520)],6.)
def gz(x,y): return RZ+.05 if abs(y-RY)<90 and abs(x-RX)<CW else 4. if y<-2483 else G(x,y)
T_=np.gradient(TRK,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); N_=np.stack([-T_[:,1],T_[:,0]],1)
for e in(1,-1):
    V_=[(*(p+n_*(e*3+a)),gz(*(p+n_*e*3))+h+.03) for p,n_ in zip(TRK,N_) for a,h in((-.42,.10),(-.30,.24),(.30,.24),(.42,.10))]; o=mesh('tr',V_,[(4*i+k,4*i+k+1,4*i+k+5,4*i+k+4) for i in range(len(TRK)-1) for k in range(3)],None,False); o.data.polygons[1].normal.z<0 and o.data.flip_normals(); s.add(o,'steel',None,'near')
for i,(p,t) in enumerate(zip(TRK,T_)):
    if abs(p[1]-RY)>92 and i%1==0: n_=np.array((-t[1],t[0])); a,b,c,d=gz(*(p+n_*4.4)),gz(*(p-n_*4.4)),gz(*(p+t*3)),gz(*(p-t*3)); s.box((*p,(a+b+2*gz(*p))/4+.03),(1.7,9.4,.24),'timd',None,.05,(math.atan2(a-b,8.8),-math.atan2(c-d,6.),math.atan2(t[1],t[0])))
s.meta['tin']=[[round(float(a),1),round(float(b),1),round(gz(a,b)+.2,2)] for a,b in TRK]
# ---------------------------------------------------------------- the barn: a way through, boards up under the roof, and a hatch
bx0,bx1,by0,by1=BARN; EZ,TZ=168.,268.; LZ=72.; mid=(by0+by1)/2; DW=52
flat(bx0,bx1,by0,by1,KH+.12,'conc','near','tile',12)
for e,x in((-1,bx0),(1,bx1)):
    boards(by0,mid-DW,x,KH,EZ,'barnb','y'); boards(mid+DW,by1,x,KH,EZ,'barnb','y'); boards(mid-DW,mid+DW,x,KH+128,EZ,'barnb','y')
    n=18
    for i in range(n): y=by0+(i+.5)*(by1-by0)/n; h=(TZ-EZ)*(1-abs(y-mid)/(mid-by0)); bx(x-1.2,x+1.2,y-(by1-by0)/n/2+.2,y+(by1-by0)/n/2-.2,EZ,EZ+h,'barnb',None,.25)
    for o in(-DW,DW): bx(x-3,x+3,mid+o-3.4,mid+o+3.4,KH,KH+131,'trim','prop',.4)
    bx(x-3,x+3,mid-DW-3,mid+DW+3,KH+128,KH+135,'trim',None,.4); bx(x+e*4,x+e*5.6,mid-DW-39,mid+DW+39,KH+136,KH+140,'iron',None,.3)
    for o in(1,-1):      # doors slid aside
        hw=13 if e<0 and o<0 else 19; c=mid+o*(DW+1+hw); bx(x+e*3,x+e*6,c-hw,c+hw,KH+1.5,KH+134,'barnb','prop',.4); [bx(x+e*6,x+e*7,c-hw,c+hw,KH+z,KH+z+6,'trim',None,.3) for z in(3,64,126)]; [s.box((x+e*6.6,c,KH+z),(1,math.hypot(hw*2-6,56),5),'trim',None,.2,(k*math.atan2(56,hw*2-6),0,0)) for z,k in((36,1),(98,-1))]
HX=1990; boards(bx0,HX-26,by0,KH,EZ,'barnb'); boards(HX+26,bx1,by0,KH,EZ,'barnb'); boards(HX-26,HX+26,by0,KH,LZ-.6,'barnb'); boards(HX-26,HX+26,by0,LZ+58,EZ,'barnb'); boards(bx0,bx1,by1,KH,EZ,'barnb')
for o in(-26,26): bx(HX+o-2.4,HX+o+2.4,by0-3,by0+2,LZ-3,LZ+60,'trim','prop',.4)
bx(HX-28,HX+28,by0-3,by0+2,LZ+57,LZ+62,'trim',None,.4); bx(HX-3,HX+3,by0-46,by0+40,LZ+74,LZ+80,'timd',None,.6); s.cyl((HX,by0-40,LZ+70),5,3,'iron','X',None,18,.3); s.tube([(HX+4.8,by0-40,LZ+70),(HX+4.8,by0-40,LZ+34)],.5,'timb'); [bx(HX+o*47-20,HX+o*47+20,by0-4.6,by0-2.4,LZ,LZ+58,'barnb',None,.4) for o in(1,-1)]; [bx(HX+o*47-20,HX+o*47+20,by0-5.6,by0-4.6,LZ+z,LZ+z+5,'trim',None,.2) for o in(1,-1) for z in(3,50)]
ro=math.atan2(TZ-EZ,(by1-by0)/2); L_=math.hypot(TZ-EZ,(by1-by0)/2)+16
for e in(1,-1): s.box(((bx0+bx1)/2,mid+e*((by1-by0)/4+4),(EZ+TZ)/2+1),(bx1-bx0+30,L_,3.4),'rfR',None,.6,(-e*ro,0,0))
for x in np.linspace(bx0+4,bx1-4,6):      # the frame
    for y in(by0+5,by1-5,by0+48): bx(x-3.6,x+3.6,y-3.6,y+3.6,KH,EZ,'timd','prop',.5)
    bx(x-3,x+3,by0,by1,EZ-7,EZ,'timd',None,.5); [s.box((x,mid+e*(by1-by0)/4,(EZ+TZ)/2-5),(5,L_-18,6),'timd',None,.4,(-e*ro,0,0)) for e in(1,-1)]
bx(bx0,bx1,mid-3,mid+3,TZ-12,TZ-4,'timd',None,.4)
bx(bx0+2,bx1-2,by0+2,by0+49,LZ-3,LZ,'barnf','wood',.3); [bx(bx0+2,bx1-2,by0+2+i*7.8,by0+2+i*7.8+.3,LZ-.1,LZ+.05,'barnk',None,0) for i in range(1,6)]; bx(bx0+2,bx1-2,by0+46,by0+50,LZ-9,LZ-2.8,'timd',None,.5)
UP0,UP1,UPY=1884,2078,by1-26      # up along the north wall, over to the other side on a wide board, and there is the hay
def plankway(a,b,w,m='barnf',n=3,cleats=True):
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); rz=math.atan2(d[1],d[0]); pi_=-math.asin(d[2]/L); R=Euler((0,pi_,rz)).to_matrix(); c=(a+b)/2
    for i in range(n): v=R@Vector((0,(i-(n-1)/2)*w/n,-1.)); s.box(tuple(c+np.array(v)),(L,w/n-.3,2.),m,None,.3,(0,pi_,rz))
    s.box(tuple(c+np.array(R@Vector((0,0,-1.)))),(L,w,2.),None,'wood',0,(0,pi_,rz),'phys')
    if cleats: [s.box(tuple(a+d*t+np.array(R@Vector((0,0,.06)))),(.9,w-1,.2),'barnk',None,0,(0,pi_,rz)) for t in np.arange(.06,.97,14/L)]
plankway((UP0,UPY,KH+.2),(UP1,UPY,LZ-8),24); plankway((UP1-1,UPY,LZ-8),(bx1-6,UPY,LZ-8),36,'barnf',4,False); plankway((2098,UPY-8,LZ-8),(2098,by0+44,LZ+.05),26,'barnf',3); [bx(x-3,x+3,UPY-14,UPY-10,KH,G_-3,'timd','prop',.4) for x,G_ in((1980,LZ-36),(2082,LZ-9),(2112,LZ-9))]; [bx(x-3,x+3,UPY+8,UPY+12,KH,G_-3,'timd','prop',.4) for x,G_ in((1980,LZ-36),(2082,LZ-9))]
def bale(x,y,z,rz,k=1.,m='straw',col='prop'): s.box((x,y,z+9.6*k),(54*k,25*k,19*k),m,col,2.6,(0,0,rz),seg=2); [s.box((x+u*math.cos(rz)*13*k,y+u*math.sin(rz)*13*k,z+9.6*k),(.7,25.3*k,19.3*k),'sigR',None,0,(0,0,rz)) for u in(1,-1)]
for i in range(4):      # a stack beside the way up
    for j in range(3-i//2):
        i<3 and bale(1900+j*56+i*7,mid+DW+3,KH+i*19.4,.02*(j-1))
for x,y,z,rz in((1893,by0+18,LZ,.1),(1880,by0+36,LZ,1.5),(1893,by0+16,LZ+19.4,-.05),(2088,by0+15,LZ,.04),(2084,by0+15,LZ+19.4,.12),(1935,by0+14,LZ,.05)): bale(x,y,z,rz)
def straw(n,x0,x1,y0,y1,seed,z=None,lm='share',k=(2.5,5.)):
    z_=np.random.RandomState(seed); V_=[];F=[]
    for _ in range(n):
        x,y,a,L=z_.uniform(x0,x1),z_.uniform(y0,y1),z_.uniform(0,3.14),z_.uniform(*k); c,d=math.cos(a)*L/2,math.sin(a)*L/2; e=(-math.sin(a)*.16,math.cos(a)*.16); h=(G(x,y) if z is None else z)+z_.uniform(.10,.3); i=len(V_); V_+=[(x-c-e[0],y-d-e[1],h),(x+c-e[0],y+d-e[1],h),(x+c+e[0],y+d+e[1],h+.05),(x-c+e[0],y-d+e[1],h+.05)]; F.append((i,i+1,i+2,i+3))
    s.add(mesh('sw',V_,F,None,False),'strw2',None,lm)
straw(900,bx0+4,bx1-4,by0+52,by1-10,5,KH+.12,'near'); straw(420,bx0+4,bx1-4,by0+4,by0+46,6,LZ,'near'); straw(700,1700,2140,-2100,-1795,8)
[light('AREA',(x,mid,EZ-10),60000,(1.,.86,.62),50,(x,mid,0)) for x in(1930,2050)]; [light('AREA',(x,mid,KH+62),30000,(1.,.84,.58),40,(x,mid+e*60,KH+12)) for x in(1925,2045) for e in(1,-1)]      # and below the loft, or the straw is black
# ---------------------------------------------------------------- the yard: hen house, the heap below the hatch, a kennel, the pen, churns, a trough, a tractor that has seen better days
hx,hy=HEN
[bx(hx+a*36-3,hx+a*36+3,hy+b*20-3,hy+b*20+3,0,KH+22,'timd','prop',.5) for a in(1,-1) for b in(1,-1)]; bx(hx-42,hx+42,hy-26,hy+26,KH+18,KH+21,'barnf','prop',.4); boards(hx-41,hx+41,hy-25,KH+21,KH+56,'sidB'); boards(hx-41,hx-26,hy+25,KH+21,KH+56,'sidB'); boards(hx-6,hx+41,hy+25,KH+21,KH+56,'sidB'); boards(hx-26,hx-6,hy+25,KH+42,KH+56,'sidB'); [boards(hy-25,hy+25,hx+e*41,KH+21,KH+56,'sidB','y') for e in(1,-1)]
s.box((hx,hy,KH+59.6),(96,68,3),'rfS','prop',.6,(-.10,0,0)); bx(hx+10,hx+30,hy+26,hy+27.4,KH+32,KH+48,'glassd',None,0); [bx(hx+20+o-1,hx+20+o+1,hy+26,hy+28.4,KH+31,KH+49,'trim',None,.2) for o in(-11,0,11)]; bx(hx+8,hx+32,hy+26,hy+28.6,KH+48,KH+50.4,'trim',None,.2); plankway((hx-16,hy+56,KH+.2),(hx-16,hy+26,KH+21),16,'barnf',2); s.meta['hen']=[hx-16,hy+40]
x,y=HEAP; a=np.linspace(0,2*np.pi,30,endpoint=False); rr=np.array([0,12,24,32,38,42]); zz=np.array([24.,24.,23.6,19.,8.,0.]); P_=[[(x+R_*1.18*(1+.05*math.sin(3*t+1)*(R_>13))*math.cos(t),y+R_*(1+.05*math.sin(5*t)*(R_>13))*math.sin(t),KH-.6+z+(.5*math.sin(t*7+R_) if 13<R_<40 else 0)) for t in a] for R_,z in zip(rr,zz)]; v,f=grid(np.array(P_),True); s.add(fix(mesh('heap',v,f,None,True)),'muck','rug','near')
z_=np.random.RandomState(4); leaves(s,[(x+44*u*math.cos(t),y+37*u*math.sin(t),KH+float(np.interp(u*40,rr,zz))+.4) for u,t in zip(z_.uniform(0,1,900)**.6,z_.uniform(0,6.28,900))],'strw3',(1.4,3.4),4,'near',.3); plankway((x-88,y,KH+.15),(x-43,y,KH+19.6),26,'barnf',3); plankway((x-43,y,KH+19.6),(x-22,y,KH+24.2),26,'barnf',1); plankway((x-22,y,KH+24.2),(x+3,y,KH+24.7),26,'barnf',1); s.tube([(x+16,y+26,KH+20),(x+20,y+30,KH+88)],1.3,'timb',False,None,8); [s.tube([(x+16+o,y+26,KH+22),(x+15+o,y+25,KH+8)],.4,'steel') for o in(-3,-1,1,3)]
KN=(1762,-1822); kx,ky=KN; [boards(ky-17,ky+17,kx+e*24,KH,KH+27,'drB','y') for e in(1,)]; boards(kx-24,kx+24,ky+17,KH,KH+27,'drB'); boards(kx-24,kx+24,ky-17,KH,KH+27,'drB'); boards(ky-17,ky-10,kx-24,KH,KH+27,'drB','y'); boards(ky+10,ky+17,kx-24,KH,KH+27,'drB','y'); boards(ky-10,ky+10,kx-24,KH+20,KH+27,'drB','y')
for e in(1,-1): s.box((kx,ky+e*10,KH+33),(58,25,2.4),'rfR',None,.4,(-e*.66,0,0)); s.add(fix(mesh('kg',[(kx+e*24,ky-18,KH+27),(kx+e*24,ky+18,KH+27),(kx+e*24,ky,KH+41)],[(0,1,2)],None,False)),'drB',None,'near')
solid(kx-26,kx+26,ky-18,ky+18,KH+27,KH+40); flat(kx-24,kx+24,ky-17,ky+17,KH+.3,'barnk','near',None); s.lathe((kx-44,ky+22,KH),[(0,1),(5,1),(6.4,5.4),(7.6,5.6),(9,0)],'sigR','prop',24); s.lathe((kx-44,ky+22,KH+4),[(0,0),(5.8,0)],'wat',None,24); s.meta['kennel']=[kx-6,ky,KH+.4]
p0,p1,p2,p3=PEN; rails([(p0,p3-34),(p0,p3)],(20,40),36,'timd',52); rails([(p0,p2),(p0,p2+22)],(20,40),36,'timd',52); rails([(p0,p2),(p1,p2)],(20,40),66,'timd',52); rails([(p1,p2),(p1,p3)],(20,40),55,'timd',52); rails([(p0,p3),(p1,p3)],(20,40),66,'timd',52); straw(260,p0+4,p1-4,p2+4,p3-4,9); s.meta['pen']=list(PEN)
for i,(x,y) in enumerate(((1842,-1836),(1828,-1822),(1846,-1818))): s.lathe((x,y,KH),[(0,0),(9,0),(9.4,2),(9.4,26),(5,33),(5,38),(7,39),(7,41),(0,42)],'tin','prop',24); [s.tube([(x+e*9,y,KH+24),(x+e*12,y,KH+27),(x+e*9,y,KH+31)],.7,'tin') for e in(1,-1)]
tx,ty=2070,-1772; [s.box((tx+o[0],ty+o[1],KH+14),o[2],'step','prop',.9) for o in((0,-13,(78,4,22)),(0,13,(78,4,22)),(-38,0,(4,30,22)),(38,0,(4,30,22)))]; flat(tx-36,tx+36,ty-12,ty+12,KH+21,'wat','near',None); s.tube([(tx+30,ty+22,KH),(tx+30,ty+22,KH+40),(tx+30,ty+8,KH+40),(tx+30,ty+6,KH+34)],1.2,'steel',False,'prop',8)
def tractor(x,y,rz):
    T=R2(x,y,rz); z=KH; s.box(T(26,0,z+38),(62,24,26),'sigR','prop',4.,(0,0,rz)); s.box(T(-16,0,z+34),(34,34,18),'sigR','prop',2.,(0,0,rz)); [s.cyl(T(-22,e*30,z+32),32,15,'tyre','Y','prop',34,2.,rot=(0,0,rz)) for e in(1,-1)]; [s.cyl(T(-22,e*32,z+32),18,13,'plY','Y',None,26,1.,rot=(0,0,rz)) for e in(1,-1)]; [s.cyl(T(44,e*22,z+17),17,9,'tyre','Y','prop',28,1.4,rot=(0,0,rz)) for e in(1,-1)]; [s.cyl(T(44,e*23,z+17),9,8,'plY','Y',None,20,.6,rot=(0,0,rz)) for e in(1,-1)]
    for e in(1,-1):
        for i in range(14): t=i*2*math.pi/14; s.box(T(-22+32*math.cos(t),e*30,z+32+32*math.sin(t)),(3,14,4),'tyre',None,.4,(0,-t+.4*e*0,rz))
        s.box(T(-22,e*24,z+62),(40,18,3),'sigR',None,1.,(0,0,rz))
    s.tube([T(24,-6,z+50),T(24,-6,z+86)],1.8,'iron',False,None,10); s.lathe(T(-20,0,z+50),[(0,0),(9,1),(11,4),(11,5),(0,3)],'iron',None,20); s.tube([T(-4,0,z+44),T(-10,0,z+66)],1.1,'iron'); s.tube([T(-10+7*.3*math.cos(t),9*math.sin(t),z+66+9*math.cos(t)) for t in np.linspace(0,2*math.pi,20,endpoint=False)],.9,'iron',True); [s.lathe(T(57,e*7,z+42),[(0,0),(3,0),(3.4,2),(0,2.4)],'trim',None,16) for e in(1,-1)]; [s.box(T(58,0,z+30+i*3),(.8,16,1.2),'iron',None,0,(0,0,rz)) for i in range(6)]
tractor(1772,-2160+40 if False else -1935,.5) if False else tractor(1908,-1770,.18)
def windpump(x,y,H=300):
    z=G(x,y); c=[(1,1),(1,-1),(-1,-1),(-1,1)]; w=lambda h:20*(1-.78*h/H)
    for a,b in c: s.tube([(x+a*w(0),y+b*w(0),z-2),(x+a*w(H),y+b*w(H),z+H)],1.5,'tin',False,'prop',6)
    for k in range(7):
        h0,h1=k*H/7,(k+1)*H/7
        for i in range(4): (a,b),(a2,b2)=c[i],c[(i+1)%4]; k and s.tube([(x+a*w(h0),y+b*w(h0),z+h0),(x+a2*w(h0),y+b2*w(h0),z+h0)],.8,'tin',res=4); s.tube([(x+a*w(h0),y+b*w(h0),z+h0),(x+a2*w(h1),y+b2*w(h1),z+h1)],.5,'tin',res=4)
    s.cyl((x,y,z+H+6),5,14,'rust','Z',None,16,.6); s.lathe((x+42,y+22,z),[(0,0),(24,0),(24,30),(23,30),(23,3)],'tin','prop',34); s.lathe((x+42,y+22,z+25),[(0,0),(23,0)],'wat',None,34); s.tube([(x,y,z+H*.4),(x,y,z+28),(x+22,y+11,z+30)],1.,'rust'); s.meta['pump']=[x,y,round(z+H+6,1)]
windpump(2064,-1700)
# ---------------------------------------------------------------- the middle of the wheat: whoever scares the birds away
x,y=SC; z=G(x,y); s.cyl((x,y,z+58),2.6,122,'timd','Z','prop',12,.4); s.cyl((x,y,z+92),2.,112,'timb','X',None,12,.4)
o=s.lathe((x,y,z+46),[(20,0),(17,16),(13,34),(14,44),(8,52),(0,53)],'drB',None,26); o.scale=(1.1,.7,1)
for e in(1,-1): s.tube([(x+e*10,y,z+92),(x+e*30,y,z+92),(x+e*46,y,z+89)],[8,6.6,6.2],'drB',False,None,12); s.tube([(x+e*7,y,z+50),(x+e*8,y+1,z+28)],[7.4,6.6],'barnk',False,None,12); leaves(s,[(x+e*z_.uniform(46,56),y+z_.uniform(-4,4),z+z_.uniform(82,93)) for _ in range(60)],'strw2',(2,4),5+e,'near'); leaves(s,[(x+e*8+z_.uniform(-6,6),y+z_.uniform(-5,5),z+z_.uniform(20,30)) for _ in range(60)],'strw2',(2,4),15+e,'near')
ball(s,(x,y,z+110),13,'step',(1,.95,1.05)); s.lathe((x,y,z+118),[(24,0),(23,1.4),(12,2),(11,14),(8,17),(0,17)],'strw3',None,30); s.tube([(x+13.4*math.cos(t),y+12.8*math.sin(t),z+121) for t in np.linspace(0,2*math.pi,24,endpoint=False)],1.4,'sigR',True); [s.cyl((x+e*5,y-12.2+.5,z+112),2.1,1.2,'blackh','Y',None,14,.1) for e in(1,-1)]; s.tube([(x+u,y-12.6,z+104.6+.05*u*u) for u in np.linspace(-6,6,9)],.6,'blackh'); s.tube([(x,y-12.6,z+109),(x,y-19,z+107.6)],[2.2,.5],'aut1',False,None,10); s.meta['scare']=[x,y]
[s.tube([(x+math.cos(t)*12,y+math.sin(t)*9,z+97),(x+math.cos(t+.5)*12,y+math.sin(t+.5)*9,z+96)],2.6,'sigR') for t in np.arange(0,6.28,.5)]; s.box((x+6,y-11,z+82),(7,1.6,24),'sigR',None,.6,(0,.1,0))
# ---------------------------------------------------------------- along the lane: the oak at the bay, an honesty box for eggs, fences, milestones
RED,YEL,GRN=('aut0','aut1'),('ly0','ly1','aut1'),('lg0','lg1','ly1')
TREES=[(1540,-1866,9),(1690,-1392,8),(2100,-1360,9),(1720,-1744,7),(1836,-1340,7),(2130,-1790,8)]
for (x,y,k),(H,cr,n,ms) in zip(TREES,((150,92,2000,GRN),(130,74,1500,YEL),(150,90,1800,GRN),(120,64,1200,RED),(130,72,1400,GRN),(130,70,1300,YEL))): tree_(x,y,H,k,cr,n,ms,int(x))
for i,(x,y) in enumerate(((1574,-1222),(1720,-1180),(1480,-1190),(1900,-1190),(2100,-1170),(1240,-1180),(1000,-1200),(2400,-1200),(2680,-1500),(2740,-1900),(2660,-2250),(700,-1500),(640,-1900),(700,-2300),(2900,-2360),(560,-2440))): tree_(x,y,140,8,78,900,(GRN,YEL,GRN)[i%3],100+i,(7,12),None,KH)
far_house(2860,-1720,-math.pi/2,320,'bkP','rfR',230); far_house(330,-1700,math.pi/2,300,'sidE','rfS',230)
rails([(1700,-1318),(1696,-1420)],step=64); rails([(1692,-1500),(1690,-1640),(1690,-1764)],step=66); rails([(1690,-1766),(1760,-1770),(1840,-1764),(1870,-1766)],step=62); rails([(1964,-1768),(2020,-1766)],step=60); rails([(2124,-1330),(2122,-1500)],step=66); rails([(2126,-1620),(2124,-1764)],step=66)
EX,EY=1562,-1560; z=G(EX,EY); s.box((EX,EY,z+7),(20,34,14),'barnf','prop',.6); s.box((EX,EY,z+25),(18,32,22),'trim','prop',.8); s.box((EX,EY+16,z+25),(15.4,.5,19),'blackh',None,0); s.box((EX,EY+16.3,z+24.6),(15.4,.4,.9),'sidE',None,0); s.box((EX,EY,z+38),(24,38,2.6),'rfR',None,.5,(0,.10,0)); s.box((EX+9.4,EY,z+25),(1.2,24,17),'drB',None,.4); [ball(s,(EX+10.4,EY+o,z+27),3.4,'sidE',(.35,.8,1.05),n=16) for o in(-7,0,7)]; s.meta['eggs']=[EX+10,EY,z+14]
for x,y,m in((1668,-1326,'mumY'),(1610,-1330,'mumW'),(1704,-1790,'mumR')): flowerc(x,y,G(x,y),m,1.5,int(x))
for i in range(60):      # poppies along the wheat
    e=q.choice((0,1,2)); x,y=((1556+q.normal(0,5),q.uniform(-2080,-1340)),(q.uniform(900,1540),-1322+q.normal(0,3)),(1650+q.normal(0,7),q.uniform(-1760,-1500)))[e]
    if min(pd(x,y,Q)-w for w,Q,_ in PATHS)<3: continue
    z=G(x,y); h=q.uniform(8,15); s.tube([(x,y,z-1),(x+.6,y,z+h)],.22,'stem',False,None,4); s.lathe((x+.6,y,z+h),[(0,0),(1.6,.6),(2.6,2.4),(2.2,2.6),(.4,1.)],('poppy','poppy','mumW')[i%3],None,9)
for x,y,R in((1890,-1640,9),(1925,-1660,7),(1860,-1600,8),(1990,-1420,8),(2020,-1444,6.4)): z=G(x,y); s.lathe((x,y,z-1),[(R*1.5,0),(R*1.1,R*.32),(R*.5,R*.72),(0,R*.8)],'muck','rug',18)
BALES=[(2204,-1348,.2),(2300,-1346,-.1),(2452,-1350,.9),(2468,-2094,.7)]; s.meta['bales']=[]
def roundbale(x,y,rz,R=33,w=58,col='prop'):
    z=G(x,y); o=s.cyl((x,y,z+R-.6),R,w,'straw','Y',col,40,4.,rot=(0,0,rz)); T=R2(x,y,rz)
    for e in(1,-1): s.tube([T((R*.9-t*R*.13)*math.cos(t*6.283),e*(w/2+.1),z+R-.6+(R*.9-t*R*.13)*math.sin(t*6.283)) for t in np.linspace(0,6,110)],.5,'strw3',res=4)
    [s.cyl((x+u*math.cos(rz+math.pi/2),y+u*math.sin(rz+math.pi/2),z+R-.6),R+.2,.7,'sigW','Y',None,40,0,rot=(0,0,rz)) for u in(-18,0,18)]; leaves(s,[T(R*math.cos(t),z_.uniform(-w/2,w/2),z+R-.6+R*math.sin(t)) for t in z_.uniform(0,6.28,150)],'strw2',(1.4,3.),int(x),'near')
[roundbale(*b) for b in BALES]
BARE=[[x,y,k*1.5+3] for x,y,k in TREES]+[[x,y,12] for x,y in((GX-89,GY),(GX+89,GY))]+[[2064+a*20,-1700+b*20,3] for a in(1,-1) for b in(1,-1)]+[[2106,-1678,26]]; BEDS=[[tx-42,tx+42,ty-18,ty+24],[EX-14,EX+14,EY-20,EY+20],[1850,1970,-1800,-1745]]
# ---------------------------------------------------------------- the farm's race
G_=lambda x,y,w=17,st='ttape',z=.1:(x,y,G(x,y)+z,w,st); K_=KH+.2; hxp=HEAP[0]
s.course([[G_(1606,-1690),G_(1610,-1610),G_(1598,-1512),G_(1520,-1420),G_(1400,-1395),G_(1240,-1392),G_(1090,-1400),G_(1010,-1450),G_(990,-1560),G_(1000,-1700),G_(990,-1850),G_(1000,-1980),G_(1060,-2050),G_(1180,-2070),G_(1340,-2066),G_(1480,-2060),G_(1600,-2020),G_(1690,-1970),G_(1790,-1964),G_(1850,-2000),G_(1875,-2030),(hxp-88,HEAP[1],K_,20,'wood'),(hxp-43,HEAP[1],KH+19.7,20,'wood'),(hxp-22,HEAP[1],KH+24.3,20,'wood'),(hxp+14,HEAP[1],KH+24.9,20,'air'),(hxp+70,HEAP[1],KH+1,22,'air'),G_(2150,-2050,22),G_(2300,-2062,22),G_(2420,-2040,22),G_(2460,-1960,22),G_(2424,-1860,22),G_(2310,-1770,22),G_(2220,-1800,22),G_(2164,-1880,20),(2110,mid,K_,20,'wood'),(1990,mid,K_,20,'wood'),(1870,mid,K_,20,'wood'),G_(1780,-1880,20),G_(1690,-1850),G_(1624,-1784)]])
for k in range(len(s.P)):
    if s.St[k] in('ttape','lawn'): s.P[k,2]=float(ground(*s.P[k][:2]))+.1
M('chalk','paint','#f7f4ec',1,0,24)
for idx in s.segs(('ttape',)): s.tapes(idx,'near','chalk',lambda x,y:float(ground(x,y))+.28)
for q_ in range(2):
    for b in range(15): c=s.P[0]+s.T[0]*(q_*1.3)+s.R[0]*((b-7)*17/15); (q_+b)%2 and s.box((c[0],c[1],G(c[0],c[1])+.28),(17/15*.96,1.25,.06),'chalk',None,0,lm='share')
for k,x,y in(('cork',1740,-1890),('can',1690,-2030),('marble',1130,-1744),('marble',1232,-1716),('ball',1960,-1560),('can',1500,-2440),('crayon',1420,-2440),('cork',1300,-1396)): s.prop(k,x,y,G(x,y)+.3,x*.1)
dome(s,'dusk' if False else 'day',SUN,'#d8d2b8'); s.meta.update(title='The fields',walls=[X0,X1,Y0-60,Y1+60,470],dome=7.5,haze=[.94,.80,.56,.00042],bare=BARE,beds=BEDS,square=[82,-66],wheat=list(WHEAT),stub=list(CUT),scareyard=0)
ex_,ey_=np.meshgrid(np.arange(X0,X1+1,4.),np.arange(float(Y1),Y0-1,-4.),indexing='ij'); p_,w_=fields(ex_,ey_); ed=np.minimum(np.minimum(p_,w_)-.8,np.minimum(np.minimum(ex_-X0-22,X1-22-ex_),np.minimum(GY-10-ey_,ey_-Y0-14))); ed=np.where(np.abs(ey_-GY)<14,np.where(np.abs(ex_-GX)<82,np.minimum(p_,3),ed),ed); ed=np.minimum(ed,np.abs(ey_-RY)-100)
for b in BEDS: ed=np.minimum(ed,-rect(ex_,ey_,(b[0],b[1],b[2],b[3]))*-1)
s.meta['land']['edge']=edges(ex_,ey_,ed); ck=np.minimum(p_-1.2,-np.minimum(rect(ex_,ey_,WHEAT),rect(ex_,ey_,CUT))-1.5); s.meta['land']['crop']=edges(ex_,ey_,ck)
if __name__=='__main__': main(s,(1640,-1600,28),nearsize=int(os.environ.get('NEAR',4096)),floorsize=int(os.environ.get('FLOOR',4096)),farsize=int(os.environ.get('FAR',2048)))
