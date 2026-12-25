# TIN DUCKS: the stalls at the fair where one can win something, after closing. A shooting gallery whose ducks still run along the road, a pan that still spins sugar, pyramids of cans, a table full of pegs for the rings. 1 unit = 2 cm.
from fairkit import *
s=Room('stalls',(-160,160,-116,110,130)); r=s.rng; s.meta.update(zs=[1.4,5,9,14,22,34,54,84],baseSurf='tile'); sheet_fair(); A=s.ART; fairlamps(s)
M('plastict','paint','#17898c',.34,0,40)
PC,PR=(-62.,2.),35.; BK=-29; ZR=4.6; ZD=9.      # the pan: its middle, how far out the road runs in it, how steep; the height of the shooting gallery's deck
def pan(a,q=PR,z=ZR,w=16.,b=BK): a=math.radians(a); return (PC[0]+q*math.cos(a),PC[1]+q*math.sin(a),z,w,'plate',b)
s.course([[(0,-100,0,17,'tape'),(40,-101,0,17,'tape'),(80,-100,0,17,'tape'),(114,-92,0,17,'tape'),(134,-72,0,17,'tape'),(139,-46,0,16,'tape'),(139,-32,.05,15,'plastic'),(139.5,-14,2.0,14,'plastic'),(140,10,5.8,14,'plastic'),(138.5,34,8.6,14,'plastic'),(131,55,ZD+.06,14.5,'plastic'),(115,70,ZD+.06,15.5,'plastic'),(98,76,ZD,18,'plate'),(60,77,ZD,18,'plate'),(10,77,ZD,18,'plate'),(-30,77,ZD,17,'plate'),(-46,77,ZD+.5,16,'air'),(-62,76,6.6,16,'plate'),(-82,72,6.2,16,'plate'),(-97,58,6.26,15,'plastic'),(-100,42,6.0,15,'plastic',-6),(-99.4,24,5.2,15.5,'plastic',-16),pan(180),pan(205),pan(235),pan(270),pan(305),pan(335),pan(0),(-28,24,3.2,15.5,'plastic',-12),(-24,36,1.4,15,'plastic'),(-10,44,.05,15,'plastic'),(4,46,0,16,'tape'),(40,45,0,18,'tape'),(76,43,0,17,'tape'),(100,33,0,16,'tape'),(110,12,0,16,'tape'),(106,-10,0,16,'tape'),(90,-28,0,16,'tape'),(62,-36,0,16,'tape'),(34,-41,0,16,'tape'),(6,-52,0,16,'tape'),(-24,-61,0,17,'tape'),(-60,-63,0,18,'tape'),(-96,-62,0,17,'tape'),(-120,-64,0,16,'tape'),(-135,-74,0,16,'tape'),(-136,-90,0,16,'tape'),(-122,-101,0,16,'tape'),(-90,-102,0,17,'tape'),(-46,-100,0,17,'tape')]])
s.build('plastict'); s.startline()
x0,x1,y0,y1,H=s.B
ground(s); night_sky(s); fence(s)
# ---- the shooting gallery: a deck as long as the stall, two rows of cloth waves, the painted wall behind it, lamps in front
DX0,DX1=-39.5,99.; DM=(DX0+DX1)/2; DW=DX1-DX0; Y0,Y1=66.4,87.6
s.box((DM,77,ZD-.7),(DW,Y1-Y0,1.4),'pine','wood',.15); s.box((DM,Y0-.35,ZD/2-.1),(DW,.7,ZD+1.6),'red2','prop',.2); s.box((DM,Y0-.35,ZD+.95),(DW+1,1.5,.5),'goldp','prop',.2)
for i in range(9): s.box((DX0+9+i*(DW-18)/8,Y0-.8,ZD/2),(1.6,.5,ZD-1),'goldp',None,.15)
for k in(-1,0,1): s.box((DM,77+k*5.1,ZD+.012),(DW-1.2,.5,.03),'black',None,0)      # the slots the ducks run in
for yy,zz,c in((88.2,9.6,'tealp'),(94,13.4,'xblue')):     # waves cut out of wood
    n=int(DW*2); P=[(DX0+DW*i/n,abs(math.sin(i/n*DW/9*math.pi+(yy>90)*.8))**.7*2.2+zz) for i in range(n+1)]; V_=[]; F_=[]
    for i,(x,z) in enumerate(P): V_+=[(x,yy,2.),(x,yy,z),(x,yy+.6,2.),(x,yy+.6,z)]
    for i in range(n): a=4*i; F_+=[(a,a+4,a+5,a+1),(a+1,a+5,a+7,a+3),(a+2,a+3,a+7,a+6)]
    s.add(mesh('wv',V_,F_,None,False),c,None,'near')
