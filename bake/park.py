# THE OPEN STORY, the park at noon: the old oak and the picnic under it, the pond with its island, the creek that cuts the park in two, and the playground with the sandbox. What happens here: src/open/park/README.md (spoilers).
# Coordinates are those of bake/button.py: x east, y north, 1 unit = 1.75 cm. The wall towards the shops stands at y -196, Chestnut Road lies in the west. Tall grass, water, animals and everybody else are drawn in the page.
from homekit import *
from farkit import strip
from country import fieldgate
import button_kit as BK, base64
from button_kit import toad,toadsign,holed,TX,TW,TH,TZ
Room.tube=BK.tube_; Room.box=BK.box_(Room.box)
X0,X1,Y0,Y1=900,2112,-1292,48; KH,WL,GY=6.,1.2,-196      # WL: how high the water stands
s=Room('park',(X0,X1,Y0,Y1,470)); r=s.rng; SUN=(.42,-.62,.88); s.meta.update(zs=[-12,-6,1.4,7.6,14,27,46,80,130,210],baseSurf='tile',base=-20.,probes=(76,84),far=2900)
hour(s,SUN,'#5f9bdc','#dfe6ea','#fff0c8',1.9,1.1,6); sun=light('SUN',(0,0,0),6.2,(1.,.90,.74),.022); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
# ---- materials: those of the first street, and a few of its own
M('asphalt','tarmac','#c9ccd4',.85,0,60,'#4b4e54',surf='tile'); M('kerb','concrete','#e6dfd0',.8,0,60,'#a8a295'); M('slabs','slabs','#efe6d6',.75,0,74,'#a29c90',surf='tile'); M('gravel','concrete','#ffe9c0',.95,0,64,'#c9b28a',surf='tile'); M('conc','concrete','#d6d2c8',.9,0,70,'#9a968c')
M('lawn','lawn','#dff2a0',1,0,46,'#5c7434',surf='grass'); M('mud','soil','#b9a283',1,0,34,'#5e4a38',surf='rug'); M('bedm','soil','#9a8a62',1,0,44,'#4a4430',surf='rug'); M('sandy','sand','#fff0cc',1,0,34,'#d8c08a',surf='rug'); M('sandw','concrete','#f2c987',1,0,26,'#c29a5e',ns=1.8); M('bkP','brick','#f0c0a4',.9,0,30,'#a06a50')
M('trim','paint','#f6f1e4',.5,0,40); M('step','stone','#efe6d6',.8,0,60,'#b3a996'); M('rock','stone','#d2cabb',.85,0,50,'#8f887a'); M('hedg','lawn','#b9c08a',1,0,30,'#3c5a28',ns=2.4); M('hedg2','paint','#6b8a3a',.7,0,14); M('reed','paint','#7d9440',.7,0,14); M('reed2','paint','#a8a04c',.7,0,14); M('catt','fabric','#6a4022',.9,0,12); M('lily','paint','#4f8a3c',.35,0,14); M('lilyf','paint','#f6d9e4',.5,0,14)
M('ly0','paint','#e8b030',.62,0,14); M('ly1','paint','#d98f26',.62,0,14); M('lg0','paint','#7f9f3a',.62,0,14); M('lg1','paint','#5f8a30',.62,0,14); M('aut0','paint','#d2561a',.62,0,14); M('aut1','paint','#e39230',.62,0,14); M('aut2','paint','#a8341c',.62,0,14); M('barkt','wood','#94775c',1,0,24,'#6d543e',ns=3.2); M('barkd','wood','#6e5642',1,0,24,'#5a4433',ns=3.2); M('will','paint','#b7b24a',.65,0,14); M('will2','paint','#93a03e',.65,0,14)
M('hydr','plastic','#c4281e',.22,0,30); M('plY','plastic','#f2b62c',.25,0,30); M('plB','plastic','#2a6fb8',.25,0,30); M('plG','plastic','#2f9a58',.25,0,30); M('timb','wood','#c99a66',.7,0,40); M('timd','wood','#8a6440',.75,0,40); M('iron','plain','#2c3033',.5,.5,16); M('steel','plain','#b9bec4',.3,1,16); M('blackh','plain','#07080a',1,0,16); M('rubb','rubber','#26272b',.8,0,10)
M('clothR','fabric','#d8402e',.9,0,16); M('clothW','fabric','#f4ecda',.9,0,16); M('wick','wood','#d9a860',.8,0,9,'#b98a48',ns=2.6); M('crust','plaster','#c98a44',.8,0,14,'#b37a3a'); M('crumb','plaster','#f2dfae',.9,0,12); M('plate','plain','#f4f1ea',.12,0,16); M('appl','plastic','#c22a22',.18,0,20); M('appg','plastic','#8fb23a',.2,0,20); M('jam','plastic','#8a1426',.08,0,20); M('cheese','plastic','#f0c040',.4,0,20); M('leafst','paint','#5a7a34',.7,0,14); M('ham','plastic','#e59a8c',.35,0,20)
M('pumpk','plastic','#e07a1c',.4,0,24); M('stem','paint','#6b7a3a',.7,0,14); M('mumY','paint','#f2b62c',.6,0,14); M('mumR','paint','#c23a5a',.6,0,14); M('mumW','paint','#f4eee2',.6,0,14); M('greyw','wood','#b5aa9a',.85,0,40,'#8a7f70'); M('barnr','wood','#a3402c',.8,0,46,'#7c2f20'); M('sidS','paint','#8fa68c',.6,0,40); M('rfS','shingle','#c9b7b9',.85,0,84,'#6a6468'); M('glassd','plain','#28323c',.05,0,16,'#28323c'); M('drR','paint','#b83224',.3,0,40); M('brass','plain','#d8a848',.25,1,16)
for k,c in dict(sidA='#a9bfca',sidB='#e8d6a6',sidE='#ebe6d8').items(): M(k,'paint',c,.6,0,40,c)
M('bkS','brick','#f0c4a0',.9,0,30,'#a5714e'); M('bkA','brick','#ffd2be',.9,0,30,'#a06a52'); M('rfA','shingle','#c9b7b9',.85,0,84,'#6a6468'); M('rfB','shingle','#ffb898',.85,0,84,'#9a5c48'); M('awnR','fabric','#c23a2c',.9,0,12); M('awnB','fabric','#2c5f96',.9,0,12)
ss=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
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
# ---------------------------------------------------------------- the lie of the land
POND=(1765,-690,262,176); ISLE=(1812,-706,50); HILL=(1745,-1095,200,36)
CREEK=spl([(1540,-706),(1470,-722),(1380,-690),(1290,-660),(1200,-668),(1110,-676),(1020,-652),(960,-640),(905,-640)]); INLET=spl([(1985,-650),(2040,-612),(2085,-604),(2130,-600)])
SBOX=(1130,-985,118,96); BLANK=(1600,-372,66,56); OAK=(1310,-420); SHED=(1968,-1150)
def pondd(x,y): cx,cy,a,b=POND; u,v=(x-cx)/a,(y-cy)/b; t=np.arctan2(v,u); q=np.hypot(u,v)/(1+.07*np.sin(3*t+.8)+.05*np.sin(5*t+2)); return (q-1)*b*1.12
def isle(x,y): return np.hypot(x-ISLE[0],(y-ISLE[1])*1.15)-ISLE[2]
def water0(x,y): return np.minimum(np.minimum(pondd(x,y),pd(x,y,CREEK)-(26+3*np.sin(np.asarray(x)*.03))),pd(x,y,INLET)-16)
def water(x,y): return np.maximum(water0(x,y),-4.-isle(x,y))      # below 0: in the water, above: so far from it
FLAT=[(950,-262,56,64),(1150,-214,60,50),(SBOX[0],SBOX[1],150,130),(1400,-960,60,150),(918,-600,30,30),(BLANK[0],BLANK[1],80,70),(SHED[0],SHED[1],80,70),(1010,-420,30,34),(1060,-1183,58,20)]
JA,JB=(1524,-590),(1592,-622); JZ,JTOP=6.4,7.42      # the landing: from where to where, how high it lies over the water and where it begins
def level(x,y):      # 1 where the ground is level
    m=np.zeros(np.broadcast(x,y).shape)
    for cx,cy,a,b in FLAT: m=np.maximum(m,1-ss((np.maximum(np.abs(x-cx)-a,np.abs(y-cy)-b))/60.))
    return np.maximum(m,np.maximum(1-ss((y-Y0)/70.),np.maximum(1-ss((X1-x)/70.),np.maximum(1-ss((x-X0-24)/50.),1-ss((-204-y)/50.)))))
def Hx(x,y):
    x,y=np.asarray(x,float),np.asarray(y,float); g=2.6*np.sin(x*.017+1)*np.sin(y*.019+.5)+1.8*np.sin(x*.031+y*.023+2)+.7*np.sin(x*.058+.4)*np.sin(y*.055)+1.2; g=g+HILL[3]*.5*(1+np.cos(np.pi*np.minimum(1,np.hypot(x-HILL[0],y-HILL[1])/HILL[2]))); do=np.hypot(x-OAK[0],y-OAK[1]); g=g+5.*np.exp(-(do/95.)**2); z=KH+g*(1-level(x,y))
    d=water0(x,y); w=np.where(d>0,WL+(z-WL)*ss((d+2)/30.),WL-12.5*ss(-d/46.)-.6*ss(-d/6.)); di=isle(x,y); z=np.maximum(w,9.5-24*ss((di+16)/26.))
    z=np.where((x<925)&(np.abs(y+600)<26),np.minimum(z,1.5),z)      # under the dry pipe, or the lawn grows inside it
    u,v=(x-JA[0])*.9048+(y-JA[1])*-.4258+30,(x-JA[0])*.4258+(y-JA[1])*.9048; k=(1-ss((-u-4)/14.))*(1-ss((u-13)/12.))*(1-ss((np.abs(v)-20)/16.)); return z*(1-k)+np.maximum(z,JTOP-(JTOP-JZ)*np.clip(u,0,30)/30-.15)*k      # one gets onto the landing from the side as well
D_=12; gx,gy=np.arange(X0,X1+1,D_),np.arange(-200,Y0-1,-D_); HG=Hx(*np.meshgrid(gx,gy,indexing='ij')); NOTCH=(924,972,-308,-200)
def ground(x,y):
    """what one stands on: straight between the corners of the grid, as in the page (src/open/turf.js)"""
    x,y=np.asarray(x,float),np.asarray(y,float); u=np.clip((x-X0)/D_,0,len(gx)-1.001); v=np.clip((-200-y)/D_,0,len(gy)-1.001); i,j=u.astype(int),v.astype(int); a,b=u-i,v-j; z=HG[i,j]*(1-a)*(1-b)+HG[i+1,j]*a*(1-b)+HG[i,j+1]*(1-a)*b+HG[i+1,j+1]*a*b; return z if z.ndim else float(z)
q=np.clip(np.round((HG+20)*256),0,65535).astype('<u2'); s.meta['land']=dict(x=X0,y=-200,d=D_,nx=len(gx),ny=len(gy),z=base64.b64encode(q.tobytes()).decode(),base=-20,k=256,water=WL)
from skimage.measure import find_contours
gx2,gy2=np.meshgrid(np.arange(X0,X1+1,4.),np.arange(-1290.,-400,4.),indexing='ij'); WF=water(gx2,gy2)
# ---------------------------------------------------------------- paths
PATHS=[]
def path(P,w=42): Q=spl(P,10.); PATHS.append((round(w/2-1,1),[[round(float(a),1),round(float(b),1)] for a,b in Q[::3]]+[[round(float(Q[-1][0]),1),round(float(Q[-1][1]),1)]]))
path([(1150,-186),(1150,-250),(1154,-330),(1164,-420),(1166,-510),(1152,-590),(1150,-628)],46); path([(950,-304),(962,-330),(1010,-352),(1080,-352),(1156,-346)],30); path([(1156,-300),(1230,-268),(1330,-256),(1440,-262),(1560,-268),(1700,-290),(1840,-330),(1950,-400),(1996,-480)],40)
path([(1150,-716),(1148,-750),(1140,-790)],42); path([(1398,-744),(1376,-752),(1320,-776),(1240,-798),(1140,-806),(1060,-808),(990,-842),(952,-910),(944,-1010),(958,-1108),(1016,-1168),(1100,-1194),(1220,-1202),(1320,-1196),(1378,-1166),(1402,-1128)],36); path([(1404,-1170),(1470,-1120),(1520,-1040),(1600,-970),(1690,-930),(1800,-930),(1890,-970),(1930,-1040),(1944,-1092)],30); path([(1590,-980),(1572,-930),(1590,-868)],30); path([(1470,-1120),(1560,-1180),(1626,-1250),(1640,-1292),(1640,-1330)],46)
s.meta['paths']=PATHS
def cut(P,f):
    """a flat piece P, corners as rows with whatever they carry, cut in two along the line where f is 0: first what lies below"""
    lo,hi=[],[]; n=len(P)
    for k in range(n):
        a,b,u,v=P[k],P[(k+1)%n],f(P[k]),f(P[(k+1)%n]); (lo if u<0 else hi).append(a)
        if (u<0)!=(v<0): c=a+(b-a)*(u/(u-v)); lo.append(c); hi.append(c)
    return (lo if len(lo)>2 else None),(hi if len(hi)>2 else None)
