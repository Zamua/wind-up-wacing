# The printed and painted things of the four places of "At the Fair": one sheet for all of them, public/tex/atlas_fair_a.webp
import sys; sys.path[:0]=['/home/user/race/game/bake']
from artkit import *
RED,CREAM,GOLD,TEAL,NAVY,PINK,PLUM='#c5202e','#f6ead0','#e2a534','#17808a','#1c2548','#ea6f9c','#4a1f5a'
def bulbs(d,w,h,m,q,step,c='#fff0b8',c2='#c98a20'):    # a row of painted light bulbs along the rim
    P=[(x,y) for y in(m,h-m) for x in np.linspace(m,w-m,max(2,round((w-2*m)/step)))]+[(x,y) for x in(m,w-m) for y in np.linspace(m,h-m,max(2,round((h-2*m)/step)))[1:-1]]
    for x,y in P: el(d,x,y,q*1.35,q*1.35,c2); el(d,x,y,q,q,c); el(d,x-q*.25,y-q*.3,q*.35,q*.35,'#ffffff')
def board(n,w,h,txt,f,c,bg,edge,sub=None,size=.5,ray=None,arc=None):
    i,d=new(w,h,edge); rr(d,h*.05,h*.05,w-h*.05,h-h*.05,h*.10,bg)
    if ray: m,e=new(w,h,bg); rays(e,w,h,w/2,h/2,ray,22); k=Image.new('L',(w,h),0); ImageDraw.Draw(k).rounded_rectangle([h*.14,h*.14,w-h*.14,h-h*.14],h*.06,fill=255); i.paste(m,(0,0),k)
    bulbs(d,w,h,h*.095,h*.026,h*.16); s=h*size; T(d,(w/2+h*.018,h*(.44 if sub else .5)+h*.022),txt,ft(f,s),shade(bg,.35),w-h*.5); T(d,(w/2,h*(.44 if sub else .5)),txt,ft(f,s),c,w-h*.5,stroke=max(2,int(h*.012)),sc=shade(bg,.45))
    if sub: T(d,(w/2,h*.79),sub,ft('l',h*.15),shade(c,1.3),w-h*.5)
    put(n,wear(i,.05))
def scroll(d,x,y,q,c,s=1,w=4):    # a curl of leaf work
    P=[ang(x,y,q*(1-t*.82),s*(t*7.4)+(-.4 if s>0 else math.pi+.4)) for t in np.linspace(0,1,46)]; [d.line([P[k],P[k+1]],fill=c,width=max(1,int(w*(1.5-k/46)))) for k in range(45)]; el(d,*P[-1],w*1.3,w*1.3,c)
