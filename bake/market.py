# 3. THE SUPERMARKET, a quarter past five. Up through the grate, down the freezer aisle, back past the cereal, over the checkout and out of the doors.
from homekit import *
s=Room('market',(-200,200,-130,130,128)); r=s.rng; SUN=(.96,-.22,.10); s.meta.update(zs=[1.4,6,14,30,56,84,112],baseSurf='tile'); hour(s,SUN,'#1c2c58','#4a5a8e','#e0906a',.40,1.6,5)
M('rack','paint','#dfe2e2',.4,0,24); M('rackd','paint','#b9382c',.4,0,24); M('wallm','paint','#e3dfd0',.8,0,60,'#d4cfbe'); M('ceil','paint','#aeb0ae',.9,0,60); M('mach','plastic','#e07a1c',.3,0,30); M('belt','rubber','#24262a',.75,0,10); M('conv','plastic','#d8dadb',.35,0,30); M('mat','rubber','#30343a',.95,0,10,surf='rug'); M('icebox','plain','#eef6fa',.5,0,24)
oneway(s,([(-196,86,.2,19,'grate'),(-178,86,.2,19,'grate')],[(-160,86,.05,18,'ttape'),(-138,85,0,17,'ttape'),(-100,78,0,16,'ttape'),(-60,90,0,16,'ttape'),(-20,80,0,16,'ttape'),(30,88,0,16,'ttape'),(66,86,0,16,'ttape'),(92,80,0,16,'ttape'),(108,62,0,17,'ttape'),(108,40,0,17,'ttape'),(94,22,0,17,'ttape'),(66,13,0,16,'ttape'),(30,4,0,16,'ttape'),(-10,16,0,16,'ttape'),(-42,14,0,16,'ttape'),(-84,-1,0,16,'ttape'),(-124,6,0,16,'ttape'),(-152,-6,0,17,'ttape'),(-160,-30,0,17,'ttape'),(-148,-54,0,17,'ttape'),(-122,-66,0,16,'ttape'),(-84,-66,0,16,'ttape'),(-50,-64,0,15,'ttape'),(-38,-64,.3,15,'card'),(0,-64,15,14,'card'),(40,-64,31,14,'card'),(56,-64,36,14,'card'),(62,-64,36.4,14,'belt'),(112,-64,36.4,14,'belt'),(118,-64,36.2,14,'card'),(134,-64,30,14,'card'),(166,-64,8,14,'card'),(182,-64,.3,15,'card'),(188,-64,.05,17,'ttape'),(199,-64,0,18,'ttape')]))
for i in range(len(s.P)):
    x,y,z=s.P[i]
    if s.St[i]=='belt': s.P[i][2]=36.4
    elif s.St[i]=='card' and y<-50: s.P[i][2]=float(np.interp(x,[-40,-32,40,54,64,112,122,134,168,180,186],[.05,1.0,30.5,35.6,36.4,36.4,35.8,31.0,6.0,1.0,.05]))
short(s,[(14,85,0,14),(30,82,0,14),(41,73,0,13),(44,60,.1,13),(44,49,.1,13),(43,37,.1,13),(36,24,0,13),(22,12,0,14)],(12,85),(24,5))
s.build(); s.startline('near'); dome(s,'dawn',SUN,'#c98a8a')
flatp(s,-200,200,-130,130,0,'shopfloor','floor','tile',36); s.box((-187,86,.06),(26,22,.18),'black',None,0,lm='near')
[s.box((-187,86-9.6+q*2.13,.18),(26,.7,.3),'steel',None,0) for q in range(10)]; [s.box((-187+sx*13.4,86,.22),(1.4,24,.5),'steel','tile',.1) for sx in(1,-1)]; light('AREA',(-187,86,3),2600,(.35,.9,.8),14,(-187,86,40))
# ---- the shell: ceiling with tubes, walls, the glass front to the east
flatp(s,-200,200,-130,130,126,'ceil','far','tile',8); s.o[-1]['o'].data.flip_normals()
W=lambda c,d,m='wallm',lm='far':s.box(c,d,m,'prop',0,lm=lm); W((0,131.5,63),(400,3,126)); W((-201.5,0,63),(3,260,126)); W((0,-131.5,63),(400,3,126)); W((201.5,40,63),(3,180,126)); W((201.5,-117,63),(3,26,126)); W((201.5,-77,113),(3,56,26)); W((201.5,-64,103),(5,86,8),'rackd')
lampm(s,'tubew','#f4f7ff',7,4); lampm(s,'tubeoff','#aab2bc',.35,.3); lampm(s,'cold','#d8efff',2.2,1.5)
for j,y in enumerate((86,12,-64)):
    for i,x in enumerate((-160,-96,-32,32,96,160)):
        on=(i,j) in((1,0),(4,0),(0,1),(3,1),(4,2),(1,2)); glowbox(s,(x,y,123.4),(44,3.2,1.2),'tubew' if on else 'tubeoff'); s.box((x,y,125),(48,9,2),'rack',None,.1,lm='far')
        if on: o=light('AREA',(x,y,121),17000,(.93,.96,1.),8,(x,y,0)); o.data.shape='RECTANGLE'; o.data.size=44; o.data.size_y=6; s.glow((x,y,122),'#eaf2ff',3.2,.35)
