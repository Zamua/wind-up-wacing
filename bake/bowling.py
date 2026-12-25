# NIGHT OWL LANES. x runs down the lanes, the approach and the lanes lie at 0, the seats, the pit and the ball return 12 lower.
from mapkit import *
s=Room('bowling',(-250,300,-120,120,104)); s.bg.inputs[1].default_value=.05; A=s.ART; r=s.rng; LOW=-12.
s.meta.update(base=LOW,zs=[-10.6,-5,1.4,6,14,26,44,70]); LX0,LX1,PIT=-55,196,224; LY=(-84,-32,32,84); LW=34
lamp(s,'neonp','#ff2f8f',7,7); lamp(s,'neonc','#22dcf2',6,6.5); lamp(s,'neony','#ffc53a',7,6); lamp(s,'neonv','#8a4bff',7,7); lamp(s,'neong','#6dff8a',5,5); lamp(s,'lampr','#ff5a2a',4,4); lamp(s,'tubew','#dfe9ff',9,7); lamp(s,'bulbw','#ffd9a0',9,8)
def br(y,z): return [(66,y,z)]
s.course([[(-107,-66,0,19,'tape'),(-107,-20,0,20,'tape'),(-107,28,0,20.5,'tape'),(-98,61,0,20.5,'tape'),(-72,81.4,0,19,'tape'),(-24,85,0,22,'tape'),(14,85,0,20,'tape'),(40,82,.02,16,'card'),(57,71,.9,15.5,'card'),(65,58,2.8,15,'card'),(68,44,.02,15,'tape'),(69,30,0,16,'tape'),(69,18,.02,15,'card'),(69,6,4.7,15,'card'),(69,-5,4.7,15,'card'),(69,-15,2.0,15,'card'),(69,-25,.02,15,'tape'),(69,-32,0,15,'tape'),(69,-44,.02,15,'card'),(72,-57,2.8,15,'card'),(82,-71,.4,15.5,'card'),(98,-81,.02,18,'tape'),(126,-84,0,25,'tape'),(160,-84,0,26,'tape'),(194,-84,0,26,'air'),(213,-84,LOW,20,'soft'),(232,-82,LOW,15,'ttape'),(256,-72,LOW,14,'ttape'),(269,-48,LOW,13,'ttape'),(270.6,-14,LOW,12.5,'ttape'),(270.6,20,LOW,12.5,'ttape'),(267.5,46,LOW,13,'ttape'),(255,61,LOW,14,'ttape'),(239,58,LOW,14,'ttape'),(233.4,42,LOW,13,'ttape'),(234,22,LOW,11.5,'ttape'),(228,5,LOW,11.5,'ttape'),(210,0,LOW,11.5,'rtn'),(120,0,LOW,11.5,'rtn'),(40,0,LOW,11.5,'rtn'),(-40,0,LOW,11.5,'rtn'),(-120,0,LOW,11.5,'rtn'),(-158,0,LOW,14,'ttape'),(-186,-6,LOW,16,'ttape'),(-208,-26,LOW,16,'ttape'),(-217,-56,LOW,16,'ttape'),(-210,-84,LOW,15,'ttape'),(-193,-98,LOW+.03,14,'card'),(-168,-101.4,-4.6,14,'card'),(-152.5,-101,.16,14.5,'card'),(-139,-97,.08,15,'card'),(-124,-90,0,17,'tape')]])
s.build(); s.startline()
MATS['lane']['surf']='wood'
# ---- the raised floor: approach and four lanes with their gutters. Those beside lane 1 end open, in the pit
def slab(x0,x1,y0,y1,z,m,lm='floor',col='wood',nx=0,ny=0):
    nx=nx or max(2,int((x1-x0)/24)); ny=ny or max(2,int((y1-y0)/24)); X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny),indexing='ij'); return s.sheet(X,Y,X*0+z,m,col,lm)