# ---- the fair behind the fair, out of focus: discs of light in rows, the big wheel, tents and masts
def back(w=2048,h=400):
    q=np.random.RandomState(4); y=np.linspace(0,1,h)[:,None,None]; a=np.array([10,14,34.])*(1-y)+np.array([52,30,52.])*y**2.2; a=a.repeat(w,1); L=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(L)
    for k in range(16):   # dark tents and roofs
        x=q.uniform(0,w); s=q.uniform(60,150); t=q.uniform(.28,.52)*h; c=tuple(int(v) for v in(q.uniform(18,34),q.uniform(14,22),q.uniform(34,50))); d.polygon([(x-s,h),(x-s,h-t*.45),(x,h-t),(x+s,h-t*.45),(x+s,h)],fill=c)
    L=L.filter(ImageFilter.GaussianBlur(7)); A=np.asarray(L).astype(np.float32)
    def disc(x,yy,r,c,k):    # round, a little brighter at the rim, as a lens draws them
        for ox in(0,-w,w):
            X0,X1,Y0,Y1=int(max(0,x+ox-r-2)),int(min(w,x+ox+r+3)),int(max(0,yy-r-2)),int(min(h,yy+r+3))
            if X1<=X0 or Y1<=Y0: continue
            gx,gy=np.meshgrid(np.arange(X0,X1),np.arange(Y0,Y1)); e=np.hypot(gx-x-ox,gy-yy); m=np.clip(r-e+.5,0,1)*(.72+.38*(e/r)**3); A[Y0:Y1,X0:X1]+=(m[...,None]*np.array(c)*k)
    W=[(255,190,96),(255,214,140),(255,120,70),(255,96,140),(96,200,255),(150,255,190),(255,236,190),(190,130,255)]
    for cx,cy,R_,n,c in((420,176,142,34,3),(1500,205,96,24,4)):    # wheels
        for i in range(n): b=2*math.pi*i/n; disc(cx+R_*math.cos(b),cy+R_*math.sin(b),8.5,W[(i%3 and c) or 1],.62)
        for i in range(8):
            for t in(.3,.5,.7,.86): b=2*math.pi*i/8+.2; disc(cx+R_*t*math.cos(b),cy+R_*t*math.sin(b),5.5,W[1],.34)
        disc(cx,cy,14,W[6],.7)
    X=np.linspace(700,1220,44)    # the hill of the coaster, outlined with bulbs
    for i,x in enumerate(X): t=(x-700)/520; disc(x,h-60-190*math.sin(t*math.pi)**2*(.75+.25*math.cos(t*9)),6.5,W[i%2],.5)
    for k in range(13):       # strings of lamps
        x=q.uniform(0,w); l=q.uniform(120,300); y0=h-q.uniform(70,190); sg=q.uniform(12,40); c=W[q.randint(8)]; n=int(l/20)
        for i in range(n): t=i/(n-1); disc(x+l*t,y0+sg*4*t*(1-t),q.uniform(5,8),W[(i%2)*1] if k%3 else c,.45)
    for k in range(150): disc(q.uniform(0,w),h-abs(q.normal(0,60))-4,q.uniform(4,15),W[q.randint(8)],q.uniform(.12,.5))
    put('back',Image.fromarray(np.clip(A,0,255).astype(np.uint8)))
back()
# ---- the carousel: rounding boards, the drum in the middle, the ceiling, the skirt under the floor
def rounding(n,bg,scene):
    w,h=720,240; i,d=new(w,h,GOLD); rr(d,8,8,w-8,h-8,26,shade(GOLD,.55)); rr(d,14,14,w-14,h-14,22,bg); 
    for s in(1,-1):
        for (x,y,q) in((.13,.30,.13),(.13,.70,.13),(.24,.5,.09)): X=x*w if s>0 else w-x*w; scroll(d,X,y*h,q*h*1.6,GOLD,s if y<.6 else -s,5)
    el(d,w/2,h/2,w*.24,h*.42,GOLD); el(d,w/2,h/2,w*.228,h*.385,shade(GOLD,.5)); m,e=grad(w,h,'#2a4c8c','#f0a878'); scene(e,w/2,h/2,h); k=Image.new('L',(w,h),0); ImageDraw.Draw(k).ellipse([w/2-w*.22,h/2-h*.365,w/2+w*.22,h/2+h*.365],fill=255); i.paste(m,(0,0),k); put(n,wear(i,.06))
def s_swan(d,x,y,h):
    d.rectangle([0,y+h*.13,2000,y+h],fill='#3d7f9c'); [d.line([(x-h*.8+k*31,y+h*(.2+.03*(k%3))),(x-h*.8+k*31+22,y+h*(.2+.03*(k%3)))],fill='#a8d8e0',width=3) for k in range(12)]; el(d,x+4,y+h*.10,h*.26,h*.13,'#fbf6ea'); d.polygon([(x-h*.26,y+h*.04),(x-h*.36,y-h*.10),(x-h*.08,y+h*.02)],fill='#fbf6ea'); P=[(x+h*.17,y+h*.06),(x+h*.27,y-h*.05),(x+h*.18,y-h*.15),(x+h*.22,y-h*.24)]; d.line(P,fill='#fbf6ea',width=int(h*.055),joint='curve'); el(d,x+h*.24,y-h*.24,h*.05,h*.042,'#fbf6ea'); d.polygon([(x+h*.28,y-h*.26),(x+h*.36,y-h*.22),(x+h*.28,y-h*.21)],fill='#e8772c')
