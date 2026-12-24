# The map of the open story as a child draws it, a sheet for each place. Three layers of one size: blank paper, pencil (seen from high up), crayon (been there). python3 bake/hoodmap.py [id], and with Z=2 the same drawing twice as big, for the page that a tap on the small map opens. Without an id it is the first street, down below; every other place has a bake/draw_<id>.py with AREA and draw(g), and g holds the pencils
import numpy as np, math, os, sys, runpy
ID=sys.argv[1] if len(sys.argv)>1 else 'button'; SHEET=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'draw_{ID}.py')) if ID!='button' else None
Z=int(os.environ.get('Z',1))     # everything that is measured in points of the picture goes along with it
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
K=.62*Z; WX0,WX1,WY0,WY1=SHEET['AREA'] if SHEET else (-700,1000,-560,560); W,H=int((WX1-WX0)*K),int((WY1-WY0)*K); R=np.random.RandomState(4)
px=lambda x,y:((x-WX0)*K,(WY1-y)*K)
def noise(sy,sx,seed,rot=0):
    q=np.random.RandomState(seed); S=(int(math.hypot(W//Z,H//Z))+8); a=q.rand(int(S/sy)+4,int(S/sx)+4); S*=Z; a=a.astype(np.float32); a=nd.zoom(a,(S/a.shape[0],S/a.shape[1]),order=1)[:S,:S]
    if rot: a=nd.rotate(a,rot,reshape=False,order=1,mode='wrap')
    y=(a.shape[0]-H)//2; x=(a.shape[1]-W)//2; return a[y:y+H,x:x+W]
grain=noise(1.6,1.6,1)*.55+noise(3.2,3.2,2)*.45; fib=noise(2,30,3,8)
paper=np.stack([np.full((H,W),v,np.float32) for v in(.955,.915,.82)],-1)*(1-.055*(grain[...,None]-.5)-.03*(fib[...,None]-.5)-.05*(noise(180,240,5)[...,None]-.5))
fold=np.zeros((H,W),np.float32)
for i in(1,2,3): x=int(W*i/4); fold[:,x-2*Z:x+Z]+=.10; fold[:,x+Z:x+7*Z]-=.03
fold[H//2-2*Z:H//2+Z]+=.10; fold[H//2+Z:H//2+7*Z]-=.03; paper*=(1-nd.gaussian_filter(fold,1.2*Z))[...,None]
HA={a:noise(3.0,70,20+i,a)*.62+noise(5.5,160,40+i,a+4)*.38 for i,a in enumerate((18,-24,52,-62,84))}; AK=list(HA)
cray=paper.copy(); pen=paper.copy()
rgb=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
def lay(C,m,col,a): m=(m*a)[...,None]; C*=1-m*(1-rgb(col)*1.0)     # wax lies on paper: it multiplies
def wob(P,amp=3.5,step=16,seed=0):      # a hand that shakes
    amp*=Z; step*=Z
    P=[np.array(p,float) for p in P]; out=[]; q=np.random.RandomState(seed+len(P)*7+int(abs(P[0][0]/Z)+1e-6)%991)
    for a,b in zip(P,P[1:]):
        n=max(1,int(np.hypot(*(b-a))/step)); [out.append(a+(b-a)*i/n+(q.normal(0,amp,2) if i else q.normal(0,amp*.7,2))) for i in range(n)]
    out.append(P[-1]+q.normal(0,amp*.7,2)); return out
def box_(P,pad): P=np.array(P); x0,y0=np.floor(P.min(0)-pad).astype(int); x1,y1=np.ceil(P.max(0)+pad).astype(int); return max(0,x0),max(0,y0),min(W,x1),min(H,y1)
def fill(P,col,ang=0,dens=.62,layer=True,world=True,clean=1):
    Q=[px(*p) for p in P] if world else P; Q=wob(Q+[Q[0]],2.2,22); x0,y0,x1,y1=box_(Q,6*Z)
    if x1<=x0 or y1<=y0: return
    im=Image.new('L',(x1-x0,y1-y0),0); ImageDraw.Draw(im).polygon([(a-x0,b-y0) for a,b in Q],fill=255); m=np.asarray(im.filter(ImageFilter.GaussianBlur(1.0*Z)),np.float32)/255; h=HA[AK[ang%5]][y0:y1,x0:x1]; g=grain[y0:y1,x0:x1]
    t=1-dens; c=np.clip((h*.75+g*.5-t*.98)/.16,0,1); m=m*(c*.80+.13); S=cray[y0:y1,x0:x1]; e=(np.asarray(im.filter(ImageFilter.GaussianBlur(1.6*Z)),np.float32)/255*clean)[...,None]; S[:]=S*(1-e)+paper[y0:y1,x0:x1]*e; lay(S,m,col,.95)
def line(P,col='#2c2622',w=3.2,world=True,pencil=True,amp=1.6,crayon=True,step=18):
    Q=[px(*p) for p in P] if world else P; x0,y0,x1,y1=box_(Q,12*Z)
    if x1<=x0 or y1<=y0: return
    w*=Z
    for C,ww,cc,st in ((cray,w,col,.92) if crayon else (None,)*4,(pen,1.5*Z,'#5a5650',.62) if pencil else (None,)*4):
        if C is None: continue
        for k in range(1 if C is cray else 2):
            q=wob(Q,amp*(.8 if C is cray else 1.),step,k*31); im=Image.new('L',((x1-x0)*2,(y1-y0)*2),0); d=ImageDraw.Draw(im); d.line([((a-x0)*2,(b-y0)*2) for a,b in q],fill=255,width=max(1,int(ww*2)),joint='curve'); [d.ellipse(((a-x0)*2-ww,(b-y0)*2-ww,(a-x0)*2+ww,(b-y0)*2+ww),fill=255) for a,b in q]
            m=np.asarray(im.resize((x1-x0,y1-y0),Image.LANCZOS),np.float32)/255; g=grain[y0:y1,x0:x1]; m=m*np.clip((g*1.1+.52-(.30 if C is cray else .42))/.22,.15,1); lay(C[y0:y1,x0:x1],m,cc,st)
rect=lambda x0,y0,x1,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
circ=lambda x,y,r,n=22,ry=None:[(x+r*math.cos(t),y+(ry or r)*math.sin(t)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
def shape(P,col,ang=0,dens=.62,lc='#2c2622',w=3.0,pencil=True): fill(P,col,ang,dens); line(P+[P[0]],lc,w,pencil=pencil)
INK='#33291f'
def ribbon(P,w,col,ang,dens,edge=True,lc=INK,lw=3):
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.stack([-T[:,1],T[:,0]],1)*w; A=[tuple(p) for p in P+N]; B=[tuple(p) for p in P-N]; fill(A+B[::-1],col,ang,dens); 
    if edge: line(A,lc,lw); line(B,lc,lw)
def cur(pts,n=8):
    P=np.array(pts,float); G=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(len(P)-1):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=G[i:i+4]; o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def house(cx,y,wall,roof,door,w=270,h=190,mine=False,smoke=False):
    shape(rect(cx-w/2,y,cx+w/2,y+h),wall,int(cx/420)%5,.70); shape([(cx-w/2-34,y+h),(cx+w/2+34,y+h),(cx,y+h+130)],roof,(int(cx/420)+2)%5,.80); shape(rect(cx+w*.22,y+h+56,cx+w*.22+36,y+h+136),'#b8543a',1,.7); shape(rect(cx-26,y,cx+26,y+100),door,0,.85)
    for a in(-86,86):
        P=rect(cx+a-30,y+66,cx+a+30,y+126); shape(P,'#ffe08a',2,.7); line([(cx+a,y+66),(cx+a,y+126)],INK,2.2); line([(cx+a-30,y+96),(cx+a+30,y+96)],INK,2.2)
    line([(cx+16,y+50),(cx+17,y+52)],INK,3)
    if smoke: line([(cx+w*.22+18+18*math.sin(t*1.1)+t*4,y+h+140+t*13) for t in np.linspace(0,9,34)],'#7d8a94',3)
for cx,a,b,c in((-1260,'#efe6cc','#c0563a','#3f9d5a'),(-840,'#d08a72','#5f7f95','#2f9a94'),(-420,'#ecd074','#7a6f74','#2f7fc4'),(0,'#8fb7cf','#c0563a','#d6402c'),(420,'#e79a82','#5f7f95','#e0a52c')) if ID=='button' else (): house(cx,420,a,b,c,mine=cx==0,smoke=cx==0)
def tree(x,y,k,c,c2): shape(rect(x-11*k,y-70*k,x+11*k,y-8*k),'#8a5a30',0,.85); P=[(x+(62+7*math.sin(6*t+x))*k*math.cos(t),y+(40+(58+7*math.sin(6*t))*math.sin(t))*k) for t in np.linspace(0,2*math.pi,26,endpoint=False)]; shape(P,c,int(x)%5,.70); line([(x+(8+30*u)*k*math.cos(u*13),y+(40+(8+30*u)*math.sin(u*13))*k) for u in np.linspace(0,1,34)],c2,2.6,pencil=False)
TC=(('#e8702a','#b8401c'),('#f0b92e','#d07f1c'),('#8dbb4a','#4f8a34'))
# ---- shops
def carr(x,y,c,f=1): shape([(x-58*f,y-14),(x-58*f,y+12),(x-30*f,y+16),(x-18*f,y+40),(x+22*f,y+40),(x+34*f,y+14),(x+58*f,y+8),(x+58*f,y-14)],c,1,.88,INK,2.6); [shape(circ(x+s*34*f,y-16,12,12),'#3a3633',1,.9,INK,2) for s in(1,-1)]
L=lambda P,c=INK,w=2.6:line(P,c,w,pencil=False)
S_=lambda P,c,a=1,d=.88,w=2.6:shape(P,c,a,d,INK,w,pencil=False)
def squirrel_(x,y,k=1.):
    S_([(x+(30+24*math.sin(t*2.6))*k*1.0+(18*t)*k,y+(-10+62*t-14*t*t)*k) for t in np.linspace(0,2.0,14)]+[(x+(86-60*t)*k,y+(70-86*t)*k) for t in np.linspace(0,1,8)],'#d8641c',0,.85); S_(circ(x,y,30*k,18,38*k),'#e8762a',1,.85); S_(circ(x-14*k,y+48*k,25*k,16,21*k),'#e8762a',0,.85); [S_([(x+(a-14)*k,y+62*k),(x+(a-10)*k,y+86*k),(x+(a)*k,y+64*k)],'#e8762a',1,.85) for a in(-12,8)]; fill(circ(x-4*k,y-6*k,15*k,14,24*k),'#fbf0dc',1,.6); L([(x-22*k,y+52*k),(x-21*k,y+54*k)],INK,6); L([(x-38*k,y+45*k),(x-39*k,y+43*k)],INK,5)
def clown_(x,y,c='#2f7fc4',k=1.):
    S_(rect(x-30*k,y-30*k,x+30*k,y+22*k),c,0,.9); L([(x+(13*math.sin(i*math.pi/1.0+math.pi/2))*k,y+(24+i*7)*k) for i in range(7)],INK,3); S_(circ(x,y+88*k,25*k,16),'#fbe6cf',1,.6); S_([(x-15*k,y+108*k),(x+15*k,y+108*k),(x+3*k,y+146*k)],'#e0a52c',1,.92); [S_(circ(x+sg*27*k,y+94*k,10*k,10),'#e8762a',1,.92) for sg in(1,-1)]; S_(circ(x,y+84*k,6*k,8),'#d6402c',1,.95,2); [L([(x+sg*10*k,y+94*k),(x+sg*10*k,y+96*k)],INK,5) for sg in(1,-1)]; L([(x-12*k,y+74*k),(x-4*k,y+69*k),(x+4*k,y+69*k),(x+12*k,y+74*k)],'#b8301c',3.4); S_([(x+r_*math.cos(a)*k,y-4*k+r_*math.sin(a)*k) for a,r_ in((math.pi/2+i*math.pi/5,15 if i%2==0 else 6) for i in range(10))],'#ffd23a',1,.9,2)
def save():
    for n,C,q in(('paper',paper,60),('pencil',pen,80 if Z<2 else 66),('crayon',cray,84 if Z<2 else 72)): p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public','img',f'hood_{ID+"_" if SHEET else ""}{n}{Z if Z>1 else ""}.webp'); im=Image.fromarray((np.clip(C,0,1)*255).astype(np.uint8)); im.save(p,quality=q); im.save(f'/tmp/hood_{ID}_{n}.png'); print(n,im.size,os.path.getsize(p))
if SHEET: SHEET['draw'](globals()); save(); sys.exit()
# ---- the ground: lawns, pavements, the road and the one it meets
for x0,x1,y0,y1,k in((-700,600,190,560,0),(-700,600,-560,-190,1),(960,1000,-560,560,0)): fill(rect(x0,y0,x1,y1),'#9cc46a',k,.40)
fill(rect(-700,-110,1000,110),'#a7a39c',4,.66); fill(rect(682,104,878,560),'#a7a39c',4,.66); fill(rect(682,-560,878,-104),'#a7a39c',4,.66)
for sg in(1,-1):
    for d in(-210,210): fill(rect(d-45,sg*110,d+45,sg*400) if sg>0 else rect(d-45,-400,d+45,-110),'#d9cdb4',2,.5); line([(d-45,sg*114),(d-45,sg*398)],INK,2.4); line([(d+45,sg*114),(d+45,sg*398)],INK,2.4)
    line([(-700,sg*110),(-255,sg*110)],INK,3); line([(-165,sg*110),(165,sg*110)],INK,3); line([(255,sg*110),(682,sg*110)],INK,3); line([(878,sg*110),(1000,sg*110)],INK,3); line([(682,sg*110),(682,sg*560)],INK,3); line([(878,sg*110),(878,sg*560)],INK,3)
    for a,b in((-600,-255),(-165,165),(255,600)): line([(a,sg*190),(b,sg*190)],'#6f9a48',2.4)
    [line([(704+i*24,sg*128),(704+i*24,sg*172)],INK,4.6) for i in range(8)]
for x in range(-680,580,130): line([(x,0),(x+62,0)],'#f0a51e',3.4,pencil=False)
for y in(-520,-390,-260,200,330,460): line([(780,y),(780,y+62)],'#f0a51e',3.4,pencil=False)
# ---- the houses
for cx,a,b,c in((-420,'#ecd074','#7a6f74','#2f7fc4'),(0,'#8fb7cf','#c0563a','#d6402c'),(420,'#e79a82','#5f7f95','#e0a52c')): house(cx,404,a,b,c,w=250,h=108,smoke=False)
def low(cx,wall,roof,door): shape(rect(cx-125,-560,cx+125,-470),wall,1,.7); shape([(cx-158,-470),(cx+158,-470),(cx,-398)],roof,(int(cx/420)+2)%5,.8); shape(rect(cx-24,-560,cx+24,-486),door,0,.85)
low(-420,'#9cc4a4','#7a6f74','#3f9d5a'); low(0,'#b5764e','#5f7f95','#3a3340'); low(420,'#efe6cc','#c0563a','#2f9a94')
# ---- trees where they stand, the oak bigger than all others
TC=(('#e8702a','#b8401c'),('#f0b92e','#d07f1c'),('#8dbb4a','#4f8a34'))
for x,y,k,c in((-112,262,.62,0),(-560,268,.6,1),(330,252,.58,0),(548,296,.56,2),(-316,-262,.55,0),(96,-282,.58,2),(330,-276,.55,1),(560,-310,.6,0)): tree(x,y,k,*TC[c])
tree(-480,-316,1.1,*TC[1]); shape(circ(-474,-352,13,14,17),'#3a2a1e',0,.95,pencil=False)
# ---- what a child finds worth drawing
for x,y,c in((38,199,'#2f7fc4'),(-458,200,'#3f9d5a'),(382,199,'#d6402c'),(458,-199,'#f0b92e'),(-38,-199,'#4a4a4a')): line([(x,y-18),(x,y+6)],INK,3); shape(rect(x-14,y+6,x+14,y+24),c,0,.9,INK,2.2)
shape(circ(-330,318,27,18,20),'#5aa6d8',2,.8,'#2f6f9f'); shape(rect(-546,296,-496,322),'#a7a39c',1,.8); shape([(-558,344),(-484,344),(-521,374)],'#c0563a',0,.85); line([(-544,322),(-544,344)],INK,3); line([(-498,322),(-498,344)],INK,3)
for x,y in((-476,236),(-452,246),(-464,222)): line([(x,y-8),(x,y)],INK,2.4); shape([(x-9,y),(x+9,y),(x+5,y+9),(x-5,y+9)],'#d6402c',1,.92,INK,2)
for i,(x,c) in enumerate(((-400,'#d6402c'),(-376,'#3f9d5a'),(-350,'#2f7fc4'))): y=250+7*(i%2); S_(circ(x,y,9,12,11),'#e0a52c',0,.8,2); S_([(x-8,y+9),(x+8,y+9),(x+2,y+32)],c,1,.92,2)
for x in range(-600,-262,24): line([(x,182),(x,206)],'#8a7a62',3)
line([(-604,196),(-262,196)],'#8a7a62',3)
carr(-400,52,'#b9c1c8',-1); carr(-430,-66,'#e6a823'); carr(44,-66,'#f093ac'); carr(420,-66,'#6db59a'); carr(446,52,'#3a4a8a',-1)
shape(rect(98,300,146,320),'#d6402c',1,.9,INK,2.4); [shape(circ(x,298,6,10),'#3a3633',1,.9,INK,2) for x in(108,136)]
line([(-618,-104),(-618,104)],'#d6402c',7); line([(-618,-60),(-618,-20)],'#fbf3e0',7,pencil=False); line([(-618,30),(-618,70)],'#fbf3e0',7,pencil=False)
squirrel_(-392,-262,.8); clown_(226,300,'#8a4fb0',.52); clown_(0,300,'#d6402c',.52)
save()
