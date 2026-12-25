# 6. HOME, ten to seven. In at the bedroom door, across the floor, up the bed and onto the pillow. The kid's own room of the game, with the sun coming up.
from homekit import *
s=Room('home',(-140,112,-92,92,116)); SUN=(.80,-.42,.36); hour(s,SUN,'#86a8d8','#ffd0a0','#ffd090',1.15,2.6,6)
BX0,BX1,BY0,BY1,BZ=2,102,40,89,23.5; M('throw','knit','#c4553c',1,0,9)
def quiltz(x,y):   # somebody is asleep under here
    X,Y=np.asarray(x,float),np.asarray(y,float); leg=5.5*np.exp(-((Y-76)/5.5)**2)*sstep(14,30,X)*(1-sstep(70,80,X)); knee=4.5*np.exp(-(((X-44)/9)**2+((Y-74)/7)**2)); body=4.5*np.exp(-((Y-76)/8)**2)*sstep(52,64,X)*(1-sstep(84,92,X)); w=(np.sin(X*.42+Y*.13)*.28+np.sin(X*.17-Y*.38+1)*.35)*sstep(0,6,X-BX0); return BZ+.5+leg+knee+body+w*(.35+.65*sstep(58,70,Y))
oneway(s,([(-134,-63,.05,17,'ttape'),(-120,-63,.05,17,'ttape')],[(-104,-63,.05,17,'tape'),(-84,-60,0,16,'tape'),(-56,-45,0,15,'tape'),(-28,-39,0,15,'tape'),(4,-42,0,15,'tape'),(36,-41,0,15,'tape'),(64,-31,0,15,'tape'),(82,-13,0,15,'tape'),(89.5,10,0,15,'tape'),(90,34,0,14,'tape'),(86,54,0,14,'tape'),(73,66.5,0,14,'tape'),(57,65,0,14,'tape'),(48,52,0,14,'tape'),(46.5,34,0,14,'tape'),(42,18,0,15,'tape'),(28,9.5,0,15,'tape'),(8,8,0,15,'tape'),(-16,6,0,15,'tape'),(-40,3,0,15,'tape'),(-64,8,0,15,'tape'),(-83,25,0,15,'tape'),(-85,46,0,15,'tape'),(-70,56.6,.02,15,'tape'),(-60,57,.1,15,'card'),(-36,57,9.5,15,'card'),(-14,57,20,14,'card'),(-1,57,24.6,14,'card'),(8,57,24.6,15,'soft'),(24,56,24.3,15,'soft'),(44,56,24.3,15,'soft'),(62,57,24.4,14,'soft'),(72,58,24.7,13,'book'),(87,58.5,30.1,13,'book'),(89,58.5,30.5,13,'pillow'),(97,59,30.5,13,'pillow')]))
short(s,[(34,11,0,13),(22,13,0,12),(14.5,20,1.5,12),(13,30,12,12),(13,41,24.4,12),(16,50,24.4,13),(26,56,24.4,14)],(36,13),(28,56))
s.over=[(24,-22,46.5,33.5,.10,.075,(.6,.6))]; s.soft=lambda x,y: float(quiltz(x,y))+.03 if 4.2<x<84 and 41<y<84 else float('nan')
s.build('plasticb',(572,)); s.startline('near')      # the hall is not in the floor's light, so its tape has light of its own
BB=s.B; s.B=(-105,112,-92,92,116); shell(s,'carpet','wallb',win=[('+x',-52,-8,36,92)],door=[('-x',-84,-42,0,98)]); window(s,'+x',-52,-8,36,92,2,3); s.B=BB; curtain(s,107,-60,15,4,99,'curtain2' if 'curtain2' in MATS else 'fabric2'); curtain(s,107,0,15,4,99,'fabric2','y',3); s.tube([(107,-71,99.5),(107,12,99.5)],.7,'white')
s.box((-106.5,-85.4,49),(4.4,3.4,100),'white',None,.3); s.box((-106.5,-40.6,49),(4.4,3.4,100),'white',None,.3); s.box((-106.5,-63,99.4),(4.4,48.2,3.4),'white',None,.3); s.box((-123.47,-63,-1.5),(37.06,60,3),'carpet','wood',0,lm='near'); s.box((-143,-63,60),(2,80,124),'wallb','prop',0,lm='near'); s.box((-124,-94,60),(36,2,124),'wallb','prop',0,lm='near'); s.box((-124,-32,60),(36,2,124),'wallb','prop',0,lm='near'); hl=light('AREA',(-124,-63,92),26000,(1.,.80,.58),10,(-110,-55,0)); hl2=light('SPOT',(-133,-74,60),10,(1.,.70,.40),2,(-40,-40,0)); hl2.data.spot_size=1.1; hl2.data.spot_blend=.5; s.meta['door']=[-106,10,63]
# the road mat
s.decal((24,-22,.07),(92,66),s.ART['mat'],.10); s.box((24,-22,.02),(93,67,.06),'cream',None,0,(0,0,.10),'share')
# bed
for x in(BX0+.6,BX1-.4):
    for y in(BY0+.6,BY1-1.4): s.cyl((x,y,(30 if x>50 else 15) if x<50 else 21),1.7,30 if x<50 else 42,'white','Z','prop',28,.1); s.lathe((x,y,30 if x<50 else 42),[(0,3.4),(1.4,3),(2,1.8),(1.7,.6),(1.2,0)],'white',None,24)
