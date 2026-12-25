# THE ATTIC: record players that nobody switched off, a dollhouse, an old mattress and everything else that got carried up here.
from mapkit import *
s=Room('attic',(-178,165,-95,95,112)); s.bg.inputs[1].default_value=.06; A=s.ART; A.update(json.load(open('/home/user/race/game/bake/art5.json'))); r=s.rng; s.meta.update(zs=[1.4,6,12,20,32,50,78],base=-34.,baseSurf='rug')
M('boards','planks','#e9dcc6',.72,0,52,'#7d6a55'); M('beam','wood','#8a6848',.9,0,44,'#64482f'); M('sheath','planks','#8f7a66',.95,0,64,'#4c3b2d'); M('fluff','fluff','#ffffff',1,0,22,'#b98a90',surf='fluff'); M('ticking','ticking','#ffffff',.95,0,26,'#c9c4b6'); M('dhout','paint','#d9a7a0',.6,0,24,'#cf9d96'); M('dhroof','scallop','#6f8f94',.85,0,16,'#5a7478'); M('dhwhite','paint','#efe8da',.5,0,24); M('dhfloor','planks','#e2b684',.35,0,24,'#a87c4c'); M('tin','plain','#8d959c',.35,1,16); M('vinyl','plain','#0d0d10',.28,0,16); M('leather','plaster','#5a3322',.55,0,14); M('leatherb','plaster','#2c3a4e',.55,0,14); M('horn','plain','#d8a03a',.22,1,16,'#b98a30')
M('dummy','fabric','#b59a7c',.95,0,12); M('horsew','paint','#d9d2c4',.45,0,20); M('dustsheet','fabric','#cfcac0',1,0,18,'#b9b4aa'); M('webm','paint','#cfd2d8',.7,0,24); M('pl3','knit','#b58050',1,0,8); M('pl6','knit','#e9ddc4',1,0,8)
M('art5','atlas5','#ffffff',.6,0,1,'#a08a70'); m=emis('shadel','#d9905a',.9); m['k']='shadel'; MATS['shadel']=dict(tex='fabric',tint='#e8b27a',rough=.95,metal=0,scale=14,avg='#d9905a',emit=.9); s.bm['shadel']=m

for k,c,e in(('globe','#5fa8d8',1.0),('globel','#e8b45c',.95)): m=emis(k,c,e); m['k']=k; MATS[k]=dict(tex='paint',tint=c,rough=.4,metal=0,scale=20,avg=c,emit=e); s.bm[k]=m
lamp(s,'bulbw','#ffbe6a',9,6); lamp(s,'dhl','#ffc26e',5,5)
HX0,HX1,HY0,HY1=-96.,-40.,-14.,30.; UP=17.6; DZ=10.; BZ=9.; HA=(52.,70.5,-90.,-62.)
s.course([[(-40,-76,0,17,'tape'),(-10,-76,0,17,'tape'),(24,-76,0,16,'tape'),(38,-76,.04,13,'card'),(51.6,-76,3.1,13,'air'),(71.5,-76,0,17,'tape'),(88,-75.6,0,17,'tape'),(105,-72.5,0,17,'tape'),(120.4,-65,.04,17,'card'),(137,-50,2.0,13.5,'card'),(145,-32,4.6,12.5,'card'),(141,-11,7.6,12.5,'card'),(125,4,9.6,13,'card'),(110,8,DZ+.02,15,'card'),(97.8,8,DZ,27.4,'deck'),(80,8,DZ,28,'deck'),(43,8,DZ,28,'deck'),(6,8,DZ,28,'deck'),(-10,8,DZ,27.4,'deck'),(-11.4,8,DZ+.02,26.4,'card'),(-25,8,13.2,19.4,'card'),(-38.6,8,UP+.02,13,'card'),(-40.4,8,UP,13,'ttape'),(-70,8,UP,13,'ttape'),(-101.8,8,UP,13,'air'),(-118,8,BZ,22,'bed'),(-134,8.6,BZ,20,'bed'),(-148,14.5,BZ,18,'bed'),(-155.5,28,BZ,17,'bed'),(-153,44,BZ,17,'bed'),(-142,58,BZ,17,'bed'),(-124,63.5,BZ,16,'bed'),(-107,63,BZ+.02,18.5,'card',1),(-92,59.5,6.6,13.5,'card',6),(-78.5,50.5,3.4,13.5,'card',8),(-70.6,39.5,.75,13.5,'card',3),(-68.2,32.4,.06,13.5,'ttape'),(-68,28,.1,13,'ttape'),(-68,6,.1,13,'ttape'),(-68,-14,0,14,'tape'),(-71,-27,0,15,'tape'),(-80,-39,0,15,'tape'),(-95,-44.8,0,15,'tape'),(-114,-45.6,0,15,'tape'),(-132,-45.8,0,14.5,'tape'),(-146,-50,0,14.5,'tape'),(-151.5,-61,0,14.5,'tape'),(-146,-72,0,15,'tape'),(-132,-76.2,0,16,'tape'),(-110,-76.4,0,17,'tape'),(-75,-76,0,17,'tape')]])
s.build('plasticb',(52,6,308,63,43)); s.startline()
x0,x1,y0,y1,H=s.B
give=lambda x:np.clip((-106.5-x)/9,0,1)      # the mattress gives way where the cardboard road starts
soft=lambda x,y:BZ-.1+give(x)*(.1+.10*math.cos(x*math.pi/8.5)*math.cos(y*math.pi/8.6)) if -173<x<-104 and -12<y<74 else float('nan')
for idx in s.segs(('bed',)): s.tapes(idx,'near',top=soft)
# ---- the floor: old boards, and where they stop, wool between the joists
hx0,hx1,hy0,hy1=HA; FL=(-36.,152.,60.,90.)
gx=np.unique(np.r_[np.linspace(x0,x1,36),[hx0,hx1,FL[0],FL[1]]]); gy=np.unique(np.r_[np.linspace(y0,y1,24),[hy0,hy1,FL[2],FL[3]]]); X,Y=np.meshgrid(gx,gy,indexing='ij')
inr=lambda R,x,y:R[0]<x<R[1] and R[2]<y<R[3]
s.sheet(X,Y,X*0,'boards','wood','floor',cut=lambda x,y:inr(HA,x,y) or inr(FL,x,y))
def edge(R,z=0,t=1.2,m='boards'):
    a,b,c,d=R; [s.box(((a+b)/2,yy,z-t/2-.01),(b-a,.3,t),m,None,0) for yy in(c-.1,d+.1)]; [s.box((xx,(c+d)/2,z-t/2-.01),(.3,d-c,t),m,None,0) for xx in(a-.1,b+.1)]
edge(FL); nx=(int((FL[1]-FL[0])/15.7)); JX=np.linspace(FL[0]+7,FL[1]-7,nx)
for x in JX: s.box((x,(FL[2]+FL[3])/2,-1.3),(1.9,FL[3]-FL[2],2.4),'beam','wood',.15)
X,Y=np.meshgrid(np.linspace(FL[0],FL[1],150),np.linspace(FL[2],FL[3],34),indexing='ij'); d=np.min([np.abs(X-x) for x in JX],0); e=np.minimum(d-.9,np.minimum(np.minimum(X-FL[0],FL[1]-X),np.minimum(Y-FL[2],FL[3]-Y))); Z=-1.5+1.45*np.clip(e/3.2,0,1)**.5+.5*(vnoise(X*.35,Y*.35,3)-.5)+.35*(vnoise(X*1.1,Y*1.1,4)-.5)
s.sheet(X,Y,Z,'fluff','fluff','near')
# ---- the loft hatch: a frame, the ladder, and the landing downstairs
[s.box((xx,(hy0+hy1)/2,-1.4),(1.6,hy1-hy0+3,3.6),'beam','wood',.2) for xx in(hx0-.8,hx1+.8)]; [s.box(((hx0+hx1)/2,yy,-1.4),(hx1-hx0+3,1.6,3.6),'beam','wood',.2) for yy in(hy0-.8,hy1+.8)]
hc,hd=(hx0+hx1)/2,(hy0+hy1)/2
for c,d in(((hx0-22,hd,-20),(1,66,34)),((hx1+22,hd,-20),(1,66,34))): s.box(c,d,'cream','prop',0,lm='near')
for yy in(hy0-18,hy1+20): s.box((hc,yy,-20),(62,1,34),'cream','prop',0,lm='near')
X,Y=np.meshgrid(np.linspace(hx0-22,hx1+22,8),np.linspace(hy0-18,hy1+20,8),indexing='ij'); o=s.sheet(X,Y,X*0-3.2,'cream',None,'near',cut=lambda x,y:hx0-1<x<hx1+1 and hy0-1<y<hy1+1); o.data.flip_normals()
s.box((hc,hd,-34.6),(62,66,1),'oak','wood',0); s.box((hc,hd,-33.9),(34,48,.5),'knit_red','rug',.2)
for sg in(1,-1): s.box((hc+sg*5.2,hy1-9.5,-17),(1.1,2.2,37),'pine','prop',.2,(-.30,0,0))
for k in range(9): z=-31+k*3.7; s.box((hc,hy1-9.5+(z+17)*math.tan(.30)*1.0,z),(9.6,1.7,.7),'pine','prop',.15)
# ---- the roof
SL=(H-16)/95.; roofz=lambda y:H-abs(y)*SL; an=math.atan(SL)
for sg in(1,-1):
    X,Y=np.meshgrid(np.linspace(x0,x1,8),np.linspace(0,sg*95,6),indexing='ij'); o=s.sheet(X,Y,H-np.abs(Y)*SL,'sheath','prop','far'); 
    if o.data.polygons[0].normal.z>0: o.data.flip_normals()
    for x in np.arange(x0+9,x1,22.): s.box((x,sg*47.5,H-47.5*SL-3.0),(2.4,95/math.cos(an),5.4),'beam',None,.2,(-sg*an,0,0),lm='far'); s.box((x,sg*93.4,8),(2.4,2.6,16),'beam',None,.2)
    s.box(((x0+x1)/2,sg*95.6,8),(x1-x0+4,1.2,16),'sheath','prop',0,lm='far'); s.box(((x0+x1)/2,sg*93.6,.9),(x1-x0,1.6,1.8),'beam',None,.15)
