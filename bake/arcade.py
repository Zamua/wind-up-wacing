# SLICE O'CLOCK, pizza and arcade, after closing.
from mapkit import *
s=Room('arcade',(-140,140,-106,106,108)); s.bg.inputs[1].default_value=.05; A=s.ART; r=s.rng; s.meta.update(zs=[1.4,6,14,22,30,44,66])
lamp(s,'neonp','#ff2f8f',7,7); lamp(s,'neonc','#22dcf2',6,6.5); lamp(s,'neony','#ffc53a',7,6); lamp(s,'neonv','#8a4bff',7,7); lamp(s,'neong','#6dff8a',5,5); lamp(s,'neonr','#ff3a24',7,7); lamp(s,'lampr','#ff5a2a',4,4); lamp(s,'tubew','#e8ecff',9,7); lamp(s,'ember2','#ff7a24',12,6)
TZ,HZ,CZ=26.,20.,14.
s.course([[(56,-78,0,17,'tape'),(10,-78,0,17,'tape'),(-40,-78,0,17,'tape'),(-84,-77,0,16,'tape'),(-108,-66,0,15,'tape'),(-118,-44,.03,13,'card'),(-119,-14,8.5,12.5,'card'),(-117,16,18,12.5,'card'),(-107,40,25.4,12.5,'card',-3),(-88,53,TZ+.55,13,'card'),(-74,57,TZ,14,'ttape'),(-54,56,TZ,14,'ttape'),(-34,61,TZ,14,'ttape'),(-14,71,TZ,14,'ttape'),(4,73.5,TZ,14,'air'),(28,72,HZ,19,'ice'),(46,70.5,HZ,20,'ice'),(66,66,HZ,20,'ice'),(84,56,HZ,17,'ice'),(90.6,47.6,HZ+.12,12.5,'plastic'),(95,38.4,HZ+.02,12.5,'plastic'),(98,27,16,12.5,'plastic'),(100,14,8,12.5,'plastic'),(99,2,1.6,13,'plastic'),(95,-6,0,15,'soft'),(84,-13,0,15,'soft'),(70,-14.5,0,14,'soft'),(58,-14,.05,13,'skee'),(44,-14,4.0,13,'skee'),(20,-14,6.0,13,'skee'),(0,-14,8.2,13,'skee'),(-8,-14,11,13,'skee'),(-15,-14,15.0,13,'air'),(-44,-14,CZ,14,'ttape'),(-56,-14,CZ,13,'ttape'),(-61.5,-14.0,CZ+.10,12.5,'plastic'),(-67.6,-15.5,CZ+.12,12.5,'plastic'),(-73.3,-21.0,12.7,12.5,'plastic',-4),(-74.9,-28.8,9.3,12.5,'plastic',-8),(-71.9,-36.1,5.7,12.5,'plastic',-7),(-65.7,-40.3,2.6,12.5,'plastic',-4),(-55,-41,.45,12.5,'plastic'),(-44,-41,0,13,'tape'),(0,-41,0,13,'tape'),(44,-41,0,13,'tape'),(76,-43,0,14,'tape'),(98,-50,0,15,'tape'),(105,-63,0,15,'tape'),(97,-75,0,16,'tape'),(80,-78,0,17,'tape')]])
s.build('plasticb',(408,83,18)); s.startline()
x0,x1,y0,y1,H=s.B
X,Y=np.meshgrid(np.linspace(x0,x1,30),np.linspace(y0,y1,24),indexing='ij'); s.sheet(X,Y,X*0,'acarpet','cloth','floor'); s.box((0,0,-1.55),(290,222,3),'white','cloth',0,lm='phys')
def wall(c,d,m='plum',lm='far',col='prop'): return s.box(c,d,m,col,0,lm=lm)
M('wallr','paint','#4a1622',.6,0,40)
wall((x0-1.5,0,H/2),(3,218,H),'wallr'); wall((x1+1.5,0,H/2),(3,218,H),'wallr'); wall((0,y1+1.5,H/2),(286,3,H),'wallr'); wall((0,y0-1.5,H/2),(286,3,H)); s.box((0,0,H+1),(286,218,2),'navy',None,0,lm='far')
for sg in(1,-1): s.box((0,sg*105.4,3),(280,1.2,6),'black',None,.2); s.box((sg*139.4,0,3),(1.2,210,6),'black',None,.2)
s.box((0,105.6,40),(280,.8,1.4),'chrome',None,.2); s.box((-139.6,0,40),(.8,210,1.4),'chrome',None,.2)
for i in range(28): s.box((-135+i*10,105.7,37.5),(9.8,.5,3.4),'pinw' if i%2 else 'pinr',None,0); s.box((-139.7,-100+i*7.6,37.5),(.5,7.4,3.4),'pinw' if i%2 else 'pinr',None,0)
# ---- the aisle: machines on both sides
C=[(.35,1.,.4),(1.,.65,.9),(1.,.4,.22),(.3,.85,1.),(.7,.4,1.),(1.,.35,.6)]
for i in range(13):
    x=-97+i*13.4; k=(i*5+1)%6; cabinet(s,x,-96.5,0,math.pi/2,k,11.6,42,17); light('AREA',(x,-83,25),1150,C[k],9,(x,-66,0))
for i in range(12):
    x=-83+i*13.4; k=(i*5+3)%6
    if i==7: continue
    cabinet(s,x,-57.5,0,-math.pi/2,k,11.6,42,17); light('AREA',(x,-71,25),1150,C[k],9,(x,-90,0))
