# THE OPEN STORY, the way home, night: the creek where the storm drain ends, the building site above it, Mill Road with the terminus of the 42.
# x runs along the road, y to the north, 1 unit = 1.75 cm. The road lies at 0, the site KH higher, the bed of the creek at BED. The middle of this place is at (-1000, 475) in the coordinates of button.py.
# Animals, the bus, the gate, the ball and whatever else moves are made in the page (src/open/site/).
from homekit import *
from farkit import strip
from button_kit import tube_, box_ as bx1
Room.tube=tube_; Room.box=bx1(Room.box)
X0,X1,Y0,Y1=-1100,1100,-675,675; KH=6.; BED=-53.; WATER=-52.3
s=Room('site',(X0,X1,Y0,Y1,420)); r=s.rng; A=s.ART; MOON=Vector((-.60,.62,.46)).normalized(); s.meta.update(base=BED-1,zs=[-49,-22,1.4,8,16,36,84,150,226],baseSurf='tile',probes=(104,62),far=3700)
hour(s,MOON,'#141f42','#2c3c6a','#50689f',.66,.8,3); moon(s,0,tuple(-MOON),5.6,(.50,.68,1.))
# ---- materials: those of the other places where there is one
M('asphalt','tarmac','#c9ccd4',.55,0,60,'#4b4e54',surf='tile'); M('slabs','slabs','#e6e2da',.6,0,74,'#a29c90',surf='tile'); M('kerb','concrete','#e6dfd0',.8,0,60,'#a8a295'); M('earth','stone','#d2a279',1,0,46,'#7d5e44',surf='rug'); M('sandp','plaster','#d9b679',1,0,20,'#cfae75',surf='rug'); M('gravel','soil','#f4efe2',1,0,16,'#7d776c',surf='rug'); M('lawn','lawn','#cfe29a',1,0,46,'#5c7a30',surf='grass'); M('wetroad','tarmac','#6c7078',.12,0,60,'#2c2e32'); M('puddle','plain','#4a5a70',.03,0,16,'#28323e')
M('block','plaster','#b4b0a6',.85,0,40,'#a39c90'); M('bkN','brick','#e0a08a',.9,0,30,'#8a4a34'); M('bkM','brick','#c99a86',.95,0,30,'#74483a'); M('mortar','plaster','#a6a59d',.95,0,36,'#a6a59d'); M('fresh','concrete','#9aa0a0',.16,0,60,'#6d7272',surf='cloth'); M('plank','wood','#d9b483',.75,0,34,'#a98a5c',surf='wood'); M('plankd','wood','#a88660',.8,0,34,'#80664a',surf='wood'); M('board','wood','#b98d5c',.85,0,40,'#8a6a46'); M('galv','plain','#a9b1b6',.4,.7,16); M('rust','paint','#8a4a2a',.85,.2,20)
M('net','plastic','#ee6418',.5,0,30); M('digger','paint','#e8a92a',.35,0,30,'#c98f24'); M('cone','plastic','#ee6418',.4,0,30); M('hydr','plastic','#c4281e',.22,0,30); M('chutey','plastic','#e8b22e',.22,0,40,'#d9a42a',surf='plastic'); M('blueb','plastic','#2f6fae',.3,0,30); M('tarp','fabric','#3d6fa8',.6,0,18); M('hut','paint','#4a7a86',.5,0,34); M('hutw','paint','#e6e0cf',.5,0,34); M('trim','paint','#f6f1e4',.5,0,40); M('barkt','wood','#8a6d54',1,0,16,'#6d543e',ns=2.2); M('hedg','paint','#46622c',1,0,14,'#3c5a28'); M('hedg2','paint','#6b8a3a',.7,0,14)
M('ly0','paint','#e8b030',.62,0,14); M('ly1','paint','#d98f26',.62,0,14); M('lg0','paint','#7f9f3a',.62,0,14); M('lg1','paint','#5f8a30',.62,0,14); M('aut0','paint','#d2561a',.62,0,14); M('aut1','paint','#e39230',.62,0,14); M('aut2','paint','#a8341c',.62,0,14); M('stones','stone','#cfc9bd',.85,0,20,'#8c867c'); M('stonew','stone','#8f8d88',.35,0,20,'#5c5a56'); M('foam_','plain','#cfe0e8',.4,0,16); M('reed','paint','#8a8a48',.8,0,14)
for k,c in dict(wa='#a9bfca',wb='#e8d6a6',wc='#e6b8a0',wd='#ebe6d8',we='#8fa9a4').items(): M(k,'paint',c,.6,0,40,c)
for k,c in dict(rfA='#c9b7b9',rfB='#ffb898',rfC='#c6dcec').items(): M(k,'shingle',c,.85,0,84,'#6a6468' if k!='rfB' else '#9a5c48')
SOD='#ffa64a'; WARM='#ffbe6a'; lampm(s,'sodium',SOD,9,5.5); lampm(s,'warmw','#ffb868',1.6,.95); MATS['warmw'].update(tex='roomin',tint='#ffffff'); lampm(s,'tvw','#7f9fe8',.8,.5); lampm(s,'flood','#fff0d0',16,8); lampm(s,'bulb',WARM,9,5.5); lampm(s,'amberl','#ff9a24',8,4.5); lampm(s,'embers','#ff5a18',7,3.4)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---- the ground. gz: how high it is (src/open/site/ground.js says the same for the page)
XC=lambda y:-50+22*np.sin(np.asarray(y,float)*.008+1)            # the middle of the creek
HEAPS=((-905,-255,120,58),(-985,-150,84,30),(-625,-215,74,19))    # earth, earth, and the sand under the chute: x, y, radius, height
PY=-200.                                                          # the drain pipe
def yard(x,y,heaps=HEAPS):
    x,y=np.asarray(x,float),np.asarray(y,float); e=ss(0,40,np.minimum(np.minimum(x+1056,405-y),y+345)); z=KH+e*(1.5*np.sin(x*.031+1)*np.cos(y*.027)+.8*np.sin(x*.083+y*.061)+.5*np.sin(y*.11-x*.05))
    for hx,hy,hr,hh in heaps: d=np.hypot(x-hx,y-hy)/hr; z=z+hh*ss(1,.12,d)*(1+.05*np.sin(x*.19)*np.sin(y*.23))
    flat_=np.zeros_like(z)
    for a,b,c,d in((-575,-245,28,345),(-1010,-790,318,405),(-565,-395,-115,5),(-770,-630,330,405)): flat_=np.maximum(flat_,ss(26,0,np.maximum(np.maximum(a-x,x-b),np.maximum(c-y,y-d))))      # level under the house, the hut, the new concrete and before the gate
    return z+(KH-z)*flat_
def gz(x,y,heaps=HEAPS):
    x,y=np.asarray(x,float),np.asarray(y,float); c=XC(y); bed=BED+.35*np.sin(x*.21+y*.1)*np.sin(y*.17); wy=ss(-345,-285,y)*ss(-55,-115,y); foot=c-62; steep=ss(foot-40,foot,x); gentle=ss(-385,foot+18,x)**1.0; k=steep*(1-wy)+gentle*wy; k=np.where(x>c,1,k)
    fe=c+62+(52-(c+62))*ss(-330,-285,y)*ss(-70,-115,y); e=ss(fe,fe+34,x); top=np.where(x<c,yard(x,y,heaps),KH); return np.where(x>c,BED+(KH-BED)*e+(bed-BED)*(1-e),top+(bed-top)*k)