slab(-150,LX0,-120,120,0,'lane'); s.box((LX0-.6,0,.02),(1.2,236,.08),'black',None,0,lm='share')
for k,y in enumerate(LY):
    slab(LX0,LX1,y-LW/2,y+LW/2,0,'lane')
    for q in range(7): u=(q-3)*4.6; x=18-abs(q-3)*7; o=mesh('ar',[(x-3.2,y+u-1.0,.03),(x+3.2,y+u,.03),(x-3.2,y+u+1.0,.03),(x-1.6,y+u,.03)],[(0,3,1),(3,2,1)],None,False); s.add(o,'pinr' if q!=3 else 'black',None,'share')
    for q in range(7): u=(q-3)*4.6; s.cyl((LX0-34,y+u,.03),.55,.03,'black','Z',None,14,0,lm='share'); s.cyl((LX0-60,y+u,.03),.55,.03,'black','Z',None,14,0,lm='share')
    s.decal((LX0-9,y,.03),(8,8),A[f'ln{k+1}'],-math.pi/2,'share','art2g')
GUT=[(-101,-109),(-67,-59),(-49,-57),(-15,-7),(15,7),(49,57),(67,59),(101,109)]
for a,b in GUT:
    a,b=min(a,b),max(a,b); u=np.linspace(0,math.pi,9); x=np.linspace(LX0,LX1+1.6 if b<=-59 else PIT-4,40); X,T_=np.meshgrid(x,u,indexing='ij'); s.sheet(X,(a+b)/2-np.cos(T_)*(b-a)/2,-np.sin(T_)*3.4-.05,'grease','plastic','near')
s.box(((LX0+PIT-4)/2,-58,-.4),(PIT-4-LX0,2.1,1.6),'navy','prop',.2); s.box(((LX0+PIT-4)/2,58,-.4),(PIT-4-LX0,2.1,1.6),'navy','prop',.2)
for y in(-114.5,114.5): s.box(((LX0+PIT-4)/2,y,-.2),(PIT-4-LX0,11,1.6),'navy','prop',.2)
# light strips along the dividers
for y,m in((-58,'neonp'),(58,'neonc'),(-109.8,'neonv'),(109.8,'neonv')): glowbox(s,((LX0+150)/2,y,.55),(150-LX0,.5,.3),m); 
for y,c in((-58,(1.,.16,.5)),(58,(.1,.8,1.)),(-109,(.5,.25,1.)),(109,(.5,.25,1.))):
    for x in range(-30,150,36): light('AREA',(x,y,2.4),900,c,9,(x,y+(14 if y<0 else -14),0))
# ---- the ball return runs under the middle: a tunnel for toys, its lid is the low bridge between lanes 2 and 3
cx=(LX0+PIT-26)/2; L=PIT-26-LX0
s.box((cx,0,.35),(L,14.2,.9),'machine','prop',.25); [s.box((cx,q*6.4,1.0),(L,.8,.5),'chrome',None,.15) for q in(1,-1)]; glowbox(s,(cx,0,.95),(L-14,.7,.35),'neony')
x0,x1=-150,PIT-26; s.box(((x0+x1)/2,0,LOW-.3),(x1-x0,16,.6),'rubber','wood',0)
for q in(1,-1):
    s.box(((x0+x1)/2,q*8.6,-6),(x1-x0,1.2,12),'plum','prop',0); s.box(((x0+x1)/2,q*7.6,LOW+.6),(x1-x0,.9,1.2),'chrome','prop',.3)
    neontube(s,[(x0+3,q*7.7,LOW+4.2),(x1-3,q*7.7,LOW+4.2)],'neonc' if q>0 else 'neonp',.22)
    for x in range(-140,190,30): light('AREA',(x,q*7.0,LOW+5),1000,(.15,.8,1.) if q>0 else (1.,.18,.55),5,(x,-q*4,LOW))