s.box(((x0+x1)/2,0,H-2.5),(x1-x0,2.6,7),'beam',None,.2,lm='far')
for x in np.arange(x0+9,x1,44.): s.box((x+1.9,0,82),(1.6,58,4.2),'beam',None,.2,lm='far')
def gable(xw,sg,hole=None):   # a house-shaped wall, with a round hole
    P=[(-95.6,-1),(95.6,-1),(95.6,16),(0,H+.6),(-95.6,16)]; cy,cz,R=hole or(0,50,.01); th=sorted(set([math.atan2(z-cz,y-cy) for y,z in P]+list(np.linspace(-math.pi,math.pi,97)[:-1])))
    def out(t):
        b=1e9
        for i in range(5):
            (ay,az),(by,bz)=P[i],P[(i+1)%5]; dy,dz=math.cos(t),math.sin(t); ey,ez=by-ay,bz-az; D_=dy*ez-dz*ey
            if abs(D_)<1e-9: continue
            q=((ay-cy)*ez-(az-cz)*ey)/D_; u=((ay-cy)*dz-(az-cz)*dy)/D_
            if q>0 and -1e-6<=u<=1+1e-6: b=min(b,q)
        return b
    V_=[];n=len(th)
    for t in th: q=out(t); V_+=[(xw,cy+R*math.cos(t),cz+R*math.sin(t)),(xw,cy+q*math.cos(t),cz+q*math.sin(t))]
    F=[(2*i,2*i+1,2*((i+1)%n)+1,2*((i+1)%n)) for i in range(n)]; o=mesh('gable',V_,F,None,False); 
    if o.data.polygons[0].normal.x*sg>0: o.data.flip_normals()
    s.add(o,'brick' if sg<0 else 'sheath','prop','far')
WZ,WR=68.,15.; gable(x1,1,(0,WZ,WR)); gable(x0,-1)
for y in np.arange(-88,89,22): h=roofz(y)-1; s.box((x1-1.4,y,h/2 if abs(y)>WR else (WZ-WR)/2),(2.8,2.4,h if abs(y)>WR else WZ-WR),'beam',None,.2,lm='far')
s.box((x1-1.4,0,WZ-WR-1.4),(2.8,46,2.8),'beam',None,.2,lm='far'); s.box((x1-1.4,0,WZ+WR+1.4),(2.8,46,2.8),'beam',None,.2,lm='far')
s.tube([(x1-.4,(WR+.4)*math.cos(t),WZ+(WR+.4)*math.sin(t)) for t in np.linspace(0,2*np.pi,56,endpoint=False)],1.3,'dhwhite',True,None,8); [s.box((x1+.3,0,WZ),(.9,.9,2*WR) if q else (.9,2*WR,.9),'dhwhite',None,.1) for q in(0,1)]
o=mesh('sky',[(x1+2.2,-22,WZ-22),(x1+2.2,22,WZ-22),(x1+2.2,22,WZ+22),(x1+2.2,-22,WZ+22)],[(3,2,1,0)],None,False); m=emis('night','#3b5a92',.55); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#3b5a92',rough=1,metal=0,scale=60,avg='#3b5a92',emit=.5); s.bm['nightsky']=m; o.visible_shadow=False; s.add(o,'nightsky',None,'none')
# ---- three record players in a row, standing on whatever was there
def carton(x,y,z,w,d,h,rz=0,m='card',tapec='tapew',open_=0,col='paper'):   # a taped cardboard box
    c,q=math.cos(rz),math.sin(rz); P=lambda a,b:(x+a*c-b*q,y+a*q+b*c); s.box((x,y,z+h/2),(w,d,h),m,col,.25,(0,0,rz))
    if not open_: s.box((x,y,z+h+.02),(w+.06,2.0,.06),tapec,None,0,(0,0,rz)); [s.box((*P(sg*(w/2+.02),0),z+h-1.6),(.06,2.0,3.2),tapec,None,0,(0,0,rz)) for sg in(1,-1)]
def deck(cx,cy,R,plx,plw,pld,m,rot):   # rot 0: the front faces -y
    z=DZ; s.box((plx,cy,z-1.54),(plw,pld,3.0),m,'wood',.35); s.box((plx,cy,z-1.52),(plw+.1,pld+.1,.5),'black',None,.1); [s.cyl((plx+a*(plw/2-3),cy+b*(pld/2-3),z-3.5),1.3,.9,'black','Z',None,18,.1) for a in(1,-1) for b in(1,-1)]
    s.cyl((cx,cy,z-.18),R+.8,.32,'tin','Z',None,64,.05)
def turnarm(px,py,cx,cy,l,ra,rb):    # angles, seen in the game's plane, at which the needle is ra and rb from the middle
    def ang(R):
        D_=math.hypot(cx-px,cy-py); b=math.atan2(-(cy-py),cx-px); q=math.acos(max(-1,min(1,(l*l+D_*D_-R*R)/(2*l*D_)))); return b,q
    b,q0=ang(ra); _,q1=ang(rb); return b,q0,q1
RA,RB,RC=14.,11.,14.; deck(80,8,RA,80.5,36,37.4,'walnut',0); deck(43,8,RB,43,29,34.4,'cream',1); deck(6,8,RC,5.6,35,37.4,'oak',0)
arms=[]
for (cx,R,px,py,l,sg,P,O) in((80,RA,95.4,24.6,19.6,1,19.,0.),(43,RB,30.6,-8.3,18.4,1,15.,6.),(6,RC,-8.4,24.6,18.8,1,23.,11.)):
    b,q0,q1=turnarm(px,py,cx,8,l,R-1.6,R*.42); arms.append([px,DZ,-py,l,round(b+sg*q0,4),round(b+sg*q1,4),P,O])
for a,b,c in((60.2,8,.05),(25.6,8,-.04)): s.artbox((a,b,DZ-.19),(11.5,30,.34),{'+z':A['lp2'] if a>40 else A['lp5']},'page','paper',(0,0,c),.05,gloss='art5')
s.meta['mach']=dict(k='attic',decks=[[80,DZ,-8,RA,-2.1],[43,DZ,-8,RB,-2.85],[6,DZ,-8,RC,-1.8]],arms=arms,bed=[-172.,-104.,-74.,12.,BZ],beams=[[[163,68,0],[73,9,11.2],13.5,14.5,'#a9c4ff',.055],[[61.2,-1,76],[61.2,62,58],9,24,'#ffd9a0',.5,1]])
# yardsticks on edge, so that nobody is thrown off a record
for sg in(1,-1):
    for q in range(3):
        xa,xb=99.6-q*37.3,99.6-(q+1)*37.3; y=8+sg*14.3; s.box(((xa+xb)/2,y,DZ+.78),(xb-xa+.02 if xb>xa else xa-xb-.02,.42,1.6),('pine','tapey','pine')[q],'wood',.06)
        for e in range(1,37): s.box((xa-e*37.3/37,y-sg*.225,DZ+1.58-(.45 if e%6 else .8)/2),(.10,.03,.45 if e%6 else .8),'black',None,0)
        for x in(xa-(1.2 if q else 3.4),xb+(1.2 if q<2 else 3.4)): s.box((x,y+sg*.95,DZ+.62),(1.5,1.44,1.2),('xred','xblue')[q%2],None,.15)
