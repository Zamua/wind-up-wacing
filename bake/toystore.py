# TUMBLEWICK'S TOYS, after closing.
from farkit import *
s=Room('toystore',(-150,150,-106,106,112)); s.bg.inputs[1].default_value=.05; r=s.rng; s.meta.update(zs=[1.4,6,13,20,28,40,60])
SZ,CZ,DZ=26.,12.,8.; DX,DY=-125.,1.
s.course([[(62,-82,0,17,'tape'),(10,-82,0,17,'tape'),(-44,-82,0,17,'tape'),(-88,-78,0,16,'tape'),(-115,-62,0,15,'tape'),(-124.4,-43,.03,15.2,'card'),(-125,-30,3.4,13.4,'card'),(-125,-16,DZ+.35,13,'card'),(-125,-11,DZ,15,'drum'),(-125,3,DZ,17,'air'),(-125,17,DZ+15,16,'air'),(-125,31,DZ+22.4,16,'air'),(-125,45,SZ+1.4,16,'air'),(-125,52,SZ,16,'ttape'),(-122.6,66,SZ,15,'ttape'),(-113,79,SZ,14,'ttape'),(-98,84,SZ+.05,11,'plastic'),(-64,84,SZ+.05,10.5,'plastic'),('loop',11,14)],
 [(-64,70,SZ+.05,10.5,'plastic'),(-52,70,SZ+.05,10.5,'plastic'),(-30,70,SZ+.05,10.5,'plastic'),('loop',11,-14)],
 [(-30,84,SZ+.05,10.5,'plastic'),(-14,84,SZ+.05,10.5,'plastic'),(12,84,SZ+.6,10.5,'plastic',6),(44,82,SZ+3.4,11,'plastic',22),(74,73,SZ+2.4,11,'plastic',42),(94,51,21,11,'plastic',46),(97,25,15.4,11,'plastic',40),(84,5,CZ+.9,11.5,'plastic',18),(66,-3,CZ+.05,12.5,'plastic'),(56,-4,CZ,14,'ttape'),(30,-4,CZ,14,'ttape'),(0,-4,CZ,15,'ttape'),(-40,-4,CZ,15,'ttape'),(-58,-5,CZ,14,'ttape'),(-71,-10,CZ+.05,12,'plastic',-12),(-82,-22,10.2,11.5,'plastic',-32),(-81,-38,6.2,11.5,'plastic',-36),(-68,-50,2.0,11.5,'plastic',-24),(-52,-53,.1,12,'plastic',-4),(-44,-53,.05,12,'plastic'),(-34,-53,0,14,'tape'),(10,-52,0,14,'tape'),(60,-51,0,15,'tape'),(92,-52,0,15,'tape'),(108,-58,0,15,'tape'),(112,-69,0,15,'tape'),(104,-79,0,16,'tape'),(86,-82,0,17,'tape')]])
s.build('plastic'); s.startline()
sheet_of('toystore'); A=s.ART; x0,x1,y0,y1,H=s.B
M('starwall','starwall','#ffffff',.9,0,42,'#44736a'); M('panel','wood','#5b3a26',.42,0,30,'#46291a'); M('railr','paint','#c22f22',.4,0,24); M('cloths','fabric','#8a2f3a',.95,0,10); M('felt','fabric','#2f5a4a',.95,0,10,'#2f5a4a',surf='cloth'); M('hall3','paint','#e6d3a8',.7,0,30)
lamp(s,'bulbw','#ffcf8a',9,8); lamp(s,'shadei','#ffd9a0',3.2,2.6); lamp(s,'glowr','#ff4a2a',4,4)
WARM=(1.,.76,.48)
X,Y=np.meshgrid(np.linspace(x0,x1,30),np.linspace(y0,y1,24),indexing='ij'); s.sheet(X,Y,X*0,'herring',None,'floor'); s.box((0,0,-1.55),(310,222,3),'white','wood',0,lm='phys')
# ---- the walls: the shop window and the door in front, the stairs to the flat above in the east
def wall(ax,at,sg,holes,m='starwall'):
    a0,a1=(y0-3,y1+3) if ax==0 else (x0-3,x1+3); u=a0
    def put(u0,u1,z0,z1):
        if u1-u0<.01 or z1-z0<.01: return
        c=[at+sg*1.5,(u0+u1)/2]; d=[3,u1-u0]; s.box((*(c if ax==0 else c[::-1]),(z0+z1)/2),(*(d if ax==0 else d[::-1]),z1-z0),m,'prop',0,lm='far')
        if z0==0:
            zz=min(z1,30); c=[at-sg*.4,(u0+u1)/2]; d=[.8,u1-u0]; s.box((*(c if ax==0 else c[::-1]),zz/2),(*(d if ax==0 else d[::-1]),zz),'panel',None,0,lm='far'); c[0]=at-sg*.8; d[0]=1.6
            if z1>30: s.box((*(c if ax==0 else c[::-1]),30.4),(*(d if ax==0 else d[::-1]),1.4),'dwood',None,.2)
            s.box((*(c if ax==0 else c[::-1]),2.6),(*(d if ax==0 else d[::-1]),5.2),'dwood',None,.2)
    for p,q,za,zb in sorted(holes): put(u,p,0,H); put(p,q,0,za); put(p,q,zb,H); u=q
    put(u,a1,0,H)
