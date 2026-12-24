# What the three places of "Far from Home" share: each has a sheet of printed things of its own (bake/art_<room>.py), boxes with a window, road posts, packs of printed boxes.
from mapkit import *
def sheet_of(room):
    """the printed things of one room: public/tex/atlas_<room>_a.webp and bake/art_<room>.json"""
    Room.ART=dict(Room.ART,**json.load(open(f'/home/user/race/game/bake/art_{room}.json'))); t='atlas_'+room
    M('pa',t,'#ffffff',.55,0,1,'#8a7468'); M('pg',t,'#ffffff',.16,0,1,'#8a7468'); M('pl',t,'#ffffff',.5,0,1,'#8a7468',emit=1.25); M('ps',t,'#ffffff',.3,0,1,'#50586a',emit=2.0)
M('herring','herring','#ffffff',.34,0,46,'#7a4f2c',surf='wood'); M('dwood','wood','#4a2c1c',.36,0,30,'#3a2216'); M('mwood','wood','#8a5230',.38,0,30,'#6a3e24'); M('brassd','plain','#b8862e',.32,1,16)
def ball(s,c,q,m,sc=(1,1,1),col=None,n=20,lm='near',k=11): return s.lathe(c,[(q*math.sin(b),-q*math.cos(b)) for b in np.linspace(0,math.pi,k)],m,col,n,lm,sc)
def seat(s,x,y,z,rz): 
    C,Sn=math.cos(rz),math.sin(rz); return lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,z+c)
def packs(s,items,base='page',tex='pa',lm='near',col=None):
    """many printed boxes as one mesh: (centre, (depth, width, height), turn, front picture). The front looks along +x before turning; the other sides take a strip of the picture's edge."""
    V_=[];F=[];U=[];Mi=[]
    for (c,d,rz,k) in items:
        r=s.ART[k]; C,Sn=math.cos(rz),math.sin(rz); q=[(a*d[0]/2,b*d[1]/2,e*d[2]/2) for a in(-1,1) for b in(-1,1) for e in(-1,1)]; i=len(V_); V_+=[(c[0]+x*C-y*Sn,c[1]+x*Sn+y*C,c[2]+z) for x,y,z in q]; e0,e1=(r[0]+.012*r[2],r[1]+.5*r[3]),(r[0]+.5*r[2],r[1]+.012*r[3])
        for f,uv in(((4,6,7,5),((0,0),(1,0),(1,1),(0,1))),((0,1,3,2),None),((0,4,5,1),None),((2,3,7,6),None),((0,2,6,4),1),((1,5,7,3),1)):
            F.append([i+q for q in f]); U+=[(r[0]+a*r[2],r[1]+b*r[3]) for a,b in uv] if type(uv) is tuple else [(e1 if uv else e0)]*4
    o=mesh('packs',V_,F,None,False); l=o.data.uv_layers.new(name='uv0')
    for p in o.data.polygons:
        for j,li in enumerate(p.loop_indices): l.data[li].uv=U[p.index*4+j]
    s.add(o,tex,None,lm)
    if col:
        for (c,d,rz,k) in items: s.box(c,d,None,col,0,(0,0,rz),lm='phys')
    return o
def windowbox(s,c,d,rz,k,back='boxin',lean=0,lm='near'):
    """a carton with a window in the front (picture k is the whole front, the window is where the picture says: a hole from .07 to .93 across and .20 to .74 up). d=(depth,width,height), front +x"""
    P=seat(s,*c,rz); D_,W,Hh=d; r=s.ART[k]; u0,u1,v0,v1=.07,.93,.20,.74; R=(0,0,rz)
    q=lambda pts,m,uv=None: quad(s,[P(*p) for p in pts],m,lm,uv)
    x=D_/2; Y=lambda u:(u-.5)*W; Z=lambda v:v*Hh
    for a0,a1,b0,b1 in((0,1,0,v0),(0,1,v1,1),(0,u0,v0,v1),(u1,1,v0,v1)): q([(x,Y(a0),Z(b0)),(x,Y(a1),Z(b0)),(x,Y(a1),Z(b1)),(x,Y(a0),Z(b1))],'pg',[r[0]+a0*r[2],r[1]+b0*r[3],(a1-a0)*r[2],(b1-b0)*r[3]])
    e=[r[0]+.02*r[2],r[1]+.86*r[3],.03*r[2],.06*r[3]]
    q([(-x,W/2,0),(-x,-W/2,0),(-x,-W/2,Hh),(-x,W/2,Hh)],'pg',e); q([(-x,-W/2,0),(x,-W/2,0),(x,-W/2,Hh),(-x,-W/2,Hh)],'pg',e); q([(x,W/2,0),(-x,W/2,0),(-x,W/2,Hh),(x,W/2,Hh)],'pg',e); q([(-x,-W/2,Hh),(x,-W/2,Hh),(x,W/2,Hh),(-x,W/2,Hh)],'pg',e)
    b=s.ART[back]; zf=Z(v0); i=.15; q([(-x+i,-W/2+i,zf),(-x+i,W/2-i,zf),(-x+i,W/2-i,Hh),(-x+i,-W/2+i,Hh)],'pa',b); q([(-x,-W/2,zf),(x,-W/2,zf),(x,W/2,zf),(-x,W/2,zf)],'pa',[b[0],b[1],b[2],b[3]*.12])
    for sg in(1,-1): y=sg*(W/2-i); pts=[(-x,y,zf),(x,y,zf),(x,y,Hh),(-x,y,Hh)]; q(pts if sg<0 else [pts[1],pts[0],pts[3],pts[2]],'pa',[b[0]+.0*b[2],b[1],b[2]*.2,b[3]])
    s.box((P(0,0,Hh/2)),(D_,W,Hh),None,'prop',0,R,lm='phys'); return P
