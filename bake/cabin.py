# 22. THE SKI CABIN. Up on the magic carpet, down between the flags while snowballs come rolling, over the cabin's roof, through deep snow where whoever goes first makes the way for the others, and in at one door and out at the other. 1 unit = 3.5 cm
from holikit import *
s=Room('cabin',(-172,172,-150,154,130)); rnd=random.Random(22); s.meta['sky']='field'; s.meta['dig']=s.meta['apart']=1; s.meta['zs']=[1.4,6,14,24,36,48,58,68,82]
x0,x1,y0,y1,H=s.B; CA=(-40.,60.,-20.,44.); RY=10.; zr=lambda y:42.5-(math.sqrt((y-RY)**2+36)-6)*.25       # the cabin; its ridge and the snow on its roof
EN,ES=46.,-25.
s.course([[(-92,-50,0,17,'tape'),(-92.5,-76,0,17,'tape'),(-96,-100,0,18,'tape'),(-106,-119,0,18.5,'tape'),(-121,-124,0,18.5,'tape'),(-135,-114,0,18,'tape'),(-140,-97,0,17,'tape'),(-140,-84,.05,16,'belt'),(-140,-66,3.8,16,'belt'),(-140,-40,13.6,16,'belt'),(-140,0,29.4,16,'belt'),(-140,40,45.2,16,'belt'),(-140,72,57.6,16,'belt'),(-140,90,63.0,16,'belt'),(-139,101,64.6,16.5,'tape',2),(-131,115,65.2,17.5,'tape',7),(-115,122,64.8,18,'tape',7),(-94,119,63.4,18,'tape',2),(-72,108,61.2,18,'tape',-3),(-48,102,58.6,18,'tape',-7),(-22,110,55.8,18,'tape',-2),(4,122,53.0,18,'tape',5),(30,122,50.4,18,'tape',8),(54,108,47.8,18,'tape',2),(78,98,45.6,18,'tape',-5),(104,98,43.4,18,'tape',4),(125,88,41.6,18,'tape',10),(130,70,40.2,18,'tape',12),(116,57,39.0,18,'tape',10),(92,56,38.2,18,'tape',3),(62,62,37.5,17.5,'tape',-1),(36,66,36.8,17,'tape',-5),(18,61,36.0,16.5,'tape',-6),(11,EN+3,zr(EN)+.1,16.5,'tape'),(10,30,zr(30),16.5,'ttape'),(10,RY,zr(RY),16.5,'ttape'),(10,-6,zr(-6),16.5,'ttape'),
 (10,ES,zr(ES),16.5,'air'),(10,-62,6.0,18,'tape'),(10.5,-78,2.6,19,'tape'),(17,-97,.5,19,'tape'),(34,-113,0,19,'tape'),(60,-121,0,19,'tape'),(88,-118,0,19,'tape'),(110,-103,0,19,'tape'),(121,-80,0,19,'tape'),(121,-52,0,19,'tape'),(114,-24,0,18.5,'tape'),(100,-2,0,18,'tape'),(80,7,0,17,'tape'),(62,8,0,16.5,'tape'),(10,7,0,16.5,'tape'),(-42,8,0,16.5,'tape'),(-62,6,0,17,'tape'),(-81,-4,0,17,'tape'),(-90,-24,0,17,'tape')]])
