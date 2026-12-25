# What the four places of the holiday share: things turned on a lathe that lies down, pictures in the air, suitcases, walls with holes, ropes, dye on snow, people asleep.
from farkit import *
from functools import partial
sheet_of('holiday')
SPK=dict(near='near')
M('dark','paint','#1d2127',.6,0,20); M('gum','rubber','#1b1c1f',.8,0,8); M('steelb','plain','#aab2ba',.30,1,16); M('alu','plain','#b9bfc6',.26,.9,16); M('linen','fabric','#efe9dc',.95,0,12); M('navyc','fabric','#22345a',.95,0,12); M('redc','fabric','#a8322a',.95,0,12); M('skinp','paint','#e0a888',.6,0,16); M('rope','fabric','#d8c49a',.95,0,3)
CASE=['#b3312a','#2a6fa8','#2f8a5e','#e0a024','#6a4a9a','#2c2f36','#d87aa0','#7a4a2a']
for k_,c_ in enumerate(CASE): M(f'cs{k_}','plastic' if k_!=7 else 'paint',c_,.34 if k_!=7 else .6,0,14)
def out_(o):      # faces outwards, whichever way round they were made
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def rev(s,c,ax,prof,m,n=24,col=None,lm='near',scale=(1,1),rz=0,tilt=None):
    """turned on a lathe that lies along x or y (or stands): prof is (how far along, how thick). tilt: a rotation (radians about x,y,z) put on top"""
    P=np.array([[(a,r*math.cos(t)*scale[0],r*math.sin(t)*scale[1]) for t in np.linspace(0,2*math.pi,n,endpoint=False)] for a,r in prof]); P=P if ax=='x' else P[...,[1,0,2]] if ax=='y' else P[...,[1,2,0]]
    k=len(prof); V_=P.reshape(-1,3); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]
    ir={'x':0,'y':1,'z':2}[ax]; o=mesh('rv',[tuple(q) for q in V_],F,None,True); rad=lambda p:np.array(p.center)*np.array([q!=ir for q in range(3)]); big=max(o.data.polygons,key=lambda p:np.linalg.norm(rad(p)))
    if np.dot(rad(big),np.array(big.normal))<0: o.data.flip_normals()
    if hasattr(o.data,'shade_smooth_by_angle'): o.data.shade_smooth_by_angle(angle=.7)
    o.location=c; o.rotation_euler=tilt or (0,0,rz); bpy.context.view_layer.update(); return s.add(o,m,col,lm)
def pic(s,P,k,m='pa',lm='near'): return quad(s,P,m,lm,s.ART[k])
def face(s,c,w,h,rz,k,m='pa',tilt=0.,lm='near'):      # a picture hanging in the air, seen from the side rz points to (0: +x)
    C,S_=math.cos(rz),math.sin(rz); q=lambda a,b:(c[0]-S_*a-C*math.sin(tilt)*b,c[1]+C*a-S_*math.sin(tilt)*b,c[2]+math.cos(tilt)*b); return pic(s,[q(-w/2,-h/2),q(w/2,-h/2),q(w/2,h/2),q(-w/2,h/2)],k,m,lm)
def flatpic(s,x,y,z,w,h,rz,k,m='pa',lm='near'):       # lying, its upper edge towards rz+90 degrees
    C,S_=math.cos(rz),math.sin(rz); q=lambda a,b:(x+a*C-b*S_,y+a*S_+b*C,z); return pic(s,[q(-w/2,-h/2),q(w/2,-h/2),q(w/2,h/2),q(-w/2,h/2)],k,m,lm)
def signbox(s,c,w,h,rz,k,m='pl',t=1.6,back=True,frame='dark'):
    s.box(c,(t,w+.8,h+.8),frame,'prop',.2,(0,0,rz)); d=(t/2+.06); C,S_=math.cos(rz),math.sin(rz); face(s,(c[0]+C*d,c[1]+S_*d,c[2]),w,h,rz,k,m); back and face(s,(c[0]-C*d,c[1]-S_*d,c[2]),w,h,rz+math.pi,k,m)
