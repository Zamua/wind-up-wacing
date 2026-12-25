# The airport at night: the ground moves. Up onto the carousel, through the rubber strips to the belts behind the wall, through the scanner, past the sorter, under the wing, up the loader into the hold and down the yellow slide. 1 unit = 3.5 cm.
from farkit import *
from functools import partial
s=Room('airport',(-225,210,-150,150,118)); rnd=random.Random(16); s.meta['sky']='field'
spot_=partial(spot_,s); limb=partial(limb,s); loft=partial(loft,s)
CX,CS,CN,CR=-112.,-60.,38.,28.; CZ=7.; YB=116.; PX=16.; FC,FR,HZ=(-8.,40.),29.,26.      # the carousel (centre line of its two half circles), how high the belts run; the plane (middle of its body, how thick), the floor of its hold
def on(a,c=CS,r=CR): a=math.radians(a); return (CX+r*math.cos(a),c+r*math.sin(a))
s.course([[(-66,-123,0,17,'tape'),(-100,-123,0,17,'tape'),(-140,-123,0,17,'tape'),(-172,-119,0,16,'tape'),(-194,-105,0,15.5,'tape'),(-203,-86,.05,15.5,'card'),(-201.5,-77,.9,15.5,'card',3),(-194,-66.5,2.9,15,'card',9),(-178,-61.5,5.6,15,'card',8),(-160,-66.5,8.0,15,'card',3),(-147.5,-72,8.5,15,'plate'),(-138,-76,7.0,16,'plate'),(*on(226),CZ,17,'plate'),(*on(248),CZ,17,'plate'),(*on(270),CZ,17,'plate'),(*on(293),CZ,17,'plate'),(*on(315),CZ,17,'plate'),(*on(338),CZ,17,'plate'),(*on(0),CZ,17,'plate'),(-84,-35,CZ,17,'plate'),(-84,-10,CZ,17,'plate'),(-84,15,CZ,17,'plate'),(*on(0,CN),CZ,17,'plate'),(*on(22,CN),CZ,17,'plate'),(*on(45,CN),CZ,17,'plate'),(*on(68,CN),CZ,17,'plate'),(*on(90,CN),CZ,17,'plate'),(-134,66,CZ,17,'belt'),(-150,66,CZ,17,'belt'),(-180,66,CZ,17,'belt'),(-197.7,73.3,CZ,17,'belt'),(-205,91,CZ,17,'belt'),(-197.7,108.7,CZ,17,'belt'),(-180,116,CZ,18,'belt'),(-158,116,CZ,24,'belt'),(-110,116,CZ,24,'belt'),(-62,116,CZ,24,'belt'),(-46,116,CZ,17,'belt'),(-20,116,CZ,17,'belt'),(8,116,CZ,17,'belt'),(30,116,CZ,17,'belt'),(46,116,CZ,15.5,'card'),(62,116,3.6,15.5,'card'),(80,116.5,.3,16,'card'),(86,117,0,17,'tape'),(104,118,0,17,'tape'),(124,117,0,16,'tape'),(143,109,0,15,'tape'),(150,94,0,13.5,'tape'),(150,88,.12,13,'belt'),(150,78,2.6,13,'belt'),(150,54,11.4,13,'belt'),(150,34,18.9,13,'belt'),(150,20,24.2,13,'belt'),(150,14,HZ,13,'ttape'),(148,6,HZ,13,'ttape'),(138,-5,HZ,13,'ttape'),(124,-8.5,HZ,13,'ttape'),(106,-8.5,HZ,13,'ttape'),(92,-12,HZ,13,'ttape'),(82.5,-22,HZ,13,'ttape'),(80,-35,HZ,12.5,'plastic'),(80,-41,25.4,12.5,'plastic'),(80,-50,22.4,12.5,'plastic'),(80,-62,16.6,12.5,'plastic'),(80,-74,10.6,12.5,'plastic'),(80,-86,5.0,13,'plastic'),(79,-97,1.6,14,'plastic',4),(74,-108,.3,15,'plastic',4),(67,-115,0,16,'tape'),(52,-121.5,0,17,'tape'),(30,-123,0,17,'tape'),(0,-123,0,17,'tape'),(-34,-123,0,17,'tape')]])
x0,x1,y0,y1,H=s.B; WX,WY,WB=-8.,15.,40.      # the glass wall, the wall behind the carousel, the east wall of the back room
sheet_of('airport'); A=s.ART
M('terr','marble','#d9d4c8',.16,0,70,'#a9a498'); M('conc','stone','#8f938f',.8,0,60,'#6d706c'); M('tarmac','plaster','#3a3f47',.34,0,52,'#2b2f35'); M('beltm','rubber','#26282d',.7,0,9,'#24262a'); M('railm','paint','#5f7480',.42,.2,24); M('steelb','plain','#aab2ba',.30,1,16); M('panelg','paint','#c9ccc8',.5,0,30); M('panelw','wood','#b98a5a',.42,0,34,'#9a7048'); M('cement','plaster','#8a9094',.9,0,60); M('skin','plain','#eceae2',.20,.0,16); M('skinr','plain','#c23a22',.22,0,16); M('skiny','plain','#f0a92e',.24,0,16); M('alu','plain','#b9bfc6',.26,.9,16); M('liner','paint','#b9c2b4',.7,0,30); M('slidey','fabric','#f2bb1c',.55,0,14,'#e0a818'); M('safety','paint','#e8641c',.45,0,16); M('seatb','fabric','#2c4a78',.9,0,9); M('siding','paint','#6b7c88',.6,.2,24); M('gum','rubber','#1b1c1f',.8,0,8); M('dark','paint','#1d2127',.6,0,20); M('cone','paint','#f0581c',.5,0,16); M('white2','paint','#e9e7df',.5,0,24)
M('scrd','plain','#05080c',.25,0,16); M('haz_','plain','#f0b21c',.5,0,16)
lamp(s,'tubew','#fff0d2',7,7); lamp(s,'tubeg','#d8ffe6',5,5); lamp(s,'flood','#eaf2ff',14,14); lamp(s,'amber','#ffa52c',9,9); lamp(s,'blueb','#3f6cff',8,8); lamp(s,'redb','#ff3020',9,9); lamp(s,'greenb','#38ff80',7,7); lamp(s,'cabinw','#ffdca0',2.6,2.2)
B_=lambda c,d,m,col='prop',bev=.2,rz=0,lm='near':s.box(c,d,m,col,bev,(0,0,rz),lm)
# ---- the course: belts, the ring of the carousel, the ramps
s.build('slidey'); s.startline()
def ring_path(n=26):
    q=[on(a) for a in np.linspace(180,360,n+1)]; q+=[(CX+CR,y) for y in np.linspace(CS,CN,15)[1:-1]]; q+=[on(a,CN) for a in np.linspace(0,180,n+1)]; q+=[(CX-CR,y) for y in np.linspace(CN,CS,15)[1:-1]]; return q
RP=np.array(ring_path()); RN=np.array([(math.cos(a),math.sin(a)) for a in ([math.radians(q) for q in np.linspace(180,360,27)]+[0]*13+[math.radians(q) for q in np.linspace(0,180,27)]+[math.pi]*13)])
def ringsweep(prof,m,col,lm='near',keep=None):
    n=len(RP); k=len(prof); V_=[(RP[i][0]+RN[i][0]*a,RP[i][1]+RN[i][1]*a,z) for i in range(n) for a,z in prof]; F=[]
    for i in range(n):
        if keep and not keep(i): continue
        j=(i+1)%n; F+=[(i*k+q,j*k+q,j*k+q+1,i*k+q+1)[::-1] for q in range(k-1)]
    o=mesh('rs',V_,F,None,True); 
    if hasattr(o.data,'shade_smooth_by_angle'): o.data.shade_smooth_by_angle(angle=.6)
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context='VERTS'); bm.to_mesh(o.data); bm.free(); return s.add(o,m,col,lm)
out=lambda i:not(CN-1<=RP[i][1] and 93<=math.degrees(math.atan2(RP[i][1]-CN,RP[i][0]-CX))<147 or RP[i][1]<CS and 188<math.degrees(math.atan2(RP[i][1]-CS,RP[i][0]-CX))%360<219)       # the rim is open where the belt leaves and where the road comes in
ringsweep([(-9.2,CZ),(9.2,CZ)][::-1],None,'belt','phys'); ringsweep([(-9.2,CZ-.9),(9.2,CZ-.9)],'beltm',None)
ringsweep([(9.0,CZ-1),(9.0,CZ+.55),(9.3,CZ+.8),(10.0,CZ+.8),(10.5,CZ+.4),(10.5,CZ-1.2),(10.1,CZ-1.6),(10.1,1.4),(9.5,1.2),(9.5,0)],'steelb','prop',keep=out)
ringsweep([(-18,CZ+6.4),(-13.6,CZ+5.6),(-10.6,CZ+1.2),(-10.0,CZ+.8),(-9.3,CZ+.8),(-9.0,CZ+.55),(-9.0,CZ-1)],'railm','prop')
V_=[(RP[i][0]-RN[i][0]*17.9,RP[i][1]-RN[i][1]*17.9,CZ+6.4) for i in range(len(RP))]; o=mesh('isl',V_,[tuple(range(len(V_)))],None,False); s.add(o,'railm','prop')
def belt(idx,m='beltm',legs=True,rail=1.25):
    s.sweep(idx,lambda w:[(-w/2,0),(w/2,0),(w/2,-1.3),(-w/2,-1.3)],m,'belt')
    for sd in(1,-1): s.sweep(idx,lambda w:[(sd*(w/2)-.02*sd,-1.8),(sd*(w/2)-.02*sd,rail),(sd*(w/2+1.1),rail),(sd*(w/2+1.1),-2.6)][::sd],'railm','prop')
    if legs:
        for q in range(10,len(idx)-6,26):
            i=idx[q]; p,r_=s.P[i],s.R[i]; w=s.Wd[i]/2+.55; rz=math.atan2(r_[1],r_[0])
            if p[2]<4: continue
            for sd in(1,-1): B_((p[0]+r_[0]*w*sd,p[1]+r_[1]*w*sd,(p[2]-1.8)/2),(1.3,1.3,p[2]-1.8),'railm','prop',.15,rz); B_((p[0]+r_[0]*w*sd,p[1]+r_[1]*w*sd,.25),(2.6,2.6,.5),'railm',None,.1,rz)
            B_((p[0],p[1],2.4),(2*w,.7,.8),'railm',None,.1,rz)
