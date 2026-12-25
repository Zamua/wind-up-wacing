# python bake/rooftape.py <room>   tape on a roof or a bridge that took the light of the ground far below: it takes the light of the nearest tape lying on the ground
import sys,json,numpy as np
from PIL import Image
D='public/data/'; r=sys.argv[1]; J=json.load(open(D+r+'.json')); b=bytearray(open(D+r+'.bin','rb').read())
def pos(m): return np.frombuffer(bytes(b),'<i2',m['v']*4,m['p']).reshape(-1,4)[:,:3]*m.get('q',.01)
def tris(m): return np.frombuffer(bytes(b),'<u2' if m['v']<65536 else '<u4',m['i'],m['x']).reshape(-1,3)
F=[m for m in J['meshes'] if m['lm']=='floor']; G=np.concatenate([pos(m)[tris(m)] for m in F if not m['m'].startswith('tape')]); A,B,C=G[:,0],G[:,1],G[:,2]
d=(B[:,2]-C[:,2])*(A[:,0]-C[:,0])+(C[:,0]-B[:,0])*(A[:,2]-C[:,2]); ok=abs(d)>1e-6; A,B,C,d=A[ok],B[ok],C[ok],d[ok]
I=np.asarray(Image.open(f'{D}{r}_floor.webp').convert('RGB')).astype(float).mean(2); H,W=I.shape
for m in F:
    if m['m']!='tape': continue
    p=pos(m); l=np.frombuffer(bytes(b),'<u2',m['v']*2,m['l']).reshape(-1,2).copy(); up=np.zeros(len(p),bool)
    for k,s in enumerate(p):
        u=((B[:,2]-C[:,2])*(s[0]-C[:,0])+(C[:,0]-B[:,0])*(s[2]-C[:,2]))/d; v=((C[:,2]-A[:,2])*(s[0]-C[:,0])+(A[:,0]-C[:,0])*(s[2]-C[:,2]))/d; q=(u>=-1e-4)&(v>=-1e-4)&(u+v<=1.0001)
        up[k]=not q.any() or np.abs((u*A[:,1]+v*B[:,1]+(1-u-v)*C[:,1])[q]-s[1]).min()>1
    if up.any(): up|=np.array([((p[up]-q)**2).sum(1).min()<64 for q in p])      # the strip up to the edge too
    e=l/65535; L=I[np.clip(((1-e[:,1])*H).astype(int),0,H-1),np.clip((e[:,0]*W).astype(int),0,W-1)]; good=np.nonzero(~up&(L>np.median(L)*.9))[0]
    for k in np.nonzero(up)[0]: l[k]=l[good[np.argmin(((p[good]-p[k])**2).sum(1))]]
    b[m['l']:m['l']+l.nbytes]=l.tobytes(); print(r,'tape on roofs',up.sum(),'of',len(p))
open(D+r+'.bin','wb').write(b)
