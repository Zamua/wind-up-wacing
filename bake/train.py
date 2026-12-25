# 21. THE NIGHT TRAIN. Everything sways together: the plates between the two carriages slide from side to side over the rails, the door of the compartment opens and shuts, the trolley rolls. 1 unit = 3.5 cm; the train drives towards +x.
from holikit import *
s=Room('train',(-314,314,-43,43,62)); rnd=random.Random(21); s.meta['sky']='field'; s.meta['apart']=1
x0,x1,y0,y1,H=s.B; GX=8.                # half the gap between the carriages
PL=(26.,-24.)                            # where the two plates lie when nothing sways
TZ=21.; TB=((214,244),(154,184),(94,124)); BZ=13.6; BED=(-190.,-124.); DX=-76.; VX=-250.; PY=14.     # table tops, the tables, the bed, the sliding door, the wall to the lobby, the wall of the corridor
s.course([[(-190,28.8,0,17,'tape'),(-150,28.8,0,17,'tape'),(-100,28.8,0,17,'tape'),(-55,28.6,0,17,'tape'),(-25,27,0,16,'tape'),(-GX,PL[0],0,15,'plate'),(GX,PL[0],0,15,'tape'),(30,25,0,16.5,'tape'),(70,22,0,17,'tape'),(120,21,0,17,'tape'),(170,21,0,17,'tape'),(204,21,.05,15.5,'card'),(222,21,1.0,15.5,'card',2),(247,21,4.0,15.5,'card',7),(269,13,7.4,15.5,'card',9),(278,-2,11.0,15.5,'card',9),(270,-18,15.0,15.5,'card',9),(255,-25.5,18.9,15.5,'card',6),(244,-26,TZ,16,'ttape'),(229,-26,TZ,16,'ttape'),
 (214,-26,TZ,15.5,'card'),(199,-26,TZ+4.1,15.5,'card'),(184,-26,TZ,16,'ttape'),(169,-26,TZ,16,'ttape'),(154,-26,TZ,15.5,'card'),(139,-26,TZ+4.1,15.5,'card'),(124,-26,TZ,16,'ttape'),(109,-26,TZ,16,'ttape'),(94,-26,TZ,15.5,'card'),(84,-26,19.0,15.5,'card'),(66,-25,11.4,15.5,'card'),(48,-24,3.8,15.5,'card'),(36,-24,0,16,'tape'),(20,-24,0,16,'tape'),(GX,PL[1],0,15,'plate'),(-GX,PL[1],0,15,'tape'),(-30,-24,0,16.5,'tape'),(-58,-24,0,17,'tape'),(-84,-26,0,16,'card'),(-104,-28.5,6.0,15.5,'card'),(-124,-29,BZ,16,'soft'),(-157,-29,BZ,16,'soft'),(-190,-29,BZ,15.5,'card'),(-201,-29,11.6,15.5,'card'),(-222,-28.5,4.2,15.5,'card'),(-238,-28,0,16.5,'tape'),(-250,-27.6,0,16,'tape'),(-268,-24,0,16,'tape'),(-285,-12,0,16,'tape'),(-291,2,0,16,'tape'),(-285,16,0,16,'tape'),(-268,26,0,16.5,'tape'),(-250,28.4,0,17,'tape'),(-225,28.8,0,17,'tape')]])
