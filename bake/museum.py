# The museum at night: velvet ropes and polished marble, under the belly of a long-necked dinosaur and later along its backbone, past the laser beams, through a tomb. 1 unit = 1.75 cm.
from farkit import *
s=Room('museum',(-182,164,-112,122,128)); rnd=random.Random(5)
SY=0.; X0T,X1S=-92.,86.      # the backbone runs along y=SY from where the ramp meets the tail to the front teeth
s.course([[(40,-78,0,17,'tape'),(0,-78,0,17,'tape'),(-40,-78,0,17,'tape'),(-74,-77,0,16,'tape'),(-93,-67,0,15,'tape'),(-98,-54,0,15,'tape'),(-90,-40,0,15,'tape'),(-70,-33,0,15,'tape'),(-40,-31,0,15,'tape'),(-18,-22,0,14.5,'tape'),(-7,-3,0,14.5,'tape'),(-3,18,0,14.5,'tape'),(8,38,0,15,'tape'),(32,50,0,15,'tape'),(62,54,0,15,'tape'),(84,64,0,15,'tape'),(90,80,0,15,'tape'),(80,95,0,16,'tape'),(56,101,0,17,'tape'),(20,102,0,17,'tape'),(-30,102,0,17,'tape'),(-80,102,0,17,'tape'),(-116,100.5,0,16,'tape'),(-142,94,0,15,'tape'),(-155,79,0,13.4,'tape'),(-157,64,0,13,'tape'),(-157,44,0,13,'tape'),(-155,24,0,14,'tape'),(-144,6,0,14.5,'tape'),(-127,0,.05,13.5,'card'),(-108,SY,4.2,12,'card'),(X0T,SY,8.6,11,'bone'),(-66,SY,17,10.5,'bone'),(-40,SY,26,10.5,'bone'),(-14,SY,30,11,'bone'),(12,SY,30.4,11,'bone'),(32,SY,28.6,10.5,'bone'),(52,SY,29.4,10,'bone'),(70,SY,32.6,10,'bone'),(X1S,SY,35.0,11,'air'),(100,-.5,34.4,14,'air'),(114,-1.5,28,16,'air'),(121.4,-1.7,20.5,19,'card',4),(134.0,-8.3,18.0,19,'card',9),(143.8,-19.5,15.2,18.4,'card',13),(148.6,-33.6,12.3,17,'card',15),(147.8,-48.4,9.5,16,'card',16),(141.6,-61.9,6.8,16,'card',15),(130.7,-72.1,4.2,15.5,'card',11),(116.8,-77.4,2.2,15,'card',6),(101,-78,.9,15,'card',2),(86,-78,.05,15.5,'card')]])
s.build("plastic"); s.startline()
bn=s.segs(('bone',))[0]; BI=bn
def bump(d): return .13*math.cos(2*math.pi*d/5.2)
def spine_collider():
    n=len(BI); V_=[]; F_=[]; cols=[-1,-.72,-.36,0,.36,.72,1]
    for i in BI:
        w=s.Wd[i]/2; d=s.L[i]
        for c in cols: V_.append(tuple(s.P[i]+s.R[i]*(c*w)+s.U[i]*(bump(d)*(1-abs(c)*.4)+(.75*max(0,abs(c)-.6)/.4)*.9)))
    k=len(cols)
    for i in range(n-1):
        for j in range(k-1): a=i*k+j; F_+=[(a,a+k,a+k+1),(a,a+k+1,a+1)]
    o=mesh('spc',V_,F_,None,False); s.o.append(dict(o=o,m=None,col='bone',lm='phys',cm=(np.array(V_,np.float32),np.array(F_,np.int32))))
def at_(x,y): i=s.near(x,y); return i
GATES=[(12,102),(-24,102),(-60,102)]; WALK=[(44,101.6,5.4,3.1,0.),(-92,101.6,5.6,2.7,.5)]
def gate_(x,y,k): i=at_(x,y); return [round(float(s.P[i][0]),2),round(-float(s.P[i][1]),2),round(float(s.T[i][0]),4),round(-float(s.T[i][1]),4),round(float(s.Wd[i])/2+1.6,2),round(k*36/36.,3)]
def walk_(x,y,a,p,f): i=at_(x,y); return [round(float(s.P[i][0]),2),round(-float(s.P[i][1]),2),round(float(s.R[i][0]),4),round(-float(s.R[i][1]),4),a,p,f]
spine_collider()
sheet_of('museum'); A=s.ART; x0,x1,y0,y1,H=s.B
M('marble','marble','#ffffff',.14,0,92,'#7d7a68',surf='marble'); M('statue','plaster','#e6dfd0',.42,0,40,'#cfc8ba'); M('bone1','plaster','#e2cf9c',.55,0,26,'#cbb888'); M('bone2','plaster','#cdb47c',.6,0,26,'#b39c6a'); M('redwall','plaster','#7c2a30',.85,0,60,'#5e2226'); M('sand','stone','#d6ad66',.85,0,44,'#a8854e'); M('sandd','stone','#a87f46',.9,0,44,'#80602f'); M('armor','plain','#c3cad2',.30,.45,16); M('armord','plain','#6a727b',.36,.5,16); M('velvet','fabric','#9a1626',.9,0,12,'#7a1420'); M('uniform','fabric','#1f2d4a',.9,0,14,'#1f2d4a'); M('uniformd','fabric','#141d30',.9,0,14,'#141d30'); M('skin','plain','#d89a78',.6,0,16,'#c08868'); M('whaleb','plaster','#3f5a72',.5,0,60,'#3a5268'); M('whalew','plaster','#c8ccc6',.6,0,60,'#aeb2ac'); M('clothw','fabric','#cfc6b2',.95,0,12,'#b8b09c'); M('greyrock','stone','#7f8084',.95,0,26,'#6a6a6c'); M('goldm','plain','#e0a83a',.22,1,16); M('stonec','stone','#b9ae9a',.7,0,40,'#988e7c'); M('nsky','plain','#223a6a',.4,0,20,'#223a6a',emit=1.1); M('hall3','paint','#e6d3a8',.7,0,30)
lamp(s,'flame','#ff9a3a',14,12); lamp(s,'exitg','#40ffa0',2.4,2); lamp(s,'lens','#ff2418',9,8); lamp(s,'bulbw','#ffcf8a',9,8)
WARM=(1.,.76,.48); MOON=(.50,.66,1.)
from functools import partial; spot_=partial(spot_,s); limb=partial(limb,s); loft=partial(loft,s)
# ---- floor, walls, ceiling
X,Y=np.meshgrid(np.linspace(x0,x1,34),np.linspace(y0,y1,24),indexing='ij'); s.sheet(X,Y,X*0,'marble',None,'floor'); s.box(((x0+x1)/2,(y0+y1)/2,-1.55),(x1-x0+10,y1-y0+10,3),'white','marble',0,lm='phys')
def wall(ax,at,sg,holes,m='redwall'):
    a0,a1=(y0-3,y1+3) if ax==0 else (x0-3,x1+3); u=a0
    def bx(off,th,u0,u1,z0,z1,mm,col=None,bev=0,lm='far'): c=[at+sg*off,(u0+u1)/2]; d=[th,u1-u0]; s.box((*(c if ax==0 else c[::-1]),(z0+z1)/2),(*(d if ax==0 else d[::-1]),z1-z0),mm,col,bev,lm=lm)
    def put(u0,u1,z0,z1):
        if u1-u0<.01 or z1-z0<.01: return
        bx(1.5,3,u0,u1,z0,z1,m,'prop')
        if z0==0: zz=min(z1,22); bx(-.4,.8,u0,u1,0,zz,'dwood'); bx(-.8,1.6,u0,u1,0,4.4,'stonec',None,.2); bx(-.8,1.6,u0,u1,21.4,23,'mwood',None,.2)
        if z1>=H-1: bx(-1.4,2.8,u0,u1,110,114,'stonec',None,.4); bx(-2.4,4.8,u0,u1,114,H,'stonec',None,.5)
    for p,q,za,zb in sorted(holes): put(u,p,0,H); put(p,q,0,za); put(p,q,zb,H); u=q
    put(u,a1,0,H)
