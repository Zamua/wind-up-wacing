# 1. THE PLAYGROUND, ten past four. Deep night, the moon, one lamp. From the deck of the climbing tower down the slide, through the sandcastle, off the seesaw, under the swings, into the drain.
from homekit import *
DZ=72; TX=(-146,96,21,84,6.53,3.5*math.pi)   # the tube slide: middle, radius, height at the top, fall per radian, how far round
TUBE=[(TX[0]+TX[2]*math.sin(a),TX[1]-TX[2]*math.cos(a),TX[3]-1-11.2-a*TX[4],14) for a in np.linspace(.35,TX[5],24)]
s=Room('play',(-200,200,-125,140,150)); r=s.rng; SUN=(-.45,.55,.62); s.meta.update(zs=[1.4,6,14,28,50,76,110],baseSurf='grass'); hour(s,SUN,'#16264e','#3a5488','#6a86c0',.42,.8,3)
M('mown','lawn','#d6f0a0',1,0,34,'#5c7434',surf='grass')
oneway(s,([(-178,40,DZ,30,'deck'),(-158,40,DZ,30,'deck')],[(-130,40,DZ,20.6,'deck'),(-122.8,40,DZ+.05,20,'chute'),(-119,40,DZ-.55,20,'chute'),(-100,40,DZ-9,20,'chute'),(-62,40,DZ-34,20,'chute'),(-30,40,DZ-51,20,'chute'),(-10,41,14.4,20,'chute',-6),(6,45,11.6,19,'chute',-14),(17,56,10.2,18,'chute',-18),(19,71,9.2,18,'chute',-18),(13,83,8.0,17,'chute',-12),(3,90,6.9,16,'chute',-3),(-3,91.5,6.3,15,'chute'),(-9,90,6.06,13,'disc'),(-22,87,6.06,12,'disc'),(-38,89.6,6.06,13,'disc'),(-41,91,5.94,14,'board'),(-51,95,5.9,14,'board'),(-66,99,.7,15,'board'),(-72,100,.05,16,'lawn'),(-92,101,0,17,'lawn'),(-114,95,0,16,'lawn'),(-132,86,0,16,'lawn'),(-150,82,0,15,'lawn'),(-164,72,0,14,'lawn'),(-168.6,56,0,14,'lawn'),(-168.5,38,0,14,'lawn'),(-168,14,0,14,'lawn'),(-163,-12,0,16,'lawn'),(-147,-34,0,16,'lawn'),(-122,-46,0,16,'lawn'),(-90,-49,0,16,'lawn'),(-56,-49,.05,14,'lawn'),(-44,-49,.6,14,'saw'),(12,-49,14.5,14,'saw'),(64,-49,27.4,14,'saw'),(74,-49,29,14,'air'),(102,-49,18,16,'air'),(126,-49,0,18,'lawn'),(142,-48,0,18,'lawn'),(158,-40,0,17,'lawn'),(170,-22,0,17,'lawn'),(173,0,0,17,'lawn'),(167,24,0,16,'lawn'),(154,39,.04,16,'lawn'),(142,44.4,.55,15,'lawn'),(134.5,46,1.32,15,'lawn'),(130.8,46,1.36,15,'sand'),(126,45.6,1.47,15,'sand'),(116,44,1.6,15,'sand'),(98,41,1.6,15,'sand'),(76,46,1.6,13,'sand'),(56,45,1.6,15,'sand'),(43,37,1.6,16,'sand'),(38.5,22,1.6,16,'sand'),(40.6,8,1.6,16,'sand'),(42,3,1.35,16,'lawn'),(42.7,0,1.355,16,'lawn'),(43.4,-3,1.33,16,'lawn'),(45,-10,.7,16,'lawn'),(47,-18,.04,16,'lawn'),(49,-36,0,16,'lawn'),(45,-56,0,16,'lawn'),(31,-73,0,16,'lawn'),(8,-83,0,16,'lawn'),(-20,-87,0,16,'lawn'),(-52,-95,0,16,'lawn'),(-84,-104,0,16,'lawn'),(-116,-106,0,16,'lawn'),(-146,-98,0,16,'lawn'),(-164,-85.5,0,16,'lawn'),(-176,-80.4,.4,15,'lawn'),(-188,-80,.8,14,'pipe'),(-199,-80,-2,14,'pipe')]))
for i in range(len(s.P)):     # keep the made stretches as straight planes
    if s.St[i]=='saw': s.P[i][2]=.6+(s.P[i][0]+44)*(27.4-.6)/108
