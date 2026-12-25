# 23. THE BEACH, before anybody is up. Along the edge of the sea, where only the wet sand is firm and the waves keep moving it, between the posts of the pier, over a surfboard into the sandcastle, round and round up its walls, and off the top onto an airbed. 1 unit = 3.5 cm; the sea lies towards +y
from holikit import *
from homekit import hour
SUN=(-.62,.70,.30)
s=Room('beach',(-184,184,-132,134,112)); rnd=random.Random(23); s.meta['dig']=s.meta['apart']=1; x0,x1,y0,y1,H=s.B; hour(s,SUN,'#4a68a8','#e0a088','#ffb878',.75,3.0,8)
SC=(98.,-14.); LO,HI=40.,23.; on=lambda a,r:(SC[0]+r*math.cos(math.radians(a)),SC[1]+r*math.sin(math.radians(a)))
sh=lambda y:1.2-(y-58)*.045          # the slope the waves run up
sp=[(4,43.6,3.5,14.8),(-20,41.8,5.0,14.4),(-45,40,6.6,14),(-70,40,7.8,14),(-95,40,9.0,14),(-120,40,10.2,14),(-145,40,11.4,14),(-170,40,12.6,14),(-195,39.6,13.8,14),(-220,38.4,15.0,14),(-245,36.4,16.2,13.6),(-270,33.6,17.4,13.4),(-294,30.4,18.6,13),(-318,27.2,19.8,13),(-343,24.8,21.0,13),(-368,23.4,22.2,13),(-394,HI,23.2,13),(-420,HI,24.0,13),(-440,HI,24.4,13)]
AB=(30.,-38.)                      # the middle of the airbed
s.course([[(-96,58,sh(58),20,'tape'),(-66,59,sh(59),20,'tape'),(-30,57,sh(57),20,'tape'),(4,58,sh(58),20,'tape'),(24,58,sh(58),20,'tape'),(54,58,sh(58),20,'tape'),(80,58,sh(58),20,'tape'),(100,56.4,1.25,19.5,'tape'),(117,51.6,1.35,18.5,'tape'),(125.7,46.5,1.5,17.6,'plate'),(130.4,42.6,1.6,17,'plate'),(136.6,35.6,1.95,15.6,'plate'),(141,25,2.6,15,'plate'),(142.6,14,3.0,15,'plate')]+[(*on(a,r),z,w,'plate',9*min(1,(4-a)/40,max(0,(a+440)/30))) for a,r,z,w in sp]
 +[(82,SC[1]-24.4,24.8,13,'plate'),(74.5,SC[1]-24.6,25.4,13,'air'),(AB[0]+14,AB[1],4.4,18,'plate'),(AB[0]-15,AB[1],4.4,18,'air'),(-16,-38,.4,20,'tape'),(-44,-41,.3,19,'tape'),(-74,-50,.3,18.5,'tape'),(-102,-60,.3,18.5,'tape'),(-128,-58,.3,18.5,'tape'),(-147,-43,.4,18.5,'tape'),(-154,-20,.6,18.5,'tape'),(-154,6,.8,18.5,'tape'),(-151,28,1.0,18.5,'tape'),(-141,46,1.4,19,'tape'),(-122,56,sh(56),20,'tape')]])
