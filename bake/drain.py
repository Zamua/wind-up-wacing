# 2. THE STORM DRAIN, twenty to five. Under the town: a pipe, a flooded brick hall on pillars, and a pipe up again into the light of the shop.
from homekit import *
s=Room('drain',(-200,200,-130,130,70)); r=s.rng; s.bg.inputs[0].default_value=rgb('#0e1f2c'); s.bg.inputs[1].default_value=.02; s.meta.update(zs=[1.4,6,14,26,40,56],baseSurf='tile')
oneway(s,([(-197,104,34,16,'pipe'),(-184,102,31,16,'pipe'),(-172,99,28,16,'pipe')],[(-160,95,25,16,'pipe'),(-138,84,19,16,'pipe'),(-116,68,12,16,'pipe'),(-100,55,6.6,16,'pipe'),(-88,48,3.6,16,'pipe'),(-82,46,2.6,16,'plank'),(-66,45,.6,16,'plank'),(-60,45,.05,16,'wet'),(-38,45,0,16,'wet'),(-22,48,0,16,'wet'),(-11,59,0,15,'wet'),(-8,74,0,15,'wet'),(-1,89,0,15,'wet'),(15,96,0,15,'wet'),(41,97,0,16,'wet'),(66,95,0,16,'wet'),(83,88,0,16,'wet'),(91,72,0,16,'wet'),(92,45,0,16,'wet'),(90,16,0,16,'wet'),(80,-1,0,16,'wet'),(62,-6,0,15,'wet'),(41,-5,0,16,'wet'),(14,-5,0,15,'wet'),(-10,-4,0,16,'wet'),(-25,-5,0,15,'wet'),(-39,-11,.3,15,'plank'),(-49,-22,3.4,15,'plank'),(-55.5,-35,7.8,15,'plank'),(-57,-47,12.2,15,'plank'),(-54,-58,15.3,15,'plank'),(-50,-63,15.6,15,'ledge'),(-40,-71,15.4,16,'ledge'),(-28,-74.5,15.4,16,'ledge'),(-16,-75,15.4,16,'ledge'),(6,-72,15.4,16,'ledge'),(34,-78,15.4,16,'ledge'),(62,-71,15.4,16,'ledge'),(84,-75,15.45,16,'plank'),(104,-75,15.5,16,'plank'),(118,-75,15.6,15,'pipeb'),(130,-75,16.2,15,'pipeb'),(148,-70,18.6,15,'pipeb'),(163,-56,22,15,'pipeb'),(170,-36,26,15,'pipeb'),(169,-12,30.5,15,'pipeb'),(159,8,35,15,'pipeb'),(148,26,39,15,'pipeb'),(144,46,42.5,15,'pipeb'),(143,64,45,15,'pipeb')]))
X0,X1,Y0,Y1,ZT=-84,116,-90,120,58; PX=(-34,16,66); PY=(-30,20,70); SP_=27
for idx in s.segs(('pipe',)): pipe(s,idx,14.5,'concr',wet=3.4,ribs=24)
for idx in s.segs(('pipeb',)): pipe(s,idx,13.4,'sewer',wet=0,ribs=30,ribm='sewerd')
def trough(idx):      # as round as the pipe where it meets one, flat where it lies on a floor: a curved end stands up like a step on both sides
    n=len(s.P); fl=lambda i:s.St[i%n] in('wet','ledge'); L=np.r_[0,np.cumsum([math.dist(s.P[a],s.P[b]) for a,b in zip(idx,idx[1:])])]; a,b=fl(idx[0]-1),fl(idx[-1]+1) or fl(idx[-1]); ease=lambda d:(lambda q:q*q*(3-2*q))(min(1,max(0,d-1)/15)); it=iter([idx[0],*idx]); k={}
    def prof(w):
        i=next(it); j=idx.index(i) if isinstance(idx,list) else i-idx[0]; e=min(ease(L[j]) if a else 1,ease(L[-1]-L[j]) if b else 1); X=np.linspace(-w/2,w/2,11); return [(x,x*x/27.5*e+.02) for x in X]+[(x,x*x/27.5*e-.9) for x in X[::-1]]
    s.sweep(idx,prof,'timber','wood')
