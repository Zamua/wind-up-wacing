# bake/clash.py <room> : which things in a room stand inside each other or inside the floor, and how deep. Lines are those of the room's file (and of common.py / kit.py for the helpers).
import sys, traceback, os; room=sys.argv[1]; os.environ['GEO']='1'
import kit; from mathutils.bvhtree import BVHTree
def where():
    L=[]
    for f in traceback.extract_stack():
        b=os.path.basename(f.filename)
        if b in(room+'.py','common.py') or (b=='kit.py' and f.name in('build','supports','support','book','block','can','sweep','tapes','startline','skirt')): L.append(f'{b[:-3] if b!=room+".py" else "L"}{f.lineno}{"" if f.name=="<module>" else ":"+f.name}')
    return '>'.join(L[-3:])
class L_(list):
    def append(s,d): d['at']=where(); list.append(s,d)
i0=kit.Room.__init__
def init(s,*a): i0(s,*a); s.o=L_()
kit.Room.__init__=init
import importlib, numpy as np, bpy; from mathutils import Vector
mod=importlib.import_module(room); s=mod.s; dg=bpy.context.evaluated_depsgraph_get(); dg.update(); O=[]
for i,q in enumerate(s.o):
    if q['lm'] in('occ','phys','none') and q['m']!='needle': continue
    if q['m']=='needle': continue
    e=q['o'].evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); M=np.array(q['o'].matrix_world); v=np.array([x.co[:] for x in me.vertices]).reshape(-1,3)@M[:3,:3].T+M[:3,3]; t=np.array([x.vertices[:] for x in me.loop_triangles]).reshape(-1,3); e.to_mesh_clear()
    if not len(t): continue
    a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]]; ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2; rs=np.random.RandomState(i); n=int(min(900,max(60,ar.sum()*1.2))); k=rs.choice(len(t),n,p=ar/ar.sum()); u=rs.rand(n,2); u=np.where(u.sum(1,keepdims=True)>1,1-u,u); P=a[k]+(b[k]-a[k])*u[:,:1]+(c[k]-a[k])*u[:,1:]; P=np.r_[P,v if len(v)<200 else v[rs.choice(len(v),200)]]
    O.append(dict(i=i,q=q,at=q.get('at') or '?'+str(q['m']),v=v,t=t,P=P,lo=v.min(0),hi=v.max(0),bvh=BVHTree.FromPolygons([tuple(x) for x in v],[tuple(map(int,x)) for x in t])))
def inside(b,p):   # odd number of walls in two directions
    for d in((.13,.07,.99),(.91,.38,.17)):
        o=Vector(p); d=Vector(d).normalized(); n=0
        while n<40:
            h=b.ray_cast(o,d)
            if h[0] is None: break
            n+=1; o=h[0]+d*1e-3
        if n%2==0: return False
    return True
print('OBJECTS',len(O)); fl=[]
for o in O:
    if o['q']['lm']=='floor' or o['hi'][2]<.8: continue
    if o['lo'][2]<-.04 and o['at'].find('shell')<0 and o['at'].find('window')<0: fl.append(f"{o['at']} {o['q']['m']} lowest {o['lo'][2]:.2f} highest {o['hi'][2]:.1f} at {((o['lo']+o['hi'])/2).round(0)[:2]}")
print('UNDER THE FLOOR',len(fl)); print('\n'.join(fl[:60])); R=[]
def grp(o): return 'track' if o['at'].endswith((':build',':sweep')) else 'support' if 'support' in o['at'] else 'thing'
for A in O:
    for B in O:
        if A is B or A['q']['m']==B['q']['m']=='x': continue
        if (A['lo']>B['hi']-.1).any() or (B['lo']>A['hi']-.1).any() or B['q']['lm']=='floor': continue
        if 'shell' in A['at'] and 'shell' in B['at']: continue
        P=A['P']; k=((P>B['lo'])&(P<B['hi'])).all(1)
        if not k.any(): continue
        m=0;n=0;bp=None
        for p in P[k]:
            if inside(B['bvh'],p):
                h=B['bvh'].find_nearest(Vector(p)); d=h[3] or 0; n+=1
                if d>m: m=d; bp=p
        if m>.3: R.append((m,n/len(P),A,B,bp))
R.sort(key=lambda r:-r[0]); seen={}; T=s.P
for m,f,A,B,p in R:
    key=(A['at'],B['at']); seen.setdefault(key,[]).append((m,f,p,A,B))
print('PAIRS',len(R),'kinds',len(seen))
for (a,b),L in sorted(seen.items(),key=lambda x:(-('track' in(grp(x[1][0][3]),grp(x[1][0][4]))),-('support' in(grp(x[1][0][3]),grp(x[1][0][4]))),-x[1][0][0])):
    m,f,p,A,B=L[0]; j=int(np.argmin(((T-p)**2).sum(1))); print(f"{grp(A)}/{grp(B)} {a} [{A['q']['m']}] in {b} [{B['q']['m']}] x{len(L)} depth {m:.1f} share {f:.2f} at {np.round(p,1)} s{s.L[j]:.0f} dist {np.linalg.norm(T[j]-p):.0f}")

# walls that cross each other: anything against the course, and supports against furniture
print('CROSSINGS'); C={}
for A in O:
    if grp(A)=='thing': continue
    for B in O:
        if A is B or B['q']['lm']=='floor' or (grp(B)=='track') or (grp(B)=='support' and grp(A)=='support'): continue
        if (A['lo']>B['hi']).any() or (B['lo']>A['hi']).any(): continue
        ov=A['bvh'].overlap(B['bvh'])
        if ov: c=np.array([A['v'][A['t'][i]].mean(0) for i,_ in ov]); C.setdefault((grp(A),A['at'].split('>')[-1],A['q']['m'],B['at'],B['q']['m']),[]).append((c.min(0),c.max(0),B,A))
for k,L in sorted(C.items()):
    for lo,hi,B,A in L:
        m=(lo+hi)/2; j=int(np.argmin(((T-m)**2).sum(1))); print(k[0],k[1],k[2],'x',k[3],k[4],'from',lo.round(1),'to',hi.round(1),f's{s.L[j]:.0f}','top of it',B['hi'][2].round(1))
