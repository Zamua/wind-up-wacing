# THE OPEN STORY, second chapter: the place behind the arch. Full of spoilers, see src/open/town/README.md.
# x to the east, y to the north, 1 unit = 1.75 cm, the floor lies at 0. One comes in at (0, 0) heading south. Everything here has its true size: a carton is a house, a biscuit tin is a power station.
# Two lights are baked: what is left of the day in the tall windows, and every lamp of the town (s.hall), which the page turns up once there is power again. The train, the tram, the wheel, the one who sleeps on the line and everybody who lives here are made in the page (src/open/town/).
from homekit import *
from farkit import strip
from button_kit import tube_, box_ as bx1
Room.tube=tube_; Room.box=bx1(Room.box)
AT=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'art_town.json'))); Room.ART=dict(Room.ART,**AT); M('tw','atlas_town','#ffffff',.6,0,1,'#9a7a5a'); M('twg','atlas_town','#ffffff',.25,0,1,'#9a7a5a')
X0,X1,Y0,Y1=-242,242,-378,-36; HH=226.
s=Room('town',(X0-6,X1+6,Y0-6,44,HH)); r=random.Random(11); A=s.ART
s.meta.update(base=-3.,zs=[1.2,5,11,20,30,48,90,170],baseSurf='tile',probes=(96,80),far=2600)
SUN=(-.93,.10,.10); hour(s,SUN,'#2a4384','#6a78b4','#ff9a6a',.55,1.6,5)
# ---- materials
M('ground','concrete','#cfc4b4',1.,0,70,'#8f877a',surf='tile'); M('bkw','brick','#d49a86',.95,0,30,'#7c4a3c'); M('bkd','brick','#b98474',.95,0,30,'#6a4034'); M('beam','wood','#8d6b4c',.8,0,40,'#66503a'); M('roofb','planks','#8a7a68',.9,0,70,'#4c4238')
M('cork','plaster','#d6a468',.95,0,16,'#b98a54',surf='wood'); M('lino','check','#ffffff',.4,0,34,'#8a8a80',surf='tile'); M('feltg','fabric','#4f7a52',1,0,9,'#456a48',surf='cloth'); M('slate','plaster','#5a646c',.7,0,26,'#4c555c',surf='tile'); M('cardp','card','#e8c9a0',.9,0,30,'#a97c4d',surf='paper'); M('ply','wood','#dcb988',.7,0,44,'#b89468',surf='wood')
for k,c in dict(cv0='#a8322a',cv1='#2f5f86',cv2='#3f7a4a',cv3='#d99a2e',cv4='#6a3f72',cv5='#2a3040',cv6='#c8683a',cv7='#e4d8bc').items(): M(k,'paint',c,.5,0,24,c)
M('leath','fabric','#8a5230',.6,0,12); M('leath2','fabric','#4a5a3c',.7,0,12); M('leath3','fabric','#7a2a2a',.6,0,12); M('zinc','plain','#a9b1b6',.42,.7,16); M('pages','paint','#efe4c6',.9,0,8); M('crockw','plain','#efe8d8',.12,0,16); M('crockb','plain','#3a6aa8',.14,0,16); M('clayp','plaster','#c86a44',.8,0,18); M('threadr','knit','#c4342c',1,0,5); M('threadb','knit','#2f6fa8',1,0,5); M('threadg','knit','#4f9a4a',1,0,5); M('woody','wood','#c99a64',.6,0,20); M('boardr','wood','#a5533c',.7,0,26); M('rope','fabric','#c8a878',1,0,5); M('pig','plain','#e88a9a',.15,0,16); M('awnr','fabric','#c8382c',.9,0,12); M('awnw','fabric','#f4ead4',.9,0,12); M('awnb','fabric','#2f6a8a',.9,0,12); M('awny','fabric','#eab03a',.9,0,12); M('chalk','paint','#f4f0e4',1,0,24); M('chk0','paint','#2f2420',.4,0,24); M('chk1','paint','#ead9b4',.4,0,24); M('trim','paint','#f6f1e4',.5,0,40); M('rail','plain','#b9bec4',.3,.9,16); M('stick','wood','#e8cfa0',.8,0,18)
HALL=[]
def lm_(n,c,e,emit,tex='plain'):      # shines only when there is power
    lamp_emis(s,n,c,e,emit); s.bm[n]['hall']=1; MATS[n]['tex']=tex; MATS[n]['hall']=1; HALL.append(n); return n
lm_('winA','#ffb95e',2.4,1.9); lm_('winB','#ffd9a0',2.0,1.6); lm_('winC','#ff8f56',1.8,1.5); lm_('bulbw','#ffcf86',9,6); lm_('bulbr','#ff5a3a',7,4.5); lm_('bulbg','#7fe08a',6,4); lm_('bulbb','#6ab0ff',6,4); lm_('bulby','#ffc83a',8,5); lm_('shadeo','#ffa04a',1.5,1.2); lm_('shader','#ff6a5a',1.3,1.1); lm_('beacon','#fff0c8',14,9)
COLL=[]     # colour, and how far on the way of the current: src/open/town/lamps.js
def hl(p,e,c=(1.,.68,.34),r_=.6): s.hall.append(light('POINT',p,e,c,r_))
def glo(p,c,sz,e=1.): s.glow(p,c,sz,e,'town')
class Fr:     # a frame: a to the front, b to its left, c up
    def __init__(q,x,y,rz,z=0): q.x,q.y,q.rz,q.z=x,y,rz,z; q.c,q.s=math.cos(rz),math.sin(rz)
    def __call__(q,a,b,c=0): return (q.x+a*q.c-b*q.s,q.y+a*q.s+b*q.c,q.z+c)
    def box(q,a,b,c,d,m,col=None,bev=.12,rot=(0,0,0),lm='near'): return s.box(q(a,b,c),d,m,col,bev,(rot[0],rot[1],rot[2]+q.rz),lm)
WK=('winA','winB','winC')
def win(F,a,b,c,w=1.7,h=2.2,dark=None,m='trim'):     # a window on a front that looks along a
    F.box(a+.05,b,c,(.25,w+.55,h+.55),m,None,0); dk=r.random()<.22 if dark is None else dark; F.box(a+.2,b,c,(.14,w,h),'glassd' if dk else r.choice(WK),None,0,lm='near' if dk else 'none'); F.box(a+.27,b,c,(.1,.16,h),m,None,0); F.box(a+.27,b,c,(.1,w,.16),m,None,0); F.box(a+.35,b,c-h/2-.35,(.8,w+.9,.22),m,None,0)
def door(F,a,b,c=0,w=2.2,h=3.9,m=None,lamp=True,step=True):
    m=m or r.choice(('cv0','cv1','cv2','cv3','cv4')); F.box(a+.05,b,c+h/2,(.3,w+.6,h+.4),'trim',None,0); F.box(a+.2,b,c+h/2-.05,(.25,w,h-.1),m,None,0); s.lathe(F(a+.42,b+w*.32,c+h*.45),[(0,-.15),(.15,0),(0,.15)],'brass',None,8)
    if step: F.box(a+.8,b,c+.12,(1.4,w+.9,.24),'stick',None,.05)
    if lamp: p=F(a+.7,b,c+h+.75); ball(s,p,.3,'bulbw',n=8,lm='none'); s.cyl(F(a+.7,b,c+h+1.1),.55,.2,'iron','Z',None,10,0); hl(F(a+1.3,b,c+h+.5),110,r_=.3); glo(p,'#ffb95e',.55,.8)
def sg_(F,k,a,b,c,w=3.4): F.box(a+1.7,b,c+w/2+.15,(3.6,.16,.16),'iron',None,0); s.artbox(F(a+2,b,c),(w,.25,w),{'+y':A[k],'-y':A[k]},'iron',None,(0,0,F.rz),0,gloss='twg')      # hangs out over the pavement, seen from along the street
def chim(F,a,b,c,h=2.6): p=F(a,b,c); s.cyl((p[0],p[1],p[2]+h/2),.42,h,'plasticr' if r.random()<.5 else 'plasticw','Z',None,10,0); 
# ---- houses. Front along +a. Each says how wide and how deep it is: (function, width, depth)
def carton(x,y,rz,k=None,q=1.25,z=0):
    F=Fr(x,y,rz,z); w=5.4*q; h=9.6*q; k=k or 'car%d'%r.randint(0,2); s.artbox(F(0,0,h/2),(w,w,h),{f:A[k] for f in('+x','-x')},{'car0':'cv1','car1':'cv0','car2':'cv2'}[k],'prop',(0,0,rz),.12,gloss='twg'); m={'car0':'cv1','car1':'cv0','car2':'cv2'}[k]; t=w*.46
    s.add(mesh('gb',[F(-w/2,-w/2,h),F(w/2,-w/2,h),F(w/2,w/2,h),F(-w/2,w/2,h),F(-.2,-w/2,h+t),F(.2,-w/2,h+t),F(.2,w/2,h+t),F(-.2,w/2,h+t)],[(1,2,6,5),(3,0,4,7),(0,1,5,4),(2,3,7,6),(4,5,6,7)],None,False),m,'prop'); F.box(0,0,h+t+.6,(.45,w,1.6),m,None,.05)
    door(F,w/2,-w*.2); [win(F,w/2,b,c) for b,c in((w*.24,h*.27),(-w*.22,h*.62),(w*.22,h*.62),(0,h*.88))]; B=Fr(*F(0,0)[:2],rz+math.pi/2,z); [win(B,w/2,b,c) for b,c in((-1.2,h*.35),(1.4,h*.7))]; chim(F,-w*.25,w*.25,h+t*.4)
