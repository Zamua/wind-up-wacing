# THE BACKYARD, a warm night. The lawn itself is grown in the page (meta.lawn says where).
from mapkit import *
s=Room('yard',(-150,150,-110,110,112)); A=s.ART; r=s.rng; s.bg.inputs[0].default_value=rgb('#2c4a80'); s.bg.inputs[1].default_value=.20; s.meta.update(zs=[1.4,5,10,18,28,44,70],baseSurf='grass')
M('mown','lawn','#d6f0a0',1,0,34,'#5c7434',surf='grass'); M('siding','paint','#a9b4b8',.7,0,40,'#9aa5a8'); M('doorg','paint','#7c3a2c',.5,0,24); M('pwater','plain','#2f8fa8',.03,0,16,'#2a6f84',emit=.05); M('barkt','wood','#6d5641',1,0,16,'#5a4635',ns=2.2); M('leafl','paint','#5d9a3e',.6,0,14); M('canvasd','fabric','#7a4a30',.95,0,14); M('bag','quilt','#6f8fc8',1,0,30,'#50608a'); M('tyre','rubber','#191a1c',.8,0,6)
M('petaly','paint','#ffc23a',.6,0,14); M('petalf','paint','#e2a888',.6,0,14)
lamp(s,'winw','#ffa347',2.4,1.15); m=emis('curt','#c0561c',.8); m['k']='curt'; MATS['curt']=dict(tex='fabric',tint='#d2702c',rough=.95,metal=0,scale=14,avg='#c0561c',emit=.8); s.bm['curt']=m
lamp(s,'bulbw','#ffbe6a',8,6)
m=emis('canvasg','#ff7a24',.9); m['k']='canvasg'; MATS['canvasg']=dict(tex='fabric',tint='#ff9240',rough=.95,metal=0,scale=14,avg='#e07a3c',emit=1.0); s.bm['canvasg']=m; m=emis('canvasc','#ffd08a',.9); m['k']='canvasc'; MATS['canvasc']=dict(tex='fabric',tint='#ffe6bd',rough=.95,metal=0,scale=14,avg='#e9e2cf',emit=.75); s.bm['canvasc']=m
PC,PR=(84,52),34.; ra=lambda a:(PC[0]+PR*math.cos(math.radians(a)),PC[1]+PR*math.sin(math.radians(a)))
s.course([[(-34,-82,0,17,'tape'),(0,-82,0,17,'tape'),(40,-81,0,17,'tape'),(78,-77,0,16,'tape'),(102,-62,0,16,'tape'),(112,-46,0,16,'lawn'),(115.5,-37,0,15,'lawn'),(117.2,-28,.04,18.5,'plastic'),(118.3,-16,2.4,14,'plastic'),(119.4,-5,6.0,12,'plastic'),(120.6,16,12.6,12,'plastic'),(120.4,33,16.4,11.5,'plastic'),(*ra(-3),17.0,11.5,'plastic',2),(*ra(15),17.1,11.5,'plastic',5),(*ra(45),17.2,11.5,'plastic',6),(*ra(90),17.2,11.5,'plastic',6),(*ra(135),17.2,11.5,'plastic',6),(*ra(165),17.0,11.5,'plastic',4),(47.6,47,16.9,11.5,'plastic',1),(44.4,33,16.9,12,'plastic'),(42.6,14,9.2,12,'plastic'),(38.6,-2,2.0,12.5,'plastic'),(30,-12,.04,13,'plastic'),(18,-17,0,15,'lawn'),(9.5,-18,.03,18,'card'),(-6,-18,3.5,14,'air'),(-28,-17,0,16,'lawn'),(-42,-11,0,15,'lawn'),(-48,2,0,15,'lawn'),(-47,20,.05,13.5,'tent'),(-46,40,.05,13.5,'tent'),(-46,60,.05,13.5,'tent'),(-49,77,0,15,'lawn'),(-60,91,0,15,'lawn'),(-83,97,0,15,'lawn'),(-108,93,0,15,'lawn'),(-124,76,0,15,'lawn'),(-128,50,0,15,'lawn'),(-125,22,0,15,'lawn'),(-121,-4,0,15,'lawn'),(-121,-32,0,15,'lawn'),(-117,-56,0,16,'tape'),(-101,-75,0,16,'tape'),(-72,-82,0,17,'tape')]])
s.build('plastic'); s.startline()
x0,x1,y0,y1,H=s.B
def slab(x0,x1,y0,y1,z,m,lm='floor',col='wood',n=20): X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n),indexing='ij'); return s.sheet(X,Y,X*0+z,m,col,lm)
slab(x0,x1,-56,y1,0,'lawn','floor','grass',28); slab(x0,x1,y0,-56,0,'paving','floor','tile'); [s.box(((a+b)/2,-55.6,.05),(b-a,1.6,.7),'concrete',None,.2,lm='near') for a,b in((-150,-127),(-107,95.6),(119,150))]
for idx in s.segs(('lawn',)): s.sweep(idx,lambda w:[(w/2+.2,.035),(-w/2-.2,.035)],'mown',None,False,lm='share')
# ---- the house
s.box((0,-112,H/2),(320,4,H),'siding','prop',0,lm='far')
for z in range(4,112,6): s.box((0,-109.8,z),(300,.8,5.7),'siding',None,0,(.09,0,0),lm='far') 
def opening(a0,a1,z0,z1,lit=True,door=False):
    c=(a0+a1)/2; glowbox(s,(c,-109.0,(z0+z1)/2),(a1-a0,.4,z1-z0),'winw' if lit else 'black') if lit else s.box((c,-109.0,(z0+z1)/2),(a1-a0,.4,z1-z0),'black',None,0)
    for x in(a0-1.4,a1+1.4): s.box((x,-108.2,(z0+z1)/2),(2.8,2.4,z1-z0+5.6),'white','prop',.2)
    for z in((z0-1.4,z1+1.4) if not door else(z1+1.4,)): s.box((c,-108.2,z),(a1-a0+5.6,2.6,2.8),'white',None,.2)
    n=2 if a1-a0<34 else 4; [s.box((a0+(a1-a0)*i/n,-108.6,(z0+z1)/2),(1.2,1.4,z1-z0),'white',None,.1) for i in range(1,n)]; [s.box((c,-108.6,z0+(z1-z0)*i/3),(a1-a0,1.4,1.0),'white',None,.1) for i in(1,2)]
