M('oil','plain','#0b0a0c',.04,0,16); M('leather2','plaster','#6b3f24',.5,0,14)
# ---- the pegboard, and everything on it
def Rz(x,y,rz): return lambda a,b,c=0.:(x+a*math.cos(rz)-b*math.sin(rz),y+a*math.sin(rz)+b*math.cos(rz),c)
PY=104.5; s.box((36,PY,70),(150,.8,44),'peg','prop',.1); [s.box((36,PY-.2,z),(151,1.4,1.2),'benchd',None,.1) for z in(48,92)]; [s.box((36+e*75,PY-.2,70),(1.2,1.4,45),'benchd',None,.1) for e in(1,-1)]
for i in range(49): [s.cyl((-36+i*3,PY-.42,50.5+j*3),.16,.06,'black','Y',None,6,0) for j in range(14)]
def onwall(pts,t,m,y=PY-1.0,col=None):   # a flat shape against the board: outline in x,z
    n=len(pts); V_=[(x,y-t/2,z) for x,z in pts]+[(x,y+t/2,z) for x,z in pts]; F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; o=mesh('flat',V_,F,None,False); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return s.add(o,m,col)
def hook(x,z): s.tube([(x,PY-.2,z),(x,PY-1.8,z),(x,PY-2.2,z+.7)],.16,'zinc',res=4)
for q in range(6):    # spanners, big to small
    x=-31+q*4.6; L=17-q*1.9; z=86; k=1.5-q*.13; s.box((x,PY-.9,z-L/2),(1.1*k,.5,L),'chrome',None,.15); [onwall([(x+rr*k*1.55*math.cos(t),zz+sg*rr*k*1.55*math.sin(t)) for rr,t in[(1,a) for a in np.linspace(-3.9,.75,14)]+[(.42,.9),(.42,2.2)]],.6,'chrome') for zz,sg in((z,1),(z-L,-1))]; hook(x,z-1.2)
def saw(x,z): onwall([(x,z),(x+30,z-1.5),(x+30,z-3.6),(x,z-9)],.24,'chrome'); onwall([(x-9,z+.6),(x+1.5,z+.8),(x+2,z-9.4),(x-3,z-11),(x-6.4,z-9.6),(x-9.6,z-10.4),(x-10,z-7.6),(x-7.2,z-5)],1.3,'pine',PY-1.1); [s.cyl((x-1.2+q*.1,PY-1.9,z-1.6-q*2.6),.4,.3,'brass','Y',None,10,0) for q in range(3)]
saw(12,87); saw(16,72); hook(14,85); hook(18,70)
for q,(x,z) in enumerate(((52,86),(59,86),(66,86))):   # hammers
    s.box((x,PY-1.2,z-9),(1.3,1.0,17),('pine','xred','oak')[q],None,.4); s.box((x,PY-1.2,z+.4),((7.4,6.2,8.6)[q],1.8,2.2),'cast',None,.5); hook(x+1.6,z-1.4); hook(x-1.6,z-1.4)
for q in range(7): x=74+q*3.6; m=('xred','duck','xblue')[q%3]; s.lathe((x,PY-1.4,80),[(0,0),(.9,.2),(1.0,2),(.75,3.2),(.95,5),(.7,5.8),(0,6)],m,None,14); s.cyl((x,PY-1.4,75-q*.5),.28,10+q*0.,'chrome','Z',None,8,0)
s.box((86,PY-1.8,79.6),(28,2.6,.8),'benchd',None,.1)
for x,z,m in((54,64,'xred'),(63,64,'xblue')):    # pliers
    for sg in(1,-1): s.tube([(x+sg*2.6,PY-1.2,z-12),(x+sg*2.5,PY-1.2,z-6),(x+sg*.5,PY-1.2,z-1)],.55,m,res=6); onwall([(x,z-2),(x+sg*1.6,z-.6),(x+sg*1.3,z+2),(x+sg*.15,z+5),(x,z+5)],.9,'cast',PY-1.2)
    hook(x,z-3)
