# THE OPEN STORY, first place: Lullaby Lane on an autumn morning. Your house (number 12), the two next to it and the three across, from the road works in the west to the corner of Chestnut Road in the east.
# x runs along the street, y to the north, 1 unit = 1.75 cm. The road lies at 0, everything beside it KH higher; the houses begin at y = +-FY. Tall grass, leaves, animals and everybody else are drawn in the page.
from homekit import *
from farkit import strip
from button_kit import toad,toadsign,holed
import trim
def tube_(self,pts,r,m,cyc=False,col=None,res=6,lm='near'):
    """the same pipe as in kit.py, made straight away: there are too many things on this street to ask Blender's curves each time. r may be a list"""
    P=np.array(pts,float); n=len(P); R=np.broadcast_to(np.asarray(r,float),(n,)); T=np.roll(P,-1,0)-np.roll(P,1,0) if cyc else np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; k=max(6,res); u=np.cross(T[0],(0,0,1.) if abs(T[0][2])<.9 else (1.,0,0)); G=[]
    for i in range(n): u=u-T[i]*u.dot(T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); G.append([P[i]+R[i]*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*np.pi,k,endpoint=False)])
    if cyc: G.append(G[0])
    v,f=grid(np.array(G),True); f=[tuple(q) for q in f]
    if not cyc: f+=[tuple(range(k-1,-1,-1)),tuple(range((n-1)*k,n*k))]
    o=mesh('t',v,f,None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return self.add(o,m,col,lm)
Room.tube=tube_
X0,X1,Y1=-620,1000,420; RY,PV,KH,FY,PORCH=110,190,6.,400,26.
_bx=Room.box; Room.box=lambda self,c,d,m,col='wood',bev=.3,rot=(0,0,0),lm='near',seg=2: _bx(self,c,d,m,col,bev,rot,lm,seg if bev>.7 else 1)      # a small round edge needs one step
s=Room('button',(X0,X1,-Y1,Y1,420)); r=s.rng; SUN=(.80,-.345,.50); s.meta.update(zs=[1.4,7.6,14,27,44,80,140,230],baseSurf='tile',base=-20.,probes=(98,52),far=2900)
NIGHT=os.environ.get('NIGHT')=='1'      # the same street after dark: the same shapes, other light (night.py). Writes night_*.webp, and night.bin/.json with only what the day doesn't have
if NIGHT: import night; night.sky(s)
else:
    hour(s,SUN,'#6fa4dc','#e9d9c4','#ffd9a0',1.95,1.0,6); sun=light('SUN',(0,0,0),6.0,(1.,.80,.56),.022); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
    for x,y,e in((-428,-252,.30),(-206,-150,.22)): p=Vector((x,y,6))+Vector(SUN).normalized()*350; o=light('SPOT',tuple(p),9e6,(1.,.80,.56),8); o.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler(); o.data.spot_size=e; o.data.spot_blend=.35      # where the sun finds a gap between two houses
M('asphalt','tarmac','#c9ccd4',.85,0,60,'#4b4e54',surf='tile'); M('drive','concrete','#efe9dc',.8,0,90,'#b9b3a6',surf='tile'); M('kerb','concrete','#e6dfd0',.8,0,60,'#a8a295'); M('slabs','slabs','#efe6d6',.75,0,74,'#a29c90',surf='tile'); M('flag','slabs','#f0ddbf',.8,0,50,'#b3a68e',surf='tile'); M('lawn','lawn','#dff2a0',1,0,46,'#5c7a30',surf='grass'); M('mud','stone','#e0ab80',1,0,22,'#6a4c34',surf='rug'); M('wetslab','slabs','#8f8a84',.22,0,74,'#5a564e'); M('wetroad','tarmac','#7c8088',.2,0,60,'#2c2e32')
for k,c in dict(sidA='#a9bfca',sidB='#e8d6a6',sidD='#e6b8a0',sidE='#ebe6d8',sidF='#8fa9a4').items(): M(k,'paint',c,.6,0,40,c)
M('bkS','brick','#f0c4a0',.9,0,30,'#a5714e'); M('bkA','brick','#ffd2be',.9,0,30,'#a06a52')
for k,c in dict(rfA='#c9b7b9',rfB='#ffb898',rfC='#c6dcec',rfD='#efdca8').items(): M(k,'shingle',c,.85,0,84,'#6a6468' if k!='rfB' else '#9a5c48')
for k,c in dict(drR='#b83224',drB='#2c5f86',drG='#2f6b45',drY='#e0a52c',drK='#3a3340',drT='#2f9a94').items(): M(k,'paint',c,.3,0,40)
M('trim','paint','#f6f1e4',.5,0,40); M('curtA','fabric','#d98a5a',.9,0,20); M('curtB','fabric','#e9e0c8',.9,0,20); M('step','stone','#efe6d6',.8,0,60,'#b3a996'); M('picket','wood','#f4efe2',.7,0,40,'#d9d2c2'); M('fenceb','wood','#c49a6a',.8,0,40); M('hedg','paint','#46622c',1,0,14,'#3c5a28'); M('hedg2','paint','#6b8a3a',.7,0,14)
M('ly0','paint','#e8b030',.62,0,14); M('ly1','paint','#d98f26',.62,0,14); M('lg0','paint','#7f9f3a',.62,0,14); M('lg1','paint','#5f8a30',.62,0,14); M('aut0','paint','#d2561a',.62,0,14); M('aut1','paint','#e39230',.62,0,14); M('aut2','paint','#a8341c',.62,0,14); M('barkt','wood','#8a6d54',1,0,16,'#6d543e',ns=2.2)
M('hydr','plastic','#c4281e',.22,0,30); M('cone','plastic','#ee6418',.4,0,30); M('mumY','paint','#f2b62c',.6,0,14); M('mumR','paint','#c23a5a',.6,0,14); M('mumW','paint','#f4eee2',.6,0,14); M('pumpk','plastic','#e07a1c',.4,0,24); M('stem','paint','#6b7a3a',.7,0,14); M('chalk','paint','#f7f4ec',1,0,24); M('chalkp','paint','#f0a6b8',1,0,24); M('chalkb','paint','#9cc8e8',1,0,24); M('puddle','plain','#5f7488',.03,0,16,'#48545e'); M('grate','plain','#3a3d40',.45,.6,16); M('hall','plaster','#d9b98c',.9,0,40); M('hallfl','planks','#ffb08a',.6,0,56,'#8a4a34',surf='wood'); M('matr','fabric2' if False else 'fabric','#b0402c',.95,0,10,'#9a3a28'); M('coir','fabric','#a9824e',1,0,7,'#8f6d42'); M('swing_','rubber','#2a2c30',.8,0,8)
FX,FY0=0,0
# ---- the ground. The lawns have small hills: `hill` is written the same way in src/open/turf.js, so the grass knows how high it stands
LAWNS=[]
def hill(L,x,y):
    x0,x1,y0,y1,a,b,c=L; u=(x-x0)/(x1-x0); v=(y-y0)/(y1-y0); e=np.clip(np.minimum(np.minimum(u,1-u)*(x1-x0),np.minimum(v,1-v)*(y1-y0))/26.,0,1); e=e*e*(3-2*e); return a*e*(1+.6*np.sin(x*.052+b)*np.sin(y*.047+c)+.4*np.sin(x*.021+y*.033+b*2))*.5
def ground(x,y):
    for L in LAWNS:
        if L[0]<=x<=L[1] and L[2]<=y<=L[3]: return KH+float(hill(L,x,y))
    if abs(y)<RY: return 0.
    return KH
q=np.random.RandomState(3)
for sg in(1,-1):
    for cx in(-420,0,420):
        for a,b in((-165 if cx>-420 else X0-cx,-24),(24,165 if cx<420 else 171)): y0,y1=sorted((sg*PV,sg*FY)); LAWNS.append((cx+a,cx+b,y0,y1,round(float(q.uniform(2.4,4.6)),2),round(float(q.uniform(0,6)),2),round(float(q.uniform(0,6)),2)))
for L in LAWNS:
    nx,ny=max(8,int((L[1]-L[0])/9)),max(8,int((L[3]-L[2])/9)); X,Y=np.meshgrid(np.linspace(L[0],L[1],nx),np.linspace(L[2],L[3],ny),indexing='ij'); s.sheet(X,Y,KH+hill(L,X,Y),'lawn','mown','floor')
FAR=2300
def flat(x0,x1,y0,y1,z,m,lm='floor',col='tile',n=2): return flatp(s,x0,x1,y0,y1,z,m,lm,col,n)
def frame_(x0,x1,y0,y1,z,m):    # the same ground outside, where nobody drives
    flat(x0,x1,y0,y1,z,m,'far',None,6)
holed(flat,X0,X1,-RY,RY,0,'asphalt',lm='floor',col='tile',n=12)
DRV=(-210,210); DW=45
def runs(): a=[X0]; [a.extend((d-DW,d+DW)) for d in DRV]; a.append(598); return list(zip(a[::2],a[1::2]))
for sg in(1,-1):
    f=lambda a,b:tuple(sorted((sg*a,sg*b)))
    for a,b in runs(): flat(a,b,*f(RY+4,PV),KH,'slabs','floor','tile',8); s.box(((a+b)/2,sg*(RY+2),KH/2),(b-a,5,KH+.24),'kerb','prop',.8,lm='near')
    for d in DRV:        # the drives, and where they come down to the road
        flat(d-DW,d+DW,*f(RY+22,418),KH,'drive','floor','tile',8); X,Y=np.meshgrid(np.linspace(d-DW,d+DW,6),np.linspace(sg*(RY-1),sg*(RY+22),9),indexing='ij'); t=(np.abs(Y)-RY+1)/23.; s.sheet(X,Y,.03+(KH-.03)*t*t*(3-2*t),'drive','tile','floor')
        for e in(1,-1): v=[(d+e*DW,sg*(RY-1),0),(d+e*DW,sg*(RY+22),0),(d+e*DW,sg*(RY+22),KH),(d+e*(DW),sg*(RY-1),KH*.02)]; s.box((d+e*(DW+1.6),sg*(RY+13.5),KH/2-.02),(4,17.6,KH+.2),'kerb','prop',.6,lm='near')
    for cx in(-420,0,420): flat(cx-24,cx+24,*f(PV,FY),KH,'flag','floor','tile',4)
    # the corner of Chestnut Road: two pavements with a low place in the kerb where people cross
    for xa,xb,e in((598,680,1),(880,X1,-1)):
        k0,k1=(680,655) if e>0 else (880,905); x0_,x1_=(xa,655) if e>0 else (905,xb); holed(flat,x0_,x1_,*f(RY+4,PV),KH,'slabs',lm='floor',col='tile',n=4); holed(flat,591 if e>0 else xa,680 if e>0 else xb if sg>0 else 903,*f(PV,Y1),KH,'slabs',lm='floor',col='tile',n=6)
        for y0,y1 in((RY+4,122),(178,PV)): flat(min(k0,k1),max(k0,k1),*f(y0,y1),KH,'slabs','floor','tile',3)
        X,Y=np.meshgrid(np.linspace(k0,k1,9),np.linspace(*f(122,178),5),indexing='ij'); u=np.abs(X-k0)/25.; s.sheet(X,Y,.03+(KH-.03)*u*u*(3-2*u),'slabs','tile','floor'); s.box(((xa+xb)/2,sg*(RY+2),KH/2),(abs(xb-xa),5,KH+.24),'kerb','prop',.8)
        for y0,y1 in((RY+4,122),(178,Y1)): s.box((k0+e*.5,sg*(y0+y1)/2,KH/2),(5,y1-y0,KH+.2),'kerb','prop',.8)
        for y in(122,178): s.box((k0-e*11,sg*y,KH/2-.02),(23,2.4,KH+.16),'kerb','prop',.5)
    # outside
    frame_(X0-FAR,X0,*f(RY+4,PV),KH,'slabs'); s.box((X0-FAR/2,sg*(RY+2),KH/2),(FAR,5,KH+.24),'kerb',None,0,lm='far'); frame_(X0-FAR,X0,*f(PV,2200),KH,'lawn'); frame_(X0,600,*f(400,2200),KH-.1,'lawn')
    for x0_,x1_ in((600,680),(880,X1)): frame_(x0_,x1_,*f(Y1,2200),KH,'slabs')
    for x in(680,880): s.box((x,sg*(Y1+900),KH/2),(5,1800,KH+.24),'kerb',None,0,lm='far')
    frame_(X1,3200,*f(RY+4,PV),KH,'slabs'); s.box((X1+1100,sg*(RY+2),KH/2),(2200,5,KH+.24),'kerb',None,0,lm='far'); frame_(X1,3200,*f(PV,2200),KH,'flag' if sg>0 else 'lawn'); flat(682,878,*f(RY,Y1),0,'asphalt','floor','tile',6)
frame_(X0-FAR,X0,-RY,RY,0,'asphalt'); frame_(X1,3000,-RY,RY,0,'asphalt'); frame_(682,878,Y1,2200,0,'asphalt'); frame_(682,878,-2200,-Y1,0,'asphalt')
def line_(x,y,a,b,lm='share',m='winf'): s.box((x,y,.03),(a,b,.12),m,None,0,lm=lm)
for x in range(X0+40,570,130): line_(x+20,0,64,5)
for x in(range(X0-60,X0-1500,-130)): line_(x,0,64,5,'far')
for y in range(-2015,2000,130): abs(y)>200 and line_(780,y,5,64,'far' if abs(y)>400 else 'share')
for i in range(8): line_(632,-92+i*26,46,13); line_(697+i*24,150,13,48); line_(697+i*24,-150,13,48)
# ---- houses
def clap(x0,x1,y,z0,z1,m,out,step=8.4,lm='near',ax='x',u=None):
    """boards one over the other. out: the way the wall looks; ax: the way it runs"""
    n=max(1,int(round((z1-z0)/step))); h=(z1-z0)/n; V_=[]; F=[]; k=max(1,int((x1-x0)/60))
    for i in range(n):
        for (z,d) in((z0+i*h,1.5),(z0+(i+1)*h,.25)):
            for j in range(k+1): w=x0+(x1-x0)*j/k; V_.append((w,y+out*d,z) if ax=='x' else (y+out*d,w,z))
    row=k+1
    for i in range(2*n-1):
        for j in range(k): a=i*row+j; F.append((a,a+1,a+1+row,a+row))
    o=mesh('cl',V_,F,None,False); nr=o.data.polygons[0].normal; 
    if (nr.y if ax=='x' else nr.x)*out<0: o.data.flip_normals()
    return s.add(o,m,None,lm)
def wall_(x0,x1,y,z0,z1,m,out,lm='near',ax='x'):
    if m.startswith('sid'): return clap(x0,x1,y,z0,z1,m,out,8.4,lm,ax)
    P=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)] if ax=='x' else [(y,x0,z0),(y,x1,z0),(y,x1,z1),(y,x0,z1)]; o=mesh('w',P,[(0,1,2,3)],None,False); nr=o.data.polygons[0].normal
    if (nr.y if ax=='x' else nr.x)*out<0: o.data.flip_normals()
    return s.add(o,m,None,lm)
