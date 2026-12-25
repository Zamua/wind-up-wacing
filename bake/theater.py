# THE MOONLIGHT, a picture palace at night. x runs from the projection booth (-) down the rows to the stage and the screen (+); the ramp back up lies behind the -y wall.
from nightkit import *
M('brass','plain','#d9a63a',.34,.7)      # less of a mirror than elsewhere: in the dark a mirror is black
s=Room('theater',(-318,248,-170,122,134)); A=s.ART; r=s.rng
s.meta.update(zs=[2,9,20,34,50,62,76,100])
BX=-200.; TZ=54.; RN=8; RI=TZ/RN; TR=27.5; E0=-146.; ST=7.; SX=146.; SCX=206.; SCW,SCH,SCZ=160.,68.,11.; BZ=66.; CY=-146.; PX,PY,PR,RHO=-262.,-123.5,32.,22.5; AY=-99.; PD=.6
def tread(x): return TZ if x<E0 else max(0.,TZ-RI*(math.floor((x-E0)/TR)+1))
RAMP=[(196,7),(168,11.5),(148,11.5),(104,20.5),(84,20.5),(40,29.5),(20,29.5),(-24,38.5),(-44,38.5),(-88,47.5),(-108,47.5),(-156,58),(-172,58),(-204,BZ)]      # the way up: slopes and landings
rz_=lambda x:float(np.interp(-x,[-a for a,b in RAMP],[b for a,b in RAMP]))
WAVE=[(168,-146),(140,-141.5),(104,-150.5),(68,-141.5),(32,-150.5),(-4,-141.5),(-40,-150.5),(-76,-141.5),(-112,-150.5),(-148,-143),(-180,-146)]
pl=lambda a:(PX+RHO*math.cos(math.radians(a)),PY+RHO*math.sin(math.radians(a)))
run=[(163,-18,ST,18,'ttape'),(163.4,24,ST,18,'ttape'),(162,66,ST,17,'ttape'),(169.5,93,ST,16,'ttape'),(194,105.4,ST,16,'ttape'),(218.6,93,ST,16,'ttape'),(226,66,ST,16,'ttape'),(226.4,16,ST,16,'ttape'),(226,-40,ST,16,'ttape'),(226,-96,ST,17,'ttape'),(223.4,-120,ST,17,'ttape'),(212,-138,ST,17,'ttape'),(192,-146,ST,17,'ttape')]
def wy_(x):      # it swings from side to side on the way up
    for (a,p),(b,q) in zip(WAVE[:-1],WAVE[1:]):
        if a>=x>=b: k=(a-x)/(a-b); return p+(q-p)*k*k*(3-2*k)
