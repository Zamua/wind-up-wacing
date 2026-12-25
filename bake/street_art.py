# everything that stands on the street map (run by street.py; s, r, A are there)
from crossing import *
A3=json.load(open('/home/user/race/game/bake/art3.json')); Room.ART=dict(Room.ART,**A3); A=s.ART; glass_(s); PART=os.environ.get('PART','all')
M('art3','art3','#ffffff',.7,0,1,'#8a7a66'); M('art3c','art3','#ffffff',.95,0,1,'#b8b4a8',wave=1)
M('floral','floral','#ffffff',.9,0,74,'#bdb48c'); M('damask','damask','#ffffff',.8,0,60,'#d8d0be'); M('mahog','wood','#5c2c1c',.28,0,34,'#4a2214'); M('china','plain','#f2efe6',.09,0,16,'#ebe6da'); M('blued','plain','#27458c',.12,0,16); M('rosec','plain','#d98a98',.14,0,16); M('goldr','plain','#dba648',.2,1,16); M('velvet','fabric','#6b2330',.95,0,12); M('persian','rug','#ffffff',1,0,70,'#6a3430',surf='rug'); M('ice1','plain','#f2b8c4',.4,0,16); M('ice2','plain','#cfe3b0',.4,0,16); M('ice3','plain','#f3dfa8',.4,0,16); M('sponge','paint','#c98f52',.8,0,16); M('choc','plain','#3a2016',.4,0,16)
M('gclip','plastic','#e9e6de',.35,0,24); M('cartn','card','#ffffff',.85,0,40,'#a97c4d'); M('string','plain','#d8d2c0',.8,0,16); M('washw','fabric','#ece9e0',.95,0,12,wave=1); M('washr','fabric','#b8473a',.95,0,12,wave=1); M('washg','fabric','#7f9a5a',.95,0,12,wave=1); M('sneak','fabric','#c23b30',.9,0,9); M('pigeon','plain','#7a8290',.7,0,16); M('pigeond','plain','#46506a',.6,0,16); M('starl','plain','#c8ffb8',1,0,16)
GC=['#ff2438','#ff6418','#ffb018','#d8ee2c','#48ea48','#18e29c','#18bcff','#3c6cff','#8c44ff','#ff40c0']
for i,c in enumerate(GC): m=emis(f'glow{i}',c,5.0); m['k']=f'glow{i}'; MATS[f'glow{i}']=dict(tex='glowt',tint=c,rough=.32,metal=0,scale=24,avg=c,emit=1.15,glow=1); s.bm[f'glow{i}']=m; lamp_emis(s,f'gdim{i}',c,.9,.9)
lamp_emis(s,'starl','#c8ffb8',1.2,1.0); lamp_emis(s,'flame','#ffc36a',9,6); lamp_emis(s,'shadeg','#ffb765',1.7,1.25); lamp_emis(s,'moonl','#ffe2a6',3,2.2); lamp_emis(s,'fairy','#ffd08a',7,5)
BAL=[('#ff3b48',0),('#ffb52a',0),('#35c0ff',0),('#7be04a',0),('#b45cff',0)]
for i,(c,_) in enumerate(BAL): lamp_emis(s,f'bal{i}',c,.35,.35); MATS[f'bal{i}'].update(rough=.12)
s.bg.inputs[0].default_value=rgb('#2a3f78'); s.bg.inputs[1].default_value=.24
MOON=Vector((-.50,-.55,-.66)).normalized(); moon(s,None,MOON,1.6,(.50,.66,1.))
# ------------------------------------------------ the course
def slab(x0,x1,y0,y1,z,m,lm='floor',col='wood',n=12): X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n),indexing='ij'); return s.sheet(X,Y,X*0+z,m,col,lm)
slab(-318,-174,-122,122,FA,'carpet',col='rug'); slab(174,318,-122,122,112,'floorwood'); s.box((-246,0,FA-1.5),(150,250,3),None,'rug',0,lm='phys'); s.box((246,0,110.5),(150,250,3),None,'wood',0,lm='phys'); s.box((0,0,-3),(336,256,6),None,'asphalt',0,lm='phys')
s.build('plastic'); s.startline()
flatp=lambda w:[(-w/2,0),(w/2,0),(w/2,-.9),(-w/2,-.9)]
for idx in s.segs(('glow','wire')): s.sweep(idx,flatp,'plastic','plastic',lm='phys')
def piece(idx,k,name='glow'):
    n=len(idx); P=[];UV=[]
    for q,i in enumerate(idx):
        w=s.Wd[i]; e=.0 if 0<q<n-1 else .16; p=s.P[i]+s.T[i]*(e if q==0 else -e); row=[(-w/2,-.28),(-w/2+.22,0),(w/2-.22,0),(w/2,-.28),(w/2-.5,-1.15),(-w/2+.5,-1.15)]; P.append([p+s.R[i]*a+s.U[i]*b for a,b in row]); UV.append(k+q/(n-1))
    P=np.array(P); m=P.shape[1]; v=P.reshape(-1,3); f=[];uv=[]; VV=[(.05,.03),(.03,.97),(.97,.95),(.05,.2),(.2,.8),(.2,.05)]
    for i in range(n-1):
        for j in range(m): f.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j)); a,b=VV[j]; uv+=[(UV[i],a),(UV[i],b),(UV[i+1],b),(UV[i+1],a)]
    f+=[tuple(range(m))[::-1],tuple(range((n-1)*m,n*m))]; uv+=[(k+.5,.05)]*(2*m); me=D.meshes.new('gp'); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.uv_layers.new(name='uv0').data.foreach_set('uv',np.array(uv,np.float32).ravel()); me.update(); o=D.objects.new('sw',me); s.s.collection.objects.link(o); s.add(o,f'{name}{k%10}',None,'none')
gk=0; GM=[]
for idx in s.segs(('glow','wire')):
    w=s.St[idx[0]]=='wire'; n=max(1,round((len(idx)-1)/(20 if w else 23))); E_=[round(q*(len(idx)-1)/n) for q in range(n+1)]
    for q in range(n):
        piece(idx[E_[q]:E_[q+1]+1],gk); GM.append([round(float(s.L[idx[E_[q]]]),1),round(float(s.L[idx[E_[q+1]]]),1),gk%10]); gk+=1
        if q: j=E_[q]; s.sweep(idx[j-1:j+2],lambda w:[(-w/2-.55,-.06),(w/2+.55,-.06),(w/2+.55,-1.5),(-w/2-.55,-1.5)],'gclip',None)