sg_=s.segs(('belt',)); long_=[i for i in sg_[0] if s.P[i][0]<-149.5 or s.P[i][1]>90]; LOAD=sg_[1]; belt(long_); belt(LOAD,legs=False,rail=1.5)
for sd in(1,-1):          # its rails open wide at the foot
    i=LOAD[0]; p,r_,t_=s.P[i],s.R[i],s.T[i]; w=s.Wd[i]/2+.6; q=lambda u,v,z:tuple(np.array(p)+r_*sd*(w+v)-t_*u+np.array([0,0,z])); limb([q(-3,0,.95),q(1.5,.25,.85),q(5,1.7,.8),q(8,3.8,.8)],[.8,.8,.8,.8],'skiny',10,3,col='prop')
# the first piece of the belt, cut round along the carousel
ys=np.linspace(57.5,74.5,18); cut=lambda y:CX-math.sqrt((CR+10.5)**2-(y-CN)**2); V_=[]; F=[]
for y in ys: V_+=[(min(cut(y),CX) if y<CN+CR+10.4 else CX,y,CZ),(-149,y,CZ)]
F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(ys)-1)]; o=mesh('bA',V_,F,None,False); s.add(o,'beltm',None); s.box((-128,66,CZ-.65),(43,17,1.3),None,'belt',0,lm='phys')
B_(((CX-149)/2,75.07,CZ-.3),(37.5,1.1,3.1),'railm'); B_(((cut(57)-149)/2,56.93,CZ-.3),(149+cut(57),1.1,3.1),'railm'); limb([(-146,56.95,CZ+.95),(-141,56.8,CZ+.95),(-136.5,56.0,CZ+.95)],[.75,.75,.75],'skiny',10,3,col='prop'); s.cyl((-136.5,56.0,CZ+.9),1.15,1.5,'skiny','Z','prop',14)
# ---- floors
Q=lambda a,b,c,d,m,n=10,lm='floor':s.sheet(*np.meshgrid(np.linspace(a,b,n),np.linspace(c,d,n),indexing='ij'),np.zeros((n,n)),m,None,lm)
Q(x0,WX,y0,WY,'terr',16); Q(x0,WB,WY,y1,'conc',16); Q(WX,x1,y0,WY,'tarmac',16); Q(WB,x1,WY,y1,'tarmac',14)
for a,b,c,d in((x1,322,-322,322),(WB+1.5,x1,y1,322),(WX,x1,-322,y0),(-322,WB+1.5,y1+3,322)): Q(a,b,c,d,'tarmac',6,'far')      # numbers in the packed room end at 327
s.box(((x0+WX)/2,(y0+WY)/2,-1.5),(WX-x0,WY-y0,3),None,'tile',0,lm='phys'); s.box(((x0+WB)/2,(WY+y1)/2,-1.5),(WB-x0,y1-WY,3),None,'tile',0,lm='phys'); s.box(((WX+x1)/2,(y0+WY)/2,-1.5),(x1-WX,WY-y0,3),None,'wood',0,lm='phys'); s.box(((WB+x1)/2,(WY+y1)/2,-1.5),(x1-WB,y1-WY,3),None,'wood',0,lm='phys')
# ---- walls with holes: ax 0 runs along y, 1 along x. (u0,u1,z0,z1) are the holes, faces: material on the low and the high side
def wall(ax,at,a0,a1,holes,lo,hi,top=H,th=3.):
    u=a0
    def put(u0,u1,z0,z1):
        if u1-u0<.05 or z1-z0<.05: return
        for m,off in((lo,-th/4),(hi,th/4)):
            if m: c=(at+off,(u0+u1)/2,(z0+z1)/2); d=(th/2,u1-u0,z1-z0); s.box(c if ax==0 else (c[1],c[0],c[2]),d if ax==0 else (d[1],d[0],d[2]),m,'prop',0,lm='far')
    for p,q,za,zb in sorted(holes): put(u,p,0,top); put(p,q,0,za); put(p,q,zb,top); u=q
    put(u,a1,0,top)
wall(0,x0-1.5,y0-3,y1+3,[],None,'cement'); wall(1,y0-1.5,x0-3,WX,[],None,'panelg'); wall(1,y1+1.5,x0-3,WB+1.5,[(-173,-159,15,30)],None,'cement')
HW=[(CX-CR-10.6,CX-CR+10.6,0,24),(CX+CR-10.6,CX+CR+10.6,0,24)]; wall(1,WY,x0,WX-1.5,HW,'panelg','cement'); wall(1,WY,WX-1.5,WB+1.5,[],'siding','cement'); wall(0,WB,WY+1.5,y1,[(50,74,0,24),(105.5,126.5,0,24)],'cement','siding')
# ---- shapes this place needs
def rev(c,ax,prof,m,n=24,col=None,lm='near',scale=(1,1)):     # turned on a lathe that lies along x or y (or stands): prof is (how far along, how thick)
    P=np.array([[(a,r*math.cos(t)*scale[0],r*math.sin(t)*scale[1]) for t in np.linspace(0,2*math.pi,n,endpoint=False)] for a,r in prof]); P=P if ax=='x' else P[...,[1,0,2]] if ax=='y' else P[...,[1,2,0]]
    k=len(prof); V_=(P+np.array(c)).reshape(-1,3); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j)[::(-1 if ax!='x' else 1)] for i in range(k-1) for j in range(n)]
    o=mesh('rv',[tuple(q) for q in V_],[f[::-1] for f in F] if ax=='x' else F,None,True); 
    ir={'x':0,'y':1,'z':2}[ax]; rad=lambda p:(np.array(p.center)-np.array(c))*np.array([q!=ir for q in range(3)]); big=max(o.data.polygons,key=lambda p:np.linalg.norm(rad(p)))      # the widest part looks outwards
    if np.dot(rad(big),np.array(big.normal))<0: o.data.flip_normals()
    if hasattr(o.data,'shade_smooth_by_angle'): o.data.shade_smooth_by_angle(angle=.7)
    return s.add(o,m,col,lm)
def pic(P,k,m='pa',lm='near'): return quad(s,P,m,lm,A[k])
def face(c,w,h,rz,k,m='pa',tilt=0.,lm='near'):      # a picture hanging in the air, seen from the side rz points to (0: +x)
    C,S_=math.cos(rz),math.sin(rz); q=lambda a,b:(c[0]-S_*a-C*math.sin(tilt)*b,c[1]+C*a-S_*math.sin(tilt)*b,c[2]+math.cos(tilt)*b); return pic([q(-w/2,-h/2),q(w/2,-h/2),q(w/2,h/2),q(-w/2,h/2)],k,m,lm)
def signbox(c,w,h,rz,k,m='pl',t=1.6,back=True): s.box(c,(t,w+.8,h+.8),'dark','prop',.2,(0,0,rz)); d=(t/2+.06); C,S_=math.cos(rz),math.sin(rz); face((c[0]+C*d,c[1]+S_*d,c[2]),w,h,rz,k,m); back and face((c[0]-C*d,c[1]-S_*d,c[2]),w,h,rz+math.pi,k,m)
CASE=['#b3312a','#2a6fa8','#2f8a5e','#e0a024','#6a4a9a','#2c2f36','#d87aa0','#7a4a2a']
for k_,c_ in enumerate(CASE): M(f'cs{k_}','plastic' if k_!=7 else 'paint',c_,.34 if k_!=7 else .6,0,14)
def case_(x,y,z,d,rz,k,st=None,col='prop',lm='near'):       # a suitcase lying (flat) or standing: d along, across, high
    C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,z+c); l,w,h=d; m=f'cs{k%8}'; s.box(P(0,0,h/2),d,m,col,.8,(0,0,rz),lm); L=max(l,w,h)
    if k%8!=7: [s.box(P(e*l,0,h/2),(l*.05,w+.3,h+.3),m,None,.12,(0,0,rz),lm) for e in(-.30,-.1,.1,.30)]
    else: [s.box(P(e*l,0,h/2),(l*.09,w+.3,h+.3),'mwood',None,.12,(0,0,rz),lm) for e in(-.27,.27)]
    s.box(P(0,0,h/2),(l+.24,w+.24,.36) if h<=w else (l+.24,.36,h+.24),'dark',None,.05,(0,0,rz),lm)
    if h<=w: s.tube([P(-l*.13,w/2,h/2),P(-l*.13,w/2+1.1,h/2),P(l*.13,w/2+1.1,h/2),P(l*.13,w/2,h/2)],.28,'dark',False,None,5,lm); [s.box(P(e*l*.42,-w/2-.3,q*h),(1.1,1.0,.9),'gum',None,.2,(0,0,rz),lm) for e in(-1,1) for q in(.2,.8)]
    else: s.tube([P(-l*.13,0,h),P(-l*.13,0,h+1.1),P(l*.13,0,h+1.1),P(l*.13,0,h)],.28,'dark',False,None,5,lm)
    if st is not None and lm!='phys':
        q=min(l,w)*.42 if h<=w else min(l,h)*.42; e=.22
        if h<=w: o_=pic([P(l*.2-q/2,-q/2,h+e),P(l*.2+q/2,-q/2,h+e),P(l*.2+q/2,q/2,h+e),P(l*.2-q/2,q/2,h+e)],f'st{st%6}')
        else: [pic([P(-g*q/2-l*.12,-g*(w/2+e),h*.5-q/2),P(g*q/2-l*.12,-g*(w/2+e),h*.5-q/2),P(g*q/2-l*.12,-g*(w/2+e),h*.5+q/2),P(-g*q/2-l*.12,-g*(w/2+e),h*.5+q/2)],f'st{st%6}') for g in(1,-1)]