def win(x,y,z,w,h,f,cur='curtA',lm='near',n=1):     # f: the way it looks
    s.box((x,y+f*1.7,z),(w,1.0,h),'glassd',None,0,lm=lm); q=y+f*2.8
    if cur: [s.box((x+sg*w*.38,y+f*2.3,z),(w*.24,.3,h),cur,None,0,lm=lm) for sg in(1,-1)]
    for sg in(1,-1): s.box((x+sg*(w/2+2.6),q,z),(6,5,h+8),'trim',None,.4,lm=lm)
    s.box((x,q,z+h/2+3),(w+12,5.4,6.4),'trim',None,.4,lm=lm); s.box((x,q+f*1.4,z-h/2-2.4),(w+18,8,4.6),'trim',None,.4,lm=lm); s.box((x,q-f*.4,z),(2.4,3.4,h),'trim',None,.2,lm=lm); s.box((x,q-f*.4,z+h*.06),(w,3.4,2.4),'trim',None,.2,lm=lm)
def house_(cx,sg,wall,roof,door,ridge='x',w=300,d=330,z1=246,rise=130,flip=False,open_=False,cur=('curtA','curtB'),chim=True,steps=True):
    f=-sg; Y=lambda v:sg*(FY+v); fl=-1 if flip else 1; B=lambda u,v,z,a,b,c,m,bev=.4,col=None,lm='near':s.box((cx+u*fl,Y(v),z),(a,b,c),m,col,bev,lm=lm); y=Y(0)
    # the base, the walls, a box for whoever bumps into them
    if open_:
        s.box((cx-(w/2+31)/2-.0,Y(d/2),130),(w/2-31,d,260),None,'prop',0,lm='phys'); s.box((cx+(w/2+31)/2,Y(d/2),130),(w/2-31,d,260),None,'prop',0,lm='phys')
        for a,b in((-w/2,-31),(31,w/2)): s.box((cx+(a+b)/2,Y(1),(KH+PORCH)/2),(b-a,6,PORCH-KH),'step',None,.6); wall_(cx+a,cx+b,y,PORCH,z1,wall,f)
        wall_(cx-31,cx+31,y,PORCH+116,z1,wall,f)
    else: s.box((cx,Y(d/2),130),(w,d,260),None,'prop',0,lm='phys'); B(0,1,(KH+PORCH)/2,w+3,6,PORCH-KH,'step',.6); wall_(cx-w/2,cx+w/2,y,PORCH,z1,wall,f)
    for e in(1,-1): wall_(min(Y(0),Y(d)),max(Y(0),Y(d)),cx+e*w/2,KH,z1,wall,e,'far','y'); s.box((cx+e*(w/2+.6),y+f*.4,(PORCH+z1)/2),(6,6,z1-PORCH),'trim',None,.5)
    ov=20
    if ridge=='x':
        P=[(cx-w/2-ov,Y(-ov),z1-ov*rise/(d/2)),(cx+w/2+ov,Y(-ov),z1-ov*rise/(d/2)),(cx+w/2+ov,Y(d/2),z1+rise),(cx-w/2-ov,Y(d/2),z1+rise)]; o=mesh('rf',P,[(0,1,2,3) if sg>0 else(3,2,1,0)],None,False); s.add(o,roof,None,'far'); s.box((cx,Y(-ov-1),z1-ov*rise/(d/2)-3),(w+2*ov+3,4,10),'trim',None,.6,lm='far'); s.box((cx,Y(-ov/2),z1-14),(w+2*ov,ov,2),'trim',None,0,lm='far')
        for e in(1,-1): V_=[(cx+e*(w/2),Y(0),z1),(cx+e*(w/2),Y(d),z1),(cx+e*(w/2),Y(d/2),z1+rise)]; s.add(mesh('gb',V_,[(0,1,2) if e*sg>0 else (2,1,0)],None,False),wall,None,'far'); s.box((cx+e*(w/2+ov),Y(d/4-ov/2),z1+rise/2-ov*rise/d-4),(3,math.hypot(d/2+ov,rise*(1+2*ov/d)),9),'trim',None,.4,(sg*math.atan2(rise,d/2),0,0),lm='far')
        dx=-w*.02*fl; zf=z1+50; s.box((cx+dx,Y(56),zf-10),(86,96,96),wall,None,0,lm='far'); s.add(mesh('dg',[(cx+dx-52,Y(0),zf+36),(cx+dx+52,Y(0),zf+36),(cx+dx,Y(0),zf+80),(cx+dx-52,Y(120),zf+36),(cx+dx+52,Y(120),zf+36),(cx+dx,Y(120),zf+80)],[(0,2,5,3),(1,4,5,2)] if sg>0 else [(3,5,2,0),(2,5,4,1)],None,False),roof,None,'far'); s.add(mesh('dg2',[(cx+dx-43,Y(7.6),zf+37),(cx+dx+43,Y(7.6),zf+37),(cx+dx,Y(7.6),zf+74)],[(0,1,2) if sg>0 else (2,1,0)],None,False),wall,None,'far'); win(cx+dx,Y(8),zf-2,44,50,f,cur[0],'far'); [s.box((cx+dx+e*26,Y(1),zf+58),(math.hypot(52,44)+2,4,7),'trim',None,.3,(0,e*math.atan2(44,52),0),lm='far') for e in(1,-1)]
    else:
        P=[(cx-w/2-ov,Y(-ov),z1-ov*rise/(w/2)),(cx-w/2-ov,Y(d),z1-ov*rise/(w/2)),(cx,Y(d),z1+rise),(cx,Y(-ov),z1+rise),(cx+w/2+ov,Y(-ov),z1-ov*rise/(w/2)),(cx+w/2+ov,Y(d),z1-ov*rise/(w/2))]; s.add(mesh('rf',P,[(0,3,2,1),(3,4,5,2)] if sg>0 else [(1,2,3,0),(2,5,4,3)],None,False),roof,None,'far'); s.add(mesh('gb',[(cx-w/2,Y(0),z1),(cx+w/2,Y(0),z1),(cx,Y(0),z1+rise)],[(0,1,2) if sg>0 else (2,1,0)],None,False),wall,None,'near')
        for e in(1,-1): L=math.hypot(w/2+ov,rise*(1+2*ov/w)); s.box((cx+e*(w/2+ov)/2,Y(-ov-1),z1+rise/2-ov*rise/w-4),(L,4,11),'trim',None,.4,(0,e*math.atan2(rise,w/2),0),lm='far')
        win(cx,y,z1+44,46,52,f,cur[1])
    if chim: B(w*.30,d*.45,z1+rise*.8,44,44,150,'bkA',1.,lm='far'); B(w*.30,d*.45,z1+rise*.8+78,54,54,9,'step',1.,lm='far')
    for i,(u,z) in enumerate(((-w*.32,PORCH+62),(w*.32,PORCH+62),(-w*.32,PORCH+164),(w*.32,PORCH+164))): win(cx+u*fl,y,z,58,60 if i<2 else 52,f,cur[i%2])
    # the door
    if not open_:
        B(0,-.8,PORCH+57,56,4,114,door,.8); [B(a*13,-3.3,PORCH+z,18,1.4,h,door,.6) for a in(-1,1) for z,h in((30,38),(84,46))]; s.cyl((cx+20*fl,Y(-5.4),PORCH+54),2.4,4,'brass','Y',None,16,.4)
    for e in(1,-1): B(e*32,-2.2,PORCH+59,7,7,122,'trim',.5)
    B(0,-2.4,PORCH+121,76,8,10,'trim',.5)
    # the porch: floor, steps, posts, a small roof
    B(0,-25,(KH+PORCH)/2-.5,140,50,PORCH-KH+1-.6,'step',.7,'prop')
    if steps: [B(0,-50-8.5-i*17,(KH+PORCH-(i+1)*6.67)/2,120+i*12,17.6,PORCH-(i+1)*6.67-KH,'step',.7,'prop') for i in range(2)]
    B(0,-26,PORCH+144,150,60,8,'trim',.8); o=mesh('pr',[(cx-82,Y(-62),PORCH+147),(cx+82,Y(-62),PORCH+147),(cx,Y(-62),PORCH+186),(cx-82,Y(0),PORCH+147),(cx+82,Y(0),PORCH+147),(cx,Y(0),PORCH+186)],[(0,1,2),(0,2,5,3),(1,4,5,2)] if sg>0 else [(2,1,0),(3,5,2,0),(2,5,4,1)],None,False); s.add(o,roof,None,'near')
    for e in(1,-1): B(e*64,-45,PORCH+70,8.6,8.6,140,'trim',.6,'prop')
    return Y
