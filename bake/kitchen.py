from common import *
s=Room('kitchen',(-115,115,-92,92,122)); s.bg.inputs[1].default_value=.12
hx,hy,hr=48,26,17
def hel(a,z,b=-9): a=math.radians(a); return (hx+hr*math.cos(a),hy+hr*math.sin(a),z,10.5,'plastic',b)
s.course([[(58,-77,0,16,'tape'),(20,-78,0,16,'tape'),(-30,-78,0,16,'tape'),(-72,-74,0,15,'tape'),(-96,-52,0,15,'tape'),(-99,-15,0,15,'tape'),(-96,20,0,14,'tape'),(-78,42,0,14,'tape'),(-46,47,0,14,'tape'),(-4,46,0,13,'tape'),(26,44.5,.02,13.4,'plastic'),hel(82,0.90),hel(30,4.59),hel(-30,9.19),hel(-90,13.79),hel(-150,18.39),hel(-210,22.99),hel(-270,27.59),hel(-330,32.19),hel(-385,36.41),hel(-428,39.70,-6),(30,5,39.8,11,'plastic'),(11,0,39,13,'ttape'),(-14,-10,39,14,'ttape'),(-40,-19,39,14,'ttape'),(-60,-18,39,14,'ttape'),(-68,-6,39,13,'ttape'),(-67.2,3,39.05,12,'card'),(-64,14,39.9,12,'card'),(-56,36,43.5,12,'card'),(-48,58,47.6,12,'card'),(-34,71,47.04,14,'ttape'),(-10,75,47,14,'ttape'),(30,75,47,14,'ttape'),(60,75,47,14,'ttape'),(80,70.5,47,13,'ttape'),(90,63,47.08,12,'plastic'),(98,42,41,10.5,'plastic',-8),(98,16,25,10.5,'plastic'),(97,-8,9,10.5,'plastic'),(96,-24,1.4,10.5,'plastic'),(96,-34,.02,10.5,'plastic'),('loop',10,14)],
 [(82,-34,.02,10.5,'plastic'),(82,-46,.02,11,'plastic'),(76,-66,0,15,'tape')]])
# the slide off the worktop would start below the worktop's corner: its first stretch is lifted over it
_s=s.L[:-1]; _d=1.35*sstep(900.5,909,_s)*(1-sstep(907.5,944,_s)); s.P[:,2]+=np.where([q=='plastic' for q in s.St],_d,0)
s.build(was=(372,99,129)); s.startline()
shell(s,'checkfloor','wallk',win=[('+y',2,58,62,104)],door=[('-y',62,104,0,98)]); window(s,'+y',2,58,62,104,3,2,7)
# hall
s.box((60,-93.5,49),(3.4,4,100),'white',None,.3); s.box((106,-93.5,49),(3.4,4,100),'white',None,.3); s.box((83,-93.5,99.6),(50,4,3.4),'white',None,.3); s.box((83,-108,-1.5),(60,30,3),'floorwood',None,0,lm='near'); s.box((83,-122,60),(80,2,124),'wallk',None,0,lm='near'); hl=light('AREA',(83,-108,92),260000,(1.,.72,.42),10,(70,-60,0)); hl2=light('SPOT',(92,-119,58),900000,(1.,.70,.40),2,(60,-20,0)); hl2.data.spot_size=1.1; hl2.data.spot_blend=.5; s.hall+=[hl,hl2]; s.meta['door']=[83,10,92]
# counter along the back wall
CX0,CX1=-60,115; s.box(((CX0+CX1)/2,75,45.6),(CX1-CX0+2,34.5,2.8),'worktop','tile',.4); s.box(((CX0+CX1)/2,77,24),(CX1-CX0,28,41),'cabinet','wood',.2); s.box(((CX0+CX1)/2,79,2),(CX1-CX0,26,4),'black','wood',0)
for i in range(7):
    x=CX0+12.5+i*25; 
    if i==4:
        s.box((x,62.4,24),(23.6,1.2,36),'black',None,.4); s.box((x,61.7,19),(18,.6,17),'steel',None,.3); s.cyl((x,60.6,32.5),.7,20,'steel','X',None,20,.1); [s.cyl((x-8+q*5.3,61.4,39),1.2,1.2,'steel','Y',None,20,.1) for q in range(4)]; continue
    s.box((x,62.6,19),(23.4,1.0,29),'cabinet',None,.4); s.box((x,62.6,39.3),(23.4,1.0,8.4),'cabinet',None,.4); s.cyl((x,61.4,39.3),.45,8,'brass','X',None,14,.05); s.cyl((x+(9 if i%2 else -9),61.4,28),.45,8,'brass','Z',None,14,.05)
