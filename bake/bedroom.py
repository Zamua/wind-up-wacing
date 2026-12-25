from common import *
s=Room('bedroom',(-105,112,-92,92,116)); s.bg.inputs[1].default_value=.12
BX0,BX1,BY0,BY1,BZ=2,102,40,89,23.5
def quiltz(x,y):   # somebody is asleep under here
    X,Y=np.asarray(x,float),np.asarray(y,float); leg=5.5*np.exp(-((Y-76)/5.5)**2)*sstep(14,30,X)*(1-sstep(70,80,X)); knee=4.5*np.exp(-(((X-44)/9)**2+((Y-74)/7)**2)); body=4.5*np.exp(-((Y-76)/8)**2)*sstep(52,64,X)*(1-sstep(84,92,X)); w=(np.sin(X*.42+Y*.13)*.28+np.sin(X*.17-Y*.38+1)*.35)*sstep(0,6,X-BX0); return BZ+.5+leg+knee+body+w*(.35+.65*sstep(58,70,Y))
s.course([[(14,-72,0,16,'tape'),(48,-73,0,16,'tape'),(78,-68,0,15,'tape'),(94,-46,.02,12,'card'),(97,-22,5,12,'card'),(94,4,13,12,'card',-4),(82,28,21.5,12,'card',-6),(74,42,24.9,12.5,'card'),(64,53,24.4,15,'soft'),(44,57,24.2,15,'soft'),(22,57,24.2,15,'soft'),(4,57,24.4,15,'soft'),(-3,57,24.4,14,'air'),(-20,57,12.4,17,'card'),(-34,57,7.2,17,'card'),(-54,57,.02,15,'tape'),(-76,50,0,14,'tape'),(-88,30,0,13,'tape'),(-90,12,.02,10.5,'plastic'),(-90,4,.02,10.5,'plastic'),('loop',9.5,-13)],
 [(-77,2,.02,10.5,'plastic'),(-77,-9,.02,10.5,'plastic'),('loop',9.5,-13)],
 [(-64,-11,.02,10.5,'plastic'),(-63,-22,.02,11,'plastic'),(-54,-39,0,14,'tape'),(-30,-44,0,14,'tape'),(4,-42,0,14,'tape'),(38,-30,0,14,'tape'),(60,-6,0,14,'tape'),(71,24,0,13,'tape'),(70,54,0,13,'tape'),(52,72,0,13,'tape'),(29,68,0,13,'tape'),(20,48,0,13,'tape'),(12,22,0,13,'tape'),(-4,2,0,13,'tape'),(-19,-10,.02,12,'card'),(-27,-26,5.0,12,'card'),(-29,-42,7.4,12,'card'),(-25,-58,3.6,12,'card'),(-13,-69.5,.02,13,'tape')]])
s.over=[(24,-22,46.5,33.5,.10,.075,(.6,.6))]; s.soft=lambda x,y: float(quiltz(x,y))+.03 if 4.2<x<84 and 41<y<84 else float('nan')
s.build('plasticb',(94,67,336)); s.startline()
shell(s,'carpet','wallb',win=[('+x',-52,-8,36,92)],door=[('-x',-84,-42,0,98)]); window(s,'+x',-52,-8,36,92,2,3); curtain(s,107,-60,15,4,99,'curtain2' if 'curtain2' in MATS else 'fabric2'); curtain(s,107,0,15,4,99,'fabric2','y',3); s.tube([(107,-71,99.5),(107,12,99.5)],.7,'white')
s.box((-106.5,-86,49),(4,3.4,100),'white',None,.3); s.box((-106.5,-40,49),(4,3.4,100),'white',None,.3); s.box((-106.5,-63,99.6),(4,53,3.4),'white',None,.3); s.box((-121,-63,-1.5),(30,60,3),'floorwood',None,0,lm='near'); s.box((-136,-63,60),(2,80,124),'wallb',None,0,lm='near'); hl=light('AREA',(-121,-63,92),260000,(1.,.72,.42),10,(-90,-50,0)); hl2=light('SPOT',(-133,-74,60),900000,(1.,.70,.40),2,(-40,-40,0)); hl2.data.spot_size=1.1; hl2.data.spot_blend=.5; s.hall+=[hl,hl2]; s.meta['door']=[-106,10,63]
# the road mat
s.decal((24,-22,.07),(92,66),s.ART['mat'],.10); s.box((24,-22,.02),(93,67,.06),'cream',None,0,(0,0,.10),'share')
# bed
for x in(BX0+.6,BX1-.4):
    for y in(BY0+.6,BY1-1.4): s.cyl((x,y,(30 if x>50 else 15) if x<50 else 21),1.7,30 if x<50 else 42,'white','Z','prop',28,.1); s.lathe((x,y,30 if x<50 else 42),[(0,3.4),(1.4,3),(2,1.8),(1.7,.6),(1.2,0)],'white',None,24)