def label(c,r_,h,k,n=26):
    R_=A[k]; a=np.linspace(0,2*np.pi,n+1); v=[];f=[];uv=[]
    for t in a: v+=[(r_*math.cos(t),r_*math.sin(t),0),(r_*math.cos(t),r_*math.sin(t),h)]
    for i in range(n): f.append((2*i,2*i+2,2*i+3,2*i+1)); u0,u1=R_[0]+R_[2]*i/n,R_[0]+R_[2]*(i+1)/n; uv+=[(u0,R_[1]),(u1,R_[1]),(u1,R_[1]+R_[3]),(u0,R_[1]+R_[3])]
    o=mesh('lab',v,f,None,True); o.data.uv_layers.new(name='uv0').data.foreach_set('uv',np.array(uv,np.float32).ravel()); o.location=c; return s.add(o,'twg',None)
def tin(x,y,rz,k=None,rr=5.,h=11.,z=0,roof=True):
    F=Fr(x,y,rz,z); k=k or 'tin%d'%r.randint(0,3); label((x,y,z),rr,h,k); s.lathe((x,y,z),[(rr+.05,0),(rr+.2,.15),(rr+.05,.35),(rr-.1,.4)],'zinc',None,26); s.lathe((x,y,z),[(rr-.05,h-.4),(rr+.2,h-.25),(rr+.2,h+.1),(rr-.2,h+.1),(rr-.35,h-.15),(0,h-.15)],'zinc',None,26); s.cyl((x,y,z+h/2),rr,h,None,'Z','prop',14,0,lm='phys'); s.cyl((x,y,z+h/2),rr-.1,h,'zinc',n=14,bev=0,lm='occ',col=None)
    door(F,rr-.18,0); [win(Fr(x,y,rz+t,z),rr-.08,0,c,1.5,2.) for t,c in((.75,h*.34),(-.75,h*.34),(.0,h*.74),(.8,h*.74),(-.8,h*.74),(2.2,h*.6),(-2.2,h*.6))]
    if roof: s.lathe((x,y,z+h),[(rr+.9,-.3),(rr+.9,0),(.4,rr*.62),(0,rr*.62)],r.choice(('awnr','awnb','cv5','boardr')),None,16); chim(F,-rr*.4,rr*.3,h+rr*.2,3)
def books(x,y,rz,W=13.,z=0):      # a terrace: each volume its own front door
    F=Fr(x,y,rz,z); b=-W/2; ks=['spine%d'%i for i in range(8)]
    while b<W/2-2: t=min(r.uniform(2.6,3.9),W/2-b); h=r.uniform(11,15.5); d=r.uniform(8,9.6); m='cv%d'%r.randint(0,6); c=b+t/2; F.box(d/2-5,c,h/2,(d,t-.12,h),m,'prop',.25); F.box(d/2-5-.35,c,h/2,(d-.6,t-.7,h+.06),'pages',None,0); a=d-5; door(F,a,c,0,min(1.9,t-.9),3.5,lamp=r.random()<.5); [win(F,a,c,q,min(1.5,t-1.2),1.8) for q in np.arange(6.2,h-1.6,3.2)]; F.box(a+.03,c,h-1,(.1,t-.2,.25),'brass',None,0); b+=t
def shoes(x,y,rz,n=2,z=0):      # shoe boxes on top of each other, each with its lid on
    F=Fr(x,y,rz,z); c=0
    for i in range(n): k='sho%d'%r.randint(0,2); w,d,h=17.5-i*1.4,10.5-i*.6,6.6; o=(-.5*i,r.uniform(-1,1)); m={'sho0':'cv7','sho1':'cv1','sho2':'cv0'}[k]; s.artbox(F(o[0],o[1],c+h/2),(d,w,h),{'+x':A[k],'-x':A[k]},m,'prop',(0,0,rz),.1,gloss='tw'); F.box(o[0],o[1],c+h-.9,(d+.5,w+.5,2.),m,None,.12); [win(F,d/2+o[0],o[1]+b*w,c+(3.2 if i else 2.8),2.,2.4) for b in((-.36,-.13,.13,.36) if i else (-.36,.10,.34))]; i or door(F,d/2+o[0],o[1]-w*.13,0,2.2,4); c+=h+.1
    chim(F,-2,4,c); return c
def match(x,y,rz,z=0): k='mat%d'%r.randint(0,1); F=Fr(x,y,rz,z); s.artbox(F(0,0,6),(4.4,7.6,12),{'+x':(*A[k],1),'-x':(*A[k],1)},'cv3' if k=='mat0' else 'cv1','prop',(0,0,rz),.1,gloss='tw'); door(F,2.2,-1.9); [win(F,2.2,b,c) for b,c in((1.6,3),(-1.7,7),(1.7,7),(-1.7,10.2),(1.7,10.2))]; F.box(0,0,12.2,(5.2,8.4,.5),'chk0',None,.1); chim(F,0,2,12.4)
def crate(x,y,rz,w=20.,d=17.,h=17.,z=0,dr=True):      # boards on a frame
    F=Fr(x,y,rz,z); s.box(F(0,0,h/2),(d-1.4,w-1.4,h-.4),'beam','prop',0,(0,0,rz)); n=5; q=h/n
    for i in range(n):
        c=(i+.5)*q; [F.box(e*(d/2-.35),0,c,(.7,w,q-.35),'woody' if (i+e)%3 else 'ply',None,.08) for e in(1,-1)]; [F.box(0,e*(w/2-.35),c,(d-1.4,.7,q-.35),'woody' if (i+e)%2 else 'ply',None,.08) for e in(1,-1)]
    [F.box(a*(d/2+.2),b*(w/2-1.2),h/2,(.8,2.2,h+.3),'ply',None,.08) for a in(1,-1) for b in(1,-1)]; F.box(0,0,h-.05,(d+.6,w+.6,.6),'ply','wood',.1)
    if dr: door(F,d/2+.05,-w*.2,0,2.6,4.4); [win(F,d/2,b*w,c,2.4,2.6) for b,c in((.08,h*.22),(.3,h*.22),(-.3,h*.55),(-.1,h*.55),(.1,h*.55),(.3,h*.55),(-.3,h*.85),(0,h*.85),(.3,h*.85))]; [win(Fr(x,y,rz+e*math.pi/2,z),w/2,b,h*.5,2.2,2.6) for e in(1,-1) for b in(-4,1,5)]
    return F
def case(x,y,rz,w=27.,d=17.,h=9.,m='leath',z=0,wins=True,dr=False):     # a suitcase lying down
    F=Fr(x,y,rz,z); s.box(F(0,0,h/2),(d,w,h),m,'prop',1.1,(0,0,rz),seg=3); F.box(0,0,h/2,(d+.3,w+.3,.5),'brass',None,.1); [F.box(0,b*w*.3,h/2,(d+.35,1.6,h+.2),'chk0',None,.1) for b in(-1,1)]; [s.box(F(a*(d/2-.9),b*(w/2-.9),c),(2.2,2.2,2.2),'brass',None,.6,(0,0,rz)) for a in(1,-1) for b in(1,-1) for c in(1,h-1)]; s.tube([F(d/2,-2.6,h*.72),F(d/2+1.3,-2.2,h*.72),F(d/2+1.3,2.2,h*.72),F(d/2,2.6,h*.72)],.4,'chk0',res=6)
    if wins: [win(F,d/2,b*w,h*.55,2.1,2.4) for b in(-.42,-.2,.2,.42)]
    if dr: door(F,d/2,-w*.09,0,2.4,4.2)
def stack(x,y,rz,n=2,z=0):
    c=z; ms=['leath','leath3','leath2']; r.shuffle(ms)
    for i in range(n): h=(9,8,7)[i%3]; case(x+r.uniform(-.6,.6),y+r.uniform(-.6,.6),rz+r.uniform(-.05,.05),27-i*3,17-i*1.6,h,ms[i%3],c,True,i==0); c+=h+.05
    return c
