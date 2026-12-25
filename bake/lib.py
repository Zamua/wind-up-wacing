import bpy, bmesh, math, sys, os, random
import numpy as np
from mathutils import Vector, Matrix, Euler
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.cycles.max_bounces=6; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=4; s.cycles.transparent_max_bounces=24; s.cycles.transmission_bounces=5; s.cycles.volume_bounces=1
    s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.cycles.sample_clamp_indirect=6
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.03
    s.view_settings.view_transform='AgX'
    s.world=D.worlds.new('w'); 
    return s
def mesh(name,v,f,mat=None,smooth=True,parent=None):
    m=D.meshes.new(name); m.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); m.validate(); m.update()
    o=D.objects.new(name,m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    if smooth: m.shade_smooth()
    if parent: o.parent=parent
    return o
def grid(P,close=False):   # P [n][m] points -> faces
    n,m=P.shape[:2]; v=P.reshape(-1,3); f=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(n-1) for j in range(m if close else m-1)]
    return v,f
def gridmesh(name,X,Y,Z,mat=None):
    n,m=X.shape; me=D.meshes.new(name); co=np.stack([X,Y,Z],-1).reshape(-1,3).astype(np.float32)
    i=np.arange((n-1)*m).reshape(n-1,m)[:,:-1].ravel(); F=np.stack([i,i+m,i+m+1,i+1],-1).astype(np.int32)
    me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.update(calc_edges=True); me.shade_smooth()
    o=D.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    return o
def attr(o,name,a):
    t=o.data.attributes.new(name,'FLOAT','POINT'); t.data.foreach_set('value',np.asarray(a,dtype=np.float32).ravel())
def box(name,c,s,mat=None,parent=None,bev=0,rot=(0,0,0),seg=2):
    x,y,z=[k/2 for k in s]; v=[(a,b,d) for a in(-x,x) for b in(-y,y) for d in(-z,z)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=mesh(name,v,f,mat,False,parent); o.location=c; o.rotation_euler=rot
    if bev: bevel(o,bev,seg)
    return o
def bevel(o,w,seg=2,ang=35):
    m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(ang); m.harden_normals=True
    o.data.shade_smooth(); return o
def cyl(name,c,r,h,axis='Y',mat=None,parent=None,n=48,bev=0,r2=None):
    r2=r if r2 is None else r2; v=[];
    for k,(R,t) in enumerate(((r,-h/2),(r2,h/2))):
        for i in range(n):
            a=2*math.pi*i/n; p=(R*math.cos(a),R*math.sin(a)); v.append({'Z':(p[0],p[1],t),'Y':(p[0],t,-p[1]),'X':(t,p[0],p[1])}[axis])
    f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))]
    o=mesh(name,v,f,mat,False,parent); o.location=c
    bevel(o,bev) if bev else o.data.shade_smooth_by_angle(angle=.6) if hasattr(o.data,'shade_smooth_by_angle') else None
    return o
def lathe(name,prof,mat,parent=None,n=64):  # prof (radius,y) round Y
    a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.array([[[r*math.cos(t),y,r*math.sin(t)] for t in a] for r,y in prof]); v,f=grid(P,True); return mesh(name,v,f,mat,True,parent)
def tube(name,pts,r,mat,parent=None,cyc=False,res=6):
    c=D.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res//2; s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_cyclic_u=cyc; c.use_fill_caps=True; o=D.objects.new(name,c); bpy.context.scene.collection.objects.link(o); c.materials.append(mat); o.parent=parent; return o
def cut(o,c,solver='EXACT'):
    m=o.modifiers.new('c','BOOLEAN'); m.operation='DIFFERENCE'; m.object=c; m.solver=solver; c.hide_render=True; c.hide_viewport=False; apply(o); D.objects.remove(c)