s.box(((CX0+CX1)/2,91,55),(CX1-CX0,1.4,17),'walltile',None,0)
# wall cupboards, with a strip light somebody forgot
for x0,x1 in((-60,-2),(62,115)):
    s.box(((x0+x1)/2,83.5,93),(x1-x0,17,42),'cabinet',None,.3); n=round((x1-x0)/20)
    for i in range(n): w=(x1-x0)/n; s.box((x0+w*(i+.5),74.6,93),(w-1,1,40),'cabinet',None,.4); s.cyl((x0+w*(i+.5)+(w/2-3)*(1 if i%2 else -1),73.6,79),.45,7,'brass','Z',None,14,.05)
lamp_emis(s,'strip','#ffd9a0',10,3.4); s.box((-31,80,71.7),(48,1.2,.5),'strip',None,0,lm='none'); light('AREA',(-31,79,71.2),13000,(1.,.76,.46),40,(-31,74,40),shape='RECTANGLE',size_y=3)
# fridge, not quite shut
s.box((-90,76,47),(33,26,92),'plasticw','prop',1.2); s.box((-90,61.4,18),(33,3,34),'plasticw','prop',1.0); a=.30; s.box((-106.5+16.5*math.cos(a),62-16.5*math.sin(a)-.5,65),(33,3,57),'plasticw','prop',1.0,(0,0,-a)); s.cyl((-106.5+30*math.cos(a),59-30*math.sin(a),60),.8,24,'steel','Z',None,18,.1); lamp_emis(s,'fridge','#dbeeff',7,2.4); s.box((-88,62.95,65),(27,.2,53),'fridge',None,0,lm='none'); light('AREA',(-76,60.5,62),36000,(.80,.92,1.),6,(-60,20,0),shape='RECTANGLE',size_y=46)
for k,(n,x,z,w,h) in enumerate((('draw0',-96,24,9,7),('draw2',-84,27,8,6.4),('note',-92,12,4.6,4.6),('note2',-84.5,12.5,4.6,4.6))): s.artbox((x,59.75,z),(w,.12,h),{'-y':s.ART[n]},'cream',None,(0,(-.08,.06,.05,-.1)[k],0),0); s.cyl((x,59.5,z+h/2-.7),.5,.4,('red','blue','green','orange')[k],'Y',None,16,.05)
# table and chairs
TX0,TX1,TY0,TY1=-78,16,-46,10; tc=((TX0+TX1)/2,(TY0+TY1)/2); s.box((*tc,37.6),(TX1-TX0,TY1-TY0,2.8),'pine','wood',.6)
for x in(TX0+4,TX1-4):
    for y in(TY0+4,TY1-4): s.box((x,y,18.2),(4,4,36.4),'pine','prop',.4)
for y in(TY0+4,TY1-4): s.box((tc[0],y,34.4),(TX1-TX0-12,1.6,4),'pine',None,.2)
def chair(x,y,rz,m='white'):
    mt=Matrix.Translation((x,y,0))@Matrix.Rotation(rz,4,'Z')
    def b(c,d,rot=(0,0,0),bv=.4,col='prop'): p=mt@Vector(c); s.box(p,d,m,col,bv,(rot[0],rot[1],rz+rot[2]))
    b((0,0,23),(22,22,2)); [b((sx*9,sy*9,11.2),(1.9,1.9,22.4)) for sx in(1,-1) for sy in(1,-1)]; [b((-10,sy*9,36),(1.9,1.9,26),(0,-.10,0)) for sy in(1,-1)]; [b((-11-(z-30)*.06,0,z),(1.2,17,2.6),(0,-.10,0)) for z in(32,39,46)]; [b((0,sy*9,8),(17,1.0,1.4),col=None) for sy in(1,-1)]