s.box(((BX0+BX1)/2,(BY0+BY1)/2,13.4),(BX1-BX0,BY1-BY0-2,4),'white','prop',.3); s.box(((BX0+BX1)/2,(BY0+BY1)/2,19.3),(BX1-BX0-4.6,BY1-BY0-3.4,8.2),'sheet','cloth',1.8,seg=4)
[s.box((BX1-.6,(BY0+BY1)/2,z),(1.2,BY1-BY0-4,3.2),'white','prop',.3) for z in(28,34,40)]; [s.cyl((BX1-.6,BY0+6+i*6.2,31),.6,18,'white','Z',None,14,0) for i in range(7)]; s.box((BX0+.6,(BY0+BY1)/2,18.5),(1.4,BY1-BY0-4,6),'white','prop',.3)
n=110; X,Y=np.meshgrid(np.linspace(BX0-1.6,86,n),np.linspace(BY0-2.4,BY1-.3,70),indexing='ij'); Z=quiltz(X,Y); ed=np.minimum(X-(BX0-1.6),Y-(BY0-2.4)); drop=np.clip(1-ed/2.6,0,1)**2*8.6; Z=Z-drop+np.sin(X*.8)*.25*(ed<2.6); Z=np.where(X>83,Z+1.2*np.sin(np.clip((X-83)/3,0,1)*np.pi),Z); s.sheet(X,Y,Z,'quilt','cloth','near',cut=lambda x,y:x<BX0+3.0 and (y<BY0+3.0 or y>BY1-3.6))
bx0,bx1=4.5,22.5; X,Y=np.meshgrid(np.linspace(bx0,bx1,40),np.linspace(16.6,45,60),indexing='ij'); u_=np.clip((Y-17)/24,0,1); Zb=.12+24.6*np.where(u_<.2,2.05*u_**2,np.where(u_>.8,1-2.05*(1-u_)**2,.082+(u_-.2)*1.3934))+np.sin(X*.9+Y*.2)*.16*np.clip(np.minimum(u_,1-u_)*6,0,1); s.sheet(X,Y,Zb,'throw','cloth','near'); [s.tube([(x,16.7,.1),(x+.2*math.sin(x*9),15.6,.08)],.09,'cream',res=4) for x in np.arange(bx0+.4,bx1,1.1)]; s.box(((bx0+bx1)/2,31,4),(bx1-bx0-1,18,7.6),'throw',None,2,(.55,0,0)) if False else None
s.box((94.6,69.4,27.6),(13,37,5.8),'sheet','cloth',2.6,(0,.02,0),seg=5)
for idx in s.segs(('book',)): s.sweep(idx,lambda w:[(-w/2-.8,.05),(w/2+.8,.05),(w/2+.8,-.25),(-w/2-.8,-.25)],'xred','paper'); s.sweep(idx,lambda w:[(-w/2-.4,-.25),(w/2+.4,-.25),(w/2+.4,-1.0),(-w/2-.4,-1.0)],'page','paper')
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
for x,y,n in((-44,-20,3),(-50.1,-18.6,2),(-44.7,-13.7,1),(-84,-24,4),(-89.6,-21.2,2),(-81.2,-29.7,2),(48,-52,2),(42.8,-55.6,3),(53.2,-55.6,1),(20,-16,3),(15,-12.2,2),(24.5,-11.5,1)):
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
rx,ry=66,-83.4; s.lathe((rx,ry,4),[(0,0),(4,0),(5.4,6),(5.8,14),(4.6,24),(2.4,32),(.4,37),(0,38)],'plasticw','prop',36); s.lathe((rx,ry,29),[(4.0,0),(2.5,7),(.5,12),(0,13.2)],'plasticr',None,36); [s.box((rx+math.cos(q)*5.3,ry+math.sin(q)*5.3,6),(5,.8,11),'plasticr','prop',.3,(0,-.25,q)) for q in(.5,2.6,4.7)]; s.cyl((rx,ry+5.4,21),1.9,.8,'skyblue','Y',None,24,.2)
s.lathe((95.8,-78.2,0),[(0,.1),(11,.1),(14,4),(13,9),(8,13),(3,14.5),(0,14)],'purple','cloth',40,scale=(.91,.91,1))
# globe on the ledge, posters, glowing stars
frame(s,'post0',(-104.2,40,56),27,39,'+x','white'); frame(s,'post1',(30,91.2,74),27,39,'-y','white'); frame(s,'draw1',(70,91.2,66),20,15,'-y','white'); frame(s,'plan',(40,-91.2,58),24,18,'+y','white')
rs=random.Random(9)
for i in range(46): x,y=rs.uniform(-90,100),rs.uniform(-80,84); s.glow((x,y,114.6),'#b6ffb0',.30+rs.random()*.3,.45,'bulb',tw=rs.random()*.6)
lamp_emis(s,'stars','#9dffa0',1.2,.5)
# a stripe of fairy lights along the headboard
for i in range(16): y=BY0+3+i*2.9; z=43.6-1.4*math.sin(i/15*math.pi*3)**2; c=['#ff7a5a','#ffd27a','#7ac8ff','#b98cff'][i%4]; s.glow((BX1-1.8,y,z),c,.36,.9,'bulb',tw=.4); (i%3==0) and light('POINT',(BX1-4,y,z),700,rgb(c)[:3],.8)
s.supports(24,('card',))
for i in range(len(s.P)):
    pass