YN=house_(0,1,'sidA','rfB','drR','x',open_=True); house_(-420,1,'sidB','rfA','drB','y'); house_(420,1,'sidD','rfC','drY','y',flip=True)
house_(-420,-1,'sidF','rfD','drG','x',flip=True); house_(0,-1,'bkS','rfC','drK','y'); house_(420,-1,'sidE','rfB','drT','x')
# garages between the houses
for d,sg,m,wl in((-210,1,'trim','sidA'),(210,1,'drT','sidD'),(-210,-1,'trim','sidF'),(210,-1,'drB','bkS')):
    y=sg*413; s.box((d,sg*418,70),(120,8,140),None,'prop',0,lm='phys'); wall_(d-60,d+60,sg*416,KH,132,wl,-sg); s.box((d,y,KH+52),(92,3,104),m,None,.4); [s.box((d,y-sg*1.8,KH+13+i*26),(86,1.4,21),m,None,.5) for i in range(4)]; s.box((d,y,KH+109),(106,6,9),'trim',None,.6); [s.box((d+e*50,y,KH+54),(8,6,110),'trim',None,.6) for e in(1,-1)]; s.box((d,sg*412,136),(130,16,8),'trim',None,.8); s.add(mesh('gr',[(d-62,sg*404,138),(d+62,sg*404,138),(d+62,sg*520,210),(d-62,sg*520,210)],[(0,1,2,3) if sg>0 else (3,2,1,0)],None,False),'rfA',None,'far'); s.cyl((d,y-sg*3,KH+22),1.2,7,'iron','X',None,12,.2)
# ---- your hall, seen through the open door: tiles, a runner, coats, the shoes by the wall
hy0,hy1,HZ=400,520,PORCH+116; flat(-31,31,FY,hy1,PORCH,'hallfl','near','wood',5); s.box((0,hy1+1,PORCH+60),(64,3,120),'hall','prop',0); [s.box((e*32,(hy0+hy1)/2,PORCH+60),(2,hy1-hy0,122),'hall','prop',0) for e in(1,-1)]; s.box((0,(hy0+hy1)/2,HZ+1),(64,hy1-hy0,2),'white',None,0); [s.box((e*30.4,(hy0+hy1)/2+14,PORCH+5),(1.4,hy1-hy0-30,10),'white',None,.2) for e in(1,-1)]
s.box((0,FY+2,PORCH+.0),(62,7,.6),'brass',None,.25); X,Y=np.meshgrid(np.linspace(-15,15,8),np.linspace(420,512,16),indexing='ij'); s.sheet(X,Y,PORCH+.35+.12*np.sin(Y*.3),'matr','rug'); light('AREA',(0,470,HZ-4),26000,(1.,.74,.45),40,(0,470,0))
s.box((-29,FY+30,PORCH+57),(3.2,54,112),'drR','prop',.6); [s.box((-27.2,FY+30+a*13,PORCH+z),(1.4,18,h),'drR',None,.5) for a in(-1,1) for z,h in((30,38),(84,46))]; s.cyl((-26,FY+52,PORCH+54),2.2,4,'brass','X',None,16,.4)       # the door stands open against the wall
s.box((29.6,470,PORCH+84),(1.6,70,7),'oak',None,.3); [s.cyl((27.6,448+i*15,PORCH+84),.8,5,'brass','X',None,12,.2) for i in range(4)]
for i,(m,h) in enumerate((('drY',46),('sidF',58),('matr',40))): s.sheet(*(lambda U,V:(27.4-2.6*np.sin(U*math.pi)*(1-.3*V),448+i*15+(U-.5)*(9+7*V),PORCH+86-h*V+1.5*np.sin(U*9)))(*np.meshgrid(np.linspace(0,1,14),np.linspace(0,1,10),indexing='ij')),m if m!='drY' else 'mumY',None,'near',.3)
def boot(x,y,z,rz,m,k=1.): C,Sn=math.cos(rz),math.sin(rz); s.lathe((x,y,z),[(0,.2),(2.6*k,.2),(2.7*k,1.4*k),(2.5*k,4*k),(2.9*k,13*k),(2.6*k,13*k),(2.2*k,4*k)],m,'prop',18); ball(s,(x+2.9*k*C,y+2.9*k*Sn,z+1.9*k),2.4*k,m,(1.25,1.0,.8),'prop',18).rotation_euler=(0,0,rz)
boot(25,430,PORCH,math.pi,'mumY'); boot(25,437,PORCH,math.pi+.2,'mumY'); boot(24,446,PORCH,math.pi-.1,'drB',1.5); boot(24,455,PORCH,math.pi+.1,'drB',1.5)
# the doormat has slid down over the steps: that is how a car gets back up
n=46; YY=np.linspace(374,288,n); prof=np.array([max(PORCH-.3-19.7*max(0,min(1,(351-y)/57)),KH)+.16+.22*math.exp(-((y-353)/3)**2) for y in YY]); X,Y=np.meshgrid(np.linspace(8,50,10),YY,indexing='ij'); s.sheet(X,Y,np.broadcast_to(prof,X.shape)+.16*np.sin(X*.5)*np.sin(Y*.2),'coir',None,'near',.5); [s.sheet(*(lambda A,B_:(A,B_,np.interp(-B_,-YY,prof)+.12+.16*np.sin(A*.5)*np.sin(B_*.2)))(*np.meshgrid(np.linspace(a,b,4),YY,indexing='ij')),'matr',None) for a,b in((11,14),(44,47))]
rz=PORCH-.3; s.add(mesh('ramp',[(8,351,rz),(50,351,rz),(50,294,KH),(8,294,KH),(8,351,KH-4),(50,351,KH-4),(50,294,KH-4),(8,294,KH-4)],[(0,3,2,1),(4,5,6,7),(0,4,7,3),(1,2,6,5),(3,7,6,2),(0,1,5,4)],None,False),None,'rug','phys')      # what carries a car under the mat: something solid
sign(s,'no12',(59.4,YN(-49.6),PORCH+84),7.4,9.4,-math.pi/2,'art3',.5,'steelw'); 
def pumpkin(x,y,z,R,seed=1,cut=False):     # cut: hollow and open at the top, its lid and its face are drawn in the page (street/shut.js has the same curve)
    n=60; a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.array([[[x+R*rr*(1-.10*abs(math.sin(5*t+seed)))*math.cos(t),y+R*rr*(1-.10*abs(math.sin(5*t+seed)))*math.sin(t),z+R*zz] for t in a] for rr,zz in((.05,.10),(.5,.0),(.86,.18),(1.,.55),(.9,.95),(.55,1.2))+(((.49,1.17),(.50,1.02),(.78,.88),(.86,.55),(.72,.24),(.40,.12),(.02,.12)) if cut else ((.2,1.12),(.02,1.08)))]); v,f=grid(P[::-1],True); s.add(mesh('pk',v,f,None,True),'pumpk','prop'); cut or s.tube([(x,y,z+R*1.05),(x+R*.1,y,z+R*1.4),(x+R*.3,y+R*.1,z+R*1.6)],R*.12,'stem')
