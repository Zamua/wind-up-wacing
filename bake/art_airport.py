# Everything printed or lit up in the airport: the big board, signs, travel posters, stickers for suitcases, boxes, the airline's paint, and what the scanner sees.
from artkit import *
Y_='#f6c21c'; K_='#15171b'; W_='#f7f4ec'; B_='#1c4f8a'
def border(d,w,h,c,k=8,q=14): rr(d,k/2,k/2,w-1-k/2,h-1-k/2,q,None,c,k)
def arrow(d,x,y,q,a,c):
    P=lambda u,v:(x+(u*math.cos(a)-v*math.sin(a))*q,y+(u*math.sin(a)+v*math.cos(a))*q); d.polygon([P(1,0),P(.1,-.78),P(.1,-.3),P(-1,-.3),P(-1,.3),P(.1,.3),P(.1,.78)],fill=c)
def plane(d,x,y,q,a,c):      # from above
    P=lambda u,v:(x+(u*math.cos(a)-v*math.sin(a))*q,y+(u*math.sin(a)+v*math.cos(a))*q)
    d.polygon([P(1,0),P(.82,-.1),P(.3,-.12),P(-.12,-.95),P(-.34,-.95),P(-.12,-.12),P(-.66,-.09),P(-.86,-.36),P(-1,-.36),P(-.9,0),P(-1,.36),P(-.86,.36),P(-.66,.09),P(-.12,.12),P(-.34,.95),P(-.12,.95),P(.3,.12),P(.82,.1)],fill=c)
def keyicon(d,x,y,q,c,w=None):
    w=w or max(4,int(q*.2)); [el(d,x+s*q*.42,y-q*.42,q*.38,q*.32,None,c,w) for s in(-1,1)]; d.line([(x,y-q*.42),(x,y+q)],fill=c,width=w)
# the board: tonight's flights go to every place there is to race
i,d=new(1180,620,'#0c0d10'); d.rectangle([0,0,1180,78],fill='#1b1d22'); plane(d,52,40,34,-.5,Y_); T(d,(300,41),'DEPARTURES',ft('o',50),Y_); T(d,(1080,41),'23:52',ft('v',64),W_)
q=random.Random(6); rows=[('00:05','LIVING ROOM','1','BOARDING'),('00:10','KITCHEN','2','ON TIME'),('00:15','BATHTUB','3','WET'),('00:25','BACKYARD','5','ON TIME'),('00:30','ATTIC','6','UPSTAIRS'),('00:40','GARAGE','7','OIL CHANGE'),('00:55','BOWLING','9','ROLLING'),('01:10','LAUNDROMAT','10','SPINNING'),('01:15','MOVIES','11','SHHH'),('01:20','MUSEUM','14','CLOSED?'),('06:30','HOME','16','LAST CALL')]
for k,(a,b,c,e) in enumerate(rows):
    y=108+k*47
    for x,t,n,col in((24,a,5,Y_),(210,b,14,W_),(720,c.rjust(2),2,Y_),(840,e,10,'#ff7a5a' if e in('CLOSED?','LAST CALL','WET') else '#8ae0a0')):
        t=t.ljust(n)
        for j,ch in enumerate(t[:n]): X=x+j*33; d.rectangle([X,y-20,X+30,y+20],fill='#191b20'); d.line([(X,y),(X+30,y)],fill='#07080a',width=2); d.text((X+15,y),ch,font=ft('v',44),fill=col,anchor='mm')
put('board',i)
# signs that are lit from behind
def sign(n,w,h,txt,f=64,c=Y_,k=K_,arr=None,ic=None,tx=None):
    i,d=new(w,h,c); x0=h if arr is not None else 0; x1=w-(h if ic else 0)
    if arr is not None: arrow(d,h*.5,h*.5,h*.32,arr,k)
    if ic: ic(d,w-h*.5,h*.5,h*.34,k)
    T(d,((x0+x1)/2,h/2+2),txt,ft('o',f),k,maxw=x1-x0-24); put(n,i)