s.box((90,PY-1.6,63),(34,2.4,5),'duck',None,.3); [s.cyl((90+q*11,PY-2.9,63),1.5,.2,'jar','Y',None,16,0) for q in(-1,0,1)]; s.box((90,PY-2.86,65.2),(33,.1,.3),'black',None,0); hook(80,66); hook(100,66)
s.lathe((36,PY-1.8,58),[(5,-1.2),(6.2,-1),(6.2,1),(5,1.2),(4.2,.9),(4.2,-.9),(5,-1.2)],'duck',None,26).rotation_euler=(math.pi/2,0,0); hook(36,62.4)
for q in range(5): s.tube([(-26+4.4*math.cos(t)*(1+.03*q),PY-1.2-q*.34,58+5.4*math.sin(t)*(1+.03*q)) for t in np.linspace(0,6.283,30,endpoint=False)],.34,'tang',True,None,5)
hook(-26,63); s.artbox((-10,PY-.6,58),(9,.1,14),{'-y':A['todo']},'page',None,(0,.05,0),0,gloss='art5'); s.artbox((2,PY-.6,60),(9,.1,13),{'-y':A['spark']},'page',None,(0,-.04,0),0,gloss='art5'); s.cyl((-10,PY-.8,64.6),.4,.3,'xred','Y',None,10,0); s.cyl((2,PY-.8,66),.4,.3,'xblue','Y',None,10,0)
# ---- on the bench
def vise(x,y,z,rz):
    P=Rz(x,y,rz); R=(0,0,rz); s.cyl(P(0,0,z+1),4.4,2,'toolred','Z','prop',28,.4); s.box(P(0,0,z+4.4),(8,5.4,5),'toolred','prop',.8,R); s.box(P(3.2,0,z+8),(2.4,9,4.6),'toolred','prop',.5,R); s.box(P(1.9,0,z+8.9),(.6,9,2.6),'zinc',None,.1,R); s.box(P(-4.6,0,z+7.2),(3,9,6),'toolred','prop',.5,R); s.box(P(-3.0,0,z+8.9),(.6,9,2.6),'zinc',None,.1,R); s.box(P(-2,0,z+4.6),(12,3.2,2.6),'cast',None,.4,R)
    s.tube([P(-6,0,z+4.8),P(-12,0,z+4.8)],.9,'zinc',False,None,8); s.tube([P(-11,-5,z+4.2),P(-11,5,z+5.4)],.36,'chrome',res=6); [s.lathe(P(-11,e*5,z+4.8+e*.6),[(0,-.6),(.6,0),(0,.6)],'chrome',None,10) for e in(1,-1)]
vise(2,70,BH,-math.pi/2)
def drillpress(x,y,z,rz):
    P=Rz(x,y,rz); R=(0,0,rz); s.box(P(2,0,z+.8),(17,11,1.6),'machine','prop',.4,R); s.cyl(P(-4,0,z+20),1.5,40,'chrome','Z','prop',20,.1); s.box(P(4,0,z+15.5),(11,10,1.2),'zinc','prop',.3,R); s.box(P(-3.4,0,z+15.2),(4,4.4,3),'machine',None,.4,R); s.box(P(2.5,0,z+36),(20,9,9),'machine','prop',1.6,R); s.box(P(1.5,0,z+41.2),(17,7.6,2.4),'black',None,.9,R); s.cyl(P(8.4,0,z+29),1.7,7,'zinc','Z',None,18,.2); s.lathe(P(8.4,0,z+22.6),[(0,0),(1.0,.2),(1.5,1.6),(1.5,3),(1,3.4)],'zinc',None,18); s.cyl(P(8.4,0,z+20.2),.3,5,'chrome','Z',None,8,0)
    for t in(.3,2.4,4.5): a=P(6,-4.8,z+33); s.tube([a,(a[0]+6*math.cos(t)*math.cos(rz),a[1]+6*math.cos(t)*math.sin(rz),a[2]+6*math.sin(t))],.3,'chrome',res=5); s.lathe((a[0]+6.4*math.cos(t)*math.cos(rz),a[1]+6.4*math.cos(t)*math.sin(rz),a[2]+6.4*math.sin(t)),[(0,-.8),(.8,0),(0,.8)],'xred',None,12)
    s.box(P(12.6,-2,z+37),(.3,1.4,1.4),'ledr','none' and None,0,R,'none')
drillpress(116,98,BH,-math.pi/2-.2)
def paintcan(x,y,z,k,h=9.6,r=4.6,rz=0.,lm='near'): s.can(x,y,z,h,r,k) if 0 else [s.cyl((x,y,z+h/2),r,h,'zinc','Z','prop',34,.1),s.cyl((x,y,z+h),r*.98,.5,'chrome','Z',None,34,.15),s.cyl((x,y,z+h+.1),r*.80,.4,'zinc','Z',None,30,.1),wrap(x,y,z+h*.10,r+.05,h*.76,k,rz),s.tube([(x+(r+.3)*math.cos(t),y+(r+.3)*math.sin(t)*.35-r*.3,z+h*.86-abs(math.sin(t))*2.6) for t in np.linspace(math.pi,2*math.pi,12)],.14,'chrome',res=4)]
def wrap(x,y,z,r,h,k,rz=0.,n=30,m='art5'):   # a label round a tin
    q=A[k]; o=None
    for i in range(n): a,b=rz+i/n*6.28319,rz+(i+1)/n*6.28319; u=(i*2/n)%1; quad(s,[(x+r*math.cos(a),y+r*math.sin(a),z),(x+r*math.cos(b),y+r*math.sin(b),z),(x+r*math.cos(b),y+r*math.sin(b),z+h),(x+r*math.cos(a),y+r*math.sin(a),z+h)],m,'near',[q[0]+u*q[2],q[1],q[2]*2/n,q[3]])