x=-83+7*13.4; s.box((x,-58,13),(10,11,26),'pinr','prop',.6);
for q in range(120): a,b=r.uniform(0,6.28),r.random()**.5*4.9; h=26.8+r.random()*9*(1-(b/5.4)**2); s.lathe((x+b*math.cos(a),-58+b*math.sin(a),h),[(.95*math.sin(t),-.95*math.cos(t)) for t in np.linspace(0,math.pi,6)],('xred','duck','xgreen','xblue','tang','pinw')[q%6],None,9)
s.cyl((x,-58,38.6),5.4,2.4,'pinr','Z',None,30,.4); s.box((x,-64,12),(4,.6,5),'chrome',None,.2)
for q in(-1,1): neontube(s,[(x+q*5.2,-58+5.2*w_,z) for w_,z in((-1,26.4),(-1,37.6))],'neonp',.2)
# ---- behind the machines: cables, dust and the light of the vents
for i in range(12):
    if i==7: continue
    x=-83+i*13.4; [glowbox(s,(x+q*1.6,-50.48,10+q%2*0),(.7,.12,5),('neonc','neonp','neony')[i%3]) for q in(-1.5,-.5,.5,1.5)]; light('AREA',(x,-47.5,10),330,((.2,.85,1.),(1.,.3,.6),(1.,.75,.3))[i%3],6,(x,-36,0))
    k_=r.uniform(-.15,.15); u_=np.linspace(0,1,26); hi_=lambda q:.34+5.2*(1-min(1,q/.42))**2.2; ea_=lambda k:(lambda k:k*k*(3-2*k))(max(0,min(1,k))); pts=i<11 and [(x+4+12*q**1.3,-48.62-2.9*ea_((hi_(q)-.6)/3.6)+.35*math.sin(q*9+i)*min(1,q*4)+k_*q,hi_(q)) for q in u_]; pts and s.tube(pts,.28,('black','cream','orange')[i%3])
s.box((-20,-48.5,.7),(9,1.1,1.2),'cream',None,.25); [s.box((-23+q*2,-48.5,1.6),(1.2,.9,1.2),'black',None,.2) for q in range(4)]
# ---- up the side: the ramp stands on pizza boxes
def pboxes(x,y,z,n,rz,w=17,t=1.7):
    for i in range(n): a=rz+r.uniform(-.13,.13); s.artbox((x+r.uniform(-.5,.5),y+r.uniform(-.5,.5),z+i*t+t/2),(w,w,t*.97),{'+z':A['pbox']},'card','paper',(0,0,a),.08,gloss='art2')
for (px,py) in((-119,-6),(-117.5,13),(-110,35)): i=s.near(px,py); h=min(s.P[j][2] for j in range(i-10,i+11))-1.0; n=max(1,int(h/1.7)); pboxes(px,py,0,n,math.atan2(s.T[i][1],s.T[i][0]),16,h/n)
# ---- the party table
def ptable(cx,cy,lx,ly,z,cloth=True):
    s.box((cx,cy,z-1),(lx,ly,2),'laminate','wood',.4)
    for a in(1,-1):
        for b in(1,-1): s.cyl((cx+a*(lx/2-8),cy+b*(ly/2-7),(z-2)/2),1.3,z-2,'chrome','Z','prop',20)
TX0,TX1,TY0,TY1=-92,5,41,89; ptable((TX0+TX1)/2,(TY0+TY1)/2,TX1-TX0,TY1-TY0,TZ)
nx,ny=8,4; G=A['gingham']
for i in range(nx):
    for j in range(ny):
        w,h=(TX1-TX0)/nx,(TY1-TY0)/ny; quad(s,[(TX0+i*w,TY0+j*h,TZ+.02),(TX0+(i+1)*w,TY0+j*h,TZ+.02),(TX0+(i+1)*w,TY0+(j+1)*h,TZ+.02),(TX0+i*w,TY0+(j+1)*h,TZ+.02)],'art2','near',G)
for i in range(nx):
    w=(TX1-TX0)/nx
    for (yy,sg) in((TY0-.1,1),(TY1+.1,-1)): P=[(TX0+i*w,yy,TZ-9),(TX0+(i+1)*w,yy,TZ-9),(TX0+(i+1)*w,yy,TZ),(TX0+i*w,yy,TZ)]; quad(s,P if sg>0 else [P[1],P[0],P[3],P[2]],'art2','near',G)