short(s,[(-158,43,DZ,24),(-149,54,DZ,22),(-146,66,DZ,16),*TUBE,(-167,84,.4,16),(-168,66,.1,15)],(-134,40),(-168,60))
s.build('chuteY'); s.startline('near')
# ---- ground
flatp(s,-200,200,-125,140,0,'lawn','floor','grass',36)
for idx in s.segs(('board',)): s.sweep(idx,lambda w:[(-w/2-.6,0),(w/2+.6,0),(w/2+.6,-1.1),(-w/2-.6,-1.1)],'timber','wood')
# where the grass path climbs to a board, the sandpit or the pipe there is earth under it: without it a car drives in under the sand. At the sandpit it is seen, with its own light and sides
hi=[i for i in range(len(s.P)) if s.St[i]=='lawn' and s.P[i][2]>.03]; own=set()
for j,i in enumerate(hi):
    if j==0 or i!=hi[j-1]+1: k=j
    if j+1==len(hi) or hi[j+1]!=i+1:
        seen='sand' in(s.St[hi[k]-1],s.St[i+1]); own|=set(hi[k:j+1]) if seen else set()
        mound=range(max(0,hi[k]-1),min(len(s.P),i+2))
        if not seen: s.sweep(mound,lambda w:[(-w/2-4,-1.6),(-w/2-.4,0),(w/2+.4,0),(w/2+4,-1.6)],'mown','grass',False,lm='phys'); continue
        # it widens towards the pit until it fills the whole opening between the boards: no way in under the sand. As high above the lawn as the rest of the path
        A=[]
        for q in mound: P_,w=s.P[q],s.Wd[q]/2+.4; e=w+max(0,(11.6 if P_[0]>100 else 12.6)-w)*min(1,max(0,(P_[2]-.35)/.75)); A.append([P_+s.R[q]*a+Vector((0,0,b+.035)) for a,b in((-e-3.6,-1.6),(-e,0),(-w,0),(-w/2,0),(0,0),(w/2,0),(w,0),(e,0),(e+3.6,-1.6))])
        A=np.array(A); s.sheet(A[...,0],A[...,1],A[...,2],'mown','grass')
for idx in s.segs(('lawn',)):
    if own&set(idx): idx=[i for i in idx if s.St[i]=='lawn' and i not in own]
    s.sweep(idx,lambda w:[(-w/2-.2,.035),(w/2+.2,.035)],'mown',None,False,lm='share')
# ---- the tower
TX0,TX1,TY0,TY1=-186,-122,12,68
for x in(TX0+3,(TX0+TX1)/2,TX1-3):
    for y in(TY0+3,TY1-3): s.cyl((x,y,(DZ+44)/2 if x!=(TX0+TX1)/2 else DZ/2),2.3,DZ+44 if x!=(TX0+TX1)/2 else DZ,'timber','Z','wood',18,.2)
for q in range(8): s.box((TX0+4+q*8,40,DZ-1.1),(7.7,56,2.2),'timber','wood',.2)
[s.box(((TX0+TX1)/2,y,DZ-3.6),(64,2.6,3),'timber',None,.2) for y in(TY0+4,TY1-4)]
def rail(x0,y0,x1,y1,m,holes=True):
    L=math.hypot(x1-x0,y1-y0); rz=math.atan2(y1-y0,x1-x0); s.box(((x0+x1)/2,(y0+y1)/2,DZ+10),(L,1.2,17),m,'prop',.6,(0,0,rz)); s.box(((x0+x1)/2,(y0+y1)/2,DZ+20),(L,2,1.8),'timber','prop',.3,(0,0,rz))