for x,y,z,k,rz in((153,98,BH,'paint0',.4),(143,99,BH,'paint1',1.9),(148.4,98.6,BH+9.9,'paint2',3.),(157,87,BH,'paint1',.2),(133,99,BH,'paint2',2.)): paintcan(x,y,z,k,rz=rz)
s.artbox((94,99.4,BH+5.2),(17,7.4,10.4),{'-y':A['radio']},'walnut','prop',(0,0,.08),.7,gloss='art5'); s.tube([(101,100,BH+10),(110,100.6,BH+27)],.14,'chrome',res=4); s.glow((94,95.4,BH+6),'#ffce80',1.2,.35); light('POINT',(94,93,BH+6),260,(1.,.72,.4),1.)
def jar(x,y,z,h,r_,m): s.lathe((x,y,z),[(0,.1),(r_,.1),(r_,h*.8),(r_*.8,h*.92)],m,'prop',22); s.cyl((x,y,z+h*.96),r_*.86,h*.16,'zinc','Z',None,22,.1)
for q,m in enumerate(('brass','cast','zinc','copper','brass','xblue','cast')): jar(70+q*0+(-4.6*q if q<4 else -4.6*(q-4)-2.3),99.6,BH+(0 if q<4 else 6.6),6.2,2.0,m)
# a birdhouse on its way
bx,by=36,97.6; s.box((bx,by,BH+5),(9,8,9.4),'pine','prop',.1); [s.box((bx+sg*2.9,by,BH+11.6),(8.4,10,.6),'xred',None,.05,(0,sg*.72,0)) for sg in(1,-1)]; o=mesh('g',[(bx-4.4,by-4,BH+9.6),(bx+4.4,by-4,BH+9.6),(bx,by-4,BH+13.4),(bx-4.4,by+4,BH+9.6),(bx+4.4,by+4,BH+9.6),(bx,by+4,BH+13.4)],[(0,1,2),(4,3,5),(0,2,5,3),(1,4,5,2),(0,3,4,1)],None,False); s.add(o,'pine',None); s.cyl((bx,by-4.1,BH+6.6),1.6,.2,'black','Y',None,24,0); s.cyl((bx,by-5,BH+3.6),.3,2,'pine','Y',None,8,0)
s.artbox((17,98,BH+.06),(15,11,.1),{'+z':A['sheetm']},'page',None,(0,0,.12),0,gloss='art5'); s.lathe((25.6,99,BH),[(0,0),(4.6,0),(3.0,1.0),(1.2,2.0),(0,2.3)],'saw',None,24); s.lathe((49,99,BH),[(3,0),(3.2,7.6),(2.9,7.6),(2.8,.4),(0,.4)],'copper','prop',26); [s.tube([(49+.8*math.cos(q),99+.8*math.sin(q),BH+1),(49+2.6*math.cos(q),99+2.6*math.sin(q),BH+12+q%2)],.3,('pine','xred','oak')[q%3],res=5) for q in range(6)]; [s.box((49+2.7*math.cos(q),99+2.7*math.sin(q),BH+13+q%2),(1.4,.6,2.6),'saw',None,.1,(0,0,q)) for q in range(6)]
# a lamp on an arm, a charger that is nearly done, wood that will be something one day
lx,ly=-8,99; s.cyl((lx,ly,BH+.8),3.6,1.6,'xgreen','Z','prop',28,.3); s.tube([(lx,ly,BH+1.4),(lx-8,ly,BH+16),(lx+4,ly-6,BH+27)],.5,'xgreen',res=6) if 0 else [s.tube([(lx,ly,BH+1.4),(lx-8,ly,BH+17)],.5,'xgreen',res=6),s.tube([(lx-8,ly,BH+17),(lx+3,ly-5,BH+28)],.5,'xgreen',res=6),s.lathe((lx-8,ly,BH+17),[(0,-1),(1,0),(0,1)],'zinc',None,12)]; s.lathe((lx+4,ly-6,BH+23.6),[(4.6,0),(3.6,2.6),(1.6,4.8),(0,5)],'xgreen',None,30); s.lathe((lx+4,ly-6,BH+23.7),[(4.5,0),(3.5,2.5),(0,4.4)],'white',None,30); s.lathe((lx+4,ly-6,BH+25),[(0,-1.3),(1.3,0),(0,1.3)],'warm',None,16,'none'); s.glow((lx+4,ly-6,BH+24.4),'#ffc478',1.6,.8); light('SPOT',(lx+4,ly-6,BH+23.4),9000,(1.,.74,.44),1.4,(lx-2,ly-18,BH)).data.spot_size=2.3
s.box((-31,99.4,BH+4),(10,7,8),'jstand','prop',.6); s.box((-31,95.8,BH+5),(7,.2,3.4),'black',None,.05); s.box((-33,95.6,BH+2),(.9,.3,.9),'ledr',None,0,lm='none'); s.box((-30.6,95.6,BH+2),(.9,.3,.9),'ledg',None,0,lm='none'); s.glow((-30.6,95.2,BH+2),'#40ff70',.4,.5)
for q in range(5): s.box((68-q*.3,69.0+q*.2,BH+.8+q*1.5),(34-q*2,4.6-q*.3,1.4),('pine','ply','oak','pine','bench')[q],'prop',.1,(0,0,.03*q-.05))
# ---- lying about on top of the red cabinet
for q in range(8): s.cyl((-96+q*3.1,100.2,CB+1.5),1.35-q*.07,3-.1*q,'chrome','Z','prop' if q%7==0 else None,18,.1)
s.box((-85,100.2,CB+.3),(25,3.2,.6),'toolredd',None,.1); s.box((-70,100,CB+2),(7,4.6,4),'xblue','prop',.4)
# ---- shelves of steel along the wall by the start
def shelves(xa,xb,y,d,zs,h):
    [s.box((x,y+e*(d/2-.5),h/2),(1.0,1.0,h),'zinc','prop',.1) for x in np.linspace(xa,xb,3) for e in(1,-1)]; [s.box(((xa+xb)/2,y,z),(xb-xa+1,d,.8),'zinc','prop',.1) for z in zs]