def land():
    """the ground in one skin: grass, paths, earth at the shore, mud under water. Nothing lies on top of anything, so nothing flickers and nobody stands higher than they look"""
    G_={k:([],[],{}) for k in('lawn','gravel','mud')}; n=2
    def fields(x,y):
        x,y=np.asarray(x,float),np.asarray(y,float); p=np.maximum.reduce([926.-x,x-974.,-312.-y]); e=.55*np.sin(x*.31+y*.13)+.45*np.sin(y*.37-x*.09+1)
        for w_,Q in PATHS: p=np.minimum(p,pd(x,y,Q)-w_-1.)
        return p+e,water(x,y)-5.8+1.9*np.sin(x*.19+1)*np.sin(y*.16+.4)+.9*np.sin(x*.43-y*.37)
    kind=lambda p,w:np.where(p<0,1,np.where(w>=0,0,2)); nm=('lawn','gravel','mud')
    def put(k,P):
        V_,F,ix=G_[k]; f=[]
        for x,y,z,*_ in P:
            q=(round(x*200),round(y*200)); 
            if q not in ix: ix[q]=len(V_); V_.append((x,y,z))
            if ix[q] not in f: f.append(ix[q])
        len(f)>2 and F.append(tuple(f))
    m=n*(len(gx)-1)+1,n*(len(gy)-1)+1; fx,fy=np.meshgrid(X0+np.arange(m[0])*D_/n,-200-np.arange(m[1])*D_/n,indexing='ij'); p,w=fields(fx,fy); k=kind(p,w); Z=ground(fx,fy); A=np.stack([fx,fy,Z,p,w],-1)
    plain=lambda i,j:not(0<=i<len(gx)-1 and 0<=j<len(gy)-1) or (k[i*n:i*n+n+1,j*n:j*n+n+1]==k[i*n,j*n]).all()
    def seam(P):      # gravel ends in a straight line, on whose other side grass meets mud: the corner they have there it needs as well, or the sky glints through
        R=[]
        for a,b in zip(P,P[1:]+P[:1]):
            R.append(a)
            if abs(a[3])<1e-9 and abs(b[3])<1e-9 and (a[4]<0)!=(b[4]<0): R.append(a+(b-a)*(a[4]/(a[4]-b[4])))
        return R
    for i in range(len(gx)-1):
        for j in range(len(gy)-1):
            x,y=gx[i]+D_/2,gy[j]-D_/2
            if NOTCH[0]<x<NOTCH[1] and NOTCH[2]<y<NOTCH[3]: continue
            a,b=i*n,j*n; q=k[a:a+n+1,b:b+n+1]
            if (q==q[0,0]).all():      # with a corner in the middle of each side behind which the ground is cut finer
                P=[]
                for c0,mid,di,dj in((A[a,b+n],A[a+1,b+n],0,1),(A[a+n,b+n],A[a+n,b+1],1,0),(A[a+n,b],A[a+1,b],0,-1),(A[a,b],A[a,b+1],-1,0)): P+=[c0] if plain(i+di,j+dj) else [c0,mid]
                put(nm[q[0,0]],P); continue
            for c in range(a,a+n):
                for d in range(b,b+n):
                    q=k[c:c+2,d:d+2]
                    if (q==q[0,0]).all(): put(nm[q[0,0]],[A[c,d+1],A[c+1,d+1],A[c+1,d],A[c,d]]); continue
                    for t in([A[c,d+1],A[c+1,d+1],A[c+1,d]],[A[c,d+1],A[c+1,d],A[c,d]]):
                        g,o=cut(t,lambda v:v[3]); g and put('gravel',seam(g))
                        if not o: continue
                        u,o=cut(o,lambda v:v[4]); o and put('lawn',o); u and put('mud',u)
    h=6.; N_=lambda x,y:np.stack([ground(x-h,y)-ground(x+h,y),ground(x,y-h)-ground(x,y+h),np.full(np.shape(x),2*h)],-1)
    for k_,su in(('lawn','mown'),('gravel','tile'),('mud','mown')):
        V_,F,_=G_[k_]; o=mesh('land',V_,F,None,True)
        if o.data.polygons[0].normal.z<0: o.data.flip_normals()
        v=np.array(V_); v=N_(v[:,0],v[:,1]); v/=np.linalg.norm(v,axis=1,keepdims=True); o.data.normals_split_custom_set_from_vertices(v); s.add(o,k_,su,'floor'); print('LAND',k_,len(F),flush=True)
land()
# ---------------------------------------------------------------- round the park: the wall towards the shops, hedges, and what one sees over them
def bx(x0,x1,y0,y1,z0,z1,m,col=None,bev=.3,lm='near'): return s.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,col,bev,lm=lm)
def solid(x0,x1,y0,y1,z0,z1,su='prop'): return bx(x0,x1,y0,y1,z0,z1,None,su,0,'phys')
def flat(x0,x1,y0,y1,z,m,lm='floor',col='tile',n=2): return flatp(s,x0,x1,y0,y1,z,m,lm,col,n)
def fix(o): b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return o
def hedge(x0,x1,y0,y1,h=58,seed=1,z=KH,lm='far',col='prop',size=(3.2,5.4),thick=30.):
    s.box(((x0+x1)/2,(y0+y1)/2,z+h/2-2),(abs(x1-x0)-5,abs(y1-y0)-5,h+1),'hedg',col,3,seg=2,lm=lm); q=np.random.RandomState(seed); a,b=abs(x1-x0),abs(y1-y0); n=int((a*h*2+b*h*2+a*b)/thick/1.75); size=(size[0]*1.18,size[1]*1.18); P=[]
    for _ in range(n):
        u,v,c=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(2,h); k=q.choice(5,p=np.array([b*h,b*h,a*h,a*h,a*b])/(2*b*h+2*a*h+a*b)); u=(x0,x1,u,u,u)[k]; v=(v,v,y0,y1,v)[k]; c=h if k==4 else c; P.append((u,v,z+c))
    leaves(s,P[::2],'hedg2',size,seed*5,lm); leaves(s,P[1::2],'hedg',size,seed*5+1,lm)
SX=1640; GW=30; WH=46       # half the gate, how high the wall
def wall(x0,x1):
    n=int((x1-x0)/118)+1; bx(x0,x1,GY-7,GY+3,-4,KH+WH,'bkP','prop',.5); bx(x0-1,x1+1,GY-9.5,GY+5.5,KH+WH,KH+WH+4,'step','prop',1.); hedge(x0,x1,GY-7,GY+8,104-WH-4,int(x0)%97,KH+WH+3,'far',None,(4.,6.6),44.); solid(x0,x1,GY-7,GY+4,KH+WH,220)
    for i in range(n+1): x=x0+(x1-x0)*i/n; bx(x-6,x+6,GY-10.5,GY+6,-4,KH+WH+7,'bkP','prop',.6)
wall(X0,1150-GW-10); wall(1150+GW+10,X1)
for e in(1,-1): x=1150+e*(GW+8); bx(x-8,x+8,GY-13,GY+9,0,KH+104,'bkP','prop',.8); bx(x-10,x+10,GY-15,GY+11,KH+104,KH+110,'step','prop',1.2); s.lathe((x,GY-2,KH+110),[(8,0),(9,2),(4,4),(5,6),(9,12),(9.6,17),(7,23),(2,26),(0,26)],'step','prop',24)
a=np.linspace(0,math.pi,22); [s.tube([(1150+R*math.cos(t),GY-2,KH+88+ (R*.52)*math.sin(t)) for t in a],1.3,'iron',False,None,8) for R in(GW+2,GW-5)]; [s.tube([(1150+(GW+2)*math.cos(t),GY-2,KH+88+(GW+2)*.52*math.sin(t)),(1150+(GW-5)*math.cos(t+.16),GY-2,KH+88+(GW-5)*.52*math.sin(t+.16))],.7,'iron') for t in np.linspace(.1,math.pi-.25,11)]
def leaf_(x,e):      # one wing of the gate, standing open towards the park
    s.cyl((x,GY-3-1,KH+42),1.6,84,'iron','Z','prop',10,.3); L=GW-2
    for i in range(1,8): y=GY-4-i*L/7; s.cyl((x,y,KH+42+6*math.sin(i/7*math.pi)),.8,82+12*math.sin(i/7*math.pi),'iron','Z',None,6,0); s.lathe((x,y,KH+83+12*math.sin(i/7*math.pi)),[(0,0),(1.6,1.4),(0,6)],'brass',None,8)
    for z in(9,40,74): bx(x-.9,x+.9,GY-4-L,GY-4,KH+z,KH+z+3,'iron',None,.2)
    solid(x-1.4,x+1.4,GY-4-L,GY-3,KH,KH+90)