def crate(x,y,z,d,rz,k,h=None): s.artbox((x,y,z+(h or d*.76)/2),(d,d,h or d*.76),{q:A[f'crate{k%3}'] for q in('+x','-x','+y','-y')},'card','paper',(0,0,rz),.1,gloss='pa')
def ladder_(a,b,c): pass
# ---- the terminal: ceilings, the glass wall, the big board
for a,b,c,d,m in((x0,WX+3,y0,WY,'panelg'),(x0,WB+3,WY,y1,'cement')): s.box(((a+b)/2,(c+d)/2,H+1),(b-a,d-c,2),m,None,0,lm='far')
for x in range(-205,-10,39):
    for y in(-128,-84,-40): s.box((x,y,H-.5),(20,5,1.2),'steelb',None,.2); lit=(x//39+y//44)%2==0; s.box((x,y,H-1.2),(18.6,3.8,.3),'tubew' if lit else 'panelg',None,0,lm='none' if lit else 'far'); lit and light('AREA',(x,y,H-2.5),26000,(1.,.86,.66),14,(x,y,0))
for x in range(-200,40,48): s.box((x,(WY+y1)/2,H-3),(3,y1-WY,6),'railm',None,.3)
[s.box(((x0+WB)/2,y,H-12),(WB-x0,7,7),'alu',None,.6) for y in(48,)]; [rev((x0,y,H-9),'x',[(0,3.2),(WB-x0,3.2)],'railm',14) for y in(94,140)]; [s.box((x,48,H-6),(1,1,9),'dark',None,0) for x in range(-190,40,46)]
DY=(-136.5,-109.5)
for y in [y0+1]+[y for y in np.arange(y0+20,WY-4,19.2) if not DY[0]-4<y<DY[1]+4]+[DY[0]-1,DY[1]+1]: s.box((WX,y,H/2),(2.4,1.8,H),'railm','prop',.2)
for z in(30,60,90,H-1): s.box((WX,(y0+WY)/2,z),(2.0,WY-y0,1.6),'railm','prop' if z<40 else None,.2)
s.box((WX,(y0+DY[0])/2,1.2),(2.0,DY[0]-y0,2.4),'railm','prop',.2); s.box((WX,(DY[1]+WY)/2,1.2),(2.0,WY-DY[1],2.4),'railm','prop',.2); s.box((WX,(y0+DY[0])/2,16),(.5,DY[0]-y0,30),None,'prop',0,lm='phys'); s.box((WX,(DY[1]+WY)/2,16),(.5,WY-DY[1],30),None,'prop',0,lm='phys')
s.box((WX+1,-123,31),(6,30,5),'steelb','prop',.4); signbox((WX-3.6,-123,38.5),32,11.4,math.pi,'gate'); s.box((WX+3,(y0+WY)/2,H+2),(9,WY-y0+4,9),'siding',None,.4)
s.box((x0+1.2,-104,64),(2.4,78,44),'dark','prop',.4); face((x0+2.5,-104,64),75,39.4,0,'board','ps')
for x,k in((-190,'po2'),(-150,'po0'),(-46,'po3')): s.box((x,y0+.7,52),(31.4,1.4,43),'alu','prop',.3); face((x,y0+1.5,52),29.6,41,math.pi/2,k)
s.box((-28,WY-2.2,52),(31.4,1.4,43),'alu','prop',.3); face((-28,WY-3,52),29.6,41,-math.pi/2,'po1')
# check-in along the south wall
for k in range(3):
    x=-112+k*30-8; s.box((x,-143,15),(22,8,30),'panelw','prop',.4); s.box((x,-143,30.6),(24,9.6,1.6),'steelb','prop',.3); s.box((x+5,-143,34.8),(7,1,6),'dark',None,.2); s.cyl((x+5,-143,31.8),.6,2,'dark','Z',None,10); s.box((x,-138.9,4),(22.2,.4,3),'steelb',None,.1); signbox((x,-144,56),20,7,math.pi/2,('claim3','lost','nothing')[0] if False else 'toapron',back=False); [s.cyl((x+q*8,-144,(60+H)/2),.25,H-60,'dark','Z',None,8,0) for q in(1,-1)]
# the carousel: what stands in its middle, the big sign, the screen that says what lands
s.cyl((CX,-46,CZ+20),1.6,28,'steelb','Z','prop',18); signbox((CX,-46,CZ+38),27,17,-math.pi/2,'claim3',t=3); s.box((CX,-62,CZ+8),(9,9,3.2),'dark','prop',.5); [s.lathe((CX,-30,CZ+6.2),[(0,0),(6,0),(6.6,5),(6,5.2),(5.6,4),(0,4)],'terra','prop',24)]
for k in range(13): a=k*2.4; q=9+3*(k%3); limb([(CX,-30,CZ+10),(CX+math.cos(a)*q*.4,-30+math.sin(a)*q*.4,CZ+18+k%4),(CX+math.cos(a)*q,-30+math.sin(a)*q,CZ+15+(k*5)%7)],[(.5,.3),(1.9,.24),(.3,.12)],'leaf' if k%2 else 'leafd',6,4)
signbox((CX,WY-1.4,44),62,10.6,-math.pi/2,'claim',back=False); s.box((CX+1,WY-3,63),(30,3,18),'dark','prop',.5); face((CX+1,WY-4.6,63),28,15.3,-math.pi/2,'caro','ps')
for sg in(1,-1): x=CX+sg*CR; [s.box((x+q*10.9,WY,12.2),(1.4,5.4,24.4),'skiny','prop',.2) for q in(1,-1)]; s.box((x,WY,24.8),(23.2,5.4,1.8),'skiny','prop',.2)
# seats in rows, back to back, and one who has been waiting for a while
def bench(x,y,n,rz):
    C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,c); w=13.
    s.box(P(0,0,9.4),(n*w,2,1.4),'steelb','prop',.3,(0,0,rz)); [(s.box(P(e*(n*w/2-6),0,4.6),(1.6,1.6,9),'steelb','prop',.2,(0,0,rz)),s.box(P(e*(n*w/2-6),0,.5),(2.2,20,1),'steelb','prop',.3,(0,0,rz))) for e in(-1,1)]
    for f in(1,-1):
        for i in range(n): a=(i-(n-1)/2)*w; s.box(P(a,f*7,11.4),(11.8,11.5,2),'seatb','prop',.8,(f*.06,0,rz)); s.box(P(a,f*1.7,19.6),(11.8,1.8,14.5),'seatb','prop',.8,(-f*.14,0,rz))
        for i in range(n+1): a=(i-n/2)*w; s.box(P(a,f*6.6,15.6),(.9,9,.9),'dark',None,.25,(0,0,rz)); s.box(P(a,f*3,12.6),(.8,.8,6),'dark',None,.1,(0,0,rz))