def s_hills(d,x,y,h): el(d,x+h*.25,y-h*.12,h*.09,h*.09,'#fff2b8'); [el(d,x+a*h,y+h*.42,h*.42,h*.30,c) for a,c in((-.4,'#4d7a4a'),(.35,'#3a6442'),(0,'#6a9450'))]; d.polygon([(x-h*.1,y+h*.14),(x-h*.02,y-h*.06),(x+h*.06,y+h*.14)],fill='#e9dcc0'); d.polygon([(x-h*.12,y-h*.03),(x-h*.02,y-h*.2),(x+h*.08,y-h*.03)],fill='#b43a2c')
def s_ship(d,x,y,h): d.rectangle([0,y+h*.16,2000,y+h],fill='#2f6d8c'); ship(d,x,y-h*.02,h*.25)
rounding('round0',RED,s_swan); rounding('round1',TEAL,s_hills); rounding('round2','#243a7c',s_ship)
def deckside():
    w,h=768,110; i,d=new(w,h,CREAM); n=12
    for k in range(n): x=k*w/n; d.rectangle([x+3,16,x+w/n-3,h-16],fill=(RED,TEAL)[k%2]); star(d,x+w/n/2,h/2,h*.21,GOLD); el(d,x+w/n/2,h/2,5,5,CREAM)
    d.rectangle([0,0,w,12],fill=GOLD); d.rectangle([0,h-12,w,h],fill=GOLD); [d.line([(0,y),(w,y)],fill=shade(GOLD,.6),width=2) for y in(12,h-13)]; put('deckside',wear(i,.05))
deckside()
def drumpanel():     # the round wall in the middle: a painted frame, the glass in it is another material
    w,h=260,520; i,d=new(w,h,'#7c1d2a'); rr(d,8,8,w-8,h-8,18,GOLD); rr(d,16,16,w-16,h-16,14,'#8f2432'); [scroll(d,w/2+s*46,y,42,GOLD,s*t,5) for s in(1,-1) for y,t in((70,1),(h-70,-1))]; el(d,w/2,70,15,20,CREAM); el(d,w/2,h-70,15,20,CREAM); el(d,w/2,h/2,92,150,GOLD); el(d,w/2,h/2,82,140,'#c9d4dc'); m,e=grad(w,h,'#eef3f2','#6f8494'); k=Image.new('L',(w,h),0); ImageDraw.Draw(k).ellipse([w/2-80,h/2-138,w/2+80,h/2+138],fill=255); [e.polygon([(w/2-120+a,h/2+160),(w/2-90+a,h/2+160),(w/2+60+a,h/2-160),(w/2+30+a,h/2-160)],fill='#ffffff') for a in(0,50)]; i.paste(m,(0,0),k); put('drumpanel',i)
drumpanel()
def canopy():    # one slice of the striped roof, seen from below too
    w,h=128,512; i,d=new(w,h,CREAM); d.rectangle([0,0,w/2,h],fill=RED); d.rectangle([0,h-30,w,h],fill=GOLD); [star(d,w*.25+k*w/2,h-60,14,GOLD) for k in(0,1)]; put('canopy',wear(i,.05))
