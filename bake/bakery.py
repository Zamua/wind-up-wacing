# The bakery at night, two hours before it opens. Up a board into the tunnel oven, whose two belts take turns being the quick one, across the bench where the dough breathes and a rolling pin rolls, over the trough of rising dough, down round the big mixer. 1 unit = 1.8 cm.
from farkit import *
s=Room('bakery',(-182,186,-125,125,132)); rnd=random.Random(11)
TZ=36.; OY,OX0,OX1,OZ=94.,-12.,82.,37.; PX,PL=-92.,34.; RY=36.; TX0,TX1=-172.,-27.; TRX0,TRX1=-26.,2.; CX1=54.; MXX,MXY=62.,-1.      # bench, oven, pin, the road back over the bench, bench ends, trough, counter, mixer
s.course([[(-20,-102,0,16,'tape'),(20,-102,0,16,'tape'),(60,-102,0,16,'tape'),(94,-98,0,15.5,'tape'),(120,-83,0,15.5,'tape'),(135,-62,0,15,'tape'),(139.5,-44,.02,14,'card'),(140,-24,6.0,13,'card'),(140,10,17.4,13,'card'),(140,34,25.6,13,'card'),(140,45,28.8,13,'plastic',0),(138,60,31.8,13,'plastic',-10),(130,77,34.4,13.5,'plastic',-14),(114,90,36.4,14.5,'plastic',-9),(100,93.8,OZ+.02,16,'plastic',-2),(92,OY,OZ+.06,17,'plastic',0),(84,OY,OZ,17,'belt'),(60,OY,OZ,17,'belt'),(30,OY,OZ,17,'belt'),(0,OY,OZ,17,'belt'),(-13,OY,OZ+.0,17,'card'),(-26,OY,TZ+.06,16.5,'card'),(-30,OY,TZ,17,'ttape'),(-50,OY,TZ,18,'ttape'),(-72,OY,TZ,20,'ttape'),(-112,OY,TZ,20,'ttape'),(-131,91,TZ,17,'ttape'),(-149,81,TZ,15.5,'ttape'),(-156.5,65,TZ,15.5,'ttape'),(-149,48,TZ,16,'ttape'),(-132,38,TZ,18,'ttape'),(-112,RY,TZ,20,'ttape'),(-90,RY,TZ,20,'ttape'),(-64,RY,TZ,18,'ttape'),(-42,RY,TZ,16,'ttape'),(-28,RY,TZ,16,'ttape'),(-20,RY,TZ,16,'ttape'),(-4,RY,TZ,16,'ttape'),(6,RY,TZ,16,'ttape'),(26,RY,TZ,14.5,'ttape'),(46,RY,TZ,13,'ttape'),(53,RY,TZ+.06,13.6,'plastic',0),(68,34,35.6,13,'plastic',9),(86,26,33.6,13,'plastic',17),(98,10,30.8,13,'plastic',19),(100,-10,27.6,13,'plastic',19),(91,-29,24.4,13,'plastic',17),(74,-39,21.2,13,'plastic',10),(54,-42,17.0,13,'plastic',2),(20,-42,8.6,13.5,'plastic',0),(-6,-42,2.6,14.5,'plastic',0),(-19,-42,.06,15.5,'plastic',0),(-26,-42,0,16,'tape'),(-44,-42,.02,14,'card'),(-54,-42,1.7,14.5,'card'),(-61,-42,3.6,15,'air'),(-70,-42,3.7,16,'air'),(-82,-42,0,17.5,'tape'),(-104,-44,0,17,'tape'),(-128,-54,0,15.5,'tape'),(-139,-72,0,15.5,'tape'),(-128,-91,0,15.5,'tape'),(-104,-101,0,16,'tape'),(-64,-102,0,16,'tape')]])
sheet_of('bakery'); A=s.ART; x0,x1,y0,y1,H=s.B
M('tiles','slabs','#d8c9a8',.34,0,44,'#a89a7c',surf='tile'); M('bwall','plaster','#d9b98a',.9,0,50,'#c2a273'); M('btile','wtile','#e9ecdf',.22,0,24,'#cdd2c2'); M('bench','wood','#d8a868',.44,0,34,'#bf9052'); M('benchd','wood','#8a5a34',.42,0,30,'#6f4728'); M('steelb','plain','#b4bcc2',.28,1,16); M('steeld','plain','#6c757c',.38,1,16); M('belt5','rubber','#4a3c30',.72,0,9,'#40342a'); M('dough','plaster','#f0dcb0',.62,0,60,'#e6cf9e'); M('flour','fabric','#f7f3e8',1,0,10,'#f4efe2'); M('crust','leather' if False else 'plaster','#b8692a',.42,0,22,'#9c5520'); M('crustd','plaster','#8a4a1e',.46,0,22,'#743c16'); M('crumb','fabric','#e8c98a',1,0,9); M('creamr','plain','#a8321f',.24,0,16); M('enam','plain','#7fae9c',.24,0,16,'#7fae9c'); M('icing','plain','#f6e4e6',.3,0,16); M('pinkc','plaster','#e59aa8',.6,0,24); M('choc','plain','#4a2716',.28,0,16); M('awn','fabric','#c9463a',.95,0,20)
M('brick5','brick','#a85a3a',.9,0,24,'#8a4326'); M('exitgr','plain','#2f8a4a',.3,0,16); M('sackm','fabric','#d8c69c',1,0,9,'#cdb98c'); M('cardb','paint','#c9a06a',.9,0,24,'#b08a55'); 
BLOTS=[(-118,40,13),(-95,31,13),(-71,41,13)]; lay_=s.lay; s.lay=lambda p,u,top,lm: lay_(p,u,top,lm)+np.array([0,0,.05 if p[2]>30 and (any(math.hypot(p[0]-x,p[1]-y)<r for x,y,r in BLOTS) or math.hypot((p[0]-PX)/29,(p[1]-OY)/16.5)<1) else 0])      # the tape lies on top of the flour
s.sew=5; s.short=12; s.build('plastic'); s.startline()
from functools import partial; spot_=partial(spot_,s); limb=partial(limb,s); loft=partial(loft,s)
lamp(s,'exitg','#40ffa0',2.4,2); lamp(s,'emberl','#ff7a22',5,5); lamp(s,'bulbw','#ffcf8a',9,8)
WARM=(1.,.76,.48); MOON=(.50,.66,1.); FIRE=(1.,.42,.12); HP=math.pi/2
# ---- the shop: tiles up to a man's chest, two show windows with the street's moon in them
WINS=[(-96,-34),(-18,-2) if False else (46,104)]; WZ0,WZ1=50,116; DX0,DX1=104,148
shell(s,'tiles','bwall','benchd','ceil',win=[('-x',a,b,WZ0,WZ1) for a,b in WINS],door=[('-y',DX0,DX1,0,92)],skh=5)
for a,b in WINS: window(s,'-x',a,b,WZ0,WZ1,3,3,5)
for (u,v,ax,at,sg) in((x0,x1,1,y1,1),(y0,y1,0,x1,1),(y0,y1,0,x0,-1),(x0,DX0-3,1,y0,-1),(DX1+3,x1,1,y0,-1)):
    q=lambda z,h,t,m: s.box((*([at-sg*t/2,(u+v)/2] if ax==0 else [(u+v)/2,at-sg*t/2]),z),(*([t,v-u] if ax==0 else [v-u,t]),h),m,None,0,lm='near'); q(25,40,.24,'btile'); q(45.6,1.4,.5,'enam')
