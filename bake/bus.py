# 4. THE NUMBER 42, ten to six. Over the roof of the first bus, down onto the bread van, up onto the next bus, and straight into the sunrise. The street goes by underneath (all "mv_" things repeat every 320 and slide past).
from homekit import *
s=Room('bus',(-327,600,-150,150,150)); r=s.rng; SUN=(.985,.10,.135); BASE=-125; s.meta.update(base=BASE,zs=[-115,-80,-40,-6,1.4,6,14,30,56,90],baseSurf='tile'); hour(s,SUN,'#3c5a96','#c98a86','#ffb070',.62,3.4,9)
sun=light('SUN',(0,0,0),2.6,(1.,.60,.34),.035); sun.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler()
M('alu','paint','#c9ced2',.3,.5,24); M('van','paint','#f0cf8c',.3,0,30); M('crust','paint','#c5803a',.7,0,18); M('crustl','paint','#ecc583',.8,0,18); M('rubberb','rubber','#1c1d20',.8,0,8); M('brown','brick','#a88470',.9,0,30,'#5c4436'); M('tar','asphalt','#8a8a90',.9,0,60,'#34363a')
A0,A1=-327,-66; V0,V1=-14,112; B0,B1=140,352; T0,T1,TZ=398,520,-10; VZ=-9; VY=14
oneway(s,([(-316,0,.05,18,'ttape'),(-300,0,.05,18,'ttape')],[(-284,0,.05,18,'ttape'),(-262,-4,.05,17,'ttape'),(-232,-20,.05,16,'ttape'),(-200,-22,.05,16,'ttape'),(-172,-2,.05,16,'ttape'),(-146,16,.05,16,'ttape'),(-122,12,.05,16,'ttape'),(-106,8,.4,16,'hatch'),(-80,7,10,16,'hatch'),(-70,7,14,16,'air'),(-40,9,16,16,'air'),(-8,12,1,16,'air'),(4,14,VZ+.05,16,'ttape'),(30,16,VZ+.05,16,'ttape'),(56,13,VZ+.05,16,'ttape'),(74,10,VZ+.5,16,'spoil'),(100,7,VZ+9.4,16,'spoil'),(112,5,VZ+14,16,'air'),(130,2,VZ+16,16,'air'),(152,0,.6,16,'air'),(172,-2,.05,17,'ttape'),(212,-20,.05,16,'ttape'),(246,-12,.05,16,'ttape'),(276,8,.05,16,'ttape'),(302,7,.05,16,'ttape'),(318,5,.4,16,'hatch'),(342,3,9.6,16,'hatch'),(352,2,13.4,16,'air'),(376,1,14,16,'air'),(408,2,-5,16,'air'),(420,4,TZ+.05,16,'ttape'),(446,8,TZ+.05,16,'ttape'),(474,-7,TZ+.05,16,'ttape'),(486,-6.8,TZ+.1,16,'spoil'),(497,-5.2,TZ+1.8,16,'spoil'),(509,-2.8,TZ+7,16,'spoil'),(522,-.6,4.4,16,'spoil'),(528,0,4.95,16,'spoil'),(536,0,5.0,17,'ttape'),(566,0,5.0,17,'ttape'),(582,0,5.4,17,'air'),(594,0,4.6,17,'air')]))
s.build(); s.startline('near')
# ---- the buses. Their roofs are the road
def bus(x0,x1,front,back,num,body='busred',roof='buscream',lay='floor'):
    c,L=(x0+x1)/2,x1-x0; hw=46; X=np.linspace(x0,x1,max(4,int(L/12))); prof=[(-hw,-9),(-hw+1.2,-4),(-hw+4,-1.2),(-hw+8,0)]; P=np.array([[(x,y,z) for y,z in prof] for x in X]); 
    flatp(s,x0,x1,-hw+8,hw-8,0,roof,lay,'tile',12)
    for sg in(1,-1):
        Q=np.array([[(x,sg*y,z) for y,z in prof] for x in X]); v,f=grid(Q); o=mesh('rs',v,f,None,True); (o.data.flip_normals() if o.data.polygons[0].normal.z<0 else None); s.add(o,roof,'tile'); s.box((c,sg*(hw-7.4),.5),(L,.9,1.0),'alu','plastic',.2)
        s.box((c,sg*(hw-.6),-15),(L,1.2,12.4),body,'prop',0); s.box((c,sg*(hw-1.5),-39),(L,.5,38),lampm(s,'buswin','#ffdca0',1.1,.85),None,0,lm='none'); s.box((c,sg*(hw-.6),-84),(L,1.2,54),body,'prop',0); s.box((c,sg*(hw-.4),-59.4),(L,1.3,3),roof,None,0)
        for x in np.arange(x0+2,x1,34): s.box((x,sg*(hw-.7),-39),(3.4,1.6,38),body,None,0)
        for x in np.arange(x0+20,x1-12,34):      # who is up at this hour
            if r.random()<.42: ball(s,(x+r.uniform(-7,7),sg*(hw-1.2),-44),4.4,'black',(.9,.12,1.1),None,14,'none'); ball(s,(x,sg*(hw-1.2),-57),8,'black',(1,.1,1),None,14,'none') if False else None
    if front: s.box((x1-.6,0,-60),(1.4,2*hw-2,108),body,'prop',0); s.box((x1+.3,0,-44),(1,2*hw-12,44),'glassd',None,0); sign(s,'dest',(x1+.6,0,-13),52,13.2,0,'art3l',.5,'black'); [ball(s,(x1+.6,sg*34,-92),5,lampm(s,'head','#fff0cc',10,6),(.4,1,1),lm='none') for sg in(1,-1)]
    if back: s.box((x0+.6,0,-60),(1.4,2*hw-2,108),body,'prop',0); s.box((x0-.4,0,-38),(1,2*hw-24,36),'glassd',None,0); sign(s,'dest',(x0-.7,0,-13),44,11.2,math.pi,'art3l',.5,'black'); [s.box((x0-.6,sg*36,-84),(1,7,12),lampm(s,'tail','#ff2a1c',7,4.5),None,0,lm='none') for sg in(1,-1)]; [s.box((x0-.6,sg*36,-70),(1,7,8),'polyR',None,0) for sg in(1,-1)]
    s.box((c,0,-116),(L-4,80,8),'black',None,0); [s.cyl((x,sg*41,-106),18.5,10,'tyreb','Y',None,30,1.4) for x in(x0+58,x1-62) for sg in(1,-1) if x0+20<x<x1-20]; [s.cyl((x,sg*46.2,-106),9,1.4,'alu','Y',None,20,.2) for x in(x0+58,x1-62) for sg in(1,-1) if x0+20<x<x1-20]
    s.decal(((x0+x1)/2+(18 if num=='roof42' else 14),-2 if num=='roof42' else 22,.045),(34,34),A3[num],-math.pi/2,'near','art3')