bench(-40,-60,4,0); bench(-40,-18,4,0); plush(s,-46.5,-68.4,12.3,1.35,'pl3','pl6',-math.pi/2-.2,'bear'); limb([(-49.6+.0,-69.4,23.2),(-47.0,-71.6,23.0),(-43.8,-69.8,23.2)],[1.0,1.2,1.0],'cs0',10,5); case_(-60,-74,0,(10,5.4,15),.5,3,1); case_(-24,-74,0,(12,6,17),-.3,4,2); case_(-66,-8,0,(11,5.6,15.5),1.2,1,4)
# machines and a map along the wall
for x in(-56.5,): s.box((x,WY-9,26),(27,17,52),'cs1','prop',.6); face((x,WY-17.6,27),25,47,-math.pi/2,'vend','ps')
s.box((-30,-98,17),(20,2.4,34),'dark','prop',.6); face((-30,-99.4,22),17.6,12.6,-math.pi/2,'map','pl'); face((-30,-96.6,22),17.6,12.6,math.pi/2,'map','pl'); s.box((-30,-98,.6),(24,9,1.2),'steelb','prop',.4)
def bin_(x,y): s.lathe((x,y,0),[(0,0),(5,0),(5.4,1),(5.4,21),(4.8,23.5),(3.2,24),(3.2,21),(0,21)],'steelb','prop',22)
bin_(-14,-104); bin_(-36,8); bin_(-214,-60)
# lost + found: a desk in the corner and everything nobody has come back for
s.box((-196,-8,14.5),(46,8,29),'panelw','prop',.4); s.box((-196,-8,29.6),(48,10,1.6),'cs1','prop',.3); signbox((-196,WY-1.2,62),44,10.2,-math.pi/2,'lost',back=False)
for x,z,h in((-214,0,40),(-180,0,40)): pass
s.box((-196,WY-5,21),(50,9,1),'panelw','prop',.2); s.box((-196,WY-5,39),(50,9,1),'panelw','prop',.2); [s.box((x,WY-5,24),(1,9.4,48),'panelw','prop',.2) for x in(-221,-196,-171)]
case_(-211,WY-5,21.5,(12,6,9),.1,2,3); case_(-186,WY-5,21.5,(13,6,8),-.1,0,5); ball(s,(-204,WY-5,43.2),3.7,'ball3',n=22); s.lathe((-190,WY-5,39.5),[(0,0),(4,0),(4,.7),(2.6,.8),(2.5,5),(0,5)],'mwood',None,24); s.lathe((-178,WY-5,39.5),[(0,0),(1.8,0),(1.8,.4),(.4,.8),(.4,8),(6,9.5),(6.2,10),(.4,10.4),(0,12)],'cs0',None,18); limb([(-213,WY-6,40.5),(-216,WY-5,43),(-214,WY-4,46)],[1.4,1.1,.7],'clothw' if 'clothw' in MATS else 'cream',8,4)
gablecat(s,-204,-7.4,30.4,-math.pi/2,scale=1.05)
def trolley(x,y,rz,load=()):
    C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,c); s.box(P(0,0,4.2),(24,13,1),'steelb','prop',.3,(0,0,rz)); [s.tube([P(-12,b,4),P(-13,b,20),P(-15.5,b,25)],.6,'steelb',False,'prop') for b in(-6,6)]; s.tube([P(-15.5,-7,25),P(-15.5,7,25)],.9,'cs0',False,'prop'); s.box(P(-13,0,13),(.6,12,7),'cs1','prop',.2,(0,0,rz)); [rev(P(a,b,1.7),'y',[(-.6,0),(-.6,1.5),(-.3,1.7),(.3,1.7),(.6,1.5),(.6,0)],'gum',14) for a,b in((9,-5),(9,5),(-9,-5),(-9,5))]
    z=4.7
    for d,k,st in load: case_(*P(0,0,0)[:2],z,d,rz+.05*k,k,st); z+=d[2]+.1
trolley(-196,-141,.12,(((18,11.5,6.4),5,1),((15,10,5.4),3,0))); trolley(-160,-40,.35,(((17,11,6),6,4),)); trolley(-206,-34,-1.2)
s.box((-145.6,-79.2,3.3),(9,9,6.8),'cardb' if 'cardb' in MATS else 'card','paper',.2,(0,0,-.41))      # the rim is round and the road's end is straight: without this a slow car on the right puts its nose into the gap
# what holds up the road to the carousel: suitcases, of course
for i,(xy,w) in enumerate((((-201.5,-75),0),((-188.5,-64.3),1),((-172,-62.2),2),((-157,-67.3),3))):
    i_=s.near(*xy); z=s.P[i_][2]-.75-abs(s.R[i_][2])*7.6-abs(s.T[i_][2])*4.2; z-=1.5*(i>1); d=(15,10,max(1.4,z if i<2 else z/2)); rz=math.atan2(s.T[i_][1],s.T[i_][0])+math.pi/2; b=.06
    if z<1.6: continue
    if i==1: s.box((*s.P[i_][:2],z/2),(15,9,z),'pine','prop',.1,(0,0,rz)); continue
    case_(*s.P[i_][:2],0,d,rz,(2,4,0,1)[i]); i>=2 and case_(*s.P[i_][:2],z/2,d,rz+b,(2,4,3,6)[i])
s.artbox((-218,-108,14.4),(.8,14,24),{'+x':A['wet']},'duck','prop',(0,-.16,0),.1,gloss='pa'); s.box((-221.4,-108,13),(.8,14,24),'duck','prop',.1,(0,.13,0))
# ---- behind the wall: legs and rails, the scanner, the sorter, pipes and a pile of everything
XT=(-36.,-6.); xm=(XT[0]+XT[1])/2; xl=XT[1]-XT[0]
for y,sg in((YB+13,1),(YB-13,-1)): s.box((xm,y+sg*0,12.5),(xl,6,25),'white2','prop',.8); s.box((xm,y+sg*3.1,9),(xl*.9,.5,13),'railm',None,.1); s.box((xm,y-sg*3.05,9.5),(xl-1,.3,8),'steelb',None,0)
s.box((xm,YB,24),(xl+3,32,8),'white2','prop',1.2); s.box((xm,YB,19.8),(xl-1,20,.4),'steelb',None,0)
for x in(XT[0]-.4,XT[1]+.4): s.box((x,YB,20.6),(2.6,22,3.4),'skiny','prop',.3); [s.box((x,YB+q*10.6,13),(2.6,1.6,14),'skiny','prop',.2) for q in(1,-1)]
face((XT[0]-1.95,YB,25.8),12,5.4,math.pi,'xray'); [(s.lathe((x,YB+q*12,28),[(0,0),(1.5,0),(1.5,.5),(1.1,.6),(1.1,2.0),(.7,2.6),(0,2.8)],'amber',None,14,'none')) for x in(XT[0]+3,XT[1]-3) for q in(1,-1)]
SCR=(XT[0]-.5,YB,38.6,31.,16.4); s.box((SCR[0]+2.2,YB,SCR[2]),(3.6,SCR[3]+3,SCR[4]+3),'dark','prop',.6); s.box((SCR[0]+.36,YB,SCR[2]),(.2,SCR[3],SCR[4]),'scrd',None,0); [s.box((SCR[0]+3,YB+q*9,28.6),(1.6,1.6,5),'dark',None,.1) for q in(1,-1)]
s.box((-20,YB-26,9),(17,9,18),'railm','prop',.6); s.box((-20,YB-27,22),(12,1.2,8),'dark','prop',.3,(.12,0,0)); s.lathe((-20,YB-40,0),[(0,0),(5,0),(5,.8),(.9,1.6),(.9,11),(5.4,12),(5.6,13.4),(0,13.6)],'seatb','prop',22)
# where suitcases leave the belt: a hood with rubber strips and a slide down into a cage
HX=(PX-8,PX+8); hy=YB-9.6
for x in HX: s.box((x,hy-6,11),(1.2,12,22),'skiny','prop',.2)
s.box((PX,hy-6,21.6),(17.4,12.4,1.4),'skiny','prop',.2); s.box((PX,hy-12.2,11),(17.4,.8,22),'railm','prop',.1); s.box((PX,hy+.3,11),(16,.4,8.6),None,'prop',0,lm='phys'); s.box((PX,hy-6,6),(15,12,.8),'steelb',None,.1,(.34,0,0))
s.box((PX,YB+16.4,12),(16,8,16),'railm','prop',.6); s.box((PX,YB+16.4,2),(12,6,4.4),'railm','prop',.3); [s.cyl((PX+q*4,YB+11.6,CZ+2.6),.8,5,'steelb','Y',None,12,.1) for q in(1,-1)]; s.box((PX,YB+9.1,CZ+1.6),(17,1.4,.6),'haz_',None,0)
# the chute the suitcases come down
s.box((-166,140.6,14.4),(13,23.4,.8),'steelb','prop',.1,(.568,0,0)); [s.box((-166+q*6.6,140.6,16.0),(.8,23.4,3.6),'skiny','prop',.1,(.568,0,0)) for q in(1,-1)]; [s.box((-166+q*5,143,8.4),(1.4,1.4,13+q*0),'railm','prop',.1) for q in(1,-1)]; s.box((-166,y1+14,22),(18,26,20),'dark',None,0)
s.box((-166,y1-.6,31.2),(17,1.6,2.4),'skiny',None,.2); [s.box((-166+q*7.8,y1-.6,22.5),(1.6,1.6,16),'skiny',None,.2) for q in(1,-1)]
signbox((-120,y1-1.2,34),36,9.4,-math.pi/2,'staff',back=False); signbox((-70,y1-1.2,34),34,8.6,-math.pi/2,'oversize',back=False); signbox((WB-1.2,116,33),36,9,math.pi,'toapron',back=False)
# very large bags: a case for a double bass, a trunk, one enormous suitcase
case_(-84,138,0,(36,11,27),.06,1,0); case_(-52,139,0,(21,9,29),-.1,7,2); limb([(-30,140,2),(-30,140,10),(-30,140.4,20),(-30,141,27),(-30,141.4,38),(-30,141.6,47)],[(10,4.6),(11.5,5),(7,4.4),(8.4,4.4),(3,2.6),(3.6,2.4)],'dark',18,5,up=(0,1,0),col='prop'); [s.box((-30+q*10,136.5,14+a),(1.4,1,2),'brassd',None,.2) for q in(1,-1) for a in(-6,6)]
crate(-120,139.6,0,20,.15,1); crate(-122,140.2,15.2,14,-.2,2); crate(-143,140,0,15,.3,0)
# a cage of things that missed their flight, in the middle of the loop
CG=(-176,-118,80,103)
for i,(x,y,z,d,rz,k,st) in enumerate(((-168,92,0,(16,10,6),.2,0,1),(-168,92,6.1,(14,9,5.4),-.3,1,2),(-167,92.4,11.6,(13,9,5),.5,3,3),(-150,90,0,(17,11,6.4),1.3,4,4),(-150,90,6.5,(14,9.6,5.6),1.0,2,0),(-134,94,0,(15,10,6),-.5,5,5),(-133,85,0,(12,6,16),.8,6,1),(-120,91,0,(16,10.6,6.2),.1,7,2),(-120,91,6.3,(13,9,5),.4,0,None),(-158,84,0,(11,5.6,15),-.4,3,4))): case_(x,y,z,d,rz,k,st)
crate(-140,88,0,11,.4,0); [s.lathe((x,y,0),[(0,0),(1.6,0),(1.6,.5),(.5,1),(.5,20),(0,20.4)],'skiny','prop',12) for x,y in((CG[0],CG[2]),(CG[1],CG[2]),(CG[0],CG[3]),(CG[1],CG[3]))]
[s.tube([(CG[0],y,z),(CG[1],y,z)],.35,'skiny',False,None,5) for y in(CG[2],CG[3]) for z in(8,18)]; [s.tube([(x,CG[2],z),(x,CG[3],z)],.35,'skiny',False,None,5) for x in(CG[0],CG[1]) for z in(8,18)]
# the wall at the bend: the way on, lockers, waistcoats on their hooks, a clock, pipes
signbox((x0+1.4,62,33),42,15,0,'gate',back=False); signbox((x0+1.4,27,27),20,26.8,0,'card',back=False)
for k,y in enumerate(np.arange(106,144,9.2)):
    m=('machine','cs1','machine','cs0','machine')[k]; s.box((x0+4.2,y,16.4),(8.4,8.8,31),m,'prop',.35); s.box((x0+8.6,y,16.8),(.5,7.8,28.6),m,None,.2); [s.box((x0+9,y,26+q*1.5),(.3,5,.5),'dark',None,0) for q in range(3)]; s.box((x0+9.2,y+2.6,15),(.7,.8,2.6),'steelb',None,.2)
