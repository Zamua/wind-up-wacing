# Everything printed or drawn in the house, on one sheet. Writes public/tex/art_a.webp and bake/art.json (name -> x,y,w,h, y up).
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, math, random, numpy as np
F='/home/user/race/fonts/'; r=random.Random(4); W,H=4096,3072; S=Image.new('RGB',(W,H),'#b9a788'); D={}; items=[]
def ft(n,s,w=None):
    f=ImageFont.truetype(F+{'t':'TitanOne-Regular','l':'Lobster-Regular','b':'Bungee-Regular','a':'AbrilFatface-Regular','r':'Rye-Regular','s':'AlfaSlabOne-Regular','p':'Pacifico-Regular','h':'PatrickHand-Regular','g':'Gaegu-Bold','k':'LondrinaSolid-Black','f':'Fredoka','n':'Nunito','c':'Chango-Regular'}[n]+'.ttf',s)
    if n in 'fn':
        ax=f.get_variation_axes(); f.set_variation_by_axes([w or 600 if b'eight' in (a['name'] if isinstance(a['name'],bytes) else a['name'].encode()) else 100 for a in ax])
    return f
def new(w,h,c): i=Image.new('RGB',(w,h),c); return i,ImageDraw.Draw(i)
def put(n,i,wear=.0):
    if wear: a=np.asarray(i).astype(np.float32); q=np.random.RandomState(len(items)).normal(0,1,a.shape[:2]); a+=q[...,None]*5*wear; i=Image.fromarray(a.clip(0,255).astype(np.uint8))
    items.append((n,i))
def T(d,xy,s,f,c,a='mm',maxw=None,sp=.95):
    L=s.split('\n'); 
    if maxw:
        while max(d.textlength(x,font=f) for x in L)>maxw: f=f.font_variant(size=f.size-2)
    x,y=xy; h=f.size*sp; y-=h*(len(L)-1)/2
    for k,t in enumerate(L): d.text((x,y+k*h),t,font=f,fill=c,anchor=a)
def ang(cx,cy,q,a): return (cx+q*math.cos(a),cy+q*math.sin(a))
def star(d,x,y,q,c,n=5,k=.45,a0=-math.pi/2): d.polygon([ang(x,y,q if i%2==0 else q*k,a0+math.pi*i/n) for i in range(2*n)],fill=c)
def wob(d,pts,c,w,j=2): 
    p=[(x+r.uniform(-j,j),y+r.uniform(-j,j)) for x,y in pts]; d.line(p,fill=c,width=w,joint='curve'); [d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill=c) for x,y in(p[0],p[-1])]