canopy()
# ---- signs
board('s_carousel',1000,250,'Grand Gallopers','l','#ffe9a8',RED,GOLD,None,.52,'#a81826')
board('s_coaster',1000,280,'THE RATTLER','r','#ffe08a','#17324c',GOLD,'hold on to your hat',.42)
board('s_mirrors',1000,250,'HALL OF MIRRORS','n','#e9f4ff',PLUM,'#c9ccd8',None,.40,'#5a2a6c')
board('s_shoot',900,220,'DUCK SHOOT','r','#fff0c0','#23603c',CREAM,None,.46)
board('s_floss',760,220,'Candy Floss','p','#fff5f8',PINK,CREAM,None,.44,'#f58ab0')
board('s_rings',700,200,'HOOPLA','c','#fff0c0','#2454a0',GOLD,None,.5)
board('s_apples',520,170,'Toffee Apples','l',CREAM,'#8a1a24',GOLD,None,.44)
board('s_tickets',420,170,'TICKETS','s',RED,CREAM,RED,None,.42)
board('s_prizes',520,170,'PRIZES','c','#fff0c0',TEAL,GOLD,None,.5)
board('s_darts',620,190,'POP-A-LOT','b','#fff0c0','#7a3a9c',CREAM,None,.42)
def exit_(): i,d=new(260,110,'#0f3a24'); T(d,(130,58),'WAY OUT',ft('k',58),'#8affc0',240); put('wayout',i)
exit_()
def meter():       # how tall you have to be
    w,h=200,560; i,d=new(w,h,CREAM); d.rectangle([0,0,w,70],fill=RED); T(d,(w/2,38),'THIS TALL',ft('k',40),CREAM,w-20); el(d,w/2,170,58,58,'#fff'); el(d,w/2,170,54,54,'#ffd9b0'); [el(d,w/2+s*58,150,26,34,RED) for s in(1,-1)]; [el(d,w/2+s*20,160,7,10,'#222') for s in(1,-1)]; el(d,w/2,178,13,12,RED); d.arc([w/2-30,165,w/2+30,212],20,160,fill='#a01020',width=6); d.polygon([(w/2-40,122),(w/2+40,122),(w/2,62)],fill=TEAL); d.polygon([(w/2-60,240),(w/2+60,240),(w/2+80,h),(w/2-80,h)],fill='#2f6d9c'); [el(d,w/2,280+k*50,10,10,GOLD) for k in range(4)]; d.rectangle([w-46,250,w,264],fill=RED); [d.line([(0,240+k*24),(18 if k%5 else 34,240+k*24)],fill='#222',width=3) for k in range(14)]; put('meter',wear(i))
meter()
# ---- posters
def poster(n,w,h,bg,ray,top,bot,pic,c=CREAM,f='r'): i,d=new(w,h,bg); rays(d,w,h,w/2,h*.5,ray,18); pic(d,w/2,h*.50,w*.27); T(d,(w/2,h*.13),top,ft(f,h*.11),c,w*.86,stroke=4,sc=shade(bg,.4)); T(d,(w/2,h*.89),bot,ft('l',h*.075),c,w*.84); d.rectangle([5,5,w-6,h-6],outline=c,width=5); put(n,wear(i,.10,7))
def p_wheel(d,x,y,q):
    [d.line([(x,y),ang(x,y,q*1.05,a)],fill=CREAM,width=4) for a in np.arange(0,6.28,math.pi/6)]; el(d,x,y,q*1.05,q*1.05,None,CREAM,8); [el(d,*ang(x,y,q*1.05,a),q*.14,q*.14,(GOLD,TEAL,PINK)[k%3]) for k,a in enumerate(np.arange(0,6.28,math.pi/6))]; d.polygon([(x-q*.6,y+q*1.4),(x-q*.05,y),(x+q*.05,y),(x+q*.6,y+q*1.4),(x+q*.45,y+q*1.4),(x,y+q*.2),(x-q*.45,y+q*1.4)],fill=GOLD)
