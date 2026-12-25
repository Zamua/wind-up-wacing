# THE GARAGE: a workbench with a plank up to it, an old car on stands, a jack that somebody never stops cranking, and oil.
from mapkit import *
s=Room('garage',(-165,165,-105,105,118)); s.bg.inputs[1].default_value=.05; A=s.ART; A.update(json.load(open('/home/user/race/game/bake/art5.json'))); r=s.rng; x0,x1,y0,y1,H=s.B
M('conc','plaster','#7a7a75',.80,0,90,'#73736f',surf='tile',ns=.16); M('gwall','plaster','#93a79b',.92,0,44,'#7f9187'); M('gwalld','paint','#3f5a50',.6,0,24); M('ply','wood','#e3bd86',.72,0,34,'#c39a62'); M('road','wood','#dcb67e',.75,0,60,'#bd945c'); M('card','wood','#b88950',.75,0,40,'#a07440'); M('bench','wood','#b98a55',.62,0,40,'#92683a'); M('benchd','wood','#7d5a38',.7,0,34,'#604226'); M('peg','paint','#d9c49a',.8,0,24); M('toolred','plain','#c4281e',.30,.15,16); M('toolredd','plain','#8f1b14',.34,.15,16); M('cast','plaster','#4c5a60',.7,.3,18); M('zinc','plain','#a3abb0',.42,1,16); M('doorw','paint','#dcd8cb',.55,0,24); M('rubber2','rubber','#26272b',.8,0,10,'#1d1e22'); M('under','plaster','#2b2a29',.8,.2,20); M('rust','plaster','#7a4a30',.85,.2,16); M('carp','plain','#4fa39a',.20,.1,16); M('carc','plain','#efe6cf',.20,.05,16); M('cglass','plain','#1a262c',.05,.2,16); M('drywall','plaster','#c9c6bb',.95,0,40); M('jar','plain','#b9ccd0',.08,.1,16); M('jstand','plain','#e0a81e',.4,.1,16); M('saw','plaster','#d9b57a',1,0,12); M('copper','plain','#c06a3a',.3,1,16)
M('art5','atlas5','#ffffff',.55,0,1,'#a08a70'); M('art5g','atlas5','#ffffff',.25,0,1,'#a08a70')
lamp(s,'fluo','#dff0ff',7,6); lamp(s,'warm','#ffc478',8,6); lamp(s,'nblue','#41b8ff',9,7); lamp(s,'npink','#ff4f8b',9,7); lamp(s,'ledr','#ff3020',5,6); lamp(s,'ledg','#40ff70',5,6); lamp(s,'dial','#ffd890',2,2)
BH=36.; CB=28.; CX,CY,CZ=-40.,8.,17.; PL=(14.,-20.); 
def arc(cx,cy,R,a0,a1,n,z0,z1,w,st,bank=0): return [(cx+R*math.cos(math.radians(a)),cy+R*math.sin(math.radians(a)),z0+(z1-z0)*i/(n-1),w if not isinstance(w,tuple) else w[0]+(w[1]-w[0])*i/(n-1),st,bank) for i,a in enumerate(np.linspace(a0,a1,n))]
s.course([[(-60,-84,0,17,'tape'),(-20,-84,0,17,'tape'),(30,-84,0,17,'tape'),(78,-84,0,17,'tape')]+[(101,-83,0,17,'tape'),(113,-79.6,.04,17,'card'),(126,-71.6,2.6,14.5,'card'),(137,-57.4,7.0,14,'card'),(142,-39,11.6,14,'card'),(142,-10,18.8,14,'card'),(142,20,27.2,14,'card'),(142,42,33.2,14,'card'),(141.2,53,35.4,14.5,'card'),(138.8,61.7,BH+.03,15,'card'),(136.4,65.8,BH,15,'ttape'),(129,75.5,BH,15,'ttape'),(114,83,BH,15,'ttape'),(94,84,BH,14.5,'ttape'),(86,84,BH+.04,14,'card'),(64,84,BH+5.6,13,'air'),(41,84,BH,17,'ttape'),(20,84,BH,15,'ttape'),(-10,84,BH,14.5,'ttape'),(-22,84,BH+.04,14,'card'),(-44,84,BH+4.6,13.5,'air'),(-65,84,CB,16,'ttape'),(-86,84,CB,15.5,'ttape')]
 +[(-97.4,84,CB+.06,15,'plastic'),(-101,84,CB+.04,14.8,'plastic'),(-108.5,83.6,26.6,14,'plastic')]+arc(-108,46,38,107,253,8,24.0,3.0,14,'plastic',-7)+[(-108,8,1.2,14,'plastic',-2),(-97,8,.08,15.5,'plastic'),(-94,8,0,16,'tape'),(-60,8,0,16,'tape'),(-20,8,0,16,'tape'),(20,8,0,16,'tape'),(56,8,0,16,'tape')]
 +arc(56,-22,30,68,-68,5,0,0,16,'tape')+[(56,-52,0,16,'tape'),(38,-52,0,15,'tape'),(14.4,-52,.0,13.5,'deck'),(-19.4,-52,6.6,13.5,'air'),(-42,-52,0,21,'tape'),(-58,-52,0,21,'tape'),(-76,-52,0,19,'tape'),(-104,-52,0,16,'tape'),(-124,-52.2,0,15.5,'tape'),(-140,-55.5,0,15,'tape'),(-150,-67.5,0,15,'tape'),(-141,-79.6,0,15.5,'tape'),(-124,-83.8,0,17,'tape'),(-94,-84,0,17,'tape')]])