MZ=lambda x,y:BZ+.10*np.sin(x*.31)*np.cos(y*.4)
s.soft=lambda x,y:float(MZ(x,y)) if BED[0]-1<x<BED[1]+1 and -43<y<-14 else float('nan')
A=s.ART
M('panel','wood','#6b3a20',.30,0,34,'#54301c'); M('panel2','wood','#8d5a34',.34,0,30,'#74492b'); M('carpetr','fabric','#6e2230',1,0,13,'#5a1c28',surf='rug'); M('carpetb','fabric','#24405c',1,0,13,'#1f3650',surf='rug'); M('velvet','fabric','#2f5a4a',.9,0,9); M('velvetd','fabric','#1f3f35',.9,0,9); M('cove','paint','#e4d6b8',.7,0,30); M('livery','paint','#1d3560',.4,.1,24); M('ballast','stone','#4c4a4a',1,0,40,'#3a3a3c'); M('sleeperw','wood','#3b2b22',.95,0,26); M('rail','plain','#8f969e',.3,1,20); M('field','plaster','#1c2a26',1,0,60); M('hills','plaster','#141e2c',1,0,90); M('house','plaster','#4c4a52',1,0,40); M('roofh','brick','#3a2a2c',.9,0,30); M('treed','plaster','#15241f',1,0,16); M('chequer','paint','#8a8f94',.42,.7,10); M('haz_','plain','#f0b21c',.5,0,16); M('bellow','rubber','#17181b',.85,0,12); M('shade','fabric','#d9a08a',.9,0,8); M('china','plain','#f1efe8',.12,0,16); M('silver','plain','#cfd3d8',.2,1,16)
lamp(s,'winlit','#ffcf80',3.2,2.6); lamp(s,'tlamp','#ffc890',5,4.2); lamp(s,'nlamp','#8fb8ff',3,3); lamp(s,'coved','#ffdcaa',1.6,1.2); lamp(s,'redb','#ff3020',7,7)
B_=lambda c,d,m,col='prop',bev=.2,rz=0,lm='near':s.box(c,d,m,col,bev,(0,0,rz),lm)
s.build(); s.startline()
# ---- floors, and nothing between the carriages: down there the rails go by
floor_(s,x0,-GX,PY-1.5,y1,0,'carpetr','rug',16); floor_(s,x0,-GX,y0,PY-1.5,0,'carpetb','rug',16); floor_(s,GX,x1,y0,y1,0,'dwood','wood',18)
for sg in(1,-1): B_((sg*(GX+1.5),0,-4.2),(3,86,8.2),'livery','prop',.2); B_((sg*(GX+1.2),0,.0),(2.4,82,.12),'brassd',None,.03)
s.sheet(*np.meshgrid(np.linspace(30,190,8),np.linspace(8,36,4),indexing='ij'),np.full((8,4),.04),'carpetr',None,'share')      # the runner of the dining car
s.box((110,22,-.02),(162,29,.1),None,'rug',.02,lm='phys')
# ---- the carriages: walls with windows, a curved ceiling with a lit cove
def side(y,sg,a,b,W,z0=20.,z1=50.):      # a long wall; W: windows (from, to)
    h=[(p,q,z0,z1) for p,q in W]; wall(s,1,y,a,b,h,'livery' if sg<0 else 'panel','panel' if sg<0 else 'livery',56); f=y-sg*1.9
    for p,q in W:
        for z,d in((z0-.8,2.6),(z1+.8,2.0)): B_(((p+q)/2,y-sg*1.4,z),(q-p+4,3.4 if z<30 else 2.4,1.6),'panel2','prop',.3)
        for x in(p-.8,q+.8): B_((x,y-sg*1.4,(z0+z1)/2),(1.6,2.4,z1-z0+3),'panel2','prop',.3)
        B_(((p+q)/2,y,z0+(z1-z0)*.70),(q-p,.8,.9),'brassd',None,.2)
        for x,s_ in((p+1.8,1),(q-1.8,2)): curtain(s,x,f-sg*.9,5.4,z0+.6,z1+.2,'redc' if a>0 else 'velvetd','x',s_+p,26)
    B_(((a+b)/2,y-sg*1.5,1.6),(b-a,1.4,3.2),'panel2',None,.3); B_(((a+b)/2,y-sg*1.75,16.4),(b-a,.7,.9),'brassd',None,.3); B_(((a+b)/2,y-sg*2.0,52.6),(b-a,2.6,1.4),'panel2',None,.3)
WC=[(x,x+34) for x in(-292,-240,-188,-136,-84)]; WD=[(x,x+36) for x in(26,82,138,194,250)]; WS=[(-218,-150),(-72,-26),(-300,-266)]
side(y1+1.5,1,x0,-GX,WC); side(y1+1.5,1,GX,x1,WD); side(y0-1.5,-1,x0,-GX,WS); side(y0-1.5,-1,GX,x1,[(b-3-30,b+3) for a,b in TB]+[(264,296)])
def ceiling(a,b,ya,yb):
    n=16; ys=np.linspace(ya,yb,n); m=(ya+yb)/2; h=(yb-ya)/2; X,Y=np.meshgrid(np.linspace(a,b,10),ys,indexing='ij'); Z=54+8*(1-np.abs((Y-m)/h)**3); o=mesh('ce',*grid(np.stack([X,Y,Z],-1)),None,True); o.data.polygons[0].normal.z>0 and o.data.flip_normals(); s.add(o,'cove',None,'far')      # looks down; a sheet always looks up
    for sg in(1,-1): y=m+sg*(h-3); B_(((a+b)/2,y,54.6),(b-a,.7,.9),'panel2',None,.2)
