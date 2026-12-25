# HALL OF MIRRORS: in through the clown's mouth, past mirrors that make you thin and mirrors that make you fat, over a floor that rolls in waves, between doors that turn, through a barrel. 1 unit = 2 cm.
from fairkit import *
s=Room('mirrors',(-150,150,-96,96,64)); r=s.rng; s.meta.update(zs=[1.4,5,9,14,22,34,50],baseSurf='tile'); sheet_fair(); A=s.ART; fairlamps(s)
YW,WX0,WX1=74.,-50.,92.      # the rolling floor: its line, from, to
BX0,BX1,BY,BR=-22.,48.,-25.,11.5      # the barrel: from, to, its line, its radius
s.course([[(-16,-74,0,17,'tape'),(30,-74,0,17,'tape'),(62,-74,0,15,'tape'),(90,-72,0,16,'tape'),(112,-62,0,17,'tape'),(125,-42,0,17,'tape'),(128,-12,0,17,'tape'),(128,24,0,17,'tape'),(124,52,0,17,'tape'),(110,69,0,17,'tape'),(WX1+3,YW,0,17,'tape'),(WX1-3,YW,.06,17,'plate'),(50,YW,.06,17,'plate'),(0,YW,.06,17,'plate'),(WX0+3,YW,.06,17,'plate'),(WX0-3,YW,0,17,'tape'),(-84,73,0,17,'tape'),(-112,67,0,17,'tape'),(-127,50,0,17,'tape'),(-122,32,0,17,'tape'),(-102,25,0,17,'tape'),(-72,24,0,18,'tape'),(-20,24,0,18,'tape'),(36,24,0,18,'tape'),(72,24,0,17,'tape'),(90,17,0,16.5,'tape'),(97,1,0,16.5,'tape'),(89,-16,0,16.5,'tape'),(74,-24,0,15.5,'tape'),(63,BY,0,14.4,'tape'),(BX1+9,BY,.05,13.6,'plastic'),(BX1+3,BY,.85,12,'plastic'),(BX1+.2,BY,.9,12,'plate'),(12,BY,.9,12,'plate'),(BX0+1,BY,.9,12,'plate'),(BX0-.3,BY,.9,12.5,'plastic'),(-34,-25,2.2,13,'plastic'),(-44,-25,3.4,13,'plastic'),(-49,-25,3.6,13,'air'),(-68,-25.5,.0,16,'tape'),(-96,-27,0,17,'tape'),(-119,-33,0,16.5,'tape'),(-129,-49,0,16.5,'tape'),(-121,-66,0,16.5,'tape'),(-100,-74,0,17,'tape'),(-60,-74,0,17,'tape')]])
M('funfloor','funfloor','#ffffff',.18,0,60); M('rideP','paint','#5a2a7c',.34,0,40); M('plum','paint','#6a3488',.6,0,40); M('plum2','paint','#6b2a72',.5,0,40); [M('plum'+k,'paint','#6a3488',.6,0,40) for k in 'NEW']; M('mirr','plain','#e8edf4',.15,1,16,'#8a90a4'); M('silver','plain','#c9ccd8',.25,.7,16,'#8a8e9c')
s.build('rideP'); s.startline()
x0,x1,y0,y1,H=s.B
X,Y=np.meshgrid(np.linspace(x0,x1,24),np.linspace(y0,y1,18),indexing='ij'); s.sheet(X,Y,X*0,'funfloor',None,'floor'); s.box((0,0,-1.5),(x1-x0,y1-y0,3),None,'tile',0,lm='phys'); s.box((0,0,H+.6),(x1-x0,y1-y0,1.2),'night2',None,0)
# ---- the walls. Three of them have openings with nothing in them: what stands behind is this same hall turned round (gfx/fairmovers.js), stretched or squashed
def wall(ax,at,sg,a0,a1,holes,pm='plum'):      # holes: (from, to, bottom, top)
    def b(u0,u1,z0,z1,m=pm,t=2.,o=0,bev=0): c=(at+sg*(t/2+o),(u0+u1)/2,(z0+z1)/2) if ax=='x' else ((u0+u1)/2,at+sg*(t/2+o),(z0+z1)/2); d=(t,u1-u0,z1-z0) if ax=='x' else (u1-u0,t,z1-z0); s.box(c,d,m,None,bev,lm='near')
    u=a0
    for h0,h1,z0,z1 in sorted(holes)+[(a1,a1,0,0)]:
        if h0>u: b(u,h0,0,H)
        if h1>h0:
            b(h0,h1,0,z0); b(h0,h1,z1,H)
            for q in(h0,h1): b(q-.9,q+.9,z0-.9,z1+.9,'goldp',1.6,-1.3,.25)
            for q in(z0,z1): b(h0-.9,h1+.9,q-.9,q+.9,'goldp',1.6,-1.35,.25)
        u=h1
    c=(at+sg*3,(a0+a1)/2,H/2) if ax=='x' else ((a0+a1)/2,at+sg*3,H/2); d=(6,a1-a0,H) if ax=='x' else (a1-a0,6,H); s.box(c,d,None,'prop',0,lm='phys')