# ---- bread
def loaf(x,y,z,l=9,rz=0,m='crust',k=.42):
    Q=seat(s,x,y,z,rz); limb([Q(-l*.42,0,l*k*.42),Q(-l*.2,0,l*k*.47),Q(l*.2,0,l*k*.47),Q(l*.42,0,l*k*.42)],[(l*k*.40,l*k*.36),(l*k*.56,l*k*.5),(l*k*.56,l*k*.5),(l*k*.40,l*k*.36)],m,9,1)
    [s.box(Q(e*l,0,l*k*.955),(l*.07,l*k*.62,.2),'crumb',None,0,(0,0,rz+.45)) for e in(-.2,0,.2)]
def round_(x,y,z,q=4.4,m='crust'): ball(s,(x,y,z+q*.52),q,m,(1,1,.56),None,13,k=6); [s.box((x,y,z+q*1.06),(q*1.1,.5,.25) if e else (.5,q*1.1,.25),'crumb',None,0) for e in(0,1)]
def stick(x,y,z,l=26,rz=0,r=1.5):
    Q=seat(s,x,y,z,rz); limb([Q(-l/2,0,r*.9),Q(-l*.3,0,r),Q(l*.3,0,r),Q(l/2,0,r*.9)],[r*.55,r,r,r*.55],'crust',8,1); [s.box(Q(u*l,0,r*1.96),(2.2,.5,.16),'crumb',None,0,(0,0,rz+.6)) for u in np.linspace(-.36,.36,5)]