def bucket(x,y,rz,R_=7.,h=12.,m='zinc'): F=Fr(x,y,rz); s.lathe((x,y,0),[(R_+.3,0),(R_+.3,.5),(R_,.7),(R_*.74,h-.3),(R_*.72,h),(R_*.6,h),(R_*.6,h-.4),(0,h-.4)],m,'prop',28); door(F,R_*.97,0); [win(Fr(x,y,rz+t),R_*q,0,c,1.6,2) for t,q,c in((.7,.95,3),(-.7,.95,3),(0,.83,8),(.75,.83,8),(-.75,.83,8))]; s.tube([F(0,(R_*.78)*math.cos(t),h*.62+(R_*1.0)*math.sin(t)) for t in np.linspace(0,math.pi,14)],.28,'iron',res=6)
def spool(x,y,rz,m='threadr',q=1.): F=Fr(x,y,rz); R_=4.2*q; h=9*q; s.lathe((x,y,0),[(0,0),(R_,0),(R_,.9),(R_*.9,1.3),(0,1.3)],'woody','prop',24); s.lathe((x,y,0),[(R_*.86,1.2),(R_*.92,h*.5),(R_*.86,h-1.2)],m,'prop',24); s.lathe((x,y,h-1.3),[(0,0),(R_*.9,0),(R_,.4),(R_,1.3),(1.,1.3),(.9,.8),(0,.8)],'woody','prop',24); door(F,R_*.9,0,1.1,1.9,3.4,step=False); [win(Fr(x,y,rz+t),R_*.88,0,h*.62,1.4,1.7) for t in(0,.95,-.95)]
def shade(x,y,rz,z=0,q=1.,m='shadeo'): s.lathe((x,y,z),[(8*q,0),(5*q,8.5*q)],m,None,26,'none'); s.lathe((x,y,z),[(8.05*q,-.2),(8.2*q,.2),(8.02*q,.5)],'cv3',None,26); s.lathe((x,y,z),[(5.0*q,8.2*q),(5.2*q,8.6*q),(4.6*q,8.7*q),(0,8.5*q)],'cv3',None,26); s.cyl((x,y,z+4.2*q),6.4*q,8.4*q,None,'Z','prop',12,0,lm='phys'); hl((x,y,z+10*q),260); glo((x,y,z+4*q),'#ff9a4a',4.5*q,.5)
def teapot(x,y,rz,q=1.15,z=0):
    F=Fr(x,y,rz,z); R_=7.*q; s.lathe((x,y,z),[(0,.0),(R_*.55,0),(R_*.6,.5),(R_*.9,3*q),(R_,6*q),(R_*.86,9*q),(R_*.5,11*q),(R_*.46,11.4*q)],'crockb','prop',32); s.lathe((x,y,z+11.2*q),[(R_*.52,0),(R_*.5,.5),(R_*.2,1.8*q),(.6,2.*q),(1.1,2.8*q),(0,3.4*q)],'crockw',None,24); s.lathe((x,y,z+5.6*q),[(R_*.995,-.7),(R_*1.012,0),(R_*.99,.8)],'crockw',None,32)
    s.tube([F(-1,R_*.8,4*q),F(-1,R_*1.25,5.2*q),F(-1,R_*1.5,8*q),F(-1,R_*1.8,10*q)],[2.1*q,1.7*q,1.2*q,1.*q],'crockb',res=12); s.tube([F(-1,-R_*.8,9*q),F(-1,-R_*1.3,10*q),F(-1,-R_*1.62,7.6*q),F(-1,-R_*1.4,4.6*q),F(-1,-R_*.92,3.6*q)],.75*q,'crockw',res=10); door(F,R_*.72,0,.0,2.4,4.2); [win(Fr(x,y,rz+t,z),R_*.97,0,6.6*q,1.8,2.2) for t in(.55,-.55,2.6,-2.6)]
def boot(x,y,rz,q=1.):     # a boot, its laces open: an inn
    F=Fr(x,y,rz); S=[]
    for a,c,ra,rb in((0,0,6.8,3.6),(0,2.2,7.2,3.9),(-.4,4.6,6.6,3.7),(-1.7,6.6,5.0,3.5),(-3.,8.6,3.9,3.3),(-3.3,12,3.7,3.3),(-3.4,17,4.1,3.6)): S.append([F((a+ra*math.cos(t))*q,rb*math.sin(t)*q,(c+(.9*math.cos(t)*(1 if c<6 else .2) if c>0 else 0))*q) for t in np.linspace(0,2*np.pi,24,endpoint=False)])
    v,f=grid(np.array(S),True); o=mesh('boot',v,[g[::-1] for g in f],None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); s.add(o,'leath','prop'); s.box(F(.2*q,0,.5),(14.6*q,7.6*q,1.),'chk0','prop',.4,(0,0,rz)); s.lathe(F(-3.4*q,0,16.8*q),[(0,-.6),(3.7*q,-.6),(4.2*q,0),(4.0*q,.5),(3.4*q,.4)],'rope',None,20); s.lathe(F(-3.4*q,0,17.2*q),[(5*q,-.2),(4.9*q,.2),(.3,4.6*q),(0,4.6*q)],'boardr',None,14)
    [s.tube([F((-.1-i*.75)*q,-2.*q,(6.4+i*1.9)*q),F((1.4-i*.42)*q,0,(7.2+i*1.9)*q),F((-.1-i*.75)*q,2.*q,(6.4+i*1.9)*q)],.2,'pages',res=5) for i in range(5)]; E=Fr(*F(0,0)[:2],rz+math.pi/2); door(E,3.7*q,-1.*q,.9,2.2,3.6); [win(E,b,a*q,c*q,1.6,2) for b,a,c in((3.7*q,2.6,3.6),(3.2*q,2.6,9.6),(3.3*q,3.4,13.6))]
def tent(x,y,rz): F=Fr(x,y,rz); [s.artbox(F(e*2.3,0,4.6),(.16,7.,10),{'+x':A['cardq'],'-x':A['cardq']},'pages','prop',(0,-e*.45,rz),0,gloss='tw') for e in(1,-1)]; hl(F(0,0,3),60); ball(s,F(0,0,3.6),.35,'bulbw',n=8,lm='none')
def birdh(x,y,rz,h=20.):
    F=Fr(x,y,rz); s.cyl((x,y,h/2),.8,h,'woody','Z','prop',12,.1); F.box(0,0,h+4,(7,7,8),'cv1',None,.2); [s.box(F(0,e*2.4,h+9.4),(8.6,6.4,.6),'boardr',None,.1,(e*-.72,0,rz)) for e in(1,-1)]; s.add(mesh('g',[F(a,b,c) for a in(3.4,-3.4) for b,c in((-3.4,h+8),(3.4,h+8),(0,h+11.2))],[(0,1,2),(5,4,3)],None,False),'cv1',None); s.cyl(F(3.55,0,h+4.6),1.7,.2,'winA','X',None,18,0,lm='none',rot=None) if abs(F.s)<.1 else s.cyl(F(3.55,0,h+4.6),1.7,.2,'winA','Y',None,18,0,lm='none'); s.cyl(F(4.4,0,h+2),.25,2,'stick','X' if abs(F.s)<.1 else 'Y',None,8,0)
KINDS=[(carton,7.6,7.4),(tin,11.4,11),(books,13.6,10),(shoes,18.6,11.5),(match,8.8,5.6),(bucket,14.8,14.8),(spool,8.8,8.8)]
# ---- the shell: brick, tall windows with what is left of the day in them, a roof on beams
def wallv(x,face):     # west and east. The windows in the west are open to the sky
    pass
WN=[(-96,36),(-168,36),(-240,36),(-312,36)]; TH=9; SILL,SPR=54.,150.
flatp(s,X0,X1,-358,Y1,0,'ground','floor','tile',24)
def bays(ax,at_,out,cs,a0,a1,m):
    e=a0
    def piece(p,q,z0,z1): c=(p+q)/2; w=q-p; s.box((at_+out*TH/2,c,(z0+z1)/2) if ax=='y' else (c,at_+out*TH/2,(z0+z1)/2),(TH,w,z1-z0) if ax=='y' else (w,TH,z1-z0),m,None,0,lm='far')
    for c,hw in cs:
        piece(e,c-hw/2,-4,HH); piece(c-hw/2,c+hw/2,-4,SILL); p,q=((at_+out*TH/2,c-hw/2),(at_+out*TH/2,c+hw/2)) if ax=='y' else ((c-hw/2,at_+out*TH/2),(c+hw/2,at_+out*TH/2)); archwall(s,p,q,SPR,HH,TH,m,None,'far')
        s.box((at_-out*1.,c,SILL) if ax=='y' else (c,at_-out*1.,SILL),(TH+4,hw+6,3) if ax=='y' else (hw+6,TH+4,3),'kerb' if 'kerb' in MATS else 'trim',None,.5,lm='far')
        for t in np.linspace(-.5,.5,5): h=SPR+math.sqrt(max(0,(hw/2)**2-(t*hw)**2)); s.box((at_+out*4,c+t*hw,(SILL+h)/2) if ax=='y' else (c+t*hw,at_+out*4,(SILL+h)/2),(1.1,1.1,h-SILL),'iron',None,0,lm='far')
        for z in np.arange(SILL+18,SPR+12,18): s.box((at_+out*4,c,z) if ax=='y' else (c,at_+out*4,z),(1.,hw,1.) if ax=='y' else (hw,1.,1.),'iron',None,0,lm='far')
        e=c+hw/2
    piece(e,a1,-4,HH)