# what they stand on
z=DZ-3.95
carton(71.5,-1.5,0,17,17,z,.02); carton(90.5,0,0,16,18,z,-.03); carton(71,17,0,18,16,z,.04); carton(89.6,17.5,0,17,17,z,-.02)
[s.artbox((43+a*7.4,8+b*7.6,z/2),(14.2,14.6,z),{'*':A['crate']},'pine','prop',(0,0,.03*a*b),.2) for a in(1,-1) for b in(1,-1)]
s.box((5.6,8,z/2-.05),(33,30,z-.1),'leather','prop',.8); [s.box((5.6+q*10,8,z/2),(2.2,30.3,z+.1),'leatherb',None,.2) for q in(1,-1)]; [s.box((5.6+a*16.2,8+b*14.7,z-.9),(1.6,1.6,1.8),'brass',None,.3) for a in(1,-1) for b in(1,-1)]; s.box((5.6,-7.3,z-2),(3.4,.6,2.2),'brass',None,.2)
# ---- the dollhouse
def pane(ax,at_,a0,a1,z0,z1,m,holes=(),t=1.0,mi=None,col='prop'):   # a wall with openings (a0,a1,z0,z1); ax: the way it faces
    def put(u0,u1,v0,v1):
        if u1-u0<.02 or v1-v0<.02: return
        c=[at_,(u0+u1)/2]; d=[t,u1-u0]; 
        if ax=='y': c=c[::-1]; d=d[::-1]
        s.box((c[0],c[1],(v0+v1)/2),(d[0],d[1],v1-v0),m,col,0)
    u=a0
    for p,q,v0,v1 in sorted(holes): put(u,p,z0,z1); put(p,q,z0,v0); put(p,q,v1,z1); u=q
    put(u,a1,z0,z1)
C1,C2,RZ=UP-1.2,33.2,52.
s.box(((HX0+HX1)/2,(HY0+HY1)/2,.04),(HX1-HX0,HY1-HY0,.12),'dhfloor','wood',0); s.box(((HX0+HX1)/2,(HY0+HY1)/2,UP-.6),(HX1-HX0+1,HY1-HY0,1.2),'dhfloor','wood',0); s.box(((HX0+HX1)/2,(HY0+HY1)/2,C2+.5),(HX1-HX0+1,HY1-HY0,1.),'dhwhite','prop',0)
DY=(-.6,16.6); pane('x',HX1,HY0,HY1,0,C2,'dhout',[(4,14,3.4,12.4),(*DY,UP,UP+12.6)][1:],1.2); pane('x',HX0,HY0,HY1,0,C2,'dhout',[(*DY,UP,UP+12.6)],1.2); pane('y',HY1,HX0,HX1,0,C2,'dhout',[(-77,-59,0,14.2),(-91,-83,UP+4,UP+11.5),(-53,-45,UP+4,UP+11.5)],1.2)
WL,WR_=-78.2,-57.8
pane('x',WL,HY0,HY1,.1,C1,'dhwhite',[(-9,4,.1,12)]); pane('x',WR_,HY0,HY1,.1,C1,'dhwhite',[(-9,4,.1,12)]); pane('x',-77.6,HY0,HY1,UP,C2,'dhwhite',[(*DY,UP,UP+12.6)]); pane('x',-58.4,HY0,HY1,UP,C2,'dhwhite',[(*DY,UP,UP+12.6)])
# roof
for sg in(1,-1):
    ym=(HY0+HY1)/2; hw=(HY1-HY0)/2+3; L=math.hypot(hw,RZ-C2-.6); a=math.atan2(RZ-C2-.6,hw); s.box((-68,ym+sg*hw/2,(RZ+C2+.6)/2+.2),(HX1-HX0+7,L,1.1),'dhroof','prop',.1,(-sg*a,0,0))
for x in(HX0+.2,HX1-.2): o=mesh('gb',[(x-.5,HY0,C2+1),(x-.5,HY1,C2+1),(x-.5,ym,RZ-1),(x+.5,HY0,C2+1),(x+.5,HY1,C2+1),(x+.5,ym,RZ-1)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],None,False); s.add(o,'dhout','prop')
s.box((-50,20,RZ+1),(5,5,13),'brick','prop',.2); s.box((-50,20,RZ+8),(6.4,6.4,1.6),'dhwhite',None,.2)
# the front, hinged open to both sides
for a,b,sg in((HX0-.8,HX0-28.6,-1),(HX1+.8,HX1+28.6,1)):
    c=(a+b)/2; w=abs(b-a); holes=[(c-4,c+4,4.4,12.4),(c-4,c+4,UP+4,UP+12)]; pane('y',HY0-1.2,min(a,b),max(a,b),.3,C2,'dhout',holes,1.1); [s.box((a-sg*.4,HY0-.9,z),(.9,1.5,2.4),'brass',None,.2) for z in(4,17,29)]
    for p,q,v0,v1 in holes: 
        for u in(p,q): s.box((u,HY0-1.2,(v0+v1)/2),(.9,1.6,v1-v0+1.6),'dhwhite',None,.1)
        for v in(v0,v1): s.box(((p+q)/2,HY0-1.2,v),(q-p+1.4,1.6,.9),'dhwhite',None,.1)
        s.box(((p+q)/2,HY0-1.2,(v0+v1)/2),(.5,.8,v1-v0),'dhwhite',None,0); s.box(((p+q)/2,HY0-1.2,(v0+v1)/2),(q-p,.8,.5),'dhwhite',None,0)
# the balcony
s.box((HX0-3.2,8,UP-.6),(6,17.6,1.2),'dhwhite','wood',.1)
for sg in(1,-1): s.box((HX0-3.2,8+sg*8.4,UP+3.0),(6,.6,.6),'dhwhite','prop',.1); [s.box((HX0-1.2-q*1.6,8+sg*8.4,UP+1.4),(.45,.45,2.8),'dhwhite',None,.05) for q in range(4)]; s.box((HX0-5.4,8+sg*8.0,(UP-1.2)/2),(1.4,1.4,UP-1.2),'dhwhite','prop',.2)
# ---- the mattress
s.box((-138,31,BZ/2-.15),(68,86,BZ-.3),'ticking','spring',2.2,seg=4); X,Y=np.meshgrid(np.linspace(-170.6,-105.4,76),np.linspace(-10.6,72.6,90),indexing='ij'); s.sheet(X,Y,BZ-.1+give(X)*(.1+.10*np.cos(X*math.pi/8.5)*np.cos(Y*math.pi/8.6)),'ticking','spring','near')
[s.tube([(-138+34*a+0*b,31+43*b,z) for a,b in((1,-.95),(1,.95),(.93,1),(-.93,1),(-1,.95),(-1,-.95),(-.93,-1),(.93,-1))],.45,'leatherb',True,None,6) for z in(.9,8.0)]
o=s.box((-111.5,38.5,BZ+2.3),(11,23,5),'white','cloth',2.3,(0,0,.06),seg=5); s.box((-111.5,38.5,BZ+2.3),(11.6,23.6,.5),'cream',None,.2,(0,0,.06))   # a pillow, in the way of those who cut the corner
# ---- wallpaper, floors and furniture of the dollhouse
def paper(ax,at_,a0,a1,z0,z1,k,face,sz=15.):    # wallpaper on one side of a wall, in whole and part tiles
    q=A[k]; u=a0
    while u<a1-.01:
        w=min(sz,a1-u); v=z0
        while v<z1-.01:
            h=min(sz,z1-v); R_=[q[0],q[1],q[2]*w/sz,q[3]*h/sz]; P=[(at_,u,v),(at_,u+w,v),(at_,u+w,v+h),(at_,u,v+h)] if ax=='x' else [(u,at_,v),(u+w,at_,v),(u+w,at_,v+h),(u,at_,v+h)]
            if (face<0)==(ax=='x'): P=[P[1],P[0],P[3],P[2]]
            quad(s,P,'art5','near',R_); v+=h
        u+=w
B0,B1=HY1-.62,HY0+.0
paper('y',B0,HX0+.7,WL-.5,.1,C1,'wpKit',-1); paper('y',B0,WR_+.5,HX1-.7,.1,C1,'wpDam',-1); paper('y',B0,HX0+.7,-78.1,UP,UP+4,'wpBlue',-1); paper('y',B0,HX0+.7,-91,UP+4,UP+11.5,'wpBlue',-1); paper('y',B0,-83,-78.1,UP+4,UP+11.5,'wpBlue',-1); paper('y',B0,HX0+.7,-78.1,UP+11.5,C2,'wpBlue',-1); paper('y',B0,-77.1,-58.9,UP,C2,'wpDots',-1); paper('y',B0,-57.9,-53,UP,C2,'wpRose',-1); paper('y',B0,-45,HX1-.7,UP,C2,'wpRose',-1); paper('y',B0,-53,-45,UP,UP+4,'wpRose',-1); paper('y',B0,-53,-45,UP+11.5,C2,'wpRose',-1)
paper('x',HX0+.62,HY0,HY1-.6,.1,C1,'wpKit',1); paper('x',WL-.52,HY0,-9,.1,C1,'wpKit',-1); paper('x',WL-.52,4,HY1-.6,.1,C1,'wpKit',-1); paper('x',HX1-.62,HY0,HY1-.6,.1,C1,'wpDam',-1); paper('x',WR_+.52,HY0,-9,.1,C1,'wpDam',1); paper('x',WR_+.52,4,HY1-.6,.1,C1,'wpDam',1); [paper('x',WL+.52,a,b,.1,C1,'wpDuck',1) for a,b in((HY0,-9),(4,HY1-.6))]; [paper('x',WR_-.52,a,b,.1,C1,'wpDuck',-1) for a,b in((HY0,-9),(4,HY1-.6))]
for x,k,f in((HX0+.62,'wpBlue',1),(-78.12,'wpBlue',-1),(-77.08,'wpDots',1),(-58.92,'wpDots',-1),(-57.88,'wpRose',1),(HX1-.62,'wpRose',-1)): [paper('x',x,a,b,UP,C2,k,f) for a,b in((HY0,DY[0]),(DY[1],HY1-.6))]; paper('x',x,DY[0],DY[1],UP+12.6,C2,k,f)
def frame3(x0_,x1_,z0_,z1_,y,t=.5,d=1.5,m='dhwhite'):   # a white frame round an opening in a wall that faces y
    for x in(x0_,x1_): s.box((x,y,(z0_+z1_)/2),(t*2,d,z1_-z0_+t*2),m,None,.08)
    for z in(z0_,z1_): s.box(((x0_+x1_)/2,y,z),(x1_-x0_,d,t*2),m,None,.08)