for q,x in enumerate(range(170,-140,-31)): [s.box((x+1.1,sg*1.75,LOW+.04),(6.4,1.1,.06),('neony','neonp','neonc')[q%3],None,0,(0,0,-sg*.72),lm='none') for sg in(1,-1)]; light('AREA',(x,0,LOW+1.2),260,((1.,.75,.2),(1.,.2,.55),(.2,.8,1.))[q%3],5,(x,0,0))
for x in range(-144,192,12): s.box((x,0,-1.3),(1.4,16,1.0),'satin',None,.1); [s.box((x,q*7.7,-6.5),(1.4,.8,10),'satin',None,.1) for q in(1,-1)]
s.box(((-150+LX0)/2,0,-.75),(95,18,1.2),'navy',None,0); s.box((cx,0,-.3),(L,15,.8),'navy',None,0)
# the riser between the approach and the seats, with a mouth for the balls
for a,b in((-120,-107),(-91,-9.2),(9.2,120)): s.box((-150.6,(a+b)/2,LOW/2),(1.6,b-a,12),'plum','prop',0,lm='near')
glowbox(s,(-151.6,-50,-1.4),(.3,80,.35),'neonv'); glowbox(s,(-151.6,64,-1.4),(.3,108,.35),'neonv'); [light('AREA',(-155,y,-2),700,(.55,.28,1.),14,(-170,y,LOW)) for y in(-70,-32,32,64,96)]
neontube(s,[(-151.8,8.8*math.cos(a),LOW+9.6*math.sin(a)) for a in np.linspace(0,math.pi,20)],'neony',.34); light('AREA',(-156,0,-3),900,(1.,.65,.2),8,(-172,0,LOW))
# ---- low ground: seats, pit, machine room
X,Y=np.meshgrid(np.linspace(-250,-150,14),np.linspace(-120,120,30),indexing='ij'); s.sheet(X,Y,X*0+LOW,'acarpet','cloth','near'); X,Y=np.meshgrid(np.linspace(196,300,14),np.linspace(-120,120,30),indexing='ij'); s.sheet(X,Y,X*0+LOW,'concrete','wood','near')
# ---- walls
H=104
def wall(c,d,m='plum',lm='far',col='prop'): return s.box(c,d,m,col,0,lm=lm)
DY0,DY1,DZ=-114,-87,LOW+46; wall((-251.5,(DY0-123)/2,(H+LOW)/2),(3,DY0+123,H-LOW)); wall((-251.5,(DY1+123)/2,(H+LOW)/2),(3,123-DY1,H-LOW)); wall((-251.5,(DY0+DY1)/2,(H+DZ)/2),(3,DY1-DY0,H-DZ)); wall((301.5,0,(H+LOW)/2),(3,246,H-LOW),'concrete'); wall((24,121.5,(H+LOW)/2),(556,3,H-LOW)); wall((24,-121.5,(H+LOW)/2),(556,3,H-LOW)); s.box((24,0,H+1),(556,246,2),'navy',None,0,lm='far')
for y in(-119.6,119.6): s.box((-25,y,16),(350,.8,2.2),'walnut',None,.2); s.box((-25,y,8),(350,.6,15),'navy',None,0)
for sg in(-1,1):       # a zigzag of neon down both walls
    P=[(-240+q*26,sg*119.2,(58,74)[q%2]) for q in range(16)]; neontube(s,P,'neonc' if sg>0 else 'neonp',.45); neontube(s,[(x,y,z-7) for x,y,z in P],'neony' if sg>0 else 'neonv',.45)
    for x in range(-220,150,60): light('AREA',(x,sg*113,64),6500,(.15,.75,1.) if sg>0 else (1.,.2,.6),40,(x,sg*40,10))
# the staff door behind the seats, ajar, and the passage behind it
for y in(DY0-1,DY1+1): s.box((-250.4,y,(DZ+LOW)/2),(3.4,2.2,DZ-LOW+2),'machine',None,.3)
s.box((-250.4,(DY0+DY1)/2,DZ+1),(3.4,DY1-DY0+4,2.2),'machine',None,.3); s.box((-272,(DY0+DY1)/2,LOW-.5),(44,30,1),'concrete','wood',0); s.box((-272,DY0-3,20),(44,2,64),'navy','prop',0); s.box((-272,DY1+3,20),(44,2,64),'navy','prop',0); s.box((-293,(DY0+DY1)/2,20),(2,32,64),'plum','prop',0); s.box((-272,(DY0+DY1)/2,DZ+3),(44,32,2),'navy',None,0)
hl=light('AREA',(-256,-101,LOW+36),260000,(1.,.78,.5),14,(-150,-30,0)); hl2=light("SPOT",(-257,-106,LOW+34),16000000,(1.,.88,.66),1.6,(-104,-6,0)); hl2.data.spot_size=1.15; hl2.data.spot_blend=.35; s.hall+=[hl,hl2]; s.meta['door']=[-250,8,100]
s.box((-265,DY0-.9,(DZ+LOW)/2),(25,1.2,DZ-LOW-.8),'navy','prop',.2); s.box((-265,DY0,DZ-14),(17,.5,15),'machine',None,.2); s.cyl((-275,DY0+.9,LOW+21),.7,2,'chrome','Y',None,12,.2)
# ---- the picture over the pins, and what holds it
mk=A['mask']; o=s.artbox((151,0,48),(2.4,236,29),{'-x':mk},'navy','prop',(0,0,0),0,gloss='lit'); s.box((151,0,33),(3.4,238,1.6),'chrome',None,.3); s.box((151,0,63),(3.4,238,1.6),'chrome',None,.3); s.box((151,0,84),(2.4,240,41),'navy',None,0,lm='far'); light('AREA',(120,0,80),16000,(.8,.55,1.),60,(151,0,48))
for y in(-114,-58,0,58,114): w=2.2 if abs(y) in(58,) else 11 if abs(y)==114 else 13; s.box((187,y,13),(72,w,42 if abs(y)!=0 else 40),'navy','prop',0) if y else [s.box((187,q*6.6,14),(72,1.2,38),'navy','prop',0) for q in(1,-1)]
s.box((187,0,33),(72,13,.8),'navy',None,0)
for y in LY:
    glowbox(s,(153.5,y,31.6),(1.0,LW-2,1.0),'tubew'); light('AREA',(155,y,31),7000,(.82,.90,1.),26,(178,y,2)); light('AREA',(190,y,30),1500,(.9,.8,1.),20,(178,y,2))