for idx in s.segs(('plank',)): trough(list(idx))
s.startline('near')
# ---- the hall: water for a floor, brick above it
flatp(s,X0,X1,Y0,Y1,0,'stream','floor','tile',30); MATS['stream'].update(surf='tile',ns=.5)
X,Y=np.meshgrid(np.linspace(X0,X1,61),np.linspace(Y0,Y1,61),indexing='ij'); GR=((-9,45),(-9,-5),(91,45),(41,95)); s.sheet(X,Y,X*0+ZT,'sewerd','prop','near',2.0,cut=lambda x,y:any(abs(x-a)<10 and abs(y-b)<10 for a,b in GR))
for a,b in GR:
    [s.box((a-8.6+q*3.4,b,ZT+1.6),(.9,21,1.2),'iron',None,.1) for q in range(6)]; [s.box((a,b+q*7,ZT+1.2),(21,.9,1.0),'iron',None,.1) for q in(-1,0,1)]
    for q in range(4): sd=q*math.pi/2; s.box((a+math.cos(sd)*10.6,b+math.sin(sd)*10.6,ZT+4),(1.4 if q%2==0 else 22.6,1.4 if q%2 else 22.6,10),'sewerd',None,0)
    o=light('SPOT',(a-10,b+6,ZT+44),900000,(.42,.68,1.),3.2,(a+2,b-1,0)); o.data.spot_size=.75; o.data.spot_blend=.5
for x in PX:
    for y in PY:
        s.box((x,y,ZT/2),(9.4,9.4,ZT),'sewer','prop',.3); s.box((x,y,1.6),(13.4,13.4,3.2),'concr','prop',.5); s.box((x,y,SP_-1.2),(12.6,12.6,2.4),'concr',None,.4)
xs=(X0,)+PX+(X1,); ys=(Y0,)+PY+(Y1,)
for y in PY:
    for i in range(4): archwall(s,(xs[i]+(4.7 if i else 0),y),(xs[i+1]-(4.7 if i<3 else 0),y),SP_,ZT,7,'sewer')
for x in PX:
    for i in range(4): archwall(s,(x,ys[i]+(4.7 if i else 0)),(x,ys[i+1]-(4.7 if i<3 else 0)),SP_,ZT,7,'sewer')
W=lambda c,d,m='sewer':s.box(c,d,m,'prop',0)
holewall(s,(X0,46,2.6+14.4),15.4,30,0,ZT,'y',1,'sewer'); W((X0-1.5,-32,ZT/2),(3,96,ZT)); W((X0-1.5,98,ZT/2),(3,44,ZT))
holewall(s,(X1,-75,15.6+13.3),13.8,15,0,ZT,'y',-1,'sewer'); W((X1+1.5,30,ZT/2),(3,180,ZT))
holewall(s,(41,Y1,40),7.4,22,0,ZT,'x',-1,'sewer'); W((-32.5,Y1+1.5,ZT/2),(103,3,ZT)); W((89.5,Y1+1.5,ZT/2),(53,3,ZT))
holewall(s,(-9,Y0,15),14.6,24,0,ZT,'x',1,'sewer'); W((-58.5,Y0-1.5,ZT/2),(51,3,ZT)); W((65.5,Y0-1.5,ZT/2),(101,3,ZT))
def tun(c,ax,L,R,m,cap='black'):   # a side pipe that goes off into the dark
    a=np.linspace(0,2*np.pi,28,endpoint=False); P=np.array([[(c[0]+R*math.cos(t),c[1]+L*u,c[2]+R*math.sin(t)) for t in a] for u in(0,.5,1)]); v,f=grid(P,True); o=mesh('tn',v,f,None,True); q=o.data.polygons[0]
    if q.normal.dot(Vector((c[0],q.center.y,c[2]))-q.center)<0: o.data.flip_normals()
    s.add(o,m,'tile'); s.cyl((c[0],c[1]+L,c[2]),R,.4,cap,'Y',None,28,0)
