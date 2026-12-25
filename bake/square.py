# THE OPEN STORY, the shops: the fountain square on Button Street East, late in the afternoon. In the north a row of four shops with roofs one can drive on, in the east the cinema, in the south the wall of the park with its gate.
# Coordinates are those of bake/button.py: x east, y north, 1 unit = 1.75 cm. The road lies at 0, everything beside it KH higher. Who builds what and where the doors are: src/open/README.md. The crow, the people, the lift, the water and the sweeper are drawn in the page.
from homekit import *
from farkit import strip
from button_kit import toad,toadsign,holed
ASQ=json.load(open('/home/user/race/game/bake/art_square.json')); Room.ART=dict(Room.ART,**ASQ); M('sq','atlas_square','#ffffff',.6,0,1,'#8a7a6a'); M('sqg','atlas_square','#ffffff',.2,0,1,'#8a7a6a'); M('sql','atlas_square','#ffffff',.5,0,1,'#a08a70',emit=.55)
def tube_(self,pts,r,m,cyc=False,col=None,res=6,lm='near'):      # as in button.py: a pipe made straight away
    P=np.array(pts,float); n=len(P); R=np.broadcast_to(np.asarray(r,float),(n,)); T=np.roll(P,-1,0)-np.roll(P,1,0) if cyc else np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; k=max(5,res); u=np.cross(T[0],(0,0,1.) if abs(T[0][2])<.9 else (1.,0,0)); G=[]
    for i in range(n): u=u-T[i]*u.dot(T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); G.append([P[i]+R[i]*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*np.pi,k,endpoint=False)])
    if cyc: G.append(G[0])
    v,f=grid(np.array(G),True); f=[tuple(q) for q in f]
    if not cyc: f+=[tuple(range(k-1,-1,-1)),tuple(range((n-1)*k,n*k))]
    o=mesh('t',v,f,None,True); norm(o); return self.add(o,m,col,lm)
def norm(o): b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return o
Room.tube=tube_; _bx=Room.box; Room.box=lambda self,c,d,m,col=None,bev=.3,rot=(0,0,0),lm='near',seg=2: _bx(self,c,d,m,col,bev,rot,lm,seg if bev>.7 else 1)
X0,X1,Y0,Y1=872,2076,-240,980; RY,PV,KH,SY=110,190,6.,700.; GY=-196      # SY: the fronts of the shops. GY: the plane of the park's gate
s=Room('square',(X0,X1,Y0,Y1,470)); r=s.rng; SUN=(-.80,-.37,.45); s.meta.update(zs=[-12,-6,1.4,7.6,14,27,46,80,140,220,292,310,330,358,400],baseSurf='tile',base=-20.,probes=(80,80),far=3000)
hour(s,SUN,'#5f93cc','#f0cfa4','#ffb866',1.75,1.2,6); sun=light('SUN',(0,0,0),6.4,(1.,.70,.42),.022); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
# ---- materials: those of the first street, and a few of its own
M('asphalt','tarmac','#c9ccd4',.85,0,60,'#4b4e54',surf='tile'); M('drive','concrete','#efe9dc',.8,0,90,'#b9b3a6',surf='tile'); M('kerb','concrete','#e6dfd0',.8,0,60,'#a8a295'); M('slabs','slabs','#efe6d6',.75,0,74,'#a29c90',surf='tile'); M('plaza','paving','#ffe6c4',.62,0,96,'#a8967c',surf='tile'); M('lawn','lawn','#dff2a0',1,0,46,'#5c7a30',surf='grass'); M('mud','stone','#e0ab80',1,0,22,'#6a4c34',surf='rug'); M('wetsand','sand','#c9a878',.8,0,16,'#9a7c50',surf='rug')
for k,c in dict(sidA='#a9bfca',sidB='#e8d6a6',sidD='#e6b8a0',sidE='#ebe6d8',sidF='#8fa9a4').items(): M(k,'paint',c,.6,0,40,c)
M('bkS','brick','#f0c4a0',.9,0,30,'#a5714e'); M('bkA','brick','#ffd2be',.9,0,30,'#a06a52'); M('bkC','brick','#e8a08a',.9,0,30,'#8a4a3a'); M('stuc','plaster','#f0dcae',.85,0,60,'#d8c294'); M('stucp','plaster','#e8b49a',.85,0,60,'#c89078')
for k,c in dict(rfA='#c9b7b9',rfB='#ffb898',rfC='#c6dcec',rfD='#efdca8').items(): M(k,'shingle',c,.85,0,84,'#6a6468' if k!='rfB' else '#9a5c48')
for k,c in dict(drR='#b83224',drB='#2c5f86',drG='#2f6b45',drY='#e0a52c',drK='#3a3340',drT='#2f9a94').items(): M(k,'paint',c,.3,0,40)
M('trim','paint','#f6f1e4',.5,0,40); M('step','stone','#efe6d6',.8,0,60,'#b3a996'); M('fount','stone','#e6dccb',.7,0,44,'#c2b8a6'); M('pool','stone','#8fb0a6',.05,0,44,'#5f8480',wet=1); M('hedg','paint','#46622c',1,0,14,'#3c5a28'); M('hedg2','paint','#6b8a3a',.7,0,14); M('roofd','concrete','#b8aca0',.92,0,70,'#847a70',surf='tile'); M('tar','tarmac','#8f8a86',.9,0,40,'#4a4644',surf='tile')
M('ly0','paint','#e8b030',.62,0,14); M('ly1','paint','#d98f26',.62,0,14); M('lg0','paint','#7f9f3a',.62,0,14); M('lg1','paint','#5f8a30',.62,0,14); M('aut0','paint','#d2561a',.62,0,14); M('aut1','paint','#e39230',.62,0,14); M('aut2','paint','#a8341c',.62,0,14); M('barkt','wood','#8a6d54',1,0,16,'#6d543e',ns=2.2)
M('hydr','plastic','#c4281e',.22,0,30); M('mumY','paint','#f2b62c',.6,0,14); M('mumR','paint','#c23a5a',.6,0,14); M('mumW','paint','#f4eee2',.6,0,14); M('puddle','plain','#5f7488',.03,0,16,'#48545e'); M('grate','plain','#3a3d40',.45,.6,16); M('awnB','fabric','#2c5f96',.9,0,12); M('awnR','fabric','#c23a2c',.9,0,12); M('awnG','fabric','#2f7a4a',.9,0,12); M('awnW','fabric','#f6eedc',.9,0,12); M('awnO','fabric','#ea8a2a',.9,0,12); M('tin','plain','#a9b0b2',.38,.8,16); M('copper','plain','#c87a4a',.3,1,16); M('sockr','knit','#d23a2c',1,0,6); M('inside','plaster','#f0d8a8',.9,0,40); M('coir','fabric','#a9824e',1,0,7,'#8f6d42'); M('wickr','fabric','#c89a5a',.9,0,6)
def bx(x0,x1,y0,y1,z0,z1,m,col=None,bev=.3,lm='near'): return s.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,col,bev,lm=lm)
def solid(x0,x1,y0,y1,z0,z1,su='prop'): return bx(x0,x1,y0,y1,z0,z1,None,su,0,'phys')      # only for whoever bumps into it
def flat(x0,x1,y0,y1,z,m,lm='floor',col='tile',n=2): return flatp(s,x0,x1,y0,y1,z,m,lm,col,n)
def pic(k,c,w,h,rz=0,t=.5,back='trim',m='sq',tilt=0,col=None,both=False): return sign(s,k,c,w,h,rz,m,t,back,tilt,col,both)
def pich(k,c,w,rz=0,**q): return pic(k,c,w,w*ASQ[k][3]/ASQ[k][2],rz,**q)      # as wide as asked, as high as the picture wants
S_=-math.pi/2      # a picture turned like this looks south
ss=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
# ---------------------------------------------------------------- the ground
GX=910; DIP=-8.      # where the gully is. The way for toads (button_kit.py) goes under the road at x 940 to 960, so everything of the gully ends before that
def dip(x,y): return DIP*ss((26-np.abs(x-GX))/12)*ss((y-66)/28)
X,Y=np.meshgrid(np.linspace(GX-34,GX+28,32),np.linspace(60,RY+1.5,27),indexing='ij'); s.sheet(X,Y,dip(X,Y),'asphalt','tile','floor')
flat(X0,GX-34,-RY,RY,0,'asphalt','floor','tile',4); holed(flat,GX+28,2043,-RY,RY,0,'asphalt',n=10); flat(GX-34,GX+28,-RY,60,0,'asphalt','floor','tile',4)
RAMP=((1120,1180),(1800,1860))      # where the kerb comes down to the road: the crossing in front of the gate, and a drive for deliveries
def kerbs(sg,x0,x1,holes):
    f=lambda a,b:tuple(sorted((sg*a,sg*b))); u=x0
    for a,b,k in [*holes,(x1,x1,0)]:
        if a>u: bx(u,a,*f(RY-.5,RY+4.5),-9 if sg>0 and u<GX+28 else 0,KH+.24,'kerb','prop',.8); holed(flat,u,a,*f(RY+4,PV),KH,'slabs',n=6)
        if k==1:
            X,Y=np.meshgrid(np.linspace(a,b,31),sg*np.r_[RY-1,RY+1.5,RY+4.2,RY+4.5,np.linspace(RY+7,RY+24,8)],indexing='ij'); t=(np.abs(Y)-RY+1)/25.; d=np.minimum(X-a,b-X); s.sheet(X,Y,np.maximum(.03+(KH-.03)*t*t*(3-2*t),np.where(np.abs(Y)>RY+4.3,np.minimum(KH,.2+KH*(1-d/13.)),0)),'drive','tile','floor');   # to both sides it rises to the stones, or a car coming down there is caught behind them
            flat(a,b,*f(RY+24,PV),KH,'slabs','floor','tile',4)
            for e,x in((-1,a),(1,b)): s.box((x+e*1.4,sg*(RY+14.6),KH/2-.02),(3.6,21,KH+.2),'kerb','prop',.6); y0_,y1_=f(RY-.5,RY+4.5); x_=x-e*13; o=s.add(mesh('low',[(x,y0_,-1),(x_,y0_,-1),(x_,y1_,-1),(x,y1_,-1),(x,y0_,KH+.2),(x_,y0_,.25),(x_,y1_,.25),(x,y1_,KH+.2)],[g[::-e] for g in((0,1,5,4),(1,2,6,5),(2,3,7,6),(4,5,6,7))],None,False),'kerb','prop')
        u=b
kerbs(1,884,X1,[(GX-17,GX+17,2),(GX+28,GX+28,0),(*RAMP[0],1),(*RAMP[1],1)]); kerbs(-1,884,X1,[(*RAMP[0],1)])
# the gully: the gutter dips down to a black mouth in the kerb. Behind the plane three units inside the storm drain begins
bx(GX-19,GX+19,RY-1.5,RY+36,KH-.2,KH+4,'step','prop',1.2); flat(GX-17,GX+17,RY+36,PV,KH,'slabs','floor','tile',3); s.box((GX,RY+34,KH+1.7),(42,8,.6),None,'prop',0,(-.55,0,0),'phys')
# what one drives on there is a smooth plate: a car that flew over the edge lands low and hard, and would trip over the bars of the grate
for e in(1,-1): bx(*sorted((GX+e*13,GX+e*17.5)),RY-1.5,RY+41,DIP-1,KH,'step','prop',.7)
bx(GX-13,GX+13,RY-1,RY+44,DIP-3,DIP-.02,'black','tile',0); bx(GX-13.2,GX+13.2,RY+2.8,RY+3.4,DIP,KH-.2,'black',None,0); bx(GX-13,GX+13,RY+42,RY+45,DIP,KH,None,'prop',0,'phys'); [s.box((GX+q*3.5,97.5,DIP+.10),(1.7,17,.5),'grate',None,.1) for q in range(-3,4)]; [s.box((GX,97.5+e*8.6,DIP+.12),(26,1.6,.6),'grate',None,.1) for e in(1,-1)]; s.box((GX,97.5,DIP+.08),(26,17,.5),None,'tile',0,(0,0,0),'phys'); [s.box((GX,97.5+e*12.4,DIP-.09),(26,8,.5),None,'tile',0,(-e*.043,0,0),'phys') for e in(1,-1)]; pich('clean',(GX+24.5,RY+9,KH+52),19,S_,m='sq',back='steelw'); s.cyl((GX+24.5,RY+10.4,KH+36),1.1,72,'steel','Z','prop',14,.2)
# the pavements beside Chestnut Road, the square with its big stones, and the piece in front of the clock mender's door that is being laid anew
holed(flat,884,960,PV,SY,KH,'slabs',n=8); WS=(1262,1340,636,684)
for a,b,c,d in((960,X1,PV,WS[2]),(960,WS[0],WS[2],WS[3]),(WS[1],X1,WS[2],WS[3]),(960,X1,WS[3],SY+4)): holed(flat,a,b,c,d,KH,'plaza',n=10)
holed(flat,X0,X1,GY,-PV,KH,'slabs',n=6); toad(s,KH,RY); toadsign(s,984,301.4,math.pi/2,KH)
def grooves(P,d,w=.68,hw=.86):      # two wheel tracks pressed into something soft; d how deep
    P=np.array(P,float); Q=[]
    for a,b in zip(P,P[1:]): n=max(2,int(np.linalg.norm(b-a)/.4)); Q+=[a+(b-a)*i/n for i in range(n)]
    Q=np.array(Q); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.stack([-T[:,1],T[:,0]],1); from scipy.spatial import cKDTree; K=cKDTree(np.r_[Q+N*hw,Q-N*hw])
    return lambda X,Y:(lambda q:-d*np.exp(-(q/w)**4)+d*.32*np.exp(-((q-w*1.9)/(w*.95))**2))(K.query(np.stack([X.ravel(),Y.ravel()],1))[0].reshape(X.shape))