# ---- pins. Lane 1 stands ready for whoever comes down it.
def rack(y,skip=()):
    n=0
    for row in range(4):
        for q in range(row+1):
            n+=1
            if n in skip: continue
            yield n,162+row*8.6,y+(q-row/2)*9.8
for k,y in enumerate(LY):
    for n,x,yy in rack(y): s.prop('pin',x,yy,0,0)
# the bar that sweeps and the table that sets the pins move, so src/gfx/movers.js draws them
# ---- the pit
for y in LY: 
    s.box((221,y,14),(1.2,LW+12,22),'rubber',None,.1) if y!=-84 else None; s.box((221.6,y,-2) if y!=-84 else (221.6,y,17),(1.0,LW+12,20 if y!=-84 else 17),'rubber','cloth' if y!=-84 else None,.1); s.box((LX1+1,y,-6),(1.6,LW,11.8),'machine','prop',0) if y!=-84 else s.box((LX1+1,y,-6.4),(1.6,LW,11),'machine','prop',0)
[s.box((221.6,-84+q*7.6,5),(.7,6.4,9),'rubber',None,.1,(0,.5+.1*(q%2),0)) for q in range(-2,3)]
for y in(-58,58,-112,112,30,-30): s.box((208,y,-6),(26,2 if abs(y)==58 else 8 if abs(y)>100 else .1,12),'navy','prop',0) if abs(y)!=30 else None
s.box((204,9.6,-6),(16,2,12),'navy','prop',0); s.box((204,-9.6,-6),(16,2,12),'navy','prop',0)
# ---- machines: a pin wheel, a belt and a motor for each lane
def wheel(x,y,z,R,ax='X'):
    pts=lambda R,d:[(x+d,y+R*math.cos(a),z+R*math.sin(a)) if ax=='X' else (x+R*math.cos(a),y+d,z+R*math.sin(a)) for a in np.linspace(0,2*math.pi,40,endpoint=False)]
    for d in(-3.6,3.6): s.tube(pts(R,d),.9,'pinr',True); s.tube(pts(R*.36,d*.8),.6,'satin',True); [s.tube([pts(R*.36,d*.8)[q],pts(R,d)[q]],.45,'satin') for q in range(0,40,5)]
    s.cyl((x,y,z),R*.16,14,'grease',ax,None,24,.2)
    for q in range(10):
        a=2*math.pi*q/10+.2; c=(x,y+(R-2.2)*math.cos(a),z+(R-2.2)*math.sin(a)) if ax=='X' else (x+(R-2.2)*math.cos(a),y,z+(R-2.2)*math.sin(a)); s.box(c,(6.4,.6,4) if ax=='X' else (4,6.4,.6),'satin',None,.1,(a,0,0) if ax=='X' else (0,-a,0))
        if q%2==0: pin(s,c[0]-(5 if ax=='X' else 0),c[1],c[2]-.8,.86,(0,math.pi/2,0) if ax=='X' else (0,math.pi/2,0))
