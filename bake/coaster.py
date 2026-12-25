# THE RATTLER: a wooden roller coaster after closing time. The road is the track itself: up the chain, down the big drop, through the loop, over the hops. The empty trains still go round in the left lane. 1 unit = 2 cm.
from fairkit import *
from mathutils import Matrix
s=Room('coaster',(-172,172,-122,122,150)); r=s.rng; s.meta.update(zs=[1.4,5,9,14,22,34,48,70],baseSurf='tile'); sheet_fair(); A=s.ART; fairlamps(s)
M('deckw','planks','#d8b48a',.55,0,46,'#8f6f4c'); M('timber','paint','#efe6d2',.6,0,40); M('railr','paint','#c4251c',.34,0,24); M('railt','paint','#17767f',.4,0,24)
W=15.; p='plastic'
s.course([[(-44,-98,3,W,p),(0,-98,3,W,p),(44,-98,3,W,p),(84,-97,3,W,p),(114,-88,3.2,W,p,-8),(131,-68,4.4,W,p,-6),(135,-44,9,W,p),(135,-10,22,W,p),(135,30,37.4,W,p),(134,54,43.4,W,p),(124,76,44.6,W,p,-8),(104,87,44.6,W,p,-6),(84,88,43.2,W,p),(64,88,36.5,W,p),(34,88,18.,W,p),(12,88,7.4,14,p),(-6,88,5.,13,p),(-20,88,5.,12.4,p),('loop',13.,16.)],
 [(-20,104,5.,12.4,p),(-36,104,5.6,13,p),(-62,102,12,14,p),(-88,96,20,W,p,-8),(-116,84,23.4,W,p,-18),(-138,60,20,W,p,-22),(-146,30,13.4,W,p,-20),(-142,2,7.6,W,p,-22),(-124,-18,5.4,W,p,-22),(-98,-26,6.2,W,p,-8),(-70,-26,12.6,W,p),(-52,-25,14.4,W,p),(-30,-23,9.4,W,p),(-12,-21,9.8,W,p),(8,-19,16.0,W,p),(28,-17,15.4,W,p),(50,-14,9.0,W,p,-6),(74,-6,7.6,W,p,-20),(92,14,9.4,W,p,-24),(92,40,12.4,W,p,-24),(72,58,14.4,W,p,-24),(44,58,13.6,W,p,-22),(22,42,10.0,W,p,-18),(13,18,5.6,W,p,-6),(10,-10,2.7,W,p),(8,-38,2.6,W,p,6),(-4,-58,2.7,W,p,16),(-28,-64,2.8,W,p,8),(-64,-61,3,W,p),(-71,-60.4,3,W,'plate'),(-93,-59.5,3,W,'plate'),(-104,-59,3.2,W,p,-4),(-130,-61,4.0,W,p,-14),(-147,-71,4.6,W,p,-18),(-148,-87,4.6,W,p,-18),(-132,-98,4.0,W,p,-14),(-104,-99,3.2,W,p,-4),(-72,-98,3,W,p)]])
P,T,U,R,Wd,St=s.P,s.T,s.U,s.R,s.Wd,s.St; N=len(P)
s.build('deckw'); s.startline()
# one way out: planks without an edge on the left, and a slope down to the yard
pi_=[i for i in range(len(s.P)) if s.St[i]=='plate']; pi_=pi_+[pi_[-1]+1]; OUT=set(pi_)|{pi_[0]-1}
s.sweep(pi_,lambda w:[(-w/2-.5,0),(w/2-.35,0),(w/2-.05,.12),(w/2+.1,1.25),(w/2+.5,1.25),(w/2+.5,-.35),(-w/2-.5,-.35)],'deckw','plastic')
a_,b_=[s.P[i]-s.R[i]*(s.Wd[i]/2+.45) for i in(pi_[1],pi_[-2])]; c_,d_=np.array((b_[0]-13,-87.,.03)),np.array((a_[0]-13,-87.,.03)); n_=6; V_=[]
for k in range(n_+1): f=k/n_; V_+=[tuple(a_+(d_-a_)*f),tuple(b_+(c_-b_)*f)]
F_=[(2*k,2*k+1,2*k+3,2*k+2) for k in range(n_)]; o=mesh('way',V_,F_,None,False)
if o.data.polygons[0].normal.z<0: o.data.flip_normals()
s.add(o,'deckw','wood','near')
for e_,f_ in((a_,d_),(b_,c_)): q=[(e_[0],e_[1],e_[2]),(f_[0],f_[1],f_[2]),(e_[0],e_[1],-.05)]; [s.add(mesh('sk',q,[w_],None,False),'timber',None,'near') for w_ in((0,1,2),(2,1,0))]
x0,x1,y0,y1,H=s.B
ground(s); night_sky(s); fence(s)
# ---- rails: red pipes along both edges, two thin ones in the left lane for the trains
def along(f,rad,m,step=4,res=4):
    for a in range(0,N,120): idx=[(a+i)%N for i in range(0,121,step)]; s.tube([tuple(P[i]+R[i]*f(i)[0]+U[i]*f(i)[1]) for i in idx],rad,m,res=res)
