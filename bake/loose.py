# bake/loose.py <room> : what floats. Every piece of a thing that comes nearer than .15 to nothing else, and every cable, hose or wire with an end in the air (more than its own radius + .25 from anything).
import sys, os; room=sys.argv[1]; os.environ['GEO']='1'
import kit, numpy as np; from mathutils.bvhtree import BVHTree; from mathutils import Vector; T=[]; t0=kit.Room.tube
def tube(s,pts,r,m,cyc=False,*a,**k):
    pts=list(pts); n=len(s.o); o=t0(s,pts,r,m,cyc,*a,**k)
    if not cyc: T.append((n,[Vector(pts[0]),Vector(pts[-1])],r if not hasattr(r,'__len__') else max(r),m))
    return o
kit.Room.tube=tube
import importlib, bpy; mod=importlib.import_module(room); s=mod.s; dg=bpy.context.evaluated_depsgraph_get(); dg.update(); C=[]
for i,q in enumerate(s.o):
    if q['lm']=='phys' or q['m'] in('needle','glassfx'): continue
    e=q['o'].evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); M=np.array(q['o'].matrix_world); v=np.array([x.co[:] for x in me.vertices]).reshape(-1,3)@M[:3,:3].T+M[:3,3]; t=np.array([x.vertices[:] for x in me.loop_triangles],int).reshape(-1,3); e.to_mesh_clear()
    if not len(t): continue
    _,w=np.unique(np.round(v,3),axis=0,return_inverse=True); w=w.ravel(); p=np.arange(w.max()+1); a=w[t]   # islands: corners in the same place belong together
    while True:
        m=p[a].min(1); u=p.copy(); np.minimum.at(u,a.ravel(),np.repeat(m,3)); u=u[u]
        if (u==p).all(): break
        p=u
    g=p[a[:,0]]
    for k in np.unique(g):
        f=t[g==k]; j,h=np.unique(f,return_inverse=True); C.append(dict(i=i,m=q['m'],lm=q['lm'],v=v[j],t=h.reshape(-1,3),lo=v[j].min(0),hi=v[j].max(0)))
print('PIECES',len(C)); lo=np.array([c['lo'] for c in C]); hi=np.array([c['hi'] for c in C])
def bvh(c): c['b']=c.get('b') or BVHTree.FromPolygons([tuple(x) for x in c['v']],[tuple(map(int,x)) for x in c['t']]); return c['b']
def cand(l,h,d): return np.where(((lo<=np.array(h)+d)&(hi>=np.array(l)-d)).all(1))[0]
def pts(c):
    a,b,d=(c['v'][c['t'][:,k]] for k in range(3)); P=np.r_[c['v'],(a+b)/2,(b+d)/2,(a+b+d)/3]; return P if len(P)<900 else P[np.random.RandomState(1).choice(len(P),900,replace=False)]
R={}
for n,c in enumerate(C):
    if c['lo'][2]<.12: continue
    ok=False; P=pts(c)
    for k in cand(c['lo'],c['hi'],.15):
        if k==n: continue
        b=bvh(C[k]); ok=any(b.find_nearest(Vector(x),.15)[0] is not None for x in P)
        if not ok: B=bvh(c); ok=any(B.find_nearest(Vector(x),.15)[0] is not None for x in pts(C[k]))
        if ok: break
    if not ok: R.setdefault((c['m'],c['lm']),[]).append((c['lo']+c['hi'])/2)
print('IN THE AIR',sum(map(len,R.values())))
for (m,l),L in sorted(R.items(),key=lambda x:-len(x[1])): print(f'{len(L):5d} {m} {l}',' '.join(f'({x[0]:.0f},{x[1]:.0f},{x[2]:.1f})' for x in L[:8]))
E=[]
for i,ends,r,m in T:
    for e in ends if m not in('leaf','grass','bark','barkt') else ():   # tips of plants are free
        if e.z<r+.3: continue
        if not any(C[k]['i']!=i and bvh(C[k]).find_nearest(e,r+.25)[0] is not None for k in cand(e,e,r+.25)): E.append((m,e))
print('ENDS IN THE AIR',len(E)); print('\n'.join(f'  {m} ({e.x:.1f},{e.y:.1f},{e.z:.1f})' for m,e in E[:60]))