for y,zz in((-84,19),(-32,13),(32,13),(84,13)):
    wheel(236 if y!=32 else 252,y if y!=32 else 26,zz if y!=32 else 11,16 if y!=-84 else 14)
    if y not in(-84,32): s.box((236,y,LOW+5.4),(20,30,10.8),'machine','prop',.5); s.box((248.5,y,LOW+6),(5,10,8),'pinr','prop',.6); s.cyl((252,y,LOW+6),2.6,3,'satin','X',None,24,.2)
s.box((252,26,LOW+1.5),(15,17,3),'machine','prop',.4); [s.box((252+a*6,26+b*7,LOW+9),(1.4,1.4,14),'machine','prop',.1) for a in(1,-1) for b in(1,-1)]
# overhead belt that carries pins the length of the room
s.box((283,0,31),(9,226,1.2),'rubber',None,.2); [s.box((283+q*5,0,31.6),(1,228,2.6),'machine',None,.2) for q in(1,-1)]; [s.cyl((283,y,30.6),.9,9,'satin','X',None,14,0) for y in range(-110,111,10)]; [s.box((283+q*(5 if q>0 else 3.6),y,10),(1.4,1.4,42),'machine','prop',.1) for q in(1,-1) for y in(-104,-36,0,60,106)]
for q,y in enumerate(range(-100,101,17)): pin(s,281,y,33.4,.9,(math.pi/2+.1,0,.2*(q%3)))
for q,(x,y,a) in enumerate(((261,-92,.4),(286,-20,1.2),(286,40,-.6),(262,90,2.1),(288,48,.3),(229,-61,1.5),(278,-72,2.6))): pin(s,x,y,LOW+1.9,.9,(math.pi/2,0,a),'prop')
s.box((292,-60,LOW+11),(12,34,22),'machine','prop',.5); s.artbox((285.6,-60,LOW+13),(.4,16,7.4),{'-x':A['caution']},'black',None,(0,0,0),0,gloss='art2'); [s.cyl((285.7,-60+q*4,LOW+19.4),.8,.5,c,'X',None,16,.1) for q,c in((-2,'xred'),(-1,'duck'),(0,'xgreen'),(1,'xgreen'))]
s.box((290,86,LOW+9),(18,24,18),'pine','prop',.3); [pin(s,284+q%3*4,79+q//3*5,LOW+18,.9) for q in range(8)]; s.artbox((280.6,86,LOW+9),(.3,18,9),{'-x':A['hazard']},'black',None,(0,0,0),0,gloss='art2')
for x,y in((262,-84),(275,-22),(262,20),(248,66),(228,-8)): s.lathe((x,y,46),[(0,3),(1,3),(1.4,2),(4.2,0),(4.4,-.2),(4.0,-.1),(1.0,1.8),(0,1.9)],'machine',None,24); s.tube([(x,y,49),(x,y,104)],.16,'black'); s.glow((x,y,45.4),'#ffc27a',.8,1.0); light('POINT',(x,y,44.6),30000,(1.,.70,.38),1.4)
light('AREA',(214,0,-3),2600,(1.,.72,.40),10,(232,0,LOW)); light('AREA',(214,-84,11),3000,(1.,.8,.55),14,(222,-84,LOW)); light('AREA',(262,0,98),24000,(.45,.6,1.),70,(262,0,0))
# ---- ball racks at the approach
def rackballs(x,y,rz,n=5):
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,c); s.box(P(-2,0,2.6),(30,10,1.4),'chrome','prop',.4,(0,0,rz)); [s.box(P(a,0,1.0),(2,8,2),'machine','prop',.2,(0,0,rz)) for a in(-14,14)]; [s.box(P(0,q*4.6,4.4),(34,.8,2.4),'machine','prop',.3,(0,0,rz)) for q in(1,-1)]
    for q in range(n): c=P(-13.6+q*7.1,0,0); bowl(s,c[0],c[1],3.3,3.5,q+int(x)%5,None,ang=q)
rackballs(-62,0,0,4); s.lathe((-88.5,0,0),[(0,9.4),(5.6,8.4),(8.4,5.2),(9,0)],'machine','prop',30); neontube(s,[(-88.5+8.9*math.cos(a),8.9*math.sin(a),1.2) for a in np.linspace(0,2*math.pi,40,endpoint=False)],'neony',.25,True)
# ---- scoreboards over the foul line
for k,y in enumerate(LY):
    s.artbox((-74,y,66),(3,34,19.2),{'-x':A['strike' if k==2 else f'mon{k}']},'black',None,(0,.16,0),0,gloss='scr'); s.box((-72.4,y,66),(1.6,36,21),'black',None,.3,(0,.16,0)); s.box((-71,y,90),(1.2,1.2,30),'satin',None,.1); light('AREA',(-80,y,62),1700,(.3,.45,1.),24,(-104,y,0))
# ---- the seats
def bench(x,y,rz,L=34):
    R=(0,0,rz); C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,LOW+c); s.box(P(0,0,2),(L-3,8,4),'black','prop',.2,R); s.box(P(0,0,6.2),(L,12,4.6),'vinyl','cloth',1.4,R,seg=4); s.box(P(0,6.4,14),(L,3.6,15),'vinyl','cloth',1.4,R,seg=4); [s.box(P(a,4.5,14),(.5,.4,13),'vinylt',None,.1,R) for a in np.linspace(-L*.36,L*.36,5)]; s.box(P(0,8.3,20),(L,.6,2),'chrome',None,.2,R)