HN=[(-48+i*28,-48+i*28+26,2.4,36) for i in range(5)]; HE=[(-40+i*24,-40+i*24+20,2.4,40) for i in range(4)]; HW=[(-62+i*22,-62+i*22+18,2.4,44) for i in range(2)]+[(26,46,2.4,44),(50,70,2.4,44)]
wall('y',y1,1,x0,x1,HN,'plumN'); wall('x',x1,1,y0,y1,HE,'plumE'); wall('x',x0,-1,y0,y1,HW,'plumW'); wall('y',y0,-1,x0,x1,[])
# own: the wall that holds the mirror, which must not stand in front of itself. What lies in front of the glass counts twice: [axis (0 x, 2 z), where, how much wider along the wall, how much taller, from, to]
s.meta['mirrors']=[dict(ax=2,at=-y1,sy=1,sh=1,holes=HN,own='plumN'),dict(ax=0,at=x1,sy=.62,sh=1.0,holes=HE,own='plumE'),dict(ax=0,at=x0,sy=1.45,sh=1.0,holes=HW,own='plumW')]
for hs,ax,at,sg in((HN,'y',y1,-1),(HE,'x',x1,-1),(HW,'x',x0,1)):
    for h0,h1,z0,z1 in hs:
        n=int((h1-h0)/3.4); 
        for i in range(n+1):
            u=h0+(h1-h0)*i/n; p=(at+sg*1.6,u,z1+2.4) if ax=='x' else (u,at+sg*1.6,z1+2.4); ball(s,p,.75,'bulbw',n=8,k=6,lm='none')
        s.glow(((at+sg*3,(h0+h1)/2,z1+2) if ax=='x' else ((h0+h1)/2,at+sg*3,z1+2)),'#ffcf8a',1.4,.6)
# skirting
for a,b in(((x0,y0+.4),(x1,y0+.4)),): s.box((0,y0+.5,1.2),(x1-x0,1,2.4),'goldp',None,.2)
# ---- inner walls: mirrors in silver frames, and painted diamonds
def inner(a,b,h=30,gl=1,k=0,t=2.4):
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; rz=math.atan2(d[1],d[0]); n=max(1,round(L/17)); R=(0,0,rz); c=(a+b)/2; nr=np.array((-d[1],d[0]))
    s.box((*c,h/2),(L,t,h),'plum2','prop',.25,R); s.box((*c,h+.6),(L+1.4,t+1.4,1.2),'goldp',None,.3,R); s.box((*c,1.0),(L+.8,t+.8,2.0),'goldp','prop',.25,R)
    for i in range(n):
        m=a+d*(L*(i+.5)/n); w=L/n-3
        for sg in(1,-1):
            f=m+nr*sg*(t/2+.12)
            if (i+k)%3==1: q=[f-d*sg*w/2,f+d*sg*w/2]; q=q[::-1]; quad(s,[(*q[0],3.2),(*q[1],3.2),(*q[1],h-2),(*q[0],h-2)],'pa','near',A['harle%d'%((i+k)%2)])
            else: s.box((*f,h/2+.8),(w,.3,h-5),'mirr',None,.05,R); [s.box((*(f+d*e*w/2),h/2+.8),(.9,.9,h-4.2),'silver',None,.2,R) for e in(1,-1)]; [s.box((*f,z),(w+.9,.9,.9),'silver',None,.2,R) for z in(3.2,h-1.6)]
    for e in(a,b): s.cyl((*e,h/2+.4),t*.75,h+.8,'goldp','Z','prop',18,.15); ball(s,(*e,h+3.0),2.0,'bulbp' if k%2 else 'bulbw',n=14,k=9,lm='none'); s.glow((*e,h+3),'#ff9ac8' if k%2 else '#ffcf8a',1.3,.8)