A=s.ART; T0=s.at(0)
M('snow','plaster','#e9f0fa',.62,0,34,'#dce6f2',surf='snow'); M('snowf','plaster','#cfdcec',.8,0,60,'#c4d2e4'); M('snowc','plaster','#f0f4fb',.7,0,12,'#e4ecf6'); M('logm','wood','#8a5a34',.7,0,30,'#6b4426'); M('logd','wood','#6a4328',.8,0,30,'#50321d'); M('boards','planks','#f2c898',.5,0,40,'#8f623a'); M('rockm','stone','#8a8886',.9,0,30,'#666462'); M('fir','plaster','#1d4034',1,0,12); M('firs','plaster','#dfe9f4',.9,0,14); M('barkm','wood','#4a3524',.95,0,18); M('beltm','rubber','#26282d',.7,0,9,'#24262a'); M('railm','paint','#2f6fc9',.42,.2,24); M('skir','plain','#d8322a',.2,0,14); M('skib','plain','#2a7fd0',.2,0,14); M('icem','plain','#c9e2f2',.08,0,16); M('mount','plaster','#8ea6c8',1,0,220,'#7e96ba'); M('wool','knit','#c0392b',1,0,6); M('woolb','knit','#2f6fc9',1,0,6); M('woolw','knit','#efe6d2',1,0,6)
lamp(s,'warmw','#ffbe6a',4.2,3.4); lamp(s,'floodl','#eaf2ff',15,14); lamp(s,'fire','#ff8a30',9,8); lamp(s,'fairy1','#ffcf70',7,7); lamp(s,'fairy2','#ff6a4a',7,7); lamp(s,'fairy3','#7ad0ff',7,7); lamp(s,'village','#ffce80',5,5); lamp(s,'coalb','#ff6a20',3,3)
B_=lambda c,d,m,col='prop',bev=.2,rz=0,lm='near':s.box(c,d,m,col,bev,(0,0,rz),lm)
lay0=s.lay; s.lay=lambda p,u,top,lm:lay0(p,u,top,lm)+np.array([0,0,.14])
s.build(); s.startline()
# ---- the hill
use=lambda i:s.St[i] in('tape','belt') and not(s.P[i][2]>20 and s.P[i][1]<EN+1 and abs(s.P[i][0]-10)<30)
POW=(28.,140.,-140.,-18.)       # where the deep snow lies: all of it level
hold=[lambda X,Y:(np.full(X.shape,34.6),(X>CA[0]-3)&(X<CA[1]+3)&(Y>CA[3]-1)&(Y<CA[3]+5)),lambda X,Y:(np.zeros(X.shape),(X>POW[0]+4)&(X<POW[1])&(Y>POW[2])&(Y<POW[3]))]
L=Land(s,x0,x1,y0,y1,2.0,use,[(x0,y1,92,20),(0,y1,74,16),(x1,y1,66,18),(x1,30,20,8),(x0,y0,6,12),(x1,y0,3,10),(-20,y0,2,12),(x0,-60,4,8),(-60,60,44,7),(-70,28,18,7),(-105,20,14,7),(-105,70,46,7),(10,-34,11.5,7),(22,-33,10,6),(-2,-33,10,6),(-30,-34,4,7),(44,-34,4,7),(92,34,22,6),(130,20,16,7),(-40,-90,1,8),(-60,-124,2,10)],rough=.9,seed=4,sink=0,wide=4.0,hold=hold)
inside=lambda x,y:CA[0]-.5<x<CA[1]+.5 and CA[2]-.5<y<CA[3]+.5
# the snow lies lower than the magic carpet and the cabin's floor where they cover it, or it looks through them in patches
L.Z-=np.where((L.Y>-78)&(L.Y<94),.6,.16)*((np.abs(L.X+140)<9)&(L.Y>-83)&(L.Y<100.5)); L.Z-=.3*((L.X>CA[0]-3)&(L.X<CA[1]+3)&(L.Y>CA[2])&(L.Y<CA[3]-2)&(np.abs(L.Z)<.6))
L.lay(s,'snow','deep',inside)
def outer():      # the hills all round: up behind, down to the village in front
    n=52; B=[(x,y0) for x in np.linspace(x0,x1,n)[:-1]]+[(x1,y) for y in np.linspace(y0,y1,n)[:-1]]+[(x,y1) for x in np.linspace(x1,x0,n)[:-1]]+[(x0,y) for y in np.linspace(y1,y0,n)[:-1]]; m=12; q=np.random.RandomState(9).rand(400); G=[]
    for k,(x,y) in enumerate(B):
        zb=L.at(x,y); a=math.atan2(y,x); d=np.array([math.cos(a),math.sin(a)]); r0=math.hypot(x,y); up=sstep(-.35,.9,math.sin(a)); row=[]
        for j in range(m): t=j/(m-1); r=r0+(620-r0)*t**1.5; n_=(q[int(k/7)%399]*(1-k%7/7)+q[int(k/7+1)%399]*(k%7/7)-.5); z=zb+(150*up-80*(1-up))*sstep(0,.8,t)+n_*70*t*(1-.3*t); row.append((x+(d[0]*(r-r0)),y+d[1]*(r-r0),z-.05*(j==0)))
        G.append(row)
    G.append(G[0]); v,f=grid(np.array(G)); o=mesh('out',v,f,None,True); 
    if sum(p.normal.z for p in o.data.polygons)<0: o.data.flip_normals()
    s.add(o,'snowf',None,'far')
def sstep(a,b,x): t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)
outer()
def ridge(r,h0_,hh,seed,m,n=170):
    q=np.random.RandomState(seed); a=np.linspace(0,2*math.pi,n+1); f=lambda k:np.interp(a*k/2/math.pi,range(k+1),(lambda v:np.r_[v,v[0]])(q.rand(k))); hs=hh*(.22+.62*f(17)+.26*f(43)+.10*f(85))*(.72+.28*np.sin(a)); hs[-1]=hs[0]; P=np.array([[(r*math.cos(t)*k,r*math.sin(t)*k,z) for k,z in((.78,h0_),(.88,h0_+hs[i]*(.30+.10*math.sin(i*1.7))),(.95,h0_+hs[i]*(.68+.08*math.sin(i*2.3))),(1.,h0_+hs[i]),(1.06,h0_))] for i,t in enumerate(a)]); v,g=grid(P); o=mesh('rg',v,g,None,False)
    if np.dot(np.array(o.data.polygons[0].normal),np.array(o.data.polygons[0].center))>0: o.data.flip_normals()
    s.add(o,m,None,'far')