WN=sorted(WN); WS=[(-170,40),(-60,40),(60,40),(170,40)]
bays('y',X0,-1,WN,Y0,Y1+0,'bkw'); bays('x',Y0,-1,WS,X0,X1,'bkw'); bays('y',X1,1,[],Y0,Y1,'bkd')
for (c,hw) in WN: light('AREA',(X0+3,c,(SILL+SPR)/2+8),52000,(1.,.62,.56),hw*1.0,(200,c*.85-20,20))
for (c,hw) in WS: light('AREA',(c,Y0+3,(SILL+SPR)/2+8),46000,(.42,.58,1.),hw*1.0,(c*.6,0,10))
for x,y in((-120,-140),(120,-140),(-120,-280),(120,-280)): light('AREA',(x,y,HH-6),17000,(.40,.54,1.),60,(x,y,0))      # what the skylights let in
# north wall with the arch one comes in by: round, 44 wide, 40 high, 36 deep
RA=22.; SP=18.
for a,b in((X0,-RA),(RA,X1)): s.box(((a+b)/2,Y1+18,HH/2-2),(b-a,36,HH+4),'bkw','prop',0,lm='far')
archwall(s,(-RA,Y1+18),(RA,Y1+18),SP,HH,36,'bkw','prop','near'); flatp(s,-RA,RA,Y1,.0,0,'ground','near','tile',10)
for t in np.linspace(0,math.pi,15): s.box((-(RA+2.2)*math.cos(t),Y1-.5,SP+(RA+2.2)*math.sin(t)),(5.6,2.,4.4),'bkd',None,.3,(0,t+math.pi/2 if False else -(math.pi-t)+math.pi/2 if False else 0,0)) if False else None
s.box((0,20,-1),(44,40,2),None,'tile',0,lm='phys'); [s.box((e*(RA+4),20,22),(8,40,44),None,'prop',0,lm='phys') for e in(1,-1)]
[s.tube([(-(RA+1.4)*math.cos(t),y,max(0,SP+(RA+1.4)*math.sin(t))) for t in np.linspace(0,math.pi,20)],1.5,'bkd',res=6) for y in(Y1-1.,)]; [s.box((e*(RA+1.4),Y1-1,SP/2),(3,3,SP),'bkd','prop',.3) for e in(1,-1)]
# roof
s.box((0,(Y0+Y1)/2,HH+3),(X1-X0+20,Y1-Y0+20,4),'roofb',None,0,lm='far')
for y in np.arange(-346,-40,44): s.box((0,y,HH-8),(X1-X0,7,14),'beam',None,.5,lm='far'); [s.box((e*70,y,HH-20),(74,6,7),'beam',None,.4,(0,e*.42,0),'far') for e in(1,-1)]
for x in(-150,0,150): s.box((x,(Y0+Y1)/2,HH-19),(7,Y1-Y0,8),'beam',None,.4,lm='far')
# collision of the walls
for c,d in(((X0-4,(Y0+Y1)/2,60),(8,Y1-Y0+20,130)),((X1+4,(Y0+Y1)/2,60),(8,Y1-Y0+20,130)),((0,Y0-4,60),(X1-X0+20,8,130))): s.box(c,d,None,'prop',0,lm='phys')
# ---- streets: x or y of the middle, width
VS=[(-210,14),(-100,14),(0,28),(62,13),(130,14),(212,14)]; HS=[(-84,16),(-180,18),(-264,14),(-340,34)]
# ---- the race. Along the quay, up onto the road over the roofs, off its end across the main street, past whatever lies on the line, over the turntable
Z=.05; CD=.10
s.course([[(100,-338,Z,18,'pave'),(60,-338,Z,18,'pave'),(20,-338,Z,18,'pave'),(-8,-338,Z,17,'pave'),
 (-24,-338,CD,15.5,'card'),(-32,-338,CD+1.6,14,'card'),(-88,-336.5,20.6,14,'card'),(-104,-334,23.4,14,'card'),(-124,-325,24.6,14.5,'card'),(-141,-308,25,14.5,'card'),(-150,-284,25,14.5,'card'),(-152,-256,25,14,'card'),(-152,-228,25,14,'card'),(-152,-206,25.6,14,'card'),(-152,-194,27.4,14.5,'air'),
 (-152,-164,23.6,17,'card'),(-152,-154,20.4,16,'card'),(-152,-116,4.6,15,'card'),(-151,-106,1.6,15,'card'),(-149,-99,CD,16,'card'),
 (-141,-90,Z,16,'pave'),(-124,-84.5,Z,16,'pave'),(-96,-84,Z,16,'pave'),(-60,-84,Z,17,'pave'),(-20,-84,Z,17,'pave'),(14,-84,Z,17,'pave'),(36,-87,Z,16,'pave'),(53,-98,Z,15.5,'pave'),(61,-118,Z,14.5,'pave'),(62,-138,Z,14.5,'pave'),(67,-158,Z,15,'pave'),(80,-173,Z,16,'pave'),(100,-180,Z,17,'pave'),
 (130,-181,Z,18,'pave'),(160,-181,Z,17,'pave'),(184,-185,Z,16,'pave'),(202,-197,Z,16,'pave'),(211,-216,Z,15.5,'pave'),(212,-244,Z,15,'pave'),(212,-284,Z,15,'pave'),(209,-308,Z,15.5,'pave'),(196,-326,Z,16.5,'pave'),(174,-336,Z,18,'pave'),(140,-338,Z,18,'pave')]])
s.build(); s.startline('near')
CP=s.P.copy(); CW=s.Wd.copy(); CS=list(s.St)
def clear(x,y,q,z=30):      # nothing stands on the course, or so near that one hits it in a bend. Things under the road over the roofs must be lower than it
    d=np.hypot(CP[:,0]-x,CP[:,1]-y)-CW/2-q; low=np.array([p<z+2.5 for p in CP[:,2]]); return not (low&(d<1.6)).any()
# ---- what the blocks stand on: whatever somebody had: cork, lino, felt, slate, cardboard
BX=[(X0,-217),(-203,-107),(-93,-14),(14,55.5),(68.5,123),(137,205),(219,X1)]; BY=[(-76,Y1),(-172,-92),(-256,-189),(-323,-271)]
PL={(1,0):'cardp',(2,0):'ply',(3,0):'cork',(4,0):'slate',(5,0):'lino',(1,1):'cork',(2,1):'ply',(3,1):'feltg',(4,1):'cardp',(5,1):'slate',(1,2):'slate',(2,2):None,(3,2):'cork',(4,2):'lino',(5,2):'feltg',(1,3):'cardp',(2,3):'slate',(3,3):'ply',(4,3):'cork',(5,3):'lino',(0,0):'ply',(0,1):'cork',(0,2):'cork',(0,3):'cork',(6,0):'ply',(6,1):'cardp',(6,2):'cardp',(6,3):'cork'}
KP=.45
def plate(x0,x1,y0,y1,m,h=KP,ch=9.):      # a slab with its corners cut, and a slope round it for the wheels
    P=[(x0+ch,y0),(x1-ch,y0),(x1,y0+ch),(x1,y1-ch),(x1-ch,y1),(x0+ch,y1),(x0,y1-ch),(x0,y0+ch)] if ch else [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; n=len(P); cx,cy=(x0+x1)/2,(y0+y1)/2; g=lambda p,o:(p[0]+o*np.sign(p[0]-cx),p[1]+o*np.sign(p[1]-cy))
    v=[(*g(p,0),0) for p in P]+[(*g(p,-.25),h-.06) for p in P]+[(*g(p,-.45),h) for p in P]; f=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[(i+n,(i+1)%n+n,(i+1)%n+2*n,i+2*n) for i in range(n)]+[tuple(range(2*n,3*n))]; s.add(mesh('pl',v,f,None,False),m,None,'floor')
    v=[(*g(p,2.4),.0) for p in P]+[(*g(p,-.4),h) for p in P]; T=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[tuple(range(n,2*n))]; s.add(mesh('ps',v,T,None,False),None,MATS[m].get('surf','wood'),'phys')
for (i,j),m in PL.items():
    if m: a,b=BX[i]; c,d=BY[j]; plate(a+(0 if i else 1),b-(0 if i<6 else 1),c,d,m,ch=9. if 0<i<6 and j else 4. if j else 0)
ZP=KP
# ---- the market place: a chess board with one square that is not there any more
CX_,CY_=-53.5,-216.; q=8.
for i in range(8):
    for j in range(6): s.box((CX_+(i-3.5)*q,CY_+(j-2.5)*q,.17),(q-.06,q-.06,.3),'chk0' if (i+j)%2 else 'chk1',None,.04,lm='near')
s.box((CX_,CY_,.0),(8*q+4,6*q+4,.32),'walnut',None,.1,lm='near'); s.add(mesh('sk',[(CX_+a*(4*q+4),CY_+b*(3*q+4),0) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]+[(CX_+a*(4*q),CY_+b*(3*q),.3) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]+[(4,5,6,7)],None,False),None,'wood','phys')
# the umbrella over it, big enough for everybody: ribs, eight pieces of cloth, a handle one drives round
UX,UY=-66,-216; UR,UH=27.,25.
s.cyl((UX,UY,UH/2+1),.75,UH+4,'walnut','Z','prop',12,.1); s.cyl((UX,UY,.9),4.,1.8,'cv5','Z','prop',20,.5); s.lathe((UX,UY,UH+2.6),[(.5,0),(.5,1.6),(0,3.2)],'brass',None,12)
for k in range(8):
    a0,a1=k*math.pi/4,(k+1)*math.pi/4; n=7; m_=7; uu=np.linspace(0,1,n); G=[]
    for u in uu: G.append([(UX+UR*u*math.cos(a0+(a1-a0)*t)*(1-.10*math.sin(math.pi*t)*u),UY+UR*u*math.sin(a0+(a1-a0)*t)*(1-.10*math.sin(math.pi*t)*u),UH+2.8-9.5*u**1.9-.9*math.sin(math.pi*t)*u) for t in np.linspace(0,1,m_)])
    v,f=grid(np.array(G)); 
    for e in(0,1): o=mesh('um',[(p[0],p[1],p[2]-.12*e) for p in v],[g[::-1] if e else g for g in f],None,True); s.add(o,'awnr' if k%2 else 'awnw',None)
    s.tube([(UX+UR*u*math.cos(a0),UY+UR*u*math.sin(a0),UH+2.5-9.5*u**1.9) for u in uu],.16,'iron',res=5); p=(UX+UR*.93*math.cos(a0),UY+UR*.93*math.sin(a0),UH-8.2); ball(s,p,.55,('bulbw','bulbr','bulbg','bulbb')[k%4],n=8,lm='none'); hl((p[0],p[1],p[2]-1.4),150,(1.,.62,.32)); glo(p,('#ffc070','#ff6a4a','#8fe09a','#7ab8ff')[k%4],1.1,.8)
# stalls under it: matchbox drawers on corks, awnings of cloth, and what they sell
def stall(x,y,rz,m,k):
    F=Fr(x,y,rz,.3); F.box(0,0,1.6,(2.6,6.4,.3),'woody',None,.05); s.box(F(0,0,.85),(2.4,6.2,1.6),'cardp','prop',.1,(0,0,rz)); [s.cyl(F(a,b,2.9),.16,5.8,'stick','Z',None,8,0) for a in(1.3,-1.3) for b in(3.1,-3.1)]
    for i in range(5): F.box(.2,(i-2)*1.35,5.75,(3.8,1.35,.12),m if i%2 else 'awnw',None,0,(0,.25,0))
    for i in range(6): c=F(r.uniform(-.7,.9),-2.6+i*1.05,2.1); ball(s,c,r.uniform(.34,.5),k[i%len(k)],n=9)
    ball(s,F(0,0,5.2),.24,'bulbw',n=8,lm='none'); hl(F(.6,0,4.7),90,r_=.3)
for x,y,rz,m,k in((-40,-200,-math.pi/2,'awnr',('pinr','cv3')),(-52,-200,-math.pi/2,'awnb',('cv2','duck')),(-38,-232,math.pi/2,'awny',('crockw','cv6')),(-50,-232,math.pi/2,'awnr',('steel','brass')),(-85,-206,0,'awnb',('threadr','threadb','threadg'))): stall(x,y,rz,m,k)
# the monument: a key nobody knows the lock of
KX,KY=-30,-216; s.lathe((KX,KY,0),[(0,0),(4,0),(4,.8),(3.2,1.1),(3.,2.6),(3.4,2.9),(3.4,3.5),(0,3.5)],'crockw','prop',28); s.cyl((KX,KY,11),.55,15,'brass','Z',None,14,.1); s.tube([(KX,KY+2.6*math.cos(t),21+2.6*math.sin(t)) for t in np.linspace(0,2*np.pi,22,endpoint=False)],.62,'brass',True,None,8); [s.box((KX,KY+1.7,c),(.8,2.6,w),'brass',None,.1) for c,w in((6,1.8),(9,1.2))]; s.lathe((KX,KY,17.4),[(.5,-.5),(1.,0),(.5,.5)],'brass',None,14)
# ---- rails: spoons' handles and sticks from ice lollies, flush with the floor
RL=[(0,y) for y in np.arange(0,-235,-6.)]+[(-30+30*math.cos(t),-234-30*math.sin(t)) for t in np.linspace(0,math.pi/2,12)]+[(x,-264) for x in np.arange(-36,-84,-6.)]
def off(P,d):
    P=np.array(P,float); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1,keepdims=True); return [(p[0]-t[1]*d,p[1]+t[0]*d) for p,t in zip(P,T_)]
