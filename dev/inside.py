# Looks for things built inside out: looking down on the room and around from the course, does any ray first meet the back of a surface? python dev/inside.py <room>
import bpy, json, sys, os, math, numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
room=sys.argv[1]; D=os.environ.get('DD','public/data'); J=json.load(open(f'{D}/{room}.json')); B=open(f'{D}/{room}.bin','rb').read(); mats=json.load(open(f'{D}/mats_{room}.json')); two={'blanket','curtain','fabric2','nightsky'}
V=[]; F=[]; W=[]; k=0
for i,m in enumerate(J['meshes']):
    P=np.frombuffer(B,'<i2',m['v']*4,m['p']).reshape(-1,4)[:,:3]*.01; x=np.frombuffer(B,'<u4' if m['v']>65535 else '<u2',m['i'],m['x']).reshape(-1,3).astype(int); V.append(P); F.append(x+k); W+=[i]*len(x); k+=len(P)
V=np.concatenate(V); F=np.concatenate(F); N=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); T=BVHTree.FromPolygons(V.tolist(),F.tolist(),all_triangles=True); seen={}; rays=0
def cast(o,d,who):
    global rays; rays+=1; p,_,i,t=T.ray_cast(o,d,900)
    if i is None or t<.02: return
    m=J['meshes'][W[i]]; n=N[i]
    if who=='above':   # started inside something solid?
        _,_,j,_=T.ray_cast(o,-d,900)
        if j is not None and N[j]@np.array(-d)>0: return
    if m['m'] in two or mats.get(m['m'],{}).get('alpha') or n[0]*d[0]+n[1]*d[1]+n[2]*d[2]<=1e-3*math.sqrt(n@n): return
    k=(m['m'],round(p[0]/12),round(p[1]/12),round(p[2]/12)); e=seen.setdefault(k,[0,1e9,None,None,m['lm']]); e[0]+=1
    if t<e[1]: e[1]=t; e[2]=p; e[3]=who
b=J['bounds']; top=float(os.environ.get('TOP',0)) or b[4]*.98
for h in (top,top*.5,20):
    for x in np.arange(b[0]+1,b[1],2.): [cast(Vector((x,h,-y)),Vector((0,-1,0)),'above') for y in np.arange(b[2]+1,b[3],2.)]
t=J['track']; P=np.frombuffer(B,'<f4',t['n']*3,t['p']).reshape(-1,3); M=120; Q=[Vector((math.cos(a)*math.sqrt(1-y*y),y,math.sin(a)*math.sqrt(1-y*y))) for y,a in((1-2*(i+.5)/M,i*2.39996) for i in range(M))]
for i in range(0,t['n'],max(1,t['n']//260)): [cast(Vector((P[i][0],P[i][1]+3.6,P[i][2])),d,f"s{round(i/t['n']*t['len'])}") for d in Q]
L=sorted(seen.items(),key=lambda e:-e[1][0]); print(f'{room}: {rays} rays, {sum(e[0] for _,e in L)} meet a back, in {len(L)} places')
for (m,*_),(n,d,p,who,lm) in L[:int(os.environ.get('L',25))]: print(f'  {n:4d} {m} {lm} at blender ({p[0]:.1f}, {-p[2]:.1f}, {p[1]:.1f}) seen from {who}, {d:.1f} away')