def patch(X,Y,m,col,cut=None): return s.sheet(X,Y,gz(X,Y),m,col,'floor',0,cut)
xs,ys=np.meshgrid(np.linspace(-1060,-380,69),np.linspace(-345,405,76),indexing='ij'); s.sheet(xs,ys,gz(xs,ys,HEAPS[:2])-2*ss(1,.8,np.hypot(xs-HEAPS[2][0],ys-HEAPS[2][1])/HEAPS[2][2]),'earth','rug','floor',0)   # level under the sand
D_=np.r_[np.linspace(0,1,14)]; yy=np.linspace(Y0,412,78); rows=[]
for y in yy: c=float(XC(y)); fe=float(c+62+(52-(c+62))*ss(-330,-285,y)*ss(-70,-115,y)); rows.append(np.r_[np.linspace(-380,c-106,15),c-102,c-94,c-86,c-78,c-70,c-62])
X=np.array(rows).T; Y=np.broadcast_to(yy,X.shape); patch(X,Y,'earth','rug')
rows=[np.linspace(float(XC(y))-62,float(XC(y)+62+(52-(XC(y)+62))*ss(-330,-285,y)*ss(-70,-115,y)),12) for y in yy]; X=np.array(rows).T; patch(X,np.broadcast_to(yy,X.shape),'gravel','bone')
rows=[(lambda f:np.r_[f,f+4,f+10,f+17,f+24,f+30,f+34,f+38,112])(float(XC(y)+62+(52-(XC(y)+62))*ss(-330,-285,y)*ss(-70,-115,y))) for y in yy]; X=np.array(rows).T; patch(X,np.broadcast_to(yy,X.shape),'lawn','grass',cut=lambda x,y:x>51 and abs(y-PY)<27)
flatp(s,-150,60,Y0,412,WATER,'stream','near',None,14)
# ---- the pipe the drain ends in: a wall across the bank, the round mouth, the first piece of the way back in
R=16.; PZ=-24.; o=holewall(s,(50,PY,PZ),R,88,BED-3,14,'y',-1,'block'); s.box((55,PY,15.5),(13,180,4),'kerb','prop',.8)
for a,b in((PY-90,PY-16.6),(PY+16.6,PY+90)): s.box((56,(a+b)/2,-19),(10,b-a,67),None,'prop',0,lm='phys')
s.box((56,PY,4),(10,34,21),None,'prop',0,lm='phys'); flatp(s,51,112,PY-30,PY+30,KH,'lawn','near','grass',4)
n=30; an=np.linspace(-math.pi/2,1.5*math.pi,n,endpoint=False); P=np.array([[(x,PY+R*math.cos(t),PZ+R*math.sin(t)) for t in an] for x in np.linspace(49.6,150,11)]); v,f=grid(P,True); o=mesh('pipe',v,f,None,True); q=o.data.polygons[2]; q.normal.dot(Vector((q.center.x,PY,PZ))-q.center)<0 and o.data.flip_normals(); s.add(o,'wetc','tile','near')
s.sheet(*np.meshgrid(np.linspace(49,150,14),np.linspace(-5,5,5)+PY,indexing='ij'),PZ-R+.12+np.broadcast_to(np.linspace(-5,5,5)**2/(2*R),(14,5)),'streamp',None,'near'); s.box((151,PY,PZ),(2,40,40),'black','prop',0)
s.sheet(*(lambda U,V:(49.2-1.6*U-3.*U*U,PY+(V-.5)*(9+3*U),PZ-R+.2-12.2*U*U))(*np.meshgrid(np.linspace(0,1,9),np.linspace(0,1,7),indexing='ij')),'streamp',None,'near'); [s.tube([(49,PY+u,PZ-R-2-k),(48.8,PY+u*1.1,PZ-R-6-k),(49,PY+u*.9,BED+1)],.5,'hedg2',res=4) for u,k in((-20,3),(-24,8),(22,2),(27,9),(15,14))]
# a lamp in a cage over the mouth
s.box((47,PY,-1.5),(5,3,3),'iron',None,.4); s.cyl((44,PY,-3),2.6,1.2,'iron','Z',None,18,.2); ball(s,(44,PY,-5),1.7,'bulb',lm='none'); [s.tube([(44+2.3*math.cos(a),PY+2.3*math.sin(a),-3.4),(44+2.3*math.cos(a),PY+2.3*math.sin(a),-6.4),(44,PY,-7.6)],.22,'iron',res=4) for a in np.arange(0,6.2,1.0472)]; s.glow((43.6,PY,-5),WARM,3.4,.9); light('POINT',(39,PY,-9),26000,(1.,.70,.36),2)
# stones in the water and along it, none in front of the pipe
qs=np.random.RandomState(12)
def stone(x,y,R_,z=None,m='stones',col='prop',sq=.62): z=float(gz(x,y)) if z is None else z; n=14; k=qs.uniform(0,6.28,3); L=[]
def stone(x,y,R_,z=None,m='stones',col='prop',sq=.62):
    z=float(gz(x,y)) if z is None else z; k=qs.uniform(0,6.28,4); L=[]
    for b in np.linspace(.12,math.pi-.12,7):
        L.append([(x+R_*math.sin(b)*math.cos(t)*(1+.16*math.sin(2*t+k[0])+.07*math.sin(5*t+k[1])),y+R_*math.sin(b)*math.sin(t)*(1+.14*math.sin(3*t+k[2])),z+R_*sq*(-math.cos(b)*(1+.1*math.sin(2*t+k[3]))+.45)) for t in np.linspace(0,2*np.pi,13,endpoint=False)])
    v,f=grid(np.array(L),True); f=[tuple(q) for q in f]+[tuple(range(12,-1,-1)),tuple(range(6*13,7*13))]; o=mesh('st',v,f,None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return s.add(o,m,col,'near')
for i in range(74):
    y=qs.uniform(Y0+20,400); e=qs.choice((-1,1)); x=float(XC(y))+e*qs.uniform(48,72); R_=qs.uniform(3,10)
    if -262<y<-138 or e<0 and -335<y<-60 and R_>5: continue
    stone(x,y,R_,None,'stonew' if qs.rand()<.5 else 'stones')
for i in range(12):
    y=qs.uniform(-60,390); stone(float(XC(y))+qs.uniform(-34,34),y,qs.uniform(4,9),None,'stonew')
for x,y,R_ in((-160,-330,16),(-190,-352,12),(-176,-70,15),(-205,-40,12),(-250,-52,10)): stone(x,y,R_)
def tuft(x,y,n,h,m='reed',w=.7): V_=[];F=[]; z=float(gz(x,y)); [(lambda i,a,d,hh,l:(V_.extend([(x+d*math.cos(a)-w*math.sin(a),y+d*math.sin(a)+w*math.cos(a),z-.5),(x+d*math.cos(a)+w*math.sin(a),y+d*math.sin(a)-w*math.cos(a),z-.5),(x+(d+l)*math.cos(a),y+(d+l)*math.sin(a),z+hh)]),F.append((i,i+1,i+2)),F.append((i,i+2,i+1))))(len(V_),qs.uniform(0,6.28),qs.uniform(0,6),h*qs.uniform(.6,1.1),h*qs.uniform(.1,.5)) for _ in range(n)]; s.add(mesh('tf',V_,F,None,False),m,None,'far')
for i in range(46):
    y=qs.uniform(Y0+10,400); e=qs.choice((-1,1)); x=float(XC(y))+e*qs.uniform(56,72)
    if e>0 and -320<y<-80 or e<0 and -300<y<-100: continue
    tuft(x,y,16,qs.uniform(14,30))
# ---- Lullaby Lane from the other side: the bridge is gone, that is why nobody gets through
for x0,x1 in((X0,-168),(66,X1)): flatp(s,x0,x1,-585,-365,.4,'asphalt','floor' if x0<0 else 'near',None,6); [s.box(((x0+x1)/2,y,KH/2),(x1-x0,5,KH+.4),'kerb',None,.5) for y in(-587,-363)]
for x,sg in((-164,1),(62,-1)):
    s.box((x-sg*6,-475,-6),(16,224,14),'mortar','prop',1.); [s.tube([(x,-475+u,-4),(x+sg*qs.uniform(6,14),-475+u+qs.uniform(-3,3),-4+qs.uniform(-7,5))],.7,'rust',res=5) for u in range(-96,97,16)]; k=int(round(220/16)); h=220/k; [s.box((x-sg*24,-585+(q+.5)*h,z),(1.8,h+.02,9),'hydr' if (q+j)%2 else 'winf','prop' if j==0 else None,.2) for j,z in enumerate((14,34)) for q in range(k)]; [s.box((x-sg*22,y,20),(3,3.4,40),'iron','prop',.4) for y in np.linspace(-578,-372,5)]
    for y in(-560,-475,-390): s.box((x-sg*22,y,43),(5,8,7),'iron',None,.8); s.cyl((x-sg*22+sg*3,y,49),4.4,3,'amberl','X',None,18,.4,lm='none'); s.glow((x-sg*22+sg*4,y,49),'#ff9a24',3.2,1.,'blink' if False else 'bulb')
    light('POINT',(x-sg*8,-475,56),26000,(1.,.56,.16),4)
[s.box((float(XC(y))+u,y,BED+k),(38,30,24),'mortar','prop',1.6,(0,0,.04*(j%3-1))) for j,(u,y,k) in enumerate([(u,-636+4*math.sin(u),12) for u in range(-80,90,40)]+[(u,-642,36) for u in range(-100,110,40)]+[(u,-640,60) for u in range(-80,90,40)])]
s.box((float(XC(-640)),-646,-20),(230,10,80),None,'prop',0,lm='phys')
# ---- fences: boards round the site, orange net along the water
def boards(x0,x1,y,ax='x',h=84,face=1):
    n=int(round((x1-x0)/11)); w=(x1-x0)/n
    for i in range(n): c=x0+(i+.5)*w; d=(i*37%5)*.5; z=KH+(h-3+d)/2; p=(c,y,z) if ax=='x' else (y,c,z); s.box(p,(w-.5,2,h+1+d) if ax=='x' else (2,w-.5,h+1+d),'board' if i%7 else 'plankd',None,0)
    for z in(18,h-16): s.box(((x0+x1)/2,y-face*3,KH+z) if ax=='x' else (y-face*3,(x0+x1)/2,KH+z),(x1-x0,3.4,6) if ax=='x' else (3.4,x1-x0,6),'plankd',None,.3)
    s.box(((x0+x1)/2,y,KH+60) if ax=='x' else (y,(x0+x1)/2,KH+60),(x1-x0,5,140) if ax=='x' else (5,x1-x0,140),None,'prop',0,lm='phys')
boards(-1060,-390,-345,'x',84,-1); boards(-345,405,-1060,'y',84,-1); boards(-1060,-764,405); boards(-636,-150,405)
for x in(-762,-638): s.box((x,405,KH+50),(9,9,100),'galv','prop',.6); s.box((x,405,KH+101),(11,11,3),'cone',None,.6)
def net(P):
    for (xa,ya),(xb,yb) in zip(P,P[1:]):
        za,zb=float(gz(xa,ya)),float(gz(xb,yb)); s.cyl((xa,ya,za+20),1.1,42,'galv','Z','prop',10,.2); n=9
        for i in range(n+1): t=i/n; z0,z1=za+(zb-za)*t,0; sag=3*math.sin(math.pi*t); x,y=xa+(xb-xa)*t,ya+(yb-ya)*t; s.box((x,y,z0+21-sag),(.7,.7,28),'net',None,0)
        for k in range(6): m=[(xa+(xb-xa)*t,ya+(yb-ya)*t,za+(zb-za)*t+8+k*5.4-3*math.sin(math.pi*t)) for t in np.linspace(0,1,6)]; s.tube(m,.45,'net',res=4)
        s.box(((xa+xb)/2,(ya+yb)/2,(za+zb)/2+24),(math.hypot(xb-xa,yb-ya),3,80),None,'prop',0,(0,0,math.atan2(yb-ya,xb-xa)),lm='phys')
net([(float(XC(y))-112,y) for y in np.linspace(-48,400,9)]); net([(-390,-345),(-330,-352),(-262,-350),(-205,-344)])
s.box((-150,405,KH+20),(4,6,60),'plankd','prop',.4)
# ---- the house that is only half there
HX0,HX1,HY0,HY1=-560,-260,92,330; T=11.
def wall(ax,at_,a0,a1,tops,holes,m='bkN'):
    """bricks from a0 to a1; tops: how high they have got, piece by piece; holes: (from, to, bottom, top)"""
    n=len(tops); w=(a1-a0)/n
    for i,h in enumerate(tops):
        u0,u1=a0+i*w,a0+(i+1)*w; cut=sorted({u0,u1,*[min(u1,max(u0,q)) for g in holes for q in g[:2]]})
        for p,q in zip(cut,cut[1:]):
            if q-p<.1: continue
            z=KH; H=[g for g in holes if g[0]<(p+q)/2<g[1]]
            for g in sorted(H,key=lambda g:g[2])+[(0,0,h,h)]:
                b=min(g[2],h)
                if b-z>.1: c=(p+q)/2; s.box((c,at_,(z+b)/2) if ax=='x' else (at_,c,(z+b)/2),(q-p,T,b-z) if ax=='x' else (T,q-p,b-z),m,'prop',0)
                z=max(z,g[3])
    for g in holes:      # lintels and sills
        if g[3]<max(tops): c=(g[0]+g[1])/2; [s.box((c,at_,z) if ax=='x' else (at_,c,z),(g[1]-g[0]+12,T+2,6) if ax=='x' else (T+2,g[1]-g[0]+12,6),'mortar',None,.4) for z in(g[3]+3,g[2]-3) if z>KH+4]
W1=[(-520,-460,46,108),(-360,-300,46,108),(-436,-384,KH,112),(-520,-460,150,206),(-360,-300,150,206),(-440,-380,150,206)]; wall('x',HY0,HX0,HX1,(212,226,232,232,232,232,224,208),W1)
wall('y',HX0,HY0,HY1,(212,196,150,122,96,70),[(140,190,46,108),(250,296,46,96)]); wall('y',HX1,HY0,HY1,(208,232,232,232,186,150),[(150,200,46,108),(240,290,46,108),(150,200,150,206)]); wall('x',HY1,HX0,HX1,(70,58,46,46,70,96,128,150),[(-420,-376,KH,120)])
def slope(x0,x1,y0,y1,surf):     # what the wheels feel round a slab .4 high: an edge would stop a car at full speed
    A=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; mx,my=(x0+x1)/2,(y0+y1)/2; out=lambda p,d:(p[0]+d*np.sign(p[0]-mx),p[1]+d*np.sign(p[1]-my))
    for q in range(4):
        a,b=A[q],A[(q+1)%4]; E=[(out(a,d),out(b,d)) for d in(8,3,-1.5)]; X,Y=(np.array([[e[0][i]+(e[1][i]-e[0][i])*t for t in np.linspace(0,1,17)] for e in E]) for i in(0,1)); s.sheet(X,Y,np.stack([gz(X[0],Y[0])-.15,np.full(17,KH+.12),np.full(17,KH+.42)]),None,surf,'phys')
wall('y',-400,150,HY1,(120,96,60,34),[(196,246,KH,112)],'block'); s.box(((HX0+HX1)/2,(HY0+HY1)/2,KH-.6),(HX1-HX0+20,HY1-HY0+20,2),'block','tile',.4); slope(HX0-10,HX1+10,HY0-10,HY1+10,'tile')
for x in np.arange(-380,-262,22): s.box((x,(HY0+HY1)/2-20,128),(5,HY1-HY0-60,14),'plank',None,.3)          # beams of the upper floor, over the east half, and boards on some of them
[s.box((-322+(i%2)*4,120+i*13,136),(118,12,2.6),'plankd' if i%3 else 'plank','wood',.3) for i in range(8)]
for x in np.arange(-392,-258,33):      # rafters against the moon
    for sg in(1,-1): s.box((x,HY0+59.5+sg*0+ (0 if sg>0 else 119),276),(5,146,9),'plank',None,.3,(sg*.62,0,0))
s.box((-326,211,318),(150,5,12),'plank',None,.3)
for x,y,n in((-520,132,3),(-470,300,4),(-300,300,3)):      # bricks on pallets
    s.box((x,y,KH+3),(46,34,5),'plankd','prop',.4); [s.box((x-15+a*15,y-9+b*18,KH+10+k*9),(14.4,17.4,8.6),'bkN','prop' if False else None,.4) for k in range(n) for a in range(3) for b in range(2)]; s.box((x,y,KH+5.5+n*4.5),(46,36,9*n),None,'prop',0,lm='phys')
# ---- the scaffolding on its south side: up over planks, three times back and forth
LA,LB,DW_=49.,74.,22.; XW,XE=-610.,-250.; Z1,Z2,Z3=74.,144.,214.
def deck(x0,x1,y,z0,z1,w=DW_,m='plank'):    # boards side by side, level or as a ramp, a cleat now and then
    L=math.hypot(x1-x0,z1-z0); a=-math.atan2(z1-z0,x1-x0); c=((x0+x1)/2,y,(z0+z1)/2-1.2); k=3
    for i in range(k): u=(i-(k-1)/2)*w/k; s.box((c[0],y+u,c[2]+(i%2)*.25),(L,w/k-.5,2.2),'plank' if (i+int(z0))%3 else 'plankd',None,.3,(0,a,0))
    s.box((c[0],y,c[2]),(L,w,2.4),None,'wood',0,(0,a,0),lm='phys')
    if abs(z1-z0)>1: [s.box((x0+(x1-x0)*t,y,z0+(z1-z0)*t+.25),(1.8,w-2,.8),'plankd',None,.2,(0,a,0)) for t in np.arange(.04,1,.055)]
def kick(x0,x1,y,z0,z1,h=5.):      # the board along the edge
    L=math.hypot(x1-x0,z1-z0); s.box(((x0+x1)/2,y,(z0+z1)/2+h/2),(L,1.4,h),'net' if False else 'plankd','prop',.2,(0,-math.atan2(z1-z0,x1-x0),0))
RA,RB=XW+48,XE-50      # where the ramps end
z0=float(gz(-624,LA)); deck(-632,RB,LA,z0-.4,Z1); deck(RB-1,XE,(LA+LB)/2,Z1,Z1,LB-LA+DW_); deck(RB,RA,LB,Z1,Z2); deck(XW,RA+1,(LA+LB)/2,Z2,Z2,LB-LA+DW_); deck(RA,RB,LA,Z2,Z3); deck(RB-1,XE,(LA+LB)/2,Z3,Z3,LB-LA+DW_); deck(XW-2,RB,LB,Z3,Z3)
yo,yi=LA-DW_/2,LB+DW_/2
kick(-560,-470,yo,z0+.21*68,z0+.21*160); kick(-440,RB,yo,z0+.21*190,Z1); kick(RB,XE,yo,Z1,Z1); s.box((XE,(yo+yi)/2,Z1+2.5),(1.4,yi-yo,5),'plankd','prop',.2)
kick(XW,RA,yo,Z2,Z2); s.box((XW,(yo+yi)/2,Z2+2.5),(1.4,yi-yo,5),'plankd','prop',.2); kick(RB,RA,LA+DW_/2+1.6,Z1+0,Z2); kick(RA,RA+120,yo,Z2,Z2+120*.27); kick(RA+150,RB,yo,Z2+150*.27,Z3); kick(RB,XE,yo,Z3,Z3); [s.box((XE,(a+b)/2,Z3+2.5),(1.4,b-a,5),'plankd','prop',.2) for a,b in((yo,55),(69,yi))]; kick(XW+4,RB,LB-DW_/2,Z3,Z3); deck(XE-26,XE+36,62,Z3+.12,Z3+2.,11.4)
for z in(Z1,Z2,Z3): s.box(((XW+XE)/2,yi+.2,z+1),(XE-XW,2,3),'galv',None,.2)
s.box(((XW+XE)/2,yi+3,120),(XE-XW,3,240),None,'prop',0,lm='phys') if False else None
for x in np.linspace(XW,XE,7):
    for y in(yo-2.6,yi+1.5): h=Z3+44; s.cyl((x,y,KH+h/2-2),1.5,h,'galv','Z','prop',12,.1); s.cyl((x,y,KH+.6),4.4,1.6,'galv','Z',None,16,.2)
    for z in(Z1-4,Z2-4,Z3-4): s.cyl((x,(yo+yi)/2,z),1.2,yi-yo+8,'galv','Y',None,10,0)
for z in(Z1-4,Z2-4,Z3-4,Z1+26,Z2+26,Z3+22,Z3+42):
    s.cyl(((XW+XE)/2,yo-2.6,z),1.2,XE-XW+10,'galv','X',None,10,0)
for i,(a,b) in enumerate(((0,1),(2,3),(4,5))): xx=np.linspace(XW,XE,7); [s.tube([(xx[a],yo-4.4,z),(xx[b],yo-4.4,z+66)] if i%2 else [(xx[b],yo-4.4,z),(xx[a],yo-4.4,z+66)],1.1,'galv',res=6) for z in(KH+4,Z1+2,Z2+2)]
# up there: a tub, a bucket, a trowel, half a sandwich
s.lathe((-476,82,Z3),[(0,0),(8,0),(10.4,9),(10.8,10),(9.8,10),(7.6,1.6),(0,1.6)],'plastick','prop',26); s.lathe((-340,81,Z3),[(0,0),(4,0),(5.2,10),(4.8,10),(3.8,.8),(0,.8)],'blueb','prop',22); s.lathe((-268,82,Z3),[(0,0),(5,0),(6.4,12),(6,12),(4.6,1),(0,1)],'galv','prop',22); [s.box((-300+k*1.1,84,Z3+1.6+k*1.4),(9,7,1.5),('crust' if False else 'pine','lg0','pine')[k],None,.4) for k in range(3)]
# ---- down: the yellow chute for rubble, open at the top, and the sand it ends in
def spl(P,step=6.):
    P=np.array(P,float); G=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(len(P)-1):
        for t in np.linspace(0,1,max(2,int(np.linalg.norm(P[i+1]-P[i])/step)),endpoint=False): a,b,c,d=G[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[P[-1]])
CH=[(XW-1,LB,Z3+.2),(-640,LB,Z3-6),(-700,60,190),(-764,22,158),(-814,-40,124),(-836,-110,90),(-814,-172,60),(-766,-206,40),(-712,-215,30),(-682,-215,28)]
Q=spl(CH); Tn=np.gradient(Q,axis=0); Tn/=np.linalg.norm(Tn,axis=1,keepdims=True); kv=np.gradient(Tn,axis=0); RR=13.; sec=[]
for i,(p,t) in enumerate(zip(Q,Tn)):
    rt=np.cross(t,(0,0,1.)); rt/=np.linalg.norm(rt); up=np.cross(rt,t); w=i/(len(Q)-1); open_=1.05 if 3<i<len(Q)-3 else .8; sec.append([p+rt*RR*math.sin(a)+up*(RR-RR*math.cos(a)) for a in np.linspace(-math.pi*.5*open_*1.12,math.pi*.5*open_*1.12,17)])
def shell_(sec,m,col,flip):
    v,f=grid(np.array(sec)); o=mesh('ch',v,f,None,True); q=o.data.polygons[8]
    if (q.normal.z>0)==flip: o.data.flip_normals()
    return s.add(o,m,col,'near')
shell_(sec,'chutey','plastic',False); out=[[p+(p-(np.mean(g,0)))/np.linalg.norm(p-np.mean(g,0))*.9 for p in g] for g in sec]; shell_(out,'chutey',None,True)
for e in(0,-1): s.tube([tuple(g[e]) for g in sec],1.0,'net',res=6)
for i in range(6,len(sec)-3,9): s.tube([tuple(p) for p in out[i]],1.3,'net',res=6)
for i in range(9,len(sec)-6,9): p=Q[i]; z=float(gz(p[0],p[1])); [s.tube([(p[0]+e*20,p[1]+f_*14,z),(p[0]-e*4,p[1]-f_*3,p[2]-2)],1.3,'galv',False,None,6) for e,f_ in((1,1),(-1,1),(1,-1),(-1,-1))]
hx,hy,hr,hh=HEAPS[2]; a,b=np.meshgrid(np.linspace(0,1,14),np.linspace(0,2*np.pi,40),indexing='ij'); s.sheet(hx+hr*1.02*a*np.cos(b),hy+hr*1.02*a*np.sin(b),gz(hx+hr*1.02*a*np.cos(b),hy+hr*1.02*a*np.sin(b))+.3*ss(1,.9,a)-.5*ss(.95,1,a),'sandp','fluff','near')
# ---- the new concrete. Your friend came over it when it was soft: src/open/site draws both tracks
CX0,CX1,CY0,CY1=-560,-400,-110,0; s.box(((CX0+CX1)/2,(CY0+CY1)/2,KH-.6),(CX1-CX0,CY1-CY0,2),'fresh','sticky' if False else 'cloth',.1,lm='floor')
for y in(CY0-1.4,CY1+1.4): s.box(((CX0+CX1)/2,y,KH-.45),(CX1-CX0+6,2.6,2.0),'plank',None,.2)
for x in(CX0-1.4,CX1+1.4): s.box((x,(CY0+CY1)/2,KH-.45),(2.6,CY1-CY0,2.0),'plank',None,.3)
slope(CX0,CX1,CY0,CY1,'cloth')
[s.cyl((x,y,KH+7),.8,16,'rust','Z','prop',10,.1) for x in(CX0-5,CX1+5) for y in(CY0-5,CY1+5)]; [s.tube([a,b],.35,'hydr' if i%2 else 'winf',res=4) for i,(a,b) in enumerate([((CX0-5,CY0-5,KH+13),(CX1+5,CY0-5,KH+13)),((CX0-5,CY1+5,KH+13),(CX1+5,CY1+5,KH+13))])]
# ---- the hut, its step, the fire in the barrel
ux0,ux1,uy0,uy1=-1000,-812,326,396; uz=14; s.box(((ux0+ux1)/2,(uy0+uy1)/2,uz+48),(ux1-ux0,uy1-uy0,96),'hut','prop',1.2); [s.box((x,uy0-.8,uz+48),(2.2,1.6,92),'hut',None,.4) for x in np.arange(ux0+8,ux1,15)]; s.box(((ux0+ux1)/2,(uy0+uy1)/2,uz+98),(ux1-ux0+10,uy1-uy0+12,5),'hutw',None,1.); [s.box((x,y,7),(16,16,14),'block','prop',.6) for x in(ux0+10,ux1-10) for y in(uy0+10,uy1-10)]
s.box((-846,uy0-2,uz+42),(38,3,80),'hutw',None,.6); s.cyl((-832,uy0-4.4,uz+40),1.8,3,'brass','Y',None,14,.3); s.box((-846,uy0-14,KH+3),(46,22,8),'plankd','prop',.5); s.box((-846,uy0-13,uz-1),(44,20,2),'plankd','prop',.3)
def pane(x,y,z,w,h,f,m='warmw',fr='trim',lm='near'):     # a lit window: f the way it looks along y
    P=[(x-w/2,y+f*.6,z-h/2),(x+w/2,y+f*.6,z-h/2),(x+w/2,y+f*.6,z+h/2),(x-w/2,y+f*.6,z+h/2)]; o=mesh('pn',P,[(0,1,2,3) if f<0 else (3,2,1,0)],None,False); uv=o.data.uv_layers.new(name='uv0'); T_=((0,0),(1,0),(1,1),(0,1))
    for p in o.data.polygons:
        for li in p.loop_indices: uv.data[li].uv=T_[o.data.loops[li].vertex_index]
    s.add(o,m,None,'none' if m!='glassd' else lm)
    if fr:
        for e in(1,-1): s.box((x+e*(w/2+2),y+f*1.6,z),(5,3.4,h+8),fr,None,.3,lm=lm); s.box((x,y+f*1.6,z+e*(h/2+2)),(w+8,3.4,5),fr,None,.3,lm=lm)
        s.box((x,y+f*1.4,z),(2,2.2,h),fr,None,0,lm=lm); s.box((x,y+f*1.4,z),(w,2.2,2),fr,None,0,lm=lm)
pane(-940,uy0-1.6,uz+56,64,34,-1); light('AREA',(-940,uy0-12,uz+56),22000,(1.,.70,.36),40,(-940,uy0-90,uz))
s.box((-846,uy0-7,uz+88),(5,12,3),'iron',None,.5); s.lathe((-846,uy0-13,uz+84),[(7,0),(6.4,1),(2,5),(0,5.6)],'iron',None,20); ball(s,(-846,uy0-13,uz+83),2.8,'bulb',lm='none'); s.glow((-846,uy0-13,uz+82),WARM,4,.9); light('POINT',(-846,uy0-15,uz+78),42000,(1.,.70,.36),3)
bx,by=-806,262; s.lathe((bx,by,KH),[(0,0),(11.4,0),(12,1),(12,10),(12.7,11),(12,12),(12,23),(12.7,24),(12,25),(12,36),(11,36),(10.6,24),(0,24)],'rust','prop',30); ball(s,(bx,by,KH+25),9.6,'embers',(1,1,.35),None,20,'none'); [s.box((bx+4*math.cos(a),by+4*math.sin(a),KH+33),(3.4,3.4,26),'barkt',None,.4,(.35*math.cos(a+1.2),.35*math.sin(a+1.2),a)) for a in(0,2.1,4.2)]; s.glow((bx,by,KH+42),'#ff8a2c',9,1.1,'fire'); light('POINT',(bx,by,KH+50),64000,(1.,.52,.18),6); s.meta['barrel']=[bx,by]
for x,y,rz in((-834,290,.5),(-778,238,-1.9)): s.box((x,y,KH+11),(22,17,20),'plank','prop',.5,(0,0,rz)); [s.box((x,y,KH+z),(22.4,17.4,2),'plankd',None,.2,(0,0,rz)) for z in(4,18)]      # two crates to sit on
s.cyl((-834,290,KH+24.4),2.2,7,'xgreen','Z','prop',18,.4); s.cyl((-834,290,KH+28.6),1.6,2,'chrome','Z',None,16,.3); s.box((-772,242,KH+22.4),(12,8,3.2),'tapey',None,1.,(0,0,.4))
# the dog's place: half a tyre with a blanket and everything it ever brought home
gx,gy=-905,232; s.lathe((gx,gy,KH),[(26,0),(34,2),(37,7),(35,13),(29,15),(25,12),(24,6),(25,2)],'rubber','prop',44); X,Y=np.meshgrid(np.linspace(0,1,9),np.linspace(0,2*np.pi,34),indexing='ij'); s.sheet(gx+27*X*np.cos(Y),gy+27*X*np.sin(Y),KH+1.6+5.5*X**3+.7*np.sin(Y*5)*X+.5*np.sin(X*9),'tarp','cloth','near'); s.meta['basket']=[gx,gy]
s.lathe((gx+58,gy+36,KH),[(0,0),(9,0),(10,2),(8.4,7),(7.8,7),(8.6,2),(0,1.6)],'hydr','prop',28); s.cyl((gx+58,gy+36,KH+4.4),8,.6,'puddle','Z',None,24,0)
bk=(-884,170); s.lathe((*bk,KH),[(0,0),(5.4,0),(5.6,2),(5.0,10),(5.6,19),(5.0,19),(4.4,10),(0,8)],'hydr','prop',26); ball(s,(bk[0]+7,bk[1]+1.4,KH+4),5.2,'hydr',(1.7,1,.8),None,22); s.box((bk[0]+4,bk[1]+.8,KH+.8),(23,10.4,1.6),'rubber','prop',.7,(0,0,.2))
ball(s,(-916,176,KH+4.2),7.6,'stones',(1,.96,.56),'prop',26); s.lathe((-916,176,KH+7.4),[(3.6,0),(2.4,-.7),(0,-1.1)],'barkt',None,20)
s.cyl((-806,175,KH+2.6),1.7,13,'trim','X','prop',16,.2,rot=(0,0,.5)); [ball(s,(-806+e*7*math.cos(.5)-f*2.1*math.sin(.5),175+e*7*math.sin(.5)+f*2.1*math.cos(.5),KH+2.7),2.7,'trim',(1,1,1),None,16) for e in(1,-1) for f in(1,-1)]
s.box((-784,197,KH+1.1),(20,8.4,2.2),'tarp','prop',1.,(0,0,-.7)); ball(s,(-784+4.4*math.cos(.7),197-4.4*math.sin(.7),KH+3),4.6,'tarp',(1.25,1,.9),None,22); ball(s,(-784+5.4*math.cos(.7),197-5.4*math.sin(.7),KH+7.2),2.,'winf',(1,1,1),None,16)
# ---- the big machines
def track(x,y,rz,L=92,z=0):
    C,Sn=math.cos(rz),math.sin(rz); pr=[(math.cos(a)*13+(L/2-13)*(1 if math.cos(a)>0 else -1),13+13*math.sin(a)) for a in np.linspace(0,2*np.pi,28,endpoint=False)]
    V_=[(x+u*C-e*9*Sn,y+u*Sn+e*9*C,z+h) for e in(-1,1) for u,h in pr]; k=len(pr); o=mesh('tk',V_,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],None,False); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); s.add(o,'rubber','prop')
    [s.cyl((x+u*C-e*9.4*Sn,y+u*Sn+e*9.4*C,z+13 if abs(u)>30 else z+7),9 if abs(u)>30 else 5,1.4,'galv','Y',None,18,.2,rot=(0,0,rz)) for u in(-L/2+13,-14,0,14,L/2-13) for e in(1,-1)]