RX=[168,148,126,104,84,62,40,20,-2,-24,-44,-66,-88,-108,-132,-156,-172,-188]
run+=[(x,wy_(x) if x>=-180 else CY,rz_(x),17,'ttape') for x in RX]+[(-207,CY,BZ,16,'ttape'),(-240,CY,BZ+PD*.5,15,'ramp')]+[(*pl(a),BZ+PD,15,'ramp') for a in(262,225,180,135,98)]
run+=[(-238,-100.6,BZ+PD*.4,16,'ttape'),(-218,-99.6,BZ,17,'ttape'),(-201.4,AY,BZ,18,'air'),(-168,AY,TZ+.05,20,'ramp')]+[q for k in range(RN) for q in((E0+k*TR-.6,AY,TZ-RI*k+.05,21,'air'),(E0+k*TR+3.4,AY,TZ-RI*(k+1)+.05,21,'ramp'))]+[(62,AY,0,19,'tape'),(94,-100,0,18,'tape'),(116,-99,.07,17,'ramp'),(141,-95.6,ST-.02,18,'ramp'),(SX+1,-93.2,ST+.05,18,'ramp'),(156.6,-83,ST+.05,18,'ttape'),(159.8,-73,ST,18,'ttape')]
s.course([run]); s.over=[]; s.build('plasticb',(55,38,948)); s.startline('near')
_q=sorted((s.P[i][0],s.P[i][2]) for i in range(len(s.P)) if -204<=s.P[i][0]<=196 and s.P[i][1]<-128); _x=[a for a,b in _q]; _z=[b for a,b in _q]; rz_=lambda x:float(np.interp(x,_x,_z))      # the carpet lies exactly where the course runs
# ---- what carries the course
def slab(x0,x1,y0,y1,z,m,col,lm='near',t=2.): return s.box(((x0+x1)/2,(y0+y1)/2,z-t/2),(x1-x0,y1-y0,t),m,col,0,lm=lm)
slab(BX,E0,-120,120,TZ,'cinecarpet','rug',t=TZ)
for k in range(1,RN): slab(E0+(k-1)*TR,E0+k*TR,-120,120,TZ-RI*k,'cinecarpet','rug',t=TZ-RI*k)
slab(SX,246,-120,120,ST,'stagew','wood',t=ST)
idx=[i for i in range(len(s.P)) if 112<s.P[i][0]<SX+9 and s.P[i][1]<-82 and s.P[i][2]<ST+.2]; s.sweep(idx,lambda w:[(-w/2-1.4,0),(w/2+1.4,0),(w/2+1.4,-.5),(-w/2-1.4,-.5)],'ply','wood')
XS=[-204]+list(range(-200,197,6))+[204,246]
s.add(mesh('rp',[(x,y,rz_(x)) for x in XS for y in(-168,-146,-124)],[(i*3+j,i*3+3+j,i*3+4+j,i*3+1+j) for i in range(len(XS)-1) for j in(0,1)],None,True),'cinecarpet','rug')      # the ramp behind the wall
slab(-316,-204,-168,60,BZ,'booth','wood',t=3)
s.cyl((PX,PY,BZ+PD/2),PR,PD,'satin','Z','wood',72,0); 
for q in range(48): a,b=(q/48*2*math.pi,(q+1)/48*2*math.pi); o=mesh('sk',[(PX+(PR+3)*math.cos(a),PY+(PR+3)*math.sin(a),BZ),(PX+(PR+3)*math.cos(b),PY+(PR+3)*math.sin(b),BZ),(PX+PR*math.cos(b),PY+PR*math.sin(b),BZ+PD),(PX+PR*math.cos(a),PY+PR*math.sin(a),BZ+PD)],[(0,1,2,3)],None,False); s.add(o,None,'wood','phys')
# ---- lamps
for n,c,e,m in(('step','#ffb765',5,5),('sconw','#ffd7a0',6,5.5),('bulbw','#ffd9a0',9,8),('exitg','#28e07a',4,4),('starw','#cfe0ff',3,3),('foot','#ffdf9e',7,7),('ghost','#fff0d2',11,10),('boothw','#ffd08a',7,7),('lampred','#ff3a2a',4,4)): lamp(s,n,c,e,m)
# ---- walls: plush panels between golden pilasters
H=134.; WY=(-116.,-84.)      # the opening the course flies out of
def wall(c,d,m='wallp',col='prop',lm='far'): return s.box(c,d,m,col,0,lm=lm)
wall((-202,(WY[1]+122)/2,(TZ+H)/2),(4,122-WY[1],H-TZ)); wall((-202,(WY[0]-124)/2,(TZ+H)/2),(4,WY[0]+124,H-TZ)); wall((-202,(WY[0]+WY[1])/2,(BZ+TZ-4)/2-.2),(4,WY[1]-WY[0],BZ-TZ+3.6),'wallp'); wall((-202,(WY[0]+WY[1])/2,(H+99)/2),(4,WY[1]-WY[0],H-99))
wall((3.5,-120.9,H/2),(407,1.8,H)); wall((3.5,-123.1,H/2),(407,1.8,H),'corrw'); wall((243.5,-122,H/2),(7,4,H)); wall((223.5,-122,(H+44)/2),(33,4,H-44)); slab(207,246,-126,-119,ST,'stagew','wood',t=ST); wall((3,122,H/2),(490,4,H)); wall((248,0,H/2),(4,340,H),'brick'); wall((21,-170,H/2),(458,4,H),'corrw'); wall((-260,-170,H/2),(116,4,H),'boothwall'); wall((-318,-54,H/2),(4,232,H),'boothwall'); wall((-260,62,H/2),(116,4,H),'boothwall'); s.box((-204.6,-31,(BZ+H)/2),(1.2,186-62+62,H-BZ),'boothwall',None,0,lm='far') if 0 else None
s.sheet(*np.meshgrid(np.linspace(E0+7*TR,SX,24),np.linspace(-120,120,24),indexing='ij'),np.zeros((24,24)),'hallfloor',None,'floor'); s.box((95,0,-1.5),(104,244,3),None,'tile',0,lm='phys')
s.box((24,0,H+1),(456,248,2),'sky_',None,0,lm='far'); s.box((-262,-54,H+1),(116,232,2),'boothwall',None,0,lm='far')
o=mesh('cc',[(-204,-168,126),(246,-168,58),(246,-124,58),(-204,-124,126)],[(3,2,1,0)],None,False); s.add(o,'corrw',None,'far')
q=random.Random(12)
for k in range(150): x,y=q.uniform(-196,140),q.uniform(-116,116); s.box((x,y,H-.2),(q.choice((.5,.5,.7,1.)),)*2+(.3,),'starw',None,0,(0,0,.78),'none')
zf=lambda x:tread(x) if x<E0+8*TR else 0.
def pilaster(x,y,sg,z0,z1):
    s.box((x,y-sg*1.4,(z0+z1)/2),(9,2.8,z1-z0),'cream2',None,.4); [s.box((x+a,y-sg*3.0,(z0+z1)/2+1),(1.2,.8,z1-z0-12),'gold2',None,.2) for a in(-2.6,0,2.6)]
    for z,w,d in((z0+2.5,11,4.2),(z1-2,11.4,4.6),(z1-6,10,3.6)): s.box((x,y-sg*d/2,z),(w,d,3 if z!=z1-6 else 1.4),'gold2',None,.5)
def sconce(x,y,sg,z,e=1500):     # a fan of frosted glass on the wall
    P=[(x,y-sg*2.2,z)]+[(x+9*math.sin(a)*(1 if abs(a)<.99 else .8),y-sg*(3.6),z+11*math.cos(a)) for a in np.linspace(-1.,1.,13)]; o=mesh('fan',P,[(0,i+1,i+2) if sg>0 else (0,i+2,i+1) for i in range(12)],None,False); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.5; md.offset=0; s.add(o,'sconw',None,'none')
    for a in np.linspace(-1.,1.,7): s.tube([(x,y-sg*2.6,z),(x+9.4*math.sin(a),y-sg*4.0,z+11.4*math.cos(a))],.22,'gold2',False,None,4)
    s.lathe((x,y-sg*1.6,z-1.2),[(0,-3),(1.4,-2),(2.6,.4),(2.9,1.6),(0,1.6)],'gold2',None,20); light('AREA',(x,y-sg*6,z+7),e,(1.,.72,.42),9,(x,y-sg*40,z+16)); s.glow((x,y-sg*4,z+5),'#ffc98a',1.6,.6)