for a,b in((-91,-83),(-53,-45)): frame3(a,b,UP+4,UP+11.5,HY1); s.box(((a+b)/2,HY1,UP+7.7),(.4,.6,7.5),'dhwhite',None,0); s.box(((a+b)/2,HY1,UP+7.7),(8,.6,.4),'dhwhite',None,0)
for x in(-77.2,-58.8): s.box((x,HY1,7.1),(.9,1.6,14.2),'dhwhite',None,.08)
s.box((-68,HY1,14.6),(19.4,1.6,.9),'dhwhite',None,.08)
for x in(HX0,-77.6,-58.4,HX1):
    for y in DY: s.box((x,y+(.25 if y<5 else -.25)*-1,UP+6.3),(1.7,.7,12.6),'dhwhite',None,.08)
    s.box((x,8,UP+12.9),(1.7,18,.8),'dhwhite',None,.08)
# banisters upstairs: you look into the rooms and do not end up in them
for y in(-.66,16.66):
    for x in(-69.9,-64.1): s.box((x,y,UP+1.8),(.8,.8,3.6),'dhwhite','prop',.1); s.box((x,y,UP+3.7),(1.1,1.1,.4),'walnut',None,.1)      # an opening for the clown boxes (src/spots.json)
    for a,b in((HX0+.6,-78.1),(-77.1,-70.3),(-63.7,-58.9),(-57.9,HX1-.6)):
        s.box(((a+b)/2,y,UP+2.75),(b-a,.55,.5),'walnut',None,.12); s.box(((a+b)/2,y,UP+.2),(b-a,.5,.4),'dhwhite',None,.05); n=int((b-a)/1.5); [s.box((a+(q+.5)*(b-a)/n,y,UP+1.45),(.34,.34,2.2),'dhwhite',None,.05) for q in range(n)]; s.box(((a+b)/2,y,UP+1.5),(b-a,.5,3.0),None,'prop',0,lm='phys')
# clapboards on the outside walls, a cornice, corner posts
for z in np.arange(1.6,C2,2.2):
    for (x,sg) in((HX0-.62,-1),(HX1+.62,1)):
        for a,b in(((HY0,HY1),) if not UP-1.6<z<UP+13.4 else ((HY0,DY[0]-.7),(DY[1]+.7,HY1))): s.box((x,(a+b)/2,z),(.25,b-a,2.0),'dhout',None,0,(0,-sg*.07,0))
s.box((-68,HY1+.9,C2+.3),(HX1-HX0+4,1.2,1.6),'dhwhite',None,.2); s.box((-68,HY0-.5,C2+.3),(HX1-HX0+2,1.2,1.6),'dhwhite',None,.2)
for x in(HX0-.4,HX1+.4): s.box((x,HY1+.3,C2/2),(1.4,1.4,C2),'dhwhite',None,.15)
quad(s,[(HX0+.7,HY0+.3,.115),(WL-.5,HY0+.3,.115),(WL-.5,HY1-.7,.115),(HX0+.7,HY1-.7,.115)],'art5','near',A['flCheck']); quad(s,[(WR_+2.5,-6,.12),(HX1-2,-6,.12),(HX1-2,18,.12),(WR_+2.5,18,.12)],'art5','near',A['flRug'])
def dbox(c,d,m='pine',col='prop',b=.12,rz=0): return s.box(c,d,m,col,b,(0,0,rz))
def dchair(x,y,z,rz,m='walnut'):
    P=lambda a,b,c:(x+a*math.cos(rz)-b*math.sin(rz),y+a*math.sin(rz)+b*math.cos(rz),z+c); dbox(P(0,0,2.5),(2.6,2.6,.4),m,'prop',.1,rz); [s.box(P(a,b,1.2),(.35,.35,2.4),m,None,.05,(0,0,rz)) for a in(1.05,-1.05) for b in(1.05,-1.05)]; [s.box(P(-1.15,b,4.2),(.3,.35,3.2),m,None,.05,(0,0,rz)) for b in(-1.05,0,1.05)]; s.box(P(-1.15,0,5.8),(.4,2.6,.7),m,None,.1,(0,0,rz))
def dlamp(x,y,z,h,e,col='#ffc26e',sh='cream'): s.cyl((x,y,z+h/2-.6),.16,h-1,'brass','Z',None,8,0); s.lathe((x,y,z),[(0,.3),(.8,.25),(.9,0)],'brass',None,14); s.lathe((x,y,z+h-1.8),[(1.5,0),(.9,1.9)],sh,None,20); s.lathe((x,y,z+h-1.1),[(0,-.45),(.45,0),(0,.45)],'dhl',None,10,'none'); s.glow((x,y,z+h-1.1),col,.55,.8); light('POINT',(x,y,z+h-.2),e*2.6,rgb(col)[:3],.4)
def pend(x,y,z,e,col='#ffc26e',c='xred',l=2.2): s.tube([(x,y,z),(x,y,z-l)],.10,'black',res=4); s.lathe((x,y,z-l-1.1),[(1.7,0),(.4,1.1),(0,1.2)],c,None,20); s.lathe((x,y,z-l-1.2),[(0,-.5),(.5,0),(0,.5)],'dhl',None,10,'none'); s.glow((x,y,z-l-1.4),col,.6,.8); light('POINT',(x,y,z-l-2.2),e,rgb(col)[:3],.5)
# kitchen
dbox((-92.6,24,3),(5,9.6,6),'dhwhite'); s.box((-92.6,24,6.15),(5.3,9.9,.4),'worktop',None,.1); [s.cyl((-92.8+a*1.2,25.6+b*1.3,6.42),.85,.14,'black','Z',None,14,0) for a in(1,-1) for b in(1,-1)]; s.lathe((-92.0,24.5,6.45),[(0,.05),(1.0,.05),(1.05,1.5),(.95,1.5),(.9,.2),(0,.2)],'xred',None,18); dbox((-92.4,13.5,4.6),(5,4.6,9.2),'cream'); s.box((-89.8,12.2,5.4),(.2,.3,2.4),'chrome',None,.05); s.cyl((-86,-3,4.9),3.6,.5,'pine','Z','prop',28,.1); s.cyl((-86,-3,2.5),.5,4.8,'pine','Z',None,12,0); s.cyl((-86,-3,.35),2,.5,'pine','Z',None,18,.1); dchair(-86,-8.2,.1,math.pi/2); dchair(-90.9,-2.4,.1,0); s.lathe((-86,-3,5.2),[(0,.1),(1.2,.1),(1.7,.8),(1.6,.8),(1.1,.2)],'xblue',None,18); pend(-87,8,C1,240)
# sitting room
dbox((-45,25.4,1.9),(10,4.4,1.8),'cushion','cloth',.5); dbox((-45,27.4,3.6),(10,1.4,4.4),'cushion','cloth',.5); [dbox((-45+q*4.8,25.4,2.6),(1.3,4.4,2.6),'cushion','cloth',.4) for q in(1,-1)]; dbox((-54.6,23.6,4.9),(4,7,9.6),'walnut'); bookrow(s,-52.2,20.6,5.6,6.2,2.2,'y','+x',2.6); bookrow(s,-52.2,20.6,2.3,6.2,2.2,'y','+x',2.6); dlamp(-42.6,14.5,.12,9,420); dbox((-42.8,-9.4,2.4),(3.2,5,4.6),'walnut'); s.artbox((-44.5,-9.4,3.1),(.2,3.6,2.4),{'-x':A['radio']},'black',None,(0,0,0),0,gloss='art5'); wallpic(s,'admiral',(-46,B0-.1,11.6),4.2,5.6,'-y','art5',.3)
# hall, bedrooms, bathroom
pend(-68,14,C1,1500,c='xgreen'); wallpic(s,'map',(WL+.75,16,9),7,4.6,'+x','art5',.25)
dbox((-49,22.6,UP+1.7),(8,12.6,2.4),'white','cloth',.6); s.box((-49,20.6,UP+3.1),(8.3,9,.7),'knit_red','cloth',.3); dbox((-49,28.6,UP+3.6),(8.4,.7,7),'walnut'); s.box((-49,26.4,UP+3.3),(6.4,2.6,1.1),'white',None,.45); dbox((-43,27,UP+1.8),(2.6,2.6,3.6),'walnut'); dlamp(-43,27,UP+3.6,4.6,330); dbox((-55.5,-7,UP+4.6),(4.2,7,9.2),'walnut'); s.box((-53.3,-7,UP+4.6),(.1,.2,8.4),'black',None,0)
s.lathe((-68,25.4,UP),[(0,.7),(3.0,.8),(3.6,1.8),(3.8,4.2),(4.1,4.3),(4.0,4.6),(3.5,4.4),(3.2,1.8),(2.6,1.2),(0,1.1)],'ceramic','prop',26,scale=(1.4,.9,1)); s.lathe((-68,25.4,UP+3.6),[(0,0),(3.4,0)],'water',None,24,scale=(1.4,.9,1)); [s.cyl((-68+a*3.4,25.4+b*2.2,UP+.4),.35,.9,'brass','Z',None,10,.1) for a in(1,-1) for b in(1,-1)]; s.lathe((-60.8,27.5,UP),[(.9,0),(.8,2.6),(1.9,4.4),(1.7,4.4),(0,3.4)],'ceramic','prop',18); pend(-68,20,C2,900,'#ffe0b0','cream'); wallpic(s,'lp1',(-60.8,B0-.1,UP+8),3.4,3.4,'-y','art5',.25)
dbox((-92,22,UP+1.6),(6.6,12,2.2),'white','cloth',.6); s.box((-92,20.2,UP+2.9),(6.9,8.6,.6),'knit_green','cloth',.3); dbox((-92,28.4,UP+3.0),(7,.7,5.8),'dhwhite'); s.box((-92,25.8,UP+3.0),(5.2,2.4,1.0),'white',None,.45); dbox((-82,26.6,UP+2.2),(4.6,3.4,4.2),'dhwhite'); dlamp(-82,26.6,UP+4.3,4.4,330,'#ffd08a','xblue'); dbox((-83,-9.6,UP+1.8),(5.5,5,3.4),'pine'); [s.block(-83+a,-9.6+b,UP+3.5+.75,1.5,.4*a) for a,b in((-1.4,.4),(.6,-.8),(1.9,1.1))]
# ---- the chimney, coming up through the house
CX0,CX1,CY0,CY1=13.,39.,54.,74.; zt=roofz(CY0)+2; s.box(((CX0+CX1)/2,(CY0+CY1)/2,zt/2),(CX1-CX0,CY1-CY0,zt),'brick','prop',.3); s.box(((CX0+CX1)/2,(CY0+CY1)/2,1.2),(CX1-CX0+3,CY1-CY0+3,2.4),'brick','prop',.3); s.box((26,CY0-.6,20),(9,1.2,11),'iron','prop',.3); s.box((26,CY0-1.3,20),(7,.6,9),'iron',None,.2); s.cyl((28.6,CY0-2.0,20),.5,1.2,'brass','Y',None,14,.1)
# ---- boxes with something written on them
def sticker(x,y,z,w,rz,k,off,h=None):    # a label on the side of a box whose outward direction is rz
    h=h or w*A[k][3]/A[k][2]*.5; c,q=math.cos(rz),math.sin(rz); s.artbox((x+c*off,y+q*off,z),(.05,w,h),{'+x':A[k]},'page',None,(0,0,rz),0,gloss='art5')