ex,ey,ez=-985,-20,float(gz(-985,-20)); er=-1.95; C,Sn=math.cos(er),math.sin(er); E=lambda a,b,c:(ex+a*C-b*Sn,ey+a*Sn+b*C,ez+c)
[track(*E(0,b,0)[:2],er,104,ez) for b in(-31,31)]; s.box(E(0,0,20),(60,44,14),'iron','prop',2,(0,0,er)); s.cyl(E(0,0,30),24,8,'iron','Z',None,30,.4); s.box(E(-14,0,50),(84,72,34),'digger','prop',4,(0,0,er)); s.box(E(-44,0,56),(22,74,40),'digger','prop',6,(0,0,er)); s.box(E(16,20,84),(40,30,62),'digger','prop',4,(0,0,er)); s.box(E(37,20,88),(1.4,25,42),'glassd',None,.2,(0,0,er)); [s.box(E(16,20+e*15.4,90),(30,1.4,36),'glassd',None,.2,(0,0,er)) for e in(1,-1)]
arm=[E(24,-10,62),E(74,-10,150),E(120,-10,170)]; s.tube(arm,9,'digger',False,'prop',8); s.tube([E(120,-10,170),E(150,-10,92)],7,'digger',False,'prop',8); s.tube([E(38,-10,64),E(70,-10,128)],3,'chrome',res=8); s.tube([E(92,-10,170),E(134,-10,150)],2.6,'chrome',res=8)
bp=[(0,0),(-6,-14),(4,-30),(24,-38),(34,-34),(16,-24),(12,-8),(10,4)]; V_=[E(148+a,-10+e*17,84+b) for e in(-1,1) for a,b in bp]; k=len(bp); o=mesh('bk',V_,[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],None,False); b_=bmesh.new(); b_.from_mesh(o.data); bmesh.ops.recalc_face_normals(b_,faces=b_.faces); b_.to_mesh(o.data); b_.free(); s.add(o,'iron','prop'); [s.box(E(184,-10+e*8.5,48),(12,3.4,3),'galv',None,.4,(0,.5,er)) for e in(-1.6,-.5,.5,1.6)]
def pipec(x,y,z,rz,L=118,R_=15.,th=3.,m='mortar',col='prop'):      # a concrete pipe one can drive through
    C,Sn=math.cos(rz),math.sin(rz); n=30; a=np.linspace(0,2*np.pi,n,endpoint=False); L2=L/2; pr=[(-L2,R_),(L2,R_),(L2,R_+th),(-L2,R_+th)]; V_=[(x+u*C-q*math.cos(t)*Sn,y+u*Sn+q*math.cos(t)*C,z+R_+th+q*math.sin(t)) for u,q in pr for t in a]; F=[(i*n+j,i*n+(j+1)%n,((i+1)%4)*n+(j+1)%n,((i+1)%4)*n+j) for i in range(4) for j in range(n)]; o=mesh('pc',V_,F,None,True); o.data.shade_smooth_by_angle(angle=.7) if hasattr(o.data,'shade_smooth_by_angle') else None; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return s.add(o,m,col,'near')
