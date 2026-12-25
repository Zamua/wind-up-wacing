# 5. YOUR STREET, twenty past six. Off the bus into the gutter, under the parked cars or over the leaves, up the parcels and in at the letter box.
from homekit import *
s=Room('street',(-200,200,-190,150,150)); r=s.rng; SUN=(.955,-.05,.20); s.meta.update(zs=[1.4,7.5,14,26,44,64,96,130],baseSurf='tile'); hour(s,SUN,'#6288c0','#f0b890','#ffc27a',.72,3.0,7)
sun=light('SUN',(0,0,0),3.6,(1.,.70,.42),.03); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
M('stucco','plaster','#e4d2ac',.9,0,40); M('chalk','paint','#f4f2ea',1,0,24); M('puddle','plain','#5a6a78',.03,0,16,'#3a4650'); M('mail','paint','#c79a3e',.3,.6,24); M('cardp','plain','#c49a66',.85,0,20,'#c49a66'); M('hedge','paint','#3f5f2c',.9,0,14)
KY,FY=-20,104; PZ=6.0; DX=120
oneway(s,([(-199,-42,14,16,'air'),(-188,-42,12,16,'air')],[(-176,-42,8.4,16,'air'),(-160,-42,.05,16,'ttape'),(-132,-41,.05,16,'ttape'),(-108,-45,.05,16,'ttape'),(-88,-58,.05,16,'ttape'),(-78,-80,.05,16,'ttape'),(-75,-106,.05,16,'ttape'),(-67,-130,.05,16,'ttape'),(-50,-148,.05,16,'ttape'),(-24,-156,.05,16,'ttape'),(20,-157,.05,16,'ttape'),(70,-153,.05,16,'ttape'),(116,-157,.05,16,'ttape'),(148,-153,.05,16,'ttape'),(170,-138,.05,16,'ttape'),(182,-116,.05,16,'ttape'),(184,-88,.05,16,'ttape'),(178,-62,.05,16,'ttape'),(160,-42,.05,15,'ttape'),(134,-34,.05,14,'ttape'),(90,-34,.05,14,'ttape'),(40,-34,.05,14,'ttape'),(24,-33.6,.05,14,'ttape'),(14,-33.4,.6,14,'board'),(-5,-31.6,PZ+.4,14,'board'),(-20,-25.6,PZ+.5,14,'board'),(-32,-20,PZ+.4,14,'board'),(-42,-16,PZ+.05,15,'pave'),(-64,-9,PZ+.05,15,'pave'),(-88,-3,PZ+.05,15,'pave'),(-105,12,PZ+.05,15,'pave'),(-106,34,PZ+.05,15,'pave'),(-90,48,PZ+.05,15,'pave'),(-70,43,PZ+.05,15,'pave'),(-56,27,PZ+.05,15,'pave'),(-38,16,PZ+.05,15,'pave'),(-12,14,PZ+.05,14,'pave'),(10,9,PZ+.05,14,'pave'),(28,3,PZ+.05,15,'pave'),(44,4,PZ+.05,15,'pave'),(52,7,PZ+.5,14,'card'),(74,16,PZ+9,13,'card'),(98,27,PZ+23,13,'card'),(114,43,PZ+37,13,'card'),(120,62,PZ+47,12.5,'card'),(DX,84,PZ+53,12,'card'),(DX,100,PZ+54,12,'card'),(DX,112,PZ+54,12,'slot'),(DX,122,PZ+52,12,'slot')]))
short(s,[(-78,-72,.05,14),(-70,-84,.05,14),(-54,-90,.05,14),(-20,-91,.05,14),(56,-90,.05,14),(130,-90,.05,14),(162,-88,.05,14),(178,-78,.05,14)],(-79,-76),(181,-72))
s.build(); s.startline('near')
for idx in s.segs(('pave',)): s.tapes(idx,'near','chalk')
for idx in s.segs(('board',)): s.sweep(idx,lambda w:[(-w/2-1.4,0),(w/2+1.4,0),(w/2+1.4,-1.1),(-w/2-1.4,-1.1)],'timber','wood')
# ---- road, kerb, pavement
flatp(s,-200,200,-190,KY-3,0,'asphalt','floor','tile',34); s.box((0,KY-1,PZ/2-.2),(400,5,PZ+.4),'concr','prop',.7); flatp(s,-200,200,KY+1,FY+30,PZ,'slabs','near','tile',30)
s.box((0,KY-6.6,.05),(400,7,.12),'tar' if 'tar' in MATS else 'concr',None,0) if False else None
for sg_ in range(8): s.box((-190+sg_*52,-136,.10),(30,3,.2),'tapew',None,0)
flatp(s,-326,326,-300,-190,0,'asphalt','far',None,8); s.box((0,-214,PZ/2),(652,6,PZ),'concr',None,.6,lm='far'); flatp(s,-326,326,-300,-216,PZ,'slabs','far',None,6)
for sg in(1,-1): flatp(s,200 if sg>0 else -326,326 if sg>0 else -200,-190,KY-3,0,'asphalt','far',None,6); s.box((sg*263,KY-1,PZ/2-.2),(126,5,PZ+.4),'concr',None,.7,lm='far'); flatp(s,200 if sg>0 else -326,326 if sg>0 else -200,KY+1,FY+30,PZ,'slabs','far',None,6)
# ---- your house: grey-blue boards, white windows, a red-brown door with a brass letter box
def boards(x0,x1,z0,z1,y=FY): n=int(round((z1-z0)/6.4)); [s.box(((x0+x1)/2,y+1.4,z0+(q+.5)*(z1-z0)/n),(x1-x0,2.0,(z1-z0)/n+.7),'siding','prop' if z0+q*6.4<90 else None,.12,(-.11,0,0)) for q in range(n)]
H0,H1=36,206; TH=PZ+15; HD=84; DW=40
def window_(x,z,w,h,y=FY,lit=None,fr='winf',curtain_=None):
    (glowbox(s,(x,y+1.2,z),(w,.6,h),lit) if lit else s.box((x,y+1.2,z),(w,.6,h),'glassd',None,0)); [s.box((x+sg*(w/2+1.4),y-.6,z),(3.4,3,h+5.6),fr,None,.2) for sg in(1,-1)]; [s.box((x,y-.6,z+sg*(h/2+1.4)),(w+6,3.4,3.4),fr,None,.2) for sg in(1,-1)]; s.box((x,y-.2,z),(1.4,2,h),fr,None,.1); s.box((x,y-.2,z+h*.08),(w,2,1.4),fr,None,.1); s.box((x,y-2.4,z-h/2-2.6),(w+10,6,2),fr,None,.3)
