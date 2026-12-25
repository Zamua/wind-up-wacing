# The library at night. Between archive shelves that roll to and fro on rails, along the reading tables among the green lamps, over the tops of the bookcases, down a spiral slide and across a picture book whose page turns by itself. 1 unit = 1.75 cm.
from farkit import *
s=Room('library',(-182,192,-126,126,134)); rnd=random.Random(7)
TZ=36.; SZ=66.; CX,CY=74.,-35.; HR=25.; AX,AY0,AY1,AW=140.,-50.,10.,44.; BX,BY_=-82.,-60.      # tables, shelf tops, the spiral, the archive, the book on the floor
spiral=[]; th=np.arange(90,-451,-30)
for k,a in enumerate(th[1:]): u=(k+1)/(len(th)-1); spiral.append((CX+HR*math.cos(math.radians(a)),CY+HR*math.sin(math.radians(a)),SZ+.0-(SZ-21.)*(u**1.06),13,'plastic',22 if k<len(th)-3 else 12))
s.course([[(-20,-102,0,16,'tape'),(20,-102,0,16,'tape'),(62,-101.5,0,16.5,'tape'),(94,-97,0,18,'tape'),(118,-84,0,22,'tape'),(133,-67,0,34,'tape'),(AX,-50,0,42,'tape'),(AX,-34,0,42,'tape'),(AX,-6,0,42,'tape'),(AX,10,0,42,'tape'),(138,26,0,31,'tape'),(134,42,0,20,'tape'),(128,60,0,17,'tape'),(115,78,0,16,'tape'),(94,90,0,15,'tape'),(70,94,.02,14,'card'),(44,94,8.6,13,'card'),(4,94,23.4,13,'card'),(-24,94,33.6,13,'card'),(-36,94,35.7,13,'card'),(-44,94,TZ+.06,13.5,'ttape'),(-62,100.5,TZ,14,'ttape'),(-85,87.5,TZ,14,'ttape'),(-108,100.5,TZ,14,'ttape'),(-129,96,TZ,14,'ttape'),(-144,82,TZ,14.5,'ttape'),(-149,62,TZ,14,'ttape'),(-149.5,48,TZ,12.4,'ttape'),(-149.5,39,TZ+.06,13.6,'plastic',0),(-148.5,22,41,13,'plastic',-6),(-144,7,46.6,13,'plastic',-14),(-133,-5,52.6,13,'plastic',-17),(-117,-10,59,13,'plastic',-9),(-103,-10.4,63.8,13,'plastic',-2),(-94,-10.2,65.7,13,'plastic',0),(-87,-10,SZ+.06,13,'ttape'),(-66,-10,SZ,13,'ttape'),(-44,-10,SZ,13.5,'ttape'),(-37,-10,SZ+.1,14,'card'),(-28,-10,SZ+1.8,14.4,'card'),(-20,-10,SZ+4.2,15,'air'),(-10,-10,SZ+4.4,16.5,'air'),(-1,-10,SZ,17.5,'ttape'),(12,-10,SZ,16.5,'ttape'),(28,-10,SZ,12.8,'ttape'),(37,-10,SZ+.06,13.6,'plastic',0),(56,-10,SZ+.02,13,'plastic',8)]
  +spiral+[(40,-60,13.8,13,'plastic',3),(0,-60,7.0,13.5,'plastic',0),(-34,-60,2.7,14.5,'plastic',0),(-54,-60,1.7,15.5,'plastic',0),(BX+16,BY_,1.66,16,'ttape'),(BX,BY_,1.6,16,'ttape'),(BX-14,BY_,1.6,15.5,'ttape'),(BX-17,BY_,1.66,15,'card'),(-112,-60.4,.06,15,'tape'),(-128,-65,0,15,'tape'),(-137.5,-80,0,15,'tape'),(-129,-95,0,15,'tape'),(-110,-102,0,16,'tape'),(-80,-102.5,0,16,'tape'),(-50,-102,0,16,'tape')]])