ridge(1000,-90,300,5,'mount'); ridge(1350,-90,560,8,'mount')
for k in range(26): a=-math.pi/2+(rnd.random()-.5)*1.1; r=rnd.uniform(420,560); s.box((r*math.cos(a),r*math.sin(a),-62+rnd.uniform(0,5)),(5,5,5),'village',None,0,lm='none')
# ---- the magic carpet
bl=s.segs(('belt',))[0]; s.sweep(bl,lambda w:[(-w/2,.03),(w/2,.03),(w/2,-1.2),(-w/2,-1.2)],'beltm','belt')
for sd in(1,-1): s.sweep(bl,lambda w:[(sd*(w/2)-.02*sd,-1.4),(sd*(w/2)-.02*sd,1.15),(sd*(w/2+1.0),1.15),(sd*(w/2+1.0),-2.6)][::sd],'railm','prop')
for i,sg in((bl[0],-1),(bl[-1],1)):
    for sd in(1,-1): p=s.P[i]+s.R[i]*sd*(s.Wd[i]/2+6.4); z=L.at(p[0],p[1]); B_((p[0],p[1]+(-2 if sg<0 else 2),z+3.4),(4.4,9,7.4),'railm','prop',.6); q=lambda u,v,h:tuple(s.P[i]+s.R[i]*sd*(s.Wd[i]/2+v)+s.T[i]*sg*u+np.array([0,0,h])); limb(s,[q(-2,.5,.9),q(1.5,.9,.8),q(5,2.8,.6),q(8,5.6,.3)],[.75]*4,'railm',10,3,col='prop')
signbox(s,(-140,-90,24),22,6.3,-math.pi/2,'up'); [B_((-140+q*12.6,-90,12),(1.6,1.6,30),'steelb','prop',.3) for q in(1,-1)]; B_((-140,-90,28.4),(27,1.6,1.6),'steelb',None,.3)
# ---- the flags of the slalom, a net behind the outside of the bends, lamps
def flag(x,y,k,yaw):
    i=s.near(x,y); 
    for sd in(1,-1):
        q=s.P[i]+s.R[i]*sd*(s.Wd[i]/2+3.6); z=L.at(q[0],q[1]); f=s.T[i]; [s.cyl((q[0]+f[0]*e,q[1]+f[1]*e,z+7),.32,15,'skir' if k==0 else 'skib','Z','prop',8) for e in(-3.6,3.6)]; a=math.atan2(f[1],f[0]); face(s,(q[0],q[1],z+10.6),7.2,4.15,a-math.pi/2*1,f'gate{k}'); face(s,(q[0],q[1],z+10.6),7.2,4.15,a+math.pi/2*1,f'gate{k}')
for n,(x,y) in enumerate(((-72,108),(-48,102),(-10,115),(17,124),(42,116),(66,102),(92,98))): flag(x,y,n%2,0)
def post(x,y,to,h=40,e=9000):
    z=L.at(x,y); s.cyl((x,y,z+h/2-2),.7,h+4,'steelb','Z','prop',12); d=np.array(to,float)-np.array([x,y]); d/=np.linalg.norm(d); B_((x+d[0]*2,y+d[1]*2,z+h),(5,3,2),'dark',None,.4,math.atan2(d[1],d[0])); s.box((x+d[0]*2,y+d[1]*2,z+h-1.1),(4,2.2,.3),'floodl',None,0,(0,0,math.atan2(d[1],d[0])),'none'); spot_(s,(x+d[0]*3,y+d[1]*3,z+h-2),e,(.86,.92,1.),(to[0],to[1],L.at(*to)),1.5,.8,1.2); s.glow((x+d[0]*2,y+d[1]*2,z+h-1),'#dfeaff',1.6,.8)