gx,gy=np.meshgrid(np.linspace(WS[0],WS[1],196),np.linspace(WS[2],WS[3],121),indexing='ij'); qs=np.random.RandomState(4); lump=sum(a*np.sin(gx*k1+p1)*np.sin(gy*k2+p2) for a,k1,k2,p1,p2 in((.10,.21,.17,1,2),(.06,.43,.51,3,.4),(.03,1.1,.9,0,1))); edge=ss(np.minimum(np.minimum(gx-WS[0],WS[1]-gx),np.minimum(gy-WS[2],WS[3]-gy))/3.)
s.sheet(gx,gy,KH-.35*edge+edge*(lump+grooves([(1270,630),(1278,646),(1292,664),(1301,690)],.16)(gx,gy)+grooves([(1306,690),(1312,668),(1326,650),(1338,632)],.5)(gx,gy)),'wetsand','rug','near')
FAR=2600
def frame_(x0,x1,y0,y1,z,m,n=6): flat(x0,x1,y0,y1,z,m,'far',None,n)
# outside: the road in both directions, Chestnut Road, the lawns
frame_(880-FAR,680,-RY,RY,0,'asphalt'); frame_(680,X0,-2400,2400,0,'asphalt',8); [flat(X0,885,*q_,0,'asphalt','floor',None,2) for q_ in((RY,SY),(GY,-RY))]; frame_(X1,X1+FAR,-RY,RY,0,'asphalt'); frame_(X1,X1+FAR,RY,PV,KH,'slabs'); frame_(X1,X1+FAR,-PV,-RY,KH,'slabs')
for sg in(1,-1):
    f=lambda a,b:tuple(sorted((sg*a,sg*b))); frame_(880-FAR,600,*f(RY+4,PV),KH,'slabs'); frame_(600,680,*f(RY,2300),KH,'slabs'); frame_(880-FAR,600,*f(PV,2300),KH,'lawn',8); bx(880-FAR,680,*f(RY-.5,RY+4.5),0,KH+.24,'kerb',None,0,'far'); bx(X1,X1+FAR,*f(RY-.5,RY+4.5),0,KH+.24,'kerb',None,0,'far'); bx(677,682,*f(RY,2300),0,KH+.24,'kerb',None,0,'far')
frame_(884,960,SY,2300,KH,'slabs'); frame_(960,X1+FAR,962,2300,KH,'lawn',8); frame_(X1,X1+FAR,PV,962,KH,'lawn'); bx(880,885,SY,2300,0,KH+.24,'kerb',None,0,'far'); bx(880,885,-2300,GY,0,KH+.24,'kerb',None,0,'far'); flat(1960,X1,684,964,KH-.02,'slabs','far',None,4); bx(880,885,RY-.5,SY,0,KH+.24,'kerb','prop',.8); bx(880,885,GY,-RY,0,KH+.24,'kerb','prop',.8)
def line_(x,y,a,b,lm='share',m='winf'): s.box((x,y,.03),(a,b,.12),m,None,0,lm=lm)
for x in range(980,2030,130): (x<1100 or x>1200) and line_(x+20,0,64,5)
for x in [*range(-1500,600,130),*range(2130,3600,130)]: line_(x,0,64,5,'far')
for y in range(-2015,2000,130): abs(y)>200 and line_(780,y,5,64,'far')
for i in range(8): line_(1150,-92+i*26,52,13); line_(697+i*24,150,13,48,'far'); line_(697+i*24,-150,13,48,'far')
# nobody drives out on the east side: a grid of iron bars lies across the road, a big wheel rolls over it, a small one drops in
for x in np.arange(2046,2071,4.4): s.box((x,0,.1),(1.5,2*RY-1,.8),'grate','tile',.1)
bx(2043,X1,-RY,RY,-3.2,-2.6,'black','tile',0); [bx(x-.4,x+.4,-RY,RY,-2.7,-.02,'kerb','tile',0) for x in(2042.7,X1-.4)]; solid(X1-1,X1+6,-RY,RY,0,80); solid(2050,2076,-240,-RY,0,120); solid(2060,2076,RY,240,0,120)
def closed(x,y0,y1):      # red and white boards across a pavement
    for y in(y0+9,y1-9): bx(x-9,x+9,y-2,y+2,KH,KH+3,'drK','prop',.4); bx(x-1.2,x+1.2,y-1.6,y+1.6,KH+2,KH+38,'drK','prop',.3)
    for z,h in((KH+3.4,9),(KH+26,11)):
        n=max(2,round((y1-y0)/13)); [bx(x-2.6,x-1.2,y0+(y1-y0)*i/n,y0+(y1-y0)*(i+1)/n,z,z+h,('awnR','awnW')[i%2],'prop',0) for i in range(n)]
closed(2049,-PV+2,-RY-8); closed(2058,RY+8,PV+18)
# ---------------------------------------------------------------- the wall of the park, its hedge and the gate
def leafbox(x0,x1,y0,y1,z0,z1,seed,per=30,k=(3.2,5.4)):
    bx(x0+3,x1-3,y0+3,y1-3,z0,z1-3,'hedg','prop',3,'far'); q=np.random.RandomState(seed); a,b,h=x1-x0,y1-y0,z1-z0; n=int((a*h*2+b*h*2+a*b)/per); P=[]; w=np.array([b*h,b*h,a*h,a*h,a*b]); w=w/w.sum()
    for _ in range(n): u,v,c=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(z0,z1); g=q.choice(5,p=w); P.append(((x0,x1,u,u,u)[g],(v,v,y0,y1,v)[g],z1 if g==4 else c))
    leaves(s,P[::2],'hedg2',k,seed*5,'far'); leaves(s,P[1::2],'hedg',k,seed*5+1,'far')
for a,b in((X0,1114),(1186,X1)):
    bx(a,b,GY-9,GY,KH-4,KH+37,'bkA','prop',0); bx(a,b,GY-11,GY+2,KH+37,KH+41,'step','prop',1.); [bx(x-7,x+7,GY-10,GY+2.6,KH-1,KH+37,'bkA','prop',.4) for x in np.arange(a+40,b-20,180)]; leafbox(a+(14 if a>1150 else 0),b-(14 if a<1150 else 0),GY-26,GY-4,KH+42,KH+104,int(a)%97)
solid(X0,1120,GY-44,GY,0,150); solid(1180,X1,GY-44,GY,0,150); flat(1120,1180,GY-44,GY,KH,'slabs','floor','tile',4)
for e in(1,-1): x=1150+e*36; bx(x-7,x+7,GY-11,GY+3,KH-2,KH+92,'bkA','prop',.5); bx(x-9,x+9,GY-13,GY+5,KH+66,KH+71,'step',None,1.)
a=np.linspace(0,math.pi,17); AR=[(1150+36*math.cos(t),KH+92+18*math.sin(t)) for t in a]
s.tube([(x,GY-4,z) for x,z in AR],7.,'bkA',res=8); s.tube([(x,GY+4,z+1) for x,z in AR],1.2,'iron')
for a_,b_ in((1121,1120),(1180,1180)): pass
for e in(1,-1):      # the two wings of the gate stand open against the piers
    for q in range(8): z=KH+3; s.cyl((1150+e*29.4,GY-8-q*3.7,KH+36),.7,66,'iron','Z',None,8,.1); ball(s,(1150+e*29.4,GY-8-q*3.7,KH+70.4),1.3,'brass',n=8)
    for z in(12,40,64): s.box((1150+e*29.4,GY-21,KH+z),(1.2,29,2),'iron',None,.2)
    solid(*sorted((1150+e*28.4,1150+e*30.4)),GY-36,GY-6,KH,KH+68)
pich('street',(1064,GY+1.4,KH+24),54,math.pi/2,m='sqg',back='steelw')
# ---------------------------------------------------------------- the shops
def wallN(x0,x1,z0,z1,m,y=SY,lm='near'): return s.add(mesh('w',[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],None,False),m,None,lm) if x1-x0>.01 and z1-z0>.01 else None
def win(x,z,w,h,y=SY,cur=None,lm='near',f=-1,sill=True):
    s.box((x,y+f*1.2,z),(w,1.0,h),'glassd',None,0,lm=lm); q=y+f*2.4
    if cur: [s.box((x+sg*w*.38,y+f*1.8,z),(w*.24,.3,h),cur,None,0,lm=lm) for sg in(1,-1)]
    for sg in(1,-1): s.box((x+sg*(w/2+2.4),q,z),(5.4,4.6,h+8),'trim',None,.4,lm=lm)
    s.box((x,q,z+h/2+3),(w+12,5,6),'trim',None,.4,lm=lm); sill and s.box((x,q+f*1.4,z-h/2-2.4),(w+16,7.6,4.4),'trim',None,.4,lm=lm); s.box((x,q-f*.4,z),(2.4,3,h),'trim',None,.2,lm=lm); s.box((x,q-f*.4,z+h*.06),(w,3,2.4),'trim',None,.2,lm=lm)
PAR=11.
def cut_(x0,x1,gap,y0,y1,z0,z1,low,m,bev):      # a ledge along a front; in the gap, where cars drive over it, it is no higher than the floor behind it
    if not gap: return bx(x0,x1,y0,y1,z0,z1,m,None,bev)
    bx(x0,gap[0],y0,y1,z0,z1,m,None,bev); bx(gap[1],x1,y0,y1,z0,z1,m,None,bev); bx(gap[0],gap[1],y0,y1,z0,low,m,None,0)
def awning(x0,x1,m,z=150,out=60,drop=30):
    n=max(6,int((x1-x0)/26)); a=(x1-x0)/n
    for i in range(n):
        u0,u1=x0+i*a,x0+(i+1)*a; k=('awnW',m)[i%2]; thin(s,[(u0,SY-2,z),(u1,SY-2,z),(u1,SY-out,z-drop),(u0,SY-out,z-drop)],k,.5,'near'); e=[(u0,SY-out,z-drop),(u1,SY-out,z-drop)]+[(u1-(u1-u0)*t,SY-out,z-drop-8-3.4*math.sin(math.pi*t)) for t in np.linspace(0,1,7)]; thin(s,e,k,.5,'near')
    for x in(x0+4,x1-4): s.tube([(x,SY-1,z-34),(x,SY-out+2,z-drop-1)],.9,'iron')