opening(-34,26,2,82,True,True); opening(70,112,40,80,True); opening(-112,-72,40,80,False)
[s.box((x,-108.75,z),(w,.25,h),'curt',None,0) for x,z,w,h in((-28.5,42,10,80),(20.5,42,10,80),(74,60,7,40),(108,60,7,40))]; [s.box((x,-108.7,80-6),(w,.3,10),'curt',None,0) for x,w in((91,42),)]
light('AREA',(-4,-106,44),24000,(1.,.66,.32),52,(-4,-60,0)); light('AREA',(91,-106,60),8000,(1.,.66,.32),30,(91,-60,0)); s.box((-4,-105,.9),(70,6,1.8),'concrete','prop',.3)
s.box((-52,-107,62),(3,3,8),'iron',None,.4); s.box((-52,-109,63),(1.6,2.4,1.6),'iron',None,.2); s.glow((-52,-104.4,60),'#ffc880',1.0,1.); light('POINT',(-52,-103,60),14000,(1.,.74,.42),1.2)
# ---- the fence
def picket(x,y,ax,h=62): s.box((x,y,h/2),(6.2,1.3,h) if ax=='x' else (1.3,6.2,h),'fence',None,.15,(r.uniform(-.008,.008),r.uniform(-.008,.008),0),lm='far')
for i in range(46): picket(-149+i*6.6,109,'x',62+r.uniform(-1,1))
for i in range(33):
    for sg in(1,-1): picket(sg*149,-104+i*6.6,'y',62+r.uniform(-1,1))
for z in(14,50): s.box((0,107.6,z),(300,1.6,4),'fence',None,.2,lm='far'); [s.box((sg*147.6,0,z),(1.6,220,4),'fence',None,.2,lm='far') for sg in(1,-1)]
s.box((0,109.5,30),(300,2,60),None,'prop',0,lm='phys'); [s.box((sg*149.5,0,30),(2,220,60),None,'prop',0,lm='phys') for sg in(1,-1)]
# sky: a dome that is drawn in the page
n=48; a=np.linspace(0,2*np.pi,n,endpoint=False); e=np.linspace(-.06,math.pi/2,13); P=np.array([[(300*math.cos(q)*math.cos(t),300*math.sin(q)*math.cos(t),230*math.sin(t)) for q in a] for t in e]); v,f=grid(P,True); o=mesh('dome',v,[g[::-1] for g in f],None,True); m=emis('night','#2a4272',.35); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#3b5a92',rough=1,metal=0,scale=60,avg='#2a4272',emit=.5); s.bm['nightsky']=m; o.visible_shadow=False; o.visible_diffuse=False; s.add(o,'nightsky',None,'none')
MD=Vector((.42,-.52,-.62)).normalized(); mo=s.lathe(tuple(-MD*285),[(15*math.sin(t),-15*math.cos(t)) for t in np.linspace(0,math.pi,13)],None,None,24); s.o.pop(); mm=emis('moonball','#fff3d8',9); mo.data.materials.append(mm); mo.visible_shadow=False; mo.visible_diffuse=False
# ---- the paddling pool
def ringz(R,z,nn=90): return [(PC[0]+R*math.cos(t),PC[1]+R*math.sin(t),z) for t in np.linspace(0,2*np.pi,nn,endpoint=False)]
for z,mt in((4.0,'pool'),(11.6,'poolw')): s.tube(ringz(PR,z),4.4,mt,True,'cloth',14)
for q in range(36): t=q*math.pi/18; [s.tube([(PC[0]+(PR+4.4*math.cos(b))*math.cos(t),PC[1]+(PR+4.4*math.cos(b))*math.sin(t),z+4.42*math.sin(b)) for b in np.linspace(-1.3,1.3,9)],.12,m) for z,m in((4.0,'poolw'),(11.6,'pool'))]
s.cyl((PC[0],PC[1],9.6),PR-1.5,.3,'pwater','Z','wet',80,0); s.cyl((PC[0],PC[1],4),PR-1,8,None,'Z','wet',30,0,lm='phys'); s.meta['pool']=[PC[0],9.8,-PC[1],PR-4.4]
def duckb(x,y,z,k,rz):
    C,Sn=math.cos(rz),math.sin(rz); e=lambda a,c,ra,m,sx=1,sy=1,sz=1,b=0:(lambda o:setattr(o,'rotation_euler',(0,0,rz)))(s.lathe((x+(a*C-b*Sn)*k,y+(a*Sn+b*C)*k,z+c*k),[(ra*k*math.sin(t),-ra*k*math.cos(t)) for t in np.linspace(0,math.pi,15)],m,None,28,scale=(sx,sy,sz))); e(0,.7,2.4,'duck',1.25,.98,.8); e(1.5,3.2,1.5,'duck'); e(3.0,3.0,.75,'orange',1.2,1.1,.42); [e(2.35,3.7,.27,'black',b=q*.85) for q in(1,-1)]; e(-2.7,1.6,.9,'duck',1.3,.8,1.); [e(-.3,1.3,1.4,'duck',1.1,.35,.75,q*2.0) for q in(1,-1)]