ceiling(x0,-GX,PY,y1); ceiling(x0,-GX,y0,PY); ceiling(GX,x1,y0,y1); B_((0,0,70),(x1-x0,90,12),'livery',None,1,lm='far')
# the ends, the walls inside
for x,lo,hi in((x0-1.5,'livery','panel'),(x1+1.5,'panel','livery')): wall(s,0,x,y0-3,y1+3,[],lo,hi,63.5)
HL=[(PL[1]-13,PL[1]+13,0,44),(PL[0]-13,PL[0]+13,0,44)]
for x,lo,hi in((-GX-1.5,'panel','bellow'),(GX+1.5,'bellow','panel')): wall(s,0,x,y0-1,y1+1,HL,lo,hi,63.5)
for x,sg in((-GX-3.2,-1),(GX+3.2,1)):
    for c in PL:
        for q in(1,-1): B_((x,c+q*13.6,22),(.8,2.2,46),'panel2','prop',.3)
        B_((x,c,45.0),(.8,29,2.4),'panel2','prop',.3); face(s,(x+sg*.46,c,49.6),19,4.6,0 if sg>0 else math.pi,'mind')
# the bellows
for k in range(6):
    x=-6.8+k*2.72
    for y in(41.4,-41.4): B_((x,y,22),(1.9,2.4+.8*(k%2),64),'bellow','prop',.5)
    B_((x,0,51.6),(1.9,84,2+.8*(k%2)),'bellow',None,.5); B_((x,1,22),(1.9,18+1.2*(k%2),60),'bellow','prop',.5)
wall(s,1,PY,VX,-GX-3,[],'panel','panel',60); wall(s,0,VX,y0,PY,[(-41,-14,0,44)],'panel','panel',60); wall(s,0,DX,y0,PY,[(-37,-9,0,42)],'panel','panel',60)
for x,a,b in((VX,-41,-14),(DX,-37,-9)):
    for y in(a,b): B_((x,y,21),(4.4,1.4,43),'panel2','prop',.3)
    B_((x,(a+b)/2,43.4 if x==VX else 41.8),(4.4,b-a+2.6,1.6),'panel2','prop',.3)
for y,sg in((PY+1.5,1),(PY-1.5,-1)): B_(((VX-GX-3)/2,y+sg*.6,1.6),(-GX-3-VX,1.0,3.2),'panel2',None,.3); B_(((VX-GX-3)/2,y+sg*.4,52.6),(-GX-3-VX,1.4,1.4),'panel2',None,.3)
B_((DX,-6,43.6),(5.4,42,2.2),'brassd',None,.4)        # what the door hangs on
# doors along the corridor, a number on each, shoes put out to be polished
def shoe(x,y,rz,m,k=1.): C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+(a*C-b*S_)*k,y+(a*S_+b*C)*k,c*k); limb(s,[P(-3.2,0,1.6),P(-1.6,0,1.7),P(.8,0,1.25),P(2.8,0,.95),P(3.7,0,.8)],[(1.15,1.5),(1.2,1.6),(1.45,1.15),(1.4,.85),(.9,.6)],m,14,4,col='prop'); s.box(P(0,0,.18),(7.8*k,2.5*k,.36*k),'dark','prop',.15,(0,0,rz)); rev(s,P(-2.1,0,2.4*1.0),'z',[(-.5,1.25*k),(1.6*k,1.35*k),(1.6*k,1.1*k),(-.2,1.0*k)],m,16); 
for k,x in enumerate((-226,-168,-110,-44)):
    y=PY+1.6; B_((x,y+.3,21),(21,1.0,42),'panel2','prop',.3); B_((x,y+.8,31),(15,.4,16),'panel',None,.3); B_((x,y+.8,11),(15,.4,14),'panel',None,.3); face(s,(x,y+1.10,36),4.6,5.8,math.pi/2,f'num{k}'); rev(s,(x+8.4,y+.8,20),'y',[(0,.5),(.9,.5),(1.2,1.1),(2,1.2),(2.3,.6),(2.4,0)],'brassd',14); s.box((x,y+.9,45.4),(4,1.6,2.0),'coved',None,.3,lm='none')
    m=('mwood','dark','cs0','cs7')[k]; shoe(x-3,17.0,-.04+math.pi,m,.8); shoe(x+5.4,17.0,.05+math.pi,m,.8)
