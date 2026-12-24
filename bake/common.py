# Furniture and clutter used by more than one room.
from kit import *
Room.ART=json.load(open('/home/user/race/game/bake/art.json'))
M('needle','needle','#ffffff',.9,0,1,'#1f3d2c',alpha=1); M('bark','wood','#5a3d28',.9,0,18); M('gold','plain','#e0b04a',.28,1,16); M('glass','plain','#bcd6de',.05,0,16,glass=1); M('black','paint','#15161a',.5,0,24); M('red','paint','#b5382a',.5,0,24); M('green','paint','#2f6b4f',.5,0,24); M('blue','paint','#28587f',.5,0,24); M('cream','paint','#ece3cc',.6,0,24)
M('xred','plain','#b3261c',.18,.6,16); M('xblue','plain','#2a5da8',.18,.6,16); M('xgreen','plain','#2d7a4a',.18,.6,16); M('tang','paint','#e8842a',.6,0,24); M('knit_red','knit','#b5382a',1,0,7); M('knit_green','knit','#2f6b4f',1,0,7); M('knit_blue','knit','#28587f',1,0,7); M('curtain','fabric','#6d3f3a',.95,0,10)
M('checkfloor','check','#ffffff',.34,0,68,'#8b958f',surf='tile'); M('hexfloor','hex','#ffffff',.28,0,44,'#c8ccca',surf='tile'); M('walltile','wtile','#ffffff',.26,0,40,'#91b6b1'); M('ceramic','plain','#f1efe8',.10,0,16,'#eceae2'); M('carpet','fabric','#66788f',1,0,14,'#5b6b80',surf='rug'); M('quilt','quilt','#ffffff',1,0,46,'#8a6f5c'); M('sheet','fabric','#e6e8ea',1,0,14); M('worktop','stone','#cfc8bb',.32,0,44,'#a39c90'); M('cabinet','paint','#4d6f68',.42,0,24); M('water','plain','#7fa9b0',.03,0,16); M('towel','knit','#d98f7c',1,0,6); M('skyblue','paint','#7fb3cf',.4,0,24); M('duck','paint','#f2c21c',.3,0,24); M('orange','paint','#e8772c',.35,0,24); M('wallk','plaster','#c2a878',.92,0,40); M('wallb','plaster','#7d8fb0',.92,0,40); M('purple','paint','#6c4a86',.45,0,24)
def lamp_emis(s,name,col,e,emit): m=emis(name,col,e); m['k']=name; MATS[name]=dict(tex='plain',tint=col,rough=1,metal=0,scale=16,avg=col,emit=emit); s.bm[name]=m
SIZE=dict(block=(1.7,1.7,3.2),domino=(.3,.7,2.5),crayon=(5.3,.5,.9),marble=(.9,.9,1.7),ball=(1.4,1.4,2.7),coin=(1.4,1.4,.25),can=(2,2,5.8),cork=(.7,.7,2.4),duck=(2.6,2.2,4.4),sock=(1.7,1.7,3.2))
def clowns(s):    # where the clown boxes will stand (src/spots.json: distance along the course, side, and how far out if not beside the road); nothing else goes there
    P=[]
    for d,sd,*o in json.load(open('/home/user/race/game/src/spots.json'))[s.name]:
        j=int(np.searchsorted(s.L,d))%len(s.P)
        for g in((sd,) if sd else (1,-1)): p=s.P[j]+s.R[j]*g*(o[0] if o else s.Wd[j]/2+(3.2 if s.St[j] in('plastic','card') else 2.6)); P.append((p[0],p[1]))
    return P
def line(s,kind,t0,t1,n,off,**k):    # loose things beside the road; each stands on what is really under it (a rug, say) and clear of the furniture
    T=s.things(True); hx,hy,hz=SIZE[kind]; C=clowns(s)
    for i in range(n):
        j=s.at(t0+(t1-t0)*i/max(1,n-1)); yaw=math.atan2(s.T[j][1],s.T[j][0]); lo=s.Wd[j]/2+hy+.55; sg=1 if off>0 else -1
        for d in(0,.5,1,1.6,2.3,3,4,-.6,-1.2,-1.8,5,6):
            a=abs(off)+d
            if a<lo: continue
            p=s.P[j]+s.R[j]*sg*a; z=s.flat(T,p[0],p[1],p[2]+hz+1.4,hx+.1,hy+.1,yaw,.05)
            if z is None or abs(z-p[2])>1.2 or any(math.hypot(p[0]-a,p[1]-b)<4.4+max(hx,hy) for a,b in C) or not s.free(T,p[0],p[1],z+.06,z+hz,hx+.1,hy+.1,yaw): continue
            s.prop(kind,p[0],p[1],z,yaw,**k); break
        else: print('NO ROOM for',kind,i,'at s',round(s.L[j]),flush=True)