duckb(78,58,9.6,2.0,-2.4); s.tube([(98+4.6*math.cos(t),40+4.6*math.sin(t),10.4) for t in np.linspace(0,2*np.pi,40,endpoint=False)],1.5,'xred',True,None,10); [s.tube([(98+4.6*math.cos(t0+t)+1.54*math.cos(b)*math.cos(t0+t),40+4.6*math.sin(t0+t)+1.54*math.cos(b)*math.sin(t0+t),10.4+1.54*math.sin(b)) for b in np.linspace(-.9,2.6,9)],.42,'white') for t0 in(0,1.57,3.14,4.71) for t in(-.15,0.,.15)]
s.lathe((66,38,9.7),[(0,.4),(3,.4),(3.4,2.4),(3.0,2.4),(2.7,.9),(0,.9)],'xgreen',None,24); s.box((71,34,10),(1.2,6,.6),'xgreen',None,.2,(0,0,.7))
for y in(-9,5,20): i=s.near(120,y); z=s.P[i][2]-3.0; s.support('blocks' if z>3 else 'books',s.P[i][0],y,0,z,1.57)
for (x,y) in((44.2,29),(42.6,15)): i=s.near(x,y); s.support('books',s.P[i][0],s.P[i][1],0,s.P[i][2]-3.4,math.atan2(s.T[i][1],s.T[i][0]))
# ---- the hose, and the jump over it
def hose(pts,rr=.62): 
    P=np.array(pts,float); n=len(P); t=np.arange(n); u=np.linspace(0,n-1,n*8); Q=np.stack([np.interp(u,t,P[:,k]) for k in range(3)],1); ker=np.hanning(13); ker/=ker.sum(); Q2=np.stack([np.convolve(np.pad(Q[:,k],6,'edge'),ker,'valid') for k in range(3)],1); s.tube([tuple(p) for p in Q2],rr,'hose',False,'prop',8)
hose([(-14,-54,.7),(-15,-44,.7),(-9,-36,.7),(-11.6,-28,.7),(-12.8,-20,.7),(-12.2,-12,.7),(-10,-4,.7),(-4,4,.7),(4,9,.7),(13,12,.8)]); [s.tube([(-17+(8.6-q*.12)*math.cos(t),-40+(8.6-q*.12)*math.sin(t),.7+q*1.05) for t in np.linspace(0,2*np.pi,46,endpoint=False)],.62,'hose',True,'prop',8) for q in range(4)]
i0=s.near(-5,-18); s.box((1.2,-18,.35),(2.2,12,.7),'pine','prop',.2); s.box((-4.4,-18,1.25),(2.0,13.0,2.5),'pine','prop',.2)
s.cyl((-14,-54.5,3.4),.9,3,'gold','Y',None,18,.1); s.box((-1.4,-107.2,38),(1.3,1.6,7),'iron',None,.3); s.box((-1.4,-106,40),(6,1.0,1.2),'iron',None,.3)
# sprinkler
sx,sy=14,13; s.box((sx,sy,.6),(9,2,1.2),'xred','prop',.4); [s.cyl((sx+q*4,sy,.6),1.4,.8,'black','X',None,18,.1) for q in(1,-1)]; s.tube([(sx-4.4,sy,2.0),(sx-2,sy,2.8),(sx+2,sy,2.8),(sx+4.4,sy,2.0)],.55,'chrome'); s.meta['sprinkler']=[sx,2.9,-sy]
# ---- the tent
TX,Ta,Tb,HW,RZ=-49,24,70,23,42.
def flank(sg,Ya,Yb,m,m2):
    u=np.linspace(0,1,14); v_=np.linspace(0,1,11); U,V=np.meshgrid(u,v_,indexing='ij'); X=TX+sg*HW*(1-V)-sg*1.7*np.sin(np.pi*V)*np.sin(np.pi*U)*1.4; Y=Ya+(Yb-Ya)*U; Z=RZ*V-1.6*np.sin(np.pi*U)*V; n=5
    for q in range(n): k0,k1=q*13//n,(q+1)*13//n; s.sheet(X[k0:k1+1],Y[k0:k1+1],Z[k0:k1+1],m if q%2==0 else m2,None,'near',.18)
    P=np.stack([X,Y,Z],-1); v,f=grid(P); s.o.append(dict(o=mesh('tp',v,f,None,False),m=None,col='cloth',lm='phys',cm=(v.astype(np.float32),np.array([t for a,b,c,d in f for t in((a,b,c),(a,c,d))],np.int32)))); s.o[-1]['o'].hide_render=True