for x in(-197,-139,-77): B_((x,PY+2.0,30),(17,.6,24),'brassd',None,.2); face(s,(x,PY+2.4,30),15.4,21.3,math.pi/2,{-197:'po3',-139:'po1',-77:'po2'}[x])
# the lobby at the end: folding seat, stops, a case or two, the door outside
B_((-311.6,-20,21),(1,20,42),'panel2','prop',.3); face(s,(x0+.9,8,34),17,22.2,0,'stops'); B_((x0+.4,8,34),(.6,19,24),'brassd',None,.2)
case_(s,-264,3,0,(13,6,15),.3,0); case_(s,-258.4,-3,0,(11,5.4,13),1.35,3); case_(s,-262,2.6,15.6,(9,6,5),.5,6)      # in the middle of the turn, as cases always are
rev(s,(x0+3,36,0),'z',[(0,2.4),(13,2.4),(14.6,1.3),(15.4,.7),(16.4,.8),(16.4,0)],'red',18,'prop')
# ---- first compartment: two bunks along the inner wall, a child's things, the table under the window
def bunk(x0_,x1_,y0_,y1_,z,mat,seed,who=None,hair='mwood'):
    L,W=x1_-x0_,y1_-y0_; cx,cy=(x0_+x1_)/2,(y0_+y1_)/2; B_((cx,cy,z-3.4),(L,W,1.6),'panel2','prop',.3); B_((cx,cy,z-1.4),(L-1,W-1,3.0),'linen','cloth',1.0); n=26; X,Y=np.meshgrid(np.linspace(x0_-.4,x1_-17,n),np.linspace(y0_-.5,y1_+.5,14),indexing='ij'); u=(X-x0_)/(L-17); v=(Y-cy)/(W/2+.5); body=(3.6*np.exp(-(v*2.3)**2)*np.clip(1-((u-.55)/.56)**4,0,1)+1.0*np.exp(-((u-.10)/.07)**2-(v*2.6)**2)) if who else 0
    Z=z+.35+body+.16*np.sin(X*.8+seed)*np.cos(Y*.7)-2.6*np.clip(np.abs(v)-.93,0,1)/.07; s.sheet(X,Y,Z,mat,'cloth'); pillow(s,x1_-8.5,cy,z,12,W*.66,3.2,0)
    if who: head(s,x1_-10,cy,z+4.4,2.9,0,hair)
