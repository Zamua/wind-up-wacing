# 24. THE CRUISE SHIP, the last evening. She rolls on a long swell, and everything that is not screwed down goes along: cars, pucks, the grand piano, and what is in the pool. Past the pool, into the ballroom, up its winding staircase round the chandelier and out through the roof, round the funnel, and home down the children's water slide. 1 unit = 3.5 cm; the bow is towards +x
from holikit import *
from homekit import hour
s=Room('ship',(-204,222,-92,92,160)); rnd=random.Random(24); s.meta['sky']='sea'; s.meta['dig']=s.meta['apart']=1; s.meta['zs']=[1.4,8,20,36,52,68,77.5,85]; x0,x1,y0,y1,H=s.B; hour(s,(.35,-.55,.75),'#1a2850','#33456e','#7a88b0',.30,1,20)
CX,CY=128.,0.; RR=50.; UP=76.; HX,HY,HR=2.,21.,28.; on=lambda a,r=RR:(CX+r*math.cos(math.radians(a)),CY+r*math.sin(math.radians(a)))
WX0,WX1,WY=57.,216.,76.           # the superstructure; its roof is the upper deck
zr=lambda a:UP*min(1,max(0,(a+20)/350.))
s.course([[(-22,-51,0,19,'tape'),(10,-51,0,18.5,'tape'),(44,-50,0,17,'tape'),(72,-50,0,16.5,'tape'),(100,-50,0,16,'tape'),(CX,-50,0,16,'tape'),(*on(-62),0,16,'tape'),(*on(-38),0,16,'tape')]
 +[(*on(a),zr(a),14.4,'plate',-7*min(1,(a+20)/40,(334-a)/36)) for a in range(-18,333,25)]+[(*on(347),UP,15,'ttape'),(*on(368),UP,16,'ttape'),(*on(395),UP,16.5,'ttape'),(*on(422),UP,16.5,'ttape'),(CX-4,50,UP,16.5,'ttape'),(100,50,UP,16.5,'ttape'),(74,50,UP,16,'ttape'),(62,50,UP,14.5,'ttape')]
 +[(54.6,50,75.7,13.6,'plastic'),(46,50,74.4,13.4,'plastic'),(26,49.6,70.0,13.2,'plastic',-3)]+[(HX+(HR+q)*math.cos(math.radians(a)),HY+(HR+q)*math.sin(math.radians(a)),66.5-(a-90)*.103,13.2,'plastic',-13) for a,q in((92,0),(120,0),(150,0),(180,0),(210,0),(240,0),(270,0),(300,0),(330,0),(360,0),(390,0),(420,0),(446,0))]
 +[(-20,49.6,24.6,13.4,'plastic',-5),(-38,44,18.0,13.6,'plastic',4),(-51,38,14.0,13.8,'plastic',2),(-61,34.4,13.0,14,'plastic'),(-70.5,32,14.6,14,'air'),(-120,28.5,.3,20,'tape'),(-142,25,0,19.5,'tape'),(-160,14,0,19,'tape'),(-170,-4,0,19,'tape'),(-169,-23,0,19,'tape'),(-157,-40,0,19,'tape'),(-137,-49.6,0,19,'tape'),(-108,-51.4,0,19.5,'tape'),(-64,-51,0,19.5,'tape')]])
