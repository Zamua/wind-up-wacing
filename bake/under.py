# THE STORM DRAIN of the open story, dusk. A shaft under a gully in the kerb, a brick tunnel, a flooded hall on pillars, and a long pipe out to the creek. Hardly any light of its own: some tea lights, a grate far up. What one sees otherwise is lit by the candle on the roof (src/gfx/candle.js, meta.candle).
# Own measure: x east, y north, z up, the water of the hall lies at z 0. In: a gully mouth at IN, heading north. Out: the pipe ends at OUT, heading west.
from homekit import *
U=json.load(open('/home/user/race/game/bake/art_under.json'))
s=Room('under',(-1010,480,-290,270,150)); r=s.rng; s.bg.inputs[0].default_value=rgb('#0e1f2c'); s.bg.inputs[1].default_value=0; s.meta.update(zs=[1.4,5,12,24,44,90],probes=(74,34),baseSurf='tile')
M('chalkw','atlas_under','#ffffff',.95,0,1,'#c8c4b8',alpha=1); M('brickw','brick','#a8d8c0',.42,0,19,'#4c4032',lay=1); M('ringc','concrete','#a9aaa2',.8,0,60,'#77766f'); M('slime','paint','#2c3a26',.25,0,24); M('waxw','plain','#f1e8d4',.35,0,16); M('sewer','brick','#c4f4d0',.6,0,19,'#5c4a38',lay=1); M('sewerd','brick','#93bfa4',.5,0,19,'#43392c',lay=1); M('pool','brick','#5c7668',.07,0,26,'#241f19',surf='tile'); M('poolp','concrete','#5a6058',.07,0,46,'#3a3e38',surf='tile'); MATS['pool'].update(wet=1); MATS['poolp'].update(wet=1)
IN=(418,-64,84); OUT=(-1000,-22)
oneway(s,([(418,-70,84,22,'mouth'),(418,-67,84,22,'mouth')],[(418,-64,84,22,'mouth'),(418,-40,84,22,'mouth'),(418,-18,82,22,'chute'),(418,8,69,20,'chute'),(418,36,51,20,'chute'),(418,56,42,20,'chute'),(418,67,39,20,'air'),(418,84,22,20,'air'),(418,106,0,24,'pit'),(408,120,0,24,'pit'),(392,125,0,24,'pit'),(380,125,0,24,'tun'),(352,127,0,24,'tun'),(320,117,0,24,'tun'),(302,92,0,24,'tun'),(296,56,0,24,'tun'),(304,14,0,24,'tun'),(309,-28,0,24,'tun'),(300,-70,0,24,'tun'),(282,-103,0,24,'tun'),(260,-119,0,24,'tun'),(242,-122,0,24,'tun'),(200,-122,0,24,'hall'),(130,-60,0,24,'hall'),(110,30,0,24,'hall'),(40,122,0,24,'hall'),(-60,125,0,24,'hall'),(-122,60,0,24,'hall'),(-128,-20,0,24,'hall'),(-150,-90,0,24,'hall'),(-200,-112,0,24,'hall'),(-240,-112,0,20,'pipe'),(-280,-112,-.6,20,'pipe'),(-332,-102,-2.4,20,'pipe'),(-380,-70,-5.5,20,'pipe'),(-406,-20,-9.5,20,'pipe'),(-404,40,-14,20,'pipe'),(-420,100,-19,20,'pipe'),(-462,140,-24,20,'pipe'),(-520,150,-29,20,'pipe'),(-576,128,-34,20,'pipe'),(-616,80,-39,20,'pipe'),(-642,24,-44,20,'pipe'),(-688,-14,-49,20,'pipe'),(-748,-24,-53,20,'pipe'),(-812,-22,-56,20,'pipe'),(-880,-22,-58,20,'pipe'),(-1000,-22,-59.5,20,'pipe')]),1.0,-140)
s.meta['base']=-62
X0,X1,Y0,Y1=-240,240,-170,170; SP_,ZT=22,57; BX,BY=80,85; PX=[X0+BX*i for i in range(1,6)]; PY=[Y0+BY*i for i in range(1,4)]; TW,TS=12,11   # the tunnel: half its width, and where its vault begins
def face(o,want):   # turn a flat piece so that it shows to `want`
    if o.data.polygons[0].normal.dot(Vector(want))<0: o.data.flip_normals()
    return o