# ---- books
def moon(d,w,h): d.ellipse([w*.55,h*.12,w*.85,h*.12+w*.3],fill='#f4e3a6'); d.ellipse([w*.62,h*.09,w*.92,h*.09+w*.3],fill='#1f3556')
def b_moon(d,w,h): moon(d,w,h); [star(d,r.uniform(0,w),r.uniform(0,h*.5),r.uniform(3,8),'#f4e3a6') for _ in range(16)]; d.polygon([(0,h),(0,h*.8),(w*.3,h*.72),(w*.6,h*.82),(w,h*.74),(w,h)],fill='#12233c')
def b_whale(d,w,h): d.ellipse([w*.15,h*.5,w*.8,h*.86],fill='#23486b'); d.polygon([(w*.74,h*.66),(w*.95,h*.48),(w*.92,h*.70),(w*.97,h*.86)],fill='#23486b'); d.ellipse([w*.27,h*.62,w*.31,h*.62+w*.04],fill='#fff'); [d.arc([w*(.35-q*.1),h*.34,w*(.45+q*.1),h*.6],200,340,fill='#eaf6f5',width=6) for q in(0,1)]
def b_sun(d,w,h): [d.polygon([(w/2,h*.62),ang(w/2,h*.62,w,a),ang(w/2,h*.62,w,a+.13)],fill='#e8902c') for a in np.arange(0,6.28,.262)]; d.ellipse([w*.32,h*.62-w*.18,w*.68,h*.62+w*.18],fill='#c8402c')
def b_tree(d,w,h): [d.polygon([(w/2,h*(.32+q*.13)),(w*(.34-q*.05),h*(.58+q*.13)),(w*(.66+q*.05),h*(.58+q*.13))],fill=('#2f6b4f','#3c7f5e')[q%2]) for q in(2,1,0)]
def b_rkt(d,w,h): d.polygon([(w*.5,h*.34),(w*.6,h*.5),(w*.6,h*.76),(w*.4,h*.76),(w*.4,h*.5)],fill='#e9e2d0'); d.ellipse([w*.455,h*.52,w*.545,h*.52+w*.09],fill='#2f6d9c'); d.polygon([(w*.4,h*.66),(w*.3,h*.8),(w*.4,h*.76)],fill='#c5392b'); d.polygon([(w*.6,h*.66),(w*.7,h*.8),(w*.6,h*.76)],fill='#c5392b'); d.polygon([(w*.43,h*.77),(w*.5,h*.92),(w*.57,h*.77)],fill='#f0b92e')
def b_cat(d,w,h): d.ellipse([w*.3,h*.5,w*.7,h*.84],fill='#1d1d22'); d.polygon([(w*.33,h*.58),(w*.33,h*.42),(w*.45,h*.51)],fill='#1d1d22'); d.polygon([(w*.67,h*.58),(w*.67,h*.42),(w*.55,h*.51)],fill='#1d1d22'); [d.ellipse([w*x-14,h*.62-9,w*x+14,h*.62+9],fill='#e8c23a') for x in(.42,.58)]; [d.ellipse([w*x-3,h*.62-9,w*x+3,h*.62+9],fill='#111') for x in(.42,.58)]
def b_road(d,w,h): d.polygon([(w*.42,h*.42),(w*.58,h*.42),(w*.95,h),(w*.05,h)],fill='#33363c'); [d.polygon([(w*(.5-.006-q*.01),h*(.47+q*.13)),(w*(.5+.006+q*.01),h*(.47+q*.13)),(w*(.515+q*.013),h*(.54+q*.14)),(w*(.485-q*.013),h*(.54+q*.14))],fill='#f0d36a') for q in range(4)]
def b_pie(d,w,h): d.ellipse([w*.2,h*.5,w*.8,h*.88],fill='#d79a4a'); d.ellipse([w*.26,h*.54,w*.74,h*.82],fill='#a5312a'); [d.line([(w*(.26+q*.12),h*.56),(w*(.3+q*.1),h*.81)],fill='#d79a4a',width=14) for q in range(5)]; [d.line([(w*.27,h*(.6+q*.07)),(w*.73,h*(.6+q*.07))],fill='#d79a4a',width=12) for q in range(3)]
B=[('GOODNIGHT\nGARAGE','t','#1f3556','#f4e3a6',b_moon,'P. Nightingale'),('The Whale\nWho Was Late','l','#5fa9ad','#fff6df',b_whale,'Ida Bell'),('HOW TO BUILD\nA SUNRISE','k','#f0b43a','#3a2418',b_sun,'R. Castellano'),('A FOREST\nOF ONE','a','#e9e0cb','#24483a',b_tree,'M. Oduya'),('NEARLY\nTHE MOON','b','#2c5c80','#f2ead6',b_rkt,'vol. 3'),('The Cat Did It','r','#c9503a','#f6ead2',b_cat,'a mystery'),('LONG ROAD\nSHORT NIGHT','s','#d8ccb2','#b5382a',b_road,'T. Akande'),('PIES &\nCONSEQUENCES','c','#7d9a77','#fbf3df',b_pie,'Grandma Lou')]
for k,(t,f,bg,fg,fn,au) in enumerate(B):
    w,h=420,560; i,d=new(w,h,bg); fn(d,w,h); d.rectangle([10,10,w-11,h-11],outline=fg,width=4); T(d,(w/2,h*.2),t,ft(f,64),fg,maxw=w-60); T(d,(w/2,h-34),au,ft('n',24,700),fg); put(f'book{k}',i.rotate(90,expand=True),1)
    i,d=new(560,72,bg); d.rectangle([14,0,20,72],fill=fg); d.rectangle([540,0,546,72],fill=fg); T(d,(250,34),t.replace('\n',' '),ft(f,40),fg,maxw=400); T(d,(496,36),au[:12],ft('n',14,700),fg,maxw=70); put(f'spine{k}',i,1)