s.box((DM,88.5,5.6),(DW,1.2,12),None,'prop',0,lm='phys'); s.box((DM,102,30),(DW,1.6,60),'xblue','prop',.2)
q=A['sky']
for i in range(4): w=DW/4; quad(s,[(DX1-i*w,101.1,13),(DX1-(i+1)*w,101.1,13),(DX1-(i+1)*w,101.1,58),(DX1-i*w,101.1,58)][::1] if False else [(DX0+i*w,101.1,13),(DX0+(i+1)*w,101.1,13),(DX0+(i+1)*w,101.1,58),(DX0+i*w,101.1,58)],'pa','near',q)
for i in range(6): x=DX0+DW*(i+.5)/6; s.artbox((x,97.5,27+(i%2)*13),(.5,11,11),{'+x':A['target']},'red2',None,(0,0,-math.pi/2),.1,gloss='pa'); s.box((x,99.6,27+(i%2)*13),(.8,4,.8),'iron',None,.1)
for x in(DX0-.5,DX1+.5): s.box((x,95,30),(1.6,16,60),'red2','prop',.2); s.cyl((x,Y0-.4,32),.9,46,'goldp','Z','prop',16,.1); ball(s,(x,Y0-.4,56),1.7,'goldp',n=14)
P=lambda a,b,c:(DM-b,Y0+6-a,c); s.box((DM,84,60.6),(DW+4,36,1.2),'red2',None,.3); awning(s,P,-DW/2-1,DW/2+1,5.6,60,15,8,'awr','awc',22)
sh=20; r_=A['s_shoot']; sw=sh*r_[2]*3072/(r_[3]*2048); s.artbox((DM,65.6,71.1),(1.2,sw,sh),{'+x':r_},'goldp',None,(0,0,-math.pi/2),.2,gloss='pl')
for i in range(15): x=DX0+4+i*(DW-8)/14; ball(s,(x,67.5,56.6),1.0,'bulbw',n=10,lm='none'); s.glow((x,67.3,56.2),'#ffcf8a',1.1,.8)
for i in range(4): light('AREA',(DX0+DW*(i+.5)/4,70,57),7600,WARM,18,(DX0+DW*(i+.5)/4,84,8))
s.meta['ducks']=dict(x=[DX0+3,DX1-3],y=ZD,z=[-77+k*5.1 for k in(-1,0,1)],gap=27,v=[11,-8,11])      # rows in game z; speeds along game x (the drive goes to -x)
def duckm():     # cut from tin, 4.6 long, standing on a stick, facing +x
    out=[(-2.3,1.9),(-2.5,2.7),(-1.7,2.4),(-.6,2.35),(.2,2.7),(.45,3.4),(.75,4.1),(1.5,4.4),(2.1,4.1),(2.35,3.6),(2.1,3.0),(1.7,2.6),(1.75,2.0),(1.4,1.2),(.5,.75),(-.8,.7),(-1.8,1.1)]; P=smooth([(a,0,b) for a,b in out]+[(out[0][0],0,out[0][1])],3)[:-1]; n=len(P); k=1.4
    for y,sg in((-.12,1),(.12,-1)): V_=[(a*k,y,c*k) for a,_,c in P]; s.add(mesh('dk',V_,[tuple(range(n))[::sg]],None,False),'duck',None,'near')
    V_=[(a*k,y,c*k) for a,_,c in P for y in(-.12,.12)]; s.add(mesh('dk',V_,[(2*i,2*i+1,(2*i+3)%(2*n),(2*i+2)%(2*n)) for i in range(n)],None,False),'steel',None,'near')
    for sg in(1,-1): s.cyl((-.1*k,sg*.15,1.65*k),.95,.06,'white','Y',None,20,0); s.cyl((-.1*k,sg*.19,1.65*k),.62,.06,'xred','Y',None,18,0); s.cyl((-.1*k,sg*.23,1.65*k),.28,.06,'white','Y',None,14,0); s.cyl((1.5*k,sg*.15,3.7*k),.2,.06,'black','Y',None,10,0)
    s.box((2.7*k,0,3.45*k),(1.1,.3,.42),'tang',None,.1); s.cyl((0,0,.45),.14,.9,'steel','Z',None,8,0)