zb=lambda x,y:float(gz(x,y))-.6
for u in(0,37,74): pipec(-1024+u,120,zb(-1000,120),math.pi/2)
for u in(18.5,55.5): pipec(-1024+u,120,zb(-1000,120)+31.6,math.pi/2)
[s.box((-1024+u,120+e*40,KH+3),(9,7,7),'plankd','prop',.6) for u in(-24,98) for e in(1,-1)]; pipec(-700,-20,zb(-700,-20)-1.2,.55,126)      # one lies by itself in the way
s.box((-700+math.cos(.55)*62.4,-20+math.sin(.55)*62.4,zb(-700,-20)-1.2+18),(1.6,31,31),'tarp','prop',.2,(0,0,.55))
# mixer, barrow, sacks, ladder, planks, reels, the blue box nobody wants to go into
mx,my=-612,168; mz=float(gz(mx,my)); [s.cyl((mx+e*13,my-14,mz+7),7,3,'rubber','X','prop',22,.4) for e in(1,-1)]; [s.tube([(mx+e*12,my-14,mz+7),(mx+e*9,my+4,mz+34)],1.4,'digger',res=6) for e in(1,-1)]; [s.tube([(mx+e*12,my+20,mz),(mx+e*9,my+2,mz+34)],1.4,'digger',res=6) for e in(1,-1)]; o=s.lathe((mx,my,mz+36),[(0,-15),(9,-14),(15,-5),(15.6,3),(13,9),(9,17),(8.2,17),(12,8),(14.4,3),(13.8,-4),(0,-12)],'net','prop',30); o.rotation_euler=(-.75,0,.3); s.box((mx-15,my+2,mz+30),(9,14,14),'iron','prop',1.)
def barrow(x,y,rz): z=float(gz(x,y)); C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,z+c); s.cyl(P(24,0,8),8,5,'rubber','Y','prop',24,.6,rot=(0,0,rz)); V_=[P(*q) for q in((-16,-9,16),(14,-7,14),(14,7,14),(-16,9,16),(-24,-15,30),(24,-12,28),(24,12,28),(-24,15,30))]; s.add(mesh('bw',V_,[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0),(3,2,1,0),(1,5,4,0),(2,6,5,1),(3,7,6,2),(0,4,7,3)],None,False),'galv','prop'); [s.tube([P(24,b*.4,8),P(-12,b,15),P(-46,b*1.1,22)],1.1,'hydr',False,None,6) for b in(-11,11)]; [s.tube([P(-14,b,15),P(-18,b,0)],1.,'galv',res=5) for b in(-10,10)]
barrow(-462,-150,2.5); [s.box((-486+(k%2)*9,-22+0*k+262-0,KH+4+k*7.4),(40,25,7),'page',None,2.6,(0,0,.1*(k%3-1))) for k in range(4)] if False else None
for k in range(5): s.box((-640+(k%2)*3,96,float(gz(-640,96))+4+k*7),(38,25,7.2),'page','prop' if k==4 else None,2.6,(0,0,.08*(k%3-1)))
s.box((-640,96,float(gz(-640,96))+17),(40,27,34),None,'prop',0,lm='phys')
[s.box((-215+i*4,150+i*2,8+i*2.6),(9,190,2.2),'plank' if i%2 else 'plankd','prop',.2,(0,0,.02*i)) for i in range(5)]
def reel(x,y,rz,R_=24): z=float(gz(x,y)); [s.cyl((x+e*11*math.cos(rz),y+e*11*math.sin(rz),z+R_),R_,2.6,'plankd','X','prop',30,.3,rot=(0,0,rz)) for e in(1,-1)]; s.cyl((x,y,z+R_),R_*.55,20,'cone','X','prop',24,.2,rot=(0,0,rz))
reel(-250,-10,.8); reel(-1020,-300,.3,20)
lx,ly=-590,372; s.box((lx,ly,KH+50),(46,46,96),'blueb','prop',2.4); s.box((lx,ly-23.6,KH+48),(34,1.4,82),'blueb',None,.8); s.box((lx,ly-24.6,KH+74),(12,.8,3),'winf',None,.2); s.box((lx,ly,KH+101),(48,48,7),'winf',None,3.); s.cyl((lx+12,ly-25,KH+50),1.6,2,'hydr','Y',None,14,.2); s.meta['loo']=[lx,ly]
s.tube([(-233,86,KH),(-252,86,Z1+28)],1.3,'plank',res=6); s.tube([(-233,64,KH),(-252,64,Z1+28)],1.3,'plank',res=6); [s.cyl((-233-19*t,75,KH+t*(Z1+22)),.9,22,'plank','Y',None,8,0) for t in np.arange(.06,1,.085)]
# the box with the padlock (src/open/site puts the lock on it)
tx,ty=-786,378; s.box((tx,ty,KH+13),(44,24,26),None,'prop',0,lm='phys'); s.box((tx,ty,KH+1.5),(44,24,3),'digger',None,.6); s.meta['chest']=[tx,ty,KH+25.4]      # the lid is no part of the room, it opens
[s.box((tx,ty+e*11.2,KH+14.2),(44,1.6,22.4),'digger',None,.5) for e in(1,-1)]; [s.box((tx+e*21.2,ty,KH+14.2),(1.6,20.8,22.4),'digger',None,.5) for e in(1,-1)]; s.box((tx-1,ty,KH+6.5),(38,18,7),'net',None,3.); s.tube([(tx+12,ty+7,KH+10.6),(tx+17,ty-6,KH+11.4)],.9,'galv',res=6); s.cyl((tx+17.4,ty-7,KH+11.4),2.4,1.4,'galv','Z',None,10,.2)
# the light on its mast that somebody forgot to turn off
fx,fy=-345,-215; fz=float(gz(fx,fy)); [s.tube([(fx+34*math.cos(a),fy+34*math.sin(a),float(gz(fx+34*math.cos(a),fy+34*math.sin(a)))),(fx,fy,fz+44)],1.6,'galv',False,'prop',6) for a in(.4,2.5,4.6)]; s.cyl((fx,fy,fz+96),1.7,192,'galv','Z','prop',12,.1); d=Vector((-470-fx,40-fy,-fz-70)).normalized()
for e in(1,-1): c=Vector((fx,fy,fz+188))+Vector((-d.y,d.x,0)).normalized()*e*15; rz=math.atan2(d.y,d.x); s.box(tuple(c),(9,24,17),'iron',None,1.2,(0,.5,rz)); s.box(tuple(c+d*4.8),(1,21,14),'flood',None,0,(0,.5,rz),lm='none')
s.box((fx,fy,fz+188),(3,40,3),'galv',None,.4,(0,0,math.atan2(d.y,d.x))); s.glow((fx+d.x*8,fy+d.y*8,fz+186),'#fff0d0',12,1.3); o=light('SPOT',(fx+d.x*10,fy+d.y*10,fz+186),1500000,(1.,.90,.70),5,(-470,70,40)); o.data.spot_size=1.5; o.data.spot_blend=.7
# cones and little lamps round the hole in the fence
def cone(x,y,z): s.box((x,y,z+.8),(15,15,1.6),'cone','prop',.4); s.lathe((x,y,z+1.6),[(6,0),(4.1,10),(0,10)],'cone','prop',26); s.lathe((x,y,z+11.6),[(4.1,0),(2.8,7),(0,7)],'winf','prop',26); s.lathe((x,y,z+18.6),[(2.8,0),(1.3,8),(0,8.4)],'cone','prop',26)
for x,y in((-335,-95),(-300,-318),(-590,-20),(-385,-128),(-620,398),(-782,398)): cone(x,y,float(gz(x,y)))
# ---- Mill Road
RS,RN=452,620; FAR=2300; NX=lambda a,b,y0,y1,z,m,lm='floor',col='tile',n=8:flatp(s,a,b,y0,y1,z,m,lm,col,n)
NX(X0,X1,RS,RN,0,'asphalt',n=22); NX(X0,X1,404.4,RS-3,KH+.06,'slabs',n=14); NX(X0,X1,RN+3,664,KH,'slabs',n=14)
for y in(RS-1,RN+1): s.box((0,y,KH/2),(X1-X0,5,KH+.24),'kerb','prop',.8)
for a,b in((X0-FAR,X0),(X1,X1+FAR)): NX(a,b,RS,RN,0,'asphalt','far',None); NX(a,b,360,RS-3,KH,'slabs','far',None); NX(a,b,RN+3,720,KH,'slabs','far',None); [s.box(((a+b)/2,y,KH/2),(FAR,5,KH+.2),'kerb',None,0,lm='far') for y in(RS-1,RN+1)]
def line_(x,y,a,b,lm='share',m='winf'): s.box((x,y,.03),(a,b,.12),m,None,0,lm=lm)
for x in range(X0+30,X1-60,130):
    if not 360<x<470: line_(x+30,536,64,5)