GX0,GX1=-46,-14; EY0,EY1=-92,-40
wall(1,y1,1,[]); wall(1,y0,-1,[(GX0,GX1,0,96)]); wall(0,x0,-1,[(EY0,EY1,0,92)]); wall(0,x1,1,[])
SKX,SKY=(-96,76),(-40,60)      # the roof is glass in the middle
for a,b,c,d in((x0,x1,y0,SKY[0]),(x0,x1,SKY[1],y1),(x0,SKX[0],*SKY),(SKX[1],x1,*SKY)): s.box(((a+b)/2,(c+d)/2,H+1),(b-a,d-c,2),'hall3',None,0,lm='far')
s.box((sum(SKX)/2,sum(SKY)/2,H+9),(SKX[1]-SKX[0]+4,SKY[1]-SKY[0]+4,1),'nsky',None,0,lm='none')
for i in range(8): x=SKX[0]+(SKX[1]-SKX[0])*i/7; s.box((x,sum(SKY)/2,H+1),(2.2,SKY[1]-SKY[0],3),'iron',None,.2)
for i in range(5): y=SKY[0]+(SKY[1]-SKY[0])*i/4; s.box((sum(SKX)/2,y,H+1),(SKX[1]-SKX[0],2.2,3),'iron',None,.2)
def pilaster(x,y,ax): d=(3.2,11) if ax==0 else (11,3.2); k=(1.6,2.2) if ax==0 else (2.2,1.6); s.box((x,y,57),(*d,106),'stonec','prop',.4,lm='near'); s.box((x,y,4),(d[0]+k[0]*1.6,d[1]+k[1]*1.6,8),'stonec','prop',.5); s.box((x,y,107),(d[0]+k[0]*1.6,d[1]+k[1]*1.6,6),'stonec',None,.6)
for x in(-150,-88,-48,-8,32,72,118): pilaster(x,y1-1.4,1)
for x in(-126,-66,6,66,126): pilaster(x,y0+1.4,1)
for y in(-104,-24,106): pilaster(x0+1.4,y,0)
for y in(-88,92): pilaster(x1-1.4,y,0)
def column(x,y,r=4.6):
    s.box((x,y,1.4),(r*3,r*3,2.8),'stonec','prop',.5); s.lathe((x,y,0),[(r*1.36,2.8),(r*1.4,3.8),(r*1.2,4.8),(r*1.12,5.6),(r,6.6)],'statue',None,28); n=16; pr=lambda z,q:[(x+(q-(.34 if k%2 else 0))*math.cos(k*math.pi/n),y+(q-(.34 if k%2 else 0))*math.sin(k*math.pi/n),z) for k in range(2*n)]
    loft([pr(6.4,r),pr(40,r*.99),pr(80,r*.93),pr(112,r*.86)],'statue',smoothed=False); s.cyl((x,y,57),r,112,None,'Z','prop',16,0,lm='phys'); s.lathe((x,y,112),[(r*.86,0),(r*1.0,.6),(r*.94,1.6),(r*1.3,4),(r*1.5,5.2)],'statue',None,28); s.box((x,y,119),(r*3.3,r*3.3,3.6),'statue',None,.4); s.box((x,y,124.5),(r*2.6,r*2.6,8),'stonec',None,.3)