WX0,WX1,WZ0,WZ1=-66,64,14,84; DX0,DX1=88,120; HY0,HY1=-100,-66
wall(0,x0,-1,[]); wall(1,y1,1,[]); wall(0,x1,1,[(HY0,HY1,0,88)]); wall(1,y0,-1,[(WX0,WX1,WZ0,WZ1),(DX0,DX1,0,88)])
s.box((0,0,H+1),(310,222,2),'hall3',None,0,lm='far'); [s.box((q,0,H-2.2),(4,212,4.4),'dwood',None,.3,lm='far') for q in(-100,-50,0,50,100)]; [s.box((0,q,H-1.2),(300,4,2.4),'dwood',None,.3,lm='far') for q in(-70,0,70)]
P=[(WX0-6,y0-3.4,0),(DX1+6,y0-3.4,0),(DX1+6,y0-3.4,96),(WX0-6,y0-3.4,96)]; m=emis('night','#3b5a92',.55); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#3b5a92',rough=1,metal=0,scale=60,avg='#3b5a92',emit=.5); s.bm['nightsky']=m; o=mesh('sky',P[::-1],[(0,1,2,3)],None,False); o.visible_shadow=False; s.add(o,'nightsky',None,'none'); s.meta['snow']=1
for q in range(7): u=WX0+(WX1-WX0)*q/6; s.box((u,y0-.6,(WZ0+WZ1)/2),(1.8 if q in(0,6) else 1.1,2.4,WZ1-WZ0),'dwood',None,.2)
for z,w in((WZ0,2.4),(66,1.4),(WZ1,2.4)): s.box(((WX0+WX1)/2,y0-.6,z),(WX1-WX0+2,2.6,w),'dwood',None,.2)
filltext(s,"Tumblewick's",'Lobster-Regular',(0,y0-.9,47),25,math.pi,'gold',.12); filltext(s,'T O Y S','AbrilFatface-Regular',(0,y0-.9,27),13,math.pi,'gold',.12); s.box(((WX0+WX1)/2,y0+5.6,WZ0-1),(WX1-WX0+4,11.2,2),'mwood','prop',.3); s.box(((WX0+WX1)/2,y0+10.6,6.4),(WX1-WX0+4,.8,12.8),'panel','prop',.1)
s.box(((DX0+DX1)/2,y0-1.2,44),(DX1-DX0,1.4,88),'green','prop',.2); s.box(((DX0+DX1)/2,y0-1.0,56),(22,1.8,48),'nightsky',None,0,lm='none'); [s.box(((DX0+DX1)/2+q*11.6,y0-.6,56),(1.6,1.8,50),'green',None,.2) for q in(1,-1)]; [s.box(((DX0+DX1)/2,y0-.6,z),(24,1.8,1.6),'green',None,.2) for z in(31.4,56,80.6)]; [s.box(((DX0+DX1)/2+q*17.4,y0+.3,45),(3,2.4,90),'dwood',None,.3) for q in(1,-1)]; s.box(((DX0+DX1)/2,y0+.3,90),(38,2.4,3.4),'dwood',None,.3); s.lathe(((DX0+DX1)/2+13.2,y0+1.4,42),[(0,-1.4),(1.4,0),(0,1.4)],'brass',None,18); s.box(((DX0+DX1)/2,y0+7,.12),(26,12,.24),'blanket','cloth',0,lm='share')
s.artbox(((DX0+DX1)/2,y0+.5,57),(.5,19,10.9),{'+x':A['open'],'-x':A['closed']},'page',None,(0,.06,math.pi/2),.05,gloss='pa'); s.tube([((DX0+DX1)/2-8,y0+.5,62),((DX0+DX1)/2,y0+.4,69),((DX0+DX1)/2+8,y0+.5,62)],.12,'black'); s.lathe((DX0+8,y0+3.4,86),[(0,3),(.8,2.8),(1.4,1.4),(2.4,.2),(2.3,0)],'brass',None,18); s.tube([(DX0+8,y0+3.4,88.8),(DX0+8,y0+1.6,90.4),(DX0+8,y0+.6,87)],.2,'iron')
# the door to the stairs
for yy in(HY0-1.8,HY1+1.8): s.box((x1-.4,yy,45),(2.4,3.6,90),'dwood',None,.3)
s.box((x1-.4,(HY0+HY1)/2,90),(2.4,HY1-HY0+7.2,3.6),'dwood',None,.3); s.box((x1+17,(HY0+HY1)/2,-1.5),(34,46,3),'floorwood','wood',0); s.box((x1+35,(HY0+HY1)/2,50),(2,60,104),'hall3',None,0); [s.box((x1+17,yy,50),(36,2,104),'hall3',None,0) for yy in(HY0-6,HY1+6)]
for q in range(8): s.box((x1+30-q*0,HY1+2-q*4.6,3+q*6),(14,4.8,6+q*0),'mwood',None,.2); s.box((x1+30,HY1+2-q*4.6,q*3),(13.6,4.6,q*6+.1),'white',None,0) if q else None
hl=light('AREA',(x1+16,(HY0+HY1)/2,84),300000,(1.,.74,.44),10,(80,-70,0)); hl2=light('SPOT',(x1+30,-92,62),1300000,(1.,.72,.42),2,(40,-40,4)); hl2.data.spot_size=1.1; hl2.data.spot_blend=.5; s.hall+=[hl,hl2]; s.meta['door']=[x1,10,83]
# ---- the drum that throws the cars up to the shelf, and the picture books that lead up to it
a=np.linspace(0,2*np.pi,49); r0=A['drum']; R0=15.6
for q in range(48): u0,u1=(q%24)/24,(q%24+1)/24; quad(s,[(DX+R0*math.cos(a[q]),DY+R0*math.sin(a[q]),0),(DX+R0*math.cos(a[q+1]),DY+R0*math.sin(a[q+1]),0),(DX+R0*math.cos(a[q+1]),DY+R0*math.sin(a[q+1]),DZ-.4),(DX+R0*math.cos(a[q]),DY+R0*math.sin(a[q]),DZ-.4)],'pg','near',[r0[0]+u0*r0[2],r0[1],r0[2]/24,r0[3]])
for z,m_ in((.6,'duck'),(DZ-.7,'duck')): s.lathe((DX,DY,z),[(R0,-.6),(R0+.7,-.6),(R0+.7,.6),(R0-.4,.75)],m_,None,56)
s.cyl((DX,DY,DZ/2),R0,DZ,None,'Z','prop',40,0,lm='phys'); s.meta['skin']=[DX,DZ,-DY,R0-.4]
def book_(k,x,y,z,l,w,h,rz,ry=0): s.artbox((x,y,z+h/2),(l,w,h),{'+z':A[k],'-y':[A[k][0]+.004,A[k][1]+.02,.004,A[k][3]*.8]},'page','paper',(0,ry,rz),.12,gloss='pg')
for q,(k,yy,w_) in enumerate((('bk0',-33.5,14),('bk1',-26,14),('bk2',-19.4,13))):
    i=s.near(DX,yy); h=min(s.P[j][2] for j in range(i-7,i+8))-.75
    if h>1.2: n=max(1,round(h/2.2)); [book_(('bk0','bk1','bk2','bk3')[(q+e)%4],DX+r.uniform(-.4,.4),yy+r.uniform(-.2,.2),e*h/n,13.4,w_-1.5,h/n*.98,math.pi/2+r.uniform(-.06,.06)+math.pi/2) for e in range(n)]