def case_(s,x,y,z,d,rz,k,col='prop',lm='near',pitch=0):       # a suitcase lying (flat) or standing: d along, across, high
    C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,z+c); l,w,h=d; m=f'cs{k%8}'; s.box(P(0,0,h/2),d,m,col,.8,(0,0,rz),lm); L=max(l,w,h)
    if k%8!=7: [s.box(P(e*l,0,h/2),(l*.05,w+.3,h+.16),m,None,.12,(0,0,rz),lm) for e in(-.30,-.1,.1,.30)]
    else: [s.box(P(e*l,0,h/2),(l*.09,w+.3,h+.16),'mwood',None,.12,(0,0,rz),lm) for e in(-.27,.27)]
    s.box(P(0,0,h/2),(l+.24,w+.24,.36) if h<=w else (l+.24,.36,h+.24),'dark',None,.05,(0,0,rz),lm)
    if h<=w: s.tube([P(-l*.13,w/2,h/2),P(-l*.13,w/2+1.1,h/2),P(l*.13,w/2+1.1,h/2),P(l*.13,w/2,h/2)],.28,'dark',False,None,5,lm)
    else: s.tube([P(-l*.13,0,h),P(-l*.13,0,h+1.1),P(l*.13,0,h+1.1),P(l*.13,0,h)],.28,'dark',False,None,5,lm)
def wall(s,ax,at,a0,a1,holes,lo,hi,top,th=3.,z0=0,lm='far',col='prop'):
    """a wall with holes: ax 0 runs along y, 1 along x. (u0,u1,z0,z1) are the holes; lo, hi: the material on the low and the high side"""
    def put(u0,u1,za,zb):
        if u1-u0<.05 or zb-za<.05: return
        for m,off in((lo,-th/4),(hi,th/4)):
            if m: c=(at+off,(u0+u1)/2,(za+zb)/2); d=(th/2,u1-u0,zb-za); s.box(c if ax==0 else (c[1],c[0],c[2]),d if ax==0 else (d[1],d[0],d[2]),m,col,0,lm=lm)
    u=a0
    for p,q,za,zb in sorted(holes): put(u,p,z0,top); put(p,q,z0,za); put(p,q,zb,top); u=q
    put(u,a1,z0,top)
def floor_(s,a,b,c,d,z,m,surf,n=12,lm='floor',thick=3):
    s.sheet(*np.meshgrid(np.linspace(a,b,n),np.linspace(c,d,n),indexing='ij'),np.full((n,n),float(z)),m,None,lm); s.box(((a+b)/2,(c+d)/2,z-thick/2),(b-a,d-c,thick),None,surf,0,lm='phys')
def pillow(s,x,y,z,l,w,h,rz,m='linen',col='cloth',tilt=(0,0)):
    n=11; u=np.linspace(-1,1,n); U,V=np.meshgrid(u,u,indexing='ij'); f=(1-U**4)*(1-V**4); e=1-.10*(U**2*V**2); C,S_=math.cos(rz),math.sin(rz); A,B=U*l/2*e,V*w/2*e
    for sg in(1,-1):
        Z=z+h*(.5+sg*.5*f**.55)+A*tilt[0]+B*tilt[1]; X,Y=x+A*C-B*S_,y+A*S_+B*C; o=s.sheet(X if sg>0 else X[::-1],Y if sg>0 else Y[::-1],Z if sg>0 else Z[::-1],m,col if sg>0 else None)
def rope(s,a,b,sag,r,m='rope',lm='near',n=14): a,b=np.array(a,float),np.array(b,float); s.tube([tuple(a+(b-a)*t-np.array([0,0,sag*4*t*(1-t)])) for t in np.linspace(0,1,n)],r,m,False,None,6,lm)
def head(s,x,y,z,r,rz,hair,lm='near',cap=None):     # somebody asleep: only the head shows. rz: where the top of the head points
    C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+(a*C-b*S_)*r,y+(a*S_+b*C)*r,z+c*r); ball(s,P(0,0,0),r,'skinp',(1.08,.9,.95),'prop'); ball(s,P(.28,0,-.10),r*1.0,hair,(1.0,1.04,1.0)); ball(s,P(-.42,0,.92),r*.19,'skinp',(1.2,.9,1),n=10); [ball(s,P(0,q*.86,.1),r*.2,'skinp',(1,.6,1),n=10) for q in(1,-1)]
    for q in(1,-1): s.tube([P(-.02+.06*math.sin(t*math.pi),q*.34+(t-.5)*.30,.90-abs(t-.5)*.10) for t in np.linspace(0,1,6)],r*.035,'dark',False,None,4)