s.build('plasticy',(286,386,63,64,36)); s.startline()
# ---- floor, walls, ceiling, the big door
FX,FY=np.meshgrid(np.linspace(x0,x1,30),np.linspace(y0,y1,20),indexing='ij'); s.sheet(FX,FY,FX*0,'conc','tile','floor'); s.box((0,0,-1.5),(x1-x0+8,y1-y0+8,3),'white','tile',0,lm='phys')
DO=(-42.,58.,0.,86.); HD=(-97.,-65.,6.,84.)
def wall(ax,at_,sg,a0,a1,holes=(),m='gwall'):
    def put(u0,u1,v0,v1,m,d=0,lm='far'):
        if u1-u0<.02 or v1-v0<.02: return
        c=[at_+sg*(1.5-d),(u0+u1)/2]; z=[3,u1-u0]
        if ax=='y': c=c[::-1]; z=z[::-1]
        s.box((c[0],c[1],(v0+v1)/2),(z[0],z[1],v1-v0),m,'prop',0,lm=lm)
    u=a0
    for p,q,v0,v1 in sorted(holes): put(u,p,0,H,m); put(p,q,0,v0,m); put(p,q,v1,H,m); put(u,p,0,30,'gwalld',.12,'near'); u=q
    put(u,a1,0,H,m); put(u,a1,0,30,'gwalld',.12,'near')
wall('x',x0,-1,y0-3,y1+3,(DO,)); wall('x',x1,1,y0-3,y1+3,(HD,)); wall('y',y0,-1,x0,x1); wall('y',y1,1,x0,x1)
s.box((0,0,H+1),(x1-x0+6,y1-y0+6,2),'drywall',None,0,lm='far'); [s.box((x,0,H-1.6),(2.2,y1-y0,3.4),'ply',None,.1,lm='far') for x in range(-150,160,30)]
# sections of the door, four little windows in the third one, and the rails it runs on
P5=(DO[3]-.4)/5
for k in range(5):
    z=k*P5+P5/2
    if k!=3: s.box((x0+.2,8,z),(1.8,DO[1]-DO[0]-.6,P5-.25),'doorw','prop',.15); [s.box((x0+1.25,DO[0]+12.5+q*25,z),(.5,20,P5-6),'doorw',None,.25) for q in range(4)]
    else:
        w=19.; g=25.; 
        for v in(z-P5/2+2,z+P5/2-2): s.box((x0+.2,8,v),(1.8,DO[1]-DO[0]-.6,3.8),'doorw','prop',.1)
        for q in range(5): s.box((x0+.2,8-50+q*g,z),(1.8,6 if 0<q<4 else 6,P5-.3),'doorw','prop',.1)
        for q in range(4): s.box((x0+.1,DO[0]+12.5+q*g,z),(.6,.7,P5-7),'doorw',None,0); s.box((x0+.1,DO[0]+12.5+q*g,z),(.6,w,.7),'doorw',None,0)
