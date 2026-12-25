from common import *
s=Room('living',(-135,115,-92,92,118)); s.bg.inputs[1].default_value=.14
MATS['floorwood']['surf']='wood'
s.course([[(-48,-57,0,17,'tape'),(0,-56,0,17,'tape'),(42,-51,0,16,'tape'),(74,-30,0,15,'tape'),(96,-6,.02,13,'card'),(103,16,5,12,'card'),(101,38,14,12,'card',-4),(91,57,22.5,12,'card',-8),(76,67,28.5,12,'card'),(69,69,29.6,12,'air'),(42,68,20.3,17,'soft'),(24,66.5,20.4,16,'soft'),(11,62.5,20.4,13.5,'soft'),(4.6,55,20.43,12,'card'),(3,47,20.44,12,'card'),(3,29,19.9,12,'card'),(0,20,19.54,14,'ttape'),(-10,9,19.5,14,'ttape'),(-26,6,19.5,14,'ttape'),(-40,6,19.5,14,'air'),(-68,6,8,17,'card'),(-94,7,.02,17,'tape'),(-112,18,0,15,'tape'),(-116,38,0,14,'tape'),(-104,58,0,14,'tape'),(-80,67,0,14,'tape'),(-46,68,0,14,'tape'),(-20,67,0,13,'tape'),(22,67,0,13,'tape'),(62,65,0,13,'tape'),(81,54,0,13,'tape'),(80,34,0,13,'tape'),(62,18,0,13,'tape'),(38,10,0,13,'tape'),(0,8,0,14,'tape'),(-34,4,0,14,'tape'),(-54,-6,0,14,'tape'),(-78,-22,0,14,'tape'),(-93,-44,0,14,'tape'),(-84,-64,0,14,'tape'),(-64,-64,0,15,'tape')]])
s.over=[(-6,12,50,37,0,.28,(3.6,1.2))]; s.soft=lambda x,y: 20.4 if -13<x<56 and 51.4<y<79 else float('nan')   # the rug, and the sofa's seat
s.build(was=(701,48)); s.startline()
shell(s,'floorwood',win=[('+x',-34,30,34,96)],door=[('-x',-56,-10,0,98)]); window(s,'+x',-34,30,34,96); curtain(s,109,-42,18,2,104,'curtain' if 'curtain' in MATS else 'fabric2'); curtain(s,111.4,49,13,2,104,'fabric2','y',3); s.tube([(109,-54,104.5),(111.4,57,104.5)],.7,'brass')
# the door stands ajar; the hall is dark until somebody gets up
s.box((-136.5,-58,49),(4,3.4,100),'white',None,.3); s.box((-136.5,-8,49),(4,3.4,100),'white',None,.3); s.box((-136.5,-33,99.6),(4,53,3.4),'white',None,.3); a=.42; s.box((-135.5+22.6*math.sin(a),-10.5-22.6*math.cos(a),48.5),(1.8,45,96),'white','prop',.3,(0,0,a)); s.lathe((-134+41*math.sin(a),-10.5-41*math.cos(a),48),[(0,-1.6),(1.5,-1),(1.7,0),(1.5,1),(0,1.6)],'brass')
s.box((-150,-33,-1.5),(28,60,3),'floorwood',None,0,lm='near'); s.box((-164,-33,60),(2,80,124),'wall',None,0,lm='near'); hl=light('AREA',(-150,-33,92),260000,(1.,.72,.42),10,(-120,-33,0)); hl2=light('SPOT',(-162,-44,60),900000,(1.,.70,.40),2,(-60,-14,0)); hl2.data.spot_size=1.1; hl2.data.spot_blend=.5; s.hall+= [hl,hl2]
s.meta['door']=[-134,10,33]; s.meta['beam']=[[-134,-56],[-134,-10]]
# rug under the table
s.box((-6,12,.14),(100,74,.28),'rug','rug',.1,lm='share')
for sx in(1,-1):
    for k in range(60): y=-24.5+k*1.24; s.box((-6+sx*51.2,y,.1),(2.4,.45,.14),'cream',None,0,(0,0,s.rng.uniform(-.2,.2)),'share')