bunk(-70,-14,-7.5,12,13,'blanket',2,1,'dark'); bunk(-70,-14,-6,12,39,'quilt',5)
for x in(-71.2,-12.8): B_((x,2.2,22),(1.6,20,44),'panel2','prop',.4)
for q in(-1,1): s.tube([(-26+q*3.4,-8.9,0),(-26+q*3.4,-8.0,40),(-26+q*3.4,-5.9,41.2)],.5,'brassd',False,'prop',8)
[s.cyl((-26,-8.9+z*.022,z),.4,6.8,'brassd','X',None,8) for z in range(6,40,6)]
B_((-49,-41.4,18.6),(24,6,1.4),'panel2','prop',.4); s.tube([(-49,-39.6,18),(-49,-42.9,8)],.6,'brassd'); s.lathe((-55,-41,19.3),[(0,0),(1.5,0),(1.7,3.6),(1.55,3.6),(1.4,.3),(0,.3)],'china',None,20); flatpic(s,-46,-41,19.36,6,4,.2,'card2'); plush(s,-41,-41,19.4,.55,'pl4','pl6',math.pi/2,'duck')
flatpic(s,-30,-38.6,.05,8.4,11.2,.5,'puzzle','pa','share'); case_(s,-63,-39.4,0,(13,5.6,14),.04,1)
# ---- second compartment: the bed the road goes over, somebody asleep in it, the basin, a ladder of suitcases up and down
bx,by=(BED[0]+BED[1])/2,-29.; B_((bx,by,4.6),(BED[1]-BED[0],27,9.2),'panel2','prop',.4); n=34; X,Y=np.meshgrid(np.linspace(BED[0]-.2,BED[1]+.2,n),np.linspace(-42.8,-15.2,16),indexing='ij'); s.sheet(X,Y,MZ(X,Y),'quilt','cloth','near')
for (a,b),c in(((BED[0],BED[1]),-15.2),): s.sheet(*np.meshgrid(np.linspace(a,b,n),[c,c-.0+.5],indexing='ij'),np.stack([MZ(np.linspace(a,b,n),np.full(n,c)),np.full(n,7.5)],1),'quilt','cloth')
B_((bx,by,11.2),(BED[1]-BED[0]-.6,26.6,4.2),'linen','cloth',1.0)
for x in(BED[0]-.2,BED[1]+.2): B_((x,-15.4,8.0),(1.4,1.4,16),'panel2','prop',.4)
bunk(-206,-138,-6.5,12,24,'knit_blue',4,1,'cat'); B_((-172,2.8,9.6),(68,19,19),'panel2','prop',.4)
for k in range(4): B_((-198+k*17,-7.0,10),(15,.5,14),'panel',None,.3); s.cyl((-198+k*17,-7.6,14),.5,1.0,'brassd','Y',None,12)
B_((-232,6,14),(24,12,28),'panel2','prop',.4); s.lathe((-232,5,28.4),[(0,-3.6),(4,-3),(5.6,0),(6.4,.3),(6.4,.8),(5.4,.8),(4,-2.4),(0,-3)],'china','ceramic',26); s.tube([(-232,10.4,28),(-232,10.4,32.4),(-232,8,33),(-232,7.4,31.6)],.45,'silver'); B_((-232,11.7,43),(17,.6,20),'silver',None,.2); face(s,(-215.5,11.6,34),10,13.8,-math.pi/2,'po0')
case_(s,-93,3,0,(20,8,16),0,5); case_(s,-97,3,16.7,(15,9,6),.1,2); case_(s,-116,5,0,(14,7,13),-.1,7)
gablecat(s,-94,1.6,23.4,1.2,scale=.86)
# what holds the roads up: suitcases, of course
def under(xs,styles=('card',),kk=(2,0,4,3,6,1),d0=(15,10)):
    for i,(x,y) in enumerate(xs):
        j=s.near(x,y); z=s.P[j][2]-1.0-abs(s.R[j][2])*(d0[0]/2)-abs(s.T[j][2])*(d0[1]/2+.6); rz=math.atan2(s.T[j][1],s.T[j][0])+math.pi/2; base=0
        if z<1.2: continue
        m=max(1,round(z/6.4)); h=z/m
        for q in range(m): case_(s,s.P[j][0],s.P[j][1],base,(d0[0]-.8*q,d0[1]-.3*q,h-.02),rz+(.05 if q%2 else -.03)*(q>0),kk[(i*2+q)%6]); base+=h
under([(-113.5,-28.6),(-101,-28),(-203,-29),(-217,-28.6)]); under([(84,-26),(68,-25),(53,-24)]); under([(236,21),(258,18.5),(275,8),(277,-9),(265,-22)])
# ---- the dining car: tables under the windows, the backs of the benches between them, lamps with pink shades, the bar
def table(a,b,k):
    c=(a+b)/2; B_((c,-25.5,TZ-.75),(b-a,33.6,1.5),'mwood','wood',.25); n=14; X,Y=np.meshgrid(np.linspace(a-.35,b+.35,n),np.linspace(-42.4,-8.35,n),indexing='ij'); s.sheet(X,Y,np.full((n,n),TZ+.02),'linen',None,'near')
    P=[(a-.4,-42.4),(a-.4,-8.3),(b+.4,-8.3),(b+.4,-42.4)]; L=[]
    for (p,q) in zip(P,P[1:]):
        m=22; t=np.linspace(0,1,m); X=np.array([[p[0]+(q[0]-p[0])*e]*6 for e in t]); Y=np.array([[p[1]+(q[1]-p[1])*e]*6 for e in t]); v=np.linspace(0,1,6)[None,:]; w=np.sin(t*m*1.4+k)[:,None]*.55*v; nx,ny=(q[1]-p[1]),-(q[0]-p[0]); l=math.hypot(nx,ny); X=X-nx/l*(w+.2*v)*1; Y=Y-ny/l*(w+.2*v)*1; s.sheet(X,Y,TZ+.02-v*(6.6+.5*np.sin(t*9+k)[:,None]),'linen',None,'near',.12)
    s.lathe((c,-25.5,0),[(0,0),(6,0),(6,.8),(1.4,1.8),(1.3,TZ-3),(3.4,TZ-1.6),(0,TZ-1.6)],'brassd','prop',22)
    x=c+(k%2-.5)*4; s.lathe((x,-38.6,TZ),[(0,0),(2.0,0),(2.0,.4),(.5,.9),(.42,4.6),(0,4.7)],'brassd','prop',18); s.lathe((x,-38.6,TZ+4.4),[(2.9,0),(1.7,3.8),(1.6,3.8),(2.8,0)],'tlamp',None,22,'none'); light('POINT',(x,-38.6,TZ+6),900,(1,.70,.46),1.2); s.glow((x,-38.6,TZ+6),'#ffb070',1.2,.8)
    for q in(1,-1):
        X=c+q*9.8; s.lathe((X,-13.0,TZ+.03),[(0,.12),(2.0,.12),(2.9,.5),(3.0,.62),(1.9,.3),(0,.3)],'china',None,28); s.lathe((X+q*3.4,-13.4+q,TZ+.03),[(0,0),(.9,0),(.9,.1),(.16,.3),(.16,2.2),(1.0,2.9),(1.15,4.3),(1.05,4.3),(.9,3.0),(0,2.5)],'glass',None,16); [s.box((X+e,-12.8,TZ+.1),(.35,3.4,.12),'silver',None,.05) for e in(-3.4,3.5) if abs(e*q-3.4)>.3]
    face(s,(c+1,-41.5,TZ+5.6),5.4,7.7,math.pi/2,'menu',tilt=.12)