def pizza(x,y,z,R,rz=0.,gone=()):
    s.cyl((x,y,z+.2),R*1.12,.35,'satin','Z','prop',56,.1); n=64; Q=A['pizza']; a=np.linspace(0,2*np.pi,n,endpoint=False); 
    miss=[(rz+.2-g*math.pi/4-math.pi/4,rz+.2-g*math.pi/4) for g in gone]
    V_=[(0,0,1.05)]+[(R*math.cos(t),R*math.sin(t),1.05) for t in a]; F=[(0,i+1,(i+1)%n+1) for i in range(n)]
    def out(t): return any((t-m0)%(2*math.pi)<(m1-m0)%(2*math.pi) for m0,m1 in miss)
    F=[f for i,f in enumerate(F) if not out((i+.5)*2*math.pi/n)]; o=mesh('pz',V_,F,None,True); uv=o.data.uv_layers.new(name='uv0')
    for li,l in enumerate(o.data.loops): v=o.data.vertices[l.vertex_index].co; c,q=math.cos(-rz),math.sin(-rz); u,w=(v.x*c-v.y*q)/R*.492+.5,(v.x*q+v.y*c)/R*.492+.5; uv.data[li].uv=(Q[0]+u*Q[2],Q[1]+w*Q[3])
    o.location=(x,y,z); s.add(o,'art2g',None)
    L=[]; cur=[]
    for i in range(n+1):
        t=i%n*2*math.pi/n
        if out((i+.0)*2*math.pi/n): 
            if len(cur)>2: L.append(cur)
            cur=[]
        else: cur.append((x+R*.985*math.cos(t),y+R*.985*math.sin(t),z+1.0+.12*math.sin(i*1.7)))
    if len(cur)>2: L.append(cur)
    for p in L: s.tube(p,.92,'crust',False,None,8)
    M_=A['pepp']
    for q in range(19):
        t,e=q*2.4,R*.80*math.sqrt((q+.5)/19)
        if out(t%(2*math.pi)): continue
        cx,cy=x+e*math.cos(t),y+e*math.sin(t); k=14; vv=[(0,0,.30)]+[(1.5*math.cos(b),1.5*math.sin(b),.42) for b in np.linspace(0,2*np.pi,k,endpoint=False)]+[(1.55*math.cos(b),1.55*math.sin(b),0) for b in np.linspace(0,2*np.pi,k,endpoint=False)]; ff=[(0,i+1,(i+1)%k+1) for i in range(k)]+[(i+1,i+1+k,(i+1)%k+1+k,(i+1)%k+1) for i in range(k)]; o=mesh('pp',vv,ff,None,True); uv=o.data.uv_layers.new(name='uv0')
        for li,l in enumerate(o.data.loops): v=o.data.vertices[l.vertex_index].co; uv.data[li].uv=(M_[0]+(v.x/3.2*.9+.5)*M_[2],M_[1]+(v.y/3.2*.9+.5)*M_[3])
        o.location=(cx,cy,z+1.05); s.add(o,'art2g',None)
    q=s.cyl((x,y,z+.7),R,1.4,None,'Z','sticky',28,0,lm='phys')
M('crust','plaster','#c98a45',.75,0,10,'#b97c3c')
pizza(-52,77,TZ,12,.4,(1,)); pizza(-15.5,51.2,TZ,9.6,1.4,(3,4))
# what is left of the party
def cupof(x,y,z,h=8,r0=1.8,r1=2.5):
    n=28; a=np.linspace(0,2*np.pi,n+1); v=[];f=[]
    for i in range(n+1): v+=[(r0*math.cos(a[i]),r0*math.sin(a[i]),0),(r1*math.cos(a[i]),r1*math.sin(a[i]),h)]
    for i in range(n): f.append((2*i,2*i+2,2*i+3,2*i+1))
    o=mesh('cup',v,f,None,True); o.location=(x,y,z); s.add(o,('xred','xblue','duck')[int(x)%3],None); s.lathe((x,y,z),[(r1-.1,h),(r1+.18,h+.1),(r1+.1,h-.35),(r1-.05,h-.3)],'pinw',None,28); s.lathe((x,y,z),[(0,h*.7),(r1*.9,h*.7)],'bark',None,20); s.cyl((x,y,z+h/2),r1,h,None,'Z','prop',12,0,lm='phys'); s.tube([(x,y,z+1),(x+1.4,y+.6,z+h+4),(x+3,y+1,z+h+4.6)],.24,'pinr')
cupof(-80,81,TZ); cupof(-33,82,TZ); cupof(-3,46.5,TZ); cupof(-77,44.2,TZ,6,1.6,2.1)
def shaker(x,y,z,m): s.lathe((x,y,z),[(0,.1),(1.9,.1),(2.1,.6),(1.9,6),(2.0,6.4)],m,'prop',24); s.lathe((x,y,z),[(2.1,6.3),(2.1,7.4),(1.3,8.6),(0,8.8)],'chrome',None,24)
shaker(-67,84,TZ,'cream'); shaker(-62.5,85.5,TZ,'pinr'); s.artbox((-36,45,TZ+3.2),(5,9,6.4),{'*':A['bday']},'white','prop',(0,0,.1),.1,gloss='art2')
def plate(x,y,z): s.lathe((x,y,z),[(0,.12),(3.4,.12),(5.2,.7),(5.3,.6),(3.4,0)],'pinw',None,32)
plate(-14,84.3,TZ); s.box((-14,84.3,TZ+.9),(1,5,.3),'chrome',None,.1,(0,0,.5))
M('candle','plastic','#ffd7e4',.4,0,8)
# party hats and balloons tied to the table
for x,y,c in((-88,85,'xblue'),(0,84,'pinr'),(-33,87.5,'duck')): s.lathe((x,y,TZ),[(3.1,0),(3.2,.2),(.2,8.6),(0,8.7)],c,'prop',26); s.lathe((x,y,TZ+8.6),[(0,-.9),(.9,0),(0,.9)],'pinw',None,10)
for i,(x,y,z,c) in enumerate(((-93,92,58,'pinr'),(-86,95,66,'duck'),(-97,97,70,'xblue'),(6,92,60,'xgreen'),(12,95,68,'tang'))): s.lathe((x,y,z),[(5.2*math.sin(a),-6.2*math.cos(a)-(1.0 if a<.3 else 0)) for a in np.linspace(0,math.pi,15)],c,None,24); bx=-91 if x<-50 else 4; s.tube([(x,y,z-7),(x*.6+bx*.4,y-1,(z-7)*.55+TZ*.45),(bx,88,TZ)],.10,'cream')
# ---- air hockey
hx0,hx1,hy0,hy1=22,112,40,88; cx,cy=(hx0+hx1)/2,(hy0+hy1)/2
s.box((cx,cy,HZ-.6),(hx1-hx0,hy1-hy0,1.2),'laminate','ice',.1); s.box((cx,cy,HZ-6),(hx1-hx0+3,hy1-hy0+3,9.6),'navy','prop',.8); [s.box((cx+a*36,cy+b*16,(HZ-10)/2),(7,7,HZ-10),'black','prop',.5) for a in(1,-1) for b in(1,-1)]
def rail(xa,xb,ya,yb,m='pinr'): c=((xa+xb)/2,(ya+yb)/2,HZ+1.1); s.box(c,(abs(xb-xa)+2.4,abs(yb-ya)+2.4,3.4),m,'prop',.7,seg=3)
rail(hx0+6,hx1,hy1,hy1); rail(hx1,hx1,hy0,hy1,'xblue'); rail(hx0,hx0,hy0,62.5); rail(hx0,hx0,82,hy1); rail(hx0,85.5,hy0,hy0); rail(104,hx1,hy0,hy0,'xblue')
def strip(pts,w,m,z=HZ+.03,lm='near'):
    P=[]; n=len(pts)
    for i,(x,y) in enumerate(pts): a=pts[max(0,i-1)]; b=pts[min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy); P.append([(x-dy/l*w/2,y+dx/l*w/2,z),(x+dy/l*w/2,y-dx/l*w/2,z)])
    v,f=grid(np.array(P)); s.add(mesh('stp',v,f,None,False),m,None,lm)