# sofa: seat top 20.2
X0,X1=-24,68; cx=(X0+X1)/2
s.box((cx,69,13),(X1-X0-14,34,9),'fabric','cloth',1.2)
for i in range(3): w=(X1-X0-16)/3; s.box((X0+8+w*(i+.5),67,18.2),(w-.3,34,4.4),'fabric','cloth',1.5,seg=4)
s.box((cx,86.5,28),(X1-X0,9,40),'fabric','cloth',2.5,seg=4)
for i in range(3): w=(X1-X0-16)/3; s.box((X0+8+w*(i+.5),81.5,30),(w-.5,7,20),'fabric','cloth',2.4,(-.14,0,0),seg=4)
for x in(X0+3.5,X1-3.5): s.box((x,69,17.5),(7.5,36,19.4),'fabric','cloth',2.6,seg=4)
for x in(X0+4,X1-4):
    for y in(54,85): s.cyl((x,y,4.3),1.3,8.6,'walnut','Z','prop',24,.1,1.9)
s.box((-10,77,27),(13,5,13),'cushion','cloth',2.2,(-.35,.1,.2),seg=5); s.box((-13.6,65,29),(4.5,17,1.6),'blanket',None,.5,(0,.0,.05))
u=np.linspace(0,1,40); v=np.linspace(-1,1,30); U,V=np.meshgrid(u,v,indexing='ij'); s.sheet(-20.5+V*7.8+np.sin(U*9)*.2,59-U*0+np.where(U<.5,18-U*46,-5)-np.where(U<.5,0,.6)+np.sin(V*14)*.35*U,np.where(U<.5,27.8,27.8-(U-.5)*34)+np.sin(V*11+U*3)*.25,'blanket',None,'near',.3)
# coffee table
s.box((-3,8,18.5),(76,42,2),'oak','wood',.5); 
for x in(-37,31):
    for y in(-9,25): s.cyl((x,y,8.75),1.7,17.5,'oak','Z','prop',28,.1,2.3)
s.box((-3,-9,16.4),(66,1.4,2.4),'oak',None,.2); s.box((-3,25,16.4),(66,1.4,2.4),'oak',None,.2)
z=19.5; s.book(22,-4,z,15,11,1.6,.2); s.book(22.5,-4,z+1.6,13,9.6,1.3,-.1); s.lathe((22,-4,z+2.9),[(0,.1),(2.2,.1),(2.5,.5),(2.7,4.6),(2.5,4.6),(2.3,.8),(0,.7)],'cream','prop'); s.tube([(24.6,-4,z+3.9),(26,-4,z+4.2),(26.4,-4,z+5.6),(25.8,-4,z+6.8),(24.7,-4,z+7)],.28,'cream'); s.lathe((22,-4,z+6.6),[(0,0),(2.4,0)],'bark')
s.lathe((26,18,z),[(0,.2),(3.2,.2),(6.2,2.2),(6.6,3),(6.2,3),(3.2,.7),(0,.7)],'plasticr','prop'); [s.lathe((26+4*math.cos(q)*k,18+4*math.sin(q)*k,z+2.1+h),[(0,-1.5),(1.1,-1.1),(1.55,0),(1.1,1.1),(0,1.5)],'tang') for q,k,h in((0,.75,0),(2.1,.75,0),(4.2,.75,0),(1,.1,1.9))] if 'tang' in MATS else None
s.artbox((10,5,z+.5),(9,16,1),{'+z':s.ART['news']},'page','prop',(0,0,-.75),.02); s.box((-16.3,23.5,z+.6),(3,10,1.2),'black','prop',.3,(0,0,-.85))
# fireplace, with the last of the fire
fx=-6; s.box((fx,-88,1.4),(76,22,2.8),'stone','tile',.3); s.box((fx-27,-88,30),(14,10,56),'brick','prop',0); s.box((fx+27,-88,30),(14,10,56),'brick','prop',0); s.box((fx,-88,49),(40,10,18),'brick','prop',0); s.box((fx,-87,60),(78,14,3.4),'walnut','wood',.4); s.box((fx,-92.5,20),(40,1,40),'soot',None,0)
for k in range(3): s.cyl((fx-5+k*5,-87+k%2,5.4+(k%2)*2.4),1.7,20,'bark','X',None,20,.1,rot=(0,0,(-.2,.15,.3)[k]))
em=emis('ember','#ff5a1c',14); em['k']='ember'; MATS['ember']=dict(tex='plain',tint='#ff6a24',rough=1,metal=0,scale=16,avg='#ff5a1c',emit=5,flick=1); s.bm['ember']=em; X,Y=np.meshgrid(np.linspace(-13,13,40),np.linspace(-5,4,16),indexing='ij'); s.sheet(fx+X,-87+Y,3.0+1.8*np.exp(-(X/9)**2-(Y/3)**2)+vnoise(X*1.1,Y*1.1,3)*.9,'ember',None,'none'); light('POINT',(fx,-84,7),30000,(1.,.42,.14),4); s.glow((fx,-85,7),'#ff7a30',7,.5,'fire')
for k,(x,c) in enumerate(((-30,'red'),(-14,'green'),(3,'red'),(18,'blue'))): 
    w=1.7; pts=[(0,0),(3.6,0),(3.6,-7),(6.2,-8.6),(6.2,-11),(2,-11.6),(-.2,-9)]; v=[(p[0],d,p[1]) for d in(-.7,.7) for p in pts]; n=len(pts); o=mesh('sock',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],None,False); bevel(o,.5,3); o.location=(x-1.8,-79.4,58); o.rotation_euler=(0,s.rng.uniform(-.06,.06),0); s.add(o,'knit_'+c if 'knit_'+c in MATS else c,None); s.box((x,-79.4,57.6),(4.6,2,2.4),'cream',None,.4)
