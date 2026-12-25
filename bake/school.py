# The classroom at night. The road leaves the floor: up on the desks, over the wall under the windows, across the blackboard, over the map, and down again. The walls hold cars like a magnet (src/sim/town.js). 1 unit = 2 cm.
from farkit import *
s=Room('school',(-172,172,-122,122,114)); rnd=random.Random(3)
DZ=36.; WX,EX,NY=-170.55,170.55,120.55; BY=120.0; B0,B1,BZ0,BZ1=-66,108,44.5,102      # desks, the walls, the blackboard
PR=.07      # so far does the road stand in front of the blackboard and the map where it ends on them
def arc(cx,cy,r,a0,a1,z0,z1,n,w,st,b): return [(cx+r*math.cos(a),cy+r*math.sin(a),z0+(z1-z0)*k/(n-1),w,st,b) for k,a in enumerate(np.linspace(math.radians(a0),math.radians(a1),n))]
s.course([[(88,-101,0,16,'tape'),(66,-101,0,16,'tape'),(43,-96,0,15,'tape'),(27,-82,0,14.5,'tape'),(22,-64,.02,14,'card'),(22,-40,8.6,13,'card'),(22,-10,20.4,13,'card'),(22,18,31.2,13,'card'),(21.8,33,35.8,13,'card'),(21.2,36.5,DZ+.06,13,'card'),(19.5,42,DZ,13.5,'ttape'),(12,55,DZ,14,'ttape'),(-3,61,DZ,14,'ttape'),(-24,61.5,DZ,14,'ttape'),(-36,61.5,DZ+.1,14,'card'),(-46,61.5,DZ+1.9,14.5,'card'),(-54,61.5,DZ+4.2,15,'air'),(-64,61.3,DZ+4.5,17,'air'),(-73,61,DZ,18,'ttape'),(-86,60,DZ,17,'ttape'),(-101,53,DZ,15.5,'ttape'),(-109,38,DZ,14,'ttape'),(-110,28,DZ+.06,13,'card'),(-110,17,DZ+1.7,12.5,'card'),(-110,5.5,DZ+.06,12.5,'ttape'),(-110,-8,DZ,13,'ttape'),(-110,-21,DZ,13,'ttape'),(-110,-28.6,DZ+.06,13,"plastic",0),(-111,-46,33,13,'plastic',10),(-117,-64,30,13,'plastic',30),(-129,-74,28,13,'plastic',46),(-143,-76,27,13,'plastic',62),(-157,-68,27,13,'plastic',76),(-167,-52,28.5,13,'plastic',86),(WX,-32,31,13,'plastic',90),(WX,0,37,13,'plastic',90),(WX,40,43,13,'plastic',90),(WX,74,45,13,'plastic',90)]
  +arc(WX+27,NY-27,27,180,90,46,50,5,13,'plastic',90)+[(-112,NY,53,13,'plastic',90),(-84,NY,60,13,'plastic',90),(B0-5,BY-PR,65.1,13.5,'plastic',90),(B0+3,BY-PR,68,14.5,'plastic',90),(B0+9,BY-PR,70.2,15,'plastic',90),(B0+10,BY-PR,70.6,15,'ttape',90),(B0+14,BY,72.2,15,'ttape',90),(-36,BY,80,15.5,'ttape',90),(-14,BY,81.5,15,'ttape',90),(8,BY,70,14.5,'ttape',90),(28,BY,61,15,'ttape',90),(50,BY,66,14.5,'ttape',90),(70,BY,80,14.5,'ttape',90),(90,BY,82,15,'ttape',90),(B1-8,BY,79,15,'ttape',90),(B1-4,BY,77.4,14.6,'ttape',90),(B1-3,BY-PR,77,14.5,'plastic',90),(B1+5,BY-PR,74.2,13.5,'plastic',90),(128,NY,67,13,'plastic',90)]
  +arc(EX-27,NY-27,27,90,0,61,55,5,13,'plastic',90)+[(EX,82,53,13,'plastic',90),(170-PR,73,52.1,13.5,'plastic',90),(170-PR,66,51.5,14.5,'plastic',90),(170-PR,60,51.1,14.9,'plastic',90),(170-PR,59,51,15,'ttape',90),(170,57,51,15,'ttape',90),(170,38,56,15.5,'ttape',90),(170,16,57,15.5,'ttape',90),(170,-6,46,15,'ttape',90),(170,-15,40.5,15,'ttape',90),(EX-.61,-19,38.2,14.5,'plastic',90),(170-PR,-27.5,32.6,14,'plastic',90),(EX-.35,-34,28.8,13.5,'plastic',90),(EX,-44,23,13,'plastic',90),(169.6,-56,16.6,13,'plastic',86),(166,-70,11,13,'plastic',72),(158,-83,7.4,13,'plastic',52),(146,-93,4,13.5,'plastic',30),(131,-99,1.4,14.5,'plastic',11),(116,-101,.05,15.5,'tape',0)]])