WZ=3*P5+P5/2; m=emis('night','#3b5a92',.55); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#3b5a92',rough=1,metal=0,scale=60,avg='#3b5a92',emit=.5); s.bm['nightsky']=m; o=mesh('sky',[(x0-3,DO[0],WZ-9),(x0-3,DO[1],WZ-9),(x0-3,DO[1],WZ+9),(x0-3,DO[0],WZ+9)],[(0,1,2,3)],None,False); o.visible_shadow=False; s.add(o,'nightsky',None,'none')
s.box((x0+1.6,8,9),(1.2,9,1.6),'zinc',None,.3); s.box((x0+1.4,8,.5),(2.2,DO[1]-DO[0],1.0),'rubber2',None,.2)
for y in(DO[0]-2.4,DO[1]+2.4): s.tube([(x0+2.6,y,0),(x0+2.6,y,86),(x0+5,y,96),(x0+14,y,100),(x0+110,y,101)],.7,'zinc'); [s.box((x0+q,y,(H+101)/2),(1.2,.6,H-101),'zinc',None,0) for q in(60,109)]; s.box((x0+.8,y+(-3 if y<8 else 3),43),(1.6,5,88),'doorw',None,.2)
s.cyl((x0+6,8,98),1.6,104,'zinc','Y',None,20,.1); s.tube([(x0+6+2.3*math.cos(t*30),-18+t*46,98+2.3*math.sin(t*30)) for t in np.linspace(0,1,300)],.34,'cast',res=4); s.box((x0+9,8,H-5),(12,16,8),'zinc','prop',.6)
# the way into the house
s.box((160,-81,2.95),(10,36,5.9),'conc','prop',.4); s.box((x1+.4,-81,45),(1.8,31.4,77.4),'doorw','prop',.2); [s.box((x1-.8,-81+q*17,46),(2.2,3,82),'doorw',None,.2) for q in(1,-1)]; s.box((x1-.8,-81,86.4),(2.2,37,3),'doorw',None,.2); s.box((x1-.7,-81,62),(.8,22,30),'black',None,.2); s.lathe((x1-2.0,-69.5,44),[(0,-1.4),(1.4,0),(0,1.4)],'brass',None,20); s.cyl((x1-1.2,-69.5,44),.6,2,'brass','X',None,12,.1); [s.box((x1-.75,-81+q*7,22),(.6,10,28),'doorw',None,.3) for q in(1,-1)]
# ---- how the planks stand: trestles, and blocks where it is low
def trestle(i,w=None):
    p=s.P[i]; t=s.T[i]; rr=s.R[i]; w=(w or s.Wd[i])+1.0; an=math.atan2(rr[1],rr[0]); z=p[2]-.60-abs(rr[2])*w/2; tx,ty=t[0]/math.hypot(t[0],t[1]),t[1]/math.hypot(t[0],t[1])
    if z<1.2: return
    if z<5: s.box((p[0],p[1],z/2),(w*.8,3.4,z),'ply','prop',.2,(0,0,an)); return
    s.box((p[0],p[1],z-1.1),(w,1.8,2.2),'benchd','prop',.15,(0,0,an)); H_=z-1.6
    for e in(1,-1):
        for g in(1,-1): a=np.array((p[0]+rr[0]*e*(w/2-1.4)+tx*g*.7,p[1]+rr[1]*e*(w/2-1.4)+ty*g*.7,H_)); k=min(5.5,H_*.24); b=np.array((a[0]+rr[0]*e*1.2+tx*g*k,a[1]+rr[1]*e*1.2+ty*g*k,.0)); d=b-a; L=np.linalg.norm(d); o=box('leg',(0,0,0),(1.5,1.1,L),None,None,.1); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(d/L).to_track_quat('Z','X'); o.location=(a+b)/2; s.add(o,'benchd','prop')
        if H_>9: s.box((p[0]+rr[0]*e*(w/2-.9),p[1]+rr[1]*e*(w/2-.9),H_*.42),(1.0,min(5.5,H_*.24)*1.25+1,1.6),'benchd',None,.1,(0,0,an))
Tn=[i for i in range(len(s.P)) if s.St[i]=='card' and 90<s.P[i][0] and s.P[i][1]<54]; [trestle(Tn[k]) for k in range(16,len(Tn),17)]
Tn=[i for i in range(len(s.P)) if s.St[i]=='plastic' and s.P[i][0]<-112]; [trestle(Tn[k],12) for k in range(3,len(Tn)-26,15)]
# ---- the workbench along the wall, and the deeper end of it in the corner
def cabinet2(cx,cy,w,d,z0,z1,m='benchd',n=3,face=-1,knob='brass'):   # drawers that look at -y
    s.box((cx,cy,(z0+z1)/2),(w,d,z1-z0),m,'prop',.2); h=(z1-z0-1.2)/n
    for q in range(n): z=z0+.6+h*(q+.5); s.box((cx,cy-d/2-.25,z),(w-1.6,.6,h-.7),'bench',None,.15); [s.lathe((cx+e*(w*.22 if w>16 else 0),cy-d/2-1.0,z),[(0,-.7),(.7,0),(0,.7)],knob,None,12) for e in((1,-1) if w>16 else (0,))]