A=s.ART
M('teak','planks','#f0cfa0',.55,0,46,'#8a6238',surf='wood'); M('deckw','plaster','#d8d2c4',.7,0,50,'#b9b2a4'); M('hullw','paint','#eceae4',.4,0,40); M('hulln','paint','#1c2c4c',.45,0,40); M('ivory','plaster','#eadfc6',.8,0,40,'#d6c8a8'); M('parq','herring','#ffd9a8',.30,0,34,'#84502a',surf='wood'); M('carp','fabric','#8e2330',.95,0,14,'#741a26',surf='cloth'); M('runr','fabric','#c8973a',.95,0,14); M('brassm','plain','#d8a548',.22,1,16); M('steelp','plain','#c3c9d0',.25,1,16); M('funr','paint','#c4302a',.35,0,40); M('piano','plain','#0d0e12',.06,0,20); M('ivk','plain','#f2ecd9',.25,0,12); M('velv','fabric','#7a1c2c',1,0,18,'#5e1420'); M('pucr','plastic','#d23a2e',.3,0,10); M('pucy','plastic','#e8b52e',.3,0,10); M('tilep','wtile','#7fd0d8',.12,0,26,'#4fa8b6'); M('cloths','fabric','#f2ece0',.95,0,14); M('glassw','plain','#20304a',.05,0,16); M('lifeo','plain','#e8642a',.4,0,20); M('pearl','plain','#e9e2ee',.15,0,12); M('crysp','plain','#dfeaff',.03,.1,8)
lamp(s,'chand','#ffd48a',9,8); lamp(s,'strb','#ffcf80',9,9); lamp(s,'winl','#ffce86',3.6,3.0); lamp(s,'pooll','#6af0ff',4,4); lamp(s,'neonp','#ff5aa0',9,8); lamp(s,'neonb','#48c8ff',9,8); lamp(s,'redl','#ff4030',10,10); lamp(s,'grnl','#40ff70',10,10)
B_=lambda c,d,m,col='prop',bev=.2,rz=0,lm='near':s.box(c,d,m,col,bev,(0,0,rz),lm)
s.build(); s.startline()
# ---- the lido deck with a hole for the pool, and the ballroom's floor
PO=(-107.,-73.,6.,50.); D0=-198.
for a,b,c,d in((D0,PO[0],-86,86),(PO[0],PO[1],-86,PO[2]),(PO[0],PO[1],PO[3],86),(PO[1],WX0,-86,86)): floor_(s,a,b,c,d,0,'teak','wood',10)
floor_(s,WX0,WX1,-WY,WY,0,'parq','wood',14); [floor_(s,WX0,WX1,min(q,p),max(q,p),0,'teak','wood',6) for q,p in((WY,86),(-WY,-86))]
PD=15.; pcx,pcy,pw,ph=(PO[0]+PO[1])/2,(PO[2]+PO[3])/2,PO[1]-PO[0],PO[3]-PO[2]
s.sheet(*np.meshgrid(np.linspace(PO[0],PO[1],8),np.linspace(PO[2],PO[3],8),indexing='ij'),np.full((8,8),-PD),'tilep',None,'near')
for (a,b),(c,d) in(((PO[0],PO[2]),(PO[1],PO[2])),((PO[1],PO[2]),(PO[1],PO[3])),((PO[1],PO[3]),(PO[0],PO[3])),((PO[0],PO[3]),(PO[0],PO[2]))): quad(s,[(c,d,-PD),(a,b,-PD),(a,b,0),(c,d,0)],'tilep')
for (cx,cy,w,h) in((pcx,PO[2]+.9,pw,1.8),(pcx,PO[3]-.9,pw,1.8),(PO[0]+.9,pcy,1.8,ph-3.6),(PO[1]-.9,pcy,1.8,ph-3.6)): B_((cx,cy,-.35),(w,h,.9),'hullw','tile',.2)
B_((pcx,pcy,-PD-1),(pw,ph,2),None,'tile',0,lm='phys'); [B_((x,y,-7.4),(.6,4,4),'pooll',None,.2,lm='none') for x in(PO[0]+.4,PO[1]-.4) for y in(17,39)]; [light('POINT',(x,y,-6),5200,(.35,.92,1.),2) for x in(PO[0]+7,PO[1]-7) for y in(17,39)]
for q in(-3,3): s.tube([(pcx+q,PO[3]-1,-10),(pcx+q,PO[3]-1,5),(pcx+q,PO[3]+2,8),(pcx+q,PO[3]+5,6),(pcx+q,PO[3]+5,0)],.5,'steelp',False,'prop',8)
# ---- the hull, the bulwark, the rail
for q in(1,-1): B_((10,q*87.4,-42),(420,2.8,96),'hullw',None,0,lm='far'); B_((10,q*88.2,-84),(420,2,60),'hulln',None,0,lm='far'); B_((10,q*87,3.6),(420,2.6,7.4),'hullw','prop',.3); B_((10,q*87,31),(420,3.4,1.6),'teak',None,.3)
B_((D0-1.4,0,-42),(2.8,174,96),'hullw',None,0,lm='far'); B_((D0-1,0,3.6),(2.6,174,7.4),'hullw','prop',.3); B_((D0-1,0,31),(3.4,176,1.6),'teak',None,.3)
for q in(1,-1): [B_((x,q*87,19),(1.4,1.4,23),'hullw',None,.2) for x in range(-196,222,19)]; [s.tube([(x_,q*87,z) for x_ in(-198,220)],.35,'steelp',False,None,6) for z in(12.5,18.5,24.5)]; B_((10,q*87,20),(420,1.6,26),None,'prop',0,lm='phys')
[B_((D0-1,y,19),(1.4,1.4,23),'hullw',None,.2) for y in range(-76,77,19)]; [s.tube([(D0-1,y_,z) for y_ in(-87,87)],.35,'steelp',False,None,6) for z in(12.5,18.5,24.5)]; B_((D0-1,0,20),(1.6,174,26),None,'prop',0,lm='phys')
def ring_(x,y,z,rz,r=9): 
    C,S_=math.cos(rz),math.sin(rz); P=np.array([[(x+C*1.9*math.sin(b)-S_*(r+2.2*math.cos(b))*math.cos(a),y+S_*1.9*math.sin(b)+C*(r+2.2*math.cos(b))*math.cos(a),z+(r+2.2*math.cos(b))*math.sin(a)) for b in np.linspace(0,2*math.pi,11)] for a in np.linspace(0,2*math.pi,33)])
    for k in range(4): o=mesh('lb',*grid(P[k*8:k*8+9]),None,True); out_(o); s.add(o,'lifeo' if k%2 else 'white',None)