class Land:
    """ground that meets the road everywhere: at the road it has the road's height and bank, between it lies like a cloth pulled over what is fixed. fix: (x,y,z,r) flat spots; use: which samples of the course lie on the ground"""
    def __init__(L,s,x0,x1,y0,y1,step,use,fix=(),rough=1.,seed=1,sink=.22,wide=4.6,hold=()):
        L.b=(x0,x1,y0,y1); L.c=step; nx=int(round((x1-x0)/step))+1; ny=int(round((y1-y0)/step))+1; L.x=np.linspace(x0,x1,nx); L.y=np.linspace(y0,y1,ny); X,Y=np.meshgrid(L.x,L.y,indexing='ij'); ii=np.array([i for i in range(len(s.P)) if use(i)]); P=s.P[ii]; R=s.R[ii]; W=s.Wd[ii]/2; D_=np.full(X.shape,1e9); N=np.zeros(X.shape,int)
        for a in range(0,len(ii),64):
            d=np.hypot(X[...,None]-P[a:a+64,0],Y[...,None]-P[a:a+64,1])-W[a:a+64]; k=d.argmin(-1); m=np.take_along_axis(d,k[...,None],-1)[...,0]; b=m<D_; D_[b]=m[b]; N[b]=k[b]+a
        q=P[N]; r=R[N]; h=np.hypot(r[...,0],r[...,1]); off=((X-q[...,0])*r[...,0]+(Y-q[...,1])*r[...,1])/h; lim=W[N]+wide; road=q[...,2]+np.clip(off,-lim,lim)*r[...,2]/h; F=D_<wide; Z=np.where(F,road,np.nan)
        for x,y,z,rr_ in fix: m=np.hypot(X-x,Y-y)<rr_; m&=~F; Z[m]=z; F=F|m
        for f in hold: v,m=f(X,Y); m=m&~F; Z[m]=v[m]; F=F|m
        # a first guess from far neighbours, then relaxed until it hangs still
        g=np.where(F,Z,0); w=F.astype(float); G=np.where(F,Z,road.mean())
        for e in(48,24,12,6,3):
            a=g.copy(); c=w.copy()
            for ax in(0,1):
                k=np.ones(2*e+1); a=np.apply_along_axis(lambda v:np.convolve(v,k,'same'),ax,a); c=np.apply_along_axis(lambda v:np.convolve(v,k,'same'),ax,c)
            G=np.where(c>0,a/np.maximum(c,1e-9),G)
        G=np.where(F,Z,G)
        for _ in range(1400): p=np.pad(G,1,'edge'); G=np.where(F,Z,(p[2:,1:-1]+p[:-2,1:-1]+p[1:-1,2:]+p[1:-1,:-2])/4)
        rd=np.random.RandomState(seed); far=np.clip((D_-wide)/26,0,1)**1.5
        def noise(k): n=rd.rand(int(nx*step/k)+3,int(ny*step/k)+3); u=(X-x0)/k; v=(Y-y0)/k; i=u.astype(int); j=v.astype(int); a=u-i; b=v-j; a=a*a*(3-2*a); b=b*b*(3-2*b); return (n[i,j]*(1-a)+n[i+1,j]*a)*(1-b)+(n[i,j+1]*(1-a)+n[i+1,j+1]*a)*b-.5
        L.far=far; L.D=D_; L.Z=G+far*rough*(9*noise(46)+3.4*noise(17)+.9*noise(7)); L.Z=L.Z-sink*np.clip((wide-D_)/1.6,0,1); L.X,L.Y=X,Y
    def at(L,x,y):
        u=min(max((x-L.b[0])/L.c,0),len(L.x)-1.001); v=min(max((y-L.b[2])/L.c,0),len(L.y)-1.001); i,j=int(u),int(v); a,b=u-i,v-j; Z=L.Z; return float((Z[i,j]*(1-a)+Z[i+1,j]*a)*(1-b)+(Z[i,j+1]*(1-a)+Z[i+1,j+1]*a)*b)
    def lay(L,s,m,surf,cut=None,lm='floor',pick=None):
        """the skin and the same thing solid. cut(x,y): true where there is none"""
        nx,ny=L.X.shape; ok=lambda i,j:not(cut and cut((L.x[i]+L.x[i+1])/2,(L.y[j]+L.y[j+1])/2)) and (not pick or pick((L.x[i]+L.x[i+1])/2,(L.y[j]+L.y[j+1])/2)); F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1) if ok(i,j)]; V_=[tuple(map(float,q)) for q in np.stack([L.X,L.Y,L.Z],-1).reshape(-1,3)]
        for q in(0,1):
            o=mesh('ld',V_,F,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free()
            if q==0 and lm=='floor':
                uv=o.data.uv_layers.new(name='uv0'); sc=MATS[m]['scale']; me=o.data
                for li in range(len(me.loops)): c=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=(c.x/sc,c.y/sc)
            s.add(o,m if q==0 else None,None if q==0 else surf,lm if q==0 else 'phys')
def path_(s,idx,m,surf,out=2.2,lm='near'): s.sweep(idx,lambda w:[(-w/2-out-3,-1.0),(-w/2-out,0),(-w/4,0),(w/4,0),(w/2+out,0),(w/2+out+3,-1.0)],m,surf,close=False,lm=lm)