shelves(-52,44,-99.6,9.6,(3,24,45,66),82)
def oilcan(x,y,z,k,rz=0,h=11.,r_=3.5): s.cyl((x,y,z+h/2),r_,h,'zinc','Z','prop',26,.15); wrap(x,y,z+.4,r_+.05,h-.8,k,rz,24)
def cartn(x,y,z,w,d,h,k=None): s.box((x,y,z+h/2),(w,d,h),'card2','paper',.2); s.box((x,y,z+h+.02),(w+.06,1.8,.06),'tapew',None,0); (k and s.artbox((x,y+d/2+.03,z+h*.52),(min(w*.7,h*1.5),.05,min(w*.7,h*1.5)*A[k][3]/A[k][2]*.5),{'+y':A[k]},'page',None,(0,0,0),0,gloss='art5'))
M('card2','card','#ffffff',.85,0,32,'#a97c4d')
for q in range(9): oilcan(-47+q*7.8,-99.4,24.4,'oil%d'%(q%4),1.57+q*.02-.4)
for q in range(4): oilcan(-47+q*7.6,-99.4,45.4,'oil%d'%((q*3+1)%4),1.2)
s.artbox((-12,-99.2,45.4+5.6),(22,8.4,11.2),{'+y':A['jack']},'toolred','prop',(0,0,.02),.1,gloss='art5'); cartn(10,-99.4,45.4,16,8.6,12,'lbTools'); cartn(31,-99.4,45.4,20,8.6,14,'lbCable'); cartn(-38,-99.4,66.4,22,8.8,13,'lbXmas'); cartn(-10,-99.4,66.4,24,8.6,12,'lbKeep'); cartn(24,-99.4,66.4,26,8.8,15,'lbMisc2')
for q in range(3): paintcan(-46+q*11,-99.4,3.4,'paint%d'%q,rz=1.2)
s.artbox((-6,-99.4,3.4+5),(20,8,10),{'+y':A['wipe']},'page','prop',(0,0,-.02),.1,gloss='art5'); s.lathe((16,-99.4,3.4),[(0,.2),(3.6,.2),(4.7,11),(4.9,11),(4.9,11.5),(4.4,11.4),(3.4,.6),(0,.6)],'xblue','prop',28); s.lathe((30,-99.4,3.4),[(0,.2),(3.6,.2),(4.7,11),(4.9,11),(4.9,11.5),(4.4,11.4),(3.4,.6),(0,.6)],'xred','prop',28); [s.box((36+q*1.9,-99.4,24.4+4.5),(1.5,7,9),('art' and ('xred','cream','navy')[q%3]),None,.1) for q in range(4)]
# ---- pictures, plates, a calendar and two bent glass tubes
wallpic(s,'po0',(66,y0+.35,58),21,30,'+y','art5',.3); wallpic(s,'po1',(-73,y0+.35,56),21,30,'+y','art5',.3); wallpic(s,'cal',(x1-.35,-40,62),16,22,'-x','art5',.3)
for q,(x,z) in enumerate(((60,87),(77,86),(-66,82),(-83,81))): s.artbox((x,y0+.4,z),(14,.3,6.9),{'+y':A['pl%d'%q]},'chrome',None,(0,(.04,-.05,.03,-.02)[q],0),.05,gloss='art5g')
nx,nz=-118,64
def ntube(P,m): neontube(s,[(nx+a,y0+1.5,nz+b) for a,b in P],m,.42)
ntube([(-22,0),(-22,5),(-19,9),(-10,10.4),(-4,17),(8,17.4),(14,10.6),(21,8.6),(24,4),(24,0),(19.4,0)],'npink'); ntube([(-22,0),(-18.6,0)],'npink'); ntube([(-8.4,0),(9.4,0)],'npink'); ntube([(-6.6,10.6),(-2.6,15.2),(1.4,15.3),(1.4,10.6),(-6.6,10.6)],'nblue'); ntube([(3.6,10.6),(3.6,15.4),(7.4,15.4),(11,10.6),(3.6,10.6)],'nblue')
for cx_ in(-13.5,14.4): ntube([(cx_+4.4*math.cos(t),4.4*math.sin(t)-.6) for t in np.linspace(0,6.283,26)],'nblue')
s.box((nx+1,y0+.5,nz+7),(54,.5,28),'black',None,.2); light('AREA',(nx,y0+6,nz+6),5200,(1.,.32,.55),18,(nx+6,-70,0)); light('AREA',(nx,y0+6,nz-2),3600,(.3,.68,1.),18,(nx-14,-66,0))
# a bicycle on two hooks
def bike(x,y,z):
    R_=13.2; W=[(x-20,z),(x+21,z)]
    for wx,wz in W: s.tube([(wx+R_*math.cos(t),y,wz+R_*math.sin(t)) for t in np.linspace(0,6.283,44,endpoint=False)],.75,'rubber2',True,None,8); s.tube([(wx+(R_-1)*math.cos(t),y,wz+(R_-1)*math.sin(t)) for t in np.linspace(0,6.283,44,endpoint=False)],.42,'chrome',True,None,5); [s.tube([(wx,y+(.9 if q%2 else -.9),wz),(wx+(R_-1)*math.cos(q*.3927+.1),y,wz+(R_-1)*math.sin(q*.3927+.1))],.07,'chrome',res=3) for q in range(16)]; s.cyl((wx,y,wz),.8,3,'chrome','Y',None,12,.1)
    a,b,c,d=(x-20,z),(x-2,z-1.6),(x-7,z+17),(x+14.5,z+19); T_2=lambda p,q,rad=.72,m='xred':s.tube([(p[0],y,p[1]),(q[0],y,q[1])],rad,m,False,None,8)
    [T_2(*q) for q in((a,b),(b,c),(c,a),(b,d),(c,d))]; T_2(d,(x+21,z)); T_2((x-7,z+17),(x-8,z+21)); T_2(d,(x+13.6,z+23),.5,'chrome'); s.tube([(x+13.6,y,z+23),(x+16,y-3,z+23.6),(x+17,y-7,z+24.4),(x+13,y-9,z+25)],.42,'chrome',res=6); s.tube([(x+13.6,y,z+23),(x+16,y+3,z+23.6),(x+17,y+6.4,z+24.4),(x+13,y+8,z+25)],.42,'chrome',res=6) if 0 else None; s.box((x-9,y,z+22),(8.5,4,1.6),'leather2',None,.7); s.cyl((b[0],y-1.4,b[1]),3.6,.4,'chrome','Y',None,28,0); s.tube([(b[0],y-2,b[1]),(b[0]+4,y-2,b[1]-5)],.4,'chrome'); s.box((b[0]+4,y-3.6,b[1]-5.2),(3.4,2.6,.8),'black',None,.2)
    [s.tube([(hx,y0,z+22),(hx,y+1,z+18.4),(hx,y+1.6,z+20)],.5,'zinc') for hx in(x+4,)]; s.tube([(x-20,y0,z+R_-.4),(x-20,y+.8,z+R_-1.9),(x-20,y+1.6,z+R_)],.45,'zinc'); s.tube([(x+21,y0,z+R_-.4),(x+21,y+.8,z+R_-1.9),(x+21,y+1.6,z+R_)],.45,'zinc')