tun((41,Y1,40),'y',26,7.6,'concr'); tun((-9,Y0,15),'y',-38,14.8,'sewer'); cagelamp(s,-23,Y0-20,20,(1,0),'#5affc0',2600)
# the water that falls from the pipe in the back wall (the page draws it), and where it lands
s.meta['fall']=[41,33.5,-(Y1-5),6,0]
# ---- the ledge along the wall: the dry way round
s.box(((X0+X1)/2,Y0+15,7),(X1-X0,30,14),'sewerd','prop',.4); s.box(((X0+X1)/2,Y0+15,14.8),(X1-X0,31,1.1),'concr','tile',.3); s.box((X1-8,-22,7),(16,76,14),'sewerd','prop',.4); s.box((X1-8,-22,14.4),(17,76,1.0),'concr','tile',.3)
s.box((X0+8,-26,7),(16,92,14),'sewerd','prop',.4); s.box((X0+8,-26,14.4),(17,92,1.0),'concr','tile',.3); s.box((-9,Y0+4,15.4),(34,6,.4),'timber','wood',.2)
for x0,x1 in((-34,14),(18,82)):      # a kerb with an iron rail on it, so that nobody rolls off the ledge by accident
    s.box(((x0+x1)/2,Y0+29.6,16.1),(x1-x0,1.4,1.8),'concr','prop',.3); s.tube([(x0,Y0+29.6,20),(x1,Y0+29.6,20)],.45,'iron'); [s.cyl((x,Y0+29.6,18.4),.45,3.4,'iron','Z',None,10,0) for x in np.linspace(x0,x1,5)]
i_=[q for q in s.segs(('plank',)) if -60<s.P[q[0]][0]<-30 and s.P[q[0]][1]<0][0]      # the way up is a trough of old boards on trestles
for sg in(1,-1): s.sweep(i_[10:],lambda w:[(sg*(w/2+.5)-.5,.6),(sg*(w/2+.5)-.5,3.0),(sg*(w/2+.5)+.5,3.0),(sg*(w/2+.5)+.5,.6)],'timber','wood')
for q in range(12,len(i_)-4,13): p=s.P[i_[q]]; p[2]>4 and [s.box((p[0]+s.R[i_[q]][0]*e,p[1]+s.R[i_[q]][1]*e,(p[2]-1)/2),(1.8,1.8,p[2]-1),'timber','prop',.1,(0,0,math.atan2(s.T[i_[q]][1],s.T[i_[q]][0]))) for e in(-6,6)]
for x in(-58,38,84): cagelamp(s,x,Y0+.6,33,(0,1))
cagelamp(s,X0+.6,-30,34,(1,0)); cagelamp(s,X1-.6,40,34,(-1,0)); cagelamp(s,X0+.6,95,34,(1,0)); cagelamp(s,PX[1],PY[1]-4.9,20,(0,-1)); cagelamp(s,PX[0]+4.9,PY[1],20,(1,0)); cagelamp(s,PX[2],PY[0]+4.9,20,(0,1))
# lamps inside the pipes
for t,st in((.18,'pipe'),(.55,'pipe'),(.25,'pipeb'),(.62,'pipeb')):
    ii=[i for i in range(len(s.P)) if s.St[i]==st]; i=ii[int(t*len(ii))]; R_=14.5 if st=='pipe' else 13.4; p=s.P[i]+s.U[i]*(R_+R_*.62)+s.R[i]*R_*.72; lampm(s,'cage','#ffab4a',8,5); ball(s,tuple(p),1.3,'cage',n=14,lm='none'); s.glow(tuple(p),'#ffab4a',1.4,.9); q=s.P[i]+s.U[i]*(R_+R_*.42)+s.R[i]*R_*.5; light('POINT',tuple(q),3200,(1.,.62,.26),1.)
