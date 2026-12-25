# python3 bake/splice.py <room> <folder>: takes only the light for what moves (NEARONLY=probe, baked into <folder>) over into public/data. The pictures of the light belong to the machine that packed them, so those stay
import json,sys
r,d=sys.argv[1:]; O=f'public/data/{r}'; N=f'{d}/{r}'; J=json.load(open(O+'.json')); b=open(O+'.bin','rb').read(); G=json.load(open(N+'.json'))['grid']; c=open(N+'.bin','rb').read(); k=G['nx']*G['ny']*len(G['zs'])*18; g=dict(G)
for q in('o','h'):
    if G[q] is not None: b+=bytes(-len(b)%4); g[q]=len(b); b+=c[G[q]:G[q]+k]
J['grid']=g; open(O+'.bin','wb').write(b); json.dump(J,open(O+'.json','w'),separators=(',',':')); print('SPLICED',r,k)