for sg in(1,-1): flank(sg,Ta,Tb,'canvasg','canvasc')
for y in(Ta,Tb):
    for sg in(1,-1):      # tied back flaps
        U,V=np.meshgrid(np.linspace(0,1,12),np.linspace(0,1,12),indexing='ij'); wd=(.34-.22*np.sin(np.pi*np.clip(V*1.0,0,1))**2)*(1-V)+.02; X=TX+sg*HW*(1-V)*(1-0*U)-sg*HW*wd*U*1.7; Y=y+(1 if y==Ta else -1)*(-.4-1.4*np.sin(U*9+V*2)*.5*(1-V)); s.sheet(X,Y,RZ*V,'canvasg',None,'near',.15)
s.cyl((TX,(Ta+Tb)/2,RZ+.2),.6,Tb-Ta+4,'oak','Y',None,14,.1)
for y in(Ta+2,(Ta+Tb)/2,Tb-2):
    for sg in(1,-1): V=.2; sg_=math.sin(math.pi*(y-Ta)/(Tb-Ta)); s.tube([(TX+sg*(HW*(1-V)-1.7*math.sin(math.pi*V)*sg_*1.4-.1),y,RZ*V-1.6*sg_*V),(TX+sg*(HW+8),y,1.6)],.16,'cream'); s.box((TX+sg*(HW+8),y,1.2),(.5,.5,3.4),'steel',None,.1,(0,sg*-.4,0))
s.box((TX,(Ta+Tb)/2,.01),(HW*2-1,Tb-Ta-.6,.06),'canvasd',None,0,lm='share')
# someone is asleep in there
bx=-63.5; Y_=np.linspace(28,66,34); 
P=np.array([[(bx+(5.4+.7*math.sin(y*.2))*math.cos(t)*(1.0 if y<62 else .8),y,max(.1,(4.6+1.0*math.sin((y-28)*.16)+(.35*math.sin(y*1.1+t*3)))*math.sin(t))) for t in np.linspace(0,math.pi,17)] for y in Y_]); v,f=grid(P); s.add(mesh('sb',v,[g for g in f],None,True),'bag','cloth')
for q in(1,-1): s.lathe((bx+q*2.0,25.6,3.2),[(2.0*math.sin(t),-3.0*math.cos(t)) for t in np.linspace(0,math.pi,13)],'cream','cloth',20,scale=(.9,.85,1.15)); s.lathe((bx+q*2.0,25.3,5.6),[(1.5*math.sin(t),-1.5*math.cos(t)) for t in np.linspace(0,math.pi/2,8)][::1],'pinr',None,18)
s.box((bx+1.2,66,2.0),(11,7,3.4),'cream','cloth',1.5,seg=4)
lx,ly=-35.6,50; s.cyl((lx,ly,.9),2.2,1.8,'xred','Z','prop',24,.3); s.cyl((lx,ly,4),1.7,4.6,'bulbw','Z',None,22,.3,lm='none'); s.cyl((lx,ly,6.9),2.2,1.4,'xred','Z',None,24,.3); s.tube([(lx-2,ly,7),(lx-1.6,ly,10),(lx+1.6,ly,10),(lx+2,ly,7)],.16,'steel'); s.glow((lx,ly,4),'#ffbf70',1.6,1.); light('POINT',(lx,ly,8.6),9000,(1.,.66,.30),1.6); light('POINT',(TX+2,44,26),15000,(1.,.62,.28),4)
s.artbox((-32.4,33,.35),(8,11,.4),{'+z':A['comic']},'page','paper',(0,0,.15),.02,gloss='art2'); s.artbox((-35,61,3.4),(4.4,3.2,6.8),{'*':A['juice']},'orange','prop',(0,0,.4),.1,gloss='art2'); s.tube([(-35,61,6.6),(-34.4,61.4,9)],.18,'pinw')
light('AREA',(TX,Ta-3,16),5200,(1.,.55,.22),20,(TX,-10,0)); light('AREA',(TX,Tb+3,16),5200,(1.,.55,.22),20,(TX,100,0)); [light('AREA',(TX+sg*(HW+3),47,14),2600,(1.,.5,.2),30,(TX+sg*60,47,0)) for sg in(1,-1)]
# ---- the old tree and its swing
tx,ty=-92,52; na,nz=72,40; ang_=np.linspace(0,2*np.pi,na,endpoint=False); P=[]
for z in np.r_[np.linspace(0,10,14),np.linspace(12,112,26)]:
    row=[]
    for t in ang_: base=11.5+5.2*math.exp(-z/5.5)*(1+.75*math.cos(5*t+.6))+.9*math.sin(9*t+z*.05)+.5*math.sin(17*t-z*.09)-z*.012; row.append((tx+base*math.cos(t),ty+base*math.sin(t),z))
    P.append(row)