bike(112,y0+5.4,44)
# ---- between the lanes
s.box((-66,-68,4.2),(24,9.6,8.4),'toolred','prop',.4); s.box((-66,-68,8.8),(24.6,10.2,1),'toolredd','prop',.3); s.tube([(-73,-68,9.2),(-73,-68,12.4),(-59,-68,12.4),(-59,-68,9.2)],.45,'chrome'); [s.box((-66+q*8,-62.9,6.6),(2,.6,2.4),'chrome',None,.2) for q in(1,-1)]
s.box((-22,50,4.6),(13,8.4,8.6),'black','prop',.4); s.box((-22,50,9.2),(13.2,8.6,1.2),'cast',None,.2); [s.cyl((-22+q*4,50,10.3),.9,1.2,'zinc','Z',None,14,.1) for q in(1,-1)]; s.artbox((-22,45.75,4.8),(11,.06,6),{'-y':A['haz5']},'page',None,(0,0,0),0,gloss='art5')
s.tube([(-18,50,10.8),(-16,51.4,12),(-13,52,6),(-12,51,.5),(-8,49,.45),(-7,47,.5)],.42,'xred',res=6); s.tube([(-26,50,10.8),(-28.5,51,12),(-31,52,6),(-32,51,.5),(-35,49,.45)],.42,'black',res=6)
# two long bits of timber on either side of the jack: nobody ends up under the plank
def beam_(pts,w=1.3,h=1.7):
    for a,b in zip(pts,pts[1:]): a,b=np.array(a),np.array(b); d=b-a; L=np.linalg.norm(d); s.box((*((a+b)/2),h/2),(L+w*.5,w,h),'pine','prop',.12,(0,0,math.atan2(d[1],d[0])))
    a,b=np.array(pts[0]),np.array(pts[1]); d=b-a; s.box((*(a+d*.12),h/2+.01),(np.linalg.norm(d)*.16,w+.05,h+.05),'xred',None,.12,(0,0,math.atan2(d[1],d[0])))