case_(x0+4.4,115.4,31.9,(12,7,5),1.5,2,1); crate(x0+4.6,138,31.9,8.4,.1,2)
for y,m in((85.6,'duck'),(92,'cone'),(98.4,'duck')):
    s.box((x0+.5,y,27.4),(1,2.2,1.4),'steelb',None,.2); limb([(x0+1.7,y,11.4),(x0+1.9,y,15),(x0+1.8,y,20),(x0+1.7,y,24.4),(x0+1.4,y,26.4)],[(3.0,.8),(2.9,1.1),(3.0,1.2),(2.7,1.0),(1.1,.6)],m,16,4,up=(1,0,0),col=None); s.box((x0+3.0,y,17.6),(.3,.35,12),'dark',None,0); s.box((x0+2.7,y,24.4),(.9,2.0,2.0),'dark',None,.4,(math.pi/4,0,0)); [s.box((x0+2.1,y,z),(1.9,6.0,1.1),'white2',None,.3) for z in(14.2,17.6)]
rev((x0+.2,62,52),'x',[(0,0),(0,8.4),(1.6,8.4),(1.6,7.6),(1.2,7.5),(1.2,0)],'dark',36); rev((x0+1.5,62,52),'x',[(0,0),(0,7.5),(.12,7.5),(.12,0)],'white2',36); [s.box((x0+1.9,62+math.sin(b)*l/2,52+math.cos(b)*l/2),(.3,.8,l),'dark',None,0,(-b,0,0)) for b,l in((math.radians(4),4.6),(math.radians(48),6.6))]; [s.box((x0+1.75,62+6.4*math.sin(b),52+6.4*math.cos(b)),(.2,.5,1.4),'dark',None,0,(-b,0,0)) for b in np.linspace(0,2*math.pi,12,endpoint=False)]
[s.tube([(x0+2.4,WY+2,z),(x0+2.4,y1-1,z)],r,m,False,None,10) for z,r,m in((66,1.7,'cs0'),(71,1.1,'steelb'))]; s.tube([(x0+2.4,39.8,66),(x0+2.4,39.8,0)],1.3,'cs0',False,None,10); rev((x0+4.4,39.8,14),'x',[(0,0),(0,3.2),(.7,3.2),(.7,0)],'cs3',16)
# the room where the tug drives in, a switchboard, lamps
s.box((25,WY+1.5+2.5+44-1.6,13),(29,1.6,26),'white2','prop',.1); s.box((25,75.6,13),(29,1.6,26),'white2','prop',.1); s.box((11,62,13),(1.6,28.6,26),'white2','prop',.1); s.box((24.6,62,26.4),(30,30.4,1),'white2','prop',.2); signbox((9.8,62,17),22,5.8,math.pi,'staff',back=False)
s.box((-51,WY+4.2,24),(38,5.4,44),'machine','prop',.5); [s.box((-51+a*11,WY+7.1,z),(8.4,.5,9),'railm',None,.2) for a in(-1,0,1) for z in(14,26)]; [s.lathe((-64+a*4.4,WY+7.2,38),[(0,0),(.9,0),(.9,.9),(0,1.1)],('greenb','amber','redb')[a%3],None,12,'none') for a in range(7)]
for x,y in((-190,140),(-100,140),(-10,140),(-150,30),(-30,28)): s.box((x,(y1-1.8) if y>100 else WY+3.4,70),(20,3,3),'steelb',None,.3); s.box((x,(y1-2.2) if y>100 else WY+3.8,68.2),(18,1.6,.8),'tubew',None,0,lm='none')
for x in(-180,-120,-60,0): s.box((x,116,66),(22,4,2),'steelb',None,.3); s.box((x,116,64.8),(20.6,2.6,.3),'tubew',None,0,lm='none'); [s.cyl((x+q*8,116,(67+H)/2),.22,H-67,'dark','Z',None,6,0) for q in(1,-1)]
for y0_,y1_ in((105.5,126.5),(50,74)): [s.box((WB,y,12.5),(6,1.6,25),'skiny','prop',.2) for y in(y0_-.4,y1_+.4)]; s.box((WB,(y0_+y1_)/2,25),(6,y1_-y0_+2.4,2),'skiny','prop',.2)
# ---- the plane: a round body with two doors cut in, a hold to drive through, wings, engines, a tail with a key on it
PY=FC[0]; PF=[(14,2.0,35.),(16,6,35.2),(20,11,35.8),(26,16.5,36.8),(34,22,38.2),(44,26.5,39.5),(56,29,40),(69,29,40),(91,29,40),(110,29,40),(125,29,40),(139,29,40),(161,29,40),(172,28.4,40.4),(186,24.5,42.5),(200,18,45.5),(214,11,49),(226,5,51.5),(232,1.2,52.5)]
def fus(x,deg,off=0):
    r=np.interp(x,[p[0] for p in PF],[p[1] for p in PF])+off; c=np.interp(x,[p[0] for p in PF],[p[2] for p in PF]); a=math.radians(deg); return (x,PY+r*math.sin(a),c-r*math.cos(a))
DOORS=[(139,161,1),(69,91,-1)]; TH0,TH1=57.7,106.
half=[0,16,32,45,TH0,73,90,TH1,112,126,140,154,168]; RW=half+[180]+[360-a for a in half[1:]][::-1]
def cutout(xa,xb,d0,d1): 
    m=(d0+d1)/2; sd=1 if m<180 else -1; lo,hi=(m if sd>0 else 360-m),0; return any(abs(xa-a)<.1 and abs(xb-b)<.1 and sd==q for a,b,q in DOORS) and TH0<lo<TH1
def skin(rows,m,xs,off=0,flip=False,col=None,extra=None):
    V_=[];F=[]
    for a,b in zip(xs[:-1],xs[1:]):
        for d0,d1 in rows:
            if cutout(a,b,d0,d1): continue
            i=len(V_); V_+=[fus(a,d0,off),fus(b,d0,off),fus(b,d1,off),fus(a,d1,off)]; F.append((i,i+1,i+2,i+3) if flip else (i+3,i+2,i+1,i))
    o=mesh('fu',V_,F,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.01); bm.to_mesh(o.data); bm.free(); n=o.data.polygons[0].normal; c=o.data.polygons[0].center; 
    if ((n[1]*(c[1]-PY)+n[2]*(c[2]-40))<0)!=flip: o.data.flip_normals()
    for p in o.data.polygons: p.use_smooth=True
    return s.add(o,m,col)