for x,q in((-140,1),(-30,1),(36,-1),(-90,-1),(-187,-1)): ring_(x,q*83.6,19,q*math.pi/2)
for x,q in((-140,1),(-90,-1)): signbox(s,(x+22,q*84.6,19),15,12,-q*math.pi/2,'buoy',back=False,t=.8)
# ---- the ballroom: windows all along, one wide door towards the pool
DO=(-67.,-33.,0.,46.); win=[(-22+k*25,-3+k*25,13,54) for k in range(4)]; wall(s,0,WX0+1.5,-WY,WY,[DO]+win,'hullw','ivory',72.4,3,lm='near')
sw=[(WX0+13+k*29,WX0+33+k*29,13,54) for k in range(5)]
wall(s,1,WY-1.5,WX0+3,WX1,sw,'ivory','hullw',72.4,3,lm='near'); wall(s,1,-WY+1.5,WX0+3,WX1,sw,'hullw','ivory',72.4,3,lm='near'); wall(s,0,WX1-1.5,-WY+3,WY-3,[],'ivory','hullw',72.4,3,lm='near')
def winf(ax,at,u0,u1,z0,z1):
    put=lambda u,z,du,dz,th=1.6:B_((at,u,z) if ax==0 else (u,at,z),(th,du,dz) if ax==0 else (du,th,dz),'brassm',None,.15)
    [put(u,(z0+z1)/2,.9,z1-z0) for u in(u0+.45,(u0+u1)/2,u1-.45)]; [put((u0+u1)/2,z,u1-u0,.9) for z in(z0+.45,z0+(z1-z0)*.68,z1-.45)]; B_((at,(u0+u1)/2,(z0+z1)/2) if ax==0 else ((u0+u1)/2,at,(z0+z1)/2),(.5,u1-u0,z1-z0) if ax==0 else (u1-u0,.5,z1-z0),None,'prop',0,lm='phys')
[winf(0,WX0+1.5,*w) for w in win]; [winf(1,q*(WY-1.5),*w) for w in sw for q in(1,-1)]
[B_((WX0+1.5,y,23.4),(4.6,1.8,46.8),'brassm','prop',.3) for y in(DO[0]-.9,DO[1]+.9)]; B_((WX0+1.5,-50,47),(4.6,37.6,2),'brassm','prop',.3); signbox(s,(WX0-1.4,-50,56),36,11,math.pi,'ballroom',back=False,t=1.4,frame='brassm'); signbox(s,(WX0-1.2,72.6-60,64),30,9.2,math.pi,'lido',back=False,t=1.2) 
for q in(1,-1): [curtain(s,x,q*(WY-6),5,8,64,'velv','x',seed=int(x)) for w in sw for x in(w[0]-3,w[1]+3)]
# the upper deck: a slab with a hole through which the staircase comes up
A0,A1=258.,345.; RI,RO=40.,60.2
def slab():
    Z1,Z0=UP-.06,UP-3.6; V_=[]; F=[]; th=np.arange(0,360.1,3.); K=len(th); inh=lambda a:A0<=a%360<A1
    def rect(a): c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); t=min((WX1+4-CX)/c if c>1e-6 else (WX0-3-CX)/c if c<-1e-6 else 1e9,(80/abs(q)) if abs(q)>1e-6 else 1e9); return (CX+c*t,CY+q*t)
    # the corners of the rectangle must be corners of the mesh too
    cor=[math.degrees(math.atan2(y,x))%360 for x,y in((WX1+4-CX,80),(WX0-3-CX,80),(WX0-3-CX,-80),(WX1+4-CX,-80))]; th=np.array(sorted(set([round(a,3) for a in np.arange(0,360,3.)]+[round(a,3) for a in cor]+[A0,A1]))); th=np.append(th,th[0]+360); K=len(th)
    rings=[lambda a:on(a,.001),lambda a:on(a,20),lambda a:on(a,RI),lambda a:on(a,RO),lambda a:tuple(np.array(on(a,RO))*.55+np.array(rect(a))*.45),rect]; R_=len(rings)
    for z in(Z1,Z0):
        for a in th: V_+=[(*r_(a),z) for r_ in rings]
    ix=lambda t,i,j:t*K*R_+i*R_+j
    for i in range(K-1):
        for j in range(R_-1):
            if j==2 and inh((th[i]+th[i+1])/2): F+=[(ix(0,i,2),ix(1,i,2),ix(1,i+1,2),ix(0,i+1,2)),(ix(0,i,3),ix(0,i+1,3),ix(1,i+1,3),ix(1,i,3))]; continue
            F+=[(ix(0,i,j),ix(0,i,j+1),ix(0,i+1,j+1),ix(0,i+1,j)),(ix(1,i,j),ix(1,i+1,j),ix(1,i+1,j+1),ix(1,i,j+1))]
        F.append((ix(0,i,R_-1),ix(1,i,R_-1),ix(1,i+1,R_-1),ix(0,i+1,R_-1)))
        if abs(th[i]-A0)<.01: F.append((ix(0,i,2),ix(0,i,3),ix(1,i,3),ix(1,i,2)))
        if abs(th[i+1]-A1)<.01: F.append((ix(0,i+1,2),ix(1,i+1,2),ix(1,i+1,3),ix(0,i+1,3)))
    s.add(mesh('sl',V_,F,None,False),'teak',None,'near'); s.add(mesh('slp',V_,F,None,False),None,'wood','phys')