bus(A0,A1,True,False,'roof42'); bus(B0,B1,True,True,'roof7',body='busblue',roof='busroofb')
ribs=lambda x0,x1,step,z=0,hw=37:[s.box((x,0,z+.10),(.8,2*hw,.24),'alu',None,.08) for x in np.arange(x0,x1,step)]; ribs(-310,-120,38); ribs(160,312,38)
# things on the roof to go round: a cooling unit, hatches, a mast, a lost ball, a pigeon family's nest
s.box((-226,12.4,4.4),(44,26,9),'alu','prop',2.0); [s.box((-226+q*4.4,12.4,9.1),(1.6,20,.5),'black',None,0) for q in range(-4,5)]; s.box((-164,-25,1.4),(20,20,2.8),'alu','prop',.8); s.box((-164,-25,3),(16,16,.6),'glassd',None,.3); s.box((-116,-22,1.4),(20,20,2.8),'alu','prop',.8); s.box((-116,-22,3),(16,16,.6),'glassd',None,.3)
s.box((240,19.4,4.0),(36,22,8),'alu','prop',2.0); [s.box((240+q*4.4,19.4,8.1),(1.6,17,.5),'black',None,0) for q in range(-3,4)]; s.box((292,-20,1.4),(20,20,2.8),'alu','prop',.8); s.box((292,-20,3),(16,16,.6),'glassd',None,.3)
for x,y in((-290,24),(204,14)): s.lathe((x,y,0),[(0,0),(3,0),(3,.8),(.9,1.6),(.35,3)],'black','prop',18); s.tube([(x,y,2),(x-3,y,16),(x-8,y,30)],.22,'black'); 
s.lathe((-196,30,0),[(0,0),(6.4,0),(8.2,2),(8.6,4),(7.4,4.2),(6.2,2.2),(0,1.6)],'timber','rug',22); s.tube([(-196+8*math.cos(q*2.4)*(.9+.12*math.sin(q*7)),30+8*math.sin(q*2.4)*(.9+.12*math.cos(q*5)),1.4+(q%5)*.7) for q in range(70)],.32,'pine',False,None,4); [ball(s,(-196+a,30+b,3.0),1.7,'cream',(1,1,1.3)) for a,b in((-1.8,.6),(1.8,-.4),(.2,2.2))]
hx0,hx1=-108,-73      # the hatch that somebody left open: a ramp
for idx in s.segs(('hatch',)): s.sweep(idx,lambda w:[(-w/2-1,0),(w/2+1,0),(w/2+1,-.9),(-w/2-1,-.9)],'alu','plastic'); [s.sweep(idx,lambda w,sg=sg:[(sg*(w/2+.6)-.5,-.5),(sg*(w/2+.6)-.5,1.2),(sg*(w/2+.6)+.5,1.2),(sg*(w/2+.6)+.5,-.5)],'tapey','plastic') for sg in(1,-1)]
[s.box((-84,8+sg*7.4,4.2),(1,1,8),'steel','prop',0) for sg in(1,-1)]; [s.box((338,3.4+sg*7.4,3.9),(1,1,7.4),'steel','prop',0) for sg in(1,-1)]
# ---- the van of Early Bread, with a loaf as long as a car on its roof
c,L=(V0+V1)/2,V1-V0; vz=VZ; hw=34; s.box((c-10,VY,vz-1.2),(L-20,2*hw,2.4),'vanroof','tile',1.1); s.box((c-10,VY,vz-40),(L-20.4,2*hw-1,76),'van','prop',.8); s.box((V1-8,VY,vz-52),(26,2*hw-3,54),'van','prop',4); s.box((V1-3,VY,vz-40),(20,2*hw-9,20),'glassd',None,3); [s.cyl((x,VY+sg*30,-108),17,9,'tyreb','Y',None,28,1.2) for x in(V0+28,V1-24) for sg in(1,-1)]; [s.cyl((x,VY+sg*34.8,-108),8.5,1,'alu','Y',None,20,.2) for x in(V0+28,V1-24) for sg in(1,-1)]
for sg in(1,-1): sign(s,'bread',(c-12,VY+sg*(hw+.1),vz-34),88,24.5,sg*math.pi/2,'art3',.5,'van')
s.box((V0-.4,VY,vz-40),(1,.8,70),'black',None,0); sign(s,'bread',(V0-.6,VY,vz-16),52,14.5,math.pi,'art3',.4,'van'); [s.box((V0-.6,VY+sg*30,vz-62),(1,5,12),'tail',None,0,lm='none') for sg in(1,-1)]; [s.box((V0-.8,VY+sg*3,vz-46),(1.2,1.4,14),'steel',None,.3) for sg in(1,-1)]
P=[]; bx,by=40,VY+24
for x in np.linspace(-26,26,27): k=(1-abs(x/26)**5)**.5; P.append([(bx+x,by+8.2*k*math.cos(t)*(1+.18*max(0,math.sin(t))),vz+.2+6.4*k+7.4*k*math.sin(t)*(1.12 if math.sin(t)>0 else .85)+.8*math.cos(x*.75)*max(0,math.sin(t))) for t in np.linspace(0,2*np.pi,28,endpoint=False)])
v,f=grid(np.array(P),True); o=mesh('loaf',v,f,None,True); (o.data.flip_normals() if o.data.polygons[7].normal.dot(o.data.polygons[7].center-Vector((bx,by,vz+7)))<0 else None); s.add(o,'crust','prop'); [s.tube([(bx+q-4*math.cos(t),by+7.6*math.cos(t),vz+8.0+8.1*math.sin(t)) for t in np.linspace(.5,2.6,9)],.75,'crustl',False,None,6) for q in(-16,-8,0,8,16)]
for idx in [q for q in s.segs(('spoil',)) if s.P[q[0]][0]<300]: s.sweep(idx,lambda w:[(-w/2-2,0),(w/2+2,0),(w/2+2,-1),(-w/2-2,-1)],'busblue','plastic'); [s.sweep(idx,lambda w,sg=sg:[(sg*(w/2+1.6)-.5,-.5),(sg*(w/2+1.6)-.5,1.2),(sg*(w/2+1.6)+.5,1.2),(sg*(w/2+1.6)+.5,-.5)],'alu','plastic') for sg in(1,-1)]
i=s.near(95,8); s.box((95,8,(vz+s.P[i][2]-1)/2),(2,14,s.P[i][2]-vz-1),'busblue','prop',.2)
# ---- the lorry in front carries planks, and the pile leans up to the roof of its cab
r2=random.Random(4); Ym=0
for q in range(13):
    y=-33+q*5.5; a,b=T0+r2.uniform(-5,3),T1+r2.uniform(-4,2); s.box(((a+b)/2,y,TZ-1.1),(b-a,5.3,2.2),('timber','pine','timber','oak')[r2.randint(0,3)],'wood',.15)
    for l in range(4): e=r2.uniform(-4,4); s.box(((T0+T1)/2+e,y,TZ-3.6-l*2.7),(T1-T0,5.2,2.5),('timber','pine','oak')[r2.randint(0,2)],'prop' if l==0 else None,.15)