for x in list(range(X1+40,X1+1500,130))+list(range(X0-1500,X0-40,130)): line_(x,536,64,5,'far')
CRX=420; [line_(CRX,RS+12+i*24,46,13) for i in range(7)]; [line_(CRX-46-0*i,RS+8+i*22,7,14) for i in range(4)]      # where people cross
# the bridge over the creek: an arch with bars in it, a wall to look over
bxm=float(XC(412)); s.box((bxm-104,416,-22),(8,14,66),None,'prop',0,lm='phys'); holes=[]; n=26; R_=46; cz=-46
V_=[];F=[]; us=[bxm-R_*math.cos(math.pi*i/n) for i in range(n+1)]; zs=[cz+R_*.78*math.sin(math.pi*i/n) for i in range(n+1)]
for u,z in zip(us,zs): V_+=[(u,413,z),(u,413,KH+4)]
F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]; o=mesh('ar',V_,F,None,False); s.add(o,'stones',None); [s.box((bxm+e*(R_+42),413.8,-24),(84,1.6,60),'stones','prop',0) for e in(1,-1)]; s.box((bxm,418,BED+4),(2*R_,6,14),'stones','prop',.6)
V_=[];[V_.extend([(u,412,z),(u,470,z)]) for u,z in zip(us,zs)]; s.add(mesh('ar2',V_,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],None,True),'stonew',None); s.box((bxm,471,-34),(110,1,60),'black',None,0); [s.cyl((bxm+u,416,-30),1.4,54,'iron','Z',None,10,0) for u in np.arange(-40,41,10)]; s.box((bxm,416,-30),(2*R_,4,60),None,'prop',0,lm='phys')
for y,a,b in((408,bxm-112,bxm+112),(666,bxm-112,bxm+112)):
    s.box(((a+b)/2,y,KH+15),(b-a,9,30),'stones','prop',.8); s.box(((a+b)/2,y,KH+32),(b-a+6,13,5),'block',None,1.); [s.box((x,y,KH+20),(17,17,42),'stones','prop',.8) for x in(a,b)]; [s.lathe((x,y,KH+41),[(9,0),(9,2),(5,4),(6,8),(5,12),(0,14)],'block',None,18) for x in(a,b)]