A=s.ART
M('sandm','sand','#e9ecee',1,0,30,'#cfae7c',surf='sand'); M('sandc','sand','#e4d6b8',1,0,13,'#c09a64'); M('sandd','sand','#cdb48c',1,0,11,'#a37e4e'); M('seabed','sand','#b09a78',1,0,60,'#7e6c50'); M('postw','wood','#7a6552',.9,0,30,'#5b4a3b'); M('deckb','planks','#b59a7c',.8,0,40,'#87705a'); M('board0','plain','#f2efe4',.14,0,16); M('airy','plastic','#f5c842',.22,0,16); M('airb','plastic','#2f9fd0',.22,0,16); M('airw','plastic','#f3f1e8',.24,0,16); M('tentc','fabric','#d9632c',.95,0,14,'#b8501f'); M('tentw','fabric','#efe3c6',.95,0,14); M('hutr','paint','#c0392b',.6,0,24); M('hutb','paint','#3f8fb8',.6,0,24); M('huty','paint','#e8b93a',.6,0,24); M('hutg','paint','#4f9a72',.6,0,24); M('shellp','plain','#f0cfc0',.3,0,8); M('grassd','paint','#7f8a4a',.8,0,14,'#5e6a34'); M('kelp','paint','#3d4a28',.4,0,14); M('rocks','stone','#7d7a76',.9,0,30,'#55534f'); M('crab','plain','#d8482a',.3,0,12)
lamp(s,'lant','#ffc070',5,4); lamp(s,'neonp','#ff5aa0',9,8); lamp(s,'neonb','#48c8ff',9,8); lamp(s,'ember','#ff5a1a',4,3.4); lamp(s,'boatl','#ffe0a0',8,8)
B_=lambda c,d,m,col='prop',bev=.2,rz=0,lm='near':s.box(c,d,m,col,bev,(0,0,rz),lm)
lay0=s.lay; s.lay=lambda p,u,top,lm:lay0(p,u,top,lm)+np.array([0,0,.13])
s.build(); s.startline()
# ---- the sand
MO=(55.,65.)       # the moat: only as far as somebody got with the spade
def moat(X,Y): R=np.hypot(X-SC[0],Y-SC[1]); a=np.degrees(np.arctan2(Y-SC[1],X-SC[0])); m=(R>MO[0])&(R<MO[1])&(a>-20)&(a<74); return np.full(X.shape,-2.2),m
hold=[moat,lambda X,Y:(np.full(X.shape,1.2),np.hypot(X-SC[0],Y-SC[1])<MO[0]),lambda X,Y:(sh(Y),Y>50)]
L=Land(s,x0,x1,y0,y1,2.0,lambda i:s.St[i]=='tape',[(x0,y0,16,20),(-90,y0,12,16),(0,y0,15,16),(90,y0,11,18),(x1,y0,18,20),(x1,-50,7,8),(x0,-50,5,6),(0,-90,1.2,14),(60,-80,.8,12),(-60,-100,2,10),(0,0,1.1,16),(-60,0,1.0,20),(-100,-10,.9,12),(AB[0],AB[1],.4,26),(x1,20,3,6),(-104,20,1.1,10)],rough=.32,seed=7,sink=0,wide=4.0,hold=hold)
L.lay(s,'sandm','dune')
def ring_out():      # the sea bed in front, dunes behind
    nx,ny=round((x1-x0)/4)+1,round((y1-y0)/4)+1; B=[(x,y0) for x in np.linspace(x0,x1,nx)[:-1]]+[(x1,y) for y in np.linspace(y0,y1,ny)[:-1]]+[(x,y1) for x in np.linspace(x1,x0,nx)[:-1]]+[(x0,y) for y in np.linspace(y1,y0,ny)[:-1]]; nb=len(B); q=np.random.RandomState(3).rand(400); G=[]
    for k,(x,y) in enumerate(B):
        a=math.atan2(y,x); zb=L.at(x,y); d=(math.cos(a),math.sin(a)); r0=math.hypot(x,y); row=[]
        for j in range(9): t=j/8; r=r0+(900-r0)*t**1.6; Y=d[1]*r; sea=min(1,max(0,(Y-20)/70)); u=k/nb*26; n_=q[int(u)]*(1-u%1)+q[int(u+1)%26]*(u%1); row.append((d[0]*r+x-d[0]*r0,Y+y-d[1]*r0,(zb if j==0 else zb+(12+26*n_)*min(1,t*2.2)*(1-sea)-(22*min(1,t*2)+3)*sea)-.05*(j==0)))
        G.append(row)
    G.append(G[0]); G=np.array(G); wet=[y>88 for x,y in B]; i0=wet.index(True); i1=nb-wet[::-1].index(True)
    for m,q_ in(('seabed',G[i0:i1]),('sandm',np.concatenate([G[i1-1:],G[1:i0+1]]))):      # the same sand as here, only the bottom of the sea is another
        o=mesh('out',*grid(q_),None,True)
        if sum(p.normal.z for p in o.data.polygons)<0: o.data.flip_normals()
        s.add(o,m,None,'far')
ring_out()
# ---- the castle: a road of sand with a rim, solid down to the ground, wound round a keep
bd=[i for i in s.segs(('plate',))[0] if s.P[i][1]>15.5 and s.P[i][0]>132]; cs=[i for i in s.segs(('plate',))[0] if i>=bd[-1]-2]
def rampart(idx,lm='near'):
    prof=lambda i:[(-s.Wd[i]/2-2.6,None),(-s.Wd[i]/2-2.2,1.9),(-s.Wd[i]/2-.35,1.9),(-s.Wd[i]/2-.05,.3),(-s.Wd[i]/2+.5,0),(s.Wd[i]/2-.5,0),(s.Wd[i]/2+.05,.3),(s.Wd[i]/2+.35,1.9),(s.Wd[i]/2+1.6,1.9),(s.Wd[i]/2+2.0,None)]; V_=[]; k=10
    for i in idx:
        p,r_=s.P[i],s.R[i]
        for a,b in prof(i): V_.append((p[0]+r_[0]*a,p[1]+r_[1]*a,(-3.0 if not (p[2]>20 and math.dist(p[:2],SC)>HI+.6 and p[0]<SC[0]) else p[2]-2.6) if b is None else p[2]+r_[2]*a+b*min(1,.02+max(0,(i-idx[0]-3)/14) if b>0 else 1)))
    F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(len(idx)-1) for j in range(k-1)]+[tuple(range(k))[::-1],tuple(range((len(idx)-1)*k,len(idx)*k))]
    o=mesh('rp',V_,F,None,True); out_(o); 
    s.add(o,'sandc',None,lm); o=out_(mesh('rpc',V_,F,None,False)); s.add(o,None,'sand','phys')
rampart(cs)
R0=[(i,s.P[i],s.R[i]) for i in cs]; last=-9
for i,p,r_ in R0[19:-3]:       # teeth along the outer edge, except over the road below
    if s.L[i]-last<8.6: continue
    last=s.L[i]; q=p-r_*(s.Wd[i]/2+1.45); a=math.atan2(s.T[i][1],s.T[i][0]); B_((q[0],q[1],q[2]+2.7),(4.0,1.5,3.0),'sandc','prop',.5,a)
