# Everything printed round the fountain square: shop signs, film posters, menus, notices, toy boxes, washing machines behind glass.
from artkit import *
def board(n,w,h,c,title,f,tc='#fff6dc',sub='',rim='#e8b84a',draw=None,k=.62):
    i,d=grad(w,h,shade(c,1.10),shade(c,.86)); rr(d,9,9,w-10,h-10,18,None,rim,6); rr(d,19,19,w-20,h-20,12,None,shade(c,.6),3); y=h*(.44 if sub else .5); T(d,(w/2+4,y+5),title,ft(f,h*k),shade(c,.45),maxw=w*.86); T(d,(w/2,y),title,ft(f,h*k),tc,maxw=w*.86)
    if sub: T(d,(w/2,h*.82),sub,ft('o',h*.17),rim,maxw=w*.80)
    if draw: draw(d,w,h)
    put(n,wear(i,.05,len(n)))
def slice_(d,x,y,q,rot=0,cr='#c9853c',ch='#f6c945',pp='#c23a24'):
    A=lambda r,a:ang(x,y,r,a+rot); d.polygon([(x,y)]+[A(q,-.42+.84*i/12) for i in range(13)],fill=ch); d.line([A(q*.98,-.42+.84*i/12) for i in range(13)],fill=cr,width=int(q*.17),joint='curve'); [el(d,*A(q*r,a),q*.105,q*.105,pp,shade(pp,.7),2) for r,a in((.42,0),(.68,-.2),(.70,.22))]