s.box(((BX0+BX1)/2,(BY0+BY1)/2,13.4),(BX1-BX0,BY1-BY0-2,4),'white','prop',.3); s.box(((BX0+BX1)/2,(BY0+BY1)/2,19.3),(BX1-BX0-4.6,BY1-BY0-3.4,8.2),'sheet','cloth',1.8,seg=4)
[s.box((BX1-.6,(BY0+BY1)/2,z),(1.2,BY1-BY0-4,3.2),'white','prop',.3) for z in(28,34,40)]; [s.cyl((BX1-.6,BY0+6+i*6.2,31),.6,18,'white','Z',None,14,0) for i in range(7)]; s.box((BX0+.6,(BY0+BY1)/2,18.5),(1.4,BY1-BY0-4,6),'white','prop',.3)
n=110; X,Y=np.meshgrid(np.linspace(BX0-1.6,86,n),np.linspace(BY0-2.4,BY1-.3,70),indexing='ij'); Z=quiltz(X,Y); ed=np.minimum(X-(BX0-1.6),Y-(BY0-2.4)); drop=np.clip(1-ed/2.6,0,1)**2*8.6; Z=Z-drop+np.sin(X*.8)*.25*(ed<2.6); Z=np.where(X>83,Z+1.2*np.sin(np.clip((X-83)/3,0,1)*np.pi),Z); s.sheet(X,Y,Z,'quilt','cloth','near',cut=lambda x,y:x<BX0+3.0 and (y<BY0+3.0 or y>BY1-3.6))
s.box((94,76,27.6),(13,22,5.6),'sheet','cloth',2.6,(0,.10,0),seg=5)
# the sleeper: hair on the pillow, that is all you see
hr=D.objects.new('h',None); 
for (dx,dy,dz,q) in((0,0,0,3.9),(1.6,1.4,.9,2.7),(1.3,-1.9,.6,2.6),(-.6,.6,1.5,2.9)): s.lathe((89.5+dx,75.5+dy,31+dz),[(q*math.sin(b),-q*math.cos(b)) for b in np.linspace(0,math.pi,10)],'bark',None,20)
s.meta['sleeper']=[89,31,-75]
# teddy, thrown out of bed
def ball(p,q,m,sc=(1,1,1),col=None): return s.lathe(p,[(q*math.sin(b),-q*math.cos(b)) for b in np.linspace(0,math.pi,11)],m,col,24,scale=sc)
tx,ty=-24,82; M('teddy','knit','#a9743f',1,0,6); ball((tx,ty,5.4),5.2,'teddy',(1,.9,1.05),'cloth'); ball((tx,ty-1,12.6),3.9,'teddy',(1,.95,.95),'cloth'); [ball((tx+sx*3,ty-.6,15.6),1.4,'teddy',(1,.6,1)) for sx in(1,-1)]; [ball((tx+sx*3.6,ty-5.6,2.2),2.2,'teddy',(1,1.7,1),'cloth') for sx in(1,-1)]; [ball((tx+sx*5.2,ty-2.6,7.4),1.6,'teddy',(1,1.2,1.8)) for sx in(1,-1)]; ball((tx,ty-4.4,12),1.5,'cream',(1.1,.8,.8)); [ball((tx+sx*1.5,ty-4.5,13.6),.42,'black') for sx in(1,-1)]; ball((tx,ty-5.7,12.5),.5,'black')
# bedside table with a night light: a little moon
s.box((-96,82,11),(16,14,22),'white','prop',.4); s.box((-96,74.8,15),(13,.6,8),'white',None,.3); s.cyl((-96,74.2,15),.7,.8,'brass','Y',None,16,.1); lamp_emis(s,'moonlamp','#ffcf86',9,2.6); s.lathe((-96,82,27.4),[(4.6*math.sin(b),-4.6*math.cos(b)) for b in np.linspace(0,math.pi,14)],'moonlamp',None,32,'none'); light('POINT',(-96,80,28),26000,(1.,.68,.34),4.6); s.glow((-96,82,27.4),'#ffbe6a',3.0,.35,'fire'); s.cyl((-96,82,22.5),2.4,1,'oak',bev=.1)
# dolls' house with the lights on
dx,dy=-88,-14+0; dx,dy=-34,78 if False else 82; 
hx_,hy_=-62,82; s.box((hx_,hy_+7,13),(30,1,26),'cream','prop',.1); [s.box((hx_+q*14.6,hy_,13),(.8,14,26),'cream','prop',.1) for q in(1,-1)]; s.box((hx_,hy_,13),(.7,14,26),'cream',None,.05); [s.box((hx_,hy_,z),(30,14.4,.8),'oak','prop',.1) for z in(.4,13,26)]; [s.box((hx_+q*8.3,hy_,31.6),(20.6,16.4,.9),'red','prop',.1,(0,q*.60,0)) for q in(1,-1)]; s.box((hx_+8,hy_,37),(3,3,8),'brick',None,.1)
for i,(x,z) in enumerate(((-7.4,6.5),(7.4,6.5),(-7.4,19.4),(7.4,19.4))): light('POINT',(hx_+x,hy_+1,z+4.4),420,(1.,.70,.36),.6); s.glow((hx_+x,hy_+1,z+5.0),'#ffc070',.45,.8); s.box((hx_+x-3,hy_+3,z-4.6),(4,3,2.6),('blue','xred','green','plasticy')[i],None,.3); s.cyl((hx_+x+3,hy_+2,z-4.2),1.4,3.4,'oak',bev=.1); s.box((hx_+x,hy_+6.3,z+.5),(4,.2,3),'art' if False else ('orange','skyblue','purple','red')[i],None,0)
# block city: towers the course slips past
r=s.rng
for x,y,n in((-44,-20,3),(-50.1,-18.6,2),(-44.7,-13.7,1),(-72,-52,4),(-77.6,-49.2,2),(-69.2,-57.7,2),(48,-52,2),(42.8,-55.6,3),(53.2,-55.6,1),(33,22,3),(28,25.8,2),(37.5,26.5,1)):
    for k in range(n): s.block(x+r.uniform(-.2,.2),y+r.uniform(-.2,.2),2.2+k*4.4,4.4,r.uniform(-.3,.3))
