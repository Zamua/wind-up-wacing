# The swimming pool at night. Off the diving board, through the surface, down a sunken slide and along the bottom, where everything is light and slow; up again over a mat that rides on the waves. The floor of the room is the bottom of the pool, the deck lies at z 34. 1 unit = 5 cm.
from farkit import *
s=Room('pool',(-190,190,-130,130,146)); rnd=random.Random(5)
DZ=34.; WL=30.; BX0,BX1,BY0,BY1=-140.,130.,-80.,80.; SY=25.; WY=58.; MX0,MX1,MZ=-109.,-27.,32.      # deck, water, basin, the board and the slide, the mat
s.course([[(-60,-106,DZ,16,'ttape'),(-20,-106,DZ,16,'ttape'),(30,-106,DZ,16,'ttape'),(80,-106,DZ,16,'ttape'),(118,-104,DZ,15.5,'ttape'),(146,-94,DZ,15,'ttape'),(158,-76,DZ,14.5,'ttape'),(160,-62,DZ+.02,14,'card'),(160,-40,39.6,13,'card'),(160,-18,45.4,13,'card'),(159.6,-10,47,13,'plastic',-2),(157,4,48.2,13,'plastic',-14),(146,19,48.9,13,'plastic',-12),(133,25,49.1,13,'plastic',-2),(126,SY,49.12,13,'card'),(108,SY,49.5,13,'card'),(97,SY,50.8,14.5,'air'),(86,SY,48.6,16,'air'),(74,SY,39,18,'air'),(63,SY,28,19,'air'),(54,SY,20,20,'plastic',0),(40,SY,15.6,18,'plastic',0),(14,SY,7.2,16,'plastic',0),(-6,SY,1.4,16,'plastic',0),(-13,SY,.06,16,'plastic',0),(-18,SY,0,17,'tape'),(-44,SY,0,17,'tape'),(-76,23,0,16,'tape'),(-102,11,0,16,'tape'),(-115,-10,0,16,'tape'),(-108,-34,0,16,'tape'),(-86,-48,0,16,'tape'),(-62,-52,0,16,'tape'),
  (-52,-53,.02,14,'card'),(-41,-53,1.5,14,'card'),(-32,-53,2.9,15,'air'),(-18,-53,4.3,16.5,'air'),(-3,-53,3.4,17.5,'air'),(9,-53,1.4,18,'air'),(18,-53,0,18,'tape'),(52,-52,0,17,'tape'),(78,-46,0,16,'tape'),(99,-30,0,16,'tape'),(108,-6,0,16,'tape'),(107,20,0,16,'tape'),(97,43,0,16,'tape'),(82,55,0,15,'tape'),(68,WY-.2,.02,14.5,'card'),(54,WY,4.8,13,'card'),(20,WY,17.0,13,'card'),(-8,WY,27.0,13,'card'),(-18,WY,30.6,13,'card'),(-25,WY,MZ+.05,13.5,'card'),(MX1-1,WY,MZ,14,'soft'),(-68,WY,MZ,14.5,'soft'),(MX0+1,WY,MZ,14,'soft'),(-109.7,WY,MZ+.04,13.6,'card'),(-126,WY,33.2,13.5,'card'),(-142,WY,DZ+.06,13.5,'card'),(-147,57,DZ,14,'ttape'),(-161,48,DZ,15,'ttape'),(-167,28,DZ,15,'ttape'),(-167,-10,DZ,15,'ttape'),(-167,-50,DZ,15,'ttape'),(-161,-81,DZ,15,'ttape'),(-142,-99,DZ,15,'ttape'),(-112,-105.4,DZ,16,'ttape'),(-86,-106,DZ,16,'ttape')]])