def p_floss(d,x,y,q): d.polygon([(x-q*.10,y+q*.2),(x+q*.10,y+q*.2),(x,y+q*1.35)],fill=CREAM); [el(d,x+a*q,y+b*q,r_*q,r_*q,c) for a,b,r_,c in((0,-.2,.8,'#ffc2d8'),(-.45,-.45,.45,'#ffd8e6'),(.42,-.5,.45,'#ffb0cc'),(0,-.85,.5,'#ffe2ec'),(-.3,.15,.45,'#ffb0cc'),(.35,.12,.42,'#ffd8e6'))]
def horse_(d,x,y,q,c='#fbf4e4'):
    d.line([(x+q*.02,y-q*1.5),(x+q*.02,y+q*1.4)],fill=GOLD,width=max(5,int(q*.09))); el(d,x,y,q*.62,q*.30,c); d.polygon([(x+q*.30,y-q*.05),(x+q*.62,y-q*.80),(x+q*.86,y-q*.72),(x+q*.60,y+q*.16)],fill=c); d.polygon([(x+q*.62,y-q*.86),(x+q*1.16,y-q*.52),(x+q*1.08,y-q*.36),(x+q*.70,y-q*.52)],fill=c); d.polygon([(x+q*.62,y-q*.84),(x+q*.68,y-q*1.04),(x+q*.76,y-q*.80)],fill=c); [d.line(P,fill=c,width=max(4,int(q*.13)),joint='curve') for P in([(x+q*.42,y+q*.12),(x+q*.80,y+q*.30),(x+q*.70,y+q*.62)],[(x+q*.34,y+q*.16),(x+q*.46,y+q*.56),(x+q*.22,y+q*.74)],[(x-q*.46,y+q*.1),(x-q*.74,y+q*.50),(x-q*1.0,y+q*.62)],[(x-q*.40,y+q*.14),(x-q*.42,y+q*.58),(x-q*.70,y+q*.80)])]; d.polygon([(x+q*.58,y-q*.84),(x+q*.32,y-q*.60),(x+q*.34,y-q*.30),(x+q*.20,y-q*.16),(x+q*.42,y-q*.10)],fill=GOLD); d.polygon([(x-q*.58,y-q*.1),(x-q*1.02,y-q*.02),(x-q*.92,y+q*.34),(x-q*.72,y+q*.10)],fill=GOLD); d.pieslice([x-q*.34,y-q*.42,x+q*.30,y+q*.26],0,180,fill=RED); d.rectangle([x-q*.34,y-q*.26,x+q*.30,y-q*.08],fill=RED); el(d,x+q*.80,y-q*.60,q*.04,q*.05,'#222')
def p_clown(d,x,y,q): [el(d,x+s*q*.92,y-q*.1,q*.42,q*.5,TEAL) for s in(1,-1)]; el(d,x,y,q*.9,q*1.0,'#fbeedd'); [el(d,x+s*q*.36,y-q*.25,q*.2,q*.27,'#9fd0ff') for s in(1,-1)]; [el(d,x+s*q*.36,y-q*.2,q*.08,q*.12,'#222') for s in(1,-1)]; el(d,x,y+q*.12,q*.22,q*.2,RED); d.pieslice([x-q*.6,y,x+q*.6,y+q*.82],10,170,fill=RED); d.pieslice([x-q*.46,y+q*.12,x+q*.46,y+q*.66],14,166,fill='#fff'); d.polygon([(x-q*.4,y-q*.86),(x+q*.4,y-q*.86),(x+q*.1,y-q*1.6)],fill=GOLD); el(d,x+q*.1,y-q*1.6,q*.13,q*.13,PINK)
poster('po_wheel',420,600,'#1d3a6e','#24467f','THE BIG WHEEL','see the sea',p_wheel); poster('po_floss',420,600,'#b03468','#c23f77','CANDY FLOSS','bigger than your head',p_floss); poster('po_horse',420,600,'#8f1f2c','#a32834','GALLOPERS','round and round',horse_); poster('po_clown',420,600,'#e2a534','#f0b84a','BOBO','he is fine',p_clown,'#5a1420')
# ---- the shooting gallery
def tduck(n,c): i,d=new(300,250,'#f4ead0'); duck(d,140,128,116,c); el(d,110,158,38,38,'#fff'); el(d,110,158,28,28,RED); el(d,110,158,18,18,'#fff'); el(d,110,158,8,8,RED); put(n,i)
tduck('duck0','#f2c21c'); tduck('duck1','#5fb8e8'); tduck('duck2','#f08aa8')
def target(): i,d=new(360,360,'#e8dcc0'); [el(d,180,180,q,q,c) for q,c in((170,RED),(136,'#fff'),(102,RED),(68,'#fff'),(34,RED))]; q=random.Random(3); [el(d,180+q.gauss(0,52),180+q.gauss(0,52),6,6,'#2a1a14') for _ in range(16)]; put('target',wear(i))
target()
def waves(): 
    w,h=768,200; i,d=grad(w,h,'#2a5f9a','#173a6a')
    for r_,(y,c) in enumerate(((40,'#4f9fd0'),(86,'#3a80ba'),(134,'#2b67a0'))): d.polygon([(0,h)]+[(x,y+18*math.sin(x/w*2*math.pi*8+r_*1.4)) for x in range(0,w+1,6)]+[(w,h)],fill=c); d.line([(x,y+18*math.sin(x/w*2*math.pi*8+r_*1.4)) for x in range(0,w+1,6)],fill='#dff2f8',width=6)
    put('waves',wear(i))