[table(a,b,k) for k,(a,b) in enumerate(TB)]
def bench(x,both=True,sgs=(1,-1)):
    for sg in sgs: B_((x+sg*7.4,-25.5,8.2),(11.6,33,5.2),'velvet','prop',1.3); B_((x+sg*7.2,-25.5,3.0),(10,31,6),'panel2','prop',.3)
    B_((x,-25.5,11.8),(3.0,33.6,23.6),'panel2','prop',.4); [B_((x+sg*2.1,-25.5,16.8),(2.2,32,11.4),'velvet','prop',.9) for sg in sgs]; s.cyl((x,-25.5,23.4),.75,33.8,'brassd','Y','prop',14)
bench(199); bench(139)
# a standing shelf along the other windows, stools, the bar at the end, kitchen hatch
B_((112,39.8,17.6),(172,5,1.4),'mwood','prop',.4); [s.tube([(x,42.9,10),(x,38.4,17)],.6,'brassd') for x in range(34,200,26)]
s.lathe((60,39.4,18.3),[(0,0),(1.4,0),(1.6,3),(1.45,3),(1.3,.3),(0,.3)],'china',None,18); s.lathe((104,39.6,18.3),[(0,0),(1.5,0),(1.6,4.6),(.6,6.4),(.55,8.6),(.7,8.8),(0,9)],'xgreen',None,18); flatpic(s,150,39.8,18.36,7,4.7,.15,'card0'); flatpic(s,82,39.8,18.36,5,6.6,1.3,'novel')
BX=254.; rev(s,(BX,-1.6,0),'z',[(0,10.4),(1.6,10.4),(1.6,9.6),(18.6,9.6),(18.6,11.6),(20,11.8),(20.4,11.4),(20.4,0)],'panel2',40,'prop'); rev(s,(BX,-1.6,0),'z',[(20.4,11.4),(20.7,11.1),(20.7,0)],'marble' if 'marble' in MATS else 'silver',40,'prop'); rev(s,(BX,-1.6,0),'z',[(20.7,6.2),(40,6.2),(40,6.8),(41,6.8),(41,0)],'mwood',30,'prop')
[rev(s,(BX,-1.6,0),'z',[(z,6.3),(z,9.0),(z+.6,9.0),(z+.6,6.3)],'mwood',30) for z in(26,33)]
for k in range(12):
    a=k*math.pi/6; z=26.6 if k%2 else 33.6; m=('xgreen','xred','glass','brassd','xblue')[k%5]; s.lathe((BX+7.8*math.cos(a),-1.6+7.8*math.sin(a),z),[(0,0),(.95,0),(1.0,3.0),(.38,4.2),(.36,5.4),(0,5.5)],m,None,14)