lampm(s,'homew','#ffc878',2.0,1.5); lampm(s,'kidw','#ffd9a0',2.4,1.9)
wx,ww,wz,wh=66,34,PZ+58,46
boards(H0,wx-ww/2-3,PZ+10,240); boards(wx+ww/2+3,DX-DW/2-4,PZ+10,240); boards(DX+DW/2+4,H1,PZ+10,240); boards(wx-ww/2-3,wx+ww/2+3,PZ+10,wz-wh/2-4); boards(wx-ww/2-3,wx+ww/2+3,wz+wh/2+4,240); boards(DX-DW/2-4,DX+DW/2+4,TH+HD+4,240); s.box(((H0+H1)/2,FY+2,PZ+5),(H1-H0,5,10),'concr','prop',.4); s.box((H0,FY,124),(4,5,236),'winf','prop',.3); s.box((H1,FY,124),(4,5,236),'winf','prop',.3)
window_(wx,wz,ww,wh); window_(wx-8,186,32,44); window_(DX,188,40,48,lit='kidw'); window_(178,PZ+60,28,44); window_(180,186,28,44)
for a,m in((-13,'xred'),(-7,'xblue'),(-1,'duck'),(6,'xgreen')): s.box((DX+a,FY+.4,168),(4.2,1.4,2.0),m,None,.4); s.box((DX+a-.3,FY+.4,169.6),(2.4,1.3,1.6),m,None,.5)      # toy cars on the sill, seen from the street
s.box((DX,FY+3.6,TH+HD/2),(DW,2.4,HD),'doorr',None,.3); s.o[-1]['o'].hide_render=False
dr=s.o.pop(); D.objects.remove(dr['o']); SZ=PZ+54; sh=(SZ-.8,SZ+8.4); sw=14.4        # the door with its letter box open
s.box((DX,FY+3.6,(TH+sh[0])/2),(DW,2.4,sh[0]-TH),'doorr','prop',.2); s.box((DX,FY+3.6,(sh[1]+TH+HD)/2),(DW,2.4,TH+HD-sh[1]),'doorr','prop',.2); [s.box((DX+sg*(DW/4+sw/4),FY+3.6,(sh[0]+sh[1])/2),(DW/2-sw/2,2.4,sh[1]-sh[0]),'doorr','prop',.1) for sg in(1,-1)]
for sg in(1,-1): s.box((DX,FY+2.0,(sh[0]+sh[1])/2+sg*((sh[1]-sh[0])/2+1)),(sw+5,1.2,2.0),'mail','prop',.4); s.box((DX+sg*(sw/2+1.2),FY+2.0,(sh[0]+sh[1])/2),(2.0,1.2,sh[1]-sh[0]+2),'mail','prop',.4)
s.box((DX,FY-1.8,sh[1]+4.6),(sw+1,.8,9.4),'mail',None,.3,(-1.05,0,0))
for x in(-9.4,9.4): [s.box((DX+x,FY+2.2,z),(13,1.0,h),'doorr',None,.5) for z,h in((TH+15,20),)]; s.box((DX+x,FY+2.0,TH+HD-14),(13,.8,16),'homew',None,0,lm='none')
light('POINT',(DX,FY+10,SZ+4),5200,(1.,.72,.38),2)   # through the slot you see the hall itself
s.lathe((DX+15.6,FY+1.4,TH+36),[(2.6*math.sin(b),-2.6*math.cos(b)) for b in np.linspace(0,math.pi,10)],'mail',None,18); sign(s,'no12',(DX,FY+2.1,TH+58),11,11,-math.pi/2,'art3',.4,'mail'); sign(s,'nojunk',(DX,FY+2.1,sh[0]-6.2),15,5.6,-math.pi/2,'art3',.2,'page')
[s.box((DX+sg*(DW/2+2.4),FY,TH+HD/2+1),(4.8,6,HD+4),'winf','prop',.3) for sg in(1,-1)]; s.box((DX,FY,TH+HD+3.4),(DW+9.6,6,5.4),'winf',None,.3)
for q,(y,d) in enumerate(((FY-4,16),(FY-15,14),(FY-27,13))): s.box((DX,y-0,PZ+(15-q*5)/2),(60,d,15-q*5),'concr','prop',.6)
s.box((DX,FY-13,TH+HD+16),(66,30,3),'winf',None,.5); [s.tube([(DX+sg*28,FY-24,TH+HD+15),(DX+sg*28,FY+1,TH+HD-8)],1.1,'winf') for sg in(1,-1)]; s.box((DX,FY-10,TH+HD+12.8),(4,4,3),'iron',None,.3); ball(s,(DX,FY-10,TH+HD+10),2.6,lampm(s,'porch','#ffc46a',7,5),lm='none'); s.glow((DX,FY-10,TH+HD+10),'#ffc46a',2.4,.8); light('POINT',(DX,FY-14,TH+HD+4),15000,(1.,.70,.34),2.2)
s.box((DX-9,FY-9.6,TH+.5),(30,12,.9),'knit_red' if 'knit_red' in MATS else 'polyR','cloth',.2) if False else None
# parcels: the way up
def parcel(x,y,z,w,d,h,rz,lab=True): s.box((x,y,z+h/2),(w,d,h),'cardp','prop',.3,(0,0,rz)); s.box((x,y,z+h/2),(w+.12,3.2,h+.12),'tapew' if False else 'pine',None,0,(0,0,rz)); lab and s.decal((x+w*.12,y-d*.18,z+h+.09),(w*.52,w*.31),A3['parcel'],rz,'near','art3')
for x,y,w,d,rz in((70,14.5,15,12,.35),(91,24,18,13,.4),(108,38.5,16,14,.75),(118.5,58,14,15,1.35),(120,77,12.6,15,1.57)):
    i=s.near(x,y); h=min(s.P[j][2] for j in range(i-9,i+10))-PZ-1.4; n=max(1,int(round(h/15))); [parcel(x+r.uniform(-.8,.8),y+r.uniform(-.8,.8),PZ+q*h/n,w-q*.4,d-q*.4,h/n-.1,rz+r.uniform(-.09,.09),False) for q in range(n)]