slab()
# ---- the staircase, for once a slope: carpet, brass, and a white underside
ST=[i for i in s.segs(('plate',))[0] if not(s.P[i][2]>70 and s.P[i][1]>-12.6)]
kb=lambda k_:min(1,.03+max(0,k_-1)/9,.03+max(0,len(ST)-2-k_)/9)
o=s.sweep(ST,prof=lambda w:[(-w/2-1.1,-2.4),(-w/2-1.1,1.6),(-w/2-.3,1.6),(-w/2+.05,.25),(-w/2+.5,.0),(w/2-.5,.0),(w/2-.05,.25),(w/2+.3,1.6),(w/2+1.1,1.6),(w/2+1.1,-2.4)],m='carp',col='rug',ups=[kb(k) for k in range(len(ST))])
s.sweep(ST,prof=lambda w:[(-w/2-1.4,-2.7),(-w/2-1.4,1.3),(-w/2-1.05,1.3),(-w/2-1.05,-2.3),(w/2+1.05,-2.3),(w/2+1.05,1.3),(w/2+1.4,1.3),(w/2+1.4,-2.7)],m='ivory',col=None,ups=[kb(k) for k in range(len(ST))])
for off in(-5.6,5.6): s.sweep(ST,prof=lambda w,off=off:[(off-.35,.03),(off+.35,.03)],m='runr',col=None,close=False)
inside=[i for i in ST if s.P[i][2]>3]
for q in(1,-1):
    pts=[]; last=-9
    for i in inside:
        p=s.P[i]+s.R[i]*q*(s.Wd[i]/2+1.0); pts.append((p[0],p[1],p[2]+8.4))
        if s.L[i]-last>5.2: last=s.L[i]; s.lathe((p[0],p[1],p[2]+1.2),[(.5,0),(.22,1.6),(.5,3.4),(.22,5.2),(.4,7.2)],'brassm',None,8)
    s.tube(pts[::3]+[pts[-1]],.6,'brassm',False,None,7); s.sweep(inside,prof=lambda w,q=q:[(q*(w/2+.75),1.4),(q*(w/2+.75),8),(q*(w/2+1.1),8),(q*(w/2+1.1),1.4)][::(1 if q>0 else -1)],m='ivory',col='prop',lm='phys')
for a in range(52,200,36):
    for r in(40.6,): x,y=on(a,59.6); z=zr(a)-3; s.lathe((x,y,0),[(0,0),(3.4,0),(3.4,2),(2.2,4),(1.8,z-3),(3.2,z),(0,z)],'ivory','prop',18); s.lathe((x,y,3.6),[(2.5,0),(2.9,.5),(2.5,1)],'brassm',None,16)
# the chandelier in the eye of the staircase, and the floor under it
s.tube([(CX,CY,72),(CX,CY,58)],.8,'brassm',False,None,8)
for k,(r,z,n) in enumerate(((19,56,20),(14,47,16),(9,39,12),(4.4,32.5,7))):
    s.lathe((CX,CY,z),[(r-.7,0),(r+.7,0),(r+.9,.8),(r+.7,1.6),(r-.7,1.6),(r-.7,0)],'brassm',None,40); [s.tube([(CX,CY,z+(7.6 if k else 5)),(CX+math.cos(a)*r,CY+math.sin(a)*r,z+1)],.25,'brassm',False,None,5) for a in np.linspace(0,6.283,5)[:-1]]
    for q in range(n): a=q*2*math.pi/n; c=(CX+math.cos(a)*r,CY+math.sin(a)*r); s.lathe((*c,z+1.6),[(.55,0),(.8,.4),(.55,1.0),(.95,2.2),(.6,3.6),(0,4.6)],'chand',None,8,'none'); s.lathe((*c,z-3.4),[(0,0),(.55,1.3),(.28,3.4)],'crysp',None,5)
