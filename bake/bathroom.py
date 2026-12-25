from common import *
s=Room('bathroom',(-88,90,-78,78,112)); s.bg.inputs[1].default_value=.12
TX,TY,TA,TB,TH,TF=-13,51,50,20.5,30,8.5     # tub centre, half length and width, rim height, floor of the bowl
def tubz(x,y):
    u=np.abs((np.asarray(x,float)-TX)/(TA-3)); v=np.abs((np.asarray(y,float)-TY)/(TB-2.5)); t=np.clip((u-.20)/.80,0,1.05); a=t*t/(t+.16)*1.16; b=sstep(.66,1.0,v); e=np.clip(np.sqrt(a*a+b*b),0,1); return TF+(TH-TF)*(e)
s.course([[(-40,-15,0,15,'tape'),(-10,-16,0,15,'tape'),(22,-15,0,15,'tape'),(46,-9,0,14,'tape'),(56,3,0,13,'tape'),(50,16,.02,12,'card'),(34,20,4,12,'card'),(4,20.5,13.4,11.5,'card'),(-30,20.5,24,11.5,'card'),(-54,20.5,30.6,11.5,'card',3),(-62.6,20.5,31.8,11.5,'card',5),(-72.8,25,32.5,11.5,'card',7),(-77.2,35.8,32.7,11.5,'card',7),(-72.8,46.5,32.3,11.5,'card',5),(-62,51,31.8,11,'card'),(-54,51,float(tubz(-54,51))+1.4,11,'card'),(-46,51,float(tubz(-46,51))+.12,12,'bowl'),(-33,51,float(tubz(-33,51))+.02,15,'bowl'),(-12,51,TF,18,'bowl'),(9,51,float(tubz(9,51))+.02,14,'bowl'),(20,51,float(tubz(20,51))+.12,12,'plastic'),(28,51,float(tubz(28,51))+1.2,11,'plastic'),(35,51,31.7,10.5,'plastic'),(44,50,32.2,10.5,'plastic'),(62,42,28,10.5,'plastic',-8),(74,24,20,10.5,'plastic',-10),(77,0,10,10.5,'plastic'),(76,-24,2.4,10.5,'plastic',0),(70,-44,.02,10.5,'plastic',-6),(56,-58,.02,10.5,'plastic',-4),(42,-61,.02,10.5,'plastic'),(34,-61,.02,10.5,'plastic'),('loop',9.5,-1 if False else 11.5)],
 [(33,-49.5,.02,10.5,'plastic'),(20,-49.5,.02,11,'plastic'),(-4,-50,0,14,'tape'),(-36,-52,0,14,'tape'),(-60,-48,0,13,'tape'),(-72,-34,0,13,'tape'),(-66,-20,0,13,'tape'),(-54,-15.5,0,14,'tape')]])
s.build('plasticg',(223,)); s.startline()
shell(s,'hexfloor','wallb',win=[('+x',20,58,52,92)],door=[('-y',34,76,0,98)],skh=0.01); window(s,'+x',20,58,52,92,2,2)
x0,x1,y0,y1,h=s.B
for (c,d) in((((x0+x1)/2,y1-.4,24),(x1-x0,.8,48)),((x0+.4,(y0+y1)/2,24),(.8,y1-y0,48)),((x1-.4,(y0+y1)/2,24),(.8,y1-y0,48)),((x0+(34-x0)/2,y0+.4,24),(34-x0,.8,48)),((83,y0+.4,24),(14,.8,48))): s.box(c,d,'walltile',None,0)
for (c,d) in((((x0+x1)/2,y1-1,49),(x1-x0,2,2)),((x0+1,0,49),(2,y1-y0,2)),((x1-1,0,49),(2,y1-y0,2))): s.box(c,d,'white',None,.3)
s.box((32.5,-79.5,49),(3.4,4,100),'white',None,.3); s.box((77.5,-79.5,49),(3.4,4,100),'white',None,.3); s.box((55,-79.5,99.6),(48,4,3.4),'white',None,.3); s.box((55,-94,-1.5),(60,30,3),'floorwood',None,0,lm='near'); s.box((55,-108,60),(80,2,124),'wallb',None,0,lm='near'); hl=light('AREA',(55,-94,92),220000,(1.,.72,.42),10,(45,-60,0)); hl2=light('SPOT',(64,-105,58),800000,(1.,.70,.40),2,(10,-10,0)); hl2.data.spot_size=1.1; hl2.data.spot_blend=.5; s.hall+=[hl,hl2]; s.meta['door']=[55,10,78]
# the bath: bowl, rolled rim, outside, four claws
n=120; X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,70),indexing='ij')
def sq(X,Y,a,b,p=5): r=np.maximum(np.abs(X),np.abs(Y))+1e-9; k=(np.abs(X/r)**p+np.abs(Y/r)**p)**(-1/p); return TX+X*a*k*1.0,TY+Y*b*k*1.0
Xw,Yw=sq(X,Y,TA-3,TB-2.5); s.sheet(Xw,Yw,tubz(Xw,Yw),'ceramic','ceramic','near')
def ringpts(a,b,z,m=96,p=5):
    P=[]
    for i in range(m): t=2*math.pi*i/m; c,q=math.cos(t),math.sin(t); k=(abs(c)**p+abs(q)**p)**(-1/p); P.append((TX+a*c*k,TY+b*q*k,z))
    return P