v,f=grid(np.array(P),True); s.add(mesh('trunk',v,[g[::-1] for g in f],None,True),'barkt','wood')
for q in range(5):
    t0=-.12+q*2*math.pi/5; pts=[]; 
    for u in np.linspace(0,1,14): d=13+u*(5 if math.cos(t0)>.8 else 17 if math.cos(t0)>-.5 else 9); w=t0+.35*math.sin(u*3+q); pts.append((tx+d*math.cos(w),ty+d*math.sin(w),2.6*(1-u)**1.4-.9*u))
    pp=np.array(pts); 
    for i in range(13): s.tube([tuple(pp[i]),tuple(pp[i+1])],2.9*(1-i/15),'barkt',False,'wood',8)
for (a0,z0,L,up) in((.2,84,70,16),(2.2,90,60,18),(-1.6,80,52,12),(-.55,96,64,14),(3.6,94,44,16)):
    pts=[(tx+(6+L*u)*math.cos(a0+.25*u),ty+(6+L*u)*math.sin(a0+.25*u),z0+up*u**.8) for u in np.linspace(0,1,9)]
    for i in range(8): s.tube([pts[i],pts[i+1]],3.8*(1-i/9.5),'barkt',False,None,8,lm='far')
lv=np.random.RandomState(3); V_=[];F_=[]
for q in range(5200):
    a0=lv.uniform(0,6.28); d=lv.uniform(8,70)**1.0; c=(tx+d*math.cos(a0),min(106,ty+d*math.sin(a0)),lv.uniform(96,111)+6*math.sin(d*.2)); 
    if c[0]<-148: continue
    R_=Euler((lv.uniform(-.7,.7),lv.uniform(-.7,.7),lv.uniform(0,6.28))).to_matrix(); k=lv.uniform(1.6,3.0); i=len(V_); V_+=[tuple(Vector(c)+R_@Vector(p)*k) for p in((-1.3,0,0),(0,-.62,.12),(1.3,0,0),(0,.62,.12))]; F_+=[(i,i+1,i+2),(i,i+2,i+3)]
o=mesh('leaves',V_,F_,None,False); s.add(o,'leafl',None,'far'); MATS['leafl']['alpha']=0
# a tyre on two ropes: the page swings it (meta.swing)
s.meta['swing']=[-104,94,-93.5,7.4]; s.meta['sky']='yard'; s.meta['swingDir']=[1,0]; s.meta['mach']=dict(k='yard',hose=[-12.6,-6.5,5,31],spr=s.meta['sprinkler'],swing=s.meta['swing'])
# ---- the vegetable bed
bx0,bx1,by0,by1=-106,-62,-46,-8
for (c,d) in((((bx0+bx1)/2,by0,3.4),(bx1-bx0+2,2,6.8)),(((bx0+bx1)/2,by1,3.4),(bx1-bx0+2,2,6.8)),((bx0,(by0+by1)/2,3.4),(2,by1-by0,6.8)),((bx1,(by0+by1)/2,3.4),(2,by1-by0,6.8))): s.box(c,d,'deckw','prop',.3)
X,Y=np.meshgrid(np.linspace(bx0+1,bx1-1,40),np.linspace(by0+1,by1-1,34),indexing='ij'); s.sheet(X,Y,5.4+.6*np.sin(Y*.72)+fbm(X*.4,Y*.4,4)*1.2,'soil','cloth')
def leafcl(x,y,z,R,n,m,seed,lm='near',big=1.):
    q=np.random.RandomState(seed); V_=[];F_=[]
    for _ in range(n):
        d=q.normal(0,1,3); d/=np.linalg.norm(d); c=np.array((x,y,z))+d*R*q.uniform(.55,1)*np.array((1,1,.9)); R_=Euler((q.uniform(-.8,.8),q.uniform(-.8,.8),q.uniform(0,6.28))).to_matrix(); k=q.uniform(.9,1.6)*big; i=len(V_); V_+=[tuple(Vector(c)+R_@Vector(p)*k) for p in((-1.4,0,0),(-.3,-.7,.2),(1.4,0,-.1),(-.3,.7,.2))]; F_+=[(i,i+1,i+2),(i,i+2,i+3)]
    s.add(mesh('lv',V_,F_,None,False),m,None,lm)
