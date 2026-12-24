# Everything painted and printed in the museum: the mural, the paintings, writing on the walls of the tomb, coffins, labels, crates.
from artkit import *
def blur(i,q): return i.filter(ImageFilter.GaussianBlur(q))
def brush(i,n=2600,l=22,seed=3,k=.10):      # strokes of a dry brush over a picture
    q=random.Random(seed); d=ImageDraw.Draw(i,'RGBA'); p=i.load()
    for _ in range(n): x,y=q.randrange(i.width),q.randrange(i.height); c=p[x,y]; a=q.uniform(-.5,.5); f=1+q.uniform(-k,k); d.line([(x,y),(x+math.cos(a)*l,y+math.sin(a)*l)],fill=tuple(int(max(0,min(255,v*f))) for v in c[:3])+(170,),width=q.choice((3,5,7)))
    return i
# the great mural: long-necks, a volcano, a very early traffic jam
i,d=grad(1500,560,'#e8a860','#f3dca0'); el(d,1120,150,74,74,'#fbeec0'); i=blur(i,3); d=ImageDraw.Draw(i)
d.polygon([(0,330),(180,240),(330,300),(470,230),(640,320),(900,250),(1120,330),(1320,260),(1500,320),(1500,560),(0,560)],fill='#a8764e'); d.polygon([(560,360),(740,110),(800,110),(1000,360)],fill='#6a4434'); d.polygon([(740,110),(800,110),(812,150),(786,190),(770,150),(748,210),(730,140)],fill='#e8542a'); [el(d,770+a*34+q*9,92-q*26,40+q*9,24+q*5,c) for q,c,a in((0,'#8a6a5a',.2),(1,'#9a7a68',.6),(2,'#b09080',1.3))]
d.polygon([(0,400),(300,370),(700,400),(1100,372),(1500,404),(1500,560),(0,560)],fill='#6f7f46'); d.ellipse([520,430,1010,540],fill='#5f98a0'); d.ellipse([560,440,960,470],fill='#a8ccc4')
def fern(x,y,q,c): [d.line([ang(x,y,0,0),ang(x,y,q,-math.pi/2+a)],fill=c,width=max(3,int(q*.09))) or [d.line([ang(x,y,q*b,-math.pi/2+a),ang(*ang(x,y,q*b,-math.pi/2+a),q*.26,-math.pi/2+a+s*.9)],fill=c,width=max(2,int(q*.05))) for b in(.4,.55,.7,.85) for s in(-1,1)] for a in(-1.1,-.65,-.2,.25,.7,1.15)]
def palm(x,y,h,c='#6a4a2c'): d.line([(x,y),(x+h*.08,y-h*.5),(x+h*.03,y-h)],fill=c,width=max(6,int(h*.07))); [d.line([(x+h*.03,y-h),ang(x+h*.03,y-h,h*.24,a),(x+h*.03+math.cos(a)*h*.5,y-h+abs(math.cos(a))*h*.16+math.sin(a)*h*.2)],fill='#4a6a34',width=max(5,int(h*.05))) for a in(-.2,-.9,-1.6,-2.3,-2.95,.3,3.4)]
for x,y,h in((90,430,190),(210,410,150),(1400,430,210),(1290,404,140)): palm(x,y,h)
def longneck(x,y,q,c): d.polygon([(x-q*2.2,y+q*.42),(x-q*.8,y-q*.32),(x-q*.5,y+q*.42)],fill=c); el(d,x,y,q*1.0,q*.62,c); d.line([(x+q*.6,y-q*.1),(x+q*1.2,y-q*.8),(x+q*1.55,y-q*1.7)],fill=c,width=int(q*.42),joint='curve'); el(d,x+q*1.72,y-q*1.78,q*.34,q*.2,c); [d.rectangle([x+a*q-q*.16,y+q*.3,x+a*q+q*.16,y+q*1.1],fill=shade(c,.86 if k%2 else 1)) for k,a in enumerate((-.62,-.3,.34,.68))]; el(d,x+q*1.78,y-q*1.84,q*.05,q*.05,'#222')
longneck(330,430,74,'#8a7a5a'); longneck(1130,440,92,'#7a8a6a'); longneck(640,404,34,'#96845f'); car(d,888,478,64,'#c22f22','#f0e6d0','1'); [d.line([(800-q*20,470+q*9),(700-q*30,470+q*9)],fill='#fbeec0',width=4) for q in range(3)]
for x,y,q in((40,560,120),(200,556,80),(460,566,96),(1080,566,90),(1230,560,120),(1450,566,110),(760,570,60)): fern(x,y,q,'#42602e')
put('mural',brush(i,5200,26,4))
# paintings, with their frames
def frame(n,i,c='#b98a34',m=34,seed=1):
    i=wear(brush(i,1500,18,seed,.09),.05,seed); W,H=i.width+2*m,i.height+2*m; f,d=new(W,H,c); [d.rectangle([k,k,W-1-k,H-1-k],outline=shade(c,1.35 if (k//3)%4==0 else .62 if (k//3)%4==2 else 1.0),width=3) for k in range(0,m,3)]
    for x,y in((m*.5,m*.5),(W-m*.5,m*.5),(m*.5,H-m*.5),(W-m*.5,H-m*.5),(W/2,m*.5),(W/2,H-m*.5)): star(d,x,y,m*.46,shade(c,1.4),8,.7)
    f.paste(i,(m,m)); put(n,f)
i,d=grad(330,440,'#7f9a7a','#5a6a48'); [d.polygon([(0,230),(90,170),(150,220),(330,150),(330,300),(0,300)],fill='#6f8a72')]; d.line([(20,300),(120,240),(60,200)],fill='#b8a878',width=9); bear(d,165,250,120,'#a8703c','#e0b888'); d.polygon([(30,440),(60,340),(130,330),(165,360),(200,330),(270,340),(300,440)],fill='#3a2a1c'); el(d,150,410,34,16,'#a8703c'); el(d,186,404,36,16,'#a8703c'); d.polygon([(90,110),(240,110),(262,240),(240,170),(200,122),(130,122),(92,170),(68,240)],fill='#2c1c12'); frame('p0',i,seed=1)
i,d=grad(520,370,'#16265e','#2f5fa0'); rq=random.Random(3)
for x,y,q in((90,80,34),(190,50,24),(290,110,30),(60,180,22),(400,150,26),(250,190,20)): [d.arc([x-q-k*7,y-q-k*7,x+q+k*7,y+q+k*7],rq.randrange(360),rq.randrange(360)+240,fill=c,width=5) for k,c in enumerate(('#ffe27a','#f2c840','#8ab8e0','#5a90d0'))]; el(d,x,y,q*.5,q*.5,'#fff3b0')
el(d,455,70,40,40,'#ffd84a'); el(d,470,62,32,32,'#24407a'); [d.arc([140+k*10,120+k*8,360-k*10,250-k*8],180,20,fill=('#9cc4ea','#6a9ad4','#e8f0d8')[k%3],width=7) for k in range(6)]
d.polygon([(0,290),(150,250),(300,280),(520,236),(520,370),(0,370)],fill='#1f3a5a'); d.polygon([(40,370),(58,150),(74,70),(92,160),(112,370)],fill='#142a22'); [(d.rectangle([x,300-h,x+30,330],fill='#2a4a7a'),d.polygon([(x-4,300-h),(x+15,280-h),(x+34,300-h)],fill='#1a2a4a'),d.rectangle([x+9,308-h,x+20,320-h],fill='#ffd84a')) for x,h in((190,10),(230,22),(300,6),(420,14))]; car(d,330,342,42,'#e8a02c','#fff','2'); frame('p1',i,'#8a6424',seed=2)
i,d=new(320,410,'#14100e'); duck(d,140,230,130,'#e8b82c'); d.polygon([(110,150),(250,96),(292,170),(270,210),(214,140),(120,196)],fill='#3f7ab8'); d.polygon([(262,120),(330,190),(300,330),(272,220)],fill='#d8b23c'); el(d,196,262,13,15,'#f7f4ea'); el(d,192,258,4,4,'#ffffff'); frame('p2',i,'#6a4a20',seed=3)
i,d=grad(340,440,'#e0662a','#f0b050'); [d.line([(0,40+k*20+math.sin(k)*8),(110,30+k*22),(230,60+k*18),(340,34+k*21)],fill=('#c23a1e','#f2c860','#e88a3a')[k%3],width=9,joint='curve') for k in range(8)]; d.polygon([(0,230),(340,190),(340,300),(0,330)],fill='#2a3f6a'); d.polygon([(0,440),(0,330),(340,215),(340,265),(90,440)],fill='#8a4a2a'); d.line([(0,322),(340,206)],fill='#5a2a1a',width=8); robot(d,180,290,96,'#6f8a94','#c9b070','#fff'); el(d,180,245,13,22,'#1a1412'); [el(d,180+s*62,240,15,24,'#c9b070') for s in(-1,1)]; frame('p3',i,'#4a3420',seed=4)
i,d=new(420,330,'#3a2a1e'); d.rectangle([0,230,420,330],fill='#7a5230'); el(d,150,235,120,24,'#c9ccd2'); el(d,150,230,100,18,'#e6e8ec'); [el(d,x,y,q,q,c) for x,y,q,c in((110,190,42,'#c22f22'),(180,196,38,'#e8a02c'),(146,150,34,'#6f9a3c'))]; [d.line([(x,y-q),(x+4,y-q-16)],fill='#4a2f1a',width=4) for x,y,q in((110,190,42),(146,150,34))]; d.rectangle([286,160,300,260],fill='#d9a63a'); [el(d,293+s*26,146,22,18,None,'#d9a63a',10) for s in(-1,1)]; el(d,350,250,40,12,'#241810'); frame('p4',i,'#a87a2c',seed=5)
i,d=new(480,300,'#efe8d8'); d.arc([60,40,280,260],0,360,fill='#ee6a1f',width=34); d.rectangle([20,226,460,256],fill='#ee6a1f'); d.rectangle([340,40,440,140],fill='#2a5da8'); d.line([(300,20),(330,280)],fill='#17181a',width=10); frame('p5',i,'#17181a',16,seed=6)
def catface(d,x,y,q,c='#d8a24a',c2='#1f5f7a'):
    [d.polygon([(x+s*q*.82,y-q*.2),(x+s*q*.72,y-q*1.15),(x+s*q*.18,y-q*.72)],fill=c) for s in(-1,1)]; [d.polygon([(x+s*q*.70,y-q*.4),(x+s*q*.66,y-q*.92),(x+s*q*.36,y-q*.66)],fill=c2) for s in(-1,1)]; el(d,x,y,q*.86,q*.78,c); [(d.polygon([(x+s*q*.12,y-q*.02),(x+s*q*.40,y-q*.24),(x+s*q*.72,y-q*.10),(x+s*q*.42,y+q*.10)],fill='#f7f0dc'),el(d,x+s*q*.40,y-q*.07,q*.10,q*.14,'#17181a'),d.line([(x+s*q*.12,y-q*.02),(x+s*q*.40,y-q*.27),(x+s*q*.72,y-q*.10),(x+s*q*.98,y+q*.02)],fill='#17181a',width=max(3,int(q*.06)))) for s in(-1,1)]; d.polygon([(x-q*.10,y+q*.20),(x+q*.10,y+q*.20),(x,y+q*.32)],fill='#8a3a2a'); [d.line([(x+s*q*.2,y+q*.36+k*q*.09),(x+s*q*.95,y+q*(.24+k*.14))],fill='#17181a',width=max(2,int(q*.025))) for s in(-1,1) for k in(0,1,2)]
i,d=grad(340,440,'#4a2a22','#1c1210'); d.polygon([(40,440),(70,270),(270,270),(300,440)],fill='#1f2f6a'); [d.line([(170,290+k*30),(110,300+k*30)],fill='#e8c04a',width=6) or el(d,186,296+k*30,8,8,'#e8c04a') for k in range(5)]; catface(d,170,190,104,'#8a8d92','#c9a0a0'); d.polygon([(40,130),(170,20),(300,130),(250,100),(90,100)],fill='#17181a'); star(d,170,70,20,'#d23a2c'); [el(d,170+s*110,290,34,18,'#e8c04a') for s in(-1,1)]; frame('p6',i,'#c49a3a',seed=7)
i,d=grad(460,340,'#c9d4dc','#eef0ea'); [d.polygon([(0,150+k*46),(120,120+k*50),(260,160+k*44),(460,110+k*52),(460,340),(0,340)],fill=c) for k,c in enumerate(('#a9bcc8','#c8d4d8','#e4e8e4'))]; d.polygon([(130,340),(200,210),(250,196),(330,340)],fill='#3a3028'); robot(d,228,150,40,'#2a3a3a','#4a3a2a','#ddd'); d.line([(262,140),(284,204)],fill='#5a3a20',width=5); frame('p7',i,'#7a5a2c',seed=8)
# the tomb: writing on the stones, and coffins
GL=['key','car','cat','duck','bowl','eye','wave','sun','feather','bone','star','hand']
def glyph(d,g,x,y,q,c):
    w=max(3,int(q*.13)); L=lambda P:d.line(P,fill=c,width=w,joint='curve')
    if g=='key': [el(d,x+s*q*.26,y-q*.45,q*.24,q*.20,None,c,w) for s in(-1,1)]; L([(x,y-q*.4),(x,y+q*.7)]); L([(x,y+q*.6),(x+q*.25,y+q*.6)])
    if g=='car': d.polygon([(x-q*.8,y+q*.25),(x-q*.8,y-q*.05),(x-q*.4,y-q*.10),(x-q*.2,y-q*.42),(x+q*.25,y-q*.42),(x+q*.45,y-q*.08),(x+q*.8,y),(x+q*.8,y+q*.25)],fill=c); [el(d,x+a*q,y+q*.3,q*.2,q*.2,c) for a in(-.45,.45)]
    if g=='cat': d.polygon([(x-q*.35,y+q*.75),(x-q*.42,y),(x-q*.1,y-q*.35),(x-q*.2,y-q*.85),(x,y-q*.65),(x+q*.2,y-q*.85),(x+q*.22,y-q*.4),(x+q*.3,y+q*.2),(x+q*.36,y+q*.75)],fill=c); L([(x+q*.36,y+q*.7),(x+q*.62,y+q*.5),(x+q*.55,y+q*.1)])
    if g=='duck': el(d,x-q*.1,y+q*.2,q*.55,q*.34,c); el(d,x+q*.32,y-q*.28,q*.25,q*.25,c); d.polygon([(x+q*.5,y-q*.38),(x+q*.85,y-q*.25),(x+q*.5,y-q*.15)],fill=c)
    if g=='bowl': d.pieslice([x-q*.6,y-q*.6,x+q*.6,y+q*.6],0,180,fill=c); d.rectangle([x-q*.72,y-q*.10,x+q*.72,y+q*.04],fill=c)
    if g=='eye': L([(x-q*.7,y),(x-q*.3,y-q*.3),(x+q*.3,y-q*.3),(x+q*.7,y),(x+q*.3,y+q*.22),(x-q*.3,y+q*.22),(x-q*.7,y)]); el(d,x,y-q*.03,q*.18,q*.18,c); L([(x-q*.1,y+q*.22),(x-q*.2,y+q*.7)]); L([(x+q*.2,y+q*.22),(x+q*.5,y+q*.6)])
    if g=='wave': [L([(x-q*.7+k*q*.28,y+b*q*.4+(q*.13 if k%2 else -q*.13)) for k in range(6)]) for b in(-1,0,1)]
    if g=='sun': el(d,x,y,q*.42,q*.42,c); [L([ang(x,y,q*.55,a*math.pi/4),ang(x,y,q*.78,a*math.pi/4)]) for a in range(8)]
    if g=='feather': d.polygon([(x-q*.1,y+q*.75),(x-q*.3,y-q*.2),(x,y-q*.8),(x+q*.3,y-q*.2),(x+q*.1,y+q*.75)],fill=c)
    if g=='bone': L([(x-q*.5,y),(x+q*.5,y)]); [el(d,x+s*q*.6,y+e*q*.14,q*.18,q*.18,c) for s in(-1,1) for e in(-1,1)]
    if g=='star': star(d,x,y,q*.7,c)
    if g=='hand': d.rectangle([x-q*.3,y,x+q*.3,y+q*.6],fill=c); [d.rectangle([x-q*.3+k*q*.16,y-q*.6+abs(k-1.5)*q*.1,x-q*.3+k*q*.16+q*.1,y],fill=c) for k in range(4)]; L([(x+q*.3,y+q*.3),(x+q*.6,y)])
def stones(w,h,c='#c9a66a',seed=2):
    i,d=new(w,h,c); q=random.Random(seed); bh=h/5
    for a in range(5):
        x=-q.uniform(0,140)
        while x<w: L=q.uniform(130,240); k=q.uniform(.86,1.08); d.rectangle([x,a*bh,x+L,(a+1)*bh],fill=shade(c,k)); d.rectangle([x,a*bh,x+L,(a+1)*bh],outline=shade(c,.62),width=3); x+=L
    return i,d
i,d=stones(1200,480); 
for a in range(3):
    y=70+a*122; d.rectangle([0,y-56,1200,y-50],fill='#6a3a22'); [glyph(d,r.choice(GL),52+k*92,y+4,38,r.choice(('#7a2f1e','#1f5f6a','#3a2a1a','#7a2f1e'))) for k in range(13)]
d.rectangle([0,372,1200,378],fill='#6a3a22'); [(d.rectangle([k*50,384,k*50+25,470],fill='#1f5f6a'),d.rectangle([k*50+25,384,k*50+50,470],fill='#b8562a')) for k in range(24)]; put('glyphs',wear(brush(i,1500,8,5,.06),.09,5))
i,d=stones(900,300,seed=9); 
for k,x in enumerate((90,270,450,630,810)): (catface(d,x,118,64) if k%2==0 else car(d,x,120,74,'#7a2f1e','#d8b070','')); 
[d.line([(x+math.sin(q)*4,190+q*9),(x,190+(q+1)*9)],fill='#3a2a1a',width=5) for x in(180,360,540,720) for q in range(6)]; [glyph(d,GL[(k*5)%12],60+k*78,246,26,'#1f5f6a') for k in range(11)]; put('frieze',wear(brush(i,900,8,6,.06),.09,6))
for n,(a,b,kd) in enumerate((('#d9a23a','#1f5f8a','cat'),('#c98a3a','#7a2f1e','bear'))):
    i,d=new(300,640,a); [d.rectangle([0,250+k*26,300,250+k*26+12],fill=(b,'#f0e0b0','#1f6a4a')[k%3]) for k in range(15)]; d.rectangle([118,250,182,640],fill='#f0e0b0'); [glyph(d,GL[(k*7+n*3)%12],150,282+k*60,24,'#3a2a1a') for k in range(6)]; d.polygon([(30,250),(48,60),(150,14),(252,60),(270,250)],fill=b); [d.line([(46+k*4,70+k*30),(254-k*4,70+k*30)],fill='#e8c04a',width=7) for k in range(6)]; el(d,150,140,84,84,a); catface(d,150,146,76,a,'#1f5f7a') if kd=='cat' else bear(d,150,170,72,'#a8703c','#e0b888'); [d.line([(150+s*120,300),(150-s*60,240)],fill=shade(a,.7),width=22) for s in(-1,1)]; [el(d,150+s*66,238,20,20,shade(a,1.2)) for s in(-1,1)]; d.rectangle([4,4,295,635],outline=shade(a,.55),width=8); put(f'sarc{n}',wear(i,.08,n+3))
i,d=new(700,200,'#d9a23a'); [d.rectangle([0,k*50,700,k*50+16],fill=('#1f5f8a','#7a2f1e','#1f6a4a','#1f5f8a')[k]) for k in range(4)]; [glyph(d,GL[(k*5+2)%12],50+k*66,84,22,'#3a2a1a') for k in range(10)]; put('sarcs',wear(i,.08,8))
# labels
def label(n,w,h,t,sub,c='#f3ead2',c2='#3a2216',f='a',f2='h',k=.30):
    i,d=new(w,h,c); d.rectangle([7,7,w-8,h-8],outline=c2,width=max(3,h//60)); T(d,(w/2,h*(.36 if sub else .5)),t,ft(f,h*k),c2,maxw=w*.88); 
    if sub: T(d,(w/2,h*.74),sub,ft(f2,h*k*.62),c2,maxw=w*.88)
    put(n,i)
label('l_dino',900,330,'THE VERY LONG LIZARD','one hundred and fifty million years old,\nand still nobody has found its other end','#1c2a26','#f0dca8','a','h',.24)
label('l_touch',460,220,'PLEASE\nDO NOT TOUCH','','#f3ead2','#8a2f2a','a',k=.27)
label('l_tomb',760,260,'THE TOMB OF THE CAT KING','he is only sleeping. he always was.','#2a1c10','#e8c04a','a','h',.24)
label('l_jewel',620,240,'THE BIG ONE','do not even think about it','#17181a','#f3ead2','a','h',.32)
label('l_moon',420,220,'MOON ROCK','slightly used','#f3ead2','#1c2a5a','a','h',.28)
label('l_wet',300,420,'WET\nFLOOR','','#ffd23f','#17181a','s',k=.2)
label('l_thinker',460,190,'THE THINKER','he has forgotten what','#d9d4c8','#2a2420','a','h',.30); label('l_venus',460,190,'BUNNY OF MILO','the arms are in the post','#d9d4c8','#2a2420','a','h',.30); label('l_armour',460,190,'SIR SQUEAKSALOT','oiled twice a year','#d9d4c8','#2a2420','a','h',.30)
i,d=new(620,260,'#ffd23f'); d.rectangle([8,8,611,251],outline='#17181a',width=9); el(d,130,130,88,88,'#fff','#c22f22',18); car(d,130,134,56,'#17181a','#fff',''); d.line([(70,70),(190,190)],fill='#c22f22',width=18); T(d,(410,130),'NO DRIVING\nON THE\nDINOSAUR',ft('s',62),'#17181a',maxw=350); put('l_drive',i)
i,d=new(420,160,'#0e7a46'); d.rectangle([5,5,414,154],outline='#d8ffe8',width=5); T(d,(270,82),'EXIT',ft('t',104),'#d8ffe8',maxw=240); d.polygon([(24,80),(80,34),(80,62),(134,62),(134,98),(80,98),(80,126)],fill='#d8ffe8'); put('exit',i)
for n,(t,c,g) in enumerate((('LIZARDS','#8a2f2a','bone'),('EGYPT','#1f5f7a','cat'),('TREASURE','#5a3a86','key'),('PICTURES','#2f5a3a','sun'))):
    i,d=new(220,760,c); d.polygon([(0,760),(110,690),(220,760)],fill='#2a2420'); d.rectangle([12,12,207,676],outline='#e8c04a',width=5); glyph(d,g,110,110,64,'#e8c04a'); L=t; [T(d,(110,212+k*(56 if len(L)>7 else 62)),ch,ft('a',62),'#f3ead2') for k,ch in enumerate(L)]; put(f'ban{n}',i)
# crates, a plan of the building, the round window, a shield
for n,(t,sub) in enumerate((('FRAGILE','THIS WAY UP'),('BONES','ASSORTED'),('MOON','1 OF 1'))):
    i,d=new(420,420,'#b98a52'); [d.rectangle([0,k*70,420,k*70+66],fill=shade('#b98a52',r.uniform(.88,1.08))) for k in range(6)]; [d.rectangle([a,0,a+46,420],fill='#a87842') for a in(0,374)]; [d.rectangle([0,a,420,a+46],fill='#a87842') for a in(0,374)]; [el(d,x,y,5,5,'#4a3420') for x in(22,398) for y in(22,140,280,398)]
    T(d,(210,176),t,ft('s',84),'#3a1a14',maxw=300); T(d,(210,254),sub,ft('s',42),'#3a1a14',maxw=300); [d.polygon([(x,290),(x-24,326),(x-9,326),(x-9,356),(x+9,356),(x+9,326),(x+24,326)],fill='#3a1a14') for x in(150,270)]; put(f'crate{n}',wear(brush(i,900,30,n,.06),.05,n))
i,d=new(420,560,'#7a1f2a'); d.polygon([(30,30),(390,30),(390,330),(210,530),(30,330)],fill='#f3ead2'); d.polygon([(50,50),(210,50),(210,500),(50,322)],fill='#1f3f7a'); catface(d,130,190,54,'#e8c04a','#7a1f2a'); [glyph(d,'key',300,150+k*120,46,'#7a1f2a') for k in range(2)]; put('shield',i)
i,d=new(1000,240,'#c8622a'); d.rectangle([0,0,1000,30],fill='#1c1410'); d.rectangle([0,210,1000,240],fill='#1c1410'); [(car(d,90+k*166,118,58,'#1c1410','#c8622a','') if k%2==0 else duck(d,86+k*166,112,46,'#1c1410')) for k in range(6)]; [d.line([(k*25,40),(k*25+12,52),(k*25+25,40)],fill='#1c1410',width=4) for k in range(40)]; put('greek',wear(i,.05,11))
i,d=new(500,360,'#e8e2d2'); d.rectangle([10,10,489,349],outline='#3a4a5a',width=5); [d.rectangle(b,outline='#3a4a5a',width=5) for b in((40,40,230,170),(240,40,460,120),(40,180,170,320),(180,240,460,320))]; T(d,(135,105),'LIZARDS',ft('o',30),'#8a2f2a'); T(d,(350,80),'JEWELS',ft('o',30),'#5a3a86'); T(d,(105,250),'TOMB',ft('o',30),'#1f5f7a'); T(d,(320,280),'YOU ARE HERE (PROBABLY)',ft('h',26),'#3a4a5a'); el(d,220,190,9,9,'#c22f22'); put('plan',i)
shelve('museum',2560,2560)