bag=lambda d,x,y,q,k:(rr(d,x-q*.9,y-q*.45,x+q*.9,y+q*.85,q*.18,k),rr(d,x-q*.36,y-q*.85,x+q*.36,y-q*.3,q*.14,None,k,max(3,int(q*.16))))
sign('claim',760,130,'BAGGAGE CLAIM',74,ic=bag); sign('claim3',300,190,'3',150,ic=bag); sign('gate',420,150,'GATE 16',84,arr=0); sign('toapron',520,130,'TO THE PLANES',56,arr=math.pi,ic=lambda d,x,y,q,k:plane(d,x,y,q*1.3,-.8,k)); sign('exit',420,150,'EXIT',104,'#0e7a46','#d8ffe8',math.pi); sign('staff',460,120,'STAFF ONLY',64,'#b8261c',W_); sign('lost',560,130,'LOST + FOUND',66,B_,W_); sign('nothing',620,130,'NOTHING TO DECLARE',54,'#1f8a4c',W_); sign('oversize',520,130,'VERY LARGE BAGS',50,W_,K_)
i,d=new(420,190,W_); d.rectangle([0,0,420,58],fill='#b8261c'); T(d,(210,30),'KEEP HANDS INSIDE',ft('o',36),W_,maxw=390); T(d,(210,122),'X-RAY',ft('o',96),K_,maxw=380); put('xray',i)
# travel posters
def poster(n,top,sub,draw,a,b,ink=W_):
    i,d=grad(340,470,a,b); draw(d); T(d,(170,74),top,ft('i',50),ink,maxw=292); d.rectangle([0,410,340,470],fill=K_); T(d,(170,434),sub,ft('h',28),W_,maxw=296); border(d,340,470,W_,9,2); put(n,wear(i,.05,len(top)))