s.artbox((-143.4,-24,11),(.8,15.4,11),{'+x':A['boing']},'pine','prop',(0,-.10,.35),.1,gloss='pa'); s.box((-144.8,-24.6,5),(.8,2,10),'pine',None,.1,(0,.2,.35))
# ---- the long shelf round the corner: pigeon holes underneath, the loop track on top
def display(px,sx,py,sy,z,m='mwood'): s.box((px,py,z-1.5),(sx,sy,3),m,'wood',.4)
display(-127,46,75,62,SZ); display(-28,152,76,32,SZ); display(-21,166,99,14,SZ)
YF=62.6; XF=-106.6; hole=lambda u0,u1:None
s.box((-21,99,12),(164,13,24),'panel','prop',0); s.box((-28,88.6,12),(148,8,24),'panel','prop',0); s.box((-137,75,12),(26,62,24),'panel','prop',0)
for i in range(9): x=-104+i*18.4; s.box((x,74,11.8),(1.4,22,23.4),'mwood','prop',.15)
for i in range(4): y=45.4+i*5.9 if i else 45.4; s.box((-115,45.4 if i==0 else 45.4+i*0,11.8),(17,1.4,23.4),'mwood','prop',.15) if i==0 else None
s.box((-30.8,74,12.6),(147,21,1.1),'mwood','prop',.15); s.box((-30.8,74,.8),(147,21,1.6),'dwood','prop',.2); s.box((-30.8,63.2,24),(147,1.2,2),'dwood',None,.2); s.box((-104.4,54,24),(1.2,18,2),'dwood',None,.2); s.box((-115.5,54,.8),(21,16,1.6),'dwood','prop',.2); s.box((-115.5,54,12.6),(21,16,1.1),'mwood','prop',.15)
q_=random.Random(9)
KD=('bear','bunny','frog','duck','lion','bear','bunny'); KC=(('pl3','pl6'),('pl1','pl6'),('pl5','pl6'),('pl4','pl4'),('pl3','tang'),('pl2','pl6'),('pl7','pl6'))
rows=[]
for i in range(8):
    x=-103.2+i*18.4
    for k,z in enumerate((1.7,13.2)):
        w=(i*2+k)%5
        if w in(0,3): rows.append((x+.8,x+16.4,70,z,9,9.6))
        elif w==1: e=(i+k)%7; plush(s,x+8.3,69.5,z,.86,*KC[e],-math.pi/2+q_.uniform(-.3,.3),KD[e])
        elif w==2:
            for j in range(3): R_=q_.uniform(2.1,2.9); ball(s,(x+3.4+j*4.9,68+q_.uniform(0,3),z+R_),R_,('xred','duck','xblue','xgreen','orange','purple')[(i+j)%6],k=9,n=16)
        else:
            for j in range(4): s.block(x+3.6+j*3.6,68.4,z+1.7,3.3,q_.uniform(-.2,.2)); 
            [s.block(x+5.2+j*3.6,68.4,z+5.05,3.3,q_.uniform(-.2,.2)) for j in range(3)]; s.block(x+8.6,68.4,z+8.35,3.2,.2)
stock(s,rows,7)
stock(s,[(47,61,-110.5,1.7,9,9.6),(47,61,-110.5,13.2,9,9.6)],12,axis='y',face=1)
# a lip along the edges, and the printed sign for the loops
for (a_,b_,c_,d_) in((-104,62.6-.0,60.6,60.6),): s.box((-28,60.7,SZ+.5),(152,1.2,1.4),'railr','prop',.3)
s.box((-104.6,51.6,SZ+.5),(1.2,17,1.4),'railr','prop',.3); s.box((-149,75,SZ+.5),(1.2,62,1.4),'railr','prop',.3); s.box((47.4,66,SZ+.5),(1.2,10,1.4),'railr','prop',.3)
# ---- brand-new cars in their boxes: they stand on a step at the back and look at the road. The cars themselves are drawn in src/gfx/movers.js
s.box((-13,99.6,SZ+2),(150,12.8,4),'dwood','prop',.3); KS=['captain','sundae','midnight','biscuit','dozer','zip','picnic','nickel']; s.meta['boxed']=[]
for i,k in enumerate(KS):
    x=-79+i*18.6; w,h,d_=16.4,14.6,9.4; rz=-math.pi/2+(.10 if i%2 else -.08); windowbox(s,(x,99.4,SZ+4),(d_,w,h),rz,'cb_'+k); s.meta['boxed'].append([round(x,2),round(SZ+4+.2*h+.1,2),-99.4,round(rz,3),k])
    s.artbox((x+(5.6 if i%2 else -5.6),92.9,SZ+2.2),(.3,4.6,2.8),{'+x':A[f'tag{(i*2)%5}']},'page',None,(0,-.15,-math.pi/2),0,gloss='pa')
