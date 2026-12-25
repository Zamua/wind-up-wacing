# Everything printed on the holiday: posters, the menu of the dining car, numbers on doors, the map of the pistes, towels, games and signs on the ship. One sheet for all four places.
from artkit import *
K_='#15171b'; W_='#f7f1e2'; N_='#16233f'; R_='#c0392b'; G_o='#d9a63a'
def border(d,w,h,c,k=8,q=14): rr(d,k/2,k/2,w-1-k/2,h-1-k/2,q,None,c,k)
def owl(d,x,y,q,c=G_o,e=N_):
    el(d,x,y+q*.1,q*.62,q*.85,c); [d.polygon([(x+s*q*.15,y-q*.62),(x+s*q*.55,y-q*1.0),(x+s*q*.6,y-q*.35)],fill=c) for s in(-1,1)]; [el(d,x+s*q*.27,y-q*.25,q*.25,q*.25,W_) for s in(-1,1)]; [d.arc([x+s*q*.27-q*.16,y-q*.34,x+s*q*.27+q*.16,y-q*.1],20,160,fill=e,width=max(3,int(q*.07))) for s in(-1,1)]; d.polygon([(x-q*.09,y-q*.08),(x+q*.09,y-q*.08),(x,y+q*.12)],fill=R_); [d.arc([x-q*.35+k*q*.22,y+q*.25,x-q*.1+k*q*.22,y+q*.5],20,160,fill=e,width=max(2,int(q*.05))) for k in range(3)]
def anchor(d,x,y,q,c):
    w=max(4,int(q*.16)); el(d,x,y-q*.78,q*.17,q*.17,None,c,w); d.line([(x,y-q*.6),(x,y+q*.8)],fill=c,width=w); d.line([(x-q*.4,y-q*.35),(x+q*.4,y-q*.35)],fill=c,width=w); d.arc([x-q*.75,y-q*.7,x+q*.75,y+q*.85],15,165,fill=c,width=w)
def flake(d,x,y,q,c):
    w=max(3,int(q*.12))
    for k in range(6):
        a=k*math.pi/3; d.line([(x,y),ang(x,y,q,a)],fill=c,width=w); [d.line([ang(x,y,q*.6,a),ang(*ang(x,y,q*.6,a),q*.36,a+s*.9)],fill=c,width=w) for s in(-1,1)]
def pine(d,x,y,q,c): [d.polygon([(x,y-q*(1-.28*k)),(x-q*(.28+.13*k),y-q*(.45-.3*k)),(x+q*(.28+.13*k),y-q*(.45-.3*k))],fill=c) for k in range(3)]
# ---- posters: where they all are going
def poster(n,top,sub,draw,a,b,ink=W_):
    i,d=grad(340,470,a,b); draw(d); T(d,(170,72),top,ft('i',50),ink,maxw=292); d.rectangle([0,410,340,470],fill=K_); T(d,(170,436),sub,ft('h',28),W_,maxw=296); border(d,340,470,W_,9,2); put(n,wear(i,.05,len(top)))