# ---- letter blocks: they spell things if you look for it
for k,(ch,c) in enumerate(zip('WACINGUP',['#c8402c','#2f6fa0','#dba32c','#4b8f58']*2)):
    i,d=new(180,180,'#dcbc8c'); [d.line([(0,q),(180,q+r.uniform(-6,6))],fill='#d2b07e',width=2) for q in range(0,180,7)]; d.rounded_rectangle([12,12,168,168],16,outline=c,width=12); T(d,(90,88),ch,ft('s',104),c); put(f'blk{k}',i,1)
# ---- tins and boxes
def can(n,bg,fg,ac,t,sub,pic):
    i,d=new(720,300,bg); d.rectangle([0,0,720,22],fill=ac); d.rectangle([0,278,720,300],fill=ac)
    for ox in(0,360):
        d.ellipse([ox+50,40,ox+310,260],fill=fg); pic(d,ox+180,196); T(d,(ox+180,104),t,ft('l',62),bg,maxw=220); T(d,(ox+180,146),sub,ft('n',18,800),ac)
    put('can'+n,i,1)
can('0','#b7312a','#f6ead2','#2b2320','Tomatoes','PEELED & PROUD',lambda d,x,y:[d.ellipse([x+q-28,y-26,x+q+28,y+26],fill=c) for q,c in((-34,'#cf4030'),(34,'#cf4030'),(0,'#e0563c'))]); can('1','#2f6b4f','#f4ecd6','#d9a63a','Peas','ABOUT 412',lambda d,x,y:[d.ellipse([x+q*24-13,y-13+abs(q)*5,x+q*24+13,y+13+abs(q)*5],fill='#6ea84f') for q in(-2,-1,0,1,2)]); can('2','#274b6d','#f4ecd6','#c5392b','Night Cocoa','FOR SMALL HOURS',lambda d,x,y:(d.rounded_rectangle([x-34,y-24,x+30,y+30],8,fill='#c5392b'),d.arc([x+16,y-14,x+48,y+18],270,90,fill='#c5392b',width=7))); can('3','#e0a234','#3a2418','#b5382a','Baked Beans','SAY NOTHING',lambda d,x,y:[d.ellipse([x+q*26-16,y-11,x+q*26+16,y+11],fill='#b5562a') for q in(-1.5,-.5,.5,1.5)])
def cereal(n,bg,t,sub,c2):
    w,h=560,780; i,d=new(w,h,bg); [d.polygon([(w/2,h*.6),ang(w/2,h*.6,900,a),ang(w/2,h*.6,900,a+.15)],fill=c2) for a in np.arange(0,6.28,.3)]; T(d,(w/2,120),t,ft('c',110),'#fff7e2',maxw=w-50); T(d,(w/2,250),sub,ft('n',28,900),'#fff7e2'); d.pieslice([w*.12,h*.45,w*.88,h*.98],0,180,fill='#f3efe4'); d.ellipse([w*.12,h*.66,w*.88,h*.77],fill='#fdfbf4')
    for _ in range(70): a=r.uniform(0,6.28); q=r.random()**.5; x,y=w/2+q*w*.35*math.cos(a),h*.7+q*h*.045*math.sin(a)-r.uniform(0,16); c=r.choice(['#d94f3a','#e8a23a','#5d9e58','#4a86b8']); d.ellipse([x-20,y-15,x+20,y+15],fill=c); d.ellipse([x-7,y-5,x+7,y+4],fill='#fdfbf4')
    put(n,i,1)