s.supports(every=26,styles=('card',),kinds=('books','blocks'),avoid=lambda x,y:-183.5<x<206)
# ------------------------------------------------ the street
road(s); fallen(s); LW='#ffb45a'
lamppost(s,LX,LY,139,True,120000,k=.86); lamppost(s,-112,-118,139,True,90000); [lamppost(s,x,y,139,True,60000,'far') for x,y in((112,-330),(-112,330),(112,480),(-112,-520),(112,-690),(-112,690))]
if PART!='geo': [parked(s,*a) for a in(('dozer',-58,-58,-math.pi/2,46,'near',.4),('biscuit',58,-128,math.pi/2,44,'near',.35),('nickel',-58,190,-math.pi/2,44,'far',.2),('sundae',57,250,math.pi/2,46,'far',.22),('midnight',58,-370,math.pi/2,44,'far',.1),('picnic',-58,-330,-math.pi/2,44,'far',.1),('zip',57,520,math.pi/2,44,'far',.07),('dozer',-58,560,-math.pi/2,44,'far',.07))]
rt=random.Random(12); [terrace(s,sg,k,rt,abs(k)<3) for k in(1,-1,2,-2,3,-3) for sg in(1,-1)]
tree(s,-138,196)
for (x,y) in((-160,-92),(160,30)): [s.box((x,y+q*17,28),(15,15,40),m,None,.8) or s.box((x,y+q*17,50),(16.5,16,4),'castiron',None,.8) for q,m in((0,'leafd' if 'leafd' in MATS else 'green'),(1,'castiron'))]
# telegraph poles and what hangs on them
def zat(x,y): i=s.near(x,y); return s.P[i][2]
wi=s.segs(('wire',))[0]; i0,i1=wi[0],wi[-1]
HANG=(-29,-24.5,24.5,29)   # how far to the side: the plane comes up between them and the road, so where that bows out the wires do too
for (x,y) in(PA,PB):
    i=int(np.argmin([math.hypot(s.P[j][0]-x,s.P[j][1]-y) if s.St[j]=='wire' else 1e9 for j in range(len(s.P))])); z=s.P[i][2]; telegraph(s,x,y,z-.2,((-3.2,2*max(HANG)+3),(-22,30))); [insulator(s,x,y+q,z-1.9) for q in HANG]
for sd in(1,-1): s.tube([tuple(s.P[j]+s.R[j]*sd*(s.Wd[j]/2-1.1)-s.U[j]*1.5) for j in wi[::3]+[wi[-1]]],.24,'wire',res=4)
QA=[]
for q in HANG:
    za,zb=zat(*PA)+2.4,[s.P[j][2] for j in range(len(s.P)) if s.St[j]=='wire' and abs(s.P[j][0]-PB[0])<1][0]+2.4; w=sag((PA[0],PA[1]+q,za),(PB[0],PB[1]+q,zb),13); w=[(x,y-(7*math.sin(math.pi*i/(len(w)-1)) if q<0 else 0),z) for i,(x,y,z) in enumerate(w)]; QA.append(w); s.tube(w,.2,'wire',res=4); s.tube(sag((PA[0],PA[1]+q,za),(168,-74+q*1.3,172),1.5,10),.2,'wire',res=4); s.tube(sag((PB[0],PB[1]+q,zb),(-168,-74+q*1.3,206),1.5,10),.2,'wire',res=4)
for (x,y),zz in((PA,za),(PB,zb)): [s.tube(sag((x,y+q,zz),(x,y+q-380,170),16),.22,'wire',res=3,lm='far') for q in HANG[:2]]
def bird(x,y,z,rz,k=1.):   # fluffed up, head under a wing
    s.lathe((x,y,z+2.6*k),[(2.5*k*math.sin(t),-2.7*k*math.cos(t)) for t in np.linspace(0,math.pi,11)],'pigeon',None,16); s.lathe((x+math.cos(rz)*1.0*k,y+math.sin(rz)*1.0*k,z+5.1*k),[(1.5*k*math.sin(t),-1.4*k*math.cos(t)) for t in np.linspace(0,math.pi,9)],'pigeond',None,14); s.box((x-math.cos(rz)*2.6*k,y-math.sin(rz)*2.6*k,z+1.2*k),(4*k,1.8*k,.5*k),'pigeon',None,.2,(0,.6,rz))
for w,t in((0,.30),(0,.345),(0,.385),(0,.62),(3,.44),(3,.48),(3,.72)): p=QA[w][int(t*25)]; p2=QA[w][int(t*25)+1]; f=t*25%1; p=[a*(1-f)+b*f for a,b in zip(p,p2)]; bird(p[0],p[1],p[2]+.1,1.57 if w else -1.57,1.05)
def shoe(x,y,z,rz,flip=0):
    C,S_=math.cos(rz),math.sin(rz); R_=Euler((0,1.15,rz)); q=lambda a,b,c:Vector((x,y,z))+R_.to_matrix()@Vector((a,b,c))
    o=s.box(q(0,0,0),(13,4.8,1.4),'cream',None,.6,R_); s.box(q(-3.2,0,3.0),(6,4.2,5.2),'sneak',None,1.3,R_,seg=3); s.box(q(2.8,0,2.0),(7,4.3,3.0),'sneak',None,1.3,R_,seg=3); s.box(q(5.6,0,1.6),(2.6,4.4,2.6),'cream',None,1.0,R_)