s.box((458,0,TZ-22),(140,74,8),'iron','prop',.6); s.box((470,0,-60),(180,30,14),'black',None,.6); [s.cyl((x,sg*30,-108),17,12,'tyreb','Y',None,28,1.2) for x in(424,462,556) for sg in(1,-1)]; [s.cyl((x,sg*36.4,-108),8.5,1,'alu','Y',None,20,.2) for x in(424,462,556) for sg in(1,-1)]
for sg in(1,-1):
    for x in(T0+8,T0+44,T0+80,T1-6): s.box((x,sg*37.6,TZ-7),(3,2.4,26),'iron','prop',.3)
    s.tube([(T0+8,sg*37.6,TZ+4),(T1-6,sg*37.6,TZ+4)],.5,'black',False,'prop',6); s.box((T0-1,sg*28,-40),(1.4,8,10),'tail',None,0,lm='none'); [s.tube([(x,sg*37.4,TZ-16),(x,sg*36.8,TZ+.7),(x,0,TZ+1.1)],.5,'xred' if 'xred' in MATS else 'polyR') for x in(T0+26,T1-22)]
s.box((T0-1,0,-52),(2,50,8),'tapey',None,.2); sign(s,'plate1' if 'plate1' in A3 else 'plate0',(T0-2.4,0,-52),24,6,math.pi,'art3',.4,'black')
s.box((553,0,-51),(56,72,110),'chuteY','prop',5); s.box((553,0,4.4),(50,62,1.2),'vanroof','tile',.4); s.box((580.6,0,-20),(2,60,36),'glassd',None,2); [s.box((553,sg*36,-22),(34,1,30),'glassd',None,1) for sg in(1,-1)]; s.box((582,0,-82),(4,62,20),'alu',None,1); [ball(s,(582.6,sg*28,-66),5.4,'head',(.4,1,1),lm='none') for sg in(1,-1)]
lampm(s,'amberl','#ffa02a',8,5); [ (ball(s,(575,y,6.2),1.5,'amberl',(1,1.3,.9),n=12,lm='none'),s.glow((575,y,6.8),'#ffa02a',1.4,.8)) for y in(-26,-15,15,26)]
for sg in(1,-1): s.cyl((523.6,sg*31,-6),2.6,66,'alu','Z','prop',18,.2); s.cyl((523.6,sg*31,28),2.2,3,'black','Z',None,18,0,rot=(0,.5,0))
for idx in [q for q in s.segs(('spoil',)) if s.P[q[0]][0]>300]:
    s.sweep(idx,lambda w:[(-w/2-1.4,0),(w/2+1.4,0),(w/2+1.4,-1.2),(-w/2-1.4,-1.2)],'pine','wood'); [s.sweep(idx,lambda w,sg=sg:[(sg*(w/2+1.0)-.5,-.5),(sg*(w/2+1.0)-.5,1.1),(sg*(w/2+1.0)+.5,1.1),(sg*(w/2+1.0)+.5,-.5)],'timber','wood') for sg in(1,-1)]