sheet_of('library'); A=s.ART; x0,x1,y0,y1,H=s.B
M('lwall','plaster','#7f8f78',.9,0,50,'#6f7d69'); M('dark','wood','#6b3f26',.38,0,30,'#54301c'); M('darkr','wood','#7d4a2c',.36,0,30,'#643a22'); M('leather','plastic','#2c5a42',.5,0,24); M('lampg','plain','#1f8a56',.12,0,16,'#1f8a56',emit=.9); M('pagew','paint','#efe4c8',.85,0,24,'#e6dabd'); M('runner','fabric','#7a2230',1,0,12,'#6a1c28'); M('globem','plain','#d9a63a',.3,1,16); M('railm','plain','#aab0b6',.3,1,16)
s.build('plastic'); s.startline()
from functools import partial; spot_=partial(spot_,s); limb=partial(limb,s); loft=partial(loft,s)
lamp(s,'exitg','#40ffa0',2.4,2); lamp(s,'bulbw','#ffcf8a',9,8)
WARM=(1.,.76,.48); MOON=(.50,.66,1.); HP=math.pi/2
# ---- the room: parquet, green walls, two tall windows with the moon in them, a gallery rail high up
WINS=[(-84,-40),(-18,26)]; WZ0,WZ1=34,118; DX0,DX1=132,176
shell(s,'herring','lwall','dark','ceil',win=[('-x',a,b,WZ0,WZ1) for a,b in WINS],door=[('-y',DX0,DX1,0,92)],skh=6)
for a,b in WINS: window(s,'-x',a,b,WZ0,WZ1,3,5,5); [curtain(s,x0+3,c,13,WZ1+5,3,'runner',seed=int(c)+3) for c in(a-6,b+6)]; s.tube([(x0+3,a-15,WZ1+5.6),(x0+3,b+15,WZ1+5.6)],.8,'globem')
for i in range(6): x=x0+(x1-x0)*(i+.5)/6; s.box((x,0,H-2.5),(5,y1-y0,5),'dark',None,.5,lm='far')
# ---- books by the metre
ROW=[k for k in A if k.startswith('row')]; BK=[]
def fill(x,y,z,rz,w,h,d,q):      # one shelf full: groups of nine, some lower than others, here and there a gap
    c,n=math.cos(rz),math.sin(rz); u=-w/2
    while u<w/2-2.5:
        if q.random()<.10: u+=q.uniform(1.5,5); continue
        hh=h*q.uniform(.76,.95); k=q.choice(ROW); ww=min(hh*q.uniform(1.25,1.55),w/2-u); 
        if ww<2.2: break
        dd=d*q.uniform(.80,.94); f=-(d-dd)/2*0+q.uniform(-.25,.15); m=u+ww/2; BK.append(((x+f*c-m*n,y+f*n+m*c,z+hh/2),(dd,ww-.06,hh),rz,k)); u+=ww
def case(x,y,z,rz,w,h,d,rows,both=False,seed=0,m='dark',col=True,first=0):
    """a bookcase: front looks along +x before turning; both: books on either side"""
    q=random.Random(seed*31+int(x)+int(y)); R=(0,0,rz); Q=seat(s,x,y,z,rz); t=1.2
    if col: s.box(Q(0,0,h/2),(d,w,h),None,'prop',0,R,lm='phys')
    [s.box(Q(0,e*(w/2-t/2),h/2-.3),(d,t,h-.6),m,None,.15,R) for e in(1,-1)]; s.box(Q(0,0,h-t/2),(d+.8,w-.02 if both else w+.8,t),m,None,.12 if both else .2,R); s.box(Q(0,0,1.5),(d-.6,w-.2,3),m,None,.1,R); s.box(Q(-d/2+.3 if not both else 0,0,h/2),(.6,w-1,h-1),m,None,0,R)
    zz=np.linspace(3,h-t,rows+1)
    for k in range(rows):
        if k: s.box(Q(0,0,zz[k]-.4),(d-.4,w-2,.8),m,None,.08,R)
        if k<first: continue
        gh=zz[k+1]-zz[k]-1.0; dd=(d/2-.6 if both else d-1.4)
        for e in((1,-1) if both else (1,)): X=Q(e*(d/2-.4-dd/2),0,zz[k]); fill(X[0],X[1],X[2],rz+(0 if e>0 else math.pi),w-2.8,gh,dd,q)