def keep(x,y,r,z0,z1,flagm=None,teeth=10,win=True,cone=False):
    s.lathe((x,y,z0),[(0,0),(r*1.12,0),(r*1.02,(z1-z0)*.4),(r,z1-z0-3),(r*1.10,z1-z0-1.6),(r*1.10,z1-z0),(r*.84,z1-z0),(r*.84,z1-z0-1.4),(0,z1-z0-1.4)] if not cone else [(0,0),(r*1.12,0),(r,z1-z0-3),(r*1.12,z1-z0-2),(r*1.16,z1-z0-1),(0,z1-z0+r*1.9)],'sandc','prop',36)
    if not cone:
        for k in range(teeth): a=k*2*math.pi/teeth; B_((x+math.cos(a)*r*.97,y+math.sin(a)*r*.97,z1+1.0),(r*.24,r*.36,2.6),'sandc','prop',.4,a)
    top=z1+(r*1.9 if cone else -1.4)
    if flagm: s.cyl((x,y,top+5),.22,11,'pine','Z',None,7); X,Y=np.meshgrid(np.linspace(0,7,8),np.linspace(0,1,4),indexing='ij'); s.sheet(x+X*.92,y+.5*np.sin(X*.9)+X*.3,top+10.2-Y*4.2*(1-X/9),flagm,None,'near',.08)
    if win:
        for a in np.arange(.4,6.2,1.26): z=z0+(z1-z0)*.72; c=(x+math.cos(a)*r*1.0,y+math.sin(a)*r*1.0,z); B_(c,(.8,2.2,4.2),'sandd',None,.35,a)
keep(*SC,13.6,-1,43,'red',12); 
for a,r,h,f in((38,10,52,None),(150,9.4,50,None),(265,9.8,49,'xblue')): p=(SC[0]+r*math.cos(math.radians(a)),SC[1]+r*math.sin(math.radians(a))); keep(*p,3.6,30,h,f,6,False,True)
for a in np.arange(-190,-340,-30): x,y=on(a,53 if a>-230 else 48.6); keep(x,y,4.0,-1,9+3*((a//30)%2),None,7,False,bool((a//30)%2))
# shells pressed into the walls, a bucket upside down, the spade that dug the moat
for k in range(26):
    j=cs[int(6+k*(len(cs)*.55)/26)]; p=s.P[j]-s.R[j]*(s.Wd[j]/2+2.05); s.lathe((p[0],p[1],max(1.5,p[2]-3.0)),[(0,-1),(.8,-.5),(1.0,.3),(0,1)],'shellp',None,9)
def bucket(x,y,z,k,m,up=True,col='prop'):
    pr=[(0,0),(4.0,0),(5.6,9),(5.9,9),(5.9,9.8),(5.3,9.8),(3.8,.6),(0,.6)]; s.lathe((x,y,z),[(a*k,(b if up else 9.8-b)*k) for a,b in pr],m,col,30); s.tube([(x+5.6*k*math.cos(t),y+2*k,z+(9 if up else .8)*k+(5.6*k*math.sin(t) if up else .3)) for t in np.linspace(0,math.pi,14)],.3*k,'cream',False,None,6)
bucket(166,-34,L.at(166,-34),1.2,'xred'); bucket(158,-52,L.at(158,-52),.9,'xblue',False)
x,y=on(95,52.6); z=L.at(x,y); limb(s,[(x,y,z-1),(x+1,y+.6,z+8),(x+2,y+1.2,z+20)],[.75,.7,.7],'pine',8,3,col='prop'); B_((x+2.1,y+1.2,z+20.6),(5.4,1.4,1.4),'xred','prop',.5); B_((x-.1,y,z-.2),(6,.9,7),'xred','prop',.4)
# the surfboard: the way over the moat
# the way over the moat: a surfboard, one end on the sand and one on the wall
def deck():
    a0,b0=s.P[bd[0]]-s.T[bd[0]]*4.5,s.P[bd[-1]]; W=[]; idx=bd; n=len(idx); L_=np.array([s.L[i]-s.L[idx[0]] for i in idx]); V_=[]; k=8; row=[]
    for q in np.linspace(-6,0,9)[:-1]: row.append((s.P[idx[0]]+s.T[idx[0]]*q,s.R[idx[0]],s.Wd[idx[0]]/2+1.5 if q>-.1 else (s.Wd[idx[0]]/2+1.5)*(1-(-q/6.2)**2.4)**.5))
    row=[(np.array([p[0],p[1],max(p[2]-.02*k_*k_,L.at(p[0],p[1])+.10)]),r_,h) for k_,(p,r_,h) in zip(np.linspace(6,0,9)[:-1],row)]
    row+=[(s.P[i]+np.array([0,0,.02]),s.R[i],s.Wd[i]/2+1.5) for i in idx]
    for p,r_,h in row:
        for a,b in((-1,-.35),(-.97,0),(-.5,.0),(0,0),(.5,.0),(.97,0),(1,-.35),(0,-1.1)): V_.append((p[0]+r_[0]*a*h,p[1]+r_[1]*a*h,p[2]+b))
    n=len(row); F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple(range((n-1)*k,n*k))]
    for m,lm,c in(('board0','near',None),(None,'phys','plastic')): o=out_(mesh('dk',V_,F,None,False)); s.add(o,m,c,lm)
    for off,w_,m in((0,.5,'pine'),(-4.6,1.3,'hutr'),(4.6,1.3,'hutb')): s.sweep(idx,prof=lambda w:[(off-w_/2,.05),(off+w_/2,.05)],m=m,col=None,close=False)
deck()
def surf(cx,cy,cz,L_,W_,ry,rz,m,st,col=None,rx=0):
    n=22; t=np.linspace(-1,1,n); hw=lambda u:W_/2*np.clip(1-np.abs(u)**2.6,0,1)**.62; V_=[]; k=8
    for u in t:
        w=max(.05,hw(u))
        for q in range(k): a=q*2*math.pi/k; V_.append((u*L_/2,math.cos(a)*w,math.sin(a)*.62*(.4+.6*w/(W_/2))+.10*L_*(max(0,u-.45)**2)*.35))
    F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k)),tuple(range((n-1)*k,n*k))[::-1]]; o=out_(mesh('sf',V_,F,None,True)); o.rotation_euler=Euler((rx,ry,rz)); o.location=(cx,cy,cz); bpy.context.view_layer.update(); s.add(o,m,col,'near')
    return o