for d in(3.,-3.): strip(s,off(RL,d),.7,'rail',.10,'near')
L_=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(RL,RL[1:])])]
for u in np.arange(1.5,L_[-1],3.4): x=np.interp(u,L_,[p[0] for p in RL]); y=np.interp(u,L_,[p[1] for p in RL]); x2=np.interp(u+1,L_,[p[0] for p in RL]); y2=np.interp(u+1,L_,[p[1] for p in RL]); s.box((x,y,.02),(1.5,8.6,.09),'stick',None,0,(0,0,math.atan2(y2-y,x2-x)))
s.meta['rail']=[[round(p[0],2),round(-p[1],2)] for p in RL]
# ---- the station: a platform made of a ruler, an alarm clock on two trunks, the board on which nothing goes
s.box((-16.5,-132,.65),(8,62,1.3),'ply','wood',.15); s.box((-12.7,-132,1.22),(.8,62,.25),'cv3',None,.05); s.add(mesh('rp',[(-20.4,-163,1.3),(-20.4,-101,1.3),(-25,-101,.4),(-25,-163,.4)],[(0,1,2,3)],None,False),'ply','wood'); [s.add(mesh('re',[(-20.4,y,1.3),(-12.6,y,1.3),(-12.6,y+e*5,.02),(-20.4,y+e*5,.02)],[(0,1,2,3) if e<0 else (3,2,1,0)],None,False),'ply','wood') for y,e in((-101,1),(-163,-1))]
for y,e in((-101,1),(-163,-1)):      # the sides of the ways up
    for x in(-20.4,-12.6): s.add(mesh('sd',[(x,y,0),(x,y,1.3),(x,y+e*5,0)],[(0,1,2),(2,1,0)],None,False),'ply',None)
    s.add(mesh('sc',[(-20.4,y,1.3),(-20.4,y+e*5,.02),(-25,y,.4)],[(0,1,2),(2,1,0)],None,False),'ply','wood')
SF=Fr(-38,-131,0,ZP); case(-38,-131,0,34,19,11,'leath3',ZP,True,True); case(-39,-131,0,27,16,9,'leath',ZP+11.05,True); F=Fr(-39,-131,0,ZP+20.1)
CZ=ZP+20.1+9.5; s.cyl((-39,-131,CZ),8.6,6.,'cv0','X','prop',40,.6); o=s.cyl((-35.8,-131,CZ),7.7,.3,'crockw','X',None,40,0); quad(s,[(-35.55,-131-7.3,CZ-7.3),(-35.55,-131+7.3,CZ-7.3),(-35.55,-131+7.3,CZ+7.3),(-35.55,-131-7.3,CZ+7.3)],'twg','near',A['face']) if False else None
n=40; V_=[(-35.6,-131,CZ)]+[(-35.6,-131+7.3*math.cos(t),CZ+7.3*math.sin(t)) for t in np.linspace(0,2*np.pi,n,endpoint=False)]; o=mesh('face',V_,[(0,i+1,(i+1)%n+1) for i in range(n)],None,False); uv=o.data.uv_layers.new(name='uv0'); R_=A['face']
for li,l in enumerate(o.data.loops): v=V_[l.vertex_index]; uv.data[li].uv=(R_[0]+(.5+(v[1]+131)/14.9)*R_[2],R_[1]+(.5+(v[2]-CZ)/14.9)*R_[3])
s.add(o,'twg',None); s.tube([(-35.5,-131+7.9*math.cos(t),CZ+7.9*math.sin(t)) for t in np.linspace(0,2*np.pi,36,endpoint=False)],.55,'brass',True,None,8)
for e in(1,-1): s.lathe((-39,-131+e*5.4,CZ+8.6),[(3.4,0),(3.1,1.8),(1.6,3.2),(0,3.6)],'brass',None,22); s.cyl((-39,-131+e*4.6,CZ+7.4),.4,3,'iron','Z',None,8,0); s.box((-39,-131+e*5,CZ-9),(1.4,1.4,3),'brass',None,.3,(e*.5,0,0))
s.tube([(-39,-133.4,CZ+9),(-39,-133,CZ+14),(-39,-129,CZ+14),(-39,-128.6,CZ+9)],.4,'iron',res=6); s.meta['clock']=[-35.3,round(CZ,2),131.]
s.artbox((-24.6,-131,9.6),(.7,14,6.8),{'+x':A['board'],'-x':A['board']},'chk0',None,(0,0,0),.08,gloss='twg'); [s.cyl((-24.6,-131+e*6,5.),.3,9,'iron','Z','prop',8,0) for e in(1,-1)]
for y in(-108,-120,-142,-154): s.cyl((-22.6,y,6),.3,11,'iron','Z','prop',8,0)
s.box((-18.4,-131,11.9),(11,54,.5),'cv2',None,.1); [s.box((-13.2,y,11.2),(.3,5.4,1.2),'awnw' if i%2 else 'awnr',None,0) for i,y in enumerate(np.arange(-155.3,-104,5.4))]
for y in(-112,-126,-138,-150): ball(s,(-17,y,11.1),.42,'bulbw',n=8,lm='none'); hl((-17,y,10.2),230); glo((-17,y,11),'#ffc070',.8,.8)
s.artbox((-13.6,-101.6,9.6),(.3,4.4,4.4),{'+x':A['g_train'],'-x':A['g_train']},'iron',None,(0,0,math.pi/2),0,gloss='twg')
for y in(-114,-146): F=Fr(-19.4,y,0,1.3); F.box(0,0,1.,(1.6,6,.3),'woody','prop',.05); [F.box(0,b,.45,(1.3,.4,.9),'iron',None,0) for b in(-2.4,2.4)]; F.box(-.8,0,1.9,(.25,6,1.),'woody',None,.05,(0,-.15,0))
# ---- the power house at the end of the line: a big biscuit tin on its side would be too small, so it is a crate with the tin on top, a bicycle's dynamo and two rollers in it, and the largest bulb anybody ever found on its roof
PX,PY=-67.,-264.; PW,PD,PH=24.,36.,17.
for y in(PY-PW/2+.6,PY+PW/2-.6): s.box((PX,y,PH/2),(PD-2.42,1.2,PH),'boardr','prop',.1); [s.box((PX+a,y+(.8 if y>PY else -.8),PH/2),(1.6,.5,PH),'ply',None,.05) for a in(-16,-5.4,5.4,16)]
s.box((PX-PD/2+.6,PY,PH/2),(1.2,PW,PH),'boardr','prop',.1); s.box((PX,PY,PH+.5),(PD+3,PW+3,1.),'ply','wood',.2)
for e in(1,-1): s.box((PX+PD/2-.6,PY+e*9.7,PH/2-1.65),(1.2,4.6,PH-3.3),'boardr','prop',.1)
s.box((PX+PD/2-.6,PY,PH-1.6),(1.2,PW,3.4),'boardr',None,.1); s.artbox((PX+PD/2+1.,PY,PH+4.6),(.4,7,7),{'+x':A['g_bolt'],'-x':A['g_bolt']},'iron',None,(0,0,0),0,gloss='twg')
s.artbox((PX-4,PY,PH+5.),(14,20,8),{'+x':A['bis0'],'-x':A['bis0'],'+y':A['bis0'],'-y':A['bis0']},'cv1','prop',(0,0,0),.4,gloss='twg'); s.box((PX-4,PY,PH+9.3),(14.6,20.6,1.4),'cv1',None,.4)
s.cyl((PX-4,PY,PH+12),2.6,4,'brass','Z',None,20,.2); s.lathe((PX-4,PY,PH+14),[(2.4,0),(2.7,1.),(5.,5.4),(5.6,8.4),(5.,11.4),(3.,13.4),(0,14)],'beacon',None,28,'none'); hl((PX-4,PY,PH+32),5200,(1.,.86,.62),4.); hl((PX+14,PY,PH+22),2600,(1.,.86,.62),3.); glo((PX-4,PY,PH+22),'#ffe6b0',12,1.); s.meta['beacon']=[PX-4,PH+22,-PY]
for e in(1,-1): s.cyl((PX+3+e*3.2,PY,.55),.9,9,'steel','Y',None,18,.1)
s.cyl((PX-9,PY-8,3),2.2,4.4,'zinc','X','prop',20,.2); s.cyl((PX-6,PY-8,3),.7,1.8,'steel','X',None,14,.1); hl((PX-3,PY+4,PH-3),420); ball(s,(PX-3,PY+4,PH-2),.6,'bulbw',n=8,lm='none')
[s.tube([(PX-9,PY-8,5),(PX-12,PY-10,9),(PX-13,PY-6,PH)],.3,'cv0',res=6)]
# ---- the radio is the concert hall, with a horn beside it
F=Fr(-83,-242,math.pi/2,0); RX,RYY=-84,-180
def radio(x,y,rz):
    F=Fr(x,y,rz,ZP); s.artbox(F(0,0,8),(11,25,15),{'+x':A['radio']},'walnut','prop',(0,0,rz),.8,gloss='tw'); [s.box(F(a,b,.3),(2,2,.8),'chk0',None,.2,(0,0,rz)) for a in(4,-4) for b in(10,-10)]; F.box(6.8,-5.6,1.,(5.4,15,1.6),'ply',None,.1); s.tube([F(-3,9,15),F(-3,11,26),F(-3,12.4,34)],[.35,.25,.15],'steel',res=6); ball(s,F(-3,12.5,34.3),.5,'bulbr',n=8,lm='none'); glo(F(-3,12.5,34.3),'#ff5a3a',1.2,1.); hl(F(9,-5.6,9),260); hl(F(8,7,10),160); return F
