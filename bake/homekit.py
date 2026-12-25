# What the places of The Long Way Home share: materials, the sky of each hour, lamp posts, trees, packets, one-way courses.
from mapkit import *
A3=json.load(open('/home/user/race/game/bake/art_way.json')); Room.ART=dict(Room.ART,**A3)
M('art3','atlas3','#ffffff',.6,0,1,'#8a7a6a'); M('art3g','atlas3','#ffffff',.2,0,1,'#8a7a6a'); M('art3l','atlas3','#ffffff',.5,0,1,'#8a7a6a',emit=1.3)
M('asphalt','tarmac','#ffffff',.82,0,60,'#43464b',surf='tile'); M('sand','sand','#ffffff',1,0,22,'#cdac72',surf='rug'); M('slabs','slabs','#ffffff',.72,0,74,'#92908b',surf='tile'); M('shopfloor','shopfloor','#ffffff',.20,0,80,'#d4d2ca',surf='tile'); M('concr','concrete','#ffffff',.85,0,60,'#8c8b84'); M('sewer','brick','#a3b3a2',.6,0,19,'#6b5a4c'); M('sewerd','brick','#7e8f88',.5,0,19,'#4a4038')
M('siding','paint','#a9b4b8',.7,0,40,'#9aa5a8'); M('doorr','paint','#7c3a2c',.45,0,24); M('redbrick','brick','#e0a494',.9,0,30,'#6d3226'); M('winf','paint','#f1ede2',.5,0,24); M('winfc','paint','#e9dcb4',.5,0,24); M('doorgr','paint','#1f4a3a',.45,0,24)
M('busred','plastic','#b3261c',.22,0,30); M('buscream','roofpaint','#efe6d0',.34,0,58,'#dcd3bd',surf='tile'); M('busroofb','roofpaint','#dfe6ea',.34,0,58,'#cdd3d6',surf='tile'); M('vanroof','roofpaint','#f2d9a8',.36,0,58,'#dcc394',surf='tile'); M('busblue','plastic','#1f4a86',.22,0,30); M('glassd','plain','#0e141c',.06,0,16,'#141a22'); M('tyreb','rubber','#191a1c',.8,0,6)
M('barkt','wood','#6d5641',1,0,16,'#5a4635',ns=2.2); M('aut0','paint','#c9601c',.7,0,14); M('aut1','paint','#d9962a',.7,0,14); M('aut2','paint','#8f2c1a',.7,0,14); M('leafg','paint','#4f7a34',.65,0,14)
M('chuteY','plastic','#f0b92e',.2,0,40); M('chuteG','plastic','#2f9a58',.25,0,30); M('chuteGi','plastic','#46b36e',.3,0,30); M('polyR','plastic','#c9302a',.3,0,30); M('polyB','plastic','#2a6fb8',.3,0,30); M('timber','wood','#b98a5a',.7,0,34,'#97714b'); M('sandwall','sand','#f2dcae',1,0,11,'#c9ab74'); M('wetc','concrete','#7c8078',.22,0,46,'#4c4f49'); M('stream','waves','#1c4c50',.05,0,44,'#20504c',ns=.7); M('streamp','waves','#6f8f84',.05,0,30,'#4f6a62',ns=.6); M('frost','plain','#dfeef4',.35,0,24); M('steelw','paint','#e6e8e8',.35,0,24)
def lampm(s,name,col,e,emit):
    if name not in s.bm: lamp_emis(s,name,col,e,emit)
    return name