RP2=list(zip(RW,RW[1:]+[360])); mid=lambda d:(d[0]+d[1])/2; md=lambda d:mid(d) if mid(d)<180 else 360-mid(d); XS=[p[0] for p in PF]
skin([d for d in RP2 if md(d)<30],'alu',XS,0,col='prop'); skin([d for d in RP2 if TH1<md(d)<112],'skinr',XS,0); skin([d for d in RP2 if 30<md(d)<TH1 or md(d)>112],'skin',XS,0,col='prop')
IN=[60,69,91,110,125,139,161,172]; skin([(TH0,73),(73,90),(90,TH1),(TH1,112)]+[(248,360-TH1),(360-TH1,270),(270,287),(287,360-TH0)],'liner',IN,-1.6,True,'prop')
for a,b,sd in DOORS:       # the edges of the doors, seen from both sides
    q=lambda x,d,off:fus(x,d if sd>0 else 360-d,off); V_=[];F=[]
    for x in(a,b):
        for d0,d1 in((TH0,73),(73,90),(90,TH1)): i=len(V_); V_+=[q(x,d0,.25),q(x,d1,.25),q(x,d1,-1.9),q(x,d0,-1.9)]; F+=[(i,i+1,i+2,i+3) if (x==a)==(sd>0) else (i+3,i+2,i+1,i)]
    i=len(V_); V_+=[q(a,TH1,.25),q(b,TH1,.25),q(b,TH1,-1.9),q(a,TH1,-1.9)]; F+=[(i,i+1,i+2,i+3) if sd>0 else (i+3,i+2,i+1,i)]; o=mesh('jb',V_,F,None,False); s.add(o,'skiny','prop')
    [s.tube([q(x,d,.3) for d in np.linspace(TH0,TH1,9)],.45,'skiny',False,None,6) for x in(a,b)]; s.tube([q(a,TH1,.3),q(b,TH1,.3)],.45,'skiny',False,None,6)
    h=q((a+b)/2,TH1,.9); w_=b-a-1.4; an=.62; s.box((h[0],h[1]+sd*math.cos(an)*11,h[2]+math.sin(an)*11),(w_,22,1.0),'skin','prop',.4,(sd*an,0,0)); s.box((h[0],h[1]+sd*(math.cos(an)*11+math.sin(an)*.6),h[2]+math.sin(an)*11-math.cos(an)*.6),(w_-3,19,.4),'liner',None,.2,(sd*an,0,0)); [s.tube([(h[0]+e*w_*.44,h[1]-sd*.6,h[2]-5),(h[0]+e*w_*.44,h[1]+sd*10,h[2]+6.2)],.35,'steelb',False,None,6) for e in(1,-1)]
M('holdf','plaster','#7d868d',.72,0,40,'#6d757b'); hy0,hy1=PY-23.4,PY+23.4; s.box((115.2,(hy0+14.2)/2,HZ-1),(109.4,14.2-hy0,2),'holdf','prop',0); [s.box(((a+b)/2,(14.2+hy1)/2,HZ-1),(b-a,hy1-14.2,2),'holdf','prop',0) for a,b in((60.5,142),(158,169.9))]; s.box((80,PY-26.2,HZ-.9),(21.6,7.4,1.6),'holdf','prop',0)
s.box((116,PY,50.6),(112,52,1),'liner','prop',0); [rev((x,PY,40),'x',[(-.5,0),(-.5,27.2),(.5,27.2),(.5,0)],'liner',36,'prop') for x in(60,170.4)]
for x in(74,100,118,134,166): 
    for sd in(1,-1):
        if any(a-1<x<b+1 and q==sd for a,b,q in DOORS): continue
        s.tube([fus(x,d if sd>0 else 360-d,-1.9) for d in np.linspace(60,111,8)],.7,'steelb',False,None,6)
for x in(86,116,146): s.box((x,PY,49.6),(12,3,1),'steelb',None,.2); s.box((x,PY,49.0),(11,2,.3),'tubew',None,0,lm='none')
# what flies along: freight behind nets
hold=[(66,3,(13,9,11),.05,'c',0),(68,-9,(9,6,14),1.4,2,1),(100,7,(17,10,7),.1,0,1),(100,7.2,(15,9,6),-.1,3,2),(118,8,(16,10,7),-.05,4,0),(118,7.6,(12,8,5.4),.2,1,3),(131,10,(9,5,12),.9,6,4),(120,-27,(18,8,8),.05,5,5),(140,-25,(15,9,7),.12,7,2),(140,-25,(13,8,5),-.2,2,None),(163,-22,(12,12,12),0,'c',1),(164,-4,(9,15,7),0,1,2),(164,-3,(8,12,5),.1,3,0)]; zt={}
for x,y,d,rz,k,st in hold:
    q=(round(x/6),round(y/6)); z=zt.get(q,HZ+.02)
    if k=='c': s.artbox((x,y,z+d[2]/2),d,{q_:A[f'crate{st%3}'] for q_ in('+x','-x','+y','-y')},'card','paper',(0,0,rz),.1,gloss='pa')
    else: case_(x,y,z,d,rz,k,st)
    zt[q]=z+d[2]+.12
def net(xa,xb,y,za,zb,n=7): 
    for k in range(n+1): x=xa+(xb-xa)*k/n; s.tube([(x,y+.6*math.sin(k*2.1),zb),(x,y-1.2+.5*math.sin(k*1.7),(za+zb)/2),(x,y+.4,za)],.16,'tang',False,None,4)
    for k in range(5): z=za+(zb-za)*(k+.5)/5; s.tube([(xa,y,z),((xa+xb)/2,y-1.0,z-.4),(xb,y,z)],.16,'tang',False,None,4)
net(93,136,1.2,HZ,HZ+22);
gablecat(s,163,-14,HZ,math.pi*.8,scale=.92)
for sd in(1,-1):          # windows, the name, the cockpit
    dg=(lambda d:d) if sd>0 else (lambda d:360-d)
    for k,x in enumerate(np.arange(50,180,7.4)): P=[fus(x-1.5,dg(118),.14),fus(x+1.5,dg(118),.14),fus(x+1.5,dg(127.5),.14),fus(x-1.5,dg(127.5),.14)]; quad(s,P if sd<0 else [P[1],P[0],P[3],P[2]],'cabinw' if (k*7+sd)%5 else 'dark','none' if (k*7+sd)%5 else 'near')
    xa,xb=(60,118) if sd>0 else (96,154); r=A['livery']
    for d0,d1 in((131,140),(140,151)): P=[fus(xa,dg(d0),.3),fus(xb,dg(d0),.3),fus(xb,dg(d1),.3),fus(xa,dg(d1),.3)]; quad(s,P if sd<0 else [P[1],P[0],P[3],P[2]],'pg','near',(r[0],r[1]+r[3]*(d0-131)/20,r[2],r[3]*(d1-d0)/20))      # bent with the hull
    for xa,xb,d0,d1 in((33.5,39,118,136),(27.5,32.7,118,140),(21.5,26.8,122,146)): P=[fus(xa,dg(d0),.2),fus(xb,dg(d0),.2),fus(xb+1.0,dg(d1),.2),fus(xa+2.2,dg(d1),.2)]; quad(s,P if sd<0 else [P[1],P[0],P[3],P[2]],'black')
    [s.tube([fus(x,dg(a),.25) for a in np.linspace(116,150,6)],.3,'alu',False,None,5) for x in(33.1,)]
    # wing and engine
    af=lambda xa,xb,y,z,th:[(xa+(xb-xa)*u,y,z+th*v) for u,v in((0,0),(.03,.30),(.12,.52),(.30,.62),(.55,.46),(.8,.2),(1,.02),(1,-.02),(.8,-.10),(.55,-.24),(.30,-.34),(.12,-.30),(.03,-.18))]; W_=lambda e:PY+sd*e
    loft([af(90,137,W_(20),25.5,9),af(97,139,W_(38),27,7.4),af(116,146,W_(92),30.5,5),af(133,151,W_(140),34,2.6),af(139,151,W_(148),36,1.4)],'skin',col='prop'); limb([(140,W_(145),35.6),(146,W_(149),38),(153,W_(151),46)],[(4,1),(3,.8),(1.4,.4)],'skinr',10,5,up=(0,1,0)); s.lathe((138.6,W_(147),35.6),[(0,-.8),(.8,0),(0,.8)],'greenb' if sd>0 else 'redb',None,12,'none')
    ey=PY+sd*82; ez=18.6; nac=[(118,3.2),(121,5.8),(112,8.2),(100,9.0),(95.4,8.6),(94,7.8),(95,7.0),(99,6.9),(101,6.9)]; rev((0,ey,ez),'x',nac[1:],'skinr',30,'prop'); rev((0,ey,ez),'x',[(101.2,6.95),(101,2.2)],'dark',30); rev((0,ey,ez),'x',[(96.4,0),(97.2,1.0),(99.4,2.0),(101.3,2.3)][::-1],'skiny',18); rev((0,ey,ez),'x',[(127,.2),(121,3.6),(116,4.6)][::-1],'alu',20)
    for k in range(16): a=k*math.pi/8; c,q=math.cos(a),math.sin(a); quad(s,[(99.6,ey+c*2.1-q*.5,ez+q*2.1+c*.5),(100.6,ey+c*2.1+q*.5,ez+q*2.1-c*.5),(100.6,ey+c*6.8+q*1.1,ez+q*6.8-c*1.1),(99.4,ey+c*6.8-q*1.1,ez+q*6.8+c*1.1)],'steelb')
    loft([[(x,ey+dy,z) for x,z in((98,26.6),(126,27.4),(122,31.5),(108,31.0))] for dy in(-1,1)],'skin',smoothed=False)
    # the gear, the tailplane
    gx,gy=120,PY+sd*13; s.cyl((gx,gy,10),1.2,18,'steelb','Z','prop',14); s.cyl((gx,gy,4.6),.8,9,'steelb','Y',None,12); [rev((gx,gy+q*3.4,4.6),'y',[(-1.5,0),(-1.5,1.6),(-1.6,2.4),(-1.5,4.2),(-.8,4.6),(.8,4.6),(1.5,4.2),(1.6,2.4),(1.5,1.6),(1.5,0)],'gum',24,'prop') for q in(1,-1)]
    loft([af(196,222,PY+sd*8,52,4),af(214,230,PY+sd*46,56,1.6)],'skin')