def bunting(s,a,b,sag,n,cols,size=5,lm='near'):
    """little flags on a string from a to b"""
    a,b=np.array(a,float),np.array(b,float); at=lambda t:a+(b-a)*t-np.array([0,0,sag*4*t*(1-t)]); s.tube([tuple(at(t)) for t in np.linspace(0,1,24)],.12,'page',False,None,4); d=(b-a)[:2]; d=d/np.linalg.norm(d)
    for i in range(n): p=at((i+.5)/n); w=size*.42; v=[(p[0]-d[0]*w,p[1]-d[1]*w,p[2]),(p[0]+d[0]*w,p[1]+d[1]*w,p[2]),(p[0]+.3*d[1],p[1]-.3*d[0],p[2]-size)]; o=mesh('fl',v+v,[(0,1,2),(5,4,3)],None,False); s.add(o,cols[i%len(cols)],None,lm)
def plush(s,x,y,z,k,c1,c2,rz,kind,lm='near',n=16):     # a sitting soft toy made of balls
    C,Sn=math.cos(rz),math.sin(rz); e=lambda a,b,c,ra,m,sx=1,sy=1,sz=1,q=n:s.lathe((x+(a*C-b*Sn)*k,y+(a*Sn+b*C)*k,z+c*k),[(ra*k*math.sin(t),-ra*k*math.cos(t)) for t in np.linspace(0,math.pi,10)],m,None,q,lm,(sx,sy,sz))
    e(0,0,2.6,2.7,c1,1,1,1.05,n+4); e(.9,0,2.5,2.1,c2); e(.2,0,6.6,2.3,c1,1,1,1,n+4); [e(2.4,q*1.7,1.0,1.15,c1,1.5) for q in(1,-1)]; [e(1.4,q*2.5,3.6,.95,c1,1,1,1.4) for q in(1,-1)]
    if kind=='bear': e(2.1,0,6.1,1.05,c2); [e(-.1,q*1.7,8.5,.85,c1) for q in(1,-1)]
    elif kind=='bunny': e(2.0,0,6.0,.9,c2); [e(-.2,q*.95,10.2,.75,c1,1,1,2.6) for q in(1,-1)]
    elif kind=='duck': e(2.5,0,6.1,.9,'tang',1.3,1.2,.5)
    elif kind=='lion':
        for q in range(9): a=q*2*math.pi/9; e(-.1,2.1*math.sin(a),6.6+2.1*math.cos(a),.95,c2,1,1,1,10)
        e(2.0,0,6.0,.95,'pl6')
    else: e(2.2,0,5.9,1.3,c2,1,1.3,.8); [e(1.3,q*1.0,8.5,.72,'pinw') for q in(1,-1)]
    if kind!='duck': e(3.0 if kind in('bear','bunny','lion') else 2.6,0,6.4,.34,'black',q=10)
    [e(2.05,q*.85,7.3,.32,'black',q=10) for q in(1,-1)] if kind!='frog' else [e(1.9,q*1.0,8.6,.32,'black',q=10) for q in(1,-1)]
for k_,c_ in enumerate(('#e88aa8','#8fc7e8','#c98d55','#f2d15a','#79c46a','#f3eadb','#a884d8','#8a5a3a')): M(f'pl{k_+1}','knit',c_,1,0,8)
def stock(s,rows,seed=5,tex='pa',keys=None,axis='x',face=-1):
    """printed boxes along shelves: rows of (u0,u1,v,z,depth,height). Along x they face -y (face=-1) or +y, along y they face +x or -x"""
    q=random.Random(seed); keys=keys or [k for k in s.ART if k.startswith('gb')]; items=[]; last=None
    for (u0,u1,v,z,dp,h) in rows:
        u=u0
        while True:
            k=q.choice([k for k in keys if k!=last]); last=k; r=s.ART[k]; hh=h*q.uniform(.72,.95); w=hh*r[2]/r[3]
            if w>h*1.35: hh*=h*1.35/w; w=h*1.35
            if u+w>u1: break
            d=dp*q.uniform(.55,.8); rz={('x',-1):-math.pi/2,('x',1):math.pi/2,('y',1):0,('y',-1):math.pi}[(axis,face)]; j=q.uniform(-.05,.05); n=2 if hh<h*.46 else 1; c=(u+w/2,v) if axis=='x' else (v,u+w/2)
            for m in range(n): items.append(((*c,z+hh*(m+.5)),(d,w,hh),rz+j,k))
            u+=w+q.uniform(.3,2.2)
    packs(s,items,tex=tex); return items