def wall(p0,p1,holes,z0,z1,m,want,lm='near',col='prop',n=18):
    """a flat wall from p0 to p1 with doors in it: (middle along the wall, half width, spring) with a round arch, or (middle, radius, None, z of the middle) for a round hole"""
    p0,p1=np.array(p0,float),np.array(p1,float); L=float(np.hypot(*(p1-p0))); d=(p1-p0)/L; V_=[];F=[]; at=lambda u,z:(p0[0]+d[0]*u,p0[1]+d[1]*u,z)
    def quad_(a,b,c,e): i=len(V_); V_.extend([a,b,c,e]); F.append((i,i+1,i+2,i+3))
    u0=0; step=24
    def plain(a,b):
        k=max(1,int((b-a)/step)); [quad_(at(a+(b-a)*i/k,z0),at(a+(b-a)*(i+1)/k,z0),at(a+(b-a)*(i+1)/k,z1),at(a+(b-a)*i/k,z1)) for i in range(k)]
    for h in sorted(holes):
        c,w=h[0],h[1]; plain(u0,c-w); u0=c+w; a=np.linspace(math.pi,0,n+1); us=[c+w*math.cos(t) for t in a]
        if h[2] is not None: tops=[h[2]+w*math.sin(t) for t in a]
        else:
            tops=[h[3]+w*math.sin(t) for t in a]; low=[h[3]-w*math.sin(t) for t in a]; [quad_(at(us[i],z0),at(us[i+1],z0),at(us[i+1],max(z0,low[i+1])),at(us[i],max(z0,low[i]))) for i in range(n) if max(low[i],low[i+1])>z0]
        [quad_(at(us[i],tops[i]),at(us[i+1],tops[i+1]),at(us[i+1],z1),at(us[i],z1)) for i in range(n)]
    plain(u0,L); o=mesh('wl',V_,F,None,False); face(o,want); s.add(o,m,col,lm)
    for h in holes:     # a ring of stones around it
        c,w=h[0],h[1]; out=np.array([-d[1],d[0]]); out=out if out@np.array(want[:2])>0 else -out; a=np.linspace(math.pi,0,n+1) if h[2] is not None else np.linspace(0,2*math.pi,2*n+1); zc=h[2] if h[2] is not None else h[3]; P=[(c+k*math.cos(t),zc+k*math.sin(t)) for k in(w,w+2.4) for t in a]
        if h[2] is not None: P=[(c-w,z0)]+P[:n+1]+[(c+w,z0),(c-w-2.4,z0)]+P[n+1:]+[(c+w+2.4,z0)]
        m_=len(P)//2; q=lambda u,z,e:(p0[0]+d[0]*u+out[0]*e,p0[1]+d[1]*u+out[1]*e,z); V2=[q(u,z,1.1) for u,z in P]+[q(u,z,0) for u,z in P]; F2=[]; N_=2*m_
        for i in range(m_-1): F2+=[(i,i+1,i+1+m_,i+m_),(i,i+N_,i+1+N_,i+1),(i+m_,i+1+m_,i+1+m_+N_,i+m_+N_)]
        o=mesh('rg',V2,F2,None,False); bm=bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); bm.free(); face(o,want)
        for p in o.data.polygons: p.flip() if (p.normal.dot(Vector((*out,0)))<-.5) else None
        s.add(o,'concr',None,lm)
def vault(x0,x1,y0,y1,nx,ny,f,m,lm='far'):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny),indexing='ij'); Z=f(X,Y); v,fc=grid(np.stack([X,Y,Z],-1)); o=mesh('vt',v,fc,None,True); n_=sum((p.normal.z for p in o.data.polygons)); n_>0 and o.data.flip_normals(); return s.add(o,m,None,lm)
def side(c,ax,L,R,m,cap='black',col='tile',lm='near',n=24):      # a round side pipe that goes off into the dark. ax: which way, +x -x +y -y
    d=np.array({'+x':(1,0),'-x':(-1,0),'+y':(0,1),'-y':(0,-1)}[ax],float); e=np.array([-d[1],d[0]]); a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.array([[(c[0]+d[0]*L*u+e[0]*R*math.cos(t),c[1]+d[1]*L*u+e[1]*R*math.cos(t),c[2]+R*math.sin(t)) for t in a] for u in(0,.5,1)]); v,f=grid(P,True); o=mesh('tn',v,f,None,True); q=o.data.polygons[0]
    if q.normal.dot(Vector((c[0]+d[0]*L*.25,c[1]+d[1]*L*.25,c[2]))-q.center)<0: o.data.flip_normals()
    s.add(o,m,col,lm)
    if cap: s.cyl((c[0]+d[0]*L,c[1]+d[1]*L,c[2]),R,.4,cap,'X' if ax[1]=='x' else 'Y',None,n,0,lm=lm)
def chalk(k,c,want,w,rz=None):      # want: which way the wall looks, rz: or how it is turned
    a=U[k]; h=w*a[3]/a[2]; t=math.atan2(want[1],want[0]) if rz is None else rz; e=(-math.sin(t),math.cos(t)); q=lambda u,z:(c[0]+math.cos(t)*.09+e[0]*u,c[1]+math.sin(t)*.09+e[1]*u,c[2]+z); o=mesh('ch',[q(-w/2,-h/2),q(w/2,-h/2),q(w/2,h/2),q(-w/2,h/2)],[(0,1,2,3)],None,False); uv=o.data.uv_layers.new(name='uv0')
    for li,(u,v) in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[li].uv=(a[0]+u*a[2],a[1]+v*a[3])
    s.add(o,'chalkw',None,'none'); o.hide_render=True