rail(TX0+4,TY0+2,(TX0+TX1)/2-1,TY0+2,'polyB'); rail((TX0+TX1)/2+1,TY0+2,TX1-4,TY0+2,'polyR'); rail(TX0+4,TY1-2,(TX0+TX1)/2-10,TY1-2,'polyR'); rail(TX0+2,TY0+4,TX0+2,TY1-4,'polyB'); rail(TX1-2,TY0+4,TX1-2,29,'polyG' if 'polyG' in MATS else 'chuteG'); rail(TX1-2,51,TX1-2,TY1-4,'chuteG')
for yy in(28.6,51.4): s.box((TX1-3,yy,DZ+16),(3,1.8,34),'chuteY','prop',.4)
s.box((TX1-3,40,DZ+33),(3,24.6,5),'chuteY',None,.4)
rz_=DZ+44; [s.add(mesh('rf',[(TX0-5,40+sg*36,rz_-6),(TX1+5,40+sg*36,rz_-6),(TX1+5,40,rz_+22),(TX0-5,40,rz_+22),(TX0-5,40+sg*36,rz_-8),(TX1+5,40+sg*36,rz_-8),(TX1+5,40,rz_+20),(TX0-5,40,rz_+20)],[(0,1,2,3) if sg<0 else (0,3,2,1),(4,7,6,5) if sg<0 else (4,5,6,7),(0,4,5,1),(1,5,6,2),(0,3,7,4)],None,False),'polyR' if sg>0 else 'polyB',None) for sg in(1,-1)]
s.box(((TX0+TX1)/2,40,rz_+21.6),(76,3,2.4),'timber',None,.4); s.box((TX0+1,40,rz_+6),(1.4,40,14),'chuteY',None,.3) if False else None
for q in range(7): s.box((TX0-6-0*q,40,6+q*10),(1.8,20,2),'timber','prop',.2)
[s.box((TX0-6,40+sg*11,DZ/2+4),(2.2,2.2,DZ+18),'timber','prop',.2) for sg in(1,-1)]
lampm(s,'fairy','#ffc46a',6,4)
for q in range(13): x=TX0+q*5.4; z=DZ+36-3*math.sin(q*math.pi/12*3)**2; s.glow((x,TY0+1,z),'#ffc46a',.5,.9,tw=.2); q%2 or light('POINT',(x,TY0+4,z-1),900,(1.,.7,.36),.6)
light('POINT',((TX0+TX1)/2,40,DZ+36),9000,(1.,.66,.32),3); s.lathe(((TX0+TX1)/2,40,DZ+36),[(0,-3),(2.4,-2),(2.6,1),(1.2,3)],'fairy',None,18,'none'); s.glow(((TX0+TX1)/2,40,DZ+36),'#ffc46a',2.0,.8); s.tube([((TX0+TX1)/2,40,DZ+39),((TX0+TX1)/2,40,rz_+20)],.2,'black')
# ---- the big slide
for idx in s.segs(('chute',)):
    s.sweep(idx,lambda w:[(-w/2-1.0,6.2),(-w/2-.2,6.4),(-w/2+.1,1.2),(-w/2+1.2,.1),(-w/2+2.4,0),(w/2-2.4,0),(w/2-1.2,.1),(w/2-.1,1.2),(w/2+.2,6.4),(w/2+1.0,6.2),(w/2+.8,-.8),(-w/2-.8,-.8)],'chuteY','plastic')
    for sg in(1,-1): s.sweep(idx,lambda w:[(sg*(w/2+.4)+1.0*math.cos(a),6.4+1.0*math.sin(a)) for a in np.linspace(0,2*np.pi,10,endpoint=False)[::-1]],'chuteY',None)
for x in(-86,-46,-22):
    i=s.near(x,40); z=s.P[i][2]; [s.cyl((x,40+sg*9,(z-1)/2),1.5,z-1,'steel','Z','prop',16,0) for sg in(1,-1)]; s.box((x,40,z-2.0),(2,20,1.6),'steel',None,.2)