def filltext(s,txt,font,c,size,rz,m,deep=.3,lm='near',tilt=math.pi/2):
    """solid letters, standing up, read from the side rz points to (0: from -y)"""
    cu=D.curves.new('ntx','FONT'); cu.body=txt; cu.font=D.fonts.load(FD+font+'.ttf',check_existing=True); cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=deep; cu.resolution_u=3; o=D.objects.new('ntx',cu); s.s.collection.objects.link(o); o.location=c; o.rotation_euler=Euler((tilt,0,rz)); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); mw=o.matrix_world.copy(); D.objects.remove(o); q=D.objects.new('nt',me); s.s.collection.objects.link(q); q.matrix_world=mw; bpy.context.view_layer.update(); return s.add(q,m,None,lm)
def strip(s,pts,w,m,z=.03,lm='near',cyc=False):    # a painted line on something level
    n=len(pts); P=[]
    for i,p in enumerate(pts): a=pts[(i-1)%n if cyc else max(0,i-1)]; b=pts[(i+1)%n if cyc else min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; l=math.hypot(dx,dy) or 1; h=(p[2] if len(p)>2 else 0)+z; P.append([(p[0]-dy/l*w/2,p[1]+dx/l*w/2,h),(p[0]+dy/l*w/2,p[1]-dx/l*w/2,h)])
    if cyc: P.append(P[0])
    v,f=grid(np.array(P)); o=mesh('stp',v,f,None,False)
    if sum(p.normal.z for p in o.data.polygons)<0: o.data.flip_normals()      # whichever way round it was drawn
    return s.add(o,m,None,lm)
def spot_(s,p,e,c,to,size=.9,blend=.6,r=2): l=light('SPOT',p,e,c,r,to); l.data.spot_size=size; l.data.spot_blend=blend; return l
def smooth(P,n=6):
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for i in range(1,len(Q)-2):
        for k in range(n): t=k/n; a,b,c,d=Q[i-1:i+3]; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return out+[P[-1]]
def limb(s,pts,rad,m,n=10,sub=5,up=(0,0,1),lm='near',col=None,cap=True):
    """something round that gets thicker and thinner along its way; rad: a number or (sideways, upwards) for each point"""
    P=smooth(pts,sub); R_=smooth([r if isinstance(r,(tuple,list)) else (r,r) for r in rad],sub); k=len(P); V_=[]; F=[]; u0=np.array(up,float)
    if cap:
        t0=P[1]-P[0]; t0/=np.linalg.norm(t0); t1=P[-1]-P[-2]; t1/=np.linalg.norm(t1); r0,r1=min(R_[0]),min(R_[-1]); P=[P[0]-t0*r0*.62,P[0]-t0*r0*.36]+P+[P[-1]+t1*r1*.36,P[-1]+t1*r1*.62]; R_=[R_[0]*.42,R_[0]*.80]+R_+[R_[-1]*.80,R_[-1]*.42]; k=len(P)
    for i,p in enumerate(P):
        t=P[min(k-1,i+1)]-P[max(0,i-1)]; t/=np.linalg.norm(t); a=np.cross(t,u0); la=np.linalg.norm(a); a=a/la if la>1e-3 else np.array([1.,0,0]); b=np.cross(a,t); V_+=[tuple(p+a*R_[i][0]*math.cos(q)+b*R_[i][1]*math.sin(q)) for q in np.linspace(0,2*math.pi,n,endpoint=False)]
    for i in range(k-1): F+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)[::-1] for j in range(n)]
    F+=[tuple(range(n)),tuple(range((k-1)*n,k*n))[::-1]]; o=mesh('lb',V_,F,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return s.add(o,m,col,lm)
def loft(s,secs,m,lm='near',col=None,smoothed=True,cyc=True):
    """a skin over closed outlines with the same number of points"""
    n=len(secs[0]); V_=[tuple(p) for q in secs for p in q]; F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(secs)-1) for j in range(n)]+[tuple(range(n)),tuple(range((len(secs)-1)*n,len(secs)*n))[::-1]]
    o=mesh('lf',V_,F,None,smoothed); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    if smoothed and hasattr(o.data,'shade_smooth_by_angle'): o.data.shade_smooth_by_angle(angle=.7)
    return s.add(o,m,col,lm)
def main(s,pano,**k):
    if os.environ.get('LOOK'): [look(s,f'/tmp/look_{s.name}_{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,pano,**k)