post(-60,126,(-60,104),e=21000); post(18,100,(18,122),e=21000); post(78,120,(84,98),e=19000); post(146,78,(124,76),e=17000); post(-158,20,(-140,20),34,15000); post(144,-96,(112,-96),44,24000); post(-116,-84,(-108,-108),36,17000)
signbox(s,(-104,140,L.at(-104,140)+17),30,22.5,-math.pi/2,'piste',frame='logm'); [s.cyl((-104+q*12,140.4,L.at(-104,140)+8),.8,22,'logm','Z','prop',10) for q in(1,-1)]
for x,y in((-36,86),(72,76)): z=L.at(x,y); s.cyl((x,y,z+6),.5,16,'steelb','Z','prop',8); face(s,(x,y+.8,z+15),9,9,math.pi/2,'snowball'); face(s,(x,y-.8,z+15),9,9,-math.pi/2,'snowball'); B_((x,y,z+15),(8.8,1,8.8),'steelb',None,.2)
# fences the snowballs run into
BP=[(-14.,150.,72.),(88.,150.,78.)]
for x,_,ye in BP:
    for k in range(7): X=x-13.5+k*4.5; z=L.at(X,ye-4); B_((X,ye-4,z+3.2),(.9,.9,9),'logm','prop',.2); 
    for q in(2.4,5.4): s.tube([(X,ye-3.4,L.at(X,ye-4)+q) for X in np.linspace(x-15,x+15,9)],.55,'logd',False,'prop',7)
# ---- the cabin: logs, a roof under a load of snow
def logs(ax,at,a0,a1,holes,sg,top,z0=-3):
    z=z0
    while z<top-1:
        u=a0
        for p,q,za,zb in sorted(holes)+[(a1,a1,0,0)]:
            hit=za-1.4<z+1.7<zb+1.2 if q>p else True
            if not hit: continue
            if p-u>1: c=(at+sg*.5,(u+p)/2,z+1.7); s.cyl(c if ax==0 else (c[1],c[0],c[2]),1.72,p-u,'logm','Y' if ax==0 else 'X','prop',10)
            u=q
        z+=3.4
DW=(-4.,19.,0,28)
wall(s,0,CA[0],CA[2],CA[3],[DW],None,'boards',34,z0=-2,lm='near'); wall(s,0,CA[1],CA[2],CA[3],[DW],'boards',None,34,z0=-2,lm='near'); FW=[(-30,-8,14,28),(28,50,14,28)]; wall(s,1,CA[2],CA[0],CA[1],FW,None,'boards',34,z0=-2,lm='near'); wall(s,1,CA[3],CA[0],CA[1],[],'boards',None,34,z0=-2,lm='near')
logs(0,CA[0]-1.6,CA[2]-3,CA[3]-1,[DW],-1,34); logs(0,CA[1]+1.6,CA[2]-3,CA[3]-1,[DW],1,34); logs(1,CA[2]-1.6,CA[0]-4,CA[1]+4,FW,-1,33)
for x,sg in((CA[0],-1),(CA[1],1)):     # the gables, the frames of the doors
    m=16; ys=np.linspace(CA[2]-2,CA[3]+2,m); V_=[(x+sg*q,y,z) for q in(-.8,1.4) for y in ys for z in(33.4,min(41.4,zr(y)-2.6))]; F=[]
    for q in(0,1):
        for k in range(m-1): a=q*2*m+2*k; F.append((a,a+2,a+3,a+1))
    s.add(out_(mesh('gb',V_,F,None,False)),'logd','prop','near'); 
    for y in DW[:2]: B_((x+sg*.6,y,14),(6.4,1.8,29),'logd','prop',.4)
    B_((x+sg*.6,7.5,29),(6.8,27,2.2),'logd','prop',.4); s.box((x+sg*5.4,8,33.0),(2.4,3,1.0),'warmw',None,.3,lm='none'); light('POINT',(x+sg*6,8,31),2600,(1,.66,.34),1)
for p,q,za,zb in FW:
    for u in(p,q,(p+q)/2): B_((u,CA[2]-1,(za+zb)/2),(1.4,4.4,zb-za+2),'white',None,.3)
    for z in(za,zb,(za+zb)/2): B_(((p+q)/2,CA[2]-1,z),(q-p+2,4.2,1.2),'white',None,.3)
    for u,sg in((p-5.4,1),(q+5.4,-1)): B_((u,CA[2]-3.7,21),(8.6,.8,16),'red','prop',.2); B_((u,CA[2]-4.2,21),(6.4,.3,1.6),'cream',None,.1)
    B_(((p+q)/2,CA[2]-4.8,12.6),(q-p+2,4,3),'logd','prop',.4); [ball(s,(p+2+k*2.6,CA[2]-4.8,14.6),1.9,'snowc',(1.2,1.2,.7),n=10) for k in range(8)]