def lamp_in(x,y,z,w,e=30000,col=(1.,.74,.42)): light('AREA',(x,y,z),e,col,w,(x,y,0))
def shop(x0,x1,RZ,wall,awn,name,door,wins,ups,upz,inner,back='inside',cur=None,signw=.82,trimw='trim',roof='roofd',open_=False,out=None,lift=None):
    """a shop with its front on SY. door: the middle of the door; wins: show windows (x0,x1); inner(x0,x1): puts something behind the glass. RZ: how high the roof lies"""
    c=(x0+x1)/2; w=x1-x0; DW,DH=27,112
    if not open_: solid(x0,x1,SY,Y1,0,RZ)
    bx(x0+.2,x1-.2,SY+52,960,0,RZ-.4,wall,None,0,'far'); wallN(x0,x1,upz[2],RZ-2,wall); H=sorted([*wins,(door-DW,door+DW)]); u=x0
    for a,b in[*H,(x1,x1)]: wallN(u,a,KH,upz[2],wall) if a-u>14 else bx(u,a,SY-.4,SY+2,KH,upz[2],trimw,None,.4); u=b
    for a,b in H:
        isd=(a+b)/2==door; z0=KH if isd else KH+18; z1=KH+DH if isd else KH+114; wallN(a,b,z1,upz[2],trimw)
        if not isd: bx(a,b,SY-2,SY+3,KH,z0,trimw,None,.6); cut_(a-3,b+3,out,SY-4.6,SY+3,z0-2,z0+1.4,z0-.02,trimw,.5)
        for x in(a,b): bx(x-2.6,x+2.6,SY-3.2,SY+3,z0,z1+3,trimw,None,.5)
        bx(a-3,b+3,SY-3.4,SY+3,z1,z1+5,trimw,None,.5)
        if isd: bx(a+3,b-3,SY+2,SY+4,KH,z1,'drK',None,.6); bx(a+9,b-9,SY+.8,SY+2.4,KH+34,z1-9,'glassd',None,0); s.cyl((b-7,SY-.6,KH+50),1.4,9,'brass','Z',None,12,.4); bx(a-2,b+2,SY-16,SY,KH-.1,KH+1.1,'step','prop',.5); solid(a,b,SY-15,SY,KH-1,KH+1.1,'tile')
        else:      # a shallow room behind the glass
            bx(a,b,SY+3,SY+50,z0-3,z0,'oak',None,0); bx(a,b,SY+49,SY+51,z0,z1+4,back,None,0); [bx(x-1,x+1,SY+3,SY+50,z0,z1+4,back,None,0) for x in(a-1,b+1)]; bx(a,b,SY+3,SY+50,z1+3,z1+5,'trim',None,0); lamp_in((a+b)/2,SY+24,z1,34,26000); inner(a,b,z0,z1); m=(b-a)
            [bx(x-1,x+1,SY-1.6,SY+.8,z0,z1,trimw,None,.3) for x in np.linspace(a,b,max(2,round(m/62)+1))[1:-1]]
    bx(x0-3,x1+3,SY-7,SY+4,RZ-9,RZ-2,trimw,None,1.2); cut_(x0-5,x1+5,lift,SY-9,SY+4,RZ-2,RZ+2,RZ-.02,trimw,.8)
    awn and awning(x0+10,x1-10,awn); pich(name,(c,SY-6,186),w*signw,S_,t=3.2,m='sqg',back=trimw); [ (s.tube([(x,SY-6,214),(x,SY-14,219),(x,SY-20,214)],.7,'iron'),s.lathe((x,SY-20,208),[(3.6,0),(3.2,2),(1.2,5),(0,5.4)],'iron',None,12)) for x in np.linspace(x0+w*.2,x1-w*.2,3 if w>200 else 2)]
    for x in ups: win(x,upz[0],44,upz[1],cur=cur)
    # the roof: a floor one can drive on, a low wall round it
    flat(x0,x1,SY+7,960,RZ,roof,'near','tile',8)
def parapet(x0,x1,RZ,wall,sides='SNWE',gap=()):
    if 'S' in sides:
        u=x0
        for a,b in[*gap,(x1,x1)]: a>u and (bx(u,a,SY,SY+7,RZ-2,RZ+PAR,wall,'prop',0),bx(u-.5,a+.5,SY-2,SY+8.4,RZ+PAR,RZ+PAR+2,'step','prop',.6)); u=b
    if 'N' in sides: bx(x0,x1,953,960,RZ-2,RZ+PAR,wall,'prop',0,'far'); bx(x0,x1,951.6,961,RZ+PAR,RZ+PAR+2,'step','prop',.6,'far'); solid(x0,x1,953,966,RZ,RZ+60)
    for k,x,e in(('W',x0,1),('E',x1,-1)):
        if k in sides: bx(*sorted((x,x+e*7)),SY+7,953,RZ-2,RZ+PAR,wall,'prop',0); bx(*sorted((x-e*.6,x+e*8.4)),SY+7,953,RZ+PAR,RZ+PAR+2,'step','prop',.6)
LX=(970,1236); CX=(1238,1368); PX=(1370,1668); TX=(1670,1968); LZ,CZ,PZ,TZ=286.,304.,322.,350.
# 1. The Spin Cycle: washing machines in a row, a bench, somebody's basket
def in_wash(a,b,z0,z1):
    n=int((b-a)/36); [s.artbox((a+(b-a)*(i+.5)/n,SY+38,z0+19),(32,18,38),{'-y':ASQ['wash%d'%((i*7+int(a))%3)]},'white',None,(0,0,0),.4,gloss='sqg') for i in range(n)]; [s.artbox((a+(b-a)*(i+.5)/n,SY+38,z0+57.4),(32,18,38),{'-y':ASQ['wash%d'%((i*5+1+int(a))%3)]},'white',None,(0,0,0),.4,gloss='sqg') for i in range(n)]
shop(*LX,LZ,'bkC','awnB','s_cycle',1190,((990,1072),(1084,1152)),(1016,1078,1140,1200),(240,44,124),in_wash,cur='awnW')
pich('prices',(1171-9,SY-1,KH+70),13,S_); pich('open',(1190,SY-.4,KH+84),20,S_)
# its cellar: a small window at the foot of the wall with nothing behind it but the dark
bx(1010,1046,SY-3,SY+.6,KH-.2,KH+17.6,'iron',None,.5); bx(1013,1043,SY-3.4,SY+.4,KH+.4,KH+15.6,'black',None,.2); bx(1008,1048,SY-9,SY,KH-.3,KH+.5,'step','prop',.3); pich('sock',(1066,SY-3.4,KH+24-12),0.01,S_) if False else None
# 2. Tock & Daughter: narrow, dark, with a clock that hangs out over the door
def in_clock(a,b,z0,z1):
    q=np.random.RandomState(6)
    for i in range(5): x=a+7+i*(b-a-14)/4; h=q.uniform(20,34); bx(x-5,x+5,SY+18+(i%2)*14,SY+26+(i%2)*14,z0,z0+h,('oak','walnut','drG')[i%3],None,1.); s.cyl((x,SY+17.4+(i%2)*14,z0+h-7),4.2,1,'mumW','Y',None,20,.2); s.box((x,SY+16.6+(i%2)*14,z0+h-5.6),(.5,.3,3),'iron',None,0); s.box((x+1.1,SY+16.6+(i%2)*14,z0+h-7),(2.6,.3,.5),'iron',None,0)
    for i in range(3): x=a+14+i*(b-a-28)/2; R=(9,7,10)[i]; s.cyl((x,SY+48.4,z0+62+(i%2)*10),R,1.2,('brass','drR','walnut')[i],'Y',None,28,.3); s.artbox((x,SY+47.4,z0+62+(i%2)*10),(R*1.6,.4,R*1.6),{'-y':ASQ['dial']},'mumW',None,(0,0,0),0,gloss='sqg')