strip([(cx,hy0+1.2),(cx,hy1-1.2)],1.0,'pinr'); strip([(cx+9*math.cos(a),cy+9*math.sin(a)) for a in np.linspace(0,2*math.pi,49)],.8,'xblue'); strip([(hx0+1.5+9*math.sin(a),cy+9*math.cos(a)*1.2) for a in np.linspace(0,math.pi,25)],.8,'pinr'); strip([(hx1-1.5-9*math.sin(a),cy+9*math.cos(a)*1.2) for a in np.linspace(0,math.pi,25)],.8,'pinr')
for a in np.arange(hx0+4,hx1-2,4.):
    for b in np.arange(hy0+4,hy1-2,4.): s.cyl((a,b,HZ+.025),.16,.02,'grease','Z',None,8,0)
# the puck and the two mallets move, so src/gfx/movers.js draws them
for (a,b,c,d,m) in((hx0,hx1,hy0-1.9,hy0-1.9,'neonp'),(hx0,hx1,hy1+1.9,hy1+1.9,'neonp'),(hx0-1.9,hx0-1.9,hy0,hy1,'neonc'),(hx1+1.9,hx1+1.9,hy0,hy1,'neonc')): neontube(s,[(a,c,HZ-3),(b,d,HZ-3)],m,.35)
s.box((cx,cy,60),(64,16,3),'navy','prop',.8); [s.box((cx+q*28,cy,(60+H)/2),(1,1,H-60),'black',None,0) for q in(1,-1)]; glowbox(s,(cx,cy,58.2),(58,11,.6),'tubew'); light('AREA',(cx,cy,57.6),17000,(.86,.93,1.),34,(cx,cy,0))
light('AREA',(cx,hy0-4,HZ-4),1700,(1.,.25,.6),40,(cx,20,0)); light('AREA',(hx0-5,cy,HZ-4),900,(.2,.85,1.),24,(-10,cy,0))
# ---- the ball pit
px0,px1,py0,py1=64,133,-32,27
def pad(xa,ya,xb,yb,h=15,m='xblue'): c=((xa+xb)/2,(ya+yb)/2,h/2); s.box(c,(abs(xb-xa)+3.6,abs(yb-ya)+3.6,h),m,'cloth',1.4,seg=4)
W=[(px0,py1,px0+22,py1,'pinr'),(110,py1,px1,py1,'duck'),(px1,py0,px1,py1,'xblue'),(px0,py0,px1,py0,'xgreen'),(px0,-3.5,px0,py1,'duck'),(px0,py0,px0,-25,'xblue')]
for a,b,c,d,m in W: pad(a,b,c,d,15,m)
for x,y in((px0,py1),(px1,py1),(px1,py0),(px0,py0),(86,py1),(110,py1),(px0,-3.5),(px0,-25)): s.cyl((x,y,28),1.5,56,'plasticy','Z','prop',20,.2); s.lathe((x,y,56),[(0,-2),(2,0),(0,2)],'plasticr',None,14)
for a,b,c,d in((px1,py0,px1,py1),(px0,py0,px1,py0),(110,py1,px1,py1),(px0,-3.5,px0,py1)):
    for z in(20,26,32,38,44,50): s.tube([(a,b,z),(c,d,z)],.12,'black',res=3)
    n=int(math.hypot(c-a,d-b)/6); [s.tube([(a+(c-a)*q/n,b+(d-b)*q/n,15),(a+(c-a)*q/n,b+(d-b)*q/n,54)],.12,'black',res=3) for q in range(n+1)]