sheet_of('pool'); A=s.ART; x0,x1,y0,y1,H=s.B
M('ptile','wtile','#a9dcd8',.24,0,30,'#8cc4c0',surf='tile'); M('basin','wtile','#b6e4de',.20,0,24,'#98cec8'); M('decktile','hex','#ffffff',.42,0,40,'#cdd6d2'); M('pwall','plaster','#cfe0da',.9,0,50,'#b7ccc6'); M('blues','wtile','#2a6f93',.22,0,24,'#225c7a'); M('coping','plain','#f1efe4',.4,0,16); M('lanem','paint','#1b3f56',.5,0,24); M('beam','wood','#a8703c',.44,0,34,'#8a5a30'); M('steelb','plain','#c2cad0',.24,1,16); M('steeld','plain','#6c757c',.38,1,16); M('boardb','plain','#1f8fb0',.4,0,16); M('grip','fabric','#e9e6d6',1,0,8); M('benchw','wood','#c98d4e',.46,0,30,'#a8713a'); M('redp','plastic','#d23a2a',.35,0,20); M('yelp','plastic','#ffc928',.32,0,20); M('whitep','plastic','#f2f0e6',.35,0,20); M('bluep','plastic','#1d7f9a',.32,0,20); M('orange','plastic','#ee7a1e',.35,0,20); M('ink','plain','#17191c',.3,0,16); M('foam5','fabric','#2f9fb8',.95,0,12); M('foam6','fabric','#ee7a4a',.95,0,12); M('beamw','wood','#e9e2d0',.6,0,34,'#d6cdb8')
M('soil5','fabric','#3a2a1e',1,0,9); M('leafp','plain','#2f7a45',.5,0,16); s.build('plastic'); s.startline()
from functools import partial; spot_=partial(spot_,s); limb=partial(limb,s); loft=partial(loft,s)
lamp(s,'exitg','#40ffa0',2.4,2); lamp(s,'aqual','#a8fff2',6,5); lamp(s,'bulbw','#fff0c8',9,8)
WARM=(1.,.80,.54); MOON=(.50,.66,1.); AQUA=(.30,.92,.88); HP=math.pi/2
# ---- the hall: tall windows on two sides, wooden beams, a floor that is the bottom of the pool
WINX=[(-96,-52),(-40,4),(16,60)]; WINY=[(-120,-70),(-50,0),(20,70)]; WZ0,WZ1=60,124; DX0,DX1=-26,22
shell(s,'ptile','pwall','coping','ceil',win=[('-x',a,b,WZ0,WZ1) for a,b in WINX]+[('+y',a,b,WZ0,WZ1) for a,b in WINY],door=[('-y',DX0,DX1,DZ,DZ+92)],skh=1)
for a,b in WINX: window(s,'-x',a,b,WZ0,WZ1,3,4,4)
for a,b in WINY: window(s,'+y',a,b,WZ0,WZ1,3,4,4)
for x in np.linspace(x0+32,x1-32,6): s.box((x,0,H-4),(5,y1-y0,8),'beam',None,.6,lm='far'); [limb([(x,e*(y1-1),H-34),(x,e*(y1-10),H-16),(x,e*(y1-30),H-7)],[(2.0,2.0)]*3,'beam',8,4,lm='far') for e in(1,-1)]
# ---- the deck, tiled, with a rounded white edge; the walls of the basin
def slab(a,b,c,d): s.box(((a+b)/2,(c+d)/2,DZ/2),(b-a,d-c,DZ),None,'tile',0,lm='phys'); X,Y=np.meshgrid(np.linspace(a,b,max(2,int((b-a)/14)+1)),np.linspace(c,d,max(2,int((d-c)/14)+1)),indexing='ij'); s.sheet(X,Y,X*0+DZ,'decktile',None,'near')
slab(x0,x1,y0,BY0-3); slab(x0,x1,BY1+3,y1); slab(x0,BX0-3,BY0-3,BY1+3); slab(BX1+3,x1,BY0-3,BY1+3)
for (cx,cy,w,d) in((-5,BY0-1.5,BX1-BX0+6,3),(-5,BY1+1.5,BX1-BX0+6,3),(BX0-1.5,0,3,BY1-BY0),(BX1+1.5,0,3,BY1-BY0)): s.box((cx,cy,DZ-1.5),(w,d,3.0),'coping','tile',.0); s.box((cx,cy,DZ/2-1.5),(w,d,DZ-3),None,'tile',0,lm='phys')
for ax,at,sg,u,v in((1,BY0,1,BX0,BX1),(1,BY1,-1,BX0,BX1),(0,BX0,1,BY0,BY1),(0,BX1,-1,BY0,BY1)):
    q=lambda z,h,t,m: s.box((*([at+sg*t/2-sg*.3,(u+v)/2] if ax==0 else [(u+v)/2,at+sg*t/2-sg*.3]),z),(*([t,v-u] if ax==0 else [v-u,t]),h),m,None,0,lm='near'); q(13.4,26.8,.3,'basin'); q(28.9,4.2,.34,'blues')