for e in(1,-1): leaf_(1150+e*(GW-1.6),e)
flat(1150-GW,1150+GW,GY-4,GY+46,KH,'slabs','floor','tile',3); [solid(*sorted((1150+e*GW,1150+e*(GW+16))),GY,GY+46,-4,120) for e in(1,-1)]      # a piece of pavement for the wheels, while the camera is still in the park
# the west side: hedge, the pavement and Chestnut Road behind it
hedge(X0,X0+17,-568,-204,56,3); hedge(X0,X0+17,Y0,-684,56,5); hedge(X0+17,SX-92,Y0-4,Y0+15,60,7,thick=40.); hedge(SX+92,X1-14,Y0-4,Y0+15,60,15,thick=40.); hedge(X1-18,X1,-560,-204,64,9,thick=44.); hedge(X1-18,X1,Y0+15,-640,64,11,thick=44.); solid(X1-14,X1,-642,-558,-30,90); solid(X0-6,X0+2,Y0,-615,-30,220); solid(X0-6,X0+2,-585,-200,-30,220); solid(X0-6,X0+2,-616,-584,31.5,220); solid(X1-2,X1+6,Y0,-200,-30,220); solid(X0,SX-88,Y0-6,Y0+2,-30,220); solid(SX+88,X1,Y0-6,Y0+2,-30,220); fieldgate(s,SX,-1290,KH,'timd','greyw',solid)
def frame_(x0,x1,y0,y1,z,m,n=6): flat(x0,x1,y0,y1,z,m,'far',None,n)
FAR=2300
frame_(680,X0-20,-2300,2300,0,'asphalt'); frame_(X0-20,X0+1,-2300,-640,KH,'slabs'); frame_(X0-20,X0+1,-560,GY,KH,'slabs'); frame_(600,680,-2300,-110,KH,'slabs'); frame_(-1500,600,-2300,-190,KH,'lawn'); frame_(-1500,680,-110,110,0,'asphalt'); frame_(-1500,680,-190,-110,KH,'slabs'); frame_(-1500,680,110,2300,KH,'lawn')
for q_ in((-108,110,0,'asphalt'),(110,460,KH,'slabs')): holed(frame_,X0,X1+FAR,*q_)
holed(frame_,X0,1150-GW,GY+4,-108,KH,'slabs'); frame_(1150-GW,1150+GW,GY+46,-108,KH,'slabs',2); frame_(1150+GW,X1+FAR,GY+4,-108,KH,'slabs',8); frame_(X0-1500,SX-26,Y0-FAR,Y0-2,KH,'lawn',8); frame_(SX+26,X1+FAR,Y0-FAR,Y0-2,KH,'lawn',8); frame_(SX-26,SX+26,Y0-FAR,-1600,KH,'lawn',2); flat(SX-26,SX+26,-1600,Y0,KH,'gravel','floor','tile',4); solid(SX-120,SX+120,-1400,Y0+2,KH-4,KH); frame_(X1-1,X1+FAR,Y0,GY,KH,'lawn',8)
for x in(680,880): s.box((x,-1300,KH/2),(5,2300,KH+.24),'kerb',None,0,lm='far')
# ---------------------------------------------------------------- the way under the road: down between two walls, along under the road in stripes of daylight, and out at the other end, which belongs to the street
toad(s,KH); [flat(TX+(12 if e>0 else -26),TX+(22 if e>0 else -12),-308,-199,KH,'gravel','floor','tile',4) for e in(1,-1)]; toadsign(s,984,-301.4,-math.pi/2,KH)
# ---------------------------------------------------------------- trees
RED,YEL,GRN=('aut0','aut1','aut2'),('ly0','ly1','aut1'),('lg0','lg1','ly1')
def tree_(x,y,H,R,cr,n,ms,seed,k=(6,10.5),col='prop',zb=None):
    zb=ground(x,y)-.5 if zb is None else zb; q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,20 if col else 9,endpoint=False); P=[]; zc=zb+H+cr*.36
    for z in (np.r_[np.linspace(0,8,5),np.linspace(14,H,9)] if col else np.linspace(0,H,4)): w=R*(1-.55*z/H)+R*.8*math.exp(-z/4.); P.append([(x+w*(1+.10*math.sin(5*t+z*.05))*math.cos(t)+math.sin(z*.03+seed)*1.5,y+w*(1+.10*math.sin(5*t+z*.05))*math.sin(t),z+zb) for t in a])
    v,f=grid(np.array(P),True); s.add(mesh('trunk',v,[g[::-1] for g in f],None,True),'barkt',col,'near' if col else 'far')
    for b in range(9 if col else 5): t=b*2.4+seed; z0=zb+H*q.uniform(.62,.98); L=cr*q.uniform(.7,1.1); up=L*q.uniform(.25,.7); u=np.linspace(0,1,6 if col else 3); s.tube([(x+(L*w)*math.cos(t+.3*w),y+(L*w)*math.sin(t+.3*w),z0+up*w**.8) for w in u],R*.38*(1-u*.86),'barkt',False,None,6,'far')
    for j,m in enumerate(ms):
        c=[]
        for _ in range(int(n*.82)//len(ms)): d=q.normal(0,1,3); d/=np.linalg.norm(d); w=q.uniform(.35,1)**.45; c.append((x+d[0]*w*cr*1.25,y+d[1]*w*cr*1.25,zc+d[2]*w*cr*.8+3*math.sin(d[0]*7)))
        leaves(s,c,m,(k[0]*1.09,k[1]*1.09),seed*7+j,'far')
# the oak: a trunk as wide as a garage, five great roots, a hollow at its foot, and a crown that shades half the lawn
OX,OY=OAK; oz=ground(OX,OY)-1; OR=34.; OH=230.; q=np.random.RandomState(2); a=np.linspace(0,2*np.pi,44,endpoint=False); HA=math.radians(200)      # which way the hollow looks: to the path
def orad(t,z): return (OR*(1-.42*min(1,z/OH))+26*math.exp(-max(z,0)/16.)*(.45+.55*max(0,math.cos(5*(t-HA)+math.pi))**1.5))*(1+.05*math.sin(9*t+z*.04)+.03*math.sin(17*t-z*.07))
P=[[(OX+orad(t,z)*math.cos(t),OY+orad(t,z)*math.sin(t),oz+z) for t in a] for z in np.r_[-9,np.linspace(0,40,12),np.linspace(52,OH,12)]]; v,f=grid(np.array(P),True); s.add(mesh('oak',v,[g[::-1] for g in f],None,True),'barkt','prop','near')
def ridges(f,L0,L1,n,m=('barkt','barkd'),h=2.2,w=3.4,seed=0,skip=None):
    """bark: long plates that run up the wood and thin out at both ends. f(u,l): the place on the wood at u round it (in radians) and l along it, and which way is out there"""
    z_=np.random.RandomState(seed); G=[([],[]),([],[])]
    for i in range(n):
        u0=z_.uniform(0,2*np.pi); l0=z_.uniform(L0,L1); ln=min(z_.uniform(.12,.42)*(L1-L0),L1-l0); k=max(4,int(ln/9)); j=i%5==0; V,F=G[j]; b=len(V)
        if ln<9 or skip and skip(u0,l0,ln): continue
        for a_ in range(k+1):
            t=a_/k; u=u0+.10*math.sin(a_*1.3+i)+z_.uniform(-.03,.03); p,o,R=f(u,l0+ln*t); e=math.sin(math.pi*min(1,.06+t*.92))**.6
            for s_,q_ in((-1,-.6),(-.35,h*e*z_.uniform(.7,1.2)),(.45,h*e*z_.uniform(.6,1.1)),(1,-.6)): pp,oo,_=f(u+s_*w*(.35+.65*e)/R,l0+ln*t); V.append(tuple(np.array(pp)+np.array(oo)*q_))
        for a_ in range(k):
            for c_ in range(3): x_=b+a_*4+c_; F.append((x_,x_+1,x_+5,x_+4))
    for (V,F),m_ in zip(G,m):
        if V: s.add(mesh('bark',V,F,None,False),m_,None,'near')
def oakat(t,z): R=orad(t,z); return (OX+R*math.cos(t),OY+R*math.sin(t),oz+z),(math.cos(t),math.sin(t),0),R
ridges(oakat,3,OH-20,150,seed=5,skip=lambda u,l,n: l<26 and abs((u-HA+math.pi)%(2*math.pi)-math.pi)<.42)
hd=np.array([math.cos(HA),math.sin(HA)]); hz_=ground(OX+hd[0]*62,OY+hd[1]*62)+9.-oz; hr=orad(HA,hz_); ball(s,(OX+hd[0]*(hr-3.5),OY+hd[1]*(hr-3.5),oz+hz_),11.5,'blackh',(.62,.86,1.15),None,22,'near').rotation_euler=(0,0,HA); s.meta['hollow']=[OX+hd[0]*(hr+2),OY+hd[1]*(hr+2),oz+hz_-9,HA]
s.tube([(OX+hd[0]*(hr+1.6)-hd[1]*9.6*math.cos(b),OY+hd[1]*(hr+1.6)+hd[0]*9.6*math.cos(b),oz+hz_+13.*math.sin(b)) for b in np.linspace(-.62,math.pi+.62,24)],2.6,'barkt',False,'prop',8)
for i in range(5):      # the roots run out into the lawn
    t0=HA+math.pi/5+i*2*math.pi/5; pts=[(OX+d*math.cos(t0+.35*math.sin(d*.03+i)),OY+d*math.sin(t0+.35*math.sin(d*.03+i))) for d in np.linspace(38,118,11)]; z_=[ground(*p)+max(-2.4,9.*max(0,1-i_/10)**1.2-1.6) for i_,p in enumerate(pts)]; s.tube([(p[0],p[1],h) for p,h in zip(pts,z_)],np.linspace(9.,2.4,11),'barkt',False,'wood',10)
CR=250.; cz=oz+OH+66
for b in range(13):
    t=b*2.4+.4; z0=oz+OH*q.uniform(.66,1.); L=CR*q.uniform(.7,1.05); up=L*q.uniform(.12,.5); u=np.linspace(0,1,8); s.tube([(OX+(12+L*w)*math.cos(t+.35*w),OY+(12+L*w)*math.sin(t+.35*w),z0+up*w**.8-10*math.sin(w*3)) for w in u],15*(1-u*.86),'barkt',False,None,8,'far')
for j,m in enumerate(('aut0','aut1','aut0','aut2')):
    c=[]
    for _ in range(1950): d=q.normal(0,1,3); d[2]=abs(d[2])*1.0-.28; d/=np.linalg.norm(d); w=q.uniform(.4,1)**.42; c.append((OX+d[0]*w*CR*1.2,OY+d[1]*w*CR*1.2,cz+d[2]*w*CR*.72+9*math.sin(d[0]*7+d[1]*4)))
    leaves(s,c,m,(9.8,16.4),70+j,'far')
# a limb has come down in the last storm: one end on the grass, the other still on the oak. From there a branch goes out over the lawn towards the water
def log(P,R,m='barkt',top=.66,col='wood',n=12,cap=True):
    """a limb with a flat back: rot and rain and many feet"""
    P=np.array(P,float); R=np.broadcast_to(np.asarray(R,float),(len(P),)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); G=[]
    for p,t,w in zip(P,T,R):
        side=np.cross(t,(0,0,1.)); side/=np.linalg.norm(side); up=np.cross(side,t); G.append([p+side*w*math.cos(b)+up*min(w*math.sin(b),w*top)-up*w*top for b in np.linspace(0,2*np.pi,n*2,endpoint=False)])
    v,f=grid(np.array(G),True); f=[tuple(q) for q in f]; k=2*n
    if cap: f+=[tuple(range(k-1,-1,-1)),tuple(range((len(P)-1)*k,len(P)*k))]
    s.add(fix(mesh('log',v,f,None,True)),m,col,'near'); return P
def curve3(P,step=9.): return spl([tuple(p) for p in P],step) if len(P[0])==2 else (lambda A:A)(np.array([[*q] for q in _sp3(P,step)]))
def _sp3(P,step):
    P=np.array(P,float); G=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(len(P)-1):
        n_=max(2,int(np.linalg.norm(P[i+1]-P[i])/step))
        for t in np.linspace(0,1,n_,endpoint=False): a,b,c,d=G[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return o+[P[-1]]
g0=ground(1505,-505); LIMB=[(1520,-512,g0-1.2),(1500,-503,g0+2.0),(1470,-490,g0+14),(1425,-468,g0+36),(1380,-446,g0+60),(1348,-432,g0+76)]; LP=log(curve3(LIMB),np.linspace(6.5,11.5,len(curve3(LIMB))),top=.62)
hz=LIMB[-1][2]; BR=[(1326,-430,hz-1),(1348,-432,hz),(1366,-452,hz+2),(1392,-486,hz+6),(1432,-520,hz+12),(1478,-548,hz+15),(1520,-570,hz+14),(1556,-590,hz+17)]; BP=log(curve3(BR),np.interp(np.linspace(0,1,len(curve3(BR))),(0,.2,.9,1),(13,12,7.5,6.6)),top=.62)
s.meta['limb']=[[round(float(c),1) for c in p] for p in(LIMB[1],LIMB[-1],BR[-1])]
for i,(x,y,z,t,L) in enumerate(((1432,-520,hz+10,-.2,70),(1478,-548,hz+12,-1.6,64),(1392,-486,hz+4,-2.4,58),(1520,-570,hz+12,.4,40))): u=np.linspace(0,1,6); s.tube([(x+L*w*math.cos(t+.5*w),y+L*w*math.sin(t+.5*w),z+L*.34*w) for w in u],3.6*(1-.8*u),'barkt',False,None,6,'far'); leaves(s,[(x+L*w*math.cos(t+.5*w)+q.normal(0,8),y+L*w*math.sin(t+.5*w)+q.normal(0,8),z+L*.34*w+q.normal(0,7)) for w in q.uniform(.4,1.1,46)],('aut0','aut1')[i%2],(6,10),90+i,'far')
# the others
for x,y,H,R,cr,n,ms,sd in((1010,-520,150,8.5,90,2000,YEL,3),(1040,-240,120,7,70,1300,RED,8),(1424,-318,150,9,92,1900,GRN,11),(1820,-262,150,9,96,2000,RED,5),(2040,-330,170,10,110,2200,YEL,14),(2050,-520,140,8,86,1600,GRN,17),(1030,-738,140,8,84,1700,RED,21),(1488,-782,150,9,88,1900,YEL,23),(1300,-1040,120,7,74,1400,GRN,12),(990,-1230,150,9,96,1800,GRN,26),(1230,-1240,160,9,100,1900,RED,29),(1560,-1230,150,9,94,1700,YEL,31),(2050,-820,160,9,100,1900,RED,35),(2060,-1010,140,8,88,1600,YEL,38),(1880,-1240,150,9,94,1700,GRN,41),(1900,-880,96,6,60,1000,YEL,44)): tree_(x,y,H,R,cr,n,ms,sd)
TREES=[(1010,-520,12),(1040,-240,11),(1424,-318,12),(1820,-262,12),(2040,-330,13),(2050,-520,11),(1030,-738,11),(1488,-782,12),(1300,-1040,11),(990,-1230,12),(1230,-1240,12),(1560,-1230,12),(2050,-820,12),(2060,-1010,11),(1880,-1240,12),(1900,-880,9)]
qf=np.random.RandomState(8)
for x,y in((560,-300),(540,-820),(520,-1200),(470,-560),(960,-1440),(1420,-1376),(2150,-1500),(2240,-1200),(2300,-900),(2260,-640),(2320,-380),(2240,-180),(1000,320),(1420,300),(1760,300),(2050,320),(2360,40)): tree_(x,y,150*qf.uniform(.9,1.3),9,100*qf.uniform(.95,1.3),620,(RED,YEL,GRN)[qf.randint(3)],qf.randint(99),(13,22),None,KH)
def far_house(cx,cy,rz,w,m,rf,z1=240,d=300,rise=130):
    C,Sn=math.cos(rz),math.sin(rz); T=lambda u,v,z:(cx+u*C-v*Sn,cy+u*Sn+v*C,z); s.box(T(0,d/2,z1/2),(w,d,z1),m,None,0,(0,0,rz),lm='far'); s.add(fix(mesh('fr',[T(-w/2-16,-16,z1-14),T(w/2+16,-16,z1-14),T(w/2+16,d/2,z1+rise),T(-w/2-16,d/2,z1+rise),T(-w/2-16,d+16,z1-14),T(w/2+16,d+16,z1-14)],[(0,1,2,3),(3,2,5,4),(0,3,4),(1,5,2)],None,False)),rf,None,'far')
    for u in(-.31,.31):
        for z in(92,186): s.box(T(u*w,-1,z),(60,3,58),'glassd',None,0,(0,0,rz),lm='far'); [s.box(T(u*w+a,-2.4,z+b),(c,4,e),'trim',None,0,(0,0,rz),lm='far') for a,b,c,e in((-31,0,6,66),(31,0,6,66),(0,31,68,6),(0,-31,72,6),(0,0,3,58))]
def farbarn():      # what one sees of the fields over the hedge: the red barn. It stands where it stands in bake/farm.py
    s.box((1990,-1900,87),(260,180,162),'barnr',None,0,lm='far'); s.add(fix(mesh('br',[(1845,-2006,162),(2135,-2006,162),(2135,-1900,270),(1845,-1900,270),(1845,-1794,162),(2135,-1794,162)],[(0,1,2,3),(3,2,5,4),(0,3,4),(1,5,2)],None,False)),'rfB',None,'far'); s.box((1990,-1808,84),(60,3,58),'trim',None,0,lm='far')
for i,(y,m,rf) in enumerate(((-380,'sidB','rfA'),(-820,'sidE','rfB'),(-1260,'bkA','rfA'))): far_house(500,y,math.pi/2,300,m,rf)
for i,(x,m,rf) in enumerate(()): pass
farbarn()
def shop(x0,x1,y,m,awn,h):
    c=(x0+x1)/2; w=x1-x0; s.box((c,y+150,h/2),(w,300,h),m,None,0,lm='far'); s.box((c,y-3,h+4),(w+10,14,16),'trim',None,0,lm='far'); s.box((c,y-1,64),(w-40,4,96),'glassd',None,0,lm='far'); n=max(6,int(w/34)); a=w/n
    for i in range(n): P=[(x0+i*a,y-2,154),(x0+(i+1)*a,y-2,154),(x0+(i+1)*a,y-66,122),(x0+i*a,y-66,122)]; s.add(mesh('aw',P,[(3,2,1,0)],None,False),(awn,'trim')[i%2],None,'far')
    for u in np.linspace(-w/2+50,w/2-50,max(2,int(w/110))): s.box((c+u,y-1,h-50),(48,4,58),'glassd',None,0,lm='far'); s.box((c+u,y-2,h-50),(3,5,58),'trim',None,0,lm='far'); s.box((c+u,y-2,h-82),(60,8,6),'trim',None,0,lm='far')
for x0,x1,m,a_,h in((960,1200,'bkS','awnB',330),(1206,1420,'sidB','awnR',300),(1426,1700,'bkA','awnB',350),(1706,1960,'sidE','awnR',310)): shop(x0,x1,700,m,a_,h)
# ---------------------------------------------------------------- at the water
q=np.random.RandomState(11)
def rock(x,y,R,z=None,m='rock',col='prop',sc=None,seed=0,n=14):      # a stone, a little out of round
    qz=np.random.RandomState(int(abs(x*7+y*13+seed))%9999); z=ground(x,y) if z is None else z; sc=sc or (qz.uniform(.9,1.3),qz.uniform(.8,1.1),qz.uniform(.55,.8)); p=qz.uniform(0,6.28,6); P=[]
    for b in np.linspace(-.5,math.pi/2,7): P.append([(x+R*sc[0]*math.cos(b)*math.cos(t)*(1+.10*math.sin(3*t+p[0])+.07*math.sin(5*t+p[1]+b*2)),y+R*sc[1]*math.cos(b)*math.sin(t)*(1+.10*math.sin(3*t+p[0])+.07*math.sin(5*t+p[2]+b*2)),z+R*sc[2]*math.sin(b)*(1+.08*math.sin(2*t+p[3]))) for t in np.linspace(0,2*np.pi,n,endpoint=False)])
    v,f=grid(np.array(P),True); s.add(fix(mesh('rk',v,f+[tuple(range(6*n,7*n))],None,True)),m,col,'near')
for x,y,R in((1137,-637,13),(1164,-659,12.5),(1136,-683,13),(1160,-705,12.5)): rock(x,y,R,WL-6,'step','prop',(1.1,1.,.86),n=20)
SHORE=[(P[k][0],P[k][1]) for P in [np.c_[X0+c[:,0]*4.,-1290.+c[:,1]*4.] for c in find_contours(WF,0.) if len(c)>30] for k in range(0,len(P),6)]
KEEP=[(1555,-606,46),(1604,-838,40),(1150,-672,46),(1210,-668,40),(925,-606,40)]      # where one gets to the water: nothing in the way
def near_(x,y,L): return any(math.hypot(x-a,y-b)<c for a,b,c in L)
for x,y in SHORE:
    if near_(x,y,KEEP): continue
    if q.rand()<.13: rock(x+q.uniform(-4,4),y+q.uniform(-4,4),q.uniform(3.,7.5))
def reeds(x,y,n,seed,h=(13,24)):
    qz=np.random.RandomState(seed); V_=[];F=[];V2=[];F2=[]
    for i in range(n):
        a,b=x+qz.normal(0,5.5),y+qz.normal(0,5.5); z=max(ground(a,b),WL-4)-.5; H=qz.uniform(*h); t=qz.uniform(0,6.28); w=qz.uniform(.5,.95); le=qz.uniform(.05,.3)*H; c,d=math.cos(t),math.sin(t); A,B=(V_,F) if i%3 else (V2,F2); k=len(A)
        for u in(0,.5,1): ww=w*(1-u*.93); l=le*u*u; A+=[(a+c*l-d*ww,b+d*l+c*ww,z+H*u*(1-.10*u)),(a+c*l+d*ww,b+d*l-c*ww,z+H*u*(1-.10*u))]
        B+=[(k,k+1,k+3,k+2),(k+2,k+3,k+5,k+4)]
        if i%6==0: s.lathe((a+1,b,z+H*.94-2.8),[(.3,0),(.95,.3),(.95,5.3),(.3,5.6),(0,5.6)],'catt',None,7); s.cyl((a+1,b,z+H*.45),.22,H*.95,'reed','Z',None,4,0)
    s.add(mesh('rd',V_,F,None,False),'reed',None,'near'); V2 and s.add(mesh('rd',V2,F2,None,False),'reed2',None,'near')
for i,(x,y) in enumerate(SHORE):
    if not near_(x,y,KEEP) and (isle(x,y)<12 and i%2==0 or math.sin(x*.021+y*.013)>.25 and q.rand()<.42) : reeds(x+q.uniform(-3,3),y+q.uniform(-3,3),int(q.uniform(12,20)),i)
def lily(x,y,R,seed):
    t0=seed*1.7; V_=[(x,y,WL+.16)]+[(x+R*math.cos(t),y+R*math.sin(t),WL+.12+.10*math.sin(5*t)) for t in np.linspace(t0+.18,t0+2*math.pi-.18,18)]; o=mesh('ly',V_,[(0,i,i+1) for i in range(1,18)],None,False); s.add(o,'lily',None,'near')
for i,(cx,cy) in enumerate(((1660,-610),(1930,-600),(1700,-805),(1940,-760),(1850,-620))):
    for j in range(9): lily(cx+q.normal(0,20),cy+q.normal(0,12),q.uniform(3.,6.2),i*9+j)
    [leaves(s,[(cx+3*math.cos(b)*k_,cy+3*math.sin(b)*k_,WL+1.2+.8*(1-k_)) for b in np.arange(0,6.28,.7) for k_ in(.4,.8)],'lilyf',(1.1,1.5),50+i,'near',.7)]
# the landing in the north west: a jetty of old planks. In the south flat stones
def planks(a,b,w,z,m='timd',n=None,col='wood',th=1.6,gap=.6,lm='near'):
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); n=n or int(L/7.2); rz=math.atan2(b[1]-a[1],b[0]-a[0]); [s.box((*(a+(b-a)*(i+.5)/n),z-th/2+.12*math.sin(i*2.3)),(L/n-gap,w+1.4*math.sin(i*1.7),th),m,None,.25,(0,0,rz+.012*math.sin(i*3.1)),lm) for i in range(n)]; c=(a+b)/2; s.box((*c,z-th/2),(L,w,th),None,col,0,(0,0,rz),'phys'); return rz
jr=planks(JA,JB,24,JZ); [s.cyl((*(np.array(JA)*(1-u)+np.array(JB)*u+np.array((-math.sin(jr),math.cos(jr)))*e*12.6),JZ-6),1.7,22,'timd','Z','prop',12,.3) for u in(.42,.72,.985) for e in(1,-1)]; JL=(JA[0]-30*math.cos(jr),JA[1]-30*math.sin(jr)); jl=JTOP; [s.box((JA[0]-(30-.5-(i+.5)*7.5)*math.cos(jr),JA[1]-(30-.5-(i+.5)*7.5)*math.sin(jr),jl+(JZ-jl)*(i+.5)/4-.8),(7.0,24+1.2*math.sin(i*1.9),1.6),'timd','wood',.25,(0,-math.atan2(JZ-jl,30),jr+.01*math.sin(i*2.7))) for i in range(4)]
for i,(x,y,R) in enumerate(((1590,-846,15),(1612,-836,14),(1600,-862,13),(1622,-852,12))): rock(x,y,R,ground(x,y)-R*.30,'step','tile',(1.2,1.,.42),n=20)
# the island: a willow, and a sailing boat somebody has lost
ix,iy=ISLE[0]+6,ISLE[1]-4; iz=ground(ix,iy); s.tube([(ix,iy,iz-2),(ix-3,iy+1,iz+30),(ix+2,iy-2,iz+62),(ix+10,iy-4,iz+92)],[9,7,6,4.6],'barkt',False,'prop',12)
strands=[]
for b in range(34):
    t=b*2.4; L=q.uniform(22,58); u=np.linspace(0,1,5); P=[(ix+6+L*w*math.cos(t),iy-3+L*w*math.sin(t),iz+84+20*math.sin(w*2.2)) for w in u]; b%3==0 and s.tube(P,2.6*(1-.85*u),'barkt',False,None,5,'far'); e=P[-1]; h=q.uniform(48,84); strands+=[(e[0]+q.normal(0,1.2)+math.cos(t)*4*(1-w),e[1]+q.normal(0,1.2)+math.sin(t)*4*(1-w),e[2]-h*w) for w in np.linspace(0,1,26)]; strands+=[(P[3][0]+q.normal(0,1.),P[3][1]+q.normal(0,1.),P[3][2]-h*.8*w) for w in np.linspace(0,1,20)]
leaves(s,strands[::2],'will',(3.,4.6),5,'far',1.3); leaves(s,strands[1::2],'will2',(3.,4.6),6,'far',1.3)
# the west end of the creek: it goes under the road, and beside it a big dry pipe
PY,PZ,PR=-600,17.5,14.; a=np.linspace(0,2*np.pi,48,endpoint=False); ya,yb,za,zb=-690,-562,-16,40
def edge_(t): c,d=math.cos(t),math.sin(t); k=min(((yb-PY) if c>0 else (ya-PY))/c if abs(c)>1e-6 else 1e9,((zb-PZ) if d>0 else (za-PZ))/d if abs(d)>1e-6 else 1e9); return PY+c*k,PZ+d*k
cor=sorted([*a,*[math.atan2(z-PZ,y-PY)%(2*math.pi) for y in(ya,yb) for z in(za,zb)]]); k=len(cor); V_=[(930,PY+PR*math.cos(t),PZ+PR*math.sin(t)) for t in cor]+[(930,*edge_(t)) for t in cor]; o=mesh('hw',V_,[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)],None,False); o.data.flip_normals() if o.data.polygons[0].normal.x<0 else None; s.add(o,'conc','prop','near')
bx(916,933,ya-2,yb+2,zb,zb+4,'step','prop',1.); [bx(916,931.4,y-2,y+2,za,zb,'conc','prop',.4) for y in(ya,yb)]; s.tube([(930.6,PY+(PR+1.6)*math.cos(t),PZ+(PR+1.6)*math.sin(t)) for t in a],1.9,'step',True,None,8)
V_=[(x,PY+PR*math.cos(t),PZ+PR*math.sin(t)) for x in(931,905,878) for t in a]; o=mesh('pp',V_,[(j*48+i,j*48+(i+1)%48,(j+1)*48+(i+1)%48,(j+1)*48+i) for j in range(2) for i in range(48)],None,True); n_=o.data.polygons[0]; o.data.flip_normals() if n_.normal.y*(n_.center.y-PY)+n_.normal.z*(n_.center.z-PZ)>0 else None; s.add(o,'conc','tile','near')
s.box((930.4,-644,WL-1),(.5,40,15),'blackh',None,0); hedge(900,918,-690,-566,30,13,KH+30,'far',None); bx(882,917,-690,-566,33,KH+34,'hedg',None,.5,'far')
for x,y,R in((938,-582,5),(940,-616,4.4),(951,-578,3.6),(947,-690,8),(960,-700,6),(944,-590,2.2)): rock(x,y,R)
# the east end: it comes in over stones
for i,(x,y,R) in enumerate(((2098,-612,15),(2092,-592,13),(2106,-598,17),(2084,-622,11),(2080,-588,10),(2070,-606,7),(2062,-618,8),(2058,-592,9),(2110,-622,14),(2108,-582,14))): rock(x,y,R,ground(x,y)-2 if i<6 else None,seed=i)
# ---------------------------------------------------------------- the picnic
BX,BY,BW,BD=BLANK[0],BLANK[1],132,110; CLZ=lambda x,y:ground(x,y)+.42+.16*np.sin(np.asarray(x)*.21)*np.sin(np.asarray(y)*.17+1); nx_,ny_=22,18; xs,ys_=np.linspace(BX-BW/2,BX+BW/2,nx_+1),np.linspace(BY-BD/2,BY+BD/2,ny_+1); M('clothP','fabric','#ea9384',.9,0,16)
for k_,m in enumerate(('clothR','clothP','clothW')):
    V_=[];F=[]
    for i in range(nx_):
        for j in range(ny_):
            if (i%2)+(j%2)!=k_: continue
            k=len(V_); V_+=[(x,y,float(CLZ(x,y))) for x,y in((xs[i],ys_[j]),(xs[i+1],ys_[j]),(xs[i+1],ys_[j+1]),(xs[i],ys_[j+1]))]; F.append((k,k+1,k+2,k+3))
    s.add(mesh('cl',V_,F,None,False),m,None,'near')