frame(s,'pic0',(fx,-90.6,84),34,24,'+y'); s.lathe((fx+30,-87,61.7),[(0,0),(3,0),(3.6,3),(2.2,8),(1.6,11),(2,12),(1.6,12),(0,9)],'blue'); s.cyl((fx-27,-87,67),5.4,4,'walnut','Y',None,40,.3); s.cyl((fx-27,-84.9,67),4.8,.2,'white','Y',None,40,0); s.artbox((fx-27,-84.75,67),(6.8,.1,6.8),{'+y':s.ART['clock']},'cream',None,(0,0,0),0)
# bookshelf on the far wall
bx=-129.5; y0,y1=26,84
for y in(y0,(y0+y1)/2,y1): s.box((bx,y,45),(10,1.6,90),'walnut','prop',.15)
for i,z_ in enumerate((3,20,37,54,71,88)): 
    s.box((bx,(y0+y1)/2,z_),(10,y1-y0,1.6),'walnut','prop',.15)
    if i<5: bookrow(s,bx+.6,y0+1.2,z_+.8,27,7.4,hmax=13); bookrow(s,bx+.6,(y0+y1)/2+1.2,z_+.8,27,7.4,hmax=13)
s.box((-134.3,(y0+y1)/2,45),(.8,y1-y0,90),'walnut',None,0)
# armchair in the corner by the door
ax_,ay=-114.6,-72.4; Rz=.62; mtx=Matrix.Translation((ax_,ay,0))@Matrix.Rotation(Rz,4,'Z')
def ab(c,d,m,b=1.6,rot=(0,0,0),col='cloth'): p=mtx@Vector(c); s.box(p,d,m,col,b,(rot[0],rot[1],Rz+rot[2]),seg=4)
ab((0,0,12),(28,28,8),'fabric2'); ab((2,0,18),(25,20,5),'fabric2',2); ab((-13,0,26),(7,28,34),'fabric2',2.6,(0,-.12,0)); ab((0,13,17),(27,6,17),'fabric2',2.4); ab((0,-13,17),(27,6,17),'fabric2',2.4)
for a,b in((11,11),(11,-11),(-11,11),(-11,-11)): p=mtx@Vector((a,b,4)); s.cyl(p,1.2,8,'walnut','Z','prop',20,.1)
p=mtx@Vector((3,0,20.4)); gablecat(s,p.x,p.y,p.z,2.2,'cat',1.05); s.meta['cat']=[round(p.x,1),round(p.z,1),round(-p.y,1)]
# tall lamp, out
s.cyl((-116,87 if False else 80,1),6,2,'brass',bev=.3) if False else None; s.cyl((-40,82,1),6,2,'brass',bev=.3); s.cyl((-40,82,38),.7,74,'brass'); s.cyl((-40,82,78),9.5,15,'cream','Z',None,48,0,6.5)
# the tree
tx,ty=90,-66; s.cyl((tx,ty,12),2.0,24,'bark','Z','prop',20,.1); s.cyl((tx,ty,4),7,8,'plasticr','Z','prop',36,.4,8)
r=random.Random(11); V_=[];F=[];UV=[]
def strip(p0,d,L,w,drop,tw):
    d=Vector(d).normalized(); sd=d.cross(Vector((0,0,1))).normalized(); up=sd.cross(d); sd=sd*math.cos(tw)+up*math.sin(tw); n=4; b=len(V_)
    for i in range(n+1): t=i/n; c=Vector(p0)+d*(L*t)+Vector((0,0,-drop*t*t*L)); V_.extend([c-sd*w,c+sd*w]); UV.extend([(t,0.01),(t,.99)])
    for i in range(n): F.append((b+2*i,b+2*i+1,b+2*i+3,b+2*i+2))