def p_tub(d): d.polygon([(0,290),(340,270),(340,430),(0,430)],fill='#3f9ec8'); [d.arc([x,262+(x//40)%2*8,x+50,300],180,360,fill='#e8f6ff',width=6) for x in range(-10,340,44)]; duck(d,150,220,86); d.polygon([(262,120),(300,120),(300,270),(262,270)],fill='#c9ced6'); el(d,281,112,34,16,'#e4e8ee'); [el(d,x,y,z,z,None,W_,4) for x,y,z in((60,130,16),(96,100,10),(230,170,12),(40,190,8))]
def p_yard(d): el(d,262,130,40,40,'#ffe9a0'); d.polygon([(0,330),(120,280),(230,310),(340,270),(340,430),(0,430)],fill='#4f8a3a'); [d.polygon([(x,430),(x+7,330-(x*37)%60),(x+16,430)],fill='#2f6a2a') for x in range(0,340,14)]; car(d,160,316,64,'#c22f22'); [el(d,x,y,5,5,'#fff6b0') for x,y in((40,160),(90,220),(120,130),(210,210),(300,230))]
def p_kit(d): d.rectangle([0,300,340,430],fill='#d8b98a'); [d.rectangle([x,300,x+3,430],fill='#b8966a') for x in range(0,340,48)]; rr(d,60,180,250,300,16,'#c9ced6','#8a929c',5); [rr(d,84+k*78,196,146+k*78,224,8,'#3a3a3e') for k in range(2)]; [rr(d,88+k*78,140,142+k*78,206,10,'#d99a4c','#a8682a',5) for k in range(2)]; [d.arc([100+k*40,84,124+k*40,130],90,270,fill=W_,width=5) for k in range(3)]
def p_moon(d): [el(d,(x*97)%340,(x*61)%260+60,2,2,W_) for x in range(40)]; el(d,170,420,240,150,'#d8d4c8'); [el(d,x,y,z,z*.5,'#b8b4a6') for x,y,z in((90,340,26),(220,320,34),(170,390,22),(290,390,20))]; rocket(d,176,200,72)
poster('po0','BATHTUB\nBEACH','bring a towel',p_tub,'#f2b45a','#f7dca0','#8a2f1c'); poster('po1','THE\nBACKYARD','camp under the big porch lamp',p_yard,'#1f3f7a','#6a8ac0'); poster('po2','KITCHEN\nISLAND','crumbs all year round',p_kit,'#2f8f8a','#8ad0b8'); poster('po3','THE\nMOON','seats still available. all of them',p_moon,'#0f1430','#2a3a72')
# suitcase stickers and tags
for n,(c,k,f) in enumerate((('#c22f22',W_,lambda d:keyicon(d,75,74,44,W_)),('#1f6fb0',W_,lambda d:plane(d,75,75,50,-.7,W_)),('#f0b92e',K_,lambda d:T(d,(75,77),'FRA\nGILE',ft('o',42),K_,maxw=120)),('#2f8a5a',W_,lambda d:duck(d,68,80,40)),('#7a4aa0',W_,lambda d:star(d,75,78,52,Y_)),(W_,'#c22f22',lambda d:(T(d,(44,52),'I',ft('t',46),K_),d.polygon([(66,50),(110,50),(88,76)],fill='#c22f22'),[el(d,x,46,12.5,12.5,'#c22f22') for x in(77,99)],T(d,(75,100),'RUGS',ft('t',40),K_,maxw=112))))):
    i,d=new(150,150,c); border(d,150,150,k,7,18); f(d); put(f'st{n}',i)
for n,(t,sub,ic) in enumerate((('FRAGILE','THIS WAY UP',0),('ONE CAT','PROBABLY ASLEEP',1),('SPARE KEYS','DO NOT WIND',2))):
    i,d=new(420,320,'#c79a62'); d.rectangle([0,140,420,178],fill='#dcc08c'); T(d,(210,76),t,ft('s',70),'#5a2418',maxw=380); T(d,(210,226),sub,ft('s',36),'#5a2418',maxw=300)
    [arrow(d,x,278,26,-math.pi/2,'#5a2418') for x in(60,360)] if n!=2 else [keyicon(d,x,268,26,'#5a2418') for x in(60,360)]; put(f'crate{n}',wear(i,.07,n))
# the caution board that everybody drives over
i,d=new(300,520,Y_); border(d,300,520,K_,10,22); T(d,(150,70),'CAUTION',ft('o',52),K_,maxw=260); d.polygon([(150,120),(270,330),(30,330)],fill=K_); d.polygon([(150,150),(246,318),(54,318)],fill=Y_); car(d,146,268,44,K_,Y_,''); [d.line([(110+k*26,300),(100+k*26,312)],fill=K_,width=6) for k in range(4)]; T(d,(150,392),'SLIPPERY',ft('o',44),K_,maxw=260); T(d,(150,448),'WHEN DRIVEN',ft('o',30),K_,maxw=260); put('wet',i)
# what the airline paints on its planes, the safety card, the slide, a map, machines
i,d=new(900,150,W_); T(d,(490,78),'WIND-UP AIRWAYS',ft('i',104),'#c23a22',maxw=760); keyicon(d,56,66,44,'#c23a22'); put('livery',i)
i,d=new(420,460,'#c23a22'); [d.polygon([(0,460-k*70),(420,300-k*90),(420,330-k*90),(0,495-k*70)],fill='#f0a92e') for k in(0,1)]; el(d,230,190,132,132,W_); keyicon(d,230,190,84,'#c23a22'); put('tail',i)
i,d=new(420,560,W_); d.rectangle([0,0,420,70],fill='#c23a22'); T(d,(210,36),'IN CASE OF SPEED',ft('o',38),W_,maxw=390)
for k in range(4):
    x,y=20+(k%2)*196,90+(k//2)*232; rr(d,x,y,x+184,y+216,12,'#dfeaf2','#7a94aa',4)
    if k==0: car(d,x+92,y+130,58)
    if k==1: d.polygon([(x+30,y+50),(x+160,y+180),(x+120,y+190),(x+16,y+80)],fill=Y_); car(d,x+94,y+92,34)
    if k==2: car(d,x+92,y+120,50,'#8a8d92'); d.line([(x+30,y+40),(x+154,y+176)],fill='#c22f22',width=14); d.line([(x+154,y+40),(x+30,y+176)],fill='#c22f22',width=14)
    if k==3: keyicon(d,x+92,y+110,56,'#c08a2c'); d.arc([x+30,y+20,x+154,y+90],200,340,fill='#1f8a4c',width=9)
put('card',i)
i,d=new(300,300,'#e8b414'); T(d,(150,120),'THIS WAY\nDOWN',ft('o',54),K_,maxw=270); arrow(d,150,232,44,math.pi/2,K_); put('down',i)
i,d=new(460,120,K_); d.rectangle([110,0,460,120],fill=Y_); T(d,(56,62),'A',ft('o',90),Y_); T(d,(285,62),'16 →',ft('o',84),K_,maxw=320); put('taxi',i)
i,d=new(330,620,'#17324f'); rr(d,20,20,310,420,14,'#0a1520','#8ab4d0',6); [d.rectangle([34,y,296,y+6],fill='#8a98a4') for y in(114,214,314,404)]
for a in range(4):
    for b in range(5): x,y=62+b*52,72+a*100; c=('#c22f22','#e8a02c','#2f8a5a','#7a4aa0','#d8d2c0')[(a*2+b)%5]; rr(d,x-18,y-24,x+18,y+38,7,c); el(d,x,y+4,9,9,W_)
T(d,(165,464),'SNACKS',ft('i',66),Y_,maxw=280); rr(d,40,512,200,584,8,'#0a0c10'); T(d,(120,549),'YUM',ft('v',58),'#ff7a3a'); [rr(d,222+(k%3)*28,514+(k//3)*24,244+(k%3)*28,532+(k//3)*24,4,W_) for k in range(9)]; put('vend',i)
i,d=new(420,300,'#dfe8ec'); d.rectangle([0,0,420,44],fill=B_); T(d,(210,23),'YOU ARE NOT LOST',ft('o',28),W_,maxw=390); [rr(d,*b,8,c,'#5a6a78',3) for b,c in(((24,66,190,150),'#f0d68a'),((210,66,396,150),'#a8c8e0'),((24,170,250,280),'#c8e0b8'),((270,170,396,280),'#e8b8a8'))]; el(d,150,226,10,10,'#c22f22'); plane(d,330,226,40,.6,'#5a6a78'); bag(d,106,108,26,'#7a5a1a'); T(d,(302,108),'BELTS',ft('o',30),'#1c4f8a'); put('map',i)
i,d=new(330,180,'#0a0f16'); T(d,(165,52),'CAROUSEL 3',ft('v',50),Y_,maxw=310); T(d,(165,116),'NOW LANDING:\nEVERYTHING',ft('v',44),'#8ae0a0',maxw=310); put('caro',i)
i,d=new(256,256,'#26282c'); [d.polygon([(a,0),(a+64,0),(a-192,256),(a-256,256)],fill=Y_) for a in range(0,640,128)]; put('haz',i)
# the scanner's pictures, on black: orange is soft, blue is metal
O1,O2,B1,B2='#8a4a16','#e08a3a','#1f4f9a','#6ab0f0'
def gear(d,x,y,q,c,n=9,w=5): d.polygon([ang(x,y,q*(1.18 if (k//2)%2 else .92),k*math.pi/(2*n)+.1) for k in range(4*n)],outline=c,width=w); el(d,x,y,q*.34,q*.34,None,c,w)
i,d=new(420,220,'#000000'); d.polygon([(16,150),(22,104),(120,88),(170,42),(282,42),(330,92),(400,112),(406,150)],outline=O2,width=6); d.polygon([(16,150),(22,104),(120,88),(170,42),(282,42),(330,92),(400,112),(406,150)],fill='#3a1f0c',outline=O2,width=6); [el(d,x,156,42,42,'#0c1c34',B1,9) or el(d,x,156,15,15,None,B2,6) for x in(100,322)]; d.line([(100,156),(322,156)],fill=B1,width=9); gear(d,206,112,34,B2); gear(d,262,92,20,B2,7,4); d.arc([128,82,176,130],0,300,fill=B2,width=6); d.arc([136,90,168,122],20,340,fill=B2,width=5); d.line([(206,112),(206,18)],fill=B2,width=8); [el(d,206+s*22,16,20,13,None,B2,7) for s in(-1,1)]; put('xcar',i)
def xb(n,f): i,d=new(300,230,'#000000'); rr(d,12,34,288,218,20,'#2a1608',O1,7); rr(d,112,10,188,38,8,None,B1,7); f(d); put(n,i)
def xf_duck(d): el(d,136,150,62,40,'#6a3a12',O2,5); el(d,180,98,30,28,'#6a3a12',O2,5); d.polygon([(206,92),(238,102),(206,112)],fill=O2); el(d,190,92,5,5,'#ffd8a0')
def xf_bone(d): d.line([(60,130),(230,130)],fill='#c8d8f0',width=7); [d.line([(90+k*24,130),(84+k*24,92+abs(k-2)*7)],fill='#c8d8f0',width=5) or d.line([(90+k*24,130),(84+k*24,168-abs(k-2)*7)],fill='#c8d8f0',width=5) for k in range(5)]; d.polygon([(230,104),(272,130),(230,156)],outline='#c8d8f0',width=6); d.polygon([(60,130),(34,104),(34,156)],outline='#c8d8f0',width=6); el(d,246,124,4,4,'#ffffff')
def xf_tea(d): el(d,150,146,58,46,'#12305e',B2,6); d.line([(96,140),(62,104)],fill=B2,width=12); d.arc([190,112,240,178],270,90,fill=B2,width=9); d.rectangle([118,92,182,104],fill=B2); el(d,150,84,9,9,B2); [el(d,60+k*30,196,12,9,None,O2,4) for k in range(3)]
def xf_cars(d): [ (d.polygon([(x,y),(x+8,y-24),(x+30,y-28),(x+44,y-44),(x+76,y-44),(x+90,y-24),(x+104,y-20),(x+104,y)],fill='#12305e',outline=B2,width=4),el(d,x+26,y,11,11,None,B2,5),el(d,x+82,y,11,11,None,B2,5)) for x,y in((36,110),(156,110),(36,176),(156,176))]
def xf_trom(d): d.line([(40,110),(200,110)],fill=B2,width=9); d.line([(60,150),(220,150)],fill=B2,width=9); d.arc([184,110,230,150],270,90,fill=B2,width=9); d.arc([40,110,82,150],90,270,fill=B2,width=9); d.polygon([(196,102),(264,66),(264,154),(196,118)],fill='#12305e',outline=B2,width=6); [d.line([(70+k*50,190),(100+k*50,206)],fill=O2,width=6) for k in range(3)]
for n,f in enumerate((xf_duck,xf_bone,xf_tea,xf_cars,xf_trom)): xb(f'xbag{n}',f)
if __name__=='__main__': shelve('airport',2560,2560)