X,Y=np.meshgrid(np.linspace(BX-BW/2-1.5,BX+BW/2+1.5,16),np.linspace(BY-BD/2-1.5,BY+BD/2+1.5,14),indexing='ij'); Z=CLZ(X,Y); Z[0]-=.6; Z[-1]-=.6; Z[:,0]-=.6; Z[:,-1]-=.6; s.sheet(X,Y,Z-.05,None,'rug','phys')
bz=float(CLZ(BX,BY))
def R2(cx,cy,rz): C,Sn=math.cos(rz),math.sin(rz); return lambda a,b,c=0:(cx+a*C-b*Sn,cy+a*Sn+b*C,c)
# the basket, its lid open, a cloth hanging out
T=R2(BX+34,BY+30,.35); bw,bd,bh=44,28,22
for e in(1,-1): s.box(T(0,e*bd/2,bz+bh/2),(bw,2.,bh),'wick','prop',.7,(e*-.10,0,.35)); s.box(T(e*bw/2,0,bz+bh/2),(2.,bd,bh),'wick','prop',.7,(0,e*.10,.35))
s.box(T(0,0,bz+1),(bw,bd,2),'wick','prop',.3,(0,0,.35)); s.tube([T(math.cos(t)*bw*.53,math.sin(t)*bd*.56,bz+bh) for t in np.linspace(0,2*np.pi,28,endpoint=False)],1.5,'wick',True,None,8); s.tube([T((bw/2+1)*math.cos(t),0,bz+bh-2+25*math.sin(t)) for t in np.linspace(0,math.pi,16)],1.3,'wick',False,'prop',8); [s.tube([T(math.cos(t)*bw*.52,math.sin(t)*bd*.55,bz+z) for t in np.linspace(0,2*np.pi,28,endpoint=False)],.8,'wick',True,None,6) for z in(6,12,17)]
s.box(T(-12,-bd/2-3,bz+12),(16,1.2,17),'clothW',None,.5,(.18,0,.35)); s.box(T(-12,-6,bz+bh+.8),(16,19,1.),'clothW',None,.4,(0,0,.35)); s.lathe(T(9,3,bz+4),[(0,0),(4.2,0),(4.2,20),(1.6,27),(1.5,34),(1.9,34.4),(1.9,36),(0,36)],'jam','prop',20); s.tube([T(-9,2,bz+18),T(-15,8,bz+31)],2.7,'crust',False,None,12)
# bread on its board, cut open, crumbs all round
T=R2(BX-26,BY+8,-.5); s.box(T(0,0,bz+.9),(44,22,1.8),'timb','wood',.8,(0,0,-.5)); s.cyl(T(24,0,bz+.9),3.4,1.8,'timb','Z','wood',20,.5)
def slab(c,w,h,d,rz,m1='crust',m2='crumb',lean=0,col='prop'):      # a slice of bread: h high when it stands. The crust runs round it
    pr=[(-w/2,0),(w/2,0),(w/2,h*.55),(w*.62,h*.74),(w*.42,h*.97),(0,h),(-w*.42,h*.97),(-w*.62,h*.74),(-w/2,h*.55)]; C,Sn=math.cos(rz),math.sin(rz); k=len(pr)
    def at(u,v,t): a=t; y=u; z=v; z,a=z*math.cos(lean)-a*math.sin(lean),z*math.sin(lean)+a*math.cos(lean); return (c[0]+a*C-y*Sn,c[1]+a*Sn+y*C,c[2]+z)
    V_=[at(u,v,t) for t in(-d/2,d/2) for u,v in pr]; o=fix(mesh('br',V_,[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]+[tuple(range(k)),tuple(range(2*k-1,k-1,-1))],None,False)); s.add(o,m1,col,'near')
    for t in(-d/2-.05,d/2+.05): o=mesh('bi',[at(u*.88,v*.88+h*.05,t) for u,v in pr],[tuple(range(k))],None,False); n=o.data.polygons[0].normal; o.data.flip_normals() if (n.x*C+n.y*Sn)*t<0 else None; s.add(o,m2,None,'near')