T_=2.4
s.box((38,84.2,BH-T_/2-.005),(170,41.6,T_),'bench','wood',.2); s.box((143,83.3,BH-T_/2-.005),(40.6,43.4,T_),'bench','wood',.2)
s.box((38,64.2,BH-T_-2),(169,1.4,4),'benchd','prop',.1)
for x,w in((-36,20),(8,30),(52,26),(98,30)): cabinet2(x,85,w,36,3,BH-T_,n=4 if w>25 else 3); s.box((x,86,1.5),(w-3,33,3),'black',None,0)
cabinet2(143,84.4,37,38,3,BH-T_,n=3); s.box((143,85,1.5),(34,36,3),'black',None,0); s.box((38,102.8,18),(168,1.0,30),'benchd','prop',0); s.box((38,86,9),(168,32,1.0),'ply','prop',.1)
s.box((38,104.2,BH+2.2),(170,1.6,4.4),'benchd','prop',.15); s.box((143,104.2,BH+2.2),(40,1.6,4.4),'benchd','prop',.15); s.box((164.2,83.3,BH+2.2),(1.6,43,4.4),'benchd','prop',.15)
# ---- the red tool cabinet
def toolcab(cx,cy,w,d,h):
    s.box((cx,cy,(h+4)/2),(w,d,h-4),'toolred','prop',.4); [s.cyl((cx+a*(w/2-4),cy+b*(d/2-4),1.9),1.9,1.6,'rubber2','Y',None,18,.2) for a in(1,-1) for b in(1,-1)]; [s.box((cx+a*(w/2-4),cy+b*(d/2-4),3.4),(3,2.6,1.4),'zinc',None,.2) for a in(1,-1) for b in(1,-1)]; n=5; hh=(h-6)/n
    for q in range(n): z=5+hh*(q+.5); s.box((cx,cy-d/2-.2,z),(w-2.4,.5,hh-.5),'toolredd' if 0 else 'toolred',None,.12); s.box((cx,cy-d/2-.75,z+hh*.28),(w-6,.8,.7),'chrome',None,.2)
    s.box((cx,cy,h-.32),(w-2,d-2,.6),'rubber2','rug',.1); [s.tube([(cx+a*(w/2+.2),cy-d*.32,h-4),(cx+a*(w/2+2.4),cy-d*.32,h-4),(cx+a*(w/2+2.4),cy+d*.32,h-4),(cx+a*(w/2+.2),cy+d*.32,h-4)],.5,'chrome') for a in(-1,)]
toolcab(-81,84.5,38,38,CB)
# ---- the car
def loft(ST,m,col='prop',cap=True,pick=None):   # ST: list of (u, [(v,w)...]) rings, all with as many points
    P=np.array([[(CX+u,CY+v,CZ+w) for v,w in ring] for u,ring in ST]); n,k=P.shape[:2]; V_=P.reshape(-1,3); F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]
    if cap: F+=[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]
    if not pick: o=mesh('loft',V_,F,None,True); bm_=bmesh.new(); bm_.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm_,faces=bm_.faces); bm_.to_mesh(o.data); bm_.free(); s.add(o,m,col); return
    G={}
    for f in F: c=np.mean([V_[i] for i in f],0); a,b,d_=[np.array(V_[i]) for i in(f[0],f[1],f[2])]; nn=np.cross(b-a,d_-a); nn=nn/(np.linalg.norm(nn)+1e-9); nn=nn*(1 if nn.dot(c-np.array((CX+min(10,max(-40,c[0]-CX)),CY,CZ+34)))>0 else -1); G.setdefault(pick(c-np.array((CX,CY,CZ)),nn,f[0]%k if len(f)==4 else -1),[]).append(f)
    for q,(mm,fs) in enumerate(G.items()):
        ids=sorted(set(i for f in fs for i in f)); ix={a:b for b,a in enumerate(ids)}; o=mesh('loft',[tuple(V_[i]) for i in ids],[tuple(ix[i] for i in f) for f in fs],None,True); bm_=bmesh.new(); bm_.from_mesh(o.data); 
        for f in bm_.faces:
            c=np.array(f.calc_center_median()); 
            if f.normal.dot(Vector(c-np.array((CX+min(10,max(-40,c[0]-CX)),CY,CZ+34))))<0: f.normal_flip()
        bm_.to_mesh(o.data); bm_.free(); s.add(o,mm,col)