def cart(x,y,z,w,d,h,rz,k=None,face=-1,tag=None,**o):   # face: 0 +x, 1 +y, 2 -x, -1 -y (before turning)
    carton(x,y,z,w,d,h,rz,**o)
    if k: a=rz+{0:0,1:math.pi/2,2:math.pi,-1:-math.pi/2}[face]; sz=(w if face in(0,2) else d)/2+.04; L=(d if face in(0,2) else w)*.62; sticker(x,y,z+h*.52,min(L,h*1.5),a,k,sz)
    if tag: a=rz+{0:0,1:math.pi/2,2:math.pi,-1:-math.pi/2}[(face+1)%4 if face>=0 else 0]; sz=(w if (face in(-1,1)) else d)/2+.04; sticker(x,y,z+h*.5,h*.62,a,tag,sz)
for b in((24,-34,0,26,20,17,.06,'lbRec',-1),(20,-32,17,19,16,12,-.18,'lbMisc',-1),(116,-36,0,24,20,18,-.4,'lbXmas',-1,'fragile'),(112,-22,0,18,18,13,.2,'lbCable',-1),(114,-36,18,16,15,11,-.1,'lbMisc2',-1),(84,-90.4,0,17,7.6,12,.0,'lbTax',1),(150,-78,0,18,26,20,.03,'lbKeep',2),(152,-80,20,15,20,13,-.08,'lbToys',2),(-4,-90.4,0,18,7.6,12,.0,'lbHall',1),(-70,-90.4,0,18,7.6,14,.0,'lbDish',1),(-169,-66,0,16,26,18,.04,'lbNo',0),(-167,-38,0,15,20,14,-.06,'lbTools',0),(-168,-64,18,13,17,11,.12,'lbMisc',0),(68,49,0,28,20,18,.10,'lbDish',-1,'up'),(66,50,18,20,16,13,-.12,'lbHall',-1),(100,48,0,22,18,22,-.12,'lbToys',-1,'fragile'),(-22,46,0,18,18,15,.25,'lbNo',-1)): cart(*b)
# an open one, and who is asleep in it
def openbox(x,y,z,w,d,h,rz):
    P=lambda a,b:(x+a*math.cos(rz)-b*math.sin(rz),y+a*math.sin(rz)+b*math.cos(rz)); s.box((x,y,z+.3),(w,d,.6),'card','paper',0,(0,0,rz)); [s.box((*P(sg*(w/2-.25),0),z+h/2),(.5,d,h),'card','paper',0,(0,0,rz)) for sg in(1,-1)]; [s.box((*P(0,sg*(d/2-.25)),z+h/2),(w-1,.5,h),'card','paper',0,(0,0,rz)) for sg in(1,-1)]
    for sg in(1,-1): o=s.box((*P(sg*(w/2+2.6),0),z+h-1.9),(6.4,d,.4),'card',None,0,(0,sg*.62,rz)); o=s.box((*P(0,sg*(d/2+2.2)),z+h-2.6),(w,6.0,.4),'card',None,0,(-sg*.95,0,rz))
openbox(-128,84.5,0,24,17,9.5,.03); s.box((-128,84.5,3),(22,15.5,5),'knit_blue','cloth',1.4,(0,0,.03),seg=4); gablecat(s,-128,84.5,5.2,.5); sticker(-128,84.5,4.8,12,.03-math.pi/2,'lbKeep',8.55,5.4)
# ---- the crate of records, and some that got out
s.artbox((-24,-31,1.0),(26,18,1.4),{'*':A['crate']},'pine','prop',(0,0,-.15),.1)
def rP(a,b,x=-24,y=-31,rz=-.15): return (x+a*math.cos(rz)-b*math.sin(rz),y+a*math.sin(rz)+b*math.cos(rz))
for sg in(1,-1): s.box((*rP(sg*12.6,0),5.6),(1,18,9.4),'pine','prop',.15,(0,0,-.15)); [s.box((*rP(0,sg*8.6),z),(26,.8,3.4),'pine','prop',.12,(0,0,-.15)) for z in(3.4,8.0)]
for q in range(11): a=-10.2+q*2.0; s.artbox((*rP(a,0),8.6),(.34,15.4,15.4),{'*':A['lp%d'%(q%6)]},'page',None,(0,.10+.02*(q%3),-.15),0,gloss='art5')
s.box((*rP(0,0),9),(24,16,14),None,'prop',0,(0,0,-.15),lm='phys')
s.artbox((-2.4,-42.5,.3),(15,15,.4),{'+z':A['lp4']},'page',None,(0,0,.5),0,gloss='art5'); s.cyl((6.5,-37.4,.42),7.0,.18,'vinyl','Z',None,48,.02); s.cyl((6.5,-37.4,.54),2.4,.06,'xred','Z',None,28,0); s.artbox((9,-51.6,.25),(15,15,.4),{'+z':A['lp0']},'page',None,(0,0,-.3),0,gloss='art5')
# ---- the big trunk
def trunk(x,y,z,w,d,h,rz):
    P=lambda a,b,c:(x+a*math.cos(rz)-b*math.sin(rz),y+a*math.sin(rz)+b*math.cos(rz),z+c); R=(0,0,rz); s.box(P(0,0,h*.36),(w,d,h*.72),'leather','prop',.6,R); n=14; a=np.linspace(0,math.pi,n); V_=[];F=[]
    for e in(-w/2,w/2): V_+=[P(e,-d/2*math.cos(t),h*.73+h*.34*math.sin(t)) for t in a]
    F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[tuple(range(n))[::-1],tuple(range(n,2*n)),(0,n,2*n-1,n-1)]; o=mesh('lid',V_,F,None,False); s.add(o,'leather','prop')
    for e in(-w*.34,0,w*.34):
        s.box(P(e,0,h*.36),(2.4,d+.5,h*.72+.1),'oak',None,.2,R); V_=[];F=[]
        for u in(-1.2,1.2): V_+=[P(e+u,-(d/2+.3)*math.cos(t),h*.73+(h*.34+.3)*math.sin(t)) for t in a]
        s.add(mesh('band',V_,[(i,i+1,n+i+1,n+i) for i in range(n-1)],None,True),'oak',None)
    for e in(1,-1):
        for b in(1,-1): s.box(P(e*(w/2-1),b*(d/2-1),1.2),(2.8,2.8,2.6),'brass',None,.3,R)
    s.box(P(0,-d/2-.5,h*.70),(5,.9,5),'brass',None,.3,R); s.cyl(P(0,-d/2-1.0,h*.66),.6,.4,'black','Y',None,12,0,rot=(math.pi/2,0,rz) if 0 else None)
    for (e,c,k) in((-w*.17,h*.34,'st0'),(w*.17,h*.42,'st2'),(w*.42,h*.30,'st1')): s.artbox(P(e,-d/2-.06,c),(6.4,.05,6.4),{'-y':A[k]},'leather',None,R,0,gloss='art5')