def apply(o):
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); m=D.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg); o.modifiers.clear(); o.data=m
def join(name,obs,parent=None):
    for o in obs: 
        if o.type!='MESH' or o.modifiers: apply_any(o)
    bpy.context.view_layer.update()
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.join(); obs[0].name=name; return obs[0]
# ---- node helpers
class N:
    def __init__(s,mat): s.t=mat.node_tree; s.n=s.t.nodes; s.l=s.t.links
    def a(s,typ,ins={},**kw):
        n=s.n.new(typ)
        for k,v in kw.items(): setattr(n,k,v)
        for k,v in ins.items(): s.p(n,k,v)
        return n
    def p(s,n,k,v):
        i=n.inputs[k]
        if isinstance(v,bpy.types.NodeSocket): s.l.new(v,i)
        elif isinstance(v,bpy.types.Node): s.l.new(v.outputs[0],i)
        else: i.default_value=v
    def m(s,op,a,b=0,c=0,clamp=False): n=s.a('ShaderNodeMath',{0:a,1:b,2:c},operation=op); n.use_clamp=clamp; return n.outputs[0]
    def ss(s,x,a,b): return s.a('ShaderNodeMapRange',{0:x,1:a,2:b,3:0.,4:1.},interpolation_type='SMOOTHSTEP').outputs[0]
    def mix(s,f,a,b):
        n=s.a('ShaderNodeMix',data_type='RGBA'); s.p(n,0,f); s.p(n,6,a); s.p(n,7,b); return n.outputs[2]
    def noise(s,scale,det=4,vec=None,rough=.55,dist=0): 
        n=s.a('ShaderNodeTexNoise',{'Scale':scale,'Detail':det,'Roughness':rough,'Distortion':dist})
        if vec is not None: s.p(n,'Vector',vec)
        return n.outputs[0]
    def obj(s): return s.a('ShaderNodeTexCoord').outputs['Object']
    def pos(s): return s.a('ShaderNodeNewGeometry').outputs['Position']
    def sep(s,v): return s.a('ShaderNodeSeparateXYZ',{0:v}).outputs
    def bump(s,h,st=.3,d=.02,nrm=None): 
        n=s.a('ShaderNodeBump',{'Height':h,'Strength':st,'Distance':d})
        if nrm is not None: s.p(n,'Normal',nrm)
        return n.outputs[0]
def rgb(h): 
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return (*[(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4) for x in c],1)
def mat(name,col='#888888',rough=.5,metal=0,**kw):
    m=D.materials.new(name); m.use_nodes=True; n=N(m); b=next(x for x in n.n if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=rgb(col) if isinstance(col,str) else col; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for k,v in kw.items(): b.inputs[k.replace('_',' ')].default_value=v
    m['b']=b.name; return m
def bsdf(m): return m.node_tree.nodes[m['b']]
def emis(name,col,st):
    m=mat(name,'#000000'); b=bsdf(m); b.inputs['Emission Color'].default_value=rgb(col); b.inputs['Emission Strength'].default_value=st; return m
def camera(loc,look,lens=35,dof=None,f=4,roll=0):
    c=D.cameras.new('c'); o=D.objects.new('c',c); s=bpy.context.scene; s.collection.objects.link(o); s.camera=o; o.location=loc
    q=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Euler((0,0,roll)).to_quaternion(); c.lens=lens; c.clip_end=20000; c.clip_start=.005
    if dof: c.dof.use_dof=True; c.dof.focus_distance=(Vector(dof)-Vector(loc)).length if not isinstance(dof,(int,float)) else dof; c.dof.aperture_fstop=f
    return o
def light(kind,loc,e,col=(1,1,1),size=1,look=None,**kw):
    l=D.lights.new('l',kind); l.energy=e; l.color=col; o=D.objects.new('l',l); bpy.context.scene.collection.objects.link(o); o.location=loc
    if kind=='AREA': l.size=size
    elif kind=='SUN': l.angle=size
    else: l.shadow_soft_size=size
    if look: o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y')
    for k,v in kw.items(): setattr(l,k,v)
    return o
def render(path,w=1600,h=900,spp=96,pct=100):
    s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=int(os.environ.get('PCT',pct)); s.cycles.samples=int(os.environ.get('SPP',spp))
    s.cycles.time_limit=float(os.environ.get('TL','0')); s.render.image_settings.file_format='PNG'; s.render.filepath=path; import time; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDERED',path,round(time.time()-t),'s',flush=True)
# value noise in numpy
def vnoise(x,y,seed=0):
    r=np.random.RandomState(seed); T=r.rand(256,256); xi=np.floor(x).astype(int); yi=np.floor(y).astype(int); u=x-xi; v=y-yi; u=u*u*u*(u*(u*6-15)+10); v=v*v*v*(v*(v*6-15)+10)
    g=lambda a,b:T[a&255,b&255]; return (g(xi,yi)*(1-u)+g(xi+1,yi)*u)*(1-v)+(g(xi,yi+1)*(1-u)+g(xi+1,yi+1)*u)*v
def fbm(x,y,o=5,seed=0,g=.5): return sum((g**i)*(vnoise(x*2**i+17*i,y*2**i-9*i,seed+i)-.5) for i in range(o))
def sstep(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