for sg in(1,-1):
    for k,x in enumerate((-172,-104.7,-49.7,5.3,60,118)):
        z0=zf(x); pilaster(x,sg*120,sg,z0,H-8)
        if k<5: sconce(x+27.5,sg*120,sg,zf(x+27.5)+44,2700)
    s.box((-27,sg*119,H-4),(346,3.4,8),'gold2',None,1.,lm='far'); s.box((-27,sg*119.4,H-10),(346,1.8,2),'cream2',None,.4,lm='far')
    for k in range(0,9): x0=(BX+1 if k==0 else E0+(k-1)*TR); x1=(SX if k==8 else E0+k*TR); z=TZ-RI*k; s.box(((x0+x1)/2,sg*119.4,z+4),(x1-x0,1.2,8),'walnut','prop',.2); s.box(((x0+x1)/2,sg*119.3,z+8.3),(x1-x0,1.7,.8),'gold2',None,.2)
s.box((BX+.8,20,TZ+4),(1.4,198,8),'walnut',None,.2); s.box((BX+.8,20,TZ+8.3),(1.9,198,.8),'gold2',None,.2)
# little lights in the edge of every step
for k in range(RN):
    x,z=E0+k*TR,TZ-RI*k
    for y0,y1 in((-119,-78),(78,119)): s.box((x-.1,(y0+y1)/2,z-.42),(.9,y1-y0,.9),'brass',None,.15); s.box((x+.42,(y0+y1)/2,z-1.0),(.35,y1-y0-2,.42),'step',None,0,lm='none'); light('AREA',(x+1.2,(y0+y1)/2,z-1.2),520,(1.,.66,.34),26,(x+14,(y0+y1)/2,z-RI),shape='RECTANGLE',size_y=1.2) if 1 else None
# ---- the seats
def chair(x,y,z,open_=False):
    s.box((x,y,z+20),(3.4,16.4,21),'velvet',None,1.5,(0,-.16,0),seg=3); s.box((x-1.9,y,z+19),(.8,15.4,19),'walnut',None,.3,(0,-.16,0))
    if open_: s.box((x+9.4,y,z+13.4),(14.5,15.4,3.6),'velvet',None,1.4,(0,.05,0),seg=3)
    else: s.box((x+4.6,y,z+18.6),(3.4,15.4,14),'velvet',None,1.3,(0,-.12,0),seg=3); s.box((x+6.5,y,z+18.4),(.5,14.4,12.6),'walnut',None,.2,(0,-.12,0))
def armrest(x,y,z,end=0):
    s.box((x+7,y,z+22.4),(13,1.9,1.5),'walnut',None,.5); s.box((x+4,y,z+11),(8.4,1.0,21.6),'iron',None,.3); s.box((x+4,y,z+.5),(11,2.6,1),'iron',None,.3)
    if end: s.box((x+4.6,y-end*.9,z+13),(12.6,1.2,23),'cream2',None,.6); s.box((x+4.6,y-end*1.7,z+13),(10.4,.6,20),'gold2',None,.4); s.artbox((x+4.6,y-end*2.05,z+19),(6,.3,6),{'-y' if end>0 else '+y':A['row'+'ABCDEFGH'[end_k]]},'gold2',None,(0,0,0),0,gloss='artn'); s.box((x+4.6,y-end*2.2,z+5.4),(4.4,.5,1.6),'step',None,.1,lm='none')
OPEN={(1,3),(3,1),(3,2),(4,6),(6,4),(7,2),(5,0)}
for k in range(1,RN+1):
    end_k=k-1; x=E0+(k-1)*TR+5.2+(1.5 if k==8 else 0); z=TZ-RI*k
    for j in range(8): chair(x,-63+18*j,z,(k-1,j) in OPEN)
    for j in range(9): armrest(x,-72+18*j,z,1 if j==0 else -1 if j==8 else 0)
    s.box((x+4,0,z+15),(12,149,30),None,'cloth',0,lm='phys')
gablecat(s,6.3,-63,TZ-RI*6+15.0,2.6,'cat',.92)
# ---- the stage and what frames it
for sg in(1,-1):
    y=sg*113; 
    if sg>0: 
        for a,w in((0,14),(3,11)): s.box((SX+6+a,sg*(120-w/2),(ST+H)/2),(5,w,H-ST),'cream2','prop' if a==0 else None,.6)
        [s.box((SX+3.2,sg*(109.4+q*3.4),ST+52),(1.2,1.4,84),'gold2',None,.3) for q in range(3)]
s.box((SX+6,0,H-13),(6,240,26),'cream2',None,.8); [s.box((SX+2.7,0,H-23+q*5),(1.4,238,1.6),'gold2',None,.4) for q in range(4)]
for q in range(15): a=(q-7)/7*1.25; s.tube([(SX+2.4,0,H-24),(SX+1.8,26*math.sin(a),H-24+22*math.cos(a))],.55,'gold2',False,None,5)
s.lathe((SX+2.2,0,H-24),[(0,-1),(5,-1),(6.4,0),(5,1.2),(0,1.6)],'gold2',None,30).rotation_euler=(0,-math.pi/2,0)
s.box((SX-.2,0,ST-.6),(1.6,238,1.2),'gold2',None,.3); s.box((SX-.35,0,(ST-1.4)/2),(.7,240,ST-1.4),'walnut',None,0)
FT=[-48,0,48]
for y in range(-72,73,12):
    big=y in FT; R=2.5 if big else 1.5; s.lathe((SX+3.0,y,ST),[(R*.9,0),(R,.3),(R*.5,.5),(0,.5)],'brass',None,22)
    a=np.linspace(math.pi/2,3*math.pi/2,15); h=np.linspace(0,1,7); A_,H_=np.meshgrid(a,h,indexing='ij'); rr=R*np.sqrt(np.clip(1-H_**2*.92,0,1)); v,f=grid(np.stack([SX+3.0+rr*np.cos(A_),y+rr*np.sin(A_),ST+.4+H_*R*1.35],-1)); o=mesh('shell',v,f,None,True); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.22; s.add(o,'brass',None); s.lathe((SX+3.1,y,ST+.5),[(0,0),(.5*R/2,.1),(.62*R/2,.7*R/2),(.4*R/2,1.25*R/2),(0,1.4*R/2)],'foot',None,12,'none')
    if big: light('POINT',(SX+3.6,y,ST+1.4),1500,(1.,.80,.50),.7); s.glow((SX+3.2,y,ST+1.3),'#ffd79a',1.0,.8)
    s.add(box('b',(SX+2.4,y,ST+1.6),(2.4,2*R,3.2),None,None,0),None,'prop','phys') if big else None
