# Everything printed in the toy store: car boxes, games, posters, wallpapers of the dolls' house, price tags.
from artkit import *
P={'captain':('#c22f22','#f0e6d0','5','CAPTAIN'),'biscuit':('#6db59a','#f2ead6','8','BISCUIT'),'midnight':('#17265a','#d9a63a','12','MIDNIGHT'),'picnic':('#35694a','#b98046','3','PICNIC'),'dozer':('#e6a823','#1a1a1c','44','DOZER'),'sundae':('#f093ac','#f7ead6','99','SUNDAE'),'zip':('#1799a5','#e9ecec','1','ZIP'),'nickel':('#8f9aa3','#f3f0e6','7','NICKEL'),'gold':('#c79a2e','#3a2a10','?','? ? ?')}
for k,(c,c2,no,nm) in P.items():       # the front of a car's box; the window is cut out in the model
    i,d=new(560,500,c); rays(d,560,500,280,240,shade(c,.86),18); d.rectangle([30,122,530,408],fill='#1a1410'); d.rectangle([34,126,526,404],outline='#f6e7c0',width=5)
    T(d,(280,60),'WIND-UP RACER',ft('u',74),'#fff6dc',maxw=500,stroke=6,sc='#1c1410'); rr(d,30,420,390,484,14,'#fff6dc'); T(d,(210,453),nm,ft('t',50),c if k not in('dozer','sundae') else '#8a2a1a',maxw=330); el(d,440,446,48,48,'#ffd23f','#1c1410',5); T(d,(440,448),no,ft('k',62),'#1c1410'); d.polygon([ang(520,440,36 if q%2 else 28,q*math.pi/9) for q in range(18)],fill='#ffd23f') if k in('zip','captain','dozer') else None
    if k in('zip','captain','dozer'): T(d,(520,441),'NEW',ft('t',21),'#c22f22')
    put('cb_'+k,i)