def oneway(s,pts,step=1.0,deep=-70):
    """A course from the first point to the last. The way back is far under the floor, where nobody drives; the last points of `pts` before the start line are the grid (give them with a negative index: pts=(grid, course))"""
    g,p=pts; a,b=p[-1],g[0]; mid=[(a[0]+(p[-1][0]-p[-2][0])*.5,a[1]+(p[-1][1]-p[-2][1])*.5,deep*.6,12,'air'),((a[0]+b[0])/2,(a[1]+b[1])/2+6,deep,12,'air'),(b[0]-(g[1][0]-g[0][0] if len(g)>1 else p[0][0]-g[0][0])*.6,b[1]-(g[1][1]-g[0][1] if len(g)>1 else p[0][1]-g[0][1])*.6,deep*.6,12,'air')]
    s.course([list(p)+mid+list(g)],step); n0=min(range(len(s.P)),key=lambda i:np.linalg.norm(s.P[i]-np.array(p[-1][:3]))+(0 if i>40 else 1e6)); s.end=float(s.L[n0]); s.meta['end']=round(s.end,1); print('END at s',s.end); return s
def short(s,pts,a,b):
    """A short way: points (x,y,z,width) in the order they are driven, and the places on the course where it leaves and where it joins again"""
    n=lambda q:float(s.L[int(np.argmin((s.P[:,0]-q[0])**2+(s.P[:,1]-q[1])**2+(s.P[:,2]<-3)*1e6))]); s0,s1=n(a),n(b); s0-=s.L[-1] if s0>s.end else 0; s.meta.setdefault('cuts',[]).append(dict(a=round(s0,1),b=round(s1,1),p=[[round(float(c),2) for c in(x,z,-y,w)] for x,y,z,w in pts])); print('SHORT WAY from',round(s0),'to',round(s1),'instead of',round(s1-s0),'it is',round(sum(math.dist(p[:3],q[:3]) for p,q in zip(pts,pts[1:]))))
# ---- the hour of the night: what the sky gives, before the sun or moon itself
def hour(s,sun,zen,hor,glow,e,ge=2.2,gp=6):
    """sun: where the light comes from; zenith, horizon and glow colours; e: strength"""
    w=s.w; w.node_tree.nodes.clear(); n=N(w); sd=Vector(sun).normalized(); tc=n.a('ShaderNodeTexCoord').outputs['Generated']; vm=n.a('ShaderNodeVectorMath',operation='NORMALIZE'); n.p(vm,0,tc); sp=n.sep(vm.outputs[0]); up=n.m('MAXIMUM',sp[2],0); k=n.m('POWER',up,.55); base=n.mix(k,rgb(hor),rgb(zen))
    d=n.a('ShaderNodeVectorMath',operation='DOT_PRODUCT'); n.p(d,0,vm.outputs[0]); d.inputs[1].default_value=sd; dt=n.m('POWER',n.m('MAXIMUM',n.m('ADD',n.m('MULTIPLY',d.outputs['Value'],.5),.5),0),gp); low=n.m('POWER',n.m('SUBTRACT',1,up),2.5); add=n.a('ShaderNodeMix',data_type='RGBA',blend_type='ADD'); n.p(add,0,n.m('MULTIPLY',n.m('MULTIPLY',dt,low),ge)); n.p(add,6,base); n.p(add,7,rgb(glow)); add.clamp_factor=False
    s.bg=n.a('ShaderNodeBackground',{0:add.outputs[2],1:e}); n.l.new(s.bg.outputs[0],n.a('ShaderNodeOutputWorld').inputs[0])
def dome(s,kind,sun,flat='#2a4272'):
    a=np.linspace(0,2*np.pi,36,endpoint=False); e=np.linspace(-.5,math.pi/2,12); P=np.array([[(320*math.cos(q)*math.cos(t),320*math.sin(q)*math.cos(t),320*math.sin(t)) for q in a] for t in e]); v,f=grid(P,True); o=mesh('dome',v,[g[::-1] for g in f],None,True); m=emis('night',flat,.35); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint=flat,rough=1,metal=0,scale=60,avg=flat,emit=.5); s.bm['nightsky']=m; s.add(o,'nightsky',None,'none'); o.hide_render=True; s.dome=o; sd=Vector(sun).normalized(); s.meta.update(sky=kind,moonDir=[-sd.x,-sd.z,sd.y])