s.tube([(px0,py0,56),(px1,py0,56),(px1,py1,56),(px0,py1,56)],1.1,'plasticb',True)
def road_d(x,y): d=np.hypot(s.P[:,0]-x,s.P[:,1]-y); i=int(np.argmin(np.where(s.P[:,2]<14,d,99))); return d[i],s.Wd[i],s.P[i][2]
BM=('bred','bblu','byel','bgrn','borg','bpur')
for k,c in zip(BM,('#d5283c','#1f86d0','#f2c21c','#2ea85a','#e8772c','#8a4bd0')): M(k,'plain',c,.3,0,16)
GB={k:[] for k in BM}; rr=np.random.RandomState(4); n=0
for lay in range(5):
    for a in np.arange(px0+3.2,px1-2,2.75):
        for b in np.arange(py0+3.2,py1-2,2.75):
            x,y=a+rr.uniform(-.4,.4)+(lay%2)*1.3,b+rr.uniform(-.4,.4)+(lay%2)*1.3; d,w,z=road_d(x,y); g=d-w/2; top=min(4.2,(g+.6)*.62)
            if g<1.6 or lay>top or x>px1-3 or y>py1-3 or (lay<min(4,top)-1.7): continue
            GB[BM[rr.randint(6)]].append((x,y,1.5+lay*2.05+rr.uniform(-.2,.2))); n+=1
print('balls',n)
s.meta['balls']=[[round(float(v),2) for v in(x,z,-y)]+[q] for q,k in enumerate(BM) for x,y,z in GB[k]]
X,Y=np.meshgrid(np.linspace(px0+2,px1-2,46),np.linspace(py0+2,py1-2,40),indexing='ij'); Z=np.zeros_like(X)
for i in range(X.shape[0]):
    for j in range(X.shape[1]): d,w,z=road_d(X[i,j],Y[i,j]); g=d-w/2; Z[i,j]=0 if g<.8 else min(9.4,(g-.8)*1.15)
s.o.append(dict(o=gridmesh('bp',X,Y,Z-.05),m=None,col='cloth',lm='phys',cm=(lambda v,f:(v.astype(np.float32),np.array([t for a,b,c,d in f for t in((a,b,c),(a,c,d))],np.int32)))(*grid(np.stack([X,Y,Z-.05],-1))))); s.o[-1]['o'].hide_render=True
for q in range(34):
    i=s.near(rr.uniform(68,98),rr.uniform(-20,0)); e=rr.uniform(-.46,.46)*s.Wd[i]; p=s.P[i]+s.R[i]*e
    if s.P[i][2]<3: s.prop('pit',p[0],p[1],max(0,p[2]),0,c=int(rr.randint(6)))
light('AREA',(98,-3,72),14000,(1.,.80,.62),40,(98,-3,0)); s.box((98,-3,76),(20,12,3),'navy',None,.4); glowbox(s,(98,-3,74.2),(17,9,.5),'tubew')
# ---- skee-ball: two lanes, the first one is ours
def skee(y,ours):
    L=[(60,0),(58,.05),(44,4.0),(20,6.0),(0,8.2),(-8,11),(-15,15.0)]; xs=np.array([p[0] for p in L][::-1],float); zs=np.array([p[1] for p in L][::-1]); U=np.linspace(-15,60,60)
    if ours: Zs=np.interp(U,*[np.array(q) for q in zip(*sorted((s.P[i][0],s.P[i][2]) for i in range(len(s.P)) if s.St[i]=='skee'))]); 
    else: Zs=np.interp(U,xs,zs)+(2.5 if not ours else 0)
    X,V_=np.meshgrid(U,np.linspace(-7,7,6),indexing='ij'); s.sheet(X,y+V_,np.repeat(Zs[:,None],6,1)-.02,'lane','wood' if ours else 'prop','near')
    for sg in(1,-1):
        P=np.array([[(a,y+sg*7.2,0),(a,y+sg*7.2,z+1.6),(a,y+sg*8.8,z+1.6),(a,y+sg*8.8,0)] for a,z in zip(U,Zs)]); v,f=grid(P,True); o=mesh('sr',v,f+[(3,2,1,0),tuple(len(v)-4+q for q in range(4))],None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); s.add(o,'pinr' if ours else 'xblue','prop'); neontube(s,[(a,y+sg*8.0,z+1.75) for a,z in zip(U[2::3],Zs[2::3])],'neony' if ours else 'neonc',.2)
    if not ours: s.box((22,y,2),(72,14,4),'navy','prop',0)
skee(-14,True); skee(3,False)
# the ring board: a big hole through the 50, and the rings around it
bx=-33; hz,hr=19.5,8.2; ring=lambda y,z,rr_,x:[(x,y+rr_*math.cos(a),z+rr_*math.sin(a)) for a in np.linspace(0,2*np.pi,48,endpoint=False)]
def holeboard(x,ya,yb,za,zb,cy_,cz_,rad,m,t=1.4):
    a=np.linspace(0,2*np.pi,64,endpoint=False); 
    def edge(q): c,d=math.cos(q),math.sin(q); k=min([(yb-cy_)/c if c>1e-6 else 1e9,(ya-cy_)/c if c<-1e-6 else 1e9,(zb-cz_)/d if d>1e-6 else 1e9,(za-cz_)/d if d<-1e-6 else 1e9]); return cy_+c*k,cz_+d*k
    for sx in(t/2,-t/2): P=np.array([[(x+sx,cy_+rad*math.cos(q),cz_+rad*math.sin(q)) for q in a],[(x+sx,*edge(q)) for q in a]]); v,f=grid(P,True); o=mesh('hb',v,f if sx<0 else [g[::-1] for g in f],None,False); s.add(o,m,'prop')