p=QA[3][13]; s.tube([(p[0]-1.4,p[1],p[2]-15),(p[0]-.5,p[1],p[2]-6),(p[0],p[1],p[2]+.3),(p[0]+.6,p[1],p[2]-7),(p[0]+2,p[1],p[2]-19)],.2,'cream'); shoe(p[0]-2.5,p[1],p[2]-22,.5); shoe(p[0]+3,p[1]+1,p[2]-26,2.2)
# the washing line between the houses
WL=sag((-168,-9,253),(168,-9,249),9,40); s.tube(WL,.3,'string'); [s.cyl((sg*166,-9,z),1.6,3,'castiron','X',None,14,.2) for sg,z in((-1,253),(1,249))]
def wl(x): return float(np.interp(x,[p[0] for p in WL],[p[2] for p in WL]))
def cloth(x0,w,h,m,mask=None,uv=None,seed=0,ox=0):
    nx,nz=int(w/1.5)+2,int(h/1.7)+2; U,V=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,nz),indexing='ij'); X=x0+U*w; Z=np.array([[wl(a) for a in row] for row in X])-V*h-.6*np.sin(U*np.pi)*(1-V); Y=-9+np.sin(U*9+seed)*.9*V+np.sin(U*4+V*3+seed)*1.3*V+ox; P=np.stack([X,Y,Z],-1); v,f=grid(P); G=[(U.ravel()[a],V.ravel()[a]) for a in range(U.size)]
    f=[q for q in f if not mask or mask(sum(G[a][0] for a in q)/4,sum(G[a][1] for a in q)/4)]; o=mesh('cl',v,f,None,True); l=o.data.uv_layers.new(name='uv0'); r0=A[uv] if uv else None
    for li in o.data.loops: a,b=G[li.vertex_index]; l.data[li.index].uv=(r0[0]+a*r0[2],r0[1]+(1-b)*r0[3]) if r0 else (a*w/12,b)
    o.data.validate(); s.add(o,m,None,'near'); [s.box((a,-9,wl(a)+.4),(1.0,1.6,3.4),'pine',None,.2) for a in(x0+w*.08,x0+w*.92)]; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[q for q in bm.verts if not q.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free()
shirt=lambda u,v:(v<.30 or .20<u<.80) and not((u-.5)**2/.016+(v/.12)**2<1) and not(v<.30 and (u<.2 or u>.8) and v>.34-abs(u-.5)*.2)
trous=lambda u,v: v<.32 or abs(u-.5)>.05+.0*v
sock=lambda u,v: (u<.62 and v<.8) or v>.62
cloth(-146,34,34,'art3c',shirt,'pj',1); cloth(-106,24,40,'art3c',trous,'pj',2); cloth(-74,30,42,'art3c',None,'towl',3); [cloth(-36+q*10,7,15,m,sock,None,q) for q,m in((0,'washr'),(1,'washr'),(2,'washw'),(3,'washg'))]; cloth(10,38,34,'art3c',shirt,'strp',5); cloth(58,30,40,'washw',lambda u,v:v<.12 or abs(u-.5)<.22+.3*v,None,6); cloth(98,40,44,'art3c',None,'towl',7)
# balloons that hold the track up
rb=random.Random(5); BALL=[]
def balloon(x,y,z,k,R=4.6):
    a,b=rb.uniform(-2,2),rb.uniform(-2,2); h=rb.uniform(16,24); c=(x+a,y+b,z+h); s.lathe(c,[(0,-R*1.32),(.7,-R*1.30),(.35,-R*1.2),(R*.5,-R*.95),(R*.85,-R*.45),(R,0),(R*.93,R*.45),(R*.66,R*.82),(R*.3,R*1.0),(0,R*1.04)],f'bal{k%5}',None,28,'none'); s.tube([(x,y,z-.6),(x+a*.4,y+b*.4,z+h*.4),(c[0],c[1],c[2]-R*1.3)],.10,'string'); s.glow(c,BAL[k%5][0],4.6,.16,'fire')
def bunch(x,y,sd,n,k,out=1.3): i=s.near(x,y); [balloon(*(s.P[j]+s.R[j]*sd*(s.Wd[j]/2+out)),k+q) for q in range(n) for j in[i+round((q-(n-1)/2)*9.4)]]     # side by side along the edge, the strings clear of the road
for (x,y,sd,n,k) in((-42,47,1,2,0),(-42,47,-1,3,2),(-3,44,1,2,1),(-3,44,-1,2,3),(-104,66,1,1,4),(-104,66,-1,1,0),(48,52,-1,1,2),(48,52,1,1,4)): bunch(x,y,sd,n,k)
def sign(x,y,sd,k,w,h,out=8,up=6):
    i=s.near(x,y); p=s.P[i]+s.R[i]*sd*(s.Wd[i]/2+out); T_=s.T[i]; rz=math.atan2(-T_[1],-T_[0])+sd*-.25; c=(p[0],p[1],p[2]+up); s.artbox(c,(.6,w,h),{'+x':A[k]},'cartn',None,(0,0,rz),.05,gloss='art3'); e=s.P[i]+s.R[i]*sd*(s.Wd[i]/2-.6)
    for q in(-.3,.3): s.tube([tuple(Vector(e)+Vector(T_)*q*3-Vector((0,0,1.3))),(p[0]-math.sin(rz)*q*w,p[1]+math.cos(rz)*q*w,p[2]+up-h*.3)],.28,'oak')
sign(-66,52,-1,'jump',15,9,8.5,6.5); sign(-104,66,1,'down',13,7.8,10,5)
# ------------------------------------------------ your house
WY=[(47,101,173.4,236),(-101,-47,173.4,236)]; GY=[(48,100,46,112),(-100,-48,46,112)]; DO=(-17.5,17.5,10,118); HO=WY+GY+[DO]
wallx(s,-168,-171.2,-128,128,0,262,HO,'siding'); wallx(s,-171.2,-174,-128,128,150,262,WY,'wallb'); boards(s,-FX,1,-125,125,12,258,[(h[0]-3.2,h[1]+3.2,h[2]-3.4,h[3]+4.6) for h in WY+GY]+[(-26,26,0,137)],'siding'); [s.box((-FX+.8,y,131),(2.6,6,262),'white',None,.3) for y in(-125,125)]
for h in WY: window_(s,-1,*h,'white','open',w=3.4,sill=6)
for h,k in zip(GY,('curtain','dark')): window_(s,-1,*h,'white',k,2,2,w=3.4)
door_(s,-1,0,10,35,104,'doorr','white','no7',2); roofx(s,-1,-128,128,262,80,lm='far',r=.1); s.box((-FX+3,0,6.4),(9,24,.8),'blue',None,.2)
def sash(s,X,h,m,up=.56):     # the lower half pushed up behind the upper one
    y0,y1,z0,z1=h; c=(y0+y1)/2; a=z0+(z1-z0)*up
    for z in(a,z1-1,(a+z1)/2): s.box((X,c,z),(1.4,y1-y0,1.8 if z==a else 1.1),m,None,.1)
    for y in(y0+.8,c,y1-.8): s.box((X,y,(a+z1)/2),(1.4,1.2,z1-a),m,None,.1)
for h in WY: sash(s,-170.2,h,'white'); s.box((-176.5,(h[0]+h[1])/2,h[2]-1.2),(8,h[1]-h[0]+8,2.4),'white','prop',.4); [s.box((-174.6,y,(h[2]+h[3])/2),(1.4,4,h[3]-h[2]+8),'white',None,.2) for y in(h[0]-2,h[1]+2)]; s.box((-174.6,(h[0]+h[1])/2,h[3]+2),(1.4,h[1]-h[0]+8,4),'white',None,.2)
def fairy(pts,n,m='fairy',c='#ffc878'): P=np.array(pts); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s.tube(pts,.12,'castiron'); [(s.lathe(tuple(q),[(.75*math.sin(t),-.95*math.cos(t)) for t in np.linspace(0,math.pi,7)],m,None,10,'none'),s.glow(tuple(q),c,.62,.5)) for q in [[np.interp((i+.5)/n*L[-1],L,P[:,k]) for k in range(3)] for i in range(n)]]
for h in WY[:1]: a,b=h[0]-5,h[1]+5; fairy([(-165.6,a,171),(-165.4,a-.6,200),(-165.6,a,240),(-165.2,(a+b)/2,244-3),(-165.6,b,240),(-165.4,b+.6,200),(-165.6,b,171)],26)
x0,x1=-318,-174
s.box((-319.5,0,206),(3,250,112),'wallb','prop',0); [s.box((-246,sg*123.5,206),(150,3,112),'wallb','prop',0) for sg in(1,-1)]; s.box((-246,0,263),(150,250,2),'ceil',None,0); [s.box((-317.4,0,153),(1.2,244,6),'white',None,.2),*[s.box((-246,sg*121.4,153),(144,1.2,6),'white',None,.2) for sg in(1,-1)],s.box((-174.6,0,153),(1.2,244,6),'white',None,.2)]
rs=random.Random(8)
def star(x,y,z,R,nrm):   # stars that glow in the dark
    P=[]; 
    for q in range(10): a=q*math.pi/5+.3; d=R if q%2==0 else R*.45; u,v=d*math.cos(a),d*math.sin(a); P.append((x+u,y+v,z) if nrm=='z' else (x,y+u,z+v))
    o=mesh('st',P,[tuple(range(10))[::-1] if nrm=='z' else tuple(range(10))],None,False); s.add(o,'starl',None,'none')
for _ in range(46): star(rs.uniform(-312,-180),rs.uniform(-116,116),261.8,rs.uniform(1.2,3.2),'z')
for _ in range(26): star(-317.9,rs.uniform(-116,116),rs.uniform(226,258),rs.uniform(1.,2.4),'x')
def pic(k,y,z,w,h,m='art'): s.artbox((-317.7,y,z),(.4,w,h),{'+x':A[k]},'page',None,(rs.uniform(-.04,.04),0,0),0,gloss=m); [s.box((-317.4,y+q*w*.46,z+h*.47),(.3,3,1.2),'tapew',None,0,(rs.uniform(-.5,.5),0,0)) for q in(1,-1)]
pic('plan2',14,192,40,28,'art3'); pic('draw0',-26,186,20,20); pic('draw1',-52,196,20,20); pic('post0',62,198,26,50); pic('draw2',46+44,184,18,18); pic('post1',-84,198,24,46)
# the bed under the far window, a desk, the toys
X,Y=np.meshgrid(np.linspace(-300,-196,50),np.linspace(-121,-92,26),indexing='ij'); Z=171+1.3*np.sin(X*.13+Y*.2)+.7*np.sin(Y*.6+X*.31)-7*np.clip((Y+95)/3,0,1)**1.5-6*np.clip((-X-296)/4,0,1); s.sheet(X,Y,Z,'quilt',None,'near'); s.box((-248,-107,160),(106,29,20),'white','prop',.6); [s.box((x,-107,166 if x<-250 else 162),(3,31,34 if x<-250 else 24),'oak','prop',.8) for x in(-302,-194)]; s.box((-288,-107,174),(18,22,7),'sheet','cloth',3,(0,-.15,0),seg=4)
s.box((-270,111,180),(80,20,3),'oak','prop',.4); [s.box((-270+q*37,111,165),(3,18,29),'oak','prop',.3) for q in(1,-1)]; s.box((-240,111,171),(22,18,16),'oak','prop',.3); [s.box((-240,101.6,z),(20,.8,6.6),'cream',None,.3) for z in(175,167.4)]
lx,ly=-298,112; s.cyl((lx,ly,182.4),5,1.8,'xblue','Z',None,24,.4); s.tube([(lx,ly,183),(lx+1,ly-1,192),(lx+4,ly-4,200)],.5,'xblue'); s.lathe((lx+7,ly-6,197),[(6.5,-3),(5,1),(2.2,4),(0,4.6)],'xblue',None,24); s.lathe((lx+7,ly-6,195.4),[(2.4*math.sin(t),-2.4*math.cos(t)) for t in np.linspace(0,math.pi,9)],'moonl',None,16,'none'); light('POINT',(lx+7,ly-6,192),30000,(1.,.74,.42),2.4); s.glow((lx+7,ly-6,195),'#ffd08a',5,.45,'fire')
for i,(x,h,rz) in enumerate(((-262,3,.1),(-262,2.6,-.1),(-262.5,2.4,.3))): s.book(x,111,181.6+sum((3,2.6,2.4)[:i]),14,10,(3,2.6,2.4)[i],rz)
s.can(-232,112,181.5,9,3.4,'can1'); [s.tube([(-232+q*.8,112+q*.5,184),(-232+q*2.2,112+q*1.3,197+q)],.45,m) for q,m in((-1,'xred'),(0,'duck'),(1.4,'xgreen'))]
def gpiece(x,y,z,rz,k,L=23,W=13.5,rot=0):   # spare pieces of track lying about
    o=s.box((x,y,z),(L,W,1.1),f'gdim{k}',None,.25,(rot,0,rz),'none')
s.artbox((-236,14,158.5),(12,40,17),{'+x':A['gbox'],'-x':A['gbox'],'+y':A['gside'],'-y':A['gside']},'navy2' if 'navy2' in MATS else 'blue','prop',(0,0,-.35),.3,gloss='art3'); gpiece(-226,-26,150.9,.5,6); gpiece(-217,-20,152.1,1.3,1); gpiece(-252,-24,150.9,-.4,4); gpiece(-212,22,150.9,.9,8); s.artbox((-212,-8,151),(26,40,1.8),{'+z':A['gbox']},'blue','prop',(0,0,.7),.2,gloss='art3')
[s.block(x,y,150+3.6*(z+.5),3.6,rz) for x,y,z,rz in((-262,30,0,.2),(-258,30,0,-.1),(-260,30,1,.4),(-254,34,0,.8),(-264,36,0,.1),(-262,-6,0,.3),(-262,-6,1,.1),(-262.2,-6,2,.5),(-186,30,0,.3),(-186,30,1,-.2),(-186,25.6,0,.1),(-186,25.6,1,.1),(-186,25.6,2,.4))]
curtain(s,-177.4,42,12,166,243,'curtain','y',1,n=44); curtain(s,-177.4,107,12,166,243,'curtain','y',4,n=44); curtain(s,-177.4,-42,12,166,243,'curtain','y',2,n=44); curtain(s,-177.4,-107,12,166,243,'curtain','y',7,n=44); [s.cyl((-178,c,244.4),.7,84,'oak','Y',None,12,0) for c in(74,-74)]
light('POINT',(-246,0,232),26000,(.50,.60,1.),16)
# ------------------------------------------------ the neighbour's house
NW=[(46,102,151.4,216),(-102,-46,151.4,216)]; NG=[(54,94,42,104),(-94,-54,42,104)]; ND=(-18,18,30,132); NH=NW+NG+[ND]
wallx(s,168,171.2,-128,128,0,268,NH,'brickr'); wallx(s,171.2,174,-128,128,112,236,NW,'floral'); s.box((166,0,266),(7,256,9),'stoop',None,.7); [s.box((165,y,259),(5,3.4,5),'stoop',None,.3) for y in range(-124,128,8)]; s.box((166.8,0,138),(3,256,5),'stoop',None,.6)
for h in NW+NG: [s.box((167,(h[0]+h[1])/2+q*(h[1]-h[0]+10)/7,h[3]+8.2),(2.4,(h[1]-h[0]+10)/7-.5,10),'stoop' if q==0 else 'brickd',None,.3,(q*-.045*0,0,0)) for q in range(-3,4)]
for h in NW: window_(s,1,*h,'creamf','open',w=3.4,sill=7); sash(s,170.2,h,'creamf'); s.box((176.5,(h[0]+h[1])/2,h[2]-1.0),(8,h[1]-h[0]+8,2),'creamf','prop',.4); [s.box((174.8,y,(h[2]+h[3])/2),(1.6,4.4,h[3]-h[2]+8),'creamf',None,.3) for y in(h[0]-2.2,h[1]+2.2)]; s.box((174.8,(h[0]+h[1])/2,h[3]+2.2),(1.6,h[1]-h[0]+9,4.4),'creamf',None,.3)
for h,k in zip(NG,('blind','curtain')): window_(s,1,*h,'creamf',k,2,2,w=3.4)
door_(s,1,0,30,36,102,'doorg','creamf','no14',5); roofx(s,1,-128,128,270,74,lm='far',r=.52,pots=4,cm='brickr'); lx=(158,27,112); 
for q in(1,-1): s.cyl((158,q*27,104),.8,12,'castiron','X',None,10,0); s.box((153,q*27,108),(5,5,8),'winc',None,.3,lm='none'); s.box((153,q*27,113),(6.4,6.4,1.6),'castiron',None,.4); s.glow((153,q*27,108),'#ffc070',5.5,.7,'fire')
light('POINT',(146,0,110),26000,(1.,.70,.38),4)
def flowerbox(y0,y1,z,x=159.5):
    s.box((x,(y0+y1)/2,z),(9,y1-y0,8),'terra' if 'terra' in MATS else 'doorg',None,.6); q=np.random.RandomState(int(z)); 
    for m,n,k in(('leafg',260,1.7),('petr',90,1.5),('petw',60,1.4)):
        V_=[];F_=[]
        for _ in range(n): c=(x+q.normal(0,3),q.uniform(y0,y1),z+4+abs(q.normal(2,2.4))+(1.5 if m!='leafg' else 0)); e=Euler((q.uniform(-1,1),q.uniform(-1,1),q.uniform(0,6.28))).to_matrix(); i=len(V_); V_+=[tuple(Vector(c)+e@Vector(p)*k) for p in((-1,0,0),(0,-.8,.2),(1,0,0),(0,.8,.2))]; F_+=[(i,i+1,i+2),(i,i+2,i+3)]
        s.add(mesh('fb',V_,F_,None,False),m,None,'near')
M('leafg','paint','#4f8a3c',.7,0,14); M('petr','paint','#d8344a',.6,0,14); M('petw','paint','#f6e8ee',.6,0,14); flowerbox(-94,-54,34); flowerbox(54,94,34)
# the far wall has a door that stands ajar, and a dark hall behind it
KY0,KY1,KZ=-11,27,200; [s.box((319.5,(a+b)/2,174),(3,b-a,124),'floral','prop',0) for a,b in((-125,KY0),(KY1,125))]; s.box((319.5,(KY0+KY1)/2,(KZ+236)/2),(3,KY1-KY0,236-KZ),'floral','prop',0)
for y in(KY0-1.4,KY1+1.4): s.box((317.6,y,(KZ+112)/2+1),(2.4,4.4,KZ-110),'creamf',None,.4)
s.box((317.4,(KY0+KY1)/2,KZ+2),(3,KY1-KY0+9,4.6),'creamf',None,.4); s.box((342,8,111.4),(44,60,1.2),'floorwood','prop',0); s.box((342,KY0-3,157),(42,2,92),'wallb','prop',0); s.box((342,KY1+3,157),(42,2,92),'wallb','prop',0); s.box((363,8,157),(2,44,92),'wallb','prop',0); s.box((342,8,203.4),(44,46,2),'ceil',None,0); s.box((361.4,8,116),(1.2,40,8),'creamf',None,.3)
da=1.02; dq=lambda a,b,z:(321.4+a*math.sin(da)+b*math.cos(da),KY1-.6-a*math.cos(da)+b*math.sin(da),z); s.box(dq(18.4,0,156),(1.8,36.6,87),'creamf','prop',.3,(0,0,da)); [s.box(dq(18.4+q*8.4,-1.0,z),(.5,13,h),'creamf',None,.4,(0,0,da)) for q in(1,-1) for z,h in((178,34),(135,36))]; s.lathe(dq(34.4,-2.6,154),[(1.6*math.sin(t),-1.6*math.cos(t)) for t in np.linspace(0,math.pi,10)],'goldr',None,16)
hl=light('AREA',(341,8,197),130000,(1.,.80,.54),16,(262,8,150)); hl2=light('SPOT',(352,5,192),6500000,(1.,.88,.66),1.8,(214,8,158)); hl2.data.spot_size=1.25; hl2.data.spot_blend=.35; s.hall+=[hl,hl2]; s.meta['door']=[319,150,-8]
[s.box((246,sg*123.5,174),(150,3,124),'floral','prop',0) for sg in(1,-1)]; s.box((246,0,237),(150,250,2),'ceil',None,0)
for z,h,t in((116,8,1.4),(146,2.4,1.8),(231,5,2.2)): [s.box((318-t/2,(a+b)/2,z),(t,b-a,h),'creamf',None,.3) for a,b in(((-122,122),) if z>KZ else ((-122,KY0-3.4),(KY1+3.4,122)))]; [s.box((246,sg*(122-t/2),z),(144,h and t,h),'creamf',None,.3) for sg in(1,-1)]
[s.box((317.6,(a+b)/2,132),(.8,b-a,28),'mahog',None,0) for a,b in((-122,KY0-3.4),(KY1+3.4,122))]; [s.box((246,sg*121.6,132),(144,.8,28),'mahog',None,0) for sg in(1,-1)]
X,Y=np.meshgrid(np.linspace(184,306,14),np.linspace(-100,100,14),indexing='ij'); s.sheet(X,Y,X*0+112.15,'persian',None,'share')
# the table and its cloth
tx0,tx1,ty=188,301,95; s.box(((tx0+tx1)/2,0,TB-1.6),(tx1-tx0,2*ty,3),'mahog','cloth',.4); s.box(((tx0+tx1)/2,0,TB-.52),(tx1-tx0,2*ty,1.0),None,'cloth',0,lm='phys')
u=np.r_[np.linspace(-16,-.4,8),np.linspace(0,tx1-tx0,26),np.linspace(tx1-tx0+.4,tx1-tx0+16,8)]; w=np.r_[np.linspace(-16,-.4,8),np.linspace(0,2*ty,42),np.linspace(2*ty+.4,2*ty+16,8)]; U,V=np.meshgrid(u,w,indexing='ij'); du=np.maximum(np.maximum(-U,U-(tx1-tx0)),0); dv=np.maximum(np.maximum(-V,V-2*ty),0); d=np.maximum(du,dv); ou=np.minimum(du,1.2)*np.sign(U-(tx1-tx0)/2)*(1+.9*np.sin(V*.42)*np.minimum(d/10,1)); ov=np.minimum(dv,1.2)*np.sign(V-ty)*(1+.9*np.sin(U*.42)*np.minimum(d/10,1)); X=tx0+np.clip(U,0,tx1-tx0)+ou; Y=-ty+np.clip(V,0,2*ty)+ov; Z=TB-d-np.minimum(d,1)*.2; o=s.sheet(X,Y,Z,'damask',None,'near'); l=o.data.uv_layers.new(name='uv0'); [setattr(l.data[li.index],'uv',(float(U.ravel()[li.vertex_index])/60,float(V.ravel()[li.vertex_index])/60)) for li in o.data.loops]
[s.lathe((x,y,112),[(3.4,0),(2.4,4),(3.6,9),(2.4,14),(3.8,22),(3.8,40)],'mahog','prop',18) for x in(203,286) for y in(-80,80)]
def lat(c,p,m,n=40,col=None): return s.lathe(c,p,m,col,n)
def cup(x,y,z=TB,a=0,k=1.,m='blued',tea=True):
    lat((x,y,z),[(4,.05),(8.4,1.7),(8.5,2.1),(7,1.5),(3,.8),(0,.8)],'china',col='prop'); lat((x,y,z),[(7.0,1.62),(8.2,2.12),(8.3,2.1)],m); lat((x,y,z+.8),[(2.2,0),(2.4,.8),(4.2,2.8),(5.3,6.4),(5.5,7.0),(5.1,6.6),(4.0,3.0),(0,1.6)],'china',col='prop'); lat((x,y,z+.8),[(5.25,6.0),(5.52,6.8)],m); tea and s.cyl((x,y,z+5.9),4.7,.2,'choc' if m!='rosec' else 'sponge','Z',None,28,0)
    s.tube([(x+math.cos(a)*(4.6+2.8*math.sin(t)),y+math.sin(a)*(4.6+2.8*math.sin(t)),z+4.6+2.3*math.cos(t)) for t in np.linspace(.1,3.0,10)],.42,'china'); s.tube([(x+math.cos(a+2.2)*6.4,y+math.sin(a+2.2)*6.4,z+2.2),(x+math.cos(a+1.0)*7.4,y+math.sin(a+1.0)*7.4,z+2.6)],.35,'goldr')
def teapot(x,y,a,k=1.):
    z=TB; q=lambda t,b,c:(x+t*math.cos(a)-b*math.sin(a),y+t*math.sin(a)+b*math.cos(a),z+c); lat((x,y,z),[(5.5*k,0),(6*k,1.0*k),(9*k,3*k),(12*k,8*k),(12.4*k,12*k),(10.4*k,17*k),(6.6*k,20*k),(6*k,20.6*k)],'china',56,'prop'); lat((x,y,z),[(12.3*k,9*k),(12.62*k,10.4*k),(12.62*k,12.4*k),(12.2*k,13.6*k)],'blued',56); [lat((x,y,z),[(rr*k,(h-.18)*k),(rr*k+.12,h*k),(rr*k-.1,(h+.18)*k)],'goldr',56) for rr,h in((12.3,8.6),(12.1,14.0),(6.6,20.2))]
    lat((x,y,z),[(6.4*k,20.4*k),(6.2*k,21.2*k),(3.6*k,23*k),(1.2*k,23.6*k),(.9*k,24.2*k),(1.9*k,25.4*k),(1.5*k,26.8*k),(0,27.2*k)],'china'); P=[(10.5,0,6),(15,0,8),(18,0,13),(20.5,0,18.5)]
    tt=np.linspace(0,1,14); X_=np.interp(tt,[0,.35,.65,1],[10,15.4,18,21]); Z_=5.5+13.5*tt**1.35; pts=np.stack([X_,Z_],1); d=np.gradient(pts,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); G_=np.array([[q((p[0]-e[1]*math.cos(b)*R_)*k,math.sin(b)*R_*k*.9,(p[1]+e[0]*math.cos(b)*R_)*k) for b in np.linspace(0,2*np.pi,18,endpoint=False)] for p,e,R_ in zip(pts,d,np.interp(tt,[0,.3,1],[3.6,2.7,1.35]))]); v_,f_=grid(G_,True); o_=mesh('sp',v_,f_,None,True); bm_=bmesh.new(); bm_.from_mesh(o_.data); bmesh.ops.recalc_face_normals(bm_,faces=bm_.faces); bm_.to_mesh(o_.data); bm_.free(); s.add(o_,'china',None,'near')
    s.tube([q((-9.6-7*math.sin(t))*k,0,(12+5.6*math.cos(t))*k) for t in np.linspace(.15,2.95,16)],.95*k,'china',res=10); [s.lathe(q(12.45*math.cos(b)*k,12.45*math.sin(b)*k,11.4*k),[(0,-1.5*k),(1.4*k,0),(0,1.5*k)],'rosec' if i%2 else 'goldr',None,10) for i,b in enumerate(np.arange(.5,6.0,.5))]
teapot(212,18,-.5); cup(206,46,a=2.4,m='rosec'); cup(222,-34,a=3.9); cup(203,-24,a=2.6,m='rosec')
def cakes(x,y):
    z=TB; lat((x,y,z),[(6,0),(5.4,.8),(1.6,2),(1.1,6),(1.1,40),(0,44)],'goldr',24,'prop'); 
    for h,R in((7,14),(20,11),(32,8)):
        lat((x,y,z+h),[(0,-.2),(R*.6,0),(R,1.4),(R+.3,1.8),(R,2.0),(R*.6,.7),(0,.6)],'china',44); lat((x,y,z+h),[(R*.96,1.32),(R+.36,1.8),(R*.98,2.04)],'rosec',44); n=int(R*.6)
        for q in range(n):
            a=q*2*math.pi/n+h; c=(x+math.cos(a)*R*.68,y+math.sin(a)*R*.68,z+h+.9); t=(q+h)%3
            if t==0: s.box((c[0],c[1],c[2]+1.6),(3.6,3.6,3.0),('ice1','ice2','ice3')[q%3],None,.4,(0,0,a)); s.lathe((c[0],c[1],c[2]+3.5),[(0,-.7),(.8,0),(0,.7)],'xred',None,10)
            elif t==1: lat(c,[(1.6,0),(2.1,2.2),(2.3,2.4),(1.8,3.6),(.7,4.5),(0,4.7)],'choc',16); s.lathe((c[0],c[1],c[2]+4.8),[(0,-.7),(.8,0),(0,.7)],'xred',None,10)
            else: lat(c,[(2.1,0),(2.2,1.6),(1.9,2.2),(0,2.6)],'sponge',16); lat(c,[(2.0,1.7),(2.0,2.4),(0,3.0)],('ice1','ice3')[q%2],16)
    s.tube([(x+2.4*math.cos(t),y,z+44+2.4*math.sin(t)) for t in np.linspace(0,2*np.pi,20,endpoint=False)],.4,'goldr',True)
cakes(283,-54); R0=TB
for i in range(5): lat((292,80,TB+i*.95),[(5,0),(9.6,1.2),(9.8,1.5),(6,.7),(0,.6)],'china',36,'prop' if i==0 else None); lat((292,80,TB+i*.95),[(9.0,1.12),(9.86,1.5)],('blued','rosec')[i%2],36)
cup(292,80,TB+4.4,a=.7,m='blued',tea=False); lat((196,-60,TB),[(3,0),(5.4,1.4),(5.6,5),(4,7),(4.4,7.6)],'china',30,'prop'); lat((196,-60,TB),[(4.4,7.4),(3.4,8.6),(.7,9.2),(1.0,10.2),(0,10.8)],'china',30); lat((196,-60,TB),[(5.5,2.6),(5.75,3.6),(5.5,4.6)],'rosec',30)
def candle(x,y,h=22): lat((x,y,TB),[(4.6,0),(4.4,.8),(1.4,2),(1.0,5),(1.7,7),(.9,9),(.9,h*.55),(2.4,h*.6),(2.2,h*.64),(1.2,h*.62)],'goldr',22,'prop'); s.cyl((x,y,TB+h*.62+h*.26),1.15,h*.52,'pinw' if 'pinw' in MATS else 'cream','Z',None,18,.2); s.lathe((x,y,TB+h*1.14+2.0),[(0,-1.4),(.62,-.6),(.5,.4),(0,2.0)],'flame',None,10,'none'); s.glow((x,y,TB+h*1.14+2),'#ffb85a',4.4,.8,'fire'); light('POINT',(x,y,TB+h*1.14+4),5200,(1.,.62,.28),1.2)
candle(196,58); candle(293,50); candle(222,-54,18)
# the model railway
R3=[[round(x,2),TB+.05,round(-y,2)] for x,y in rail()]; Rr=np.array([(p[0],-p[2],TB) for p in R3]); nr=len(Rr); T_=np.roll(Rr,-1,0)-np.roll(Rr,1,0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); Nn_=np.stack([T_[:,1],-T_[:,0],T_[:,2]],1)
on=lambda p:(lambda i:math.hypot(s.P[i][0]-p[0],s.P[i][1]-p[1])<s.Wd[i]/2+.8)(s.near(p[0],p[1]))
LR_=np.r_[0,np.cumsum(np.linalg.norm(np.roll(Rr,-1,0)-Rr,axis=1))]
for i in range(int(LR_[-1]/2.1)):
    t=i*2.1; j=int(np.searchsorted(LR_,t,'right'))-1; f=(t-LR_[j])/(LR_[j+1]-LR_[j]); p=Rr[j%nr]*(1-f)+Rr[(j+1)%nr]*f; q=T_[j%nr]; s.box((p[0],p[1],TB+(.1 if on(p) else .22)),(.8,4.4,.18 if on(p) else .4),'mahog',None,0,(0,0,math.atan2(q[1],q[0])))
for sd in(1,-1): s.tube([(p[0]+n_[0]*1.25*sd,p[1]+n_[1]*1.25*sd,TB+(.16 if on(p) else .42)) for p,n_ in zip(Rr,Nn_)],.13,'steel',True)
# station and a level crossing
C=RAIL['c']; ux,uy=RAIL['u']; a0=math.atan2(uy,ux); st=(C[0]+20.5*ux,C[1]+20.5*uy); s.box((*st,TB+4.2),(11,8,8.4),'cream','prop',.3,(0,0,a0)); s.box((*st,TB+1),(15,11,2),'stone','prop',.3,(0,0,a0)); 
for sg in(1,-1): v=Matrix.Rotation(a0,3,'Z')@Vector((0,sg*2.8,0)); s.box((st[0]+v[0],st[1]+v[1],TB+10.0),(13,6.8,.7),'xred',None,.15,(sg*-.62,0,a0))
for q in(-3,3): [s.box((st[0]+ux*q+sg*-uy*4.05,st[1]+uy*q+sg*ux*4.05,TB+4.6),(3,.3,3.6),'winc',None,0,(0,0,a0),'none') for sg in(1,-1)]
for q in(-1,1): sx,sy=C[0]-20*ux+q*4*-uy,C[1]-20*uy+q*4*ux; s.lathe((sx,sy,TB),[(2.2,0),(1.6,1),(.6,2)],'green',None,12); s.lathe((sx,sy,TB+1.5),[(2.6,0),(1.6,3.4),(1.9,3.5),(1.0,6.4),(0,8.6)],'green',None,12)
# around the walls
s.box((311,-68,162),(14,76,100),'mahog','prop',.8)
for z in(143,163,183): s.box((303.4,-68,z),(3,72,1.6),'mahog',None,.2); [ s.lathe((303.6,-68+q*15,z+7.6),[(0,.2),(3.4,.2),(6.2,1.0),(6.4,1.3),(6.0,1.5),(3.4,.7),(0,.7)],'china',None,28).__setattr__('rotation_euler',(0,-1.40,0)) for q in(-2,-1,0,1,2)]; [s.lathe((303.0,-68+q*15,z+7.6),[(3.6,.75),(4.6,1.1),(5.6,1.42)],'blued',None,28).__setattr__('rotation_euler',(0,-1.40,0)) for q in(-2,-1,0,1,2)]
s.box((311,-68,214),(18,82,4),'mahog',None,1); [lat((311,-68+q*24,216),[(2.4,0),(5,4),(5.4,8),(3,12),(2,14),(3.2,16)],'china' if q else 'blued',26) for q in(-1,0,1)]
def framed(k,c,w,h,f): s.artbox(c,(1,w,h),{'+x':A[k]},'goldr',None,(0,0,{'-x':math.pi,'-y':-math.pi/2,'+y':math.pi/2}[f]),.05,gloss='art3'); rz={'-x':math.pi,'-y':-math.pi/2,'+y':math.pi/2}[f]; d=Vector((math.cos(rz),math.sin(rz),0)); e=Vector((-d.y,d.x,0)); o=Vector(c); [s.box(o+e*sg*(w/2+1.4)+d*.8,(2.6,3.2,h+6),'goldr',None,.9,(0,0,rz),seg=3) for sg in(1,-1)]; [s.box(o+Vector((0,0,sg*(h/2+1.4)))+d*.8,(2.6,w,3.2),'goldr',None,.9,(0,0,rz),seg=3) for sg in(1,-1)]
framed('por3',(317,54,190),30,38,'-x'); framed('por1',(317,98,190),30,38,'-x'); framed('por2',(210,121,196),24,30,'-y'); framed('por1',(246,-121,192),34,43,'+y'); framed('por0',(292,-121,192),24,30,'+y')
s.box((246,113,134),(96,17,44),'mahog','prop',.8); lat((284,113,156),[(5,0),(4,2),(2,4),(4.4,10),(2,16),(1.2,20)],'china',26); lat((284,113,176),[(13,0),(8,15),(7.4,15.4)],'shadeg',40).__setattr__('visible_shadow',False); s.o[-1]['lm']='none'; [s.tube([(284+13*math.cos(a),113+13*math.sin(a),176),(284+13.2*math.cos(a),113+13.2*math.sin(a),172)],.22,'goldr',res=3) for a in np.linspace(0,2*np.pi,44,endpoint=False)]; light('POINT',(284,112,184),30000,(1.,.68,.34),5); s.glow((284,108,184),'#ffb765',12,.32,'fire')
def dog(x,y,z,k,a):     # china spaniels, a pair
    q=lambda p,R_,m,sc=(1,1,1):s.lathe((x+(p[0]*math.cos(a)-p[1]*math.sin(a))*k,y+(p[0]*math.sin(a)+p[1]*math.cos(a))*k,z+p[2]*k),[(R_*k*math.sin(t),-R_*k*math.cos(t)) for t in np.linspace(0,math.pi,12)],m,None,20,scale=sc); q((0,0,3.4),3.2,'china',(1,.9,1.15)); q((1.6,0,8),2.1,'china'); q((3.2,0,7.4),1.0,'china'); q((4.1,0,7.6),.35,'black'); [q((1.4,sg*2.0,7.2),1.1,'sponge',(.6,.5,1.7)) for sg in(1,-1)]; [q((3.1,sg*.8,8.6),.3,'black') for sg in(1,-1)]; [q((2.6,sg*1.2,1.4),1.1,'china',(.8,.8,1.6)) for sg in(1,-1)]; q((1.9,0,5.6),2.0,'goldr',(.6,.8,.35))
dog(203,112,156,1.3,-1.2); dog(246,112,156,1.3,-1.9); gablecat(s,231,113,156,2.7,scale=1.05); lat((215.5,113,156),[(4,0),(3,1),(2,3),(5,8),(6,14),(4.4,18),(5.2,20)],'blued',30)
fb=np.random.RandomState(4); [s.tube([(215.5,113,174),(215.5+a*3,113+b*2,186),(215.5+a*7,113+b*3,196)],.25,'green',res=3) or s.lathe((215.5+a*7,113+b*3,196),[(0,-2),(2.6,0),(2.2,1.6),(0,1.2)],('rosec','ice1','petw')[i%3],None,12) for i,(a,b) in enumerate(fb.uniform(-1,1,(11,2)))]
for x,y,rz in((264,94.6,-math.pi/2),(246,-107,math.pi/2)):   # chairs with tall backs, one pushed in between the table and the sideboard
    C_,S_=math.cos(rz),math.sin(rz); q=lambda a,b,c:(x+a*C_-b*S_,y+a*S_+b*C_,c); s.box(q(4,0,134),(20,26,4),'velvet','prop',1.4,(0,0,rz),seg=3); [s.box(q(-6,b*12,152.5),(2.6,2.6,81),'mahog','prop',.6,(0,0,rz)) for b in(1,-1)]; [s.box(q(11.5,b*10.5,122.5),(2.6,2.6,21),'mahog',None,.4,(0,0,rz)) for b in(1,-1)]; s.box(q(-6,0,188),(2.4,24,10),'mahog',None,1,(0,0,rz)); s.box(q(-6,0,168),(3.4,21.8,24),'velvet',None,1.2,(0,0,rz),seg=3); [s.lathe(q(-6,b*12,194.5),[(0,-2),(2,0),(0,2)],'goldr',None,12) for b in(1,-1)]
# chandelier
cx,cy,cz=240,-2,206; s.tube([(cx,cy,236),(cx,cy,cz+8)],.4,'goldr'); lat((cx,cy,cz),[(0,-7),(1.6,-5),(1.0,-3),(3.4,0),(1.4,4),(1.0,9)],'goldr',22)
for q in range(8):
    a=q*math.pi/4; P=[(cx+math.cos(a)*d,cy+math.sin(a)*d,cz+h) for d,h in((1.5,0),(8,-5),(15,-4),(18,1))]; s.tube(P,.42,'goldr'); s.lathe(P[-1],[(2.4,0),(1.6,-.6),(0,-.8)],'goldr',None,14); s.cyl((P[-1][0],P[-1][1],P[-1][2]+2.8),.7,5.2,'cream','Z',None,12,0); s.lathe((P[-1][0],P[-1][1],P[-1][2]+7),[(0,-1.4),(.75,-.4),(.5,.6),(0,2.2)],'flame',None,10,'none'); s.glow((P[-1][0],P[-1][1],P[-1][2]+7),'#ffc070',4.0,.6,'fire'); [s.lathe((cx+math.cos(a+b)*d,cy+math.sin(a+b)*d,cz+h),[(0,-1.6),(.7,-.4),(0,1.0)],'steel',None,8) for b,d,h in((0,13,-8),(.39,10,-9),(0,18,-3))]
light('POINT',(cx,cy,cz+8),56000,(1.,.74,.42),16); light('POINT',(cx,cy,cz-14),16000,(1.,.76,.46),12)
for y in(43,105,-43,-105): curtain(s,178.4,y,15,148,222,'velvet','y',y,n=44)
[s.cyl((179,c,223),.9,86,'goldr','Y',None,14,0) for c in(74,-74)]; [light('AREA',(166,c,186),9000,(1.,.70,.38),44,(60,c,60)) for c in(74,-74)]; light('AREA',(-166,74,200),3500,(1.,.76,.5),44,(-60,74,60))
# sky
n=48; a=np.linspace(0,2*np.pi,n,endpoint=False); e=np.linspace(-.08,math.pi/2,12); P=np.array([[(1000*math.cos(q)*math.cos(t),1000*math.sin(q)*math.cos(t),800*math.sin(t)) for q in a] for t in e]); v,f=grid(P,True); o=mesh('dome',v,[g[::-1] for g in f],None,True); m=emis('night','#2a4272',.30); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#3b5a92',rough=1,metal=0,scale=60,avg='#2a4272',emit=.5); s.bm['nightsky']=m; o.visible_shadow=False; o.visible_diffuse=False; s.add(o,'nightsky',None,'none')
# loose toys beside the road
line(s,'domino',.012,.03,12,10.6); line(s,'coin',.548,.575,5,9.6); line(s,'coin',.505,.52,3,-9.4); s.prop('ball',-226,-34,150,0,c=1); s.prop('duck',-262,-18,150,1.1)
s.meta.update(glow=GM,sky='street',base=1,far=1700,fog=[.032,.045,.095,.0005],moonDir=[-.62,-.44,.55],probes=(64,26),zs=[8,40,80,118,136,144,152,160,168,177,190,214],line=[253,249,-9],panos=[[-246,-0,190],[0,10,168],[244,0,182]],
 title='Over the street',key=[196.5,TB+1.6,-4],boxes=[[-318,150,-122,-174,262,122],[-168,-6,-420,168,420,420],[174,112,-122,318,236,122]],split=[-171,171],open=168,
 mach=dict(k='street',plane=dict(low=128,x=172),wind=dict(dir=[0,0,1],k=9,every=10.5,at=4,warn=1.3,blow=1.4,zones=[[196,296]]),rail=dict(p=R3,v=20,cars=[[0,3.2],[7.6,3.0],[15,3.0],[22.4,3.0]])))