def flatp(s,x0,x1,y0,y1,z,m,lm='floor',col='tile',n=20): X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n),indexing='ij'); return s.sheet(X,Y,X*0+z,m,col,lm)
def ball(s,c,q,m,sc=(1,1,1),col=None,n=20,lm='near'): return s.lathe(c,[(q*math.sin(b),-q*math.cos(b)) for b in np.linspace(0,math.pi,11)],m,col,n,lm,sc)
def packs(s,items,base='page',tex='art3',lm='near',col=None):
    """many printed boxes as one mesh: (centre, (depth, width, height), turn, front picture, side colour spot). The front looks along +x before turning; the sides take the picture's edge."""
    V_=[];F=[];U=[];Mi=[]
    for (c,d,rz,k) in items:
        r=s.ART[k]; C,Sn=math.cos(rz),math.sin(rz); q=[(a*d[0]/2,b*d[1]/2,e*d[2]/2) for a in(-1,1) for b in(-1,1) for e in(-1,1)]; i=len(V_); V_+=[(c[0]+x*C-y*Sn,c[1]+x*Sn+y*C,c[2]+z) for x,y,z in q]; e0=(r[0]+.03*r[2],r[1]+.5*r[3])
        for f,uv in(((4,6,7,5),((0,0),(1,0),(1,1),(0,1))),((0,1,3,2),((1,0),(1,1),(0,1),(0,0))),((0,4,5,1),None),((2,3,7,6),None),((1,5,7,3),None),((0,2,6,4),None)):
            F.append(tuple(i+j for j in f)); U+=[(r[0]+a*r[2],r[1]+b*r[3]) for a,b in uv] if uv else [(e0[0]+a*.02*r[2],e0[1]+b*.3*r[3]) for a,b in((0,0),(1,0),(1,1),(0,1))]
    me=D.meshes.new('packs'); me.from_pydata(V_,[],F); me.uv_layers.new(name='uv0').data.foreach_set('uv',np.array(U,np.float32).ravel()); me.update(); o=D.objects.new('packs',me); s.s.collection.objects.link(o); me.materials.append(s.mat(tex)); cm=None
    if col: cm=(np.array(V_,np.float32),np.array([t for f in F for t in((f[0],f[1],f[2]),(f[0],f[2],f[3]))],np.int32))
    s.o.append(dict(o=o,m='*',col=col,lm=lm,cm=cm)); return o
def sign(s,k,c,w,h,rz=0,m='art3',t=.4,back='steelw',tilt=0,col=None,both=False): return s.artbox(c,(t,w,h),{'+x':s.ART[k],**({'-x':s.ART[k]} if both else {})},back,col,(0,tilt,rz),0,gloss=m)
def leaves(s,P,m,k=(1.4,2.6),seed=1,lm='near',tilt=.8,flat=False):
    """one mesh of small leaves at the points P"""
    lv=np.random.RandomState(abs(int(seed))); V_=[];F_=[]
    for c in P:
        R_=Euler((lv.uniform(-tilt,tilt),lv.uniform(-tilt,tilt),lv.uniform(0,6.28))).to_matrix(); q=lv.uniform(*k); i=len(V_); V_+=[tuple(Vector(c)+R_@Vector(p)*q) for p in((-1.3,0,0),(-.2,-.62,.14),(1.3,0,0),(-.2,.62,.14))]; F_+=[(i,i+1,i+2),(i,i+2,i+3)]
    return s.add(mesh('lv',V_,F_,None,False),m,None,lm)