slab(T(-9,0,bz+1.8),12,12.5,21,-.5); slab(T(4.6,0,bz+1.8),12,12.5,1.8,-.5,lean=.16); slab(T(9,.5,bz+1.8),12,12.5,1.8,-.46,lean=.72); slab(T(19,1.5,bz+2.9),12,12.5,1.8,-.4,lean=1.5); [ball(s,(BX-26+q.normal(0,16),BY+8+q.normal(0,12),bz+.3),q.uniform(.2,.55),'crumb',(1,1,.7),None,6) for _ in range(34)]
def sandwich(x,y,z,rz,k=1.):
    T=R2(x,y,rz); tri=[(-8*k,-5*k),(8*k,-5*k),(0,7*k)]
    for z0,h,m,g in((0,1.5,'crumb',1.),(1.5,.5,'leafst',1.1),(2.,.6,'ham',1.02),(2.6,.5,'cheese',1.06),(3.1,1.5,'crumb',1.)): s.add(fix(mesh('sw',[T(a*g,b*g,z+c) for c in(z0,z0+h) for a,b in tri],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],None,False)),m,'prop' if m=='crumb' else None,'near')
def dish(x,y,R,z=None,m='plate'): z=float(CLZ(x,y)) if z is None else z; s.lathe((x,y,z),[(0,.3),(R*.6,.3),(R*.98,1.7),(R,1.6),(R*.62,0),(0,0)],m,'prop',36); return z+.35
z_=dish(BX-34,BY-28,12.5); sandwich(BX-38,BY-26,z_,.5,.8); sandwich(BX-31,BY-32,z_,3.4,.72); z_=dish(BX+4,BY-34,12.5); sandwich(BX+3,BY-33,z_,1.9); s.box((BX+15,BY-24,bz+.5),(1.,16,.5),'steel',None,.1,(0,0,.3)); z_=dish(BX+44,BY-22,15)
a=np.linspace(.5,2*math.pi-.35,30); V_=[(BX+44,BY-22,z_+3.2)]+[(BX+44+11.5*math.cos(t),BY-22+11.5*math.sin(t),z_+3.0) for t in a]+[(BX+44,BY-22,z_)]+[(BX+44+10*math.cos(t),BY-22+10*math.sin(t),z_) for t in a]; k=31; s.add(fix(mesh('pie',V_,[(0,i,i+1) for i in range(1,30)]+[(i,i+k,i+k+1,i+1) for i in range(1,30)]+[(0,1,1+k,k),(30,0,k,30+k)],None,False)),'crust','prop','near'); [s.box((BX+44+6*math.cos(t),BY-22+6*math.sin(t),z_+3.4),(12,1.3,.7),'crust',None,.2,(0,0,t)) for t in np.arange(.6,5.8,.62)]; s.tube([(BX+44+11.2*math.cos(t),BY-22+11.2*math.sin(t),z_+3.3) for t in a],1.0,'crust',False,None,6)
def apple(x,y,R,m='appl',z=None): z=float(CLZ(x,y)) if z is None else z; s.lathe((x,y,z),[(0,.12*R),(.5*R,0),(.92*R,.5*R),(R,1.05*R),(.8*R,1.62*R),(.4*R,1.78*R),(.08*R,1.55*R)],m,'prop',24); s.tube([(x,y,z+1.5*R),(x+.2*R,y,z+2.2*R)],.09*R,'stem')
apple(BX+20,BY-2,4.6); apple(BX+29,BY-5,4.3,'appg'); apple(BX-52,BY+40,4.5)
s.lathe((BX+8,BY+16,bz),[(0,0),(5.2,0),(5.4,1),(5.4,9),(4.6,10.4),(4.6,11)],'jam','prop',24); s.lathe((BX+8,BY+16,bz+11),[(4.4,-.6),(0,-.6)],'jam',None,20); s.lathe((BX+18,BY+19,bz),[(5,0),(5,1.6),(4.6,2.2),(0,2.2)],'clothR','prop',24)
for x,y in((BX-12,BY-14),(BX+58,BY+2)): z_=float(CLZ(x,y)); s.lathe((x,y,z_),[(0,0),(3.8,0),(4.6,10),(4.2,10),(3.5,1),(0,1)],('plY','plB')[x>BX],'prop',26)
T=R2(BX-6,BY+38,.9); s.add(fix(mesh('chs',[T(a_,b_,bz+c) for c in(0,7) for a_,b_ in((-9,-6),(10,-2),(-7,7))],[(2,1,0),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],None,False)),'cheese','prop','near')
# the flask lies on its side with the lid of the cake tin against it: a jump. The book somebody was reading: a roof one can drive under
T=R2(BX-60,BY-6,1.35); s.lathe(T(0,0,bz+6.6),[(0,-19),(6,-19),(6.6,-18),(6.6,14),(5,17),(4.4,17),(4.4,24),(0,24)],'plG','prop',26).rotation_euler=(0,math.pi/2,1.35); s.box(T(-4,-13.6,bz+6.1),(26,25,.9),'steel','wood',.4,(.50,0,1.35))
T=R2(BX+4,BY-54.+2,.12); bk=[]
for e in(1,-1): s.box(T(0,e*7.4,bz+8.4),(27,20,1.0),'drR','prop',.3,(e*-.93,0,.12)); s.box(T(0,e*6.6,bz+7.6),(25.6,18.4,1.6),'clothW',None,.2,(e*-.93,0,.12))
# shoes nobody needs on the grass, a hat, a ball
def shoe(x,y,rz,m,k=1.): T=R2(x,y,rz); z=ground(x,y); s.lathe(T(-5*k,0,z),[(0,.2),(4.6*k,.2),(4.8*k,1.6*k),(4.2*k,7*k),(3.4*k,7*k),(3.6*k,1.6*k)],m,'prop',18,'near',(1.25,1.,1.)).rotation_euler=(0,0,rz); ball(s,T(5*k,0,z+2.6*k),4.4*k,m,(1.75,1.02,.72),'prop',18).rotation_euler=(0,0,rz); s.box(T(1.5*k,0,z+.5),(22*k,8.8*k,1.),'mumW','prop',.4,(0,0,rz))
shoe(BX+76,BY+12,.5,'plB'); shoe(BX+79,BY-2,.2,'plB'); shoe(BX+78,BY-34,-.4,'mumR',.86); shoe(BX+84,BY-24,-1.9,'mumR',.86)
s.lathe((BX-52,BY+22,bz),[(15,.4),(15.4,.9),(8.6,1.4),(8.,8),(6,10.4),(0,11)],'timb','prop',34); s.tube([(BX-52+8.4*math.cos(t),BY+22+8.4*math.sin(t),bz+2.6) for t in np.linspace(0,6.283,30,endpoint=False)],1.,'mumR',True,None,6)
# ---------------------------------------------------------------- benches, lamps, bins, the board with the notices
def bench_(x,y,rz,w=60,k=1.12):
    T=R2(x,y,rz); z0=ground(x,y); P=lambda a,b,c:T(a*k,b,z0+c*k); [s.box(P(-7+i*4.6,0,18.5),(3.8*k,w,1.4),'timb','prop',.3,(0,0,rz)) for i in range(4)]; [s.box(P(-10.5-i*.9,0,25+i*5),(1.3,w,3.9*k),'timb','prop',.3,(0,-.18,rz)) for i in range(3)]
    for b in(-w*.38,w*.38): s.box(P(4,b,8.6),(1.8,2.4,19),'iron','prop',.2,(0,0,rz)); s.box(P(-9.6,b,17.6),(1.8,2.4,40),'iron','prop',.2,(0,-.12,rz)); s.box(P(-3,b,17.0),(17,2.4,1.4),'iron',None,.1,(0,0,rz))