# the terminus: a glass shelter, a bench, the sign
BX=-455; s.box((BX,416,KH+92),(96,34,3),'glassd',None,.4); [s.box((BX+a*46,402+b*28,KH+46),(3,3,92),'iron','prop',.3) for a in(1,-1) for b in(0,1)]; s.box((BX,401.6,KH+50),(90,1,72),'glassd','prop',0); bench(s,BX-8,412,math.pi/2,66); s.cyl((BX+76,440,KH+60),2.,120,'iron','Z','prop',14,.2); sign(s,'busstop',(BX+76,440,KH+112),26,26,0,'art3',.9,'iron',both=True); sign(s,'adbus',(BX,402.6,KH+58),70,16.8,math.pi/2,'art3l',.6,'black'); light('AREA',(BX,414,KH+88),16000,(.86,.92,1.),30,(BX,414,0)); s.glow((BX,414,KH+89),'#dfeaff',5,.5); s.box((BX,414,KH+89.6),(40,6,1.6),lampm(s,'tubel','#dfeaff',7,4),None,0,lm='none')
for e in(1,-1): lost(s,(BX+46*e-e*2.2,430,KH+52),math.pi if e>0 else 0,13)
# street lamps, tall, leaning over the road
def tall(x,sg,lm='near',lit=True):    # sg 1: stands in the south
    y=RS-14 if sg>0 else RN+14; s.lathe((x,y,KH),[(0,0),(6,0),(5.6,10),(3.6,13),(2.6,262)],'iron','prop' if lm=='near' else None,16 if lm=='near' else 8,lm); s.tube([(x,y,KH+260),(x,y+sg*6,KH+276),(x,y+sg*24,KH+286),(x,y+sg*50,KH+288)],2.0,'iron',res=8,lm=lm); s.box((x,y+sg*60,KH+287),(12,28,5),'iron',None,1.4,lm=lm); s.box((x,y+sg*60,KH+283.6),(8,22,1.8),'sodium',None,0,lm='none'); s.glow((x,y+sg*60,KH+281),SOD,8,.9)
    if lit: light('POINT',(x,y+sg*60,KH+274),330000,rgb(SOD)[:3],5)
