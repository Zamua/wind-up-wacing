# What the laundromat and the movie theater share: materials, plates with round holes, folded cloth, laundry.
from mapkit import *
AN=json.load(open('/home/user/race/game/bake/artn.json')); Room.ART=dict(Room.ART,**AN)
M('artn','atlasn','#ffffff',.55,0,1,'#8a7a6a'); M('artng','atlasn','#ffffff',.18,0,1,'#8a7a6a'); M('scrn','atlasn','#ffffff',.25,0,1,'#506080',emit=1.5); M('litn','atlasn','#ffffff',.35,0,1,'#907060',emit=1.0)
M('vinyl','vinyl','#ffffff',.30,0,78,'#82a49c',surf='tile',ns=.6); M('perf','perf','#ffffff',.30,.85,6,'#8b9094'); M('cinecarpet','cinecarpet','#ffffff',.95,0,44,'#6a2f24',surf='rug'); M('velvet','velvet','#9c1626',.9,0,20,'#7c1220'); M('velvetd','velvet','#5c0d18',.95,0,20)
M('teal','paint','#2f8a90',.45,0,24); M('coral','paint','#e0614a',.45,0,24); M('butter','paint','#efe2bd',.6,0,40); M('mint','paint','#a9cdbd',.6,0,40); M('enamel','plain','#e9e7de',.20,0,16,'#e0ded4'); M('gasket','rubber','#22242a',.8,0,8); M('foam','plain','#f3f8fb',.55,0,16)
M('stagew','planks','#94785c',.35,0,60,'#5e4a38',surf='wood'); M('ply','wood','#c9a878',.6,0,40,'#a98a5c',surf='wood'); M('booth','planks','#7c6a58',.6,0,70,'#54483c',surf='wood'); M('wallp','velvet','#5b2230',.9,0,60,'#46202a'); M('hallfloor','vinyl','#6a4a48',.35,0,78,'#5a4040',surf='tile',ns=.6)
M('gold2','paint','#c99a45',.34,.75,24,'#a07a3a'); M('gunm','paint','#4a5056',.42,.7,24); M('pagew','paint','#efe6d2',.7,0,24); M('rope','fabric','#a58a5c',1,0,6); M('velvrope','velvet','#7d1424',.9,0,10); M('cream2','paint','#d8c39a',.6,0,40); M('corrw','plaster','#8d4a3f',.9,0,40,'#6f3a33'); M('boothwall','plaster','#7d8a86',.92,0,40,'#6c7774'); M('sky_','plaster','#16204a',.95,0,60,'#141c40'); M('filmr','plain','#2a1d18',.22,0,16)
CL=['#d5413a','#2f6fb0','#f0c04a','#3f9d6a','#e88ab0','#e9e2d2','#8a5bc6','#ef8a3a']
for k,c in enumerate(CL): M(f'cloth{k}','fabric',c,1,0,9); M(f'terry{k}','knit',c,1,0,4)
def holeplate(s,cx,cz,x0,x1,z0,z1,R,y,m,n=96,sg=1,lm='near',col=None):
    """an upright plate in the plane y, x0..x1 by z0..z1, with a round hole; it faces +y (sg 1) or -y (sg -1)"""
    a=np.linspace(0,2*np.pi,n,endpoint=False)+.001; v=[]
    for t in a:
        c,q=math.cos(t),math.sin(t); k=min(((x1-cx)/c if c>1e-6 else (x0-cx)/c if c<-1e-6 else 1e9),((z1-cz)/q if q>1e-6 else (z0-cz)/q if q<-1e-6 else 1e9)); v+=[(cx+R*c,y,cz+R*q),(cx+k*c,y,cz+k*q)]
    f=[]
    for i in range(n): j=(i+1)%n; f.append((2*i,2*j,2*j+1,2*i+1) if sg>0 else (2*i,2*i+1,2*j+1,2*j))
    for X in(x0,x1):      # the corners, which the spokes miss
        for Z in(z0,z1):
            t=math.atan2(Z-cz,X-cx)%(2*math.pi); i=int(np.searchsorted(a,t))%n; k=len(v); v.append((X,y,Z)); p,q=((i-1)%n)*2+1,i*2+1; f.append((p,q,k) if sg>0 else (p,k,q))
    return s.add(mesh('hp',v,f,None,False),m,col,lm)