bz=s.P[s.near(514.4,-2)][2]-2.0; s.box((516,-1,(TZ+bz)/2),(3,15,bz-TZ),'timber','prop',.2)
s.box((452,-22,TZ+4),(16,14,8),'pine','prop',.3,(0,0,.2)); s.box((452,-22,TZ+8.3),(17,15,.8),'timber','prop',.2,(0,0,.2)); s.lathe((486,20,TZ),[(0,0),(6,0),(6.6,9),(6.2,9.4),(0,9.4)],'polyR','prop',24)
# ---- dew
rd=np.random.RandomState(3); V_=[];F_=[]
for (x0,x1,y0,y1,z,n) in((-326,-68,-37,37,0,900),(142,350,-37,37,0,680),(T0,T1,-33,33,TZ,300),(-12,90,VY-32,VY+32,vz,300)):
    for _ in range(n):
        x,y,q=rd.uniform(x0,x1),rd.uniform(y0,y1),rd.uniform(.05,.15)*(1+1.*(rd.rand()<.06)); i=len(V_); V_.append((x,y,z+q*.62+.02)); V_+=[(x+q*.75*math.cos(t),y+q*.75*math.sin(t),z+q*.42+.02) for t in np.arange(0,6.2,math.pi/3)]+[(x+q*math.cos(t),y+q*math.sin(t),z+.03) for t in np.arange(0,6.2,math.pi/3)]
        F_+=[(i,i+1+k,i+1+(k+1)%6) for k in range(6)]+[(i+1+k,i+7+k,i+7+(k+1)%6,i+1+(k+1)%6) for k in range(6)]
