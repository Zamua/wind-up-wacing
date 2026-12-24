# python bake/tape.py <room>   lifts the black specks where two strips of tape lie over each other (in the lightmaps of furniture tops)
import sys,json,numpy as np
from PIL import Image,ImageDraw
D='public/data/'; r=sys.argv[1]; J=json.load(open(D+r+'.json')); B=open(D+r+'.bin','rb').read()
for tag in ['near','near_h']:
    p=f'{D}{r}_{tag}.webp'; I=Image.open(p).convert('RGB'); W,H=I.size; A=np.asarray(I).astype(np.float32).copy(); n=0
    for m in J['meshes']:
        if m['m']!='tape' or m['lm']!='near': continue
        uv=np.frombuffer(B,'<u2',m['v']*2,m['l']).reshape(-1,2)/65535; ix=np.frombuffer(B,'<u2' if m['v']<65536 else '<u4',m['i'],m['x']).reshape(-1,3); par=list(range(m['v']))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for t in ix: par[f(t[0])]=f(t[1]); par[f(t[1])]=f(t[2])
        G={}
        for t in ix: G.setdefault(f(t[0]),[]).append(t)
        for T in G.values():
            P=[[(uv[k][0]*W,(1-uv[k][1])*H) for k in t] for t in T]; q=np.array(P).reshape(-1,2); x0,y0=np.maximum(np.floor(q.min(0)).astype(int)-3,0); x1,y1=np.ceil(q.max(0)).astype(int)+3; M=Image.new('L',(x1-x0,y1-y0)); d=ImageDraw.Draw(M)
            for t in P: d.polygon([(a-x0,b-y0) for a,b in t],fill=1,outline=1)
            M=np.asarray(M)[:H-y0,:W-x0]>0; S=A[y0:y1,x0:x1]; L=S.mean(2)
            # compare each texel with the strip near it, along its length
            ys,xs=np.nonzero(M); v=L[ys,xs]; bad=np.zeros(len(v),bool); R=max(W/2048*26,8)
            for i in range(len(v)):
                w=(abs(ys-ys[i])<R)&(abs(xs-xs[i])<R); bad[i]=v[i]<np.percentile(v[w],70)*.72
            if not bad.any() or bad.all(): continue
            n+=bad.sum(); g=~bad
            for i in np.nonzero(bad)[0]:
                d2=(ys[g]-ys[i])**2+(xs[g]-xs[i])**2; k=np.argsort(d2)[:24]; S[ys[i],xs[i]]=S[ys[g][k],xs[g][k]].mean(0)
            # the gutter round the strip follows it
            Mb=M.copy()
            for _ in range(3):
                e=np.zeros_like(Mb); e[1:]|=Mb[:-1]; e[:-1]|=Mb[1:]; e[:,1:]|=Mb[:,:-1]; e[:,:-1]|=Mb[:,1:]; e&=~Mb
                for y,x in zip(*np.nonzero(e)):
                    a=S[max(y-1,0):y+2,max(x-1,0):x+2][Mb[max(y-1,0):y+2,max(x-1,0):x+2]]; S[y,x]=a.mean(0)
                Mb|=e
    print(r,tag,'texels lifted',n)
    if n: Image.fromarray(np.clip(np.round(A),0,255).astype(np.uint8)).save(p,quality=95,method=5)