waves()
def sky_():
    w,h=900,360; i,d=grad(w,h,'#14204c','#3a4f92'); q=random.Random(8); [star(d,q.uniform(0,w),q.uniform(0,h*.6),q.uniform(3,9),'#ffe9a8') for _ in range(46)]; el(d,w*.8,h*.24,44,44,'#ffeeb8'); el(d,w*.8+18,h*.24-8,38,38,'#1c2a5c'); [el(d,x*w,h*1.02,150,q.uniform(60,110),'#0f3040') for x in(0,.17,.36,.55,.72,.9,1.0)]; [d.polygon([(x*w-24,h),(x*w,h-q.uniform(90,150)),(x*w+24,h)],fill='#0b2430') for x in np.linspace(.03,.97,16)]; put('sky',wear(i,.05))
sky_()
# ---- faces and frames of the funhouse
def face():     # one goes in through the mouth
    w,h=760,560; i,d=new(w,h,PLUM); rays(d,w,h,w/2,h*.5,'#5a2a6c',24); [el(d,w/2+s*290,h*.36,96,120,'#f0632c') for s in(1,-1)]; el(d,w/2,h*.50,268,278,'#fbeedd'); [el(d,w/2+s*108,h*.30,66,84,'#bfe0ff') for s in(1,-1)]; [el(d,w/2+s*104,h*.32,40,56,'#fff') for s in(1,-1)]; [el(d,w/2+s*96,h*.34,20,30,'#1a1a24') for s in(1,-1)]; [el(d,w/2+s*92-6,h*.32,7,9,'#fff') for s in(1,-1)]; [d.arc([w/2+s*108-74,h*.08,w/2+s*108+74,h*.30],200,340,fill='#5a2a14',width=14) for s in(1,-1)]; [el(d,w/2+s*196,h*.52,44,36,'#ff9a9a') for s in(1,-1)]; el(d,w/2,h*.47,52,48,RED); el(d,w/2-16,h*.44,14,11,'#ffb0a0'); put('face',i)
face()
def frame_(): 
    w,h=128,128; i,d=new(w,h,'#c79a3c'); [d.rectangle([k,0,k+16,h],fill=c) for k,c in((0,'#8a6420'),(16,'#e6c264'),(48,'#a87a2a'),(80,'#f0d482'),(112,'#7a581c'))]; put('frame',i)