for x,y in((-66,64),(-62,-55),(42,-54),(40,79),(116,60)): column(x,y)
# ---- the long-necked skeleton. Every bone of the back has a flat top, so that a road runs over it from the tail to the front teeth
Lb=s.L[BI]; L0,L9=Lb[0],Lb[-1]
def onspine(d): i=BI[min(len(BI)-1,int(np.searchsorted(Lb,d)))]; return s.P[i],s.T[i],s.R[i],s.U[i],s.Wd[i],d
def lift(c): return .75*max(0,abs(c)-.6)/.4*.9
nv=int((L9-L0-15)/5.2); 
def thick(x): return float(np.interp(x,[-92,-60,-36,20,40,86],[1.5,2.2,3.1,3.0,2.4,1.9]))
for k in range(nv+1):
    d0=L0+2.6+k*5.2; p,t,r_,u,w,_=onspine(d0); cs=np.linspace(-1,1,11); es=np.linspace(-1,1,5); V_=[]; F=[]
    for top in(1,0):
        for c in cs:
            hl=2.42*(1-.42*abs(c)**2.4)
            for e in es:
                q=p+t*(e*hl)+r_*(c*(w/2+.35)*(1-.05*e*e)); h=(.13*math.cos(math.pi*e)*(1-abs(c)*.4)+lift(c)) if top else lift(c)*.8-.5-.7*(1-abs(c)**1.5); V_.append(tuple(q+u*h))
    n5=5; m11=11; I=lambda top,i,j:(0 if top else m11*n5)+i*n5+j
    for i in range(m11-1):
        for j in range(n5-1): F+=[(I(1,i,j),I(1,i,j+1),I(1,i+1,j+1),I(1,i+1,j)),(I(0,i,j),I(0,i+1,j),I(0,i+1,j+1),I(0,i,j+1))]
    for i in range(m11-1): F+=[(I(1,i,0),I(1,i+1,0),I(0,i+1,0),I(0,i,0)),(I(1,i,n5-1),I(0,i,n5-1),I(0,i+1,n5-1),I(1,i+1,n5-1))]
    for j in range(n5-1): F+=[(I(1,0,j),I(0,0,j),I(0,0,j+1),I(1,0,j+1)),(I(1,m11-1,j),I(1,m11-1,j+1),I(0,m11-1,j+1),I(0,m11-1,j))]
    o=mesh('vt',V_,F,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth_by_angle(angle=.8) if hasattr(o.data,'shade_smooth_by_angle') else None; s.add(o,'bone1',None,'near')
    q=thick(p[0]); c0=p-u*(q+1.0); limb([c0-t*2.5,c0-t*1.1,c0+t*1.1,c0+t*2.5],[q*1.05,q*.74,q*.74,q*1.05],'bone2',12,3,up=(0,0,1)); 
    if p[0]<-44 and k%1==0: g=c0-u*q*.55; limb([g,g-u*(2.0+q*.9)-t*1.4],[.75,.4],'bone2',6,2)      # the small bones under the tail
    if 34<p[0]<66: [limb([c0+r_*sg*q*.8,c0+r_*sg*(q+1.6)-u*1.6-t*1.6,c0+r_*sg*(q+1.2)-u*2.4-t*6],[.6,.5,.25],'bone2',6,3) for sg in(1,-1)]
zs_=lambda x:float(np.interp(x,s.P[BI][:,0],s.P[BI][:,2]))
for k in range(12):       # ribs
    x=-31+k*5.2; q=(k+.6)/12; W=9.5+6.5*math.sin(math.pi*min(1,q*1.05)); D_=11+10.5*math.sin(math.pi*min(1,q)); z=zs_(x)-2.2
    for sg in(1,-1): limb([(x,sg*2.4,z),(x+.4,sg*W*.62,z-1.0),(x+1.6,sg*W,z-D_*.36),(x+3.2,sg*W*.98,z-D_*.70),(x+5,sg*W*.62,z-D_)],[1.0,.95,.85,.7,.5],'bone1',8,4)
for sg in(1,-1):
    z=zs_(-40)-3; limb([(-48,sg*2.6,z-1),(-42,sg*6.4,z-.6),(-34,sg*7,z-2)],[(1.0,2.4),(1.2,3.2),(1.0,2.2)],'bone1',10,4); limb([(-42,sg*7,z-3),(-48,sg*5,z-10)],[1.3,.9],'bone1',8,3); limb([(-40,sg*7,z-3),(-33,sg*4,z-10)],[1.2,.8],'bone1',8,3)
    limb([(-41,sg*8.6,z-2.5),(-41,sg*11.4,z-3.0),(-38.6,sg*12.2,17),(-36.4,sg*12.5,12.6)],[2.3,2.2,1.55,2.5],'bone1',12,5); limb([(-36.4,sg*12.6,11.6),(-38.6,sg*12.6,7),(-41,sg*12.6,3.6)],[2.3,1.35,1.9],'bone1',12,4); limb([(-36.2,sg*14.0,11.4),(-40.6,sg*14.4,4)],[.7,.6],'bone2',7,3)
    [limb([(-41,sg*12.6+e*1.5,2.9),(-37.6,sg*12.6+e*2.5,1.9),(-34.6,sg*12.6+e*3.1,1.5)],[1.2,.9,.55],'bone1',8,3) for e in(-1,0,1)]
    z=zs_(24)-3; limb([(31,sg*6,z+.4),(26,sg*9.6,z-4),(22.6,sg*11.2,z-9)],[(.7,2.6),(.8,2.0),(1.0,1.7)],'bone1',10,4); limb([(22.8,sg*11.6,z-8.4),(19.4,sg*12.4,14.4),(21.6,sg*12.6,10.8)],[2.1,1.35,2.1],'bone1',12,5); limb([(21.6,sg*12.6,9.8),(22.6,sg*12.6,6.4),(23,sg*12.6,3.2)],[1.9,1.2,1.7],'bone1',12,4); [limb([(23,sg*12.6+e*1.3,2.6),(26,sg*12.6+e*2.2,1.8),(28.6,sg*12.6+e*2.7,1.4)],[1.0,.8,.5],'bone1',8,3) for e in(-1,0,1)]
    for cx,cy,r in((-39,sg*12.6,5.6),(24.4,sg*12.6,5.2)): s.cyl((cx,cy,.45),r,.9,'sandd','Z','prop',28,.2); s.cyl((cx,cy,8),3.1,16,None,'Z','prop',12,0,lm='phys')
for x in(-84,-68,-54,-24,38,54,68):     # steel holds it up
    z=zs_(x)-2*thick(x)-1.0; s.cyl((x,0,.4),2.6,.8,'armord','Z','prop',22,.15); s.cyl((x,0,(z+.8)/2),.5,z-.8,'armord','Z','prop',12,0); [s.tube([(x,sg*.4,z-1.6),(x,sg*(thick(x)+.5),z-.2),(x,sg*(thick(x)+.4),z+thick(x)*.8)],.28,'armord',res=5) for sg in(1,-1)]
# the skull: the road goes in at the back of the head and out between the teeth
ex=BI[-1]; Pe=s.P[ex]; Te=s.T[ex]; 
def rz_(x): return zs_(min(x,86)) if x<86 else zs_(86)+(x-86)*.1
def arch(x,hw,h,th=1.1,n=15,z=None):
    z=rz_(x) if z is None else z; f=lambda c:math.copysign(abs(c)**.72,c); out=[(x,(hw+th)*f(math.cos(a)),z-1.2+(h+th+1.2)*abs(math.sin(a))**.8) for a in np.linspace(0,math.pi,n)]; inn=[(x,hw*f(math.cos(a)),z-1.2+(h+1.2)*abs(math.sin(a))**.8) for a in np.linspace(math.pi,0,n)]; return out+inn
loft([arch(65.6,5.7,6.6,.5),arch(67,6.2,7.6,1.5),arch(70,6.5,9.2,1.7),arch(73.4,6.4,9.8,1.7),arch(76.4,6.1,9.0,1.6),arch(80,5.9,7.4,1.5),arch(84,5.8,6.6,1.4),arch(88,5.7,6.5,1.4),arch(90.6,5.3,6.1,1.2),arch(91.8,4.9,5.6,.6)],'bone1')
for sg in(1,-1):
    z=rz_(74); ball(s,(72.4,sg*7.1,z+5.4),2.5,'black',(1.1,.45,1),n=18); s.tube([(72.4+2.7*math.cos(a)*1.1,sg*(7.5+.25*math.cos(2*a)),z+5.4+2.7*math.sin(a)) for a in np.linspace(0,2*math.pi,22,endpoint=False)],.72,'bone1',True); z=rz_(81); ball(s,(80.6,sg*6.9,z+4.3),1.5,'black',(1.5,.4,.8),n=14); s.tube([(80.6+2.4*math.cos(a),sg*7.0,z+4.3+1.4*math.sin(a)) for a in np.linspace(0,2*math.pi,18,endpoint=False)],.45,'bone1',True)
    limb([(67.5,sg*7.4,rz_(68)-1.6),(74,sg*8.0,rz_(74)-3.2),(82,sg*7.4,rz_(82)-3.2),(89,sg*5.8,rz_(86)-3.0),(93,sg*2.4,rz_(86)-2.8),(93.6,0,rz_(86)-2.8)],[(1.0,2.0),(1.1,2.0),(1.0,1.5),(1.0,1.4),(1.0,1.3),(1.0,1.3)],'bone1',10,5)      # lower jaw
    [limb([(x,sg*(7.3-(x-78)*.13),rz_(x)-2.2),(x+.3,sg*(7.4-(x-78)*.13),rz_(x)-.2)],[.55,.28],'statue',7,2) for x in(78,80.4,82.8,85.2,87.6)]; [limb([(91.4-abs(y)*.06,sg*y,rz_(90)+min(5.9-(y/5.4)**4*3.0,-1.5+7.4*(1-(min(5.4,y+r)/5.5)**2.78)**.4)),(91.7-abs(y)*.06,sg*y,rz_(90)+3.6-(y/5.4)**4*3.0)],[r,.26],'statue',7,2) for y,r in((.8,.62),(2.2,.62),(3.55,.55),(4.5,.45))]
    s.box((78,sg*(6.6),rz_(78)+3),(25,1.0,9),None,'prop',0,(0,-.14,0),lm='phys')
    [s.box((x_,sg*3.4,rz_(86)-.9),(4,2.4,.6),'bone2',None,.2,(0,-.12,0)) for x_ in(84.4,)]
s.meta['eyes']=[[72.4,round(rz_(74)+5.4,2),round(-sg*8.0,2),sg] for sg in(1,-1)]
# the last of the tail lies on a cloth: somebody is still counting
s.box((-128,31,.25),(26,17,.5),'clothw','cloth',.2,(0,0,.5)); 
for k in range(11): a=.5; u_=-10+k*2.05; v_=math.sin(k*.6)*2.2; q=1.25-k*.075; cx,cy=-128+u_*math.cos(a)-v_*math.sin(a),31+u_*math.sin(a)+v_*math.cos(a); limb([(cx-.8,cy-.3,.5+q),(cx+.8,cy+.3,.5+q)],[q,q*.9],'bone1',9,2); s.cyl((cx,cy,.9),q*1.1,1.8,None,'Z','prop',8,0,lm='phys') if k<6 else None
s.support=lambda k,x,y,z,h,yaw,r_=None: [s.artbox((x,y,z+h*(i+.5)/n_),(8.2-.5*(i%2),7.4-.4*(i%2),h/n_-.04),{'*':A[f'crate{(int(x*7)+i)%3}']},'dwood','wood',(0,0,yaw+(.05 if i%2 else -.03)),.15,gloss='pa') for n_ in[max(1,round(h/6.4))] for i in range(n_)]
def frame_(x,y,yaw,w,zl,zr=None): pass
# ---- the tomb. Its stones slide
TX=-157.; RY=s.near(-157,56); TZ=15.; Y0,Y1=36.,74.
st_=[(46,-1),(60,1)]
for sg in(1,-1):
    nic=[y for y,g in st_ if g==sg]; u=Y0
    for y in nic+[None]:
        b=(y-3.25) if y else Y1
        s.box((TX+sg*12.2,(u+b)/2,TZ/2),(9.6,b-u,TZ),'sand','prop',.2); 
        if y: s.box((TX+sg*12.2,y,(TZ+6.3)/2),(9.6,6.5,TZ-6.3),'sand','prop',.2); s.box((TX+sg*16.8,y,3.1),(.6,6.5,6.2),'sandd','prop',0); u=y+3.25
    R1=A['glyphs']
    segs=[]; u=Y0+.4
    for y in nic+[None]:
        b=(y-3.3) if y else Y1-.4; segs.append((u,b,0)); 
        if y: segs.append((y-3.3,y+3.3,6.6)); u=y+3.3
    for a_,b_,z_ in segs:
        f0,f1=(a_-Y0)/(Y1-Y0),(b_-Y0)/(Y1-Y0); g0,g1=z_/TZ,1.; X_=TX+sg*7.32; pts=[(X_,a_,z_+.05),(X_,b_,z_+.05),(X_,b_,TZ-.05),(X_,a_,TZ-.05)]; uv=[R1[0]+f0*R1[2],R1[1]+g0*R1[3],(f1-f0)*R1[2],(g1-g0)*R1[3]]
        quad(s,pts if sg<0 else [pts[1],pts[0],pts[3],pts[2]],'pa','near',uv if sg<0 else [uv[0]+uv[2],uv[1],-uv[2],uv[3]])
s.box((TX,(Y0+Y1)/2,TZ+1.2),(35,Y1-Y0+2,2.4),'sand','prop',.3); s.box((TX,(Y0+Y1)/2,TZ+3),(30,Y1-Y0-4,1.4),'sandd','prop',.3)
for y,fc in((Y1,1),(Y0,-1)):       # its two gates
    for sg in(1,-1):
        fl=2.8 if fc>0 else 0; q=lambda z,e:[(TX+sg*(7.7+e),y-fc*1,z),(TX+sg*(19.4-e*1.2),y-fc*1,z),(TX+sg*(19.4-e*1.2),y+fc*(4.4-e*.7),z),(TX+sg*(8.2+fl+e*(1-fl/2.8)),y+fc*(4.4-e*.7),z)]; loft([q(0,0),q(22,1.5)],'sand',smoothed=False,col='prop'); s.box((TX+sg*13.6,y+fc*1.4,23),(9.8,6.4,2),'sandd',None,.4)
    rz=math.pi/2*fc; s.artbox((TX,y+fc*1.6,TZ+1.4),(4.4,17.4,5.8),{'+x':A['frieze']},'sand','prop',(0,0,rz),.2,gloss='pa'); 
    for sg in(1,-1): s.lathe((TX+sg*16.6,y+fc*6.6,0),[(0,0),(1.5,0),(1.2,.6),(.5,1.2),(.42,8),(1.5,9),(1.7,10),(1.3,10.2),(0,9.6)],'brassd','prop',14); s.lathe((TX+sg*16.6,y+fc*6.6,10),[(0,-.4),(.95,.4),(.8,1.5),(.3,2.8),(0,3.6)],'flame',None,10,lm='none'); light('POINT',(TX+sg*16.6,y+fc*6.6,12.6),1100,(1.,.66,.34),.8,(0,0,0)); s.glow((TX+sg*16.6,y+fc*6.6,11.6),'#ff9a3a',1.1,.7)
for y in(41,53.2,67): light('POINT',(TX,y,TZ-1.8),900,(1.,.76,.50),1,(0,0,0)); s.lathe((TX,y,TZ),[(0,-2.4),(.7,-2.2),(1.0,-1.4),(.2,-.6),(.15,0)],'flame',None,10,lm='none')
gablecat(s,TX+1,54,TZ+3.7,1.2,scale=1.02); s.lathe((TX-.5,67.4,TZ+3.7),[(3.2,0),(3.3,.3),(3.2,1.6),(3.0,1.6),(2.9,.3)],'goldm',None,24); [limb([(TX-.5+3.1*math.cos(a),67.4+3.1*math.sin(a),TZ+5.2),(TX-.5+3.3*math.cos(a),67.4+3.3*math.sin(a),TZ+6.9)],[.5,.18],'goldm',6,2) for a in np.linspace(0,2*math.pi,7,endpoint=False)]
s.artbox((-136.6,70,9),(.6,15,5.2),{'+x':A['l_tomb']},'dwood',None,(0,-.25,0),.1,gloss='pa'); s.tube([(-137.2,70,.2),(-137.0,70,7.4)],.45,'brass')
for y,k in((44,'sarc0'),(58,'sarc1')): s.artbox((-136.0,y,8.9),(3.6,7.6,17),{'+x':A[k],'+y':A['sarcs'],'-y':A['sarcs']},'sandd','prop',(0,-.10,0),.7,gloss='pa'); s.box((-136.2,y,.4),(6,9.6,.8),'stonec','prop',.2)
# ---- the big stone, watched by beams
def rope(P,closed=False,sag=1.5):
    for x,y in P: s.lathe((x,y,0),[(0,0),(1.7,0),(1.7,.35),(.8,.8),(.34,1.3),(.34,7.2),(.7,7.4),(.8,8.1),(.5,8.7),(0,8.9)],'brass','prop',16)
    Q=list(P)+([P[0]] if closed else [])
    for (a,b),(c,d) in zip(Q[:-1],Q[1:]): s.tube([(a+(c-a)*t,b+(d-b)*t,7.6-sag*4*t*(1-t)) for t in np.linspace(.03,.97,12)],.42,'velvet',res=6)
def plinth(x,y,w,h,m='stonec',lab=None,fy=0,lw=6): s.box((x,y,h/2),(w,w,h),m,'prop',.3); s.box((x,y,.8),(w+1.6,w+1.6,1.6),m,'prop',.3); s.box((x,y,h-.5),(w+1.2,w+1.2,1.0),m,'prop',.3); lab and s.artbox((x+math.cos(fy)*(w/2+.12),y+math.sin(fy)*(w/2+.12),h*.55),(.3,lw,lw*.41),{'+x':A[lab]},'dwood',None,(0,0,fy),.05,gloss='pa')
JX,JY=-22,78; plinth(JX,JY,9,13,'dwood','l_jewel',math.pi/2,8); s.box((JX,JY,14),(8,8,2.2),'velvet','prop',1.0,seg=3); 
gem=[(3.4,0),(3.9,1.0),(2.4,2.4)]; n=8; V_=[(JX,JY,14.6)]+[(JX+3.7*math.cos(a),JY+3.7*math.sin(a),18.2) for a in np.linspace(0,2*math.pi,n,endpoint=False)]+[(JX+2.3*math.cos(a+math.pi/n),JY+2.3*math.sin(a+math.pi/n),20.0) for a in np.linspace(0,2*math.pi,n,endpoint=False)]; F=[(0,1+(k+1)%n,1+k) for k in range(n)]+[(1+k,1+(k+1)%n,1+n+k) for k in range(n)]+[(1+n+k,1+(k+1)%n,1+n+(k+1)%n) for k in range(n)]+[tuple(1+n+k for k in range(n))]; M('gem','plain','#8fe0ff',.04,0,16,'#8fe0ff',emit=.75); s.add(mesh('gem',V_,F,None,False),'gem',None,'near'); s.glow((JX,JY,18.6),'#9fe6ff',1.0,.4)
rope([(JX+q*math.cos(a),JY+q*math.sin(a)) for q in(11.6,) for a in np.linspace(.39,.39+2*math.pi,8,endpoint=False)],True); spot_((JX+4,JY-8,120),260000,(1.,.96,.9),(JX,JY,14),.30,.4,1)
# where the beams come from
M('housing','plain','#23272e',.35,.4,16)
for x,y in GATES:
    i=at_(x,y); p,r_,w=s.P[i],s.R[i],s.Wd[i]/2+1.6
    for sg in(1,-1): c=p+r_*sg*w; s.box((c[0],c[1],2.2),(2.6,1.7,4.4),'housing','prop',.3); s.box((c[0],c[1],4.6),(1.6,1.2,.5),'lens',None,.1,lm='none'); [s.cyl((c[0],c[1]-sg*(-1 if r_[1]*sg<0 else 1)*0-math.copysign(.9,r_[1]*sg),z),.42,.3,'lens','Y',None,12,0,lm='none') for z in(1.0,2.5)]
for x,y,a_,pp,f_ in WALK:
    i=at_(x,y); p,r_,w=s.P[i],s.R[i],s.Wd[i]/2+3.4
    for sg in(1,-1): c=p+r_*sg*w; s.box((c[0],c[1],10.5),(1.6,1.6,21),'housing','prop',.2); s.box((c[0],c[1],.5),(4.4,4.4,1),'housing','prop',.2)
    s.box((p[0],p[1],21.4),(1.8,2*w+1.6,1.6),'housing',None,.2)
# a low wall leads whoever comes round the bend too wide past the foot of the first frame
gx,gy=46.4,91.5; hx,hy=70.5,83.2; a_=math.atan2(gy-hy,gx-hx); L_=math.hypot(gx-hx,gy-hy); s.box(((gx+hx)/2,(gy+hy)/2,1.6),(L_,1.8,3.2),'stonec','prop',.3,(0,0,a_)); s.box(((gx+hx)/2,(gy+hy)/2,3.5),(L_+.6,2.3,.7),'statue','prop',.2,(0,0,a_))
# ---- pictures on the walls, each with its lamp
def pic(k,x,z,w,wall_='n'):
    r1=A[k]; h=w*r1[3]/r1[2]; 
    if wall_=='n': c=(x,y1-1.4,z); rz=-math.pi/2; q=(x,y1-8,z+h/2+4); to=(x,y1,z-2)
    elif wall_=='s': c=(x,y0+1.4,z); rz=math.pi/2; q=(x,y0+8,z+h/2+4); to=(x,y0,z-2)
    elif wall_=='e': c=(x1-1.4,x,z); rz=math.pi; q=(x1-9,x,z+h/2+4); to=(x1,x,z-2)
    else: c=(x0+1.4,x,z); rz=0; q=(x0+8,x,z+h/2+4); to=(x0,x,z-2)
    s.artbox(c,(2.2,w,h),{'+x':r1},'goldm',None,(0,0,rz),.3,gloss='pa'); d=np.array(to)-np.array(q); d[2]=0; d/=np.linalg.norm(d); b=np.array(c)+np.array([0,0,h/2]); s.tube([tuple(b),tuple(b-d*3+np.array([0,0,2.4])),tuple(np.array(q)-d*.5)],.3,'brass'); s.box(q,(w*.42,1.6,1.2) if wall_ in 'ns' else (1.6,w*.42,1.2),'brass',None,.4); l=light('AREA',(q[0],q[1],q[2]-1.0),2100+w*h*2.2,WARM,3,to); l.data.shape='RECTANGLE'; l.data.size=w*.6; l.data.size_y=2; return h
for k,x,z,w in(('p0',-118,50,28),('p2',-68,50,27),('p1',-28,52,34),('p5',12,50,32),('p3',52,50,27),('p7',95,52,40)): pic(k,x,z,w)
pic('p6',36,48,28,'s'); pic('p4',96,48,36,'s'); 
s.artbox((x1-1.6,6,54),(2.4,132,49),{'+x':A['mural']},'goldm','prop',(0,0,math.pi),.4,gloss='pa'); [s.box((x1-3,6,z),(3,136,2.6),'goldm',None,.6) for z in(28.6,79.4)]; [s.box((x1-3,6+q*67,54),(3,2.6,53),'goldm',None,.6) for q in(1,-1)]
l=light('AREA',(x1-20,6,96),26000,WARM,10,(x1,6,50)); l.data.shape='RECTANGLE'; l.data.size=8; l.data.size_y=110
for k,(x,y,rz) in enumerate(((-88,y1-5.0,-math.pi/2),(x0+5.0,106,0),(-8,y1-5.0,-math.pi/2),(72,y1-5.0,-math.pi/2))): s.artbox((x,y,74),(.4,11,38),{'+x':A[f'ban{k}']},'velvet',None,(0,0,rz),0,gloss='pa'); c=(math.cos(rz),math.sin(rz)); s.tube([(x-c[1]*6.6,y+c[0]*6.6,93.4),(x+c[1]*6.6,y-c[0]*6.6,93.4)],.5,'brass')
# ---- things to look at
def statue_(x,y,fy,kind,lab): plinth(x,y,15,9,'stonec',lab,fy,10); plush(s,x,y,9,2.1,'statue','statue',fy,'bear' if kind=='bear' else 'bunny',n=18)
statue_(-100,72,-math.pi/2-.3,'bear','l_thinker'); statue_(20,-52,-math.pi/2,'bunny','l_venus')
def vase(x,y,z,k=1.,band=True):
    pr=[(0,0),(1.9,0),(2.0,.4),(1.5,1.0),(2.6,3.4),(3.5,6.2),(3.6,8.2),(2.8,10.2),(1.5,11.4),(1.4,13),(2.1,14),(1.9,14),(1.2,13)]; s.lathe((x,y,z),[(a*k,b*k) for a,b in pr],'black','prop',30); r1=A['greek']; n=28; V_=[]; F=[]; q=[(3.02,4.6),(3.52,6.2),(3.64,8.2),(3.30,9.3)]
    for j,(a,b) in enumerate(q): V_+=[(x+(a+.05)*k*math.cos(t),y+(a+.05)*k*math.sin(t),z+b*k) for t in np.linspace(0,2*math.pi,n+1)]
    for j in range(3): F+=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for i in range(n)]
    o=mesh('vb',V_,F,None,True); uv=o.data.uv_layers.new(name='uv0')
    for li in o.data.loops: i=li.vertex_index%(n+1); j=li.vertex_index//(n+1); uv.data[li.index].uv=(r1[0]+r1[2]*i/n,r1[1]+r1[3]*(q[j][1]-4.6)/4.7)
    o.data.materials.append(s.mat('pg')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None)); [s.tube([(x+sg*1.4*k*math.cos(.6),y+sg*1.4*k*math.sin(.6),z+12.4*k),(x+sg*3.6*k*math.cos(.6),y+sg*3.6*k*math.sin(.6),z+12.2*k),(x+sg*3.5*k*math.cos(.6),y+sg*3.5*k*math.sin(.6),z+9*k)],.36*k,'black') for sg in(1,-1)]