xs=np.linspace(CA[0]-6,CA[1]+6,34); ys=np.linspace(ES,EN,40); X,Y=np.meshgrid(xs,ys,indexing='ij'); ed=lambda X:np.minimum(1,np.minimum(X-xs[0],xs[-1]-X)/3.2); off=np.clip((np.abs(X-10)-10)/12,0,1); Z=np.vectorize(zr)(Y)+off*(1.0*np.sin(X*.21)*np.cos(Y*.17)+.8)-(1-np.sqrt(np.clip(ed(X),0,1)))*2.2; Z[[0,-1]]=np.vectorize(zr)(Y[[0,-1]])-2.6; s.sheet(X,Y,Z,'snow',None,'near'); o=mesh('rf',*grid(np.stack([X,Y,Z],-1)),None,True); s.add(o,None,'snow','phys')
def eave(y,sg):     # the round edge of the snow, icicles under it
    xs_=np.linspace(CA[0]-6,CA[1]+6,34); i=0 if y<0 else -1; ze=Z[:,i]; a=np.linspace(0,math.pi,6); X_=np.array([[x]*6 for x in xs_]); Y_=np.array([[y+sg*1.2*math.sin(t) for t in a]]*34); Z_=np.array([[z-1.3+1.3*math.cos(t) for t in a] for z in ze]); X_,Y_,Z_=(X_,Y_,Z_) if sg<0 else (X_[::-1],Y_[::-1],Z_[::-1]); s.sheet(X_[::-1],Y_[::-1],Z_[::-1],'snow',None,'near')
eave(ES,-1); eave(EN,1)
for x in np.arange(CA[0]-4,CA[1]+5,2.9):
    if abs(x-10)<12: continue
    l=rnd.uniform(1.6,5.5); s.lathe((x+rnd.uniform(-.8,.8),ES-.2,zr(ES)-2.2-l),[(0,0),(.16,l*.35),(.42,l)],'icem',None,8)
for sg,ye in((1,EN),(-1,ES)):     # the boards under the snow
    m=8; ys_=np.linspace(RY,ye+sg*.4,m); V_=[(x,y,zr(y)-t) for t in(2.1,3.0) for x in(CA[0]-5.4,CA[1]+5.4) for y in ys_]; F=[tuple([k,k+1,m+k+1,m+k]) for k in range(m-1)]+[tuple([2*m+k,2*m+k+1,3*m+k+1,3*m+k]) for k in range(m-1)]+[(m-1,2*m-1,4*m-1,3*m-1)]+[(k,k+1,2*m+k+1,2*m+k) for k in range(m-1)]+[(m+k,m+k+1,3*m+k+1,3*m+k) for k in range(m-1)]; s.add(out_(mesh('rb',V_,F,None,False)),'logd',None,'near')