def ring(w,h,z0=0.,p=.38,q=.62,n=26): return [(w*math.copysign(abs(math.cos(t))**p,math.cos(t)),z0+(h-z0)*abs(math.sin(t))**q) for t in np.linspace(0,math.pi,n)]
I_=lambda x,X,Y:float(np.interp(x,X,Y))
BU=[-84,-80,-72,-60,-40,-20,0,20,34,50,64,74,80,84.5]; BT=[13,21,29,35,37,37,37,37,37,36,32,27,21,12]; BW=[17,21,24.5,27,28.6,29,29,28.6,28,26.5,24,21.5,19,15]
s.box((CX,CY,CZ+.9),(158,50,1.8),'under','prop',.3)
US=np.r_[np.linspace(-84,-60,9),np.linspace(-52,52,14),np.linspace(58,84.5,11)]; loft([(u,ring(I_(u,BU,BW),I_(u,BU,BT),1.5 if abs(u)<76 else 4)) for u in US],'carp')
CU=[-62,-52,-40,-26,-8,8,18,26,36]; CT=[35,43,49.5,53.6,55.4,54.8,52.6,46.5,35.5]
def cabring(u): h=I_(u,CU,CT); return [((23.6-(z-33)*.27)*sg,z) for sg,z in [(1,33)]+[(1,33+(h-33)*t) for t in(.16,.30,.46,.62,.76,.88)]]+[((23.6-(h-33)*.27)*math.cos(t)*.96,h-1.6+1.9*math.sin(t)) for t in np.linspace(.35,math.pi-.35,11)]+[((23.6-(z-33)*.27)*sg,z) for sg,z in [(-1,33+(h-33)*t) for t in(.88,.76,.62,.46,.30,.16)]+[(-1,33)]]
CB_=(-62,-59,-55,-51,-47,-43,-40,-37,-31,-25,-19,-13,-10,-5,0,6,12,17,20,23,26,29,32,36)
loft([(u,cabring(u)) for u in CB_],'carp',pick=lambda c,n,j:'carc' if 1<=j<=22 else 'carp')
s.tube([(CX+u,CY+cabring(u)[1][0]+.12,CZ+cabring(u)[1][1]) for u in CB_]+[(CX+u,CY+cabring(u)[23][0]-.12,CZ+cabring(u)[23][1]) for u in CB_[::-1]],.34,'chrome',True,None,6)
# glass: patches that lie on the cab a little proud of it, each with a rubber frame. S(a,b) is a place on the cab, the outline is a rounded box in a and b
def pane(S,off,n=20,m=12,r=.5):
    V_=[]; sq=lambda a,b:(a*math.sqrt(1-b*b*r*.5),b*math.sqrt(1-a*a*r*.5)); B=[]
    for i in range(n+1):
        for j in range(m+1): V_.append(tuple(np.array(S(*sq(i/n*2-1,j/m*2-1)))+off))
    for i in range(n): B.append(V_[i*(m+1)])
    for j in range(m): B.append(V_[n*(m+1)+j])
    for i in range(n): B.append(V_[(n-i)*(m+1)+m])
    for j in range(m): B.append(V_[m-j])
    o=mesh('pane',V_,[(i*(m+1)+j,(i+1)*(m+1)+j,(i+1)*(m+1)+j+1,i*(m+1)+j+1) for i in range(n) for j in range(m)],None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); f=max(b.faces,key=lambda q:q.calc_area()); [q.normal_flip() for q in b.faces] if f.normal.dot(Vector(off))<0 else None; b.to_mesh(o.data); b.free(); s.add(o,'cglass',None); s.tube(B,.42,'rubber2',True,None,6)
def side(sg,ua,ub,lift=4.6):
    def S(a,b): u=(ua+ub)/2+a*(ub-ua)/2; zt=I_(u,CU,CT)-lift; z=37.6+(zt-37.6)*(b+1)/2; return (CX+u,CY+sg*(23.6-(z-33)*.27),CZ+z)
    pane(S,np.array((0,sg*.30,.05)))
for sg in(1,-1): side(sg,-39,-13.4); side(sg,-9.6,17)
def screen(ua,ub,wa,wb,sg):
    def S(a,b): u=(ua+ub)/2+a*(ub-ua)/2; W=wa+(wb-wa)*(a+1)/2; v=b*W; h=I_(u,CU,CT); wt=(23.6-(h-33)*.27)*.96; return (CX+u,CY+v,CZ+h-1.6+1.9*math.sqrt(max(0,1-(v/wt)**2)))
    pane(S,np.array((sg*.30,0,.34)),14,18)