# a low brass rail keeps feet, and cars, off the lamps
s.tube([(SX+.5,-80.4,ST),(SX+.6,-79.8,ST+1.2),(SX+.9,-78.8,ST+1.6),(SX+2.6,-72,ST+1.6),(SX+4.6,-64,ST+1.6),(SX+5.8,-56,ST+1.6)]+[(SX+6.2,y,ST+1.6) for y in range(-48,97,12)]+[(SX+6.2,99.6,ST+1.6),(SX+6.2,100.6,ST+1.2),(SX+6.2,101.4,ST)],.3,'brass',False,None,10); [s.cyl((SX+6.2,y,ST+.8),.2,1.6,'brass','Z',None,8,0) for y in range(-42,97,12)]; [s.cyl((SX+a,y,ST+.8),.2,1.6,'brass','Z',None,8,0) for a,y in((2.6,-72),(5.4,-59))]
s.box((SX+6.2,26,ST+1.3),(.7,150.8,2.6),None,'plastic',0,lm='phys'); [s.box(((a+c)/2,(b+d)/2,ST+1.3),(math.hypot(c-a,d-b)+.3,.7,2.6),None,'plastic',0,(0,0,math.atan2(d-b,c-a)),lm='phys') for a,b,c,d in((SX+.6,-79.8,SX+2.6,-72),(SX+2.6,-72,SX+4.6,-64),(SX+4.6,-64,SX+5.8,-56),(SX+5.8,-56,SX+6.2,-48))]
# the screen: black cloth round it, the picture itself is drawn by src/gfx/night.js
s.box((SCX+.9,0,SCZ+SCH/2),(.8,SCW+10,SCH+10),'white',None,0,lm='occ'); 
for sg in(1,-1): s.box((SCX,sg*(SCW/2+2.6),SCZ+SCH/2),(1.4,5.2,SCH+10.4),'black','prop',.1); s.box((SCX+2.6,sg*(SCW/2+4),(ST+SCZ+SCH+8)/2),(2,2,SCH+16),'iron','prop',.2); s.tube([(SCX+3,sg*(SCW/2+4),SCZ+SCH*.8),(SCX+9,sg*(SCW/2-1),ST)],.8,'iron')
s.box((SCX,0,SCZ-2.6),(1.4,SCW,5.2),'black','prop',.1); s.box((SCX,0,SCZ+SCH+2.6),(1.4,SCW,5.2),'black',None,.1); s.box((SCX+2.6,0,SCZ+SCH+7),(2,SCW+16,2),'iron',None,.2); s.box((SCX+2.6,0,SCZ-4.4),(2,SCW+8,2),'iron','prop',.2); [s.box((SCX+2.6,y,(ST+SCZ-5)/2),(1.6,1.6,SCZ-5-ST),'iron','prop',.2) for y in(-54,-18,18,54)]
def drape(x,y,w,z0,z1,m='velvetd',seed=1,n=9,amp=2.2,gather=None):
    u=np.linspace(0,1,n*12+1); v=np.linspace(0,1,14); U_,V_=np.meshgrid(u,v,indexing='ij'); d=np.sin(U_*2*np.pi*n+seed+.6*np.sin(U_*9+seed))*(amp*(.55+.45*V_))+.5*np.sin(U_*37+seed)*V_; a=(U_-.5)*w
    if gather: q=np.exp(-((V_-gather[0])/.16)**2)*gather[1]; a=a*(1-q)+gather[2]*w*q
    s.sheet(x+d,y+a,z1+(z0-z1)*V_,m,None,'near',.3)