TEA=[]      # where somebody has put a tea light: the page draws their flames, and what they throw on the walls is the second light of this room (s.hall), so somebody can blow them out
def lit_(p,e,k=1.,jar=False): TEA.append([round(p[0],2),round(p[2],2),round(-p[1],2),round(k,2)]+([1] if jar else [])); s.hall.append(light('POINT',(p[0],p[1],p[2]+2.4),e*2.6,(1.,.56,.20),.7))
def tea(x,y,z=0,k=1.,jar=False,e=1500):   # in its tin, or in a jam jar
    s.lathe((x,y,z),[(0,.05),(1.05*k,.05),(1.1*k,.0),(1.12*k,.95*k),(1.04*k,.95*k),(1.0*k,.62*k),(0,.6*k)],'steel','prop',22); s.lathe((x,y,z),[(1.0*k,.55*k),(.6*k,.60*k),(.12*k,.52*k),(0,.52*k)][::-1],'waxw',None,18)
    lit_((x,y,z+.66*k),e*k,k,jar)
def boat_(x,y,rz,k=1.,z=.05,e=1500):   # in a folded paper boat. e=0: one that has gone out long ago
    boat(s,x,y,rz,k,z,False); c=(x+2.3*k*math.cos(rz),y+2.3*k*math.sin(rz)); s.cyl((*c,z+3.4*k),.95*k,1.2*k,'steel','Z',None,16,.05); s.cyl((*c,z+3.92*k),.84*k,.2*k,'waxw','Z',None,14,0); e>0 and lit_((*c,z+4.02*k),e,k)