# the light at the end: the grate in the floor of the shop
i=min(range(len(s.P)),key=lambda i:abs(s.L[i]-s.end)); p=s.P[i]; light('AREA',(p[0],p[1]-2,p[2]+22),60000,(1.,.96,.86),16,(p[0],p[1]-14,p[2])); glowbox(s,(p[0],p[1]+14,p[2]+13),(26,.6,26),lampm(s,'shoplight','#fff2d8',3.2,2.4)); [s.box((p[0]-10+q*4,p[1]+12,p[2]+13),(1.1,.9,26),'iron',None,0) for q in range(6)]
i=min(range(len(s.P)),key=lambda i:abs(s.L[i]-0)); p=s.P[i-28]; light('POINT',(p[0],p[1],p[2]+14),5200,(.45,.7,1.),3)
# ---- what the rain has carried down here
for x,y,rz,k in((-12,26,.4,1.),(40,44,-.5,1.1),(66,46,2.2,.9),(-58,14,.9,1.),(40,-46,.2,1.),(-30,106,-.9,.85),(-60,30,-.3,.8),(88,-44,.8,.9)): boat(s,x,y,rz,k)
for x,y,k in((-46,24,'duck'),(30,58,'duck'),(50,-24,'ball'),(-14,-26,'ball'),(64,28,'duck'),(8,56,'ball')): s.prop(k,x,y,0,r.uniform(0,6))
def bear(x,y,z,rz,k=1.):
    C,Sn=math.cos(rz),math.sin(rz); e=lambda a,b,c,q,m,sc=(1,1,1):ball(s,(x+(a*C-b*Sn)*k,y+(a*Sn+b*C)*k,z+c*k),q*k,m,sc,'cloth'); M('teddy','knit','#a9743f',1,0,6); e(0,0,5,5,'teddy',(.9,1,1.05)); e(1,0,12,3.8,'teddy'); [e(.4,q*3,15,1.4,'teddy') for q in(1,-1)]; [e(5.4,q*3.4,2.2,2.2,'teddy') for q in(1,-1)]; [e(2.6,q*5,7,1.7,'teddy') for q in(1,-1)]; e(4.4,0,11.4,1.5,'cream'); [e(4.3,q*1.4,13,.42,'black') for q in(1,-1)]; e(5.8,0,11.9,.5,'black')
s.box((-58,92,1.6),(40,26,3.2),'sewerd','prop',.8,(0,0,.2)); s.box((-58,92,3.6),(34,20,1.4),'timber','wood',.3,(0,0,.5)); bear(-56,92,4.2,-.9); s.lathe((-72,96,4),[(0,0),(3.6,.2),(4.2,3),(3.8,6),(0,7.6)],'xred','prop',22); s.tube([(-44,88,4),(-40,84,11),(-42,82,15),(-46,83,14)],.5,'xblue'); s.lathe((-41,101,4.2),[(0,.2),(5,.4),(9.5,6),(.4,1.4)],'polyR',None,8); s.artbox((-66,84,8.4),(.6,8,11),{'+x':A3['pk2'],'-x':A3['pk2']},'page','paper',(0,-.2,-2.),0,gloss='art3')
[ball(s,(X0+8+q,-60+q*.4,17.4),2.4,m,col='prop') for q,m in((0,'duck'),(5.4,'xgreen'),(-3,'pinr'))]
lost(s,(PX[0]+4.95,PY[2]-.2,14),0,9)
for a,b in GR: [s.tube([(a+math.cos(q)*9.6,b+math.sin(q)*9.6,ZT+1),(a+math.cos(q)*9.2+math.sin(q*5),b+math.sin(q)*9.2,ZT-6),(a+math.cos(q)*8.4+math.sin(q*3)*2,b+math.sin(q)*8.4,ZT-12-6*math.sin(q*4)**2)],.22,'leafd',res=4) for q in np.arange(.2,6.2,.7)]; leaves(s,[(a+math.cos(q)*9,b+math.sin(q)*9,ZT-k_) for q in np.arange(.2,6.2,.35) for k_ in(0,3,6,9)],'leaf',(.9,1.6),int(a+200))
leaves(s,[(r.uniform(X0+18,X1-18),r.uniform(Y0+18,Y1-3),.08) for _ in range(260)],'aut1',(.8,1.4),4,tilt=.06); leaves(s,[(r.uniform(X0+18,X1-18),r.uniform(Y0+18,Y1-3),.08) for _ in range(220)],'aut0',(.8,1.4),5,tilt=.06)
s.meta.update(title='Storm drain',moonDir=[.2,-1,.1],shafts=[[a,-b,ZT] for a,b in GR],noend=1)
if __name__=='__main__': main(s,(16,20,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=1024,farsize=256)