bench_(1012,-424,math.pi/2); bench_(2008,-500,math.pi*.86); bench_(1470,-1176,2.3); bench_(1284,-300,-math.pi/2)
def lamppost(x,y): z=ground(x,y); s.lathe((x,y,z-1),[(0,0),(9,0),(9,4),(6,8),(5,30),(3.4,34),(2.8,170),(4,174),(0,176)],'iron','prop',18); s.box((x,y,z+188),(17,17,26),'trim',None,0); [s.box((x+a*8.6,y+b*8.6,z+188),(1.6,1.6,28),'iron',None,0) for a in(1,-1) for b in(1,-1)]; s.lathe((x,y,z+201),[(15,0),(13,3),(4,14),(2,20),(0,22)],'iron',None,8)
LAMPS=((1186,-262),(1122,-470),(1400,-232),(1690,-262),(1930,-474),(1112,-762),(1010,-1194),(1440,-1130),(1720,-958)); [lamppost(*p) for p in LAMPS]
def bin_(x,y,m='plG'): z=ground(x,y); s.lathe((x,y,z),[(0,0),(10,0),(11.4,2),(12.6,34),(13.2,35),(13.2,37),(11.6,37),(10.6,4),(0,4)],m,'prop',26); [s.box((x+12.*math.cos(t),y+12.*math.sin(t),z+19),(1.2,3.6,33),'timb',None,.3,(0,-.05,t)) for t in np.arange(0,6.28,.42)]
bin_(1052,-400); bin_(1960,-520); bin_(1506,-1168); bin_(1238,-300)
def board_(x,y,rz): T=R2(x,y,rz); z=ground(x,y); [s.box(T(0,e*27,z+30),(3.4,3.4,62),'timd','prop',.4,(0,0,rz)) for e in(1,-1)]; s.box(T(0,0,z+38),(2.2,54,36),'timb','prop',.4,(0,0,rz)); [s.box(T(0,0,z+c),(3.2,57,3),'timd',None,.4,(0,0,rz)) for c in(20,56)]; [s.box(T(e*5,0,z+63),(12,64,1.6),'rfB',None,.3,(0,e*.5,rz)) for e in(1,-1)]; return T,z
NT,nz_=board_(1216,-238,-math.pi*.62); lost(s,NT(1.3,-14,nz_+38),-math.pi*.62,15)
# a stake with a board at the landing, for one more notice
PX_,PY_,PW_=1483,-592,1.2; z=ground(PX_,PY_); s.box((PX_,PY_,z+13),(2.6,2.6,28),'timd','prop',.4,(0,.03,PW_)); T=R2(PX_,PY_,PW_); s.box(T(1.9,0,z+20),(1.2,18,15),'timb','prop',.3,(0,0,PW_)); [s.cyl(T(2.6,e*7.4,z+20+d*5.8),.35,.3,'iron','Z',None,8,.1) for e in(1,-1) for d in(1,-1)]
s.meta['stake']=[round(float(v),2) for v in(*T(2.7,0,z+20),PW_)]
s.meta['board']=[round(float(v),2) for v in(*NT(1.6,10,nz_+38),-math.pi*.62)]
# ---------------------------------------------------------------- the sandbox, and the castle in it
SX,SY,SA,SB=SBOX; SZ=KH+3.4
def sand(x,y): x,y=np.asarray(x,float),np.asarray(y,float); e=np.minimum(SA-np.abs(x-SX),SB-np.abs(y-SY)); return SZ+ss((e+2)/26.)*(1.5*np.sin(x*.083+1)*np.sin(y*.071+2)+1.1*np.sin(x*.141-y*.12)+.35*np.sin(x*.46+y*.21)*np.sin(y*.38)+1.2)
X,Y=np.meshgrid(np.linspace(SX-SA+2,SX+SA-2,60),np.linspace(SY-SB+2,SY+SB-2,50),indexing='ij'); o=mesh('sand',*grid(np.stack([X,Y,sand(X,Y)],-1)),None,True); o.data.flip_normals() if o.data.polygons[0].normal.z<0 else None; s.add(o,'sandy','rug','near')
u_,v_=np.linspace(SX-SA+2,SX+SA-2,30),np.linspace(SY-SB+2,SY+SB-2,25); s.meta['sand']=[SX-SA+2,SX+SA-2,SY-SB+2,SY+SB-2,30,25,[int(round(float(sand(x,y))*20)) for x in u_ for y in v_]]      # how high the sand lies, for those who stand in it (src/open/land.js)
for e in(1,-1):
    s.box((SX,SY+e*SB,KH+4.4),(2*SA+16,9,13),'timd','prop',1.4); s.box((SX+e*SA,SY,KH+4.4),(9,2*SB+7,13),'timd','prop',1.4)
for x,y in((1,1),(1,-1),(-1,1),(-1,-1)): s.cyl((SX+x*SA,SY+y*SB,KH+5.4),7,15,'timd','Z','prop',18,.8)
def ramp(a,b,w,m='timb',th=1.2):      # a board that leans on something: from a on the ground up to b
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); rz=math.atan2(d[1],d[0]); s.box(tuple((a+b)/2-np.array((0,0,th/2))),(L,w,th),m,'wood',.3,(0,-math.asin(d[2]/L),rz)); return rz
for e,n in((1,'n'),): 
    ramp((SX-14,SY+e*(SB+46),ground(SX-14,SY+e*(SB+46))+.1),(SX-14,SY+e*(SB+3),KH+11.6),19); ramp((SX-14,SY+e*(SB-44),float(sand(SX-14,SY+e*(SB-44)))+.1),(SX-14,SY+e*(SB+3.5),KH+11.6),19)
ramp((SX+SA+44,SY-20,ground(SX+SA+44,SY-20)+.1),(SX+SA+3,SY-20,KH+11.6),17); ramp((SX+SA-42,SY-20,float(sand(SX+SA-42,SY-20))+.1),(SX+SA+3.5,SY-20,KH+11.6),17)
CX,CY=SX+6,SY-38
def tower(x,y,R,H,n=8,taper=.86,m='sandw',z=None):      # turned out of a bucket: wider below, battlements on top
    z=float(sand(x,y))-1.5 if z is None else z; s.lathe((x,y,z),[(R*1.10,0),(R*1.0,1.6),(R*taper,H),(R*taper*.96,H+.5),(R*taper*.74,H+.5),(R*taper*.74,H-1.6),(0,H-1.8)],m,'prop',30); T_=2*math.pi/n
    for i in range(n): t=i*T_; s.box((x+R*taper*.86*math.cos(t),y+R*taper*.86*math.sin(t),z+H+2.2),(R*.24,R*.36,4.6),m,'prop',.7,(0,0,t))
    return z+H
def cwall(a,b,h,th=7,m='sandw',gate=None):      # a wall between two towers, with an arch through it
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); rz=math.atan2(*(b-a)[::-1]); c=(a+b)/2; z=float(sand(*c))-2; T=R2(*c,rz)
    if gate:      # strips from the arch to the outside, both faces, the reveal and the top
        w,hh=gate; I=[(-w,0)]+[(w*math.cos(t),hh-w+w*math.sin(t)) for t in np.linspace(math.pi,0,17)]+[(w,0)]; O=[(-L/2,0)]+[(float(np.interp(i,(0,4,12,16),(-L/2,-L/2,L/2,L/2))),float(np.interp(i,(0,4,12,16),(hh*.5,h,h,hh*.5)))) for i in range(17)]+[(L/2,0)]; k=len(I)
        V_=[T(u,e*th/2,z+v) for e in(-1,1) for u,v in I+O]; F=[]
        for i in range(k-1): F+=[(i,i+1,k+i+1,k+i),(2*k+i,3*k+i,3*k+i+1,2*k+i+1),(i,2*k+i,2*k+i+1,i+1),(k+i,k+i+1,3*k+i+1,3*k+i)]
        s.add(fix(mesh('cw',V_,F,None,False)),m,'prop','near')
    else: s.box(T(0,0,z+h/2),(L,th,h),m,'prop',.8,(0,0,rz))
    n=max(2,int(L/9)); [s.box(T((i-(n-1)/2)*L/n,0,z+h+1.6),(L/n*.52,th*.9,4.),m,'prop',.7,(0,0,rz)) for i in range(n) if True]
TW4=[(CX-40,CY-32),(CX+40,CY-32),(CX+40,CY+28),(CX-40,CY+28)]; [tower(x,y,14,34) for x,y in TW4]; cwall(TW4[3],TW4[2],24,8,gate=(10,17)); cwall(TW4[0],TW4[1],22,8); cwall(TW4[0],TW4[3],22,8); cwall(TW4[1],TW4[2],22,8)
KZ=tower(CX,CY-13,23,40,10,.88); KZ2=tower(CX,CY-13,13,24,8,.9,z=KZ-2.2); 
for i in range(7): t=i*math.pi/6+math.pi*.03; s.lathe((CX+20.6*math.cos(t),CY-13+20.6*math.sin(t),KZ-20),[(0,0),(1.7,.0),(1.9,3.6),(0,4.6)],'blackh',None,10)
for (x,y),h,m in(((CX,CY-13),KZ2+14,'hydr'),(TW4[2],KH+40,'plB'),(TW4[3],KH+40,'plY')): s.cyl((x,y,h+3),.55,34,'timb','Z',None,8,.1); s.add(mesh('fl',[(x+.5,y,h+19),(x+.5,y,h+8),(x+17,y+1.6,h+12.6)],[(0,1,2)],None,False),m,None,'near'); s.add(mesh('fl',[(x+.5,y,h+19),(x+17,y+1.6,h+12.6),(x+.5,y,h+8)],[(0,1,2)],None,False),m,None,'near')
q=np.random.RandomState(5)
for x,y in((CX-25,CY+45),(CX+25,CY+45)):      # a fence of sticks from ice lollies
    for i in range(5): u,v=x+(i-2)*5.6*(1 if x<CX else 1),y+math.sin(i*1.3)*1.4; s.box((u,v,float(sand(u,v))+4.6),(3.6,.9,13),'timb','prop',.4,(q.uniform(-.08,.08),q.uniform(-.1,.1),q.uniform(-.2,.2)))
def bucket(x,y,z,R,m,lie=None): o=s.lathe((x,y,z),[(0,0),(R*.74,0),(R,R*1.7),(R*1.06,R*1.72),(R*1.06,R*1.86),(R*.94,R*1.86),(R*.68,R*.1),(0,R*.1)],m,'prop',28); lie and setattr(o,'rotation_euler',lie); return o
bz_=float(sand(SX-78,SY+34)); bucket(SX-78,SY+34,bz_+9.6,10,'hydr',(math.pi/2-.18,0,.7)); T=R2(SX-62,SY-6,2.3); z_=float(sand(SX-62,SY-6)); s.box(T(0,0,z_+1.4),(17,12,1.2),'plB','prop',.5,(0,-.06,2.3)); [s.box(T(0,e*6,z_+2.6),(17,1.2,3.4),'plB','prop',.4,(0,-.06,2.3)) for e in(1,-1)]; s.cyl(T(20,0,z_+3),1.8,25,'plB','X','prop',14,.4,rot=(0,-.06,2.3)); s.box(T(33,0,z_+3.8),(3,10,3),'plB','prop',.8,(0,-.06,2.3))
def star_(x,y,z,R,h,m): P=[((R if i%2==0 else R*.5)*math.cos(i*math.pi/5+.3),(R if i%2==0 else R*.5)*math.sin(i*math.pi/5+.3)) for i in range(10)]; s.add(fix(mesh('st',[(x,y,z+h*1.2)]+[(x+a*.8,y+b*.8,z+h) for a,b in P]+[(x+a,y+b,z) for a,b in P],[(0,1+i,1+(i+1)%10) for i in range(10)]+[(1+i,11+i,11+(i+1)%10,1+(i+1)%10) for i in range(10)],None,False)),m,'prop','near')
star_(SX+66,SY+40,float(sand(SX+66,SY+40))-.4,10,5,'sandw'); star_(SX+88,SY+22,float(sand(SX+88,SY+22))-.4,9,4.6,'sandw'); star_(SX+82,SY+62,float(sand(SX+82,SY+62))+.2,9.6,4,'plY')
# ---------------------------------------------------------------- the slide: up a gangway from the north, down in the south
LX=1400.; G0=KH; PZ_=G0+58
def slab_(x0,x1,ya,za,yb,zb,m,n=14,th=1.6,col='wood',cleat=True):
    a,b=np.array((ya,za)),np.array((yb,zb)); L=np.linalg.norm(b-a); an=math.atan2(zb-za,yb-ya); [s.box(((x0+x1)/2,ya+(yb-ya)*(i+.5)/n,za+(zb-za)*(i+.5)/n-th/2),(x1-x0,L/n-.5,th),m,None,.25,(an,0,0)) for i in range(n)]; s.box(((x0+x1)/2,(ya+yb)/2,(za+zb)/2-th/2),(x1-x0,L,th),None,col,0,(an,0,0),'phys')
ry0,ry1=-748,-934; gz=ground(LX,ry0); slab_(LX-13,LX+13,ry0,gz+.2,ry1,PZ_,'timb',26); [s.box((LX+e*13.8,(ry0+ry1)/2,(gz+PZ_)/2+1.2),(1.8,math.hypot(ry1-ry0,PZ_-gz),5),'timd','prop',.4,(math.atan2(PZ_-gz,ry1-ry0),0,0)) for e in(1,-1)]
slab_(LX-24,LX+24,ry1,PZ_,-984,PZ_,'timb',7)
for x in(-24,24):
    for y in(-937,-981): s.box((LX+x,y,G0+60),(4.6,4.6,122),'plY','prop',.9)