chair(-34,-52,math.pi/2); chair(-6,16,-math.pi/2+.1); chair(28,-30,math.pi+.35)
# breakfast, laid out the night before
z=39; A_=s.ART
s.artbox((-52,3.5,z+8.5),(12,4,17),{'-y':A_['cer0'],'+y':A_['cer0'],'+x':A_['cerside'],'-x':A_['cerside']},'page','prop',(0,0,.12)); s.artbox((-28,4.5,z+8.5),(12,4,17),{'-y':A_['cer1'],'+y':A_['cer1'],'+x':A_['cerside'],'-x':A_['cerside']},'page','prop',(0,0,-.2))
s.artbox((-14,4,z+7),(7,7,14),{'*':A_['milk']},'page','prop',(0,0,.4)); pts=[(-14,4,z+14)]; s.box((-14,4,z+15.4),(7,1,3),'page',None,.1,(0,0,.4))
s.lathe((-30,-37,z),[(0,.3),(3,.3),(3.4,.9),(5.6,4.4),(6.3,5.2),(5.9,5.2),(5.0,4.2),(3,1.2),(0,1.0)],'skyblue','prop'); s.tube([(-36+q*1.6,-37+q*.3,z+5.9-abs(q-5)*.25) for q in range(9)],.35,'steel'); s.lathe((-8,-38,z),[(0,.3),(5,.3),(7.6,1.2),(8,1.5),(7.4,1.5),(5,.8),(0,.7)],'cream','prop'); s.box((-8,-38,z+1.6),(7,7,1.2),'tang',None,.5,(.1,.12,.3))
s.lathe((-66,-38,z),[(0,.1),(3.6,.1),(3.9,.6),(3.9,6),(3.4,7),(3.4,7.4),(0,7.4)],'xred','prop'); s.cyl((-66,-38,z+8.3),3.8,1.8,'gold',bev=.2); s.lathe((-50,-37,z),[(0,.1),(2.2,.1),(2.6,.6),(2.8,5.2),(2.5,5.2),(2.3,.8),(0,.7)],'green','prop'); s.tube([(-47.3,-37,z+1.4),(-45.9,-37,z+1.8),(-45.6,-37,z+3.2),(-46.2,-37,z+4.4),(-47.3,-37,z+4.6)],.3,'green')
r=s.rng
for i in range(46): a=r.uniform(0,6.3); q=r.random()**.6*9; x,y=-22+q*math.cos(a)*1.2,-30+q*math.sin(a)*.7; math.hypot(x+30,y+37)>7 and math.hypot(x+8,y+38)>8.8 and s.prop('cereal',x,y,z,r.uniform(0,3),c=i%4)
# along the counter
z=47; s.box((-54,84,z+6),(11,9,11),'steel','prop',1.6,seg=4); [s.box((-54,82+q*4,z+11.6),(8,1.6,.3),'black',None,0) for q in(0,1)]; s.box((-48,84,z+8),(1,1.6,2.4),'black',None,.2)
s.lathe((-34,85,z),[(0,.2),(5,.2),(5.45,.45),(5.62,1),(5.68,2),(5.62,3.4),(5.45,4.8),(5.15,6.1),(4.7,7.2),(4.1,8.1),(3.4,8.8),(2.9,9.1),(2.8,9.25),(2.6,9.3),(2.0,9.65),(1.2,9.9),(.5,10),(.5,10.3),(.95,10.6),(1.05,11),(.8,11.4),(0,11.6)],'plasticr','prop',44); s.tube([(-34+4.5*math.cos(q),85,z+7.6+6.2*math.sin(q)) for q in np.linspace(-.12,3.26,22)],.42,'black'); s.tube([(-29.6,85,z+4),(-27.6,85,z+5.4),(-26.6,85,z+7.4),(-25.6,85,z+8.8)],.75,'plasticr')
for i,(x,k) in enumerate(((-20,'can0'),(-14.5,'can2'),(90.2,'can1'),(96.4,'can3'))): s.can(x,86.5,z,8.4,2.9,k)
s.can(-17.2,86.5,z+8.6,8.4,2.9,'can1'); s.box((-5.6,87.2,z+7),(1.4,9,14),'oak','prop',.4,(0,-.12,0)); 
for i in range(4): s.lathe((62+i*7.4,87,z),[(0,.1),(2.8,.1),(3.1,.6),(3.1,8+(i%2)*3),(2.6,9+(i%2)*3)],'glassj' if 'glassj' in MATS else 'cream','prop',24); s.cyl((62+i*7.4,87,z+9.8+(i%2)*3),2.8,1.6,'oak',bev=.2)
# sink under the window
s.box((30,87.7,z+.3),(30,8.2,.6),'steel','tile',.25); s.box((30,87.2,z+.65),(26,5.8,.1),'black',None,0); s.tube([(30,90.9,z),(30,90.9,z+8.4),(30,89.5,z+10.8),(30,87.2,z+11.1),(30,85.7,z+9.4)],.8,'steel'); s.tissue=None
s.lathe((47,86.5,z),[(0,.1),(2,.1),(2.2,.6),(2.2,7),(.9,8.6),(.8,10.4),(0,10.4)],'skyblue','prop',24)
frame(s,'cal',(-114.2,-10,64),20,27,'+x','white'); s.cyl((-113.8,-50,86),12,2.4,'plasticr','X',None,48,.5); s.artbox((-112.4,-50,86),(.1,20.6,20.6),{'+x':A_['clock']},'cream',None,(0,0,0),0)
# floor things
s.lathe((-106,32,0),[(0,.3),(4.6,.3),(5.6,.4),(5.0,3.0),(4.5,3.0),(4.0,1.2),(0,1.0)],'blue','prop'); s.artbox((108,-66,9),(10,14,18),{'*':A_['crate']},'pine','prop',(0,0,.2)); s.box((106,48,14),(1.2,1.2,28),'oak',None,.1,(0,.2,0)) if False else None
# a very small door in the skirting, and somebody's light on behind it
x=-114.0; s.box((x+1.4,-72,2.6),(.5,3.6,5.2),'red',None,.2); s.cyl((x+1.75,-70.8,2.5),.22,.3,'gold','X',None,12,0); s.box((x+1.5,-72,5.6),(.8,4.8,.6),'white',None,.1); [s.box((x+1.5,-72+q*2.1,2.8),(.8,.6,5.6),'white',None,.1) for q in(1,-1)]; s.artbox((x+1.7,-67.6,4),(.1,2.6,2),{'+x':A_['plan']},'cream',None,(0,0,0),0); s.glow((x+2.4,-74.8,5.4),'#ffb45a',.5,.9); light('POINT',(x+3,-74.8,5.0),260,(1.,.62,.28),.3); s.box((x+2.6,-72,.12),(2.2,3.2,.24),'xgreen',None,.05)
# the tower inside the spiral
for i,(k,h) in enumerate((('can0',9),('can1',9),('can2',9),('can3',9))): s.can(hx,hy,i*9.1,8.9,7.2-i*.2,k)
s.artbox((hx,hy,36.4+7),(9,4,14),{'-y':A_['cer1'],'+y':A_['cer1'],'+x':A_['cerside'],'-x':A_['cerside']},'page','prop',(0,0,.6))
s.supports(24,('card','plastic'),kinds=('blocks','can','books'),avoid=lambda x,y:math.hypot(x-hx,y-hy)<12)
moon(s,0,(-.34,-.66,-.60),4.6); light('AREA',(0,0,118),11000,(.42,.58,1.),90,(0,0,0)); light('AREA',(80,-20,112),5000,(.42,.58,1.),50,(80,-40,0))
line(s,'cork',.03,.06,5,9.6); line(s,'can',.10,.12,3,-10.4); line(s,'domino',.215,.235,18,9.2); line(s,'block',.33,.345,3,8.6); line(s,'coin',.05,.09,4,-9.8); line(s,'can',.955,.965,3,9.4); line(s,'marble',.16,.18,6,-9)
s.meta.update(title='Kitchen',key=[-66.5,1.4,-84],moonDir=[-.34,-.60,.66])
if __name__=='__main__':
    if os.environ.get('LOOK'): [look(s,f'/tmp/lookk{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(10,-30,20))