for i,(x,y) in enumerate(((-98,-38),(-84,-38),(-70,-38))):
    s.cyl((x,y,20),.5,32,'pine','Z',None,10,0); [leafcl(x+math.sin(z)*1.4,y+math.cos(z*1.3)*1.4,z,4.6-z*.05,46,('leaf','leafd','leafl')[k%3],i*9+k) for k,z in enumerate((11,17,23,29))]
    for q in range(7): a,z=q*2.4+i,9+q*3; s.lathe((x+math.cos(a)*4.2,y+math.sin(a)*4.2,z),[(1.75*math.sin(t),-1.55*math.cos(t)) for t in np.linspace(0,math.pi,11)],'xred' if q%3 else 'tang',None,18); s.tube([(x,y,z+2.2),(x+math.cos(a)*2.4,y+math.sin(a)*2.4,z+3.0),(x+math.cos(a)*4.2,y+math.sin(a)*4.2,z+1.4)],.2,'leaf',res=4)
for i in range(9):
    x=-102+i*4.6; s.lathe((x,-17+math.sin(i)*.6,5.2),[(0,-2),(1.1,-.5),(1.25,.4),(.6,1.0),(0,1.1)],'tang',None,14); [s.tube([(x,-17,6),(x+math.cos(a)*1.6,-17+math.sin(a)*1.6,10),(x+math.cos(a)*3.2,-17+math.sin(a)*3.2,11.4)],.16,'leaf') for a in np.arange(i,i+6.2,1.05)]; leafcl(x,-17,10.4,2.6,16,'leafl',80+i,big=.6)
for i,x in enumerate((-101,-87,-73)): s.box((x,-26.6,8),(.5,.5,7),'pine',None,.1); s.artbox((x,-27,12.4),(6,.3,8.8),{'-y':A[f'seed{i}'],'+y':A[f'seed{i}']},'page',None,(-.12,0,.08*(i-1)),0,gloss='art2')
def gnome(x,y,z,rz,k=1.): 
    e=lambda pr,m,c=(0,0,0),sc=None:s.lathe((x+c[0]*k*math.cos(rz)-c[1]*k*math.sin(rz),y+c[0]*k*math.sin(rz)+c[1]*k*math.cos(rz),z+c[2]*k),[(a*k,b*k) for a,b in pr],m,'prop',26,scale=sc); ball=lambda R:[(R*math.sin(t),-R*math.cos(t)) for t in np.linspace(0,math.pi,11)]
    e([(0,0),(3.6,0),(4.2,1),(4.0,4.6),(2.9,8),(0,8.4)],'xblue'); e([(4.3,3.6),(4.35,4.6)],'black'); e(ball(2.5),'petalf',(0,0,9.8)); e([(2.9,10.6),(2.7,11.2),(1.5,15.6),(.5,19.6),(0,20)],'xred'); e(ball(.75),'petalf',(2.5,0,9.9)); e([(0,-4.2),(.7,-3.4),(2.0,-.6),(2.3,.8),(0,1)],'pinw',(1.0,0,8.6),(.9,1.05,1)); [e(ball(1.0),'petalf',(2.8,q*2.6,4.6)) for q in(1,-1)]; [e(ball(1.6),'bark',(2.4,q*1.7,.9),(1.4,1,.7)) for q in(1,-1)]; [e(ball(.3),'black',(2.25,q*.8,10.7)) for q in(1,-1)]
gnome(-56,-24,0,.35,1.15); gnome(140,-44,0,2.6,1.1)
# ---- patio things
gx,gy=66,-98; s.lathe((gx,gy,22),[(0,-7),(5,-6),(8,-2.4),(8.8,0),(8.8,.4)],'iron','prop',36); s.lathe((gx,gy,22.6),[(8.9,0),(8.6,3),(5.6,6.6),(1.4,8),(0,8.1)],'pinr',None,36); [s.tube([(gx+math.cos(a)*5,gy+math.sin(a)*5,17),(gx+math.cos(a)*9,gy+math.sin(a)*9,0)],.6,'steel',False,'prop') for a in(.5,2.6,4.7)]; s.cyl((gx,gy,31.4),.7,2.4,'black','Z',None,14,.2)
def pot(x,y,R,m='terra',fl='petal',seed=1): s.lathe((x,y,0),[(0,0),(R*.62,0),(R*.86,R*1.35),(R,R*1.35),(R,R*1.65),(R*.86,R*1.65),(R*.8,R*1.4),(0,R*1.35)],m,'prop',32); leafcl(x,y,R*2.3,R*.95,60,'leafd',seed); leafcl(x,y,R*2.7,R*.7,40,'leaf',seed+1); [flower(x+math.cos(a)*R*q,y+math.sin(a)*R*q,R*2.9+q*2,1.5,fl,a) for a,q in((.4,.6),(1.9,.4),(3.1,.7),(4.4,.5),(5.6,.65))]
def flower(x,y,z,R,m,rz=0,tilt=.35):
    n=9; V_=[];F_=[]; Mx=Matrix.Translation((x,y,z))@Euler((tilt,0,rz)).to_matrix().to_4x4()
    for q in range(n): a=2*math.pi*q/n; i=len(V_); V_+=[tuple(Mx@Vector((math.cos(a+d)*l*R,math.sin(a+d)*l*R,h*R))) for d,l,h in((0,.18,0),(-.30,.72,.10),(0,1.08,.02),(.30,.72,.10))]; F_+=[(i,i+1,i+2),(i,i+2,i+3)]
    s.add(mesh('fl',V_,F_,None,False),m,None); o=s.lathe((0,0,0),[(0,-.02*R),(.3*R,0),(.26*R,.12*R),(0,.2*R)],'duck',None,12); o.matrix_world=Mx