parcel(152,86,PZ,26,20,17,.12); parcel(150,85,PZ+17,17,13,10,-.25); gablecat(s,150,85,PZ+27.1,2.6,'cat',.98); s.meta['cat']=[150,round(PZ+29,1),-85]; parcel(90,88,PZ,20,17,24,-.1)
sign(s,'parcel',(152+1.2,75.8,PZ+9),16,9.6,-math.pi/2+.12,'art3',.1,'page')
# ---- the neighbour, a gate, bins, hedge
s.box((-86,FY+2,124),(232,5,236),'stucco','prop',0); s.box((-86,FY-.4,PZ+8),(232,3,16),'concr','prop',.4); window_(-6,PZ+56,34,46,fr='winfc'); window_(-150,PZ+56,34,46,fr='winfc',lit='homew'); window_(-6,186,32,44,fr='winfc'); window_(-80,186,32,44,fr='winfc'); window_(-150,186,32,44,fr='winfc'); s.box((-84,FY-.8,PZ+48),(38,2,84),'doorgr','prop',.3); [s.box((-84+sg*21,FY-1,PZ+48),(4.4,4,88),'winfc',None,.3) for sg in(1,-1)]; s.box((-84,FY-1,PZ+93),(46,4,5),'winfc',None,.3); s.box((-84,FY-9,PZ+3.4),(56,16,6.8),'concr','prop',.5); ball(s,(-70,FY-2.6,PZ+44),2.2,'mail')
for x0,x1 in((-196,-118),(-52,24),): leaves(s,[(r.uniform(x0,x1),86+r.uniform(-7,7),PZ+r.uniform(2,30)) for _ in range(int((x1-x0)*30))],'hedge',(1.4,2.4),int(x1)+300); s.box(((x0+x1)/2,86,PZ+14),(x1-x0-3,12,28),'hedge','prop',1); leaves(s,[(r.uniform(x0,x1),86+r.uniform(-8,8),PZ+r.uniform(29,31)) for _ in range(140)],'aut1',(1.2,2.0),int(x1)+301)
def bin_(x,y,rz,m): C,Sn=math.cos(rz),math.sin(rz); s.lathe((x,y,PZ+2),[(0,0),(9,0),(11.2,38),(0,38)],m,'prop',4); s.o[-1]['o'].rotation_euler=(0,0,rz+math.pi/4); s.box((x,y,PZ+41.4),(18.5,19,2.6),m,'prop',.8,(0,.05,rz)); s.cyl((x-C*9,y-Sn*9,PZ+3.4),3.4,19,'black','Y','prop',18,.3,rot=(0,0,rz))
bin_(192,72,1.5,'busblue'); bin_(170,64,1.7,'leafd'); 
# ---- the tree, the lamp, the sign
tree(s,-26,52,8,150,11,(70,5200),('aut0','aut1','aut2'),'near','prop',k=(2.8,5.0),zc=196); s.sheet(*np.meshgrid(np.linspace(-48,-4,8),np.linspace(34,72,8),indexing='ij'),np.full((8,8),PZ+.12),'soil' if 'soil' in MATS else 'barkt','rug'); [s.box((-26+a,53+b,PZ+.6),(c,d,1.6),'concr','prop',.3) for a,b,c,d in((0,20,48,2.4),(0,-20,48,2.4),(23,0,2.4,42),(-23,0,2.4,42))]
post(s,30,-9,98,'#ffb45a',30000); s.o[-1]; lost(s,(30-1.6,-9,PZ+34),math.pi,10); post(s,-190,-9,98,'#ffb45a',30000)
s.cyl((186,-10,52),1.3,104,'iron','Z','prop',14,.1); sign(s,'street',(186,-10,98),44,9.7,-math.pi/2+.0,'art3',.8,'steelw',both=True)
s.decal((-86,34,PZ+.03),(30,30),A3['hop'],.3,'near','art3') if False else None
packs(s,[((58,58,PZ+1.4),(12,9,2.6),.5,'paper')],lm='near',col='prop') if False else s.decal((66,52,PZ+.5),(13,18),A3['paper'],.5,'near','art3'); s.box((66,52,PZ+.2),(13.2,18.2,.4),'page','paper',.05,(0,0,.5))
s.cyl((156,34,PZ+.9),1.9,9,'can0' if 'can0' in MATS else 'xred','X','prop',18,.2,rot=(0,0,.6)) if False else None
# ---- parked: the game's own cars, as big as cars are
bigcar(s,'dozer',56,-90,0,0,50,'#d8a32a',.5); s.box((2.4,-74+22,24),(.8,26,7.4),'black',None,.2) if False else None
# ---- where the road ends, above the one the lorry came by (gfx/thresholds.js): red and white boards, with a gap where the lorry stands
for y0,y1,z in((-188,-84,0),(-2,80,PZ)):
    n=int(round((y1-y0)/10.4)); h=(y1-y0)/n; [s.box((-190.2,y0+(q+.5)*h,z+e),(1.5,h+.02,5.6),'xred' if (q+k)%2 else 'winf','prop',.12) for k,e in enumerate((12,21)) for q in range(n)]; [s.box((-188.6,y,z+13),(2.0,2.6,26),'iron','prop',.3) for y in np.linspace(y0+4,y1-4,5)]