surf(171,4,L.at(171,4)+15.6,34,7.4,-1.42,.5,'board0','xred','prop'); surf(173.4,12,L.at(173,12)+14.6,31,7,-1.38,.2,'airy','xblue','prop')
# ---- the airbed that throws you on
ax,ay=AB; W2=10.4
for k in range(5): y=ay-8.6+k*4.3; limb(s,[(ax-14.6,y,2.35),(ax,y,2.35),(ax+14.4,y,2.35)],[(2.35,2.1),(2.35,2.1),(2.35,2.1)],'airy' if k%2 else 'airb',14,3)
s.box((ax,ay,2.1),(31.6,21.6,4.3),None,'spring',0,lm='phys')
# ---- the pier: overhead, its posts in the road
PX=(12.,38.); DZ=58.
for x in PX:
    for y in(30,58,84,110,134): z=L.at(x,min(y,y1-1)); s.cyl((x,y,(DZ+z)/2-1),1.9,DZ-z+2,'postw','Z','prop',14,.2); s.cyl((x,y,z+1.6),2.15,3.4,'kelp','Z',None,14,.3) if y>50 else None
    for a,b in((30,58),(58,84),(84,110)): s.tube([(x,a,DZ-8),(x,b,DZ-30)],.8,'postw',False,None,7); s.tube([(x,b,DZ-8),(x,a,DZ-30)],.8,'postw',False,None,7)
    B_((x,75,DZ-2),(3,200,3.4),'postw',None,.3)
for y in(30,58,84,110,134): B_((25,y,DZ-5),(32,2.6,3.2),'postw',None,.3)
B_((25,78,DZ+.8),(36,212,1.6),'deckb',None,.1); [B_((25+q*17,78,DZ+10),(1.0,212,1.0),'postw',None,.2) for q in(1,-1)]; [B_((25+q*17,y,DZ+5.6),(1.2,1.2,9.6),'postw',None,.2) for q in(1,-1) for y in range(-20,186,14)]
for k in range(11): z=DZ*k/11; B_((25,-27-(10-k)*4.6,z+4),(30,5.2,1.6),'deckb','prop',.2)
[limb(s,[(25+q*14,-76,1),(25+q*14,-27,DZ-1)],[1.0,1.0],'postw',8,2,col='prop') for q in(1,-1)]
B_((25,150,DZ+16),(34,40,30),'huty',None,.4,lm='far'); B_((25,150,DZ+33),(40,46,4),'hutr',None,.6,lm='far'); neontext(s,'PIER','TitanOne-Regular',(25,129.6,DZ+19),14,'-y','neonp',.34); light('POINT',(25,122,DZ+18),5000,(1,.35,.6),3)
bunting(s,(8,-20,DZ+14),(8,128,DZ+14),5,16,['xred','cream','xblue'],5.5); bunting(s,(42,-20,DZ+14),(42,128,DZ+14),5,16,['duck','cream','xgreen'],5.5)
# ---- towels and what people left on them; the road runs over two
def towel(x,y,w,h,rz,k):
    n=14; C,S_=math.cos(rz),math.sin(rz); u=np.linspace(-.5,.5,n); U,V=np.meshgrid(u,u,indexing='ij'); X=x+U*w*C-V*h*S_; Y=y+U*w*S_+V*h*C; Z=np.vectorize(L.at)(X,Y)+.06+.015*np.sin(U*17+k)*np.cos(V*13); o=mesh('tw',*grid(np.stack([X,Y,Z],-1)),None,True); r=A[f'towel{k}']; uv=o.data.uv_layers.new(name='uv0')
    for li in o.data.loops: i,j_=divmod(li.vertex_index,n); uv.data[li.index].uv=(r[0]+r[2]*i/(n-1),r[1]+r[3]*j_/(n-1))
    if sum(p.normal.z for p in o.data.polygons)<0: o.data.flip_normals()
    o.data.materials.append(s.mat('pa')); s.o.append(dict(o=o,m='*',col=None,lm='share',cm=None))
