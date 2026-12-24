# Feathers, for whoever in the park has some (duck.py, pigeon.py): single long ones for wings and tails, and small round ones that lie on a skin like tiles.
from beasts import *
COOL=np.array((.97,.985,1.03))      # what lies underneath gets its light from the sky
def unit(a): a=np.array(a,float); return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-12)
class Bird(Beast):
    def hair(s,*a,**k): super().hair(*a,**k); s.F[-1]=s.F[-1][:,::-1]      # the blades show their fronts
    def quill(s,root,d,up,L,w,W,col,seg=5,bend=0.,cup=.16,tone=(.72,.96,1.),rough=.62,tip=.42,shaft=.93,paint=None):
        """one long feather from root along d, its upper side towards up. W: how much each bone holds it. bend: its tip goes up by this much of its length. paint(t, side): a colour of its own along the feather"""
        root,d=np.array(root,float),unit(d); up=unit(np.array(up,float)-d*(np.array(up,float)@d)); side=np.cross(up,d); t=1-(1-np.linspace(0,1,seg+1))**1.7; wd=w/2*(1-.45*(1-np.minimum(t/.35,1))**2)*np.sqrt(np.maximum(0,1-np.maximum(0,(t-(1-tip))/tip)**2.2)); P,N,C=[],[],[]; base=rgb(col) if isinstance(col,str) else np.array(col)
        for i,u in enumerate(t):
            c=root+d*L*u+up*bend*L*u*u; n=unit(up-d*2*bend*u); k=np.interp(u,(0,.45,1),tone)
            for q in(-1,0,1): P.append(c+side*q*wd[i]-up*abs(q)*cup*wd[i]); N.append(unit(n+side*q*.38)); C.append((paint(u,q) if paint is not None else base)*k*(shaft if q==0 else 1)*(COOL if u<.3 else 1))
        F=[]
        for i in range(seg):
            a=i*3; b=a+3; last=wd[i+1]<1e-6
            for q in(0,1): F.append((a+q,a+q+1,b+q+(1 if q==0 else 0))); F+=[] if last else [(a+q,b+q+1,b+q) if q==0 else (a+q+1,b+q+1,b+q)]
        F=np.array(F); V=np.array(P); fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); F=np.where((fn@up>0)[:,None],F,F[:,::-1]); s.put(V,np.array(N),np.minimum(1,np.array(C)),rough,np.tile(np.array(W,float),(len(V),1)),F)
    def tiles(s,g,n,length,width,comb,col,seed=1,lie=.10,rough=.7,tone=(.70,.95,1.04)):
        """small round feathers all over the skin g, evenly, each lying on the next. comb(X, N): which way they lie. length(X, N): 0 for none"""
        v,t,N,C,W=g; q=np.random.RandomState(seed); a=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1); m=n*6; f=q.choice(len(t),m,p=a/a.sum()); r1,r2=np.sqrt(q.rand(m,1)),q.rand(m,1); b=np.c_[1-r1,r1*(1-r2),r1*r2]; mix=lambda A:np.einsum('ij,ijk->ik',b,A[t[f]]); X,Nn,W_,Cc=mix(v),unit(mix(N)),mix(W),mix(C); L=np.broadcast_to(length(X,Nn),(m,)).copy(); ok=L>.05; X,Nn,W_,L,Cc=X[ok],Nn[ok],W_[ok],L[ok],Cc[ok]
        gap=math.sqrt(a.sum()*ok.mean()/n)*.80; T=cKDTree(X); out=np.zeros(len(X),bool); keep=[]
        for i in range(len(X)):
            if out[i]: continue
            keep.append(i); out[T.query_ball_point(X[i],gap)]=True
            if len(keep)>=n: break
        X,Nn,W_,L,Cc=X[keep],Nn[keep],W_[keep],L[keep],Cc[keep]; n=len(X); L=L*q.uniform(.85,1.15,n); d=comb(X,Nn); d=unit(d-Nn*(d*Nn).sum(1,keepdims=True)); d=unit(d+q.normal(0,.07,(n,3))); e=np.cross(Nn,d); w=(width(X) if callable(width) else np.full(n,width))*q.uniform(.88,1.12,n); w=w[:,None]; L=L[:,None]
        at=lambda u,z,h:X+d*L*u+e*w*z+Nn*(L*h); P=np.stack([at(-.12,-.34,-.06),at(-.12,.34,-.06),at(.42,-.5,lie*.8),at(.42,.5,lie*.8),at(.84,-.40,lie*1.1),at(.84,.40,lie*1.1),at(1.,0,lie*1.1)],1).reshape(-1,3)
        c0=col(X,Nn,q,Cc); K=np.stack([c0*tone[0]*COOL,c0*tone[0]*COOL,c0*tone[1],c0*tone[1],c0*tone[2],c0*tone[2],c0*tone[2]],1).reshape(-1,3); NN=unit(np.stack([Nn,Nn,Nn-e*.22,Nn+e*.22,Nn-e*.15+d*.2,Nn+e*.15+d*.2,Nn+d*.3],1).reshape(-1,3)); F=(np.arange(n)[:,None,None]*7+np.array([[0,3,1],[0,2,3],[2,5,3],[2,4,5],[4,6,5]])[None]).reshape(-1,3); fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); F=np.where(((fn*NN[F[:,0]]).sum(1)>0)[:,None],F,F[:,::-1]); s.put(P,NN,np.clip(K,0,1),rough,np.repeat(W_,7,0),F); return n
    def size(s,k): s.B=[(n,p*k) for n,p in s.B]; s.V=[v*k for v in s.V]                                   # everything smaller or larger at the end
    def web(s,P,F,col,bone,rough=.4):
        """a thin skin through points: seen from both sides"""
        P=np.array(P,float); F=np.array(F); N=np.zeros_like(P); fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); [np.add.at(N,F[:,i],fn) for i in range(3)]; N=unit(N); F,N=(F,N) if N[:,2].mean()>0 else (F[:,::-1],-N); W=np.zeros((len(P),len(s.B))); W[:,s.at[bone]]=1; s.put(P,N,np.array([rgb(c) for c in col]) if isinstance(col,(list,tuple)) else rgb(col),rough,W,F)