def tree(s,x,y,R,H,seed=1,crown=(30,1800),ms=('leafd','leaf','leafg'),lm='near',col='wood',bare=.0,k=(2.2,4.0),zc=None,zb=0):
    q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,26,endpoint=False); P=[]
    for z in np.r_[np.linspace(0,8,7),np.linspace(12,H,12)]: w=R*(1-.55*z/H)+R*.8*math.exp(-z/4.)*1.; P.append([(x+w*(1+.10*math.sin(5*t+z*.05))*math.cos(t)+math.sin(z*.03+seed)*1.5,y+w*(1+.10*math.sin(5*t+z*.05))*math.sin(t),z+zb) for t in a])
    v,f=grid(np.array(P),True); s.add(mesh('trunk',v,[g[::-1] for g in f],None,True),'barkt',col,lm); tops=[]
    for b in range(9):
        t=b*2.4+seed; z0=zb+H*q.uniform(.62,.98); L=crown[0]*q.uniform(.7,1.1); up=L*q.uniform(.25,.7); pts=[(x+(L*u)*math.cos(t+.3*u),y+(L*u)*math.sin(t+.3*u),z0+up*u**.8) for u in np.linspace(0,1,7)]
        for i in range(6): s.tube([pts[i],pts[i+1]],R*.38*(1-i/7),'barkt',False,None,6,lm)
        tops+=pts[3:]
    n=crown[1]//len(ms); zc=zc or zb+H+crown[0]*.35
    for j,m in enumerate(ms):
        c=[]
        for _ in range(n): d=q.normal(0,1,3); d/=np.linalg.norm(d); w=q.uniform(.35,1)**.45; c.append((x+d[0]*w*crown[0]*1.25,y+d[1]*w*crown[0]*1.25,zc+d[2]*w*crown[0]*.8+3*math.sin(d[0]*7)))
        leaves(s,c,m,k,seed*7+j,lm)
def post(s,x,y,h=92,col='#ffb45a',e=30000,rz=0):    # an old iron street lamp with a four-sided lantern
    s.lathe((x,y,0),[(0,0),(3.4,0),(3.4,1.4),(2.6,2.4),(2.4,9),(1.5,11),(1.25,14),(1.1,h-13),(1.7,h-12),(1.2,h-10.8),(1.0,h-9)],'iron','prop',18); lampm(s,'lantern',col,9,5); s.box((x,y,h-3.2),(4.6,4.6,8.4),'lantern',None,0,(0,0,rz),'none')
    for a in(-1,1):
        for b in(-1,1): s.box((x+a*2.5,y+b*2.5,h-3.2),(.5,.5,9.4),'iron',None,0)
    s.box((x,y,h-7.9),(6.2,6.2,.8),'iron',None,.1); s.lathe((x,y,h+1.2),[(4.9,0),(4.6,.7),(1.4,4.2),(.7,5.4),(0,6.6)],'iron',None,4 if False else 8); s.glow((x,y,h-3),col,2.6,.9); s.tube([(x-6,y,h-13),(x+6,y,h-13)],.35,'iron'); light('POINT',(x,y,h-3.2),e,rgb(col)[:3],3.0)
def lost(s,c,rz,w=9): sign(s,'lost',c,w,w*860/620,rz,'art3',.12,'page')
def bench(s,x,y,rz,w=52):
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,c); [s.box(P(-7+q*4.6,0,18.5),(3.8,w,1.2),'timber','prop',.2,(0,0,rz)) for q in range(4)]; [s.box(P(-10.5-q*.9,0,25+q*5),(1.2,w,3.8),'timber','prop',.2,(0,-.18,rz)) for q in range(3)]
    for b in(-w*.38,w*.38): s.box(P(4,b,9),(1.6,2,18),'iron','prop',.2,(0,0,rz)); s.box(P(-9,b,18),(1.6,2,37),'iron','prop',.2,(0,-.12,rz)); s.box(P(-3,b,17.4),(15,2,1.2),'iron',None,.1,(0,0,rz))