s.box((-13,101.6,SZ+21.5),(158,9,1.4),'mwood','prop',.3); s.box((-13,97.4,SZ+21),(158,.8,2.2),'brass',None,.2); light('AREA',(-13,97.8,SZ+20.4),9000,(1.,.84,.6),3,(-13,92,SZ)).data.size=3
for i in range(8): x=-79+i*18.6; light('AREA',(x,95,SZ+19.6),1100,(1.,.86,.64),5,(x,99,SZ+6)); glowbox(s,(x,97.0,SZ+20.5),(6,1.2,.5),'bulbw')
stock(s,[(-91,64,101.8,SZ+22.2,8,13)],21); s.box((-13,101.6,66),(158,9,1.4),'mwood','prop',.3); s.box((-13,97.2,66),(158,.7,2),'dwood',None,.2)
for i in range(13): e=i%7; plush(s,-86+i*12.1,101.4,66.8,.95,*KC[(e*3)%7],-math.pi/2+q_.uniform(-.25,.25),KD[(e*3)%7],n=12) if i%3 else None
stock(s,[(-79+i*36.4,-79+i*36.4+13.4,101.8,66.8,8,13) for i in range(4)],33)
[s.box((-13+q*70,101.5,54),(1.4,8.6,24),'mwood',None,.2) for q in(-1.12,-.35,.35,1.12)]
s.artbox((-128,104.9,73),(1.4,46,18),{'+x':A['shop']},'dwood',None,(0,0,-math.pi/2),.2,gloss='pa'); light('AREA',(-128,95,90),2600,WARM,10,(-128,105,73))
s.artbox((-84,63.4,SZ+4.6),(.8,20,5.4),{'+x':A['demo']},'black','prop',(0,-.10,-math.pi/2),.1,gloss='pl')
# the motor that drives the rubber wheels beside the track
for (bx,by) in((-88,84),(2,84)):
    for sg in(1,-1): s.box((bx,by+sg*9.0,SZ+1.9),(9,4.6,3.8),'blue','prop',.7); s.box((bx,by+sg*9.0,SZ+4.0),(5,3,.6),'steel',None,.2); [s.cyl((bx+e*2.8,by+sg*9.0,SZ+4.2),.35,.5,'black','Z',None,10,0) for e in(1,-1)]
    s.tube([(bx+4,by+9.6,SZ+1),(bx+9,by+10.6,SZ+.35),(bx+20,by+10.4,SZ+.35)],.3,'black')
# ---- pylons under the demo track instead of books
def pylon(k,x,y,z,h,yaw,r_=None):
    for a_,b_ in((1,1),(1,-1),(-1,1),(-1,-1)): s.tube([(x+a_*2.2*math.cos(yaw)-b_*3.2*math.sin(yaw),y+a_*2.2*math.sin(yaw)+b_*3.2*math.cos(yaw),z+.2),(x+a_*1.0*math.cos(yaw)-b_*2.6*math.sin(yaw),y+a_*1.0*math.sin(yaw)+b_*2.6*math.cos(yaw),z+h-.1)],.34,'plasticw',res=4)
    n=max(1,int(h/6)); 
    for e in range(n+1): w=1-(e/max(1,n))*.4; zz=z+.5+(h-1)*e/max(1,n); s.box((x,y,zz),(4.2*w+.6,6.8*w+1.6,.5),'plasticb',None,.12,(0,0,yaw))
    s.cyl((x,y,z+h/2),2.2,h,None,'Z','prop',8,0,lm='phys')
s.support=pylon
# ---- the table in the middle
s.box((-6,-3,CZ-1.5),(128,62,3),'mwood','wood',.5); s.box((-6,-3,CZ-4.4),(120,54,3),'panel','prop',.2)
for a_ in(1,-1):
    for b_ in(1,-1): s.lathe((-6+a_*56,-3+b_*23,0),[(0,0),(2.6,0),(2.8,1),(1.8,2),(2.6,4.6),(1.7,6.6),(2.6,7.6),(2.6,CZ-5.8)],'mwood','prop',24)
# the dolls' house: the road runs in at one end and out at the other
HX0_,HX1_,HB,HF=18.,60.,17.,-20.; F1,F2=CZ+15.,CZ+28.; hm=(HX0_+HX1_)/2; RY=-4.
def gable(x,sg,t=1.2):    # an end wall with an arch for the cars and a pointed top
    rz_=7.8; n=14; arch=[(RY+rz_*math.cos(q),CZ+6.4+5.6*math.sin(q)) for q in np.linspace(0,math.pi,n)]; ou=[(HF,CZ),(RY-rz_,CZ)]+[(RY-rz_,CZ+6.4)]+arch[::-1][1:-1]+[(RY+rz_,CZ+6.4),(RY+rz_,CZ),(HB,CZ),(HB,F2),((HF+HB)/2,F2+15),(HF,F2)]
    k=len(ou); v=[(x-t/2,a,b) for a,b in ou]+[(x+t/2,a,b) for a,b in ou]; o=mesh('gb',v,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)],None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
    me=o.data; uv=me.uv_layers.new(name='uv0'); R1=A['siding']; W1=A[('wp0','wp1')[sg>0]]; me.materials.append(s.mat('pa')); me.materials.append(s.mat('hall3'))
    for p in me.polygons:
        inside=p.normal.x*sg<-.5; ed=abs(p.normal.x)<.5; p.material_index=1 if ed else 0
        for li in p.loop_indices:
            w=me.vertices[me.loops[li].vertex_index].co; u_,v_=((w.y-HF)/(HB-HF),(w.z-CZ)/(F2+15-CZ)); r1=W1 if inside else R1; uv.data[li].uv=(r1[0]+u_*r1[2],r1[1]+v_*r1[3])
    cm=(np.array([q.co[:] for q in me.vertices],np.float32),np.array([tuple(p.vertices) for p in me.polygons if len(p.vertices)==3]+[t for p in me.polygons if len(p.vertices)==4 for t in((p.vertices[0],p.vertices[1],p.vertices[2]),(p.vertices[0],p.vertices[2],p.vertices[3]))],np.int32)); s.o.append(dict(o=o,m='*',col='prop',lm='near',cm=cm))
    ring=[(x+sg*(t/2+.1),a,b) for a,b in [(RY-rz_-.4,CZ)]+[(RY-(rz_+.4)*math.cos(q),CZ+6.4+6.0*math.sin(q)) for q in np.linspace(0,math.pi,18)]+[(RY+rz_+.4,CZ)]]; s.tube(ring,.45,'white')
gable(HX0_,-1); gable(HX1_,1)
s.box((hm,HB,CZ+14),(HX1_-HX0_-1.2,1,28),'hall3','prop',0); 
def paper_(xa,xb,y,za,zb,k): 
    nx=max(1,round((xb-xa)/10)); nz=max(1,round((zb-za)/10)); [quad(s,[(xa+(xb-xa)*i/nx,y,za+(zb-za)*j/nz),(xa+(xb-xa)*(i+1)/nx,y,za+(zb-za)*j/nz),(xa+(xb-xa)*(i+1)/nx,y,za+(zb-za)*(j+1)/nz),(xa+(xb-xa)*i/nx,y,za+(zb-za)*(j+1)/nz)],'pa','near',A[k]) for i in range(nx) for j in range(nz)]