for a in range(0,N,120): s.tube([tuple(P[i%N]+R[i%N]*(Wd[i%N]/2+.72)+U[i%N]*1.55) for i in range(a,a+121,4)],.42,'railr',res=4)
q0,q1=min(OUT),max(OUT); L_=list(range(q1,q0+N+1,4))
for a in range(0,len(L_)-1,30): s.tube([tuple(P[i%N]-R[i%N]*(Wd[i%N]/2+.72)+U[i%N]*1.55) for i in L_[a:a+31]],.42,'railr',res=4)
LANE=lambda i:-4.0*min(1,(Wd[i]-1.2)/13.8)
for e in(1,-1): along(lambda i:(LANE(i)+e*1.35,.07),.13,'steel',4,3)
# ---- the timber under it: a bent of two posts every so often, ledgers, and crosses between them
def free(x,y,z,me,pad=1.4):
    d=np.hypot(P[:,0]-x,P[:,1]-y); k=np.where((d<Wd/2+pad+.6)&(P[:,2]<z-1.2))[0]
    return not any(min((j-me)%N,(me-j)%N)>14 for j in k)
last=None; legs=0
for i in range(0,N,15):
    if St[i]=='loop' or P[i,2]<2.0 or U[i,2]<.7: last=None; continue
    b=[P[i]+R[i]*e*(Wd[i]/2+.9)-U[i]*.4 for e in(1,-1)]; ok=[free(q[0],q[1],q[2],i) for q in b]; rz=math.atan2(T[i][1],T[i][0])
    for q,o,e in zip(b,ok,(1,-1)):
        if o and not(e<0 and i in OUT): s.box((q[0],q[1],q[2]/2),(1.1,1.1,q[2]),'timber','prop',.08,(0,0,rz)); s.box((q[0],q[1],.4),(2.4,2.4,.8),'grit','prop',.1,(0,0,rz)); legs+=1
    s.box(tuple((b[0]+b[1])/2-np.array((0,0,.55))),(1.0,math.dist(b[0],b[1])+1.6,1.0),'timber',None,.08,(0,-math.asin(np.clip((b[0][2]-b[1][2])/math.dist(b[0],b[1]),-1,1))*0,rz)) if abs(b[0][2]-b[1][2])<1 else s.tube([tuple(b[0]-np.array((0,0,.5))),tuple(b[1]-np.array((0,0,.5)))],.5,'timber',res=4)
    if all(ok) and min(b[0][2],b[1][2])>7:
        z=6.
        nlev=int(min(b[0][2],b[1][2])//9)
        for l in range(nlev): 
            za,zb=l*9+.8,min((l+1)*9+.0,min(b[0][2],b[1][2])-.6); mid=[(b[0][0],b[0][1]),(b[1][0],b[1][1])]
            if any(min((j-i)%N,(i-j)%N)>14 for j in np.where((np.hypot(P[:,0]-P[i,0],P[:,1]-P[i,1])<Wd/2+8)&(P[:,2]<zb+4)&(P[:,2]>za-6))[0]): continue
            s.tube([(*mid[0],za),(*mid[1],zb)],.3,'timber',res=4); s.tube([(*mid[1],za),(*mid[0],zb)],.3,'timber',res=4); s.tube([(*mid[0],zb),(*mid[1],zb)],.38,'timber',res=4)
    if last is not None:
        for q0,q1,o0,o1 in zip(last[0],b,last[1],ok):
            if o0 and o1 and min(q0[2],q1[2])>8 and all(free(*((q0[:2]+q1[:2])/2),z_,i,.2) for z_ in(min(q0[2],q1[2]),)):
                for l in range(int(min(q0[2],q1[2])//11)): za,zb=l*11+1,min((l+1)*11,min(q0[2],q1[2])-.5); s.tube([(q0[0],q0[1],za),(q1[0],q1[1],zb)],.26,'timber',res=4); s.tube([(q0[0],q0[1],zb),(q1[0],q1[1],zb)],.34,'timber',res=4)
    last=(b,ok)
print('LEGS',legs)
# ---- the loop stands between two masts
li=[i for i in range(N) if St[i]=='loop']; c=P[li].mean(0); top=P[li][:,2].max()
for e in(1,-1):
    y=c[1]+e*17.6; s.tube([(c[0]-9,y,0),(c[0],y,top+4)],.9,'railt',res=8); s.tube([(c[0]+9,y,0),(c[0],y,top+4)],.9,'railt',res=8); s.tube([(c[0]-4.6,y,(top+4)*.49),(c[0]+4.6,y,(top+4)*.49)],.6,'railt',res=6); [s.cyl((c[0]+q*9,y,1.),2.,2.,'grit','Z','prop',14,.1) for q in(1,-1)]
s.tube([(c[0],c[1]-17.6,top+3.4),(c[0],c[1]+17.6,top+3.4)],.9,'railt',res=8)
for k in range(0,len(li),4):
    i=li[k]; q=P[i]-U[i]*.9
    for e in(1,-1): ball(s,tuple(q+R[i]*e*(Wd[i]/2+.9)),.62,('bulbw','bulbr')[k//4%2],n=8,k=6,lm='none')
s.glow((c[0],c[1],top),'#ff8a5a',4,1.0)
# ---- the station: a roof over the start, a platform on either side, the name in lamps
for yy in(-98-12.6,-98+12.6): s.box((-22,yy,2.6),(104,8.6,5.2),'duckb','wood',.2); s.box((-22,yy+(4.4 if yy<-98 else -4.4),5.3),(104,.6,.5),'goldp',None,.1)
for x in(-70,-38,-6,26):
    for e in(1,-1): s.cyl((x,-98+e*14.4,20),.8,29.6,'goldp','Z','prop',16,.1); s.tube([(x,-98+e*14.4,29),(x,-98+e*8,37.6)],.5,'goldp',res=5)
for e in(1,-1): quad(s,[(-78,-98+e*18,33),(34,-98+e*18,33),(34,-98,42),(-78,-98,42)],'red2','near'); quad(s,[(-78,-98+e*18,32.8),(34,-98+e*18,32.8),(34,-98,41.8),(-78,-98,41.8)],'crm','near',None,True)
s.tube([(-78,-98,42.2),(34,-98,42.2)],.6,'goldp',res=6)
for e in(1,-1): s.box((-22,-98+e*18,32.6),(113,.8,1.8),'goldp',None,.2); [ball(s,(-76+i*7.2,-98+e*17.8,31),.75,'bulbw',n=9,k=6,lm='none') for i in range(16)]
[s.glow((-70+i*16,-98+e*17,31),'#ffcf8a',1.6,.7) for i in range(7) for e in(1,-1)]
[light('AREA',(-62+i*27,-98,31),6200,WARM,14,(-62+i*27,-98,0)) for i in range(4)]
q=A['s_coaster']; sh=17; sw=sh*q[2]*3072/(q[3]*2048); s.artbox((35,-98,43),(1.4,sw,sh),{'-x':q,'+x':q},'goldp',None,(0,0,0),.2,gloss='pl'); s.artbox((-22,-78.6,45),(1.4,sw*1.2,sh*1.2),{'+x':q},'goldp',None,(0,0,math.pi/2),.2,gloss='pl'); [s.box((-22+d_,-79.4,34.6),(1.2,1.2,5),'goldp',None,.1) for d_ in(-sw*.45,sw*.45)]; [s.box((35,-98+d_,38.5),(1.2,1.2,9),'goldp',None,.1) for d_ in(-6,6)]; light('AREA',(-22,-62,50),5000,WARM,24,(-22,-79,44)); light('AREA',(56,-98,50),3600,WARM,20,(35,-98,43))
for x in(-60,-20,14): s.tube([(x,-110.6-3,5.2),(x,-110.6-3,11),(x+14,-110.6-3,11),(x+14,-110.6-3,5.2)],.36,'goldp',res=5)
# lamps along the edges, where the way rises, falls and turns
nb=0
for i in range(0,N,13):
    if St[i]=='loop': continue
    for e in((1,) if i in OUT else (1,-1)): ball(s,tuple(P[i]+R[i]*e*(Wd[i]/2+.72)+U[i]*2.5),.52,'bulbw' if e>0 else 'bulbb',n=12,k=7,lm='none')
    if i%26==0: s.glow(tuple(P[i]+U[i]*2.6+R[i]*(Wd[i]/2)),'#ffcf8a',1.1,.6)
    if i%52==0: light('POINT',tuple(P[i]+U[i]*13+R[i]*3),5600,WARM,1.6)
# arches of lamps over the way at the top of the chain and over the hops
def arch(i,h=17,m='railt'):
    A_=[P[i]+R[i]*((Wd[i]/2+1.6)*math.cos(a))+np.array((0,0,1.))*(h*math.sin(a)) for a in np.linspace(0,math.pi,25)]; s.tube([tuple(a) for a in A_],.55,m,res=6); [ball(s,tuple(a+(a-P[i])/np.linalg.norm(a-P[i])*1.0),.62,('bulbw','bulbr','bulbb')[k%3],n=8,k=6,lm='none') for k,a in enumerate(A_[2:-2])]; s.glow(tuple(A_[12]),'#ffcf8a',2.2,.8)
def near_(x,y,z): return int(np.argmin(np.hypot(P[:,0]-x,P[:,1]-y)+abs(P[:,2]-z)*2))
for q_ in((134,58,43.6),(84,88,43),(-116,84,23),(-52,-25,14.4),(18,-18,16),(92,28,11),(-84,-60,3)): arch(near_(*q_))
# small stands beside the way, where the gift boxes wait (src/spots.json)
S_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
for at_,e in((92,1),(640,1),(960,-1),(1304,1)):
    i=int(np.argmin(abs(S_-at_))); q=P[i]+R[i]*e*(Wd[i]/2+3.3); rz=math.atan2(T[i][1],T[i][0]); s.box(tuple(q-U[i]*.4),(5.2,4.6,.8),'timber','wood',.1,Matrix((T[i],-R[i],U[i])).transposed().to_euler())
    for a in(1,-1):
        v=q+T[i]*a*2+R[i]*e*1.7
        if free(v[0],v[1],v[2],i,.2): s.box((v[0],v[1],(v[2]-.6)/2),(.8,.8,v[2]-.6),'timber',None,.08,(0,0,rz))
        else: s.tube([tuple(v-U[i]*.6),tuple(P[i]+R[i]*e*(Wd[i]/2)+T[i]*a*2-np.array((0,0,4.)))],.3,'timber',res=4)
# ---- the ground
B=stall(s,-20,44,-math.pi/2,40,'s_apples','awc','awr','tealp',40,18)
for i in range(8): apple(s,*B(7.0,-15+i*4.3,15),.85,('xred','xgreen')[i%4==3])
B=stall(s,-72,46,-math.pi/2,38,'s_floss','awp','awc','pinkp',40,18)
for i,(a,c_) in enumerate(((-12,'pl1'),(-5,'pl2'),(3,'pl1'),(11,'pl4'))): x,y,z=B(6.6,a,15); s.lathe((x,y,z),[(0,0),(.5,.2),(1.4,5),(0,5)],'page',None,14); [ball(s,(x+dx,y+dy,z+7+dz),q_,c_,n=14) for dx,dy,dz,q_ in((0,0,0,2.4),(1.4,.4,.8,1.7),(-1.3,-.5,1.0,1.8),(.1,.6,2.2,1.7))]
booth(s,-60,8,-math.pi/2,24,50); balloons(s,-36,6,1.4,9,3,34); s.box((-36,6,.8),(3,3,1.6),'iron','prop',.3)
q=A['scale']; s.artbox((52,22,30),(3.4,11,56),{'-x':q,'+x':q},'goldp','prop',(0,0,.5),.2,gloss='pa') ; s.lathe((52,22,58),[(0,0),(3.4,.2),(3.6,1.4),(3.0,3.0),(1,4),(0,4.2)],'goldp',None,28); ball(s,(52,22,63.4),2.2,'bulbr',n=16,k=10,lm='none'); s.glow((52,22,63.4),'#ff5a3a',4,1); s.lathe((44,16,0),[(5.2,0),(4.6,.2),(4.6,2.8),(4.2,3.4),(0,3.4)],'red2','prop',28)
for x,y in((-162,112),(-162,-112),(162,-112),(162,112),(-20,14),(56,-50),(110,-30),(-110,30)): post(s,x,y,62,e=30000)
string(s,(-162,112,62),(-110,30,62),7,18); string(s,(-20,14,62),(-110,30,62),7,18,('#ffcf8a','#ff8a5a','#8fd0ff')); string(s,(56,-50,62),(110,-30,62),5,12); string(s,(56,-50,62),(162,-112,62),8,22,('#ffcf8a','#8affb0','#ff8ab8'))
wallpic(s,'po_wheel',(-171.2,-30,15),15.4,22,'+x','pa',.6); wallpic(s,'po_clown',(100,121.2,15),15.4,22,'-y','pa',.6); wallpic(s,'meter',(66,-121.2,14),8.6,24,'+y','pa',.6); wallpic(s,'po_floss',(171.2,20,15),15.4,22,'-x','pa',.6); wallpic(s,'po_horse',(20,121.2,15),15.4,22,'-y','pa',.6)
barrier(s,(-104,-40),(-40,-42)); barrier(s,(36,-62),(84,-70)); barrier(s,(-104,54),(-104,8))
litter(s,36,None)
gablecat(s,150,-100,0,2.4,scale=.8)
s.meta['key']=[-131,1.4,80.0]
# ---- the carriage, 6.6 long, its wheels at 0
def wagon(front):
    x=3.3; B_=s.box
    B_((0,0,.95),(6.4,3.7,.5),'iron',None,.12); [s.cyl((a,b*1.35,.42),.42,.34,'steel','Y',None,14,.05) for a in(-2.1,2.1) for b in(1,-1)]
    m='railr' if front else 'xblue'
    for b in(1,-1): loft_=[(-3.2,1.2),(-3.2,3.0),(-1.6,2.6),(0,2.3),(1.7,2.5),(3.0,3.1),(3.2,1.2)]; o=mesh('sd',[(a,b*(1.95+k*.0),c_) for a,c_ in loft_]+[(a,b*1.72,c_) for a,c_ in loft_],[tuple(range(7)),tuple(range(13,6,-1))]+[(i,(i+1)%7,(i+1)%7+7,i+7) for i in range(7)],None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); s.add(o,m,None,'near'); s.tube([(a,b*1.84,c_+.05) for a,c_ in loft_[1:6]],.14,'goldp',res=5)
    B_((-3.05,0,2.5),(.3,3.5,2.6),m,None,.1); B_((2.75,0,1.9),(.3,3.5,1.5),m,None,.1); [ (B_((a,0,1.6),(1.5,3.2,.5),'black',None,.2),B_((a-.8,0,2.6),(.4,3.2,2.1),'black',None,.18)) for a in(-1.4,1.1)]; [s.tube([(a+1.0,1.6,2.3),(a+.7,1.5,2.9),(a+.7,-1.5,2.9),(a+1.0,-1.6,2.3)],.12,'goldp',res=5) for a in(-1.4,1.1)]
    if front:
        s.lathe((0,0,0),[],'x') if False else None
        limb(s,[(2.6,0,1.9),(3.4,0,2.0),(4.3,0,1.8),(4.9,0,1.5)],[(1.9,1.2),(1.75,1.2),(1.2,.9),(.4,.4)],'railr',18,5,(0,0,1)); [s.cyl((4.35,b*.72,2.05),.42,.3,'goldp','X',None,16,.05) for b in(1,-1)]; [s.cyl((4.52,b*.72,2.05),.32,.1,'bulbw','X',None,16,0) for b in(1,-1)]; B_((3.6,0,2.95),(1.6,.28,.8),'goldp',None,.12)
    else: B_((3.35,0,1.0),(.8,.4,.3),'steel',None,.05)
mold(s,'front',lambda:wagon(1)); mold(s,'wagon',lambda:wagon(0))
k0,k1=near_(133,-56,6.4),near_(134,56,43.6)
s.meta['mach']=dict(k='rattler',chain=[[round(float(v),2) for v in(P[k0][0],P[k0][2],-P[k0][1])],[round(float(v),2) for v in(P[k1][0],P[k1][2],-P[k1][1])]],n=3,cars=4,gap=7.4,lane=-4.0)
s.meta.update(title='The Rattler',far=700)
if __name__=='__main__': main(s,(20,-40,20),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
