# Room kit: objects go in with a material and a surface; out come packed meshes, colliders, baked light and the course.
import sys, os, json, math, time, random
sys.path[:0]=['/home/user/race','/home/user/race/game/bake']
from lib import *
import oidn
def gpu(s):
    """light on the graphics chip of a Mac (Metal) when there is one; DEVICE=CPU keeps it on the processor"""
    if sys.platform!='darwin' or os.environ.get('DEVICE')=='CPU': return
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.refresh_devices(); g=[d for d in p.devices if d.type=='METAL']
    for d in p.devices: d.use=d.type=='METAL'
    if g: s.cycles.device='GPU'
    print('DEVICE',[d.name for d in g] or 'CPU',flush=True)
OUT=os.environ.get('OUTD','/home/user/race/game/public/data/'); QUICK=os.environ.get('Q')=='1'
# name: (texture, tint, roughness, metal, units per tile, colour the bounce light sees)
MATS={}
LIP=.06     # how far the end of a ramp stands above what it comes down on
def M(n,tex,tint='#ffffff',rough=.6,metal=0,scale=16,avg=None,**k): MATS[n]=dict(tex=tex,tint=tint,rough=rough,metal=metal,scale=scale,avg=avg or tint,**k)
M('floorwood','planks','#ffffff',.36,0,56,'#6d4425'); M('oak','wood','#c98d55',.42,0,30,'#a87446'); M('walnut','wood','#7b4a2c',.38,0,30,'#5b3218'); M('pine','wood','#e6bd86',.55,0,30,'#cfa673'); M('white','paint','#ddd9cd',.45,0,24,'#d8d4c8'); M('wall','plaster','#8f98a8',.92,0,40,'#8c94a0'); M('ceil','plaster','#cfd2d6',.95,0,40)
M('plastic','plastic','#ee6a1f',.30,0,24,'#ee6a1f'); M('plasticb','plastic','#2f86c9',.30,0,24); M('plasticr','plastic','#d23a2c',.32,0,24); M('plasticy','plastic','#f0b92e',.32,0,24); M('plasticg','plastic','#3f9d5a',.32,0,24); M('plasticw','plastic','#e9e6de',.35,0,24); M('plastick','plastic','#1c1e22',.4,0,24)
M('card','card','#ffffff',.85,0,32,'#a97c4d'); M('road','road','#ffffff',.85,0,32,'#a97c4d'); M('tape','tape','#4f9fd0',.8,0,12,'#4f9fd0'); M('tapew','tape','#e9e2cc',.8,0,12); M('tapey','tape','#e8bf3a',.8,0,12)
M('fabric','fabric','#355c63',.95,0,10,'#31555c'); M('fabric2','fabric','#8d5a3c',.95,0,10); M('cushion','fabric','#c9973f',.95,0,10); M('blanket','knit','#cdb79a',1,0,9); M('rug','rug','#ffffff',1,0,60,'#8c3a2c'); M('brass','plain','#d9a63a',.25,1,16); M('steel','plain','#b9bec4',.24,1,16); M('iron','plain','#23262a',.5,.6,16); M('art','atlas','#ffffff',.55,0,1,'#a08a70'); M('artg','atlas','#ffffff',.22,0,1,'#a08a70')
M('page','paint','#e9dfc6',.85,0,24); M('stone','stone','#ffffff',.75,0,36,'#77716a'); M('brick','brick','#ffffff',.9,0,28,'#7a4234'); M('soot','plaster','#1a1613',1,0,30)
def hexrgb(h): return np.array(rgb(h)[:3])
class Room:
    def __init__(s,name,bounds):   # bounds x0,x1,y0,y1,height
        s.name=name; s.s=reset(); gpu(s.s); s.B=bounds; s.o=[]; s.props=[]; s.glows=[]; s.samples=[]; s.slots=[]; s.bm={}; s.meta={}; s.hall=[]; s.boxes=[]; s.over=[]; s.soft=None; s.base=None; s.own=(); s.rng=random.Random(sum(map(ord,name))); s.anim=[]
        w=s.s.world; w.use_nodes=True; w.node_tree.nodes.clear(); s.w=w; n=N(w); s.bg=n.a('ShaderNodeBackground',{0:rgb('#24375c'),1:.10}); n.l.new(s.bg.outputs[0],n.a('ShaderNodeOutputWorld').inputs[0])
    def mat(s,k):
        if k not in s.bm: d=MATS[k]; m=mat(k,d['avg'],max(.4,d['rough']),0); s.bm[k]=m; m['k']=k
        return s.bm[k]
    def add(s,o,m,col=None,lm='near',colmesh=None):
        if m: 
            k=s.mat(m); o.data.materials.clear(); o.data.materials.append(k)
        if colmesh is None and col:
            me=o.data; me.calc_loop_triangles(); V_=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V_); T=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',T); colmesh=(V_.reshape(-1,3),T.reshape(-1,3))
        s.o.append(dict(o=o,m=m,col=col,lm=lm,cm=colmesh)); o.hide_render=lm=='phys'; return o
    def box(s,c,d,m,col='wood',bev=.3,rot=(0,0,0),lm='near',seg=2): return s.add(box('b',c,d,None,None,min(bev,min(d)*.3),rot,seg),m,col,lm)
    def cyl(s,c,r,h,m,axis='Z',col='prop',n=32,bev=.1,r2=None,lm='near',rot=None): 
        o=cyl('c',c,r,h,axis,None,None,n,bev,r2); 
        if rot: o.rotation_euler=rot
        # colliders do not need 32 sides
        q=cyl('q',(0,0,0),r,h,axis,None,None,min(n,14),0,r2); me=q.data; me.calc_loop_triangles(); cm=(np.array([v.co[:] for v in me.vertices],np.float32),np.array([t.vertices[:] for t in me.loop_triangles],np.int32)); D.objects.remove(q)
        return s.add(o,m,col,lm,cm if col else None)
    def lathe(s,c,prof,m,col=None,n=48,lm='near',scale=None):
        a=np.linspace(0,2*np.pi,n,endpoint=False); P=np.array([[[r*math.cos(t),r*math.sin(t),z] for t in a] for r,z in prof]); v,f=grid(P,True); f=[q[::-1] for q in f]; o=mesh('l',v,f,None,True); o.location=c
        if scale: o.scale=scale
        return s.add(o,m,col,lm)
    def tube(s,pts,r,m,cyc=False,col=None,res=6,lm='near'):
        o=tube('t',pts,r,s.mat(m),None,cyc,res); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); q=D.objects.new('t',me); s.s.collection.objects.link(q); return s.add(q,m,col,lm)
    def sheet(s,X,Y,Z,m,col=None,lm='near',thick=0,cut=None):   # cut(x,y): true where the cloth is left out
        o=gridmesh('g',X,Y,Z)
        if cut:
            b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b,geom=[f for f in b.faces if cut(f.calc_center_median().x,f.calc_center_median().y)],context='FACES'); b.to_mesh(o.data); b.free()
        if o.data.polygons[(X.shape[0]//2)*(X.shape[1]-1)+X.shape[1]//2 if lm=='near' and len(o.data.polygons)==(X.shape[0]-1)*(X.shape[1]-1) and X.shape[0]>2 else 0].normal.z<0: o.data.flip_normals()
        cm=None
        if col:
            k=max(1,X.shape[0]//40); kk=max(1,X.shape[1]//40); ii=np.unique(np.r_[np.arange(0,X.shape[0],k),X.shape[0]-1]); jj=np.unique(np.r_[np.arange(0,X.shape[1],kk),X.shape[1]-1]); P=np.stack([X,Y,Z],-1)[np.ix_(ii,jj)]; v,f=grid(P); T=np.array([t for a,b,c,d in f for t in((a,b,c),(a,c,d))],np.int32); T=T if not cut else np.array([t for t in T if not cut(*np.asarray(v)[t].mean(0)[:2])],np.int32); cm=(v.astype(np.float32),T)
        if thick: md=o.modifiers.new('s','SOLIDIFY'); md.thickness=thick; md.offset=-1
        return s.add(o,m,col,lm,cm)
    def artbox(s,c,d,faces,base='page',col='prop',rot=(0,0,0),bev=.08,gloss=False,lm='near'):
        """A box whose named faces (+x -x +y -y +z -z) carry pictures from the atlas."""
        o=box('a',c,d,None,None,0,rot); me=o.data; me.materials.append(s.mat(base)); me.materials.append(s.mat(gloss if isinstance(gloss,str) else 'artg' if gloss else 'art')); uv=me.uv_layers.new(name='uv0'); nm={(1,0,0):'+x',(-1,0,0):'-x',(0,1,0):'+y',(0,-1,0):'-y',(0,0,1):'+z',(0,0,-1):'-z'}
        for p in me.polygons:
            k=nm[tuple(int(round(q)) for q in p.normal)]; r=faces.get(k) or faces.get('*')
            for li in p.loop_indices:
                v=me.vertices[me.loops[li].vertex_index].co; h=[v.x/d[0]+.5,v.y/d[1]+.5,v.z/d[2]+.5]; a,b={'+x':(h[1],h[2]),'-x':(1-h[1],h[2]),'+y':(1-h[0],h[2]),'-y':(h[0],h[2]),'+z':(h[0],h[1]),'-z':(h[0],1-h[1])}[k]
                if r:
                    p.material_index=1; 
                    if len(r)>4 and r[4]: a,b=b,1-a
                    uv.data[li].uv=(r[0]+a*r[2],r[1]+b*r[3])
                else: uv.data[li].uv=(a,b)
        if bev: bevel(o,bev,2)
        cm=(np.array([v.co[:] for v in me.vertices],np.float32),np.array([t for p in me.polygons for t in((p.vertices[0],p.vertices[1],p.vertices[2]),(p.vertices[0],p.vertices[2],p.vertices[3]))],np.int32)); s.o.append(dict(o=o,m='*',col=col,lm=lm,cm=cm if col else None)); return o
    def decal(s,c,d,r,rz=0,lm='share',gloss=False,z=None):  # a flat picture on something level
        o=box('d',c,(d[0],d[1],.02),None,None,0,(0,0,rz)); me=o.data; me.materials.append(s.mat(gloss if isinstance(gloss,str) else 'artg' if gloss else 'art')); uv=me.uv_layers.new(name='uv0')
        for p in me.polygons:
            for li in p.loop_indices: v=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=(r[0]+(v.x/d[0]+.5)*r[2],r[1]+(v.y/d[1]+.5)*r[3])
        s.o.append(dict(o=o,m='*',col=None,lm=lm,cm=None)); return o
    def raw(s,o,lm='none',m=None): return s.add(o,m,None,lm)      # shown, never baked onto
    def skirt(s,c,d,h,out,col):   # an unseen slope round something flat, so that cars drive up onto it instead of hitting its edge
        q=lambda a,b,z:[(c[0]-a,c[1]-b,z),(c[0]+a,c[1]-b,z),(c[0]+a,c[1]+b,z),(c[0]-a,c[1]+b,z)]; a,b=d[0]/2,d[1]/2; s.add(mesh('sk',q(a+out,b+out,0)+q(a-.2,b-.2,h),[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],None,False),None,col,'phys')
    def occ(s,o): s.o.append(dict(o=o,m=None,col=None,lm='occ',cm=None)); return o   # only blocks light
    def glow(s,p,col,size,power=1,kind='bulb',**k): s.glows.append(dict(p=[p[0],p[2],-p[1]],c=col,s=size,e=power,k=kind,**k))
    def prop(s,kind,x,y,z=0,rz=0,**k): s.props.append(dict(k=kind,p=[round(x,2),round(z,2),round(-y,2)],r=round(rz,3),**k))
    # ------------------------------------------------ the course
    def course(s,runs,step=1.0):
        """runs: lists of (x,y,z,width,style,bank°); a run can end with ('loop',R,side) which rolls over and goes on `side` units to the right, or with ('path',f): f(x,y,z) gives samples (x,y,z,width,style,up) about a unit apart, for ways no plan view can draw."""
        S=[]
        for ri,run in enumerate(runs):
            loop=None
            if run[-1][0] in('loop','path'): loop=run[-1]; run=run[:-1]
            elif len(runs)>1: run=run+[runs[(ri+1)%len(runs)][0]]     # no loop between: the road curves on into the next stretch
            pts=[tuple(p)+(0,)*(6-len(p)) for p in run]; P=np.array([[p[0],p[1]] for p in pts],float); closed=len(runs)==1
            if closed: G=np.r_[P[-3:],P,P[:3]]; off=3
            else:
                nxt=runs[(ri+1)%len(runs)]; prv=runs[ri-1]
                def cont(a,b): d=b-a; return b+d/np.linalg.norm(d)*20
                g0=np.array(prv[-1][:2],float) if prv[-1][0] not in('loop','path') else cont(P[1],P[0]); g1=np.array(nxt[1][:2],float) if not loop else cont(P[-2],P[-1]); G=np.r_[[g0],P,[g1]]; off=1
            # centripetal Catmull-Rom, sampled finely
            Q=[]; W=[]; n=len(P); ns=n if closed else n-1
            for i in range(ns):
                p0,p1,p2,p3=[G[(i+off+k)] for k in(-1,0,1,2)]; t0=0; t1=t0+np.linalg.norm(p1-p0)**.5; t2=t1+np.linalg.norm(p2-p1)**.5; t3=t2+np.linalg.norm(p3-p2)**.5; t=np.linspace(t1,t2,80,endpoint=False)[:,None]
                A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1; A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2; A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3; B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2; B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3; Q.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2); W+=[i+k/80 for k in range(80)]
            Q=np.concatenate(Q); 
            if not closed: Q=np.r_[Q,[P[-1]]]; W.append(n-1)
            else: Q=np.r_[Q,[P[0]]]; W.append(n)
            W=np.array(W); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; m=max(2,int(round(L[-1]/step))); u=np.linspace(0,L[-1],m+1); xy=np.stack([np.interp(u,L,Q[:,k]) for k in(0,1)],1); w=np.interp(u,L,W); lk=np.interp(np.arange(n+(1 if closed else 0)),W,L)
            col=lambda k:np.array([p[k] for p in pts]+([pts[0][k]] if closed else []),float); z=pchip(lk,col(2),u); wd=pchip(lk,col(3),u); bk=pchip(lk,col(5),u)
            for i in range(m if (closed or not loop) else m+1): S.append([xy[i,0],xy[i,1],z[i],wd[i],pts[min(n-1,int(w[i]+1e-6))][4],bk[i],ri,None])
            if loop and loop[0]=='path': a0=S.pop(); S+=[[*q[:5],0,ri,tuple(q[5])] for q in loop[1](*a0[:3])]
            elif loop:
                _,R,side=loop; f=xy[-1]-xy[-2]; f/=np.linalg.norm(f); rt=np.array([f[1],-f[0]]); k=int(2*math.pi*R/step*1.02); a0=S.pop()
                for i in range(k):
                    a=2*math.pi*i/k; e=side*sstep(0.05,.95,i/k); c=xy[-1]+f*(R*math.sin(a))+rt*e; S.append([c[0],c[1],z[-1]+R*(1-math.cos(a)),wd[-1],'loop',0,ri,(-f[0]*math.sin(a),-f[1]*math.sin(a),math.cos(a))])
        p=np.array([q[:3] for q in S]); T=np.roll(p,-1,0)-np.roll(p,1,0); T/=np.linalg.norm(T,axis=1,keepdims=True); U=[]
        for i,q in enumerate(S):
            u=np.array(q[7] if q[7] else (0,0,1),float); t=T[i]; u=u-t*u.dot(t); u/=np.linalg.norm(u); r=np.cross(t,u); b=math.radians(q[5]); u=u*math.cos(b)+r*math.sin(b); U.append(u)
        U=np.array(U); s.Wd=np.array([q[3] for q in S]); s.St=[q[4] for q in S]
        # a slide lies on the floor, never in it: where a bank would push one side under, the whole slide rises
        ed=p[:,2]-np.abs(np.cross(T,U)[:,2])*s.Wd/2; pl=np.array([q in('plastic','card') for q in s.St]); nd=np.where(pl,np.maximum(0,s.meta.get('base',0)+.05-ed),0); hi=np.max([np.roll(nd,k) for k in range(-5,6)],0); p[:,2]+=np.where(pl,np.mean([np.roll(hi,k) for k in range(-5,6)],0),0)
        s.P,s.T,s.U,s.R=p,T,U,np.cross(T,U); ds=np.linalg.norm(np.roll(p,-1,0)-p,axis=1); s.L=np.r_[0,np.cumsum(ds)]; print('COURSE',s.name,'length',round(s.L[-1]),'samples',len(p),flush=True); return s
    def segs(s,styles):   # contiguous index ranges of these styles, wrapping round the start
        n=len(s.P); ok=[x in styles for x in s.St]
        if all(ok): return [list(range(n))+[0]]
        a=next(i for i in range(n) if not ok[i-1] and ok[i]) if any(ok) else None; out=[]
        if a is None: return out
        cur=[]
        for k in range(n+1):
            i=(a+k)%n
            if k<n and ok[i]: cur.append(i)
            elif cur: out.append(cur+[i]); cur=[]
        return out
    def sweep(s,idx,prof,m,col,close=True,uvs=None,extend=0,lm='near',narrow=0,ups=None):
        """prof(width) -> [(offset right, offset up)]"""
        P=[]; n=len(idx); V_=[]
        pr0=prof(s.Wd[idx[0]]); per=np.r_[0,np.cumsum([math.dist(pr0[(i+1)%len(pr0)],pr0[i]) for i in range(len(pr0))])]
        for q,i in enumerate(idx): pr=prof(s.Wd[i]); P.append([s.P[i]+s.R[i]*a+s.U[i]*(b*ups[q] if ups is not None and b>0 else b) for a,b in pr])
        P=np.array(P); k=P.shape[1]; Ls=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P.mean(1),axis=0),axis=1))]
        v=P.reshape(-1,3); f=[]; uv=[]; kk=k if close else k-1; sc=MATS[m]['scale']
        for i in range(n-1):
            for j in range(kk):
                a,b,c,d=i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j; f.append((a,b,c,d)); q0,q1=per[j],per[j+1]
                if uvs: q0,q1=uvs[j]; uv+=[(Ls[i]/sc,q0),(Ls[i]/sc,q1),(Ls[i+1]/sc,q1),(Ls[i+1]/sc,q0)]
                else: uv+=[(Ls[i]/sc,q0/sc),(Ls[i]/sc,q1/sc),(Ls[i+1]/sc,q1/sc),(Ls[i+1]/sc,q0/sc)]
        if close: f+=[tuple(range(k))[::-1],tuple(range((n-1)*k,n*k))]; uv+=[(0,0)]*(2*k)
        me=D.meshes.new('sw'); me.from_pydata([tuple(map(float,p)) for p in v],[],f); l=me.uv_layers.new(name='uv0'); l.data.foreach_set('uv',np.array(uv,np.float32).ravel()); me.update(); o=D.objects.new('sw',me); s.s.collection.objects.link(o); me.shade_smooth_by_angle(angle=.7) if hasattr(me,'shade_smooth_by_angle') else None
        step=2; ii=list(range(0,n,step))+([n-1] if (n-1)%step else []); Pc=P[ii]; vv,ff=grid(Pc,close); T=np.array([t for a,b,c,d in ff for t in((a,d,c),(a,c,b))],np.int32); return s.add(o,m,col,lm,(vv.astype(np.float32),T) if col else None)
    trng=None
    def build(s,plastic='plastic',was=()):
        # was: how long the taped stretches were when the furniture was placed. The tape then has dice of its own, and the furniture's are thrown as often as before, so that it stays where it stood
        if was:
            s.trng=random.Random(5); r=s.rng
            for n in was:
                for sd in(1,-1):
                    i=0
                    while i<n-4: k=min(n-1,i+r.randint(16,26)); r.uniform(0,1); r.uniform(0,1); r.random(); i=k-1 if r.random()<.6 else k+r.randint(1,4)
        for i in range(len(s.P)):     # where a slide or a cardboard road comes down on a rug it lies on top of the rug, else the rug hides its end
            if s.over and s.St[i] in('card','cardw','plastic') and s.lies(*s.P[i][:2]): s.P[i,2]+=max(0,max(s.lies(*q[:2])+LIP-q[2] for q in(s.P[i]+s.R[i]*e*(s.Wd[i]/2+.8) for e in(-1,0,1))))
        back=s.ends()
        for idx in s.segs(('card','cardw')):     # corrugated cardboard with a marker road on it
            fr=(0,.04,.09,.47,.91,.96,1) if np.ptp([s.Wd[i] for i in idx])>2 else (0,1)      # where the road gets wider the lines along its edges need points of their own, or they run in a zigzag
            s.sweep(idx,lambda w:[((w+1.6)*(f-.5),0) for f in fr]+[(w/2+.8,-.55),(-w/2-.8,-.55)],'road','paper',uvs=[(.02+.96*a,.02+.96*b) for a,b in zip(fr,fr[1:])]+[(.0,.02),(.02,.98),(0,.02)])
            tp=s.meta.get('taper',0); ups=None      # taper: over so many units the sides sink to nothing where the road comes down, so that nobody who comes from aside is caught at their ends
            if tp: L=np.array([math.dist(s.P[a][:2],s.P[b][:2]) for a,b in zip(idx,idx[1:])]); L=np.r_[0,np.cumsum(L)]; n_=len(s.P); lo=lambda i:s.St[i%n_] not in('air','card','cardw','ramp'); ups=np.minimum(np.clip(L/tp,.04,1) if lo(idx[0]-1) else 1,np.clip((L[-1]-L)/tp,.04,1) if lo(idx[-1]+1) or lo(idx[-1]) else 1)*np.ones(len(idx))
            for sd in(1,-1): s.sweep(idx,ups=ups,prof=lambda w:[(sd*(w/2+.8)-.18,-.55),(sd*(w/2+.8)-.18,1.1),(sd*(w/2+.8)+.18,1.1),(sd*(w/2+.8)+.18,-.55)],m='card',col='paper')
        for idx in s.segs(('plastic','loop')):
            s.sweep(idx,lambda w:[(-w/2-.5,1.25),(-w/2-.1,1.25),(-w/2+.05,.12),(-w/2+.35,0),(w/2-.35,0),(w/2-.05,.12),(w/2+.1,1.25),(w/2+.5,1.25),(w/2+.5,-.35),(-w/2-.5,-.35)],plastic,'plastic')
            for q in range(18,len(idx)-6,30): s.sweep(idx[q:q+3],lambda w:[(-w/2-.75,1.37),(-w/2-.55,1.37),(-w/2-.55,-.3),(w/2+.55,-.3),(w/2+.55,1.37),(w/2+.75,1.37),(w/2+.75,-.75),(-w/2-.75,-.75)],'plasticb',None)
        for i,z in back: s.P[i,2]=z
        for idx in s.segs(('tape',)): s.tapes(idx,'share')
        for idx in s.segs(('ttape',)): s.tapes(idx,'near')
        if s.soft:      # on a sofa or a bed the tape lies on the cloth
            r0=s.trng; s.trng=random.Random(8)
            for idx in s.segs(('soft',)): s.tapes(idx,'near',top=s.soft)
            s.trng=r0
    def ends(s):
        """a slide or a cardboard road ends LIP above the table or the floor it comes down on. In the same plane the two flicker through each other, and the one below is black there, because no light gets under the road"""
        n=len(s.P); back=[]; deck=('card','cardw','plastic')
        for idx in s.segs(deck):
            if len(idx)<getattr(s,'short',20): continue
            for run,nb in((idx[:-1],(idx[0]-1)%n),(idx[:-1][::-1],idx[-1])):
                if s.St[nb] in deck+('air','loop','drum'): continue
                z0=s.P[nb,2]; up=0; k=0
                while k<len(run) and k<60:
                    q=s.P[run[k]]; t=max(z0,s.lies(q[0],q[1]))+LIP
                    if not t-.12<q[2]<t+.004: break
                    up=max(0,t-q[2]); s.P[run[k],2]=max(t,q[2]); k+=1
                for j in range(10):     # and eases into it where it comes from below
                    if k+j<len(run) and up>0 and s.P[run[k+j],2]<z0: s.P[run[k+j],2]+=up*(1-(j+1)/11)
                if nb==idx[-1] and k: back.append((nb,z0)); s.P[nb,2]=z0+LIP
        return back
    def lies(s,x,y):    # how high a rug or a mat is here: (cx,cy,half width,half depth,turn,height,how far out the tape comes down)
        h=0
        for cx,cy,a,b,rz,z,o in s.over: c,q=math.cos(rz),math.sin(rz); u,v=abs((x-cx)*c+(y-cy)*q),abs(-(x-cx)*q+(y-cy)*c); h=max(h,z*min(1,max(0,1-max((u-a)/o[0],(v-b)/o[1]))))
        return h
    def tapes(s,idx,lm,m='tape',top=None):
        if top: idx=[i for i in idx if all(np.isfinite(top(*(s.P[i]+s.R[i]*e)[:2])) for e in(-s.Wd[i]/2-.7,0,s.Wd[i]/2+.7))]
        n=len(idx); r=s.trng or s.rng
        for sd in(1,-1):
            i=on=0
            while i<n-4:
                k=min(n-1,i+r.randint(16,26)); a=r.uniform(-.25,.25); b=r.uniform(-.25,.25); L=k-i; wd=.42
                P=[]
                for j in range(i+on,k+1): q=idx[j]; t=(j-i)/L; e=sd*(s.Wd[q]/2)+a+(b-a)*t; P.append([s.lay(s.P[q]+s.R[q]*(e+g),s.U[q],top,lm) for g in(-wd,wd)])
                P=np.array(P); v,f=grid(P); f=[q[::-1] for q in f]; o=mesh('tp',v,f,None,True); uv=o.data.uv_layers.new(name='uv0'); u0=r.random()
                for p in o.data.polygons:
                    for li in p.loop_indices: vi=o.data.loops[li].vertex_index; uv.data[li].uv=((vi//2)/12+u0,(vi%2)*.07+u0)
                s.add(o,m,None,lm); on=int(r.random()<.6); i=k-1 if on else k+r.randint(1,4)   # the next strip starts where this one ends: two in one plane would flicker
    def lay(s,p,u,top,lm):
        if top: return np.array([p[0],p[1],top(p[0],p[1])+.05])
        return p+u*.035+np.array([0,0,s.lies(p[0],p[1]) if lm=='share' else 0])
    def at(s,t): return int(np.searchsorted(s.L,(t%1)*s.L[-1]))%len(s.P)
    def near(s,x,y): return int(np.argmin((s.P[:,0]-x)**2+(s.P[:,1]-y)**2+0))
    def startline(s,lm='share'):
        i=0; p,f,r,u=s.P[i],s.T[i],s.R[i],s.U[i]; w=s.Wd[i]; n=int(w/1.1); 
        for a in range(2):
            for b in range(n):
                c=p+f*(a*1.1)+r*((b-n/2+.5)*w/n)+u*.05; o=box('st',(0,0,0),(1.08,w/n*.98,.01),None); o.matrix_world=Matrix.Translation(c)@Matrix((f,-r,u)).transposed().to_4x4(); s.add(o,'tapew' if (a+b)%2 else 'plastick',None,lm)
    def things(s,road=False):   # what stands in the room so far, as one tree to feel about in
        from mathutils.bvhtree import BVHTree
        bpy.context.view_layer.update(); V_=[]; F=[]; n=0
        for q in s.o:
            me=q['o'].data
            if q['lm'] in('occ','none','phys') or q['m'] in('tape','tapew','tapey') or not road and q['o'].name.startswith('sw'): continue
            A=q['o'].matrix_world; V_+=[tuple(A@v.co) for v in me.vertices]; F+=[tuple(n+i for i in f.vertices) for f in me.polygons]; n+=len(me.vertices)
        return BVHTree.FromPolygons(V_,F)
    def flat(s,T,x,y,z,hx,hy,yaw,tol=.12):    # the level under a footprint, or None when it is not level
        c,q=math.cos(yaw),math.sin(yaw); H=[]; up=T.ray_cast(Vector((x,y,z)),Vector((0,0,1)))
        if up[0] is not None and up[1].z>.3: return None      # inside a table top or the like
        for a,b in((0,0),(1,1),(1,-1),(-1,1),(-1,-1),(1,0),(0,1),(-1,0),(0,-1)):
            h=T.ray_cast(Vector((x+a*hx*c-b*hy*q,y+a*hx*q+b*hy*c,z)),Vector((0,0,-1)));
            if h[0] is not None and h[1].z<.5: return None      # started inside something
            H.append(h[0].z if h[0] is not None else s.meta.get('base',0.))
        return None if max(H)-min(H)>tol else max(s.meta.get('base',0.),max(H))
    def free(s,T,x,y,z0,z1,hx,hy,yaw):    # does a box of this size stand clear of everything?
        from mathutils.bvhtree import BVHTree
        m=Matrix.Translation((x,y,(z0+z1)/2))@Matrix.Rotation(yaw,4,'Z'); v=[m@Vector((a*hx,b*hy,c*(z1-z0)/2)) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; B=BVHTree.FromPolygons(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
        if T.overlap(B): return False
        return T.ray_cast(Vector((x,y,z0+.01)),Vector((0,0,1)),z1-z0)[0] is None
    def supports(s,every=20,styles=('card','cardw','plastic'),kinds=('books','blocks','can'),minh=1.3,avoid=None):
        """stacks under the bridges: each stands on whatever is level below it, clear of the furniture and of the road, and ends where the road's own underside begins"""
        r=random.Random(sum(map(ord,s.name))+3); T=s.things(); foot=dict(books=(4.2,3.9),blocks=(2.4,2.4),can=(3.1,3.1)); done=[]
        for idx in s.segs(styles):
            clip={idx[k] for q in range(18,len(idx)-6,30) for k in range(max(0,q-1),min(len(idx),q+4))} if s.St[idx[0]]=='plastic' else set(); n0=len(done)
            for q in range(3,len(idx)-2,every):
                kk=r.choice(kinds)
                for tr in range(45):
                    j=idx[min(len(idx)-2,q+tr%9*2)]; p=s.P[j]+s.R[j]*(0,2.4,-2.4,3.8,-3.8)[tr//9]; yaw=math.atan2(s.T[j][1],s.T[j][0]); k=kk
                    if s.U[j][2]<.8 or any(np.hypot(p[0]-a,p[1]-b)<9 for a,b in done[n0:]) or avoid and avoid(p[0],p[1]): continue
                    ok=False
                    for k in (kk,'blocks'):
                        hx,hy=foot[k]; c,w=math.cos(yaw),math.sin(yaw); top=1e9
                        for i in range(len(s.P)):      # the lowest point of the road over the footprint
                            if abs(s.P[i][0]-p[0])+abs(s.P[i][1]-p[1])>26 or abs(s.P[i][2]-p[2])>6: continue
                            if s.St[i] not in('card','plastic','loop'): continue
                            th=.57 if s.St[i]=='card' else .80 if i in clip else .37
                            for e in np.linspace(-s.Wd[i]/2-.8,s.Wd[i]/2+.8,9):
                                g=s.P[i]+s.R[i]*e-s.U[i]*th; a,b=(g[0]-p[0])*c+(g[1]-p[1])*w,-(g[0]-p[0])*w+(g[1]-p[1])*c
                                if abs(a)<hx+.6 and abs(b)<hy+.6: top=min(top,g[2])
                        if top>p[2]: continue
                        z0=s.flat(T,p[0],p[1],top-.05,hx,hy,yaw)
                        if z0 is None or top-z0<minh: continue
                        far=np.abs((s.L[:-1]-s.L[j]+s.L[-1]/2)%s.L[-1]-s.L[-1]/2)>15; d=np.hypot(s.P[:,0]-p[0],s.P[:,1]-p[1]); air=np.array([x=='air' for x in s.St])
                        if (far&~air&(d<s.Wd/2+.9+max(hx,hy)*1.15)&(s.P[:,2]<top+1)&(s.P[:,2]>z0-3)).any(): continue
                        if not s.free(T,p[0],p[1],z0+.08,top-.03,hx,hy,yaw): continue
                        ok=True; break
                    if ok: break
                else: continue
                h=top-z0-.02; k='books' if k=='can' and h<4.5 else k; k='blocks' if k=='books' and foot['books'][0]>hx else k
                s.support(k,p[0],p[1],z0,h,yaw,r); done.append((p[0],p[1])); print('SUPPORT',k,'at s',round(s.L[j]),'from',round(z0,1),'to',round(top,1),flush=True)
    def support(s,k,x,y,z,h,yaw,r=None):
        r=r or s.rng
        if k=='books':
            n=max(1,round(h/2.4)); t=h/n
            for i in range(n): s.book(x+r.uniform(-.3,.3),y+r.uniform(-.3,.3),z+i*t,r.uniform(6.2,7.6),r.uniform(5,6),t*.985,yaw+r.uniform(-.2,.2)+1.57*(i%2))
        elif k=='blocks':
            n=max(1,round(h/3.6)); t=h/n; 
            for i in range(n): s.block(x+r.uniform(-.2,.2),y+r.uniform(-.2,.2),z+i*t+t/2,t*.985,yaw+r.uniform(-.3,.3))
        elif k=='can': s.can(x,y,z,h-.13,r.choice((2.6,3.0)))
        else: s.cyl((x,y,z+h/2),1.5,h,'card',bev=0,n=24)
    ART={}
    def a(s,k): return s.ART[k]
    def book(s,x,y,z,l,w,h,rz,ry=0):
        ks=[k for k in s.ART if k.startswith('book')]; k=s.rng.choice(ks); hx=s.ART[k]; c=Vector((x,y,z+h/2)); s.artbox(c,(l,w,h),{'+z':hx,'-z':hx,'-x':s.ART.get('spine'+k[4:],hx)},'page','paper',(0,ry,rz),.10)
    def block(s,x,y,z,d,rz): ks=[k for k in s.ART if k.startswith('blk')]; f={q:s.ART[s.rng.choice(ks)] for q in('+x','-x','+y','-y','+z','-z')}; return s.artbox((x,y,z),(d,d,d),f,'pine','prop',(0,0,rz),.16)
    def can(s,x,y,z,h,r,k=None):
        k=k or s.rng.choice([q for q in s.ART if q.startswith('can')]); R=s.ART[k]; n=40; a=np.linspace(0,2*np.pi,n+1); v=[]; f=[]; uv=[]
        for i in range(n+1): v+=[(r*math.cos(a[i]),r*math.sin(a[i]),0),(r*math.cos(a[i]),r*math.sin(a[i]),h)]
        for i in range(n): f.append((2*i,2*i+2,2*i+3,2*i+1)); u0,u1=R[0]+R[2]*i/n,R[0]+R[2]*(i+1)/n; uv+=[(u0,R[1]),(u1,R[1]),(u1,R[1]+R[3]),(u0,R[1]+R[3])]
        o=mesh('can',v,f,None,True); o.data.uv_layers.new(name='uv0').data.foreach_set('uv',np.array(uv,np.float32).ravel()); o.location=(x,y,z); s.add(o,'artg',None); s.lathe((x,y,z),[(0,h),(r-.3,h),(r-.2,h+.12),(r+.05,h+.12),(r+.05,h-.1)][::-1],'steel'); s.lathe((x,y,z),[(r+.05,.0),(r+.05,.16),(r-.02,.18)],'steel'); s.cyl((x,y,z+h/2),r,h,'steel',n=14,bev=0,lm='occ')
# ---------------- monotone cubic
def pchip(x,y,q):
    h=np.diff(x); d=np.diff(y)/h; n=len(x); m=np.zeros(n); m[0]=d[0] if n==2 else 0; m[-1]=d[-1] if n==2 else 0
    for i in range(1,n-1):
        if d[i-1]*d[i]>0: a=2*h[i]+h[i-1]; b=h[i]+2*h[i-1]; m[i]=(a+b)/(a/d[i-1]+b/d[i])
    if n>2: m[0]=0 if abs(y[1]-y[0])<1e-6 else d[0]*.0; m[-1]=0
    i=np.clip(np.searchsorted(x,q,side='right')-1,0,n-2); t=(q-x[i])/h[i]; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*y[i]+(t3-2*t2+t)*h[i]*m[i]+(-2*t3+3*t2)*y[i+1]+(t3-t2)*h[i]*m[i+1]
# ---------------- out
def fulltris(s):
    """every visible triangle: per corner position, normal, uv0; per triangle material and light layer"""
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); r=np.random.RandomState(7); G={}
    for q in s.o:
        o=q['o']
        if q['lm'] in('occ','phys'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); n=len(me.loop_triangles)
        if not n: e.to_mesh_clear(); continue
        co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('vertices',vi); li=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('loops',li); mi=np.empty(n,np.int32); me.loop_triangles.foreach_get('material_index',mi)
        nr=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3)[li]; A=np.array(o.matrix_world); P=co@A[:3,:3].T+A[:3,3]; Nw=nr@np.linalg.inv(A[:3,:3]); Nw/=np.linalg.norm(Nw,axis=1,keepdims=True)+1e-9; pc=co[vi]; uv=None
        l=me.uv_layers.get('uv0')
        if l: uv=np.empty(len(me.loops)*2,np.float32); l.data.foreach_get('uv',uv); uv=uv.reshape(-1,2)[li]
        ks=[sl.material['k'] for sl in o.material_slots]; ext=co.max(0)-co.min(0); fl=pc.reshape(-1,3,3); fn=np.cross(fl[:,1]-fl[:,0],fl[:,2]-fl[:,0]); ax=np.abs(fn).argmax(1); off=r.rand(2)*8
        for k in np.unique(mi):
            sel=mi==k; name=ks[k]; md=MATS[name]; c3=np.repeat(sel,3); pp=pc[c3]; aa=np.repeat(ax[sel],3)
            if uv is not None and (md['tex'].startswith(('atlas','art3')) or name==q['m']): U=uv[c3]
            else:
                U=np.zeros((len(pp),2),np.float32)
                for a in range(3):
                    b,c=[i for i in range(3) if i!=a]
                    if ext[c]>ext[b] and not (c==2 and md.get('lay')): b,c=c,b      # lay: bricks lie, also in a wall that is higher than wide
                    w=aa==a; U[w,0]=pp[w,b]/md['scale']+(off[0] if md['tex']!='planks' and md['tex']!='rug' else 0); U[w,1]=pp[w,c]/md['scale']+(off[1] if md['tex']!='planks' and md['tex']!='rug' else 0)
            G.setdefault((q['lm'],name),[]).append((P[vi[c3]],Nw[c3],U))
        e.to_mesh_clear()
    out={}
    for k,v in G.items():     # drop triangles that vanish once corners are welded
        a=[np.concatenate([q[i] for q in v]) for i in range(3)]; w=np.round(a[0]*500).reshape(-1,3,3); z=[np.abs(w[:,i]-w[:,(i+1)%3]).sum(1)>0 for i in range(3)]; ok=np.repeat(z[0]&z[1]&z[2],3); out[k]=[x[ok] for x in a]
    return out
def sew(P,uv,vi,few=4,bend=.55,rounds=1):
    """on a surface that twists, the unwrapping leaves single triangles over as islands of their own, too small for a texel, and they stay dark: lay them out again as the continuation of the triangle next to them"""
    from collections import defaultdict
    n=len(P)//3; T=vi.reshape(-1,3); Q=P.reshape(-1,3,3); W=uv.reshape(-1,3,2).copy(); N=np.cross(Q[:,1]-Q[:,0],Q[:,2]-Q[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-12; E=defaultdict(list)
    for t in range(n):
        for k in range(3): a,b=int(T[t,k]),int(T[t,(k+1)%3]); E[(min(a,b),max(a,b))].append((t,k))
    up=np.arange(n)
    def top(i):
        while up[i]!=i: up[i]=up[up[i]]; i=up[i]
        return i
    at=lambda t,v:W[t,list(T[t]).index(v)]
    for (a,b),L in E.items():
        for t,_ in L[1:]:
            q=L[0][0]
            if np.abs(at(t,a)-at(q,a)).max()<1e-6 and np.abs(at(t,b)-at(q,b)).max()<1e-6: up[top(t)]=top(q)
    lab=np.array([top(i) for i in range(n)]); size=np.bincount(lab,minlength=n)[lab]; done=0
    small=int((size<=few).sum())
    for _ in range(rounds):     # several of them in a row take several rounds, from both ends towards the middle (s.sew=5; True is one)
        new=[]
        for t in np.where(size<=few)[0]:
            best=None
            for k in range(3):
                a,b=int(T[t,k]),int(T[t,(k+1)%3])
                for q,_ in E[(min(a,b),max(a,b))]:
                    if size[q]>few and N[q]@N[t]>bend and (best is None or N[q]@N[t]>best[0]): best=(N[q]@N[t],q,k)
            if not best: continue
            _,q,k=best; a,b=int(T[t,k]),int(T[t,(k+1)%3]); A,B,C=Q[t,k],Q[t,(k+1)%3],Q[t,(k+2)%3]; o=[j for j in range(3) if T[q,j] not in(a,b)]
            if not o: continue
            e=B-A; l=e@e+1e-12; ua,ub,uo=at(q,a),at(q,b),W[q,o[0]]; f=lambda p:((p-A)@e/l,np.linalg.norm(p-A-(p-A)@e/l*e)); x,y=f(Q[q,o[0]]); X_,Y_=f(C); d=(uo-ua-x*(ub-ua))/(y+1e-9); W[t,k]=ua; W[t,(k+1)%3]=ub; W[t,(k+2)%3]=ua+X_*(ub-ua)-Y_*d; done+=1; new.append((t,size[q]))
        for t,k in new: size[t]=k
        if not new: break
    print('SEWN',done,'of',small,'single triangles',flush=True); return W.reshape(-1,2)
def lapped(P,uv,R=2048):
    """triangles that lie on others in a light picture, although they are somewhere else in the room: a spiral seen from above, a wall behind a wall"""
    U=uv.reshape(-1,3,2)*R; Q=P.reshape(-1,3,3).mean(1); own=np.full(R*R,-1,np.int32); bad=set()
    for t in range(len(U)):
        a,c,d=U[t]; A=(c[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(c[1]-a[1])
        if abs(A)<.5: continue
        x0,y0=np.floor(U[t].min(0)).astype(int); x1,y1=np.ceil(U[t].max(0)).astype(int); X,Y=np.meshgrid(np.arange(max(0,x0),min(R,x1))+.5,np.arange(max(0,y0),min(R,y1))+.5)
        w1=((X-a[0])*(d[1]-a[1])-(d[0]-a[0])*(Y-a[1]))/A; w2=((c[0]-a[0])*(Y-a[1])-(X-a[0])*(c[1]-a[1]))/A; k=(w1>.02)&(w2>.02)&(w1+w2<.98)
        if not k.any(): continue
        i=Y[k].astype(int)*R+X[k].astype(int); o=np.unique(own[i]); o=o[o>=0]
        if len(o) and (np.linalg.norm(Q[o]-Q[t],axis=1)>1.5).any(): bad.add(t)
        else: own[i]=t
    return bad
def lmuv(s,parts,lm,size,gap=True,cut=None,left=3):
    """unwrap one light layer; returns a baking object whose loops are in the same order as the triangles. gap: four texels of air between the pieces, without it the light of one piece leaks into the edges of the next as dark dotted lines (rooms baked before that was found have none, their old light only fits the old layout)"""
    P=np.concatenate([p[0] for p in parts]); Nn=np.concatenate([p[1] for p in parts]); n=len(P); me=D.meshes.new('lm_'+lm); q=np.round(P*500).astype(np.int64); q=q if cut is None else np.concatenate([q,cut[:,None]],1); u,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1).astype(np.int32)
    me.vertices.add(len(u)); me.vertices.foreach_set('co',P[ix].astype(np.float32).ravel()); me.loops.add(n); me.loops.foreach_set('vertex_index',inv); me.polygons.add(n//3); me.polygons.foreach_set('loop_start',np.arange(0,n,3,dtype=np.int32)); me.update(calc_edges=True); o=D.objects.new('lm_'+lm,me); s.s.collection.objects.link(o); l=me.uv_layers.new(name='lm')
    if lm=='floor': x0,x1,y0,y1,_=s.B; uv=np.stack([(P[:,0]-x0)/(x1-x0),(P[:,1]-y0)/(y1-y0)],1); l.data.foreach_set('uv',uv.astype(np.float32).ravel())
    else:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=(1.2 if gap else 2.4)/size,margin_method='SCALED' if gap else 'ADD',correct_aspect=False); bpy.ops.object.mode_set(mode='OBJECT')
    at=me.attributes.new('custom_normal','FLOAT_VECTOR','CORNER'); at.data.foreach_set('vector',Nn.astype(np.float32).ravel()); me.update(); l=me.uv_layers['lm']; uv=np.empty(n*2,np.float32); l.data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
    if s.meta.get('apart') and lm!='floor' and left:      # what lies on something else in the picture is cut loose and gets a piece of its own
        bad=lapped(P,uv)
        if bad:
            print('LAPPED',lm,len(bad),flush=True); cut=np.zeros(n,np.int64) if cut is None else cut
            for t in bad: cut[t*3:t*3+3]=4-left
            D.objects.remove(o); return lmuv(s,parts,lm,size,gap,cut,left-1)
    if getattr(s,'sew',False) and lm!='floor': uv=sew(P,uv,inv,rounds=int(s.sew)); l.data.foreach_set('uv',uv.astype(np.float32).ravel()); me.update()
    return o,uv
def bake(s,o,size,spp,mats,mid):
    im=D.images.new('b'+o.name,size,size,float_buffer=True,alpha=True); im.generated_color=(0,0,0,0); me=o.data; me.materials.clear()
    for k in mats:
        m=s.mat(k); me.materials.append(m); nd=m.node_tree.nodes; t=nd.get('BK') or nd.new('ShaderNodeTexImage'); t.name='BK'; t.image=im; nd.active=t
    me.polygons.foreach_set('material_index',np.asarray(mid,np.int32)); me.update(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; me.uv_layers['lm'].active=True; me.uv_layers['lm'].active_render=True
    c=s.s.cycles; c.samples=spp; c.use_adaptive_sampling=False; b=s.s.render.bake; b.use_pass_direct=True; b.use_pass_indirect=True; b.use_pass_color=False; b.margin=0; t=time.time(); bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},margin=0,use_clear=True); a=np.empty(size*size*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(size,size,4); D.images.remove(im); print('BAKED',o.name,size,spp,round(time.time()-t),'s',flush=True); return a[...,:3],a[...,3]>.5
def grow(a,ok,n=8):
    a=a.copy(); ok=ok.copy()
    for _ in range(n):
        S=np.zeros_like(a); C=np.zeros(ok.shape,np.float32)
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)): m=np.roll(ok,(dy,dx),(0,1)); S+=np.roll(a,(dy,dx),(0,1))*m[...,None]; C+=m
        q=(~ok)&(C>0); a[q]=S[q]/C[q][:,None]; ok|=q
    return a
LMR,LMP=6.0,1/2.6
def savehdr(a,path,q=92):
    from PIL import Image
    r=np.random.RandomState(1); e=np.clip(a/LMR,0,1)**LMP*255+r.rand(*a.shape[:2],1)-.5; Image.fromarray(np.clip(np.round(e[::-1]),0,255).astype(np.uint8)).save(path,quality=q,method=5); print('SAVED',path,os.path.getsize(path)//1024,'KB max',round(float(a.max()),2),'mean',round(float(a.mean()),3),flush=True)
def finish(s,pano=(0,0,14),floorsize=2048,nearsize=2048,farsize=1024,spp=96):
    t0=time.time(); f=1 if not QUICK else 2; floorsize//=f; nearsize//=f; farsize//=f; spp=spp if not QUICK else 24; spp=int(os.environ.get('SPP',spp))
    G=fulltris(s); 
    if os.environ.get('GEO'):      # shapes and course only, for driving tests
        zs=[1.4,20]; write(s,{k:v for k,v in G.items()},{},np.zeros((2,2,2,6,3)),None,(2,2,2,zs),pano); return
    for q in s.o:
        if q['lm'] not in('occ','none'): q['o'].hide_render=True
    layers={}; only='no' if s.base else os.environ.get('NEARONLY'); had=json.load(open(f'{OUT}{s.base or s.name}.json')).get('gap',[]) if only else []; s.gap=[lm for lm in('near','far') if not only or lm in only.split(',') or lm in had]      # a layer that keeps its light keeps its layout, and a place in other light uses the one of the place it is made from
    for lm,size in(('floor',floorsize),('near',nearsize),('far',farsize)):
        ks=[k for k in G if k[0]==lm]
        if ks: o,uv=lmuv(s,[G[k] for k in ks],lm,size,lm in s.gap); layers[lm]=(o,uv,ks,size)
    print('UNWRAPPED',round(time.time()-t0),'s',{k:len(v[1])//3 for k,v in layers.items()},flush=True)
    img={}
    if os.environ.get('NEARONLY'):   # the course changed a little: NEARONLY=near or floor,near lights only that again (NEARONLY=no nothing) and keeps the rest
        J=json.load(open(f'{OUT}{s.name}.json')); g=J['grid']; b=open(f'{OUT}{s.name}.bin','rb').read(); k=g['nx']*g['ny']*len(g['zs'])*18; keep=(b[g['o']:g['o']+k],b[g['h']:g['h']+k] if g['h'] is not None else None); layers_=layers; layers={k:v for k,v in layers.items() if k in os.environ['NEARONLY'].split(',')}
    # little cubes that record the light arriving from six sides, for everything that moves
    x0,x1,y0,y1,h=s.B; nx,ny=s.meta.get('probes',(30,24)) if not QUICK else (16,12); zs=s.meta.get('zs') or [1.4,6,14,24,36,52]; zs=[z for z in zs if z<h-4]; nz=len(zs); C=np.array([[x0+(i+.5)*(x1-x0)/nx,y0+(j+.5)*(y1-y0)/ny,z] for z in zs for j in range(ny) for i in range(nx)]); DV=[(1,0,0),(-1,0,0),(0,0,1),(0,0,-1),(0,-1,0),(0,1,0)]; cols=nx*6; S2=2; pw,ph=cols*S2,ny*nz*S2; ps=max(pw,ph); V_=[];F=[];UV=[]
    for n_,c in enumerate(C):
        i=n_%nx; j=n_//nx
        for d,dv in enumerate(DV):
            dv=np.array(dv,float); a=np.array((0,0,1.)) if abs(dv[2])<.5 else np.array((1.,0,0)); b=np.cross(dv,a); a=np.cross(b,dv); p=c+dv*.12; k=len(V_); V_+=[p-a*.1-b*.1,p+a*.1-b*.1,p+a*.1+b*.1,p-a*.1+b*.1]
            if np.dot(np.cross(V_[k+1]-V_[k],V_[k+2]-V_[k]),dv)<0: F.append((k+3,k+2,k+1,k))
            else: F.append((k,k+1,k+2,k+3))
            u,v=(i*6+d)*S2/ps,j*S2/ps; e=S2/ps; UV+=[(u,v),(u+e,v),(u+e,v+e),(u,v+e)]
    po=mesh('lm_probe',V_,F,None,False); po.data.uv_layers.new(name='lm').data.foreach_set('uv',np.array(UV,np.float32).ravel()); po.visible_shadow=False; po.visible_diffuse=False; po.visible_glossy=False; po.visible_camera=False
    deep=set()
    if s.meta.get('dig'):
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
        for n_,c in enumerate(C):
            q=Vector(c)
            for _ in range(24):      # through the cubes themselves
                hit,at,nor,_f,ob,_m=bpy.context.scene.ray_cast(dg,q,Vector((0,0,1)))
                if not hit or ob.name!=po.name: break
                q=at+Vector((0,0,.02))
            if hit and nor.z>.05: deep.add(n_)
        print('in the ground',len(deep),'of',len(C),flush=True)
    def pack_probe(a): a=a[:ph,:pw].reshape(ny*nz,S2,pw,3).mean(1).reshape(ny*nz,cols,S2,3).mean(2); return a.reshape(nz,ny,nx,6,3)
    def pas(tag,scale,sp):
        for lm,(o,uv,ks,size) in layers.items():
            if lm in os.environ.get('HAVE','').split(','): continue      # HAVE=floor,near,far: a run that was cut short goes on with the light pictures it has already saved
            mid=np.concatenate([np.full(len(G[k][0])//3,i) for i,k in enumerate(ks)]); a,ok=bake(s,o,size//scale,sp if lm!='far' else sp//2,[k[1] for k in ks],mid); a=np.minimum(a,LMR*2); a=oidn.denoise(grow(a,ok,6)); a=np.maximum(grow(a,ok,6),0); savehdr(a,f'{OUT}{s.name}_{lm}{tag}.webp',93 if not tag else 85)
        if os.environ.get('NEARONLY') and os.environ['NEARONLY']!='probe': return keep[1 if tag else 0]      # NEARONLY=probe: only the light for what moves
        q=pack_probe(bake(s,po,ps,sp*4,['white'],np.zeros(len(F),int))[0])
        for n_ in range(len(C)-nx*ny-1,-1,-1):       # meta dig (land with hills): a cube that lies in the ground takes the light of the one above it
            if n_ in deep: q[n_//(nx*ny),n_//nx%ny,n_%nx]=q[n_//(nx*ny)+1,n_//nx%ny,n_%nx]
        return q
    if os.environ.get('RESUME'): pr=np.load(f'/tmp/{s.name}_probe.npy'); write(s,G,layers,pr,None,(nx,ny,nz,zs),pano); print('DONE again',s.name,flush=True); return
    for l in s.hall: l.hide_render=True
    pr=pas('',1,spp); NO=os.environ.get('NEARONLY'); NO or np.save(f'/tmp/{s.name}_probe.npy',pr)
    if s.hall and not os.environ.get('NOHALL'):
        st=[(o,o.hide_render) for o in D.objects if o.type=='LIGHT']; bg=s.bg.inputs[1].default_value; s.bg.inputs[1].default_value=0; em=[]
        for o,_ in st: o.hide_render=o not in s.hall
        for m in D.materials:
            b=m.get('b')
            if b and m.node_tree.nodes[b].inputs['Emission Strength'].default_value and not m.get('hall'): i=m.node_tree.nodes[b].inputs['Emission Strength']; em.append((i,i.default_value)); i.default_value=0
        ph_=pas('_h',2,spp//2); s.bg.inputs[1].default_value=bg
        for i,v in em: i.default_value=v
        for o,v in st: o.hide_render=v
    else: ph_=None
    if NO:
        layers=layers_; write(s,G,layers,pr,ph_,(nx,ny,nz,zs),pano); print('DONE',s.name,round(time.time()-t0),'s',flush=True)
        if not os.environ.get('ENV'): return   # NEARONLY=no ENV=1: only what shiny things see
    # what shiny things see
    for q in s.o:
        if q['lm'] in('floor','near','far'): q['o'].hide_render=False
    for lm,(o,*_) in layers.items(): o.hide_render=True
    po.hide_render=True; sc=s.s; c=D.cameras.new('p'); co=D.objects.new('p',c); sc.collection.objects.link(co); sc.camera=co; c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; co.rotation_euler=(math.pi/2,0,-math.pi/2); c.clip_end=4000; sc.render.resolution_x,sc.render.resolution_y=1024//f,512//f; sc.cycles.samples=int(os.environ.get('PSPP',96))//f; sc.cycles.use_denoising='PSPP' in os.environ; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.filepath=f'/tmp/{s.name}_p.exr'; sc.view_settings.view_transform='Raw'
    for pi,pp in enumerate(s.meta.get('panos') or [pano]):   # a map with several places to look into has a panorama of each
        co.location=pp; bpy.ops.render.render(write_still=True); im=D.images.load(f'/tmp/{s.name}_p.exr'); im.colorspace_settings.name='Non-Color'; w_,h_=im.size; a=np.empty(w_*h_*4,np.float32); im.pixels.foreach_get(a); D.images.remove(im); savehdr(np.minimum(a.reshape(h_,w_,4)[...,:3],12),f'{OUT}{s.name}_env{pi if s.meta.get("panos") else ""}.webp',90)
    write(s,G,layers,pr,ph_,(nx,ny,nz,zs),pano); print('DONE',s.name,round(time.time()-t0),'s',flush=True)
def yup(a): return a[...,[0,2,1]]*np.array([1,1,-1])
FALLEN=('leaf','leafd','leafg','aut0','aut1','aut2','ly0','ly1','lg0','lg1')
def besides(s,L):
    """a fallen leaf has the light of the floor under it, which is black where a stone or a pot stands on it: such corners take the light from right beside"""
    f=f'{OUT}{s.base or s.name}_floor.webp'
    if not os.path.exists(f): return L
    from PIL import Image
    F=np.asarray(Image.open(f).convert('RGB')).max(2).astype(float); H,W=F.shape; x0,x1,y0,y1,_=s.B; at=lambda q:F[np.clip(((1-q[...,1])*H).astype(int),0,H-1),np.clip((q[...,0]*W).astype(int),0,W-1)]; T=L.reshape(-1,3,2).copy(); v=at(T); i=np.arange(len(T)); j=v.argmax(1); best=T[i,j]; b=v[i,j]
    for r in range(3,31,3):
        a=np.linspace(0,2*np.pi,16,endpoint=False); ring=T.mean(1)[:,None]+np.stack([np.cos(a)*r/(x1-x0),np.sin(a)*r/(y1-y0)],1)[None]; w=at(ring); k=w.argmax(1); m=(b<60)&(w[i,k]>=60); best[m]=ring[i,k][m]; b[m]=w[i,k][m]
    m=v<.6*b[:,None]; T[m]=np.repeat(best[:,None],3,1)[m]; return T.reshape(-1,2)
def write(s,G,layers,pr,ph_,gr,pano):
    blob=bytearray(); J=dict(name=s.name,bounds=s.B,lmr=LMR,lmp=round(1/LMP,4),meshes=[],cols=[],pano=list(map(float,yup(np.array(pano,float)))))
    def put(b): o=len(blob); blob.extend(b); blob.extend(b'\0'*(-len(blob)%4)); return o
    uvl={k:{} for k in layers}
    for lm,(o,uv,ks,size) in layers.items():
        i=0
        for k in ks: n=len(G[k][0]); uvl[lm][k]=uv[i:i+n]; i+=n
    x0,x1,y0,y1,_=s.B; tot=0
    for k,(P,Nn,U) in G.items():
        lm,name=k; Pq=yup(P); Nq=yup(Nn)
        if name in os.environ.get('DROP','-').split(','): continue
        if s.base and name not in s.own: continue      # a place in other light: its shapes are in the file of the place it is made from
        if lm=='share': L=np.stack([(P[:,0]-x0)/(x1-x0),(P[:,1]-y0)/(y1-y0)],1); lmn='floor'; L=besides(s,L) if name in FALLEN else L
        elif lm in layers: L=uvl[lm][k]; lmn=lm
        else: L=np.zeros((len(P),2)); lmn='none'
        us=max(1e-3,float(np.abs(U).max()))/32766; far_=np.abs(Pq).max(); sq=100 if far_<327 else 50 if far_<655 else 25 if far_<1310 else 10 if far_<3276 else 8; q=np.concatenate([np.clip(np.round(Pq*sq),-32767,32767),np.round(Nq*127),np.round(U/us),np.round(np.clip(L,0,1)*65535)],1).astype(np.int32); u,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); T=inv.reshape(-1,3); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]; n=len(u)
        T=T[np.argsort(T.min(1),kind='stable')]; r=dict(m=name,lm=lmn,v=n,i=T.size,us=us,**({} if sq==100 else {'q':1/sq})); z=np.zeros((n,1),np.int32); r['p']=put(np.concatenate([u[:,:3],z],1).astype('<i2').tobytes()); r['n']=put(np.concatenate([u[:,3:6],z],1).astype('i1').tobytes()); r['u']=put(u[:,6:8].astype('<i2').tobytes()); r['l']=put(u[:,8:10].astype('<u2').tobytes()); r['x']=put(T.astype('<u4' if n>65535 else '<u2').tobytes()); J['meshes'].append(r); tot+=len(T)
    C={}
    for q in s.o:
        if q['col'] and q['cm'] and not s.base: A=np.array(q['o'].matrix_world); v,t=q['cm']; v=v@A[:3,:3].T+A[:3,3]; C.setdefault(q['col'],[]).append((v,t if np.linalg.det(A[:3,:3])>0 else t[:,::-1]))
    ct=0
    for k,L in C.items():
        V_=[];T=[];n=0
        for v,t in L: V_.append(v); T.append(t+n); n+=len(v)
        V_=yup(np.concatenate(V_)).astype('<f4'); T=np.concatenate(T).astype('<u4'); J['cols'].append(dict(s=k,v=len(V_),i=T.size,p=put(V_.tobytes()),x=put(T.tobytes()))); ct+=len(T)
    b=lambda a:a if isinstance(a,bytes) else np.clip(np.round(np.clip(a/LMR,0,1)**LMP*255),0,255).astype(np.uint8).tobytes(); nx,ny,nz,zs=gr; J['grid']=dict(nx=nx,ny=ny,zs=zs,o=put(b(pr)),h=put(b(ph_)) if ph_ is not None else None)
    P=yup(s.P); U=yup(s.U); sty=sorted(set(s.St)); J['track']=dict(len=round(float(s.L[-1]),3),n=len(P),styles=sty,p=put(P.astype('<f4').tobytes()),u=put(U.astype('<f4').tobytes()),w=put(s.Wd.astype('<f4').tobytes()),st=put(np.array([sty.index(x) for x in s.St],np.uint8).tobytes()))
    if s.base: J['base']=s.base
    if layers: J['gap']=s.gap
    J.update(props=s.props,glows=s.glows,slots=s.slots,meta=s.meta,anim=s.anim); open(f'{OUT}{s.name}.bin','wb').write(blob); json.dump(J,open(f'{OUT}{s.name}.json','w'),separators=(',',':')); json.dump(MATS,open(OUT+'mats_'+s.name+'.json','w'),separators=(',',':')); print('WROTE',s.name,len(blob)//1024,'KB',tot,'tris',ct,'collider tris',len(J['meshes']),'meshes',len(s.props),'props',flush=True)
def look(s,path,loc,at_,lens=22,spp=24,w=960,h=540,ev=1.4):   # quick picture while building
    s.s.view_settings.look='AgX - Medium High Contrast'; s.s.view_settings.exposure=ev; s.s.cycles.sample_clamp_indirect=3; camera(loc,at_,lens); render(path,w,h,spp)