# the walls, full of them
for k,x in enumerate(np.arange(-150,190,48.5)): case(x,y1-6.2,0,-HP,47,108,12,7,seed=k); s.artbox((x,y1-13.0,111.5),(20,.6,5.6),{'-y':A[f's{k%6}']},'dark',None,bev=.05,gloss='pa')
for k,x in enumerate((-152,-103)): case(x,y0+6.2,0,HP,47,100,12,6,seed=k+20)
for k,y in enumerate((-96,-47,2,51)): case(x1-6.2,y,0,math.pi,47,108,12,7,seed=k+30)
case(x0+6.2,-104,0,0,36,78,12,5,seed=41)
# the top road: two cases back to back, standing free
for a,b,sd in((-90,-54.6,51),(-54.6,-19.4,52),(-2.6,19.2,53),(19.2,41,54)): case((a+b)/2,-10,0,-HP,b-a,SZ,19 if a>-19 else 17,4,True,sd,'darkr')
s.box((-55,-10,SZ/2),(70.6,16.4,SZ-.05),None,'wood',0,lm='phys')
# ---- the archive: fixed shelves on either side, rails in the floor, two more that roll (src/sim/town.js)
for k,x in enumerate((AX-AW/2-5.4,AX+AW/2+5.4)): case(x,(AY0+AY1)/2,0,0 if k==0 else math.pi,60,78,9,6,True if k==0 else False,60+k,'xgreen' if False else 'dark')
for y in(-42,-20,2): s.box((AX,y,.02),(AW+4,1.0,.05),'railm',None,0,lm='near')
# ---- the reading tables
def table(x,y,w,d,z=TZ):
    s.box((x,y,z-.9),(w,d,1.8),'darkr','wood',.35); s.box((x,y,z-3.2),(w-5,d-5,2.8),'dark',None,.2); [s.lathe((x+a*(w/2-4),y+b*(d/2-4),0),[(0,0),(1.6,0),(1.8,2),(1.1,4),(1.5,14),(2.2,22),(1.5,26),(2.2,29),(2.2,z-2),(0,z-2)],'dark','prop',16) for a in(1,-1) for b in(1,-1)]
table(-104,94,122,38); table(-149,56,36,38)
def green(x,y,z,rz=0,on=True,e=9000):      # a banker's lamp
    Q=seat(s,x,y,z,rz); s.lathe(Q(0,0,0),[(0,0),(2.6,0),(2.6,.5),(1.2,1.0),(.4,1.6),(.4,8.6),(0,8.6)],'globem','prop',22); s.tube([Q(0,-4.2,8.6),Q(0,4.2,8.6)],.28,'globem'); P=[(math.cos(a)*2.4,math.sin(a)*1.9) for a in np.linspace(.15,math.pi-.15,9)]
    V_=[Q(px,yy,8.0+pz) for yy in(-5,5) for px,pz in P]; n=9; o=mesh('gs',V_,[(i,i+1,i+1+n,i+n) for i in range(n-1)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],None,False); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.25; s.add(o,'lampg',None,'near'); s.box(Q(0,0,9.0),(3,8,.5),None,'prop',0,(0,0,rz),lm='phys')
    if on: light('AREA',Q(0,0,8.2),e,(1.,.80,.50),5,Q(0,0,0)); s.glow(Q(0,0,8.4),'#ffd890',.8,1.4)