mold(s,'tin',duckm)
# ---- over the gap on to the next counter
def slab(P,z,h,m,sf='wood'): c=np.mean(P,0); P=sorted(P,key=lambda q:math.atan2(q[1]-c[1],q[0]-c[0])); n=len(P); s.add(mesh('slab',[(a,b,z) for a,b in P]+[(a,b,z-h) for a,b in P],[tuple(range(n))]+[(i+n,(i+1)%n+n,(i+1)%n,i) for i in range(n)],None,False),m,sf,'near')
slab([(-53,66),(-53,86.5),(-84,85),(-99,76),(-107,54),(-89,53),(-80,63),(-70,66)],6.2,1.4,'pine')
for x,y in((-56,69),(-56,83),(-82,81),(-97,70),(-90,62)): s.box((x,y,2.4),(3,3,4.8),'red2','prop',.2)
s.tube([(-53,86.6,6.9),(-84,85.1,6.9),(-99.2,76.2,6.9),(-106.9,55,6.9)],.8,'goldp',res=5); [s.box(((a[0]+b[0])/2,(a[1]+b[1])/2,6.9),(math.dist(a,b),1.4,1.6),None,'prop',0,(0,0,math.atan2(b[1]-a[1],b[0]-a[0])),lm='phys') for a,b in(((-53,86.6),(-84,85.1)),((-84,85.1),(-99.2,76.2)),((-99.2,76.2),(-106.9,55)))]
# ---- the pan that spins sugar: a steep road round a floor that turns
cx,cy=PC; RD=26.6; ZF=ZR-math.sin(math.radians(-BK))*8.0-.02; idx=[i for i in range(len(s.P)) if s.St[i]=='plate' and math.hypot(s.P[i,0]-cx,s.P[i,1]-cy)<40 and s.P[i,2]<6]; idx=idx+[idx[-1]+1]
s.sweep(idx,lambda w:[(-w/2-.1,0),(w/2,0),(w/2+.1,2.0),(w/2+.7,2.0),(w/2+.7,-.6),(-w/2-.1,-.6)],'pinkp','plastic')
s.sweep(idx,lambda w:[(w/2+.75,2.2),(w/2+.75,-9.4)],'steel','prop',close=False); s.sweep(idx,lambda w:[(w/2+.05,2.3),(w/2+.95,2.3),(w/2+.95,1.7),(w/2+.05,1.7)],'goldp',None)
ri=[i for i in range(len(s.P)) if s.P[i,0]<-71 and 9<s.P[i,1]<76 and s.St[i] in('plastic','plate') and s.P[i,2]>4.7]; ri=ri+[ri[-1]+1,ri[-1]+2]; up=[min(1,(k+.4)/7) for k in range(len(ri))]     # a rim along the inside of the way down, so that nobody drops off before the pan
s.sweep(ri,lambda w:[(-w/2-.75,-.6),(-w/2-.75,1.9),(-w/2-.1,1.9),(-w/2,-.05),(-w/2,-.6)],'pinkp','plastic',ups=up); s.sweep(ri,lambda w:[(-w/2-.9,1.6),(-w/2-.9,2.2),(-w/2,2.2),(-w/2,1.6)],'goldp',None,ups=up)
M('fl_a','plain','#f3dbe4',.3,.1,16); M('fl_b','plain','#e58bb0',.3,.1,16); M('fl_g','plain','#d9a240',.3,.6,16,'#c08e36'); M('fl_s','plain','#d8dce2',.22,.7,16,'#8a9098')
n=96; T_=np.linspace(0,2*np.pi,n+1)
for k in range(16):      # a spiral of two colours, so that one sees it turn
    V_=[]; F_=[]
    for j in range(13):
        q=8+(RD-8)*j/12; 
        for i in range(7): a=2*math.pi*(k+i/6)/16+(q-8)*.05; V_.append((cx+q*math.cos(a),cy+q*math.sin(a),ZF))
    F_=[(j*7+i,(j+1)*7+i,(j+1)*7+i+1,j*7+i+1) for j in range(12) for i in range(6)]; s.add(mesh('fl',V_,F_,None,False),('fl_a','fl_b')[k%2],None,'near')