# lanes on the bottom, lamps in the walls under water
for y in(-65,0): s.box((-5,y,.05),(230,2.2,.1),'lanem',None,0,lm='share')
LAMPS=[(-104,BY0,1),(-46,BY0,1),(20,BY0,1),(84,BY0,1),(-104,BY1,-1),(-46,BY1,-1),(20,BY1,-1),(100,BY1,-1)]
for x,y,sg in LAMPS: s.cyl((x,y+sg*.5,17),4.4,1.2,'steelb','Y',None,30,.3); s.cyl((x,y+sg*1.15,17),3.5,.3,'aqual','Y',None,28,0,lm='none') if False else s.add(cyl('al',(x,y+sg*1.1,17),3.5,.3,'Y',None,None,28,0,None),'aqual',None,'none'); s.glow((x,y+sg*1.6,17),'#8ff5ea',1.5,.9); light('AREA',(x,y+sg*2.4,17),30000,AQUA,8,(x,y+sg*60,4))
light('AREA',(0,0,WL-1),52000,AQUA,150,(0,0,0)); light('AREA',(0,0,WL+.5),26000,AQUA,150,(0,0,H))
for x,y,k,ax in((-128,BY0+.7,'dep0','+y'),(-60,BY0+.7,'dep1','+y'),(52,BY0+.7,'dep2','+y'),(112,BY0+.7,'dep3','+y'),(-60,BY1-.7,'dep1','-y'),(60,BY1-.7,'dep2','-y')): s.artbox((x,y,DZ-9.4),(12,.4,5),{ax:A[k]},'coping',None,bev=0,gloss='pa')
def ladder(x,y,sg):      # over the edge and down into the water
    for e in(1,-1): s.tube([(x+e*4,y-sg*10,DZ),(x+e*4,y-sg*10,DZ+10),(x+e*4,y-sg*7.6,DZ+13),(x+e*4,y-sg*1,DZ+13),(x+e*4,y+sg*2.4,DZ+9),(x+e*4,y+sg*2.4,DZ-20)],.65,'steelb')
    [s.box((x,y+sg*2.4,DZ-5-k*5),(8,1.6,.6),'steelb',None,.15) for k in range(4)]
ladder(-116,BY1,-1); ladder(112,BY1,-1); ladder(-20,BY0,1)
# ---- the diving board: a tower on four legs, a rail, a blue board with a rough strip
bx=s.near(120,SY)
def leg(x,y,z,m='steelb',r=1.0,b=DZ): s.cyl((x,y,(z+b)/2),r,z-b,m,'Z','prop',18,.1); s.cyl((x,y,b+.5),2.8,1,'steeld','Z','prop',24,.2)
s.box((112.6,SY,48.0),(32,12.6,1.5),'boardb',None,.3); [leg(x,SY+e*4.6,47.2) for x in(136,147) for e in(1,-1)]; s.tube([(136,SY-4.6,38),(147,SY-4.6,46)],.5,'steelb'); s.tube([(136,SY+4.6,38),(147,SY+4.6,46)],.5,'steelb'); s.cyl((134,SY,46.2),1.6,11,'steeld','Y',None,24,.2)
s.artbox((133.5,SY,43.0),(.6,13,3.4),{'-x':A['nodive']},'coping',None,bev=.05,gloss='pa')
n=len(s.P)
def under(x,y,st='card',b=0.,m='steelb'):      # what holds the road up from below: two legs and a bar
    i=int(np.argmin(np.where([q==st for q in s.St],np.hypot(s.P[:,0]-x,s.P[:,1]-y),1e9))); p,r=s.P[i],s.R[i]; w=s.Wd[i]/2-2.6; z=p[2]-1.7*max(1,1/s.U[i][2]); d=abs(r[2])*w
    if z-b<2: return
    [s.cyl((p[0]+r[0]*w*e,p[1]+r[1]*w*e,(z+r[2]*w*e+b)/2),.9,z+r[2]*w*e-b,m,'Z','prop',16,.1) for e in(1,-1)]; [s.cyl((p[0]+r[0]*w*e,p[1]+r[1]*w*e,b+.4),2.4,.8,'steeld','Z','prop',20,.2) for e in(1,-1)]; s.tube([tuple(p+r*w*e-np.array([0,0,p[2]-z+.2])) for e in(1,-1)],.6,m)