drape(SCX-5,101,34,ST+12.5,H-24,seed=2,n=8); drape(SCX-5,-101,38,ST+.2,H-24,seed=5,n=9,gather=(.72,.45,-.2)); s.tube([(SCX-8,-92,ST+30),(SCX-9.5,-104,ST+27.5),(SCX-6,-116,ST+31)],.8,'gold2')
s.add(box('b',(SCX-5,-103,ST+20),(6,28,40),None,None,0),None,'cloth','phys')
u=np.linspace(0,1,241); v=np.linspace(0,1,8); U_,V_=np.meshgrid(u,v,indexing='ij'); dr=11+5*np.abs(np.sin(U_*np.pi*7))**1.5; s.sheet(SCX-11+1.6*np.sin(U_*2*np.pi*56)*(.5+.5*V_),(U_-.5)*236,H-24-V_*dr,'velvet',None,'near',.3); s.tube([(SCX-11.6,(a-.5)*236,H-24-11-5*abs(math.sin(a*math.pi*7))**1.5) for a in np.linspace(0,1,141)],.55,'gold2',False,None,5)
# behind the screen: horns, ropes, sandbags and the lamp that never goes out
def horn(x,y,z):
    s.box((x,y,z+13),(15,22,26),'grease','prop',.4); s.box((x-7.7,y,z+8),(.5,18,13),'black',None,.2); s.box((x,y,z+27),(12,20,1.6),'ply','prop',.2)
    for a in range(4):
        for b in(0,1): yy=y-7.5+a*5; zz=z+29.5+b*4.6; s.add(mesh('hn',[(x-7,yy-2.3,zz-2),(x-7,yy+2.3,zz-2),(x-7,yy+2.3,zz+2),(x-7,yy-2.3,zz+2),(x+3,yy-.6,zz-.6),(x+3,yy+.6,zz-.6),(x+3,yy+.6,zz+.6),(x+3,yy-.6,zz+.6)],[(0,1,5,4)[::-1],(1,2,6,5)[::-1],(2,3,7,6)[::-1],(3,0,4,7)[::-1],(4,5,6,7)[::-1],(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,False),'gunm',None)
    s.box((x+4.5,y,z+32),(3,18,9),'gunm',None,.3); s.box((x,y,z+33),(14,20,11),None,'prop',0,lm='phys')
horn(213.6,46,ST) if 0 else None
HX=241
for y in(44,-30): s.box((HX,y,ST+15),(9,24,30),'grease','prop',.4); s.lathe((HX-4.7,y,ST+10),[(0,-.2),(3,-.1),(7.4,.9),(8,.2),(8.6,.2),(8.6,.8)],'black',None,32).rotation_euler=(0,-math.pi/2,0); s.box((HX-4.6,y,ST+24),(.6,18,7),'black',None,.3); [s.box((HX-5,y+a*4.4,ST+24),(.4,.5,6.4),'gunm',None,0) for a in(-1.5,-.5,.5,1.5)]
for y,z in((93,0),(76,0),(6,0)): s.lathe((HX+(1 if y>80 else -1),y,ST+z+2.3),[(0,-2.3),(2.2,-2.2),(3.1,-1.0),(3.0,1.6),(2.3,4.2),(.8,5.6),(.7,6.2),(1.5,7.3)],'canvas','prop',22,scale=(1,1.15,1))
for y,x in((86,243),(78,243),(10,243)): s.tube([(x,y,ST+34 if y>70 else ST),(x,y,H)],.34,'rope',False,None,6)
s.box((243,78,ST+34),(2,30,3),'pine','prop',.3); [s.lathe((241.4,66+a*6,ST+34),[(0,-4),(.7,-3.6),(.55,0),(.9,1.6),(.5,3.4),(0,3.6)],'pine',None,12) for a in range(5)]
GX,GY=212.6,22; s.lathe((GX,GY,ST),[(0,0),(2.9,0),(2.9,.8),(1,1.5),(.5,2.6),(.5,34),(.9,34.4),(.9,36)],'brass','prop',24); s.lathe((GX,GY,ST+36),[(0,0),(.9,.2),(1.9,2.2),(1.8,3.6),(0,5)],'ghost',None,20,'none'); [s.tube([(GX+2.6*math.cos(a)*math.sin(t),GY+2.6*math.sin(a)*math.sin(t),ST+38.4-3.2*math.cos(t)) for t in np.linspace(.25,math.pi-.1,9)],.12,'brass',False,None,4) for a in np.linspace(0,2*math.pi,7)[:-1]]; light('POINT',(GX,GY,ST+38.6),17000,(1.,.80,.52),1.6); s.glow((GX,GY,ST+38.6),'#ffe2b0',2.2,1.)
def bulkhead(x,y,z,rot,n):   # a caged lamp on the wall, n points into the room
    P=lambda a,b,d: (x+n[0]*d+(a if n[1] else 0),y+n[1]*d+(a if n[0] else 0),z+b)
    s.lathe((x,y,z),[(0,-.4),(3.9,-.4),(3.9,.9),(3.3,1.4),(0,1.4)],'gunm',None,24).rotation_euler=rot; s.lathe(P(0,0,1.3),[(2.7,0),(2.7,1.3),(2.1,2.7),(1.1,3.4),(0,3.6)],'ghost',None,22,'none').rotation_euler=rot
    for q in range(3): c,d=math.cos(q*math.pi/3),math.sin(q*math.pi/3); s.tube([P(3.2*c*math.cos(t),3.2*d*math.cos(t),1.2+4.*math.sin(t)) for t in np.linspace(0,math.pi,11)],.2,'gunm',False,None,5)
    light('POINT',P(0,-1,8.5),15000,(1.,.76,.46),1.8); s.glow(P(0,0,4),'#ffd9a0',2.0,.8)
bulkhead(229,120,ST+40,(math.pi/2,0,0),(0,-1)); bulkhead(246,-92,ST+44,(0,-math.pi/2,0),(-1,0))
s.box((241,-66,ST+8),(10,22,16),'pine','prop',.3); s.box((241.4,-66,ST+20.5),(8.6,16,9),'pine','prop',.3); [s.box((235.8,-66+a*7,ST+8),(.5,1.8,16),'ply',None,.1) for a in(-1,0,1)]
s.lathe((241,-90,ST),[(0,0),(3,0),(3.1,.3),(3.1,6),(2.9,6.2),(2.8,5.4),(0,5.4)],'xblue','prop',24)
light('AREA',(236,-90,92),26000,(.50,.66,1.),30,(222,-60,ST)); light('AREA',(236,60,92),24000,(.50,.66,1.),30,(222,30,ST)); light('AREA',(168,0,118),42000,(1.,.78,.52),70,(176,0,ST),shape='RECTANGLE',size_y=14); light('AREA',(-20,0,131),34000,(.55,.62,1.),220,(-20,0,0))
# ---- the floor in front: popcorn, cups, sweets, tickets
def tub(x,y,z,rz,lie=True):
    prof=[(5.4,0),(7.4,16),(7.8,16.2),(7.5,16.6),(7.0,16.2),(5.1,.6),(0,.6)]; m=(Matrix.Translation((x,y,z+6.6))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(math.pi/2-.12,4,'Y')@Matrix.Translation((0,0,-8))) if lie else Matrix.Translation((x,y,z))
    n=40; R=A['popc']; a=np.linspace(0,2*np.pi,n+1); h=np.linspace(0,1,6); A_,H_=np.meshgrid(a,h,indexing='ij'); rr=5.4+2*H_; v,f=grid(np.stack([rr*np.cos(A_),rr*np.sin(A_),16*H_],-1)); f=[q for q in f]; o=mesh('tub',v,f,None,True); uv=o.data.uv_layers.new(name='uv0')
    for li in o.data.loops: i,j=divmod(li.vertex_index,6); uv.data[li.index].uv=(R[0]+(2*i/n%1.0001)*R[2] if i<n else R[0]+R[2],R[1]+j/5*R[3])
    o.matrix_world=m; o.data.materials.append(s.mat('artng')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None)); q=s.lathe((0,0,0),prof[1:],'pagew',None,n); q.matrix_world=m; q=s.lathe((0,0,0),[(0,0),(5.4,0)],'pagew',None,n); q.matrix_world=m; q=s.cyl((0,0,8),6.6,16,None,'Z','paper',16,0,lm='phys'); q.matrix_world=m@Matrix.Translation((0,0,8))
tub(74,-66,0,-.55); tub(-120,70,TZ-RI*1,0,False) if 0 else None
def cup(x,y,z,rz,lie=True,k=1.):
    m=(Matrix.Translation((x,y,z+2.75*k))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(math.pi/2-.05,4,'Y')@Matrix.Translation((0,0,-4*k))) if lie else Matrix.Translation((x,y,z)); n=30; R=A['cupn']; a=np.linspace(0,2*np.pi,n+1); h=np.linspace(0,1,4); A_,H_=np.meshgrid(a,h,indexing='ij'); rr=(2.1+.7*H_)*k; v,f=grid(np.stack([rr*np.cos(A_),rr*np.sin(A_),8.4*k*H_],-1)); o=mesh('cup',v,f,None,True); uv=o.data.uv_layers.new(name='uv0')
    for li in o.data.loops: i,j=divmod(li.vertex_index,4); uv.data[li.index].uv=(R[0]+i/n*R[2],R[1]+j/3*R[3])
    o.matrix_world=m; o.data.materials.append(s.mat('artng')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None)); q=s.lathe((0,0,0),[(2.7*k,8.3*k),(3.05*k,8.4*k),(3.0*k,9*k),(2.6*k,9.1*k),(2.4*k,8.8*k),(0,8.8*k)],'pagew',None,n); q.matrix_world=m; q=s.lathe((0,0,0),[(0,0),(2.1*k,0)],'pagew',None,n); q.matrix_world=m; q=s.tube([(.3,0,8.8*k),(.6,0,12*k),(2.2*k,0,14*k)],.28,'pinr',False,None,8); q.matrix_world=m; q=s.cyl((0,0,0),2.6*k,9*k,None,'Z','paper',12,0,lm='phys'); q.matrix_world=m@Matrix.Translation((0,0,4.5*k))