M('dew','plain','#cfe0ee',.04,0,16); s.add(mesh('dew',V_,F_,None,True),'dew',None,'near')
# ==== everything from here on slides past
add_=s.add; mat_=s.mat
def mvm(m):
    n='mv_'+m
    if n not in MATS:
        MATS[n]=dict(MATS[m])
        if m in s.bm: q=s.bm[m].copy(); q['k']=n; s.bm[n]=q
    return n
s.add=lambda o,m,col=None,lm='near',colmesh=None:add_(o,mvm(m) if m else m,None,lm); s.mat=lambda k:mat_(k if k.startswith('mv_') else mvm(k)); Lp=320; h0=-Lp/2
flatp(s,h0,-h0,-190,190,BASE,'asphalt','near',None,18)
for x in np.arange(h0+20,-h0,64):
    for y in(-62,62): s.box((x,y,BASE+.15),(34,3.4,.3),'tapew',None,0)
for sg in(1,-1): s.box((0,sg*192,BASE+3.4),(Lp,8,6.8),'concr',None,.6); flatp(s,h0,-h0,196*sg if sg>0 else -262,262 if sg>0 else 196*sg,BASE+6.6,'slabs','near',None,8)
lampm(s,'winw','#ffb45a',2.4,1.5); lampm(s,'winc','#cfe2ff',1.4,.9)
def tank(x,y,z):    # a water tank on a roof
    s.cyl((x,y,z+30),15,30,'timber','Z',None,22,.4); s.lathe((x,y,z+45),[(16.4,0),(15.6,.8),(0,12)],'black',None,22); [s.tube([(x+a*11,y+b*11,z),(x+a*11,y+b*11,z+16)],.9,'iron') for a in(1,-1) for b in(1,-1)]; [s.tube([(x+math.cos(t)*15.2,y+math.sin(t)*15.2,z+q) for t in np.linspace(0,6.283,20)],.3,'iron') for q in(21,30,39)]
def fire(x,y,z0,z1,face):   # a fire escape
    for z in np.arange(z0,z1,46): s.box((x,y+face*8,z),(46,15,1),'iron',None,0); [s.tube([(x-23,y+face*15.4,z+q),(x+23,y+face*15.4,z+q)],.4,'iron') for q in(6,12)]; [s.box((x+a,y+face*15.4,z+6),(.5,.5,12),'iron',None,0) for a in range(-23,24,6)]; s.tube([(x-16,y+face*9,z),(x+16,y+face*9,z+46)],.7,'iron'); s.tube([(x-16,y+face*13,z),(x+16,y+face*13,z+46)],.7,'iron')
for x0,x1,H,wall,lit,rows,cols,fr in((h0,-58,128,'redbrick',((0,1),(2,2)),4,3,'winfc'),(-58,44,176,'brown',((1,0),(1,3),(0,4)),5,3,'winf'),(44,-h0,104,'siding',((2,1),(0,3)),4,3,'winf')):
    house(s,x0+.6,x1-.6,268,H,-1,wall,lit,rows,cols,fr,False,'near','winw',30,BASE+6.6); s.box(((x0+x1)/2,262,H-3),(x1-x0,14,6),'concr',None,.8)