towel(-30,-62,22,40,.12,1); towel(-52,-24,22,40,-1.5,0); towel(-88,-34,22,40,1.45,3); towel(-6,-66,22,40,-.10,2)
def parasol(x,y,m1,m2,tilt=.18,rz=0,h=46,r=26):
    z=L.at(x,y); top=np.array([x+math.cos(rz)*math.sin(tilt)*h,y+math.sin(rz)*math.sin(tilt)*h,z+h*math.cos(tilt)]); s.tube([(x,y,z-2),tuple(top)],.7,'white',False,'prop',9); ax_=np.array([math.cos(rz)*math.sin(tilt),math.sin(rz)*math.sin(tilt),math.cos(tilt)]); e1=np.cross(ax_,[0,1,0]); e1/=np.linalg.norm(e1); e2=np.cross(ax_,e1)
    for q in range(8):
        a0,a1=q*math.pi/4,(q+1)*math.pi/4; G=np.array([[top+(e1*math.cos(a)+e2*math.sin(a))*r*f-ax_*(r*.42*f**2.1+(.9*math.sin((a-a0)/(a1-a0)*math.pi) if f==1 else 0)) for f in np.linspace(0.001,1,7)] for a in np.linspace(a0,a1,6)]); X,Y,Z=G[...,0],G[...,1],G[...,2]; s.sheet(X[::-1],Y[::-1],Z[::-1],m1 if q%2 else m2,None,'near',.15)
parasol(-22,-78,'canvasw','xred',.2,1.2); parasol(-66,-12,'canvasw','xblue',.16,-.6); parasol(-112,-24,'duck','canvasw',.22,2.6)
s.artbox((-46,-78,L.at(-46,-78)+7),(16,24,14),{q:A['cool'] for q in('+x','-x','+y','-y')},'white','prop',(0,0,.3),.6,gloss='pg'); B_((-46,-78,L.at(-46,-78)+14.6),(17,25,2),'white','prop',.6,.3)
flatpic(s,-25,-57,L.at(-25,-57)+.32,8,11.2,.5,'novel'); ball(s,(-76,-78,L.at(-76,-78)+8),8.6,'cream',col='prop',n=30,k=18); 
for q in range(3): a=q*2*math.pi/3
def slipper(x,y,rz,m): C,S_=math.cos(rz),math.sin(rz); z=L.at(x,y)+.2; P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,z+c); limb(s,[P(-3.4,0,.3),P(-1,0,.3),P(2.6,.1,.3),P(3.6,.1,.3)],[(1.1,.34),(1.05,.34),(1.45,.34),(1.1,.3)],m,12,3); s.tube([P(-.2,1.2,.4),P(1.3,.7,1.5),P(2.6,.1,.6)],.24,'cream',False,None,5); s.tube([P(-.2,-1.1,.4),P(1.3,-.5,1.5),P(2.6,.1,.6)],.24,'cream',False,None,5)
slipper(-69,-30,.3,'xblue'); slipper(-68,-26,.6,'xblue'); slipper(-13,-52,2.0,'xred'); slipper(-9,-50,1.7,'xred')
# ---- where the family sleeps: a tent with a lamp in it, four pairs of feet, chairs round what is left of the fire
def way_(o,up): (o.data.flip_normals() if sum(p.normal.z*p.area for p in o.data.polygons)*up<0 else None); return o
def tent(cx,cy,w,d,h,rz):
    z=L.at(cx,cy); C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(cx+a*C-b*S_,cy+a*S_+b*C,z+c); n=12
    for sg in(1,-1):
        u=np.linspace(0,1,n); v=np.linspace(-1,1,10); U,V=np.meshgrid(u,v,indexing='ij'); a=sg*w/2*U; c=h*(1-U)-2.2*np.sin(U*math.pi)*(1-V**2*.6); G=np.array([[P(a[i,j],V[i,j]*d/2*(1-.03*(1-U[i,j])),c[i,j]) for j in range(10)] for i in range(n)]); o=way_(mesh('tn',*grid(G),None,True),1); s.add(o,'tentc',None,'near'); o=way_(mesh('tn2',*grid(G[::-1]+np.array([0,0,-.12])),None,True),-1); s.add(o,'tentc',None,'near')
    for b in(d/2,): V_=[P(-w/2,b,0),P(w/2,b,0),P(0,b,h)]; s.add(mesh('tb',V_+V_,[(0,1,2),(5,4,3)],None,False),'tentw',None)
    for sg in(1,-1):     # the flaps, tied back
        G=np.array([[P(sg*(w/2-(w/2)*t*(1-.0*q)-q*(1-t)*w*.16),-d/2-.3-1.2*math.sin(q*3),h*t) for q in np.linspace(0,1,5)] for t in np.linspace(0,.97,9)]); s.add(mesh('fl',*grid(G),None,True),'tentw',None); s.add(mesh('fl',*grid(G[::-1]+np.array([.05,.05,0])),None,True),'tentw',None)
    [limb(s,[P(sg*.2,b,0),P(0,b,h+2)],[.5,.45],'pine',7,2) for b in(-d/2,d/2) for sg in(1,)]; [rope(s,P(0,b*1.0,h),P(0,b*1.5,.2),.6,.14) for b in(-d/2,d/2)]; [rope(s,P(sg*w*.25,b,h*.5),P(sg*w*.78,b*1.1,.2),.5,.14) for sg in(1,-1) for b in(-d*.4,d*.4)]
    s.box(P(0,0,h*.32),(w*.8,d*.9,h*.64),None,'prop',0,(0,0,rz),'phys'); s.box(P(0,0,.3),(w*.9,d*.94,.6),'hutb',None,.1,(0,0,rz)); return P