def table(x,y,rr=13): s.cyl((x,y,LOW+18),rr,1.4,'laminate','Z','wood',48,.3); s.cyl((x,y,LOW+18),rr+.3,.9,'chrome','Z',None,48,.1); s.cyl((x,y,LOW+9),1.5,17,'chrome','Z','prop',20); s.lathe((x,y,LOW),[(0,1.6),(5,1),(6.4,0)],'chrome','prop',30)
bench(-176,40,math.pi/2,40); bench(-208,40,-math.pi/2,40); table(-192,40); bench(-178,-52,math.pi/2,32); table(-191,-52,9.5)
tz=LOW+18.7
def cup(x,y,z,k=1.): a=np.linspace(0,2*np.pi,33); R=A['cup']; v=[];uv=[];f=[]
def cupof(x,y,z,h=9,r0=2.1,r1=2.9,lid=True):
    n=32; a=np.linspace(0,2*np.pi,n+1); R=A['cup']; v=[];f=[];uv=[]
    for i in range(n+1): v+=[(r0*math.cos(a[i]),r0*math.sin(a[i]),0),(r1*math.cos(a[i]),r1*math.sin(a[i]),h)]
    for i in range(n): f.append((2*i,2*i+2,2*i+3,2*i+1)); u0,u1=R[0]+R[2]*i/n,R[0]+R[2]*(i+1)/n; uv+=[(u0,R[1]),(u1,R[1]),(u1,R[1]+R[3]),(u0,R[1]+R[3])]
    o=mesh('cup',v,f,None,True); o.data.uv_layers.new(name='uv0').data.foreach_set('uv',np.array(uv,np.float32).ravel()); o.location=(x,y,z); s.add(o,'art2g',None); s.lathe((x,y,z),[(r1+.2,h-.1),(r1+.25,h+.4),(r1-.3,h+.8),(0,h+.8)],'pinw',None,28); s.tube([(x,y,z+h),(x+.5,y,z+h+5),(x+2,y+.4,z+h+6)],.28,'pinr'); s.cyl((x,y,z+h/2),r1,h,None,'Z','prop',14,0,lm='phys')