for y in(-46,-30,-14): under(160,y,'card',DZ)
for x,y in((157,4),(147,18)): under(x,y,'plastic',DZ)
for x in(48,30,10): under(x,SY,'plastic')
for x in(50,32,14,-4,-20): under(x,WY,'card')
# the sunken slide is wide at the top, for whoever jumps short
s.sheet(*np.meshgrid(np.linspace(54,82,12),np.linspace(SY-10.5,SY+10.5,9),indexing='ij'),np.repeat((19.9+(np.linspace(54,82,12)-54)*.30)[:,None],9,1),'plastic','plastic','near',.6)
[s.box((68,SY+e*10.6,24.6),(29.2,.8,2.2),'plastic','plastic',.2,(0,-math.atan(.30),0)) for e in(1,-1)]; [s.cyl((78,SY+e*8,13),.9,26,'steelb','Z','prop',16,.1) for e in(1,-1)]; [s.cyl((78,SY+e*8,.4),2.4,.8,'steeld','Z','prop',20,.2) for e in(1,-1)]
# the gangway from the mat to the deck
[s.cyl((x,WY+e*5,15.5),.9,31,'steelb','Z','prop',16,.1) for x in(-115,-130) for e in(1,-1)]
# ---- things on the bottom: goggles somebody lost, rings, a torpedo, a stone with a face, hair slides
def ring(x,y,z,q,r,m,tilt=0,rz=0): s.tube([(x+q*math.cos(a)*math.cos(rz)-q*math.sin(a)*math.sin(rz)*math.cos(tilt),y+q*math.cos(a)*math.sin(rz)+q*math.sin(a)*math.cos(rz)*math.cos(tilt),z+r+q*(1+math.sin(a))*math.sin(tilt)*1.0) for a in np.linspace(0,2*math.pi,28,endpoint=False)],r,m,True)
for x,y,m,t in((-60,4,'redp',0),(-48,-12,'yelp',0),(12,-10,'bluep',0),(66,-70,'orange',0),(-124,36,'yelp',0)): ring(x,y,0,4.4,.8,m,t)
gx,gy=20,-20; [ring(gx+e*4.4,gy,.2,3.6,.7,'ink') for e in(1,-1)]; [ball(s,(gx+e*4.4,gy,.7),3.3,'glass',(1,1,.22),None,22,k=8) for e in(1,-1)]; s.tube([(gx-.9,gy,1),(gx,gy+.6,1.4),(gx+.9,gy,1)],.4,'ink'); s.tube([(gx+7.8,gy,1),(gx+13,gy-4,.4),(gx+8,gy-12,.4),(gx-6,gy-11,.4),(gx-13,gy-5,.4),(gx-7.8,gy,1)],.4,'ink')
def torpedo(x,y,rz,m): Q=seat(s,x,y,1.7,rz); limb([Q(-9,0,0),Q(-6,0,0),Q(3,0,0),Q(8,0,0)],[.6,1.5,1.7,.8],m,14,4); [s.box(Q(-8.6,0,0),(2.6,.3,5.4) if e else (2.6,5.4,.3),'whitep',None,.1,(0,0,rz)) for e in(0,1)]
torpedo(-20,-2,.4,'redp'); torpedo(62,2,2.4,'orange')
ball(s,(-134,-60,2),4,'coping',(1.2,1,.6),None,18); s.cyl((86,-68,.5),6,1,'steeld','Z',None,30,.2); [s.box((86,-68+q,1.05),(9,.7,.1),'ink',None,0) for q in(-3.4,-1.7,0,1.7,3.4)]
# ---- on the deck: starting blocks, the high chair, benches with towels, boards to kick with, showers
for k,y in enumerate((-62,-34,-6,22)):
    s.box((-147,y,DZ+4),(8,12,8),'coping','prop',.5); s.box((-146.4,y,DZ+8.6),(10,12.6,1.2),'bluep','prop',.3,(0,.10,0)); s.artbox((-151.3,y,DZ+4.4),(.4,7,7),{'-x':A[f'no{k+1}']},'coping',None,bev=0,gloss='pa')