cereal('cer0','#2f6fb0','ROUNDS','0% CORNERS','#3b80c4'); cereal('cer1','#d8492f','VROOM-Os','NOW WITH WHEELS','#e2603f')
i,d=new(240,780,'#24598f'); T(d,(120,60),'FACTS',ft('b',44),'#fff'); [d.rectangle([24,110+q*44,r.randint(120,216),118+q*44],fill='#dbe8f4') for q in range(14)]; put('cerside',i,1)
i,d=new(400,640,'#f3f1ea'); d.rectangle([0,0,400,150],fill='#2f7fb8'); T(d,(200,78),'MILK',ft('t',110),'#fff'); d.ellipse([60,250,340,480],fill='#fff',outline='#222',width=6); [d.ellipse([x,y,x+a,y+b],fill='#222') for x,y,a,b in((90,290,70,50),(230,270,60,80),(150,390,90,50))]; T(d,(200,560),'from a real cow (Doris)',ft('h',34),'#2f7fb8'); put('milk',i)
i,d=new(640,300,'#8fc4c0'); T(d,(320,130),'soft enough',ft('p',74),'#fff'); T(d,(320,220),'120 tissues · 3 ply · 0 judgement',ft('n',24,800),'#38605e'); put('tissue',i)
i,d=new(300,200,'#e9e4d8'); d.rectangle([0,0,300,60],fill='#c8402c'); T(d,(150,30),'SAFETY MATCHES',ft('b',26),'#fff'); star(d,150,128,54,'#c8402c',9,.6); T(d,(150,128),'40',ft('k',44),'#fff'); put('match',i,1)
# ---- wrapping paper
def wrap(n,bg,fn): i,d=new(360,360,bg); fn(d); put(n,i)
wrap('wrap0','#a92e27',lambda d:[star(d,x*60+(y%2)*30,y*52+20,13,'#f1d590') for x in range(7) for y in range(8)]); wrap('wrap1','#23513d',lambda d:[d.line([(q*36-360,0),(q*36,360)],fill=('#e9e0c8','#c5392b')[q%2],width=9) for q in range(21)]); wrap('wrap2','#e8dfc6',lambda d:[(d.polygon([(x*72+(y%2)*36,y*66),(x*72-18+(y%2)*36,y*66+44),(x*72+18+(y%2)*36,y*66+44)],fill='#2f6b4f')) for x in range(6) for y in range(6)]); wrap('wrap3','#28486c',lambda d:[d.ellipse([x*45+(y%2)*22-7,y*40-7,x*45+(y%2)*22+7,y*40+7],fill='#eef2f6') for x in range(9) for y in range(10)])
# ---- a child's drawings
def draw(n,bg,fn,w=480,h=360): i,d=new(w,h,bg); fn(d,w,h); put(n,i,.6)
def house(d,w,h): wob(d,[(60,330),(60,180),(200,180),(200,330),(60,330)],'#b5382a',9); wob(d,[(45,185),(130,95),(215,185)],'#2b2b30',9); wob(d,[(110,330),(110,260),(150,260),(150,330)],'#2f6fa0',8); [wob(d,[(x,330),(x,262),(x-22,300)],'#333',6) or wob(d,[(x,262),(x+22,300)],'#333',6) or d.ellipse([x-18,222,x+18,260],outline='#333',width=6) for x in(270,335,400)]; wob(d,[(10,338),(470,338)],'#4b8f58',12); star(d,410,70,44,'#f0b92e',10,.6); T(d,(170,40),'my hows',ft('g',52),'#333')
def cars(d,w,h):
    for x,y,c in((60,110,'#c22f22'),(200,190,'#2f7fb8'),(300,70,'#e6a823')): d.rounded_rectangle([x,y,x+140,y+46],12,fill=c); d.pieslice([x+30,y-34,x+110,y+40],180,360,fill=c); [d.ellipse([x+q-18,y+28,x+q+18,y+64],fill='#222') for q in(34,106)]
    T(d,(240,316),'THEY MOVE AT NITE',ft('g',50),'#333'); wob(d,[(20,280),(200,276),(460,284)],'#333',5)