def house(s,x0,x1,y,z1,face,wall,lit=(),rows=2,cols=3,frame_='winf',gable=True,lm='far',win='winw',depth=6,base=0):
    """a plain house front along x; face +1 looks to +y. lit: which windows have light"""
    s.box(((x0+x1)/2,y-face*depth/2,(z1+base)/2),(x1-x0,depth,z1-base),wall,'prop',0,lm=lm); w=(x1-x0)/cols; h=(z1-base)/rows
    for i in range(cols):
        for j in range(rows):
            cx=x0+w*(i+.5); cz=base+h*(j+.55); ww,hh=w*.36,h*.42; q=(i,j) in lit; glowbox(s,(cx,y+face*.3,cz),(ww,.8,hh),win) if q else s.box((cx,y+face*.3,cz),(ww,.8,hh),'glassd',None,0,lm=lm)
            for sg in(1,-1): s.box((cx+sg*ww/2,y+face*.9,cz),(1.6,1.8,hh+2.4),frame_,None,0,lm=lm); s.box((cx,y+face*.9,cz+sg*hh/2),(ww+2.4,1.8,1.6),frame_,None,0,lm=lm)
            s.box((cx,y+face*.7,cz),(.9,1.2,hh),frame_,None,0,lm=lm); s.box((cx,y+face*.7,cz),(ww,1.2,.9),frame_,None,0,lm=lm)
    if gable: s.add(mesh('gb',[(x0-3,y+face*3,z1),(x1+3,y+face*3,z1),((x0+x1)/2,y+face*3,z1+(x1-x0)*.36),(x0-3,y-face*20,z1),(x1+3,y-face*20,z1),((x0+x1)/2,y-face*20,z1+(x1-x0)*.36)],[(0,1,2) if face<0 else (0,2,1),(0,2,5,3),(1,4,5,2),(3,5,4)],None,False),'black',None,lm)
def pipe(s,idx,R,m,col='tile',n=30,lm='near',rise=0,wet=None,ribs=0,ribm='concr'):
    """a round pipe seen from inside, its lowest line on the course"""
    a=np.linspace(-math.pi/2,1.5*math.pi,n,endpoint=False); o=s.sweep(idx,lambda w:[(R*math.cos(t),R+R*math.sin(t)-.12) for t in a],m,col,True,lm=lm)
    c=np.mean([v.co[:] for v in list(o.data.vertices)[:n]],0); p=o.data.polygons[2]; inside=Vector(c)-p.center
    if p.normal.dot(inside)<0: o.data.flip_normals()
    b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if len(f.verts)>4],context='FACES'); b.to_mesh(o.data); b.free()
    if col: me=o.data; me.calc_loop_triangles(); q=next(q for q in s.o if q['o'] is o); q['cm']=(np.array([v.co[:] for v in me.vertices],np.float32),np.array([t_.vertices[:] for t_ in me.loop_triangles],np.int32))
    if wet: s.sweep(idx,lambda w:[(-wet,wet*wet/(2*R)),(wet,wet*wet/(2*R))],'streamp',None,False,lm=lm)
    if ribs:
        a=np.linspace(math.pi/2,2.5*math.pi,n+1)      # all the way round, the joint at the top; low enough that a wheel does not sink into it
        for q in range(ribs//2,len(idx)-2,ribs): s.sweep(idx[q:q+3],lambda w:[((R-.05)*math.cos(t),R+(R-.05)*math.sin(t)-.12) for t in a[::-1]]+[((R-.25)*math.cos(t),R+(R-.25)*math.sin(t)-.12) for t in a],ribm,None,True,lm=lm)
    return o
def holewall(s,c,R,ha,z0,z1,ax,face,m,rim='concr',col='prop',lm='near'):
    """a flat wall with a round hole: c the middle of the hole, ha half its width, ax the way it runs, face the side it shows"""
    n=48; a=np.linspace(0,2*np.pi,n,endpoint=False)+math.pi/n; V_=[]
    pt=lambda u,z:(c[0],c[1]+u,z) if ax=='y' else (c[0]+u,c[1],z)
    for t in a: V_.append(pt(R*math.cos(t),c[2]+R*math.sin(t)))
    for t in a: c_,s_=math.cos(t),math.sin(t); k=min(ha/max(abs(c_),1e-6),(z1-c[2] if s_>0 else c[2]-z0)/max(abs(s_),1e-6)); V_.append(pt(k*c_,c[2]+k*s_))
    o=mesh('hw',V_,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],None,False); nr=o.data.polygons[0].normal; want=Vector((face,0,0)) if ax=='y' else Vector((0,face,0))
    if nr.dot(want)<0: o.data.flip_normals()
    s.add(o,m,col,lm); off=.6*face; s.tube([((c[0]+off,c[1]+(R+.9)*math.cos(t),c[2]+(R+.9)*math.sin(t)) if ax=='y' else (c[0]+(R+.9)*math.cos(t),c[1]+off,c[2]+(R+.9)*math.sin(t))) for t in a],1.1,rim,True,None,8,lm); return o