tx,ty=64,102      # the lifeguard's
for a,b in((-7,-7),(7,-7),(-7,7),(7,7)): limb([(tx+a*1.25,ty+b*1.25,DZ),(tx+a,ty+b,DZ+44)],[1.0,1.0],'beamw',8,2,col='prop')
[s.box((tx,ty-8.4+.0,DZ+6+k*7.4),(15,1.2,1.4),'beamw',None,.2) for k in range(5)]; s.box((tx,ty,DZ+44.6),(17,17,1.6),'beamw','prop',.3); s.box((tx,ty+7.6,DZ+54),(17,1.4,18),'beamw','prop',.3,(-.1,0,0)); [s.box((tx+e*8,ty,DZ+51),(1.4,15,1.2),'beamw',None,.2) for e in(1,-1)]; ring(tx+9.6,ty-3,DZ+26,6.4,1.5,'redp',HP,HP) if False else None
s.tube([(tx-10.6,ty+7*math.cos(a),DZ+26+7*math.sin(a)) for a in np.linspace(0,2*math.pi,30,endpoint=False)],1.7,'orange',True,res=8); [s.box((tx-10.6,ty+7*math.cos(a),DZ+26+7*math.sin(a)),(3.7,3.7,1.8),'whitep',None,.4,(-a+HP if False else a,0,0)) for a in(.78,2.36,3.93,5.5)]
def bench(x,y,rz,l=46):
    Q=seat(s,x,y,DZ,rz); R=(0,0,rz); [s.box(Q(0,e*3.2,14),(l,2.6,1.4),'benchw','prop',.3,R) for e in(-1,0,1)]; [s.box(Q(e*l*.38,0,6.6),(2,9,13.2),'steeld','prop',.3,R) for e in(1,-1)]