light('POINT',(CX,CY,50),60000,(1,.80,.50),14); light('POINT',(CX,CY,30),26000,(1,.80,.50),8); s.glow((CX,CY,46),'#ffcf88',1.4,.6)
# tables, the band's stage, the last evening's programme
def table(x,y,k):
    s.lathe((x,y,0),[(0,0),(10.4,0),(10.0,12),(10.8,25),(11.4,26),(0,26)],'cloths','prop',26); s.lathe((x,y,26),[(0,0),(.8,0),(.4,.5),(.4,5),(1.7,7),(2.2,10),(1.9,10),(0,7.4)],'pearl',None,14); s.lathe((x+3,y-4,26),[(0,.2),(3.2,.2),(3.6,.7),(0,.5)],'white',None,18); s.lathe((x-4,y+3,26),[(0,0),(1.5,0),(1.5,6),(.6,8),(.5,10),(0,10)],'xgreen',None,12)
    for q in range(3): a=k+q*2.1+.6; c,q_=math.cos(a),math.sin(a); px,py=x+c*16,y+q_*16; B_((px,py,15),(9,9,1.6),'velv','prop',.5,a); [s.cyl((px+c*u*3.7-q_*v*3.7,py+q_*u*3.7+c*v*3.7,7),.45,14.4,'brassm','Z',None,7) for u in(1,-1) for v in(1,-1)]; B_((px+c*4.2,py+q_*4.2,24),(1.1,8.6,17),'velv','prop',.5,a)
table(78,56,0); table(192,56,1); 
B_((206,0,3),(20,64,6),'velv','prop',.4); B_((195.8,0,3),(.8,64.4,6.4),'brassm',None,.1); curtain(s,211,0,70,6,66,'velv','y',5,110)
def bass(x,y,z): # leaning on its stand
    s.lathe((x,y,z+1),[(0,0),(5.4,1.5),(7,6),(5.6,11),(4.6,14),(5.4,18),(4.4,22),(0,23.5)],'mwood',None,22,'near',(.42,1,1)); B_((x-1.4,y,z+30),(1,1.6,30),'dark',None,.2); s.lathe((x-1.4,y,z+45),[(0,0),(1.2,.6),(1.2,2),(0,3)],'mwood',None,10); [s.tube([(x-3.4,y+q,z+7),(x-2,y+q*.5,z+45)],.08,'steelp',False,None,4) for q in(-.6,0,.6)]
bass(207,22,6); 
for q,(dx,dy,r,h) in enumerate(((0,0,6,9),(-3,-9,4.4,7),(-3,8.6,4.4,8))): s.cyl((206+dx,-18+dy,6+4+h/2),r,h,'funr','Z','prop',22,.3); s.cyl((206+dx,-18+dy,6+4+h+.2),r-.25,.5,'ivk','Z',None,22,.1); [s.cyl((206+dx+r*.7*math.cos(a),-18+dy+r*.7*math.sin(a),8.4),.3,5,'steelp','Z',None,6) for a in(0,2.1,4.2)]
for dy in(-31,-6): s.tube([(202,dy,6),(202,dy,25)],.35,'steelp',False,None,6); s.lathe((202,dy,25),[(0,0),(5.2,-.5),(5.2,-.3),(0,.3)],'brassm',None,22)
s.tube([(199,4,6),(199,4,28)],.4,'steelp',False,None,6); ball(s,(198.4,4,29.4),1.5,'dark',n=12); signbox(s,(WX0-1.2,-24.5+60.5+33,34),9,5,math.pi,'tonight',back=False,t=1.2,frame='brassm')
for (x,y) in((206,-28),(206,30)): spot_(s,(x-26,y*.6,66),26000,(1,.72,.5),(x,y*.5,10),.8,.5,2)
[light('AREA',(x,y,70),9000,(1,.82,.55),14,(x,y,0)) for x,y in((74,-50),(76,50),(196,52),(196,-54))]
# ---- the upper deck: funnel, shuffleboard, rail, a mast with lights
s.lathe((CX,CY,UP-.1),[(0,0),(27,0),(27,3),(24.5,3),(23,64),(24,64),(24,67),(20,67),(20,60),(0,60)],'funr','prop',48); s.lathe((CX,CY,UP+34),[(23.95,0),(24.2,0),(23.9,16),(23.6,16)],'white',None,48)
for q in(1,-1):      # the ship's name on the white band, bent round the funnel
    r_=A['shipname']; n=15; u=np.linspace(-.95,.95,n); G=[(CX+q*24.5*math.sin(-a),CY+q*24.5*math.cos(a),z) for a in u for z in(UP+38.6,UP+45.4)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]; o=mesh('nm',G,F,None,True); uv=o.data.uv_layers.new(name='uv0')
    if np.dot(np.array(o.data.polygons[7].normal),(0,q,0))<0: o.data.flip_normals()
    for li in o.data.loops: i,j=divmod(li.vertex_index,2); uv.data[li.index].uv=(r_[0]+r_[2]*i/(n-1),r_[1]+r_[3]*j)
    o.data.materials.append(s.mat('pa')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None))