def cat(d,w,h): d.ellipse([130,110,350,320],fill='#e8902c'); d.polygon([(150,160),(150,60),(220,120)],fill='#e8902c'); d.polygon([(330,160),(330,60),(260,120)],fill='#e8902c'); [d.ellipse([x-14,186,x+14,214],fill='#222') for x in(200,280)]; wob(d,[(215,250),(240,264),(265,250)],'#222',6); [wob(d,[(x,236),(x+k,226)],'#222',4) for x,k in((180,-90),(300,90))]; T(d,(240,36),'BISKIT (big)',ft('g',50),'#7a3b14')
draw('draw0','#fbf7ea',house); draw('draw1','#f5efdc',cars); draw('draw2','#eef3f1',cat)
def plan(d,w,h): wob(d,[(60,60),(240,50),(400,90),(410,220),(300,270),(250,180),(150,170),(90,280),(50,200),(60,60)],'#2f6fa0',10,3); star(d,240,50,22,'#c8402c'); T(d,(170,112),'START',ft('g',36),'#333'); T(d,(330,322),'do not vacume!!',ft('g',42),'#b5382a'); T(d,(410,160),'LOOP',ft('g',34),'#333')
draw('plan','#fbf7ea',plan)
# ---- on the walls
i,d=new(420,560,'#f7f3e8'); d.rectangle([0,0,420,130],fill='#b5382a'); T(d,(210,66),'DECEMBER',ft('b',52),'#fff'); 
for q in range(31): x,y=(q+2)%7,(q+2)//7; T(d,(50+x*54,180+y*66),str(q+1),ft('n',28,800),'#333'); (q<23) and d.line([(32+x*54,164+y*66),(68+x*54,196+y*66)],fill='#b5382a',width=5)
d.ellipse([50+5*54-28,180+3*66-28,50+5*54+28,180+3*66+28],outline='#2f6b4f',width=6) if False else None; put('cal',i)
def face(n,bg,fg):
    i,d=new(420,420,bg)
    for q in range(60): a=q*math.pi/30; d.line([ang(210,210,196,a),ang(210,210,196-(26 if q%5==0 else 10),a)],fill=fg,width=8 if q%5==0 else 3)
    for q in range(1,13): x,y=ang(210,210,144,q*math.pi/6-math.pi/2); T(d,(x,y),str(q),ft('a',44),fg)
    put(n,i)