LAMPS=((-1010,1),(-820,-1),(-560,1),(-330,-1),(-130,1),(120,-1),(330,1),(560,-1),(770,1),(985,-1)); [tall(x,sg) for x,sg in LAMPS]; [tall(x,sg,'far',False) for x,sg in((1200,1),(1420,-1),(1650,1),(1880,-1),(2110,1),(-1240,-1),(-1470,1),(-1700,-1))]
# lights for those who drive and those who walk
for x,y,rz in((CRX-62,RS-8,0),(CRX+62,RN+8,math.pi)): s.cyl((x,y,KH+80),3.2,160,'iron','Z','prop',16,.4); s.box((x,y,KH+146),(12,15,40),'iron',None,1.)
# ---- who lives along it
def leavesheap(x,y,R_,h,n,seed,ms=('aut0','aut1','aut2'),z=None): q=np.random.RandomState(seed); z=KH if z is None else z; L=[(x+R_*u*math.cos(t),y+R_*u*math.sin(t),z+h*(1-u*u)*q.uniform(.55,1.05)+.2) for u,t in zip(q.uniform(0,1,n)**.6,q.uniform(0,6.283,n))]; [leaves(s,L[i::3],k,(1.6,2.8),seed+i,tilt=.6) for i,k in enumerate(ms)]; s.lathe((x,y,z),[(R_*.92,0),(R_*.6,h*.55),(R_*.3,h*.8),(0,h*.88)],ms[0],'rug',20)
def home(cx,y,f,w,h,d,m,rf,lit,rise=110,win=((-.30,72),(.30,72),(-.30,176),(.30,176)),door=True,lm='far',chim=1,side=()):
    """a house front that looks along f; lit: which of its windows"""
    Y=lambda v:y-f*v; s.box((cx,Y(d/2),h/2),(w,d,h),m,'prop' if lm=='near' else None,0,lm=lm); ov=14; P=[(cx-w/2-ov,Y(-ov),h-ov*rise/(d/2)),(cx+w/2+ov,Y(-ov),h-ov*rise/(d/2)),(cx+w/2+ov,Y(d/2),h+rise),(cx-w/2-ov,Y(d/2),h+rise),(cx-w/2-ov,Y(d+ov),h-ov*rise/(d/2)),(cx+w/2+ov,Y(d+ov),h-ov*rise/(d/2))]; o=mesh('rf',P,[(0,1,2,3),(3,2,5,4)] if f<0 else [(3,2,1,0),(4,5,2,3)],None,False); s.add(o,rf,None,'far')
    for e in(1,-1): V_=[(cx+e*w/2,Y(0),h),(cx+e*w/2,Y(d),h),(cx+e*w/2,Y(d/2),h+rise)]; s.add(mesh('gb',V_,[(0,1,2) if e*-f>0 else (2,1,0)],None,False),m,None,'far')
    s.box((cx,Y(-ov-1),h-ov*rise/(d/2)-3),(w+2*ov+3,4,9),'trim',None,0,lm=lm); chim and s.box((cx+w*.3,Y(d*.4),h+rise*.9),(34,34,110),'bkM',None,0,lm='far')
    for i,(u,z) in enumerate(win): k=lit.get(i); pane(cx+u*w,y,z,46,56,f,k or 'glassd','trim',lm); k and light('AREA',(cx+u*w,y+f*10,z),(20000 if k=='warmw' else 8000),(1.,.70,.36) if k=='warmw' else (.45,.60,1.),40,(cx+u*w,y+f*90,z-70))
    for v,z,k in side:      # windows in the gable that looks to the building site
        P=[(cx-w/2-.8,Y(v)+a*23,z+b*28) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; o=mesh('gw',P,[(3,2,1,0)],None,False); uv=o.data.uv_layers.new(name='uv0'); [setattr(uv.data[li],'uv',((0,0),(1,0),(1,1),(0,1))[o.data.loops[li].vertex_index]) for p in o.data.polygons for li in p.loop_indices]; o.data.polygons[0].normal.x>0 and o.data.flip_normals(); s.add(o,k,None,'none' if k!='glassd' else lm); [s.box((cx-w/2-1.6,Y(v)+e*25,z),(3,5,64),'trim',None,0,lm=lm) for e in(1,-1)]; [s.box((cx-w/2-1.6,Y(v),z+e*30),(3,54,5),'trim',None,0,lm=lm) for e in(1,-1)]; s.box((cx-w/2-1.4,Y(v),z),(2,2,56),'trim',None,0,lm=lm)
    if door: s.box((cx,y+f*1.4,KH+58),(48,3,104),('doorr','doorgr','busblue')[int(abs(cx))%3],None,.4,lm=lm); [s.box((cx+e*27,y+f*2,KH+58),(6,4,110),'trim',None,0,lm=lm) for e in(1,-1)]; s.box((cx,y+f*2,KH+116),(62,4,7),'trim',None,0,lm=lm); s.box((cx,y+f*14,KH+4),(70,28,8),'block','prop',.6,lm=lm)
for cx,m,rf,lit in((262,'wa','rfB',{0:'warmw'}),(545,'wc','rfC',{3:'warmw',2:'warmw'}),(850,'bkM','rfA',{1:'tvw'}),(1130,'wb','rfB',{0:'warmw'}),(1420,'we','rfC',{2:'warmw'}),(1720,'wd','rfA',{0:'warmw',3:'warmw'}),(2020,'wa','rfB',{1:'warmw'})): home(cx,316,1,230,232,150,m,rf,lit,lm='near' if cx<1100 else 'far')
s.box((620,360,KH-.05),(980,96,.6),'lawn','grass',0,lm='near')
for cx in(262,545,850): NX(cx-20,cx+20,330,408,KH+.35,'slabs','near',None,3)
def pickets(a,b,y,step=11,h=44):
    n=int((b-a)/step); [s.box((a+(b-a)*(i+.5)/n,y,KH+h/2),(6.6,1.8,h-(i%2)*3),'trim',None,0) for i in range(n)]; [s.box(((a+b)/2,y-1.8,KH+z),(b-a,1.8,4.4),'trim',None,0) for z in(14,h-12)]; s.box(((a+b)/2,y,KH+60),(b-a,4,130),None,'prop',0,lm='phys')
def hedge(x0,x1,y0,y1,h=58,seed=1,lm='far'):
    s.box(((x0+x1)/2,(y0+y1)/2,KH+h/2),(abs(x1-x0)-5,abs(y1-y0)-5,h-3),'hedg','prop',3,lm=lm); q=np.random.RandomState(seed); a,b=abs(x1-x0),abs(y1-y0); n=int((a*h*2+b*h*2+a*b)/34); P=[]
    for _ in range(n): u,v,c=q.uniform(x0,x1),q.uniform(y0,y1),q.uniform(2,h); k=q.choice(5,p=np.array([b*h,b*h,a*h,a*h,a*b])/(2*b*h+2*a*h+a*b)); P.append(((x0,x1,u,u,u)[k],(v,v,y0,y1,v)[k],KH+(h if k==4 else c)))
    leaves(s,P[::2],'hedg2',(3.4,5.6),seed*5,lm); leaves(s,P[1::2],'hedg',(3.4,5.6),seed*5+1,lm)
hedge(66,136,397,409,50,3); pickets(140,240,404); pickets(284,522,404); hedge(568,716,396,408,52,4); pickets(716,828,404); hedge(874,1100,396,408,48,5); s.box((580,403,KH+90),(1040,4,170),None,'prop',0,lm='phys')
# across the road: the old mill, which gave the road its name, a wall with trees behind, a row of brick houses
def mill(x0,x1,y,h):
    s.box(((x0+x1)/2,y+110,h/2),(x1-x0,220,h),'bkM','prop',0,lm='near'); s.box(((x0+x1)/2,y-2,h-6),(x1-x0+8,8,14),'block',None,.8); [s.box((x,y-1.6,h/2),(16,5,h),'bkM',None,0) for x in np.linspace(x0+8,x1-8,8)]; w=(x1-x0-16)/7
    for i in range(7):
        for j in range(4):
            x=x0+16+w*(i+.5)-4; z=56+j*92
            if j==0 and i==3: s.box((x,y-1.4,58),(66,3,104),'plankd',None,.6); [s.box((x,y-3.4,z_),(66,2,6),'iron',None,.3) for z_ in(26,90)]; s.box((x,y-2,KH+112),(82,6,9),'block',None,.8); continue
            k={(5,2):'warmw',(1,3):'warmw'}.get((i,j)); pane(x,y,z,48,62,-1,k or 'glassd',None); [s.box((x+e*8,y-1,z),(1.6,1.6,62),'iron',None,0) for e in(-2,-1,0,1,2)]; [s.box((x,y-1,z+e*16),(48,1.6,1.6),'iron',None,0) for e in(-1,0,1)]; s.box((x,y-2.4,z-33),(58,7,5),'block',None,.5); s.box((x,y-1.6,z+36),(56,5,9),'bkN',None,.4)
    s.cyl((x1-60,y+150,h+120),20,260,'bkM','Z',None,24,.6,16,lm='far'); s.box((x0+120,y+120,h+50),(110,110,100),'bkM',None,0,lm='far')
    cx,cz=x0-34,20; [s.tube([(cx-0+math.cos(a)*92,y+30+e*17,cz+30+math.sin(a)*92) for a in np.linspace(0,2*np.pi,30,endpoint=False)],4,'barkt',True,None,6) for e in(1,-1)]; [s.box((cx+math.cos(a)*84,y+30,cz+30+math.sin(a)*84),(26,38,2.4),'plankd',None,.3,(0,-a,0)) for a in np.arange(0,6.28,6.2832/16)]; [s.tube([(cx,y+30+e*17,cz+30),(cx+math.cos(a)*92,y+30+e*17,cz+30+math.sin(a)*92)],3,'barkt',res=6) for e in(1,-1) for a in np.arange(0,6.28,6.2832/8)]
mill(-330,120,672,400); light('AREA',(-330+16+62*1.5-4,660,332),24000,(1.,.70,.36),44,(-250,560,200)); light('AREA',(-330+16+62*5.5-4,660,240),24000,(1.,.70,.36),44,(20,560,120))
s.box((-760,670,KH+34),(680,8,68),'bkM','prop',0); s.box((-760,670,KH+70),(684,13,5),'block',None,.8); s.box((-760,672,KH+90),(680,4,170),None,'prop',0,lm='phys')
for x0,x1,m,lit in((150,420,'bkN',{0:'warmw'}),(420,700,'bkM',{3:'warmw'}),(700,980,'bkN',{1:'warmw',2:'tvw'}),(980,1260,'bkM',{}),(1260,1540,'bkN',{0:'warmw'}),(1540,1820,'bkM',{2:'warmw'}),(1820,2100,'bkN',{3:'warmw'})): home((x0+x1)/2,672,-1,x1-x0,250,200,m,'rfA',lit,90,((-.32,72),(.30,72),(-.32,186),(.30,186)),True,'near' if x0<980 else 'far')
s.box((620,672,KH+90),(960,6,170),None,'prop',0,lm='phys')
# both ends of the road
for x,sg in((X0+6,1),(X1-6,-1)):
    s.box((x-sg*4,536,60),(4,270,160),None,'prop',0,lm='phys')
k=int(round((664-407)/16)); h=(664-407)/k; [s.box((X0+10,407+(q+.5)*h,KH+z if not RS<407+(q+.5)*h<RN else z),(1.8,h+.02,9),'hydr' if (q+j)%2 else 'winf','prop' if j==0 else None,.2) for j,z in enumerate((14,34)) for q in range(k)]; [s.box((X0+12,y,20),(3,3.4,42),'iron','prop',.4) for y in np.linspace(415,656,6)]
bigcar(s,'nickel',690,RN-26,0,math.pi,58,'#c3cad0',.36); bigcar(s,'biscuit',215,RN-26,0,math.pi,58,'#7fb8ae',.36); bigcar(s,'picnic',-700,RN-26,0,math.pi,58,'#8a4a3a',.36); bigcar(s,'midnight',960,RN-26,0,math.pi,58,'#33478a',.36)
def bin_(x,y,rz,m,k=1.35): C,Sn=math.cos(rz),math.sin(rz); s.lathe((x,y,KH+2),[(0,0),(9*k,0),(11.2*k,38*k),(0,38*k)],m,'prop',4); s.o[-1]['o'].rotation_euler=(0,0,rz+math.pi/4); s.box((x,y,KH+2+39.4*k),(18.5*k,19*k,2.6*k),m,'prop',.8,(0,.05,rz)); s.cyl((x-C*9*k,y-Sn*9*k,KH+3.4*k),3.4*k,19*k,'black','Y','prop',18,.3,rot=(0,0,rz))
bin_(176,646,-1.6,'leafg'); bin_(208,648,-1.5,'busblue'); bin_(730,648,-1.6,'leafg'); bin_(-1040,430,1.5,'busblue')
# ---- trees
def tree_(x,y,H,R_,cr,n,ms,seed,k=(6,10.5),col='prop',zb=None):
    zb=float(gz(x,y))-.5 if zb is None else zb; q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,18 if col else 9,endpoint=False); P=[]; zc=zb+H+cr*.36
    for z in (np.r_[np.linspace(0,8,4),np.linspace(14,H,8)] if col else np.linspace(0,H,4)): w=R_*(1-.55*z/H)+R_*.8*math.exp(-z/4.); P.append([(x+w*(1+.10*math.sin(5*t+z*.05))*math.cos(t)+math.sin(z*.03+seed)*1.5,y+w*(1+.10*math.sin(5*t+z*.05))*math.sin(t),z+zb) for t in a])
    v,f=grid(np.array(P),True); s.add(mesh('trunk',v,[g[::-1] for g in f],None,True),'barkt',col,'near' if col else 'far')
    for b in range(9 if col else 5): t=b*2.4+seed; z0=zb+H*q.uniform(.62,.98); L=cr*q.uniform(.7,1.1); up=L*q.uniform(.25,.7); u=np.linspace(0,1,6 if col else 3); s.tube([(x+(L*w)*math.cos(t+.3*w),y+(L*w)*math.sin(t+.3*w),z0+up*w**.8) for w in u],R_*.38*(1-u*.86),'barkt',False,None,6,'far')
    for j,m in enumerate(ms):
        c=[]
        for _ in range(n//len(ms)): d=q.normal(0,1,3); d/=np.linalg.norm(d); w=q.uniform(.35,1)**.45; c.append((x+d[0]*w*cr*1.25,y+d[1]*w*cr*1.25,zc+d[2]*w*cr*.8+3*math.sin(d[0]*7)))
        leaves(s,c,m,k,seed*7+j,'far')
RED,YEL,GRN=('aut0','aut1','aut2'),('ly0','ly1','aut1'),('lg0','lg1','ly1')
for x,y,H,cr,n,ms,sd in((100,330,150,92,2200,YEL,3),(98,-420,160,96,2200,RED,5),(-214,-405,140,84,1900,GRN,8),(113,-50,122,46,1300,RED,11),(-190,380,120,70,1500,YEL,14)): tree_(x,y,H,8.5,cr,n,ms,sd)
for x,y in((-1000,740),(-800,760),(-560,740),(-400,770)): tree_(x,y,160,9,100,1300,(RED,YEL,GRN)[int(abs(x))%3],int(abs(x)),(10,17),None,KH)
for x,y in((402,352),(700,350),(1010,356)): tree_(x,y,120,7,72,1500,(RED,YEL,GRN)[int(x)%3],int(x));
# ---- a tree house on the other side of the water, with nobody in it but its lights
TX0,TX1,TY0,TY1,TZ=40,104,-82,-18,84; k=8
for i in range(k): w=(TY1-TY0)/k; s.box(((TX0+TX1)/2-(i%3)*.8,TY0+(i+.5)*w,TZ-1.1),(TX1-TX0+(i%3)*1.6,w-.6,2.2),'plank' if i%3 else 'plankd',None,.3)
s.box(((TX0+TX1)/2,(TY0+TY1)/2,TZ-1.2),(TX1-TX0,TY1-TY0,2.4),None,'wood',0,lm='phys'); [s.box((x,(TY0+TY1)/2,TZ-5),(5,TY1-TY0+6,5.4),'plankd',None,.4) for x in(TX0+8,TX1-8)]; [s.tube([(110,-50+e*4,34),(TX0+10,-50+e*24,TZ-6)],2.6,'plankd',res=6) for e in(1,-1)]
for y in(TY0+1,TY1-1): [s.box((x,y,TZ+9),(2.6,2.6,18),'plankd',None,.3) for x in(TX0+2,TX0+22,TX0+42)]; [s.box((TX0+22,y,TZ+z),(44,1.8,4),'plank',None,.3,(0,.02*(1 if z>9 else -1),0)) for z in(7,16)]; s.box((TX0+30,y,TZ+20),(60,2.6,40),None,'prop',0,lm='phys')
for y in(TY0+8,TY1-8): s.box((TX1-20,y,TZ+17),(38,2.4,34),'board','prop',.3)
s.box((TX1-1.4,(TY0+TY1)/2,TZ+19),(2.4,TY1-TY0-14,38),'board','prop',.3); [s.box((TX1-21,(TY0+TY1)/2+e*14.6,TZ+40.5),(48,34,2.2),'digger','prop',.3,(-e*.42,0,0)) for e in(1,-1)]; s.box((TX1-39.6,(TY0+TY1)/2,TZ+33),(2,46,4),'plankd',None,.3)
BU=[(TX1-46,TY0+4+u*56,TZ+33-7*math.sin(math.pi*u)) for u in np.linspace(0,1,15)]; s.tube([(TX1-46,TY0+4+u*56,TZ+34.4-7*math.sin(math.pi*u)) for u in np.linspace(0,1,17)],.3,'black',res=4); [(ball(s,p,1.25,('bulb','hydr','bulb','xgreen')[i%4] if i%4 in(0,2) else 'bulb',(1,1,1.2),None,10,'none'),i%2 or s.glow(p,WARM,2.4,.8)) for i,p in enumerate(BU)]; light('POINT',(TX1-22,-50,TZ+28),30000,(1.,.70,.36),3); light('POINT',(TX1-52,-50,TZ+24),14000,(1.,.70,.36),3)
[s.tube([(66,TY1+1.5+e*0,TZ-2),(66,TY1+2.5,KH)],.6,'tapey',res=5) for e in(0,)]; [s.tube([(78,TY1+1.5,TZ-2),(78,TY1+2.5,KH)],.6,'tapey',res=5)]; [s.cyl((72,TY1+2,z),.9,13,'plankd','X',None,8,0) for z in np.arange(KH+8,TZ-4,9.5)]
# whoever comes sailing down from up there stays over the building site or the water
for p,q in(((-470,405,220),(1190,5,240)),((-470,-352,175),(1190,5,330)),((-1062,30,205),(5,770,270)),((119,-90,175),(5,1010,330))): s.box(p,q,None,'prop',0,lm='phys')
# ---- the way home, from up there: roofs and windows on the other side of the water, the lamps of Lullaby Lane, and one house with its light on
s.box((900,-140,KH-1),(1580,900,1),'lawn',None,0,lm='far'); s.box((900,-1050,KH-1),(2400,920,1),'lawn',None,0,lm='far'); s.box((-900,-1050,KH-1),(1500,920,1),'lawn',None,0,lm='far')
for cx,m,rf,lit in((580,'wb','rfA',{1:'warmw'}),(1000,'wa','rfB',{3:'warmw',0:'warmw'}),(1420,'wc','rfC',{2:'warmw'}),(1800,'wd','rfA',{0:'warmw'})): home(cx,100,1,300,246,176,m,rf,lit,130,((-.32,90),(.32,90),(-.32,190),(.32,190)),side=((52,190,'glassd'),(124,190,'warmw'),(88,290,'warmw' if cx==1000 else 'glassd')))
for cx,m,rf,lit in((-900,'wd','rfC',{1:'warmw'}),(-480,'wa','rfA',{}),(170,'bkN','rfA',{0:'warmw'}),(580,'we','rfB',{3:'warmw'}),(1000,'bkM','rfC',{0:'warmw',1:'warmw'}),(1420,'wb','rfB',{})): home(cx,-875,1,300,246,280,m,rf,lit,130,((-.32,90),(.32,90),(-.32,190),(.32,190)),side=((70,190,'warmw' if cx in(170,1000) else 'glassd'),(200,190,'glassd')))
def lantern(x,y,e=0): s.lathe((x,y,KH),[(0,0),(9,0),(9,4),(5,30),(2.8,190),(4,194),(0,196)],'iron',None,10,'far'); s.box((x,y,KH+208),(17,17,26),'bulb',None,0,lm='none'); s.glow((x,y,KH+208),WARM,8,.9); s.lathe((x,y,KH+221),[(15,0),(13,3),(4,14),(0,22)],'iron',None,8,'far'); e and light('POINT',(x,y,KH+186),e,(1.,.70,.36),7)
for x,y in((290,-347),(500,-347),(930,-347),(1330,-347),(700,-603),(1110,-603),(1540,-603)): lantern(x,y,90000)
lantern(-420,-355,120000); lantern(-840,-355,90000)   # on the pavement, clear of the fence
for x,y in((330,-300),(760,-290),(1210,-260),(330,-720),(820,-740),(1240,-700),(-700,-740),(-250,-760),(1200,230),(-1180,-200),(-1200,100),(-1190,330)): tree_(x,y,150,9,96,620,(RED,YEL,GRN)[int(abs(x))%3],int(abs(x))+7,(13,22),None,KH)
s.box((-1600,0,KH-1),(1080,1300,1),'lawn',None,0,lm='far')
# ---- leaves, puddles
def strew(n,x0,x1,y0,y1,seed,m=RED,k=(1.5,2.9),z=None,lm='share'):
    qz=np.random.RandomState(seed); L=[(x,y,(float(gz(x,y)) if z is None else z)+qz.uniform(.12,.6)) for x,y in zip(qz.uniform(x0,x1,n),qz.uniform(y0,y1,n))]; [leaves(s,L[i::len(m)],c,k,seed*3+i,lm,.22) for i,c in enumerate(m)]
strew(420,-1090,1090,410,446,1,z=KH); strew(420,-1090,1090,626,662,2,YEL,z=KH); strew(520,-1090,1090,RS+2,RN-2,3,z=0); strew(260,-1090,1090,RS+2,RS+16,4,z=0); strew(260,-1090,1090,RN-16,RN-2,5,YEL,z=0); strew(220,-1000,-420,-300,390,6); strew(160,-380,-150,-330,-60,7,YEL); leavesheap(300,430,20,9,700,3); leavesheap(1050,640,22,10,700,4)
def puddle(x,y,a,b,seed=1,z=None): z=float(gz(x,y)) if z is None else z; s.add(mesh('pud',[(x,y,z+.07)]+[(x+a*math.cos(t)*(1+.16*math.sin(3*t+seed)),y+b*math.sin(t)*(1+.2*math.sin(2*t+seed)),z+.07) for t in np.linspace(0,2*np.pi,40,endpoint=False)],[(0,1+i,1+(i+1)%40) for i in range(40)],None,False),'puddle',None,'share')
for i,(x,y,a,b) in enumerate(((-700,354,34,14),(-560,520,44,16),(-250,560,38,13),(60,500,46,14),(300,590,34,12),(620,505,42,15),(860,570,36,12),(-900,560,40,14),(-690,470,30,10))): puddle(x,y,a,b,i,KH+.05 if y<450 else 0)
# ---- a way round the site, for whoever needs a place to be put back to
s.course([[(-700,360,KH+.05,18,'pave'),(-690,250,KH+.1,18,'pave'),(-670,60,KH+.1,18,'pave'),(-660,-90,KH+.1,18,'pave'),(-560,-160,KH+.1,18,'pave'),(-420,-190,KH+.1,18,'pave'),(-300,-180,-10,18,'pave'),(-200,-190,-38,18,'pave'),(-90,-200,BED+.1,18,'pave'),(-160,-240,-46,18,'pave'),(-300,-260,-12,18,'pave'),(-430,-270,KH+.1,18,'pave'),(-560,-300,KH+.1,18,'pave'),(-720,-290,KH+.1,18,'pave'),(-770,-120,KH+.1,18,'pave'),(-790,80,KH+.1,18,'pave'),(-800,220,KH+.1,18,'pave'),(-770,330,KH+.1,18,'pave')]])
for i in range(len(s.P)): s.P[i,2]=float(gz(*s.P[i][:2]))+.05
for k_,x,y in(('can',-690,180),('cork',-560,-190),('ball',-300,120),('can',-100,-330),('can',340,474),('cork',-780,256)): s.prop(k_,x,y,float(gz(x,y)) if y<406 else 0,x*.1)
dome(s,'street',MOON,'#2a4272'); s.meta.update(title='The way home',walls=[X0,X1,Y0,Y1,420],dome=7.5,haze=[.046,.060,.115,.00055],hazeSun=[.17,.21,.33],heaps=HEAPS)
if __name__=='__main__': main(s,(-520,-40,30),nearsize=int(os.environ.get('NEAR',4096)),floorsize=int(os.environ.get('FLOOR',4096)),farsize=int(os.environ.get('FAR',2048)))
