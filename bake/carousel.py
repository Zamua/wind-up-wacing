# GRAND GALLOPERS: a children's carousel at the fair, after the last ride. Everything here turns: a wheel of fortune that lies on its back, the platform under the galloping horses, the paper music that runs into the organ. 1 unit = 2 cm.
from fairkit import *
s=Room('carousel',(-150,150,-110,110,140)); r=s.rng; s.meta.update(zs=[1.4,5,9,14,22,34,54,84],baseSurf='tile'); sheet_fair(); A=s.ART; fairlamps(s)
C,RP,ZP=(16.,4.),64.,7.; WF=(113.,-1.,27.)      # the platform: middle, radius, height; the wheel of fortune: middle, radius
def pol(a,q,z=0): a=math.radians(a); return (C[0]+q*math.cos(a),C[1]+q*math.sin(a),z)
def rp(a,q,w): return (*pol(a,q,ZP),w,'plate')
s.course([[(0,-86,0,17,'tape'),(40,-87,0,17,'tape'),(74,-82,0,17,'tape'),(98,-64,0,17,'tape'),(110,-42,0,19,'tape'),(113,-22,0,24,'tape'),(113,-1,0,26,'tape'),(113,20,0,24,'tape'),(109,44,0,18,'tape'),(94,68,0,17,'tape'),(68,87,0,17,'tape'),(32,94,0,17,'tape'),(-8,95,0,17,'tape'),(-44,93,0,16,'tape'),(-70,82,0,15,'tape'),(-83,64,0,14.4,'tape'),(-84,48,.05,14.6,'plastic'),(-79,31,3.3,13.4,'plastic'),(-66.5,13,6.9,14,'plastic'),(-51.6,-2.1,ZP+.06,14.5,'plastic'),(-50.7,-2.9,ZP+.03,14.5,'plate'),
rp(200,54,16),rp(222,48,16.5),rp(250,46,17),rp(285,46,17),rp(320,46,17),rp(355,46,17),rp(25,46.5,17),rp(43,51,17),rp(58,60,19),rp(74,69,21),(*pol(90,73.2,ZP),20,'plate'),rp(104,75.2,19.5),rp(118,74.9,19),rp(126,74.2,18.4),(*pol(133,74.2,ZP+.06),17.4,'plastic'),(-50,47,7.9,15.4,'plastic'),(-66,41,9.0,13.6,'plastic'),(-83,39.5,9.7,12.5,'plastic',-4),(-104,37.5,9.2,12.5,'plastic',-8),(-121,30,7.4,12.5,'plastic',-6),(-126.4,13,5.4,13.4,'plastic'),(-127,6,5.2,14,'belt'),(-127,-24,5.2,14,'belt'),(-127,-49,5.2,14,'belt'),(-127,-55,5.5,14,'air'),(-126,-68,2.6,16,'air'),(-122,-76,.0,18,'tape'),(-108,-86,0,18,'tape'),(-76,-89,0,17,'tape'),(-38,-87,0,17,'tape')]])
M('rideR','paint','#c42a20',.34,0,40)
s.build('rideR'); s.startline()
x0,x1,y0,y1,H=s.B
ground(s); night_sky(s); fence(s)
M('cr_deck','planks','#c9a987',.5,0,60,'#7d5c3c'); M('cr_red','paint','#b8242c',.42,0,24); M('cr_crm','paint','#f0e4c8',.5,0,24); M('cr_gold','plain','#d9a240',.34,.6,16,'#c08e36'); M('cr_teal','paint','#17767f',.45,0,24); M('cr_pa','atlas_fair','#ffffff',.5,0,1,'#8a7468'); M('cr_pg','atlas_fair','#ffffff',.16,0,1,'#8a7468'); M('cr_glass','plain','#c8d6de',.06,.9,16,'#5a6066'); lamp(s,'cr_bulb','#ffcf8a',10,9)
# ---- the platform: boards in rings, painted edge. What stands on it turns with it (materials cr_, see meta.spins)
n=72; an=np.linspace(0,2*np.pi,n+1)
RI=[20.5,28.5,28.9,36.6,37.0,46.8,47.2,57,57.4,62.2,RP]
for k in range(len(RI)-1):
    m='cr_deck' if k%2==0 else 'cr_gold'; m='cr_red' if k==len(RI)-2 else m; V_=[]; F_=[]
    for a in an[:-1]: V_+=[(C[0]+RI[k]*math.cos(a),C[1]+RI[k]*math.sin(a),ZP),(C[0]+RI[k+1]*math.cos(a),C[1]+RI[k+1]*math.sin(a),ZP)]
    F_=[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)]; o=mesh('deck',V_,F_,None,False); uv=o.data.uv_layers.new(name='uv0')
    for p in o.data.polygons:
        for li in p.loop_indices: vi=o.data.loops[li].vertex_index; i=vi//2; j=i if not(p.index==n-1 and i==0) else n; uv.data[li].uv=((j*RI[k+1]*2*math.pi/n)/60,(RI[k+vi%2]+k*7)/60)
    o.data.materials.append(s.mat(m)); s.o.append(dict(o=o,m=m,col=None,lm='near',cm=None))