XM=39.
for (xa,xb,k0,k1) in((HX0_+.6,XM-.5,'wp1','wp3'),(XM+.5,HX1_-.6,'wp0','wp2')): paper_(xa,xb,HB-.55,CZ,F1-.5,k0); paper_(xa,xb,HB-.55,F1+.5,F2,k1)
s.box((hm,(HF+HB)/2,F1),(HX1_-HX0_-1.2,HB-HF,1),'pine','wood',0); s.box((hm,(HF+HB)/2,F2),(HX1_-HX0_-1.2,HB-HF,.8),'white','prop',0)
s.box((XM,HB-3.4-.5,CZ+7.2),(1,6.8,14.4),'white','prop',0); s.box((XM,-16.2,CZ+7.2),(1,7.6,14.4),'white','prop',0); s.box((XM,RY,CZ+13.6),(1,18,1.8),'white','prop',0); s.box((XM,(HF+HB)/2+6,F1+6.6),(1,HB-HF-12,12.2),'white','prop',0)
for sg in(1,-1):     # the roof
    yo=(HF+HB)/2; L_=math.hypot((HB-HF)/2+2,15+15*4/(HB-HF)); y2=yo+sg*((HB-HF)/2+2); z2=F2-15*4/(HB-HF)*1.0; n=4
    for i in range(n):
        xa,xb=HX0_-1.6+(HX1_-HX0_+3.2)*i/n,HX0_-1.6+(HX1_-HX0_+3.2)*(i+1)/n; P_=[(xa,y2,z2+.8),(xb,y2,z2+.8),(xb,yo,F2+15.9),(xa,yo,F2+15.9)]; quad(s,P_ if sg<0 else [P_[1],P_[0],P_[3],P_[2]],'pa','near',A['shingle'])
    v=[(HX0_-1.6,y2,z2),(HX1_+1.6,y2,z2),(HX1_+1.6,yo,F2+15),(HX0_-1.6,yo,F2+15),(HX0_-1.6,y2,z2+.75),(HX1_+1.6,y2,z2+.75),(HX1_+1.6,yo,F2+15.8),(HX0_-1.6,yo,F2+15.8)]; o=mesh('rf',v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(3,0,4,7)],None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); s.add(o,'white','prop')
s.box((hm,(HF+HB)/2,F2+16.2),(HX1_-HX0_+3.6,1.4,1.2),'white',None,.3); s.box((28,5,F2+13),(4.4,4.4,16),'brick','prop',.1); s.box((28,5,F2+21.2),(5.4,5.4,1.2),'stone',None,.2); [s.cyl((28+q,5,F2+22.8),.8,2.4,'terra','Z',None,14,.1) for q in(-1.2,1.2)]
[s.box((hm,HF+.2,z),(HX1_-HX0_+1.2,1.2,w),'white',None,.15) for z,w in((F1,1.4),(F2,1.4))]; [s.box((x,HF+.2,CZ+14),(1.6,1.2,28),'white',None,.15) for x in(HX0_,XM,HX1_)]
# somebody has furnished it
s.box((27,12.4,CZ+1.6),(11,4.6,3.2),'cloths','prop',.8); s.box((27,14.8,CZ+3.6),(11,1.8,6),'cloths','prop',.8); [s.box((27+q*5.4,12.6,CZ+2.4),(1.6,4.8,4),'cloths',None,.7) for q in(1,-1)]; s.lathe((35,12.5,CZ),[(0,0),(1.6,0),(1.6,.3),(.25,.6),(.25,7),(0,7)],'brass','prop',14); s.lathe((35,12.5,CZ+6.4),[(2.0,0),(1.2,2.6)],'shadei',None,18,'none'); bulb(s,(35,12.5,CZ+7.2),'#ffcf8a',260,.4,.8); frame(s,'gb3' if 'gb3' in A else 'bk0',(27,HB-.8,CZ+10),5,3.6,'-y')
s.lathe((50,11.4,CZ),[(0,0),(1.6,0),(.4,.6),(.4,3.4),(3.6,3.6),(3.6,4),(0,4)],'pine','prop',22); [s.cyl((50+4.6*math.cos(q),11.4+4.0*math.sin(q),CZ+1.1),1.0,2.2,'railr','Z',None,14,.2) for q in(.3,2.2,4.2)]; s.lathe((50,11.4,CZ+4),[(0,0),(.7,0),(1.1,1.0),(.9,1.5),(0,1.6)],'skyblue',None,14); bulb(s,(50,8,CZ+12.8),'#ffcf8a',300,.4,.9); s.tube([(50,8,CZ+14.4),(50,8,CZ+13.2)],.12,'black')
s.box((27,8,F1+2),(12,9,3),'white','prop',.4); s.box((26,8,F1+3.6),(9.6,8.8,1.2),'knit_blue',None,.5); s.box((32,8,F1+3.8),(2.6,6,1.4),'sheet',None,.6); s.box((33.4,8,F1+4),(.8,9,7),'white',None,.3); bulb(s,(24,-4,F1+11.4),'#ff9f7a',240,.4,.8)
s.lathe((48,6,F1+.5),[(0,.3),(3,.3),(3.8,1.4),(4.2,3.6),(4.5,3.8),(4.4,4.1),(3.9,3.8)],'ceramic','prop',28,scale=(1.35,.8,1)); s.lathe((48,6,F1+.5),[(0,3.1),(3.8,3.1)],'water',None,24,scale=(1.35,.8,1)); s.lathe((54,-2,F1+.5),[(0,0),(1.3,0),(.7,1.6),(1.5,3),(1.4,3.2),(0,3)],'ceramic','prop',18); bulb(s,(48,-4,F1+11.4),'#ffe0b0',240,.4,.8); plush(s,48,6,F1+2.6,.42,'pl4','pl4',-1.2,'duck',n=12)
s.box((hm,-15.5,CZ+.05),(HX1_-HX0_-4,7,.1),'felt',None,0)
# the marching ground
MC=(-22.,-4.); s.lathe((*MC,CZ+.0),[(1.,.03),(.94,.045),(0,.045)],'felt',None,64,scale=(16.5,25,1)); strip(s,[(MC[0]+11*math.cos(q),MC[1]+19*math.sin(q)) for q in np.linspace(0,2*np.pi,72,endpoint=False)],.5,'grease',CZ+.075,cyc=True)
s.artbox((-22,24.6,CZ+5.4),(.8,19,7.3),{'+x':A['rob']},'pine','prop',(0,-.12,-math.pi/2),.1,gloss='pa'); s.box((-22,26,CZ+2),(12,.8,4),'pine',None,.1)
# the bears' tea party behind the road
tx,ty=-54.,17.; s.lathe((tx,ty,CZ),[(0,0),(2.4,0),(.6,.8),(.6,4.2),(5.2,4.5),(5.2,5.1),(0,5.1)],'white','prop',28); [plush(s,tx+8.4*math.cos(q),ty+7.4*math.sin(q),CZ,.72,*c_,q+math.pi,k_) for q,c_,k_ in((.35,('pl3','pl6'),'bear'),(2.5,('pl8','pl6'),'bear'),(4.35,('pl1','pl6'),'bunny'))]; s.lathe((tx,ty,CZ+5.1),[(0,0),(1.2,0),(1.6,1.1),(1.1,2),(.3,2.2),(0,2.6)],'petal','prop',18); [s.lathe((tx+3.4*math.cos(q),ty+3.4*math.sin(q),CZ+5.1),[(0,.1),(.9,.1),(.5,.2),(.75,1.0),(.65,1.0),(.4,.3)],'petal',None,14) for q in(.35,2.5,4.35)]
[s.cyl((tx+8.4*math.cos(q),ty+7.4*math.sin(q),CZ+3),2.2,6,None,'Z','cloth',10,0,lm='phys') for q in(.35,2.5,4.35)]
# wooden rings on a peg, bricks, a jack in his box along the near edge
def rings(x,y,z,k,C_):
    for i,c in enumerate(C_): R1=(4.2-i*.6)*k; s.lathe((x,y,z+(.9+i*1.7)*k),[(R1+.85*k*math.cos(t),.85*k*math.sin(t)) for t in np.linspace(-math.pi,math.pi,13)],c,'prop',24)
    s.cyl((x,y,z+5.4*k),.7*k,10.8*k,'pine','Z','prop',16,.1); ball(s,(x,y,z+(len(C_)*1.7+1.5)*k),1.7*k,C_[0],n=16)