signbox(s,(10,CA[2]-6.5,30.6),23,7,-math.pi/2,'hut',back=False,frame='logd'); 
# ---- inside: the fire, the cat, boots drying, a table laid for soup, bunks
floor_(s,CA[0]-3,CA[1]+3,CA[2],CA[3],0,'boards','wood',10)
HX=-22.; B_((HX,CA[3]-6.2,3),(30,12,6),'rockm','prop',.6)
for q in(1,-1): B_((HX+q*12.4,CA[3]-6.4,13),(5.4,12,15),'rockm','prop',.7)
B_((HX,CA[3]-6.4,22.6),(31,13,5),'rockm','prop',.7); B_((HX,CA[3]-5.4,29.5),(20,10,9),'rockm','prop',.7); B_((HX,CA[3]-13.2,25.4),(34,3.4,1.8),'logd','prop',.3); B_((HX,CA[3]-1.6,12),(20,1,14),'soot',None,0); B_((HX,RY+17,50),(13,11,30),'rockm','prop',.8); B_((HX,RY+17,65.4),(15,13,1.8),'rockm','prop',.4); ball(s,(HX,RY+17,66.4),6.4,'snowc',(1.1,.95,.35),'prop')
for k,(a,b,z,l) in enumerate(((-.2,0,7.2,14),(.25,1,7.4,13),(.0,.4,9.4,12))): c,q=math.cos(a),math.sin(a); limb(s,[(HX-c*l/2,CA[3]-7+b*2-q*l/2,z),(HX+c*l/2,CA[3]-7+b*2+q*l/2,z)],[1.25,1.2],'soot',9,2)
[s.lathe((HX+dx,CA[3]-7.4+dy,z),[(0,-h*.3),(w,0),(w*.8,h*.35),(w*.3,h*.8),(0,h)],'fire',None,9,'none') for dx,dy,z,w,h in((-3.4,0,9.6,1.7,5),(0,.6,10,2.2,7.6),(3.2,-.2,9.6,1.6,4.6),(1.4,-1.2,9,1.1,3.6))]; light('POINT',(HX,CA[3]-13,13),9000,(1,.50,.18),2.5); light('POINT',(HX,CA[3]-8,11),3000,(1,.46,.16),1.5); s.glow((HX,CA[3]-8,11),'#ff9a40',7,.5,'fire'); s.meta['fire']=[HX,11,-(CA[3]-8)]
[s.tube([(HX-14+k*9,CA[3]-13.6,24.6),(HX-14+k*9,CA[3]-15.2,24.0)],.22,'iron',False,None,5) for k in range(4)]
for k,m in enumerate(('wool','woolw','woolb','wool')): X_=HX-14+k*9; limb(s,[(X_,CA[3]-15.2,23.6),(X_,CA[3]-15.3,20),(X_+.4,CA[3]-15.6,17.0),(X_+2.4,CA[3]-15.8,15.8)],[(1.3,.7),(1.4,.8),(1.5,.9),(1.0,.8)],m,10,4)
X,Y=np.meshgrid(np.linspace(HX-15,HX+15,14),np.linspace(19.5,28.5,6),indexing='ij'); s.sheet(X,Y,np.full(X.shape,.05),'rug',None,'share'); gablecat(s,HX+9,24.2,.1,2.2,scale=.82)
TX=30.; B_((TX,31,16),(38,15,1.8),'pine','prop',.4); [B_((TX+a*15,31+b*5,7.6),(2.2,2.2,15.2),'pine','prop',.3) for a in(1,-1) for b in(1,-1)]; [B_((TX,31+b*13,9),(36,6,1.6),'pine','prop',.4) for b in(-.86,)]; [B_((TX+a*14,31-11.2,4.2),(2,5,8.4),'pine','prop',.3) for a in(1,-1)]
for a in(-12,0,12): s.lathe((TX+a,28,16.9),[(0,.1),(1.6,.1),(3.0,1.8),(3.1,2.0),(2.8,2.0),(1.5,.6),(0,.5)],'ceramic',None,24); s.lathe((TX+a,28,18.0),[(0,.35),(2.6,.36)],'tang',None,20)
s.lathe((TX-3,34,16.9),[(0,0),(4,0),(4.6,1),(4.6,5),(4.2,5),(4,1),(0,1)],'iron','prop',26); s.lathe((TX+9,34,16.9),[(0,0),(1.2,0),(1.2,.3),(.3,.6),(.3,3.6),(.8,4),(.8,4.4),(0,4.4)],'brassd',None,14); s.lathe((TX+9,34,21.2),[(0,0),(.32,.1),(.22,1.0),(0,1.7)],'fire',None,8,'none'); light('POINT',(TX+9,33,24),500,(1,.6,.3),.4); s.glow((TX+9,34,22),'#ffb060',.6,.7)
B_((52,31,8.6),(12,20,1.6),'pine','prop',.3); [B_((52+a*5,31+b*9,16),(1.6,1.6,32),'pine','prop',.3) for a in(1,-1) for b in(1,-1)]; B_((52,31,10.6),(11,18,2.8),'linen','cloth',1.); B_((52,31,24),(12,20,1.6),'pine','prop',.3); B_((52,31,26),(11,18,2.8),'linen','cloth',1.)
for z,m,h in((12,'wool','dark'),(27.4,'woolb','cat')): X,Y=np.meshgrid(np.linspace(46.2,57.8,12),np.linspace(21.6,35,14),indexing='ij'); Zb=z+.3+2.0*np.exp(-((X-52)/3.2)**2)*np.clip(1-((Y-28)/8.5)**4,0,1); s.sheet(X,Y,Zb,m,None); pillow(s,52,37.4,z,9,5,2.2,0); head(s,52,37,z+3.0,1.9,math.pi/2,h)
for k,(x,y,m) in enumerate(((44,-14,'skir'),(49,-14,'skib'),(-32,-14,'red'),(-27,-14.6,'xblue'))):      # boots in a row by the wall
    limb(s,[(x,y-2,1.5),(x,y,1.4),(x,y+2.6,1.2),(x,y+3.6,1.1)],[(1.3,1.3),(1.35,1.3),(1.2,1.0),(.8,.7)],m,10,3,col='prop'); rev(s,(x,y-1.2,2),'z',[(0,1.35),(6,1.55),(6.2,1.2),(3,1.0)],m,12,'prop')