def horn(x,y,rz,z=0):
    F=Fr(x,y,rz,z); s.box(F(0,0,3.4),(13,13,6.8),'walnut','prop',.5,(0,0,rz)); s.cyl(F(.5,0,7.2),5.2,.7,'chk0','Z',None,32,.1); C=[F(-5,0,7),F(-6.6,0,13),F(-4.4,0,18.4),F(1,0,21),F(7,0,22.6)]; s.tube(C[:4],[.7,.9,1.4,2.2],'brass',res=12); P=[]
    for u,R_ in((0,2.2),(.3,3.4),(.6,5.6),(.85,8.6),(1,11.)): c=np.array(C[3])*(1-u)+np.array(C[4])*u; P.append([(c[0]-F.s*R_*math.cos(t)*(1+.05*math.cos(8*t)),c[1]+F.c*R_*math.cos(t)*(1+.05*math.cos(8*t)),c[2]+R_*math.sin(t)*(1+.05*math.cos(8*t))) for t in np.linspace(0,2*np.pi,48,endpoint=False)])
    v,f=grid(np.array(P),True)
    for e in(0,1): o=mesh('hn',v,[g[::-1] if e else g for g in f],None,True); o.data.transform(Matrix.Translation((.06*e*F.c,.06*e*F.s,0))); s.add(o,'brass',None)
# ---- the wheel's legs (the wheel itself turns, src/open/town/wheel.js): four pencils, and a kiosk
WX,WY,WZ,WR=172.,-226.,24.,19.
for y in(WY-5.2,WY+5.2):
    for e in(1,-1): s.tube([(WX+e*13,y+(y-WY)*.5,ZP),(WX,y,WZ+1)],.95,'cv3' if e>0 else 'cv0',col='prop',res=6)
    s.box((WX,y,WZ),(3,1.4,3),'iron',None,.3)
s.meta['wheel']=[WX,WZ,-WY,WR]
F=Fr(150,-214,0,ZP); 
# ---- lamps along the streets: a fork bent over, a bottle top, a bulb
LP=[]
def lamp(x,y,rz,h=11.5,z=ZP):
    F=Fr(x,y,rz,z); s.tube([F(0,0,-.2),F(0,0,h*.75),F(.5,0,h*.93),F(1.7,0,h),F(2.9,0,h-.5)],[.3,.26,.24,.22,.2],'iron',col=None,res=7); s.cyl(F(0,0,h*.35),.42,h*.7,None,'Z','prop',8,0,lm='phys'); s.cyl(F(0,0,.3),.8,.7,'iron','Z',None,12,.1); p=F(2.9,0,h-1.6); s.lathe(F(2.9,0,h-1.4),[(1.5,-.2),(1.45,.2),(.5,.85),(0,.9)],r.choice(('cv0','cv1','cv2','cv3')),None,14); ball(s,p,.52,'bulbw',n=9,lm='none'); hl((p[0],p[1],p[2]-.9),620); glo(p,'#ffbe6a',1.1,.9); LP.append(p)
SX=[(x,w) for x,w in VS]
for y0,y1 in((-160,-104),(-244,-200),(-312,-282)):
    for i,(x,w) in enumerate(SX):
        for k,e in enumerate((1,-1)):
            y=y0+(y1-y0)*(.25 if k else .75); px=x+e*(w/2+1.5)
            if i==2 and e<0 and y>-256 or i==0 and e<0 and y<-300: continue
            if clear(px,y,.2,8): lamp(px,y,math.pi if e>0 else 0)
for x0,x1 in((-190,-122),(-84,-24),(74,118),(146,196)):
    for (y,w) in HS[:3]:
        for k,e in enumerate((1,-1)):
            x=x0+(x1-x0)*(.3 if k else .7); py=y+e*(w/2+1.5)
            if y==-264 and x0==-84 or y==-180 and x0==-84 and e<0: continue
            if clear(x,py,.2,8): lamp(x,py,-e*math.pi/2)