[s.box((LX+e*24,-959,PZ_+c),(2.4,40,2.4),'plY','prop',.6) for e in(1,-1) for c in(9,17)]; [s.box((LX+e*24,-959+k*8,PZ_+9),(1.4,1.4,17),'plY',None,.3) for e in(1,-1) for k in(-2,-1,0,1,2)]; [s.box((LX+e*18.6,-937,PZ_+c),(9,2.2,2.2),'plY','prop',.6) for e in(1,-1) for c in(9,17)]; [s.box((LX+e*18.8,-982,PZ_+c),(8.6,2.2,2.2),'plY','prop',.6) for e in(1,-1) for c in(9,17)]
s.add(fix(mesh('rf2',[(LX-31,-930,PZ_+58),(LX+31,-930,PZ_+58),(LX+31,-988,PZ_+58),(LX-31,-988,PZ_+58),(LX,-959,PZ_+88)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],None,False)),'hydr',None,'near'); ball(s,(LX,-959,PZ_+90),4.4,'plY')
yy=np.array([-984,-990,-1000,-1016,-1034,-1052,-1070,-1086,-1100,-1112,-1124]); zz=np.interp(yy[::-1],[-1124,-1112,-1098,-1080,-1000,-990,-984],[G0+7.6,G0+7.8,G0+10,G0+17.5,PZ_-9,PZ_-2.2,PZ_])[::-1]; U=np.linspace(-1,1,13); X=LX+14*np.sign(U)*np.minimum(1,np.abs(U)*1.25); lip=8.5*np.clip((np.abs(U)-.72)/.28,0,1)**1.5; XX=np.repeat(X[:,None],len(yy),1); YY=np.repeat(yy[None,:],13,0); s.sheet(XX,YY,zz[None,:]+lip[:,None]+.7*np.abs(U[:,None])**2,'hydr','wood','near',.7)
for y,z in((-1050,G0+34),(-1106,G0+8)): [s.cyl((LX+e*11,y,z/2+G0/2-2),1.8,z-G0+4,'plY','Z','prop',12,.4) for e in(1,-1)]
# the frame of the swings. What hangs from it is drawn in the page
WX,WY=1238,-1202; s.meta['swing']=[WX,WY,G0+92,44]
for e in(1,-1):
    y=WY+e*46; [s.tube([(WX+k*30,y+e*6,ground(WX+k*30,y+e*6)-1),(WX,y,G0+94)],2.6,'plB',False,'prop',12) for k in(1,-1)]; s.tube([(WX+15,y+e*3,G0+48),(WX-15,y+e*3,G0+48)],1.7,'plB',False,None,10)
s.tube([(WX,WY-48,G0+93),(WX,WY+48,G0+93)],2.8,'plB',False,'prop',12); [s.cyl((WX,WY+u,G0+90.4),1.3,3.4,'steel','Z',None,8,.2) for u in(-30,-8,8,30)]
# the foot of the seesaw, and a duck on a spring
EX,EY=1060,-1183; s.meta['seesaw']=[EX,EY,ground(EX,EY)+7,-.30]; s.box((EX,EY,ground(EX,EY)+1.6),(6,22,7),'plG','prop',1.,(0,0,-.30)); s.cyl((EX,EY,ground(EX,EY)+5.0),2.2,27,'steel','Y','prop',16,.4,rot=(0,0,-.30))
kx,ky=1000,-905; kz=ground(kx,ky); s.tube([(kx+5*math.cos(t),ky+5*math.sin(t),kz+t*.72) for t in np.linspace(0,6*2*math.pi*.9,120)],.9,'steel'); s.cyl((kx,ky,kz+.8),10,1.6,'conc','Z','prop',26,.4); s.cyl((kx,ky,kz+13),4,26,None,'Z','prop',12,0,lm='phys'); ball(s,(kx,ky,kz+33),11,'plY',(1.5,.8,.8),'prop',24); ball(s,(kx+13,ky,kz+44),7.6,'plY',(1,.86,1),'prop',22); s.box((kx+22,ky,kz+43),(8,6.4,3),'cheese' if False else 'plG',None,1.2); [ball(s,(kx+17,ky+e*5.2,kz+46.5),1.5,'blackh') for e in(1,-1)]; s.cyl((kx+8,ky,kz+39),1.4,30,'hydr','Y',None,12,.4); s.box((kx-6,ky,kz+42),(12,9,2),'hydr',None,.8)
# ---------------------------------------------------------------- the gardener's corner: the shed, a wheelbarrow, molehills, leaves raked together
HX_,HY_=SHED; hz_=ground(HX_,HY_); HW,HD,HH=54,40,84      # half as wide, half as deep, as high as this. The door is in the north, and is drawn in the page
bx(HX_-HW-3,HX_+HW+3,HY_-HD-3,HY_+HD+3,hz_-3,hz_+1.6,'step','prop',.8); s.meta['shed']=[HX_,HY_+HD,hz_+1.6]
def boards(x0,x1,y,z0,z1,m,ax='x',th=2.4,step=9.):      # upright boards, seen from both sides
    n=max(1,int(round((x1-x0)/step))); h=(x1-x0)/n
    for i in range(n): c=x0+(i+.5)*h; s.box((c,y+(i%2)*.5,(z0+z1)/2) if ax=='x' else (y+(i%2)*.5,c,(z0+z1)/2),(h-.3,th,z1-z0) if ax=='x' else (th,h-.3,z1-z0),m,None,.25)
    s.box(((x0+x1)/2,y,(z0+z1)/2) if ax=='x' else (y,(x0+x1)/2,(z0+z1)/2),(x1-x0,th,z1-z0) if ax=='x' else (th,x1-x0,z1-z0),None,'prop',0,lm='phys')
y=HY_+HD-1.5; boards(HX_-HW,HX_-19,y,hz_,hz_+HH,'sidS'); boards(HX_+19,HX_+HW,y,hz_,hz_+HH,'sidS'); boards(HX_-19,HX_+19,y,hz_+66,hz_+HH,'sidS'); boards(HX_-HW,HX_+HW,HY_-HD+1.5,hz_,hz_+HH,'sidS'); [boards(HY_-HD,HY_+HD,HX_+e*(HW-1.5),hz_,hz_+HH,'sidS','y') for e in(1,-1)]
for e in(1,-1): s.add(fix(mesh('gb',[(HX_-HW,HY_+e*(HD-1.5),hz_+HH),(HX_+HW,HY_+e*(HD-1.5),hz_+HH),(HX_,HY_+e*(HD-1.5),hz_+HH+36)],[(0,1,2)],None,False)),'sidS',None,'near'); s.box((HX_+e*33,HY_,hz_+HH+15),(84,2*HD+18,3),'rfS',None,.4,(0,e*math.atan2(36,HW),0),'far'); s.box((HX_+e*21,HY_+HD+.6,hz_+33),(4.4,3,68),'trim',None,.4)
s.box((HX_,HY_+HD+.6,hz_+68),(46,3,4.4),'trim',None,.4); win_=(HX_+38,HY_+HD+.8,hz_+46); s.box(win_,(20,1.4,22),'glassd',None,.2); [s.box((win_[0]+a,win_[1]+.9,win_[2]+b),(c,2.2,d),'trim',None,.3) for a,b,c,d in((-10.6,0,2.6,25),(10.6,0,2.6,25),(0,11.6,24,2.6),(0,-11.6,26,3),(0,0,1.6,22),(0,0,20,1.6))]
# inside: shelves with pots, sacks
for z in(26,50): s.box((HX_,HY_-HD+11,hz_+z),(96,15,2),'timb','prop',.4); 
def pot(x,y,z,R,m='bkP'): s.lathe((x,y,z),[(0,0),(R*.72,0),(R,R*1.5),(R*1.14,R*1.5),(R*1.14,R*1.9),(R*.96,R*1.9),(R*.9,R*1.5),(0,R*1.4)],m,'prop',20)
for i in range(6): pot(HX_-40+i*15.5,HY_-HD+11,hz_+27,4.2+(i%3)*.8)
for i in range(4): s.box((HX_-30+i*20,HY_-HD+11,hz_+56),(12,9,9.5),('plB','drR','trim','plG')[i],None,.5)
[s.box((HX_+34,HY_-14+k*3,hz_+6+k*8.6),(30,21,9),'clothW','prop',3.,(0,0,.1*k)) for k in(0,1)]
[s.cyl((HX_-HW+7,HY_+4+i*9,hz_+30),.9,60,'timb','Z',None,8,.2,rot=(0,-.06,0)) for i in range(3)]
pot(HX_-36,HY_+HD+14,ground(HX_-36,HY_+HD+14),8); pot(HX_-50,HY_+HD+20,ground(HX_-50,HY_+HD+20),6)
def flowerc(x,y,z,m,R=1.,seed=0): qz=np.random.RandomState(seed); P=[(x+R*7*a*math.cos(b),y+R*7*a*math.sin(b),z+R*(6.4-3.6*a*a)+qz.uniform(-.4,.4)) for a,b in zip(qz.uniform(0,1,46)**.6,qz.uniform(0,6.283,46))]; leaves(s,P,m,(.9*R,1.6*R),seed,'near',.5); leaves(s,[(p[0],p[1],p[2]-R*1.6) for p in P[::2]],'lg1',(1.*R,1.9*R),seed+1,'near',1.); s.lathe((x,y,z),[(5.4*R,0),(6.6*R,2.6*R),(3*R,5.2*R),(0,5.6*R)],'hedg',None,14)
flowerc(HX_-36,HY_+HD+14,ground(HX_-36,HY_+HD+14)+13,'mumY',1.3,3); flowerc(HX_-50,HY_+HD+20,ground(HX_-50,HY_+HD+20)+9.5,'mumR',1.,4)
T=R2(1868,-1096,2.5); z=ground(1868,-1096); o=s.lathe(T(0,0,z+9),[(10,0),(17,15),(17.6,15.4),(17.,16),(9.4,1),(0,1)],'plG','prop',4); o.rotation_euler=(0,0,2.5+math.pi/4); o.scale=(1.5,1.1,1); s.cyl(T(22,0,z+7),7,4,'rubb','Y','prop',24,.8,rot=(0,0,2.5)); [s.tube([T(23,e*3,z+7),T(8,e*8,z+9),T(-18,e*12,z+12),T(-44,e*13,z+20)],1.1,'iron',False,'prop',8) for e in(1,-1)]; [s.tube([T(-14,e*11,z+12),T(-18,e*12,z)],1.1,'iron',False,'prop',8) for e in(1,-1)]
qz=np.random.RandomState(7); leaves(s,[T(qz.uniform(-13,13),qz.uniform(-10,10),z+24+qz.uniform(-1,3)) for _ in range(260)],'aut1',(1.6,3.),3,'near'); leaves(s,[T(qz.uniform(-12,12),qz.uniform(-9,9),z+25+qz.uniform(-1,3.4)) for _ in range(200)],'aut0',(1.6,3.),4,'near')
HEAPS=[(1706,-986,24),(1822,-1000,28),(1548,-960,22),(1424,-1240,24)]; s.meta['heaps']=[list(h) for h in HEAPS]
for i,(x,y,R) in enumerate(HEAPS): [leaves(s,[(lambda t,u:(x+R*u*math.cos(t),y+R*u*math.sin(t),ground(x+R*u*math.cos(t),y+R*u*math.sin(t))+R*.42*(1-u**1.6)*qz.uniform(.35,1.05)+.4))(qz.uniform(0,6.283),qz.uniform(0,1)**.62) for _ in range(330)],m,(1.8,3.4),i*9+k,'near',.6) for k,m in enumerate(('aut0','aut1','ly0'))]; s.lathe((x,y,ground(x,y)-.6),[(R*.86,0),(R*.6,R*.22),(R*.25,R*.34),(0,R*.36)],'aut2',None,16)
for x,y,R in((1640,-1160,8),(1668,-1196,7),(1702,-1212,8.6),(1610,-1188,6.4),(1796,-1192,8)): z=ground(x,y); s.lathe((x,y,z-1),[(R*1.5,0),(R*1.1,R*.32),(R*.5,R*.72),(0,R*.8)],'mud','rug',18); [rock(x+R*1.2*math.cos(t),y+R*1.2*math.sin(t),qz.uniform(.5,1.2),z+.1,'mud',None,n=6) for t in np.arange(0,6.28,.8)]
# ---------------------------------------------------------------- what lies about: leaves under the trees, acorns, mushrooms in a ring, a sundial, a kite nobody could reach
qz=np.random.RandomState(11)
def land_(x,y): return water(x,y)>7 and x>916 and x<2098 and y<-202 and y>-1280 and not(abs(x-SX)<SA+12 and abs(y-SY)<SB+12) and not(abs(x-BX)<80 and abs(y-BY)<68)
for i,(x,y,k) in enumerate(TREES+[(OAK[0],OAK[1],40),(ISLE[0],ISLE[1],0)]):
    if not k: continue
    big=k>30; n=520 if big else 96; Rr=200 if big else 72; P=[]
    for _ in range(n): t,u=qz.uniform(0,6.283),qz.uniform(.18,1)**.7*Rr; a,b=x+u*math.cos(t),y+u*math.sin(t); land_(a,b) and P.append((a,b,float(ground(a,b))+qz.uniform(.18,.5)))
    m=('aut0','aut2') if big else (('ly0','ly1'),('aut0','aut1'),('lg0','ly1'))[i%3]; [leaves(s,P[j::2],m[j],(1.1,2.1),i*5+j,'near',.24) for j in(0,1)]