screen(19.6,32.4,15.6,19.4,1); screen(-57.6,-45,16.4,13.4,-1)
def fender(u0,sg,R=19.,w=10.5):
    L=[]
    for t in np.linspace(math.radians(-8),math.radians(188),30): L.append((t,[(sg*(26.+w*math.sin(a)**.8 if a<math.pi/2 else 26.+w*math.sin(a)**.55),R-3.4*(1-math.sin(a))**1.5 if a<math.pi/2 else 15.6+(R-15.6)*math.sin(a)**.5) for a in np.linspace(.0,math.pi,12)]))
    V_=[(CX+u0+rad*math.cos(t)*1.12,CY+v,CZ+7+rad*math.sin(t)) for t,q in L for v,rad in q]; k=12; F=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(29) for j in range(k-1)]+[tuple(range(k)),tuple(29*k+j for j in range(k))]; o=mesh('fd',V_,F,None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); s.add(o,'carp','prop')
    n=18; pts=[(CX+u0+16.4*math.cos(t)*1.08,CZ+7+15.7*math.sin(t)) for t in np.linspace(math.radians(-14),math.radians(194),n)]; ya,yb=sorted((CY+sg*22.,CY+sg*33.)); V_=[(x,ya,z) for x,z in pts]+[(x,yb,z) for x,z in pts]; F=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; o=mesh('well',V_,F,None,False); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); s.add(o,'under',None)
for u0 in(-52,52): [fender(u0,sg) for sg in(1,-1)]
for sg in(1,-1): s.box((CX,CY+sg*30.6,CZ+2.4),(68,9.4,1.6),'rubber2','prop',.4); s.box((CX,CY+sg*35.2,CZ+2.4),(68,.5,1.9),'chrome',None,.15); s.tube([(CX+u,CY+sg*(I_(u,BU,BW)+.35),CZ+27) for u in np.linspace(-36,36,14)],.35,'chrome',res=4)
def wheel(c,R=13.,w=8.6,ax='Y',tilt=(0,0,0),hub=True,lm='near'):   # a tyre, a rim and a hub cap
    pr=[(R*.60,-w*.42),(R*.72,-w*.5),(R*.90,-w*.48),(R*.985,-w*.36),(R,-w*.2),(R,w*.2),(R*.985,w*.36),(R*.90,w*.48),(R*.72,w*.5),(R*.60,w*.42)]; rot={'Y':(math.pi/2,0,0),'Z':(0,0,0),'X':(0,math.pi/2,0)}[ax]; ro=tuple(a+b for a,b in zip(rot,tilt)); L=[s.lathe(c,pr,'rubber2','prop',44),s.lathe(c,[(0,-w*.3),(R*.5,-w*.3),(R*.61,-w*.42),(R*.61,w*.42),(R*.5,w*.28),(0,w*.28)],'carc','prop',36)]
    if hub: L+=[s.lathe(c,[(R*.36,w*.28),(R*.34,w*.38),(R*.2,w*.5),(0,w*.54)],'chrome',None,30),s.lathe(c,[(0,-w*.52),(R*.2,-w*.48),(R*.34,-w*.36),(R*.36,-w*.28)],'chrome',None,30)]
    for o in L: o.rotation_euler=ro
    M_=Euler(ro).to_matrix()
    for q in range(22): t=q/22*6.283; p=Vector(c)+M_@Vector((R*math.cos(t),R*math.sin(t),0)); o=s.box((0,0,0),(1.1,1.4,w*.62),'rubber2',None,.1); o.rotation_euler=(M_@Matrix.Rotation(t,3,'Z')).to_euler(); o.location=p
for sg in(1,-1):
    wheel((CX-52,CY+sg*32.2,CZ+5.4)); c=(CX+52,CY+sg*29.4,CZ+5.8); s.cyl(c,7.2,5.6,'rust','Y','prop',34,.4); s.cyl((c[0],c[1]+sg*3.0,c[2]),4.2,1.0,'cast','Y',None,26,.2); [s.cyl((c[0]+2.7*math.cos(t),c[1]+sg*4.0,c[2]+2.7*math.sin(t)),.34,1.7,'zinc','Y',None,8,0) for t in np.linspace(0,6.283,5,endpoint=False)]