trunk(130,44,0,38,22,24,-.32)
# ---- something under a dust sheet
def shroud(cx,cy,parts,m,amp=.8,ext=(24,24),rz=0.,seed=1):   # parts: boxes (x,y,hw,hd,height); the cloth falls from their tops and folds
    X,Y=np.meshgrid(np.linspace(-ext[0],ext[0],96),np.linspace(-ext[1],ext[1],96),indexing='ij'); Z=np.zeros_like(X)
    for x,y,a,b,h in parts: d=np.hypot(np.maximum(np.abs(X-x)-a,0),np.maximum(np.abs(Y-y)-b,0)); Z=np.maximum(Z,h*np.clip(1-(d/(h*.34+1.5)),0,1)**.62)
    for _ in range(5): Z=(Z+np.roll(Z,1,0)+np.roll(Z,-1,0)+np.roll(Z,1,1)+np.roll(Z,-1,1))/5
    th=np.arctan2(Y,X); Z=Z+np.where(Z>.3,1,0)*amp*np.clip((np.hypot(X,Y)-9)/7,0,1)*np.sin(th*17+seed)*np.clip(1-np.abs(Z-Z.max()*.35)/(Z.max()*.4),0,1); Z=np.where(Z>.25,Z,-.4); c,q=math.cos(rz),math.sin(rz); return s.sheet(cx+X*c-Y*q,cy+X*q+Y*c,Z,m,'cloth','near')
shroud(60,-33.5,[(0,2,13,11,16),(0,12,13,3,34),(12,2,2.5,11,22),(-12,2,2.5,11,22)],'dustsheet',.7,(25,25),2.9)
# ---- the rocking horse
def horse(x,y,rz,k=1.):
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+(a*C-b*Sn)*k,y+(a*Sn+b*C)*k,c*k); R=(0,0,rz)
    def e(a,b,c,ra,m,sx=1,sy=1,sz=1,ry=0.): o=s.lathe(P(a,b,c),[(ra*k*math.sin(t),-ra*k*math.cos(t)) for t in np.linspace(0,math.pi,15)],m,'prop' if ra>3 else None,26,scale=(sx,sy,sz)); o.rotation_euler=(0,ry,rz); return o
    for sg in(1,-1): pts=[P(24*math.sin(t),sg*6.2,24*1.9-24*1.9*math.cos(t)+1.0) for t in np.linspace(-1.05,1.05,22)]; s.tube(pts,1.0*k,'xred',False,'prop',8)
    for a in(-13,13): s.box(P(a,0,5.4),(2.4*k,13.4*k,1.4*k),'xred',None,.3,R)
    e(0,0,25,7.4,'horsew',1.75,.92,.98); e(-9,0,26,6.4,'horsew',1,.95,1); e(10,0,27.5,6.4,'horsew',1,.9,1.1)
    for a,b,f in((11.5,3.6,3.0),(11.5,-3.6,3.0),(-11,3.6,-3.0),(-11,-3.6,-3.0)): s.tube([P(a,b,24),P(a+f*.6,b*1.2,15),P(a+f*.7,b*1.5,6.4)],1.55*k,'horsew',False,None,8); s.lathe(P(a+f*.7,b*1.5,5.6),[(1.7*k,0),(1.6*k,1.9*k)],'black',None,14)
    s.tube([P(11,0,29),P(16,0,37),P(18.5,0,43)],4.0*k,'horsew',False,'prop',12); e(21.5,0,44.5,4.2,'horsew',1.55,.82,.92,.55); e(25.4,0,41.6,2.7,'horsew',1.1,.9,.9,.5); [e(16.8,q*2.1,50.2,1.3,'horsew',.7,.6,1.9) for q in(1,-1)]; [e(22.4,q*3.2,46.0,.62,'black') for q in(1,-1)]
    for q in range(11): t=q/10; e(10.5+t*7.2-1.8*math.sin(t*3),0,33+t*17.5,2.0,'cream',.95,.45,1.15,-.5)
    for q in range(7): t=q/6; e(-16-6*math.sin(t*1.9),0,29-t*14+2*math.sin(t*3),1.9-.6*t,'cream',.8,.7,1.4,.3)
    s.box(P(0,0,32.4),(11*k,10.6*k,1.4*k),'leather',None,.5,R); e(5.0,0,34.4,2.0,'leather',.6,1.6,1); e(-5.0,0,34.6,2.4,'leather',.6,1.9,1); s.tube([P(23.8,3.4,43),P(18,4.4,40),P(9,4.6,36.6),P(5,0,36.4),P(9,-4.6,36.6),P(18,-4.4,40),P(23.8,-3.4,43)],.34*k,'xred',False,None,6); s.tube([P(20.5,3.8,46.5),P(23.6,3.2,41.5),P(24.6,0,38.6),P(23.6,-3.2,41.5),P(20.5,-3.8,46.5)],.34*k,'xred',False,None,6); s.cyl(P(19.4,0,45.6),.62*k,12.4*k,'pine','Y',None,12,.1,rot=(math.pi/2,0,rz))
horse(-14,64,-.5,.86)
# ---- a dressmaker's dummy, a floor lamp, skis, a globe, a bird cage, a kite
dx,dy=88,68; s.lathe((dx,dy,30),[(0,0),(6.2,0),(8.2,4),(8.6,9),(6.2,15),(5.6,17),(7.6,23),(8.4,28),(6.8,33),(3.0,36),(2.3,40),(0,40.4)],'dummy','prop',36,scale=(1,.74,1)); s.lathe((dx,dy,70.4),[(2.4,0),(2.5,.6),(1,1.2),(1.1,2.6),(0,3.4)],'walnut',None,18); s.cyl((dx,dy,16),.9,29,'walnut','Z','prop',14,.1); [s.tube([(dx,dy,6),(dx+5*math.cos(a),dy+5*math.sin(a),4.6),(dx+9*math.cos(a),dy+9*math.sin(a),.8)],.9,'walnut',res=6) for a in(.4,2.5,4.6)]; s.tube([(dx+8.7*math.cos(t),dy+.76*8.7*math.sin(t),48+.5*math.sin(t*2)) for t in np.linspace(-2.6,.6,20)],.35,'tapey',res=4)
lx,ly=26,-54.4
s.lathe((lx,ly,0),[(0,2.2),(1.2,2.0),(6.2,.9),(6.4,0)],'brass','prop',30); s.cyl((lx,ly,20),.7,38,'brass','Z','prop',14,0); [s.lathe((lx,ly,z),[(.7,-1),(1.4,0),(.7,1)],'brass',None,16) for z in(8,20,32)]; s.lathe((lx,ly,36),[(10.5,0),(9.6,3),(6.4,10),(5.4,12.4)],'shadel',None,40); s.lathe((lx,ly,36),[(5.3,12.4),(6.3,10),(9.5,3),(10.4,0)],'shadel',None,40); [s.tube([(lx+10.5*math.cos(t),ly+10.5*math.sin(t),36),(lx+10.6*math.cos(t),ly+10.6*math.sin(t),33.6)],.14,'gold',res=3) for t in np.linspace(0,6.28,44,endpoint=False)]; s.glow((lx,ly,40),'#ffb868',2.2,.9)
for q,(a,b) in enumerate(((0,0),(3.6,.5))): s.box((153+a*.2,60+a*3,37),(1.0,3.0,72),('xblue','xred')[0],'prop',.3,(-.13,.10,0)) 
gx_,gy_=135,-81; s.lathe((gx_,gy_,0),[(0,2.2),(1.4,2.0),(5.2,.8),(5.4,0)],'walnut','prop',28); s.cyl((gx_,gy_,4),.8,5,'walnut','Z',None,14,0); s.lathe((gx_,gy_,14.6),[(8.0*math.sin(a),-8.0*math.cos(a)) for a in np.linspace(0,math.pi,23)],'globe','prop',44); s.tube([(gx_+9.2*math.cos(t)*math.cos(.5),gy_+9.2*math.cos(t)*math.sin(.5),14.6+9.2*math.sin(t)) for t in np.linspace(-1.5,1.75,26)],.42,'brass',res=6); 
rq=random.Random(5); light('POINT',(gx_-5,gy_+6,24),9000,(.62,.82,1.),5.)
for q in range(17):    # continents, more or less
    a,b=rq.uniform(0,6.28),rq.uniform(-.9,.9); ra=rq.uniform(.16,.42); V_=[(0,0,0)]; n=14; c0=np.array((math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b))); e1=np.cross(c0,(0,0,1.)); e1/=np.linalg.norm(e1); e2=np.cross(c0,e1); V_=[c0*8.06]
    for i in range(n): t=i/n*6.283; w=ra*(1+.45*math.sin(t*3+q)+.2*math.sin(t*5+q*2)); d_=c0*math.cos(w)+(e1*math.cos(t)+e2*math.sin(t))*math.sin(w); V_.append(d_*8.05)
    o=mesh('ct',[tuple(v) for v in V_],[(0,i+1,(i+1)%n+1) for i in range(n)],None,True); o.location=(gx_,gy_,14.6); 
    if o.data.polygons[0].normal.dot(Vector(tuple(c0)))<0: o.data.flip_normals()
    s.add(o,'globel',None)