def ring(s,c,R,r,m,ax='Y',lm='near',n=72,col=None): return s.tube([(c[0]+R*math.cos(t),c[1],c[2]+R*math.sin(t)) if ax=='Y' else (c[0]+R*math.cos(t),c[1]+R*math.sin(t),c[2]) if ax=='Z' else (c[0],c[1]+R*math.cos(t),c[2]+R*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)],r,m,True,col,8,lm)
def bore(s,cx,cz,R,y0,y1,m,n=72,lm='near'):     # the inside of a pipe along y
    a=np.linspace(0,2*np.pi,n+1); y=np.linspace(y0,y1,6); A_,Y_=np.meshgrid(a,y,indexing='ij'); v,f=grid(np.stack([cx+R*np.sin(A_),Y_,cz-R*np.cos(A_)],-1)); o=mesh('bore',v,f,None,True); uv=o.data.uv_layers.new(name='uv0')
    for li in o.data.loops: vi=li.vertex_index; i,j=divmod(vi,6); uv.data[li.index].uv=(a[i]*R/MATS[m]['scale'],y[j]/MATS[m]['scale'])
    q=dict(o=o,m='*',col=None,lm=lm,cm=None); o.data.materials.append(s.mat(m)); return s.add(o,m,None,lm)
def towels(s,x,y,z,n,rz=0,w=11,d=8,h=1.75,ks=None,col='cloth',mat='terry'):   # a stack of folded towels
    r=s.rng
    for i in range(n): s.box((x+r.uniform(-.35,.35),y+r.uniform(-.3,.3),z+(i+.5)*h),(w*r.uniform(.94,1),d*r.uniform(.94,1),h*.99),f'{mat}{(ks[i%len(ks)] if ks else r.randrange(8))}',None,.8,(0,0,rz+r.uniform(-.05,.05)),seg=3)
    s.add(box('b',(x,y,z+n*h/2),(w,d,n*h),None,None,0,(0,0,rz)),None,col,'phys')
def lump(s,x,y,z,q,m,seed,flat=.62,lm='near',col=None,n=26):    # something somebody dropped: cloth in folds
    a=np.linspace(0,2*np.pi,n,endpoint=False); b=np.linspace(0,np.pi,12); rr=np.random.RandomState(seed); ph=rr.rand(6)*6.28; P=[]
    for t in b: w=1+.16*np.sin(3*a+ph[0]+2*t)+.10*np.sin(5*a+ph[1]-3*t)+.07*np.sin(8*a+ph[2]+4*t); P.append(np.stack([q*np.sin(t)*np.cos(a)*w,q*np.sin(t)*np.sin(a)*w*(.8+.3*rr.rand()*0+.1),-q*flat*np.cos(t)*(1+.12*np.sin(4*a+ph[3]))],-1))
    v,f=grid(np.array(P),True); o=mesh('lump',v,[k[::-1] for k in f],None,True); o.location=(x,y,z); return s.add(o,m,col,lm)
def bump_up(o):
    if o.data.polygons[len(o.data.polygons)//2].normal.dot(o.data.polygons[len(o.data.polygons)//2].center)<0: o.data.flip_normals()
    return o
def soapbox(s,x,y,z,k,rz=0,h=15,w=11.2,d=4.8,rx=0): A=s.ART; return s.artbox((x,y,z+h/2 if not rx else z+d/2),(w,d,h),{'-y':A[f'soap{k}'],'+y':A[f'soap{k}'],'+x':A[f'soaps{k}'],'-x':A[f'soaps{k}']},'cream','prop',(rx,0,rz),.12,gloss='artng')
def signplane(s,k,c,w,h,facing,m='artn',t=.5): rz={'+x':0,'-x':math.pi,'+y':math.pi/2,'-y':-math.pi/2}[facing]; return s.artbox(c,(t,w,h),{'+x':s.ART[k]},'black',None,(0,0,rz),0,gloss=m)