# ---- across the road: dark brick, cream frames
for x0,x1,lit in((-326,-150,((1,0),)),(-148,60,((2,0),)),(62,326,((0,1),(3,0)))): house(s,x0,x1,-296,216,1,'redbrick',lit,3,3 if x1-x0<200 else 4,'winfc',False,'far','homew',14,PZ); s.box(((x0+x1)/2,-292,214),(x1-x0,12,7),'concr',None,.8,lm='far')
bigcar(s,'captain',120,-254,PZ+.1,math.pi,50,'#a23a34',.24,'far',None)
for x,k in((-60,21),(262,23)): tree(s,x,-236,7,140,k,(58,3000),('aut0','aut1','aut2'),'far',None,k=(3.4,6.0),zc=186)
# ---- leaves, puddles, water in the gutter
P0=s.P[:int(np.searchsorted(s.L,s.end))]; dist=lambda x,y:float(np.min(np.hypot(P0[:,0]-x,P0[:,1]-y)))
def strew(n,x0,x1,y0,y1,z,seed,near_=9,m=('aut0','aut1','aut2')):
    q=np.random.RandomState(seed); L=[]
    while len(L)<n:
        x,y=q.uniform(x0,x1),q.uniform(y0,y1)
        if dist(x,y)<near_ and q.rand()>.06: continue
        L.append((x,y,z+q.uniform(.1,.5)))
    [leaves(s,L[i::len(m)],k,(1.1,2.0),seed*3+i,tilt=.16) for i,k in enumerate(m)]