# bird cage from a rafter
bx,by=118,-14; rz_=roofz(by)-5; s.tube([(bx,by,rz_),(bx,by,58)],.16,'black',res=4); [s.tube([(bx+7*math.cos(a)*c,by+7*math.sin(a)*c,z) for c,z in((1,38),(1,50),(.86,54),(.5,57),(0,58))],.16,'brass',res=4) for a in np.linspace(0,6.283,18,endpoint=False)]; [s.tube([(bx+7*math.cos(a),by+7*math.sin(a),z) for a in np.linspace(0,6.283,28,endpoint=False)],.22,'brass',True,res=4) for z in(38,44,50)]; s.cyl((bx,by,37.8),7.2,.8,'brass','Z',None,30,.1); s.tube([(bx-4,by,47),(bx+4,by,47)],.28,'pine',res=5); s.tube([(bx-4,by,47),(bx,by,57.4),(bx+4,by,47)],.10,'black',res=3)
# a kite that nobody flies any more
kx,ky=-30,-34; kz=66; V_=[(kx,ky-14,kz+3),(kx+13,ky,kz+7),(kx,ky+20,kz+12),(kx-13,ky,kz+7),(kx,ky,kz+8.4)]; s.add(mesh('kite',V_,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],None,False),'xred',None); s.add(mesh('kite',[(a,b,c-.12) for a,b,c in V_],[(4,1,0),(4,2,1),(4,3,2),(4,0,3)],None,False),'duck',None); s.tube([V_[0],V_[4],V_[2]],.3,'pine',res=4); s.tube([V_[1],V_[4],V_[3]],.3,'pine',res=4); tl=[(kx+3*math.sin(q*.8),ky-14-q*2.2,kz+3-q*1.9) for q in range(13)]; s.tube(tl,.10,'cream',res=3); [s.box(tl[q],(2.6,.5,1.0),('xblue','duck','xgreen')[q%3],None,.1,(0,.3*q,.4)) for q in range(2,13,2)]; s.tube([V_[4],(kx,ky,roofz(ky)-4)],.10,'black',res=3); s.tube([V_[2],(kx,ky+20,roofz(ky+20)-4)],.10,'black',res=3)
# suitcases, games, a bear, a tin drum
def case(x,y,z,w,d,h,rz,m): c,q=math.cos(rz),math.sin(rz); s.box((x,y,z+h/2),(w,d,h),m,'prop',.7,(0,0,rz)); [s.box((x+a*w*.32*c,y+a*w*.32*q,z+h/2),(1.4,d+.2,h+.2),'black',None,.2,(0,0,rz)) for a in(1,-1)]; s.box((x+(d/2+.6)*q,y-(d/2+.6)*c,z+h*.6),(5,1.0,.8),'black',None,.3,(0,0,rz))
for a in((-32,-50,0,24,15,7,.2,'leatherb'),(-31,-50,7,20,13,6,-.1,'leather'),(-33,-50,13,15,11,5,.35,'xred')): case(*a)
for q,(k,rz) in enumerate((('game0',.1),('game1',-.2),('game2',.3))): s.artbox((118,-86,1.3+q*2.6),(15-q,11,2.5),{'+z':A[k],'-y':A[k],'+y':A[k]},'page','paper',(0,0,rz*.4),.08,gloss='art5')
def bear(x,y,z,k,rz,c1='pl3',c2='pl6'):
    C,Sn=math.cos(rz),math.sin(rz); e=lambda a,b,c,ra,m,sx=1,sy=1,sz=1:s.lathe((x+(a*C-b*Sn)*k,y+(a*Sn+b*C)*k,z+c*k),[(ra*k*math.sin(t),-ra*k*math.cos(t)) for t in np.linspace(0,math.pi,11)],m,None,18,scale=(sx,sy,sz)); e(0,0,2.6,2.7,c1,1,1,1.05); e(.9,0,2.5,2.1,c2); e(.2,0,6.6,2.3,c1); [e(2.4,q*1.7,1.0,1.15,c1,1.5) for q in(1,-1)]; [e(1.4,q*2.5,3.6,.95,c1,1,1,1.4) for q in(1,-1)]; e(2.1,0,6.1,1.05,c2); [e(-.1,q*1.7,8.5,.85,c1) for q in(1,-1)]; e(3.0,0,6.4,.34,'black'); [e(2.05,q*.85,7.3,.32,'black') for q in(1,-1)]; s.cyl((x,y,z+4*k),3*k,8*k,None,'Z','cloth',12,0,lm='phys')
bear(98,47,22,1.15,-1.7); s.cyl((144,18,6),8,11,'xred','Z','prop',36,.2); [s.lathe((144,18,z),[(8.0,-.7),(8.5,-.6),(8.5,.6),(8.0,.7)],'gold',None,36) for z in(1,11)]; s.cyl((144,18,11.6),7.6,.2,'cream','Z',None,36,0); [s.tube([(144+8.2*math.cos(a),18+8.2*math.sin(a),1),(144+8.2*math.cos(a+.26),18+8.2*math.sin(a+.26),11)],.16,'cream',res=3) for a in np.linspace(0,6.283,12,endpoint=False)]
# an old wardrobe against the far gable, a rolled carpet, a ladderback chair with a hat box, a stack of frames
s.box((-170,-6,28),(12,34,56),'walnut','prop',.6); s.box((-163.6,-6,29),(.6,.5,48),'black',None,0); [s.box((-163.8,-6+q*8.2,29),(.5,13.4,46),'walnut',None,.3) for q in(1,-1)]; [s.lathe((-162.6,-6+q*1.6,28),[(0,-.6),(.6,0),(0,.6)],'brass',None,12) for q in(1,-1)]; s.box((-170,-6,57),(14,37,2.4),'walnut',None,.5)
s.cyl((100,83,4.4),4.4,66,'rug','X','prop',30,.2); s.cyl((66.8,83,4.4),3.0,.2,'cream','X',None,24,0); s.cyl((66.6,83,4.4),1.6,.3,'black','X',None,18,0)
for q,(k,w,h) in enumerate((('admiral',22,29),('po1',19,26),('map',30,20))): s.artbox((158.5-q*1.9,-46+q*7,h/2+.6),(1.0,w,h),{'-x':A[k]},'walnut','prop' if q==0 else None,(0,.16,0),.1,gloss='art5'); [s.box((158.2-q*1.9+.16*e*h/2*1,-46+q*7,h/2+.6+e*h/2),(1.8,w+1.6,1.4),('gold','walnut','pine')[q],None,.2,(0,.16,0)) for e in(1,-1)]; [s.box((158.2-q*1.9,-46+q*7+e*w/2,h/2+.6),(1.8,1.4,h+1),('gold','walnut','pine')[q],None,.2,(0,.16,0)) for e in(1,-1)]
# ---- the gramophone's horn
def horn(pts,rad,m,n=36):   # a tube that opens like a flower along a bent line
    P=np.array(pts,float); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); up=np.array((0,1.,0)); L=[]
    for i in range(len(P)): e1=np.cross(T_[i],up); e1/=np.linalg.norm(e1); e2=np.cross(T_[i],e1); L.append([P[i]+(e1*math.cos(t)+e2*math.sin(t))*rad[i]*(1+(.06*math.cos(t*9) if i>len(P)*.55 else 0)*min(1,(i-len(P)*.55)/(len(P)*.45))) for t in np.linspace(0,2*np.pi,n,endpoint=False)])
    L=np.array(L); v,f=grid(L,True); s.add(mesh('horn',v,[q[::-1] for q in f],None,True),m,None); v2=(L-P[:,None])*.965+P[:,None]; s.add(mesh('horn',v2.reshape(-1,3),f,None,True),m,None)
