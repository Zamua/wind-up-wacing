# What a piece of open country is made of: ground in one skin with paths and bare earth cut into it, hedges, trees, stones, boards, fences. Taken from park.py, for places that come after it.
#   import country as C; C.use(s, KH, ground, pd-fields ...); from country import *
from homekit import *
import base64
s=None; KH=6.; ground=None
def use(room,h,g): global s,KH,ground; s,KH,ground=room,h,g
def ss(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def pd(x,y,P):
    """how far from a line through the points P"""
    x,y=np.asarray(x,float),np.asarray(y,float); d=np.full(np.broadcast(x,y).shape,1e9)
    for (ax,ay),(bx,by) in zip(P,P[1:]): ux,uy=bx-ax,by-ay; t=np.clip(((x-ax)*ux+(y-ay)*uy)/(ux*ux+uy*uy+1e-9),0,1); d=np.minimum(d,np.hypot(x-ax-t*ux,y-ay-t*uy))
    return d
def spl(P,step=8.):
    P=np.array(P,float); G=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(len(P)-1):
        n_=max(2,int(np.linalg.norm(P[i+1]-P[i])/step))
        for t in np.linspace(0,1,n_,endpoint=False): a,b,c,d=G[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def cut(P,f):
    """a flat piece P, corners as rows with whatever they carry, cut in two along the line where f is 0: first what lies below"""
    lo,hi=[],[]; n=len(P)
    for k in range(n):
        a,b,u,v=P[k],P[(k+1)%n],f(P[k]),f(P[(k+1)%n]); (lo if u<0 else hi).append(a)
        if (u<0)!=(v<0): c=a+(b-a)*(u/(u-v)); lo.append(c); hi.append(c)
    return (lo if len(lo)>2 else None),(hi if len(hi)>2 else None)
def bx(x0,x1,y0,y1,z0,z1,m,col=None,bev=.3,lm='near'): return s.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,col,bev,lm=lm)
def solid(x0,x1,y0,y1,z0,z1,su='prop'): return bx(x0,x1,y0,y1,z0,z1,None,su,0,'phys')
def flat(x0,x1,y0,y1,z,m,lm='floor',col='tile',n=2): return flatp(s,x0,x1,y0,y1,z,m,lm,col,n)
def fix(o): b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return o
def hedge(x0,x1,y0,y1,h=58,seed=1,z=KH,lm='far',col='prop',size=(3.2,5.4),thick=30.):
    s.box(((x0+x1)/2,(y0+y1)/2,z+h/2-2),(abs(x1-x0)-5,abs(y1-y0)-5,h+1),'hedg',col,3,seg=2,lm=lm); q=np.random.RandomState(seed); a,b=abs(x1-x0),abs(y1-y0); n=int((a*h*2+b*h*2+a*b)/thick/1.75); size=(size[0]*1.18,size[1]*1.18); P=[]
    for _ in range(n):
        u,v,c=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(2,h); k=q.choice(5,p=np.array([b*h,b*h,a*h,a*h,a*b])/(2*b*h+2*a*h+a*b)); u=(x0,x1,u,u,u)[k]; v=(v,v,y0,y1,v)[k]; c=h if k==4 else c; P.append((u,v,z+c))
    leaves(s,P[::2],'hedg2',size,seed*5,lm); leaves(s,P[1::2],'hedg',size,seed*5+1,lm)
def tree_(x,y,H,R,cr,n,ms,seed,k=(6,10.5),col='prop',zb=None):
    zb=ground(x,y)-.5 if zb is None else zb; q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,20 if col else 9,endpoint=False); P=[]; zc=zb+H+cr*.36
    for z in (np.r_[np.linspace(0,8,5),np.linspace(14,H,9)] if col else np.linspace(0,H,4)): w=R*(1-.55*z/H)+R*.8*math.exp(-z/4.); P.append([(x+w*(1+.10*math.sin(5*t+z*.05))*math.cos(t)+math.sin(z*.03+seed)*1.5,y+w*(1+.10*math.sin(5*t+z*.05))*math.sin(t),z+zb) for t in a])
    v,f=grid(np.array(P),True); s.add(mesh('trunk',v,[g[::-1] for g in f],None,True),'barkt',col,'near' if col else 'far')
    for b in range(9 if col else 5): t=b*2.4+seed; z0=zb+H*q.uniform(.62,.98); L=cr*q.uniform(.7,1.1); up=L*q.uniform(.25,.7); u=np.linspace(0,1,6 if col else 3); s.tube([(x+(L*w)*math.cos(t+.3*w),y+(L*w)*math.sin(t+.3*w),z0+up*w**.8) for w in u],R*.38*(1-u*.86),'barkt',False,None,6,'far')
    for j,m in enumerate(ms):
        c=[]
        for _ in range(int(n*.82)//len(ms)): d=q.normal(0,1,3); d/=np.linalg.norm(d); w=q.uniform(.35,1)**.45; c.append((x+d[0]*w*cr*1.25,y+d[1]*w*cr*1.25,zc+d[2]*w*cr*.8+3*math.sin(d[0]*7)))
        leaves(s,c,m,(k[0]*1.09,k[1]*1.09),seed*7+j,'far')
def far_house(cx,cy,rz,w,m,rf,z1=240,d=300,rise=130):
    C,Sn=math.cos(rz),math.sin(rz); T=lambda u,v,z:(cx+u*C-v*Sn,cy+u*Sn+v*C,z); s.box(T(0,d/2,z1/2),(w,d,z1),m,None,0,(0,0,rz),lm='far'); s.add(fix(mesh('fr',[T(-w/2-16,-16,z1-14),T(w/2+16,-16,z1-14),T(w/2+16,d/2,z1+rise),T(-w/2-16,d/2,z1+rise),T(-w/2-16,d+16,z1-14),T(w/2+16,d+16,z1-14)],[(0,1,2,3),(3,2,5,4),(0,3,4),(1,5,2)],None,False)),rf,None,'far')
    for u in(-.31,.31):
        for z in(92,186): s.box(T(u*w,-1,z),(60,3,58),'glassd',None,0,(0,0,rz),lm='far'); [s.box(T(u*w+a,-2.4,z+b),(c,4,e),'trim',None,0,(0,0,rz),lm='far') for a,b,c,e in((-31,0,6,66),(31,0,6,66),(0,31,68,6),(0,-31,72,6),(0,0,3,58))]
def rock(x,y,R,z=None,m='rock',col='prop',sc=None,seed=0,n=14):      # a stone, a little out of round
    qz=np.random.RandomState(int(abs(x*7+y*13+seed))%9999); z=ground(x,y) if z is None else z; sc=sc or (qz.uniform(.9,1.3),qz.uniform(.8,1.1),qz.uniform(.55,.8)); p=qz.uniform(0,6.28,6); P=[]
    for b in np.linspace(-.5,math.pi/2,7): P.append([(x+R*sc[0]*math.cos(b)*math.cos(t)*(1+.10*math.sin(3*t+p[0])+.07*math.sin(5*t+p[1]+b*2)),y+R*sc[1]*math.cos(b)*math.sin(t)*(1+.10*math.sin(3*t+p[0])+.07*math.sin(5*t+p[2]+b*2)),z+R*sc[2]*math.sin(b)*(1+.08*math.sin(2*t+p[3]))) for t in np.linspace(0,2*np.pi,n,endpoint=False)])
    v,f=grid(np.array(P),True); s.add(fix(mesh('rk',v,f+[tuple(range(6*n,7*n))],None,True)),m,col,'near')
def _sp3(P,step):
    P=np.array(P,float); G=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(len(P)-1):
        n_=max(2,int(np.linalg.norm(P[i+1]-P[i])/step))
        for t in np.linspace(0,1,n_,endpoint=False): a,b,c,d=G[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o+[P[-1]]
def R2(cx,cy,rz): C,Sn=math.cos(rz),math.sin(rz); return lambda a,b,c=0:(cx+a*C-b*Sn,cy+a*Sn+b*C,c)
def bench_(x,y,rz,w=60,k=1.12):
    T=R2(x,y,rz); z0=ground(x,y); P=lambda a,b,c:T(a*k,b,z0+c*k); [s.box(P(-7+i*4.6,0,18.5),(3.8*k,w,1.4),'timb','prop',.3,(0,0,rz)) for i in range(4)]; [s.box(P(-10.5-i*.9,0,25+i*5),(1.3,w,3.9*k),'timb','prop',.3,(0,-.18,rz)) for i in range(3)]
    for b in(-w*.38,w*.38): s.box(P(4,b,8.6),(1.8,2.4,19),'iron','prop',.2,(0,0,rz)); s.box(P(-9.6,b,17.6),(1.8,2.4,40),'iron','prop',.2,(0,-.12,rz)); s.box(P(-3,b,17.0),(17,2.4,1.4),'iron',None,.1,(0,0,rz))
def ramp(a,b,w,m='timb',th=1.2):      # a board that leans on something: from a on the ground up to b
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); rz=math.atan2(d[1],d[0]); s.box(tuple((a+b)/2-np.array((0,0,th/2))),(L,w,th),m,'wood',.3,(0,-math.asin(d[2]/L),rz)); return rz
def bucket(x,y,z,R,m,lie=None): o=s.lathe((x,y,z),[(0,0),(R*.74,0),(R,R*1.7),(R*1.06,R*1.72),(R*1.06,R*1.86),(R*.94,R*1.86),(R*.68,R*.1),(0,R*.1)],m,'prop',28); lie and setattr(o,'rotation_euler',lie); return o
def boards(x0,x1,y,z0,z1,m,ax='x',th=2.4,step=9.):      # upright boards, seen from both sides
    n=max(1,int(round((x1-x0)/step))); h=(x1-x0)/n
    for i in range(n): c=x0+(i+.5)*h; s.box((c,y+(i%2)*.5,(z0+z1)/2) if ax=='x' else (y+(i%2)*.5,c,(z0+z1)/2),(h-.3,th,z1-z0) if ax=='x' else (th,h-.3,z1-z0),m,None,.25)
    s.box(((x0+x1)/2,y,(z0+z1)/2) if ax=='x' else (y,(x0+x1)/2,(z0+z1)/2),(x1-x0,th,z1-z0) if ax=='x' else (th,x1-x0,z1-z0),None,'prop',0,lm='phys')
def pot(x,y,z,R,m='bkP'): s.lathe((x,y,z),[(0,0),(R*.72,0),(R,R*1.5),(R*1.14,R*1.5),(R*1.14,R*1.9),(R*.96,R*1.9),(R*.9,R*1.5),(0,R*1.4)],m,'prop',20)
def flowerc(x,y,z,m,R=1.,seed=0):      # a cushion of flowers, seen from very close by: leaves all over, down to the ground
    qz=np.random.RandomState(seed); D=lambda n,k,lo:[(x+R*7.1*k*math.sin(t)*math.cos(b),y+R*7.1*k*math.sin(t)*math.sin(b),z+R*6.*k*math.cos(t)+.3) for t,b in zip(np.arccos(qz.uniform(lo,1,n)),qz.uniform(0,6.283,n))]
    leaves(s,D(150,.95,0),'lg1',(.7*R,1.25*R),seed+1,'near',1.); leaves(s,D(110,1.,.05),'lg0',(.6*R,1.1*R),seed+2,'near',.9); leaves(s,D(120,1.06,.25),m,(.6*R,1.*R),seed,'near',.6); s.lathe((x,y,z-R*.3),[(6.1*R,0),(6.5*R,1.8*R),(5.4*R,3.9*R),(3*R,5.4*R),(0,5.9*R)],'hedg',None,26)
def log(P,R,m='barkt',top=.66,col='wood',n=12,cap=True):
    """a limb with a flat back: rot and rain and many feet"""
    P=np.array(P,float); R=np.broadcast_to(np.asarray(R,float),(len(P),)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); G=[]
    for p,t,w in zip(P,T,R):
        side=np.cross(t,(0,0,1.)); side/=np.linalg.norm(side); up=np.cross(side,t); G.append([p+side*w*math.cos(b)+up*min(w*math.sin(b),w*top)-up*w*top for b in np.linspace(0,2*np.pi,n*2,endpoint=False)])
    v,f=grid(np.array(G),True); f=[tuple(q) for q in f]; k=2*n
    if cap: f+=[tuple(range(k-1,-1,-1)),tuple(range((len(P)-1)*k,len(P)*k))]
    s.add(fix(mesh('log',v,f,None,True)),m,col,'near'); return P
def heights(X0,X1,Y0,Y1,Hx,d=12):
    """the table of heights, and ground(x,y): what one stands on, straight between the corners of the grid as in the page (src/open/land.js)"""
    gx,gy=np.arange(X0,X1+1,d),np.arange(Y1,Y0-1,-d); HG=Hx(*np.meshgrid(gx,gy,indexing='ij'))
    def ground(x,y):
        x,y=np.asarray(x,float),np.asarray(y,float); u=np.clip((x-X0)/d,0,len(gx)-1.001); v=np.clip((Y1-y)/d,0,len(gy)-1.001); i,j=u.astype(int),v.astype(int); a,b=u-i,v-j; z=HG[i,j]*(1-a)*(1-b)+HG[i+1,j]*a*(1-b)+HG[i,j+1]*(1-a)*b+HG[i+1,j+1]*a*b; return z if z.ndim else float(z)
    q=np.clip(np.round((HG+20)*256),0,65535).astype('<u2'); return gx,gy,HG,ground,dict(x=X0,y=Y1,d=d,nx=len(gx),ny=len(gy),z=base64.b64encode(q.tobytes()).decode(),base=-20,k=256)
def skin(gx,gy,fields,names,holes=()):
    """the ground in one skin. fields(x,y) -> p, w: where p is below 0 lies names[1] (a path), else where w is below 0 names[2] (bare earth), else names[0]. names: (material, surface). Nothing lies on top of anything, so nothing flickers and nobody stands higher than they look"""
    D_=gx[1]-gx[0]; X0,Y1=gx[0],gy[0]; G_=[([],[],{}) for _ in range(3)]; n=2; kind=lambda p,w:np.where(p<0,1,np.where(w>=0,0,2))
    def put(k,P):
        V_,F,ix=G_[k]; f=[]
        for x,y,z,*_ in P:
            q=(round(x*200),round(y*200))
            if q not in ix: ix[q]=len(V_); V_.append((x,y,z))
            if ix[q] not in f: f.append(ix[q])
        len(f)>2 and F.append(tuple(f))
    m=n*(len(gx)-1)+1,n*(len(gy)-1)+1; fx,fy=np.meshgrid(X0+np.arange(m[0])*D_/n,Y1-np.arange(m[1])*D_/n,indexing='ij'); p,w=fields(fx,fy); k=kind(p,w); Z=ground(fx,fy); A=np.stack([fx,fy,Z,p,w],-1)
    plain=lambda i,j:not(0<=i<len(gx)-1 and 0<=j<len(gy)-1) or (k[i*n:i*n+n+1,j*n:j*n+n+1]==k[i*n,j*n]).all()
    def seam(P):      # a path ends in a straight line, on whose other side grass meets earth: the corner they have there it needs as well, or the sky glints through
        R=[]
        for a,b in zip(P,P[1:]+P[:1]):
            R.append(a)
            if abs(a[3])<1e-9 and abs(b[3])<1e-9 and (a[4]<0)!=(b[4]<0): R.append(a+(b-a)*(a[4]/(a[4]-b[4])))
        return R
    for i in range(len(gx)-1):
        for j in range(len(gy)-1):
            x,y=gx[i]+D_/2,gy[j]-D_/2
            if any(h[0]<x<h[1] and h[2]<y<h[3] for h in holes): continue
            a,b=i*n,j*n; q=k[a:a+n+1,b:b+n+1]
            if (q==q[0,0]).all():      # with a corner in the middle of each side behind which the ground is cut finer
                P=[]
                for c0,mid,di,dj in((A[a,b+n],A[a+1,b+n],0,1),(A[a+n,b+n],A[a+n,b+1],1,0),(A[a+n,b],A[a+1,b],0,-1),(A[a,b],A[a,b+1],-1,0)): P+=[c0] if plain(i+di,j+dj) else [c0,mid]
                put(q[0,0],P); continue
            for c in range(a,a+n):
                for d in range(b,b+n):
                    q=k[c:c+2,d:d+2]
                    if (q==q[0,0]).all(): put(q[0,0],[A[c,d+1],A[c+1,d+1],A[c+1,d],A[c,d]]); continue
                    for t in([A[c,d+1],A[c+1,d+1],A[c+1,d]],[A[c,d+1],A[c+1,d],A[c,d]]):
                        g,o=cut(t,lambda v:v[3]); g and put(1,seam(g))
                        if not o: continue
                        u,o=cut(o,lambda v:v[4]); o and put(0,o); u and put(2,u)
    h=6.; N_=lambda x,y:np.stack([ground(x-h,y)-ground(x+h,y),ground(x,y-h)-ground(x,y+h),np.full(np.shape(x),2*h)],-1)
    for (m_,su),(V_,F,_) in zip(names,G_):
        if not F: continue
        o=mesh('land',V_,F,None,True)
        if o.data.polygons[0].normal.z<0: o.data.flip_normals()
        v=np.array(V_); v=N_(v[:,0],v[:,1]); v/=np.linalg.norm(v,axis=1,keepdims=True); o.data.normals_split_custom_set_from_vertices(v); s.add(o,m_,su,'floor'); print('LAND',m_,len(F),flush=True)
def edges(ex_,ey_,ed): return dict(d=4,n=[int(v) for v in ed.shape],z=base64.b64encode(np.clip(np.round((ed+2)*8),0,255).astype(np.uint8).tobytes()).decode())      # for the grass: how far it is to where none grows
def rails(P,h=(26,48),step=70,m='timd',hgt=60,w=4.4):      # a field fence: posts, and rails high enough for a car to pass below
    P=spl(P,step); z=[ground(*p) for p in P]
    for i,(p,z_) in enumerate(zip(P,z)): s.box((p[0],p[1],z_+hgt/2-4),(w+1.4,w+1.4,hgt+8),m,'prop',.5,(0,0,i*.3)); 
    for k_ in h:
        for (a,za),(b,zb) in zip(zip(P,z),list(zip(P,z))[1:]): L=np.linalg.norm(b-a); s.box(((a[0]+b[0])/2,(a[1]+b[1])/2,(za+zb)/2+k_+math.sin(a[0])*.8),(L+3,1.8,w),m,'prop',.3,(0,-math.atan2(zb-za,L),math.atan2(b[1]-a[1],b[0]-a[0])))
def fieldgate(s,x,y,h,post,wood,solid):      # five bars, hung so high that whatever is small passes below. The park and the fields have the same one, in the same spot
    bar=lambda x0,x1,y0,y1,z0,z1,b:s.box(((x0+x1)/2,(y0+y1)/2,h+(z0+z1)/2),(x1-x0,y1-y0,z1-z0),wood,None,b)
    for e in(1,-1): s.box((x+e*89,y,h+46),(12,12,96),post,'prop',1.); s.box((x+e*89,y,h+95),(14,14,4),post,None,1.2)
    s.box((x,y,h-1.4),(166,9,3.3),post,None,.2)      # an old sleeper under it, level with the ground: here the soil changes
    for z,k in((46,5),(59,5),(73,5),(88,5),(104,6)): bar(x-82,x+82,y-1.4,y+1.4,z,z+k,.3)
    for o in(-80,80): bar(x+o-3,x+o+3,y-2,y+2,44,112,.4)
    a,b=np.array((x-78,y+2.4,h+48)),np.array((x+78,y+2.4,h+104)); L=np.linalg.norm(b-a); s.box(tuple((a+b)/2),(L,1.6,5),wood,None,.3,(0,-math.asin((b-a)[2]/L),0)); solid(x-82,x+82,y-2,y+2,h+45,h+400)