face('clock','#f4eeda','#2a2622')
def paint_(n,w,h,fn): i,d=new(w,h,'#444'); fn(d,w,h); i=i.filter(ImageFilter.GaussianBlur(1.2)); put(n,i,1.5)
def sea(d,w,h): [d.line([(0,y),(w,y)],fill=tuple(int(a+(b-a)*y/h) for a,b in zip((236,170,110),(40,70,96)))) for y in range(h)]; [d.line([(r.uniform(0,w),y),(r.uniform(0,w),y)],fill=(220,190,150),width=2) for y in range(int(h*.55),h,6)]; d.polygon([(w*.45,h*.52),(w*.45,h*.2),(w*.62,h*.5)],fill='#f3ead8'); d.polygon([(w*.36,h*.53),(w*.66,h*.53),(w*.6,h*.6),(w*.42,h*.6)],fill='#5a2f22')
def hills(d,w,h): [d.line([(0,y),(w,y)],fill=tuple(int(a+(b-a)*y/h) for a,b in zip((120,160,190),(230,215,170)))) for y in range(h)]; [d.polygon([(0,h)]+[(x,h*(.4+k*.16)+math.sin(x/90+k*2)*30) for x in range(0,w+20,20)]+[(w,h)],fill=c) for k,c in enumerate(('#6f8f7f','#54765a','#3d5a3f'))]
def gran(d,w,h): d.rectangle([0,0,w,h],fill='#4f5a4b'); d.ellipse([w*.2,h*.62,w*.8,h*1.3],fill='#7a3b46'); d.ellipse([w*.32,h*.24,w*.68,h*.66],fill='#e0b898'); d.ellipse([w*.27,h*.14,w*.73,h*.42],fill='#d9d9d6'); [d.ellipse([w*x-26,h*.42-20,w*x+26,h*.42+20],outline='#2a2a2a',width=5) for x in(.42,.58)]; [d.ellipse([w*x-5,h*.42-5,w*x+5,h*.42+5],fill='#222') for x in(.42,.58)]; d.arc([w*.42,h*.46,w*.58,h*.57],20,160,fill='#8a3b34',width=5)
paint_('pic0',640,440,sea); paint_('pic1',640,440,hills); paint_('pic2',360,460,gran)
def poster(n,bg,t,fn,fg): i,d=new(440,640,bg); fn(d,440,640); T(d,(220,86),t,ft('b',64),fg,maxw=400); put(n,i)
poster('post0','#152238','SATURN',lambda d,w,h:(d.ellipse([110,220,330,440],fill='#d9a863'),[d.arc([20,285,420,385],k,k+200,fill='#efe0b8',width=14) for k in(-10,)],[star(d,r.uniform(0,w),r.uniform(120,h),4,'#fff',4,.3) for _ in range(40)]),'#efe0b8'); poster('post1','#e6a823','GRAND PRIX\nDU SALON',lambda d,w,h:(d.polygon([(0,h),(w,h*.5),(w,h)],fill='#c22f22'),d.rounded_rectangle([70,400,370,480],24,fill='#1d3f56'),d.pieslice([140,330,290,470],180,360,fill='#1d3f56'),[d.ellipse([x-42,440,x+42,524],fill='#111') for x in(140,300)]),'#1d3f56')
# ---- the road mat in the bedroom (seen from above)
i,d=new(1400,1000,'#6fae62'); 
for _ in range(1600): x,y=r.uniform(0,1400),r.uniform(0,1000); d.line([(x,y),(x+4,y)],fill=r.choice(['#68a65b','#78b66b']),width=2)
rd=[(130,130),(1270,130),(1270,870),(130,870)]
def road(p,w=120): d.line(p,fill='#4a4d52',width=w,joint='curve'); [d.ellipse([x-w/2,y-w/2,x+w/2,y+w/2],fill='#4a4d52') for x,y in p]
def dash(p):
    for (a,b),(c,e) in zip(p,p[1:]):
        L=math.dist((a,b),(c,e)); n=int(L/60)
        for q in range(n): t0,t1=(q+.25)/n,(q+.7)/n; d.line([(a+(c-a)*t0,b+(e-b)*t0),(a+(c-a)*t1,b+(e-b)*t1)],fill='#f2e9c9',width=7)