# ---- freezers along the back wall: cold light behind glass doors
K=[f'pk{i}' for i in range(12)]
s.box((-20,116,3),(300,24,6),'rack','prop',.3); s.box((-20,117,92),(300,26,10),'rackd','prop',.4); s.box((-20,128.6,48),(300,1,84),'icebox',None,0)
for i in range(11): x=-170+i*30; s.box((x,116,47),(1.6,24,84),'rack','prop',.1)
its=[]
for i in range(10):
    x0=-170+i*30; [s.box((x0+15,118,z),(28,17,.7),'rack',None,0) for z in(24,42,60,76)]; glowbox(s,(x0+1.6,107.2,47),(.7,.7,80),'cold'); s.tube([(x0+26.6,103.4,34),(x0+26.6,102.6,36),(x0+26.6,102.6,58),(x0+26.6,103.4,60)],.42,'steel')
    for sg in(0,1): s.box((x0+15+(sg-.5)*28,104.3,47),(1.6,1.4,82),'black',None,0)
    for z in(6.6,87.4): s.box((x0+15,104.3,z),(28,1.4,1.6),'black',None,0)
    for lv,z in enumerate((6.2,24.4,42.4,60.4)):
        k=K[r.randint(0,11)]; its+=[((x0+4.6+q*7,112.5,z+6.6),(5,6.4,13 if lv else 14),-math.pi/2+r.uniform(-.04,.04),k) for q in range(4)]
    if i%2==0: o=light('AREA',(x0+15,108,84),9000,(.74,.9,1.),10,(x0+15,104,0)); o.data.shape='RECTANGLE'; o.data.size=50; o.data.size_y=4
    if i in(2,6): o=light('AREA',(x0+15,101,47),16000,(.74,.9,1.),30,(x0+15,60,0)); o.data.shape='RECTANGLE'; o.data.size=110; o.data.size_y=70
packs(s,its)
# ---- the shelves. In the first one a whole bottom shelf is empty from side to side: the short way
def shelf(cx0,cx1,y,gaps=(),H=76,ends=()):
    L=cx1-cx0; c=(cx0+cx1)/2; its=[]; lv=[3.4,21,38,55]; parts=[]; xs=[cx0]+[q for g in gaps for q in g]+[cx1]
    for a,b in zip(xs[::2],xs[1::2]): s.box(((a+b)/2,y,10.6),(b-a,1.2,21.2),'rack','prop',0); s.box(((a+b)/2,y,1.6),(b-a,25,3.2),'rackd','prop',.2)
    s.box((c,y,49),(L,1.2,56),'rack','prop',0); [s.box((c,y,z-.5),(L,25-(z>21)*3,1.0),'rack','prop',.1) for z in lv[1:]]; s.box((c,y,H+.6),(L,22,1.4),'rackd','prop',.2)
    for x in np.arange(cx0,cx1+1,(L)/round(L/42)): (s.box((x,y,H/2),(1.2,25,H),'rack','prop',.1))
    for g in gaps: s.box(((g[0]+g[1])/2,y,.05),(g[1]-g[0],25,.1),'rackd',None,0)
    for sd in(1,-1):
        for l,z in enumerate(lv):
            x=cx0+1.6
            while x<cx1-4:
                k=K[r.randint(0,11)]; n=r.randint(2,6); w=r.uniform(6.2,8.2); h=r.uniform(10.5,14.4)
                for q in range(n):
                    if x+w>cx1-1: x=1e9; break
                    if x<1e8 and not(l==0 and any(g[0]-1<x+w and x<g[1]+1 for g in gaps)) and r.random()>.045: its.append(((x+w/2,y+sd*(8.3-(z>21)*1.5+r.uniform(-.5,.5)),z+h/2+.1),(5.4,w-.35,h),sd*math.pi/2+r.uniform(-.05,.05),k))
                    x+=w
            for q in np.arange(cx0+8,cx1-4,21): s.box((q,y+sd*(12.7-(z>21)*1.5),z-.3),(5,.2,2.2),'page' if (int(q)%3) else 'tapey',None,0)
    packs(s,its,col='prop'); return its