inner((-92,49),(-12,49),30,k=0); inner((14,49),(94,49),30,k=1); inner((-100,0),(-34,0),28,k=2); inner((-8,0),(64,0),28,k=0); inner((-94,-50),(-52,-50),28,k=1); inner((-14,-50),(40,-50),28,k=0)
# ---- the clown: in through the mouth
CX=62.; fw=58.; fh=58.; hole=9.6; q=A['face']
n=40; ctr=(-74.,9.4); mz,my=8.6,10.4      # the mouth: an arch as wide as the road
ang=np.linspace(0,math.pi,n+1); arch=[(ctr[0]-my*math.cos(a),0.+max(.0,4.0+12.0*math.sin(a))) for a in ang]
arch=[(ctr[0]-my,0)]+arch+[(ctr[0]+my,0)]; yy0,yy1=y0,-46.
for sd in(1,-1):
    xx=CX-sd*1.0; pts=arch; out=[]
    outer=[(yy0,0)]+[(yy0,H*.94)]+[(yy1,H*.94)]+[(yy1,0)]; import mathutils
    poly=outer+[p for p in arch[::-1]]; tri=mathutils.geometry.tessellate_polygon([[Vector((a,b,0)) for a,b in poly]]); V_=[(xx,a,b) for a,b in poly]; F_=[t if (np.cross(np.subtract(V_[t[1]],V_[t[0]]),np.subtract(V_[t[2]],V_[t[0]]))[0]*-sd)>0 else t[::-1] for t in tri]
    o=mesh('cl',V_,F_,None,False); uv=o.data.uv_layers.new(name='uv0'); yc=(yy0+yy1)/2; wd=yy1-yy0
    for l in o.data.loops: a,b=poly[l.vertex_index]; u=(a-yy0)/wd; u=u if sd<0 else 1-u; uv.data[l.index].uv=(q[0]+u*q[2],q[1]+b/(H*.94)*q[3])
    s.add(o,'pa' if sd>0 else 'plum2',None,'near')
V_=[(CX+e*1.0,a,b) for a,b in arch for e in(-1,1)]; F_=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(arch)-1)]; o=mesh('cm',V_,F_,None,False); s.add(o,'red2',None,'near')
s.tube([(CX-1.4,a,b) for a,b in arch],1.7,'xred',res=6); 
for i in range(3,len(arch)-3,3): a,b=arch[i]; c=(CX-1.6,(a-ctr[0])*.80+ctr[0],4+(b-4)*.80) if b>9 else None; c and s.box(c,(1.2,2.6,2.6),'white',None,.5,(math.atan2(a-ctr[0],b-4)*-1,0,0))
for a,w in((yy0+(ctr[0]-my-yy0)/2-.2,(ctr[0]-my-yy0)-.4),((yy1+ctr[0]+my)/2+.2,yy1-ctr[0]-my-.4)): s.box((CX,a,20),(2.2,w,40),None,'prop',0,lm='phys')
light('AREA',(CX-26,ctr[0],44),15000,WARM,18,(CX,ctr[0],22)); light('AREA',(CX+16,ctr[0],30),5000,rgb('#ff86b8')[:3],12,(CX+10,ctr[0],0))
s.artbox((-16,y0+.7,40),(1,56,14),{'+x':A['s_mirrors']},'goldp',None,(0,0,math.pi/2),.2,gloss='pl'); light('AREA',(-16,-70,52),9000,WARM,30,(-16,y0,30))
# ---- the rolling floor: its boards are moved by the page; here only the pit and its sides
for e in(1,-1): s.box(((WX0+WX1)/2,YW+e*10.3,.55),(WX1-WX0+2,1.2,1.1),'goldp','prop',.2)
s.box(((WX0+WX1)/2,YW,.02),(WX1-WX0,19.4,.05),'black',None,0); s.meta['wave']=dict(x=[WX0,WX1],z=-YW,w=19.2,n=60,amp=3.0,len=47.3333,v=45,y=.06)
# ---- turning doors: a mirror on each side
s.meta['doors']=[]
for i,x in enumerate((-66,-26,14,54)):
    s.lathe((x,24,0),[(7.2,.02),(7.0,.06),(0,.07)],'plum',None,48); s.lathe((x,24,0),[(7.6,.02),(7.4,.09),(7.2,.02)],'goldp',None,48); s.meta['doors'].append([x,-24,(.95,-.95)[i%2],i*.9])
