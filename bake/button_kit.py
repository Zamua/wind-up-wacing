# What a big place out of doors needs besides homekit.py: pipes made straight away and boxes with fewer corners (first written for button.py).
from homekit import *
def tube_(self,pts,r,m,cyc=False,col=None,res=6,lm='near'):
    """the same pipe as in kit.py without Blender's curves, which are slow when there are thousands. r may be a list"""
    P=np.array(pts,float); n=len(P); R=np.broadcast_to(np.asarray(r,float),(n,)); T=np.roll(P,-1,0)-np.roll(P,1,0) if cyc else np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; k=max(4,res); u=np.cross(T[0],(0,0,1.) if abs(T[0][2])<.9 else (1.,0,0)); G=[]
    for i in range(n): u=u-T[i]*u.dot(T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); G.append([P[i]+R[i]*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*np.pi,k,endpoint=False)])
    if cyc: G.append(G[0])
    v,f=grid(np.array(G),True); f=[tuple(q) for q in f]
    if not cyc: f+=[tuple(range(k-1,-1,-1)),tuple(range((n-1)*k,n*k))]
    o=mesh('t',v,f,None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return self.add(o,m,col,lm)
def box_(was): return lambda self,c,d,m,col='wood',bev=.3,rot=(0,0,0),lm='near',seg=2: was(self,c,d,m,col,bev,rot,lm,seg if bev>.7 else 1)      # a small round edge needs one step