holeboard(bx,-25,-3,3,46,-14,hz,hr,'plum'); s.box((bx,3.5,24.5),(1.4,13,43),'plum','prop',0)
for rr_,m in((hr+.2,'neony'),(hr+2.4,'neonp')): neontube(s,ring(-14,hz,rr_,bx+1.0),m,.36,True)
for z,rr_,m in((18,5.6,'pinw'),(26,3.2,'pinw'),(33,2.6,'pinw'),(39,2.0,'pinw')): s.tube(ring(3.5,z,rr_,bx+1.2),.55,m,True); s.cyl((bx+.75,3.5,z),rr_*.92,.1,'black','X',None,28,0)
for z,k in((34,'sk50'),): s.artbox((bx+1.0,-14,z),(.5,8,5.6),{'+x':A[k]},'black',None,(0,0,0),0,gloss='lit')
for z,k in((10.4,'sk10'),(22.4+1.2,'sk20')): s.artbox((bx+1.0,3.5,z),(.4,3.8,2.6),{'+x':A[k]},'black',None,(0,0,0),0,gloss='lit')
s.box((bx+1,-5,47.5),(4,42,3),'pinr',None,.5); s.artbox((bx+1.6,-5.5,54),(2.4,40,10),{'+x':A['soc']},'black',None,(0,0,0),.1,gloss='scr'); light('AREA',(-16,-14,44),2600,(1.,.55,.4),14,(-20,-14,10)); light('AREA',(-25,-14,31),900,(1.,.4,.6),8,(-10,-14,12)); [s.lathe((40+q*5.2,20,0),[(0,0),(1.6,.8),(2.3,2.3),(1.6,3.8),(0,4.6)],'bark',None,18) for q in range(3)]
# ---- the claw machine, with everybody in it
kx0,kx1,ky0,ky1=-87,-39,-32,8; kx,ky=(kx0+kx1)/2,(ky0+ky1)/2
s.box((-52,-6,(CZ-1)/2),(22,24,CZ-1),'pinr','prop',.6); s.box((-52.4,ky,CZ-.6),(26.8,ky1-ky0,1.2),'plum','cloth',0); s.box((-76.4,.8,CZ-.6),(21.2,14.4,1.2),'plum','cloth',0); s.box((-52,ky0+1,CZ-4.4),(26,2,8),'pinr','prop',.3); s.box((kx1-1,ky,CZ-4.4),(2,ky1-ky0,8),'pinr','prop',.3)
for x,y in((kx0,ky0),(kx1,ky0),(kx0,ky1),(kx1,ky1)): s.box((x,y,30),(2.4,2.4,60),'chrome','prop',.4)
s.box((kx,ky,62),(kx1-kx0+4,ky1-ky0+4,5),'pinr','prop',.8); s.artbox((kx,ky0-2.4,68),(44,2,12.6),{'-y':A['claw']},'black',None,(0,0,0),.1,gloss='scr'); s.artbox((kx1+2.4,ky,68),(2,38,10.8),{'+x':A['claw']},'black',None,(0,0,0),.1,gloss='scr'); s.box((kx,ky1,38),(kx1-kx0,.8,46),'plum','prop',0); s.box((kx0,ky+6,38),(.8,ky1-ky0-12,46),'plum','prop',0)
for a,b,c,d in((kx0,ky0,kx1,ky0),(kx1,ky0,kx1,ky1)): neontube(s,[(a,b,59),(c,d,59)],'neony',.35)
light('AREA',(kx,ky,58),8500,(1.,.86,.80),26,(kx,ky,CZ)); light('AREA',(kx+8,ky-2,40),900,(1.,.6,.8),14,(kx-14,ky+8,CZ))
# the claw and what it hangs from move as well
[s.box((kx,ky+q*(ky1-ky0-5)/2,58.6),(kx1-kx0-2,1.2,1.2),'satin',None,.1) for q in(1,-1)]
s.meta['mach']=dict(k='arcade',hz=HZ,rail=[-hy1+1.2,-hy0-1.2],ends=[[29,-57,-45],[106,-83,-57]],claw=dict(x=[kx0,kx1],z=[-ky1,-ky0],y=CZ,hang=35,top=57.6,mid=[-57,14],home=[-64,14],out=8))
def plush(x,y,z,k,c1,c2,rz,kind):     # a sitting soft toy made of balls
    C,Sn=math.cos(rz),math.sin(rz); e=lambda a,b,c,ra,m,sx=1,sy=1,sz=1:s.lathe((x+(a*C-b*Sn)*k,y+(a*Sn+b*C)*k,z+c*k),[(ra*k*math.sin(t),-ra*k*math.cos(t)) for t in np.linspace(0,math.pi,11)],m,None,18,scale=(sx,sy,sz))
    e(0,0,2.6,2.7,c1,1,1,1.05); e(.9,0,2.5,2.1,c2); e(.2,0,6.6,2.3,c1); [e(2.4,q*1.7,1.0,1.15,c1,1.5) for q in(1,-1)]; [e(1.4,q*2.5,3.6,.95,c1,1,1,1.4) for q in(1,-1)]
    if kind=='bear': e(2.1,0,6.1,1.05,c2); [e(-.1,q*1.7,8.5,.85,c1) for q in(1,-1)]
    elif kind=='bunny': e(2.0,0,6.0,.9,c2); [e(-.2,q*.95,10.2,.75,c1,1,1,2.6) for q in(1,-1)]
    elif kind=='duck': e(2.5,0,6.1,.9,'tang',1.3,1.2,.5)
    else: e(2.2,0,5.9,1.3,c2,1,1.3,.8); [e(1.3,q*1.0,8.5,.72,'pinw') for q in(1,-1)]
    e(3.0 if kind in('bear','bunny') else 2.6,0,6.4,.34,'black') if kind!='duck' else None; [e(2.05,q*.85,7.3,.32,'black') for q in(1,-1)] if kind!='frog' else [e(1.9,q*1.0,8.6,.32,'black') for q in(1,-1)]