rings(-60,-27.4,CZ,.8,('plasticr','plastic','plasticy','plasticg','plasticb')); rings(6,20,CZ,1.0,('plasticb','plasticg','plasticy','plastic','plasticr'))
def jack(x,y,z,rz,k,up=1):
    d_=7.6*k; s.artbox((x,y,z+d_/2),(d_,d_,d_),{'*':A['jack1']},'pine','prop',(0,0,rz),.2,gloss='pa')
    if up:
        s.box((x-math.cos(rz)*d_*.77,y-math.sin(rz)*d_*.77,z+d_*1.40),(.5*k,d_,d_),'railr',None,.1,(0,-.6,rz)); n=60; s.tube([(x+2.2*k*math.cos(t*22),y+2.2*k*math.sin(t*22),z+d_+t*9*k) for t in np.linspace(0,1,n)],.26*k,'steel',res=4); c=(x,y,z+d_+11.4*k); ball(s,c,2.9*k,'pinw',n=20); ball(s,(x+math.cos(rz)*2.9*k,y+math.sin(rz)*2.9*k,c[2]-.1*k),.75*k,'xred',n=12); [ball(s,(x+math.cos(rz)*2.5*k-e*math.sin(rz)*1.1*k,y+math.sin(rz)*2.5*k+e*math.cos(rz)*1.1*k,c[2]+.9*k),.42*k,'black',n=10) for e in(1,-1)]
        s.lathe((x,y,z+d_+9.0*k),[(4.2*k,-.9*k),(3.2*k,.2*k),(1.2*k,.9*k)],'duck',None,18); [s.lathe((x-e*math.sin(rz)*2.4*k,y+e*math.cos(rz)*2.4*k,c[2]+1.6*k),[(1.7*k,-.6*k),(1.3*k,2*k),(0,5*k)],('xred','xblue')[e>0],None,14) for e in(1,-1)]
jack(8,-28,CZ,-1.2,.9)
for i,(x,y,z) in enumerate(((-40,-29,0),(-36.4,-29.4,0),(-38.2,-29.2,3.45),(-32.6,-28.6,0),(24,-28.4,0),(27.6,-28,0),(25.8,-28.2,3.45),(25.4,-28.3,6.9))): s.block(x,y,CZ+z+1.7,3.4,r.uniform(-.25,.25))
# ---- the giant bear in the corner, who has never been sold
plush(s,126,82,0,4.6,'pl8','pl6',-2.35,'bear',n=30); s.cyl((126,82,16),13,34,None,'Z','cloth',14,0,lm='phys'); s.tube([(126+math.cos(t)*7.6-3.0,82+math.sin(t)*7.6-3.0,22.6+math.sin(t*3)*.4) for t in np.linspace(0,2*math.pi,30,endpoint=False)],1.1,'cloths',True); s.artbox((113.4,69.4,13.6),(.3,8,4.8),{'+x':A['tag2']},'page',None,(0,.1,-2.35),0,gloss='pa')
# ---- the counter with the till, in front of the east wall
s.box((131,-6,13),(13,50,26),'panel','prop',.4); s.box((131,-6,26.8),(16,53,1.8),'mwood','prop',.4); s.box((124.3,-6,13),(.8,46,18),'dwood',None,.3)
s.box((131,6,31.6),(10,13,8),'brassd','prop',.8); s.box((133.2,6,38),(6,13,6),'brassd','prop',.8); s.box((130.6,6,41.4),(4,11,2),'gold',None,.5); [s.cyl((126.6+e*1.4,1.8+j*2.1,36.2-e*.0),.62,.9,'pinw' if (e+j)%3 else 'pinr','Z',None,12,.1) for e in range(2) for j in range(5)]; s.lathe((131,6,42.4),[(0,3),(1.0,2.6),(1.7,1),(2.6,0)],'brass',None,20)
for i,(yy,c) in enumerate(((-14,'xred'),(-19.6,'duck'),(-25.2,'xgreen'))):
    s.lathe((131,yy,27.7),[(0,.1),(2.3,.1),(2.5,1),(2.5,6.4),(1.7,7.6),(1.7,8.4)],'ice',None,22); s.lathe((131,yy,27.7),[(1.9,8.2),(2.0,9.0),(.5,9.6),(0,10)],'brass',None,20); [ball(s,(131+q_.uniform(-1.7,1.7),yy+q_.uniform(-1.7,1.7),34.4),.7,c,n=9,k=6) for _ in range(5)]; s.cyl((131,yy,31.6),2.5,8,None,'Z','prop',10,0,lm='phys')