s.lathe((cx,cy,0),[(RD,-.02),(RD,ZF)],'fl_s',None,64)
s.lathe((cx,cy,ZF),[(8.2,0),(8.0,1.2),(6.4,2.2),(5.4,5.4),(5.2,9),(3.8,10.2),(0,10.8)],'fl_s','prop',40); s.lathe((cx,cy,ZF),[(8.7,0),(8.6,.5),(8.0,.7)],'fl_g',None,40); [s.cyl((cx+5.35*math.cos(a),cy+5.35*math.sin(a),ZF+7.2),.5,.4,'fl_g','Z',None,8,0) for a in np.linspace(0,2*math.pi,13)[:-1]]
s.meta['spins']=[dict(pre='fl_',c=[cx,-cy],w=.62)]; s.meta['discs']=[[cx,-cy,RD+.3,ZF,ZF+.6,.62]]; s.meta['pan']=[cx,ZF,-cy,RD,PR+8]
slab([(cx+q*math.cos(math.radians(a)),cy+q*math.sin(math.radians(a))) for a,q in [(a,29) for a in range(6,175,8)]+[(174,26.9)]],ZF,.7,'duckb') if False else None
s.lathe((cx,cy,ZF),[(RD+1.75,-.5),(RD+1.75,-.03),(RD+.36,-.03),(RD+.36,-.5)],'goldp','wood',72)      # the rim between the road and the floor that turns
nn=20; V_=[]; F_=[]     # the way out to the north, level with the turning floor
for i in range(nn+1): a=math.radians(2+176*i/nn); V_+=[(cx+q*math.cos(a),cy+q*math.sin(a),z) for q,z in((RD+.45,ZF),(RD+3.6,ZF),(RD+4.2,-.1))]
for i in range(nn): F_+=[(3*i+k,3*i+k+1,3*i+k+4,3*i+k+3) for k in(0,1)]
s.add(mesh('lip',V_,F_,None,False),'goldp','wood','near')
oi=[i for i in range(len(s.P)) if s.St[i]=='plastic' and s.P[i,0]>-29 and s.P[i,0]<-8 and s.P[i,1]>24 and s.P[i,1]<46]; V_=[]     # earth heaped against the end of the way down: who comes across the grass from the pan rolls up on to it
for i in oi: q=s.P[i]-s.R[i]*(s.Wd[i]/2-.1); r_=s.P[i]-s.R[i]*(s.Wd[i]/2+3+max(0,q[2])*3.2); V_+=[(q[0],q[1],q[2]+1.28),(q[0]-s.R[i][0]*.8,q[1]-s.R[i][1]*.8,q[2]+1.28),(r_[0],r_[1],.02)]
o=mesh('heap',V_,[(3*k+j,3*k+j+1,3*k+j+4,3*k+j+3) for k in range(len(oi)-1) for j in(0,1)],None,False)
if o.data.polygons[0].normal.z<0: o.data.flip_normals()
s.add(o,'pinkp','wood','near')
def floss(k):      # what hangs in the air over the middle: threads wound to a cloud
    for a,b,c,q in((0,0,0,5.2),(3.6,.6,1.6,3.6),(-3.2,1.8,1.2,3.8),(.4,-3.4,1.8,3.5),(.8,3.0,3.2,3.4),(-1,-.6,4.6,3.8),(1.6,.4,6.4,2.4)): ball(s,(a,b,c),q,'pl1',(1,1,.92),n=18)