M('pl1','knit','#e88aa8',1,0,8); M('pl2','knit','#8fc7e8',1,0,8); M('pl3','knit','#c98d55',1,0,8); M('pl4','knit','#f2d15a',1,0,8); M('pl5','knit','#79c46a',1,0,8); M('pl6','knit','#f3eadb',1,0,8); M('pl7','knit','#a884d8',1,0,8)
PL=[(-49,3.0,'pl3','pl6',-1.4,'bear',1.0),(-57,3.4,'pl1','pl6',-1.6,'bunny',1.0),(-65,2.6,'pl5','pl6',-1.3,'frog',1.05),(-73,3.4,'pl2','pl6',-1.5,'bear',.95),(-81,1.5,'pl4','pl4',-1.0,'duck',1.1),(-82.5,-6,'pl7','pl6',-.4,'bunny',.95),(-45,-27.0,'pl2','pl6',1.9,'bunny',.8),(-53,-27.4,'pl4','pl4',1.6,'duck',.85),(-61.5,-27.2,'pl3','pl6',1.2,'bear',.85)]
for x,y,c1,c2,rz,kd,k in PL: plush(x,y,CZ,k,c1,c2,rz,kd); s.cyl((x,y,CZ+4),3.0*k,8,None,'Z','cloth',12,0,lm='phys')
[plush(x,y,CZ+7.5,.8,c1,c2,-1.5,kd) for x,y,c1,c2,kd in((-53,5,'pl7','pl6','frog'),(-61.4,5,'pl4','pl4','duck'),(-69.4,5,'pl3','pl6','bear'),(-77.5,4,'pl1','pl6','bunny'))]
# ---- prize counter in the corner
s.box((126,-70,13),(14,54,26),'walnut','prop',.6); s.box((126,-70,26.7),(17,58,1.6),'laminate','prop',.4); neontube(s,[(118.6,-95,24.6),(118.6,-45,24.6)],'neonp',.3); neontube(s,[(118.6,-95,3),(118.6,-45,3)],'neonc',.3); s.artbox((138.6,-70,74),(1.6,62,11),{'-x':A['prizes']},'black',None,(0,0,0),0,gloss='scr'); light('AREA',(130,-70,66),6500,(1.,.7,.62),40,(112,-70,20))
for z in(34,49): s.box((135,-70,z),(9,58,1.2),'laminate',None,.1); neontube(s,[(130.4,-98,z),(130.4,-42,z)],'neony',.2)
for i in range(7): plush(134,-93+i*7.8,34.6,.95,*(('pl3','pl6'),('pl1','pl6'),('pl4','pl4'),('pl5','pl6'),('pl2','pl6'),('pl7','pl6'))[i%6],math.pi,('bear','bunny','duck','frog','bear','bunny')[i%6]); plush(134,-90+i*7.8,49.6,.95,*(('pl2','pl6'),('pl5','pl6'),('pl7','pl6'),('pl4','pl4'),('pl1','pl6'),('pl3','pl6'))[i%6],math.pi,('bunny','frog','bear','duck','bunny','bear')[i%6])
[plush(126,-76+i*28,27.5,.9,c1,c2,math.pi+.2*i,kd) for i,(c1,c2,kd) in enumerate((('pl4','pl4','duck'),('pl7','pl6','frog')))]; s.artbox((125,-58,30.5),(6,9,6),{'*':A['token']},'gold','prop',(0,0,.2),.2,gloss='art2')
# tickets everywhere: a ribbon over the counter and across the floor
def ribbon(pts,w=2.6):
    n=len(pts); P=[]; L=0
    for i in range(n): a=np.array(pts[max(0,i-1)]); b=np.array(pts[min(n-1,i+1)]); d=b-a; side=np.array([-d[1],d[0],0]); side/=np.linalg.norm(side)+1e-9; P.append([np.array(pts[i])+side*w/2,np.array(pts[i])-side*w/2])
    R=A['ticket']; k=0
    for i in range(n-1): quad(s,[P[i][1],P[i+1][1],P[i+1][0],P[i][0]],'art2','near',[R[0]+(i%8)/8*R[2],R[1],R[2]/8,R[3]])