for x,y,k in((-74,36,1.15),(-52,44,1.),(-92,42,.9)): plinth(x,y,8.4,10,'stonec'); vase(x,y,10,k)
plinth(68.5,75.4,10,8,'dwood','l_moon',-math.pi/2,8); ball(s,(68.5,75.4,11.4),4.0,'greyrock',(1.1,.95,.9),n=11,k=7)
def knight(x,y,fy,k=1.,lab=False):
    plinth(x,y,13,5,'stonec','l_armour' if lab else None,fy,9); c,q=math.cos(fy),math.sin(fy); P=lambda a,b,z:(x+(a*c-b*q)*k,y+(a*q+b*c)*k,5+z*k)
    for sg in(1,-1): limb([P(-.6,sg*2.4,1.2),P(3,sg*2.7,.9)],[1.3,.8],'armor',9,3); limb([P(0,sg*2.4,1.6),P(.3,sg*2.4,7),P(.5,sg*2.4,10.4)],[1.0,1.4,1.1],'armor',12,4); ball(s,P(.9,sg*2.4,10.8),1.35*k,'armord',n=12); limb([P(.3,sg*2.4,11.2),P(0,sg*2.2,18.5)],[1.5,2.0],'armor',12,3); ball(s,P(0,sg*5.0,28.6),2.3*k,'armor',(1,1,.9),n=14); limb([P(0,sg*5.6,27.6),P(.4,sg*6.6,22.6),P(2.4,sg*5.2,18.6)],[1.2,1.1,.9],'armor',10,4); ball(s,P(2.8,sg*4.8,18.0),1.2*k,'armord',n=10)
    limb([P(0,0,17.4),P(0,0,20),P(.4,0,25.6),P(0,0,29.4)],[(3.6,2.4),(2.8,2.0),(4.4,3.2),(3.0,2.0)],'armor',18,5,up=(c,q,0)); s.lathe(P(0,0,30),[(1.5*k,0),(2.2*k,.8*k),(2.4*k,3*k),(2.0*k,5*k),(.9*k,6.2*k),(0,6.4*k)],'armor',None,18); s.box(P(2.0,0,33),(.9*k,3.6*k,.4*k),'black',None,.05,(0,0,fy)); limb([P(-.4,0,36),P(-1.6,0,39.4),P(-4,0,38.4),P(-5,0,34)],[.7,1.2,1.2,.4],'velvet',9,4)
    s.box(P(3.6,3.0,12.4),(.35*k,1.1*k,20*k),'armord',None,.1,(0,0,fy)); s.box(P(3.6,3.0,19.4),(.7*k,4.6*k,.7*k),'goldm',None,.1,(0,0,fy)); s.artbox(P(3.8,-4.8,14.5),(.6*k,7*k,9.4*k),{'+x':A['shield']},'armord',None,(0,.06,fy),.1,gloss='pa')