u=np.linspace(0,1,30); hp=[(-9.4-3.2*math.sin(q*3.0)-1.5*q,27.5+4.5*math.sin(q*2.6)-9*q**2.4,DZ+5+22*math.sin(q*1.75)+3*q) for q in u]; horn(hp,[.7+1.2*q+13.0*q**3.4 for q in u],'horn'); s.box((-8.4,28.5,DZ+1.6),(5,5,6.5),'walnut','prop',.4); s.box((-8.4,28.5,(DZ-1.6)/2),(4.4,4.4,DZ-1.6),'oak','prop',.2); s.cyl((-8.4,24.6,DZ+4),1.1,1.0,'brass','Z',None,18,.1)
# posts of the other two arms
for px,py in((95.4,24.6),(30.6,-8.3)): s.cyl((px,py,DZ+1.6),1.5,3.4,'chrome','Z','prop',22,.2); s.cyl((px,py,DZ+3.4),1.0,1.4,'black','Z',None,18,.1)
s.cyl((-8.4,24.6,DZ+1.6),.8,4,'brass','Z',None,16,.1)
[s.cyl((66.5+q*4.6,-8.6,DZ+.25),1.0,.6,'chrome','Z',None,20,.12) for q in range(3)]; s.lathe((96,-8.4,DZ),[(1.8,0),(1.8,.8),(1.2,1.1),(0,1.1)],'chrome',None,24); [s.lathe((55.0-q*4.2,23.6,DZ),[(1.5,0),(1.4,.9),(0,1.0)],'black',None,20) for q in range(2)]
# ---- Christmas, all year round: lights over the beams, and a box of baubles
XC=['#ff3b2f','#38d46a','#ffc83a','#3f8cff','#ff5fb0']
def strand(pts,sag,n):
    L=[]; 
    for (a,b) in zip(pts[:-1],pts[1:]): L+=[tuple(np.array(a)*(1-t)+np.array(b)*t-np.array((0,0,sag*4*t*(1-t)))) for t in np.linspace(0,1,14,endpoint=False)]
    L.append(pts[-1]); s.tube(L,.13,'green',res=4); P=np.array(L); D_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; m=int(D_[-1]/n)
    for i in range(1,m): p=[np.interp(i*n,D_,P[:,k]) for k in range(3)]; c=XC[i%5]; s.cyl((p[0],p[1],p[2]-.45),.28,.8,'green','Z',None,8,0); s.lathe((p[0],p[1],p[2]-1.5),[(0,-.75),(.36,-.25),(.42,.25),(.2,.7)],'xl%d'%(i%5),None,10,'none'); s.glow((p[0],p[1],p[2]-1.6),c,.8,.8,tw=.25*(i%3)); (i%4==1) and light('POINT',(p[0],p[1],p[2]-2.6),900,rgb(c)[:3],.8)
for i,c in enumerate(XC): lamp(s,'xl%d'%i,c,6,5)
rz2=lambda y:roofz(y)-6.6
strand([(x,(34 if i%2 else 28),rz2(34 if i%2 else 28)) for i,x in enumerate(np.arange(-103,160,44.))],9,7.2); strand([(x,(-30 if i%2 else -38),rz2(-30 if i%2 else -38)) for i,x in enumerate(np.arange(-125,140,44.))],10,7.2)
strand([(113,-29,29.05),(121,-44,28.6),(125.5,-49.5,17.8),(118,-50,2.2)],1.6,5.0)
for x,y,ra,c in((134,-30,2.0,'xred'),(131,-26.5,1.6,'gold'),(127,-23,1.8,'xgreen')): s.lathe((x,y,ra),[(ra*math.sin(a),-ra*math.cos(a)) for a in np.linspace(0,math.pi,14)],c,None,24); s.cyl((x,y,2*ra+.2),.35*ra,.5,'gold','Z',None,10,0)
def lantern(x,y,z=0):   # somebody was looking for something, and left it on
    s.lathe((x,y,z),[(0,1.3),(2.9,1.3),(3.2,.9),(3.2,0)],'xred','prop',30); s.cyl((x,y,z+2.0),2.4,1.6,'xred','Z','prop',28,.2); s.lathe((x,y,z+2.8),[(2.5,0),(3.0,1.6),(3.0,4.2),(2.5,5.8)],'glass',None,30) if 'glass' in MATS and 0 else None; s.lathe((x,y,z+2.8),[(1.5,.3),(1.8,2.8),(1.4,5.2),(0,5.4)],'bulbw',None,20,'none'); [s.tube([(x+3.0*math.cos(a),y+3.0*math.sin(a),z+.9),(x+3.3*math.cos(a),y+3.3*math.sin(a),z+5.6),(x+3.0*math.cos(a),y+3.0*math.sin(a),z+8.8)],.2,'chrome',res=5) for a in(.4,1.97,3.54,5.11)]; s.lathe((x,y,z+8.6),[(3.4,0),(3.3,.7),(1.6,1.6),(1.3,2.6),(0,2.8)],'xred','prop',30); s.tube([(x+3.2*math.cos(a),y,z+9.2+4.2*math.sin(a)) for a in np.linspace(0,math.pi,16)],.2,'chrome',res=5); s.glow((x,y,z+5.6),'#ffca7a',1.5,.8); light('POINT',(x+2,y-2,z+14),11000,(1.,.74,.42),1.6)
# ---- spiders have been busy
def web(c,a,b,n=9,m=6):
    c,a,b=[np.array(q,float) for q in(c,a,b)]; R_=[a+(b-a)*i/(n-1) for i in range(n)]; [s.tube([tuple(c),tuple(q)],.045,'webm',res=3) for q in R_]
    for k in range(1,m+1): t=(k/m)**1.15; L=[]; [L.extend([c+(R_[i]-c)*t*(.93 if j else 1.) if j==0 else (c+(R_[i]-c)*t+c+(R_[min(n-1,i+1)]-c)*t)/2*1.0-(((R_[i]+R_[min(n-1,i+1)])/2-c)*t*.05) for j in(0,1)]) for i in range(n-1)]; L.append(c+(R_[-1]-c)*t); s.tube([tuple(q) for q in L],.04,'webm',res=3)
web((x1-2.6,-60,roofz(-60)-4),(x1-3,-30,roofz(-30)-8),(x1-3,-62,24)); web((-174,60,roofz(60)-5),(-174,34,roofz(34)-6),(-174,64,18))
# ---- light: the moon through the round window, one bare bulb, and all the little ones
bx_,by_=43,2; s.tube([(bx_,by_,H-6),(bx_,by_,76)],.22,'black',res=4); s.cyl((bx_,by_,75),1.1,3,'black','Z',None,16,.2); s.lathe((bx_,by_,71),[(0,-2.3),(1.6,-1.6),(2.2,0),(1.7,1.6),(1.0,2.7)],'bulbw',None,22,'none'); s.glow((bx_,by_,71),'#ffc27a',3.4,1.1); light('POINT',(bx_,by_,69),42000,(1.,.70,.38),1.6); s.tube([(bx_+1.4,by_,74),(bx_+1.6,by_,62)],.07,'brass',res=3)

for bx2,by2 in((-112,-26),): s.tube([(bx2,by2,roofz(by2)-7),(bx2,by2,66)],.22,'black',res=4); s.cyl((bx2,by2,65),1.1,3,'black','Z',None,16,.2); s.lathe((bx2,by2,61),[(0,-2.3),(1.6,-1.6),(2.2,0),(1.7,1.6),(1.0,2.7)],'bulbw',None,22,'none'); s.glow((bx2,by2,61),'#ffc27a',3.2,1.0); light('POINT',(bx2,by2,59),30000,(1.,.70,.38),1.6)
lantern(-167,-39,14)
light('POINT',(lx,ly,41),6500,(1.,.66,.34),2.2); light('SPOT',(lx,ly,37),16000,(1.,.68,.36),2.0,(lx,ly,0)).data.spot_size=2.2
mo=moon(s,None,(-.80,-.10,-.52),16.,(.56,.72,1.)); light('AREA',(x1-6,0,WZ),16000,(.45,.62,1.),26,(60,0,4))
light('AREA',(hc,hd,-6),1500,(1.,.72,.42),12,(hc,hd-1,60)); light('POINT',(hc+14,hd,-9),900,(1.,.70,.40),2)
light('AREA',(-110,20,92),22000,(.55,.62,1.),70,(-118,10,0)); light('AREA',(-30,-50,58),7500,(.62,.60,1.),60,(-30,-60,0)); light('AREA',(110,10,86),9000,(.60,.64,1.),60,(116,-10,0)); light('AREA',(-68,-40,26),1300,(1.,.70,.42),26,(-68,-8,8))
# somebody downstairs turns the light on: it comes up through the hatch and between the boards
hl=light('AREA',(hc,hd,-7),300000,(1.,.84,.58),16,(hc,hd,60)); hl2=light('SPOT',(hc,hd,-26),2600000,(1.,.88,.66),3.,(hc,hd+16,40)); hl2.data.spot_size=1.1; hl2.data.spot_blend=.5; s.hall+=[hl,hl2]; s.meta['door']=[hc,2,-hd]
line(s,'block',.118,.14,3,-11.5); line(s,'domino',.803,.835,13,9.4); line(s,'marble',.945,.97,5,-10.2); line(s,'ball',.72,.735,2,-10); s.prop('block',-91,-2,.12,.4); s.prop('ball',-126,-20,0,0,c=2)
s.meta.update(title='The Attic',key=[-83.5,.5,-22.5],moonDir=[-.80,-.52,.10])
if __name__=='__main__': main(s,(25,0,30),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