frame_()
def harle(n,a,b): i,d=new(256,256,a); [d.polygon([(x*64+32,y*128),(x*64+64,y*128+64),(x*64+32,y*128+128),(x*64,y*128+64)],fill=b) for x in range(-1,5) for y in range(-1,3)]; put(n,i)
harle('harle0',PLUM,PINK); harle('harle1',CREAM,TEAL); harle('harle2',RED,GOLD)
def arrow(n,c,bg): i,d=new(200,200,bg); d.polygon([(100,22),(176,104),(130,104),(130,178),(70,178),(70,104),(24,104)],fill=c); put(n,i)
arrow('arrow','#ffd36a','#1c1f2a')
# ---- the organ: its front, and the folded music with the holes
def organ():
    w,h=900,560; i,d=new(w,h,'#f0e2c4'); rr(d,10,10,w-10,h-10,30,GOLD); rr(d,22,22,w-22,h-22,24,'#efe0c0')
    for x0,x1,c in((40,250,RED),(270,630,TEAL),(650,860,RED)):
        rr(d,x0,60,x1,h-150,20,c); n=int((x1-x0)/30)
        for k in range(n): x=x0+16+k*(x1-x0-32)/(n-1); t=abs(k-(n-1)/2)/(n/2); y0=95+t*70; d.rectangle([x-10,y0,x+10,h-170],fill='#d8b25a'); d.rectangle([x-10,y0,x-4,h-170],fill='#fbe7a8'); d.rectangle([x+6,y0,x+10,h-170],fill='#8a6420'); d.polygon([(x-9,h-210),(x+9,h-210),(x+5,h-190),(x-5,h-190)],fill='#2a1a10')
    [scroll(d,x,h-90,46,shade(RED,.9) if k%2 else TEAL,1 if k%2 else -1,7) for k,x in enumerate(np.linspace(80,w-80,9))]; T(d,(w/2,40),'Marenghi & Sons',ft('l',36),'#7c1d2a'); put('organ',wear(i,.05))
organ()
def music():
    w,h=768,256; i,d=new(w,h,'#efe3c2'); q=random.Random(12); [d.line([(0,20+k*12),(w,20+k*12)],fill='#dccca4',width=1) for k in range(19)]
    for k in range(19):
        x=q.uniform(0,30)
        while x<w-20: l=q.choice((10,10,16,30,52)); rr(d,x,16+k*12,x+l,24+k*12,3,'#2a2018') if q.random()<.62 else 0; x+=l+q.uniform(16,60)
    [d.line([(x,0),(x,h)],fill='#c8b484',width=3) for x in range(0,w,192)]; put('music',i)
music()
def numbers():
    for k,c in enumerate((RED,TEAL,'#2454a0','#7a3a9c',GOLD)): i,d=new(120,120,c); el(d,60,60,46,46,CREAM); T(d,(60,62),str(k+3),ft('w',54),shade(c,.7)); put(f'num{k}',i)
numbers()
def ticket(n,c): i,d=new(220,110,c); d.rectangle([8,8,212,102],outline=shade(c,.6),width=4); T(d,(110,42),'ADMIT ONE',ft('r',34),shade(c,.35),190); T(d,(110,80),'No 0417',ft('v',34),shade(c,.45)); [el(d,x,y,9,9,'#2a2430') for x in(0,220) for y in(28,55,82)]; put(n,i)
ticket('tick0','#f0b0a0'); ticket('tick1','#a8d8c8'); ticket('tick2','#f3e2a0')
def candy(n,a,b): i,d=new(160,160,a); [d.polygon([(x,0),(x+20,0),(x-140,160),(x-160,160)],fill=b) for x in range(-20,360,40)]; put(n,i)
candy('cane','#fff6ee',RED); candy('cane2','#ffe3ee',PINK)
def scale_():     # the tower of the high striker
    w,h=130,900; i,d=grad(w,h,RED,'#f0b92e'); [T(d,(w/2,h-60-k*92),t,ft('k',40),'#fff',w-12,stroke=4,sc='#5a1410') for k,t in enumerate(('kitten','teapot','puppy','not bad','oho','big bear','moose','TRUCK','!!!'))]; [d.line([(0,h-14-k*92),(w,h-14-k*92)],fill=CREAM,width=5) for k in range(10)]; put('scale',i)
scale_()
def prizetag(): i,d=new(200,120,'#fff6d8'); d.rectangle([4,4,195,115],outline=RED,width=6); T(d,(100,62),'any 3 ducks',ft('g',42),'#3a2418',180); put('tag',i)
prizetag()
shelve('fair',3072,2048,shrink=())