s.box((146,-6,50),(8,54,1.4),'mwood','prop',.3); s.box((146,-6,70),(8,54,1.4),'mwood','prop',.3); stock(s,[(-32,20,146,50.8,8,15),(-32,20,146,70.8,8,15)],44,axis='y',face=-1); light('AREA',(136,-6,88),5200,WARM,26,(136,-6,20))
wallpic(s,'po3',(149.2,38,62),26,36.6,'-x','pa',.8); wallpic(s,'po1',(149.2,-46,62),24,33.8,'-x','pa',.8); wallpic(s,'po0',(76,-105.2,52),22,31,'+y','pa',.8); wallpic(s,'po2',(-92,-105.2,56),28,39.5,'+y','pa',.8); wallpic(s,'tall',(-128,-105.2,30),21,29.4,'+y','pa',.8)
# ---- the west wall: shelves to the ceiling, with a ladder on a rail
for i in range(6): s.box((-146,-32,4+i*17.2),(8,104,1.4),'mwood','prop',.3); 
[s.box((-146,-84+i*26,44.6),(8,1.4,89),'mwood','prop',.2) for i in range(5)]
stock(s,[(-83+j*26,-59.5+j*26,-145.6,4.8+i*17.2,7,14.6) for i in range(6) for j in range(4) if (i*3+j)%5!=2],55,axis='y',face=1)
for i in range(6):
    for j in range(4):
        if (i*3+j)%5==2: [plush(s,-145.4,-78+j*26+e*12,4.8+i*17.2,1.02,*KC[(i+j+e*2)%7],.1-e*.2,KD[(i+j+e*2)%7],n=12) for e in(0,1)]
s.tube([(-140.6,-84,84),(-140.6,20,84)],.55,'brass'); [(ball(s,(-140.6,y_,84),.9,'brass',n=14),s.tube([(-140.6,y_,84),(-144,y_,84),(-146,y_,85.6)],.4,'brass')) for y_ in(-84,-32,20)]; 
for q in(-3.4,3.4): s.tube([(-134.2,-68+q,.3),(-140.6,-68+q,85)],.55,'pine')
for i in range(11): t_=(i+.7)/11.6; s.cyl((-134.2-6.4*t_,-68,.3+84.7*t_),.42,7,'pine','Y',None,10,.05)
# ---- in the shop window
plush(s,-46,-99.6,WZ0,1.15,'pl3','pl6',math.pi/2+.3,'bear'); plush(s,44,-99.6,WZ0,1.1,'pl2','pl6',math.pi/2-.2,'bunny'); jack(-22,-99.8,WZ0,1.5,.95); rings(26,-99.8,WZ0,.95,('plasticy','plasticr','plasticb','plasticg','plastic')); stock(s,[(-10,18,-100,WZ0,7,13)],61,face=1)
[s.lathe((-34+e*3.4,-99.4,WZ0),[(0,0),(.5,1.4),(1.6,2.6),(1.9,3.6),(1.1,4.6),(.3,5),(.22,6.6),(0,6.7)],c,'prop',18) for e,c in((0,'xred'),(1,'xblue'))]
[(s.tube([p_,q_],.16,'iron'),ball(s,p_,.42,'brass',n=10)) for p_,q_ in(((-148,-104,88),(-148,-106.2,88.6)),((-40,-104.4,92),(-40,-106.2,92.6)),((62,-104.4,96),(62,-106.2,96.6)),((148,-104,90),(148,-106.2,90.6)))]; bunting(s,(-148,-104,88),(-40,-104.4,92),7,16,('xred','duck','xblue','xgreen','petal')); bunting(s,(62,-104.4,96),(148,-104,90),6,13,('duck','xblue','petal','xred','xgreen'))
# ---- on the floor: hopscotch by the door, a rocking horse, prams of bricks
s.decal((20,-66.3,.05),(5.6*4,0.1),A['felt'],0) if False else None
R1=A['hop']; o=quad(s,[(-96,-24,.045),(-96,-44,.045),(-41,-44,.045),(-41,-24,.045)],'pa','share',R1) if False else None
s.decal((-94,-20,.04),(18,49),A['hop'],0,gloss='pa')
def horse(x,y,rz,k):
    P_=seat(s,x,y,0,rz); E=lambda a,b,c,ra,m,sx=1,sy=1,sz=1,ry=0:(lambda o:(setattr(o,'rotation_euler',(0,ry,rz)),o)[1])(ball(s,P_(a*k,b*k,c*k),ra*k,m,(sx,sy,sz)))
    for sg in(1,-1): s.tube([P_(k*13*math.sin(t),sg*4*k,k*(13.4-13*math.cos(t))) for t in np.linspace(-1.05,1.05,22)],.62*k,'railr'); [s.tube([P_(k*a_,sg*4*k,k*(13.4-13*math.cos(math.asin(a_/13)))),P_(k*a_*.72,sg*2.0*k,9.6*k)],.72*k,'pinw') for a_ in(-6.4,6.4)]
    E(0,0,11,3.6,'pinw',1.9,.86,.92); E(6.2,0,14.2,2.4,'pinw',.95,.8,1.7,.55); E(9.2,0,17.6,1.7,'pinw',1.7,.8,.85,.5); [E(7.4,e*.8,19.6,.55,'pinw',1,1,1.8) for e in(1,-1)]; E(-6.6,0,11.6,1.2,'cloths',1,.8,2.6,.5); [E(4.4+q*.8,0,15+q*1.0,1.15,'cloths',.8,.7,1.2) for q in range(5)]; E(0,0,13.6,2.6,'cloths',1.1,1.0,.5); [E(9.7,e*1.15,18.2,.30,'black') for e in(1,-1)]; s.cyl(P_(7.4*k,0,15.6*k),.4*k,7*k,'pine','Y',None,12,.05,rot=(0,0,rz)); s.cyl(P_(0,0,8*k),6*k,16*k,None,'Z','prop',10,0,lm='phys')