TP=tent(-146,-98,62,66,48,.45)
for k,(a,m) in enumerate(((-19,'knit_red'),(-7,'knit_blue'),(5,'knit_green'),(17,'blanket'))):
    big=k in(0,3); l=40 if big else 28; limb(s,[TP(a,-22,2.6),TP(a,-22+l*.35,3.4),TP(a,-22+l*.8,3.4),TP(a,-22+l,2.6)],[(4.6,2.2),(5,3.0),(5.2,3.2),(3.4,1.8)],m,14,4)
    for q in(1,-1): ball(s,TP(a+q*1.5,-25.4,3.6),1.35 if big else 1.0,'skinp',(.8,.8,1.7) if big else (.8,.8,1.5),n=12)
s.lathe(TP(0,8,34),[(0,0),(2.4,0),(2.8,1),(2.4,5),(1.2,6.4),(0,6.6)],'lant',None,18,'none'); light('POINT',TP(0,4,30),9000,(1,.66,.32),2.5); s.glow(TP(0,8,36),'#ffb868',1.6,.8)
fx,fy=-92,-98.; z=L.at(fx,fy)
for k in range(9): a=k*2*math.pi/9; ball(s,(fx+7*math.cos(a),fy+7*math.sin(a),z+.8),2.0,'rocks',(1,.8,.7),'prop',10)
[limb(s,[(fx+5*math.cos(a),fy+5*math.sin(a),z+.8),(fx-2*math.cos(a),fy-2*math.sin(a),z+3)],[.9,.7],'soot',8,2) for a in(.3,2.2,4.4)]; s.lathe((fx,fy,z+.4),[(0,1.4),(2.6,1.0),(3.8,0)][::-1],'ember',None,16,'none'); light('POINT',(fx,fy,z+5),2200,(1,.42,.14),2); s.glow((fx,fy,z+2),'#ff7a30',6,.5,'fire'); s.meta['fire']=[fx,round(z+2,1),-fy]
def deckchair(x,y,rz,m):
    z=L.at(x,y); C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,z+c); [(limb(s,[P(-12,b,30),P(12,b,.5)],[.7,.7],'pine',7,2,col='prop'),limb(s,[P(10,b,15),P(-10,b,.5)],[.7,.7],'pine',7,2,col='prop')) for b in(-8,8)]; n=12; t=np.linspace(0,1,n); G=np.array([[P(-12+22*q,b,30-15*q-7.5*math.sin(q*math.pi)) for b in(-7.4,0,7.4)] for q in t]); s.add(mesh('dc',*grid(G),None,True),m,None); s.add(mesh('dc',*grid(G[::-1]+np.array([0,0,-.1])),None,True),m,None); s.box(P(-1,0,12),(20,15,1),None,'prop',0,(0,.55,rz),'phys')
deckchair(-108,-82,-1.0+math.pi,'canvasw'); deckchair(-74,-104,2.9+math.pi,'canvas'); 
# ---- beach huts, the ice cream hut, a chair for whoever watches the sea, a boat on the sand
for k,m in enumerate(('hutr','huty','hutb','hutg','hutr','hutb')):
    x=-34+k*30; y=-118; z=L.at(x,y)-1; B_((x,y,z+22),(24,26,44),m,'prop',.3); V_=[(x+a*14,y+b*15,z+c) for b in(-1,1) for a,c in((-1,43),(1,43),(0,60))]; s.add(out_(mesh('hr',V_,[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)],None,False)),'white','prop'); B_((x,y+13.3,z+18),(12,.8,34),'white',None,.2); B_((x,y+13.8,z+18),(10,.6,32),m,None,.2); [B_((x+q*9.6,y+13.2,z+22),(.8,.6,44),'white',None,.1) for q in(-1,1)]; s.lathe((x+3.4,y+14.3,z+17),[(0,-.6),(.6,0),(0,.6)],'brassd',None,10)