s.cyl((38,PY,10),1.1,16,'steelb','Z','prop',14); [rev((38,PY+q*2,3.6),'y',[(-1.1,0),(-1.2,1.8),(-1.1,3.2),(-.6,3.6),(.6,3.6),(1.1,3.2),(1.2,1.8),(1.1,0)],'gum',22,'prop') for q in(1,-1)]
fin=lambda xa,xb,z,th:[(xa+(xb-xa)*u,PY+th*v,z) for u,v in((0,0),(.1,.6),(.35,1),(.7,.6),(1,.05),(1,-.05),(.7,-.6),(.35,-1),(.1,-.6))]; loft([fin(176,226,58,2.4),fin(190,229,72,2.2),fin(208,236,104,1.4),fin(212,237,108,1.0)],'skinr')
for sd in(1,-1): P=[(196,PY+sd*2.35,70),(226,PY+sd*1.9,70),(231,PY+sd*1.75,99),(209,PY+sd*1.75,99)]; pic(P if sd<0 else [P[1],P[0],P[3],P[2]],'tail','pg')
s.lathe((130,PY,69),[(1.2,-.2),(1.2,.4),(.7,1.6),(0,1.8)],'redb',None,14,'none')
# the slide: two fat tubes of air and what lies between
SL=[i for i in range(len(s.P)) if s.St[i]=='plastic']
for sd in(1,-1):
    P_=[s.P[i]+s.R[i]*sd*(s.Wd[i]/2+1.5)+s.U[i]*.5 for i in SL[3:-3:4]]; limb([tuple(p) for p in P_],[1.55]*len(P_),'slidey',12,2,col='prop'); P_=[s.P[i]+s.R[i]*sd*(s.Wd[i]/2-.6)-s.U[i]*2.1 for i in SL[8:-14:5]]; limb([tuple(p) for p in P_],[1.7]*len(P_),'slidey',12,2)
for i in SL[12:-22:7]: p=s.P[i]-s.U[i]*2.1; r_=s.R[i]*(s.Wd[i]/2-1); limb([tuple(p-r_),tuple(p),tuple(p+r_)],[1.35]*3,'slidey',10,3)
# ---- the loader: a little truck that carries the belt
for sd in(1,-1):
    s.box((150+sd*7.2,52,4.4),(1.8,60,2.6),'skiny','prop',.4); [rev((150+sd*8.6,y,3.0),'x',[(-1.1,0),(-1.2,1.4),(-1.1,2.7),(-.6,3),(.6,3),(1.1,2.7),(1.2,1.4),(1.1,0)],'gum',22,'prop') for y in(76,32)]
    s.tube([(150+sd*6.4,44,5),(150+sd*6.4,26,19.6)],.9,'steelb',False,None,10); s.tube([(150+sd*6.4,58,5),(150+sd*6.4,48,11.4)],.8,'steelb',False,None,10); s.tube([(150+sd*8.4,q_*1.,.0+z_+4.6) for q_,z_ in((84,1.6),(54,11.4),(22,23.4))],.4,'skiny',False,None,6); [s.tube([(150+sd*8.0,y,z),(150+sd*8.4,y,z+4.7)],.3,'skiny',False,None,5) for y,z in((82,1.8),(68,6.2),(54,11.4),(38,17.4),(24,22.6))]
s.box((150,30,4.4),(14,8,2.2),'skiny','prop',.4); s.box((162.6,64,8.4),(7,12,9),'skiny','prop',.8); s.box((162.6,59,15.6),(6.4,1.6,7),'seatb','prop',.5); s.tube([(162.6,69,12.6),(162.6,67,16)],.4,'dark',False,None,6); s.tube([(162.6+1.9*math.cos(a),66.8+.6*math.sin(a),16.2+1.9*math.sin(a)) for a in np.linspace(0,2*math.pi,14,endpoint=False)],.3,'dark',True,None,5); s.lathe((165,69,13),[(0,0),(.9,0),(.9,1.6),(0,2.2)],'amber',None,12,'none')
# ---- the apron: lines, cones, lights on masts, a fuel truck, containers, the shed the tug comes from
strip(s,[(4,PY),(34,PY)],1.4,'skiny',.03,'floor'); strip(s,[(38,PY-7),(38,PY+7)],1.2,'skiny',.035,'floor'); strip(s,[(WB+6,WY+14),(WB+6,48)],1,'tapew',.03,'floor'); strip(s,[(100,-104),(196,-104),(204,-96),(204,20)],1.2,'skinr',.03,'floor'); strip(s,[(20,-100),(20,-40),(34,-26)],1.2,'tapew',.03,'floor')
for e in(80.5,95.5): strip(s,[(e,146),(e,131)],.8,'skiny',.03,'floor'); strip(s,[(e if e<90 else e,105),(e,98)],.8,'skiny',.03,'floor')
for x,y in((62,-104),(95,-116),(88,-126),(38,-106.5),(108,98),(138,126),(170,104),(172,84),(134,80)): s.lathe((x,y,0),[(0,.9),(2.3,.9),(2.4,.0)][::-1],'cone','prop',16); s.lathe((x,y,0),[(1.7,.9),(1.25,2.8)],'cone','prop',18); s.lathe((x,y,0),[(1.25,2.8),(.95,4.2)],'white2',None,18); s.lathe((x,y,0),[(.95,4.2),(.45,6.4),(0,6.5)],'cone',None,18)
def mast(x,y,h,to):
    s.cyl((x,y,h/2),1.3,h,'steelb','Z','prop',14,.1,1.0); s.cyl((x,y,1),3,2,'cement','Z','prop',20); d=np.array(to,float)-np.array([x,y]); d/=np.linalg.norm(d); rz=math.atan2(d[1],d[0]); s.box((x+d[0]*1.6,y+d[1]*1.6,h),(1.6,17,1.6),'steelb',None,.2,(0,0,rz))
    for q in(-6,0,6): c=(x+d[0]*3.4-d[1]*q,y+d[1]*3.4+d[0]*q,h+.6); s.box(c,(3.6,4.6,4.2),'dark',None,.4,(0,.55,rz)); s.box((c[0]+d[0]*1.75,c[1]+d[1]*1.75,c[2]-1.05),(.3,3.8,3.4),'flood',None,0,(0,.55,rz),'none')
    spot_((x+d[0]*6,y+d[1]*6,h-1),190000,(.90,.95,1.),(*to,0),1.5,.7,3)
mast(58,143,88,(96,96)); mast(204,136,88,(150,90)); mast(203,-60,88,(130,-70)); mast(26,-98,84,(70,-104))
def shed():
    x,y=88,146.6; s.box((x-13.6,y+.6,14),(11.2,2.4,28),'siding','prop',.2); s.box((x+13.6,y+.6,14),(11.2,2.4,28),'siding','prop',.2); s.box((x,y+.6,24),(16.1,2.4,8),'siding','prop',.1); s.box((x,y+21,28.6),(40,43,1.4),'railm','prop',.2); [s.box((x+q*19.4,y+21,14),(1,41,28),'siding','prop',0) for q in(1,-1)]; [s.box((x+q*8.6,y+21,10),(.6,40,20),'dark',None,0) for q in(1,-1)]; s.box((x,y+41,14),(38,1,28),'siding','prop',0); s.box((x,y+40,10),(17,.6,20),'dark',None,0); s.box((x,y+21,20.4),(17.6,40,.6),'dark',None,0); [s.box((x+q*8.6,y-.9,10),(1.2,1.2,20),'skiny','prop',.2) for q in(1,-1)]; s.box((x,y-.9,20.4),(18.4,1.2,1.4),'skiny','prop',.2); s.box((x,y-1.4,24.8),(9,.8,.9),'tubew',None,0,lm='none'); signbox((x,y-1.4,30.6),30,6.4,-math.pi/2,'staff',back=False); s.box((x,y+20,.02-1.5),(38,43,3),None,'wood',0,lm='phys')
shed()
for a,b in((104,206),): [s.box(((a+(b-a)*(k+.5)/6),148.6,7),((b-a)/6-.6,1.4,14),'siding','prop',.2,(.12,0,0)) for k in range(6)]
s.box((102,-147.6,4),(214,1.2,8),'siding','prop',.2); s.box((208.4,10,4),(1.2,276,8),'siding','prop',.2); s.box((49,148.6,7),(16,1.4,14),'siding','prop',.2)
def truck(x,y,rz):
    C,S_=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*S_,y+a*S_+b*C,c); R=(0,0,rz); s.box(P(0,0,4.6),(46,9,2),'dark','prop',.3,R); o=rev((0,0,0),'x',[(-15.6,0),(-15.4,4.6),(-14.4,5.8),(14.4,5.8),(15.4,4.6),(15.6,0)],'white2',26,None,scale=(1.1,.95)); o.location=P(-6,0,11.4); o.rotation_euler=R; s.box(P(-6,0,10.4),(31,11,11),None,'prop',0,R,lm='phys'); [s.box(P(e,0,11.4),(.8,12.9,11.3),'skinr',None,1,R) for e in(-16,-6,4)]
    s.box(P(17,0,10.4),(11,11,11),'skinr','prop',1.4,R); s.box(P(22.3,0,12.6),(.6,9.4,4.6),'black',None,.2,R); [s.box(P(17.6,q*5.5,12.6),(6,.4,4.2),'black',None,.2,R) for q in(1,-1)]; [s.cyl(P(22.6,q*3.6,7.4),.8,.3,'cabinw','X',None,12,0,lm='none',rot=None) if abs(rz)<.01 else None for q in(1,-1)]
    for a in(17,-4,-15): [setattr(w_:=rev((0,0,0),'y',[(-1.2,0),(-1.3,1.6),(-1.2,3),(-.6,3.4),(.6,3.4),(1.2,3),(1.3,1.6),(1.2,0)],'gum',22),'location',P(a,q*5,3.4)) or setattr(w_,'rotation_euler',R) for q in(1,-1)]