cup(110,-70,0,2.4); cup(56,-62,0,1.1) if 0 else None; cup(-24,86,TZ-RI*5,0,False); cup(100,40,0,.4)
for q_,(x,y,z,k,rz,rx) in enumerate(((128,-66,0,0,.4,0),(98,-116.4,0,1,-.1,0),(60,84,0,2,.8,0),(-182,-60,TZ,3,.9,0),(-90,-84.6,TZ-RI*3,0,1.4,0),(118,10,0,3,-.6,0))): s.artbox((x,y,z+.95),(9.6,4.4,1.9),{'+z':A[f'candy{k}'],'-y':A[f'candy{k}'],'+y':A[f'candy{k}']},'page','paper',(rx,0,rz),.1,gloss='artng')
for x,y,z,rz in((84,-84.6,0,.3),(121,-86,0,1.2) if 0 else (134,-112,0,1.2),(70,-112,0,-.4),(-178,-114,TZ,.7),(30,-84,TZ-RI*7,1.9),(-60,-113,TZ-RI*4,.2),(104,60,0,.9)): s.decal((x,y,z+.06),(3.6,1.7),A['ticket'],rz,'near',gloss='artn')
# ways out, and a word about silence
for y,f in((-119.2,'+y'),(119.2,'-y')): s.box((96,y+(.9 if y>0 else -.9),62),(22,2,10),'gunm',None,.3); signplane(s,'exit',(96,y-(.2 if y>0 else -.2),62),21,9,f,'litn',.8); light('AREA',(96,y-(6 if y>0 else -6),60),900,(1.,.22,.14),14,(96,0,10))
s.box((96,120.4,25),(30,1.6,50),'walnut',None,.3); s.box((96,119.4,25),(1,.6,48),'gold2',None,.1); [s.box((96+a*2.6,119.0,24),(.8,1,8),'gold2',None,.3) for a in(1,-1)]
signplane(s,'quiet',(BX+.6,24,TZ+30),62,10.4,'+x','artn'); s.box((BX+.4,24,TZ+30),(.8,65,13),'gold2',None,.2)
s.box((SX+1.6,-114.5,ST+17),(3,11,34),'cream2','prop',.5)
# ---- the ramp behind the wall
for k,x in enumerate((150,94,38,-18,-74,-130)):
    z=rz_(x)+24; f=k%5; s.box((x,-167.4,z),(27,1.6,38),'gold2',None,.5); s.artbox((x,-166.6,z),(24,.8,35),{'+y':A[f'film{f}']},'black',None,(0,0,0),0,gloss='litn'); light('AREA',(x,-163.5,z),2100,((1.,.72,.5),(.55,.75,1.),(1.,.6,.65),(.75,1.,.8),(1.,.85,.55))[f],24,(x,-130,z-20))
    for a in range(-6,7): s.box((x+a*2.1,-166.4,z+19.25),(.7,.7,.7),'bulbw',None,.2,lm='none')