kx,ky=70,-84.; z=L.at(kx,ky); B_((kx,ky,z+14),(40,26,28),'white','prop',.4); B_((kx,ky,z+47),(46,32,3),'hutr','prop',.5); [B_((kx+a*18.6,ky+b*11.6,z+37),(2,2,20),'white','prop',.2) for a in(1,-1) for b in(1,-1)]; B_((kx,ky+14,z+28.6),(42,6,1.4),'pine','prop',.3); B_((kx,ky-12,z+37),(38,1,20),'huty',None,.2); s.artbox((kx,ky+13.3,z+14),(.4,27,19.3),{'+x':A['ices']},'white',None,(0,0,math.pi/2),0,gloss='pa')
for q in range(9): X=np.linspace(kx-23+q*5.12,kx-23+(q+1)*5.12,3); t=np.linspace(0,1,5); XX,TT=np.meshgrid(X,t,indexing='ij'); s.sheet(XX,ky+16+TT*11,z+46-TT*TT*9-TT*2,'canvasw' if q%2 else 'xred',None,'near',.1)
neontext(s,'ICES','Pacifico-Regular',(kx,ky+17,z+54.5),13,'+y','neonb',.32); light('POINT',(kx,ky+24,z+52),5200,(.35,.8,1.),2); light('POINT',(kx,ky+4,z+42),2600,(1,.75,.45),1.5); s.lathe((kx-13,ky+13,z+29.3),[(0,0),(.4,0),(2.4,7),(0,7)],'oak',None,18); [ball(s,(kx-13,ky+13,z+37.4+k*3.0),2.4-.3*k,('pl1','pl4','pl2')[k],n=16) for k in range(3)]
wx,wy=-118,26.; z=L.at(wx,wy); [limb(s,[(wx+a*13,wy+b*11,z-1),(wx+a*8,wy+b*8,z+44)],[1.1,1.0],'white',8,2,col='prop') for a in(1,-1) for b in(1,-1)]; B_((wx,wy,z+44),(20,20,2),'white',None,.3); B_((wx,wy-8,z+53),(18,2,16),'white',None,.3); [B_((wx+q*9,wy,z+50),(1.6,18,1.6),'white',None,.3) for q in(1,-1)]; [B_((wx,wy+11-3*f,z+45*f-1),(26-10*f,1.2,1.4),'white','prop',.2) for f in(.15,.32,.49,.66,.83)]; signbox(s,(wx,wy+11,z+38),21,13,math.pi/2,'nowaves',frame='white')
bx_,by_=-30,20.; z=L.at(bx_,by_)
def boat(cx,cy,cz,l,w,h,rz,m,roll=.16):
    n=15; k=9; C,S_=math.cos(rz),math.sin(rz); G=[]
    for i in range(n):
        u=i/(n-1); hw=w/2*min(1,(1-abs(u-.42)**2.6*3.4)); hw=max(.3,hw); row=[]
        for q in range(k): t=(q/(k-1)-.5)*2; b=t*hw; c=h*(abs(t)**2.4)+(h*.45*max(0,u-.7)**2*8)*1.0; b,c=b*math.cos(roll)-c*math.sin(roll),b*math.sin(roll)+c*math.cos(roll); a=(u-.5)*l; row.append((cx+a*C-b*S_,cy+a*S_+b*C,cz+c))
        G.append(row)
    G=np.array(G); o=way_(mesh('bt',*grid(G),None,True),-1); s.add(o,'white','prop'); mid=G.mean(1,keepdims=True); IN=mid+(G-mid)*np.array([.93,.93,1])+np.array([0,0,.55]); o=way_(mesh('bt',*grid(IN[::-1]),None,True),1); s.add(o,m,None); [s.add(mesh('tr',[tuple(q+np.array([d*C,d*S_,0])) for q in G[0]],[tuple(range(k))[::(1 if d else -1)]],None,False),m if d else 'white',None) for d in(0,.8)]; s.tube([tuple(G[i][0]) for i in range(n)],.7,m); s.tube([tuple(G[i][-1]) for i in range(n)],.7,m)
    for i in(4,8): p,q=G[i][1],G[i][-2]; c=(p+q)/2; s.box((c[0],c[1],c[2]+.9),(4.4,np.linalg.norm(p-q)-4.4,.8),'pine',None,.2,(roll,0,rz))
boat(bx_,by_,z-.2,62,23,12,.25,'hutb'); [limb(s,[(bx_-14,by_+4+q*3,z+9),(bx_+26,by_+10+q*3,z+15)],[.6,.55],'pine',7,2) for q in(0,)]
s.box((bx_,by_,z+5),(44,15,10),None,'prop',0,(0,0,.25),'phys')
# rocks in the shallows, grass on the dunes, shells, kelp, a starfish
for x,y,k in((-170,86,9),(-160,98,13),(-178,72,6),(168,82,10),(178,96,14),(160,104,8),(-140,112,7)): ball(s,(x,y,L.at(x,min(y,y1-1))+k*.2),k,'rocks',(1.2,.9,.72),'prop',11,k=8)
def tuft(x,y,k):
    z=L.at(x,y); V_=[]; F=[]
    for q in range(9): a=rnd.uniform(0,6.28); r=rnd.uniform(0,1.6)*k; h=rnd.uniform(7,13)*k; b=rnd.uniform(.2,.5)*h; c,q_=math.cos(a),math.sin(a); p=(x+c*r,y+q_*r); i=len(V_); w=.35*k; V_+=[(p[0]-q_*w,p[1]+c*w,z-.4),(p[0]+q_*w,p[1]-c*w,z-.4),(p[0]+c*b*.4+q_*w*.7,p[1]+q_*b*.4-c*w*.7,z+h*.6),(p[0]+c*b*.4-q_*w*.7,p[1]+q_*b*.4+c*w*.7,z+h*.6),(p[0]+c*b,p[1]+q_*b,z+h)]; F+=[(i,i+1,i+2,i+3),(i+3,i+2,i+4),(i+3,i+2,i+1,i),(i+4,i+2,i+3)]
    s.add(mesh('tf',V_,F,None,False),'grassd',None,'far')