beam_([(48,-38.6),(32,-44.0),(4,-44.0),(-23,-44.0)]); beam_([(48,-65.4),(32,-60.0),(4,-60.0),(-12,-60.0)])
s.lathe((26,-68,0),[(0,.3),(7.6,.3),(8.6,3.0),(9.0,3.0),(9.0,3.5),(8.4,3.4),(7.4,.8),(0,.8)],'black','prop',34); s.lathe((26,-68,2.0),[(0,0),(8,0)],'oil',None,30)
s.box((44,-68,6),(9,6,12),'jstand','prop',1.4); s.cyl((41.6,-68,13),1.3,2.4,'black','Z',None,18,.2); s.tube([(43,-68,11.8),(44.6,-68,14.4),(47,-68,14),(48,-68,11)],.7,'jstand',res=6); s.artbox((44,-64.9,6),(6.6,.08,7.4),{'+y':A['oil1']},'page',None,(0,0,0),0,gloss='art5'); s.lathe((33,-59.8 if 0 else -70.4,0),[(.8,0),(.9,3.2),(4.4,8.0),(4.7,8.0),(1.2,3)],'xred','prop',26) if 0 else None
# ---- the two front wheels, in the bend; more tyres in the corner
wheel((57,-22,4.4),ax='Z'); wheel((58.2,-21,13.1),ax='Z',tilt=(0,0,.4))
for q in range(2): wheel((-150,92,4.4+q*8.7),ax='Z',hub=False,tilt=(0,0,q))
s.lathe((-121,98,0),[(0,.3),(6.4,.3),(7.8,20),(8.4,20),(8.4,21),(7.6,21),(6.2,.8),(0,.8)],'zinc','prop',34); s.lathe((-121,98,21),[(8.6,0),(8.5,.8),(4,3.4),(0,4)],'zinc',None,34); s.tube([(-122.6,98,25),(-122.6,98,26.4),(-119.4,98,26.4),(-119.4,98,25)],.35,'chrome')
# ---- by the way into the house: a mower, a stool, a bucket
def mower(x,y,rz):
    P=Rz(x,y,rz); R=(0,0,rz); s.box(P(0,0,5.4),(24,19,4.4),'xgreen','prop',1.6,R); s.cyl(P(1,0,10),6.4,6,'black','Z','prop',30,.6); s.cyl(P(1,0,13.6),4.6,1.6,'xgreen','Z',None,28,.4); [s.box(P(1+5.6*math.cos(t),5.6*math.sin(t),9.6),(.5,1.6,4),'zinc',None,.1,(0,0,rz+t)) for t in np.linspace(0,6.283,14,endpoint=False)]
    for a,b,q in((9.6,10.6,4.2),(9.6,-10.6,4.2),(-9.6,10.6,5.2),(-9.6,-10.6,5.2)): o=[s.lathe(P(a,b,q),[(q*.6,-1.3),(q*.96,-1.3),(q,-.6),(q,.6),(q*.96,1.3),(q*.6,1.3)],'rubber2','prop',28),s.lathe(P(a,b,q),[(0,-.8),(q*.62,-.8),(q*.62,.8),(0,.8)],'carc',None,24)]; [setattr(w_,'rotation_euler',(math.pi/2,0,rz)) for w_ in o]
    for sg in(1,-1): s.tube([P(-10,sg*7.6,6),P(-22,sg*7.6,22),P(-34,sg*7.6,38)],.6,'chrome',False,None,8)
    s.tube([P(-34,-7.6,38),P(-35,-6.8,39.4),P(-35,6.8,39.4),P(-34,7.6,38)],.8,'black',False,None,8)