def p_train(d): [el(d,(x*83)%340,(x*47)%180+110,2,2,W_) for x in range(30)]; d.polygon([(0,330),(120,250),(220,300),(340,230),(340,410),(0,410)],fill='#0f1a30'); d.rectangle([0,360,340,410],fill='#0a1020'); rr(d,-30,300,250,364,16,'#2f4f86'); [rr(d,12+k*46,314,42+k*46,340,5,'#ffd98a') for k in range(5)]; d.polygon([(250,300),(300,318),(312,364),(250,364)],fill='#2f4f86'); owl(d,262,200,38)
def p_ski(d): d.polygon([(0,300),(90,170),(170,290),(250,150),(340,280),(340,410),(0,410)],fill='#8fb4d8'); d.polygon([(0,360),(340,260),(340,410),(0,410)],fill='#f4f8fc'); [pine(d,x,y,52,'#1f4f46') for x,y in((40,380),(290,300),(320,330))]; car(d,170,318,52,'#c22f22')
def p_beach(d): d.rectangle([0,250,340,320],fill='#2f9fb8'); d.polygon([(0,300),(340,330),(340,410),(0,410)],fill='#ecd29a'); el(d,250,200,40,40,'#fff0b0'); d.pieslice([40,210,200,340],180,360,fill=R_); [d.pieslice([40+k*32,210,72+k*32+32*0,340],180,360,fill=W_) for k in(1,3)]; d.line([(120,270),(130,390)],fill='#8a5230',width=7); duck(d,236,340,34)
def p_ship(d): d.rectangle([0,330,340,410],fill='#17406a'); d.polygon([(20,290),(320,270),(286,372),(56,372)],fill=N_); d.rectangle([84,226,272,290],fill=W_); d.rectangle([108,196,246,228],fill=W_); [(d.polygon([(x,140),(x+34,136),(x+40,198),(x+4,198)],fill=R_)) for x in(126,186)]; [el(d,100+k*28,258,8,8,'#ffd98a') for k in range(6)]; el(d,280,130,26,26,'#fff6d8')
poster('po0','THE\nNIGHT OWL','you sleep. we go.',p_train,'#16233f','#31508a'); poster('po1','SNOW','it is all downhill from here',p_ski,'#e8965a','#f7dca0','#7a2a1c'); poster('po2','THE SEA','now with more sand',p_beach,'#f2b45a','#f7e4b0','#8a2f1c'); poster('po3','QUEEN\nOF SUDS','the biggest thing in any bath',p_ship,'#17406a','#e8965a')
# ---- the train
i,d=new(420,600,'#f3e7cc'); border(d,420,600,N_,10,8); rr(d,16,16,403,583,6,None,G_o,4); owl(d,210,92,50,N_,W_); T(d,(210,182),'DINING CAR',ft('n',52),N_,maxw=350)
for k,(a,b) in enumerate((('Soup of the day','(it is night)'),('Fish, facing forwards','14'),('Pie, slightly shaken','9'),('Toast for two','4'),('Something on a trolley','ask'))): T(d,(40,246+k*56),a,ft('P',30),K_,maxw=290,anchor='lm'); T(d,(384,246+k*56),b,ft('P',28),R_,maxw=110,anchor='rm')
T(d,(210,545),'please hold on to your peas',ft('h',26),N_,maxw=350); put('menu',wear(i,.04,3))
for k in range(4): i,d=new(120,150,N_); border(d,120,150,G_o,7,16); T(d,(60,78),str(11+k),ft('a',84),G_o,maxw=94); put(f'num{k}',i)
i,d=new(620,120,N_); border(d,620,120,G_o,6,10); owl(d,62,64,34); T(d,(350,62),'NIGHT OWL EXPRESS',ft('n',54),G_o,maxw=480); put('owlname',i)
i,d=new(520,130,W_); d.rectangle([0,0,96,130],fill=R_); T(d,(48,68),'!',ft('s',96),W_); T(d,(306,48),'MIND THE FLOOR',ft('o',46),K_,maxw=390); T(d,(306,96),'it does not mind you',ft('h',30),K_,maxw=380); put('mind',i)
i,d=new(360,470,W_); d.rectangle([0,0,360,76],fill=N_); T(d,(180,40),'STOPS',ft('o',48),G_o)
for k,(a,b) in enumerate((('22:10','Home'),('23:40','Tunnel'),('00:55','Longer Tunnel'),('02:20','Snowy Top'),('04:05','Sandy Bottom'),('05:30','Harbour'),('late','Home again'))): d.line([(60,120+k*48),(60,120+min(6,k+1)*48)],fill=R_,width=8); el(d,60,120+k*48,13,13,W_,R_,6); T(d,(92,121+k*48),a,ft('f',24),K_,anchor='lm'); T(d,(172,121+k*48),b,ft('h',32),K_,maxw=176,anchor='lm')
put('stops',i)
i,d=new(300,200,'#f6e2b0'); border(d,300,200,R_,8,10); T(d,(150,66),'BUFFET',ft('n',60),R_,maxw=260); T(d,(150,136),'closed until hungry',ft('h',32),K_,maxw=260); put('buffet',i)
for n,(c,t,dr) in enumerate((('#8fc7e8','GREETINGS\nFROM THE HILL',lambda d:pine(d,240,170,70,'#1f4f46')),('#f2b45a','WISH YOU\nWERE SAND',lambda d:duck(d,238,140,40)),('#31508a','STILL ON\nTHE TRAIN',lambda d:owl(d,240,130,44)))): i,d=new(300,200,c); dr(d); T(d,(104,76),t,ft('p',34),W_,maxw=178,sp=1.5); border(d,300,200,W_,12,2); put(f'card{n}',i)
i,d=new(360,480,'#e8c23a'); T(d,(180,60),'PUZZLES',ft('t',66),R_,maxw=320); T(d,(180,112),'FOR LONG JOURNEYS',ft('o',28),K_)
g=random.Random(4)
for a in range(8):
    for b in range(8): d.rectangle([44+a*34,150+b*34,76+a*34,182+b*34],fill=K_ if g.random()<.24 else W_)