dmin=lambda x,y:np.min(np.hypot(s.P[:,0]-x,s.P[:,1]-y)-s.Wd/2)
for _ in range(150):
    x,y=rnd.uniform(x0+4,x1-4),rnd.uniform(y0+3,-70)
    if L.at(x,y)>3.2 and dmin(x,y)>6 and not(-52<x<132 and y<-98) and not(-188<x<-60 and -134<y<-60) and not(44<x<96 and -102<y<-66): tuft(x,y,rnd.uniform(.8,1.3))
for x,y in((-160,60),(-60,44),(70,42),(150,60),(-100,42)): z=L.at(x,y); [limb(s,[(x+q*1.7+1.6*math.sin(t*1.9+q*1.3)+t*q*.5,y+t*(3+q%3),z+.16+.1*q) for t in np.linspace(-1.7,1.7,13)],[(.75*math.cos(t*1.45)**.5+.1,.16) for t in np.linspace(-1,1,13)],'kelp',6,2) for q in range(5)]
def starf(x,y,m): z=L.at(x,y); [limb(s,[(x,y,z+.5),(x+4*math.cos(a),y+4*math.sin(a),z+.3)],[(1.3,.6),(.4,.25)],m,8,2) for a in np.arange(.2,6.4,2*math.pi/5)]
starf(-84,38,'tang'); starf(-172,30,'pinr'); gablecat(s,-108.5,-83.6,L.at(-108,-83)+15.2,1.4,scale=.8)
for _ in range(46):
    x,y=rnd.uniform(-175,175),rnd.uniform(36,50)
    if dmin(x,y)>2.0 and math.hypot(x-SC[0],y-SC[1])>60: s.lathe((x,y,L.at(x,y)),[(0,0),(1.0,.1),(.7,.6),(0,.8)],'shellp' if rnd.random()<.6 else 'cream',None,8)
# out at sea
for (x,y,k) in((-340,620,1.),(260,820,1.4)): s.lathe((x,y,-3),[(0,0),(9*k,0),(12*k,10*k),(0,10*k)],'dark',None,10,'far',(2.4,1,1)); s.box((x-4*k,y,14*k),(10*k,10*k,12*k),'white',None,.3,lm='far'); s.box((x,y,34*k),(1.6*k,1.6*k,40*k),'dark',None,0,lm='far'); s.box((x,y,54*k),(4,4,4),'boatl',None,0,lm='none')
# ---- the light
sun=light('SUN',(0,0,0),2.7,(1.,.66,.40),.03); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
s.hall+=[light('AREA',(kx,ky+20,L.at(kx,ky)+42),26000,(1,.82,.55),14,(kx-20,0,0)),light('AREA',(25,40,DZ-7),30000,(1,.85,.6),16,(25,50,0)),light('AREA',(-34,-100,46),24000,(1,.82,.55),18,(-34,-50,0))]; s.meta['door']=[70,34,100]
line(s,'marble',.80,.82,4,11.5); line(s,'cork',.955,.98,5,11.8); 
sk=emis('night','#c08a86',.5); sk['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#c08a86',rough=1,metal=0,scale=60,avg='#c08a86',emit=.5); s.bm['nightsky']=sk; dome=mesh('dome',*grid(np.array([[(1700*math.cos(a)*math.cos(b),1700*math.sin(a)*math.cos(b),1700*math.sin(b)) for b in np.linspace(-.08,math.pi/2,9)] for a in np.linspace(0,2*math.pi,29)])),None,True); dome.data.flip_normals(); dome.hide_render=True; dome.visible_shadow=False; s.add(dome,'nightsky',None,'none')
sd=Vector(SUN).normalized(); s.meta.update(title='Beach',far=2600,sky='shore',moonDir=[-sd.x,-sd.z,sd.y],key=[25,3.2,64],reach=30)
gx=np.arange(-184,185,8.); gy=np.arange(134,31,-6.)
s.meta['mach']=dict(k='beach',sea=0.,shore=dict(x0=-184,dx=8,nx=len(gx),z0=-134,dz=6,nz=len(gy),h=[round(L.at(x,y),2) for y in gy for x in gx]),run=[-170,150],P=9.,posts=[[x,-58.,2.1] for x in PX],bed=dict(x=AB[0],z=-AB[1],w=15.8,d=10.8,y=4.25,to=[-18,.4,38]),crabs=[dict(x=-60.,z=45.,a=15.,P=6.5),dict(x=-114.,z=60.,a=13.,P=5.4),dict(x=-154.,z=6.,a=13.,P=7.2)],moat=[SC[0],-SC[1],*MO])
if __name__=='__main__': main(s,(-20,-8,34),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