sheet_of('school'); A=s.ART; x0,x1,y0,y1,H=s.B
M('lino','slabs','#b9b08c',.42,0,60,'#8f8a72',surf='tile'); M('swall','plaster','#c9c39a',.9,0,50,'#b3ad88'); M('swall2','paint','#5f8074',.55,0,30,'#567468'); M('desk','wood','#d9a565',.40,0,30,'#c08f55'); M('metalg','plain','#5d7f78',.45,.3,16); M('chalkm','fabric','#f2f3ec',1,0,8,'#eef0e8'); M('chairb','plastic','#2f6f9a',.4,0,20); M('chairr','plastic','#c0532f',.4,0,20); M('felt','fabric','#3a3f4a',1,0,8); M('radi','paint','#e6e2d2',.45,0,24); M('corkb','cork' if 'cork' in MATS else 'plaster','#b98a58',.95,0,16,'#a87a4c'); M('globem','plain','#d9a63a',.3,1,16)
for k,c in enumerate(('#c5202e','#2a5da8','#e8b23a','#2f8a5a')): M(f'bag{k}','fabric',c,.9,0,9); M(f'mag{k}','plastic',c,.25,0,14)
_t=s.tapes
def tapes(idx,lm,m='tape',top=None):     # on the blackboard the lines are chalk
    if s.U[idx[len(idx)//2]][2]>.5: return _t(idx,lm,m,top)
    _t(idx,lm,'chalkm' if abs(s.P[idx[5]][1]-BY)<1 else 'tapey',top)
s.tapes=tapes; s.sew=5; s.build('plastic'); s.startline()
from functools import partial; spot_=partial(spot_,s); limb=partial(limb,s); loft=partial(loft,s)
lamp(s,'exitg','#40ffa0',2.4,2); lamp(s,'bulbw','#ffcf8a',9,8); lamp(s,'aqual','#a8f0ff',5,3)
WARM=(1.,.76,.48); MOON=(.50,.66,1.); HP=math.pi/2
# ---- the room
DX0,DX1=104,146      # the door in the back wall
WINS=[(-86,-22),(-8,56)]; WZ0,WZ1=60,106
shell(s,'lino','swall','swall2','ceil',win=[('-x',a,b,WZ0,WZ1) for a,b in WINS],door=[('-y',DX0,DX1,0,88)],skh=5)
for a,b in WINS: window(s,'-x',a,b,WZ0,WZ1,4,2,4)
for (u,v,ax,at,sg) in((x0,x1,1,y1,1),(y0,y1,0,x1,1),(y0,y1,0,x0,-1),(x0,DX0-3,1,y0,-1),(DX1+3,x1,1,y0,-1)):       # green paint up to a man's hip, with a rail
    c=[at-sg*.10,(u+v)/2]; d=[.2,v-u]; q=lambda z,h,t,m: s.box((*([at-sg*t/2,(u+v)/2] if ax==0 else [(u+v)/2,at-sg*t/2]),z),(*([t,v-u] if ax==0 else [v-u,t]),h),m,None,0,lm='near'); q(22,34,.2,'swall2'); q(39.6,1.2,.24,'desk')
# ---- brackets that hold the track to the wall
def bracket(i):
    p,u,r,t=s.P[i],s.U[i],s.R[i],s.T[i]; w=s.Wd[i]/2; ax=0 if abs(u[0])>abs(u[1]) else 1; wall=(x0 if u[0]>0 else x1) if ax==0 else (y0 if u[1]>0 else y1); g=abs(p[ax]-wall)
    if g<.9: return
    rz=math.atan2(t[1],t[0]); 
    for e in(-w*.6,w*.6): q=p+r*e-u*(g/2+.2); s.box(tuple(q),(1.6,g,1.6) if True else None,'steel',None,.1,(0,0,rz))
# ---- posts under the road where it stands free
def post(i,e=0):
    p=s.P[i]-s.U[i]*.8+s.R[i]*e; z=p[2]-1.9*min(2,math.sqrt(1-s.U[i][2]**2)/s.U[i][2])      # lower where the road leans, or the top looks through it
    if z<3: return
    s.cyl((p[0],p[1],(z-1.0)/2),1.1,z-1.0,'plasticb','Z','prop',18,.1); s.cyl((p[0],p[1],.5),3.4,1,'plasticb','Z','prop',26,.3); s.box((p[0],p[1],z-.9),(2.6,2.6,1.6),'plasticb',None,.3)
n=len(s.P); L=s.L
for idx in s.segs(('plastic',)):
    for i in idx[14:-6:26]:
        if s.U[i][2]<.25: bracket(i)
        elif s.U[i][2]<.97 and s.P[i][2]>5: post(i)
# ---- the blackboard: slate in a wooden frame, a shelf for the chalk, the alphabet above it
ZC=(BZ0+BZ1)/2; o=s.artbox(((B0+B1)/2,BY+1.0,ZC),(B1-B0,2,BZ1-BZ0),{'-y':A['board']},'black','slate',bev=0,gloss='pa')
for z,h in((BZ1+1.1,2.2),(BZ0-1.1,2.2)): s.box(((B0+B1)/2,BY+.7,z),(B1-B0+4.4,2.6,h),'desk','prop',.2)
ZI,ZO=s.P[s.near(B0,BY)][2],s.P[s.near(B1,BY)][2]
for x,z in((B0-1.1,ZI),(B1+1.1,ZO)):      # the frame is open where the road comes in and goes out
    for a,b in((BZ0,z-9),(z+9,BZ1)): s.box((x,BY+.7,(a+b)/2),(2.2,2.6,b-a),'desk','prop',.2)
s.box(((B0+B1)/2,BY-1.6,BZ0-2.0),(B1-B0-8,4.4,.8),'desk','prop',.2); s.box(((B0+B1)/2,BY-3.7,BZ0-1.4),(B1-B0-8,.5,1.4),'desk',None,.15)
for x,c,l in((-50,'chalkm',5),(-42,'chalkm',3.4),(-20,'mag2',4.4),(38,'chalkm',5),(46,'mag0',3),(60,'chalkm',4.2),(84,'mag1',4.6)): s.cyl((x,BY-1.8,BZ0-1.05),.55,l,c,'X',None,12,.08)
for h,xc in((0,-24),(1,66)): s.artbox((xc,y1-.3,108.2),(88,.6,7),{'-y':A[f'abc{h}']},'white',None,bev=0,gloss='pa')
for x,z,k in((-23,71.4,0),(30,70.8,2),(33.5,72.2,1),(73,69,3),(-52,86,1),(101,92,0)):      # magnets: those beside the road narrow it a little
    s.cyl((x,BY-.8,z),1.7,1.6,f'mag{k}','Y','prop',26,.4)
# ---- the map on the other wall
MY0,MY1,MZ0,MZ1=-26,68,30,82; s.artbox((171,(MY0+MY1)/2,(MZ0+MZ1)/2),(2,MY1-MY0,MZ1-MZ0),{'-x':A['map']},'page','paper',bev=0,gloss='pa'); s.cyl((170.4,(MY0+MY1)/2,MZ1+1.0),1.1,MY1-MY0+5,'desk','Y',None,16,.2); s.box((171,(MY0+MY1)/2,MZ0-.8),(2,MY1-MY0,1.6),'desk',None,.3)
[ball(s,(170.4,(MY0+MY1)/2+q*((MY1-MY0)/2+3),MZ1+1.0),1.6,'globem',n=14) for q in(1,-1)]
# ---- desks and chairs
def table(x,y,w,d,z=DZ,top='desk',leg='metalg',shelf=True):
    s.box((x,y,z-.7),(w,d,1.4),top,'wood',.25); [s.box((x+a*(w/2-2.2),y+b*(d/2-2.2),(z-1.4)/2),(1.6,1.6,z-1.4),leg,'prop',.2) for a in(1,-1) for b in(1,-1)]; [s.box((x,y+b*(d/2-2.2),z-3.2),(w-5,.9,2.2),leg,None,.1) for b in(1,-1)]
    if shelf: s.box((x,y,z-6.4),(w-6,d-6,.6),leg,None,.1)
def chair(x,y,rz,m='chairb',z=0):
    Q=seat(s,x,y,z,rz); R=(0,0,rz); s.box(Q(0,0,20.6),(16,16,1.0),m,'prop',.4,R); s.box(Q(-8.2,0,34),(1.0,15,9),m,'prop',.4,(0,-.12,rz)); [s.tube([Q(a*6.6,b*6.6,20),Q(a*7.6,b*7.4,0)],.55,'metalg',False,'prop') for a in(1,-1) for b in(1,-1)]; [s.tube([Q(-6.6,b*6.6,20),Q(-8.2,b*6.6,30),Q(-8.6,b*6.6,37)],.5,'metalg') for b in(1,-1)]
table(-4,58,100,44,DZ,'oak','walnut',False); s.box((-4,79,17.5),(88,1.2,34),'walnut','prop',.2)            # the teacher's
[s.box((32+dx,58,16.5),(24,38,31),'walnut','prop',.4) for dx in(0,)]; 
for z in(8,17,26): s.box((44.5,58,z),(1,30,7.4),'oak',None,.3); s.lathe((45.5,58,z),[(0,-.6),(.7,0),(0,.6)],'globem',None,12)
table(-107,52,78,52); table(-110,-11.2,46,37.6); 
SD=[(76,34,0),(130,34,1),(76,-14,1),(130,-14,0),(76,-51,0),(-30,-6,1),(-36,-52,0)]
for x,y,k in SD: table(x,y,44,28); q=5 if y==-6 else 13 if (x,y)==(76,-14) else 0; chair(x-10,y-25+q,HP,('chairb','chairr')[k]); chair(x+11,y-24+q,HP+rnd.uniform(-.25,.25),('chairb','chairr')[1-k]) if y>-50 else None
chair(-110,-34 if False else 88,-HP,'chairr'); chair(-4,94,-HP,'chairr')
def stackb(x,y,z,n,rz=0,w=15,l=20,t=.9,seed=0):
    q=random.Random(seed*7+n); h=z
    for i in range(n): tt=t*q.uniform(.8,1.3); s.artbox((x+q.uniform(-.5,.5),y+q.uniform(-.5,.5),h+tt/2),(w,l,tt),{'+z':A[f'ex{q.randrange(4)}'],'*':[A['page'][0]+.02,A['page'][1]+.02,.004,.004]},'page','prop',(0,0,rz+q.uniform(-.12,.12)),.05,gloss='pa'); h+=tt+.02
    return h
h=stackb(38,71,DZ,9,.1,seed=1); s.lathe((38,71,h),[(0,0),(1.2,.1),(2.5,1.2),(2.7,2.6),(1.9,4.0),(.5,4.0),(0,3.6)],'xred','prop',22); s.tube([(38,71,h+3.7),(38.3,71.2,h+5.2)],.16,'bark')
stackb(76,40,DZ,4,.2,seed=2); stackb(130,30,DZ,3,-.3,seed=3); stackb(-30,-4,DZ,5,.5,seed=4); stackb(130,-12,DZ,6,-.1,seed=5); stackb(-134,66,DZ,8,.15,seed=6); stackb(-130,-3,DZ+0,0)
s.artbox((-14,46,DZ+.10),(12,17,.12),{'+z':A['page']},'page',None,(0,0,.3),0,gloss='pa') if False else None
# the globe: the drawing goes round it once
def ball_uv(o,c,r):
    me=o.data; uv=(me.uv_layers.get('uv0') or me.uv_layers.new(name='uv0')).data; e=next(q for q in s.o if q['o'] is o); e['m']='*'; me.materials.clear(); me.materials.append(s.mat('pg'))
    for q in me.polygons:
        P=[me.vertices[me.loops[l].vertex_index].co for l in q.loop_indices]; P=[Vector(v) for v in P]; a=[math.atan2(v.y,v.x)/(2*math.pi)+.5 for v in P]
        if max(a)-min(a)>.5: a=[x+1 if x<.5 else x for x in a]; a=[x-(max(a)-1 if max(a)>1 else 0) for x in a]
        for l,x,v in zip(q.loop_indices,a,P): uv[l].uv=(r[0]+x*r[2],r[1]+(.5+math.asin(max(-1,min(1,v.z/v.length)))/math.pi)*r[3])
gx,gy=6,74.5; s.lathe((gx,gy,DZ),[(0,0),(5.4,0),(5.2,.8),(1.2,1.6),(.8,4.6),(0,4.6)],'walnut','prop',28); g=s.lathe((gx,gy,DZ+13),[(8.4*math.sin(b),-8.4*math.cos(b)) for b in np.linspace(0.02,math.pi-.02,17)],'pg','prop',36); ball_uv(g,(gx,gy,DZ+13),A['globe'])
s.tube([(gx+8.8*math.sin(a),gy,DZ+13-8.8*math.cos(a)) for a in np.linspace(.0,math.pi,16)],.45,'globem')
# pencils in a pot, a ruler, crayons
def pencil(p,d,l,m,r=.62):
    d=np.array(d,float); d/=np.linalg.norm(d); p=np.array(p,float); q=lambda a,b,ra,rb,mm: s.lathe(tuple(p),[(ra,a),(rb,b)],mm,None,6)
    o=[q(0,l,r,r,m),s.lathe(tuple(p),[(r,l),(.18,l+2.4)],'pine',None,6),s.lathe(tuple(p),[(.2,l+2.3),(0,l+3.0)],m,None,6),s.lathe(tuple(p),[(0,-.01),(r,0)],'pine',None,6)]
    e=Vector(d).to_track_quat('Z','Y'); 
    for k in o: k.rotation_mode='QUATERNION'; k.rotation_quaternion=e
s.lathe((26,74,DZ),[(0,0),(3.2,0),(3.4,8.6),(3.0,8.6),(2.9,.6),(0,.6)],'mag1','prop',26)
for k in range(7): a=k*.9; pencil((26+math.cos(a)*1.4,74+math.sin(a)*1.4,DZ+1),(math.cos(a)*.22,math.sin(a)*.22,1),11+k%3,('mag0','mag2','mag3','mag1','xred')[k%5])
pencil((-60 if False else 88,28,DZ+.6),(1,.3,0),13,'mag2'); pencil((66,-20,DZ+.6),(1,-.5,0),13,'mag0'); pencil((-126,44,DZ+.6),(.2,1,0),12,'mag3')
s.artbox((130,44,DZ+.25),(38,3.6,.4),{'+z':A['ruler']},'pine',None,(0,0,.04),0,gloss='pa')
# ---- bags, coats' hooks and cupboards at the back
def bag(x,y,z,rz,k,h=17):
    Q=seat(s,x,y,z,rz); m=f'bag{k}'; s.box(Q(0,0,h*.48),(8.6,14,h*.92),m,'prop',2.4,(0,0,rz),seg=4); s.box(Q(5.0,0,h*.30),(3.2,11,h*.44),f'bag{(k+1)%4}',None,1.2,(0,0,rz),seg=3); s.tube([Q(0,-2.4,h*.92),Q(0,-2,h*1.08),Q(0,2,h*1.08),Q(0,2.4,h*.92)],.4,m); s.box(Q(4.4,0,h*.64),(.5,12.6,.5),'globem',None,.1,(0,0,rz)); [s.tube([Q(-4.2,e*4,h*.86),Q(-6.2,e*4.4,h*.6),Q(-4.4,e*4.4,h*.2)],.55,m) for e in(1,-1)]
bag(47,-6,0,.4,0); bag(-66,-44,0,2.6,2); bag(103,38,0,1.57,1); bag(157,-34,0,2.9,3); bag(-14,-56,0,.2,1); bag(-86,-112,0,1.4,0); bag(-62,-113,0,1.7,3)
# cupboard along the back wall, with an aquarium
CX=-8; s.box((CX,-114.5,14),(72,15,28),'oak','prop',.4); [s.box((CX+q*17.6,-106.7,14),(16.6,.8,24),'desk',None,.3) for q in(-1.5,-.5,.5,1.5)]; [s.lathe((CX+q*17.6+6,-106.0,15),[(0,-.7),(.8,0),(0,.7)],'globem',None,10) for q in(-1.5,-.5,.5,1.5)]
ax_=CX-14; s.box((ax_,-114,28.6),(30,13,1.2),'black','prop',.2); s.box((ax_,-114,46.6),(30,13,1.6),'black','prop',.2); [s.box((ax_+a*14.6,-114+b*6.1,37.6),(.8,.8,17),'black',None,.1) for a in(1,-1) for b in(1,-1)]; s.box((ax_,-114,37),(28.6,11.6,15.6),'glass','prop',.1); s.box((ax_,-114,30.2),(28.6,11.6,2),'sand',None,.3); s.box((ax_,-119.9,37.6),(28,.4,15),'aqual',None,0,lm='none')
[limb([(ax_+x,-114+y,31),(ax_+x+.6,-114+y,35),(ax_+x-.5,-114+y,31+h)],[.8,.7,.2],'leaf',6,4) for x,y,h in((-10,2,10),(-8,-1,8),(6,2,11),(9,0,7))]
s.lathe((CX+20,-114,28),[(0,0),(4,0),(5.2,7),(4.8,7),(3.8,.8),(0,.8)],'terra','prop',26); [limb([(CX+20,-114,34),(CX+20+math.cos(a)*4,-114+math.sin(a)*3,40+k%3),(CX+20+math.cos(a)*8,-114+math.sin(a)*4,36+k%4*2)],[.5,1.6,.2],'leaf',7,4) for k,a in enumerate(np.linspace(0,6,9))]
for k,(x,z) in enumerate(((-150,62),(-128,66),(-150,84),(-128,88))): s.artbox((x,y0+.3,z),(19,.5,14.6),{'+y':A[f'kid{k}']},'white',None,(0,(-.05,.04,.03,-.04)[k],0),0,gloss='pa')
for k,x in enumerate((-104,-90,-76,-62)): s.tube([(x,y0+.2,52),(x,y0+2.6,51),(x,y0+3.2,52.6)],.35,'globem')
s.box((-83,y0+.5,52),(56,1,3),'desk',None,.2); 
s.artbox((-38,y0+.3,74),(34,.5,34),{'+y':A['times']},'white',None,(0,0,0),0,gloss='pa'); s.artbox((14,y0+.3,72),(26,.5,34),{'+y':A['rules']},'white',None,(0,0,0),0,gloss='pa'); s.artbox((52,y0+.3,72),(26,.5,34),{'+y':A['carpost']},'white',None,(0,0,0),0,gloss='pa')
for k,(y,z) in enumerate(((-58,62),(-84,70))): s.artbox((x1-.3,y,z),(.5,20,15.4),{'-x':A[f'kid{4+k}']},'white',None,((.04,-.05)[k],0,0),0,gloss='pa')
s.artbox((-120,y1-.6,92),(1.2,1.2,1.2),{'*':A['border']},'white',None); s.lathe((-118,y1-2.2,96),[(0,0)],'black') if False else None
s.cyl((-118,y1-1.2,96),9.6,2.4,'black','Y',None,40,.4); s.add((lambda o:(setattr(o,'location',(-118,y1-2.5,96)),o)[1])(box('ck',(0,0,0),(.1,.1,.1),None)),'black',None); 
ck=mesh('clk',[(-118+9*math.cos(a),y1-2.46,96+9*math.sin(a)) for a in np.linspace(0,2*math.pi,40,endpoint=False)],[tuple(range(40))],None,False); uv=ck.data.uv_layers.new(name='uv0'); r_=A['clock']
if ck.data.polygons[0].normal.y>0: ck.data.flip_normals()
for li,lo in enumerate(ck.data.loops): v=ck.data.vertices[lo.vertex_index].co; uv.data[li].uv=(r_[0]+r_[2]*((v.x+118)/18.4+.5),r_[1]+r_[3]*((v.z-96)/18.4+.5))
ck.data.materials.append(s.mat('pa')); s.o.append(dict(o=ck,m='*',col=None,lm='near',cm=None))
# ---- the door: light from the corridor comes through its window
dx=(DX0+DX1)/2; s.box((dx,y0-1.6,18),(DX1-DX0,2.2,36),'oak','prop',.2); s.box((dx,y0-1.6,82),(DX1-DX0,2.2,12),'oak','prop',.2); [s.box((dx+q*17,y0-1.6,56),(8,2.2,41),'oak','prop',.2) for q in(1,-1)]; s.box((dx,y0-1.8,56),(26,.4,40),'glass',None,0); [s.box((dx+q*22.4,y0-.2,45),(3,4,90),'desk','prop',.3) for q in(1,-1)]; s.box((dx,y0-.2,90),(48,4,4),'desk',None,.3); s.lathe((DX0+4.4,y0+.8,40),[(0,-1.3),(1.3,0),(0,1.3)],'globem',None,14)
s.artbox((dx,y0-.27,80),(24,.5,8),{'+y':A['door']},'black',None,bev=0,gloss='pa'); glowbox(s,(dx,y0+.6,99),(16,1.2,6),'exitg')
# ---- lamps in the ceiling (off), the lamp on the teacher's desk (on)
for y in(-50,30):
    for x in(-90,10,110): s.box((x,y,H-9),(46,8,2.4),'white',None,.5); s.box((x,y,H-10.4),(43,6,.6),'page',None,.2); [s.tube([(x+q*16,y,H),(x+q*16,y,H-8)],.2,'steel') for q in(1,-1)]
lx,ly=-20,75; s.lathe((lx,ly,DZ),[(0,0),(4.2,0),(4.0,1.0),(.6,1.6),(0,1.6)],'xgreen','prop',26); s.tube([(lx,ly,DZ+1),(lx,ly-.5,DZ+14),(lx+3,ly-5,DZ+20)],.5,'globem',False,'prop'); s.lathe((lx+4,ly-7,DZ+16.5),[(6.4,0),(3.0,5),(1.0,6),(.8,5.6),(2.7,4.6),(6.1,0)],'xgreen',None,28); bulb(s,(lx+4,ly-7,DZ+17.6),'#ffcf8a',24000,1.1,2.6)
# ---- light: the moon through the two windows, the corridor, a little of everything
moon(s,(0,0,0),(-.80,.18,.47),8)
for a,b in WINS: light('AREA',(x0-14,(a+b)/2,(WZ0+WZ1)/2+8),100000,MOON,50,(60,(a+b)/2,20))
light('AREA',(0,0,H-3),36000,(.62,.70,1.),160,(0,0,0)); light('AREA',(20,60,H-4),62000,(.8,.86,1.),70,(20,122,70)); light('AREA',(110,20,H-4),42000,(1.,.86,.7),60,(172,20,56)); light('POINT',(ax_,-112,44),16000,(.55,.9,1.),3)
hl=light('AREA',(dx,y0+6,56),260000,(1.,.76,.46),22,(0,60,6)); s.hall.append(hl)
s.supports(18,('card',),('books','blocks'),2.6)
gablecat(s,-108,-111,40 if False else 0,1.2,scale=1.05)
line(s,'marble',.025,.05,5,-10); line(s,'domino',.02,.05,8,10); line(s,'block',.985,1.01,3,-10.6)
s.meta['key']=[-55,1.5,113]; s.meta['grid']=[4,3.6]      # the slide ends 28 behind the line
s.meta['mach']=dict(k='school',erase=dict(x=6,z=-BY,y=74,a=17,per=6.4),box=[7.4,2.6,3.6],fish=[ax_,38,114,9,2.6])
s.meta.update(title='The classroom',stick=1,moonDir=[-.8,.47,-.18])
if __name__=='__main__': main(s,(10,0,52),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