Hh=104
for i in range(330):
    t=(i+.5)/330; h=17+(Hh-19)*(1-(1-t)**.80); R=27*(1-(h-12)/(Hh-9))**.92+1.6; a=i*2.39996+r.uniform(-.2,.2); d=(math.cos(a),math.sin(a),r.uniform(-.02,.22)+.25*t); p0=(tx+d[0]*R*.12,ty+d[1]*R*.12,h); L=R*r.uniform(.86,1.04); w=max(1.6,L*.24)
    strip(p0,d,L,w,.28,.25); strip(p0,d,L,w*.9,.28,-.7)
    for q in(.45,.7): e=a+r.choice((.6,-.6)); b=Vector(p0)+Vector(d)*L*q; strip((b.x,b.y,b.z-.28*q*q*L),(math.cos(e),math.sin(e),.05),L*(1-q)*.95,w*.7,.3,.2)
o=mesh('needles',V_,F,None,True); uv=o.data.uv_layers.new(name='uv0'); [setattr(uv.data[li],'uv',UV[o.data.loops[li].vertex_index]) for li in range(len(o.data.loops))]; s.raw(o,'none','needle'); o.hide_render=True; s.meta['needles']=1; s.meta['tree']=[tx,0,-ty]
for k in range(6): h=14+k*15.5; R=24*(1-(h-12)/(Hh-9))**.92+1; c=s.cyl((tx,ty,h+7),R*.92,15,'needle_occ' if 'needle_occ' in MATS else 'green','Z',None,20,0,R*.28,'occ')
cols=['#ff4a32','#ffb02e','#46d06a','#3f8dff','#ff63b0','#ffd98a']
for i in range(150):
    t=(i+.5)/150; h=16+(Hh-22)*t**1.25; R=(27*(1-(h-12)/(Hh-9))**.92+1.6)*.93; a=i*.72; z_=h-.28*R*.75; p=(tx+math.cos(a)*R,ty+math.sin(a)*R,z_); c=cols[i%6]; s.glow(p,c,.42,1,'bulb',tw=round(r.random(),2))
    if i%5==0: light('POINT',(tx+math.cos(a)*(R+2),ty+math.sin(a)*(R+2),z_),900,rgb(c)[:3],1.0)