for x in(-70,-40,10,45,80,115,150): lamp(x,-356.2,math.pi/2,z=0)
# ---- strings of bulbs over the avenue, hung a little at a time
def fairy(a,b,sag,n):
    P=[tuple(np.array(a)*(1-t)+np.array(b)*t-np.array((0,0,sag*4*t*(1-t)))) for t in np.linspace(0,1,n+1)]; s.tube(P,.08,'iron',res=4)
    for i,p in enumerate(P[1:-1]): q=(p[0],p[1],p[2]-.45); k=i%5; ball(s,q,.34,('bulbw','bulbr','bulby','bulbg','bulbb')[k],n=7,lm='none'); glo(q,('#ffc880','#ff6a4a','#ffc83a','#8fe09a','#7ab8ff')[k],.6,.7)
    m=P[n//2]; hl((m[0],m[1],m[2]-1.2),320,(1.,.66,.38))
for y in(-60,-96,-150,-196,-236): fairy((-14.5,y,17),(15,y+2,18),3.2,11) if y!=-150 else fairy((-13,y,14),(15,y,18),2.6,11)
fairy((-30,-216,22),(15,-206,18),4,14); fairy((55,-60,16),(69,-62,16),2,6); fairy((55,-150,17),(69,-146,16),2,6); fairy((123,-222,16),(137,-222,16),2,6); fairy((-107,-140,14),(-93,-142,14),2,6); fairy((123,-296,15),(137,-298,15),2,6)
# ---- the blocks
OCC=[(-96,-10,-260,-186),(-50,-10,-172,-92),(-92,-40,-290,-240),(147,197,-242,-210),(-206,-158,-368,-316),(-193,-171,-78,-40),(213,242,-159,-141),(-204,-174,-129,-109),(-24,-9,-321,-273)]    # taken: market, station, power house, wheel, the box at the end of the quay, the ground before the three that are shut and before the notices
def put_(x,y,w,d,rz,h=14):
    c,q=abs(math.cos(rz)),abs(math.sin(rz)); a,b=(d*c+w*q)/2,(d*q+w*c)/2
    if any(x+a>o[0] and x-a<o[1] and y+b>o[2] and y-b<o[3] for o in OCC): return False
    if not all(clear(x+i*a,y+j*b,.4,h) for i in(-1,-.5,0,.5,1) for j in(-1,-.5,0,.5,1)): return False
    OCC.append((x-a+.05,x+a-.05,y-b+.05,y+b-.05)); return True
def big(f,x,y,w,d,rz,/,*a,top=14,**k):
    if put_(x,y,w,d,rz,top): f(x,y,rz,*a,**k); return True
    print('no room for',f.__name__,x,y); return False
H=math.pi/2
# first the ones everybody knows
big(lambda x,y,rz:radio(x,y,rz),-84,-170+4,26,14,-H) if False else None
big(radio,48,-216,25,17,math.pi); big(lambda x,y,rz:horn(x,y,rz,ZP),30,-240,13,13,math.pi*.75)
big(teapot,108,-104,17,17,H,z=ZP); big(boot,26,-108,15,9,0); big(boot,150,-160,14,9,-H,1.05); big(birdh,84,-222,8,8,H); big(birdh,-182,-104,8,8,-H,24.)
big(crate,-182,-140,21,18,0,z=ZP,h=20.); big(crate,96,-138,24,20,math.pi,24.,20.,22.,z=ZP); big(crate,30,-292,22,18,math.pi,z=ZP); big(crate,182,-128,24,20,math.pi,24.,20.,30.,z=ZP)
big(stack,30,-62,27,17,-H,3,ZP); big(stack,-60,-58,27,17,-H,2,ZP); big(stack,100,-58,27,17,-H,3,ZP); big(stack,178,-60,27,17,-H,2,ZP); big(stack,98,-240,27,17,H,3,ZP); big(stack,176,-296,27,17,math.pi,2,ZP)
def pig(x,y,rz,q=1.3,z=ZP):
    F=Fr(x,y,rz,z); ball(s,F(0,0,5*q),4.2*q,'pig',(1.3,1,1),None,26); ball(s,F(5.2*q,0,5.8*q),2.4*q,'pig',(1,1,1),None,18); s.cyl(F(7.4*q,0,5.6*q),1.1*q,1.4*q,'pig','X' if abs(F.s)<.5 else 'Y',None,18,.2); [s.cyl(F(a*q,b*q,1.2*q),.9*q,2.6*q,'pig','Z',None,14,.2) for a in(2.8,-2.8) for b in(2.1,-2.1)]; [s.lathe(F(5*q,b*q,7.4*q),[(.9*q,0),(0,1.9*q)],'pig',None,8) for b in(1.3,-1.3)]; s.box(F(0,0,9.2*q),(3.*q,.5,.3),'chk0',None,0,(0,0,rz)); s.box(F(.8*q,0,5*q),(13*q,7*q,9.6*q),None,'prop',0,(0,0,rz),'phys'); E=Fr(*F(0,0)[:2],rz+H,z); door(E,3.9*q,-.4*q,1.*q,2,3.6); [win(E,3.95*q,b*q,5.8*q,1.6,2) for b in(2.6,-3)]
big(pig,34,-150,12,18,math.pi/2) or big(pig,34,-140,12,18,math.pi/2)
def lamphouse(x,y,rz,k,m='shadeo'): tin(x,y,rz,k,5.6,9.,ZP,False); shade(x,y,rz,ZP+9.6,1.,m)
big(lamphouse,150,-104,16,16,H,'tin1'); big(lamphouse,-120,-152,16,16,-H,'tin0','shader',top=24); big(lamphouse,86,-290,16,16,H,'tin3','shader'); big(lamphouse,-118,-206,16,16,H,'tin2',top=24)
def barrel(x,y,rz,R_=11.,h=34.): F=Fr(x,y,rz,ZP); s.lathe((x,y,ZP),[(R_*.82,0),(R_*.95,h*.25),(R_,h*.5),(R_*.95,h*.75),(R_*.82,h),(R_*.76,h),(R_*.76,h-1.),(0,h-1.)],'beam','prop',30); [s.lathe((x,y,ZP),[(R_*q+.05,h*c-.7),(R_*q+.22,h*c),(R_*q+.05,h*c+.7)],'iron',None,30) for q,c in((.87,.08),(.955,.27),(.955,.73),(.87,.92))]; door(F,R_*.86,0,0,3,4.8); [win(Fr(x,y,rz+t,ZP),R_*q,0,h*c,2,2.6) for c,q in((.33,.965),(.5,.995),(.67,.965)) for t in(0,.5,-.5,1.1,-1.1,2.2,-2.2)]
big(barrel,40,-314,23,23,0,h=36) or big(barrel,38,-312,20,20,0,9.6,30.); big(barrel,-230,-100,20,20,0,9.6,30.); big(barrel,232,-120,18,18,math.pi,8.6,28.)
# then row after row along the pavements, whatever fits
def row(ax,a0,a1,at_,face,z=ZP):
    a=a0
    while a<a1-6:
        ks=[k for k in KINDS if k[1]<=a1-a+.6]
        if not ks: break
        f,w,d=r.choice(ks+[k for k in ks if k[0] in(carton,tin,books)]); rz={(1,'x'):H,(-1,'x'):-H,(1,'y'):0,(-1,'y'):math.pi}[(face,ax)]; c=a+w/2; b=at_-face*(d/2+3.0); x,y=(c,b) if ax=='x' else (b,c)
        if put_(x,y,w,d,rz,16):
            kw=dict(z=z) if f not in(bucket,spool) else {}
            if f is shoes: f(x,y,rz,r.randint(1,3),**kw)
            elif f is spool: f(x,y,rz,r.choice(('threadr','threadb','threadg')),r.uniform(.95,1.25))
            elif f is tin: f(x,y,rz,None,r.uniform(4.3,5.2),r.uniform(9,14),**kw)
            elif f is carton: f(x,y,rz,None,r.uniform(1.1,1.35),**kw)
            else: f(x,y,rz,**kw)
            a+=w+r.uniform(.6,2.2)
        else: a+=3
for i in range(1,6):
    for j in range(4):
        (x0,x1),(y0,y1)=BX[i],BY[j]; row('x',x0+4,x1-4,y0,-1)
        if j: row('x',x0+4,x1-4,y1,1); row('y',y0+12,y1-12,x0,-1); row('y',y0+12,y1-12,x1,1)
for j in range(1,4): row('y',BY[j][0],BY[j][1],BX[0][1],1); row('y',BY[j][0],BY[j][1],BX[6][0],-1)
row('x',-236,-218,BY[0][0],-1); row('x',220,236,BY[0][0],-1)
# what stands behind the houses: more of everything, taller
for i in range(1,6):
    for j in range(1,4):
        (x0,x1),(y0,y1)=BX[i],BY[j]
        for _ in range(26): 
            x,y=r.uniform(x0+12,x1-12),r.uniform(y0+12,y1-12); k=r.randint(0,4); hh=20
            if k==0 and put_(x,y,16,14,0,18): crate(x,y,0,15.,13.,r.uniform(14,22),ZP,False)
            elif k==1 and put_(x,y,10,10,0,18): tin(x,y,r.choice((0,H,-H,math.pi)),None,4.6,r.uniform(14,19),ZP)
            elif k==2 and put_(x,y,27,17,0,18): stack(x,y,r.choice((0,math.pi)) ,2,ZP)
            elif k==3 and put_(x,y,9,9,0,18): carton(x,y,r.choice((0,H,-H,math.pi)),None,1.5,ZP)
            elif k==4 and put_(x,y,9,9,0,22): spool(x,y,0,'threadb',1.05); 
# ---- the trunk on whose lid the road over the roofs has a landing: one can stop there, look at the town, and a pigeon does
TX0,TX1,TY0,TY1=-196.,-160.,-250.,-214.; TZ=26.05; s.box(((TX0+TX1)/2,(TY0+TY1)/2,TZ/2-.4),(TX1-TX0,TY1-TY0,TZ-.8),'leath2','prop',.6); s.box(((TX0+TX1)/2,(TY0+TY1)/2,TZ-.4),(TX1-TX0+.6,TY1-TY0+.6,.8),'ply','wood',.12)
for x in(TX0+6,(TX0+TX1)/2,TX1-6): s.box((x,(TY0+TY1)/2,TZ/2),(2.6,TY1-TY0+1,TZ-1),'woody',None,.15)
for y in(TY0+4,TY1-4): s.box(((TX0+TX1)/2,y,TZ/2),(TX1-TX0+1,2.4,TZ-1.2),'woody',None,.15)
for (a,b),(c,d) in((((TX0,TY0),(TX0,TY1))),(((TX0,TY1),(TX1-3,TY1))),(((TX0,TY0),(TX1-3,TY0)))): s.box(((a+c)/2,(b+d)/2,TZ+1.),(abs(c-a)+.8,abs(d-b)+.8,2.),'cv6','prop',.2)      # rulers, so that nobody backs off the edge
E_=Fr(TX1,-232,0); [win(E_,.4,b,c,2.6,3.) for b in(-12,-6,6,12) for c in(8,16)]; door(E_,.45,0,0,3,4.8); W_=Fr(TX0,-232,math.pi); [win(W_,.4,b,c,2.6,3.) for b in(-12,-4,4,12) for c in(8,16)]; ball(s,(-178,-218,TZ+6),.5,'bulbw',n=8,lm='none'); s.cyl((-178,-216.6,TZ+4),.25,8,'iron','Z','prop',8,0); hl((-178,-219,TZ+5.4),420); glo((-178,-218,TZ+6),'#ffbe6a',1.1,.9)
# ---- a cardboard box at the end of the quay. Its mouth looks up the street, somebody has cut a small door in its back
BX0,BX1,BY0,BY1,BH=-201.,-163.,-356.,-324.,22.; bt=.7
s.box(((BX0+BX1)/2,BY0,BH/2),(BX1-BX0,bt,BH),'card','prop',.05); s.box(((BX0+BX1)/2,BY1,BH/2),(BX1-BX0,bt,BH),'card','prop',.05); s.box(((BX0+BX1)/2,(BY0+BY1)/2,BH),(BX1-BX0+.9,BY1-BY0+bt+.1,bt),'card','prop',.05); MH=5.2
for a,b in((BY0,-340-MH),(-340+MH,BY1)): s.box((BX0,(a+b)/2,BH/2),(bt,b-a,BH),'card','prop',.05)
s.box((BX0,-340,(BH+8.5)/2),(bt,2*MH,BH-8.5),'card','prop',.05); s.box((BX0-4,-340-MH-3.6,4.2),(bt,9.6,8.2),'card','prop',.05,(0,0,1.0))
for y,e in((BY0,-1),(BY1,1)): s.box((BX1+4.4,y+e*4.4,BH/2),(12.6,bt,BH-.6),'card',None,.05,(0,0,e*.78)) if e<0 and False else None
s.box((BX1+6,(BY0+BY1)/2,BH+3.4),(13.5,BY1-BY0,bt),'card',None,.05,(0,-.55,0)); s.artbox((-182,BY1+.5,11),(.1,14,14),{'+x':A['cra0']},'card',None,(0,0,H),0,gloss='tw'); s.artbox((-182,-340,BH+.45),(20,20,.1),{'+z':A['cra0']},'card',None,(0,0,0),0,gloss='tw'); s.sheet(*np.meshgrid(np.linspace(BX0+1,BX1-1,5),np.linspace(BY0+1,BY1-1,5),indexing='ij'),np.full((5,5),.08),'card',None,'near')
hl((-180,-331,19.5),330); hl((-160,-340,14),200); s.meta['box']=[BX0,BX1,-BY1,-BY0,BH]
# ---- the water behind the quay: rain that has come in through the roof for years
flatp(s,X0,X1,Y0,-357.6,-1.2,'stream','near',None,12); s.box((0,-357.9,.1),(X1-X0,1.4,3.6),'ply','prop',.2); s.box((0,-357.9,2.),(X1-X0,1.9,.3),'cv3',None,.05)
for x,y,a in((-120,-368,.3),(-34,-366,2.8),(28,-370,.2),(92,-366,3.3),(176,-369,.4)): boat(s,x,y,a,.95,-1.15,False); ball(s,(x,y,1.9),.3,'bulby',n=7,lm='none'); hl((x,y,3.4),150); glo((x,y,2.),'#ffc83a',.9,.8)
for x in(-60,0,60,120): s.cyl((x,-356.4,1.7),.7,3.4,'cv0','Z','prop',12,.15)
# ---- the wall with the notices nobody came for
NX,NY=-19.,-297.; s.box((NX,NY,12.5),(1.2,42,22),'cork','prop',.15); [s.box((NX,NY,c),(1.8,43.6,1.4),'woody',None,.2) for c in(1.6,23.8)]; [s.box((NX,NY+e*21.6,12.4),(1.9,1.4,24),'woody','prop',.2) for e in(1,-1)]
for k in range(8): b,c=-16.5+k%4*11+r.uniform(-.8,.8),17.6 if k<4 else 9.4; c+=r.uniform(-.5,.5); s.artbox((NX+.72+.03*(k%3),NY+b,c),(.08,5.4,7.5),{'+x':A['old%d'%k]},'pages',None,(r.uniform(-.09,.09),0,0),0,gloss='tw'); ball(s,(NX+.95,NY+b,c+3.2),.3,'pinr',n=7)
s.meta['notes']=[[round(NX+.85,2),7.6,round(-(NY-11+k*11),2)] for k in range(3)]
for k in range(9): y=NY-17+k*4.2+r.uniform(-1,1); x=NX+3.4+r.uniform(0,2.4); s.cyl((x,y,KP+.45),.62,.9,'zinc','Z',None,12,.05); ball(s,(x,y,KP+1.2),.2,'bulby',(1,1,1.8),n=7,lm='none'); glo((x,y,KP+1.3),'#ffb040',.55,.9)
[hl((NX+5,NY-12+k*12,2.6),130,(1.,.62,.26)) for k in range(3)]
# ---- three places that are shut. A cupboard with a padlock on its door, a pipe in which it is dark, and a bird house somebody can't get down from
SX_,SY_=-182.,-58.; [s.box((SX_+e*7.1,-47.6,6.6),(1.2,21,13.2),'boardr','prop',.1) for e in(1,-1)]; s.box((SX_,-47.6,13.6),(16.4,22.4,1.),'cv5','prop',.2); s.box((SX_,-58.2,12.6),(15.4,.9,1.4),'boardr',None,.1); ball(s,(SX_,-59.6,12.6),.4,'bulbr',n=8,lm='none'); glo((SX_,-59.6,12.6),'#ff5a3a',.9,.8); hl((SX_,-61,11.6),130,(1.,.4,.25))
s.meta['cup']=[SX_,58.]
QX,QY,QR=225.,-150.,4.6; a=np.linspace(-math.pi/2,1.5*math.pi,26,endpoint=False); G=np.array([[(x,QY+QR*math.cos(t),KP+QR*.98+QR*math.sin(t)) for t in a] for x in np.linspace(QX,X1,5)]); v,f=grid(G,True)
for e in(0,1): o=mesh('pp',[(p[0],QY+(p[1]-QY)*(1+.09*e),KP+QR*.98+(p[2]-KP-QR*.98)*(1+.09*e)) for p in v],[g if e else g[::-1] for g in f],None,True); b=bmesh.new(); b.from_mesh(o.data); c0=Vector((QX+8,QY,KP+QR)); [fc.normal_flip() for fc in b.faces if (fc.normal.dot(fc.calc_center_median()-Vector((fc.calc_center_median().x,QY,KP+QR*.98)))<0)==bool(e)]; b.to_mesh(o.data); b.free(); s.add(o,'clayp','prop' if e else None)
s.tube([(QX,QY+(QR+.3)*math.cos(t),KP+QR*.98+(QR+.3)*math.sin(t)) for t in a],.75,'clayp',True,None,8); s.cyl((QX+9,QY,KP+QR),QR,.4,'black','X','prop',22,0); s.meta['pipe']=[QX,150.]
s.meta['high']=[-182.,32.6+4,104.]
# ---- along the walls: things of the people, far too big for anybody here
for x,z0,z1 in((-232,0,128),):
    for e in(1,-1): s.box((x+4,-200+e*9,64),(3,2.4,132),'beam',None,.3,(0,.09,0))
    [s.cyl((x+4+.09*(z-64),-200,z),1.,18,'beam','Y',None,10,.1) for z in range(12,126,13)]
s.cyl((236,-60,62),1.5,124,'woody','Z','prop',14,.2,rot=(0,0,0)); s.box((236,-60,7),(4,26,9),'cv2','prop',.6); [s.box((236,-60+u,2.),(3.4,1.2,4.),'rope',None,.1) for u in np.arange(-12,13,1.5)]      # a broom
s.lathe((-226,-296,0),[(0,0),(11,0),(14.5,30),(14.8,31),(13.6,31),(10.4,1.5),(0,1.5)],'zinc','prop',30)
for k,(y,h) in enumerate(((-232,40),(-272,54),(-316,36))): s.box((234,y,h/2),(14,34,h),('woody','leath','ply')[k],'prop',.6); [s.box((226.6,y+u,h/2),(.6,3,h),'beam',None,.1) for u in(-14,14)]; F=Fr(227,y,math.pi); [win(F,.35,b,c,2.6,3.2) for b in(-9,-3,3,9) for c in np.arange(6,h-3,8)]; door(F,.4,-6 if k else 6,0,3,4.8)
s.box((70,-368,3) if False else (0,0,-60),(1,1,1),None,None,0,lm='phys') if False else None
# ---- chalk on the streets: a line down the middle, stripes to cross on
def dash(p,q,w=.55,L=3.4,g=3.4):
    p,q=np.array(p,float),np.array(q,float); n=np.linalg.norm(q-p); d=(q-p)/n; a=math.atan2(d[1],d[0]); [s.box((*(p+d*(u+L/2)),.04),(L,w,.04),'chalk',None,0,(0,0,a),'floor') for u in np.arange(0,n-L,L+g)]
for x,w in VS:
    if w<20: [dash((x,y0),(x,y1)) for y0,y1 in((-96,-168),(-192,-254),(-274,-320))]
for y,w in HS[:3]:
    for (a,wa),(b,wb) in zip(VS,VS[1:]):
        if y==-264 and a==-100: continue
        dash((a+wa/2+4,y),(b-wb/2-4,y))
def zebra(x,y,ax,w): [s.box((x+(u if ax=='x' else 0),y+(u if ax=='y' else 0),.045),(1.3,5.6,.04) if ax=='x' else (5.6,1.3,.04),'chalk',None,0,(0,0,0),'floor') for u in np.arange(-w/2+1.4,w/2-1,2.7) if ax=='y' or min(math.dist((x+u,y+c),(p[0]*(1-t)+q[0]*t,p[1]*(1-t)+q[1]*t)) for p,q in zip(RL,RL[1:]) for t in(0,.5) for c in(-2.8,0,2.8))>5.1]
for y in(-98,-166,-196,-250): zebra(21.5 if False else 0,y,'x',26)
for x in(-116,-84,78,114,146): zebra(x,-180,'y',16)
print('LAMPS',len(s.hall),'GLOWS',len(s.glows),'THINGS',len(OCC))
s.supports(22,('card',),('blocks','books'),2.2,avoid=lambda x,y:any(o[0]-1<x<o[1]+1 and o[2]-1<y<o[3]+1 for o in OCC) or abs(y+180)<11 or abs(y+264)<8.5 or abs(x+100)<8.5 or y<-346)
# loose things for the wheels
for k,x,y in(('cork',-120,-70),('marble',74,-350),('can',-226,-262),('duck',214,-68),('crayon',30,-196),('ball',-226,-74),('marble',-44,-350),('cork',190,-70)): s.prop(k,x,y,0,x*.1)
s.meta['lamps']=[[round(p[0],1),round(p[2],1),round(-p[1],1)] for p in LP]; s.meta['hallm']=HALL
dome(s,'dawn',SUN,'#5a6aa0'); s.dome.location=(0,0,0); s.meta.update(title='Lost',walls=[X0+1,X1-1,Y0+1,Y1+80,226],dome=8.,far=2600,near=.25,haze=[.20,.20,.30,.0007])
if __name__=='__main__': main(s,(0,-172,9),nearsize=int(os.environ.get('NEAR',4096)),floorsize=int(os.environ.get('FLOOR',2048)),farsize=int(os.environ.get('FAR',2048)))