shelf(-126,74,49,gaps=((30,58),)); shelf(-122,84,-27)
for x,y,rz,k in((-129.5,49,math.pi,'sale'),(87,-27,0,'sale')): sign(s,k,(x,y,63),21,15,rz,'art3',.5,'rack')
for i,(x,y) in enumerate(((-110,86),(-20,10),(-100,-66))): s.artbox((x,y,102),(.8,46,22),{'+x':A3[f'ais{i}'],'-x':A3[f'ais{i}']},'rackd',None,(0,0,0),.1,gloss='art3l',lm='far'); [s.tube([(x,y+q,113),(x,y+q,125)],.2,'steel') for q in(-18,18)]
# ---- end of the aisle: a pyramid of tins, just asking for it
for (cx,cy,n) in((90,51,5),):
    for l in range(n):
        m=n-l
        for a in range(m):
            for b in range(m): s.prop('can',cx+(a-(m-1)/2)*4.1,cy+(b-(m-1)/2)*4.1,l*5.82,r.uniform(0,6))
for x,y in((-154,40),(-150,46),(-157,47)): s.prop('can',x,y,0,r.uniform(0,6))
# ---- a pallet of oranges and a basket somebody left
s.box((134,104,5),(48,30,10),'timber','prop',.4); s.box((134,104,13),(46,28,8),'pine','prop',.4,(0,0,0)); oz=[(134+(a-6)*3.4+(l%2)*1.7,104+(b-3.5)*3.4+(l%2)*1.7,18.0+l*2.7) for l in range(4) for a in range(l,13-l) for b in range(l,8-l)]; [ball(s,p,1.75,'orange',n=12) for p in oz]
s.box((160,40,8),(30,20,.8),'polyR','prop',.2); [s.box((160+a,40+b,12),(c,d,9),'polyR','prop',.1) for a,b,c,d in((0,10,31,1),(0,-10,31,1),(15,0,1,20),(-15,0,1,20))]; s.tube([(145,40,16),(146,40,26),(160,40,31),(174,40,26),(175,40,16)],.8,'black'); s.box((160,40,3.6),(29,19,8),'polyR','prop',.3)
# ---- the machine that mops the floor all night
mx,my,mr=-88,29.2,.12
C,Sn=math.cos(mr),math.sin(mr); Q=lambda a,b,c:(mx+a*C-b*Sn,my+a*Sn+b*C,c)