# ---- the tube slide, the other way down
hx,hy,HR,HZ,HP,HA=TX; pts=[(-146,64.5,HZ-.9),(-146,69,HZ-.95)]+[(hx+HR*math.sin(t),hy-HR*math.cos(t),HZ-1-t*HP) for t in np.linspace(.12,HA,84)]
s.tube(pts,11.6,'chuteG',False,None,14)
def inner(pts,R,m,n=26):      # the inside of a tube: what is seen in there, and what the cars drive on
    P=np.array(pts,float); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); A=np.cross(T_,[0,0,1.]); A/=np.linalg.norm(A,axis=1,keepdims=True); B_=np.cross(A,T_); G=np.array([[P[i]+R*(A[i]*math.cos(a)+B_[i]*math.sin(a)) for a in np.linspace(0,2*np.pi,n,endpoint=False)] for i in range(len(P))]); v,f=grid(G,True); o=mesh('in',v,f,None,True); q=o.data.polygons[n//2]; c=G[0].mean(0)
    if q.normal.dot(Vector(c)-q.center)<0: o.data.flip_normals()
    return s.add(o,m,'plastic')
inner(pts,11.2,'chuteGi'); [light('POINT',tuple(Vector(pts[k])+Vector((0,0,6))),700,(.45,1.,.62),1.5) for k in range(6,86,9)]
s.tube([(-146+12.2*math.cos(a),64.6,HZ-.9+12.2*math.sin(a)) for a in np.linspace(0,2*np.pi,30,endpoint=False)],1.4,'chuteY',True,None,8)
for k in range(1,10):   # rings where the pieces meet
    j=2+k*8; p=Vector(pts[j]); q=(Vector(pts[j+1])-Vector(pts[j-1])).normalized(); a=q.cross(Vector((0,0,1))).normalized(); b=a.cross(q); s.tube([tuple(p+a*12*math.cos(t)+b*12*math.sin(t)) for t in np.linspace(0,2*np.pi,26,endpoint=False)],.8,'chuteY',True,None,6)
s.cyl((hx,hy,DZ/2),2,DZ,'steel','Z','prop',18,.1); d=(Vector(pts[-1])-Vector(pts[-2])).normalized(); c=Vector(pts[-1]); a=d.cross(Vector((0,0,1))).normalized(); b=a.cross(d); s.tube([tuple(c+a*12*math.cos(t)+b*12*math.sin(t)) for t in np.linspace(0,2*np.pi,30,endpoint=False)],1.3,'chuteY',True,None,8)
# ---- the sandpit
sx0,sx1,sy0,sy1=27,134,-2,86; X,Y=np.meshgrid(np.linspace(sx0+1,sx1-1,90),np.linspace(sy0+1,sy1-1,76),indexing='ij')
SP=s.P[[i for i in range(len(s.P)) if s.St[i]=='sand' and s.P[i][2]>-.5 or i in own]][:,:2]; dd=np.min(np.hypot(X[...,None]-SP[None,None,:,0],Y[...,None]-SP[None,None,:,1]),-1); hill=np.clip((dd-8.5)/9,0,1); Z=1.55+hill*(1.6+fbm(X*.07,Y*.07,4,3)*5.5+1.2)-.10*np.exp(-((dd-3.2)/.8)**2); ed=np.minimum(np.minimum(X-sx0,sx1-X),np.minimum(Y-sy0,sy1-Y)); Z=1.4+(Z-1.4)*np.clip(ed/6,0,1); Zs=Z.copy()   # its outermost row dips into the grass: no slit where they meet
for e in(0,-1): Zs[e]=np.minimum(Zs[e],1.3); Zs[:,e]=np.minimum(Zs[:,e],1.3)
s.sheet(X,Y,Zs,'sand','rug')
zf=lambda x,y: float(Z[int(np.clip((x-sx0-1)/(sx1-sx0-2)*89,0,89)),int(np.clip((y-sy0-1)/(sy1-sy0-2)*75,0,75))])
for (c,d_) in((((sx0+sx1)/2,sy1,2),(sx1-sx0+4,4,5)),((sx1,17,2),(4,36,5)),((sx1,72,2),(4,30,5)),((sx0,42,2),(4,90,5)),((29.7,sy0,2),(7.4,4,5)),((93.9,sy0,2),(82.2,4,5))): s.box(c,d_,'timber','prop',.5)
# the castle: a gate to drive through, four towers, a wall with teeth, a moat of footprints
gx,gy=72,46; i=s.near(gx,gy); ga=math.atan2(s.T[i][1],s.T[i][0]); ga+=math.pi if math.cos(ga)<0 else 0; nG=Vector((-math.sin(ga),math.cos(ga),0)); tG=Vector((math.cos(ga),math.sin(ga),0))
def tower(x,y,R,h,flag=None):
    z=zf(x,y)-1; q=np.linspace(0,h,7); s.lathe((x,y,z),[(0,0)]+[(R*(1.12-.16*u/h)+.12*math.sin(u*2.3),u) for u in q]+[(R*1.12,h+.4),(R*1.12,h+1.8),(0,h+1.8)],'sandwall','rug',26); [s.box((x+math.cos(a)*R*.95,y+math.sin(a)*R*.95,z+h+3.0),(R*.36,R*.34,2.6),'sandwall',None,.2,(0,0,a)) for a in np.arange(0,6.2,6.2832/7)]
    if flag: s.cyl((x,y,z+h+8),.22,13,'pine','Z',None,8,0); thin(s,[(x,y,z+h+14.4),(x,y,z+h+9.2),(x+6.8,y+1.4,z+h+11.8)],flag)
for sg,fl in((1,'xred'),(-1,'xblue')): p=Vector((gx,gy,0))+nG*sg*11.4; tower(p.x,p.y,5.0,19,fl)
wv=[];hw=6.6; ys=np.linspace(-9,9,37)      # the arch over the gate
arc=[(y,(9.6*math.sqrt(max(0,1-(y/hw)**2)) if abs(y)<hw else 0)) for y in ys]; V_=[];F_=[]
for k_,off in enumerate((-2.6,2.6)):
    for y,zz in arc: p=Vector((gx,gy,1.2))+nG*y+tG*off; V_+=[(p.x,p.y,1.2+zz),(p.x,p.y,18.0)]
n_=len(arc)
for i_ in range(n_-1):
    a0,b0=2*i_,2*(n_+i_); F_+=[(a0,a0+1,a0+3,a0+2),(b0,b0+2,b0+3,b0+1),(a0,a0+2,b0+2,b0),(a0+1,b0+1,b0+3,a0+3)]
o=mesh('gate',V_,F_,None,False); s.add(o,'sandwall','rug'); [s.box(tuple(Vector((gx,gy,19.2))+nG*y),(5.4,2.0,2.6),'sandwall',None,.2,(0,0,ga)) for y in(-7.5,-3.8,0,3.8,7.5)]
for sg,(ax,ay) in((1,(88,74)),(1,(48,72)),(-1,(66,18)),(-1,(92,14))): tower(ax,ay,4.4,13+3*(ax>86),'orange' if ax==88 else None)
def swall(a,b,h=9): a,b=Vector(a),Vector(b); L=(b-a).length; rz=math.atan2(b.y-a.y,b.x-a.x); c=(a+b)/2; s.box((c.x,c.y,h/2+.6),(L,3.4,h),'sandwall','rug',.5,(0,0,rz)); [s.box(tuple(a+(b-a)*((q+.5)/max(1,int(L/4)))+Vector((0,0,h+1.6))),(2,3.4,2),'sandwall',None,.2,(0,0,rz)) for q in range(int(L/4))]
gp=lambda sg:tuple((Vector((gx,gy,0))+nG*sg*15)[:2])+(0,)
swall(gp(1),(50,69,0)); swall((52,72,0),(84,74,0)); swall(gp(-1),(68,22,0)); swall((70,18,0),(88,14,0))
s.lathe((110,20,zf(110,20)-.4),[(0,.2),(5.4,.2),(6.6,12),(7.1,12.2),(7.1,13.2),(6.2,13.2),(5.2,1.2),(0,1.2)],'polyR','prop',30); s.tube([(110+6.8*math.cos(t),20,zf(110,20)+12+6*math.sin(t)*.9) for t in np.linspace(0,math.pi,16)],.35,'steel')
s.box((112,72,zf(112,72)+.9),(20,2.0,1.1),'polyB','prop',.4,(0,.08,.5)); s.box((101.6,66.4,zf(101,66)+.6),(9,6.4,.7),'polyB','prop',.4,(0,.10,.5)); s.box((122,77.4,zf(122,77)+1.8),(2.2,7,1.4),'polyB',None,.5,(0,0,.5))
# ---- the seesaw: down at this end, up at the other. The first car over tips it
A0=math.atan2(27.4-.6,108); s.box((10,-49,14-.95),(112,14,1.8),'polyR','wood',.3,(0,-A0,0)); 
for sg in(1,-1): s.sweep([i for i in range(len(s.P)) if s.St[i]=='saw'],lambda w:[(sg*(w/2)-.5,-.5),(sg*(w/2)-.5,1.3),(sg*(w/2)+.5,1.3),(sg*(w/2)+.5,-.5)],'chuteY','plastic')
s.add(mesh('piv',[(-2,-60,0),(22,-60,0),(10,-57,13),(-2,-38,0),(22,-38,0),(10,-41,13)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)],None,False),'polyB','prop'); s.cyl((10,-49,12.4),1.6,24,'steel','Y',None,18,.1)
for x,z in((-28,4.6),(46,22.9)):     # a handle for each child, both on the left side
    s.cyl((x,-49-8.4,z+6),.8,12,'steel','Z',None,14,.1); s.cyl((x,-49-8.4,z+12),.8,9,'black','Y',None,14,.2)