def croissant(x,y,z,q=4.,rz=0):      # a crescent with ridges
    n=15; a=np.linspace(-1.85,1.85,n); Q=seat(s,x,y,z,rz); w=[q*(.10+.46*max(0,math.cos(m*.80))**.9)*(1.06 if i%2 else .90) for i,m in enumerate(a)]; limb([Q(q*.95*math.cos(m)-q*.4,q*1.02*math.sin(m),r*.92) for m,r in zip(a,w)],w,'crust',8,1)
def bun(x,y,z,q=2.6): ball(s,(x,y,z+q*.5),q,'crust',(1,1,.62),None,12,k=6)
# ---- the bench: one great wooden table with a drawer or two, flour all over it
BY0,BY1=18.,113.; bx_,bd=(TX0+TX1)/2,TX1-TX0; by_,bh=(BY0+BY1)/2,BY1-BY0
s.box((bx_,by_,TZ-1.5),(bd,bh,3),'bench','wood',.5); s.box((bx_,by_,TZ-5.4),(bd-8,bh-8,4.8),'benchd',None,.2)
for x in(TX0+7,bx_,TX1-7):
    for y in(BY0+7,BY1-7): s.box((x,y,(TZ-3)/2),(7,7,TZ-3),'benchd','prop',.5)
for e in(BY0+7,BY1-7): s.box((bx_,e,7),(bd-14,3,4),'benchd','prop',.3)
s.box((bx_,by_,9.6),(bd-13,bh-13,1.2),'benchd','prop',.2)
for k,(x,y) in enumerate(((-160,34),(-138,30),(-116,36),(-60,34),(-40,32),(-150,60),(-50,58))):      # the sacks under it
    pass