pot(-120,-99,9,seed=5); pot(-134,-88,7,seed=9); pot(44,-101,6.5,seed=13); pot(128,-96,10,seed=17)
def flip(x,y,rz,m): 
    n=40; pts=[(5.6*math.cos(t),(2.3+.35*math.cos(t))*math.sin(t)*(1-.18*math.exp(-((math.cos(t)+.15)/.35)**2)),0) for t in np.linspace(0,2*np.pi,n,endpoint=False)]; v=pts+[(a,b,.9) for a,b,_ in pts]; o=mesh('ff',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],None,False); o.location=(x,y,.02); o.rotation_euler=(0,0,rz); s.add(o,m,'prop'); C,Sn=math.cos(rz),math.sin(rz); [s.tube([(x+a*C-b*q*Sn,y+a*Sn+b*q*C,z) for a,b,z in((3.4,0,.9),(2.6,.9,2.2),(1.0,1.9,1.9),(-.6,2.3,.8))],.28,'xblue') for q in(1,-1)]
flip(-54,-97,.5,'tang'); flip(-46,-99,.9,'tang')
def chair(x,y,rz): 
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,c); [s.box(P(a*8.5,0,15.5),(1.3,18,2.0),'deckw','prop',.2,(0,0,rz)) for a in(1,-1)]; s.box(P(0,15.3,36),(17.6,1.0,2.6),'deckw','prop',.2,(-.28,0,rz)); [s.box(P(0,-9+q*4.5,17+.0*q),(19,3.8,1.1),'deckw','prop',.2,(0,0,rz)) for q in range(5)]; [s.box(P(-8+q*4,12+0,28),(3.4,1.1,30),'deckw','prop',.2,(-.28,0,rz)) for q in range(5)]; [s.box(P(a*10,b,9 if b>0 else 12),(1.8,3.4,18 if b>0 else 24),'deckw','prop',.2,(0,0,rz)) for a in(1,-1) for b in(-9,9)]; [s.box(P(a*10.4,0,24.4),(4.4,24,1.1),'deckw','prop',.2,(0,0,rz)) for a in(1,-1)]
chair(72,-36,2.7); chair(38,-40,3.5); gablecat(s,72,-36.5,18.1,1.2)
wx,wy=90,-20; s.lathe((wx,wy,0),[(0,.2),(6,.2),(6.4,1),(5.8,12),(5.2,13.4),(5.4,14)],'satin','prop',36); s.tube([(wx-5.6,wy,3),(wx-12,wy,8),(wx-17,wy,15)],1.1,'satin'); s.lathe((wx-17.6,wy,15.4),[(1.1,-1),(2.8,1.6),(0,2)],'satin',None,20); s.tube([(wx+5.6,wy,12),(wx+10.4,wy,12),(wx+10.6,wy,6),(wx+6,wy,3.4)],.6,'satin')
bb=(24,56,5.6); o=s.lathe(bb,[(5.6*math.sin(t),-5.6*math.cos(t)) for t in np.linspace(0,math.pi,21)],'pinw','prop',36); [s.lathe(tuple(Vector(bb)+Vector(d).normalized()*5.35),[(0,.34),(1.5,.26),(1.7,0)],'black',None,5).__setattr__('rotation_euler',Vector(d).to_track_quat('Z','Y').to_euler()) for d in((0,0,1),(1,.2,.35),(-.4,.95,.3),(-.75,-.5,.4),(.45,-.9,.3),(.1,.4,-1))]
s.box((20,78,9),(1.6,1.6,18),'pine','prop',.2,(0,0,.3)); s.artbox((20,76.8,19),(24,1.2,14),{'-y':A['keepoff']},'pine','prop',(0,0,.12),.1,gloss='art2')
s.artbox((140,84,11),(5,17,22),{'-x':A['birdseed']},'xgreen','prop',(0,0,.2),1.2,gloss='art2')
# washing line, a birdhouse on a post, a football goal made of two pots
s.cyl((134,96,30),1.4,60,'fence','Z','prop',14,.1); s.box((134,96,64),(13,13,13),'xred',None,.3); s.cyl((134,89.4,65),2.4,.5,'black','Y',None,24,0); [s.box((134+q*4.4,96,73),(11,15,1.2),'white',None,.1,(0,q*.75,0)) for q in(1,-1)]
# ---- flowers, mushrooms, daisies at the edges of the course, and small lights on sticks
q_=np.random.RandomState(12); idx=[i for g in s.segs(('lawn',)) for i in g]
def free(x,y,m=1.): d=np.hypot(s.P[:,0]-x,s.P[:,1]-y); i=int(np.argmin(np.where(s.P[:,2]<6,d,999))); return d[i]-s.Wd[i]/2>m
for c in range(120):
    i=idx[q_.randint(len(idx))]; sg=q_.choice((-1,1)); e=s.Wd[i]/2+q_.uniform(1.6,11); p=s.P[i]+s.R[i]*sg*e; x,y=p[0],p[1]
    if not free(x,y) or y<-52 or math.hypot(x-PC[0],y-PC[1])<PR+7 or (TX-HW-2<x<TX+HW+2 and Ta-2<y<Tb+2) or math.hypot(x-tx,y-ty)<17 or (bx0-3<x<bx1+3 and by0-3<y<by1+3): continue
    h=q_.uniform(4.6,8.4); lean=q_.uniform(-.8,.8); s.tube([(x,y,0),(x+lean*.4,y,h*.5),(x+lean,y,h)],.13,'leaf',res=3); flower(x+lean,y,h,q_.uniform(1.0,1.7),'petal' if c%4 else 'petaly',q_.uniform(0,6.28),q_.uniform(.1,.7))
    if c%9==0: s.lathe((x+2,y+1,0),[(0,0),(.5,0),(.42,2.2),(.4,2.4)],'pinw',None,14); s.lathe((x+2,y+1,2.2),[(1.9,0),(1.7,.7),(1.0,1.4),(0,1.7)],'xred',None,20)
