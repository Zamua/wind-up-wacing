# Everything printed or drawn in the classroom: the blackboard, the map, the alphabet over the board, children's pictures, posters, exercise books.
from artkit import *
CH='#e8ece4'
def chalk(i,k=.45,seed=2):   # chalk is grainy: what is drawn on i (light on dark) lets the board show through
    a=np.asarray(i).astype(float); q=np.random.RandomState(seed); n=q.rand(i.height,i.width); n=np.asarray(Image.fromarray((n*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))).astype(float)/255; n=np.clip((n-.32)*3.2,0,1); return a,n
def board(w,h,draw,seed=1):
    q=np.random.RandomState(seed); base=np.array([38,62,52.]); s1=np.asarray(Image.fromarray((q.rand(12,30)*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)/255; s2=np.asarray(Image.fromarray((q.rand(40,14)*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)/255; B=base[None,None]*(1+.22*(s1-.5)[...,None])+((s2-.35).clip(0)*26)[...,None]
    m=Image.new('RGB',(w,h),'#000000'); draw(ImageDraw.Draw(m)); a,n=chalk(m,seed=seed); v=a.max(2)/255; v=v*(.42+.58*n); c=np.where(a.max(2,keepdims=True)>8,a/np.maximum(1,a.max(2,keepdims=True))*245,0); return Image.fromarray(np.clip(B*(1-v[...,None]*.92)+c*v[...,None]*.92,0,255).astype(np.uint8))
def b0(d):
    f=ft('g',58); Y='#ffe88a'; P='#ffb0c0'; B='#a8dcff'
    for k in range(6): T(d,(34,46+k*74),'I must not race at night.',ft('g',46),CH,anchor='lm')
    T(d,(34,46+6*74),'I must not ra',ft('g',46),CH,anchor='lm')
    d.line([(600,30),(600,520)],fill=CH,width=5); T(d,(800,60),'TODAY',ft('g',66),Y); d.line([(700,94),(900,94)],fill=Y,width=5); [T(d,(640,146+k*62),t,ft('g',48),CH,anchor='lm') for k,t in enumerate(('1. Sums','2. Spelling','3. Wheels','4. Nap'))]; el(d,1010,190,52,52,None,Y,6); [d.line([ang(1010,190,66,a),ang(1010,190,92,a)],fill=Y,width=6) for a in np.arange(0,6.28,.7)]
    car(d,880,430,120,'#ff9a8a',CH,'5'); d.line([(700,470),(1100,470)],fill=CH,width=5); [d.line([(700-60*k-10,400+22*k),(748-50*k,400+22*k)],fill=B,width=5) for k in range(3)] if 0 else None
    T(d,(1380,64),'7 x 8 = 54 ?',ft('g',74),CH); d.line([(1470,30),(1570,100)],fill=P,width=8); T(d,(1390,150),'3 + 4 + 5 = 12',ft('g',60),CH); T(d,(1330,250),'g = 26',ft('g',60),Y); T(d,(1540,250),'v = 44',ft('g',60),Y)
    d.polygon([(1200,520),(1500,520),(1500,340)],outline=B,width=6); T(d,(1350,545),'4',ft('g',44),B); T(d,(1525,430),'3',ft('g',44),B); T(d,(1335,410),'5',ft('g',44),B); el(d,1610,430,46,60,None,P,6); el(d,1594,416,5,7,P); el(d,1626,416,5,7,P); d.arc([1586,424,1634,466],20,160,fill=P,width=5)
put('board',board(1700,560,b0))
put('slate',board(300,300,lambda d:None,4))
# a map of everywhere worth going
def isle(d,cx,cy,rx,ry,c,seed,n=70):
    q=random.Random(seed); ph=[(q.uniform(0,6.28),q.uniform(.04,.22)/(k+1)**.55) for k in range(9)]; P=[]
    for i in range(n): a=2*math.pi*i/n; k=1+sum(b*math.sin((j+2)*a+p) for j,(p,b) in enumerate(ph)); P.append((cx+math.cos(a)*rx*k,cy+math.sin(a)*ry*k))
    [d.line(P+[P[0]],fill=x,width=w,joint='curve') for x,w in(('#a9d3dc',26),('#92c4d0',13))]; d.polygon(P,fill=c); d.line(P+[P[0]],fill='#6b5a42',width=3); return P
W_,H_=1150,620; i,d=new(W_,H_,'#bfe0e4'); [d.line([(x,0),(x,H_)],fill='#abd2d8',width=2) for x in range(0,W_,115)]; [d.line([(0,y),(W_,y)],fill='#abd2d8',width=2) for y in range(0,H_,103)]
L=[(230,190,150,90,'#e8c46a',1,'CARPETLAND'),(560,150,120,70,'#9cc06a',2,'KITCHENIA'),(880,190,150,100,'#e39a72',3,'ATTICA'),(300,440,130,85,'#c7a0cc',4,'SOFA ISLANDS'),(650,430,150,95,'#f0d98a',5,'THE BACK YARD'),(960,460,100,70,'#8fb8a0',6,'GARAGIA'),(480,300,40,26,'#e8c46a',7,''),(770,300,34,22,'#9cc06a',8,''),(110,360,44,30,'#e39a72',9,'')]
for x,y,a,b,c,sd,t in L: isle(d,x,y,a,b,c,sd)
for x,y in((250,150),(278,162),(222,166),(860,150),(892,140),(925,158),(640,390),(670,402)): d.polygon([(x-20,y+16),(x,y-22),(x+20,y+16)],fill='#8a7458'); d.polygon([(x-7,y-8),(x,y-22),(x+7,y-8)],fill='#f7f2e6')
for x,y,a,b,c,sd,t in L: T(d,(x,y+24),t,ft('a',32),'#4a3426',maxw=a*1.8) if t else None
for t,x,y in(('Bathtub Sea',415,262),('Gulf of Spilled Milk',705,64),('Sea of Socks',480,560)): T(d,(x,y),t,ft('p',25),'#4c8a99')
P=[(x,540-60*math.sin(x/110)) for x in range(60,1090,26)]; [d.line([P[k],P[k+1]],fill='#c22f22',width=5) for k in range(0,len(P)-1,2)]; el(d,1050,95,44,44,'#f7f2e6','#4a3426',3); star(d,1050,95,40,'#c22f22',4,.3); T(d,(1050,38),'N',ft('a',28),'#4a3426'); d.rectangle([5,5,W_-6,H_-6],outline='#4a3426',width=8); put('map',wear(i,.06,3))
# the alphabet
AB='A apple B bear C car D duck E egg F fish G gear H hat I ink J jam K key L lamp M moon N nut O owl P pig Q quilt R robot S star T tin U uh V van W wheel X box Y yoyo Z zip'.split(); CL=['#d23a2c','#2f86c9','#3f9d5a','#e0a02c','#8a5ac0']
for h in range(2):
    i,d=new(1300,104,'#f7f2e2')
    for k in range(13):
        q=h*13+k; x=k*100+50; c=CL[q%5]; d.rectangle([k*100+3,3,k*100+97,101],outline=c,width=4); T(d,(x,42),AB[q*2]+AB[q*2].lower(),ft('t',44),c,maxw=80); T(d,(x,86),AB[q*2+1],ft('h',21),'#4a3426')
    put(f'abc{h}',i)
# what the children painted
def kid(n,f,bg='#f7f2e2',w=300,h=230): i,d=new(w,h,bg); f(d); T(d,(w-12,h-16),n[1],ft('g',22),'#5a5048',anchor='rm'); put(n[0],wear(i,.08,len(n[1])))
sky=lambda d,g='#7fb85a':(d.rectangle([0,0,300,160],fill='#a8d8f0'),d.rectangle([0,160,300,230],fill=g),el(d,268,26,34,34,'#ffd23f'))
kid(('kid0','Mia, 6'),lambda d:(sky(d),d.rectangle([80,90,190,180],fill='#e0785a'),d.polygon([(66,92),(135,36),(204,92)],fill='#8a3a2a'),d.rectangle([122,130,150,180],fill='#6a4a30'),d.rectangle([92,104,116,126],fill='#ffe9a0'),d.rectangle([156,104,180,126],fill='#ffe9a0'),car(d,230,184,42,'#c22f22')))
kid(('kid1','Theo'),lambda d:(sky(d,'#e8c46a'),dino(d,140,130,64)))
kid(('kid2','Ana'),lambda d:(d.rectangle([0,0,300,230],fill='#20305a'),[star(d,r.uniform(10,290),r.uniform(10,190),r.uniform(3,8),'#ffe08a') for _ in range(24)],rocket(d,150,104,60)))
kid(('kid3','Sam (cat)'),lambda d:(el(d,140,140,74,50,'#e08a3a'),el(d,212,96,36,32,'#e08a3a'),d.polygon([(186,76),(190,40),(212,68)],fill='#e08a3a'),d.polygon([(214,66),(238,40),(240,78)],fill='#e08a3a'),d.line([(68,130),(34,90),(44,60)],fill='#e08a3a',width=16),[el(d,x,94,4,6,'#222') for x in(202,224)],[d.line([(x,180),(x,206)],fill='#e08a3a',width=14) for x in(100,130,160,186)]))
kid(('kid4','Bo'),lambda d:(sky(d,'#6aa0c8'),duck(d,140,140,62)))
kid(('kid5','Lena'),lambda d:(robot(d,150,120,74,'#c9502c','#5aa05a')),'#e8dff0')
# posters
i,d=new(420,560,'#f3ead2'); d.rectangle([8,8,411,551],outline='#2f5f8a',width=8); T(d,(210,64),'CLASS RULES',ft('t',54),'#c22f22',maxw=370); [T(d,(40,150+k*78),t,ft('h',42),'#2a3a5a',anchor='lm',maxw=350) for k,t in enumerate(('1. Hands up.','2. Shoes on.','3. No running.','4. No driving.','5. Share the glue.'))]; put('rules',wear(i,.05,7))
i,d=new(520,520,'#f7f2e2'); [d.rectangle([10+a*50,10+b*50,60+a*50,60+b*50],fill=('#ffd98a' if a==0 or b==0 else '#fbe9e0' if (a+b)%2 else '#e4eef4'),outline='#b8a888') for a in range(10) for b in range(10)]; [T(d,(35+a*50,35+b*50),str((a+1)*(b+1)),ft('t',22),'#c22f22' if a==b else '#3a3a4a') for a in range(10) for b in range(10)]; put('times',i)
i,d=grad(420,560,'#8ec9e8','#dff0ee'); T(d,(210,50),'THE WIND-UP CAR',ft('k',46),'#17265a',maxw=380); car(d,210,210,150,'#6db59a','#f2ead6','8'); [T(d,(x,y),t,ft('g',30),'#17265a') for x,y,t in((90,110,'spring'),(320,120,'key'),(80,300,'wheel'),(330,300,'wheel'),(210,340,'more spring'))]; el(d,210,440,70,70,'#f3ead2','#17265a',5); [d.arc([210-q,440-q,210+q,440+q],0,300,fill='#8d959e',width=6) for q in(20,34,48,60)]; put('carpost',wear(i,.05,8))
for k,(c,t) in enumerate((('#2f6b4f','SUMS'),('#8a2f3a','SPELLING'),('#28587f','DRAWING'),('#d9a02c','SECRETS'))): i,d=new(300,400,c); rr(d,50,60,250,170,6,'#f7f2e2'); T(d,(150,96),t,ft('b',36),'#2a2a2a',maxw=180); d.line([(70,140),(230,140)],fill='#8a8a8a',width=3); d.rectangle([0,0,20,399],fill=shade(c,.6)); put(f'ex{k}',wear(i,.10,k+3))
i,d=new(1400,90,'#e2b768'); [d.line([(20+q*13.6,0),(20+q*13.6,(46 if q%10==0 else 34 if q%5==0 else 22))],fill='#3a2a16',width=3) for q in range(100)]; [T(d,(20+q*136,66),str(q),ft('e',30),'#3a2a16') for q in range(11)]; put('ruler',wear(i,.12,9))
i,d=new(300,300,'#f7f4ea'); el(d,150,150,146,146,'#f7f4ea','#1c1e22',8); [T(d,ang(150,150,112,-math.pi/2+q*math.pi/6),str(q or 12),ft('b',30),'#1c1e22') for q in range(12)]; d.line([(150,150),ang(150,150,70,-1.2)],fill='#1c1e22',width=10); d.line([(150,150),ang(150,150,104,2.4)],fill='#1c1e22',width=6); el(d,150,150,9,9,'#c22f22'); put('clock',i)
i,d=new(360,120,'#2f5f4a'); d.rectangle([6,6,353,113],outline='#f3ead2',width=5); T(d,(180,60),'ROOM 5B',ft('a',62),'#f3ead2'); put('door',i)
i,d=new(600,300,'#7fc0d8'); [isle(d,x,y,a,b,c,sd) for x,y,a,b,c,sd in((110,110,70,50,'#9cc06a',11),(170,220,44,50,'#e8c46a',12),(330,120,84,56,'#e39a72',13),(350,230,50,36,'#9cc06a',14),(500,110,64,46,'#c7a0cc',15),(520,232,50,26,'#f0d98a',16))]; d.rectangle([0,0,600,14],fill='#f7f4ea'); d.rectangle([0,286,600,300],fill='#f7f4ea'); put('globe',i)
i,d=new(420,120,'#1c2a5a'); [star(d,20+q*42,60,14,'#ffd23f') for q in range(10)]; put('border',i)
i,d=new(400,280,'#f7f2e2'); [d.line([(0,y),(400,y)],fill='#a8c4dc',width=2) for y in range(40,280,24)]; d.line([(50,0),(50,280)],fill='#e08a8a',width=3); T(d,(64,54),'My holiday',ft('g',34),'#28407a',anchor='lm'); [d.line([(64,y),(64+r.randint(220,300),y)],fill='#5a70a0',width=5) for y in range(90,240,24)]; T(d,(330,250),'9/10',ft('g',44),'#c22f22'); put('page',i)
shelve('school',2400,1700)
