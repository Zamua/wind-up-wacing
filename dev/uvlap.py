# python3 dev/uvlap.py <room> ...: two surfaces that share a place in a light picture (a spiral seen from above lies on top of itself): one gets the light of the other. Says where in the game they are
import json,sys,numpy as np
R=2048
for r in sys.argv[1:]:
    J=json.load(open(f'public/data/{r}.json')); b=open(f'public/data/{r}.bin','rb').read(); L={}
    for m in J['meshes']:
        if m['lm'] in('near','far'): L.setdefault(m['lm'],[]).append(m)
    for lm,M in L.items():
        P=[];U=[];N=[]
        for m in M:
            n=m['v']; p=np.frombuffer(b,'<i2',n*4,m['p']).reshape(-1,4)[:,:3]*m.get('q',.01); l=np.frombuffer(b,'<u2',n*2,m['l']).reshape(-1,2)/65535; x=np.frombuffer(b,'<u4' if n>65535 else '<u2',m['i'],m['x']).reshape(-1,3); P.append(p[x]); U.append(l[x]); N+=[m['m']]*len(x)
        P=np.concatenate(P); U=np.concatenate(U)*R; own=np.full(R*R,-1,np.int32); hit={}
        for t in range(len(U)):
            a,c,d=U[t]; x0,y0=np.floor(U[t].min(0)).astype(int); x1,y1=np.ceil(U[t].max(0)).astype(int); A=(c[0]-a[0])*(d[1]-a[1])-(d[0]-a[0])*(c[1]-a[1])
            if abs(A)<.5 or x1-x0>1500: continue
            X,Y=np.meshgrid(np.arange(max(0,x0),min(R,x1))+.5,np.arange(max(0,y0),min(R,y1))+.5); w1=((X-a[0])*(d[1]-a[1])-(d[0]-a[0])*(Y-a[1]))/A; w2=((c[0]-a[0])*(Y-a[1])-(X-a[0])*(c[1]-a[1]))/A; k=(w1>.02)&(w2>.02)&(w1+w2<.98)
            if not k.any(): continue
            i=(Y[k].astype(int)*R+X[k].astype(int)); o=own[i]
            for q in np.unique(o[o>=0]):
                if np.linalg.norm(P[q].mean(0)-P[t].mean(0))>3: g=(N[t],N[q],*np.round(P[t].mean(0)/12).astype(int)*12); hit[g]=hit.get(g,0)+int((o==q).sum())
            own[i]=t
        H=sorted(hit.items(),key=lambda x:-x[1]); print(r,lm,'texels shared',sum(hit.values()),*[f'{g[0]}/{g[1]} at {tuple(int(v) for v in g[2:])}: {n}' for g,n in H[:8]],sep='\n   ' if H else ' ')