def swirl(d,x,y,q,c,w): [d.arc([x-q*k,y-q*k,x+q*k,y+q*k],a,a+250,fill=c,width=w) for k,a in((1,20),(.66,140),(.34,260))]
def gear(d,x,y,q,c,n=9): d.polygon([ang(x,y,q*(1 if (i//2)%2 else .78),math.pi*i/(2*n)) for i in range(4*n)],fill=c); el(d,x,y,q*.30,q*.30,'#2a1a10')
board('s_cycle',1100,190,'#23588c','The Spin Cycle','l',draw=lambda d,w,h:(swirl(d,96,h/2,52,'#e8f4ff',11),swirl(d,w-96,h/2,52,'#e8f4ff',11)))
board('s_slice',1100,190,'#b32a22',"Slice O'Clock",'k',draw=lambda d,w,h:(slice_(d,60,h/2,104,0),slice_(d,w-60,h/2,104,math.pi)))
board('s_toys',1100,190,'#23633f',"Tumblewick's Toys",'c','#ffd23f',draw=lambda d,w,h:(bear(d,78,h/2+8,42),robot(d,w-78,h/2+2,42)),k=.50)
board('s_clock',520,190,'#3a2416','Tock & Daughter','a','#f0d8a0','CLOCKS MENDED WHILE YOU WAIT, AND WAIT',draw=None,k=.40)
# the cinema: the letters on its canopy (one of them is missing), its name, its films
i,d=new(1200,330,'#fbf3df'); [d.line([(0,y),(1200,y)],fill='#d9cdb2',width=5) for y in(104,214)]; T(d,(600,54),'TONIGHT AND EVERY NIGHT',ft('s',62),'#1a1614',maxw=1080); T(d,(600,160),'THE L  NG WAY',ft('s',98),'#b3201c',maxw=1080); T(d,(600,268),'FROM DRYER 4',ft('s',92),'#1a1614',maxw=1080); put('marq',wear(i,.05,3))
i,d=new(150,160,'#fbf3df'); T(d,(75,78),'O',ft('s',150),'#b3201c'); put('bigO',i)
i,d=grad(170,900,'#7a1622','#4a0c18'); rr(d,8,8,161,891,16,None,'#ffcf5a',7); [T(d,(85,82+k*122),c,ft('n',118),'#ffe6a0') for k,c in enumerate('LANTERN')]; put('lantern',i)
def film(n,c,title,draw,sub,f='u',tc='#fff6dc'):
    i,d=grad(420,600,shade(c,1.25),shade(c,.5)); draw(d); T(d,(210,96 if '\n' in title else 74),title,ft(f,84),tc,maxw=380,stroke=6,sc=shade(c,.25)); T(d,(210,566),sub,ft('o',26),'#f6e7c0',maxw=380); put(n,wear(i,.05,5))
film('film0','#c25a2a','THE LONG WAY\nFROM DRYER 4',lambda d:(d.polygon([(150,540),(270,540),(224,270),(200,270)],fill='#3a2a20'),el(d,212,250,92,92,'#ffdc8a'),el(d,212,440,34,56,'#f3ead2'),d.polygon([(178,470),(178,520),(140,520),(140,494)],fill='#f3ead2'),d.rectangle([178,400,246,414],fill='#c23a2a')),'ONE SOCK. NO PARTNER.')
film('film1','#3a2f6b','NIGHT OF THE\nLIVING ROOM',lambda d:(rr(d,70,330,350,500,40,'#6b3a5a'),rr(d,46,390,110,520,26,'#7d4a6b'),rr(d,310,390,374,520,26,'#7d4a6b'),[el(d,x,392,22,26,'#fff3c0') for x in(166,254)],[el(d,x,398,8,10,'#1a1014') for x in(166,254)],d.polygon([(140,450)]+[(140+i*20,450+(i%2)*26) for i in range(8)]+[(280,450)],fill='#fff3c0')),'THE SOFA HAS HAD ENOUGH','w')
film('film2','#1f7a86','A DUCK\nIN A HURRY',lambda d:(duck(d,200,390,110),d.pieslice([60,350,360,540],0,180,fill='#e8dcc0')),'BASED ON A TRUE BATH','c')
# things to read on the way
def chalk_(n,w,h,lines,draw=None):
    i,d=new(w,h,'#22262a'); q=np.random.RandomState(4); a=np.asarray(i).astype(float); a+=np.asarray(Image.fromarray((q.rand(12,8)*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)[...,None]*.08; i=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); d=ImageDraw.Draw(i); d.rectangle([0,0,w-1,h-1],outline='#8a5a34',width=26); y=70
    for t,f,s,c in lines: T(d,(w/2,y+s/2),t,ft(f,s),c,maxw=w-90); y+=s*1.18
    if draw: draw(d)
    put(n,i)
chalk_('menu',460,700,(("SLICE O'CLOCK",'k',64,'#ffd23f'),('TODAY','h',54,'#f3f0e6'),('PIZZA','k',72,'#ff8a5a'),('TOMORROW','h',54,'#f3f0e6'),('PIZZA','k',72,'#ff8a5a'),('SUNDAY CLOSED','h',50,'#f3f0e6'),('(we go out for pizza)','h',38,'#9cc8e8')))
chalk_('toyb',460,560,(('SALE!','u',110,'#ffd23f'),('WIND-UP CARS','h',58,'#f3f0e6'),('THEY MIGHT','h',50,'#9cc8e8'),('BE GONE','h',50,'#9cc8e8'),('BY MORNING','h',50,'#9cc8e8')))
def note(n,w,h,c,lines,draw=None,tc='#2a2420'):
    i,d=new(w,h,c); d.rectangle([5,5,w-6,h-6],outline=shade(c,.8),width=4); y=h*.07
    for t,f,s,*k in lines: T(d,(w/2,y+s/2),t,ft(f,s),k[0] if k else tc,maxw=w*.88); y+=s*1.16
    if draw: draw(d)
    put(n,wear(i,.05,len(n)))
def crow_(d,x,y,q,c='#17181f'):
    el(d,x,y,q*.62,q*.40,c); el(d,x+q*.52,y-q*.44,q*.28,q*.26,c); d.polygon([(x+q*.74,y-q*.56),(x+q*1.22,y-q*.36),(x+q*.70,y-q*.30)],fill='#3a3430'); d.polygon([(x-q*.45,y-q*.12),(x-q*1.15,y+q*.28),(x-q*.95,y+q*.42),(x-q*.30,y+q*.26)],fill=c); [d.line([(x+a*q,y+q*.34),(x+a*q,y+q*.72),(x+a*q+q*.16,y+q*.76)],fill='#3a3430',width=max(3,int(q*.06))) for a in(-.05,.18)]; el(d,x+q*.58,y-q*.48,q*.055,q*.055,'#ffe08a')
note('wanted',380,520,'#ecdcb4',(('WANTED','r',88),),lambda d:(crow_(d,176,236,112),T(d,(190,372),'ONE TEASPOON',ft('r',34),'#5a3a20'),T(d,(190,412),'TWO EARRINGS',ft('r',34),'#5a3a20'),T(d,(190,452),'THE LETTER O',ft('r',34),'#5a3a20')))
note('sock',340,420,'#f7f2e2',(('FOUND','k',74,'#23588c'),('one sock (left)','h',44),),lambda d:(d.polygon([(130,190),(200,190),(200,300),(262,330),(250,372),(150,372),(130,330)],fill='#d23a2c'),d.rectangle([126,186,204,212],fill='#f3ead2'),T(d,(170,396),'looks like the right one',ft('h',28),'#2a2420',maxw=310)))
note('prices',360,460,'#e8f2f6',(('WASH','k',70,'#23588c'),('2.50','k',58),('DRY','k',70,'#c25a2a'),('1.00','k',58),('FOLD','k',70,'#3f8a5a'),('yourself','h',48)))
i,d=new(300,440,'#f4f2ea'); rr(d,6,6,293,433,20,None,'#b3201c',12); T(d,(150,62),'STREET\nCLEANING',ft('k',50),'#b3201c',maxw=260); el(d,150,205,72,72,'#ffffff','#22262a',9); d.line([(150,205),(150,152)],fill='#22262a',width=10); d.line([(150,205),(150,250)],fill='#22262a',width=13); el(d,150,205,9,9,'#22262a'); T(d,(150,316),'EVERY EVENING',ft('k',40),'#22262a',maxw=250); d.rectangle([60,352,240,372],fill='#e8a02c'); [d.line([(66+q*12,372),(56+q*13.6,412)],fill='#c9702a',width=6) for q in range(15)]; put('clean',i)
i,d=new(760,150,'#1f5a3c'); rr(d,7,7,752,142,14,None,'#f3f0e6',6); T(d,(380,74),'BUTTON STREET EAST',ft('k',82),'#f3f0e6',maxw=690); put('street',i)
i,d=new(420,300,'#e88a1c'); [d.polygon([(x,0),(x+44,0),(x-6,50),(x-50,50)],fill='#1a1614') for x in range(0,520,88)]; T(d,(210,180),'NEW STONES\nWET SAND',ft('k',78),'#1a1614',maxw=390); put('wetsand',i)
def wash(n,c,drum):
    i,d=grad(300,360,'#f2f4f4','#c9d0d2'); rr(d,8,8,291,351,16,None,'#9aa4a8',5); rr(d,24,22,276,76,8,'#dfe5e6','#9aa4a8',3); [el(d,x,49,13,13,'#4a5458') for x in(56,96)]; rr(d,150,34,256,64,4,'#17302a'); T(d,(203,49),'4:44' if n=='wash1' else 'WASH',ft('v',34),'#6af0a0'); el(d,150,214,104,104,'#8b969a'); el(d,150,214,90,90,'#dfe5e6'); el(d,150,214,76,76,'#1c2830'); q=np.random.RandomState(len(n)+ord(n[-1])); [el(d,150+q.uniform(-36,36),214+q.uniform(-8,44),q.uniform(18,34),q.uniform(14,24),c[k%len(c)]) for k in range(drum)]; d.arc([84,148,216,280],200,260,fill='#a8c0cc',width=8); put(n,i)
wash('wash0',('#c23a2a','#e8dcc0','#2f6fa8','#e0a02c'),9); wash('wash1',('#3f8a5a','#f3ead2','#8a4fb0'),7); wash('wash2',('#1c2830',),0)
i,d=new(300,300,'#c9853c'); el(d,150,150,140,140,'#b0702c'); el(d,150,150,122,122,'#f2bf3c'); q=np.random.RandomState(3); [el(d,150+rr_*math.cos(a),150+rr_*math.sin(a),17,17,'#b8301f','#8a2218',3) for rr_,a in zip(q.uniform(20,100,15),np.arange(15)*2.4)]; [el(d,150+rr_*math.cos(a),150+rr_*math.sin(a),8,4,'#4f8a34') for rr_,a in zip(q.uniform(10,110,16),np.arange(16)*1.7)]; [d.line([(150,150),ang(150,150,142,k*math.pi/4)],fill='#c98a2c',width=4) for k in range(8)]; put('pizza',i)
i,d=new(320,320,'#f7f2e6'); [d.rectangle([x*40,y*40,x*40+39,y*40+39],fill='#c9382c' if (x+y)%2 else '#e88a7c') for x in range(8) for y in range(8) if x%2 or y%2]; put('gingham',i)
i,d=new(420,560,'#efe8d6'); T(d,(210,48),'THE DAILY GUTTER',ft('a',52),'#1a1614',maxw=390); d.line([(20,86),(400,86)],fill='#1a1614',width=4); T(d,(210,134),'CROW STRIKES\nAGAIN',ft('s',58),'#1a1614',maxw=380); d.rectangle([20,190,226,360],fill='#b9b2a2'); crow_(d,116,280,62); [d.rectangle([240,196+k*17,398-(k%4==3)*50,204+k*17],fill='#8a8478') for k in range(10)]; [d.rectangle([20+c*130,376+k*16,136+c*130-(k%5==4)*40,383+k*16],fill='#8a8478') for k in range(10) for c in range(3)]; put('paper',i)
i,d=new(360,240,'#d9402c'); rays(d,360,240,180,120,'#c23020',14); T(d,(180,84),'ROCKET RIDE',ft('u',60),'#ffd23f',maxw=330,stroke=5,sc='#5a1410'); star(d,180,176,40,'#ffd23f'); star(d,70,180,22,'#fff6dc'); star(d,290,180,22,'#fff6dc'); put('ride',i)
i,d=new(300,200,'#ffd23f'); T(d,(150,62),'CAPSULES',ft('u',62),'#b3201c',maxw=270,stroke=4,sc='#fff6dc'); T(d,(150,140),'ONE COIN\nONE SURPRISE',ft('o',36),'#5a1410',maxw=260); put('caps',i)
i,d=new(400,170,'#8a2f2a'); rr(d,8,8,391,161,12,None,'#f3ead2',5); T(d,(200,60),'LOST PROPERTY',ft('k',62),'#f3ead2',maxw=360); T(d,(200,122),'please ask, we lost the key',ft('h',34),'#f3d8b0',maxw=350); put('lostp',i)
i,d=new(300,130,'#f3ead2'); T(d,(150,64),'OPEN',ft('k',96),'#2f7a4a'); d.rectangle([5,5,294,124],outline='#2f7a4a',width=7); put('open',i)
i,d=new(300,130,'#f3ead2'); T(d,(150,64),'BACK AT 6',ft('k',72),'#b3201c',maxw=270); d.rectangle([5,5,294,124],outline='#b3201c',width=7); put('back',i)
i,d=new(420,420,'#f3f0e6'); el(d,210,210,200,200,'#f7f1dd','#5a3a20',16); [d.line([ang(210,210,186,k*math.pi/6),ang(210,210,156 if k%3 else 140,k*math.pi/6)],fill='#2a1a10',width=12 if k%3 else 18) for k in range(12)]; [T(d,ang(210,210,112,(k-3)*math.pi/6),t,ft('a',62),'#2a1a10') for k,t in((12,'XII'),(3,'III'),(6,'VI'),(9,'IX'))]; put('dial',i)
# boxes for the toy store window
def gb(n,w,h,c,title,draw,f='t'): i,d=new(w,h,c); rays(d,w,h,w/2,h*.58,shade(c,1.12 if sum(hexc(c))<380 else .92),14,.2); draw(d,w/2,h*.60,min(w,h)); T(d,(w/2,h*.15),title,ft(f,h*.15),'#fff6dc',maxw=w*.9,stroke=5,sc=shade(c,.35)); d.rectangle([4,4,w-5,h-5],outline=shade(c,.55),width=5); put(n,wear(i,.05,len(n)))
gb('gb0',320,400,'#2f5f8a','TIN ROBOT',lambda d,x,y,q:robot(d,x,y+10,q*.30)); gb('gb1',320,400,'#c9502c','BRAVE BEAR',lambda d,x,y,q:bear(d,x,y+10,q*.30)); gb('gb2',320,400,'#1c2a5a','ROCKET',lambda d,x,y,q:rocket(d,x,y-10,q*.32),'u'); gb('gb3',420,300,'#3f8a5a','DINO DIG',lambda d,x,y,q:dino(d,x-20,y,q*.36),'w'); gb('gb4',420,300,'#8a2f5a','PIRATE SHIP',lambda d,x,y,q:(d.rectangle([5,y+60,2*x-5,295],fill='#2a6f9c'),ship(d,x,y+4,q*.34)),'r'); gb('gb5',420,300,'#e0a02c','DUCK RACE',lambda d,x,y,q:[duck(d,x+a*96,y+34-abs(a)*8,q*.16,c) for a,c in((-1.15,'#d23a2c'),(0,'#f7e7a0'),(1.1,'#2f86c9'))],'c')
i,d=grad(500,300,'#8ec9e8','#e8d8b0'); [el(d,x,y,60,22,'#ffffff') for x,y in((90,60),(380,50),(330,66))]; d.polygon([(0,300),(0,210),(150,170),(300,215),(500,180),(500,300)],fill='#7fae5a'); d.polygon([(200,300),(246,190),(262,190),(320,300)],fill='#8a8478'); car(d,120,250,56); put('skyb',i)
i,d=new(256,256,'#7a1622'); [el(d,x+(y//32%2)*16,y,4,4,'#a8323c') for x in range(0,260,32) for y in range(0,260,32)]; put('carpet',i)
shelve('square',2048,2048)