cupof(-196,45,tz); cupof(-187,48,tz,7,1.8,2.4); cupof(-194,-56,tz,8)
def tray(x,y,z,rz,k='nacho'): s.artbox((x,y,z+1.6),(9,6.4,3.2),{'*':A[k]},'duck',None,(0,0,rz),0,gloss='art2'); [s.add(mesh('chip',[(0,0,0),(2.6,.4,.2),(1.1,2.2,.6)],[(0,1,2)],None,False),'duck',None).__setattr__('location',(x+r.uniform(-3.4,2),y+r.uniform(-2.4,1.2),z+3+r.uniform(0,1.4))) for _ in range(26)]
tray(-188,39.6,tz,.4); s.decal((-196.5,37,tz+.03),(9,6.4),A['scorepad'],1.2,'near','art2'); s.cyl((-190.6,33.2,tz+.25),.22,7,'duck','X',None,8,0,rot=(0,0,.6)); tray(-192.4,-48.4,tz,-.1)
# shoes nobody returned
def shoe(x,y,z,rz,c1='pinr',c2='navy',k=1.):
    C,Sn=math.cos(rz),math.sin(rz); u=np.linspace(0,1,22); a=np.linspace(0,2*np.pi,20,endpoint=False); w=lambda t:(1.75+.55*math.sin(t*2.6+.3)-.35*math.exp(-((t-.42)/.16)**2))*k*(1 if t<.94 else .75); hh=lambda t:(5.2-1.0*t*1.2-3.0*sstep(.38,.92,t))*k; P=[]
    for t in u: ww,h_=w(t)*math.sqrt(max(.03,1-max(0,(t-.86)/.145)**2))*math.sqrt(max(.05,1-max(0,(.10-t)/.11)**2)),hh(t); P.append([((t*12-6)*k,ww*math.cos(q),max(.55*k,h_*.5+h_*.5*math.sin(q))) for q in a])
    v,f=grid(np.array(P),True); o=mesh('shoe',v,[q[::-1] for q in f]+[tuple(range(20))[::-1],tuple(range(21*20,22*20))],None,True); o.location=(x,y,z); o.rotation_euler=(0,0,rz); bpy.context.view_layer.update(); s.add(o,c1,'prop'); L=lambda a_,b_,c_:(x+a_*C-b_*Sn,y+a_*Sn+b_*C,z+c_)
    s.box(L(0,0,.3*k),(12.2*k,3.6*k,.6*k),'black',None,.2,(0,0,rz)); s.box(L(-3.6*k,0,5.1*k),(3.6*k,1.9*k,.5*k),'black',None,.2,(0,.05,rz)); [s.box(L((.3+q*1.0)*k,0,(4.4-q*.52)*k),(.4*k,2.2*k,.25*k),'pinw',None,.05,(0,.42,rz)) for q in range(4)]
shoe(-166,-22,LOW,2.5); shoe(-172,-19,LOW,2.2); shoe(-132,56,0,.3,'xblue'); shoe(-126,64,0,.55,'xblue'); shoe(-238,-14,LOW,-.4,'cream'); shoe(-240,-6,LOW,-.1,'cream')
# shoe counter
s.box((-236,82,LOW+13),(16,66,26),'walnut','prop',.5); s.box((-235,82,LOW+26.6),(19,70,1.8),'laminate','prop',.4); s.artbox((-248.6,82,58),(1.4,62,16),{'+x':A['shoes']},'black',None,(0,0,0),0,gloss='lit'); light('AREA',(-238,82,54),4200,(1.,.7,.35),30,(-226,82,LOW+20)); s.artbox((-227.6,82,LOW+13),(.4,50,13),{'+x':A['shoes']},'black',None,(0,0,0),0,gloss='art2')
for zz in(24,38):
    s.box((-246,82,zz),(8,64,1),'walnut',None,.1)
    for q in range(9): shoe(-246,56+q*6.6,zz+.6,0,('pinr','xblue','cream','xgreen')[(q+int(zz))%4],k=.62)