# ---- the swings, over the landing
SX,sy_=-112,-50
for y in(sy_-34,sy_+34):
    for sg in(1,-1): s.tube([(SX+sg*24,y,0),(SX,y,86)],1.7,'polyB',False,'prop',12)
s.cyl((SX,sy_,86),1.9,76,'polyB','Y',None,20,.1)
for y,a in((sy_-15,.52),(sy_+15,-.36)):
    L=74; ex,ez=SX+L*math.sin(a),86-L*math.cos(a); [s.tube([(SX,y+sg*8,85),(ex,y+sg*8,ez+1)],.34,'steel',False,None,6) for sg in(1,-1)]; s.box((ex,y,ez),(8,18,1.6),'black' if y<sy_ else 'polyR','prop',.5,(0,-a,0))
# ---- the culvert: a pipe in a brick wall, and in it goes
cx,cy=-187,-80; ring=[]; Rr=13.2
V_=[];F_=[]; n=40; a=np.linspace(0,2*np.pi,n,endpoint=False)
for t in a: V_.append((cx,cy+Rr*math.cos(t),12.4+Rr*math.sin(t)))
for t in a: c_,s_=math.cos(t),math.sin(t); k=min(30/max(abs(c_),1e-6),(20 if s_>0 else 13.4)/max(abs(s_),1e-6)); V_.append((cx,cy+k*c_,12.4+k*s_))
F_=[(i_,(i_+1)%n,(i_+1)%n+n,i_+n) for i_ in range(n)]; o=mesh('hw',V_,[f[::-1] for f in F_],None,False); (o.data.flip_normals() if o.data.polygons[0].normal.x<0 else None); s.add(o,'sewer','prop'); s.box((cx+.8,cy,33.4),(5,64,2.6),'concr','prop',.4)
P=np.array([[(x,cy+Rr*math.cos(t),12.4+Rr*math.sin(t)) for t in a] for x in np.linspace(cx+1.6,cx-12.6,5)]); v,f=grid(P,True); o=mesh('pp',v,f,None,True); s.add(o,'concr','tile'); 
if o.data.polygons[0].normal.dot(Vector((0,cy,12.4))-o.data.polygons[0].center*Vector((0,1,1)) if False else Vector((0,cy-o.data.polygons[0].center.y,12.4-o.data.polygons[0].center.z)))<0: o.data.flip_normals()
s.tube([(cx+1.8,cy+(Rr+1.2)*math.cos(t),12.4+(Rr+1.2)*math.sin(t)) for t in a],1.3,'concr',True,None,8); s.box((cx-6,cy,-1.2),(14,24,1),'wetc','tile',0,(0,-.02,0)); 
flatp(s,-186,-164,-87,-73,.10,'wetc','near','tile',4)
light('POINT',(-195,cy,13),2600,(.35,.9,.8),2.5)
[s.box((cx+2.2,cy+q*4.4,12.4+Rr-3),(.7,.7,5+2*(abs(q)<2)),'iron',None,0) for q in(-2,2)]
sign(s,'psign',(-62,-74,26),30,17,.16,'art3',.8,'timber'); [s.cyl((-62+math.cos(.16+math.pi/2)*q-1.2,-74+math.sin(.16+math.pi/2)*q-.6,17),1.2,34,'timber','Z','prop',12,0) for q in(-11,11)]
# ---- roundabout, spring duck, bench, bin, lamp, trees, hedge, the houses beyond
rx,ry=-22,104; s.cyl((rx,ry,5),29,2.0,'polyB','Z','wood',48,.4); s.cyl((rx,ry,2.4),4,4.8,'steel','Z','prop',20,0); [s.tube([(rx+27*math.cos(q),ry+27*math.sin(q),6),(rx+26*math.cos(q),ry+26*math.sin(q),25),(rx+8*math.cos(q),ry+8*math.sin(q),25),(rx+3*math.cos(q),ry+3*math.sin(q),6)],.9,'chuteY',False,'prop',10) for q in np.arange(.4,6.4,2*math.pi/5)]
[s.add(mesh('pie',[(rx,ry,6.06)]+[(rx+27*math.cos(q+t),ry+27*math.sin(q+t),6.06) for t in np.linspace(0,math.pi/5,7)],[(0,k+1,k+2) for k in range(6)],None,False),'polyR',None) for q in np.arange(0,6.2,2*math.pi/5)]
bx,by=128,112; s.tube([(bx+3.2*math.cos(t),by+3.2*math.sin(t),1+t*.42) for t in np.linspace(0,2*np.pi*4,90)],.8,'steel',False,'prop',8); ball(s,(bx,by,18),8,'duck',(1.25,.8,.8),'prop',28); ball(s,(bx-8,by,29),5.4,'duck',n=26); ball(s,(bx-13.4,by,28.4),2.4,'orange',(1.3,1.1,.45)); [ball(s,(bx-11,by+q*3.2,31),.9,'black') for q in(1,-1)]; s.cyl((bx-7,by,24.4),.8,16,'steel','Y',None,12,.1)
bench(s,20,-104,math.pi/2); s.lathe((62,-106,0),[(0,0),(7,0),(7.6,20),(8.2,21),(8.2,23),(6.8,23)],'leafd','prop',26); post(s,78,-100,96,'#ffb45a',52000); lost(s,(76.4,-98.2,27),math.pi*.62,10)
tree(s,-62,128,6,66,3,(34,3600),lm='far'); tree(s,176,112,7,70,5,(38,4200),lm='far'); tree(s,180,-106,6,62,8,(32,3400),lm='far')
for (x0,x1,y) in((-200,-90,137),(-34,140,137)): leaves(s,[(r.uniform(x0,x1),y+r.uniform(-4,3),r.uniform(0,34)) for _ in range(int((x1-x0)*22))],'leafd',(2,3.6),int(x1),'far'); s.box(((x0+x1)/2,y+1,16),(x1-x0,7,32),'leafd','prop',.5,lm='far')
for sg in(1,-1): leaves(s,[(sg*197+r.uniform(-4,3),r.uniform(-60 if sg<0 else -120,134),r.uniform(0,30)) for _ in range(3600)],'leafd',(2,3.6),9+sg,'far'); s.box((sg*198,40,14),(6,190,28),'leafd','prop',.5,lm='far')
leaves(s,[(r.uniform(-165,200),-122+r.uniform(-3,4),r.uniform(0,24)) for _ in range(5200)],'leafd',(2,3.6),19,'far'); s.box((18,-123,11),(366,6,22),'leafd','prop',.5,lm='far')
# fallen things to knock over, and a few fireflies
for x,y,k in((-60,-26,'ball'),(140,-20,'ball'),(12,-66,'ball'),(-96,76,'ball')): s.prop(k,x,y,0,0)
fr=np.random.RandomState(6)
for q in range(34): s.glow((fr.uniform(-180,185),fr.uniform(-110,125),fr.uniform(3,18)),'#c9ff5a',.26,1.0,tw=fr.uniform(.4,.9))
dome(s,'yard',SUN); moon(s,0,tuple(-Vector(SUN)),3.0,(.52,.70,1.)); s.glow((78,-100,93),'#ffb45a',.1,.1)
light('AREA',(-10,-30,90),30000,(.45,.6,1.),120,(-10,0,0))
s.meta.update(title='Playground',lawn=dict(circles=[[bx,by,5],[hx,hy,3]],rects=[[sx0-2.5,sx1+2.5,sy0-2.5,sy1+2.5],[-201,-160,-94,-66],[-2,22,-61,-37],[-190,-120,10,70]]))
if __name__=='__main__': main(s,(-20,-10,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