for x0,x1 in zip(XS[:-1],XS[1:]):
    for y,sg in((-124,-1),(-168,1)):
        za,zb=rz_(x0),rz_(x1); yy=y+sg*.6; s.add(mesh('wn',[(x0,yy,za-.2),(x1,yy,zb-.2),(x1,yy,zb+7),(x0,yy,za+7)],[(0,1,2,3)[::-sg]],None,False),'walnut',None); s.tube([(x0,yy+sg*.2,za+7.2),(x1,yy+sg*.2,zb+7.2)],.55,'gold2',False,None,6)
def post(x,y,z): s.lathe((x,y,z),[(0,0),(3,0),(3,.6),(1,1.4),(.75,2.6),(.75,17),(1.2,17.4),(1.2,18.4),(1.7,19.4),(1.2,20.8),(0,21.2)],'brass',None,22); s.cyl((x,y,z+9),1.8,18,None,'Z','prop',10,0,lm='phys')
def ropeline(P):
    for p in P: post(*p)
    for a,b in zip(P[:-1],P[1:]): t=np.linspace(0,1,17); s.tube([(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,a[2]+17.8+(b[2]-a[2])*u-5.4*4*u*(1-u)) for u in t],.75,'velvrope',False,None,7)
for x,side in((140,1),(104,-1),(68,1),(32,-1),(-4,1),(-40,-1),(-76,1),(-112,-1)):
    y=-127.6 if side<0 else -164.4; ropeline([(x+a,y,rz_(x+a)) for a in(-9,9)])
for k,x in enumerate((172,116,60,4,-52,-108,-164)): z=rz_(x)+33; sconce(x,-124,1,z,1500)
# ---- the projection booth
s.meta['platter']=[PX,PY,PR,BZ+PD]
s.cyl((PX,PY,BZ+PD+2.3),11,4.6,None,'Z','prop',28,0,lm='phys')
s.lathe((PX,PY,BZ),[(PR+.9,0),(PR+.9,.45),(PR+.1,.62)],'brass',None,96)
s.box((-207,-166,BZ+20),(4,3,40),'walnut','prop',.3); s.box((-207,-126,BZ+20),(4,3,40),'walnut','prop',.3) if 0 else None
def projector(x,y,z):
    s.box((x,y,z+8),(16,14,16),'grease','prop',.6); s.lathe((x-2,y,z+16),[(5,0),(4,3),(3,4),(3,10),(5,11)],'gunm',None,28); s.box((x-9,y,z+35),(24,15,18),'machine','prop',1.2); s.box((x-9,y,z+45),(15,8,3),'gunm',None,.6); s.cyl((x-9,y,z+51),3,12,'gunm','Z',None,24,.2); [s.box((x-9+a*2.2,y-7.7,z+35),(.9,.6,11),'black',None,.1) for a in range(-4,5)]
    s.box((x+9,y,z+34),(14,10,20),'gunm','prop',.8); s.cyl((x+20,y,z+32),3.2,9,'brass','X',None,30,.2); s.cyl((x+24.6,y,z+32),3.7,1.6,'gunm','X',None,30,.2); s.cyl((x+25.5,y,z+32),2.7,.3,'bulbw','X',None,24,0,lm='none'); s.box((x+9,y-5.4,z+36),(9,.8,12),'grease',None,.3); [s.cyl((x+7+a*3,y-6.2,z+32+b*7),1.2,1.2,'chrome','Y',None,18,.1) for a in(0,1) for b in(0,1)]
    for sx,zz in((2,62),):
        for yy in(-1.4,1.4): s.cyl((x+sx+5,y+yy,z+zz-3),12.5,.35,'satin','Y',None,56,0)
        s.cyl((x+sx+5,y,z+zz-3),9.6,2.2,'filmr','Y',None,48,0); s.box((x+sx+2,y,z+48),(4,3,12),'gunm',None,.4)
    s.box((x+16.2,y-3,z+38),(.6,1.6,1.6),'lampred',None,.2,lm='none')