T(d,(180,452),'nr. 7',ft('h',28),K_); put('puzzle',i)
# ---- the ski cabin
i,d=new(560,170,'#5b3218'); border(d,560,170,'#3a1f10',12,20); T(d,(280,70),'THE WARM BOOT',ft('r',60),'#f3dca8',maxw=490); T(d,(280,128),'soup · socks · beds',ft('h',34),'#f3dca8'); put('hut',wear(i,.06,2))
i,d=new(560,420,'#dfeaf4'); d.polygon([(0,420),(0,250),(140,90),(230,190),(360,50),(560,260),(560,420)],fill='#ffffff'); [pine(d,x,y,44,'#2f6b5a') for x,y in((60,330),(110,370),(480,340),(520,300),(300,390),(200,260))]
for P,c in((((350,70),(300,150),(360,220),(280,300),(330,390)),'#2f6fc9'),(((360,70),(430,170),(400,260),(470,390)),R_),(((140,110),(160,220),(110,280),(180,390)),K_)): d.line(P,fill=c,width=11,joint='curve'); [el(d,*p,8,8,c) for p in P]
d.line([(350,64),(500,392)],fill='#555',width=4); rr(d,0,0,560,54,0,N_); T(d,(280,28),'WAYS DOWN',ft('o',40),W_); T(d,(74,82),'you are here\n(probably)',ft('h',26),R_); put('piste',i)
for k,c in enumerate((R_,'#2f6fc9')): i,d=new(260,150,c); border(d,260,150,W_,8,6); T(d,(130,78),str(k+1),ft('s',110),W_); flake(d,48,76,30,W_); flake(d,212,76,30,W_); put(f'gate{k}',i)
i,d=new(300,300,'#f2c21c'); d.polygon([(150,18),(282,150),(150,282),(18,150)],fill='#f2c21c',outline=K_,width=10); el(d,176,170,52,52,W_,K_,6); [d.line([(60+k*12,90+k*22),(118+k*8,118+k*18)],fill=K_,width=8) for k in range(3)]; put('snowball',i)
i,d=new(420,150,'#2f6fc9'); T(d,(210,56),'SKI SCHOOL',ft('t',58),W_,maxw=380); T(d,(210,114),'falling from 9 to 5',ft('h',34),W_); border(d,420,150,W_,7,10); put('school',i)
i,d=new(420,120,K_); T(d,(210,62),'UP  UP  UP',ft('o',66),'#f2c21c',maxw=390); put('up',i)
# ---- the beach
ST=[('#e9e2cf',R_),('#e9e2cf','#2a6fa8'),('#f0b92e','#e8772c'),('#1f8a86','#f3ead2')]
for k,(a,b) in enumerate(ST):
    i,d=new(220,400,a); [d.rectangle([0,q*50,220,q*50+24],fill=b) for q in range(8)] if k%2==0 else [d.rectangle([q*44,0,q*44+20,400],fill=b) for q in range(5)]
    if k==2: duck(d,104,200,62)
    if k==3: anchor(d,110,190,80,R_)
    [d.line([(x,0),(x,10)],fill=W_,width=3) for x in range(4,220,8)]; [d.line([(x,390),(x,400)],fill=W_,width=3) for x in range(4,220,8)]; put(f'towel{k}',wear(i,.07,k))