def towel(x,y,z,w,d,k,rz): s.artbox((x,y,z+.7),(w,d,1.4),{'+z':A[f'tow{k}'],'-y':A[f'tow{k}'],'+y':A[f'tow{k}']},'coping','prop',(0,0,rz),.3,gloss='pa')
bench(-20,119,0); bench(-72,119,0); bench(180,-46,HP); bench(180,60,HP); bench(84,-122.6 if False else 119.5,0,30)
for k,(x,y,z,rz) in enumerate(((-34,119,14.7,.1),(-34,119,16.2,-.05),(-34,119,17.7,.08),(-86,119,14.7,.2),(180,-56,14.7,HP),(180,-56,16.2,HP+.1))): towel(x,y,DZ+z,11,7,k%4,rz)
for k in range(7): s.artbox((172,96,DZ+1+k*2.05),(16,22,2.0),{'+z':A[f'kick{k%3}']},('foam5','foam6','yelp')[k%3],'prop',(0,0,.08*((k*7)%5-2)),.6,gloss='pa')
s.artbox((160,113,DZ+11),(16,2,22),{'-y':A['kick0']},'foam6','prop',(-.22,0,.1),.5,gloss='pa'); s.artbox((142,115,DZ+11),(16,2,22),{'-y':A['kick1']},'foam5','prop',(-.2,0,-.06),.5,gloss='pa')
# a rope of floats across the shallow end, thrown over its reel by the wall
rx,ry=-118,112; [s.cyl((rx+e*12,ry,DZ+11),8.6,1.0,'bluep','X','prop',30,.3) for e in(1,-1)]; s.cyl((rx,ry,DZ+11),1.4,30,'steelb','X',None,16,.1); [s.box((rx+e*14.6,ry,DZ+5.6),(1.4,10,11.2),'steeld','prop',.2) for e in(1,-1)]
for k in range(11): s.lathe((rx-10.4+k*2.08,ry,DZ+11),[(0,0)],'redp') if False else s.cyl((rx-10.4+k*2.08,ry,DZ+11),6.0+(k%2)*.5,1.9,('redp','whitep')[k%2],'X',None,22,.4)
# showers and pegs on the wall by the door
for x in(-86,-66): s.cyl((x,y0+2,DZ+30),.7,54,'steelb','Z',None,14,.1); s.tube([(x,y0+2,DZ+56),(x,y0+4,DZ+60),(x,y0+9,DZ+59)],.7,'steelb'); s.lathe((x,y0+9.6,DZ+56),[(0,0),(3.4,0),(3.2,.8),(1,2.4),(0,2.6)],'steelb',None,24); s.cyl((x,y0+2.6,DZ+22),1.6,1.6,'steelb','Y',None,18,.2); s.box((x,y0+7,DZ+.03),(9,9,.06),'steeld',None,0)
s.box((-76,y0+.4,DZ+34),(48,.8,68),'blues',None,0)
s.artbox((56,y0+.5,DZ+46),(28,.8,38),{'+y':A['rules']},'coping',None,bev=.05,gloss='pa'); s.artbox((100,y0+.5,DZ+48),(32,.8,41),{'+y':A['poster']},'coping',None,bev=.05,gloss='pa'); s.artbox((-130,y0+.5,DZ+48),(32,.8,41),{'+y':A['lost']},'coping',None,bev=.05,gloss='pa')
s.artbox((x1-.5,-60,DZ+50),(.8,30,40),{'-x':A['times']},'coping',None,bev=.05,gloss='pa'); s.artbox((x1-.5,24,DZ+62),(.8,58,12.2),{'-x':A['deep']},'coping',None,bev=.05,gloss='pa'); s.artbox((x0+.5,95,DZ+54),(.8,46,9.6),{'+x':A['shal']},'coping',None,bev=.05,gloss='pa')
def disc(x,y,z,q,k,ax,sg):
    n=40; f=(lambda a:(x+q*math.cos(a),y,z+q*math.sin(a))) if ax=='y' else (lambda a:(x,y+q*math.cos(a),z+q*math.sin(a))); o=mesh('dc',[f(a) for a in np.linspace(0,2*math.pi,n,endpoint=False)],[tuple(range(n))],None,False); me=o.data; uv=me.uv_layers.new(name='uv0'); r=A[k]; i=1 if ax=='y' else 0
    if me.polygons[0].normal[i]*sg<0: me.flip_normals()
    for li,lo in enumerate(me.loops): v=me.vertices[lo.vertex_index].co; h=(v.x-x)*(-sg) if ax=='y' else (v.y-y)*sg; uv.data[li].uv=(r[0]+r[2]*(.5+h/q*.485),r[1]+r[3]*(.5+(v.z-z)/q*.485))
    me.materials.append(s.mat('pa')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None))
s.cyl((x1-1.2,96,DZ+58),13.4,2.4,'steeld','X',None,40,.4); disc(x1-2.5,96,DZ+58,12.6,'clock','x',-1)
# palms in tubs, because somebody thought it would help
def palm(x,y,seed=0):
    q=random.Random(seed); s.lathe((x,y,DZ),[(0,0),(6.4,0),(8.2,13),(8.8,13.4),(8.8,14.6),(7.6,14.6),(7.2,12.6),(0,12.6)],'orange','prop',28); s.lathe((x,y,DZ+12.4),[(0,.4),(7.2,0)][::-1],'soil5',None,20); limb([(x,y,DZ+12),(x+1,y,DZ+26),(x-.4,y+1,DZ+42)],[1.5,1.2,1.0],'beam',9,4)
    for k in range(9):
        a=k*.7+q.random()*.4; l=q.uniform(15,20); up_=q.uniform(4,9); P=[(x-.4+math.cos(a)*l*t,y+1+math.sin(a)*l*t,DZ+42+up_*math.sin(t*2.6)-t*t*7) for t in np.linspace(0,1,7)]; V_=[]; 
        for i,(px,py,pz) in enumerate(P): w=2.4*math.sin(math.pi*(.12+.86*i/6)); V_+=[(px-math.sin(a)*w,py+math.cos(a)*w,pz-w*.35),(px,py,pz+.2),(px+math.sin(a)*w,py-math.cos(a)*w,pz-w*.35)]
        o=mesh('pl',V_,[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(6) for j in(0,1)],None,True); m_=o.modifiers.new('s','SOLIDIFY'); m_.thickness=.12; s.add(o,'leafp',None,'near')