def shell(s,floor,wall='wall',skirt='white',ceil='ceil',win=(),door=(),skh=7):
    """floor, four walls with openings, skirting. win/door: (wall, a0, a1, z0, z1) with wall in +x -x +y -y"""
    x0,x1,y0,y1,h=s.B; n=24
    X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n),indexing='ij'); o=s.sheet(X,Y,X*0,floor,None,'floor'); s.box(((x0+x1)/2,(y0+y1)/2,-1.5),(x1-x0+8,y1-y0+8,3),'white',MATS[floor].get('surf','wood'),0,lm='phys')
    for w,(ax,at_,sg) in {'+x':(0,x1,1),'-x':(0,x0,-1),'+y':(1,y1,1),'-y':(1,y0,-1)}.items():
        a0,a1=(y0,y1) if ax==0 else (x0,x1); holes=sorted([q[1:] for q in list(win)+list(door) if q[0]==w]); t=3; 
        def put(u0,u1,z0,z1,m=wall,d=0,col='prop',lm='far'):
            if u1-u0<.01 or z1-z0<.01: return
            c=[at_+sg*(t/2)-sg*d,(u0+u1)/2]; sz=[t,u1-u0]; 
            if ax==1: c=c[::-1]; sz=sz[::-1]
            s.box((c[0],c[1],(z0+z1)/2),(sz[0],sz[1],z1-z0),m,col,0,lm=lm)
        u=a0-t
        for (p,q,z0,z1) in holes: put(u,p,0,h); put(p,q,0,z0); put(p,q,z1,h); u=q
        put(u,a1+t,0,h); u=a0
        for (p,q,z0,z1) in holes:
            if z0<skh: put(u,p,0,skh,skirt,1.0,None,'near'); u=q
        put(u,a1,0,skh,skirt,1.0,None,'near')
    if ceil: s.box(((x0+x1)/2,(y0+y1)/2,h+1),(x1-x0+6,y1-y0+6,2),ceil,None,0,lm='far')
def window(s,w,a0,a1,z0,z1,nx=3,nz=3,sill=5):
    x0,x1,y0,y1,h=s.B; ax=0 if 'x' in w else 1; at_={'+x':x1,'-x':x0,'+y':y1,'-y':y0}[w]; sg=1 if '+' in w else -1
    def b(u0,u1,v0,v1,d,off,m='white'):
        c=[at_+sg*off,(u0+u1)/2]; sz=[d,u1-u0]
        if ax==1: c=c[::-1]; sz=sz[::-1]
        s.box((c[0],c[1],(v0+v1)/2),(sz[0],sz[1],v1-v0),m,None,.2)
    f=2.2; b(a0-f,a0+.6,z0-f,z1+f,2,-.6); b(a1-.6,a1+f,z0-f,z1+f,2,-.6); b(a0-f,a1+f,z1-.6,z1+f+1,2,-.6); b(a0-f-1.5,a1+f+1.5,z0-f,z0+.4,sill,-sill/2+.6)
    for i in range(1,nx): u=a0+(a1-a0)*i/nx; b(u-.5,u+.5,z0,z1,1,1.6)
    for i in range(1,nz): v=z0+(z1-z0)*i/nz; b(a0,a1,v-.5,v+.5,1,1.6)
    P={'x':[(at_+sg*2.4,a0,z0),(at_+sg*2.4,a1,z0),(at_+sg*2.4,a1,z1),(at_+sg*2.4,a0,z1)],'y':[(a0,at_+sg*2.4,z0),(a1,at_+sg*2.4,z0),(a1,at_+sg*2.4,z1),(a0,at_+sg*2.4,z1)]}['x' if ax==0 else 'y']; m=emis('night','#3b5a92',.55); m['k']='nightsky'; MATS.setdefault('nightsky',dict(tex='plain',tint='#3b5a92',rough=1,metal=0,scale=60,avg='#3b5a92',emit=.5)); s.bm['nightsky']=m; o=mesh('sky',P,[(0,1,2,3)],None,False); o.visible_shadow=False; s.add(o,'nightsky',None,'none')
def curtain(s,x,y,w,z0,z1,m,axis='y',seed=1,n=70):
    u=np.linspace(0,1,n); v=np.linspace(0,1,10); U,V=np.meshgrid(u,v,indexing='ij'); d=np.sin(U*2*np.pi*6+seed)*(1.1+.7*V)+np.sin(U*17+seed)*.4; a=(U-.5)*w; X,Y=(x+d,y+a) if axis=='y' else (x+a,y+d); s.sheet(X,Y,z1+(z0-z1)*V,m,None,'near',.15)
def moon(s,look,dir_,e=3.4,col=(.52,.68,1.)): 
    o=light('SUN',(0,0,50),e,col,.010); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(dir_).normalized().to_track_quat('-Z','Y'); return o
def bulb(s,p,col,e,size=.6,glow=1.,lamp=True): 
    if lamp: light('POINT',p,e,rgb(col)[:3],size)
    s.glow(p,col,size,glow)