LAMPS=[(-62,87,HP),(-85,103,HP),(-108,86,HP),(-134,108,HP+.6),(-163,55,0)]
for x,y,rz in LAMPS: green(x,y,TZ,rz)
def cover(x,y,z,l,w,h,rz,k,ry=0): s.artbox((x,y,z+h/2),(w,l,h),{'+z':A[f'cov{k}'],'-x':[A[f'cov{k}'][0]+.004,A[f'cov{k}'][1]+.004,.002,.002]},'pagew','prop',(0,ry,rz),.12,gloss='pa')
z=TZ
for k,(h,rz) in enumerate(((2.2,.1),(1.8,-.2),(2.4,.3))): cover(-162.4,71,z,9,6.8,h,rz*.4,k); z+=h+.02
cover(-52,81,TZ,10,7.6,1.9,1.9,1); cover(-122,80,TZ,10,7.6,2.2,1.2,3);
s.artbox((-76,82,TZ+.12),(13,9.4,.14),{'+z':A['oldmap']},'pagew',None,(0,0,.2),0,gloss='pa')
def chair(x,y,rz):
    Q=seat(s,x,y,0,rz); R=(0,0,rz); s.box(Q(0,0,20.5),(17,17,1.4),'dark','prop',.3,R); s.box(Q(0,0,21.6),(15,15,1.2),'leather',None,.5,R); [s.box(Q(a*7.2,b*7.2,10),(1.7,1.7,20),'dark','prop',.2,R) for a in(1,-1) for b in(1,-1)]; [s.box(Q(-7.6,b*7.2,31),(1.5,1.7,21),'dark','prop',.2,(0,-.06,rz)) for b in(1,-1)]; s.box(Q(-8.2,0,38),(1.2,16,6),'dark','prop',.4,(0,-.06,rz)); s.box(Q(-7.9,0,30),(.9,14,4),'dark',None,.2,(0,-.06,rz))
for x,y,rz in((-66,64,HP),(-92,62,HP+.3),(-118,64,HP-.1),(-124,40,math.pi)): chair(x,y,rz)
# ---- the spiral slide winds round a column
s.cyl((CX,CY,H/2),6.4,H,'dark','Z','prop',28,0); [s.lathe((CX,CY,z),[(6.4,-1.4),(8.0,-1),(8.4,0),(8.0,1),(6.4,1.4)],'globem',None,32) for z in(2,24,48,72,96,128)]
n=len(s.P)
def post(i,e=0,r=1.0):
    p=s.P[i]-s.U[i]*.7+s.R[i]*e; s.cyl((p[0],p[1],(p[2]-1)/2),r,p[2]-1,'globem','Z','prop',16,.1); s.cyl((p[0],p[1],.5),2.8,1,'dark','Z','prop',22,.3); s.box((p[0],p[1],p[2]-.8),(2.2,2.2,1.4),'globem',None,.2)
for i in range(n):
    if s.St[i]=='plastic' and abs(math.hypot(s.P[i][0]-CX,s.P[i][1]-CY)-HR)<1.5 and i%26==0:      # arms from the column carry it
        d=np.array([CX-s.P[i][0],CY-s.P[i][1],0]); d/=np.linalg.norm(d); r=s.R[i]*(1 if s.R[i]@d>0 else -1); a=s.P[i]-s.U[i]*2.2; e=a+r*(s.Wd[i]/2+1.2); s.tube([tuple(a-r*3),tuple(a),tuple(e),(CX-d[0]*6.2,CY-d[1]*6.2,e[2]-1)],.9,'globem')      # under the road, which leans, and out from its edge to the column