# machines along the back wall
for q in range(4): cabinet(s,-240,20-q*15.5-30*(q>1),LOW,0,q,12,40,17); light('AREA',(-226,20-q*15.5-30*(q>1),LOW+26),700,((.4,1.,.4),(1.,.6,.9),(1.,.4,.25),(.3,.8,1.))[q],10,(-212,20-q*15.5-30*(q>1),LOW))
neontext(s,'NIGHT\nOWL','Righteous-Regular',(-249,-18,66),24,'+x','neonp',.55); neontext(s,'LANES','Righteous-Regular',(-249,-18,42),17,'+x','neonc',.45); light('AREA',(-240,-18,60),9000,(1.,.25,.65),40,(-190,-18,LOW))
wallpic(s,'postb0',(-120,119,34),24,35,'-y'); wallpic(s,'postb1',(-80,119,34),24,35,'-y'); wallpic(s,'postb1',(-128,-119,34),24,35,'+y'); wallpic(s,'postb0',(-90,-119,34),24,35,'+y')
[s.decal((LX0-4.2,y,.035),(80,5),A['foul'],-math.pi/2,'share','art2g') for y in(-58,58)]
# pendants over the seats and a mirror ball
for x,y in((-192,40),(-191,-52),(-226,-90),(-170,96)): s.lathe((x,y,38),[(0,5),(.8,5),(1.6,4),(6,.4),(6.2,0),(5.8,.2),(1.2,3.6),(0,3.7)],'vinylt',None,30); s.tube([(x,y,43),(x,y,104)],.14,'black'); s.glow((x,y,38.4),'#ffb868',.9,1.); light('POINT',(x,y,37),19000,(1.,.68,.34),1.6)
o=s.lathe((-20,0,82),[(11*math.sin(a),-11*math.cos(a)) for a in np.linspace(0,math.pi,15)],'chrome',None,24); s.tube([(-20,0,93),(-20,0,104)],.3,'black')
rm=np.random.RandomState(8)
# a ramp at the foul line of every lane, the sort small children use: a ball comes up out of its box, rolls down and off along the lane
RY=(-84,-32,32,98.6); HATCH=(214,-103)
for k,y in enumerate(RY):
    c=(('xred','cream'),('xblue','cream'),('xgreen','cream'),('duck','black'))[k]; s.box((LX0-18.2,y,4.4),(8.4,8.8,8.8),c[0],'prop',.5); s.box((LX0-18.2,y,8.9),(6.6,7.6,.5),c[1],None,.1); s.lathe((LX0-17,y,9.05),[(3.7,0),(3.75,.3),(3.3,.3),(3.25,0)],'chrome',None,30); s.cyl((LX0-17,y,9.17),3.2,.06,'black','Z',None,30,0)
    for q in(1,-1): s.tube([(LX0-15.6,y+q*1.9,8.9),(LX0-13.4,y+q*1.9,8.3),(LX0-4.6,y+q*1.9,1.5),(LX0-2.4,y+q*1.9,.32)],.34,'chrome'); s.box((LX0-9.4,y+q*2.6,2.6),(.7,.7,5.2),'chrome',None,.1); s.box((LX0-14.2,y+q*2.6,4.3),(.7,.7,8.6),'chrome',None,.1)
    n=4; v=np.array([(LX0-14,y-2.6,0),(LX0-14,y+2.6,0),(LX0-2.4,y+2.6,0),(LX0-2.4,y-2.6,0),(LX0-14,y-2.6,8.6),(LX0-14,y+2.6,8.6)],np.float32); s.add(mesh('rmp',[tuple(map(float,q)) for q in v],[(0,1,5,4),(0,4,3),(1,2,5),(4,5,2,3)],None,False),None,'prop','phys')
s.cyl((HATCH[0],HATCH[1],LOW+.03),4.3,.06,'black','Z',None,40,0); s.lathe((HATCH[0],HATCH[1],LOW),[(4.2,.02),(4.3,.3),(5.0,.3),(5.2,0)],'chrome',None,40)
s.meta['ball']=[-20,82,0]; s.meta['mach']=dict(k='bowling',z=[-y for y in LY],ramp=[-y for y in RY],x0=LX0,x1=LX1,w=LW,low=LOW,hatch=[HATCH[0],LOW,-HATCH[1]],lift=-88.5,cross=69)
light('AREA',(-104,0,100),15000,(.42,.45,1.),90,(-104,0,0)); light('AREA',(50,0,100),12000,(.5,.35,1.),120,(50,0,0)); light('AREA',(-200,0,98),17000,(.5,.42,1.),80,(-200,0,LOW))
# what the bridges stand on: the lid of the ball return and the ledges between the lanes, never in a gutter
for x,y,z,d in((64.6,3.5,.82,3.2),(73.2,3.4,.82,3.2),(64.9,-3.4,.82,3.2),(73.4,-3.5,.82,3.2),(61.2,58,.42,1.5),(69.6,58,.42,1.5),(67.6,-58,.42,1.5),(76.8,-58,.42,1.5)): s.block(x,y,z+d/2,d,r.uniform(-.2,.2))
gablecat(s,-236,104,LOW+27.5,2.2)
# loose things
for k,(x,y,c) in enumerate(((-140,22,0),(-136,34,3),(-128,-34,5),(20,-32,1))): s.prop('bowl',x,y,0,0,c=c)
line(s,'domino',.02,.036,14,10.8); line(s,'can',.885,.90,3,-10.4); line(s,'cork',.075,.095,5,-10.6)
s.meta.update(title='Night Owl Lanes',key=[-244.5,LOW+1.5,19],moonDir=[0,-1,.12])
if __name__=='__main__': main(s,(-60,0,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