def door(): s.box((0,0,8.6),(12.6,.9,15.6),'silver',None,.2); [s.box((e*3.05,sg*.5,8.6),(5.5,.1,14.4),'mirr',None,0) for e in(1,-1) for sg in(1,-1)]; s.cyl((0,0,8.8),.8,17.6,'goldp','Z',None,16,.1); ball(s,(0,0,18.4),1.3,'goldp',n=14); [s.box((e*6.2,0,8.6),(.7,1.3,16.2),'xred' if e>0 else 'xblue',None,.2) for e in(1,-1)]
mold(s,'door',door)
# ---- the barrel
n=64; k=12; V_=[]; F_=[]; XS=np.linspace(BX0,BX1,k+1); zc=.9+BR-.35
for nm,cs in(('br_a',0),('br_b',1),('br_c',2),('br_b',3)):
    V_=[]; F_=[]
    for p in range(cs,16,4):
        for j in range(k):
            b=len(V_)
            for x in(XS[j],XS[j+1]):
                for i in range(5): a=2*math.pi*(p+i/4)/16+(x-BX0)*.045; V_.append((x,BY+BR*math.cos(a),zc+BR*math.sin(a)))
            F_+=[(b+i,b+i+1,b+6+i,b+5+i)[::-1] for i in range(4)]
    if nm not in MATS: M(nm,'paint',{'br_a':'#c4251c','br_b':'#f0e4c8','br_c':'#17767f'}[nm],.4,0,30)
    o=mesh('br',V_,F_,None,True); s.add(o,nm,None,'near')
P=[(x,BY+BR*math.cos(a),zc+BR*math.sin(a)) for x in(BX0,BX1) for a in np.linspace(0,2*math.pi,n,endpoint=False)]; s.add(mesh('bp',P,[(i,(i+1)%n,(i+1)%n+n,i+n)[::-1] for i in range(n)],None,False),None,'steel','phys')
s.lathe((0,0,0),[(BR+.5,BX0),(BR+.5,BX1)],'plum2',None,64) if False else None
o=mesh('bo',[(x,BY+(BR+.7)*math.cos(a),zc+(BR+.7)*math.sin(a)) for x in(BX0,BX1) for a in np.linspace(0,2*math.pi,n,endpoint=False)],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],None,True); s.add(o,'plum2','prop','near')
for x in(BX0,BX1):
    s.tube([(x,BY+(BR+.35)*math.cos(a),zc+(BR+.35)*math.sin(a)) for a in np.linspace(0,2*math.pi,49)[:-1]],.75,'goldp',True,None,6)
    for a in np.linspace(0,2*math.pi,21)[:-1]: ball(s,(x+(.8 if x>0 else -.8),BY+(BR+.9)*math.cos(a),zc+(BR+.9)*math.sin(a)),.6,'bulbw',n=8,k=6,lm='none')
    s.glow((x,BY,zc+BR),'#ffcf8a',1.2,.7)