s.box(Q(0,0,8.5),(40,24,11),'mach','prop',2.4,(0,0,mr)); s.box(Q(-3,0,19),(31,21,12),'conv','prop',2.4,(0,0,mr)); s.box(Q(13,0,27),(5,20,5),'black','prop',1,(0,0,mr)); s.cyl(Q(15,0,3.2),10.5,2.6,'polyB','Z','prop',36,.2); s.cyl(Q(15,0,1.4),10,2.6,'bristle' if 'bristle' in MATS else 'black','Z',None,36,.1); s.box(Q(-23,.6,3),(3,25.6,4),'black','prop',.4,(0,0,mr)); s.cyl(Q(-12,0,26),1.2,5,'steel','Z',None,16,.1); ball(s,Q(-12,0,30.5),2.4,lampm(s,'amber','#ff9a1e',12,7),(1,1,1.2),lm='none'); s.glow(Q(-12,0,31),'#ff9a1e',3.2,1.,'bulb'); light('POINT',Q(-12,0,35),26000,(1.,.5,.10),1.4)
[ball(s,Q(17.6,sg*6,25),1.5,lampm(s,'eyes','#fff2cc',9,6),lm='none') for sg in(1,-1)]; [s.cyl(Q(a,b*12.4,4),4,2,'tyreb','Y',None,22,.3,rot=(0,0,mr)) for a in(-10,) for b in(1,-1)]
o=light('SPOT',Q(21,0,24),60000,(1.,.92,.74),1.2,Q(70,0,0)); o.data.spot_size=1.1; o.data.spot_blend=.7
X=np.linspace(0,1,20); P=np.array([[(-190+u*78,30+6*math.sin(u*3)+v*11-12*u*u,.03) for v in(-1,1)] for u in X]); v_,f_=grid(P); o=mesh('wet',v_,f_,None,False); (o.data.flip_normals() if o.data.polygons[0].normal.z<0 else None); s.add(o,'glassd',None,'near') if False else None
# a yellow board: the floor is wet
yb=(-36,-7); [s.add(mesh('wb',[(yb[0]-7,yb[1]+sg*7,0),(yb[0]+7,yb[1]+sg*7,0),(yb[0]+4.5,yb[1]+sg*.6,25),(yb[0]-4.5,yb[1]+sg*.6,25)],[(0,1,2,3),(3,2,1,0)],None,False),'chuteY','prop') for sg in(1,-1)]; [s.box((yb[0]+a,yb[1]+sg*3.8,13+b),(c,.2,d),'black',None,0,(sg*.26,0,q)) for sg in(1,-1) for a,b,c,d,q in((0,3,1.4,7,0),(0,-3.2,1.4,1.4,0))]
# ---- the checkout: a belt that runs, a scanner that beeps, a till
s.box((88,-64,17.4),(62,17,34.8),'conv','prop',.6); s.box((88,-64,35.4),(62,16.4,1.4),'belt','rubber' if False else 'tile',.3); [s.box((88,-64+sg*8.6,36.2),(62,1.0,2.2),'steel','prop',.2) for sg in(1,-1)]; s.box((88,-83,17),(58,20,34),'rackd','prop',.6); s.box((88,-83,34.6),(60,21,1.2),'conv','prop',.2)
s.box((106,-64,36.08),(9,12,.16),'glassd','tile',0); neontube(s,[(106,-69,36.22),(106,-59,36.22)],lampm(s,'laser','#ff2a1e',14,8),.16); s.glow((106,-64,37.2),'#ff2a1e',.4,.7); light('POINT',(106,-64,39),1500,(1.,.12,.06),.8); sign(s,'barcode',(88,-55.3,24),40,7.3,math.pi/2,'art3',.3,'page')
s.box((104,-82,40),(16,14,10),'black','prop',.6); s.box((104,-80,51),(2,17,12),'black','prop',.5,(0,-.12,.3)); s.box((102.8,-79.6,51),(.4,15,10),lampm(s,'screen','#8fe0c0',2,2),None,0,(0,-.12,.3),'none'); s.cyl((66,-85,62),.8,56,'steel','Z','prop',14,.1); s.box((66,-85,94),(12,12,12),lampm(s,'till','#ffcf5a',4,3),None,.6,lm='none'); sign(s,'open',(72.4,-85,94),12,6.8,0,'art3l',.3,'page'); s.glow((66,-85,94),'#ffcf5a',2.4,.5); light('POINT',(72,-76,90),16000,(1.,.78,.40),5)

for sg in(1,-1):     # what holds the cardboard up
    pass