palm(-176,112,1); palm(178,116,2); palm(-178,-116,3)
# ---- the way out
dx=(DX0+DX1)/2; Z=DZ; s.box((dx,y0-1.6,Z+20),(DX1-DX0,2.2,40),'bluep','prop',.2); s.box((dx,y0-1.6,Z+86),(DX1-DX0,2.2,12),'bluep','prop',.2); [s.box((dx+q*19,y0-1.6,Z+60),(10,2.2,41),'bluep','prop',.2) for q in(1,-1)]; s.box((dx,y0-1.8,Z+60),(30,.4,40),'glass',None,0); [s.box((dx+q*25.4,y0-.2,Z+47),(3,4,94),'coping','prop',.3) for q in(1,-1)]; s.box((dx,y0-.2,Z+94),(54,4,4),'coping',None,.3); s.lathe((DX0+4.4,y0+.8,Z+44),[(0,-1.3),(1.3,0),(0,1.3)],'steelb',None,14); glowbox(s,(dx,y0+.6,Z+103),(18,1.2,6),'exitg')
# ---- light: the pool shines by itself; globes on the walls, low; the moon
for x,y in((-150,y0+5),(40,y0+5),(130,y0+5),(x1-5,-100),(x1-5,60),(-20,y1-5),(110,y1-5)): s.box((x,y+(-3.6 if y<-90 and abs(y)>120 else 3.6 if y>120 else 0),DZ+76),(3 if abs(y)>120 else 9,6 if abs(y)>120 else 3,3),'steeld',None,.3); ball(s,(x,y,DZ+72),3.6,'bulbw',lm='none',n=18); s.glow((x,y,DZ+72),'#fff0cc',1.6,.9); light('POINT',(x*.985,y*.97,DZ+68),26000,WARM,4)
moon(s,(0,0,0),(-.70,.55,.52),8)
for a,b in WINX: light('AREA',(x0-12,(a+b)/2,(WZ0+WZ1)/2+4),80000,MOON,46,(40,(a+b)/2,20))
for a,b in WINY: light('AREA',((a+b)/2,y1+12,(WZ0+WZ1)/2+4),80000,MOON,46,((a+b)/2,-20,20))
light('AREA',(0,0,H-10),30000,(.70,.80,1.),180,(0,0,0))
hl=light('AREA',(dx,y0+6,DZ+60),240000,(1.,.76,.46),22,(20,30,20)); s.hall.append(hl)
gablecat(s,-8,119,DZ+14.8,.3,scale=.85)
line(s,'duck',.012,.05,4,10.4); line(s,'ball',.90,.95,4,-10.2); line(s,'marble',.40,.43,5,9.8); line(s,'coin',.60,.64,6,-10)
s.meta['key']=[118,1.5,-66]
s.meta['mach']=dict(k='pool',wl=WL,box=[BX0,BX1,-BY1,-BY0],mat=dict(x0=MX0,x1=MX1,z=-WY,y=MZ,w=14.4,n=10,a=1.8,len=48,per=3.4),board=dict(x0=98,x1=126,z=-SY,y=49.4,w=6.4),jet=dict(x=54,z=80,y=5,per=4.4,l=52),duck=[-20,WL,6])
s.meta.update(title='The swimming pool',moonDir=[-.70,.52,-.55])
if __name__=='__main__': main(s,(10,20,60),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