B_((-8,-17.6,13),(34,2,1.6),'logd','prop',.3); [s.cyl((-21+k*6.5,-16,13.6),.35,3,'brassd','Y',None,8) for k in range(5)]; limb(s,[(-14.5,-15.6,13.4),(-14.4,-15.2,10),(-14.6,-15.0,6.4),(-14.2,-15.2,3.6)],[(1.0,.6),(2.4,1.0),(2.8,1.2),(3.0,1.2)],'wool',12,4); limb(s,[(-1.6,-15.8,13.4),(-1.8,-15.4,10),(-1.6,-15.4,7)],[(.8,.5),(1.2,.6),(1.2,.6)],'woolw',10,4)
face(s,(CA[0]+1.1,32,22),14,10.5,0,'piste'); face(s,(CA[1]-1.0,-11,22),10.4,14.4,math.pi,'po1')
for x in(-24,10,44): B_((x,12,31.4),(3,62,2.4),'logd',None,.4)
for x in(-6,34): s.tube([(x,9,37),(x,9,30.4)],.2,'dark',False,None,5); s.lathe((x,9,27.6),[(3.4,0),(1.0,2.6),(.6,3),(0,3)],'red',None,22); s.lathe((x,9,27.0),[(0,0),(1.2,.4),(1.2,1.6),(0,2)],'warmw',None,14,'none'); light('POINT',(x,9,25),3800,(1,.68,.36),1.2); s.glow((x,9,27),'#ffbe6a',1.2,.8)
light('AREA',(-19,-24,21),2600,(1,.62,.32),9,(-22,-60,2)); light('AREA',(39,-24,21),2600,(1,.62,.32),9,(42,-60,2))
# ---- out in the snow: skis, a sled, a family of snow, firs, a string of lights
def ski(x,y,m,lean,yaw=0):
    z=L.at(x,y); n=9; 
    for q in(1,-1):
        X_=np.array([[x+q*1.3+lean*h+a for a in(-.75,.75)] for h in np.linspace(-2,24,n)]); Y_=np.array([[y+(.0 if h<21 else (h-21)**2*.12)]*2 for h in np.linspace(-2,24,n)]); Z_=np.array([[z+h]*2 for h in np.linspace(-2,24,n)]); s.sheet(X_,Y_,Z_,m,None,'near',.5)
    s.box((x,y,z+9),(4.4,1.4,20),None,'prop',0,lm='phys')
ski(-46.5,-29,'skir',.05); ski(-53,-28,'skib',-.06); ski(68.5,-28,'skir',-.04)
def snowman(x,y,k,hat,sc,rz):
    z=L.at(x,y)-.8*k; C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+(a*C-b*S_)*k,y+(a*S_+b*C)*k,z+c*k); ball(s,P(0,0,4.2),4.8*k,'snowc',(1,1,.95),'prop',24); ball(s,P(0,0,10.6),3.5*k,'snowc',(1,1,.95),'prop',22); ball(s,P(0,0,15.6),2.5*k,'snowc',(1,1,1),'prop',20); limb(s,[P(2.2,0,15.6),P(5.6,.2,15.3)],[.5*k,.12*k],'tang',8,2); [ball(s,P(2.15,q*.9,16.5),.32*k,'dark',n=8) for q in(1,-1)]; [ball(s,P(3.45,0,h),.36*k,'dark',n=8) for h in(9.6,11.4)]
    rev(s,P(0,0,17.0),'z',[(0,2.5*k),(1.0*k,2.6*k),(1.0*k,2.3*k),(2.6*k,1.6*k),(3.4*k,.3*k)],hat,16); ball(s,P(0,0,20.8),.8*k,'woolw',n=10); rev(s,P(0,0,13.0),'z',[(-.6*k,2.6*k),(0,3.0*k),(.7*k,2.6*k)],sc,18); [limb(s,[P(0,q*3.2,11),P(.6,q*6.4,12.6),P(.8,q*7.6,14.6)],[.3*k,.24*k,.14*k],'barkm',6,3) for q in(1,-1)]
snowman(-60,-62,1.,'wool','woolb',2.4); snowman(-49,-68,.8,'woolb','wool',2.1); snowman(-56,-78,.5,'tang','woolw',2.0)
def sled(x,y,rz):
    z=L.at(x,y); C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,z+c); [s.tube([P(-9,b,.6),P(8,b,.6),P(11,b,1.6),P(12,b,3.8),P(10.4,b,4.8)],.5,'red',False,'prop',7) for b in(-3.4,3.4)]; [s.box(P(0,b,4.4),(19,1.9,.7),'pine','prop',.2,(0,0,rz)) for b in(-3.2,-1.07,1.07,3.2)]; [s.box(P(a,b,2.4),(.8,.8,3.6),'pine',None,.1,(0,0,rz)) for a in(-6,6) for b in(-3.4,3.4)]