for i in range(34): t=(i+.5)/34; h=18+(Hh-36)*t**1.3; R=(27*(1-(h-12)/(Hh-9))**.92+1.6)*.90; a=i*2.1; q=r.uniform(.9,1.35); s.lathe((tx+math.cos(a)*R,ty+math.sin(a)*R,h-.2*R-q-.8),[(q*math.sin(b),-q*math.cos(b)) for b in np.linspace(0,math.pi,9)],('gold','xred','xblue','xgreen')[i%4] if 'xred' in MATS else 'gold',None,18)
v=[];n=10
for i in range(n): a=math.pi*i/5+math.pi/2; q=4.4 if i%2==0 else 1.9; v.append((0,q*math.cos(a),q*math.sin(a)))
v+=[(.9,0,0),(-.9,0,0)]; o=mesh('star',v,[(i,(i+1)%n,n) for i in range(n)]+[((i+1)%n,i,n+1) for i in range(n)],None,False); o.location=(tx,ty,Hh+3); o.rotation_euler=(0,0,2.4); s.add(o,'gold',None); s.glow((tx,ty,Hh+3),'#ffe2a0',2.2,.8,'star')
for x,y,l,w,h,k,rz in((72,-60,12,9,7,0,.3),(80,-49,10,10,9,1,-.2),(98,-49,14,9,6,2,.1),(70,-73,8,12,10,3,.1),(80,-80,11,9,12,1,.5),(106,-60,9,9,8,0,.3),(104,-76,12,10,14,2,-.2),(81,-49.5,6,6,4,3,.4,)): present(s,x,y,l,w,h,k,rz,('gold','xred','cream')[k%3] if 'xred' in MATS else 'gold',9 if l==6 else 0)
s.supports(22,('card',))
frame(s,'pic1',(40,91,86),46,30,'-y'); frame(s,'pic2',(-14,91,82),20,26,'-y'); frame(s,'draw1',(-134.2,8,60),16,12,'+x','white')
# lamps that were left on, and the moon
moon(s,0,(-.80,.22,-.62),4.2); light('AREA',(20,0,112),52000,(.42,.58,1.),90,(0,0,0)); light('AREA',(-90,30,110),26000,(.42,.58,1.),60,(-90,30,0))
# the string of paper lanterns along the back wall lights the sofa
for i in range(9): x=-60+i*17; z_=66-9*math.sin(math.pi*i/8 if i in(0,8) else (i%4)/4*math.pi)*1; s.glow((x,88,z_),'#ffc37a',1.0,.8,'bulb',tw=.5); light('POINT',(x,86,z_),1500,(1.,.66,.34),1.)
s.tube([(-64+i*2,88.4,67-7*abs(math.sin(math.pi*(i/8.5)))*.6) for i in range(70)],.12,'black')
# loose things along the way
def line(kind,t0,t1,n,off,**k):
    for i in range(n): j=s.at(t0+(t1-t0)*i/max(1,n-1)); p=s.P[j]+s.R[j]*off; s.prop(kind,p[0],p[1],p[2],math.atan2(s.T[j][1],s.T[j][0]),**k)
line('domino',.045,.062,16,11.); line('domino',.60,.625,20,-9.6); line('crayon',.09,.13,5,-10.5); line('block',.115,.14,4,9.6); line('block',.985,.995,3,11.5); line('marble',.70,.72,6,8.8); line('ball',.10,.16,4,11.8); line('block',.93,.95,4,-10.5)
for x,y in((-60,29),(-57.2,32.6),(-61.6,33.3),(-59.6,31.6)): s.prop('block',x,y,0 if (x,y)!=(-59.6,31.6) else 3.2,s.rng.random()*3)
[s.prop('ball',x,y,0) for x,y in((62,-60),(60,-66),(64,-46))]; [s.prop('coin',x,y,0) for x,y in((10,80),(30,58),(48,78))]
s.meta.update(title='Living room',key=[16,1.2,-85.0],fire=[fx,7,85],moonDir=[-.80,-.62,-.22],lampDir=[.1,-1,.1],amb=1,snow=1)
if __name__=='__main__':
    if os.environ.get('LOOK'):
        E=eval(os.environ['LOOK']); [look(s,f'/tmp/look{i}.png',*e) for i,e in enumerate(E)]
    else: finish(s,(-10,-28,16))