light('AREA',(BX1+14,BY,14),5200,WARM,10,(BX0,BY,4)); light('AREA',(BX0-14,BY,16),5200,WARM,10,(BX1,BY,4)); [light('POINT',(x,BY,zc+BR-2),1500,WARM,1) for x in(BX0+16,(BX0+BX1)/2,BX1-16)]
s.meta['barrel']=dict(x=[BX0,BX1],y=round(zc,3),z=-BY,r=BR,w=.55); s.meta['rolls']=[dict(pre='br_',y=round(zc,3),z=-BY,w=.55)]
for x in(BX0+6,(BX0+BX1)/2,BX1-6): s.box((x,BY,zc-BR-.9),(3,18,1.6),'red2',None,.3) if False else [s.cyl((x,BY+e*8.4,1.4),1.4,4,'iron','X','prop',16,.1) for e in(1,-1)]
# ---- a hoop to jump through
HX=-58; hz=9.; s.tube([(HX,-25+10.6*math.cos(a),hz+10.4*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]],.8,'goldp',True,None,6); [ball(s,(HX+.2,-25+11.6*math.cos(a),hz+11.4*math.sin(a)),.8,('bulbp','bulbb','bulbw')[i%3],n=9,k=6,lm='none') for i,a in enumerate(np.linspace(0,2*math.pi,25)[:-1]) if hz+11.4*math.sin(a)>.6]; s.glow((HX,-25,hz+10),'#ff9ac8',1.4,.7)
for e in(1,-1): s.box((HX,-25+e*11.4,3),(2,1.6,6),'red2','prop',.3)
# ---- lamps hanging from the ceiling, coloured paper
for i,(x,y) in enumerate([(a,b) for b in(74,24,-25,-74) for a in(-110,-38,-6,44,104)]):
    s.tube([(x,y,H),(x,y,H-11)],.14,'iron',res=3); ball(s,(x,y,H-13),2.6,('bulbw','bulbp','bulbw','bulbb')[i%4],n=16,k=10,lm='none'); s.glow((x,y,H-13),('#ffcf8a','#ff9ac8','#ffcf8a','#8fd0ff')[i%4],1.7,.8); light('POINT',(x,y,H-17),13000,(WARM,rgb('#ff9ac8')[:3],WARM,rgb('#9ad0ff')[:3])[i%4],2)
for y in(49,0,-50): bunting(s,(-140,y,H-9),(140,y,H-9),7,40,('xred','crm','tealp','duck'))
for k_,(x,a,z,w) in enumerate(((-60,yy1,0,0),)): pass
booth(s,-60,-90+0,math.pi/2,18,46) if False else None
balloons(s,-138,-88,1.4,8,3,30); s.box((-138,-88,.8),(3,3,1.6),'iron','prop',.3); balloons(s,140,86,1.4,6,9,34); s.box((140,86,.8),(3,3,1.6),'iron','prop',.3)
for x in(-96,-72): s.box((x,-90,3.4),(16,5,1),'pine','prop',.2); [s.box((x+e*6,-90,1.5),(1,4.4,3),'iron','prop',.2) for e in(1,-1)]
wallpic(s,'po_clown',(100,y0+.7,16),15.4,22,'+y','pa',.6); wallpic(s,'wayout',(-120,y0+.7,30),18,9,'+y','pl',.6) if 'wayout' in A else None
s.supports(18,('plastic',),('blocks',),2.0)
gablecat(s,108,6,0,2.2,scale=.7) if False else gablecat(s,-140,4,0,.4,scale=.8)
s.meta['key']=[-72,1.4,90.0]
line(s,'ball',.02,.05,3,-10.4); line(s,'marble',.17,.21,4,-10.6); line(s,'coin',.52,.56,3,10.6)
s.meta['mach']=dict(k='mirrorhall',wave=s.meta['wave'],doors=s.meta['doors'],barrel=s.meta['barrel'])
s.meta.update(title='Hall of Mirrors')
if __name__=='__main__': main(s,(0,24,14),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