knight(78,-100,math.pi/2,1.,True); knight(-4,-101,math.pi/2,.96); knight(-82,-101,math.pi/2,1.)
# a globe, a bench, the board that says what the bones are
s.lathe((86,-46,0),[(0,0),(6.4,0),(6.4,1),(2.2,2),(1.4,6),(2.6,8.6),(0,8.8)],'mwood','prop',26); ball(s,(86,-46,20),11,'xblue',n=34,k=17); s.tube([(86+12*math.cos(a)*.92,-46+12*math.cos(a)*.39,20+12*math.sin(a)) for a in np.linspace(-1.9,1.9,26)],.55,'brass')
for k in range(9): a,b=rnd.uniform(0,6.28),rnd.uniform(-1.0,1.1); q=rnd.uniform(2.4,4.6); ball(s,(86+11*math.cos(a)*math.cos(b)*(1-q*.030),-46+11*math.sin(a)*math.cos(b)*(1-q*.030),20+11*math.sin(b)*(1-q*.030)),q,'xgreen',n=12,k=8)
s.cyl((86,-46,14),10,24,None,'Z','prop',14,0,lm='phys')
def bench(x,y,rz): c,q=math.cos(rz),math.sin(rz); s.box((x,y,5.4),(22,6.4,1.4),'mwood','prop',.4,(0,0,rz)); s.box((x,y,6.6),(21,5.8,1.4),'velvet','prop',.6,(0,0,rz)); [s.box((x+c*e*8.4,y+q*e*8.4,2.4),(2,5.2,4.8),'dwood','prop',.3,(0,0,rz)) for e in(1,-1)]
bench(-22,-56,0)
s.artbox((66,-20,8.6),(1.0,25,9.2),{'+x':A['l_dino']},'dwood','prop',(0,-.42,-math.pi/2),.2,gloss='pl'); [s.box((66+e*9,-19.4,3),(1.2,1.6,6.4),'dwood','prop',.2) for e in(1,-1)]
s.artbox((-112,-12.6,6.4),(.7,11,4.7),{'+x':A['l_drive']},'dwood',None,(0,-.1,-math.pi/2-.35),.1,gloss='pa'); s.tube([(-112,-11.8,0),(-112,-11.8,5)],.4,'brass')
for x,y,rz in((-34,-13.6,-1.9),(34,14.6,1.2)): s.artbox((x,y,6.2),(.5,7,3.4),{'+x':A['l_touch']},'dwood',None,(0,-.3,rz),.1,gloss='pa'); s.tube([(x-.3*math.cos(rz),y-.3*math.sin(rz),0),(x-.3*math.cos(rz),y-.3*math.sin(rz),5)],.32,'brass'); s.cyl((x,y,.2),1.6,.4,'brass','Z',None,16,.1)
for e in(1,-1): s.artbox((-116+e*1.15,-46,3.9),(.35,5.6,7.8),{'+x':A['l_wet'],'-x':A['l_wet']},'duck','prop',(0,-e*.28,0),.05,gloss='pg')
# ---- a whale under the roof
WH=[(100,88,84),(88,84,86),(66,76,88),(36,68,88),(8,62,85),(-14,58,80),(-30,55,77),(-42,53,79)]; limb(WH,[(6,5),(11,9.6),(14.5,13),(14.8,13.4),(11,10.4),(6.4,6.4),(3.0,3.6),(1.2,2.2)],'whaleb',26,6); limb([(p[0],p[1],p[2]-2.4) for p in WH[:5]],[(5.7,4.0),(10.4,8.6),(13.4,11.8),(13.2,12.0),(8.0,8.8)],'whalew',26,6)
for sg in(1,-1): limb([(-38,53+0*sg,78.4),(-46,51+sg*9,80),(-54,49+sg*19,79)],[(2.6,1.2),(4.4,.9),(1.2,.4)],'whaleb',12,5); q=np.array([.34,-.94*0+sg*1.0]); limb([(62-sg*3,75+sg*13,80),(50-sg*6,71+sg*24,72),(36-sg*8,66+sg*30,67)],[(4.2,1.3),(4.0,1.0),(1.4,.5)],'whaleb',12,5); ball(s,(91-sg*4.4,85.4+sg*10.4,86),1.1,'black',n=12)
for x,y,z in((82,82,97),(36,68,101),(-6,60,93)): s.tube([(x,y,z),(x,y,H)],.22,'steel',res=4)
# ---- the night guard in his door, and the passage behind him
s.box(((GX0+GX1)/2,-150,50),(GX1-GX0+30,1,104),'hall3','prop',0,lm='far'); s.box(((GX0+GX1)/2,-131,-.6),(GX1-GX0+30,40,1.2),'mwood','wood',0,lm='far'); [s.box((GX0-15 if q<0 else GX1+15,-131,50),(1,40,104),'hall3','prop',0,lm='far') for q in(1,-1)]; s.box(((GX0+GX1)/2,-131,101),(GX1-GX0+30,40,1),'white',None,0,lm='far')
[s.box((x,y0+.6,48),(2.8,2.6,96),'dwood','prop',.3) for x in(GX0-.6,GX1+.6)]; s.box(((GX0+GX1)/2,y0+.6,97),(GX1-GX0+6,2.6,3.4),'dwood',None,.3); s.artbox(((GX0+GX1)/2,y0+1.8,104),(1.6,22,8.4),{'+x':A['exit']},'black',None,(0,0,math.pi/2),.2,gloss='pl'); light('AREA',((GX0+GX1)/2,y0+6,103),900,(.4,1.,.7),10,((GX0+GX1)/2,-60,40))
gl=light('AREA',((GX0+GX1)/2,-128,92),42000,(1.,.80,.52),16,((GX0+GX1)/2,-118,20))
def guard(x,y):
    P=lambda a,b,z:(x+a,y+b,z)
    for sg in(1,-1): limb([P(sg*6,-3,3.4),P(sg*6.4,4,3.0),P(sg*6.8,10,2.6)],[(3.6,3.2),(3.8,2.8),(3.2,2.2)],'black',14,4); s.box(P(sg*6.3,3,.6),(7.4,17,1.2),'rubber' if 'rubber' in MATS else 'black','prop',.4); limb([P(sg*6,-1,5.4),P(sg*6.2,-.4,24),P(sg*4.6,-1,44)],[(4.6,5.0),(5.0,5.2),(6.4,7.2)],'uniformd',18,5); s.cyl(P(sg*6,0,22),5,44,None,'Z','prop',12,0,lm='phys')
    limb([P(0,-1,41),P(0,-.6,46),P(0,.6,56),P(0,-.2,66),P(0,-1,71)],[(11.6,8.4),(11.8,9),(12.6,9.8),(12.4,8),(6,5)],'uniform',26,5,up=(0,1,0)); s.lathe(P(0,-.8,43.4),[(11.9,-1.4),(12.1,-1.2),(12.1,1.2),(11.9,1.4)],'black',None,28,'near',(1,.76,1)); s.box(P(0,8.6,43.4),(4.2,.8,3.2),'goldm',None,.2); [ball(s,P(.2,9.7-abs(k-1)*.3,50+k*5.4),.75,'goldm',(1,.5,1),n=10) for k in range(3)]; star_=[P(6.2,8.8,61.5)]; ball(s,star_[0],1.7,'goldm',(1,.35,1.1),n=6)
    limb([P(-11.8,-.6,65),P(-15.4,-.4,54),P(-14.6,3.4,43.5)],[(4.2,4.4),(3.6,3.6),(2.9,2.9)],'uniform',16,5); ball(s,P(-14.4,4.6,40.4),3.0,'skin',(.9,1,1.1),n=14); limb([P(11.8,-.6,65),P(16,2.4,55),P(10,11,55.6)],[(4.2,4.4),(3.7,3.7),(2.9,2.9)],'uniform',16,5); ball(s,P(8.6,12.8,56),3.0,'skin',n=14)
    limb([P(0,-1,69),P(0,-.6,75)],[4.2,4.0],'skin',14,3); ball(s,P(0,0,80),8.0,'skin',(.92,.95,1.05),n=26,k=14); ball(s,P(0,7.9,79),1.9,'skin',(1,1.1,1),n=12); [ball(s,P(sg*7.4,-.4,80),1.7,'skin',(.5,1,1.3),n=10) for sg in(1,-1)]; [ball(s,P(sg*2.9,6.9,81.6),.85,'black',(1,.5,1.2),n=10) for sg in(1,-1)]; [limb([P(sg*.4,8.4,76.8),P(sg*2.8,8.3,76.3),P(sg*5.6,7.0,77.4)],[1.1,1.4,.4],'cloths' if 'cloths' in MATS else 'black',9,4) for sg in(1,-1)]; [limb([P(sg*1.6,7.4,84),P(sg*4.4,6.6,84.2)],[.5,.4],'black',7,2) for sg in(1,-1)]
    s.lathe(P(0,-.4,85.4),[(8.3,-1.2),(8.5,0),(8.4,2.4),(10.2,5.6),(9.6,6.8),(0,7.6)],'uniformd',None,28); s.lathe(P(0,-.4,85.4),[(8.55,-.4),(8.7,0),(8.6,2.0),(8.5,2.2)],'black',None,28); limb([P(-6.4,6.2,85),P(0,11.6,83.8),P(6.4,6.2,85)],[(2.6,.45),(3.6,.45),(2.6,.45)],'black',12,6); ball(s,P(0,9.2,89.4),1.6,'goldm',(1,.5,1.2),n=8)
    s.tube([P(-9,8.4,41),P(-10,9.6,36),P(-9.4,9.2,31)],.3,'steel'); s.tube([P(-9.4+1.9*math.cos(a),9.2,29+1.9*math.sin(a)) for a in np.linspace(0,2*math.pi,14,endpoint=False)],.25,'goldm',True); [s.box(P(-9.4+q*1.1,9.4+.2*q,24.8),(.8,.3,6),'goldm',None,.1,(0,q*.2,0)) for q in(-1,0,1)]