i,d=grad(500,300,'#8ec9e8','#dff0ee'); [el(d,x,y,60,22,'#ffffff') for x,y in((90,60),(150,75),(380,50),(330,66))]; d.polygon([(0,300),(0,210),(150,170),(300,215),(500,180),(500,300)],fill='#7fae5a'); d.polygon([(180,300),(240,196),(262,196),(330,300)],fill='#8a8d92'); put('boxin',i)
# games and other boxes, all invented here
def gb(n,w,h,c,title,draw,sub='',f='t',tc='#fff6dc',b=None):
    i,d=new(w,h,c); rays(d,w,h,w/2,h*.58,shade(c,1.12 if sum(hexc(c))<380 else .92),14,.2); draw(d,w/2,h*.60,min(w,h)); T(d,(w/2,h*(.17 if '\n' in title else .13)),title,ft(f,h*(.145 if '\n' in title else .17)),tc,maxw=w*.9,stroke=max(3,h//90),sc=shade(c,.35)); 
    if sub: d.rectangle([0,h*.90,w,h],fill=shade(c,.45)); T(d,(w/2,h*.95),sub,ft('o',h*.055),'#fff6dc',maxw=w*.92)
    d.rectangle([4,4,w-5,h-5],outline=shade(c,.55),width=5); put(n,wear(i,.05,len(n)))
gb('gb0',420,520,'#2f5f8a','TIN\nROBOT',lambda d,x,y,q:robot(d,x,y+10,q*.30),'WALKS! WHIRRS! WORRIES!')
gb('gb1',420,520,'#c9502c','BRAVE\nBEAR',lambda d,x,y,q:bear(d,x,y+10,q*.30),'AGES 3 TO 103')
gb('gb2',420,520,'#1c2a5a','ROCKET\nTO THE MOON',lambda d,x,y,q:([star(d,r.uniform(20,400),r.uniform(150,470),r.uniform(4,11),'#ffe08a') for _ in range(26)],el(d,x+120,y-60,46,46,'#f3ead2'),rocket(d,x-20,y-10,q*.32)),'RETURN JOURNEY NOT INCLUDED','u')
gb('gb3',560,400,'#3f8a5a','DINO DIG',lambda d,x,y,q:dino(d,x-20,y,q*.36),'WITH REAL PRETEND BONES','w')
gb('gb4',560,400,'#8a2f5a','PIRATE SHIP',lambda d,x,y,q:(d.rectangle([5,y+90,2*x-5,395],fill='#2a6f9c'),ship(d,x,y+10,q*.36)),'412 PIECES. ONE PARROT','r')
gb('gb5',560,400,'#e0a02c','THE GREAT\nDUCK RACE',lambda d,x,y,q:[duck(d,x+a*130,y+50-abs(a)*8,q*.17,c) for a,c in((-1.15,'#d23a2c'),(0,'#f7e7a0'),(1.1,'#2f86c9'))],'2 TO 6 PLAYERS, 1 WINNER','c','#7a1f1a')
gb('gb6',520,520,'#5a3a86','MAGIC\nSET',lambda d,x,y,q:(d.rectangle([x-90,y+10,x+90,y+130],fill='#17181a'),el(d,x,y+130,140,26,'#17181a'),el(d,x,y+10,90,22,'#3a3a40'),el(d,x-30,y-50,24,66,'#f3ead2'),el(d,x+30,y-50,24,66,'#f3ead2'),el(d,x-30,y-50,11,44,'#e8a0ac'),el(d,x+30,y-50,11,44,'#e8a0ac'),el(d,x,y+0,52,44,'#f3ead2'),el(d,x-18,y-6,6,8,'#222'),el(d,x+18,y-6,6,8,'#222'),el(d,x,y+10,7,5,'#e8708a'),star(d,x+170,y-30,34,'#ffd23f'),star(d,x-170,y+30,26,'#ffd23f')),'RABBIT SOLD SEPARATELY','l')
gb('gb7',520,360,'#17808a','MARBLE\nRUN',lambda d,x,y,q:([d.line([(x-190+a*60,y-50+a*36),(x+190-a*20,y-26+a*36)],fill=c,width=16) for a,c in((0,'#f0b92e'),(1,'#ee6a1f'),(2,'#d23a2c'))],[el(d,x-150+a*105,y-64+a*34,17,17,c) for a,c in((0,'#fff'),(1,'#9fe0ff'),(2,'#ffd0e0'),(3,'#c8f0a0'))]),'','k')
gb('gb8',400,560,'#b3202c','NUT-\nCRACKER',lambda d,x,y,q:(rr(d,x-60,y-130,x+60,y-50,8,'#17181a'),d.rectangle([x-66,y-56,x+66,y-46],fill='#d9a63a'),rr(d,x-52,y-46,x+52,y+36,10,'#f0c8a0'),[el(d,x+s*20,y-18,6,8,'#222') for s in(-1,1)],rr(d,x-34,y+0,x+34,y+30,4,'#f3ead2','#444',2),rr(d,x-66,y+36,x+66,y+150,10,'#2a4f9c'),[el(d,x,y+56+j*28,8,8,'#d9a63a') for j in range(3)],[rr(d,x+s*84-16,y+40,x+s*84+16,y+130,10,'#2a4f9c') for s in(-1,1)]),'MIND YOUR FINGERS','s')
gb('gb9',560,400,'#d9d0b8','TRAIN SET',lambda d,x,y,q:(rr(d,x-150,y-40,x+30,y+50,10,'#1f4f3a'),rr(d,x+30,y-80,x+130,y+50,8,'#c22f22'),d.rectangle([x+50,y-60,x+110,y-14],fill='#cfe6ee'),d.rectangle([x-122,y-84,x-96,y-40],fill='#17181a'),[el(d,x-110+a*70,y+58,28,28,'#17181a') for a in range(4)],[el(d,x-110+a*70,y+58,12,12,'#d9a63a') for a in range(4)],[el(d,x-100-a*26,y-112-a*16,16+a*8,14+a*6,'#ffffff') for a in range(4)]),'ALL ABOARD THE CARPET','a','#c22f22')
gb('gb10',420,420,'#e86f8c','TEA FOR\nTEDDIES',lambda d,x,y,q:(el(d,x,y+30,88,66,'#f7f2e6'),d.arc([x+60,y-10,x+130,y+70],-90,90,fill='#f7f2e6',width=16),d.polygon([(x-80,y+20),(x-140,y-30),(x-120,y-40),(x-70,y-6)],fill='#f7f2e6'),el(d,x,y-36,50,14,'#e8d9b8'),el(d,x,y-52,12,12,'#d23a2c'),[el(d,x-40+a*40,y+30,10,10,'#e86f8c') for a in range(3)]),'','l')
gb('gb11',420,420,'#2f86c9','KITES',lambda d,x,y,q:(kite(d,x-60,y-30,q*.24),kite(d,x+90,y-10,q*.18,'#3f9d5a','#f3ead2')),'WIND NOT INCLUDED','w')
gb('gb12',560,300,'#17181a','CHESS FOR CHICKENS',lambda d,x,y,q:[d.rectangle([x-200+a*50,y-46+b*32,x-150+a*50,y-14+b*32],fill='#f3ead2' if (a+b)%2 else '#8a2f2a') for a in range(8) for b in range(4)],'','b')
gb('gb13',560,300,'#f0e6d0','LEAPING FROGS',lambda d,x,y,q:[(el(d,x+a*120,y+20-b,44,32,c),[el(d,x+a*120+s*20,y-12-b,13,13,c) for s in(-1,1)],[el(d,x+a*120+s*20,y-14-b,6,7,'#222') for s in(-1,1)]) for a,b,c in((-1.4,0,'#5aa05a'),(-.4,34,'#3f9d5a'),(.6,10,'#8fc04a'),(1.5,40,'#5aa05a'))],'','c','#3f7a35')
# signs
i,d=new(900,230,'#1c1410'); d.rectangle([10,10,889,219],outline='#ffd23f',width=6); T(d,(450,86),'LOOP THE LOOP',ft('b',92),'#ffd23f',maxw=820); T(d,(450,172),'PLEASE TRY ME! (MOTOR INSIDE)',ft('o',44),'#fff6dc',maxw=820); put('demo',i)
i,d=new(420,300,'#ffd23f'); rays(d,420,300,210,150,'#f7b92c',20); T(d,(210,120),'BOING!',ft('t',110),'#c22f22',maxw=360,stroke=7,sc='#fff6dc'); T(d,(210,232),'one jump each',ft('g',48),'#3a2216'); put('boing',i)
i,d=new(520,200,'#f3ead2'); d.rectangle([6,6,513,193],outline='#2f5f8a',width=6); T(d,(260,72),'MARCHING ROBOTS',ft('w',50),'#2f5f8a',maxw=470); T(d,(260,140),'wind gently. they remember.',ft('h',42),'#3a2216',maxw=470); put('rob',i)
i,d=new(420,240,'#f3ead2'); d.rectangle([6,6,413,233],outline='#8a2f2a',width=8); T(d,(210,88),'CLOSED',ft('a',92),'#8a2f2a',maxw=370); T(d,(210,176),'the toys are resting',ft('h',44),'#3a2216'); put('closed',i)
i,d=new(420,240,'#2f5f4a'); d.rectangle([6,6,413,233],outline='#f3ead2',width=6); T(d,(210,120),'OPEN',ft('a',110),'#f3ead2'); put('open',i)
for k,(t,c) in enumerate((('2.50','#ffd23f'),('1.99','#f3ead2'),('ONLY 5!','#ffd23f'),('0.75','#f3ead2'),('SALE','#d23a2c'))): i,d=new(200,120,c); d.rectangle([5,5,194,114],outline='#3a2216',width=4); T(d,(100,62),t,ft('t',56),'#3a2216' if c!='#d23a2c' else '#fff6dc',maxw=170); put(f'tag{k}',i)
# drum, jack in the box, the hopscotch on the floor
i,d=new(1500,190,'#c5202e'); [d.line([(q*75,28),(q*75+37.5,162),(q*75+75,28)],fill='#f3ead2',width=9) for q in range(20)]; d.rectangle([0,0,1500,28],fill='#e0b040'); d.rectangle([0,162,1500,190],fill='#e0b040'); [el(d,q*75,16,9,9,'#8a5a1a') for q in range(21)]; [el(d,q*75+37.5,174,9,9,'#8a5a1a') for q in range(20)]; put('drum',i)
i,d=new(620,620,'#f1e6cc'); el(d,310,310,300,300,'#efe2c2','#d8c49a',10); [star(d,310,310,235,'#c5202e'),star(d,310,310,175,'#f1e6cc'),star(d,310,310,120,'#2a5da8')]; [star(d,*ang(310,310,252,-math.pi/2+math.pi/5+q*2*math.pi/5),26,'#2a5da8') for q in range(5)]; i=wear(i,.10,4); put('skin',i)
for k,(a,b) in enumerate((('#2a5da8','#ffd23f'),('#c5202e','#f3ead2'))): i,d=new(300,300,a); [d.polygon([(x,y-34),(x+30,y),(x,y+34),(x-30,y)],fill=b) for x in range(0,301,75) for y in range(0,301,75)]; star(d,150,150,92,'#f3ead2' if k==0 else '#ffd23f'); T(d,(150,156),'J',ft('r',100),a); d.rectangle([5,5,294,294],outline=b,width=10); put(f'jack{k}',i)
i,d=new(420,1150,'#6a4a30'); i=i.convert('RGB'); d=ImageDraw.Draw(i)
CC=['#e8b23a','#d9523a','#3f8fa8','#5aa05a','#c86f9a','#e8b23a','#d9523a','#3f8fa8','#5aa05a','#f3ead2']; sq=[(0,1),(1,1),(2,1),(3,0),(3,2),(4,1),(5,0),(5,2),(6,1)]
for n,(a,b) in enumerate(sq): x=140*b if b!=1 or a in(3,5) else 140; y=1150-140*(a+1)-20; rr(d,x+6,y+6,x+134,y+134,10,CC[n]); T(d,(x+70,y+74),str(n+1),ft('t',88),'#fff6dc')
el(d,210,92,74,74,CC[9]); T(d,(210,95),'HOME',ft('t',44),'#8a2f2a'); put('hop',i)
# the dolls' house
def paper(n,a,b,kind):
    i,d=new(320,320,a)
    for x in range(0,320,40):
        if kind=='stripe': d.rectangle([x,0,x+18,320],fill=b)
        else:
            for y in range(0,320,40): X,Y=x+20*((y//40)%2)+10,y+20; (star(d,X,Y,8,b) if kind=='star' else [el(d,*ang(X,Y,6,q*1.257),4.5,4.5,b) for q in range(5)]+[el(d,X,Y,3,3,'#f7e7a0')])
    put(n,i)
paper('wp0','#f0d9b0','#c9705a','flower'); paper('wp1','#8fb8c8','#dff0ee','stripe'); paper('wp2','#d9a8b8','#f7ead6','flower'); paper('wp3','#3f5a86','#ffe08a','star')
i,d=new(512,512,'#e8c8a8'); [d.rectangle([0,y,512,y+4],fill='#c9a07c') for y in range(0,512,32)]; put('siding',wear(i,.05,2))
i,d=new(512,512,'#5a7f8a'); [d.pieslice([x+(y//32%2)*32-64,y-34,x+(y//32%2)*32,y+34],0,180,fill=c,outline='#33505a',width=3) for y in range(480+32,-32,-32) for x in range(0,640,64) for c in (r.choice(('#6d95a0','#5a7f8a','#648b96')),)]; put('shingle',i)
i,d=new(240,320,'#a8412f'); d.rectangle([0,0,239,319],outline='#f3ead2',width=14); [rr(d,40+a*88,44+b*130,112+a*88,150+b*130,6,'#8a3326') for a in range(2) for b in range(2)]; el(d,206,170,9,9,'#e0b040'); put('ddoor',i)
# posters, old and proud
def poster(n,bg,bg2,draw,t,sub):
    i,d=grad(440,620,bg,bg2); draw(d); T(d,(220,84),t,ft('n',76),'#fff1cf',maxw=390,stroke=5,sc='#1c1410'); d.rectangle([0,560,440,620],fill='#1c1410'); T(d,(220,590),sub,ft('o',30),'#ffd23f',maxw=400); d.rectangle([5,5,434,614],outline='#fff1cf',width=6); put(n,wear(i,.08,len(sub)))
poster('po0','#1f3f6a','#d9704a',lambda d:([star(d,r.uniform(20,420),r.uniform(130,400),r.uniform(3,8),'#ffe08a') for _ in range(34)],rocket(d,220,350,150)),'ZOOM!','TUMBLEWICK ROCKETS')
poster('po1','#c9502c','#f0b04a',lambda d:(rays(d,440,620,220,380,'#d9682f',20),robot(d,220,370,130)),'HE WALKS!','THE TIN GENTLEMAN, 1961')
poster('po2','#2f7a6a','#e8d9a0',lambda d:(d.polygon([(0,560),(0,440),(160,380),(300,430),(440,370),(440,560)],fill='#4f8a4a'),kite(d,150,260,90),kite(d,310,330,64,'#2a5da8','#f3ead2')),'LET GO!','KITES FOR WINDY AUNTS')
poster('po3','#5a2a4a','#e88a6a',lambda d:(el(d,220,340,150,150,'#f7d9a0'),car(d,220,360,170)),'FASTER!','OFFICIAL WIND-UP RACERS')
# children's books for the ramp to the drum
def bk(n,c,t,draw): i,d=new(460,460,c); draw(d); T(d,(230,80),t,ft('l',70),'#fff6dc',maxw=400,stroke=4,sc='#1c1410'); d.rectangle([0,0,26,460],fill=shade(c,.7)); d.rectangle([5,5,454,454],outline=shade(c,.6),width=5); put(n,wear(i,.06,len(t)))
bk('bk0','#3f8fa8','Goodnight,\nTin Man',lambda d:robot(d,235,300,110,'#c9502c')); bk('bk1','#d9a02c','Ducks of\nthe World',lambda d:duck(d,215,310,130,'#f7f0dc')); bk('bk2','#7a3a5a','A Bear at\nthe Bank',lambda d:bear(d,235,310,115)); bk('bk3','#3f7a4a','Dinosaurs\nin Hats',lambda d:(dino(d,205,320,120,'#e8d9a0'),d.rectangle([310,130+48,366,204],fill='#17181a'),d.rectangle([296,200,380,208],fill='#17181a')))
i,d=new(760,300,'#241a12'); d.rectangle([8,8,751,291],outline='#b8862e',width=8); T(d,(380,120),"Tumblewick's",ft('l',130),'#e8b84a',maxw=680); T(d,(380,232),'TOYS MADE, MENDED AND MISSED SINCE 1961',ft('o',34),'#f3ead2',maxw=680); put('shop',i)
i,d=new(300,420,'#f3ead2'); T(d,(150,54),'HOW TALL?',ft('t',46),'#c22f22'); [d.line([(20,410-q*18),(20+(90 if q%5==0 else 50),410-q*18)],fill='#3a2216',width=4) for q in range(18)]; [T(d,(136,410-q*90),str(q*10+80),ft('k',36),'#3a2216') for q in range(4)]; bear(d,220,300,62); put('tall',i)
i,d=new(360,360,'#2f5a4a'); [star(d,x+(y//60%2)*30,y,7,'#d9b45a',4,.35) for x in range(0,361,60) for y in range(30,361,60)]; put('felt',i)
shelve('toystore',3072,3072,shrink=(('gb',.9),('hop',.8)))