for x,y in((-148.6,24),(-133,-5.2),(28,-60),(0,-60)): i=int(np.argmin(np.where([q=='plastic' for q in s.St],np.hypot(s.P[:,0]-x,s.P[:,1]-y),1e9))); post(i)
# ---- the picture book on the floor. One of its pages turns (src/sim/town.js)
bl,bw=34.,46.; q_=np.linspace(-1,1,33); prof=[(1.6 if abs(u)<.62 else 1.6-1.25*((abs(u)-.62)/.38)**2)-1.0*math.exp(-(u*14)**2) for u in q_]; prof=[max(.35,1.6-1.15*max(0,(abs(u)-.40)/.60)**2) for u in q_]
X,Y=np.meshgrid(np.linspace(-bl/2,bl/2,9),q_*bw/2,indexing='ij'); Zb=np.tile(np.array(prof),(9,1))
for sg,k in((1,'pg0'),(-1,'pg1')):      # read from the start of the book: the road crosses it from top to bottom
    j=np.arange(16,33) if sg>0 else np.arange(0,17); o=gridmesh('bk',BX+X[:,j],BY_+Y[:,j],Zb[:,j]); me=o.data; uv=me.uv_layers.get('uv0') or me.uv_layers.new(name='uv0'); r=A[k]
    for li,lo in enumerate(me.loops): v=me.vertices[lo.vertex_index].co; a=(v.x-BX)/bl+.5; b=abs(v.y-BY_)/(bw/2); uv.data[li].uv=(r[0]+r[2]*((1-b) if sg<0 else b) if False else r[0]+r[2]*(b if sg<0 else 1-b),r[1]+r[3]*(a))
    if me.polygons[0].normal.z<0: me.flip_normals()
    me.materials.clear(); me.materials.append(s.mat('pa')); s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None))
cz=[]; o=gridmesh('bkc',BX+X,BY_+Y,Zb); 
if o.data.polygons[0].normal.z<0: o.data.flip_normals()
s.add(o,None,'paper','phys')
for e in(1,-1):      # the thickness of the pages at head and foot, the boards under them
    P=[(BX+e*bl/2,BY_+u*bw/2,z) for u,z in zip(q_,prof)]+[(BX+e*bl/2,BY_+u*bw/2,.0) for u in q_[::-1]]; o=mesh('be',P,[tuple(range(len(P)))],None,False); 
    if o.data.polygons[0].normal.x*e<0: o.data.flip_normals()
    s.add(o,'pagew',None,'near')
    s.box((BX,BY_+e*bw/2,.18),(bl+1.6,1.0,.36),'runner','paper',.1)
# ---- the desk by the door: where books come back
s.box((4,-82,18),(84,11,36),'dark','prop',.4); s.box((4,-82,36.6),(88,14,1.6),'darkr','prop',.3); [s.box((4+k*20.4,-75.9,18),(18,1.0,28),'darkr',None,.4) for k in(-1.5,-.5,.5,1.5)]; [s.box((4+k*20.4,-88.1,18),(18,1.0,28),'darkr',None,.4) for k in(-1.5,-.5,.5,1.5)]; s.artbox((-20,-88.9,31),(24,.6,6),{'-y':A['returns']},'dark',None,bev=.05,gloss='pa'); s.artbox((30,-88.9,31),(30,.6,8.4),{'-y':A['quiet']},'dark',None,bev=.05,gloss='pa')
green(-28,-82,37.4,HP,e=12000); z=37.4
for k,(h,rz) in enumerate(((2.0,1.5),(2.4,1.7),(1.7,1.4),(2.2,1.6))): cover(28,-82,z,10,7.6,h,rz,(k+1)%4); z+=h+.02
s.artbox((4,-82,37.5),(6,9,.14),{'+z':A['due']},'pagew',None,(0,0,-HP+.2),0,gloss='pa'); s.lathe((16,-80,37.4),[(0,0),(1.5,0),(1.5,1),(.5,1.6),(.5,3.4),(1.0,4.4),(0,5)],'darkr',None,16)
# the globe, a ladder against the shelves, the drawers with the cards
gx,gy=110,58; s.lathe((gx,gy,0),[(0,0),(10,0),(9.6,1.4),(2.4,3),(2.0,15),(0,15)],'dark','prop',28); g=s.lathe((gx,gy,31),[(14*math.sin(b),-14*math.cos(b)) for b in np.linspace(.02,math.pi-.02,17)],'pg','prop',40); s.tube([(gx+15.4*math.sin(a),gy,31-15.4*math.cos(a)) for a in np.linspace(0,math.pi,18)],.7,'globem')
me=g.data; uv=(me.uv_layers.get('uv0') or me.uv_layers.new(name='uv0')).data; e=next(q for q in s.o if q['o'] is g); e['m']='*'; me.materials.clear(); me.materials.append(s.mat('pg')); r=A['globe']
for q in me.polygons:
    P=[me.vertices[me.loops[l].vertex_index].co for l in q.loop_indices]; a=[math.atan2(v.y,v.x)/(2*math.pi)+.5 for v in P]
    if max(a)-min(a)>.5: a=[x+1 if x<.5 else x for x in a]; m_=max(a); a=[x-max(0,m_-1) for x in a]
    for l,x,v in zip(q.loop_indices,a,P): uv[l].uv=(r[0]+x*r[2],r[1]+(.5+math.asin(max(-1,min(1,v.z/v.length)))/math.pi)*r[3])