for x,h in((-14,5.4),(14,16.4),(40,27)): s.box((x,-64,h/2),(11,12,h-1.4),'card','prop',.3); 
for x,h in((134,27),(156,10)): s.box((x,-64,h/2),(10,12,h-1.4),'card','prop',.3)
# ---- sweets by the till, a trolley, a row of baskets
s.box((36,-92,16),(3,38,32),'rack','prop',.2); packs(s,[((39.2,-107+q*5.4,5+l*8.4),(3,4.4,6.4),0,K[(q//2+l*5)%12]) for q in range(7) for l in range(4)],col=None); [s.box((39,-92,1.4+l*8.4),(5,38,.6),'rack',None,0) for l in range(4)]
def trolley(x,y,rz):
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,c); st=lambda *p:s.tube([P(*q) for q in p],.45,'steel',False,'prop' if False else None,6)
    for b in(-10,10): st((-20,b*.9,6),(18,b*.8,6)); st((-22,b,22),(20,b*.84,24)); st((-24,b,38),(22,b*.92,36)); st((-20,b*.9,6),(-24,b,38),(-30,b,42)); st((18,b*.8,6),(22,b*.92,36)); [st((a,b*.98,22.5),(a-.5,b,37.4)) for a in range(-20,20,4)]
    for a in range(-20,22,5): st((a,-9.6,22.4),(a,9.6,22.4))
    [st((22-.04*z,-9,z),(22-.04*z,9,z)) for z in(24,28,32,36)]; [st((-23,-10,z),(-23,10,z)) for z in(24,28,32,36)]; s.tube([P(-30,-11,42),P(-30,11,42)],1.0,'polyR'); [s.cyl(P(a,b,2.4),2.4,1.4,'black','Y',None,18,.1,rot=(0,0,rz)) for a in(-19,18) for b in(-9,9)]; s.box(P(0,0,16),(44,20,34),'steel','prop',0,(0,0,rz),'phys')
trolley(20,-112,.1); trolley(-150,-104,.06); trolley(-128,-103,.06); trolley(-106,-102,.06)
# ---- big windows and the doors: outside the sky has begun to go pink
dz=-64
for sg in(1,-1): s.box((201.5,dz+sg*42,50),(4,5,100),'steel','prop',.3)
for sg,y in((1,dz+31),(-1,dz-31)): s.box((199.6,y,49),(1.0,21,96),'glasst' if 'glasst' in MATS else 'glassd','prop',0,lm='none') if False else None; [s.box((199.6,y+q*10.4,49),(2,1.6,98),'steel','prop',.2) for q in(1,-1)]; [s.box((199.6,y,z),(2,22,1.8),'steel',None,.2) for z in(1.4,97)]
s.box((186,dz,.18),(24,58,.36),'mat','tile',.1); sign(s,'push',(198.4,dz+31,40),11,4.8,math.pi,'art3',.3,'page')
s.box((196,dz,101),(4,20,4),'black',None,.6); ball(s,(193.8,dz,101),.8,lampm(s,'sens','#36ff7a',10,6),lm='none'); s.glow((193.4,dz,101),'#36ff7a',.8,.7)
for i,y in enumerate((-20,30,80)): s.box((200,y+3,60),(1.4,44,64),'glassd','prop',0) if False else s.box((199.7,y+3,60),(.6,44,64),'nightsky',None,0,lm='none'); [s.box((199,y+3+q*22,60),(2.4,1.8,66),'steel',None,.2) for q in(1,-1)]; [s.box((199,y+3,60+q*33),(2.4,46,1.8),'steel',None,.2) for q in(1,-1)]
o=light('AREA',(205,dz,56),42000,(1.,.56,.42),30,(120,dz,0)); o.data.shape='RECTANGLE'; o.data.size=60; o.data.size_y=90
lost(s,(199.2,-14,40),math.pi,13); s.o[-1]['lm']='near'; sign(s,'market',(-20,129.6,108),108,17.6,-math.pi/2,'art3l',.5,'rackd')
s.sheet(*np.meshgrid(np.linspace(203,326,4),np.linspace(-126,40,4),indexing='ij'),np.full((4,4),-.2),lampm(s,'outside','#7d6a78',.3,.55),None,'none')
yb=(-36,-7); lampm(s,'yellowb','#f0b92e',.5,.55); [thin(s,[(yb[0]-7,yb[1]+sg*7,0),(yb[0]+7,yb[1]+sg*7,0),(yb[0]+4.5,yb[1]+sg*.6,25),(yb[0]-4.5,yb[1]+sg*.6,25)],'yellowb',.5,'none') for sg in(1,-1)]
s.meta.update(title='Supermarket',noend=1,belt=[62,112,-(-64),36.4,14])
if __name__=='__main__': main(s,(20,10,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=1024,farsize=512)