M('cloths','fabric','#6a4426',.95,0,10); guard(-30,-108)
# ---- the front door, the desk with tickets, ropes along the way
EY=(EY0+EY1)/2; s.box((x0-3.2,EY,46),(1.6,EY1-EY0,92),'dwood','prop',.2,lm='near'); [s.box((x0-2.2,EY+q*12.4,46),(1.0,19,78),'mwood',None,.4) for q in(1,-1)]; [s.box((x0-1.7,EY+q*12.4,z),(.8,13,26),'dwood',None,.3) for q in(1,-1) for z in(26,60)]; [s.tube([(x0-1.6,EY+q*2.6,38),(x0+.2,EY+q*2.6,40),(x0+.2,EY+q*2.6,50),(x0-1.6,EY+q*2.6,52)],.5,'brass') for q in(1,-1)]; [s.box((x0+.4,y,48),(2.6,3.4,96),'stonec','prop',.3) for y in(EY0-1,EY1+1)]; s.box((x0+.4,EY,95),(2.6,EY1-EY0+8,6),'stonec',None,.4); s.artbox((x0+2.0,EY,101.6),(1.4,20,7.6),{'+x':A['exit']},'black',None,(0,0,0),.2,gloss='pl')
s.box((-150,-88,9),(16,30,18),'mwood','prop',.5); s.box((-150,-88,18.6),(18,32,1.4),'stonec','prop',.4); s.artbox((-141.6,-88,9.5),(.4,20,14.4),{'+x':A['plan']},'dwood',None,(0,0,0),.1,gloss='pa'); s.box((-150,-78,21.4),(7,8,4.4),'black','prop',.4); s.box((-148,-96,19.7),(5,7,.9),'clothw',None,.1); bulb(s,(-151,-90,28),'#ffcf8a',1600,.8,2.2); s.lathe((-151,-90,19.3),[(0,0),(2.4,0),(2.4,.5),(.4,1),(.4,8.4),(0,8.4)],'brass',None,16); s.lathe((-151,-90,26),[(4.6,0),(3.0,5),(2.8,5),(4.4,0)],'xgreen',None,24)
rope([(64,-64.5),(50,-64.5),(36,-64.5),(22,-64.5)]); rope([(-38,-66),(-50,-66)]); rope([(-128,-40),(-124,-54),(-122,-68)]); rope([(-60,-20.5),(-74,-21.5),(-88,-26)]); rope([(28,33.5),(42,37.5),(56,39)]); rope([(-76,88),(-90,88)]); rope([(24,-95),(38,-95),(52,-95)])
# crates under the way down, and more waiting for Monday
s.supports(18,('card',),kinds=('books',),minh=1.6,avoid=lambda x,y:False)
for x,y,z,d,rz,k in((112,34,0,17,.2,0),(130,40,0,14,-.25,1),(116,33,17,11,.5,2),(150,88,0,18,.1,1),(150,68,0,13,-.2,0),(149,87,18,12,.3,2)): s.artbox((x,y,z+d/2),(d,d,d),{'*':A[f'crate{k}']},'dwood','wood',(0,0,rz),.2,gloss='pa')
def moai(x,y,fy,k=1.):
    c,q=math.cos(fy),math.sin(fy); Q=lambda a,w,z,d,f=0:[(x+(px*c-py*q)*k,y+(px*q+py*c)*k,z*k) for px,py in((a+f,-w*.7),(a+f,w*.7),(a-d*.3,w),(a-d,w*.8),(a-d,-w*.8),(a-d*.3,-w))]; loft([Q(6,7,0,14),Q(6.4,7,8,14),Q(5,5.4,12,11),Q(7,6.6,15,12),Q(7.4,6.8,20,13),Q(6.2,6.8,28,13),Q(7.8,7.2,31,14),Q(5.4,6.6,38,12),Q(3.6,5.4,41,9)],'greyrock',smoothed=False,col='prop'); B=lambda a,w,z,d,h:s.box((x+a*c*k,y+a*q*k,z*k),(d*k,w*k,h*k),'greyrock',None,.8*k,(0,0,fy)); B(8.4,7.6,20.6,6.4,1.8); B(8.0,7.2,18.4,5.0,1.6); [ball(s,(x+(6.9*c-sg*3.3*q)*k,y+(6.9*q+sg*3.3*c)*k,27*k),1.5*k,'black',n=10) for sg in(1,-1)]