def sack(x,y,z,rz,k,w=15,d=9,h=21,full=1.,m='page'):      # stands, prints in front
    Q=seat(s,x,y,z,rz); n=20; S_=[]
    for t,a,b in((0,.86,.80),(.05,1.0,1.0),(.3,1.05,1.14),(.6,1.02,1.08),(.86,.94,.84),(.96,.98,.40),(1.0,1.0,.16)): S_.append([Q(math.copysign(abs(math.cos(p))**.6,math.cos(p))*d/2*b,math.copysign(abs(math.sin(p))**.45,math.sin(p))*w/2*a,h*t) for p in np.linspace(0,2*math.pi,n,endpoint=False)])
    o=loft(S_,'sackm'); s.box(Q(0,0,h*.45),(d,w,h*.9),None,'prop',0,(0,0,rz),lm='phys')
    g=6; P=[(d/2*(1.0+.14*math.sin(math.pi*min(1,v*1.15)))+.16-(max(0,v-.8)*2.2*d*.16),(u-.5)*w*.80,h*(.10+.72*v)) for u in np.linspace(0,1,g) for v in np.linspace(0,1,g)]; o=mesh('sf',[Q(*p) for p in P],[(i*g+j,(i+1)*g+j,(i+1)*g+j+1,i*g+j+1) for i in range(g-1) for j in range(g-1)],None,True); me=o.data; uv=me.uv_layers.new(name='uv0'); r=A[f'sack{k}']
    for li,lo in enumerate(me.loops): i=lo.vertex_index; uv.data[li].uv=(r[0]+r[2]*(.06+.88*(i//g)/(g-1)),r[1]+r[3]*(.08+.84*(i%g)/(g-1)))
    me.materials.append(s.mat('pa')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None))
def lying(x,y,z,rz,l=20,w=13,h=7): Q=seat(s,x,y,z,rz); n=18; loft([[Q(l*t,math.cos(p)*w/2*a,h*.5+math.sin(p)*h/2*b) for p in np.linspace(0,2*math.pi,n,endpoint=False)] for t,a,b in((-.5,.9,.12),(-.47,.92,.4),(-.38,1,.9),(0,1.03,1.02),(.38,1,.9),(.47,.92,.4),(.5,.9,.12))],'sackm'); s.box(Q(0,0,h/2),(l,w,h),None,'prop',0,(0,0,rz),lm='phys')
for k,(x,y) in enumerate(((-146,17.5),(-129,17.0),(-112,17.4),(-60,17.2),(-43,17.6))): sack(x,y-.0+7,10.2,-HP,k%3,14,9,18)
# flour on the wood, the sheet of dough that the pin rolls out, rings where the dough rises (what breathes is drawn by src/gfx/townmovers.js)
def blot(x,y,z,a,b,m,seed,lm='near',jag=.14,h=.03):
    q=random.Random(seed); ph=[q.uniform(0,6.3) for _ in range(4)]; n=56; P=[(x+a*math.cos(t)*(1+jag*(.5*math.sin(2*t+ph[0])+.35*math.sin(3*t+ph[1])+.3*math.sin(5*t+ph[2])+.16*math.sin(11*t+ph[3]))),y+b*math.sin(t)*(1+jag*(.5*math.sin(2*t+ph[0])+.35*math.sin(3*t+ph[1])+.3*math.sin(5*t+ph[2])+.16*math.sin(11*t+ph[3]))),z+h) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
    o=mesh('bl',P,[tuple(range(n))],None,False); 
    if o.data.polygons[0].normal.z<0: o.data.flip_normals()
    return s.add(o,m,None,lm)
DOMES=[(-118,40,10.5,2.5),(-95,31,10.5,2.5),(-71,41,10.5,2.5)]
blot(PX,OY,TZ,26,14.5,'dough',3,jag=.10); 
for k,(x,y,a,h) in enumerate(DOMES): blot(x,y,TZ,a+1.1,a+1.1,'flour',k+5,jag=.05)      # they never overlap: two in one plane bake black
for k,(x,y,a,b) in enumerate(((-50,62,14,7),(-100,64,20,8),(-140,64,7,9),(-40,82,9,3))): blot(x,y,TZ,a,b,'flour',k+20)
# in the middle of the bench: scales, jars, a bowl of eggs, the board with cutters, loaves
s.lathe((-60,66,TZ),[(0,0),(7,0),(7,1),(5,2),(4,9),(5,12),(0,12)],'enam','prop',28); s.lathe((-60,66,TZ+12.4),[(0,0),(3,.1),(8,1.6),(8.4,2.4),(7.8,2.2),(2.8,.7),(0,.6)],'steelb','prop',32); s.cyl((-60,60.2,TZ+6),4.6,1.4,'enam','Y',None,30,.3)
def disc(x,y,z,q,k,ax,sg):      # a round picture on a wall or a dial
    n=36; f=(lambda a:(x+q*math.cos(a),y,z+q*math.sin(a))) if ax=='y' else (lambda a:(x,y+q*math.cos(a),z+q*math.sin(a))); o=mesh('dc',[f(a) for a in np.linspace(0,2*math.pi,n,endpoint=False)],[tuple(range(n))],None,False); me=o.data; uv=me.uv_layers.new(name='uv0'); r=A[k]; nn=me.polygons[0].normal; i=1 if ax=='y' else 0
    if nn[i]*sg<0: me.flip_normals()
    for li,lo in enumerate(me.loops): v=me.vertices[lo.vertex_index].co; h=(v.x-x)*(-sg) if ax=='y' else (v.y-y)*sg; uv.data[li].uv=(r[0]+r[2]*(.5+h/q*.485),r[1]+r[3]*(.5+(v.z-z)/q*.485))
    me.materials.append(s.mat('pa')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None))
disc(-60,59.46,TZ+6,4.1,'scale','y',-1); [bun(-60+a,66+b,TZ+13.6+c,2.3) for a,b,c in((-2.4,-1,0),(2.2,-1.4,0),(.2,2.4,0),(0,0,2.2))]
for k,x in enumerate((-84,-92.5,-101,-109.5,-118)):
    s.lathe((x,67,TZ),[(0,0),(3.4,0),(3.6,.6),(3.6,9),(3.0,10.4),(0,10.4)],('crumb','icing','choc','crustd','dough')[k],'prop',24); s.lathe((x,67,TZ+10.4),[(0,0),(3.3,0),(3.3,1.6),(1,2),(.9,3.2),(0,3.4)],'benchd',None,22); s.artbox((x,63.3,TZ+5),(4.6,.3,3.0),{'-y':A[f'jar{k}']},'page',None,bev=0,gloss='pa')
s.lathe((-134,65,TZ),[(0,0),(4,0),(4.4,.8),(9,6),(9.6,8.4),(9,8.4),(8.2,6),(3.6,1.4),(0,1.4)],'creamr','prop',34); [ball(s,(-134+a,65+b,TZ+5+c),2.2,'crumb' if (a+b)%2>1 else 'icing',(1,1,1.25),None,12,k=8) for a,b,c in((-3,-2,0),(2.6,-2.4,.2),(0,3,0),(-.4,-.2,2.2),(4,2,1.6),(-4,2.4,1.4))]
for k,(x,y,rz) in enumerate(((-46,62,.5),(-35.5,60,2.1))): round_(x,y,TZ,4.8)
stick(-108,78,TZ,28,.05); stick(-106,74.4,TZ,28,-.04)
for q in((-36,53),(-142,111 if False else 105)): pass
s.artbox((-76,73,TZ+4.4),(9,.5,12),{'-y':A['recipe']},'page','prop',(-.18,0,.1),.05,gloss='pa')
# ---- the trough between the bench and the counter: boards on four sides, full of dough to the brim
tc,tl=(TRX0+TRX1)/2,TRX1-TRX0; TW=24.
s.box((tc,RY,TZ-6),(tl+1.6,TW-1.2,12),'dough','wood',0); [s.box((tc,RY+e*(TW/2),TZ-7.4),(tl+1.2,2,17.2),'bench','prop',.4) for e in(1,-1)]; s.box((tc,RY,TZ-15.4),(tl+1.2,TW,2),'benchd','prop',.3); [s.box((x,RY,TZ-8.6),(1.6,TW,13),'bench',None,.2) for x in(TRX0+.6,TRX1-.6)]
for x in(TRX0+5,TRX1-5): [s.box((x,RY+e*9,(TZ-16)/2),(3,3,TZ-16),'benchd','prop',.3) for e in(1,-1)]; s.box((x,RY,8),(2,18,2),'benchd',None,.2)
# ---- the counter: stone on top, cakes behind glass
cx,cl=(TRX1+CX1)/2+.3,CX1-TRX1-.6; CW=22.
s.box((cx,RY,TZ-.9),(cl,CW,1.8),'marblec' if False else 'icing','wood',.25); s.box((cx,RY,5),(cl-1.4,CW-2,10),'benchd','prop',.3); s.box((cx,RY,22),(cl-1.4,CW-2,24),None,'prop',0,lm='phys')
[s.box((cx+e*(cl/2-1),RY+f*(CW/2-1.4),22),(1.2,1.2,24),'steelb',None,.1) for e in(1,-1) for f in(1,-1)]; s.box((cx,RY,20.6),(cl-2.4,CW-3,.6),'steelb',None,.1); s.box((cx,RY,10.2),(cl-2.4,CW-3,.4),'icing',None,.05)
def cake(x,y,z,k,q=4.):
    a,b=(('pinkc','icing'),('choc','crumb'),('icing','creamr'),('crumb','choc'))[k%4]; s.lathe((x,y,z),[(0,0),(q*1.25,0),(q*1.25,.3),(q*.3,.5),(q*.3,1.4),(q*1.2,1.7),(q*1.2,2.0),(0,2.0)],'steelb',None,26); s.lathe((x,y,z+2),[(0,0),(q,0),(q,q*.42),(q*1.03,q*.46),(q,q*.52),(q,q*.95),(q*.92,q*1.06),(0,q*1.08)],a,None,30); s.lathe((x,y,z+2+q*.40),[(q*1.0,0),(q*1.06,q*.05),(q*1.0,q*.12)],b,None,30); [ball(s,(x+q*.78*math.cos(t),y+q*.78*math.sin(t),z+2+q*1.12),q*.13,b,(1,1,1),None,8,k=6) for t in np.linspace(0,2*math.pi,9)[:-1]]
for k,x in enumerate((11,22,33,44)): cake(x,RY+3.4,21,k); cake(x,RY-4.2,21,k+2)
for k,x in enumerate(np.arange(8,50,5.8)): [croissant(x,RY+e*5,10.4,3.,.4*k) if k%2 else bun(x,RY+e*5,10.4,2.4) for e in(1,-1)]
for k,x in enumerate((11,22,33,44)): s.artbox((x,RY-CW/2+1.5,22.4),(4.4,.2,2.5),{'-y':A[f'tag{k}']},'page',None,(-.25,0,0),0,gloss='pa')
# ---- the tunnel oven
ol,oc=OX1-OX0,(OX0+OX1)/2; s.box((oc,OY,OZ-1),(ol+6,20,2),'steeld','belt',.2); [s.box((oc,OY+e*4.2,OZ-.03),(ol+5.6,8.0,.14),'belt5',None,0) for e in(1,-1)]; s.box((oc,OY,OZ+.0),(ol+1.6,.25,.12),'steelb',None,0)
s.box((oc,OY,(OZ-2)/2),(ol-6,22,OZ-2),'steeld','prop',.3)
for x in np.arange(OX0+10,OX1-4,17.4): s.box((x,OY-11.2,17),(14.6,.6,26),'enam',None,.4); s.box((x,OY-11.7,26),(8,.8,1.2),'steelb',None,.3)
for e in(1,-1):      # the walls inside: bricks, with a shelf full of loaves that bake behind the bars
    yw=OY+e*12.4; s.box((oc,OY+e*9.9,OZ+.9),(ol+4,.9,2.2),'steelb','prop',.3); s.box((oc,yw+e*3.6,OZ+9.5),(ol,1.2,21),'brick5',None,0); s.box((oc,yw+e*1.1,OZ+1.4),(ol,5,1.0),'steeld',None,0); s.box((oc,yw+e*1.4,OZ+9),(ol,6.6,20),None,'prop',0,lm='phys')
    [s.box((x,yw-e*1.7,OZ+9),(1,1,18),'steelb',None,.2) for x in np.linspace(OX0+4,OX1-4,9)]; [s.tube([(OX0+2,yw-e*1.7,z),(OX1-2,yw-e*1.7,z)],.28,'steelb') for z in(OZ+6.6,OZ+12)]
    for x in np.arange(OX0+9,OX1-4,9.6): (loaf if int(x)%2 else lambda *q:round_(*q[:3],3.2))(x,yw+e*1.0,OZ+1.9,7.4,.1)
    for x in np.arange(OX0+8,OX1-4,13): glowbox(s,(x,yw+e*2.6,OZ+15.6),(8,.6,.8),'emberl'); s.glow((x,yw+e*2.2,OZ+15.6),'#ff8a30',.7,.6)
s.box((oc,OY,OZ+21.4),(ol,32,3),'brick5','prop',.2); s.box((oc,OY-.2,OZ+27.4),(ol+3,35,9),'enam','prop',.8); [s.box((x,OY,OZ+19),(2.4,32.6,3),'steelb','prop',.3) for x in(OX0+.4,OX1-.4)]
[s.box((x,OY+e*15.6,OZ+9),(3.4,4,24),'steelb','prop',.4) for x in(OX0+.6,OX1-.6) for e in(1,-1)]; s.box((oc,OY-16.4,OZ+9),(ol-3,1.4,24),'enam','prop',.3); [s.box((x,OY-13,(OZ-2)/2),(4,8,OZ-2),'steeld','prop',.3) for x in(OX0+3,OX1-3)]
s.artbox((oc,OY-18.2,OZ+27),(52,.5,7.4),{'-y':A['oven']},'steelb',None,bev=.05,gloss='pa'); s.artbox((OX0-1.3,OY,OZ+27),(.5,26,6.4),{'-x':A['hot']},'steelb',None,bev=.05,gloss='pa'); s.artbox((OX1+1.3,OY,OZ+27),(.5,26,6.0),{'+x':A['in']},'steelb',None,bev=.05,gloss='pa')
for x in(OX0+12,OX1-12): s.cyl((x,OY-17.6,OZ+13),4.8,1.4,'steelb','Y',None,30,.3); disc(x,OY-18.36,OZ+13,4.3,'heat','y',-1)
s.cyl((oc+20,OY+4,(OZ+32+H)/2),6,H-OZ-32,'steeld','Z','prop',26,0); [s.lathe((oc+20,OY+4,z),[(6,-1),(6.9,-.8),(6.9,.8),(6,1)],'steelb',None,26) for z in(OZ+34,OZ+50,H-4)]
for x in np.linspace(OX0+12,OX1-12,4): light('POINT',(x,OY,OZ+16.5),4200,FIRE,2.)
light('AREA',(OX0-1,OY,OZ+12),5200,FIRE,12,(OX0-40,OY,TZ)); light('AREA',(OX1+1,OY,OZ+12),4200,FIRE,12,(OX1+40,OY-10,TZ))
# ---- the big mixer in the middle of the bend
s.lathe((MXX,MXY,0),[(0,0),(21,0),(21,3),(19,5),(0,5)],'enam','prop',40); s.box((MXX-15,MXY,34),(11,15,62),'enam','prop',3.,(0,0,0)); s.box((MXX-1,MXY,71),(42,17,17),'enam','prop',5.); s.box((MXX-1,MXY-8.6,71),(26,.5,2.4),'steelb',None,.2); s.cyl((MXX+4,MXY,60),5,8,'steelb','Z','prop',26,.6); s.cyl((MXX+21,MXY,71),4.4,2,'steelb','X',None,26,.4)
s.lathe((MXX+4,MXY,8),[(0,0),(7,0),(7.4,1.4),(5,3),(5,4.4),(11,9),(15,17),(16,28),(16,35),(16.8,36),(16.8,37),(15.4,37),(15,34),(14.6,24),(0,24)],'steelb','prop',48); s.lathe((MXX+4,MXY,31),[(14.7,0),(12,1.2),(6,1.8),(0,1.2)][::-1],'dough',None,30); s.cyl((MXX-19,MXY-7.9,40),1.6,1.6,'creamr','Y',None,18,.3); s.cyl((MXX-15,MXY-7.9,40),1.6,1.6,'exitgr','Y',None,18,.3)
# ---- posts under the slide
def post(i):
    p=s.P[i]-s.U[i]*.8; z=p[2]-1.9*min(2,math.sqrt(1-s.U[i][2]**2)/s.U[i][2]); s.cyl((p[0],p[1],(z-1.)/2),1.1,z-1.,'steelb','Z','prop',18,.1); s.cyl((p[0],p[1],.5),3.4,1,'steeld','Z','prop',24,.3); s.box((p[0],p[1],z-.9),(2.6,2.6,1.6),'steelb',None,.3)
for x,y in((140,50),(130,77),(108,92),(70,33.6),(96,14),(99,-14),(84,-34),(54,-42),(24,-42)): i=int(np.argmin(np.where([q=='plastic' for q in s.St],np.hypot(s.P[:,0]-x,s.P[:,1]-y),1e9))); post(i)
# ---- racks on wheels with trays of what is finished
def rack(x,y,rz,h=78,n=7,seed=0):
    Q=seat(s,x,y,0,rz); R=(0,0,rz); [s.box(Q(a*8,b*13,h/2+2),(1.2,1.2,h-4),'steelb','prop',.15,R) for a in(1,-1) for b in(1,-1)]; [s.cyl(Q(a*8,b*13,2),2,1.2,'black','X',None,18,.1,rot=(0,0,rz)) for a in(1,-1) for b in(1,-1)]; s.box(Q(0,0,h+.4),(17.4,27.4,1.2),'steelb',None,.2,R)
    for k in range(n):
        z=7+k*(h-10)/n; s.box(Q(0,0,z),(15.4,25.6,.5),'steeld','prop',.1,R); [s.box(Q(e*7.6,0,z+.5),(.5,25.6,1.2),'steeld',None,.05,R) for e in(1,-1)]; j=(k+seed)%4
        if j==0: [round_(*Q(a*3.8,b*6.2,z+.3),3.0) for a in(1,-1) for b in(-1,0,1)]
        elif j==1: [stick(*Q(a*3.4,0,z+.3),23,rz+HP,1.35) for a in(-1,0,1)]
        elif j==2: [croissant(*Q(a*3.8,b*6.4,z+.3),2.9,rz) for a in(1,-1) for b in(-1.3,-.4,.5,1.4)]
        else: [loaf(*Q(a*3.8,b*8.4,z+.3),7,rz) for a in(1,-1) for b in(-1,0,1)]
rack(-74,-72,.1,seed=0); rack(-40,-72,-.14,seed=2); rack(26,-73,.05,seed=1); rack(170,-20,0,seed=3); rack(170,14,0.03,seed=1); rack(-166,-20,.06,seed=2)
# ---- sacks, the shelf on the wall with bread on boards, the prices
for x,y,rz,k in((-8,-70,-HP+.2,0),(8,-72,-HP-.1,1),(168,-60,math.pi,2),(168,-78,math.pi+.1,0),(168,-96,math.pi-.1,1),(168,64,math.pi,0),(168,82,math.pi,1),(160,108,-HP-.4,2)): sack(x,y,0,rz,k,16,10,23)
lying(170,-69,23,1.5); lying(-112,-72,0,.3); lying(-108,-70,7,1.2); lying(-94,-74,0,1.9,18)
for z in(66,88):
    s.box((-104,y1-7,z),(126,13,1.4),'bench','prop',.2); [s.box((x,y1-6,z-4),(1.6,10,7),'steeld',None,.2) for x in(-160,-104,-48)]
for k,x in enumerate(np.arange(-160,-46,11.6)): (loaf(x,y1-7,66.7,9.4,HP) if k%3 else round_(x,y1-7,66.7,5)); (stick(x,y1-7,88.7,12,HP+.1,1.6),stick(x+4,y1-7,88.7,12,HP-.1,1.6)) if k%3==1 else (loaf(x,y1-7,88.7,8.6,HP,'crustd') if k%3 else round_(x,y1-7,88.7,4.6,'crustd'))
s.artbox((-104,y1-.6,110),(54,1.2,30) if False else (46,1.2,29.4),{'-y':A['board']},'benchd',None,bev=.05,gloss='pa')
s.artbox((x1-.5,-40,84),(.8,30,38.6),{'-x':A['poster']},'benchd',None,bev=.05,gloss='pa'); s.artbox((x1-.5,60,84),(.8,26,34),{'-x':A['recipe']},'benchd',None,bev=.05,gloss='pa'); s.artbox((40,y0+.5,80),(30,.8,38.6),{'+y':A['poster']},'benchd',None,bev=.05,gloss='pa'); s.artbox((-60,y0+.5,82),(42,.8,15),{'+y':A['open']},'benchd',None,bev=.05,gloss='pa')
s.cyl((-10,y0+1.2,92),11.4,2.4,'steeld','Y',None,40,.4); disc(-10,y0+2.5,92,10.6,'clock','y',1)
for k,(x,n) in enumerate(((-150,3),(-128,2),(-106,3))):      # crates of eggs by the wall
    for j in range(n): s.artbox((x,y0+6.8,4+j*8.1),(19,10,8),{'+y':A['eggs'],'-y':A['eggs']},'cardb','prop',(0,0,.04*(j-1)),.1,gloss='pa')
# the awning over the show windows, inside the glass: stripes against the night
for a,b in WINS: s.artbox((x0-6.5,(a+b)/2,WZ1-6),(.5,b-a+2,12),{'+x':A['stripe']},'awn',None,bev=0,gloss='pa')
# bread that fell: a stick of it lies under the jump
stick(-70,-42,0,26,HP+.12,1.6); round_(-40,-64 if False else -56,0,4.2); croissant(92,-74,0,4.4,1.); bun(-60,-88,0); bun(-55.4,-86.6,0)
blot(-98,-60,0,18,8,'flour',41,lm='share'); blot(-4,-60,0,16,7,'flour',42,lm='share'); blot(120,-108,0,14,6,'flour',43,lm='share')
# ---- the way out
dx=(DX0+DX1)/2; s.box((dx,y0-1.6,20),(DX1-DX0,2.2,40),'benchd','prop',.2); s.box((dx,y0-1.6,86),(DX1-DX0,2.2,12),'benchd','prop',.2); [s.box((dx+q*18,y0-1.6,60),(8,2.2,41),'benchd','prop',.2) for q in(1,-1)]; s.box((dx,y0-1.8,60),(28,.4,40),'glass',None,0); [s.box((dx+q*23.4,y0-.2,47),(3,4,94),'enam','prop',.3) for q in(1,-1)]; s.box((dx,y0-.2,94),(50,4,4),'enam',None,.3); s.lathe((DX0+4.4,y0+.8,44),[(0,-1.3),(1.3,0),(0,1.3)],'steelb',None,14); glowbox(s,(dx,y0+.6,103),(18,1.2,6),'exitg')
# ---- light: lamps of enamel over the bench and the counter, the oven's glow, the moon in the windows
for x,y,z,e in((-140,64,92,26000),(-84,64,92,26000),(-34,58,92,20000),(28,36,88,24000),(100,-60,96,26000),(0,-88,96,24000),(-104,-76,96,24000),(150,40,96,18000)):
    s.tube([(x,y,H),(x,y,z+7)],.3,'black'); s.lathe((x,y,z),[(8.4,0),(8,1.8),(5,4.6),(1.6,6),(1.4,8),(0,8)],'enam',None,34); s.lathe((x,y,z),[(8.4,0),(7.8,1.6),(4.8,4.3),(0,5.4)][::-1],'icing',None,34); ball(s,(x,y,z+1.8),1.9,'bulbw',lm='none',n=14); s.glow((x,y,z+1.2),'#ffd9a0',1.8,1.2); light('SPOT',(x,y,z+.2),e*3.2,(1.,.80,.54),2.5,(x,y,0)); D.lights[-1].spot_size=2.5; D.lights[-1].spot_blend=.8
moon(s,(0,0,0),(-.84,-.20,.40),7)
for a,b in WINS: light('AREA',(x0-12,(a+b)/2,(WZ0+WZ1)/2+6),90000,MOON,50,(40,(a+b)/2,10))
light('AREA',(0,0,H-6),34000,(.78,.74,.92),170,(0,0,0))
hl=light('AREA',(dx,y0+6,60),240000,(1.,.76,.46),22,(20,30,6)); s.hall.append(hl)
s.supports(18,('card',),('books','blocks'),2.6)
gablecat(s,-94,-74,7.0,.4,scale=.85) if False else gablecat(s,-40,75,TZ,.4,scale=.85)
line(s,'coin',.02,.05,5,9.6); line(s,'marble',.94,.965,4,-9.8); line(s,'block',.10,.115,3,-9.8); line(s,'cork',.055,.08,5,9.6)
s.meta['key']=[-12,1.5,-36]
s.meta['mach']=dict(k='bakery',belt=dict(x0=OX0-1,x1=OX1+2,y=OZ,z=-OY,w=8.2,lo=-7,hi=20,per=11),pin=dict(x=PX,z=-OY,y=TZ,l=PL,r=3.1,a=8.2,per=7.4),domes=[[x,-y,a,h] for x,y,a,h in DOMES],dy=TZ,dper=4.6,trough=[tc,-RY,tl-1.0,TW-3.2,3.2],tper=4.6,whisk=[MXX+4,56,-MXY])
s.meta.update(title='The bakery',moonDir=[-.84,.40,.20])
if __name__=='__main__': main(s,(10,20,50),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