for g in s.segs(('lawn',)):
    for c in range(6,len(g)-4,17):
        i=g[c]; sg=1 if (c//17)%2 else -1; p=s.P[i]+s.R[i]*sg*(s.Wd[i]/2+4.4)
        if not free(p[0],p[1],3.4) or bx0-3<p[0]<bx1+3 and by0-3<p[1]<by1+3: continue
        s.cyl((p[0],p[1],2.6),.24,5.2,'iron','Z','prop',10,0); s.lathe((p[0],p[1],5.2),[(0,0),(.7,.1),(.8,1.6),(0,1.7)],'bulbw',None,14,'none'); s.lathe((p[0],p[1],6.8),[(1.3,0),(.9,.6),(0,.9)],'iron',None,16); s.glow((p[0],p[1],6.0),'#ffd28a',.42,.9); light('POINT',(p[0],p[1],4.0),420,(1.,.74,.42),.5)
# upstairs, somebody turns the light on
hl=light('AREA',(-92,-106,60),130000,(1.,.78,.5),34,(-66,10,0)); hl2=light('SPOT',(-92,-103,66),5200000,(1.,.84,.58),3.0,(-62,16,0)); hl2.data.spot_size=.86; hl2.data.spot_blend=.3; s.hall+=[hl,hl2]; s.meta['door']=[-92,56,104]; s.meta['hallwin']=[[-92,60,108.72,40,40,math.pi]]
# strings of lamps from the house to the tree and the fence
for (a,b,c,d,z0,z1) in((-120,-109.7,-91,42.3,96,92),(60,-109.7,-84.6,49.6,96,93),(118,-109.7,148.6,100,92,58),(-85,60.1,40,108.5,90,58)):
    n=15; pts=[(a+(c-a)*q/n,b+(d-b)*q/n,z0+(z1-z0)*q/n-15*math.sin(math.pi*q/n)) for q in range(n+1)]; s.tube(pts,.13,'black',res=4)
    for q,p in enumerate(pts[1:-1]): s.glow((p[0],p[1],p[2]-1.3),'#ffc06a',.85,1.); light('POINT',(p[0],p[1],p[2]-2.4),3300,(1.,.68,.34),1.) if q%2 else None
moon(s,0,tuple(MD),2.7,(.52,.70,1.))
# fireflies
fr=np.random.RandomState(6)
for q in range(46): x,y=fr.uniform(-140,140),fr.uniform(-44,104); s.glow((x,y,fr.uniform(3,16)),'#c9ff5a',.26,1.0,tw=fr.uniform(.4,.9))
line(s,'can',.01,.03,2,10.4); line(s,'crayon',.05,.075,4,-10.4); line(s,'ball',.10,.11,1,10); line(s,'cork',.955,.98,4,-10.6)
s.meta.update(title='Backyard',key=[138,2.6,-20],moonDir=[MD.x,MD.z,-MD.y],lawn=dict(circles=[[PC[0],PC[1],PR+4.6],[tx,ty,14.5]],rects=[[TX-HW-.5,TX+HW+.5,Ta-1,Tb+1],[bx0-1,bx1+1,by0-1,by1+1],[-150,150,-111,-55]]))
if __name__=='__main__': main(s,(0,-30,18),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