moai(136,104,-math.pi/2-.5,1.05)
# ---- night: the moon through the glass roof, lamps for the exhibits
light('AREA',(-10,10,124),75000,MOON,100,(-10,10,0)); m_=spot_((60,-30,127),900000,(.62,.76,1.),(-40,30,0),1.2,.8,6)
for x,y,to,e in((-54,-18,(-34,0,26),70000),(-11,33,(-8,0,24),60000),(44,-14,(24,0,22),70000),(58,18,(76,0,36),60000),(-84,14,(-66,0,16),26000)): spot_((x,y,1.6),e,(1.,.72,.40),to,1.1,.8,1.5); s.lathe((x,y,0),[(0,0),(1.6,0),(1.6,1),(1.1,1.9),(.8,1.4),(0,1.4)],'housing','prop',16); s.cyl((x,y,1.5),.75,.2,'bulbw','Z',None,14,0,lm='none')
for x,y,tx,ty,e in((70,-78,70,-78,60000),(-4,-80,-4,-80,60000),(-78,-68,-84,-66,60000),(-70,-36,-66,-34,60000),(-4,-28,-6,-16,42000),(20,48,24,48,60000),(82,78,82,76,60000),(40,102,40,102,56000),(-24,102,-24,102,56000),(-88,102,-88,102,56000),(-144,86,-144,88,46000),(-146,10,-146,10,50000),(140,-40,140,-40,70000),(-150,-70,-150,-70,60000)): spot_((x,y,112),e,(1.,.86,.66),(tx,ty,0),.62,.7,2); s.lathe((x,y,112),[(0,0),(2.0,0),(2.6,1),(2.2,6),(.5,7),(.4,16)],'housing',None,16); s.cyl((x,y,111.9),1.6,.2,'bulbw','Z',None,16,0,lm='none')
hl=light('AREA',(x0+14,EY,84),340000,(1.,.74,.44),12,(0,EY+10,0)); hl2=spot_((x0+6,EY+4,64),1500000,(1.,.72,.42),(0,-40,4),1.2,.5,2); s.hall+=[hl,hl2]; s.meta['door']=[x0,10,-EY]
line(s,'coin',.33,.40,5,9.4); line(s,'ball',.10,.13,3,-9.8,c=1); line(s,'domino',.55,.585,9,9.6); line(s,'block',.44,.48,3,9.8)
# what the machines know (game coordinates): laser gates across the road, beams that walk over it, the guard's torch, the stones in the tomb
TX=-157.; TOMB=[(TX,60,1),(TX,46,-1)]
s.meta['mach']=dict(k='museum',gates=[gate_(x,y,k) for k,(x,y) in enumerate(GATES)],per=2.5,on=.42,walk=[walk_(*q) for q in WALK],torch=dict(c=[-30,78],a=[43,8.5],r=7.6,hand=[-21.4,56,95.2]),stones=[[x+sg*11.2,3.0,-y,-sg,8.4,.5*k] for k,(x,y,sg) in enumerate(TOMB)])
s.meta.update(title='The museum',moonDir=[0,-1,.12],zs=[1.4,6,13,22,34,50,75],key=[152,3,-112])
if __name__=='__main__': main(s,(0,20,40),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