mold(s,'cloud',lambda:(floss(0),s.lathe((0,0,-11),[(0,0),(.9,8),(1.0,9)],'page',None,14)))
for i,(a,h) in enumerate(((58,34),(122,40))): x,y=cx+33*math.cos(math.radians(a)),cy+33*math.sin(math.radians(a)); post(s,x,y,h+18,e=14000,m='pinkp')
r_=A['s_floss']; sh=15; sw=sh*r_[2]*3072/(r_[3]*2048); s.artbox((cx,cy+33.2,52),(1.2,sw,sh),{'+x':r_,'-x':r_},'goldp',None,(0,0,-math.pi/2),.2,gloss='pl'); s.tube([(cx+17.5,cy+28,50),(cx,cy+33,59.6),(cx-17.5,cy+28,50)],.25,'iron',res=3)
light('AREA',(cx,cy+6,48),15000,rgb('#ffd2e0')[:3],30,(cx,cy,0)); s.meta['cloud']=[cx,ZF+20,-cy]
# ---- pyramids of cans in the middle of the way
for x,y,ro in((24,46.5,0),(56,43,1)):
    for k in range(3): s.prop('can',x+k*.3,y+(k-1)*4.3,0,.3*k,c=k%3)
    for k in range(2): s.prop('can',x+.2,y+(k-.5)*4.3,5.85,.5*k,c=(k+1)%3)
    s.prop('can',x+.2,y,11.7,.2,c=2)
stall(s,16,16,-math.pi/2+math.pi,44,'s_prizes','tealt' if 'tealt' in MATS else 'awt','awc','tealp',42,20)
for i,(kd,c1,c2) in enumerate((('bear','pl3','pl6'),('bunny','pl5','pl6'),('duck','pl4','pl4'),('lion','pl4','pl8'),('frog','pl5','pl4'))): plush(s,16-17+i*8.5,22.5,15,1.15,c1,c2,math.pi/2,kd)
plush(s,66,2,0,3.6,'pl3','pl6',.75,'bear',n=26); s.box((65.5,1.5,3),(16,16,8),None,'prop',0,(0,0,.75),lm='phys'); s.box((66,2,18),(17,17,30),None,'prop',0,(0,0,.75),lm='phys')
# ---- pegs for the rings: a slalom
PG=[(20,-47.6,3.4),(-4,-55.6,-3.4),(-30,-61.8,3.2),(-56,-63,-3.4),(-82,-62.4,3.2)]; pegs=[]
for i,(x,y,o) in enumerate(PG):
    k=min((k for k in range(len(s.P)) if s.St[k]=='tape' and abs(s.P[k,1]-y)<9 and s.P[k,1]>-80),key=lambda k:math.hypot(s.P[k,0]-x,s.P[k,1]-y)); p=s.P[k]+s.R[k]*o; pegs.append([round(p[0],2),0,round(-p[1],2)]); c=('xred','duck','xblue','pinkp','tealp')[i]
    s.lathe((p[0],p[1],0),[(1.9,0),(1.9,.5),(1.0,.9),(.9,8.6),(.6,9.2),(0,9.4)],'page','prop',18); [s.lathe((p[0],p[1],.9+j*.95),[(1.4,0),(1.85,.05),(2.05,.45),(1.85,.85),(1.4,.9)],('xred','duck','xblue','pinkp')[(i+j)%4],'prop' if j==0 else None,22) for j in range(1+i%3+1)]