[s.lathe((BX+10.2*math.cos(a),-1.6+10.2*math.sin(a),20.7),[(0,0),(.8,0),(.14,.3),(.14,2),(1.0,2.8),(1.1,4.0),(1.0,4.0),(0,2.6)],'glass',None,14) for a in(1.2,1.5,2.0,3.4,3.7)]
signbox(s,(BX,-1.6,46),13,8.6,math.pi/2,'buffet',back=True); [s.cyl((BX+q*5,-1.6,56),.2,12,'brassd','Z',None,6,0) for q in(1,-1)]
s.box((x1-3,-10,24),(5,46,48),'panel2','prop',.5); face(s,(x1-5.7,-10,38),20,28.6,math.pi,'menu'); B_((x1-5.8,18,24),(1,18,44),'panel2','prop',.4); signbox(s,(x1-6.4,18,48.5),22,4.3,math.pi,'owlname',back=False)
face(s,(GX+3.7,1,33),14,19.4,0,'po1'); B_((GX+3.3,1,33),(.5,15.6,21),'brassd',None,.2)
# lamps: a row of small ones that never go out, the big ones for when the guard comes through
for x in(-270,-206,-142,-78,-28): s.box((x,28.5,61.0),(9,4,1.0),'coved',None,.4,lm='none'); light('AREA',(x,28.5,59.6),2000,(1,.74,.46),6,(x,28.5,0))
for x in(40,100,160,220,280): s.box((x,8,61.0),(10,5,1.0),'coved',None,.4,lm='none'); light('AREA',(x,8,59.6),3000,(1,.76,.5),7,(x,8,0))
for x,y in((-46,-20),(-120,-22),(-196,-22),(-284,2)): s.box((x,y,60.0),(6,6,1.0),'nlamp',None,.4,lm='none'); light('AREA',(x,y,58.6),2300,(.58,.74,1.),6,(x,y,0))
light('POINT',(-133,-40,31),420,(1,.72,.45),.8); s.lathe((-133,-42.4,29),[(0,0),(1.6,.2),(2.2,2.6),(1.2,4.2),(0,4.4)],'tlamp',None,18,'none'); s.glow((-133,-41,31),'#ffb070',1.,.7)
light('AREA',(BX+6,-16,50),2600,(1,.72,.44),8,(BX+8,-18,10)); light('AREA',(-160,26,52),500,(1,.8,.6),4,(-160,28,0)); light('POINT',(0,-24,40),700,(1,.5,.35),1.5); light('POINT',(0,26,40),900,(1,.62,.4),1.5)
[s.box((0,y,47.4),(6,2.4,1.6),'redb',None,.4,lm='none') for y in PL]
moon(s,None,(.35,-.80,-.52),1.5,(.50,.66,1.)); [light('AREA',(x,60,54),5200,(.42,.56,1.),30,(x,20,0)) for x in(-250,-130,40,160,280)]; [light('AREA',(x,-62,50),3600,(.42,.56,1.),26,(x,-20,8)) for x in(-180,-50,120,220)]
for y_ in PL: light('POINT',(0,y_,30),3200,(1,.80,.55),2)      # one lamp over each gangway
for o in list(D.objects):      # a carriage at night, but one in which you see where you are going
    if o.type=='LIGHT' and o.data.type!='SUN': o.data.energy*=3.1
s.hall+=[light('AREA',(x,y,58.6),15000,(1,.88,.70),12,(x,y,0)) for x,y in((-230,28),(-120,28),(-50,28),(-46,-24),(-150,-22),(-285,0),(60,6),(150,6),(240,6))]; s.meta['door']=[-14,20,-30]
# ---- loose things
line(s,'domino',.02,.06,7,-10.4); line(s,'coin',.10,.118,4,-10.2); line(s,'cork',.222,.245,5,-11); line(s,'marble',.66,.685,4,10.4)
# ==== everything from here on goes by outside
add_=s.add; mat_=s.mat; Lp=320.; h0=-Lp/2
def mvm(m):
    n='mv_'+m
    if n not in MATS:
        MATS[n]=dict(MATS[m])
        if m in s.bm: q=s.bm[m].copy(); q['k']=n; s.bm[n]=q
    return n
s.add=lambda o,m,col=None,lm='near',colmesh=None:add_(o,mvm(m) if m else m,None,lm); s.mat=lambda k:mat_(k if k.startswith('mv_') else mvm(k)); G0=-34.
gr=lambda a,b,m,z=G0,n=12:s.sheet(*np.meshgrid(np.linspace(h0,-h0,24),np.linspace(a,b,n),indexing='ij'),np.full((24,n),z),m,None,'far')
gr(-66,170,'ballast'); gr(170,620,'field'); gr(-560,-66,'field')
for yc in(0,118):
    for x in np.arange(h0+10,-h0,20): s.box((x,yc,G0+1.2),(8,76,2.4),'sleeperw',None,.3,lm='far')
    for q in(-25,25): s.box((0,yc+q,G0+4),(Lp,2.0,3.2),'rail',None,0,lm='far')