pumpkin(-50,YN(-20),PORCH,11,1,True); pumpkin(-38,YN(-34),PORCH,7,2); pumpkin(476,YN(-20),PORCH,12,3); pumpkin(362,YN(-14),PORCH,8,4); pumpkin(-466,-FY+22,PORCH,10,5)
# ---- hedges, fences, letter boxes, lamps
def spl(P,step=1.6):
    P=np.array(P,float); G=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(len(P)-1):
        n_=max(2,int(np.linalg.norm(P[i+1]-P[i])/step))
        for t in np.linspace(0,1,n_,endpoint=False): a,b,c,d=G[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def hedge(x0,x1,y0,y1,h=58,seed=1,z=KH,col='prop'):
    s.box(((x0+x1)/2,(y0+y1)/2,z+h/2),(abs(x1-x0)-5,abs(y1-y0)-5,h-3),'hedg',col,3,seg=2,lm='far'); q=np.random.RandomState(seed); a,b=abs(x1-x0),abs(y1-y0); n=int((a*h*2+b*h*2+a*b)/30); P=[]
    for _ in range(n):
        u,v,c=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(2,h); k=q.choice(5,p=np.array([b*h,b*h,a*h,a*h,a*b])/(2*b*h+2*a*h+a*b)); u=(x0,x1,u,u,u)[k]; v=(v,v,y0,y1,v)[k]; c=h if k==4 else c; P.append((u,v,z+c))
    leaves(s,P[::2],'hedg2',(3.2,5.4),seed*5,'far'); leaves(s,P[1::2],'hedg',(3.2,5.4),seed*5+1,'far')
def pickets(a,b,c,ax='x',h=50,step=11.,m='picket',gap=()):
    n=int(abs(b-a)/step)
    for i in range(n+1):
        u=a+(b-a)*i/n; 
        if any(g0<u<g1 for g0,g1 in gap): continue
        p=(u,c) if ax=='x' else (c,u); o=mesh('pi',[(p[0]+dx*(3.4 if ax=='x' else 1),p[1]+dy*(1 if ax=='x' else 3.4),KH+z) for z in(0,h-5) for dx,dy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(p[0]+(0 if ax=='x' else e),p[1]+(e if ax=='x' else 0),KH+h) for e in(-1,1)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(6,7,9),(5,6,9,8),(7,4,8,9)] if ax=='x' else [(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(5,6,9),(7,4,8),(4,5,9,8),(6,7,8,9)],None,False); b_=bmesh.new(); b_.from_mesh(o.data); bmesh.ops.recalc_face_normals(b_,faces=b_.faces); b_.to_mesh(o.data); b_.free(); s.add(o,m,'prop')
    for z in(15,h-13): s.box(((a+b)/2,c+1.9,KH+z) if ax=='x' else (c+1.9,(a+b)/2,KH+z),(abs(b-a),1.8,4.6) if ax=='x' else (1.8,abs(b-a),4.6),m,'prop',.3)
hedge(-277,-257,204,300,46,2); hedge(-277,-257,316,396,46,3); hedge(143,163,300,396,54,4); hedge(258,276,196,392,44,5)
pickets(-396+4,-262,194,'x',44,11,gap=()); pickets(X0+4,-446,194,'x',44)          # round the garden of the gnomes
hedge(-163,-145,-396,-250,52,6); hedge(256,274,-300,-206,40,7); pickets(-160,-30,-194,'x',46); pickets(30,160,-194,'x',46); pickets(-278,-278.01+(-0),-300,'x') if False else None
def letterbox(x,y,m,rz=0,no=None,flag=True):
    s.box((x,y,KH+27),(4.4,4.4,54),'picket','prop',.4); C,Sn=math.cos(rz),math.sin(rz); n=14; pr=[(9*math.cos(a),7+9*math.sin(a)) for a in np.linspace(0,math.pi,n)]; pr=[(9,0)]+pr+[(-9,0)]; k=len(pr); V_=[(x+u*C-e*15*Sn*-1*0-e*15*Sn,y+u*Sn+e*15*C,KH+54+z) for e in(-1,1) for u,z in pr]; o=mesh('lb',V_,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],None,False); b_=bmesh.new(); b_.from_mesh(o.data); bmesh.ops.recalc_face_normals(b_,faces=b_.faces); b_.to_mesh(o.data); b_.free(); s.add(o,m,'prop')
    if flag: s.box((x+9.6*C,y+9.6*Sn+4,KH+68),(.8,1.6,12),'hydr',None,.1,(0,0,rz)); s.box((x+9.6*C,y+9.6*Sn+7,KH+72),(.8,6,4),'hydr',None,.1,(0,0,rz))
    if no: sign(s,no,(x+9.3*C,y+9.3*Sn-4,KH+60),7,8,rz,'art3',.3,'steelw')
letterbox(38,199,'drB',0,None); letterbox(-458,200,'drG'); letterbox(382,199,'drR'); letterbox(-38,-199,'drK',math.pi); letterbox(458,-199,'drY',math.pi); letterbox(-382,-199,'drT',math.pi)
def lamppost(x,y): s.lathe((x,y,KH),[(0,0),(9,0),(9,4),(6,8),(5,30),(3.4,34),(2.8,190),(4,194),(0,196)],'iron','prop',18); s.box((x,y,KH+208),(17,17,26),'trim',None,0); [s.box((x+a*8.6,y+b*8.6,KH+208),(1.6,1.6,28),'iron',None,0) for a in(1,-1) for b in(1,-1)]; s.lathe((x,y,KH+221),[(15,0),(13,3),(4,14),(2,20),(0,22)],'iron',None,4 if False else 8)
for x,y in((-500,128),(-70,128),(330,128),(-300,-128),(110,-128),(540,-128)): lamppost(x,y)
lost(s,(330-4.6,128,KH+44),math.pi,16); lost(s,(-70+4.4,128,KH+44),0,16); s.cyl((604,196,KH+70),2.4,140,'iron','Z','prop',16,.3); sign(s,'street',(604,196,KH+128),62,14.6,-math.pi/2,'art3',1.,'steelw',both=True); 
# a hydrant, bins, the grating in the gutter with the black mouth behind it
def hydrant(x,y): s.lathe((x,y,KH),[(0,0),(12,0),(12,5),(9.4,7),(8.4,9),(8.0,36),(9.6,37),(9.6,41),(8.4,46),(4.8,51),(0,52.5)],'hydr','prop',30); [s.cyl((x+e*9.6,y,KH+27),3.6,5,'steel','X',None,6,.4) for e in(1,-1)]; s.cyl((x,y-9.6,KH+26),4.8,5,'steel','Y',None,6,.5); s.cyl((x,y,KH+53),2.4,3.4,'steel','Z',None,6,.3)
hydrant(296,136)
def bin_(x,y,rz,m,k=1.35): C,Sn=math.cos(rz),math.sin(rz); s.lathe((x,y,KH+2),[(0,0),(9*k,0),(11.2*k,38*k),(0,38*k)],m,'prop',4); s.o[-1]['o'].rotation_euler=(0,0,rz+math.pi/4); s.box((x,y,KH+2+39.4*k),(18.5*k,19*k,2.6*k),m,'prop',.8,(0,.05,rz)); s.cyl((x-C*9*k,y-Sn*9*k,KH+3.4*k),3.4*k,19*k,'black','Y','prop',18,.3,rot=(0,0,rz))
bin_(-240,392,-1.5,'leafg'); bin_(-272,-388,1.6,'busblue'); bin_(150,-386,1.6,'leafg'); bin_(178,-388,1.5,'busblue'); bin_(560,206,-1.4,'busblue'); bin_(588,210,-1.7,'leafg')
s.box((130,-107.2,2.5),(46,1.4,4.6),'black',None,.2); s.box((130,-96,.12),(40,17,.4),'grate','tile',.1); [s.box((113+q_*3.4,-96,.36),(1.5,14.5,.2),'black',None,0) for q_ in range(11)]; s.cyl((-90,14,.1),20,.3,'grate','Z',None,40,.1); [s.box((-90+a*7,14+b*7,.3),(4,4,.2),'black',None,0) for a in(-1,0,1) for b in(-1,0,1)]
# ---- parked
bigcar(s,'nickel',-400,79,0,math.pi,58,'#c3cad0',.42); bigcar(s,'sundae',44,-79,0,0,58,'#f3cfd6',.42); bigcar(s,'biscuit',420,-79,0,0,58,'#7fb8ae',.42); bigcar(s,'dozer',-430,-79,0,0,58,'#e0ab34',.4); bigcar(s,'midnight',446,79,0,math.pi,58,'#33478a',.42)
# the ice cream on the van
cx_,cz=22,150; s.lathe((cx_,-79,cz),[(0,-34),(15,2),(16,4),(0,6)],'coir',None,24,'far'); [s.lathe((cx_,-79,cz+4+i*9),[(0,-3),(R,0),(R*1.04,4),(R*.9,9),(0,11)],'mumW',None,26,'far') for i,R in enumerate((17,13.5,9.5,5))]
# ---- trees
def tree_(x,y,H,R,cr,n,ms,seed,k=(6,10.5),col='prop',zb=None):
    zb=ground(x,y)-.5 if zb is None else zb; q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,20 if col else 9,endpoint=False); P=[]; zc=zb+H+cr*.36
    for z in (np.r_[np.linspace(0,8,5),np.linspace(14,H,9)] if col else np.linspace(0,H,4)): w=R*(1-.55*z/H)+R*.8*math.exp(-z/4.); P.append([(x+w*(1+.10*math.sin(5*t+z*.05))*math.cos(t)+math.sin(z*.03+seed)*1.5,y+w*(1+.10*math.sin(5*t+z*.05))*math.sin(t),z+zb) for t in a])
    v,f=grid(np.array(P),True); s.add(mesh('trunk',v,[g[::-1] for g in f],None,True),'barkt',col,'near' if col else 'far')
    for b in range(9 if col else 5): t=b*2.4+seed; z0=zb+H*q.uniform(.62,.98); L=cr*q.uniform(.7,1.1); up=L*q.uniform(.25,.7); u=np.linspace(0,1,6 if col else 3); s.tube([(x+(L*w)*math.cos(t+.3*w),y+(L*w)*math.sin(t+.3*w),z0+up*w**.8) for w in u],R*.38*(1-u*.86),'barkt',False,None,6,'far')
    for j,m in enumerate(ms):
        c=[]
        for _ in range(n//len(ms)): d=q.normal(0,1,3); d/=np.linalg.norm(d); w=q.uniform(.35,1)**.45; c.append((x+d[0]*w*cr*1.25,y+d[1]*w*cr*1.25,zc+d[2]*w*cr*.8+3*math.sin(d[0]*7)))
        leaves(s,c,m,k,seed*7+j,'far')
RED,YEL,GRN=('aut0','aut1','aut2'),('ly0','ly1','aut1'),('lg0','lg1','ly1')
tree_(-112,262,150,8.5,88,2300,RED,3); tree_(-540,268,150,8.5,90,2200,YEL,5); tree_(330,252,140,8,84,2100,RED,8); tree_(548,300,130,8,80,1900,GRN,11)
tree_(-480,-300,190,15,150,4600,('ly1','aut1','lg0'),14,(7,12)); tree_(-316,-250,130,7,78,1700,RED,12); tree_(96,-268,140,8,86,2200,GRN,6); tree_(330,-262,120,7,74,1700,YEL,21); tree_(566,-300,150,9,90,2100,RED,23)
qf=np.random.RandomState(8)
for x,y in((-760,300),(-980,270),(-1200,300),(-740,-300),(-1010,-290),(-1300,-300),(-330,640),(130,690),(520,660),(-560,-660),(-180,-700),(260,-660),(640,-640),(-60,700),(1010,-260),(1240,-250),(1470,-262),(1700,-250),(1100,-520),(1360,-560),(1640,-600),(1130,330),(1780,330)): tree_(x,y,150*qf.uniform(.85,1.2),9,95*qf.uniform(.9,1.15),620,(RED,YEL,GRN)[qf.randint(3)],qf.randint(99),(13,22),None,KH)
# ---- what stands behind: more of the street, the shops across Chestnut Road
def far_house(cx,sg,w,m,rf,z1=240,d=300,rise=130):
    y=sg*FY; Y=lambda v:sg*(FY+v); s.box((cx,Y(d/2),z1/2),(w,d,z1),m,None,0,lm='far'); o=mesh('fr',[(cx-w/2-16,Y(-16),z1-14),(cx+w/2+16,Y(-16),z1-14),(cx+w/2+16,Y(d/2),z1+rise),(cx-w/2-16,Y(d/2),z1+rise),(cx-w/2,Y(d),z1),(cx+w/2,Y(d),z1)],[(0,1,2,3),(0,3,4),(1,5,2)] if sg>0 else [(3,2,1,0),(4,3,0),(2,5,1)],None,False); s.add(o,rf,None,'far')
    for u in(-.31,.31):
        for z in(92,186): s.box((cx+u*w,y-sg*1,z),(60,3,58),'glassd',None,0,lm='far'); [s.box((cx+u*w+a,y-sg*2.4,z+b),(c,4,e),'trim',None,0,lm='far') for a,b,c,e in((-31,0,6,66),(31,0,6,66),(0,31,68,6),(0,-31,72,6),(0,0,3,58))]
    s.box((cx,y-sg*1.5,78),(56,4,112),'drG',None,0,lm='far'); s.box((cx,y-sg*30,150),(140,60,8),'trim',None,0,lm='far'); [s.box((cx+e*60,y-sg*54,76),(8,8,146),'trim',None,0,lm='far') for e in(1,-1)]
for cx,sg,m,rf in((-860,1,'sidF','rfC'),(-1290,1,'sidE','rfA'),(-1720,1,'sidD','rfB'),(-860,-1,'bkA','rfA'),(-1290,-1,'sidB','rfC'),(-1720,-1,'sidA','rfB')): far_house(cx,sg,300,m,rf)
def shop(x0,x1,y,sg,m,awn,h,name=None):
    c=(x0+x1)/2; w=x1-x0; s.box((c,y+sg*150,h/2),(w,300,h),m,None,0,lm='far'); s.box((c,y-sg*3,h+4),(w+10,14,16),'trim',None,0,lm='far'); s.box((c,y-sg*1,64),(w-40,4,96),'glassd',None,0,lm='far'); n=max(6,int(w/34)); a=w/n
    for i in range(n): P=[(x0+i*a,y-sg*2,154),(x0+(i+1)*a,y-sg*2,154),(x0+(i+1)*a,y-sg*66,122),(x0+i*a,y-sg*66,122),(x0+i*a,y-sg*66,110),(x0+(i+1)*a,y-sg*66,110)]; s.add(mesh('aw',P,[(3,2,1,0),(4,5,2,3)] if sg>0 else [(0,1,2,3),(3,2,5,4)],None,False),(awn,'trim')[i%2],None,'far')
    for u in np.linspace(-w/2+50,w/2-50,max(2,int(w/110))): s.box((c+u,y-sg*1,h-50),(48,4,58),'glassd',None,0,lm='far'); s.box((c+u,y-sg*2,h-50),(3,5,58),'trim',None,0,lm='far'); s.box((c+u,y-sg*2,h-82),(60,8,6),'trim',None,0,lm='far')
    if name: sign(s,name,(c,y-sg*6,186),w*.7,w*.7*s.ART[name][3]/s.ART[name][2]*.875,-sg*math.pi/2,'art3',1.,'steelw').__class__; s.o[-1]['lm']='far'
shop(970,1290,700,1,'bkA','drB',300,'market'); shop(1300,1620,700,1,'sidB','hydr',330,'adbus2'); shop(1630,1960,700,1,'sidE','leafg',290,'adbus')
s.lathe((1420,440,KH),[(0,0),(92,0),(92,20),(84,24),(80,12),(0,12)],'step',None,40,'far'); s.lathe((1420,440,KH),[(20,10),(16,30),(12,90),(46,104),(50,112),(44,112),(10,100),(8,150),(0,152)],'step',None,28,'far')
# the road works at the west end, and in the east, where they lay the paving for the shops until noon: nobody gets through there
for XW,y0,y1,z in((X0,-RY,RY,0),(X0,RY+4,FY,KH),(X0,-FY,-RY-4,KH),(X1-8,-RY,RY,0),(X1-8,RY+4,406,KH),(X1-8,-PV,-RY-4,KH)):
    n=int(round((y1-y0)/16)); h=(y1-y0)/n; [s.box((XW+3,y0+(q_+.5)*h,z+e),(1.8,h+.02,9),'hydr' if (q_+k)%2 else 'winf','prop',.2) for k,e in enumerate((14,34)) for q_ in range(n)]; [s.box((XW+5,y,z+20),(3,3.4,42),'iron','prop',.4) for y in np.linspace(y0+6,y1-6,max(3,int((y1-y0)/50)))]
def barrier(x0,x1,y,z):
    n=int(round((x1-x0)/16)); h=(x1-x0)/n; [s.box((x0+(q_+.5)*h,y,z+e),(h+.02,1.8,9),'hydr' if (q_+k)%2 else 'winf','prop',.2) for k,e in enumerate((14,34)) for q_ in range(n)]; [s.box((x,y+1.9,z+20),(3.4,3,42),'iron','prop',.4) for x in np.linspace(x0+6,x1-6,max(2,int((x1-x0)/40)))]
for sg in(1,-1): barrier(594,676,sg*410,KH); barrier(884,992 if sg>0 else 900,sg*410,KH)
def planks_(x0,x1,y): n=int(round((x1-x0)/8.5)); h=(x1-x0)/n; [s.box((x0+(i+.5)*h,y+(i%2)*.5,KH+41+((i*37)%5)*.5),(h-.35,1.8,82),'fenceb',None,.3) for i in range(n)]; s.box(((x0+x1)/2,y+(-3 if y>0 else 3),KH+66),(x1-x0,3,6),'fenceb',None,.3); s.box(((x0+x1)/2,y+(-3 if y>0 else 3),KH+18),(x1-x0,3,6),'fenceb',None,.3); s.box(((x0+x1)/2,y,KH+41),(x1-x0,4,82),None,'prop',0,lm='phys')
for sg in(1,-1): planks_(X0,-570,sg*403)
planks_(570,592,-403)
def cone(x,y,z): s.box((x,y,z+.8),(15,15,1.6),'cone','prop',.4); s.lathe((x,y,z+1.6),[(6,0),(4.1,10),(0,10)],'cone','prop',26); s.lathe((x,y,z+11.6),[(4.1,0),(2.8,7),(0,7)],'winf','prop',26); s.lathe((x,y,z+18.6),[(2.8,0),(1.3,8),(0,8.4)],'cone','prop',26)
M('terra','plaster','#c8703f',.85,0,14,'#a85a34')
for x,y in((-600,-60),(-596,-18),(-600,34),(-594,84),(978,-72),(974,-8),(980,58)): cone(x,y,0)
cone(972,208,KH); cone(980,-140,KH)
# paving still in stacks, and sand for it
for x,y,rz,k in((974,356,.1,5),(972,386,-.06,3),(1040,300,.3,6),(1046,250,0,4)): [s.box((x+math.sin(i*2.3)*.8,y+math.cos(i*3.1)*.8,KH+1.7+i*3.5),(22,22,3.3),'slabs','prop' if x<X1 else None,.4,(0,0,rz+.05*math.sin(i*1.9))) for i in range(k)]
s.lathe((1064,190,KH),[(44,0),(30,14),(14,26),(0,30)],'flag',None,22,'far')
# the way under the road for toads, and your friend's tracks into it
holed(frame_,903,X1,-Y1,-PV,KH,'lawn'); toad(s,KH,RY); toadsign(s,984,301.4,math.pi/2,KH); toadsign(s,926,236,math.radians(-106),KH,40)
# the wall of the park, seen from the corner: the park itself is a place of its own (park.py)
for a,b in((903,1112),(1188,2200)):
    s.box(((a+b)/2,-198,KH+22),(b-a,10,48),'bkS','prop' if a<X1 else None,.5,lm='near' if a<X1 else 'far'); s.box(((a+b)/2,-198,KH+48),(b-a+2,15,4),'step',None,.6,lm='near' if a<X1 else 'far'); hedge(a,min(b,1560),-206,-190,54,int(a)%89,KH+50,None)
hedge(903,920,-420,-206,58,91)
for x in(1112,1188): s.box((x,-198,KH+52),(16,22,104),'bkS',None,.8,lm='far'); s.box((x,-198,KH+107),(20,26,6),'step',None,1.,lm='far')
# a garden gate one looks at for a long time (it is drawn in the page), and what little there is behind it
for x in(571.5,593): s.box((x,403,KH+27),(3.4,3.4,56),'timber','prop',.4); s.box((x,403,KH+56),(5,5,2),'timber',None,.6)
s.box((582,421,KH-1),(40,40,2),None,'mown',0,lm='phys'); hedge(562,606,438,450,46,93); s.meta['garden']=[582.2,403,KH,18]
# somebody has left the hose running, and a flower pot lies on its side in the middle of it
HSX,HSY=499,-219; hz=ground(HSX,HSY); s.tube([(HSX+a,HSY+b,ground(HSX+a,HSY+b)+1.1) for a,b in spl([(0,0),(9,2),(24,-6),(26,-30),(8,-52),(12,-80),(36,-96),(30,-128),(22,-179)],4.)],.95,'leafg',False,None,7); s.cyl((HSX-1.2,HSY-.4,hz+3.),1.5,5,'brass','X','prop',12,.3,rot=(0,1.03,.31)); ball(s,(HSX-2.6,HSY-.9,hz+.7),1.9,'step',(1.2,.95,.8),'prop',12); s.meta['hose']=[round(HSX-2.45,2),round(HSY-.8,2),round(float(hz)+5.15,2)]
o=s.lathe((478,-247,ground(478,-247)+9.4),[(0,0),(7.2,0),(7.5,.3),(10.3,14.8),(10.4,15),(11.7,15),(11.9,15.2),(11.9,18.8),(11.7,19),(10.1,19),(9.9,18.8),(9.4,14.9),(6.6,1.5),(6.3,1.2),(0,1.2)],'terra','prop',30); PA=math.radians(82); o.rotation_euler=(0,math.pi/2,PA); s.meta['pot']=[round(478+9*math.cos(PA),1),round(-247+9*math.sin(PA),1),round(float(ground(478,-247)),2),82]
s.lathe((X0-150,-10,0),[(110,0),(80,34),(44,64),(16,78),(0,80)],'mud',None,26,'far'); ex,ey=X0-290,60; s.box((ex,ey,18),(120,80,30),'iron',None,6,lm='far'); s.box((ex,ey,66),(110,74,56),'drY',None,5,lm='far'); s.box((ex-10,ey+14,116),(56,40,48),'drY',None,4,lm='far'); s.tube([(ex+44,ey-12,70),(ex+120,ey-12,180),(ex+196,ey-12,116)],9,'drY',lm='far'); s.tube([(ex+196,ey-12,116),(ex+186,ey-12,44)],6,'drY',lm='far'); s.box((ex+176,ey-12,34),(42,40,32),'iron',None,4,lm='far')
# the corner: traffic lights
for x,y,rz in((588,122,0),(588,-122,0)): s.cyl((x,y,KH+80),3.2,160,'iron','Z','prop',16,.4); s.box((x-4,y,KH+146),(12,15,40),'iron',None,1.); [s.cyl((x-10.4,y,KH+158-i*12),4.4,1.4,('hydr','drY','leafg')[i],'X',None,20,.2) for i in range(3)]
# ---- the garden of the gnomes: mushrooms, a wishing well, a pond the size of a tray, a windmill
WX,WY=-520,330; gz=ground(WX,WY)-1; [s.box((WX+22*math.cos(a),WY+22*math.sin(a),gz+6+j*9),(13.4,8,8.6),'step','prop',1.4,(0,0,a+math.pi/2)) for j in range(3) for a in np.arange(0,6.28,6.283/10)+j*.31]; s.cyl((WX,WY,gz+10),19,1,'puddle','Z',None,30,0); [s.box((WX+e*22,WY,gz+48),(4.4,4.4,48),'timber','prop',.5) for e in(1,-1)]; s.cyl((WX,WY,gz+58),2,46,'timber','X',None,14,.2); s.tube([(WX+3,WY,gz+58),(WX+3,WY,gz+34)],.5,'coir'); s.lathe((WX+3,WY,gz+24),[(0,0),(4,0),(5,9),(4.4,9),(3.6,1)],'timber',None,18)
for e in(1,-1): s.box((WX,WY+e*13,gz+80),(62,34,2.4),'rfB',None,.4,(e*-.72,0,0))
PX,PY,PR=-330,318,24.; pz=ground(PX,PY); s.cyl((PX,PY,pz+.6),PR,1.2,'puddle','Z','wet',40,0); qq=np.random.RandomState(5); [ball(s,(PX+(PR+1.5)*math.cos(a),PY+(PR+1.5)*math.sin(a),pz+.8),qq.uniform(2.6,4.6),'step',(1.2,.95,.8),'prop',12) for a in np.arange(0,6.28,.27)]
def shroom(x,y,k,m='hydr'): z=ground(x,y)-.4; s.lathe((x,y,z),[(0,0),(1.5*k,0),(1.2*k,3*k),(1.05*k,6*k)],'mumW','prop',18); s.lathe((x,y,z+5.2*k),[(4.4*k,0),(4.3*k,.9*k),(3.2*k,2.7*k),(1.4*k,3.7*k),(0,3.9*k)],m,'prop',26); [ball(s,(x+math.cos(a)*b*k,y+math.sin(a)*b*k,z+(5.2+c)*k),.55*k,'mumW',(1,1,.5),None,10) for a,b,c in((0,2.6,3.1),(1.9,3.2,2.4),(3.6,2.2,3.35),(5,3.4,2.1))]
for i in range(7): a=i*.9; shroom(-470+17*math.cos(a),240+17*math.sin(a),1.+.25*(i%3))
MX,MY=-300,230; mz=ground(MX,MY); s.lathe((MX,MY,mz),[(0,0),(12,0),(8,44),(9.5,46),(0,60)],'mumW','prop',8); [s.box((MX,MY-10.5,mz+44),(3.2,.8,52),'drB',None,.2,(0,a,0)) for a in(.5,.5+math.pi/2)]; s.box((MX,MY-10.4,mz+8),(7,2,14),'drB',None,.4)
# ---- your lawn: a hole in the shape of a car, dug by somebody with paws, with wet earth all round
HX,HY=78,268; hz=ground(HX,HY); X,Y=np.meshgrid(np.linspace(-9,9,30),np.linspace(-8,8,28),indexing='ij'); R_=np.hypot(X/1.15,Y); Z=np.where(R_<3.0,.45-1.2*(1-(R_/3.0)**2),2.3*np.exp(-((R_-4.5)/1.8)**2))*(1+.18*np.sin(X*2.2)*np.sin(Y*2.7)); Z=np.where(R_>8,-.3,Z); s.sheet(HX+X,HY+Y,ground(HX,HY)+Z+.1,'mud','rug')
# things children leave outside: a wagon, a ball, a skipping rope, chalk
def wagon(x,y,rz,z): C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,z+c); R=(0,0,rz); s.box(P(0,0,13),(52,28,2),'hydr','prop',.6,R); [s.box(P(0,e*13.6,18),(52,1.6,11),'hydr','prop',.5,R) for e in(1,-1)]; [s.box(P(e*25.4,0,18),(1.6,28,11),'hydr','prop',.5,R) for e in(1,-1)]; [(s.cyl(P(a*17,b*15,6.5),6.5,3,'black','Y','prop',26,.4,rot=R),s.cyl(P(a*17,b*16.8,6.5),3.6,.8,'mumW','Y',None,20,.2,rot=R)) for a in(1,-1) for b in(1,-1)]; s.tube([P(27,0,11),P(44,2,8),P(60,4,1.6)],1.1,'iron',False,'prop'); s.tube([P(60,-3,1.6),P(60,11,1.6)],1.3,'iron',False,'prop')
wagon(122,336,2.4,ground(122,336)); [pumpkin(122+a,336+b,ground(122,336)+14,c,i) for i,(a,b,c) in enumerate(((-8,4,8),(9,-7,7)))]
rope=[(-60+22*math.sin(t*1.1)+t*7,214+9*math.cos(t*1.7),0) for t in np.linspace(0,8,60)]; s.tube([(x,y,ground(x,y)+1.4) for x,y,_ in rope],.8,'drT',False,None); [s.cyl((x,y,ground(x,y)+2),1.5,9,'hydr','X','prop',14,.4,rot=(0,0,.4)) for x,y,_ in(rope[0],rope[-1])]
hopy=150; q_=.0; s.decal((40,150,KH+.05),(30,92),A3['hop'],math.pi/2,'near','art3') if False else None
def chalkline(P,m='chalk',w=1.1,z=.05): strip(s,[(x,y) for x,y in P],w,m,(KH if abs(P[0][1])>RY else 0)+z,'share')
def box_(x,y,a,b,m='chalk'): chalkline([(x-a,y-b),(x+a,y-b),(x+a,y+b),(x-a,y+b),(x-a,y-b)],m)
for i in range(8): (box_(430+i*17,150,8,8,('chalk','chalkp','chalkb')[i%3]) if i not in(2,5) else [box_(430+i*17,150+e*8.6,8,8,('chalk','chalkb')[i//4]) for e in(1,-1)])
chalkline([(-20+15*math.cos(t),-150+15*math.sin(t)) for t in np.linspace(0,6.283,30)],'mumY',1.4); [chalkline([(-20+19*math.cos(t),-150+19*math.sin(t)),(-20+28*math.cos(t),-150+28*math.sin(t))],'mumY',1.4) for t in np.arange(0,6.28,.63)]; chalkline([(-27,-153),(-24,-157),(-20,-158.5),(-16,-157),(-13,-153)],'mumY',1.2); [chalkline([(-20+e*5,-146),(-20+e*5,-143)],'mumY',1.6) for e in(1,-1)]
def flowerc(x,y,m,R=1.,h=0,seed=0):
    qz=np.random.RandomState(seed); P=[(x+R*7*a*math.cos(b),y+R*7*a*math.sin(b),ground(x,y)+h+R*(6.4-3.6*a*a)+qz.uniform(-.4,.4)) for a,b in zip(qz.uniform(0,1,46)**.6,qz.uniform(0,6.283,46))]; leaves(s,P,m,(.9*R,1.6*R),seed,'near',.5); leaves(s,[(p[0]*1.0,p[1],p[2]-R*1.6) for p in P[::2]],'lg1',(1.*R,1.9*R),seed+1,'near',1.); s.lathe((x,y,ground(x,y)+h),[(5.4*R,0),(6.6*R,2.6*R),(3*R,5.2*R),(0,5.6*R)],'hedg','rug',14)
def bed(x0,x1,y,sg,seed):
    zz=ground((x0+x1)/2,y); s.box(((x0+x1)/2,y-sg*13,zz+1.6),(x1-x0,2.4,5),'timber','prop',.4); [s.box((e,y,zz+1.6),(2.4,26,5),'timber','prop',.4) for e in(x0,x1)]; flat(x0,x1,*sorted((y-13,y+13)),zz+2.4,'mud','near','rug',4); n=int((x1-x0)/14)
    for i in range(n): flowerc(x0+9+i*(x1-x0-18)/max(1,n-1),y+((i%2)*2-1)*4,('mumY','mumR','mumW')[(i+seed)%3],1.,2.,seed*50+i)
bed(-150,-74,384,1,1); bed(74,140,384,1,2); bed(-578,-494,384,1,3); bed(-346,-284,384,1,4); bed(494,566,384,1,5); bed(284,346,384,1,6); bed(-140,-74,-384,-1,7); bed(494,566,-384,-1,8)
# ---- across the road: the clock mender's house, the ramp and the deck of the white house, the squirrel's oak
s.lathe((0,-FY+4,PORCH+186+22),[(0,0)],'trim') if False else None
def clock(x,y,z,R,h=10,mi=9): s.cyl((x,y+1.2,z),R*1.12,3,'brass','Y',None,44,.6); s.cyl((x,y+2.8,z),R,1,'mumW','Y',None,44,.1); [s.box((x+R*.82*math.sin(a),y+3.5,z+R*.82*math.cos(a)),(R*.06,.4,R*.16),'iron',None,0,(0,a,0)) for a in np.arange(0,6.28,math.pi/6)]; a=(h+mi/60)*math.pi/6; b=mi*math.pi/30; s.box((x+R*.22*math.sin(a),y+3.8,z+R*.22*math.cos(a)),(R*.10,.5,R*.5),'iron',None,0,(0,a,0)); s.box((x+R*.32*math.sin(b),y+4.1,z+R*.32*math.cos(b)),(R*.07,.5,R*.72),'iron',None,0,(0,b,0))
clock(0,-FY,PORCH+212,19); [clock(-96+u,-FY+1.4,PORCH+62+v,R,h_,m_) for u,v,R,h_,m_ in((-16,14,8,3,40),(12,16,6,7,5),(-12,-12,7,1,20),(14,-10,9,9,55))]
SX,SY=60,-300; sz=ground(SX,SY); s.lathe((SX,SY,sz-1),[(0,0),(11,0),(11,3),(6,6),(5,26),(9,30),(13,31),(13,33),(0,33)],'step','prop',30); s.add(mesh('gn',[(SX-7,SY-.5,sz+32),(SX+7,SY-.5,sz+32),(SX+7,SY-.5,sz+43),(SX-7,SY+.5,sz+32),(SX+7,SY+.5,sz+32),(SX+7,SY+.5,sz+43)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],None,False),'brass',None)
# a ramp of planks up to the deck, a bench on it, and a rail one can drive along
ry=-368; x0_,x1_=300,356; n=9
for i in range(n): u=(i+.5)/n; s.box((x0_+(x1_-x0_)*u,ry,KH+(PORCH-KH)*u-.4),((x1_-x0_)/n-.5,34,1.6),'timber','wood',.25,(0,-math.atan2(PORCH-KH,x1_-x0_),0))
for u in(.55,1.): [s.box((x0_+(x1_-x0_)*u,ry+e*15,KH+(PORCH-KH)*u/2-1),(3,3,(PORCH-KH)*u),'timber','prop',.3) for e in(1,-1)]
bench(s,452,-388,math.pi/2,46) if False else None
# the oak: roots, a hole high up, acorns, and heaps of leaves nobody has raked
OX,OY=-480,-300; oz=ground(OX,OY)
for i in range(6):
    t0=i*1.05+.3; pts=[(OX+d*math.cos(t0+.3*math.sin(d*.08+i)),OY+d*math.sin(t0+.3*math.sin(d*.08+i)),ground(OX+d*math.cos(t0),OY+d*math.sin(t0))+max(-1.6,4.4*max(0,1-d/44)**1.3-.6)) for d in np.linspace(12,50,9)]
    for a,b,w in zip(pts,pts[1:],np.linspace(5.6,1.6,8)): s.tube([a,b],w,'barkt',False,'wood',8)
hd=np.array([math.cos(.5),math.sin(.5)]); ball(s,(OX+hd[0]*8.4,OY+hd[1]*8.4,oz+84),7.4,'black',(.62,.9,1.15),None,20,'near').rotation_euler=(0,0,.5); s.tube([(OX+hd[0]*(11.4-.028*u*u*0)-hd[1]*7.2*math.cos(a),OY+hd[1]*11.4+hd[0]*7.2*math.cos(a),oz+84+8.8*math.sin(a)) for a in np.linspace(0,2*np.pi,22,endpoint=False) for u in(0,)],1.7,'barkt',True)
def acorn(x,y,z,rz=0,k=1.,tilt=1.3): o=s.lathe((x,y,z+.75*k),[(0,-1.28*k),(.12*k,-1.08*k),(.42*k,-.95*k),(.66*k,-.6*k),(.76*k,-.1*k),(.74*k,.3*k)],'timber',None,14); o.rotation_euler=(tilt,0,rz); p=s.lathe((x,y,z+.75*k),[(.80*k,.22*k),(.92*k,.4*k),(.78*k,.72*k),(.22*k,.98*k),(.1*k,1.42*k),(0,1.45*k)],'barkt',None,14); p.rotation_euler=(tilt,0,rz)
qa=np.random.RandomState(4)
for i in range(26): a,d=qa.uniform(0,6.28),qa.uniform(26,110); x,y=OX+d*math.cos(a),OY+d*math.sin(a); -396<y<-196 and x>X0+10 and acorn(x,y,ground(x,y)+.2,qa.uniform(0,6.28),qa.uniform(.9,1.15))
# leaves on everything
def strew(n,x0,x1,y0,y1,seed,m=('aut0','aut1','aut2'),k=(1.5,2.9),z=None,lm='share'):
    qz=np.random.RandomState(seed); L=[]
    for _ in range(n): x,y=qz.uniform(x0,x1),qz.uniform(y0,y1); L.append((x,y,(ground(x,y) if z is None else z)+qz.uniform(.12,.6)))
    [leaves(s,L[i::len(m)],c,k,seed*3+i,lm,.22) for i,c in enumerate(m)]
strew(420,-250,20,112,188,1); strew(260,240,420,112,188,2); strew(200,-618,-440,112,188,3,YEL); strew(420,-618,-250,-188,-112,4,('ly1','aut1','aut0')); strew(220,0,190,-188,-112,5,GRN); strew(240,240,600,-188,-112,6,YEL); strew(420,-600,590,92,109,7,z=0); strew(420,-600,590,-109,-92,8,YEL,z=0); strew(300,-600,560,-90,90,9,z=0); strew(260,-250,-165,130,400,10); strew(120,166,254,130,400,11); strew(160,-254,-166,-400,-130,12,('ly1','aut1','aut0'))
strew(240,-24,24,192,340,13); strew(70,-60,60,352,398,14,z=PORCH,lm='near')
# puddles, and the wet tracks that lead away from them: somebody was here before you, and it was in a hurry
def puddle(x,y,a,b,seed=1): z=ground(x,y); s.add(mesh('pud',[(x,y,z+.05)]+[(x+a*math.cos(t)*(1+.16*math.sin(3*t+seed)),y+b*math.sin(t)*(1+.2*math.sin(2*t+seed)),z+.05) for t in np.linspace(0,2*np.pi,40,endpoint=False)],[(0,1+i,1+(i+1)%40) for i in range(40)],None,False),'puddle',None,'share')
for i,(x,y,a,b) in enumerate(((-30,162,24,13),(270,98,40,8),(-150,-98,46,7),(210,-60,24,10),(520,150,22,12),(-330,150,26,11),(330,20,30,13),(-560,-150,22,11),(120,150,0,0),(483,-221,9,6))): a and puddle(x,y,a,b,i)
def tracks(P,m,z=.045,w=.42,hw=.82):
    Q=spl(P); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.stack([-T[:,1],T[:,0]],1)
    for e in(1,-1):
        V_=[]; [V_.extend([(p[0]+n_[0]*(e*hw+a),p[1]+n_[1]*(e*hw+a),ground(p[0],p[1])+z) for a in(-w/2,w/2)]) for p,n_ in zip(Q,N)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(Q)-1) if i%2==0 or i%7]; o=mesh('tr',V_,F,None,False); 
        if o.data.polygons[0].normal.z<0: o.data.flip_normals()
        s.add(o,m,None,'share')
tracks([(-22,166),(0,170),(26,164),(60,150),(100,142),(150,144),(166,146)],'wetslab'); tracks([(884,146),(900,148),(912,166),(916,220),(917,290),(926,326),(942,335),(951,326),(951,309)],'wetslab'); tracks([(268,96),(300,86),(340,72),(400,62),(470,48),(540,20),(600,6),(640,2)],'wetroad'); tracks([(254,140),(300,150),(360,158),(420,160),(500,152),(560,140),(592,128)],'wetslab') if False else None
# ---- the chalk race round your house: down the road, up the drive, over your lawn, down the drive of the neighbours
G_=lambda x,y,w=15,st='lawn':(x,y,ground(x,y)+.05,w,st)
s.course([[(150,52,.05,17,'ttape'),(80,50,.05,17,'ttape'),(0,46,.05,17,'ttape'),(-80,46,.05,17,'ttape'),(-148,50,.05,17,'ttape'),(-188,64,.05,17,'ttape'),(-207,88,.05,17,'ttape'),(-212,111,.4,17,'pave'),(-213,124,4.6,17,'pave'),(-211,140,KH+.05,17,'pave'),(-200,166,KH+.05,17,'pave'),(-178,188,KH+.05,16,'pave'),(-160,200,KH+.1,16,'pave'),G_(-140,212),G_(-112,224),G_(-80,234),G_(-52,240),(-26,244,KH+.1,15,'lawn'),(0,246,KH+.05,15,'lawn'),(26,247,KH+.1,15,'lawn'),G_(54,244),G_(84,236),G_(112,226),G_(138,218),(160,210,KH+.1,15,'lawn'),(184,200,KH+.05,16,'pave'),(203,180,KH+.05,16,'pave'),(211,158,KH+.05,16,'pave'),(212,139,KH+.05,16,'pave'),(212,124,4.6,16,'pave'),(211,111,.4,16,'pave'),(206,86,.05,16,'ttape'),(188,63,.05,17,'ttape')]])
i_=[k for k in range(len(s.P)) if s.St[k]=='lawn']
for k in i_: s.P[k,2]=max(s.P[k,2],ground(*s.P[k][:2])+.05)
for idx in s.segs(('ttape','pave')): s.tapes(idx,'near','chalk')
for q_ in range(2):
    for b in range(15): c=s.P[0]+s.T[0]*(q_*1.3)+s.R[0]*((b-7)*17/15); (q_+b)%2 and s.box((c[0],c[1],.07),(1.25,17/15*.96,.06),'chalk',None,0,lm='share')
for f_ in(-1,1): s.cyl((150,52+f_*10.6,3.6),.55,7.4,'chalkb' if f_>0 else 'chalkp','Z','prop',12,.1)
# loose things
for k,x,y in(('ball',-26,300),('ball',300,-150),('can',178,-98),('can',-560,-104),('cork',392,-150),('crayon',560,164),('crayon',572,158),('crayon',412,140),('duck',-96,152),('marble',120,-88),('marble',126,-91),('can',588,-160)): s.prop(k,x,y,ground(x,y),x*.1)
dome(s,'day',SUN,'#a9cdee'); s.meta.update(title='Lullaby Lane',walls=[X0,X1,-Y1,530,420],dome=7.5,haze=[.78,.72,.62,.00042],hills=[[round(float(v),2) for v in L] for L in LAWNS],bare=[[484,-221,11],[479,-238,13],[-112,262,12],[-540,268,12],[330,252,12],[548,300,12],[-480,-300,22],[-316,-250,11],[96,-268,12],[330,-262,11],[566,-300,12],[WX,WY,27],[PX,PY,PR+4],[MX,MY,12],[HX,HY,8],[SX,SY,11]],beds=[[-151,-73,370,400],[73,141,370,400],[-579,-493,370,400],[-347,-283,370,400],[493,567,370,400],[283,347,370,400],[-141,-73,-400,-370],[493,567,-400,-370],[-278,-256,200,400],[142,164,296,400],[-164,-144,-400,-248],[255,275,-302,-204],[298,358,-388,-350]])
if NIGHT: night.dress(s)
if __name__=='__main__': main(s,(0,40,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=int(os.environ.get('FLOOR',4096)),farsize=int(os.environ.get('FAR',2048))); trim.trim(OUT)