mower(112,26,math.pi*.5+.2)
s.cyl((112,-34,24),7,2,'leather2','Z','prop',34,.8); s.cyl((112,-34,22.4),6.2,1.4,'chrome','Z',None,30,.2); [s.tube([(112+4.6*math.cos(t),-34+4.6*math.sin(t),22),(112+8*math.cos(t),-34+8*math.sin(t),0)],.55,'chrome',False,'prop',8) for t in(.785,2.356,3.927,5.498)]; s.tube([(112+6.4*math.cos(t),-34+6.4*math.sin(t),10) for t in np.linspace(0,6.283,30,endpoint=False)],.45,'chrome',True,None,7)
s.lathe((120,-12,0),[(0,.3),(5,.3),(6.4,13),(6.8,13),(6.8,13.7),(6.2,13.6),(4.8,.8),(0,.8)],'xblue','prop',32); s.lathe((120,-12,9.4),[(0,0),(5.9,0)],'water',None,28); s.tube([(121,-10,4),(123.4,-5,30),(125.4,0,52)],.6,'pine',False,'prop',8); [s.tube([(121+q*.3,-10.4,8),(120+q*.9,-12+q*.4,5),(119+q,-13,3)],.4,'cream',res=4) for q in range(-3,4)]
s.cyl((104,58,9),7.6,14,'toolred','Z','prop',34,.6); s.lathe((104,58,16),[(7.8,0),(7.8,2),(6,5),(3,6.4),(0,6.6)],'black','prop',34); [s.lathe((104+7*math.cos(t),58+7*math.sin(t),1.2),[(0,-1.1),(1.1,0),(0,1.1)],'black',None,12) for t in(.6,2.7,4.8)]; s.tube([(104,51,11),(103,45,10),(99,42,3),(92,44,1.2),(88,50,1.2),(84,52,1.2)],1.2,'black',False,None,9)
# garden things against the big door's wall
for q,(y,m) in enumerate(((-101.6,'pine'),(-98,'oak'),(-94.4,'pine'))): s.tube([(x0+3.4,y,0.4),(x0+1.4,y,64)],.62,m,False,'prop',8)
[s.tube([(x0+1.5,-101.6,64),(x0+2.4,-101.6+q*1.5,69),(x0+3.4,-101.6+q*1.7,71)],.2,'cast',res=4) for q in range(-3,4)]; o=s.box((x0+1.8,-98,70),(1.0,8,12),'zinc',None,.4); s.box((x0+1.6,-94.4,66),(1.4,9,2.0),'xred',None,.3); [s.tube([(x0+1.6,-94.4+q*1.1,65),(x0+1.8,-94.4+q*1.3,60)],.18,'saw',res=3) for q in range(-3,4)]
# ---- somebody asleep on the bonnet, where it is warm
M('fur','plain','#d9964f',1,0,16); M('furd','plain','#a8642c',1,0,16); M('furw','plain','#f1e4cf',1,0,16)
def napcat(x,y,z,rz,k=1.,m='fur',m2='furd',m3='furw'):   # a round cat, nose under its tail
    mb=D.metaballs.new('cat'); mb.resolution=mb.render_resolution=.42; mb.threshold=.3; o=D.objects.new('cat',mb); s.s.collection.objects.link(o)
    def e(px,py,pz,sx,sy,sz,q=0): el=mb.elements.new(type='ELLIPSOID'); el.co=(px,py,pz); el.radius=2.; el.size_x,el.size_y,el.size_z=sx,sy,sz; el.rotation=Euler((0,0,q)).to_quaternion()
    for a in np.linspace(.2,4.3,9): e(2.9*math.cos(a),2.5*math.sin(a),2.2+.5*math.sin(a*.7),1.7,1.9,1.7,a)
    e(0,0,1.6,1.9,1.8,1.2); e(-2.6,-1.6,2.6,1.7,1.5,1.7)
    bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); q=D.objects.new('cat',me); s.s.collection.objects.link(q); me.shade_smooth(); T_=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(k,4); W=lambda a,b,c:tuple(T_@Vector((a,b,c)))
    q.matrix_world=T_; bpy.context.view_layer.update(); s.add(q,m,'cloth','near')
    hx,hy,hz=3.6,-2.9,1.9; s.lathe(W(hx,hy,hz),[(1.9*k*math.sin(a),-1.6*k*math.cos(a)) for a in np.linspace(0,math.pi,15)],m,None,26)
    for sg in(1,-1):
        o=s.lathe(W(hx-.5+sg*.95,hy+.25+sg*.55,hz+1.2),[(.62*k,0),(.40*k,.7*k),(0,1.25*k)],m2,None,12); o.rotation_euler=(-.15,sg*.25,rz); s.tube([W(hx+.45+sg*.62-sg*d*.16+.0*c,hy-1.62+abs(sg)*.02+sg*.42+(.30 if sg>0 else .0)-.05,hz+.25-c) for d,c in((-1,.0),(-.4,.16),(.4,.16),(1,.0))],.07*k,'black',res=4) if 0 else None
    F_=lambda a,b:(lambda dx,dy,dz:W(hx+1.92*dx,hy+1.92*dy,hz+1.62*dz))(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))   # a place on the face; it looks along -y+x
    for sg in(1,-1): s.tube([F_(-.95+sg*(.36+d*.15),.22-.10*(1-d*d)) for d in(-1,-.5,0,.5,1)],.075*k,'black',res=4); s.lathe(F_(-.95+sg*.13,-.16),[(.46*k*math.sin(a),-.34*k*math.cos(a)) for a in np.linspace(0,math.pi,9)],m3,None,14)
    s.lathe(F_(-.95,.02),[(.17*k*math.sin(a),-.13*k*math.cos(a)) for a in np.linspace(0,math.pi,7)],'npinkm',None,10)
    P=[W(3.9*math.cos(a)*1.12,3.7*math.sin(a)*1.12,.75) for a in np.linspace(3.5,5.55,9)]; [s.tube(P[i:i+2],(.62-.02*i)*k,m2 if i%2 else m,False,None,10) for i in range(8)]; s.lathe(P[-1],[(.5*k*math.sin(a),-.5*k*math.cos(a)) for a in np.linspace(0,math.pi,9)],m3,None,12)
    for i,a in enumerate((.9,1.5,2.1,2.7)): s.tube([W((2.0+d*2.5)*math.cos(a+.04*d),(1.7+d*2.4)*math.sin(a+.04*d),[4.46,4.42,3.9,2.9][q_]*[1.,1.,1.,1.][q_]*(1.0 if a>1 else .98)) for q_,d in enumerate((.0,.35,.72,1.0))],.30*k,m2,False,None,7)
M('npinkm','plain','#d9807c',.5,0,16); napcat(CX+44,CY-2,CZ+35.4,.5,1.15)
# ---- a canoe under the ceiling
V_=[]; n=26; k=11
for i in range(n): t=i/(n-1)*2-1; w=11*(1-abs(t)**2.2); h=9+4.6*abs(t)**3; V_+=[(20+t*58,34+w*math.cos(a)*(1 if 1 else 0),110-h*math.sin(a)*(1-.35*abs(t)**6)+abs(t)**3*2) for a in np.linspace(0,math.pi,k)]
o=mesh('cn',V_,[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n-1) for j in range(k-1)],None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); s.add(o,'xgreen',None,'far'); [s.tube([(20+q*34,34+sg*9.6,H),(20+q*34,34+sg*9.6,106),(20+q*34,34+sg*5,101.4),(20+q*34,34,100.4)],.5,'tang',res=5) for q in(1,-1) for sg in(1,-1)]
# ---- light
def tubelamp(x,y,L,e,axis='x',z=108.,n=2):
    d=(L,8,2.2) if axis=='x' else (8,L,2.2); s.box((x,y,z+1.6),d,'white',None,.3); [s.tube([(x+(q*L*.4 if axis=='x' else 0),y+(0 if axis=='x' else q*L*.4),z+2),(x+(q*L*.4 if axis=='x' else 0),y+(0 if axis=='x' else q*L*.4),H)],.2,'zinc',res=4) for q in(1,-1)]
    for q in((-2,2) if n==2 else (0,)): glowbox(s,(x,y+q,z) if axis=='x' else (x+q,y,z),(L-3,1.3,1.3) if axis=='x' else (1.3,L-3,1.3),'fluo')
    [s.glow((x+(q*L/3.2 if axis=='x' else 0),y+(0 if axis=='x' else q*L/3.2),z-1),'#dff0ff',3.0,.35) for q in(-1,0,1)]; o=light('AREA',(x,y,z-1.4),e,(.80,.91,1.),L,(x,y,0)); o.data.shape='RECTANGLE'; o.data.size=L if axis=='x' else 6; o.data.size_y=6 if axis=='x' else L; return o