i,d=new(420,300,W_); d.rectangle([0,0,420,66],fill='#e23f8c'); T(d,(210,36),'ICES',ft('t',56),W_)
for k,(a,c) in enumerate((('One ball','#f2a0b8'),('Two balls','#8ad0b8'),('Too many balls','#f2d15a'))): el(d,50,112+k*66,22,22,c); d.polygon([(30,118+k*66),(70,118+k*66),(50,154+k*66)],fill='#c98d4a'); T(d,(92,122+k*66),a,ft('h',42),K_,anchor='lm',maxw=300)
put('ices',i)
i,d=new(420,260,'#f3ead2'); T(d,(210,62),'NO WAVES',ft('s',58),N_,maxw=380); T(d,(210,120),'AFTER 10 PM',ft('s',44),N_,maxw=380); T(d,(210,196),'(the sea has been told)',ft('h',34),R_,maxw=370); border(d,420,260,N_,9,12); put('nowaves',wear(i,.08,6))
i,d=new(300,230,'#2a6fa8'); d.rectangle([0,0,300,60],fill=W_); T(d,(150,142),'COOL BOX',ft('b',46),W_,maxw=270); T(d,(150,192),'mostly sandwiches',ft('h',28),W_); put('cool',i)
i,d=new(300,420,'#f2d15a'); T(d,(150,70),'THE\nCASTLE',ft('i',58),R_,maxw=270); d.rectangle([60,230,240,360],fill='#d9a860'); [d.rectangle([60+k*40,206,82+k*40,232],fill='#d9a860') for k in range(5)]; rr(d,126,290,174,362,22,K_); d.line([(150,206),(150,150)],fill=K_,width=5); d.polygon([(150,150),(196,164),(150,180)],fill=R_); T(d,(150,392),'a beach novel',ft('h',28),K_); put('novel',i)
# ---- the ship
i,d=new(700,130,W_); T(d,(350,68),'QUEEN OF SUDS',ft('a',86),N_,maxw=660); put('shipname',i)
i,d=new(420,130,N_); border(d,420,130,W_,6,14); anchor(d,62,66,40,W_); T(d,(258,68),'LIDO DECK',ft('o',60),W_,maxw=290); put('lido',i)
i,d=new(420,130,N_); border(d,420,130,W_,6,14); anchor(d,62,66,40,W_); T(d,(258,68),'BALLROOM',ft('n',56),W_,maxw=290); put('ballroom',i)
i,d=new(300,300,W_); [d.pieslice([10,10,290,290],k*90-20,k*90+20,fill=R_) for k in range(4)]; el(d,150,150,82,82,N_); anchor(d,150,152,52,W_); put('buoy',i)
i,d=new(360,700,'#3f7a5a'); P=[(180,30),(330,190),(330,560),(180,670),(30,560),(30,190)]; d.polygon([(180,20),(340,330),(20,330)],fill='#3f7a5a',outline=W_,width=9); d.rectangle([20,330,340,520],fill=None,outline=W_,width=9); d.line([(180,170),(180,520)],fill=W_,width=9); d.line([(100,176),(260,176)],fill=W_,width=9); T(d,(180,122),'10',ft('o',80),W_); [T(d,q,t,ft('o',84),W_) for q,t in(((130,258),'8'),((230,258),'8'),((100,428),'7'),((260,428),'7'))]; d.rectangle([20,520,340,680],fill=R_,outline=W_,width=9); T(d,(180,602),'10 OFF',ft('o',64),W_,maxw=280); put('shuffle',i)
i,d=new(420,300,'#17406a'); T(d,(210,54),'TONIGHT',ft('m',50),'#ffd98a',maxw=380); [T(d,(210,120+k*48),t,ft('h',36),W_,maxw=380) for k,t in enumerate(('20:00  dinner, tilted','21:00  dancing, sideways','22:00  chairs, everywhere','all night  the slide'))]; put('tonight',i)
i,d=new(420,140,'#f2c21c'); T(d,(210,50),'NO SPLASHING',ft('o',48),K_,maxw=390); T(d,(210,104),'the pool does it by itself',ft('h',32),K_,maxw=380); put('nosplash',i)
i,d=new(300,120,'#0e7a46'); T(d,(150,62),'BOATS',ft('o',70),W_); put('boats',i)
print(len(items),'pictures'); shelve('holiday',2048,2560)