for q in(1,-1): spot_(s,(CX,CY+q*70,UP+4),34000,(1,.86,.62),(CX,CY,UP+46),.7,.5,2)
def rail(P,z,gap=()):      # posts and three wires with a teak hand rail
    P=[np.array(p,float) for p in P]
    for a,b in zip(P,P[1:]):
        L_=np.linalg.norm(b-a); n=max(1,int(round(L_/15))); d=(b-a)/L_; an=math.atan2(d[1],d[0]); m=(a+b)/2
        [s.tube([(*a,z+h),(*b,z+h)],.3,'steelp',False,None,5) for h in(8,15,22)]; B_((*m,z+29),(L_+1,2.6,1.4),'teak',None,.3,an); [B_((*(a+(b-a)*k/n),z+14.5),(1.2,1.2,29),'hullw',None,.2,an) for k in range(n+1)]; B_((*m,z+14),(L_,1.4,28),None,'prop',0,an,lm='phys'); B_((*m,z+1.4),(L_,1.6,2.8),'hullw',None,.2,an)
ex0,ex1,ey=WX0+1,WX1+2,78.; rail([(ex0,60),(ex0,ey),(ex1,ey),(ex1,-ey),(ex0,-ey),(ex0,40)],UP)
arc=[on(a,RO+1.6) for a in np.arange(A0-1,331,8.)]; rail(arc,UP); rail([on(a,RI-1.4) for a in np.arange(A0-1,341,9.)],UP); rail([on(A0-1.6,RI-1.4),on(A0-1.6,RO+1.6)],UP)
# the shuffleboard court lies across the road, its numbers at both ends
flatpic(s,86,67,UP+.02,15,20,0,'shuffle'); [B_((86+q*8.2,48,UP-.02),(.6,54,.08),'white',None,0) for q in(1,-1)]
B_((100,73.4,UP+4),(26,6,8),'teak','prop',.4); [s.tube([(90+k*2.4,75.6,UP+8),(90+k*2.4,76.4,UP+27)],.35,'pine',False,None,6) for k in range(4)]
s.cyl((196,0,UP+42),1.5,84,'white','Z','prop',12,.2); B_((196,0,UP+62),(2,40,1.6),'white',None,.2); B_((196,0,UP+85),(4,22,2.4),'white',None,.4,.5); [s.box((196,q*19,UP+64),(1.6,1.6,1.6),m,None,.3,lm='none') for q,m in((1,'grnl'),(-1,'redl'))]
for x,y in((190,46),(190,-46)): s.tube([(x,y,UP),(x,y,UP+14),(x-3,y,UP+19),(x-7,y,UP+19)],3.2,'hullw',False,'prop',14)
# ---- the slide: what holds it up, its flags, a gate with a rule nobody keeps
s.lathe((HX,HY,0),[(0,0),(6,0),(6,2),(3.4,4),(3.2,80),(4.4,82),(0,84)],'hullw','prop',22); s.lathe((HX,HY,83),[(0,0),(1,0),(1,5),(0,6)],'brassm',None,12)
PL=[i for i in s.segs(('plastic',))[0]]; last=-99; 
for i in PL:
    p=s.P[i]
    if math.dist(p[:2],(HX,HY))<31 and s.L[i]-last>26 and p[2]>28: last=s.L[i]; limb(s,[(HX,HY,p[2]-10),(p[0],p[1],p[2]-.75)],[1.1,.8],'steelp',8,2)
for x,y in((42,50),(-22,49),(-42,42.4),(-60,34)):
    i=min(PL,key=lambda k:math.hypot(s.P[k][0]-x,s.P[k][1]-y)+(abs(s.P[k][2]-75)*.5 if x>0 else abs(s.P[k][2]-22)*.5)); p,r_=s.P[i],s.R[i]; [s.cyl((p[0]+r_[0]*q*9.4,p[1]+r_[1]*q*9.4,(p[2]+2)/2),1.1,p[2]+2,'steelp','Z','prop',12) for q in(1,-1)]; s.tube([tuple(p+r_*q*9.4-np.array([0,0,2])) for q in(1,-1)],.9,'steelp',False,None,8)