horse(128,42,-2.7,1.3)
# things hanging from the ceiling
for i,(x,y,z,c,c2,q) in enumerate(((-60,20,86,'xred','duck',.5),(40,46,90,'xblue','petal',-.4),(84,-34,88,'xgreen','duck',.9),(-100,-52,84,'purple','tang',.2))):
    w_=9; C_,S_=math.cos(q),math.sin(q); pt=lambda a_,b_:(x+a_*C_,y+a_*S_,z+b_); K_=[pt(0,w_*1.25),pt(w_*.8,.2*w_),pt(0,-w_*1.2),pt(-w_*.8,.2*w_),pt(0,.2*w_)]
    for f_,m_ in(((0,1,4),c),((1,2,4),c2),((2,3,4),c),((3,0,4),c2)): o=mesh('kt',[K_[e] for e in f_]*2,[(0,1,2),(5,4,3)],None,False); s.add(o,m_,None)
    s.tube([K_[0],K_[2]],.18,'pine'); s.tube([K_[1],K_[3]],.18,'pine'); s.tube([(K_[2][0]+math.sin(e*.8)*1.6,K_[2][1],K_[2][2]-e*1.7) for e in range(9)],.12,'page',res=3); [s.tube([K_[e],(x,y,H-.2)],.06,'black',res=3) for e in(0,2)]
s.lathe((96,-2,72),[(0,-9),(3,-8.6),(8,-3),(10,3),(8.4,8.6),(4,11.6),(0,12.4)],'xred',None,28); [s.lathe((96,-2,72),[(10.06*math.sin(a_)*1.0,0) for a_ in(0,)],'duck',None,3) for _ in range(0)]; s.lathe((96,-2,75.4),[(10.0,-1.4),(10.12,0),(9.86,1.4)],'duck',None,28); s.box((96,-2,55),(5,5,4),'pine',None,.5); [s.tube([(96+a_*2.3,-2+b_*2.3,57),(96+a_*3.6,-2+b_*3.6,65.8)],.1,'page',res=3) for a_ in(1,-1) for b_ in(1,-1)]; s.tube([(96,-2,84),(96,-2,H-.2)],.1,'black',res=3); ball(s,(96,-2,59.4),1.9,'pl3',n=12)
# lamps
for x,y in((-70,-30),(6,-14),(84,-46),(-60,44),(30,40),(-114,64),(114,-58)): s.tube([(x,y,H-.2),(x,y,84)],.22,'black',res=4); s.lathe((x,y,77),[(0,7.6),(1.4,7.4),(2.4,5.4),(7.6,1.2),(8,0)],'green',None,32); s.lathe((x,y,77),[(7.7,.1),(2.3,5.1),(0,5.2)],'pinw',None,28); ball(s,(x,y,78.6),1.7,'bulbw',n=14,lm='none'); s.glow((x,y,78.4),'#ffcf8a',1.5,.8); l_=light('SPOT',(x,y,77.6),125000,WARM,1.4,(x,y,0)); l_.data.spot_size=2.05; l_.data.spot_blend=.7
light('AREA',(0,-104,48),15000,(.42,.58,1.),60,(0,-20,0)); l_=light('SPOT',(-30,-150,96),900000,(.62,.74,1.),3,(-10,-30,0)); l_.data.spot_size=1.2; l_.data.spot_blend=.6; light('AREA',(0,0,108),62000,(1.,.8,.56),200,(0,0,0))
n_=0
for (a_,b_) in(((-104.4,60.4,SZ-3.6),(47,60.4,SZ-3.6)),((-104,45,SZ-3.6),(-104,60.4,SZ-3.6))):
    L_=math.dist(a_,b_); k=int(L_/7)
    for i in range(k+1): t_=i/max(1,k); p=[a_[j]+(b_[j]-a_[j])*t_ for j in range(3)]; s.glow((p[0]+(.5 if a_[0]==b_[0] else 0),p[1]-(.5 if a_[1]==b_[1] else 0),p[2]-.5*(i%2)),('#ffcf8a','#ff8a5a','#8fd0ff','#ffe08a')[i%4],.42,.7,tw=.2*(i%4)); n_+=1
light('AREA',(-20,58,SZ-4),3600,WARM,60,(-20,30,0))
s.supports(16,('plastic',),('blocks',),2.6,avoid=lambda x,y:-66<x<62 and -36<y<30 and False)
gablecat(s,57,-99.8,WZ0,2.2,scale=.8)     # asleep in the shop window
windowbox(s,(3,11,0),(4.6,7.4,5.8),-math.pi/2-.16,'cb_gold'); s.meta['key']=[1,2.2,-3.5]     # under the table: one box is empty
line(s,'block',.02,.06,3,10.5); line(s,'domino',.80,.835,9,-8.8); line(s,'marble',.86,.90,7,8.8); line(s,'ball',.10,.13,3,9.6); line(s,'crayon',.905,.94,4,9.2); line(s,'coin',.93,.97,4,-9.6); s.prop('duck',100,-34,0,2.2); s.prop('ball',-60,-66,0,0,c=2)
s.meta['mach']=dict(k='toystore',drum=dict(c=[DX,DZ,-DY],r=15.5,to=[-125,SZ,-54],top=31.5),boost=[[-88,SZ,-84],[2,SZ,-84]],march=dict(c=[-22,CZ,4],r=[11,19],n=6,w=.34),tops=[[-6,0,52,13],[46,0,51,12]])
s.meta.update(title="Tumblewick's Toys",moonDir=[0,-1,.12])
if __name__=='__main__': main(s,(-20,-40,30),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