lx,ly=160,y1-13.4; [s.tube([(lx+e*7,ly-17,0),(lx+e*5.6,ly-1.2,96)],.8,'darkr',False,'prop') for e in(1,-1)]; [s.tube([(lx-(7-1.4*k/11),ly-17+15.8*k/11,96*k/11),(lx+(7-1.4*k/11),ly-17+15.8*k/11,96*k/11)],.55,'darkr') for k in range(1,11)]
kx,ky=70,44; s.box((kx,ky,16),(40,16,32),'dark','prop',.4); s.box((kx,ky,32.6),(42,18,1.4),'darkr','prop',.3)
for f,ny in((-1,-1),(1,1)):
    for a in range(4):
        for b in range(4): s.artbox((kx-14.4+a*9.6,ky+f*8.2,5+b*7.2),(9,.8,6.4),{'-y' if f<0 else '+y':A['drawer']},'dark',None,bev=.05,gloss='pa')
s.artbox((kx-14.4,ky-13,5+2*7.2),(9,10,6.2),{'-y':A['drawer']},'dark','prop',bev=.05,gloss='pa'); s.box((kx-14.4,ky-13,5+2*7.2+3.2),(8,8.6,.3),'pagew',None,0)
# a trolley of books, rugs, posters, the clock, books that did not make it back
def trolley(x,y,rz):
    Q=seat(s,x,y,0,rz); R=(0,0,rz); [s.box(Q(0,0,z),(11,26,1),'darkr','prop',.2,R) for z in(8,22)]; [s.box(Q(0,e*12.6,18),(11,1,24),'darkr','prop',.2,R) for e in(1,-1)]; [s.cyl(Q(a*4.4,b*11.4,1.6),1.6,1.0,'black','X',None,16,.1,rot=(0,0,rz)) for a in(1,-1) for b in(1,-1)]; [s.box(Q(a*4.4+c*.75,b*11.4,3.9),(.3,1.5,5.4),'railm',None,.1,R) for a in(1,-1) for b in(1,-1) for c in(1,-1)]; q=random.Random(int(x)); [fill(*Q(0,0,z),rz,23,10.4,9,q) for z in(8.5,22.5)]