shop(*CX,CZ,'stucp',None,'s_clock',1303,((1340-5,1360),),(1272,1334),(256,46,124),in_clock,cur='awnG',signw=.86,trimw='drK')
for x in(1246,1266): bx(x-1.4,x+1.4,SY-1.6,SY+.6,KH+18,KH+114,'drK',None,.3)
win(1256,KH+66,14,70,sill=True); s.box((1303,SY-14,150),(3,28,3),'iron',None,.4); s.cyl((1303,SY-34,150),19,9,'drK','X',None,40,1.); [s.artbox((1303+e*4.8,SY-34,150),(.5,33,33),{('+x' if e>0 else '-x'):ASQ['dial']},'mumW',None,(0,0,0),0,gloss='sqg') for e in(1,-1)]; s.tube([(1303,SY-1,166),(1303,SY-18,170),(1303,SY-33,169)],.9,'brass'); pich('back',(1303,SY-.4,KH+84),18,S_)
# 3. Slice O'Clock: an oven glows at the back, dough boxes, a counter
def in_pizza(a,b,z0,z1):
    c=(a+b)/2; bx(a+4,b-4,SY+30,SY+40,z0,z0+34,'drR',None,.6); bx(a+2,b-2,SY+27,SY+42,z0+34,z0+37,'step',None,.4); n=int((b-a)/30)
    for i in range(n): x=a+(b-a)*(i+.5)/n; s.cyl((x,SY+31,z0+38+(i%2)*6),10,.8,'steel','Z',None,28,.1); s.decal((x,SY+31,z0+38.6+(i%2)*6),(18.6,18.6),ASQ['pizza'],i*.7,'near','sq'); i%2 and s.cyl((x,SY+31,z0+40),1.2,6,'steel','Z',None,12,0)
    [s.box((a+12+(i%3)*15,SY+14,z0+1.6+(i//3)*3.2),(14,14,3),('page','card')[i%2],None,.2,(0,0,.1*(i%3-1))) for i in range(9)]
shop(*PX,PZ,'bkA','awnR','s_slice',1519,((1390,1482),(1556,1648)),(1412,1484,1556,1628),(262,50,124),in_pizza,cur='awnR'); pich('open',(1519,SY-.4,KH+84),20,S_)
# 4. Tumblewick's Toys: the window on the right stands open below, and a slide leads up into it
TW=(1748,1950)
def in_toys(a,b,z0,z1):
    s.artbox(((a+b)/2,SY+48.6,z0+44),(b-a,.4,88),{'-y':ASQ['skyb']},'inside',None,(0,0,0),0,gloss='sq'); q=[(('gb0',24,30),14),(('gb3',32,23),46),(('gb1',24,30),78),(('gb4',32,23),152),(('gb2',24,30),182)]
    for i,((k,w,h),u) in enumerate(q): a+u+w/2<b and (s.artbox((a+u,SY+38,z0+h/2),(w,9,h),{'-y':ASQ[k]},'page','prop' if 1 else None,(0,0,.12*(i%3-1)),.2,gloss='sqg'))
    s.artbox((a+46,SY+39,z0+23+15),(24,8,30),{'-y':ASQ['gb2']},'page',None,(0,0,.06),.2,gloss='sqg'); s.artbox((a+152,SY+39,z0+23+11.5),(32,8,23),{'-y':ASQ['gb5']},'page',None,(0,0,-.05),.2,gloss='sqg')
    for i,(x,y,k) in enumerate(((a+112,SY+34,0),(a+122,SY+38,1),(a+104,SY+39,2),(a+113,SY+40,3))): s.artbox((x,y,z0+4.2+(8.4 if i==3 else 0)),(8.4,8.4,8.4),{'*':ASQ[('gb0','gb1','gb2','gb5')[k]]},'pine','prop',(0,0,.3*i),.2,gloss='sqg')
    # a duck on wheels, a drum, and hoops of coloured track
    s.cyl((a+24,SY+16,z0+4),7,8,'hydr','Z','prop',28,.3); [s.cyl((a+24,SY+16,z0+q_),7.3,1,'mumY','Z',None,28,.2) for q_ in(.8,7.4)]
    for u,m in((92,'plasticy'),(130,'plasticb')): s.tube([(a+u,SY+26+11*math.cos(t),z0+11+11*math.sin(t)) for t in np.linspace(-1.3,math.pi+1.3,26)],.7,m)
shop(*TX,TZ,'stuc','awnG','s_toys',1712,(TW,),(1708,1780,1856,1930),(286,56,124),in_toys,back='sidA',cur='awnG',open_=True,out=(1830.4,1869.6),lift=(1862,1948))
solid(TX[0],TW[0],SY,Y1,0,TZ); solid(TW[1],TX[1],SY,Y1,0,TZ); solid(*TW,SY+49,Y1,0,TZ); solid(*TW,SY-4,SY+50,KH+122,TZ); solid(*TW,SY-3,SY+50,KH-4,KH+18,'wood')
solid(TW[0],1832,SY-3,SY+1,KH+18,KH+122) ; solid(1868,TW[1],SY-3,SY+1,KH+18,KH+122)      # the glass, but for the pane that is out
bx(1832,1868,SY-1.4,SY+.8,KH+60,KH+62,'trim',None,.3); pich('open',(1712,SY-.4,KH+84),20,S_)
n=18; u=np.linspace(0,1,n); zz=KH+.25+17.6*(1-ss(u)); yy=SY-2-74*u
for sg,m in((0,'plasticr'),(1,'plasticy'),(-1,'plasticy')):
    if sg==0: X,Y=np.meshgrid(np.linspace(1840,1860,5),yy,indexing='ij'); s.sheet(X,Y,np.broadcast_to(zz,X.shape),'plasticr','plastic','near',.6)
    else: s.tube([(1850+sg*10.6,a,b+.7) for a,b in zip(yy,zz)],1.0,'plasticy',False,'prop',8)
[bx(1850+e*8-1.2,1850+e*8+1.2,SY-26-1.2,SY-26+1.2,KH,KH+13.6,'plasticb',None,.3) for e in(1,-1)]
# a rocket that rocks for one coin, and a machine with balls full of surprises
RX,RYY=1690,672; bx(RX-26,RX+26,RYY-14,RYY+14,KH,KH+14,'drB','prop',2.); pich('ride',(RX,RYY-14.6,KH+7.6),17,S_,m='sqg'); o=s.lathe((RX+4,RYY,KH+34),[(0,-30),(6,-28),(9.6,-16),(10.4,0),(8.4,16),(4,27),(0,33)],'mumW',None,30); o.rotation_euler=(0,math.pi/2-.25,0); o=s.lathe((RX+4,RYY,KH+34),[(8.6,15.4),(4,27),(0,33.4)],'hydr',None,30); o.rotation_euler=(0,math.pi/2-.25,0)
s.cyl((RX,RYY,KH+18),4,12,'steel','Z',None,16,.4); bx(RX-7,RX+7,RYY-7,RYY+7,KH+42.6,KH+45,'hydr',None,.8); [s.add(mesh('fin',[(RX-20,RYY,KH+29),(RX-32,RYY+dy*16,KH+26+dz*16),(RX-34,RYY+dy*15,KH+24+dz*14),(RX-24,RYY,KH+27),(RX-12,RYY+dy*8,KH+31+dz*8)],[(0,4,1,2,3)],None,False),'hydr',None) for dy,dz in((1,0),(-1,0),(0,1.2))]; solid(RX-30,RX+34,RYY-11,RYY+11,KH+14,KH+52)
def capsule(x,y): bx(x-10,x+10,y-9,y+9,KH,KH+30,'drR','prop',1.); pich('caps',(x,y-9.6,KH+19),17,S_,m='sqg'); s.cyl((x,y-10,KH+7.6),2.2,2,'steel','Y',None,14,.2); s.lathe((x,y,KH+30),[(8.6,0),(9.4,8),(9.4,20),(8.6,24)],'steel',None,4) if False else None; q=np.random.RandomState(int(x)); [ball(s,(x+q.uniform(-6.6,6.6),y+q.uniform(-6.2,6.2),KH+32.6+q.uniform(0,13)),2.5,('mumY','mumR','drT','drB','awnO')[i%5],n=10) for i in range(44)]; [bx(x+a*9-.7,x+a*9+.7,y+b*8.2-.7,y+b*8.2+.7,KH+30,KH+52,'steel',None,.1) for a in(1,-1) for b in(1,-1)]; bx(x-10,x+10,y-9,y+9,KH+51,KH+56,'drR','prop',1.); solid(x-10,x+10,y-9,y+9,KH+30,KH+52)
capsule(1652,686)
# ---------------------------------------------------------------- the roofs, one lower than the other from east to west
parapet(*TX,TZ,'stuc','SNWE',((1862,1948),)); parapet(*PX,PZ,'bkA','SNW'); parapet(*CX,CZ,'stucp','SNW'); parapet(*LX,LZ,'bkC','SNW')
for x0,z1,z0,m in((TX[0],TZ,PZ,'stuc'),(PX[0],PZ,CZ,'bkA'),(CX[0],CZ,LZ,'stucp')): s.add(mesh('sw',[(x0,SY+7,z0),(x0,960,z0),(x0,960,z1-2),(x0,SY+7,z1-2)],[(3,2,1,0)],None,False),m,None)
def planks(p0,p1,w,z0,z1,n=6,m='timber',t=1.4,j=1.2):      # boards laid as a way up
    p0,p1=np.array(p0,float),np.array(p1,float); d=p1-p0; L=np.linalg.norm(d); d/=L; rz=math.atan2(d[1],d[0]); k=math.atan2(z1-z0,L); N_=np.array((-d[1],d[0]))
    for i in range(n): c=(p0+p1)/2+N_*((i+.5)/n-.5)*w; s.box((c[0],c[1],(z0+z1)/2-t/2+(i%2)*.06),(math.hypot(L,z1-z0)+(i%3)*j,w/n-.25,t),m,'wood',.2,(0,-k,rz))
def over(x,y,zh,zl,w,a=40,b=74):      # over the low wall between two roofs, up on boards and down on a sheet of tin. x: the outside of that wall, zh and zl the two roofs
    t_=zh+PAR+2.3; planks((x+8.4+a,y),(x+8.4,y),w,zh-.15,t_+.02,j=0); planks((x+8.4,y),(x-3,y),w,t_,t_,6,j=0); u=np.linspace(0,1,15); n=61; X,Y=np.meshgrid(x-3-b*u,np.linspace(y-w/2,y+w/2,n),indexing='ij'); Z=(t_+.1)+(zl+.25-t_-.1)*(.5*u+.5*ss(u))[:,None]*np.ones(n); s.sheet(X[:,::-1],Y[:,::-1],Z,None,'steel','phys',.6); s.sheet(X[:,::-1],Y[:,::-1],Z-.13+.16*np.sin((Y-y)*2*math.pi/3.75),'tin',None,'near',.5)
    for f_ in(.34,.7): i=int(f_*14); zt=np.interp(u[i]+2.4/b,u,Z[:,0])-.5; s.box((x-3-b*u[i],y,(zl+zt)/2),(4,w-6,zt-zl),'timber','prop',.3)
over(1670,850,TZ,PZ,32); over(1370,790,PZ,CZ,30,40,60); over(1238,868,CZ,LZ,28,40,60)
bx(1868,1942,SY-3,SY+9,TZ-1.4,TZ+.05,'timber','wood',.3)      # where the lift arrives
for x in(1874,1936): s.tube([(x,SY+40,TZ),(x,SY+40,TZ+44),(x,SY+30,TZ+54),(x,SY-14,TZ+54)],1.9,'drY',False,None,8); s.tube([(x,SY+40,TZ+30),(x,SY+14,TZ+54)],1.1,'drY',res=6); solid(x-2,x+2,SY+38,SY+42,TZ,TZ+46); bx(x-10,x+10,SY+34,SY+56,TZ,TZ+5,'concr','prop',.6)
def vent(x,y,z,R=9,h=16,m='steel'): s.lathe((x,y,z),[(R*1.2,0),(R*1.2,2),(R*.72,3),(R*.72,h)],m,'prop',20); s.lathe((x,y,z+h),[(R*1.15,0),(R*1.2,1),(R*.5,5),(0,6)],m,'prop',20)
def flue(x,y,z,h,m='bkS',w=30): bx(x-w/2,x+w/2,y-w/2,y+w/2,z,z+h,m,'prop',.8); bx(x-w/2-3,x+w/2+3,y-w/2-3,y+w/2+3,z+h,z+h+5,'step','prop',.8); [s.lathe((x+e*w*.22,y,z+h+5),[(5,0),(4.4,12),(5.4,13),(5.2,15),(3.6,15),(3.6,2)],'terra',None,18) for e in(1,-1)]
def sky_(x,y,z,a=30,b=44):      # a skylight
    bx(x-a,x+a,y-b,y+b,z,z+9,'trim','prop',.6); s.add(mesh('sl',[(x-a+2,y-b+2,z+9),(x+a-2,y-b+2,z+9),(x+a-2,y+b-2,z+9),(x-a+2,y+b-2,z+9),(x,y-b+14,z+22),(x,y+b-14,z+22)],[(0,1,4),(1,2,5,4),(2,3,5),(3,0,4,5)],None,False),'glassd','plastic'); [s.tube([p,q_],.8,'trim') for p,q_ in(((x,y-b+14,z+22.2),(x,y+b-14,z+22.2)),*(((x+e*(a-2),y+u_*(b-14)+0,z+9.4),(x,y+u_*(b-14),z+22.2)) for e in(1,-1) for u_ in(-1,-.33,.33,1)))]
sky_(1770,900,TZ,34,34); vent(1700,930,TZ); vent(1940,920,TZ,11,20); flue(1900,935,TZ,40)
# the big letters of the toy shop from behind, what children threw up here
for x in np.linspace(1700,1840,5): s.tube([(x,SY+22,TZ),(x,SY+13,TZ+34)],1.,'iron'); solid(x-1.5,x+1.5,SY+12,SY+24,TZ,TZ+30)
bx(1692,1848,SY+9,SY+12,TZ+13,TZ+42,'drG','prop',.6); ball(s,(1800,SY+36,TZ+6.4),6.4,'awnO',col='prop',n=26); ball(s,(1660+90,SY+78,TZ+4.4),4.4,'drT',col='prop',n=22)
K=[(1822,850),(1838,866),(1822,892),(1806,866)]; s.add(mesh('kite',[(a,b,TZ+1.2+(i==0)*3) for i,(a,b) in enumerate(K)]+[(1822,866,TZ+3.4)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],None,False),'mumR',None); s.tube([(1822+5*math.sin(t*2.2)+t*4,892+t*5,TZ+.6) for t in np.linspace(0,6,30)],.4,'mumY')
# pizza: a tall chimney, a tank on legs, and the dish that fell over, with somebody's treasure in it
flue(1600,925,PZ,62,'bkC',38); flue(1400,930,PZ,28,'bkC',26); vent(1540,740,PZ,8,14); vent(1620,790,PZ,7,12)
for a_ in(0,1,2,3): t=a_*math.pi/2+.785; s.tube([(1455+22*math.cos(t),918+22*math.sin(t),PZ),(1455+19*math.cos(t),918+19*math.sin(t),PZ+34)],1.5,'iron',False,'prop')
s.lathe((1455,918,PZ+33),[(0,0),(25,0),(25,40),(26,40),(24,46),(4,60),(0,61)],'timber','prop',26); [s.lathe((1455,918,PZ+33+h),[(25.4,0),(25.7,1),(25.4,2)],'iron',None,26) for h in(5,20,34)]
NX,NY,NR=1506,826,27.; pr=[(NR*u_,8.6*u_*u_+.5) for u_ in np.linspace(0,1,9)]; s.lathe((NX,NY,PZ),pr[::-1],'mumW','tile',40); s.lathe((NX,NY,PZ),[(a_,b_-.5) for a_,b_ in pr],'steel',None,40); s.tube([(NX+(NR+.3)*math.cos(t),NY+(NR+.3)*math.sin(t),PZ+9.1) for t in np.linspace(0,2*np.pi,40,endpoint=False)],.7,'steel',True); s.lathe((NX,NY,PZ-.2),[(9,0),(8,.6)],'iron',None,16)
s.tube([(NX+NR*.9,NY+6,PZ+8),(NX+NR+16,NY+14,PZ+22),(NX+NR+30,NY+20,PZ+20)],1.1,'steel'); ball(s,(NX+NR+31,NY+20,PZ+20),2.6,'drK',n=12)
planks((NX-NR-32,NY-6),(NX-NR-.2,NY-1),15,PZ-.1,PZ+9.3,4)
qn=np.random.RandomState(12)
for i in range(34):      # twigs and grass round the edge
    t=qn.uniform(0,6.28); R_=qn.uniform(15,23.5); t2=t+qn.uniform(.35,.8); z_=lambda R:PZ+8.6*(R/NR)**2+1.1+qn.uniform(0,2.2)
    if any(abs((q-math.pi+math.pi)%(2*math.pi)-math.pi)<.42 for q in(t,t2,(t+t2)/2)): continue
    s.tube([(NX+R_*math.cos(t),NY+R_*math.sin(t),z_(R_)),(NX+(R_+1)*math.cos((t+t2)/2),NY+(R_+1)*math.sin((t+t2)/2),z_(R_)+.6),(NX+R_*math.cos(t2),NY+R_*math.sin(t2),z_(R_))],qn.uniform(.25,.5),('barkt','timber','coir')[i%3],res=5)
zn=lambda x,y:PZ+.6+8.6*((x-NX)**2+(y-NY)**2)/NR**2
o=s.artbox((NX+6,NY+15.4,zn(NX+6,NY+15)+6.6),(12,1.2,12.8),{'-y':ASQ['bigO'],'+y':ASQ['bigO']},'page','prop',(0,0,0),.1,gloss='sqg'); o.rotation_euler=(-.35,0,-.3)
def spoon(x,y,rz,k=1.): z=zn(x,y)+.5; C,Sn=math.cos(rz),math.sin(rz); ball(s,(x,y,z+.3),2.*k,'steel',(1.45,1,.34),n=16).rotation_euler=(0,0,rz); s.tube([(x-C*2.4*k,y-Sn*2.4*k,z+.3),(x-C*6*k,y-Sn*6*k,z+.9),(x-C*11*k,y-Sn*11*k,z+.8)],[.42,.3,.62],'steel')
spoon(NX-6,NY+12,2.2); spoon(NX+14,NY+6,.4,.8)
for x,y,m,k in((NX+15,NY-6,'brass',1.7),(NX+11,NY-10,'steel',1.5),(NX+17,NY-1,'brass',1.4),(NX-2,NY+17,'copper',1.6),(NX+4,NY-16,'steel',1.6)): s.cyl((x,y,zn(x,y)+.3),k,.34,m,'Z',None,20,.06,rot=(.12,.1,0))
for x,y,m in((NX+12,NY+11,'xred'),(NX-9,NY+15,'xgreen'),(NX+9,NY-14,'xblue'),(NX+18,NY-7,'gold')): ball(s,(x,y,zn(x,y)+.9),.95,m,n=14)
s.tube([(NX-3+3.2*math.cos(t),NY-15+3.2*math.sin(t),zn(NX-3,NY-15)+.5) for t in np.linspace(0,2*np.pi,20,endpoint=False)],.36,'gold',True); ball(s,(NX-3,NY-11.4,zn(NX-3,NY-11)+1.),.9,'xblue',n=10); s.box((NX+12,NY+1,zn(NX+12,NY+1)+.6),(5.4,1.5,.5),'steel',None,.2,(0,0,.8)); [s.box((NX+12+math.cos(.8)*(2.6+i*.9)-.5,NY+1+math.sin(.8)*(2.6+i*.9)-.9,zn(NX+12,NY+1)+.6),(.4,1.3,.4),'steel',None,.05,(0,0,.8)) for i in range(2)]
# clock mender: a little tower with bells
bx(1300,1340,890,930,CZ,CZ+58,'trim','prop',.8); s.add(mesh('pyr',[(1294,884,CZ+58),(1346,884,CZ+58),(1346,936,CZ+58),(1294,936,CZ+58),(1320,910,CZ+104)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],None,False),'copper','prop'); s.artbox((1320,889.4,CZ+36),(30,1,30),{'-y':ASQ['dial']},'mumW',None,(0,0,0),0,gloss='sqg'); s.cyl((1320,910,CZ+112),.8,18,'brass','Z',None,8,0); vent(1262,730,CZ,7,12)
# laundry: warm air from the dryers, somebody's washing on a line, the ironing board that points over the edge
for x,y in((1010,900),(1050,900),(1090,900)): s.lathe((x,y,LZ),[(11,0),(11,3),(7.4,4),(7.4,17),(9.6,18),(9.6,22),(7,22),(7,6)],'steel','prop',22)
for x in(992,1206): s.tube([(x,812,LZ),(x,812,LZ+52)],1.3,'timber',False,'prop',8); s.box((x,812,LZ+50),(2.4,30,2.4),'timber',None,.3)
for dy in(-11,11): s.tube([(992+214*t,812+dy,LZ+50-6*4*t*(1-t)) for t in np.linspace(0,1,14)],.28,'coir',res=5)
def cloth(x0,x1,dy,L,m,seed): U,V=np.meshgrid(np.linspace(0,1,16),np.linspace(0,1,12),indexing='ij'); t=(x0+(x1-x0)*U-992)/214; s.sheet(x0+(x1-x0)*U,812+dy+(2.0*np.sin(U*9+seed)+1.2*np.sin(U*17))*V+5*V*V,LZ+50-24*t*(1-t)-L*V,m,None,'near',.35)
cloth(1004,1052,-11,34,'awnW',1); cloth(1058,1084,-11,26,'awnR',2); cloth(1130,1186,-11,36,'sidA',3); cloth(1012,1040,11,28,'mumY',4); cloth(1096,1150,11,35,'awnW',5)
def sock(x,y,z,m,k=1.): s.tube([(x,y,z),(x,y,z-7*k),(x+.6*k,y,z-10*k),(x+3*k,y,z-11.6*k),(x+6*k,y,z-11.8*k)],[1.9*k,1.9*k,2.2*k,2.1*k,1.5*k],m,res=10); s.cyl((x,y,z-.6*k),2.1*k,1.8*k,'mumW','Z',None,14,.2)
for i,x in enumerate((1092,1104,1116,1162,1174)): sock(x,801 if i<3 else 823,LZ+44.4,('sockr','sidA','mumY','drT','sockr')[i])
vent(1200,900,LZ,8,14); vent(985,740,LZ,7,12)
IB=((1072,784),(1126,699)); d=np.array(IB[1],float)-np.array(IB[0]); L=np.linalg.norm(d); d/=L; nr=np.array((-d[1],d[0])); z0,z1=LZ+.4,LZ+PAR+7.
for lay,(m,e,w_) in enumerate((('steel',-1.1,1.),('awnB',0,1.05))):      # the board: broad, with a round nose
    V_=[]; n=26
    for i in range(n+1): u_=i/n; w=11.5*w_*min(1,(max(0,1-u_)/.30)**.55 if u_>.70 else 1)+(.8 if u_>=1 else 0); c=np.array(IB[0])+d*L*u_; V_+=[(*(c+nr*w*q_),z0+(z1-z0)*u_+e) for q_ in(-1,-.5,0,.5,1)]
    s.add(mesh('ib',V_,[(i*5+j,(i+1)*5+j,(i+1)*5+j+1,i*5+j+1)[::-1] for i in range(n) for j in range(4)],None,False),m,'wood' if lay else None); s.o[-1]['o'].data.polygons[0].normal.z<0 and s.o[-1]['o'].data.flip_normals()
q_=np.array(IB[0])+d*L*.60; bx(q_[0]-9,q_[0]+9,q_[1]-9,q_[1]+9,LZ,LZ+8.4,'timber','prop',.5); q_=np.array(IB[0])+d*L*.78; s.box((q_[0],q_[1],LZ+6),(12,20,11.4),'drR','prop',.6,(0,0,.4))
o=s.lathe((1170,752,LZ),[(0,0),(13,0),(15,14),(14,14),(12.4,1.5)],'wickr','prop',22); [ball(s,(1170+a_,752+b_,LZ+13),6.4,m,(1.1,1,.7),n=14) for a_,b_,m in((-4,2,'awnW'),(5,-2,'sidA'),(1,5,'sockr'))]
# ---------------------------------------------------------------- the cinema at the east end
QX=2000.; solid(QX,QX+80,232,660,0,372); wq=lambda y0,y1,z0,z1,m,x=QX,lm='near':s.add(mesh('w',[(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)],[(3,2,1,0)],None,False),m,None,lm); wq(232,660,KH,372,'stuc'); bx(QX+.5,QX+300,232.4,659.6,0,371,'stuc',None,0,'far'); bx(QX-4,QX+6,226,666,366,378,'drR',None,1.)
for y in(250,316,564,630): bx(QX-6,QX+1,y-9,y+9,KH,340,'trim','prop',1.); s.cyl((QX-3.6,y,340),9,5,'brass','X',None,28,.6)
for i in range(5): bx(QX-2-i*1.3,QX+1,440-70+i*12,440+70-i*12,300-i*0,340+i*9,('trim','drR')[i%2],None,.6)
bx(QX-2,QX+1,334,546,KH,134,'drR',None,0); [bx(QX-3.6,QX+1,y-19,y+19,KH+2,KH+112,'brass' if 0 else 'drK',None,.6) for y in(354,398,482,526)]; [bx(QX-4.4,QX,y-14,y+14,KH+30,KH+104,'glassd',None,0) for y in(354,398,482,526)]; [s.cyl((QX-6.6,y+(12 if i%2==0 else -12),KH+52),1.2,22,'brass','Z',None,12,.4) for i,y in enumerate((354,398,482,526))]
bx(QX-34,QX,425,455,KH,KH+34,'drR','prop',1.); bx(QX-32,QX,427,453,KH+34,KH+88,'glassd',None,0); bx(QX-36,QX,423,457,KH+88,KH+96,'brass','prop',1.); [bx(QX-35,QX-33,y-1,y+1,KH+34,KH+88,'brass',None,.2) for y in(425,455)]; solid(QX-34,QX,425,455,KH,KH+96)
MZ=(140,186); bx(QX-66,QX,324,556,*MZ,'drR','prop',2.); pic('marq',(QX-67.4,440,163),150,41,math.pi,2.,'drR','sql'); [bx(QX-68.6,QX-66,440+e*77.6-1.6,440+e*77.6+1.6,142,184,'brass',None,.4) for e in(1,-1)]; [s.box((QX-33,322.6 if e<0 else 557.4,163),(40,1,34),'mumW',None,.4) for e in(1,-1)]
bx(QX-66,QX,324,556,MZ[1],MZ[1]+1.2,'tar','tile',0); [bx(*q_,MZ[1],MZ[1]+7,'drR','prop',.5) for q_ in((QX-66,QX-63,324,556),(QX-66,QX,324,327),(QX-66,QX,553,556))]
lampm(s,'mbulb','#ffd9a0',4,3.2); [s.lathe((QX-66+i*0-1.4,y,z),[(0,-1.9),(1.7,-1.2),(1.9,0),(1.7,1.2),(0,1.9)],'mbulb',None,8,'none') for i in range(1) for z in MZ for y in np.linspace(330,550,34)]; [s.lathe((QX-58+i*7.4,y,140),[(0,-1.4),(1.7,-.8),(1.9,.4)],'mbulb',None,8,'none') for i in range(8) for y in(350,386,422,458,494,530)]
light('AREA',(QX-34,440,137),52000,(1.,.76,.42),110,(QX-34,440,0))
bx(QX-46,QX-4,596,614,190,356,'drR',None,1.6); [pic('lantern',(QX-25,605+e*9.4,273),29,153,e*math.pi/2,.8,'drR','sql') for e in(1,-1)]; [s.tube([(QX,605,z),(QX-10,605,z)],1.4,'iron') for z in(210,336)]
for i,(y,k) in enumerate(((284,'film0'),(596,'film1'),(640,'film2'))): bx(QX-5,QX,y-17,y+17,KH+24,KH+74,'brass',None,1.); pich(k,(QX-5.2,y,KH+49),30,math.pi,m='sqg',back='drK')
X,Y=np.meshgrid(np.linspace(QX-104,QX-1,12),np.linspace(412,468,10),indexing='ij'); s.sheet(X,Y,KH+.28+.10*np.sin(X*.23)*np.sin(Y*.31),'matr' if 'matr' in MATS else 'awnR','rug','near',.4)
def stanchion(x,y): s.lathe((x,y,KH),[(0,0),(5,0),(5,1),(1.2,2),(1.,34),(2.2,35),(2.2,37),(0,39)],'brass','prop',18)
for y in(404,476): [stanchion(x,y) for x in(1902,1936,1970)]; [s.tube([(x+34*t,y,KH+33-26*t*(1-t)) for t in np.linspace(0,1,11)],1.1,'awnR',res=8) for x in(1902,1936)]
# the cage where the cinema keeps what people left behind; its door and the padlock are in lost.js
CGX,CGY=1984,274; bx(CGX-13,CGX+13,CGY-18,CGY+18,KH,KH+3,'drK','prop',.4); bx(CGX-13,CGX+13,CGY-18,CGY+18,KH+31,KH+34,'drK','prop',.4); [s.cyl((CGX-12+i*3.4,CGY+e*17.4,KH+17),.45,28,'steel','Z',None,6,0) for i in range(8) for e in(1,-1)]; pich('lostp',(CGX-13.4,CGY,KH+39),30,math.pi,m='sq'); solid(CGX-13,CGX+13,CGY-18,CGY+18,KH+3,KH+31); s.box((CGX+4,CGY-6,KH+5),(8,11,4),'drB',None,.8,(0,0,.4)); s.tube([(CGX-2,CGY+9,KH+4),(CGX+5,CGY+12,KH+4.6),(CGX+7,CGY+5,KH+4.4)],1.7,'awnO'); 
# crates and a hoarding where the square ends on both sides of the cinema
def hoard(x0,x1,y): n=int((x1-x0)/8.6); [bx(x0+i*8.6,x0+i*8.6+8.2,y-1,y+1,KH,KH+92+((i*37)%5)*.6,'drG',None,.3) for i in range(n)]; solid(x0,x1,y-2,y+30,0,120)
hoard(1968,2002,684); hoard(2002,2076,214); [bx(2020+a_,2044+a_,186+b_,206+b_,KH+c_,KH+22+c_,'timber','prop',.8) for a_,b_,c_ in((0,0,0),(27,2,0),(12,1,22.2))]
# ---------------------------------------------------------------- the fountain
FX,FY_,FR=1420,440,92.; s.lathe((FX,FY_,KH),[(FR-20,0),(FR+4,0),(FR+4,3),(FR,5),(FR,16),(FR+2,17),(FR+2,20.4),(FR-13,20.4),(FR-13,18),(FR-11,16),(FR-11,11.4)][::1],'fount','tile',64); s.lathe((FX,FY_,KH+11.6),[(FR-10.8,0),(0,0)],'pool','tile',56); s.lathe((FX,FY_,KH+81.4),[(44.4,0),(0,0)],'pool',None,40); s.lathe((FX,FY_,KH+2),[(26,0),(26,10),(20,14),(15,20),(12,56),(15,62)],'fount','prop',32); s.lathe((FX,FY_,KH+60),[(10,0),(24,5),(46,16),(50,22),(50,25),(46,25),(42,19),(10,14),(10,15),(8,40),(11,43),(0,44)],'fount','prop',40)
s.lathe((FX,FY_,KH+103),[(0,0),(5,1),(7,6),(6.4,12),(3.4,17),(0,18)],'fount',None,20)
qf=np.random.RandomState(5); [s.cyl((FX+a_*math.cos(t),FY_+a_*math.sin(t),KH+11.62),1.15,.16,('brass','steel','copper')[i%3],'Z',None,12,0) for i,(a_,t) in enumerate(zip(qf.uniform(30,78,70),qf.uniform(0,6.28,70)))]
planks((1300,322),(1351.4,378.1),24,KH-.1,KH+20.7,1,'drK',1.2); s.artbox((1324.6,348.9,KH+9.82),(64,20,.3),{'+z':[*ASQ['menu'],1]},'drK',None,(0,-math.atan2(20.8,76.1),math.atan2(56.1,51.4)),0,gloss='sq'); s.box((1286,314,KH+.08),(12,26,.24),'drK',None,.05,(0,.0,.42))      # the pizza place's board fell against the rim: a way up
# ---------------------------------------------------------------- tables in front of the pizza place: a way for cars leads under all three
def chair(x,y,rz,m='drG'):
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,KH+c); s.box(P(0,0,25.4),(24,25,2),m,'prop',.6,(0,0,rz)); [s.tube([P(a*10,b*10.6,24.6),P(a*11.4,b*11.6,0)],.95,'iron',False,'prop',7) for a in(1,-1) for b in(1,-1)]; [s.tube([P(-11,b*10.6,25),P(-14,b*10.6,54)],.95,'iron') for b in(1,-1)]; [s.box(P(-12.4-i*.9,0,36+i*8),(1.4,24,5.6),m,None,.4,(0,-.1,rz)) for i in range(3)]; s.box(P(-13,0,40),(4,24,30),None,'prop',0,(0,0,rz),'phys')
def table(x,y,cl=True):
    [s.tube([(x+a*25,y+b*25,KH+41),(x+a*27,y+b*27,KH)],1.4,'iron',False,'prop',8) for a in(1,-1) for b in(1,-1)]; bx(x-31,x+31,y-31,y+31,KH+41,KH+43.6,'timber','prop',.6)
    if cl: s.artbox((x,y,KH+44),(66,66,.5),{'+z':ASQ['gingham']},'awnW',None,(0,0,0),.1,gloss='sq'); [s.add(mesh('hem',[(x+(ca*u_*33.2-sa*e*33.2),y+(sa*u_*33.2+ca*e*33.2),KH+44-dz-(2.2*math.sin(u_*9)**2 if dz else 0)) for u_ in np.linspace(-1,1,13) for dz in(0,8.6)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(12)],None,False),'awnR',None) for ca,sa in((1,0),(0,1)) for e in(1,-1)]
TB=(1350,1470,1590); TY=600
for i,x in enumerate(TB): table(x,TY); [chair(x+dx,TY+e*44,-e*math.pi/2,('drG','drR','drB')[i]) for e,dx in((1,-6),(-1,6))]
def glass_(x,y,z,m='xred'): s.lathe((x,y,z),[(1.9,0),(2.3,8),(2.2,8),(1.8,.6)],'glass',None,16) if False else s.lathe((x,y,z),[(0,0),(1.9,0),(2.3,6.2),(0,6.2)],m,None,16)
Z_=KH+44.3
for x,y,rz in((1350,600,.3),(1470-14,612,1.),(1590+8,598,2.)): s.cyl((x,y,Z_+.5),13.4,.7,'steel','Z',None,32,.1); s.decal((x,y,Z_+1.),(25,25),ASQ['pizza'],rz,'near','sq')
for x,y,m in((1332,584,'xred'),(1368,618,'awnO'),(1452,582,'awnO'),(1572,582,'xred'),(1488,620,'mumY')): glass_(x,y,Z_,m)
# the birthday: a cake on the middle table, presents under the chair, a string of flags
s.lathe((1478,596,Z_),[(0,0),(11,0),(11,.8),(9.4,.9),(9.4,7),(8.8,8),(0,8)],'mumW',None,32); s.lathe((1478,596,Z_),[(9.7,6),(9.9,7.4),(9,8.6),(0,8.7)],'mumR',None,32); [ball(s,(1478+7.6*math.cos(t),596+7.6*math.sin(t),Z_+9.2),.9,'xred',n=10) for t in np.arange(0,6.28,.785)]
PSX=(1410,1530)
for x,m in zip(PSX,('awnR','awnG')):      # parasols between the tables
    s.lathe((x,650,KH),[(0,0),(13,0),(13,3.4),(3,5),(2.4,12)],'concr','prop',20); s.cyl((x,650,KH+66),1.7,130,'timber','Z','prop',12,0); n=8
    for i in range(n): a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; k=(m,'awnW')[i%2]; R_,zt=60,KH+134; P0,P1=[(x+R_*math.cos(a),650+R_*math.sin(a),KH+112) for a in(a0,a1)]; thin(s,[(x,650,zt),P0,P1],k,.4); thin(s,[P0,P1,(P1[0],P1[1],KH+104),(P0[0],P0[1],KH+104)],k,.4)
    ball(s,(x,650,KH+135),2.4,'brass',n=12)
FL=[(1410+120*t,650,KH+101-44*t*(1-t)) for t in np.linspace(0,1,17)]; s.tube(FL,.3,'awnW',res=5); [thin(s,[(p[0]-3.4,650,p[2]),(p[0]+3.4,650,p[2]-0),(p[0],650,p[2]-9)],('awnR','mumY','awnB','awnG')[i%4],.25) for i,p in enumerate(FL[1:-1])]
def present_(x,y,z,a_,m,m2,rz): s.box((x,y,z+a_/2),(a_,a_*.9,a_),m,'prop',.3,(0,0,rz)); s.box((x,y,z+a_/2),(a_*.16,a_*.92,a_*1.02),m2,None,0,(0,0,rz)); s.box((x,y,z+a_/2),(a_*1.02,a_*.16,a_*1.02),m2,None,0,(0,0,rz)); [ball(s,(x+math.cos(rz+e)*a_*.18,y+math.sin(rz+e)*a_*.18,z+a_*1.08),a_*.13,m2,(1.4,.8,.7),n=10) for e in(0,math.pi)]
present_(1505,657,KH,15,'awnB','mumY',.3); present_(1492,671,KH,11,'awnR','awnW',1.1); present_(1524,672,KH,9,'awnG','mumY',.7)
# the edge of a pizza nobody wanted, under a chair at the far end
CRU=(1630,652); s.tube([(CRU[0]+7*math.cos(t),CRU[1]+7*math.sin(t),KH+.9) for t in np.linspace(.2,1.9,9)],[.6,1.,1.15,1.2,1.2,1.2,1.1,.9,.5],'coir',res=9) if False else None      # drawn in the page, one can take it along
# ---------------------------------------------------------------- what else stands about
def lamppost(x,y): s.lathe((x,y,KH),[(0,0),(9,0),(9,4),(6,8),(5,30),(3.4,34),(2.8,190),(4,194),(0,196)],'iron','prop',18); s.box((x,y,KH+208),(17,17,26),'trim',None,0); [s.box((x+a*8.6,y+b*8.6,KH+208),(1.6,1.6,28),'iron',None,0) for a in(1,-1) for b in(1,-1)]; s.lathe((x,y,KH+221),[(15,0),(13,3),(4,14),(2,20),(0,22)],'iron',None,8)
LAMPS=[(1000,130),(1300,130),(1600,130),(1900,130),(1250,-130),(1560,-130),(1870,-130),(1190,560),(1700,470)]
for x,y in LAMPS: lamppost(x,y)
pich('wanted',(1300,130-4.7,KH+40),17,S_); pich('wanted',(1190,560-4.7,KH+42),17,S_); pich('sock',(1000,130-4.7,KH+42),15,S_); pich('clean',(1900,130-4.9,KH+60),19,S_,back='steelw'); pich('clean',(1600,130-4.9,KH+60),19,S_,back='steelw')
def tree_(x,y,H,R,cr,n,ms,seed,k=(6,10.5),col='prop',zb=KH-.5,cut=None):
    q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,20 if col else 9,endpoint=False); P=[]; zc=zb+H+cr*.36
    for z in (np.r_[np.linspace(0,8,5),np.linspace(14,H,9)] if col else np.linspace(0,H,4)): w=R*(1-.55*z/H)+R*.8*math.exp(-z/4.); P.append([(x+w*(1+.10*math.sin(5*t+z*.05))*math.cos(t)+math.sin(z*.03+seed)*1.5,y+w*(1+.10*math.sin(5*t+z*.05))*math.sin(t),z+zb) for t in a])
    v,f=grid(np.array(P),True); s.add(mesh('trunk',v,[g[::-1] for g in f],None,True),'barkt',col,'near' if col else 'far')
    for b in range(9 if col else 5): t=b*2.4+seed; z0=zb+H*q.uniform(.62,.98); L=cr*q.uniform(.7,1.1); up=L*q.uniform(.25,.7); u=np.linspace(0,1,6 if col else 3); s.tube([(x+(L*w)*math.cos(t+.3*w),y+(L*w)*math.sin(t+.3*w),z0+up*w**.8) for w in u],R*.38*(1-u*.86),'barkt',False,None,6,'far')
    for j,m in enumerate(ms):
        c=[]
        for _ in range(n//len(ms)): d=q.normal(0,1,3); d/=np.linalg.norm(d); w=q.uniform(.35,1)**.45; c.append((x+d[0]*w*cr*1.25,y+d[1]*w*cr*1.25,zc+d[2]*w*cr*.8+3*math.sin(d[0]*7)))
        leaves(s,[p for p in c if not(cut and cut(p))],m,k,seed*7+j,'far')
RED,YEL,GRN=('aut0','aut1','aut2'),('ly0','ly1','aut1'),('lg0','lg1','ly1')
TREES=[(1080,300,RED,3),(1740,290,YEL,5),(1020,540,YEL,8),(1912,590,RED,11)]
for x,y,c,sd in TREES:      # each stands in a square of earth with an iron grid round it
    tree_(x,y,104,7,62 if sd<11 else 48,1500 if sd<11 else 1000,c,sd,(5.4,9),cut=lambda p:p[0]>1926 and p[1]<564 and 128<p[2]<206); bx(x-24,x+24,y-24,y+24,KH-.3,KH+.35,'grate','tile',.2,'share'); bx(x-15,x+15,y-15,y+15,KH,KH+.6,'mud','rug',.2,'share')
def bench_(x,y,rz): 
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,KH+c); [s.box(P(-9+q*6,0,25),(5.2,76,1.8),'timber','prop',.3,(0,0,rz)) for q in range(4)]; [s.box(P(-14-q*1.2,0,34+q*7),(1.6,76,5.4),'timber','prop',.3,(0,-.18,rz)) for q in range(3)]
    for b in(-30,30): s.box(P(6,b,12),(2.2,2.8,24.6),'iron','prop',.3,(0,0,rz)); s.box(P(-13,b,26),(2.2,2.8,52),'iron','prop',.3,(0,-.12,rz)); s.box(P(-4,b,23),(20,2.8,1.8),'iron',None,.2,(0,0,rz))
BEN=((1248,400,0),(1340,228,math.pi/2)); [bench_(*q_) for q_ in BEN]
def hydrant(x,y): s.lathe((x,y,KH),[(0,0),(12,0),(12,5),(9.4,7),(8.4,9),(8.0,36),(9.6,37),(9.6,41),(8.4,46),(4.8,51),(0,52.5)],'hydr','prop',30); [s.cyl((x+e*9.6,y,KH+27),3.6,5,'steel','X',None,6,.4) for e in(1,-1)]; s.cyl((x,y-9.6,KH+26),4.8,5,'steel','Y',None,6,.5); s.cyl((x,y,KH+53),2.4,3.4,'steel','Z',None,6,.3)
hydrant(1480,134)
def litter(x,y): s.lathe((x,y,KH),[(0,0),(12,0),(13.6,46),(12.8,46),(11.6,3)],'drG','prop',26); [s.lathe((x,y,KH+h),[(12.7+h*.02,0),(13.4+h*.02,1),(12.7+h*.02,2)],'brass',None,26) for h in(5,40)]; ball(s,(x+3,y-2,KH+44),7,'page',(1,1,.7),n=10); s.box((x-4,y+3,KH+46),(12,12,2.4),'page',None,.2,(.5,.3,.4))
litter(1230,688); litter(1680,140); litter(1846,300)
def aboard(k,x,y,rz): 
    C,Sn=math.cos(rz),math.sin(rz); w=24; h=w*ASQ[k][3]/ASQ[k][2]
    for e in(1,-1): s.artbox((x+C*e*h*.13,y+Sn*e*h*.13,KH+h*.49),(1.4,w,h),{'+x' if e>0 else '-x':ASQ[k]},'drK','prop',(0,-e*.26,rz),.2,gloss='sq')
aboard('toyb',1640,590+52,-2.2); 
# a flower bed made of stone all along Chestnut Road; the traffic behind it never stops
def flowerc(x,y,z,m,R,seed): q=np.random.RandomState(seed); P=[(x+R*7*a*math.cos(b),y+R*7*a*math.sin(b),z+R*(6.4-3.6*a*a)+q.uniform(-.4,.4)) for a,b in zip(q.uniform(0,1,40)**.6,q.uniform(0,6.283,40))]; leaves(s,P,m,(.9*R,1.7*R),seed,'near',.5); leaves(s,[(p[0],p[1],p[2]-R*1.6) for p in P[::2]],'lg1',(1.*R,2.*R),seed+1,'near',1.); s.lathe((x,y,z),[(5.4*R,0),(6.6*R,2.6*R),(3*R,5.2*R),(0,5.6*R)],'hedg',None,12)
for y0_,y1_ in((190,250),(262,476),(488,690),(-190,-156)):      # by the road there is room for whoever walks along it
    bx(888,914,y0_,y1_,KH,KH+17,'step','prop',1.2); bx(891,911,y0_+3,y1_-3,KH+15,KH+17.6,'mud',None,.2); n=int((y1_-y0_)/21); [flowerc(901,y0_+11+i*(y1_-y0_-22)/max(1,n-1),KH+16.6,('mumY','mumR','mumW','awnO')[(i*3+int(y0_))%4],1.4,int(y0_)%50+i) for i in range(n)]
solid(872,888,-240,SY,0,140); solid(884,970,SY-2,SY+40,0,140); planks_=[bx(884+i*8.6,884+i*8.6+8.2,SY-1+(i%2)*.5,SY+1+(i%2)*.5,KH,KH+88+((i*37)%5)*.7,'timber',None,.3) for i in range(10)]; bx(884,970,SY+1,SY+4,KH+20,KH+26,'timber',None,.3); bx(884,970,SY+1,SY+4,KH+66,KH+72,'timber',None,.3)
# a bicycle with a basket, leaning on the laundromat
def wheel_(c,R,rz,m='black'):
    C,Sn=math.cos(rz),math.sin(rz); s.tube([(c[0]+R*math.cos(t)*C,c[1]+R*math.cos(t)*Sn,c[2]+R*math.sin(t)) for t in np.linspace(0,2*np.pi,30,endpoint=False)],1.3,m,True,'prop',7); [s.tube([(c[0]+R*math.cos(t)*C,c[1]+R*math.cos(t)*Sn,c[2]+R*math.sin(t)),(c[0]-R*math.cos(t)*C,c[1]-R*math.cos(t)*Sn,c[2]-R*math.sin(t))],.12,'steel',res=5) for t in np.arange(0,math.pi,.393)]; s.cyl(c,1.4,5,'steel','Y',None,12,.2,rot=(0,0,rz))
bz=.10; bw=lambda u,z,d_=0:(1108+u*math.cos(bz),676+u*math.sin(bz)+d_+z*.10,KH+z); [wheel_(bw(u,19.6),18.4,bz) for u in(-30,30)]
for a_,b_,w in(((-30,19.6),(-8,17),1.),((-8,17),(18,44),1.3),((-8,17),(-16,50),1.2),((-14,46),(18,46),1.2),((-30,19.6),(-14,46),.9),((30,19.6),(18,50),1.1),((18,50),(17,58),1.1)): s.tube([bw(*a_),bw(*b_)],w,'drT',False,'prop',8)
s.box(bw(-16,52),(13,6,2.4),'drK',None,1.,(0,0,bz)); s.tube([bw(24,58,8),bw(17,59,5),bw(17,59,-5),bw(24,58,-8)],.8,'steel'); s.tube([bw(-8,17,-4),bw(-8,17,4)],3.2,'steel',res=12); s.lathe(bw(33,44),[(0,0),(7,0),(9,13),(8.2,13),(6.4,1)],'wickr',None,18); [ball(s,(bw(33,44)[0]+a_,bw(33,44)[1]+b_,bw(33,44)[2]+12),3.6,m,n=12) for a_,b_,m in((-2,2,'awnO'),(3,-1,'xgreen'),(1,3,'awnR'))]; pich('sock',(1078,SY-1.2,KH+58),15,S_)
# the bus stop on the park's side, a bollard or two, a letter box
s.cyl((1350,-148,KH+62),1.8,124,'iron','Z','prop',14,.3); s.artbox((1350,-148,KH+116),(3,30,24),{'+x':A3['busstop'],'-x':A3['busstop']},'steelw',None,(0,0,0),.4,gloss='art3') ; [s.lathe((x,204,KH),[(0,0),(6,0),(6,3),(4.4,5),(4.2,30),(5.4,32),(4.6,38),(0,40)],'iron','prop',18) for x in(1060,1090,1210,1240,1770,1890,1920)]
bx(1400,1500,-184,-160,KH,KH+2,'step',None,.4) if False else None; bench_(1450,-172,math.pi/2)
def postbox(x,y): s.lathe((x,y,KH),[(0,0),(15,0),(15,6),(13,8),(13,60),(15,61),(15,66),(11,72),(0,75)],'hydr','prop',30); s.box((x,y-13,KH+52),(15,2,2.2),'black',None,.2); s.artbox((x,y-13.4,KH+36),(11,.4,14),{'-y':ASQ['open']},'mumW',None,(0,0,0),0,gloss='sq')
postbox(1570,136)
# newspaper on the ground, leaves in the corners, puddles round the fountain and in the gutter
def lie(k,x,y,w,rz): X,Y=np.meshgrid(np.linspace(-.5,.5,10),np.linspace(-.5,.5,10),indexing='ij'); h=w*ASQ[k][3]/ASQ[k][2]; C,Sn=math.cos(rz),math.sin(rz); o=s.sheet(x+X*w*C-Y*h*Sn,y+X*w*Sn+Y*h*C,KH+.22+.3*np.maximum(0,np.sin(X*5+1)*np.sin(Y*4)),'sq',None,'share'); uv=o.data.uv_layers.new(name='uv0'); a_=ASQ[k]; [setattr(uv.data[li],'uv',(a_[0]+(X.ravel()[o.data.loops[li].vertex_index]+.5)*a_[2],a_[1]+(Y.ravel()[o.data.loops[li].vertex_index]+.5)*a_[3])) for li in range(len(o.data.loops))]
lie('paper',1204,380,22,.5); lie('paper',1700,560,22,-1.1)
hollow=lambda x,y:926<x<974 and 196<y<316      # where the toads go down
def strew(n,x0,x1,y0,y1,seed,m=RED,k=(1.5,2.9),z=KH,lm='share'): qz=np.random.RandomState(seed); L=[(qz.uniform(x0,x1),qz.uniform(y0,y1),z+qz.uniform(.12,.6)) for _ in range(n)]; [leaves(s,L[i::len(m)],c,k,seed*3+i,lm,.22) for i,c in enumerate(m)]
for i,(x,y,c,_) in enumerate(TREES): qz=np.random.RandomState(i); P=[(x+a_*math.cos(t),y+a_*math.sin(t),KH+qz.uniform(.4,1.)) for a_,t in zip(np.abs(qz.normal(0,70,300))+8,qz.uniform(0,6.28,300))]; P=[p for p in P if not hollow(*p[:2]) and not(1834<p[0]<1866 and p[1]>618) and p[1]<SY-2 and p[0]<1992]; [leaves(s,P[j::3],m,(1.6,3.),i*9+j,'share',.22) for j,m in enumerate(c)]
strew(500,980,2030,92,109,7,z=0); strew(260,900,2030,-109,-92,8,YEL,z=0); strew(260,960,1980,-90,90,9,z=0); strew(300,960,2040,112,188,1,('ly1','aut1','aut0')); strew(360,900,2040,-190,-114,2,YEL); strew(200,980,1960,640,698,3); strew(120,980,1230,712,950,4,z=LZ,lm='near',m=YEL); strew(120,1380,1660,712,950,5,z=PZ,lm='near'); strew(110,1680,1960,712,950,6,z=TZ,lm='near',m=YEL); strew(50,1250,1360,712,950,12,z=CZ,lm='near')
def puddle(x,y,a,b,seed=1,z=KH): s.add(mesh('pud',[(x,y,z+.05)]+[(x+a*math.cos(t)*(1+.16*math.sin(3*t+seed)),y+b*math.sin(t)*(1+.2*math.sin(2*t+seed)),z+.05) for t in np.linspace(0,2*np.pi,40,endpoint=False)],[(0,1+i,1+(i+1)%40) for i in range(40)],None,False),'puddle',None,'share')
for i,(x,y,a,b,z) in enumerate(((1330,540,24,11,KH),(1522,400,16,22,KH),(1050,-98,46,7,0),(1500,99,50,7,0),(1240,40,30,14,0),(1897,386,13,9.5,KH),(1650,-96,40,8,0))): puddle(x,y,a,b,i,z)
s.cyl((1450,30,.1),20,.3,'grate','Z',None,40,.1); [s.box((1450+a*7,30+b*7,.3),(4,4,.2),'black',None,0) for a in(-1,0,1) for b in(-1,0,1)]
# cones and boards round the new stones
def cone(x,y,z): s.box((x,y,z+.8),(15,15,1.6),'awnO','prop',.4); s.lathe((x,y,z+1.6),[(6,0),(4.1,10),(0,10)],'awnO','prop',26); s.lathe((x,y,z+11.6),[(4.1,0),(2.8,7),(0,7)],'winf','prop',26); s.lathe((x,y,z+18.6),[(2.8,0),(1.3,8),(0,8.4)],'awnO','prop',26)
cone(WS[0]-8,WS[2]-4,KH); cone(WS[1]+9,WS[3]-4,KH); [s.box((1246+(i%4)*13,684-(i//4)*13,KH+2+(i//8)*4),(12.4,12.4,3.8),'step','prop',.5,(0,0,.05*(i%3))) for i in range(8)]; aboard('wetsand',WS[0]-20,WS[2]+14,math.pi*1.2)
# ---------------------------------------------------------------- what stands behind
def far_house(cx,sg,w,m,rf,z1=240,d=300,rise=130,door='drG'):
    y=sg*400; Y=lambda v:sg*(400+v); s.box((cx,Y(d/2),z1/2),(w,d,z1),m,None,0,lm='far'); o=mesh('fr',[(cx-w/2-16,Y(-16),z1-14),(cx+w/2+16,Y(-16),z1-14),(cx+w/2+16,Y(d/2),z1+rise),(cx-w/2-16,Y(d/2),z1+rise),(cx-w/2-16,Y(d+16),z1-14),(cx+w/2+16,Y(d+16),z1-14)],[(0,1,2,3),(3,2,5,4)] if sg>0 else [(3,2,1,0),(4,5,2,3)],None,False); s.add(o,rf,None,'far')
    for e in(1,-1): s.add(mesh('gb',[(cx+e*w/2,Y(0),z1),(cx+e*w/2,Y(d),z1),(cx+e*w/2,Y(d/2),z1+rise-14)],[(0,1,2) if e*sg>0 else (2,1,0)],None,False),m,None,'far')
    for u in(-.31,.31):
        for z in(92,186): s.box((cx+u*w,y-sg*1,z),(60,3,58),'glassd',None,0,lm='far'); [s.box((cx+u*w+a,y-sg*2.4,z+b),(c,4,e),'trim',None,0,lm='far') for a,b,c,e in((-31,0,6,66),(31,0,6,66),(0,31,68,6),(0,-31,72,6),(0,0,3,58))]
    for e in(1,): [s.box((cx+e*(w/2+1),Y(v),186),(3,56,58),'glassd',None,0,lm='far') for v in(80,220)]
    s.box((cx,y-sg*1.5,78),(56,4,112),door,None,0,lm='far'); s.box((cx,y-sg*30,150),(140,60,8),'trim',None,0,lm='far'); [s.box((cx+e*60,y-sg*54,76),(8,8,146),'trim',None,0,lm='far') for e in(1,-1)]; s.box((cx+w*.3,Y(d*.45),z1+rise),(44,44,120),'bkA',None,0,lm='far')
for cx,sg,m,rf,dr in((420,1,'sidD','rfC','drY'),(0,1,'sidA','rfB','drR'),(-420,1,'sidB','rfA','drB'),(-860,1,'sidF','rfC','drG'),(420,-1,'sidE','rfB','drT'),(0,-1,'bkS','rfC','drK'),(-420,-1,'sidF','rfD','drG'),(-860,-1,'bkA','rfA','drG')): far_house(cx,sg,300,m,rf,door=dr)
def row(x0,y0,n,step,seed,dy=0,dx=1):      # roofs further off
    q=np.random.RandomState(seed)
    for i in range(n): x,y=(x0+i*step+q.uniform(-30,30),y0+q.uniform(-30,30)) if dx else (x0+q.uniform(-30,30),y0+i*step+q.uniform(-30,30)); w,d,h,rs=q.uniform(240,320),q.uniform(220,300),q.uniform(180,250),q.uniform(90,140); m=('sidA','sidB','sidD','sidE','bkA','bkS','stuc')[q.randint(7)]; s.box((x,y,h/2),(w,d,h),m,None,0,lm='far'); s.add(mesh('fr',[(x-w/2-14,y-d/2-14,h-12),(x+w/2+14,y-d/2-14,h-12),(x+w/2+14,y,h+rs),(x-w/2-14,y,h+rs),(x-w/2-14,y+d/2+14,h-12),(x+w/2+14,y+d/2+14,h-12)],[(0,1,2,3),(3,2,5,4)],None,False),('rfA','rfB','rfC','rfD')[q.randint(4)],None,'far'); [s.add(mesh('gb',[(x+e*w/2,y-d/2,h),(x+e*w/2,y+d/2,h),(x+e*w/2,y,h+rs-10)],[(0,1,2) if e>0 else (2,1,0)],None,False),m,None,'far') for e in(1,-1)]; [s.box((x+u_*w,y-d/2-1,h*z_),(46,3,46),'glassd',None,0,lm='far') for u_ in(-.28,.28) for z_ in(.36,.76)]
row(1080,1330,6,390,3); row(-700,1240,4,430,7); row(1300,1760,4,460,9); row(2520,520,3,430,11); row(-900,-1300,4,430,5)
qf=np.random.RandomState(8)
FT=[(560,300),(-210,300),(210,640),(-640,300),(540,-300),(210,-290),(-210,-300),(-640,-310),(1000,1120),(1500,1120),(2050,1100),(2470,330),(2620,300),(2350,-280),(2700,-300),(3000,260)]
PK=[(980,-330),(1310,-300),(1480,-420),(1700,-310),(1950,-330),(2120,-520),(1080,-620),(1330,-760),(1830,-700),(1600,-900),(2000,-980),(1100,-1040),(1420,-1200),(1760,-1240),(2300,-820),(2260,-1200)]      # the trees of the park, over the hedge
for x,y in FT+PK: tree_(x,y,150*qf.uniform(.85,1.2),9,95*qf.uniform(.9,1.15),540,(RED,YEL,GRN)[qf.randint(3)],qf.randint(99),(13,22),None,KH)
frame_(884,X1+FAR,-2300,GY-44,KH,'lawn',10); frame_(X0,1120,GY-44,GY-9,KH,'lawn',3); frame_(1180,X1+FAR,GY-44,GY-9,KH,'lawn',3); s.cyl((1640,-560,KH+.4),150,.6,'puddle','Z',None,40,0,lm='far'); strip(s,[(1150,-238),(1160,-340),(1230,-460),(1380,-600),(1400,-800),(1300,-1000)],46,'slabs',KH+.3,'far')
s.lathe((-1700,620,0),[(6,0),(6,520),(0,520)],'drY',None,4,'far'); s.box((-1640,620,520),(420,12,14),'drY',None,0,lm='far')      # the crane of the building site, a long way west
# ---------------------------------------------------------------- the race against the shiny cars: under the three tables, over a bench, round behind the fountain and up onto its rim, off it with a jump across the way one came, between the ropes in front of the cinema. Shoes, the wet place and who minds them: src/open/square/dodge.js
Z=KH+.05; CD=Z+.05; SE=KH+26.55; RM=KH+20.45; on_=lambda d:(1420+86.5*math.cos(math.radians(80))+.985*d,FY_+86.5*math.sin(math.radians(80))-.174*d); rim_=[(1420+86.5*math.cos(math.radians(a)),FY_+86.5*math.sin(math.radians(a)),RM,13,'ramp') for a in np.arange(80,262,18)]
s.course([[(1700,602,Z,18,'pave'),(1650,602,Z,19,'pave'),(1590,602,Z,19,'pave'),(1530,602,Z,19,'pave'),(1470,602,Z,19,'pave'),(1410,602,Z,19,'pave'),(1350,602,Z,19,'pave'),(1304,599,Z,18,'pave'),(1269,583,Z,17,'pave'),(1252,558,Z,16,'pave'),
  (1248.5,530,CD,14.5,'card'),(1248.5,518,CD+1.6,13,'card'),(1248.5,452,SE-1.6,13,'card'),(1248.5,438,SE,13,'card'),(1248.5,400,SE,13,'card'),(1248.5,364,SE,13,'card'),(1248.5,350,SE-1.8,13,'card'),(1248.5,298,CD+1.6,13.5,'card'),(1249,286,CD,15,'card'),
  (1254,270,Z,16,'pave'),(1272,257,Z,17,'pave'),(1310,252,Z,18,'pave'),(1370,252,Z,18,'pave'),(1430,254,Z,18,'pave'),(1476,266,Z,17,'pave'),(1505,294,Z,16,'pave'),(1517,328,Z,15,'pave'),(1521,356,Z,15,'pave'),(1535,394,Z,16,'pave'),(1564,425,Z,17,'pave'),(1599,446,Z,18,'pave'),(1617,470,Z,18,'pave'),(1607,493,Z,17,'pave'),(1580,501,Z,16,'pave'),
  (*on_(122),CD,14.5,'card'),(*on_(110),CD+1.8,13,'card'),(*on_(62),RM-1.6,13,'card'),(*on_(50),RM+.1,13,'card'),(*on_(16),RM+.05,13,'card'),*rim_,
  (1420,353.5,RM+.05,13,'card'),(1446,353.5,RM+.5,13,'card'),(1476,353.5,RM+3.2,13,'card'),(1504,353.5,RM+7.2,14,'air'),(1536,353.5,KH+9,16,'card'),(1562,353.5,KH+4.2,16,'card'),(1592,353.5,CD,18,'card'),
  (1622,353,Z,20,'pave'),(1660,353,CD,15,'card'),(1680,353,KH+3.4,14,'air'),(1704,353,Z,19,'pave'),(1760,352,Z,20,'pave'),(1820,352,Z,21,'pave'),(1870,358,Z,23,'pave'),(1905,378,Z,21,'pave'),(1919,408,Z,20,'pave'),(1919,444,Z,20,'pave'),(1918,478,Z,20,'pave'),(1908,515,Z,20,'pave'),(1882,540,Z,19,'pave'),(1846,555,Z,18,'pave'),(1798,576,Z,18,'pave'),(1750,595,Z,18,'pave')]])
s.meta['taper']=26; s.build(); s.meta.pop('taper'); s.supports(24,('card',),('blocks','books'),2.2,avoid=lambda x,y:(x-FX)**2+(y-FY_)**2<100**2 or 1230<x<1266 and 356<y<444)
M('chalk','paint','#f7f4ec',1,0,24)
for idx in s.segs(('pave',)): s.tapes(idx,'near','chalk')
for q_ in range(2):
    for b in range(15): c=s.P[0]+s.T[0]*(q_*1.3)+s.R[0]*((b-7)*18/15); (q_+b)%2 and s.box((c[0],c[1],KH+.07),(1.25,18/15*.96,.06),'chalk',None,0,lm='share')
for k,x,y in(('can',1690,110-8),('can',1260,-104),('cork',1400,652),('cork',1560,560),('can',1820,320),('crayon',1716,642),('ball',1886,640),('duck',1196,500),('marble',1770,650),('marble',1776,646),('can',1210,672)): s.prop(k,x,y,KH if abs(y)>RY else 0,x*.1)
s.meta['lamps']=[[x,KH+208,-y] for x,y in LAMPS]
dome(s,"day",SUN,"#a9c4e6"); s.dome.location=(1470/8.,380/8.,0); s.meta.update(title="Button Street East",walls=[X0+8,X1,Y0,Y1,700],dome=8.,far=3600,near=.3,haze=[.93,.72,.52,.00036])
if __name__=='__main__': main(s,(1420,300,20),nearsize=int(os.environ.get('NEAR',4096)),floorsize=int(os.environ.get('FLOOR',2048)),farsize=int(os.environ.get('FAR',2048)))