signbox(s,(WX0+1.2,50,UP+37),40,10.5,0,'nosplash',back=False,t=1.4); [B_((WX0+1.2,50+q*20,UP+20),(1.6,1.6,42),'steelp','prop',.2) for q in(1,-1)]
# ---- the lido: beds, a bar, strings of bulbs, boats in their davits
def lounger(x,y,rz,m,z=0):
    C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,z+c); [limb(s,[P(-26,b,9),P(10,b,9),P(27,b,21)],[.8,.8,.8],'teak',7,3) for b in(-8.4,8.4)]; [limb(s,[P(a,b,0),P(a,b,9)],[.8,.8],'teak',7,2) for a in(-22,8) for b in(-8.4,8.4)]; t=np.linspace(0,1,14); G=np.array([[P(-26+53*q,b,10.3+max(0,(q-.68)/.32)*11.5+.25*math.sin(q*30)) for b in(-8,-7.7,0,7.7,8)] for q in t]); G[:,(0,4),2]-=1.6; s.add(mesh('lo',*grid(G),None,True),m,None); s.add(mesh('lo',*grid(G[::-1]-np.array([0,0,.5])),None,True),m,None); s.box(P(0,0,7),(54,18,8),None,'prop',0,(0,0,rz),'phys')
for x,y,m,rz in((-34,72,'canvasw',0),(-118,70,'xblue',math.pi),(-10,-74,'canvasw',math.pi),(-150,-74,'xblue',math.pi),(-96,-74,'canvasw',0)): lounger(x,y,rz,m)
B_((-179,62,16),(26,40,32),'mwood','prop',.6); B_((-179,62,33),(30,44,2),'brassm','prop',.4); 
for k in range(6): s.lathe((-172-(k%2)*9,46+k*6,34),[(0,0),(1.3,0),(1.3,6),(.5,8.4),(.45,10.6),(0,10.6)],('xred','xgreen','xblue')[k%3],None,12)
[s.tube([(-179+a*13,62+b*20,32),(-179+a*13,62+b*20,66)],.9,'pine',False,'prop',8) for a in(1,-1) for b in(1,-1)]
for sg in(1,-1): n=8; u=np.linspace(0,1,n); U,V=np.meshgrid(u,np.linspace(-1,1,9),indexing='ij'); X,Y,Z=-179+sg*U*22,62+V*29,84-U*20-1.2*np.abs(np.sin(V*12))*U; s.sheet(*((X,Y,Z) if sg>0 else (X[::-1],Y[::-1],Z[::-1])),'xred' if sg>0 else 'canvasw',None,'near',.6)
neontext(s,'BAR','Limelight-Regular',(-156.8,62,68),13,'+x','neonp',.34); light('POINT',(-150,62,66),2600,(1,.35,.6),2); light('POINT',(-178,62,58),7000,(1,.75,.42),2)
for q in(1,-1): x,y=-150,62+q*11; s.lathe((x,y,0),[(0,0),(4.4,0),(4.4,.8),(.9,1.4),(.9,20),(4.8,21),(4.8,23),(0,23.6)],'brassm','prop',18)
POL=[(-194,-80),(-194,80),(-60,80),(40,-80)]
for x,y in POL: s.cyl((x,y,46),1.0,92,'hullw','Z','prop',10,.2); ball(s,(x,y,93),1.8,'brassm',n=12)
def bulbs(a,b,sag,n):
    a,b=np.array(a,float),np.array(b,float); at=lambda t:a+(b-a)*t-np.array([0,0,sag*4*t*(1-t)]); s.tube([tuple(at(t)) for t in np.linspace(0,1,22)],.16,'dark',False,None,4)
    for k in range(n): p=at((k+.5)/n); s.lathe((p[0],p[1],p[2]-2.4),[(0,0),(.8,.5),(.9,1.2),(.4,2.2)],'strb',None,8,'none')
    [light('POINT',tuple(at((k+.5)/4)-np.array([0,0,3])),9000,(1,.80,.50),2.) for k in range(4)]
