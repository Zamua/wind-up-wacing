# Everything printed in the library: rows of books, covers, an open picture book, signs.
from artkit import *
C=['#8a2f2a','#2f5f4a','#28587f','#b8862e','#5a3a5a','#7a4a2a','#3a3f4a','#a8542c','#4a6a3a','#1f3a5a','#9c8a5a','#6a1f3a']; GD='#e8c878'
def books(k,w=340,h=260,n=9,tall=False):
    q=random.Random(k*13+5); i,d=new(w,h,'#1c1410'); x=0; base=C[q.randrange(len(C))]; same=q.random()<.42      # a set of one kind, or all sorts
    while x<w-2:
        t=q.randint(24,46) if not same else 38; t=min(t,w-x) if w-x-t>14 else w-x; c=base if same else C[q.randrange(len(C))]; a=np.linspace(0,1,t); 
        for u in range(t): d.line([(x+u,0),(x+u,h)],fill=shade(c,.62+.62*math.sin(math.pi*min(1,(u+1)/t))))
        for y in((.10,.14,.78,.82) if q.random()<.6 or same else (.2,.7)): d.rectangle([x+2,h*y,x+t-3,h*y+3],fill=GD if same or q.random()<.7 else shade(c,1.6))
        if q.random()<.75 or same:
            L=Image.new('RGB',(int(h*.5),t-6),shade(c,.8) if q.random()<.5 else '#ece0c4'); dd=ImageDraw.Draw(L); f=ft(q.choice('aCtrhPk'),t*.5); T(dd,(L.width/2,L.height/2),q.choice(['TIDES','OWLS','MAPS OF NOWHERE','SOUP','A SHORT NAP','WHEELS','THE FOG','MOSS','KNOTS','LOST KEYS','VOL. '+str(1+int(x/38)),'BRIDGES','PLUMS','NIGHT TRAINS','ROOFS','SALT']) if not same else 'VOL. '+str(1+int(x/38)),f,GD if L.getpixel((0,0))!=(236,224,196) else '#3a2a1a',maxw=L.width-8); i.paste(L.rotate(90,expand=True),(x+3,int(h*.22)))
        x+=t
    put(f'row{k}',i)
for k in range(16): books(k)
# a very large picture book, open: the hare and the tortoise, more or less
def page(n,f,num):
    i,d=new(560,640,'#f3e9d0'); [d.line([(x,0),(x,640)],fill=shade('#f3e9d0',1-.22*(1-x/60)),width=1) for x in range(60)] if num%2 else [d.line([(560-x,0),(560-x,640)],fill=shade('#f3e9d0',1-.22*(1-x/60)),width=1) for x in range(60)]; f(d); T(d,(280,610),str(num),ft('P',26),'#6a5a40'); put(n,wear(i,.04,num))
def land(d,y=360,sky='#a9d6e4',g='#8fb85a'): d.rectangle([40,40,520,420],fill=sky); d.polygon([(40,y),(160,y-50),(320,y-14),(520,y-70),(520,420),(40,420)],fill=g); el(d,440,100,36,36,'#ffd86a')
def turtle(d,x,y,q): d.pieslice([x-q,y-q*.9,x+q,y+q*.9],180,360,fill='#5a7a3a'); d.rectangle([x-q,y,x+q,y+q*.12],fill='#8a7a4a'); el(d,x+q*1.25,y-q*.1,q*.3,q*.26,'#8aa85a'); el(d,x+q*1.35,y-q*.16,q*.05,q*.06,'#222'); [el(d,x+a*q,y+q*.24,q*.16,q*.22,'#8aa85a') for a in(-.6,.6)]; d.line([(x,y-q*1.0),(x,y-q*1.2)],fill='#d9a63a',width=6); [el(d,x+s*q*.14,y-q*1.3,q*.12,q*.1,None,'#d9a63a',5) for s in(-1,1)]
def hare(d,x,y,q): el(d,x,y,q*.8,q*.42,'#b08a60'); el(d,x+q*.85,y-q*.35,q*.32,q*.28,'#b08a60'); [d.polygon([(x+q*(.7+k*.12),y-q*.5),(x+q*(.3+k*.12),y-q*1.2),(x+q*(.85+k*.12),y-q*.55)],fill='#b08a60') for k in(0,1)]; el(d,x+q*.95,y-q*.4,q*.05,q*.06,'#222'); d.line([(x-q*.5,y+q*.3),(x-q*.9,y+q*.6)],fill='#8a6a48',width=int(q*.16)); d.line([(x+q*.5,y+q*.3),(x+q*.9,y+q*.55)],fill='#8a6a48',width=int(q*.16)); el(d,x-q*.8,y-q*.1,q*.16,q*.16,'#f3ead2')
tx=lambda d,s:T(d,(280,506),s,ft('P',36),'#3a2a1a',maxw=470,sp=1.25)
page('pg0',lambda d:(land(d),turtle(d,180,350,56),hare(d,370,330,60),tx(d,'The hare was quicker.\nEverybody knew that.')),12)
page('pg1',lambda d:(land(d,350,'#f0c89a','#c8a85a'),hare(d,400,290,40),turtle(d,150,360,64),tx(d,'But nobody had ever\nwound up the tortoise.')),13)
page('pg2',lambda d:(land(d,340,'#8a7ac0','#5a6a8a'),[star(d,x,y,8,'#ffe9a0') for x,y in((90,90),(180,130),(300,80),(250,170))],turtle(d,330,330,66),[d.line([(120,y),(220,y)],fill='#f3ead2',width=5) for y in(300,320,340)],tx(d,'Whirr.')),14)
page('pg3',lambda d:(land(d,360,'#f7dca0','#8fb85a'),d.line([(120,150),(120,380)],fill='#6a4a30',width=10),d.line([(440,150),(440,380)],fill='#6a4a30',width=10),d.rectangle([110,140,450,190],fill='#c22f22'),T(d,(280,165),'FINISH',ft('t',40),'#fff6dc'),turtle(d,300,350,60),tx(d,'The end.')),15)
for k,(c,t,g) in enumerate((('#7a1f2a','A HISTORY\nOF CORNERS','*'),('#1f3a5a','THE GREAT\nATLAS','o'),('#2f5a3a','BIRDS WHO\nWALK','*'),('#5a3a1f','ENCYCLOPEDIA\nM to N','o'))):
    i,d=new(420,560,c); d.rectangle([18,18,401,541],outline=GD,width=5); d.rectangle([30,30,389,529],outline=GD,width=2); T(d,(210,170),t,ft('C',54),GD,maxw=330,sp=1.15); star(d,210,380,62,GD,8,.5) if g=='*' else [el(d,210,380,q,64,None,GD,4) for q in(64,40,14)]; put(f'cov{k}',wear(i,.12,k+2))