strew(1500,-120,60,-14,84,PZ,1); strew(500,-198,196,KY-13,KY-4,0,2,0); strew(380,60,196,-14,96,PZ,3); strew(520,-196,196,-186,KY-14,0,4)
def heap(x,y,z,R,h,n,seed): q=np.random.RandomState(seed); L=[]; [L.append((x+R*u*math.cos(t),y+R*u*math.sin(t),z+h*(1-u*u)*q.uniform(.55,1.05)+.2)) for u,t in zip(q.uniform(0,1,n)**.6,q.uniform(0,6.283,n))]; [leaves(s,L[i::3],k,(1.4,2.5),seed+i,tilt=.6) for i,k in enumerate(('aut0','aut1','aut2'))]; s.lathe((x,y,z),[(R*.92,0),(R*.6,h*.55),(R*.3,h*.8),(0,h*.88)],'aut0','rug',20)
heap(4,40,PZ,19,9,900,5); heap(-82,21,PZ,11,6,460,6); heap(-148,-26.5,0,7,3.2,240,7)
for x,y,a,b,z in((-60,-104,20,9,0),(150,-120,18,10,0),(-8,-34,30,6,0),(140,-40,34,10,0),(176,20,16,9,PZ)): s.add(mesh('pud',[(x,y,z+.06)]+[(x+a*math.cos(t)*(1+.16*math.sin(3*t+x)),y+b*math.sin(t)*(1+.2*math.sin(2*t+y)),z+.06) for t in np.linspace(0,2*np.pi,40,endpoint=False)],[(0,1+i,1+(i+1)%40) for i in range(40)],None,False),'puddle',None,'near')
s.box((-60,KY-6,.12),(22,7,.3),'iron','tile',.1); [s.box((-60-9+q*3,KY-6,.32),(1.4,5.6,.2),'black',None,0) for q in range(7)]
for x,y,k in((-96,-100,'ball'),(150,-20,'ball')): s.prop(k,x,y,0,0)
dome(s,'dawn',SUN,'#f4bc90'); s.meta.update(title='Your street',noend=1)
if __name__=='__main__': main(s,(40,20,20),nearsize=int(os.environ.get('NEAR',4096)),floorsize=1024,farsize=1024)