FT=(CX-20,0,UP+60); bulbs((-194,-80,91),(40,-80,91),16,26); bulbs((-194,80,91),(-60,80,91),14,16); bulbs((-194,-80,91),(-60,80,91),16,22); bulbs((-60,80,91),(CX-18,14,UP+56),22,26); bulbs((40,-80,91),(CX-18,-14,UP+56),12,14)
def lifeboat(x,q):
    y=q*104; [s.tube([(x+e*24,q*88,30),(x+e*24,q*90,92),(x+e*24,q*98,99),(x+e*24,y,97)],1.4,'hullw',False,None,8) for e in(1,-1)]; [s.tube([(x+e*24,y,97),(x+e*24,y,80)],.25,'dark',False,None,5) for e in(1,-1)]
    G=[]; 
    for u in np.linspace(-1,1,17): h=max(.05,(1-abs(u)**3.2)); G.append([(x+u*36,y+math.cos(a)*11*h,66+(math.sin(a)*(11 if math.sin(a)>0 else 13)*h**.5)) for a in np.linspace(0,2*math.pi,19)])
    o=out_(mesh('lfb',*grid(np.array(G)),None,True)); s.add(o,'lifeo',None,'near'); [B_((x-16+k*8,y-q*10.7,70),(5,1.2,3),'glassw',None,.2) for k in range(5)]; s.tube([(x-35,y,66),(x-20,y-q*10.4,64),(x+20,y-q*10.4,64),(x+35,y,66)],.8,'white',False,None,7)
for x,q in((-8,1),(96,1),(-120,-1),(110,-1)): lifeboat(x,q)
signbox(s,(-8,84.4,40),25,8,-math.pi/2,'boats',back=False,t=.9)
[flatpic(s,x,y,.05,16,22.4,rz,k) for x,y,rz,k in((-52,66,.2,'towel1'),)]; 
ball(s,(26,-14,7.2),7.2,'cream',col='prop',n=28,k=16); [s.lathe((26,-14,7.2),[(7.24*math.sin(t),-7.24*math.cos(t)) for t in np.linspace(.35,.62,5)],'xred',None,28),s.lathe((26,-14,7.2),[(7.24*math.sin(t),-7.24*math.cos(t)) for t in np.linspace(2.5,2.8,5)],'xblue',None,28)]
for k,(x,y) in enumerate(((-34,-14),(-28,-20),(-36,-23))): s.lathe((x,y,.1+k*0),[(4.6,.5),(6.6,0),(7.6,1.4),(6.6,2.8),(4.6,2.3),(4.0,1.4),(4.6,.5)],('xred','duck','xgreen')[k],None,26)
gablecat(s,-34,69,10.6,.4,scale=.9)
# ---- sea all round (drawn by the game), a lighthouse far off, the moon
LH=(-300,900.); s.lathe((*LH,-90),[(60,0),(30,14),(14,18),(9,90),(12,92),(12,96),(7,96),(7,108),(0,116)],'hullw',None,14,'far'); s.lathe((*LH,-6),[(7.4,96-84),(7.4,106-84)],'strb',None,12,'none')
moon(s,None,(-.35,.55,-.75),1.7,(.50,.66,1.)); [light('AREA',(x,y,120),16000,(.42,.56,1.),70,(x,y,0)) for x,y in((-140,0),(-20,0))]; light('AREA',(CX,-60,UP+70),9000,(.42,.56,1.),60,(CX,-40,UP))
s.hall+=[light('AREA',(74,-50,44),26000,(1,.84,.58),14,(20,-50,0)),light('AREA',(CX,30,68),40000,(1,.84,.58),20,(CX,20,0)),light('AREA',(-60,0,88),60000,(1,.86,.62),30,(-70,-10,0))]; s.meta['door']=[60,30,50]
line(s,'marble',.09,.10,3,10.5); line(s,'cork',.955,.975,4,-11.6)
sk=emis('night','#22335c',.5); sk['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#22335c',rough=1,metal=0,scale=60,avg='#22335c',emit=.5); s.bm['nightsky']=sk; dome=mesh('dome',*grid(np.array([[(1700*math.cos(a)*math.cos(b),1700*math.sin(a)*math.cos(b),1700*math.sin(b)-60) for b in np.linspace(-.12,math.pi/2,9)] for a in np.linspace(0,2*math.pi,29)])),None,True); dome.data.flip_normals(); dome.visible_shadow=False; dome.visible_diffuse=False; dome.hide_render=True; s.add(dome,'nightsky',None,'none')
s.meta.update(title='Cruise ship',far=2600,moonDir=[-.35,-.75,-.55],key=[196,UP+3,-62],reach=30)
s.meta['mach']=dict(k='cruiseship',P=11.,sea=-92.,pool=dict(x0=PO[0],x1=PO[1],z0=-PO[3],z1=-PO[2],y=-2.2,d=PD,reach=70.),piano=dict(x=150.,z=42.,a=17.,w=15.,d=17.,h=18.),pucks=[dict(x=x,z=-50.,a=a,y=UP) for x,a in((112,8.2),(98,9.),(86,7.4),(74,9.))],slide=[52,-66,UP],floor=UP)
if __name__=='__main__': main(s,(-60,-20,60),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