for x0,x1,H,wall,lit,rows,cols,fr in((h0,-84,162,'siding',((0,1),(1,4)),5,2,'winf'),(-84,30,112,'redbrick',((1,2),(2,1),(0,3)),4,3,'winfc'),(30,-h0,146,'brown',((0,0),(3,2),(2,4)),5,4,'winfc')):
    house(s,x0+.6,x1-.6,-268,H,1,wall,lit,rows,cols,fr,False,'near','winw',30,BASE+6.6); s.box(((x0+x1)/2,-262,H-3),(x1-x0,14,6),'concr',None,.8)
tank(-10,300,176); tank(112,-300,146); fire(-8,266,BASE+60,120,-1); fire(-28,-266,BASE+56,70,1)
# shop awnings with stripes
for x,y,face,m in((-110,262,-1,'xred'),(96,262,-1,'xgreen'),(-126,-262,1,'xblue'),(92,-262,1,'orange')):
    for q in range(9): s.add(mesh('aw',[(x-27+q*6,y,BASE+58),(x-21+q*6,y,BASE+58),(x-21+q*6,y+face*24,BASE+44),(x-27+q*6,y+face*24,BASE+44),(x-21+q*6,y+face*24,BASE+39),(x-27+q*6,y+face*24,BASE+39)],[(0,1,2,3),(3,2,4,5),(3,2,1,0),(5,4,2,3)],None,False),m if q%2 else 'cream',None)
    glowbox(s,(x,y-face*3,BASE+28),(50,.6,34),'winw')
# street lamps that lean over the road, traffic lights on a wire, trees whose branches reach over the roofs
lampm(s,'sodium','#ffb45a',7,5)
for x,sg in((-90,1),(70,-1)):
    y=sg*204; s.lathe((x,y,BASE+6),[(0,0),(4.4,0),(4,8),(2.4,10),(1.8,205)],'iron',None,16); s.tube([(x,y,BASE+208),(x,y-sg*8,BASE+226),(x,y-sg*32,BASE+236),(x,y-sg*62,BASE+236)],1.5,'iron',res=8); s.box((x,y-sg*68,BASE+235),(9,22,4),'iron',None,1.2); s.box((x,y-sg*68,BASE+232.4),(6.4,18,1.4),'sodium',None,0,lm='none'); light('POINT',(x,y-sg*68,BASE+226),42000,(1.,.62,.26),4)
s.tube([(20,-200,62),(20,-100,54),(20,0,51),(20,100,54),(20,200,62)],.5,'black')
for y,k in((-62,2),(8,2),(70,2)):
    s.box((20,y,40),(8,10,24),'chuteY',None,1.0); [s.cyl((15.6,y,48-7.6*q),3.0,1,'black','X',None,18,0) if q!=k else s.cyl((15.4,y,48-7.6*q),3.0,1.2,lampm(s,'green_l','#2aff8a',9,6),'X',None,18,0,lm='none') for q in range(3)]; [s.tube([(13,y+3.3*math.cos(t),48.2-7.6*q+3.3*math.sin(t)) for t in np.linspace(0,math.pi,9)],.3,'black') for q in range(3)]
for x,y,k in((-138,214,5),(128,212,9),(-30,-214,14)): tree(s,x,y,6,132,k,(62,2600),('aut0','aut1','aut2'),'near',None,k=(3.2,5.6),zc=None,zb=BASE+6); s.box((x,y,BASE+7),(26,26,.8),'iron',None,.2)
for k,(y,z) in enumerate(((150,74),(158,70),(-152,80))): s.tube([(x,y,z-6*(1-(x/160)**2)) for x in np.linspace(h0,-h0,15)],.35,'black')
s.box((-52,-222,BASE+8+34),(3,3,68),'iron',None,.2); sign(s,'busstop',(-52,-222,BASE+84),24,24,0,'art3',.8,'iron',both=True); s.box((-52,-240,BASE+62),(66,30,2),'glassd',None,.2); [s.box((-52+a,-252,BASE+34),(2,2,56),'steel',None,.1) for a in(-32,32)]; sign(s,'adbus',(-52,-253,BASE+34),62,14.8,math.pi/2,'art3l',.6,'black')
s.add,s.mat=add_,mat_
dome(s,'dawn',SUN,'#e09a78')
s.meta.update(title='Bus roof',noend=1,scroll=Lp)
if __name__=='__main__': main(s,(-200,0,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=256)