ribbon([(116.8-.15*q+math.sin(q*.35)*1.2,-52-q*2.4*math.cos(q*.07),.10+.25*abs(math.sin(q*.8))) for q in range(17)]); ribbon([(-128+q*2.6,-96+math.sin(q*.5)*1.4+q*.2,.1+.2*abs(math.sin(q*.9))) for q in range(9)])
# ---- the kitchen hatch, the menu and the sign
s.box((-139,40,50),(3,52,24),'chrome',None,.4); s.box((-139.4,40,50),(3.4,48,20),'black',None,0); glowbox(s,(-137.5,34,45),(.4,26,5),'ember2'); light('AREA',(-134,36,48),5200,(1.,.5,.18),22,(-112,36,20)); s.box((-134,40,37.6),(9,54,1.4),'chrome','prop',.3); pboxes(-134,56,38.4,4,.1,11,1.4); s.artbox((-138.6,-18,64),(1.4,46,29),{'+x':A['menu']},'walnut',None,(0,0,0),0,gloss='lit'); light('AREA',(-128,-18,78),1500,(1.,.8,.55),20,(-139,-18,62))
neontext(s,"SLICE O'CLOCK",'Lobster-Regular',(-38,105.2,76),26,'-y','neonp',.55); neontext(s,'PIZZA & ARCADE','Righteous-Regular',(-38,105.2,56),10.5,'-y','neonc',.32); light('AREA',(-38,92,72),11000,(1.,.25,.6),60,(-38,50,TZ)); light('AREA',(-38,96,54),3500,(.2,.85,1.),50,(-38,60,TZ))
cl=[(56+13*math.cos(a),105.2,76+13*math.sin(a)) for a in np.linspace(0,2*np.pi,40,endpoint=False)]; neontube(s,cl,'neony',.5,True); neontube(s,[(56,105,76),(56,105,86.5)],'neonr',.5); neontube(s,[(56,105,76),(64,105,76)],'neonr',.5); [neontube(s,[(56+11.6*math.cos(a),105.2,76+11.6*math.sin(a)),(56+10*math.cos(a),105.2,76+10*math.sin(a))],'neony',.3) for a in np.arange(0,6.28,math.pi/6)]; light('AREA',(56,94,76),2600,(1.,.7,.3),20,(56,60,20))
wallpic(s,'postb0',(112,105.4,66),18,26,'-y')
# ---- the middle of the room: a rocket you feed with coins, two pinball tables, stools
rx,ry=24,28.5; s.cyl((rx-30,ry,2.5),9,5,'pinr','Z','prop',32,.6); s.lathe((rx-30,ry,5),[(0,3),(3,3),(6,8),(6.8,16),(5.6,26),(2.6,34),(0,37)],'pinw','prop',60); s.lathe((rx-30,ry,17),[(6.86,-1.4),(6.9,0),(6.7,1.4)],'pinr',None,60); s.lathe((rx-30,ry,33),[(4.2,-3.4),(3.0,0),(1,4),(0,5.6)],'pinr',None,30); [s.box((rx-30+7.4*math.cos(a),ry+7.4*math.sin(a),11),(6,1,11),'xblue','prop',.4,(0,.25,a)) for a in(0,2.094,4.189)]; s.cyl((rx-30,ry-6.6,24),2.6,1,'chrome','Y',None,28,.2); s.cyl((rx-30,ry-7.0,24),2.0,.6,'black','Y',None,28,.1); light('POINT',(rx-30,ry-14,22),1800,(1.,.8,.6),2)
for i,(x,k) in enumerate(((26,3),(42,4))):
    y=26; s.box((x,y,17),(12,24,5),'black','prop',.5,(-.07,0,0)); quad(s,[(x-5.4,y-11.6,18.9),(x+5.4,y-11.6,18.9),(x+5.4,y+11.4,20.5),(x-5.4,y+11.4,20.5)],'lit','near',A[f'side{k}']); s.box((x,y+13,28),(12.4,3.4,18),'black','prop',.4); s.artbox((x,y+11.1,29),(11,.5,13),{'-y':A[f'scr{k}']},'black',None,(0,0,0),0,gloss='scr'); [s.box((x+a*5,y+b*10,7),(1,1,14),'chrome','prop',.1) for a in(1,-1) for b in(1,-1)]; light('AREA',(x,y-2,34),500,C[k],8,(x,y-14,10))
for x,y in((-24,28),(-36,24)): s.cyl((x,y,17),5,3,'vinyl','Z','prop',28,1); s.cyl((x,y,8),.9,16,'chrome','Z','prop',14); s.lathe((x,y,0),[(0,1.4),(3.4,.9),(4.6,0)],'chrome',None,24)
# ---- overhead: strings of bulbs
for (a,b,c,d) in((-130,-20,20,100),(-60,-100,60,30),(130,30,10,-100),(-130,-90,-20,30)):
    n=13; pts=[(a+(c-a)*q/n,b+(d-b)*q/n,92-16*math.sin(math.pi*q/n)) for q in range(n+1)]; s.tube(pts,.14,'black',res=4)
    for q,p in enumerate(pts[1:-1]): s.glow((p[0],p[1],p[2]-1.2),('#ffb868','#ff5a9a','#4fd8ff','#ffd24a')[q%4],.75,.9,tw=.2*(q%3)); (q%3==1) and light('POINT',(p[0],p[1],p[2]-2),2600,((1.,.7,.4),(1.,.35,.6),(.3,.8,1.),(1.,.8,.3))[q%4],1)
light('AREA',(0,-20,106),36000,(.50,.40,1.),150,(0,-20,0)); light('AREA',(-116,0,100),7500,(1.,.7,.5),20,(-116,0,10))
# when somebody in the kitchen turns the light on, it falls out of the hatch
hl=light('AREA',(-136,40,51),420000,(1.,.86,.62),22,(-60,52,20)); hl2=light('SPOT',(-136,30,54),3600000,(1.,.90,.70),2.4,(20,62,16)); hl2.data.spot_size=.8; hl2.data.spot_blend=.4; s.hall+=[hl,hl2]; s.meta['door']=[-138,50,-40]
gablecat(s,126,-91.5,27.5,2.4)
line(s,'coin',.012,.05,5,9.4); line(s,'domino',.13,.142,10,8.6); line(s,'can',.955,.97,2,10); line(s,'coin',.86,.90,4,-7.6); s.prop('ball',-104,-30,0,0,c=1); s.prop('duck',118,-36,0,2.)
s.meta.update(title="Slice O'Clock",key=[136,1.6,42],moonDir=[0,-1,.12])
if __name__=='__main__': main(s,(20,-30,24),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