s.tube(ringpts(TA-2,TB-1.6,TH-.2),1.35,'ceramic',True,'ceramic',8); L=[ringpts(TA-1-q*a0,TB-.6-q*a0,z) for q,z,a0 in((0,TH-.6,1),(1,TH-6,2),(2.0,18,1.9),(4,7.2,1.7),(8,5.4,1.7),(18,4.4,1.05))]; v,f=grid(np.array(L),True); o=mesh('tubo',v,f,None,True); s.add(o,'ceramic','ceramic')
for sx in(1,-1):
    for sy in(1,-1): s.lathe((TX+sx*36,TY+sy*11,0),[(0,.1),(1.6,.1),(2.2,1.2),(1.6,2.8),(1.3,4.4),(2.2,6.2),(0,7)],'brass','prop',20); s.lathe((TX+sx*36,TY+sy*11-1.6*1,1.2),[(0,-1.2),(1.1,-.8),(1.3,0),(1,.9),(0,1.2)],'brass',None,16)
s.cyl((TX+6,TY,TF+.12),1.5,.2,'steel',bev=.05); s.tube([(TX,74,33.7),(TX,74,39),(TX,71,41),(TX,67,40),(TX,66,38)],1.1,'brass'); [s.cyl((TX+q*6,74.4,36.7),.8,6,'brass','Z',None,18,.1) for q in(1,-1)]; [s.box((TX+q*6,74.4,40),(5,.9,.9),'brass',None,.3,(0,0,.5)) for q in(1,-1)]
# last inch of the bath water
a=np.linspace(0,2*np.pi,60); P=[(TX+18+13*math.cos(t)*(1+.12*math.sin(3*t)),TY+8*math.sin(t)*(1+.15*math.sin(2*t+1)),TF+.10) for t in a[:-1]]; o=mesh('wat',P,[tuple(range(len(P)))],None,False); s.add(o,'water','wet','near')
# bottles on the ledge behind the bath
s.box((TX,75.5,33.4),(104,4.6,1),'white','prop',.2)
for i,(x,c,q,h_) in enumerate(((-52,'skyblue',2.0,9),(-46,'plasticr',1.7,7),(-40,'plasticy',2.2,10),(22,'xgreen',1.9,8),(28,'cream',2.3,6),(34,'purple',1.7,9.5))): s.lathe((x,75.6,33.9),[(0,.1),(q-.2,.1),(q,.5),(q,h_*.7),(q*.45,h_*.86),(q*.42,h_),(0,h_)],c,None,24)
s.artbox((-26,75.4,35.6),(12.4,3,3),{'-y':s.ART['paste'],'+z':s.ART['paste']},'plasticw',None,(0,0,.03),.4)
# toilet in the corner, lid up
tx,ty=-74,62; tx,ty=62,64.4; s.lathe((tx,ty-1,0),[(0,.1),(5.6,.1),(5.8,1),(4.4,5),(4.2,9),(6.4,14),(8,18.4),(8.6,20),(7.4,20.6),(6.2,19.4),(4.4,13),(0,11)],'ceramic','prop',40,scale=(1,1.12,1)); s.box((tx,ty+9.6,29),(19,6,17),'ceramic','prop',1.0); s.box((tx,ty+9.6,38),(20.4,7,1.6),'ceramic','prop',.6); s.cyl((tx-6,ty+6.2,34),.6,1.4,'steel','Y',None,16,.1); s.cyl((tx,ty+4.6,29.6),8,1.2,'plasticw','Y',None,40,.4)
# the basin and its mirror
bx,by=-34,-66; s.box((bx,by-3,22),(44,17,40),'cabinet','prop',.4); s.box((bx,by-2.6,43),(48,20,2.4),'worktop','tile',.4); s.lathe((bx,by-2,41),[(0,.6),(5,.9),(9,3.6),(10.2,5.4),(9.4,5.8),(8,4.2),(0,2.0)],'ceramic',None,44); [s.box((bx+q*10.8,by+5.7,22),(20.6,.9,34),'cabinet',None,.3) for q in(1,-1)]; [s.cyl((bx+q*2.4,by+6.8,26),.5,6,'brass','Z',None,16,.05) for q in(1,-1)]; s.tube([(bx,-75,44),(bx,-75,51),(bx,-72.5,52.6),(bx,-69.6,51.4)],.8,'brass')
s.box((bx,-77.2,72),(40,.8,38),'glassm' if 'glassm' in MATS else 'steel',None,.2); s.box((bx,-77.4,72),(43,.6,41),'walnut',None,.3); s.lathe((bx-17,by-4,44.2),[(0,.1),(2.2,.1),(2.5,.6),(2.3,5),(2,5),(2,.8),(0,.7)],'skyblue',None,24); [s.cyl((bx-17+q*.8,by-4,49),.32,10,c,'Z',None,12,.05,rot=(.12*q,.16*q,0)) for q,c in((1,'plasticr'),(-1,'plasticy'))]; s.lathe((bx+17,by-3,44.2),[(0,.1),(2.6,.1),(2.6,1.6),(1.1,2.2),(.6,4),(0,4)],'cream',None,24)
lamp_emis(s,'candle','#ffc890',9,3); [ (s.lathe((bx+q*25,-74.6,76),[(3.0*math.sin(b),-3.0*math.cos(b)) for b in np.linspace(0,math.pi,12)],'candle',None,24,'none'),light('POINT',(bx+q*25,-71,76),9000,(1.,.70,.40),3.),s.glow((bx+q*25,-74.6,76),'#ffbf80',2.4,.35,'fire')) for q in(1,-1)]
# paper roll that ran away
s.lathe((83.3,-50,5.05),[(1.6,-5),(5.6,-5),(5.6,5),(1.6,5),(1.6,-5)],'page','prop',40); 
s.box((-10,-33.4,.35),(46,14.4,.7),'towel','rug',.25,lm='near'); s.skirt((-10,-33.4),(46,14.4),.7,1.9,'rug'); s.box((-83,-6,30),(1,.1,.1),'steel',None,0); s.cyl((-86.5,36,40),.6,30,'brass','Y',None,20,.1); u=np.linspace(0,1,30); v=np.linspace(-1,1,40); U,V=np.meshgrid(u,v,indexing='ij'); s.sheet(-85.5+np.sin(V*9)*.22*U,36+V*11,40.8-U*27,'towel',None,'near',.35)
# scales, basket, plunger, duck
s.box((-78,-64,1.6),(16,18,2.4),'white','tile',.5); s.cyl((-78,-58,3),3.2,.5,'black',bev=.1); s.lathe((10.5,-67.4,0),[(0,.1),(7,.1),(8.6,16),(8.2,16),(6.7,1),(0,.9)],'pine','prop',32); s.box((10.5,-67.4,16),(12.4,11.6,5),'towel',None,2,seg=4)
s.lathe((82,56,0),[(0,.1),(4,.1),(4.6,3),(2.6,5),(.9,6),(.7,7),(.7,24),(0,24)],'plasticr',None,28); frame(s,'pic2',(-87,-34,70),15,19,'+x','white'); frame(s,'pic0',(-10,77,84),34,24,'-y','white')
s.supports(20,('card','plastic'))
for x,y,q in((8,-20,3.2),(-44,-49,4),(58,8,2.6),(-22,-12,2.2)):   # wet patches
    a=np.linspace(0,2*np.pi,40)[:-1]; P=[(x+q*1.5*math.cos(t)*(1+.18*math.sin(3*t+x)),y+q*math.sin(t)*(1+.2*math.sin(2*t+y)),.045) for t in a]; o=mesh('wat',P,[tuple(range(len(P)))],None,False); s.add(o,'water','wet','share')
moon(s,0,(-.76,-.32,-.62),5.2); light('AREA',(0,0,108),10000,(.42,.58,1.),80,(0,0,0)); light('AREA',(70,20,104),7000,(.42,.58,1.),40,(20,20,0))
s.prop('duck',TX+17,TY-1,TF); s.prop('duck',60,-30,0,1.2); line(s,'cork',.03,.06,5,11.6); line(s,'can',.105,.115,2,-9.6); line(s,'marble',.80,.83,6,8.4); line(s,'coin',.86,.90,3,-8.6); line(s,'sock',.92,.95,2,8.6); line(s,'ball',.06,.09,3,-9.6)
s.meta.update(title='Bathroom',key=[-83,1.3,-70],moonDir=[-.76,-.62,.32])
if __name__=='__main__':
    if os.environ.get('LOOK'): [look(s,f'/tmp/looka{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(-10,-20,20))