s.cyl((-44,-20,15.2),2.2,4,'plasticr',bev=.1,r2=.2); s.cyl((42.8,-55.6,15.2),2.2,4,'plasticb',bev=.1,r2=.2)
# toy shelf on the far wall, desk, rocket
bx=-99
# skip where the loops run; shelf stands on the back wall instead
for z in(2,20,38,56): s.box((-8,86,z) if False else (-20,-86,z),(66,11,1.4),'pine','prop',.15)
for x in(-53,-20,13): s.box((x,-86,29),(1.4,11,58),'pine','prop',.15)
def shelfbooks(x0,z,L):
    u=0
    while u<L-1.6:
        t=r.uniform(1.1,2.3); h=r.uniform(9,13); k=r.randint(0,7); s.artbox((x0+u+t/2,-85.6,z+h/2),(t,7.4,h),{'+y':(*s.ART[f'spine{k}'],1)},'page',None,(0,0,0),.05); u+=t+.05
shelfbooks(-52,2.7,30); shelfbooks(-18.5,20.7,24); shelfbooks(-52,38.7,20)
for i,(x,z,c) in enumerate(((-6,5.2,'plasticy'),(3,5.2,'plasticb'),(-44,23.2,'plasticr'),(-34,23.2,'plasticg'),(-27,41,'orange'),(-8,41,'purple'))): s.cyl((x,-86,z),2.6,4.6,c,'Z',None,28,.3) if i%2 else s.box((x,-86,z),(6,5,5),c,None,.8)
rx,ry=68.6,-83.4; s.lathe((rx,ry,4),[(0,0),(4,0),(5.4,6),(5.8,14),(4.6,24),(2.4,32),(.4,37),(0,38)],'plasticw','prop',36); s.lathe((rx,ry,29),[(4.0,0),(2.5,7),(.5,12),(0,13.2)],'plasticr',None,36); [s.box((rx+math.cos(q)*5.3,ry+math.sin(q)*5.3,6),(5,.8,11),'plasticr','prop',.3,(0,-.25,q)) for q in(3.35,4.75,6.1)]; s.cyl((rx,ry+5.4,21),1.9,.8,'skyblue','Y',None,24,.2)
s.lathe((95.8,-78.2,0),[(0,.1),(11,.1),(14,4),(13,9),(8,13),(3,14.5),(0,14)],'purple','cloth',40,scale=(.91,.91,1))
# globe on the ledge, posters, glowing stars
frame(s,'post0',(-104.2,40,56),27,39,'+x','white'); frame(s,'post1',(30,91.2,74),27,39,'-y','white'); frame(s,'draw1',(70,91.2,66),20,15,'-y','white'); frame(s,'plan',(40,-91.2,58),24,18,'+y','white')
rs=random.Random(9)
for i in range(46): x,y=rs.uniform(-90,100),rs.uniform(-80,84); s.glow((x,y,114.6),'#b6ffb0',.30+rs.random()*.3,.45,'bulb',tw=rs.random()*.6)
lamp_emis(s,'stars','#9dffa0',1.2,.5)
# a stripe of fairy lights along the headboard
for i in range(16): y=BY0+3+i*2.9; z=43.6-1.4*math.sin(i/15*math.pi*3)**2; c=['#ff7a5a','#ffd27a','#7ac8ff','#b98cff'][i%4]; s.glow((BX1-1.8,y,z),c,.36,.9,'bulb',tw=.4); (i%3==0) and light('POINT',(BX1-4,y,z),700,rgb(c)[:3],.8)
s.supports(24,('card',))
moon(s,0,(-.80,.30,-.58),4.6); light('AREA',(0,0,112),14000,(.42,.58,1.),90,(0,0,0)); light('AREA',(80,-30,108),9000,(.42,.58,1.),40,(60,-20,0))
line(s,'block',.02,.035,3,9.6); line(s,'crayon',.05,.075,4,-10); line(s,'domino',.33,.355,18,8.6); line(s,'marble',.60,.63,7,8.4); line(s,'ball',.64,.67,4,-9); line(s,'sock',.74,.79,3,8.4); line(s,'coin',.75,.80,4,-7.6); line(s,'crayon',.86,.88,3,8.6); line(s,'block',.555,.565,3,-9.2)
s.meta.update(title='Bedroom',key=[-24,1.3,-89.5] if False else [96,1.3,-86],moonDir=[-.80,-.58,-.30],glowstars=1)
if __name__=='__main__':
    if os.environ.get('LOOK'): [look(s,f'/tmp/lookb{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(-10,-30,18))