trolley(-12,40,.5); trolley(96,8,1.4)
s.artbox((-60,y0+.4,60),(26,.6,34),{'+y':A['over']},'dark',None,bev=.05,gloss='pa'); s.artbox((30,y0+.4,84),(56,.8,16),{'+y':A['quiet']},'dark',None,bev=.05,gloss='pa'); 
s.cyl((84,y0+1.2,84),11.4,2.4,'dark','Y',None,40,.4); ck=mesh('clk',[(84+10.4*math.cos(a),y0+2.5,84+10.4*math.sin(a)) for a in np.linspace(0,2*math.pi,40,endpoint=False)],[tuple(range(40))],None,False); uv=ck.data.uv_layers.new(name='uv0'); r_=A['clock']
if ck.data.polygons[0].normal.y<0: ck.data.flip_normals()
for li,lo in enumerate(ck.data.loops): v=ck.data.vertices[lo.vertex_index].co; uv.data[li].uv=(r_[0]+r_[2]*(.5-(v.x-84)/21),r_[1]+r_[3]*((v.z-84)/21+.5))
ck.data.materials.append(s.mat('pa')); s.o.append(dict(o=ck,m='*',col=None,lm='near',cm=None))
for k,(x,y,rz,ry) in enumerate(((64,-78,.6,0),(92,-70,2.2,0),(-60,26,1.0,0),(-30,58,.3,0),(12,66,2.4,0),(-164,-40,.2,0))): cover(x,y,0,13,10,2.6,rz,k%4)
packs(s,BK)
# ---- the way out
dx=(DX0+DX1)/2; s.box((dx,y0-1.6,20),(DX1-DX0,2.2,40),'dark','prop',.2); s.box((dx,y0-1.6,86),(DX1-DX0,2.2,12),'dark','prop',.2); [s.box((dx+q*18,y0-1.6,60),(8,2.2,41),'dark','prop',.2) for q in(1,-1)]; s.box((dx,y0-1.8,60),(28,.4,40),'glass',None,0); [s.box((dx+q*23.4,y0-.2,47),(3,4,94),'darkr','prop',.3) for q in(1,-1)]; s.box((dx,y0-.2,94),(50,4,4),'darkr',None,.3); s.lathe((DX0+4.4,y0+.8,44),[(0,-1.3),(1.3,0),(0,1.3)],'globem',None,14); glowbox(s,(dx,y0+.6,103),(18,1.2,6),'exitg'); light('AREA',(dx,y0+4,60),14000,WARM,24,(dx-10,-40,0))
# ---- lamps on long rods, dimmed; the moon; the corridor
for x,y,e in((-104,30,20000),(-10,40,26000),(140,60,52000),(140,-20,80000),(20,-104,22000),(-120,-84,22000),(CX,CY-0,0),(-30,-10,16000)):
    if not e: continue
    s.tube([(x,y,H),(x,y,H-22)],.3,'globem'); s.lathe((x,y,H-31),[(0,0),(3.0,.4),(5.0,2.4),(5.4,5),(4.4,7.8),(2,9.2),(0,9.4)],'lampw' if False else 'pagew',None,26); s.lathe((x,y,H-22),[(0,.6),(2.4,.3),(2.4,-.4),(0,-.4)],'globem',None,20); light('POINT',(x,y,H-34),e,(1.,.80,.54),4); s.glow((x,y,H-27),'#ffd9a0',2.6,1.2)
moon(s,(0,0,0),(-.84,.14,.42),7)
for a,b in WINS: light('AREA',(x0-12,(a+b)/2,(WZ0+WZ1)/2+6),110000,MOON,54,(40,(a+b)/2,10))
light('AREA',(0,0,H-6),30000,(.66,.72,1.),170,(0,0,0))
hl=light('AREA',(dx,y0+6,60),240000,(1.,.76,.46),22,(20,30,6)); s.hall.append(hl)
s.supports(18,('card',),('books','blocks'),2.6)
gablecat(s,-163,40.5,TZ,.4,scale=.85)
line(s,'coin',.02,.05,5,9.6); line(s,'domino',.955,.985,9,-9.8); line(s,'marble',.236,.248,3,10.4); line(s,'block',.075,.09,3,-10.2)
s.meta['key']=[-168,1.5,-100]
s.meta['mach']=dict(k='library',arch=dict(x=AX,z=-(AY0+AY1)/2,w=AW,t=7,l=60,h=76,per=17,a=4.4),book=dict(x=BX,z=-BY_,y=1.6,l=bl-1.6,w=bw/2-1.2,per=6.5),birds=[[-10,86,10],[60,96,40],[-110,88,30]])
s.meta.update(title='The library',moonDir=[-.84,.42,-.14])
if __name__=='__main__': main(s,(10,20,50),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