def archwall(s,p0,p1,spring,top,th,m,col='prop',lm='near',open_=None):
    """a wall from p0 to p1 above two pillars, with a round arch cut out of it from the ground up"""
    p0,p1=Vector((*p0,0)),Vector((*p1,0)); L=(p1-p0).length; d=(p1-p0)/L; nn=Vector((-d.y,d.x,0)); r=(open_ or L)/2; n=22; V_=[];F_=[]; us=[L/2-r*math.cos(math.pi*i/n) for i in range(n+1)]; zs=[spring+r*math.sin(math.pi*i/n) for i in range(n+1)]
    for sg in(1,-1):
        for u,z in zip(us,zs): q=p0+d*u+nn*sg*th/2; V_+=[(q.x,q.y,z),(q.x,q.y,top)]
    k=2*(n+1)
    for i in range(n): a,b=2*i,2*i+k; F_+=[(a,a+1,a+3,a+2),(b,b+2,b+3,b+1),(a,a+2,b+2,b)]
    return s.add(mesh('arch',V_,F_,None,False),m,col,lm)
def cagelamp(s,x,y,z,face,col='#ffab4a',e=3400):   # a lamp in a wire cage on a wall; face: the way it looks (dx,dy)
    dx,dy=face; lampm(s,'cage',col,8,5); s.cyl((x+dx*.6,y+dy*.6,z),1.7,1.2,'iron','X' if dx else 'Y',None,18,.1); ball(s,(x+dx*2.4,y+dy*2.4,z),1.35,'cage',n=14,lm='none')
    for t in np.arange(0,6.2,1.047): s.tube([(x+dx*q+(0 if dx else math.cos(t)*w),y+dy*q+(math.cos(t)*w if dx else 0),z+math.sin(t)*w) for q,w in((1,1.75),(3,1.9),(4.4,1.1),(4.8,0))],.12,'iron',res=4)
    s.glow((x+dx*2.6,y+dy*2.6,z),col,1.5,.9); light('POINT',(x+dx*4.4,y+dy*4.4,z),e,rgb(col)[:3],1.0)
def boat(s,x,y,rz,k=1.,z=.05,light_=True):   # a folded paper boat with a tea light in it
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+(a*C-b*Sn)*k,y+(a*Sn+b*C)*k,z+c*k); v=[P(-6,0,3.4),P(6,0,3.4),P(0,2.6,2.2),P(0,-2.6,2.2),P(0,1.2,0),P(0,-1.2,0),P(-3,0,0),P(3,0,0),P(0,.3,6.4),P(-2.4,0,2.2),P(2.4,0,2.2),P(0,-.3,6.4)]
    f=[(0,2,4,6),(1,7,4,2),(0,6,5,3),(1,3,5,7),(6,4,7,5),(9,10,8),(10,9,11)]; o=mesh('boat',v,f,None,False); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.10; md.offset=0; s.add(o,'page','paper')
    if light_: s.cyl(P(1.6,0,3.2),.75*k,1.0*k,'cream','Z',None,14,.05); ball(s,P(1.6,0,4.5),.34*k,lampm(s,'flame','#ffb04a',14,8),(1,1,1.9),n=10,lm='none'); s.glow(P(1.6,0,4.7),'#ffa63c',1.2,1.,'fire'); light('POINT',P(1.6,0,5.4),1500,(1.,.62,.24),.6)