s.meta['pegs']=pegs
stall(s,60,-73,math.pi/2,46,'s_rings','awp','awc','pinkp',42,18) if False else None
stall(s,14,-13,-math.pi/2-.36,44,'s_rings','awp','awc','pinkp',42,20)
stall(s,146,-104,math.pi-.7,30,'s_darts','awr','awc','red2',44,18) if False else None
s.artbox((-10,-115.4,34),(1,56,15),{'+x':A['s_darts']},'goldp',None,(0,0,math.pi/2),.2,gloss='pl'); 
for i in range(9):
    for j in range(2): ball(s,(-38+i*7,-113.6,9+j*7.4+(i%2)*2),2.5,('xred','duck','xblue','pinkp','xgreen')[(i*2+j)%5],(1,1,1.16),n=16)
light('AREA',(-10,-104,40),5200,WARM,30,(-10,-115,14))
booth(s,-126,-26,0.2,24,50); balloons(s,-128,-46,1.4,8,6,32); s.box((-128,-46,.8),(3,3,1.6),'iron','prop',.3)
wallpic(s,'po_floss',(-159.2,0,15),15.4,22,'+x','pa',.6); wallpic(s,'po_wheel',(70,-115.2,15),15.4,22,'+y','pa',.6); wallpic(s,'po_clown',(159.2,-64,15),15.4,22,'-x','pa',.6)
for x,y in((-150,100),(-150,-60),(-66,-82),(30,-82),(100,-112),(152,-104),(154,64),(84,-54),(-116,24)): post(s,x,y,60,e=32000)
string(s,(-150,-60,60),(-66,-82,60),7,18); string(s,(-66,-82,60),(30,-82,60),8,22,('#ffcf8a','#ff8a5a','#8fd0ff')); string(s,(30,-82,60),(84,-54,60),5,13); string(s,(84,-54,60),(152,-104,60),7,17,('#ffcf8a','#8affb0','#ff8ab8')); string(s,(84,-54,60),(154,64,60),11,26); string(s,(-116,24,60),(-150,100,60),7,17)
bunting(s,(-66,-82,54),(30,-82,54),8,18,('xred','crm','tealp','duck')); bunting(s,(84,-54,54),(154,64,54),11,22,('pinkp','crm','xblue','duck'))
s.box((112,-66,8),(14,10,.8),'pine','prop',.15,(0,0,.3)) if False else None
for i,(x,y) in enumerate(((88,6),(84,10),(86,2))): s.box((x,y,3.2),(6.4,6.4,6.4),'pine','prop',.2,(0,0,.3*i))
s.box((86,6,9.6),(6.4,6.4,6.4),'pine','prop',.2,(0,0,.5)); 
barrier(s,(120,-32),(120,-6)); barrier(s,(30,68-10),(76,58)) if False else None; barrier(s,(-60,-82),(-100,-82)); barrier(s,(-10,-80),(24,-80))
s.supports(18,('plastic',),('blocks',),2.2)
litter(s,30,lambda x,y:math.hypot(x-cx,y-cy)<46 or y>62)
gablecat(s,48,92,ZD if False else 0,.4,scale=.8)
s.meta['key']=[-112,1.4,-90.]
line(s,'block',.04,.07,3,10.6); line(s,'coin',.58,.62,4,-10.4); line(s,'marble',.66,.70,5,10.4); line(s,'ball',.93,.96,3,10.6)
s.meta['mach']=dict(k='gallery',ducks=s.meta['ducks'],pan=s.meta['pan'],w=.62,pegs=pegs,cloud=s.meta['cloud'])
s.meta.update(title='Tin Ducks',far=640)
if __name__=='__main__': main(s,(0,-40,16),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