def sign(n,t,w,h,c='#2a4a3a',f='a',fc='#f0dfb0'): i,d=new(w,h,c); d.rectangle([7,7,w-8,h-8],outline=fc,width=4); T(d,(w/2,h/2),t,ft(f,h*.5 if '\n' not in t else h*.34),fc,maxw=w*.86); put(n,i)
sign('quiet','SILENCE',620,180); sign('returns','RETURNS',520,130,'#7a1f2a'); [sign(f's{k}',t,360,100,'#3a2416') for k,t in enumerate(('A to F','G to L','M to R','S to Z','THE SEA','THE MOON'))]; sign('exit','WAY OUT',420,120,'#1f3a5a')
i,d=new(420,560,'#f3ead2'); d.rectangle([12,12,407,547],outline='#7a1f2a',width=8); T(d,(210,110),'OVERDUE',ft('a',80),'#7a1f2a',maxw=350); [T(d,(210,210+k*56),t,ft('h',40),'#3a2a1a',maxw=350) for k,t in enumerate(('"How to Sit Still"','since 1974','"Memory, vol. 2"','we forget who','"Glue"','it is stuck'))]; put('over',wear(i,.05,3))
i,d=new(300,200,'#ead9b0'); [d.line([(16,y),(284,y)],fill='#b08a5a',width=2) for y in range(60,190,24)]; T(d,(150,32),'DUE BACK',ft('S' if 0 else 'r',30),'#3a2a1a'); [T(d,(70+k%3*80,72+k//3*24),t,ft('v',26),('#7a1f2a','#28407a')[k%2]) for k,t in enumerate(('3 MAR','9 APR','2 MAY','30 MAY','JUNE','JULY','OCT','DEC','???'))]; put('due',i)
i,d=new(360,240,'#a5703c'); d.rectangle([5,5,354,234],outline='#6a4420',width=8); rr(d,110,50,250,110,6,'#f3ead2','#c79a2e',8); T(d,(180,80),'Aa - Bo',ft('h',36),'#3a2a1a'); el(d,180,170,20,20,'#d9a63a','#8a6a20',4); put('drawer',wear(i,.10,5))
i,d=new(500,360,'#cdb98a'); [d.line([(0,y),(500,y)],fill='#b8a272',width=2) for y in range(0,360,40)]; [d.line([(x,0),(x,360)],fill='#b8a272',width=2) for x in range(0,500,40)]; [el(d,x,y,a,b,'#a8905a') for x,y,a,b in((140,130,80,50),(330,110,100,60),(200,260,60,40),(390,260,60,50))]; d.line([(100,150),(200,210),(320,150),(400,250)],fill='#7a1f2a',width=5); star(d,400,250,18,'#7a1f2a'); put('oldmap',wear(i,.14,8))
i,d=new(300,300,'#f7f4ea'); el(d,150,150,146,146,'#f3ead2','#3a2416',10); [T(d,ang(150,150,108,-math.pi/2+q*math.pi/6),'XII I II III IV V VI VII VIII IX X XI'.split()[q],ft('P',28),'#2a1a10') for q in range(12)]; d.line([(150,150),ang(150,150,66,1.1)],fill='#2a1a10',width=10); d.line([(150,150),ang(150,150,100,-.5)],fill='#2a1a10',width=6); put('clock',i)
i,d=new(600,300,'#c9b27a'); [isle_ for isle_ in ()]; q=random.Random(4)
for x,y,a,b,c in((110,120,70,54,'#8a9a5a'),(180,225,40,46,'#a8804a'),(330,110,84,56,'#9c6a4a'),(350,225,50,40,'#8a9a5a'),(500,120,66,50,'#b0905a'),(520,235,46,24,'#9c6a4a')): d.polygon([(x+math.cos(t)*a*(1+.18*math.sin(3*t+x)+.1*math.sin(5*t)),y+math.sin(t)*b*(1+.16*math.sin(2*t+y)+.1*math.sin(6*t))) for t in np.linspace(0,6.28,50)],fill=c,outline='#5a4426')
put('globe',i)
shelve('library',2560,1900)