_CAR=None
CARM={'blk':('#0b0c0d',.55),'rub':('#141414',.85),'trim':('#17191b',.42),'chr':('#d8d8d8',.12),'refl':('#cfd4d6',.18),'disc':('#8a8a8a',.3),'cage':('#c8ccce',.4),'rim':('#e8e8ea',.26),'tyre':('#17171a',.82),'amb':('#d06008',.15),'glass':('#0a0c0e',.08),'lens':('#e9eef0',.08),'red':('#7a0508',.12),'plate':('#e6e2d4',.5)}
def bigcar(s,kind,x,y,z,rz,k,paint,keep=.35,lm='near',col='prop',skip=('cage','rub')):
    """one of the game's toy cars at real size, parked"""
    global _CAR
    d='/home/user/race/game/public/data/'; J=json.load(open(d+'cars.json'))[kind]; _CAR=_CAR or open(d+'cars.bin','rb').read(); C,Sn=math.cos(rz),math.sin(rz)
    def part(g,base,off=(0,0,0),flip=1):
        o=base+g['o']; v=g['v']; p=np.frombuffer(_CAR,'<i2',v*4,o).reshape(-1,4)[:,:3]/8000.; xo=o+v*12; ix=np.frombuffer(_CAR,'<u4' if v>65535 else '<u2',g['i'],xo).reshape(-1,3); a=(p[:,0]*flip+off[0])*k; u=(p[:,1]+off[1])*k; w=-(p[:,2]*flip+off[2])*k
        nm=g['m'].split('.')[0]; pt=nm.startswith('paint_'); nm='bc_'+(kind if pt else nm); c,q=(paint,.28) if pt else CARM.get(nm[3:].rstrip('0123456789'),('#888888',.5))
        if nm not in MATS: M(nm,'plain',c,q,0,16)
        o=mesh('bc',[tuple(t) for t in np.stack([x+a*C-w*Sn,y+a*Sn+w*C,z+u],1)],[tuple(int(j) for j in t) for t in ix],None,True)
        if len(ix)>900 and keep<1:      # the export splits corners at hard edges: sew them up first, or thinning it out tears the body open
            bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004*k); bm.to_mesh(o.data); bm.free(); md=o.modifiers.new('d','DECIMATE'); md.ratio=keep; bpy.context.view_layer.objects.active=o; dg=bpy.context.evaluated_depsgraph_get(); me=D.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; me.shade_smooth(); me.set_sharp_from_angle(angle=.6)
        s.add(o,nm,None,lm)
    for g in J['body']:
        if g['m'].split('.')[0] not in skip: part(g,J['o'])
    for h in J['hubs']:
        for g in J['wheel']: part(g,J['wo'],h,-1 if h[2]<0 else 1)
    L=J['nose']-J['tail']; mid=(J['nose']+J['tail'])/2*k; w=2*J['zr']*k; zz=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,z+c)
    if col:     # what a toy car bumps into: floor of the car, and four tyres
        s.box(zz(mid,0,(.26+.8)*k/1.0*.5+.10*k),(L*k,w,.62*k),'black',col,0,(0,0,rz),'phys'); [s.box(zz(h[0]*k,-h[2]*k,J['wr']*k),(1.5*J['wr']*k,.24*k,2*J['wr']*k),'black',col,0,(0,0,rz),'phys') for h in J['hubs']]
    return J

def thin(s,pts,m,t=.12,lm='near'):
    """a flat piece of cloth or tin: both sides show"""
    P=[Vector(p) for p in pts]; n=(P[1]-P[0]).cross(P[2]-P[0]).normalized()*t/2; k=len(P); V_=[tuple(p+n) for p in P]+[tuple(p-n) for p in P]
    return s.add(mesh('th',V_,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],None,False),m,None,lm)