P1=rd+[rd[0]]; P2=[(700,130),(700,500),(1270,500)]; P3=[(130,560),(430,560),(430,870)]; [road(p) for p in(P1,P2,P3)]; [dash(p) for p in(P1,P2,P3)]
d.ellipse([850,600,1150,780],fill='#5aa7cf',outline='#d9c793',width=12)
for x,y,w,h,c,t in((230,230,150,130,'#c8402c','FIRE'),(440,230,190,130,'#e6c04a','SCHOOL'),(800,230,170,180,'#dfe6ea','HOSPITAL'),(1010,230,180,120,'#b98fc6','CINEMA'),(230,640,120,150,'#d98a4a','BAKERY'),(500,620,130,160,'#7fb0c9','BANK')): d.rectangle([x+8,y+10,x+w+8,y+h+10],fill='#4f8a47'); d.rectangle([x,y,x+w,y+h],fill=c); d.rectangle([x+12,y+12,x+w-12,y+h-12],outline='#fff',width=5); T(d,(x+w/2,y+h/2),t,ft('n',30,900),'#26282c',maxw=w-34)
[d.ellipse([x-28,y-28,x+28,y+28],fill='#3f8a44') for x,y in((560,440),(610,400),(480,430),(900,470) if False else (330,460),(1160,640),(800,820) if False else (780,640),(560,560) if False else (250,450))]; put('mat',i,2.4)
i,d=new(700,460,'#e6e0d0'); T(d,(350,50),'The Evening Hour',ft('a',64),'#222'); d.line([(20,90),(680,90)],fill='#222',width=3); T(d,(350,120),'LOCAL TOYS FOUND "NOT WHERE I LEFT THEM"',ft('s',26),'#222'); d.rectangle([250,150,450,300],fill='#8b8578'); [d.line([(20+c*225,y),(20+c*225+r.randint(170,205),y)],fill='#77726a',width=4) for c in range(3) for y in range(156,446,13) if not (c==1 and y<310)]; put('news',i)
for k,(n,c) in enumerate((('A','#222'),('7','#b5382a'),('K','#222'),('Q','#b5382a'))): 
    i,d=new(180,250,'#f7f4ea'); d.rounded_rectangle([3,3,176,246],12,outline='#c9c3b2',width=3); T(d,(28,32),n,ft('a',40),c); T(d,(152,218),n,ft('a',40),c); star(d,90,125,42,c,4 if k%2 else 5,.5); put(f'cardf{k}',i)
i,d=new(700,90,'#e3b85a'); [d.line([(20+q*11,90),(20+q*11,90-(46 if q%5==0 else 26))],fill='#2a2015',width=3) for q in range(61)]; [T(d,(20+q*55,24),str(q),ft('n',24,800),'#2a2015') for q in range(13)]; put('ruler',i,1)
i,d=new(620,150,'#f4f6f5'); d.rectangle([0,0,170,150],fill='#2f86c9'); T(d,(84,76),'BRUSH!',ft('t',40),'#fff'); T(d,(390,62),'Minty Midnight',ft('p',50),'#2f86c9'); T(d,(390,118),'tastes like getting away with it',ft('n',22,700),'#2f86c9'); put('paste',i)
i,d=new(420,300,'#efe9da'); T(d,(210,60),'GRAPES',ft('s',46),'#5b3a72'); [d.ellipse([210+x*34-20,130+y*30-20,210+x*34+20,130+y*30+20],fill='#7b4a96') for y in range(5) for x in np.arange(-(4-y)/2,(4-y)/2+.1)]; put('crate',i,1)
i,d=new(360,360,'#fbe873'); T(d,(180,170),'Milk\nEggs\nWHO KEEPS\nMOVING THE\nCARS??',ft('h',58),'#333',maxw=320); put('note',i)
i,d=new(360,360,'#9fd8c2'); T(d,(180,170),'not me\n- Dad',ft('g',80),'#333'); put('note2',i)
# ---- shelve them all
items=[(n,i.resize((int(i.width*.84),int(i.height*.84)),Image.LANCZOS)) if n in('mat','cer0','cer1','cerside','milk','post0','post1','news') else (n,i) for n,i in items]
items.sort(key=lambda t:-t[1].height); x=y=0; rowh=0; G=8
for n,i in items:
    w,h=i.size
    if x+w+G>W: x=0; y+=rowh+G; rowh=0
    assert y+h<=H,(n,y,h); S.paste(i,(x,y)); D[n]=[(x+1)/W,1-(y+h-1)/H,(w-2)/W,(h-2)/H]; x+=w+G; rowh=max(rowh,h)
print('used',y+rowh,'of',H); S.save('/home/user/race/game/public/tex/art_a.webp',quality=86,method=6); json.dump(D,open('/home/user/race/game/bake/art.json','w')); S.resize((1600,1200)).save('/tmp/art.jpg',quality=85); import os; print(os.path.getsize('/home/user/race/game/public/tex/art_a.webp')//1024,'KB')