def frame(s,k,c,w,h,facing,m='walnut',lean=0):
    """a picture on a wall, facing +x -x +y -y"""
    rz={'+x':0,'-x':math.pi,'+y':math.pi/2,'-y':-math.pi/2}[facing]; s.artbox(c,(1.0,w,h),{'+x':s.ART[k]},m,None,(0,lean,rz),.05,lm='near'); d=Vector((math.cos(rz),math.sin(rz),0)); r=Vector((-d.y,d.x,0)); c=Vector(c)
    for sg in(1,-1): s.box(c+r*sg*(w/2+.5)+d*.3,(1.8,1.2,h+2.2),m,None,.15,(0,lean,rz)); s.box(c+Vector((0,0,sg*(h/2+.5)))+d*.3,(1.8,w,1.2),m,None,.15,(0,lean,rz))
def present(s,x,y,l,w,h,k,rz,rib='gold',z=0):
    s.artbox((x,y,z+h/2),(l,w,h),{'*':s.ART['wrap%d'%k]},'page','prop',(0,0,rz),.12); s.box((x,y,z+h/2),(l*.14,w+.08,h+.08),rib,None,0,(0,0,rz)); s.box((x,y,z+h/2),(l+.08,w*.14,h+.08),rib,None,0,(0,0,rz))
    for a in range(5): t=a*math.pi/5+rz; q=min(l,w)*.2; pts=[(x+math.cos(t)*q*math.cos(b),y+math.sin(t)*q*math.cos(b),z+h+.1+q*.55*abs(math.sin(b))) for b in np.linspace(0,2*math.pi,18,endpoint=False)]; s.tube(pts,.14,rib,True,res=4)
def bookrow(s,x0,y,z,L,depth=7,axis='y',face='+x',hmax=9):
    u=0; r=s.rng; ks=[k[4:] for k in s.ART if k.startswith('book')]
    while u<L-1.6:
        t=r.uniform(1.1,2.3); h=r.uniform(hmax*.72,hmax); d=r.uniform(depth*.8,depth); k=r.choice(ks); lean=0
        if r.random()<.07: u+=r.uniform(1,4); continue
        # stand it up: spine to the room, lettering running down
        c=(x0,y+u+t/2,z+h/2); o=box('bk',c,(d,t,h),None,None,0); me=o.data; me.materials.append(s.mat('page')); me.materials.append(s.mat('art')); uv=me.uv_layers.new(name='uv0'); R=s.ART['spine'+k]; fc=s.ART['book'+k]; q=(R[0]+.004,R[1]+R[3]*.4,.001,.002)
        for p in me.polygons:
            nn=p.normal; fx=1 if face=='+x' else -1
            for li in p.loop_indices:
                v=me.vertices[me.loops[li].vertex_index].co; a,b,e=v.x/d+.5,v.y/t+.5,v.z/h+.5
                if nn.x*fx>.5: p.material_index=1; uv.data[li].uv=(R[0]+(1-e)*R[2],R[1]+(b if fx>0 else 1-b)*R[3])
                elif abs(nn.y)>.5: p.material_index=1; uv.data[li].uv=(q[0],q[1])
                else: uv.data[li].uv=(a,b)
        bevel(o,.06,1); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None)); u+=t+.04
def gablecat(s,x,y,z,rz,m='cat',scale=1.): # curled up and asleep
    mb=D.metaballs.new('cat'); mb.resolution=.55*scale; mb.render_resolution=.55*scale; mb.threshold=.3; o=D.objects.new('cat',mb); s.s.collection.objects.link(o)
    def e(px,py,pz,sx,sy,sz,q=0): el=mb.elements.new(type='ELLIPSOID'); el.co=(px,py,pz); el.radius=2.; el.size_x,el.size_y,el.size_z=sx,sy,sz; el.rotation=Euler((0,0,q)).to_quaternion()
    for a in np.linspace(-.5,3.9,9): e(5.2*math.cos(a),5.2*math.sin(a),2.6+math.sin(a*1.1)*.5,2.2,2.6,2.0,a)
    e(5.6,-3.6,2.4,1.5,1.4,1.3); e(6.6,-4.9,2.0,.8,.7,.6); 
    for t in np.linspace(0,1,9): a=3.9+t*1.9; e(6.6*math.cos(a),6.6*math.sin(a),1.0,.7,.9,.6,a)
    bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); q=D.objects.new('cat',me); s.s.collection.objects.link(q); me.shade_smooth(); q.location=(x,y,z); q.rotation_euler=(0,0,rz); q.scale=(scale,)*3; bpy.context.view_layer.update(); s.add(q,m,'cloth','near')
    for sg in(1,-1):
        a=mesh('ear',[(0,-.7,0),(0,.7,0),(.5,0,0),(.1,0,1.5)],[(0,2,3),(2,1,3),(1,0,3)],None,False); a.location=Matrix.Rotation(rz,4,'Z')@Vector((5.3+sg*.75,-3.4+sg*.5,3.25))*scale+Vector((x,y,z)); a.rotation_euler=(0,0,rz+.6); a.scale=(scale,)*3; bpy.context.view_layer.update(); s.add(a,m,None,'near')
M('cat','knit','#e08a3a',1,0,20,'#c9783a')