sun=light('SUN',(0,0,0),10.,(1.,.74,.46),.012); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
o=light('AREA',(110,-30,64),70000,(1.,.80,.58),40,(0,10,10)); o.data.shape='RECTANGLE'; o.data.size=44; o.data.size_y=56
light('AREA',(0,0,112),16000,(1.,.86,.74),90,(0,0,0))
# the clock on the shelf over the bed: 6:59
s.box((104.6,34,24),(12,12,48),'white','prop',.4); s.box((104.6,34,48.6),(13,13,1.4),'oak','prop',.2); s.box((104.4,34,53.4),(6,15,8),'black','prop',1.4); s.artbox((101.3,34,53.4),(.3,12.4,5.7),{'-x':A3['a659']},'black',None,(0,0,0),0,gloss='art3l'); light('POINT',(98,34,53.4),900,(1.,.30,.16),2)
# the finish: a line across the pillow, between two pencils
o=light('AREA',(56,14,80),42000,(1.,.76,.46),22,(94,68,30)); lost(s,(-141.8,-63,34),0,13); s.o[-1]['lm']='near'
i=min(range(len(s.P)),key=lambda i:abs(s.L[i]-(s.end-5))); p0,f0,r0,w0=s.P[i],s.T[i],s.R[i],s.Wd[i]; n_=11
for a in range(2):
    for b in range(n_): c=p0+f0*(a*1.1)+r0*((b-n_/2+.5)*w0/n_)+np.array([0,0,.06]); o=box('st',(0,0,0),(1.08,w0/n_*.98,.02),None); u0=s.U[i]; o.matrix_world=Matrix.Translation(c)@Matrix((f0,-r0,u0)).transposed().to_4x4(); s.add(o,'tapew' if (a+b)%2 else 'plastick',None,'near')
ends=[]
for sg,m in((1,'xred'),(-1,'xblue')):     # two pencils and a string of flags
    q=p0+r0*sg*(w0/2+1.6); s.cyl((q[0],q[1],q[2]+7),.75,17,m,'Z','prop',6,.05); s.lathe((q[0],q[1],q[2]+15.5),[(.75,0),(.2,2.0),(0,2.6)],'pine',None,6); ends.append(np.array([q[0],q[1],q[2]+14.4]))
F=[ends[0]+(ends[1]-ends[0])*u-np.array([0,0,2.6*4*u*(1-u)]) for u in np.linspace(0,1,15)]; s.tube([tuple(q) for q in F],.09,'cream',res=4)
for j in range(14): a_,b_=F[j],F[j+1]; m_=(a_+b_)/2-np.array([0,0,1.7]); thin(s,[tuple(a_),tuple(b_),tuple(m_)],('xred','duck','xblue','cream','xgreen')[j%5],.06)
s.meta.update(title='Home',moonDir=[-SUN[0],-SUN[2],SUN[1]],noend=1,sky='dawn')
if __name__=='__main__': main(s,(-10,-30,18),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