def hill(yc,sg,hh,ph):
    X,D_=np.meshgrid(np.linspace(h0,-h0,40),np.linspace(0,1,8),indexing='ij'); w=2*math.pi/Lp; Z=G0+hh*(1+.32*np.sin(X*w+ph)+.20*np.sin(3*X*w+ph*2)+.07*np.sin(7*X*w))*np.sin(D_*math.pi/2); Y=yc+sg*D_*150; s.sheet(X if sg>0 else X[::-1],Y if sg>0 else Y[::-1],Z if sg>0 else Z[::-1],'hills',None,'far')
hill(460,1,95,.4); hill(-420,-1,85,1.7)
def tree(x,y,k,z=G0): s.lathe((x,y,z),[(0,0),(2.4*k,0),(1.6*k,14*k),(0,14*k)],'sleeperw',None,8,'far'); [s.lathe((x,y,z+(12+q*15)*k),[(0,0),((17-4*q)*k,0),(0,26*k)][::1],'treed',None,9,'far') for q in range(3)]
for x,y,k in((-120,236,1.2),(-84,262,1.5),(-20,300,1.3),(66,232,1.1),(110,280,1.6),(150,330,1.4),(-140,-150,1.2),(-60,-190,1.5),(20,-140,1.1),(96,-210,1.4),(134,-150,1.2)): tree(x,y,k)
def hut(x,y,w,d,h,sg):
    s.box((x,y,G0+h/2),(w,d,h),'house',None,0,lm='far'); o=mesh('rf',[(x-w/2-4,y-d/2-5,G0+h),(x+w/2+4,y-d/2-5,G0+h),(x+w/2+4,y+d/2+5,G0+h),(x-w/2-4,y+d/2+5,G0+h),(x-w/2-4,y,G0+h+d*.42),(x+w/2+4,y,G0+h+d*.42)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],None,False); s.add(o,'roofh',None,'far')
    for k in range(int(w//24)):
        if (k*7+int(x))%5!=0: s.box((x-w/2+14+k*24,y-sg*(d/2+.3),G0+h*.56),(9,.6,13),'winlit',None,0,lm='none')
hut(20,352,86,56,48,1); hut(-96,420,60,50,42,1); hut(-30,-270,74,50,46,-1)
for y in(66,-60):      # the poles, and what hangs between them
    s.box((-120,y,G0+52),(3,3,104),'iron',None,.3,lm='far'); s.box((-120,y-(8 if y>0 else -8),G0+92),(2,22,2),'iron',None,.2,lm='far'); [s.tube([(h0+Lp*t,y-(8 if y>0 else -8)+q*7,G0+94-9*4*((t-.125)%1)*(1-(t-.125)%1)) for t in np.linspace(0,1,17)],.4,'iron',False,None,4,'far') for q in(-1,1)]
s.add=add_; s.mat=mat_
# the night around it all
sk=emis('night','#24365e',.5); sk['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#24365e',rough=1,metal=0,scale=60,avg='#24365e',emit=.5); s.bm['nightsky']=sk; dome=mesh('dome',*grid(np.array([[(1500*math.cos(a)*math.cos(b),1500*math.sin(a)*math.cos(b),1500*math.sin(b)-60) for b in np.linspace(-.08,math.pi/2,9)] for a in np.linspace(0,2*math.pi,29)])),None,True); dome.data.flip_normals(); dome.visible_shadow=False; s.add(dome,'nightsky',None,'none')
s.meta.update(title='Night train',far=2200,scroll=Lp,pace=190,moonDir=[.35,-.52,.80],key=[-306,2.2,-37.5],reach=30)
s.meta['mach']=dict(k='nighttrain',P=5.2,plates=[dict(z=-y,w=8.6,a=4.6) for y in PL],gx=GX,door=dict(x=DX,z0=9.,z1=37.,go=19.,h=41.),trolley=dict(z=-21.,x0=62.,x1=168.,P=17.),oranges=[dict(x=-146.,z=-28.5,a=9.),dict(x=-88.,z=-28.5,a=9.5),dict(x=-96.,z=-28.5,a=8.5)],lamps=[[x,57,-8] for x in(70,130,190)],win=[34.,52.],low=-6)
if __name__=='__main__': main(s,(120,4,24),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