sled(-34,-52,.5); sled(150,-20,1.4)
def fir(x,y,k):
    z=L.at(min(max(x,x0+1),x1-1),min(max(y,y0+1),y1-1)); s.cyl((x,y,z+5*k),1.6*k,14*k,'barkm','Z','prop',9,lm='near'); 
    for q in range(4):
        r_=(11.5-2.5*q)*k; b=z+(7+q*8.6)*k; n=14; V_=[]; F=[]
        for ring,(rr_,h) in enumerate(((1.3*k,1.6),(r_,0),(r_*.55,5.2),(r_*.02,11.8))): V_+=[(x+math.cos(t*2*math.pi/n+q)*rr_*(1+.13*(t%2)*(ring==1)),y+math.sin(t*2*math.pi/n+q)*rr_*(1+.13*(t%2)*(ring==1)),b+h*k-(1.5*k*(t%2) if ring==1 else 0)) for t in range(n)]
        F=[(a*n+j,a*n+(j+1)%n,(a+1)*n+(j+1)%n,(a+1)*n+j) for a in range(3) for j in range(n)]; o=mesh('fr',V_,F,None,True); s.add(o,'fir',None,'far'); W_=[(x+math.cos(t*2*math.pi/n+q)*rr_,y+math.sin(t*2*math.pi/n+q)*rr_,b+h*k) for rr_,h in((r_*.86,2.0),(r_*.56,5.6),(r_*.0,12.3)) for t in range(n)]; F=[(a*n+j,a*n+(j+1)%n,(a+1)*n+(j+1)%n,(a+1)*n+j) for a in range(2) for j in range(n)]; s.add(mesh('fs',W_,F,None,True),'firs',None,'far')
    s.cyl((x,y,z+9*k),5*k,7*k,None,'Z','prop',10,0,lm='phys')
for x,y,k in((-160,-40,1.2),(-164,-6,1.0),(-160,70,1.1),(-116,58,1.1),(-108,38,.9),(-112,84,.95),(-86,84,.9),(-70,68,1.0),(-54,142,1.2),(-26,146,1.0),(28,146,1.1),(56,140,1.3),(108,130,1.2),(136,122,1.0),(158,104,1.2),(160,52,1.1),(154,20,1.2),(142,2,.9),(96,28,.8),(116,36,1.0),(158,-60,1.1),(156,-122,1.2),(134,-142,.9),(20,-140,1.0),(-10,-128,1.1),(-32,-112,.9),(-52,-138,1.2),(-84,-140,1.0),(-150,-134,1.2),(-162,-100,1.0),(-66,-100,.8),(66,-62,.9),(84,-66,1.05),(76,-46,.8),(-118,-40,1.0),(-112,-12,.85),(-74,140,.9)): fir(x,y,k)
fl=[(CA[0]-5+ (CA[1]-CA[0]+10)*t) for t in np.linspace(0,1,31)]
for k,x in enumerate(fl):
    if abs(x-10)>11.5: s.lathe((x,ES-1.0,zr(ES)-4.6),[(0,0),(.55,.4),(.55,1.1),(0,1.6)],f'fairy{k%3+1}',None,8,'none'); k%3==0 and light('POINT',(x,ES-2.4,zr(ES)-5),160,((1,.8,.45),(1,.4,.3),(.45,.8,1.))[k%9//3],.5)
signbox(s,(-62,-34,L.at(-62,-34)+15),22,7.9,math.pi,'school',frame='skib'); [s.cyl((-61,-34+q*9,L.at(-62,-34)+7),.6,18,'steelb','Z','prop',8) for q in(1,-1)]
moon(s,None,(-.46,.52,-.62),2.6,(.55,.68,1.)); light('SUN',(0,0,300),.35,(.5,.62,1.),3)
s.hall+=[light('AREA',(x,8,33),14000,(1,.86,.62),12,(x,8,0)) for x in(-18,30)]+[spot_(s,(10,CA[2]-6,33),30000,(1,.86,.6),(10,-80,0),2.0,.6,1.5)]; s.meta['door']=[10,20,28]
line(s,'cork',.90,.925,5,-10.6); line(s,'marble',.80,.83,4,-12)
sk=emis('night','#2a4272',.5); sk['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#2a4272',rough=1,metal=0,scale=60,avg='#2a4272',emit=.5); s.bm['nightsky']=sk; dome=mesh('dome',*grid(np.array([[(1700*math.cos(a)*math.cos(b),1700*math.sin(a)*math.cos(b),1700*math.sin(b)-80) for b in np.linspace(-.08,math.pi/2,9)] for a in np.linspace(0,2*math.pi,29)])),None,True); dome.data.flip_normals(); dome.visible_shadow=False; dome.visible_diffuse=False; s.add(dome,'nightsky',None,'none')
s.meta.update(title='Ski cabin',far=2600,moonDir=[-.46,-.62,-.52],key=[-58,round(L.at(-58,124)+2.2,2),-124],reach=30)
way=lambda x,a,b:[[x,round(L.at(x,y),2),round(-y,2)] for y in np.arange(a,b-.1,-3)]
s.meta['mach']=dict(k='skicabin',carpet=dict(x=-140,z0=84,z1=-90,w=8.,v=9),balls=[dict(way=way(x,a,b),P=P_,o=o_) for (x,a,b),P_,o_ in zip(BP,(7.4,8.6),(0.,3.1))],foam=dict(x=[POW[0]+2,POW[1]-2],z=[-POW[3]+2,-POW[2]-2],src=[-999,-999],h=2.1,top=0),eave=[10,round(zr(ES),2),-ES])
if __name__=='__main__': main(s,(-60,20,60),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