# ---- in: the box behind the gully, a chute of old bricks, and a hole high up in the wall of the shaft
I_=lambda k:s.segs((k,))[0]
def arch_(w,sp,n=14): return [(-w,0),(-w,sp*.5),(-w,sp)]+[(-w*math.cos(t),sp+w*math.sin(t)) for t in np.linspace(0,math.pi,n)[1:-1]]+[(w,sp),(w,sp*.5),(w,0)]
def hull(idx,pr,m,lm='near',col='tile'):   # something one drives through, seen from inside
    o=s.sweep(idx,pr,m,col,False,lm=lm); c=np.mean([v.co[:] for v in list(o.data.vertices)[:len(pr(20))]],0); p=max(o.data.polygons,key=lambda q:-abs(q.index-len(o.data.polygons)//2*0)); q0=o.data.polygons[0]
    if q0.normal.dot(Vector(c)-q0.center)<0: o.data.flip_normals()
    return o
def box_(w,h): return lambda _w:[(-w,0),(-w,h),(w,h),(w,0)]
im=I_('mouth')+I_('chute'); im=im+[im[-1]+1]; hull(im,box_(13,14),'concr'); s.sweep(im,lambda w:[(-13,0),(13,0)],'wetc','tile',False,lm='near')
PX0,PX1,PY0,PY1=372,462,66,172; PZ=132
wall((PX0,PY0),(PX1,PY0),[],0,38.6,'brickw',(0,1,0)); [s.box((418+q*29.5,PY0-1.4,45.8),(33,2.8,14.4),'brickw','prop',0) for q in(1,-1)]; s.box((418,PY0-1.4,(PZ+53)/2),(92,2.8,PZ-53),'brickw','prop',0)
s.box((418,PY0+.2,38.2),(30,3.4,1.6),'concr','tile',.2); [s.box((418+q*14.4,PY0+.2,46),(2.8,2.6,15.6),'concr','prop',.2) for q in(1,-1)]; s.box((418,PY0+.2,54.6),(32,2.8,2.6),'concr','prop',.2)
wall((PX1,PY0),(PX1,PY1),[],0,PZ,'brickw',(-1,0,0)); wall((PX0,PY1),(PX1,PY1),[],0,PZ,'brickw',(0,-1,0)); wall((PX0,PY0),(PX0,PY1),[(125-PY0,TW,TS)],0,PZ,'brickw',(1,0,0))
flatp(s,PX0,PX1,PY0,PY1,0,'pool','floor','tile',12)
GX,GY,GR_=424,122,15      # the grate far up: what is left of the day falls through it
vault(PX0,PX1,PY0,GY-GR_,8,6,lambda X,Y:X*0+PZ,'brickw'); vault(PX0,PX1,GY+GR_,PY1,8,6,lambda X,Y:X*0+PZ,'brickw'); vault(PX0,GX-GR_,GY-GR_,GY+GR_,5,5,lambda X,Y:X*0+PZ,'brickw'); vault(GX+GR_,PX1,GY-GR_,GY+GR_,5,5,lambda X,Y:X*0+PZ,'brickw')
for q in range(8): s.box((GX-GR_+2+q*3.72,GY,PZ+2),(1.5,30,2.2),'iron',None,.1,lm='far')
for q in(-1,0,1): s.box((GX,GY+q*10,PZ+1.4),(30,1.5,1.6),'iron',None,.1,lm='far')
for q in range(4): t=q*math.pi/2; s.box((GX+math.cos(t)*(GR_+1),GY+math.sin(t)*(GR_+1),PZ+5),(2 if q%2==0 else 34,2 if q%2 else 34,10),'brickw',None,0,lm='far')
sky=light('AREA',(GX,GY,PZ+9),150000,(.62,.52,.78),26,(GX,GY,0)); light('AREA',(418,-66,92),16000,(1.,.60,.40),14,(418,0,72)); o=light('SPOT',(GX-14,GY+7,PZ+60),5200000,(1.,.62,.44),4,(GX+4,GY-3,0)); o.data.spot_size=.55; o.data.spot_blend=.4
s.meta['shafts']=[[GX,-GY,PZ]]
s.tube([(PX1-1.4,150,0),(PX1-1.4,150,PZ)],.8,'iron',res=8); s.tube([(PX0+16,PY1-1.2,0),(PX0+16,PY1-1.2,PZ)],1.6,'iron',res=8); [s.cyl((PX0+16,PY1-1.2,z),2.1,1.6,'iron','Z',None,16,.1) for z in(12,50,88)]
for q in range(26): z=6+q*5; s.tube([(PX1-.2,96,z),(PX1-3,96,z),(PX1-3,105,z),(PX1-.2,105,z)],.38,'iron',res=6)     # rungs for people
# ---- the brick tunnel
it=I_('tun'); it=[i for i in range(it[0]-8,it[-1]+9) if X1-.8<s.P[i][0]<PX0+.8]; hull(it,lambda w:arch_(TW,TS),'sewer'); s.sweep(it,lambda w:[(-TW-.2,0),(TW+.2,0)],'pool','tile',False,lm='floor')
for sg in(1,-1): s.sweep(it,lambda w:[(sg*TW,1.6),(sg*(TW-1.7),1.5),(sg*(TW-1.9),1.1),(sg*(TW-1.9),-.2)][::-sg],'concr','prop',False)      # a narrow ledge on either side
for q in range(24,len(it)-14,34): s.sweep(it[q:q+4],lambda w:arch_(TW-.02,TS)+arch_(TW-.75,TS)[::-1],'sewerd',None,True)
at_=lambda f:(lambda i:(s.P[i],s.T[i],s.R[i]))(it[int(f*(len(it)-1))])
def on(f,side_,z):      # a point on the tunnel's wall, and which way that wall looks
    p,t,q=at_(f); return (p[0]+q[0]*side_*(TW-.1),p[1]+q[1]*side_*(TW-.1),z),math.atan2(-q[1]*side_,-q[0]*side_)
for k,f,sd,z,w in(('arrow',.075,1,8.4,11),('drops',.235,-1,7.6,13),('monster',.60,1,8.0,24),('arrow',.885,-1,8.4,11)): c,a=on(f,sd,z); chalk(k,c,None,w,a)
p,t,q=at_(.035); tea(p[0]+q[0]*-7.5,p[1]+q[1]*-7.5,0,1.15,True,2200)
p,t,q=at_(.42); boat_(p[0]+q[0]*5,p[1]+q[1]*5,.9,1.,e=2200)
p,t,q=at_(.72); tea(p[0]+q[0]*11.05,p[1]+q[1]*11.05,1.56,.85)
p,t,q=at_(.985); boat_(p[0]-q[0]*4.8,p[1]-q[1]*4.8,2.4,1.1)
# ---- the hall
flatp(s,X0,X1,Y0,Y1,0,'pool','floor','tile',40)
fx=lambda X:SP_+(ZT-SP_)*np.sqrt(np.clip(1-((((X-X0)%BX)-BX/2)/(BX/2))**2,0,1)); fy=lambda Y:SP_+(ZT-SP_)*np.sqrt(np.clip(1-((((Y-Y0)%BY)-BY/2)/(BY/2))**2,0,1))
for i in range(6):
    for j in range(4):
        a=(1-np.cos(np.linspace(0,math.pi,17)))/2; b=(1-np.cos(np.linspace(0,math.pi,17)))/2; X,Y=np.meshgrid(X0+BX*(i+a),Y0+BY*(j+b),indexing='ij'); u,w=np.abs(a*2-1),np.abs(b*2-1); Zx=SP_+(ZT-SP_)*np.sqrt(np.clip(1-u**2,0,1)); Zy=SP_+(ZT-SP_)*np.sqrt(np.clip(1-w**2,0,1)); Z=np.maximum(Zx[:,None],Zy[None,:]); v,fc=grid(np.stack([X,Y,Z],-1)); o=mesh('gv',v,fc,None,True); sum(p.normal.z for p in o.data.polygons)>0 and o.data.flip_normals(); s.add(o,'sewerd',None,'far')
for x in PX:
    for y in PY: s.box((x,y,SP_/2+1),(10,10,SP_+2),'sewer','prop',.4); s.box((x,y,1.5),(14,14,3),'concr','prop',.6); s.box((x,y,SP_-1.1),(12.6,12.6,2.2),'concr',None,.5)
for x in(X0,X1):
    for y in PY: s.box((x-math.copysign(1.6,x),y,SP_/2),(3.2,10,SP_),'sewer','prop',.3); s.box((x-math.copysign(2,x),y,SP_-1.1),(4.4,12.6,2.2),'concr',None,.4)
for y in(Y0,Y1):
    for x in PX: s.box((x,y-math.copysign(1.6,y),SP_/2),(10,3.2,SP_),'sewer','prop',.3); s.box((x,y-math.copysign(2,y),SP_-1.1),(12.6,4.4,2.2),'concr',None,.4)
RATX,WARMX=-40,120       # the rat's pipe in the south wall, the warm shaft behind the north wall
wall((X1,Y0),(X1,Y1),[(-122-Y0,TW,TS)],0,ZT+2,'sewer',(-1,0,0)); wall((X0,Y0),(X0,Y1),[(-112-Y0,16,None,15.9)],0,ZT+2,'sewer',(1,0,0)); wall((X0,Y0),(X1,Y0),[(RATX-X0,7.5,None,7.4),(120-X0,9,None,30)],0,ZT+2,'sewer',(0,1,0)); wall((X0,Y1),(X1,Y1),[(WARMX-X0,13,12)],0,ZT+2,'sewer',(0,-1,0))
side((120,Y0,30),'-y',26,9,'ringc'); s.meta['fall']=[120,24,-(Y0+3),5,0]
s.tube([(X0+2,Y0+4,46),(X1-2,Y0+4,46)],1.5,'iron',res=8); [s.box((x,Y0+2.2,46),(1.2,4.4,4.4),'iron',None,.1) for x in range(-220,240,40)]
# a level mark on every pillar: so high has the water stood
for x in PX:
    for y in PY: s.box((x,y,7.2),(10.12,10.12,.5),'slime',None,0)
# ---- where the lost things live: a dry place with a ramp, boards on the floor, jam jars, a muffin
CX,CY,CZ=-200,127,5
s.box((CX,CY,CZ/2),(74,80,CZ),'sewerd','prop',.5); s.box((CX,CY,CZ+.1),(75,81,1.0),'concr','tile',.35); CZ+=.6
for q in range(9): s.box((CX-26+q*6.6,CY+4,CZ+.25),(6.2,58+4*math.sin(q*2.1),.5),'timber','wood',.12,(0,0,.012*math.sin(q*3)))
CZ+=.5
def ramp(x,y,w,l,yaw):   # an old board that leads up
    C_,S__=math.cos(yaw),math.sin(yaw); P=lambda a,b,c:(x+a*C_-b*S__,y+a*S__+b*C_,c); h=CZ-.35; v=[P(0,-w/2,h),P(0,w/2,h),P(l,w/2,.05),P(l,-w/2,.05),P(0,-w/2,h-.8),P(0,w/2,h-.8),P(l,w/2,-.6),P(l,-w/2,-.6)]; o=mesh('rp',v,[(0,1,2,3),(4,7,6,5),(0,3,7,4),(1,5,6,2),(0,4,5,1),(3,2,6,7)],None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); s.add(o,'timber','wood'); [s.add(face(mesh('cl',[P(l*e,-w/2+.3,h+(.05-h)*e+.28),P(l*e,w/2-.3,h+(.05-h)*e+.28),P(l*e+.7,w/2-.3,h+(.05-h)*(e+.7/l)+.2),P(l*e+.7,-w/2+.3,h+(.05-h)*(e+.7/l)+.2)],[(0,1,2,3)],None,False),(0,0,1)),'pine',None) for e in np.arange(.12,.95,.14)]
ramp(CX+36.5,CY-14,16,26,0); ramp(CX+4,CY-39.5,14,24,-math.pi/2)
MUF=(CX-12,CY+8)
def muffin(x,y,z,k=1.):
    n=26; P=[]
    for z_,q in((0,3.0),(.2,3.2),(3.6,4.3),(3.7,4.2)): P.append([(x+k*(q+.16*(1 if i%2 else -1))*math.cos(t),y+k*(q+.16*(1 if i%2 else -1))*math.sin(t),z+z_*k) for i,t in enumerate(np.linspace(0,2*np.pi,n*2,endpoint=False))])
    v,f=grid(np.array(P),True); o=mesh('mf',v,f,None,False); p=o.data.polygons[4]; p.normal.dot(p.center-Vector((x,y,p.center.z)))<0 and o.data.flip_normals(); s.add(o,'xred','prop'); s.lathe((x,y,z),[(0,5.6*k),(1.4*k,5.5*k),(2.9*k,5.0*k),(4.3*k,4.4*k),(4.7*k,3.9*k),(4.3*k,3.5*k),(3.6*k,3.5*k)][::-1],'crust','prop',36)
    rr_=np.random.RandomState(3)
    for i in range(26): t=rr_.uniform(0,6.28); q=rr_.uniform(.8,4.0); zz=5.55-(q/4.5)**2*1.15; s.box((x+k*q*math.cos(t),y+k*q*math.sin(t),z+zz*k),(.62*k,.17*k,.17*k),('pinr','duck','xblue','xgreen','cream')[i%5],None,.05,(0,rr_.uniform(-.3,.3),rr_.uniform(0,3)))
M('crust','plaster','#a4672f',.85,0,20,'#8a5628'); muffin(*MUF,CZ,1.15); s.meta['muffin']=[MUF[0],round(CZ+5.6*1.15,2),-MUF[1]]
for x,y,k in((CX-30,CY+30,1.2),(CX-4,CY+33,1.0),(CX+24,CY+28,1.15),(CX-31,CY-8,1.0),(CX+28,CY-32,.95),(CX-24,CY-33,1.1)): tea(x,y,CZ,k,True,1900)
# bunting made of odd bits, from the wall to a lolly stick
def bunting(a,b,sag=4.,n=11):
    A,B=np.array(a,float),np.array(b,float); P=[A+(B-A)*t-np.array([0,0,sag*4*t*(1-t)]) for t in np.linspace(0,1,24)]; s.tube([tuple(p) for p in P],.10,'cream',res=4); d=(B-A)/np.linalg.norm(B-A)
    for i in range(1,n): p=A+(B-A)*i/n-np.array([0,0,sag*4*i/n*(1-i/n)]); thin(s,[tuple(p-d*1.25),tuple(p+d*1.25),tuple(p-np.array([0,0,3.0+.4*math.sin(i*2)]))],('xred','duck','xblue','cream','xgreen')[i%5],.08)
s.cyl((CX+30,CY+20,CZ+9),.45,18,'pine','Z','prop',12,.1); s.cyl((CX+30,CY-20,CZ+8),.45,16,'pine','Z','prop',12,.1); bunting((X0+.6,CY+34,24),(CX+30,CY+20,CZ+17.4),5); bunting((X0+.6,CY-22,24),(CX+30,CY-20,CZ+15.4),5); bunting((CX+30,CY+20,CZ+17.4),(CX+30,CY-20,CZ+15.4),3,9)
chalk('cake',(X0+.1,CY+12,22),(1,0),24); chalk('home',(CX-14,Y1-.1,21),(0,-1),20); chalk('nights',(CX+16,Y1-.1,19),(0,-1),13); chalk('monster',(X0+.1,18,14),(1,0),44)
# their things: a sardine tin for a bed, a cotton reel for a table, half a matchbox
s.box((CX+16,CY+34,CZ+1.4),(15,9,2.8),'steel','prop',.6); s.box((CX+16,CY+34,CZ+2.6),(13.6,7.8,1.2),'cushion',None,.5); s.box((CX+20.5,CY+34,CZ+3.4),(3.4,6.6,1.5),'cream',None,.6)
for z_,q in((.4,3.),(4.6,3.)): s.cyl((CX-28,CY+18,CZ+z_),q,.8,'pine','Z','prop',26,.15)
s.cyl((CX-28,CY+18,CZ+2.5),1.9,3.6,'xblue','Z','prop',22,.1); s.lathe((CX-28,CY+18,CZ+5),[(0,.1),(1.1,.1),(1.4,1.5),(1.3,1.5),(1.0,.3),(0,.3)],'cream',None,20)
light("AREA",(0,0,52),110000,(.24,.36,.80),300,(0,0,0))      # hardly anything: what an eye makes out when every light is out
# ---- the wheel that opens the gate stands in the bay next to the pipe (the page has the wheel and the gate): a round floor of iron
WX,WY=-200,-28; s.cyl((WX,WY,.5),25,1.0,'iron','Z','tile',48,.3); s.skirt((WX,WY),(50,50),.9,0,'tile') if False else None; s.lathe((WX,WY,0),[(27.5,.0),(25.2,1.0)],'concr','tile',48); s.cyl((WX,WY,2),4.2,3,'concr','Z','prop',28,.4); s.meta['wheel']=[WX,1.0,-WY]; tea(WX-34,WY+31,0,1.1,True,4600); tea(X0+7,-88,0,1.15,True,5200); tea(X0+8,-138,0,1.0,True,5200); tea(-168,-54,0,1.,False,4200)
[s.box((X0+2.4,-112+q*19.4,24),(3.2,3.4,48),'iron','prop',.3) for q in(1,-1)]; s.box((X0+2.8,-112,49),(4.4,44,4),'iron',None,.3)     # what the gate runs in
# ---- tea lights on the water, and what the rain has carried down here
for x,y,rz,k in((196,-84,.4,1.),(118,-128,2.2,1.1),(66,-30,-.5,1.),(-22,28,.9,1.05),(-104,-60,1.7,1.),(30,128,-.2,1.),(196,100,2.6,1.),(-152,-84,.6,1.05),(128,44,1.9,1.),(-92,112,-1.1,1.),(-60,-140,2.0,1.)): boat_(x,y,rz,k,e=15000)
for x,y,rz,k in((214,-20,1.2,.9),(150,140,.2,.8),(-20,-100,.8,.8),(-116,150,.3,.85)): boat_(x,y,rz,k,e=0)
for x,y,k in((210,-150,'can'),(-70,-60,'ball'),(40,60,'cork'),(86,-90,'ball'),(-108,20,'cork'),(154,20,'cork'),(20,-150,'can'),(-130,-150,'ball')): s.prop(k,x,y,0,r.uniform(0,6))
lost(s,(PX[4]-5.1,PY[0]+.4,13),math.pi,8); lost(s,(PX[1]+.3,PY[2]-5.1,14),-math.pi/2,8)
def heap(x,y,R_,n,seed):    # leaves, sticks and corks where the water leaves them
    q=np.random.RandomState(seed); P=[(x+R_*math.sqrt(q.rand())*math.cos(t),y+R_*.6*math.sqrt(q.rand())*math.sin(t),q.uniform(.1,1.2)) for t in q.uniform(0,6.28,n)]; leaves(s,P[::2],'aut1',(.8,1.5),seed,tilt=.5); leaves(s,P[1::2],'aut0',(.8,1.5),seed+1,tilt=.5); [s.tube([(x+q.uniform(-R_,R_),y+q.uniform(-R_,R_)*.5,.5),(x+q.uniform(-R_,R_),y+q.uniform(-R_,R_)*.5,1.6)],.22,'barkt',res=5) for _ in range(5)]
for i,(x,y,R_) in enumerate(((226,-156,10),(-226,-156,9),(226,156,11),(88,-158,8),(PX1-9,PY1-9,9),(-72,158,8))): heap(x,y,R_,90,i+5)
q=np.random.RandomState(4); leaves(s,[(q.uniform(X0+8,X1-8),q.uniform(Y0+8,Y1-8),.07) for _ in range(300)],'aut1',(.8,1.4),4,tilt=.05); leaves(s,[(q.uniform(PX0+6,PX1-6),q.uniform(PY0+6,PY1-6),.07) for _ in range(60)],'aut0',(.8,1.4),6,tilt=.05)
# ---- the rat's pipe, and what it has put by
side((RATX,Y0,7.4),'-y',34,7.5,'ringc',None); RY1,RY0=Y0-34,Y0-82; wall((RATX-32,RY1),(RATX+32,RY1),[(32,7.5,None,7.4)],0,26,'sewer',(0,-1,0)); wall((RATX-32,RY0),(RATX+32,RY0),[],0,26,'sewer',(0,1,0)); wall((RATX-32,RY0),(RATX-32,RY1),[],0,26,'sewer',(1,0,0)); wall((RATX+32,RY0),(RATX+32,RY1),[],0,26,'sewer',(-1,0,0)); flatp(s,RATX-32,RATX+32,RY0,RY1,0,'pool','floor','tile',10); vault(RATX-32,RATX+32,RY0,RY1,20,5,lambda X,Y:14+12*np.sqrt(np.clip(1-((X-RATX)/32)**2,0,1)),'sewerd')
tea(RATX+20,RY0+10,0,1.1,True,1500); s.meta['hoard']=[RATX,0,-(RY0+14)]
for i,(dx,dy,z,q) in enumerate(((-16,12,0,5.2),(-9,8,0,4.2),(-21,20,0,4.),(-14,10,4.4,3.6))): s.lathe((RATX+dx,RY0+dy,z),[(0,0),(q*.86,0),(q,.7),(q,1.4),(q*.9,1.9),(0,2.0)],('cream','xred','duck','xblue')[i],'prop',26); [s.cyl((RATX+dx+math.cos(a)*q*.28,RY0+dy+math.sin(a)*q*.28,z+2.0),q*.09,.12,'black','Z',None,10,0) for a in(.8,2.4,3.9,5.5)]      # buttons
s.box((RATX+4,RY0+9,3),(9,2.4,6),'steel','prop',.5,(0,-.25,.5)); s.cyl((RATX-24,RY1-9,2.2),1.7,9,'xgreen','X','prop',20,.3); s.tube([(RATX+8,RY0+18,.4),(RATX+13,RY0+22,.4),(RATX+18,RY0+20,.4),(RATX+16,RY0+15,.4)],.3,'brass',True,res=6)
# ---- the warm shaft: a grating in the floor, air that rises, daylight's last bit far above, and a shelf half-way up
SX0,SX1,SY0,SY1,SZ=WARMX-27,WARMX+27,Y1+6,Y1+60,150; it2=None
for sg in(1,-1): s.box((WARMX+sg*14.5,Y1+3,ZT/2),(3,6.6,ZT),'sewerd','prop',0)
wall((SX0,SY0),(SX1,SY0),[(27,13,12)],0,SZ,'brickw',(0,1,0)); wall((SX0,SY1),(SX1,SY1),[],0,SZ,'brickw',(0,-1,0)); wall((SX0,SY0),(SX0,SY1),[],0,SZ,'brickw',(1,0,0)); wall((SX1,SY0),(SX1,SY1),[],0,SZ,'brickw',(-1,0,0))
hull_=[(-13,0),(-13,6),(-13,12)]+[(-13*math.cos(t),12+13*math.sin(t)) for t in np.linspace(0,math.pi,14)[1:-1]]+[(13,12),(13,6),(13,0)]; v,f=grid(np.array([[(WARMX+a,y,b) for a,b in hull_] for y in(Y1-.2,SY0+.2)])); o=mesh('th',v,f,None,True); o.data.polygons[0].normal.dot(Vector((1,0,0)))<0 and o.data.flip_normals(); s.add(o,'sewer','prop')
flatp(s,WARMX-13.2,WARMX+13.2,Y1-.1,SY0+.1,.04,'wetc','near','tile',4); s.box((WARMX,(SY0+SY1)/2,.3),(54,54,1.0),'concr','tile',0)
VC=(WARMX,(SY0+SY1)/2+2); lampm(s,'hearth','#ff7a30',2.2,1.4); s.box((*VC,.86),(30,30,.1),'hearth',None,0,lm='none'); [s.box((VC[0]-14+q*2.8,VC[1],1.05),(1.0,30,.5),'iron',None,.1) for q in range(11)]; [s.box((VC[0],VC[1]+q*14.6,1.05),(31,1.4,.6),'iron','tile',.1) for q in(-1,1)]; s.box((*VC,1.0),(30,30,.5),'iron','tile',0,lm='phys'); light('AREA',(*VC,1.6),9000,(1.,.42,.14),26,(*VC,40)); s.meta['warm']=[VC[0],1.2,-VC[1],14,SZ]
LZ=66; s.box((WARMX,SY1-6.5,LZ-1.4),(54,13,2.8),'concr','tile',.4); s.meta['shelf']=[WARMX,LZ,-(SY1-7)]; tea(WARMX-19,SY1-7,LZ,1.1,True,1700)
[s.box((SX0+2+q*4.2,(SY0+SY1)/2,SZ+1),(1.6,54,2),'iron',None,0,lm='far') for q in range(13)]; light('AREA',(WARMX,(SY0+SY1)/2,SZ+12),36000,(.40,.46,.80),40,(WARMX,(SY0+SY1)/2,0))
# ---- the long pipe out: rings of concrete, a dark line where the water runs, and the mouths of others that join
ip=I_('pipe'); ip=[i for i in range(ip[0]-12,ip[-1]+1) if s.P[i][0]<X0+.6]; pipe(s,ip,16,'ringc',lm='far'); s.sweep(ip,lambda w:[(-3.4,.36),(3.4,.36)],'poolp',None,False,lm='far'); [s.sweep(ip,lambda w:[(q*3.4,.37),(q*5.2,.86)][::int(q)],'slime',None,False,lm='far') for q in(1,-1)]; a=np.linspace(-math.pi/2,1.5*math.pi,30,endpoint=False)
for q in range(30,len(ip)-3,60): s.sweep(ip[q:q+3],lambda w:[(15.84*math.cos(t),16+15.84*math.sin(t)-.12) for t in a[::-1]]+[(15.5*math.cos(t),16+15.5*math.sin(t)-.12) for t in a],'concr',None,True,lm='far')
S0=s.L[ip[0]]; pl=lambda d:min(ip,key=lambda i:abs(s.L[i]-S0-d))
for d in(150,330,520,700):      # a lamp in a cage here and there, long gone out but for these
    p=s.P[pl(d)]; q=s.R[pl(d)]; u=s.U[pl(d)]; sg=1 if int(d)%4 else -1; c=p+q*sg*12.4+u*24.6; lampm(s,'cage','#ffab4a',8,5); ball(s,tuple(c),1.2,'cage',n=12,lm='none'); s.glow(tuple(c),'#ffab4a',1.4,.8); light('POINT',tuple(p+q*sg*10+u*22),2600,(1.,.60,.24),1.)
e_=s.P[ip[-1]]; light('AREA',(e_[0]-2,e_[1],e_[2]+16),16000,(.20,.34,.90),28,(e_[0]+40,e_[1],e_[2]+12))       # night outside
s.meta.update(title='Storm drain',candle=1,tea=TEA,camp=[CX,round(CZ,2),-CY],rat=[RATX,0,-Y0],gate=[X0,0,112],inn=[IN[0],IN[2],-IN[1]],out=[OUT[0],-59.5,-OUT[1]],moonDir=[.2,-1,.1],fog=[.0025,.0045,.007,.0062],noend=1,walls=[-1040,480,-290,270,150])
if __name__=='__main__': main(s,(20,20,16),nearsize=int(os.environ.get('NEAR',2048)),floorsize=int(os.environ.get('FLOOR',2048)),farsize=int(os.environ.get('FAR',2048)))