projector(-232,0,BZ); s.box((-204.4,0,BZ+32),(1.6,20,18),'gunm',None,.4); s.box((-199.6,0,BZ+32),(1.2,18,16),'gold2',None,.4); s.box((-199.0,0,BZ+32),(.5,13,11),'black',None,.2); s.box((-198.6,0,BZ+32),(.3,9,7.4),'bulbw',None,0,lm='none')
s.box((-206.8,-81.5,BZ+16.5),(5,3,33),'walnut','prop',.3); s.box((-206.8,-118.5,BZ+16.5),(5,3,33),'walnut','prop',.3); s.box((-206.8,-100,BZ+34.4),(5,40,3),'walnut',None,.3); s.box((-199.4,-100,BZ+34),(1.4,38,2.6),'gold2',None,.3); [s.box((-199.4,-100+a*17.2,BZ+17),(1.4,2.6,33),'gold2',None,.3) for a in(1,-1)]
# the bench with the splicer, cans on shelves
s.box((-296,20,BZ+24),(34,72,2),'pine','prop',.4); [s.box((-296+a*14,20+b*33,BZ+11.5),(3,3,23),'pine','prop',.3) for a in(1,-1) for b in(1,-1)]; s.box((-312,20,BZ+56),(9,76,1.4),'pine','prop',.2); s.box((-312,20,BZ+40),(9,76,1.4),'pine','prop',.2) if 0 else None
def can(x,y,z,R=7,m='satin',flat=True): s.cyl((x,y,z+.95),R,1.9,m,'Z',None,40,.25); s.cyl((x,y,z+1.95),R*.92,.25,m,'Z',None,40,.08); s.box((x,y,z+2.1),(R*.9,R*.5,.06),'page',None,0,(0,0,(x*7+y)%3))
for q_ in range(5): can(-311.4+(q_%2)*.8,-8+0*q_,BZ+56.8+2.2*q_,7,('satin','duck','satin','pinr','satin')[q_])
for q_ in range(4): can(-311.2,10,BZ+56.8+2.2*q_,7.2,('gunm','satin','machine','satin')[q_])
for q_ in range(3): can(-311.6,46,BZ+56.8+2.2*q_,6.8)
for q_ in range(6): can(-300+(q_%3)*.6,49,BZ+25.1+2.2*q_,7,('satin','machine','satin','satin','duck','satin')[q_])
s.cyl((-300,49,BZ+31),7,13,None,'Z','prop',16,0,lm='phys'); s.box((-292,16,BZ+26.2),(12,22,2.4),'machine',None,.4); [s.cyl((-292,16+a*8,BZ+27.6),4.6,.5,'satin','Z',None,32,.05) for a in(1,-1)]; [s.cyl((-292,16+a*8,BZ+28.4),3,1.2,'filmr','Z',None,30,.05) for a in(1,-1)]
s.lathe((-304,-6,BZ+25),[(0,0),(3.4,0),(3.4,.6),(.7,1.2),(.6,14)],'brass',None,24); s.cyl((-300,-6,BZ+41),3.2,14,'xgreen','Y',None,28,.6); s.cyl((-300,-6,BZ+38.4),2.2,11,'boothw','Y',None,16,0,lm='none'); light('AREA',(-300,-6,BZ+37),9000,(1.,.76,.44),12,(-296,-4,BZ)); s.glow((-300,-6,BZ+38),'#ffd08a',1.6,.8)
s.lathe((-262,-20,BZ),[(0,0),(6,0),(6,.6),(1,1.2),(1,15),(7,15.4),(7.4,16.4),(7,17.4),(0,17.6)],'walnut','prop',30)
signplane(s,'staffn',(-316,-30,BZ+44),30,5,'+x','artn'); signplane(s,'notep',(-315.6,-62,BZ+36),22,14.4,'+x'); signplane(s,'marq',(-315.8,-120,BZ+44),57,13,'+x','litn'); light('AREA',(-306,-120,BZ+44),6500,(1.,.74,.42),40,(PX,PY,BZ)); wallpic(s,'film2',(-262,59.7,BZ+38),17,25,'-y','artn'); wallpic(s,'film4',(-236,59.7,BZ+38),17,25,'-y','artn')
for x,y in((PX,-60),(-240,-140)): s.tube([(x,y,H),(x,y,BZ+50)],.2,'black',False,None,5); s.lathe((x,y,BZ+44),[(6.4,0),(5.8,1.6),(2,4.4),(1,6)],'xgreen',None,30); s.lathe((x,y,BZ+44),[(0,1.2),(1.6,1.6),(1.5,3.6)],'boothw',None,18,'none'); light('POINT',(x,y,BZ+42),19000,(1.,.74,.42),2.); s.glow((x,y,BZ+44.4),'#ffd08a',1.8,.8)
for x,y,n in((-229.6,-161.4,6),(-300,-160,9),(-222,40,8),(-212,-60,5)):
    for q_ in range(n): can(x+math.sin(q_*2.3)*.4,y+math.cos(q_*1.7)*.4,BZ+2.2*q_,7.4,('satin','gunm','satin','machine','satin','duck')[(q_+n)%6])
    s.cyl((x,y,BZ+n*1.1),7.6,n*2.2,None,'Z','prop',18,0,lm='phys')
# ---- what lies about
for k,(x,y,z,rz) in enumerate(((213.5,-52,ST,.6),(-22,-84.8,rz0(-22) if 0 else tread(-22),1.4))): s.prop('sock',x,y,z,rz,c=k)
for x,y,z in((118,-78,0),(88,-86,0),(104,-20,0),(66,-114,0),(172,40,ST),(216,60,ST),(-100,-112,tread(-100)),(-60,-88,tread(-60)),(-226,-80,BZ),(-250,-70,BZ)): s.prop('coin',x,y,z,x%3)
# ---- the picture lights the hall
s.hall+=[light('AREA',(SCX-1.2,0,SCZ+SCH/2),90000,(1.,1.,1.),SCW,(0,0,SCZ+SCH/2-14),shape='RECTANGLE',size_y=SCH),light('AREA',(SCX+2.2,0,SCZ+SCH/2),15000,(1.,1.,1.),SCW,(300,0,SCZ+SCH/2),shape='RECTANGLE',size_y=SCH)]
s.meta['screen']=[SCX,0,SCZ,SCW,SCH]; s.meta['beam']=[-198,0,BZ+32]; s.meta['foots']=[[SX+3.6,ST+.35,-y] for y in(52,0,-52)]
s.meta['pop']=dict(x=[58,126],z=[60,118],src=[80,72]); s.meta['mach']=dict(k='cinema',platter=[PX,-PY,PR,BZ+PD],w=.55,pop=s.meta['pop'],lens=[-198,BZ+32,0])
s.meta.update(title='The Moonlight',door=[-199,BZ+20,100],key=[-300,BZ+1.6,44],moonDir=[.9,-.35,.1])
if __name__=='__main__': main(s,(40,0,58),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