# its face and its back
for sg in(1,-1):
    c=(CX+71.6,CY+sg*27.4,CZ+20.6); o=s.lathe(c,[(0,-9),(4.4,-8),(5.6,0),(5.3,.8),(4.7,1.0)],'carp','prop',30); o.rotation_euler=(0,math.pi/2,0); o=s.lathe(c,[(5.7,-.6),(5.9,.5),(4.8,1.2),(4.6,.8)],'chrome',None,30); o.rotation_euler=(0,math.pi/2,0); o=s.lathe(c,[(4.7,.7),(3.6,1.7),(0,2.2)],'jar',None,26); o.rotation_euler=(0,math.pi/2,0)
    o=s.lathe((CX-79.4,CY+sg*24.6,CZ+16),[(0,2.2),(1.6,1.8),(2.3,.6),(2.4,-1.4)],'ledr' if 0 else 'xred',None,20); o.rotation_euler=(0,-math.pi/2,0)
    s.tube([(CX+88.4,CY+sg*7,CZ+11.6),(CX+88.4,CY+sg*7,CZ+4.0)],.9,'chrome'); s.tube([(CX-87.6,CY+sg*8,CZ+11.4),(CX-87.6,CY+sg*8,CZ+4.4)],.9,'chrome'); s.box((CX+84,CY+sg*10,CZ+7.6),(6,1.6,1.4),'under',None,.1); s.box((CX-83,CY+sg*11,CZ+7.6),(6,1.6,1.4),'under',None,.1)
s.tube([(CX+76,CY-31,CZ+7.6),(CX+83,CY-27,CZ+7.6),(CX+87,CY-14,CZ+7.6),(CX+88,CY,CZ+7.6),(CX+87,CY+14,CZ+7.6),(CX+83,CY+27,CZ+7.6),(CX+76,CY+31,CZ+7.6)],1.5,'chrome',False,'prop',10); s.tube([(CX-76,CY-31,CZ+7.6),(CX-82,CY-27,CZ+7.6),(CX-86,CY-14,CZ+7.6),(CX-87,CY,CZ+7.6),(CX-86,CY+14,CZ+7.6),(CX-82,CY+27,CZ+7.6),(CX-76,CY+31,CZ+7.6)],1.5,'chrome',False,'prop',10)
for q in range(6): z=13.0+q*1.9; s.tube([(CX+I_(z,[10,14,18,22,25,30],[85.4,84.4,82.4,79.8,76.4,69])+.5-abs(v)*.10,CY+v,CZ+z) for v in(-11,-6,0,6,11)],.45,'chrome',res=5)
s.artbox((CX+89.2,CY,CZ+6.4),(.3,13,6.4),{'+x':A['pl1']},'chrome',None,(0,0,0),.05,gloss='art5g'); s.artbox((CX-88.4,CY,CZ+13.6),(.3,13,6.4),{'-x':A['pl1']},'chrome',None,(0,.12,0),.05,gloss='art5g'); s.box((CX-86.6,CY,CZ+13.4),(3.4,4,2),'under',None,.1)
s.tube([(CX+40,CY,CZ+37.3),(CX+52,CY,CZ+36.3),(CX+64,CY,CZ+32.4),(CX+73,CY,CZ+27.9)],.5,'chrome',res=5); s.lathe((CX+75.2,CY,CZ+27.6),[(0,-1.2),(1.2,-.4),(1.0,.8),(0,1.3)],'chrome',None,16)
for sg in(1,-1):
    for u in(-11.5,16.5): s.box((CX+u,CY+sg*(28.9),CZ+18),(.14,.5,32),'under',None,0)
    s.box((CX-6.4,CY+sg*29.6,CZ+30.6),(5,.8,.9),'chrome',None,.3); s.tube([(CX+27,CY+sg*22,CZ+38),(CX+27,CY+sg*26,CZ+41)],.3,'chrome',res=4); o=s.lathe((CX+27,CY+sg*27.4,CZ+42),[(0,-.8),(2.0,-.4),(2.3,.2),(0,.5)],'chrome',None,20); o.rotation_euler=(0,-math.pi/2,0)