for i in range(24): a=2*math.pi*i/24; s.box((C[0]+42*math.cos(a),C[1]+42*math.sin(a),ZP-.02),(42,.22,.1),'cr_gold',None,0,(0,0,a))
def ring_pic(R0_,z0,z1,k,n,m,out=1,rep=1,R2=None):
    q=s.ART[k]; R2=R2 or R0_
    for i in range(n):
        a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; u0,u1=(i*rep/n)%1,(i*rep/n)%1+rep/n; P=[(C[0]+R0_*math.cos(a0),C[1]+R0_*math.sin(a0),z0),(C[0]+R0_*math.cos(a1),C[1]+R0_*math.sin(a1),z0),(C[0]+R2*math.cos(a1),C[1]+R2*math.sin(a1),z1),(C[0]+R2*math.cos(a0),C[1]+R2*math.sin(a0),z1)]
        P=P if out>0 else [P[1],P[0],P[3],P[2]]; quad(s,P,m,'near',[q[0]+u0*q[2],q[1],(u1-u0)*q[2],q[3]])
ring_pic(RP+.02,.5,ZP-.5,'deckside',72,'cr_pa',1,6); 
for z,q in((ZP-.25,.5),(.3,.4)): s.lathe((C[0],C[1],z),[(RP-.1,-q),(RP+.35,-q*.6),(RP+.35,q*.4),(RP-.1,q)],'cr_gold',None,72)