tubelamp(-46,-64,60,105000); tubelamp(66,72,60,84000)
# the lamp under the car: a bulb in a cage on its hook
tx,ty,tz=CX-6,CY+15.4,8.6; s.lathe((tx,ty,tz),[(0,-2.2),(1.5,-1.5),(1.9,0),(1.4,1.4),(.8,2.2)],'warm',None,20,'none'); [s.tube([(tx+.9*math.cos(a),ty+.9*math.sin(a),tz+3),(tx+2.7*math.cos(a),ty+2.7*math.sin(a),tz),(tx+1.6*math.cos(a),ty+1.6*math.sin(a),tz-2.7),(tx,ty,tz-3.1)],.14,'chrome',res=4) for a in np.linspace(0,6.283,7,endpoint=False)]; s.cyl((tx,ty,tz+4.6),1.3,3.6,'tang','Z',None,18,.3); s.tube([(tx,ty,tz+6),(tx,ty,CZ-.2)],.2,'zinc',res=4); s.tube([(tx,ty+.6,tz+6),(tx-2,ty+3,tz+4),(tx-3,ty+7,2),(tx-4,ty+12,.35),(tx-12,ty+24,.35),(tx-8,ty+38,.35),(tx+2,ty+41,.35)],.32,'tang',res=5)
s.glow((tx,ty,tz),'#ffc478',1.8,.9); light('POINT',(tx,ty,tz-.4),15000,(1.,.70,.38),1.4); light('POINT',(CX+34,CY-18,9),5200,(1.,.70,.38),2.)
mo=moon(s,None,(.72,.12,-.66),15.,(.56,.72,1.)); light('AREA',(x0+8,8,WZ),9000,(.5,.66,1.),50,(60,8,0))
light('AREA',(120,-60,100),24000,(.80,.88,1.),50,(120,-60,0)); light('AREA',(-126,40,96),21000,(.72,.84,1.),44,(-126,40,0)); light('AREA',(60,-22,80),15000,(.85,.9,1.),30,(60,-22,0))
# somebody in the house turns the light on: it falls through the pane in the door
hl=light('AREA',(x1-2.4,-81,62),260000,(1.,.84,.58),22,(90,-52,0)); hl2=light('SPOT',(x1-3,-81,64),1500000,(1.,.86,.62),6.,(104,-60,6)); hl2.data.spot_size=1.15; hl2.data.spot_blend=.5; s.hall+=[hl,hl2]; s.meta['door']=[163,40,81]; s.meta['hallwin']=[[x1-1.2,62,81,21.4,29.4,-math.pi/2]]
# ---- the slab was poured in pieces, and it has had its share of oil
M('joint','plain','#3a3b3a',.9,0,16); [s.box((x,0,.012),(.34,2*(y1-1),.02),'joint',None,0) for x in(-92,12,116)]; [s.box((0,y,.012),(2*(x1-1),.34,.02),'joint',None,0) for y in(36,-38)]
def spot_(x,y,r,m,sd,z=.02,sx=1.,sy=1.): n=40; rad=lambda a:r*(1+.13*math.sin(a*2+sd)+.09*math.sin(a*3+sd*2.3)+.05*math.sin(a*7+sd*4)); V_=[(x,y,z)]+[(x+sx*rad(q/n*6.28319)*math.cos(q/n*6.28319),y+sy*rad(q/n*6.28319)*math.sin(q/n*6.28319),z) for q in range(n)]; o=mesh('spot',V_,[(0,q+1,(q+1)%n+1) for q in range(n)],None,False); s.add(o,m,None)
S_=s.meta['mach']['slick']; spot_(S_[0],-S_[1],1,'oil',1.,.05,S_[2]*.70,S_[3]*.72); [spot_(S_[0]+a,-S_[1]+b,r,'oil',a,.05) for a,b,r in((-19,4.4,1.1),(-21.4,2.2,.6),(17.6,-5.2,.9),(19.4,5.0,.5))]
# ---- things to run over
line(s,'can',.075,.10,3,-10.4); line(s,'marble',.705,.735,6,9.6); line(s,'ball',.665,.68,2,-10.2); line(s,'domino',.885,.915,12,10.4); line(s,'cork',.292,.31,4,-8.4); s.prop('ball',84,-6,0,0,c=1); s.prop('can',122,-60,0,0); s.prop('marble',-104,-26,0,0); s.prop('cork',70,8,0,.4)