M('puddle','plain','#5f7488',.03,0,16,'#48545e'); M('chalk','paint','#f7f4ec',1,0,24); M('chalkp','paint','#f0a6b8',1,0,24); M('chalkb','paint','#9cc8e8',1,0,24)
M('acn','wood','#b98046',.45,0,8,'#8f5e30'); M('acc','wood','#7a5a3a',.8,0,5,'#54391f')
def acorn(x,y,z,rz=0,k=1.,tilt=1.3): o=s.lathe((x,y,z+.75*k),[(0,-1.28*k),(.12*k,-1.08*k),(.42*k,-.95*k),(.66*k,-.6*k),(.76*k,-.1*k),(.74*k,.3*k)],'acn',None,14); o.rotation_euler=(tilt,0,rz); p=s.lathe((x,y,z+.75*k),[(.80*k,.22*k),(.92*k,.36*k),(.86*k,.72*k),(.5*k,1.02*k),(.1*k,1.12*k),(.1*k,1.4*k),(0,1.42*k)],'acc',None,14); p.rotation_euler=(tilt,0,rz)
for i in range(26): t,d=qz.uniform(0,6.28),qz.uniform(52,170); x,y=OAK[0]+d*math.cos(t),OAK[1]+d*math.sin(t); land_(x,y) and acorn(x,y,float(ground(x,y))+.2,qz.uniform(0,6.28),qz.uniform(.95,1.25))
M('mushR','plastic','#c42a1c',.3,0,14); M('mushW','plaster','#f2ead8',.8,0,14)
def mush(x,y,k): z=float(ground(x,y)); s.lathe((x,y,z-.4),[(.9*k,0),(.62*k,1.2*k),(.55*k,3.2*k),(.6*k,3.9*k)],'mushW','prop',14); s.lathe((x,y,z-.4),[(.5*k,3.7*k),(2.1*k,3.5*k),(2.3*k,3.9*k),(1.9*k,4.9*k),(1.05*k,5.6*k),(0,5.8*k)],'mushR','prop',20); [s.lathe((x+1.55*k*math.cos(t+.3),y+1.55*k*math.sin(t+.3),z+4.62*k),[(.36*k,0),(.30*k,.2*k),(.14*k,.32*k),(0,.35*k)],'mumW',None,9) for t in np.arange(0,6.28,1.05)]
for i in range(11): t=i*2*math.pi/12+.3; mush(1236+22*math.cos(t),-556+22*math.sin(t),1.+.75*(i*7%5)/5)
for x,y,k in((1282,-462,1.9),(1276,-455,1.2),(1344,-468,1.5),(1900,-1212,1.4),(1892,-1205,2.),(1834,-722,1.3)): mush(x,y,k)
DX_,DY_=1240,-346; z=float(ground(DX_,DY_)); s.lathe((DX_,DY_,z-1),[(15,0),(15,3),(10,4),(6.6,8),(5.6,26),(6.8,34),(12,37),(15,38),(15,41),(0,41)],'step','prop',28); s.add(fix(mesh('gn',[(DX_-7,DY_-.5,z+40),(DX_-7,DY_+.5,z+40),(DX_+7,DY_+.5,z+40),(DX_+7,DY_-.5,z+40),(DX_+6,DY_,z+51)],[(0,1,2,3),(0,1,4),(1,2,4),(2,3,4),(3,0,4)],None,False)),'brass',None,'near'); [s.box((DX_+12*math.cos(t),DY_+12*math.sin(t),z+40.2),(3,.7,.4),'iron',None,0,(0,0,t)) for t in np.arange(0,6.28,math.pi/6)]
KP=np.array((1482,-742,118.)); u_,v_=np.array((.42,-.30,.86)),np.array((.80,.55,-.20)); K4=[KP+u_*24,KP+v_*15,KP-u_*30,KP-v_*15]; 
for (a,b),m in zip(((0,1),(1,2),(2,3),(3,0)),('hydr','plY','hydr','plY')): o=mesh('kt',[tuple(KP),tuple(K4[a]),tuple(K4[b])],[(0,1,2)],None,False); s.add(o,m,None,'near'); o=mesh('kt',[tuple(KP-.12),tuple(K4[b]-.12),tuple(K4[a]-.12)],[(0,1,2)],None,False); s.add(o,m,None,'near')
tl=[tuple(K4[2]+np.array((4*math.sin(i*.8),4*math.cos(i*.7)-i*1.2,-i*7.))) for i in range(9)]; s.tube(tl,.35,'timb',False,None,6); [s.add(fix(mesh('bw',[(p[0]-4,p[1],p[2]+2),(p[0]-4,p[1],p[2]-2),(p[0]+4,p[1],p[2]+2),(p[0]+4,p[1],p[2]-2),(p[0],p[1]+.6,p[2])],[(0,1,4),(2,4,3),(1,0,4),(3,4,2)],None,False)),('plB','mumW')[i%2],None,'near') for i,p in enumerate(tl[1:])]
# puddles on the paths, and the way somebody in a hurry took: out of the tunnel, along the path behind the bench, clear of the roots of the oak, and straight on to the end of the landing
def puddle(x,y,a,b,seed=1,m='puddle'):
    P=[(x,y)]+[(x+q*a*math.cos(t)*(1+.16*math.sin(3*t+seed)),y+q*b*math.sin(t)*(1+.2*math.sin(2*t+seed))) for q in(.5,1) for t in np.linspace(0,2*np.pi,40,endpoint=False)]; o=mesh('pud',[(u,v,float(ground(u,v))+.3) for u,v in P],[(0,1+i,1+(i+1)%40) for i in range(40)]+[(1+i,41+i,41+(i+1)%40,1+(i+1)%40) for i in range(40)],None,False); s.add(o,m,None,'share')
PUDS=[(1160,-398,20,12),(1092,-352,17,9),(1480,-264,24,10),(1322,-776,16,9),(1746,-931,22,10)]; [puddle(*p,i) for i,p in enumerate(PUDS)]; s.meta['puddles']=[list(p) for p in PUDS]
TRK=[(953,-300),(964,-332),(1004,-352),(1080,-354),(1140,-338),(1185,-304),(1240,-270),(1300,-260),(1356,-276),(1388,-318),(1424,-360),(1462,-396),(1508,-450),(1517,-503),(1501,-545),(1504,-574),(1524,-589.6),(1556,-604.8),(1586,-619)]; M('trk','plain','#4a3a26',.8,0,16)
def tracks(P,m,z=.28,w=.44,hw=.82,ground=ground):
    Q=spl(P,5); T_=np.gradient(Q,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); N=np.stack([-T_[:,1],T_[:,0]],1)
    for e in(1,-1):
        V_=[]; [V_.extend([(p[0]+n_[0]*(e*hw+a),p[1]+n_[1]*(e*hw+a),float(ground(p[0]+n_[0]*(e*hw+a),p[1]+n_[1]*(e*hw+a)))+z) for a in(-w/2,w/2)]) for p,n_ in zip(Q,N)]; o=mesh('tr',V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(Q)-1) if i%2==0 or i%7],None,False); o.data.flip_normals() if o.data.polygons[0].normal.z<0 else None; s.add(o,m,None,'share')
    return Q
def jetty(x,y):      # the ground, or the landing where one stands on that
    u,v=(x-JA[0])*math.cos(jr)+(y-JA[1])*math.sin(jr)+30,-(x-JA[0])*math.sin(jr)+(y-JA[1])*math.cos(jr); return JTOP-(JTOP-JZ)*min(u,30)/30+.12 if u>0 and abs(v)<12 else ground(x,y)
QT=tracks(TRK,'trk',ground=jetty); PATHS.append([3.4,[[round(float(a),1),round(float(b),1)] for a,b in QT[::3]]])
# ---------------------------------------------------------------- the soldiers' race: the north path, up the gangway, down the slide, past the swings, over the seesaw, round the sandbox
G_=lambda x,y,w=17,st='ttape',z=.1:(x,y,float(ground(x,y))+z,w,st); W_=lambda y,z,w=22:(LX,y,z+.1,w,'wood')
s.course([[G_(1130,-806),G_(1190,-804),G_(1246,-796),G_(1306,-776),G_(1346,-748,17,'lawn',.05),G_(1376,-727,17,'lawn',.05),G_(1394,-728,18,'lawn',.05),W_(-752,gz+.6,20),W_(-790,float(np.interp(-790,(ry1,ry0),(PZ_,gz+.2)))),W_(-860,float(np.interp(-860,(ry1,ry0),(PZ_,gz+.2)))),W_(-934,PZ_),W_(-960,PZ_),W_(-984,PZ_),W_(-1000,PZ_-9),W_(-1080,KH+17.5),W_(-1100,KH+9.6),W_(-1124,KH+7.6),G_(1398,-1150,20,'lawn',.05),G_(1374,-1178),G_(1330,-1195),G_(1270,-1200),G_(1190,-1202),G_(1130,-1198),G_(1088,-1191),G_(1034,-1174),G_(990,-1144),G_(962,-1100),G_(948,-1050),G_(944,-990),G_(948,-930),G_(966,-876),G_(996,-838),G_(1040,-814),G_(1080,-807)]])
for k in range(len(s.P)):
    if s.St[k] in('ttape','lawn'): s.P[k,2]=float(ground(*s.P[k][:2]))+.1
for idx in s.segs(('ttape',)): s.tapes(idx,'near','chalk',lambda x,y:float(ground(x,y))+.28)
for q_ in range(2):
    for b in range(15): c=s.P[0]+s.T[0]*(q_*1.3)+s.R[0]*((b-7)*17/15); (q_+b)%2 and s.box((c[0],c[1],float(ground(c[0],c[1]))+.28),(1.25,17/15*.96,.06),'chalk',None,0,lm='share')
for f_ in(-1,1): s.cyl((1130,-806+f_*10.6,float(ground(1130,-806))+3.6),.55,7.4,'chalkb' if f_>0 else 'chalkp','Z','prop',12,.1)
for k,x,y in(('ball',1700,-300),('ball',1160,-720),('marble',1096,-930),('marble',1102,-933),('marble',1168,-918),('duck',1070,-930),('can',1222,-312),('cork',1546,-330),('crayon',1520,-392),('can',1494,-1152),('cork',1980,-520)): s.prop(k,x,y,float(sand(x,y) if abs(x-SX)<SA and abs(y-SY)<SB else ground(x,y))+.3,x*.1)
BARE=[[x,y,k*1.5+3] for x,y,k in TREES]+[[OAK[0],OAK[1],58],[BX,BY,0],[SHED[0],SHED[1],0]]+[[x,y,R+1] for x,y,R in HEAPS]+[[x,y,11] for x,y in LAMPS]+[[DX_,DY_,16]]
dome(s,'day',SUN,'#a9cdee'); s.meta.update(title='The park',walls=[870,X1,Y0-60,48,470],dome=7.5,haze=[.80,.80,.76,.00034],bare=BARE,beds=[[SX-SA-7,SX+SA+5,SY-SB-5,SY+SB+5],[BX-BW/2-1,BX+BW/2+1,BY-BD/2-1,BY+BD/2+1],[SHED[0]-58,SHED[0]+58,SHED[1]-44,SHED[1]+44],[LX-16,LX+16,-940,-742],[LX-14,LX+14,-1126,-1090]])
s.meta['pits']=[[928,972,-306,-214,float(KH),TZ],[TX-TW,TX+TW,-214,60,TZ,TZ]]; s.meta['creek']=[[round(float(a),1),round(float(b),1)] for a,b in list(CREEK[::4])+[CREEK[-1]]]; s.meta['square']=[72,-24]; s.meta['jetty']=[*JA,*JB,JZ]
# how far it is from the next thing on which no grass grows, for the grass in the page (src/open/land.js): eighths of a unit from -2 up, every 4 units
ex_,ey_=np.meshgrid(np.arange(X0,X1+1,4.),np.arange(-200.,Y0-1,-4.),indexing='ij'); ed=np.minimum(water(ex_,ey_)-7.6,np.minimum(np.minimum(ex_-924,2082-ex_),np.minimum(-206-ey_,ey_+1268)))
for w_,P_ in PATHS: ed=np.minimum(ed,pd(ex_,ey_,P_)-w_-.8)
for x0,x1,y0,y1 in s.meta['beds']+[[932,964,-318,-196]]: ed=np.minimum(ed,np.maximum(np.maximum(x0-ex_,ex_-x1),np.maximum(y0-ey_,ey_-y1)))
s.meta['land']['edge']=dict(d=4,n=[int(v) for v in ed.shape],z=base64.b64encode(np.clip(np.round((ed+2)*8),0,255).astype(np.uint8).tobytes()).decode())
if __name__=='__main__': main(s,(1600,-520,28),nearsize=int(os.environ.get('NEAR',4096)),floorsize=int(os.environ.get('FLOOR',4096)),farsize=int(os.environ.get('FAR',2048)))