truck(188,112,-1.35)
for x,y,rz,k in((52,136,0,1),(184,60,1.57,3),(186,38,1.4,5)): s.box((x,y,9.6),(17,15,15),f'cs{k}' if k!=5 else 'alu','prop',.6,(0,0,rz)); s.box((x,y,1.4),(20,16,1.2),'steelb','prop',.2,(0,0,rz)); [s.box((x+q*7*math.cos(rz),y+q*7*math.sin(rz),.5),(2,14,1),'gum',None,.2,(0,0,rz)) for q in(1,-1)]
s.box((WX+7,-60,9),(9,20,18),'skiny','prop',.8); s.box((WX+11.7,-60,10),(.4,16,9),'dark',None,.1)
s.box((158,-128,2.2),(24,3,4.4),'dark','prop',.2); face((158,-126.3,6.6),30,7.8,math.pi/2,'taxi','pl'); s.box((158,-127.4,6.6),(31,1.6,8.6),'dark','prop',.2)
neontext(s,'WIND-UP FIELD','Righteous-Regular',(WX+2.4,-70,46),17,'+x','amber',.42)
# far off: the runway with its lights, a tower, the sky
def dots(P,m,d=1.2): 
    V_=[];F=[]
    for x,y,z in P: i=len(V_); V_+=[(x+a*d,y+b*d,z+c*d) for a,b,c in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1.2),(0,0,-1.2))]; F+=[(i+a,i+b,i+4) for a,b in((0,1),(1,2),(2,3),(3,0))]
    s.add(mesh('dt',V_,F,None,False),m,None,'none')
dots([(x,y,1.2) for x in range(-300,322,31) for y in(262,304)],'flood'); dots([(x,y,1) for x in range(130,320,27) for y in(188,212)]+[(x,y,1) for y in range(-140,190,27) for x in(240,262)]+[(x,-190,1) for x in range(20,260,30)],'blueb',.9); dots([(318,264+k*6,1.4) for k in range(7)],'redb',1.4)
TX_,TY_=294.,176.; s.lathe((TX_,TY_,0),[(9,0),(8,10),(6.4,60),(6.6,84),(13,92),(13.6,94)],'cement',None,20,'far'); s.lathe((TX_,TY_,94),[(13.4,0),(15.6,9)],'cabinw',None,20,'none'); s.lathe((TX_,TY_,103),[(16.6,0),(16.6,1.6),(6,4.4),(0,4.8)],'railm',None,20,'far'); s.cyl((TX_,TY_,118),.5,22,'steelb','Z',None,8,0,lm='far'); dots([(TX_,TY_,130)],'redb',1.6)
n=48; a_=np.linspace(0,2*np.pi,n,endpoint=False); e_=np.linspace(-.25,math.pi/2,14); P=np.array([[(325*math.cos(q)*math.cos(u),325*math.sin(q)*math.cos(u),312*math.sin(u)) for q in a_] for u in e_]); v,f=grid(P,True); o=mesh('dome',v,[g[::-1] for g in f],None,True); m=emis('night','#223a68',.30); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#3b5a92',rough=1,metal=0,scale=60,avg='#223a68',emit=.5); s.bm['nightsky']=m; o.visible_shadow=False; o.visible_diffuse=False; s.add(o,'nightsky',None,'none')
# what the machines know (game coordinates)
def meta_():
    way=[(-166,151,22,-90),(-166,130,8.4,-90),(-160,122.6,CZ,0),(-150,122.2,CZ,0),(-66,122.2,CZ,0),(-46,YB,CZ,0),(PX,YB,CZ,0),(PX,104,CZ,0),(PX,97,3.0,0)]
    tug=[(88,166),(88,92),(86.5,83),(82,75),(75,69),(66,66.5),(56,66),(22,66)]
    s.meta['mach']=dict(k='airport',ring=dict(c=CX,s=-CS,n=-CN,r=CR,w=9.2,y=CZ,v=11.,**{'in':4.4},bags=[(.04,0,0),(.21,3,.10),(.40,1,-.08),(.58,2,.06),(.79,4,-.10)]),arcs=[dict(c=[-180,-91],r=25,w=9.2,v=-12.)],
        belts=[[-128,CZ,-66,-180,CZ,-66,9,12.],[-180,CZ,-122.3,-60,CZ,-122.3,6.2,15.],[-180,CZ,-109.9,-60,CZ,-109.9,6.2,-6.],[-60,CZ,-YB,43,CZ,-YB,9.5,15.],[150,.12,-88,150,24.2,-20,6.8,11.]],
        sizes=[[12.5,4.8,8.2],[11,4.4,7.4],[13.5,5.6,6.6],[10,5.6,8.4],[12,4.0,8.0]],bags=dict(v=15.,gap=39.,way=[[x,z,-y,round(math.radians(a),4)] for x,y,z,a in way]),
        push=dict(x=PX,y=CZ,z=-YB,w=13,z0=-126.2,go=7.4),tug=dict(x=88,z=-118,v=17.,per=12.5,cars=[[0,9.5,6.4,6.4],[14.5,13,8,7.4],[30.5,13,8,7.4]],way=[[x,0,-y,0] for x,y in tug]))
    s.meta['mach']['push']['z']=-YB
    s.meta['strips']=[dict(p=[CX-CR,-WY],ax='z',w=20.,top=23.6,low=CZ+.9),dict(p=[CX+CR,-WY],ax='z',w=20.,top=23.6,low=CZ+.9),dict(p=[WB,-116],ax='x',w=20.6,top=23.8,low=CZ+.7),dict(p=[XT[0]-.4,-YB],ax='x',w=19.6,top=18.8,low=CZ+.7),dict(p=[XT[1]+.4,-YB],ax='x',w=19.6,top=18.8,low=CZ+.7),dict(p=[WB,-62],ax='x',w=23.,top=23.8,low=.8),dict(p=[PX,-hy],ax='z',w=14.4,top=20.8,low=CZ+.5)]
    s.meta['screen']=dict(p=[SCR[0]+.2,SCR[2],-YB],w=SCR[3],h=SCR[4],x=[XT[0]-4,XT[1]+4],art={k:[round(q,5) for q in A[k]] for k in('xcar','xbag0','xbag1','xbag2','xbag3','xbag4')})
meta_()
# ---- night: lamps behind the wall, in the hold and over the signs; the moon on the apron. The big light of the hall is what somebody switches on
for x in(-180,-120,-60,0): light('AREA',(x,116,64),30000,(.90,1.,.84),16,(x,116,0))
for x,y in((-190,y1-4),(-100,y1-4),(-10,y1-4),(-150,WY+6),(-30,WY+6)): light('AREA',(x,y,67),11000,(.92,1.,.86),12,(x,y+(-20 if y>100 else 20),0))
for x in(86,116,146): light('POINT',(x,PY,47.4),2600,(1.,.86,.62),1.5,(0,0,0))
light('AREA',(90,20,300),420000,(.50,.64,1.),150,(90,-10,0)); spot_((x0+30,-104,100),90000,(1.,.9,.7),(x0,-104,60),1.1,.8,4); spot_((CX,-50,H-4),60000,(1.,.84,.6),(CX,-40,0),.8,.8,3)
light('AREA',(-50,WY-22,40),7000,(.7,.85,1.),14,(-50,WY-9,20)); light('POINT',(88,140,17),5000,(1.,.86,.62),1.5,(0,0,0)); light('POINT',(25,62,20),2600,(1.,.9,.7),1.5,(0,0,0)); light('AREA',(TX_,TY_-30,110),60000,(1.,.8,.5),20,(TX_,TY_,40))
hl=[light('AREA',(x,y,H-3),150000,(1.,.92,.78),60,(x,y,0)) for x in(-170,-60) for y in(-110,-30)]; s.hall+=hl; s.meta['door']=[-60,10,-(WY-2)]
for x,y,z in((58,143,88),(204,136,88),(203,-60,88),(26,-98,84)): s.glow((x,y,z+1),'#dfeaff',5.5,1.)
for x in(XT[0]+3,XT[1]-3): [s.glow((x,YB+q*12,29.4),'#ffa52c',1.3,.8) for q in(1,-1)]
s.glow((165,69,14),'#ffa52c',1.3,.8); s.glow((130,PY,70),'#ff3020',1.6,.9); s.glow((138.6,PY+147,35.6),'#38ff80',1.4,.9); s.glow((138.6,PY-147,35.6),'#ff3020',1.4,.9); s.glow((TX_,TY_,130),'#ff3020',4,1.)
line(s,'coin',.012,.05,5,10.2); line(s,'domino',.945,.975,9,-10.2); line(s,'ball',.075,.09,3,-9.8,c=1); line(s,'block',.655,.672,3,10.4)
s.meta.update(title='The airport',far=760,moonDir=[.2,-1,.15],zs=[1.4,5,9,14,20,31,46,75],key=[92.5,3,-151.2])
if __name__=='__main__': main(s,(-60,-60,40),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