def stage(a0,a1,r1,z=ZP,edge=None):      # a fixed landing beside the platform: where one gets on and off
    n=14; A_=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; r0=RP+.55; n=14 if edge is None else 40; A_=[math.radians(a0+(a1-a0)*i/n) for i in range(n+1)]; R1=[edge(math.degrees(a)) if edge else r1 for a in A_]; p=lambda a,q,zz:(C[0]+q*math.cos(a),C[1]+q*math.sin(a),zz)
    V_=[p(a,q,zz) for a,r1 in zip(A_,R1) for q,zz in((r0,z-.14),(min(r0+1.6,r1-.05),z),(r1,z),(r1,z-1.4),(r0,z-1.4))]; F_=[(5*i+k,5*i+(k+1)%5,5*i+5+(k+1)%5,5*i+5+k) for i in range(n) for k in range(5)]+[(4,3,2,1,0),(5*n,5*n+1,5*n+2,5*n+3,5*n+4)]; o=mesh('stg',V_,F_,None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); s.add(o,'duckb','wood','near')
    [s.box(p(a,q,(z-1.4)/2),(1.6,1.6,z-1.4),'red2','prop',.2,(0,0,a)) for a in(A_[1],A_[n//2],A_[-2]) for q in(r0+2,min(np.interp(a,A_,R1)-2,78))]
    run=[]     # a gold edge, open where the slides come and go
    for a in[*np.linspace(A_[0],A_[-1],n*6+1),None]:
        q=p(a,np.interp(a,A_,R1)-.3,z+.1) if a is not None else None
        if q is not None and (np.hypot(s.P[:,0]-q[0],s.P[:,1]-q[1])>s.Wd/2+.3).all(): run.append(q); continue
        if len(run)>1: s.tube(run,.3,'goldp',res=4)
        run=[]
W_=.19; s.meta['spins']=[dict(pre='cr_',c=[C[0],-C[1]],w=W_),dict(pre='wf_',c=[WF[0],-WF[1]],w=.42)]
s.meta['discs']=[[C[0],-C[1],RP,ZP,ZP,W_],[WF[0],-WF[1],WF[2]+.2,.35,.35,.42]]
MO=int(np.argmin(np.hypot(s.P[:,0]-pol(132.2,74.2)[0],s.P[:,1]-pol(132.2,74.2)[1])+(s.P[:,2]<5)*99)); m_,h_=s.P[MO,:2],s.P[MO+3,:2]-s.P[MO-3,:2]; h_=h_/np.linalg.norm(h_); n_=np.array([h_[1],-h_[0]]); LIP=[tuple(m_+h_*1.4+n_*e) for e in((1,-1) if (n_@(m_-np.array(C)))>0 else (-1,1)) for e in[e*(s.Wd[MO]/2+.9)]]; RE=(math.degrees(math.atan2(LIP[1][1]-C[1],LIP[1][0]-C[0]))+.6,RP+1.0)     # where the way out begins: whoever leaves the platform late still finds it. The slide begins right at the platform's edge
def edge(a):
    if a<=127: return 86.
    d=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]); o=np.array(C); P=[(C[0]+86*math.cos(math.radians(127)),C[1]+86*math.sin(math.radians(127))),*LIP,pol(*RE)[:2]]; best=RP+1.
    for u,v in zip(P,P[1:]):
        u,v=np.array(u),np.array(v); M_=np.array([d,u-v]).T; q,k=np.linalg.solve(M_,u-o)
        if -1e-6<=k<=1+1e-6: best=max(best,q)
    return best
stage(42,RE[0],86,edge=edge)
def railing(q_):
    for a,b in zip(q_,q_[1:]): s.box(((a[0]+b[0])/2,(a[1]+b[1])/2,ZP+1.),(math.dist(a,b)+.25,.7,2.1),'red2','wood',.12,(0,0,math.atan2(b[1]-a[1],b[0]-a[0])))
    s.tube([(*a,ZP+2.2) for a in q_],.5,'goldp',res=5); [ball(s,(*a,ZP+3.1),.6,'bulbw',n=9,k=6,lm='none') for a in q_[::2]]
railing([(C[0]+85.4*math.cos(a),C[1]+85.4*math.sin(a)) for a in np.radians(np.linspace(42.5,126.5,31))]+[tuple(np.array(LIP[0])-h_*.8+(np.array(LIP[0])-m_)*.06)])
railing([pol(a,RP+.95)[:2] for a in np.linspace(134.6,171,19)])     # whoever misses even that stays on the platform
stage(172,207,76)
for a in(48,60,72,84,96,108): x,y,_=pol(a,82.5); s.cyl((x,y,ZP-1.7),.5,.6,'goldp','Z',None,12,.05); ball(s,(x,y,ZP-2.5),.75,'bulbw',n=12,k=7,lm='none'); light('POINT',(x,y,ZP-3.6),1500,WARM,.8)      # lamps under the landing, the road passes there
# the drum in the middle, with its mirrors, and the roof
RD=20.5; ND=12
for i in range(ND):
    a0,a1=2*math.pi*i/ND,2*math.pi*(i+1)/ND; p=lambda a,q,z:(C[0]+q*math.cos(a),C[1]+q*math.sin(a),z); quad(s,[p(a0,RD,ZP),p(a1,RD,ZP),p(a1,RD,ZP+21.4),p(a0,RD,ZP+21.4)],'cr_pa','near',A['harle2']) if False else quad(s,[p(a0,RD,ZP),p(a1,RD,ZP),p(a1,RD,ZP+22),p(a0,RD,ZP+22)],'cr_pg','near',A['drumpanel']); quad(s,[p(a0,RD,ZP+22),p(a1,RD,ZP+22),p(a1,RD,ZP+44),p(a0,RD,ZP+44)],'cr_pg','near',A['drumpanel']); quad(s,[p(a0,RD,ZP+44),p(a1,RD,ZP+44),p(a1,RD+4,ZP+54),p(a0,RD+4,ZP+54)],'cr_pa','near',A['round%d'%(i%3)]); quad(s,[p(a0,RD+4,ZP+54),p(a1,RD+4,ZP+54),p(a1,RD+4,ZP+80),p(a0,RD+4,ZP+80)],'cr_crm')
    s.tube([p(a0,RD+.3,ZP),p(a0,RD+.3,ZP+44)],.7,'cr_gold',res=5); [ball(s,p(a0,RD+1.2,ZP+6+k*8),.75,'cr_bulb',n=9,k=6,lm='none') for k in range(5)]
for z in(ZP+.7,ZP+22,ZP+44): s.lathe((C[0],C[1],z),[(RD-.2,-.9),(RD+1.0,-.5),(RD+1.0,.5),(RD-.2,.9)],'cr_gold',None,48)
ZR,RR=82.,69.; n=24     # the roof: striped cloth, seen from below, and the painted boards round it
for i in range(n):
    a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; p=lambda a,q,z:(C[0]+q*math.cos(a),C[1]+q*math.sin(a),z); quad(s,[p(a1,RR-1,ZR+4),p(a0,RR-1,ZR+4),p(a0,6,ZR+26),p(a1,6,ZR+26)],'cr_pa','near',A['canopy']); quad(s,[p(a0,RR-1,ZR+4.4),p(a1,RR-1,ZR+4.4),p(a1,6,ZR+27),p(a0,6,ZR+27)],'cr_pa','near',A['canopy']); s.tube([p(a0,RR-1,ZR+3.6),p(a0,24,ZR+18)],.55,'cr_gold',res=4) if i%2==0 else None
for i in range(12):
    a0,a1=2*math.pi*i/12,2*math.pi*(i+1)/12
    for side in(1,-1): q=RR if side>0 else RR-1.0; P=[(C[0]+q*math.cos(a0),C[1]+q*math.sin(a0),ZR-5),(C[0]+q*math.cos(a1),C[1]+q*math.sin(a1),ZR-5),(C[0]+q*math.cos(a1),C[1]+q*math.sin(a1),ZR+7),(C[0]+q*math.cos(a0),C[1]+q*math.sin(a0),ZR+7)]; quad(s,P if side>0 else [P[1],P[0],P[3],P[2]],'cr_pa','near',A['round%d'%(i%3)])
    for z,w in((ZR-5,.8),(ZR+7,.9)): s.tube([(C[0]+RR*math.cos(a0),C[1]+RR*math.sin(a0),z),(C[0]+RR*math.cos(a1),C[1]+RR*math.sin(a1),z)],w,'cr_gold',res=4)
    s.tube([(C[0]+(RR+.4)*math.cos(a0),C[1]+(RR+.4)*math.sin(a0),ZR-6),(C[0]+(RR+.4)*math.cos(a0),C[1]+(RR+.4)*math.sin(a0),ZR+8.5)],.9,'cr_gold',res=4); ball(s,(C[0]+(RR+.4)*math.cos(a0),C[1]+(RR+.4)*math.sin(a0),ZR+10),1.6,'cr_red',n=12)
    for t in np.linspace(0,1,8)[:-1]: x=C[0]+(RR+.4)*(math.cos(a0)*(1-t)+math.cos(a1)*t); y=C[1]+(RR+.4)*(math.sin(a0)*(1-t)+math.sin(a1)*t); ball(s,(x,y,ZR-6.4),.95,'cr_bulb',n=9,k=6,lm='none')
s.lathe((C[0],C[1],ZR+26),[(7,0),(6.4,2.4),(3,3.4),(1.4,5),(1.6,7),(0,9)],'cr_gold',None,28)
for i in range(12): a=2*math.pi*(i+.5)/12; light('POINT',(C[0]+(RR-5)*math.cos(a),C[1]+(RR-5)*math.sin(a),ZR-9),15000,WARM,2)
for i in range(6): a=2*math.pi*i/6; light('POINT',(C[0]+(RD+7)*math.cos(a),C[1]+(RD+7)*math.sin(a),ZP+30),2600,WARM,1.4)
s.cyl((C[0],C[1],ZP+38),RD,76,None,'Z','prop',28,0,lm='phys')
# the horses: 6 outside, 6 further in, each on its brass pole. The pole turns with the floor, the horse is a mold and gallops in the page
HO=[(60*i,52.6) for i in range(6)]+[(60*i+30,33.6) for i in range(6)]; s.meta['horses']=[[a,q] for a,q in HO]
for a,q in HO: x,y,_=pol(a,q); s.tube([(x,y,ZP),(x,y,ZR+6)],.85,'cr_gold',res=6); s.lathe((x,y,ZP),[(2.2,0),(2.2,.5),(1.2,1.2),(.85,2.4)],'cr_gold',None,16)
M('hw','plain','#f4ecdc',.32,0,16); M('hg','plain','#d9a240',.32,.55,16); M('hr','plain','#b8202c',.36,0,16); M('hs','plain','#7a4a24',.5,0,16); M('hb','plain','#20242c',.4,0,16)
def horse():      # 38 long, the pole through the origin, its back 30 above it, hooves at 0
    L=lambda pts,rad,m='hw',n=12,sub=5:limb(s,pts,[q[::-1] if isinstance(q,tuple) else q for q in rad],m,n,sub,(0,1,0))
    L([(-13.5,0,21),(-10,0,21.6),(-3,0,20.4),(5,0,20.6),(11,0,22.6),(14,0,24)],[(3.2,3.6),(5.0,5.4),(4.5,5.0),(4.8,5.4),(4.6,5.6),(3,4.2)],n=20)
    L([(10.5,0,23),(14.5,0,28),(16.8,0,34),(17.6,0,38.4)],[(3.8,5.0),(3.0,4.4),(2.4,3.4),(2.2,2.8)],n=16); L([(16.4,0,39.0),(20,0,37.6),(24,0,34.6),(26.6,0,32.4)],[(2.3,2.6),(2.4,2.7),(1.6,1.9),(1.5,1.5)],n=16)
    for sg in(1,-1):
        L([(17.0,sg*1.3,40.4),(17.2,sg*1.9,42.4),(17.9,sg*1.8,44.0)],[.8,.75,.2],n=8,sub=3); ball(s,(21.4,sg*2.05,37.6),.52,'hb',n=10,k=7)
    for sg,P in((1,[(12,2.6,21),(18.5,3.0,18),(22.5,3.1,12.6),(18.2,3.1,7.2),(17.4,3.1,4.8)]),(-1,[(11,-2.6,20),(14.2,-3.0,14),(13.4,-3.1,9),(8.2,-3.1,4.4),(7.2,-3.1,2.4)]),(1,[(-11,3.0,20),(-16,3.3,15),(-20.4,3.3,10.6),(-24.6,3.3,8.2),(-26,3.3,6.4)]),(-1,[(-10.6,-3.0,19.6),(-12,-3.3,13),(-16.8,-3.3,8),(-18.8,-3.3,3.4),(-19.8,-3.3,1.8)])):
        L(P[:-1]+[P[-1]],[(2.9,3.4),(2.0,2.3),(1.35,1.5),(1.0,1.1),(.92,.96)],n=14); q=np.array(P[-1],float); t=q-np.array(P[-2],float); t/=np.linalg.norm(t); s.add(tube('hf',[tuple(q-t*.2),tuple(q+t*1.7)],1.5,s.mat('hb'),None,False,6),'hb',None,'near') if False else L([tuple(q-t*.1),tuple(q+t*1.7)],[1.5,1.8],'hb',18,3)
    # mane and tail in thick curls, saddle, bridle
    for k,(x,z) in enumerate(((17.0,41.0),(14.6,37.6),(12.8,34.0),(11.0,30.6),(9.0,27.6))): L([(x+.8,0,z),(x-2.0,1.0*(-1)**k,z-.6),(x-4.0,1.4*(-1)**k,z-3.6),(x-3.0,1.0*(-1)**k,z-6.0)],[1.2,1.7,1.3,.3],'hg',9,4)
    L([(19.4,0,40.6),(21.6,0,40.0),(22.6,0,38.4)],[1.1,1.0,.2],'hg',9,4)
    for k in(-1,0,1): L([(-13.8,k*.5,23),(-18,k*1.3,24.6),(-21.4,k*1.8,20),(-22.6,k*1.6,14),(-20.6,k*1.0,10.4)],[1.0,1.7,1.9,1.4,.3],'hg',9,4)
    X,Y=np.meshgrid(np.linspace(-6.4,6.4,14),np.linspace(-1,1,17),indexing='ij'); rr_=5.25; Zc=20.5; ang_=Y*1.95; q=1+.05*np.cos(X*.5); 
    for m,wx,k_ in(('hr',1.0,1.0),('hg',1.06,.985)): P=np.stack([X*wx,np.sin(ang_*(1.03 if m=='hg' else 1))*rr_*1.02*q*k_,Zc+np.cos(ang_*(1.03 if m=='hg' else 1))*(rr_+.45)*q*k_+.012*X**2*(np.cos(ang_)>0)],-1); v,f=grid(P); o=mesh('sd',v,f,None,True); s.add(o,m,None,'near')
    L([(-4.4,0,26.4),(-1,0,26.8),(3,0,26.9),(5.0,0,28.4)],[(3.4,.9),(3.1,1.0),(2.4,.9),(1.4,.6)],'hs',12); s.tube([(9.6,sg_*4.9*math.sin(t),23.2+5.6*math.cos(t)) for sg_ in(1,) for t in np.linspace(-math.pi,math.pi,20)],.42,'hr',res=4); s.tube([(24.2,1.75*math.sin(t),34.3+2.0*math.cos(t)) for t in np.linspace(-math.pi,math.pi,14)],.3,'hr',res=4); [s.tube([(24.2,sg*1.8,34.2),(19.4,sg*2.6,35),(8,sg*3.6,27.4),(3.6,sg*1.2,28.6)],.2,'hr',res=3) for sg in(1,-1)]; [ball(s,(9.6,4.95*math.sin(t),23.2+5.65*math.cos(t)),.62,'hg',n=8,k=5) for t in(-1.9,-1.1,1.1,1.9)]
    s.cyl((0,0,28.5),1.1,3,'hg','Z',None,12,0)
mold(s,'horse',horse)
# ---- the wheel of fortune, on its back: painted wedges, a rim with lamps, and a motor under a box beside it
wx,wy,wr=WF; NW=12; ZW=.35; M('wf_a','atlas_fair','#ffffff',.3,0,1,'#8a7468')
cols=('wf_red','wf_crm','wf_teal','wf_crm','wf_blue','wf_crm'); M('wf_red','paint','#c5202e',.32,0,24); M('wf_crm','paint','#f3e8cc',.36,0,24); M('wf_teal','paint','#17808a',.32,0,24); M('wf_blue','paint','#2a4f9c',.32,0,24); M('wf_gold','plain','#e8b440',.30,.35,16,'#d9a240')
s.meta['wheel']=dict(c=[wx,-wy],r=wr,n=NW,z=ZW,gold=[0,4,8],w=.42)
for i in range(NW):
    a0,a1=2*math.pi*i/NW,2*math.pi*(i+1)/NW; m='wf_gold' if i in(0,4,8) else cols[i%6]; q=6; V_=[(wx+4*math.cos(a0+(a1-a0)*t),wy+4*math.sin(a0+(a1-a0)*t),ZW) for t in np.linspace(0,1,q)]+[(wx+(wr-2.4)*math.cos(a0+(a1-a0)*t),wy+(wr-2.4)*math.sin(a0+(a1-a0)*t),ZW) for t in np.linspace(0,1,q)]; F_=[(k,q+k,q+k+1,k+1) for k in range(q-1)]; s.add(mesh('wd',V_,F_,None,False),m,None)
    s.box((wx+(wr/2+.8)*math.cos(a0),wy+(wr/2+.8)*math.sin(a0),ZW+.02),(wr-6,.34,.06),'wf_gold',None,0,(0,0,a0)); am=(a0+a1)/2; quad(s,[(wx+x*math.cos(am)-y*math.sin(am),wy+x*math.sin(am)+y*math.cos(am),ZW+.035) for x,y in((15.4,3),(15.4,-3),(21.4,-3),(21.4,3))][::1],'wf_a','near',A['num%d'%(i%5)]) if i not in(0,4,8) else None
s.lathe((wx,wy,0),[(wr+3.4,0),(wr+.2,ZW+.02),(wr-2.4,ZW+.02)],'wf_red',None,72); s.lathe((wx,wy,ZW),[(4.0,.02),(3.0,.22),(0,.3)],'wf_gold',None,32)
s.add(mesh('wc',[(wx+q*math.cos(a),wy+q*math.sin(a),z) for q,z in((wr+3.4,-.02),(wr+.2,ZW)) for a in np.linspace(0,2*np.pi,48,endpoint=False)],[(i,(i+1)%48,(i+1)%48+48,i+48) for i in range(48)],None,False),None,'wood','phys')
for i in range(NW*2): a=2*math.pi*i/(NW*2); s.lathe((wx+(wr-1.1)*math.cos(a),wy+(wr-1.1)*math.sin(a),ZW),[(.9,.03),(.6,.10),(0,.13)],'wf_bulb' if 'wf_bulb' in s.bm else 'wf_gold',None,10)
s.box((wx+34,wy,4.4),(6,10,8.8),'red2','prop',.6); s.box((wx+34,wy,9.2),(4,6,1),'steel',None,.2); s.artbox((144.6,wy+24,27),(1,30,30),{'+x':A['target']},'goldp',None,(0,0,math.pi),.1,gloss='pa') if False else None
# ---- the organ and its music: cards that run along a deck into its side
OX=-141.; s.box((OX,-22,6),(15,66,12),'red2','prop',.5); s.artbox((OX,-22,38),(13,64,48),{'+x':A['organ']},'crm','prop',(0,0,0),.4,gloss='pg'); s.box((OX,-22,63.4),(16,68,3),'goldp','prop',.6); s.box((OX,-22,12.6),(16,68,1.4),'goldp',None,.3)
s.artbox((OX+1,-22,71),(1.4,44,13),{'+x':A['round0']},'goldp',None,(0,0,0),.2,gloss='pa'); [ball(s,(OX+7.4,-22+q,65.6),1.0,'bulbw',n=10,lm='none') for q in np.linspace(-31,31,12)]; [s.glow((OX+8,-22+q,65.6),'#ffcf8a',1.0,.8) for q in np.linspace(-31,31,12)]
for b,k in((-46,0),(2,1)):     # two little bandsmen with bells
    P=seat(s,OX+9.4,b,12.6,0); s.lathe(P(0,0,0),[(0,0),(3,0),(3,1),(2.2,1.6),(2.6,5),(2.4,8.6),(1.2,9.6),(0,9.8)],('xblue','tealp')[k],'prop',32); ball(s,P(0,0,11.6),1.9,'crm',n=20); s.lathe(P(0,0,12.8),[(2.3,0),(1.8,.3),(1.6,2.8),(0,3)],'black',None,16); s.tube([P(1.4,-1.8,8),P(4.0,-1.4,7.4),P(4.6,0,8.6)],.6,'crm'); s.lathe(P(4.8,0,8.8),[(0,3.2),(.5,3),(1.0,1.2),(1.9,0),(1.7,0)],'brass',None,16)
light('AREA',(OX+22,-22,58),16000,WARM,40,(OX,-22,34)); light('AREA',(-118,-22,60),6000,WARM,30,(-127,-22,0))
ZB=5.2
for q,yy in((1,-22),): s.box((-127,-21.8,ZB-.6),(15.4,55.4,1.2),'duckb','belt',.2); [s.box((-127+e*8.1,-21.8,ZB+.2),(.9,55.4,2.2),'goldp','prop',.25) for e in(1,-1)]; [s.box((-127+e*6.6,yy_,ZB/2-.6),(1.4,1.4,ZB-1.2),'red2','prop',.2) for e in(1,-1) for yy_ in(3,-14,-30,-46)]
s.box((-127,-51.75,ZB+.2-.62),(15.4,4.6,1.2),'duckb','belt',0,(-.09,0,0)); s.meta['cards']=[-127,ZB,-6,49.4,13.4]      # x, height, from, to (game z), width
s.box((-139,40,3),(8,11,6),'page',None,.1,(0,0,.2)); [s.box((-139+r.uniform(-.4,.4),40+r.uniform(-.4,.4),6.2+k*.5),(8,11,.4),'page','paper',0,(0,0,.2+r.uniform(-.05,.05))) for k in range(5)]
# ---- the rest of the ground
booth(s,-50,-106+0,math.pi/2,1,1) if False else None
P=stall(s,134,-88,2.35,40,'s_apples','awc','awr','tealp',40,18); 
for i in range(8): apple(s,*P(7.4,-15+i*4.3,15),.85,('xred','xgreen')[i%4==3])
P=booth(s,128,84,-2.5,24,52)
post(s,-104,-60,64,e=26000); post(s,72,-104,64,e=26000); post(s,-140,96,64,e=22000); post(s,72,104,64,e=22000); post(s,144,40,64,e=16000); post(s,-60,-104,64,e=20000)
string(s,(-104,-60,64),(-60,-104,64),6,14); string(s,(72,-104,64),(144,-60,58),6,16,('#ffcf8a','#ff8a5a','#8fd0ff')); string(s,(72,104,64),(-20,106,60),8,18); string(s,(-20,106,60),(-140,96,64),9,22,('#ffcf8a','#8affb0','#ff8ab8')); string(s,(-60,-104,64),(72,-104,64),9,24); string(s,(-140,96,64),(-146,20,66),7,14)
bunting(s,(-60,-104,58),(72,-104,58),8,22,('xred','crm','tealp','duck')); bunting(s,(72,104,58),(-20,106,54),7,16,('pinkp','crm','xblue','duck'))
s.artbox((-10,-108,31),(1,52,13),{'+x':A['s_carousel']},'goldp',None,(0,0,math.pi/2),.2,gloss='pl'); light('AREA',(-10,-100,44),2200,WARM,20,(-10,-108,28))
for x,k in((-88,'po_horse'),(-34-60,'po_clown')) if False else ((-84,'po_horse'),(40,'po_wheel')): wallpic(s,k,(x,-109.2,15),15.4,22,'+y','pa',.6)
wallpic(s,'po_clown',(20,109.2,15),15.4,22,'-y','pa',.6); wallpic(s,'meter',(-96,109.2,14),8.6,24,'-y','pa',.6)
balloons(s,120,66,1.4,9,3,34); s.box((120,66,.8),(3,3,1.6),'iron','prop',.3); balloons(s,-140,-96,1.4,7,5,30); s.box((-140,-96,.8),(3,3,1.6),'iron','prop',.3)
barrier(s,(-34,107),(8,107)); barrier(s,(-112,72),(-112,96)); barrier(s,(134,-44),(134,-66)) if False else None
# bench and bin on the inside of the bend
s.box((-104,8,7.4),(9,24,1),'pine','prop',.2,(0,0,.1)); [s.box((-104+math.sin(.1)*q,8+q,3.5),(8,1.2,7),'iron','prop',.2,(0,0,.1)) for q in(-9,9)]; s.lathe((-100,-40,0),[(0,0),(5,0),(5.6,15),(6.2,15.4),(6.2,16),(5,16),(4.6,2),(0,2)],'tealp','prop',24)
s.supports(18,('plastic',),('blocks',),2.4)
litter(s,34,lambda x,y:math.hypot(x-C[0],y-C[1])<70 or math.hypot(x-wx,y-wy)<34)
gablecat(s,-118,103,0,-.9,scale=.8)
s.meta['key']=[-104,1.4,-8.0]      # under the bench
line(s,'block',.03,.06,3,10.6); line(s,'ball',.10,.13,3,10.6); line(s,'coin',.27,.31,4,-10.4); line(s,'marble',.33,.37,6,10.4); line(s,'coin',.93,.97,4,10.4)
s.meta['mach']=dict(k='gallopers',c=[C[0],-C[1]],r=RP,y=ZP,w=W_,horses=s.meta['horses'],top=ZR,wheel=s.meta['wheel'],cards=s.meta['cards'],v=17)
s.meta.update(title='Grand Gallopers',far=640)
if __name__=='__main__': main(s,(40,-60,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