# what you see from below
def U(u,v,w): return (CX+u,CY+v,CZ+w)
s.tube([U(40,0,-1.6),U(-50,0,-1.4)],1.4,'cast',False,None,12); s.lathe(U(-52,0,-.6),[(0,-4.4),(3.4,-3.4),(5.0,0),(3.4,3.4),(0,4.4)],'cast','prop',24); s.cyl(U(-52,0,-.4),1.9,54,'cast','Y','prop',16,.2); s.cyl(U(52,0,-.8),1.5,52,'cast','Y','prop',16,.2); s.box(U(56,0,-2.6),(24,14,6.6),'cast','prop',1.4); s.box(U(56,0,-6.0),(20,11,1.2),'zinc',None,.4); s.cyl(U(50,0,-6.9),.9,1.0,'brass','Z',None,6,0); s.box(U(36,0,-1.6),(18,9,5),'cast','prop',1.6); s.box(U(-69,0,-2.2),(14,34,5),'zinc','prop',1.4); [s.box(U(-69,q*9,-2.2),(14.6,1.2,5.4),'under',None,.1) for q in(1,-1)]
s.tube([U(48,-8,-2),U(36,-12,-2.2),U(10,-13,-2.2),U(-24,-13,-2.2)],1.2,'rust',False,None,10); o=s.cyl(U(-34,-13,-2.4),3.6,22,'rust','X','prop',26,.8); s.tube([U(-45,-13,-2.2),U(-56,-15,-2.6),U(-70,-19.4,-2.0),U(-90,-19.4,-1.6)],1.1,'rust',False,None,10); [s.box(U(u,v,-.4),(3,3.6,1.2),'cast',None,.2) for u,v in((-20,-13),(12,-13),(-80,-19))]
for sg in(1,-1): [s.box(U(-52+k*1.5,sg*17,-1.0-abs(k)*-.12),(30-abs(k)*6,3,.5),'cast',None,.1) for k in(-1,0,1)]; s.tube([U(-40,sg*20,2.2),U(-48,sg*20,-2.4)],1.0,'zinc'); s.tube([U(52+3.0*math.cos(t),sg*18+3.0*math.sin(t),1.5-3.8*(t/25.1)) for t in np.linspace(0,25.1,60)],.5,'cast',res=5); s.box(U(4,sg*22,-.6),(120,2.6,2.2),'under','prop',.3)
[s.box(U(u,0,-.5),(3,46,1.8),'under','prop',.2) for u in(-28,2,28)]; s.tube([U(44,6,-.6),U(20,7,-.5),U(-20,7,-.5),U(-50,5,-.6)],.28,'copper',res=4)
def stand(x,y,h,rz=0):
    for t in(.785,2.356,3.927,5.498):
        a=np.array((x+6.2*math.cos(t+rz),y+6.2*math.sin(t+rz),.4)); b=np.array((x+1.7*math.cos(t+rz),y+1.7*math.sin(t+rz),h*.62)); d=b-a; L=np.linalg.norm(d); o=box('leg',(0,0,0),(1.3,1.3,L),None,None,.1); o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector(d/L).to_track_quat('Z','X'); o.location=(a+b)/2; s.add(o,'jstand','prop')
    c=[(x+6.2*math.cos(t+rz),y+6.2*math.sin(t+rz)) for t in(.785,2.356,3.927,5.498)]; [s.tube([(*c[i],.7),(*c[(i+1)%4],.7)],.55,'jstand',False,None,6) for i in range(4)]; s.box((x,y,h*.60),(3.8,3.8,2.0),'jstand','prop',.2,(0,0,rz)); s.cyl((x,y,h*.72),1.1,h*.52,'zinc','Z','prop',16,.1); s.box((x,y,h-.6),(5.4,2.6,1.2),'zinc','prop',.2,(0,0,rz)); s.tube([(x+1.4,y,h*.60),(x+4.4,y,h*.60-.6)],.3,'zinc',res=5)
for u in(-38,28): [stand(CX+u,CY+sg*22,CZ-1.7,.1*sg) for sg in(1,-1)]
# ---- oil, slowly getting bigger
s.meta['mach']=dict(k='garage',plank=[PL[0],PL[1],52.,13.5,2.6,12.2],slick=[37,-3.6,21,7.6],drip=[CX+50,CZ-7.4,-CY],chock=[-46,-55,52,5])
# a wheel chock right where the short jumps end: a wedge of yellow rubber
V_=[(-46,-54.6,0),(-46,-49.4,0),(-55.5,-54.6,0),(-55.5,-49.4,0),(-54.6,-54.6,3.1),(-54.6,-49.4,3.1),(-46.5,-54.6,.12),(-46.5,-49.4,.12)]; o=mesh('chock',V_,[(0,1,3,2),(6,4,5,7),(2,3,5,4),(0,6,7,1),(0,2,4,6),(1,7,5,3)],None,False); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); s.add(o,'jstand','wood'); [s.box((-47.6-q*1.6,-52,.42+q*.60),(.5,5.0,.5),'black',None,.05,(0,.36,0)) for q in range(5)]
exec(open('/home/user/race/game/bake/garage_things.py').read()) if os.path.exists('/home/user/race/game/bake/garage_things.py') else None
s.meta.update(title='The Garage',key=[104,.5,-46],moonDir=[.72,-.66,-.12])
if __name__=='__main__': main(s,(25,-60,32),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
