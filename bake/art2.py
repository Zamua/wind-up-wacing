# Everything printed in the three new maps, on one sheet: public/tex/atlas2_a.webp and maps/art2.json (name -> x,y,w,h, y up)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, math, random, numpy as np, os
F='/home/user/race/fonts/'; r=random.Random(11); W,H=4096,4096; S=Image.new('RGB',(W,H),'#222'); D={}; items=[]
FN=dict(t='TitanOne-Regular',l='Lobster-Regular',b='Bungee-Regular',B='BungeeShade-Regular',a='AbrilFatface-Regular',r='Rye-Regular',s='AlfaSlabOne-Regular',p='Pacifico-Regular',h='PatrickHand-Regular',g='Gaegu-Bold',k='LondrinaSolid-Black',c='Chango-Regular',x='PressStart2P-Regular',m='Monoton-Regular',o='Righteous-Regular',u='LuckiestGuy-Regular',v='VT323-Regular')
def ft(n,s): return ImageFont.truetype(F+FN[n]+'.ttf',s)
def new(w,h,c): i=Image.new('RGB',(w,h),c); return i,ImageDraw.Draw(i)
def put(n,i): items.append((n,i))
def T(d,xy,s,f,c,maxw=None,sp=.98,stroke=0,sc=None):
    L=s.split('\n')
    if maxw:
        while max(d.textlength(x,font=f) for x in L)>maxw: f=f.font_variant(size=f.size-2)
    x,y=xy; h=f.size*sp; y-=h*(len(L)-1)/2
    for k,t in enumerate(L): d.text((x,y+k*h),t,font=f,fill=c,anchor='mm',stroke_width=stroke,stroke_fill=sc)
def ang(cx,cy,q,a): return (cx+q*math.cos(a),cy+q*math.sin(a))
def star(d,x,y,q,c,n=5,k=.45,a0=-math.pi/2): d.polygon([ang(x,y,q if i%2==0 else q*k,a0+math.pi*i/n) for i in range(2*n)],fill=c)
def grad(w,h,a,b):
    a,b=[np.array([int(c[i:i+2],16) for i in(1,3,5)],float) for c in(a,b)]; t=np.linspace(0,1,h)[:,None,None]; i=Image.fromarray((a*(1-t)+b*t).repeat(w,1).astype(np.uint8)); return i,ImageDraw.Draw(i)
def pin(d,x,y,h,c='#f6f1e4',s='#d5283c'):   # a bowling pin standing on (x,y)
    P=[(0,.17),(.06,.23),(.25,.32),(.40,.32),(.58,.20),(.70,.13),(.80,.15),(.90,.20),(.97,.15),(1,.05)]; d.polygon([(x-b*h*.5,y-a*h) for a,b in P]+[(x+b*h*.5,y-a*h) for a,b in P[::-1]],fill=c); [d.line([(x-.067*h,y-q*h),(x+.067*h,y-q*h)],fill=s,width=max(2,int(h*.03))) for q in(.68,.74)]
def owl(d,x,y,q,body='#7a4bd6',belly='#f3d9a0',eye='#ffd23f'):
    d.ellipse([x-q*.72,y-q*.75,x+q*.72,y+q],fill=body); d.polygon([(x-q*.66,y-q*.35),(x-q*.62,y-q*1.12),(x-q*.12,y-q*.68)],fill=body); d.polygon([(x+q*.66,y-q*.35),(x+q*.62,y-q*1.12),(x+q*.12,y-q*.68)],fill=body); d.ellipse([x-q*.42,y+q*.05,x+q*.42,y+q*.92],fill=belly)
    for s in(-1,1): d.ellipse([x+s*q*.30-q*.30,y-q*.50,x+s*q*.30+q*.30,y+q*.10],fill='#fff'); d.ellipse([x+s*q*.30-q*.22,y-q*.42,x+s*q*.30+q*.22,y+q*.02],fill=eye); d.ellipse([x+s*q*.30-q*.11,y-q*.31,x+s*q*.30+q*.11,y-q*.09],fill='#171226')
    d.polygon([(x-q*.10,y-q*.08),(x+q*.10,y-q*.08),(x,y+q*.16)],fill='#ff8a1f')
# ------------------------------------------------ bowling alley
i,d=grad(2700,330,'#150c3a','#5a1f7c'); [star(d,r.uniform(0,2700),r.uniform(0,330),r.uniform(2,7),r.choice(['#fff','#ffe08a','#8fe9ff']),4,.3) for _ in range(190)]
[d.polygon([(0,330)]+[(x,200+k*44+math.sin(x/(130-k*20)+k*2)*34+math.sin(x/47+k)*10) for x in range(0,2720,20)]+[(2700,330)],fill=c) for k,c in enumerate(('#3a1767','#28104e','#170933'))]
d.ellipse([180,30,400,250],fill='#ffe7a3'); d.ellipse([240,14,460,234],fill='#23104c'); owl(d,1350,170,104); T(d,(810,150),'NIGHT OWL',ft('b',150),'#ff4fa0',maxw=760,stroke=8,sc='#1a0a35'); T(d,(1830,150),'LANES',ft('b',150),'#28e0f0',stroke=8,sc='#1a0a35'); [pin(d,2240+k*70,300-(k%2)*18,170+20*(k%2)) for k in range(5)]; d.ellipse([2560,150,2690,280],fill='#e0322c'); [d.ellipse([a-9,b-9,a+9,b+9],fill='#500') for a,b in((2610,180),(2636,176),(2624,204))]; put('mask',i)
NM=['CAPTAIN','BISCUIT','MIDNIGHT','PICNIC','DOZER','SUNDAE','ZIP','NICKEL']
for k in range(4):
    i,d=new(640,360,'#0b1740'); d.rectangle([0,0,640,64],fill=('#d5283c','#1f9bd0','#e8952a','#7a4bd6')[k]); T(d,(320,34),f'LANE {k+1}',ft('b',44),'#fff')
    for j in range(4):
        y=78+j*68; d.rectangle([12,y,628,y+58],fill='#16286a' if j%2 else '#122158'); d.text((22,y+15),NM[(k*3+j)%8],font=ft('v',36),fill='#ffe08a'); 
        for q in range(8): x=182+q*50; d.rectangle([x,y+4,x+44,y+54],outline='#4a66c4',width=2); T(d,(x+22,y+30),r.choice(['X','9/','8-','7/','X','-/','G','6/']) if q<6-j%2 else '',ft('v',34),'#fff')
        T(d,(606,y+30),str(r.randint(60,199)),ft('v',34),'#7dffb0')
    put(f'mon{k}',i)
i,d=new(640,360,'#150c3a'); T(d,(320,150),'STRIKE!',ft('B',130),'#ffd23f',maxw=600); [star(d,r.uniform(20,620),r.uniform(20,340),r.uniform(6,20),r.choice(['#ff4fa0','#28e0f0','#7dffb0'])) for _ in range(26)]; T(d,(320,280),'DOZER',ft('b',60),'#ff4fa0'); put('strike',i)
for k in range(4): i,d=new(160,160,('#d5283c','#1f9bd0','#e8952a','#7a4bd6')[k]); d.ellipse([12,12,148,148],fill='#fff6e0'); T(d,(80,82),str(k+1),ft('b',104),'#1b1030'); put(f'ln{k+1}',i)
i,d=new(1400,90,'#1b1030'); T(d,(700,46),'PLEASE DO NOT CROSS THE FOUL LINE  ·  THIS MEANS YOU, TOO',ft('o',46),'#ffd23f',maxw=1340); put('foul',i)
i,d=new(1000,260,'#e8952a'); d.rectangle([14,14,986,246],outline='#fff6e0',width=8); T(d,(350,132),'SHOES',ft('B',150),'#fff6e0'); T(d,(800,100),'sizes 3 to 15',ft('l',62),'#3a1730'); T(d,(800,170),'socks not included',ft('h',42),'#3a1730'); put('shoes',i)
i,d=new(520,240,'#f2c21c'); [d.polygon([(q*60-60,240),(q*60-30,240),(q*60+30,200),(q*60,200)],fill='#1c1c1c') for q in range(12)]; T(d,(260,70),'KEEP HANDS',ft('b',58),'#1c1c1c'); T(d,(260,140),'(AND TOYS) OUT',ft('b',44),'#c22f22',maxw=480); put('caution',i)
i,d=new(1024,64,'#f2c21c'); [d.polygon([(q*64-64,64),(q*64-32,64),(q*64+32,0),(q*64,0)],fill='#1c1c1c') for q in range(19)]; put('hazard',i)
i,d=grad(440,640,'#1d0f45','#7a1f6a'); [star(d,r.uniform(0,440),r.uniform(0,420),r.uniform(2,6),'#fff',4,.3) for _ in range(50)]; T(d,(220,110),'COSMIC\nBOWLING',ft('b',86),'#28e0f0',maxw=400,stroke=5,sc='#120830'); d.ellipse([120,240,320,440],fill='#ff4fa0'); d.ellipse([60,310,380,370],outline='#ffd23f',width=14); d.chord([120,240,320,440],180,360,fill='#ff4fa0'); [pin(d,90+q*88,610,140) for q in range(4)]; T(d,(220,470),'FRIDAYS UNTIL LATE',ft('o',36),'#ffd23f'); put('postb0',i)
i,d=new(440,640,'#f4e6c8'); d.rectangle([20,20,420,620],outline='#c22f22',width=10); T(d,(220,110),'EMPLOYEE\nOF THE\nMONTH',ft('s',52),'#c22f22'); d.rectangle([90,210,350,480],fill='#8fb7c4'); pin(d,220,470,230); [d.ellipse([a-7,290,a+7,304],fill='#222') for a in(206,234)]; d.arc([200,300,240,330],20,160,fill='#222',width=4); T(d,(220,540),'PIN No. 7',ft('s',44),'#333'); T(d,(220,588),'still standing',ft('h',36),'#333'); put('postb1',i)
i,d=new(600,300,'#d5283c'); [d.rectangle([q*60,0,q*60+30,300],fill='#fff6e0') for q in range(10)]; d.ellipse([170,40,430,260],fill='#1b1030'); T(d,(300,150),'NIGHT\nOWL',ft('b',62),'#28e0f0'); put('cup',i)
i,d=new(600,260,'#ffd23f'); T(d,(300,96),'NACHOS',ft('c',110),'#c22f22',maxw=560); T(d,(300,196),'mind the cheese',ft('p',50),'#3a1730'); put('nacho',i)
i,d=new(560,400,'#fff9ea'); T(d,(280,34),'SCORE',ft('s',38),'#1f3a8a'); [d.line([(20,70+q*54),(540,70+q*54)],fill='#1f3a8a',width=3) for q in range(7)]; [d.line([(20+q*52,70),(20+q*52,394)],fill='#1f3a8a',width=2) for q in range(11)]; [T(d,(46+a*52,98+b*54),r.choice(['X','/','7','8','-','9']),ft('g',44),'#333') for a in range(7) for b in range(5)]; put('scorepad',i)
# ------------------------------------------------ pizza arcade
G=[('TURBO\nTURTLE','#0a5a3c','#baf26a','#ffef5a'),('MOON\nMINER','#1a1550','#ffd23f','#ff7ad1'),('KNIGHT\nSHIFT','#3b0f1a','#ff5a3c','#ffd9a0'),('DINO\nDENTIST','#0f4a6a','#7dffb0','#ffffff'),('SPACE\nTAXI','#2b0a4a','#ffe23f','#28e0f0'),('NOODLE\nNINJA','#6a0f2c','#fff0c0','#ff9a3c')]
def turtle(d,x,y,q): d.pieslice([x-q,y-q*.8,x+q,y+q*.8],180,360,fill='#3fae5a'); [d.ellipse([x+k*q*.42-q*.14,y-q*.42,x+k*q*.42+q*.14,y-q*.14],fill='#1f6b3a') for k in(-1,0,1)]; d.ellipse([x+q*.8,y-q*.45,x+q*1.4,y+q*.1],fill='#a5e06a'); [d.ellipse([x+k*q*.55-q*.22,y-q*.05,x+k*q*.55+q*.22,y+q*.36],fill='#222') for k in(-1,1)]; d.ellipse([x+q*1.12,y-q*.3,x+q*1.24,y-q*.16],fill='#111')
def moonm(d,x,y,q): d.ellipse([x-q,y-q,x+q,y+q],fill='#ffe7a3'); [d.ellipse([x+a*q-c*q,y+b*q-c*q,x+a*q+c*q,y+b*q+c*q],fill='#dcbf72') for a,b,c in((-.4,-.3,.2),(.3,.2,.28),(-.2,.5,.14))]; d.line([(x+q*.4,y-q*1.2),(x+q*1.2,y-q*.2)],fill='#aaa',width=int(q*.12)); d.arc([x+q*.3,y-q*1.5,x+q*1.4,y-q*.4],240,40,fill='#ddd',width=int(q*.14))
def knight(d,x,y,q): d.rounded_rectangle([x-q*.7,y-q,x+q*.7,y+q],int(q*.4),fill='#9fb0c0'); d.rectangle([x-q*.5,y-q*.25,x+q*.5,y-q*.02],fill='#16181c'); [d.line([(x+k*q*.2,y+q*.2),(x+k*q*.2,y+q*.8)],fill='#5b6a78',width=int(q*.07)) for k in(-1,0,1)]; d.polygon([(x,y-q),(x-q*.5,y-q*1.6),(x+q*.7,y-q*1.5)],fill='#ff5a3c')
def dino(d,x,y,q): d.ellipse([x-q,y-q*.6,x+q*.8,y+q*.7],fill='#4fbf6a'); d.rectangle([x-q*.1,y+q*.1,x+q*.95,y+q*.42],fill='#3a1020'); [d.polygon([(x+k*q*.18,y+q*.1),(x+(k+1)*q*.18,y+q*.1),(x+(k+.5)*q*.18,y+q*.28)],fill='#fff') for k in range(5)]; d.ellipse([x-q*.35,y-q*.45,x-q*.05,y-q*.15],fill='#fff'); d.ellipse([x-q*.24,y-q*.36,x-q*.12,y-q*.24],fill='#111')
def taxi(d,x,y,q): d.rounded_rectangle([x-q*1.2,y-q*.1,x+q*1.2,y+q*.5],int(q*.2),fill='#ffd23f'); d.pieslice([x-q*.7,y-q*.7,x+q*.7,y+q*.5],180,360,fill='#8fe9ff'); [d.rectangle([x-q+k*q*.25,y+q*.12,x-q+k*q*.25+q*.12,y+q*.24],fill='#111') for k in range(8)]; d.polygon([(x-q*1.2,y),(x-q*1.9,y+q*.2),(x-q*1.2,y+q*.4)],fill='#ff7a1f')
def ninja(d,x,y,q): d.pieslice([x-q,y-q*.7,x+q,y+q],0,180,fill='#d5283c'); [d.arc([x-q*.8+k*q*.25,y-q*.5,x-q*.3+k*q*.25,y+q*.4],180,360,fill='#ffe7a3',width=int(q*.1)) for k in range(5)]; d.line([(x-q*.2,y+q*.1),(x+q*.9,y-q*1.1)],fill='#c98d55',width=int(q*.09)); d.line([(x+.05*q,y+q*.1),(x+q*1.15,y-q)],fill='#c98d55',width=int(q*.09))
PICS=[turtle,moonm,knight,dino,taxi,ninja]
for k,(t,bg,c1,c2) in enumerate(G):
    i,d=grad(620,200,bg,'#000000' if k%2 else c2); [d.polygon([(310,100),ang(310,100,700,a),ang(310,100,700,a+.13)],fill=bg) for a in np.arange(0,6.28,.262)]; T(d,(340,100),t.replace('\n',' '),ft(['b','o','r','u','x','c'][k],92),c1,maxw=470,stroke=7,sc='#0a0612'); PICS[k](d,66,112,42); put(f'mq{k}',i)
    i,d=grad(420,900,bg,c2); [d.line([(-100,y),(520,y-260)],fill=c1,width=16) for y in range(260,1300,150)]; d.ellipse([40,250,380,590],fill=bg,outline=c1,width=12); PICS[k](d,205,430,100); T(d,(210,150),t,ft(['b','o','r','u','x','c'][k],92),c1,maxw=380,stroke=7,sc='#0a0612'); T(d,(210,720),['SLOW AND FURIOUS','DIG IT','NIGHTS ONLY','OPEN WIDE','NO CHANGE GIVEN','SLURP!'][k],ft('o',40),'#fff',maxw=380,stroke=4,sc='#0a0612'); put(f'side{k}',i)
def scr(n,fn,bg='#05060f'):
    i,d=new(160,120,bg); fn(d); i=i.resize((640,480),Image.NEAREST); a=np.asarray(i).astype(float); a[::4]*=.72; put(n,Image.fromarray(a.clip(0,255).astype(np.uint8)))
def px(d,x,y,s,c,q=8): f=ft('x',q); d.fontmode='1'; d.text((x,y),s,font=f,fill=c,anchor='mm')
def g0(d): d.rectangle([0,0,160,52],fill='#3ab0ff'); d.rectangle([0,52,160,120],fill='#2fa84a'); d.polygon([(74,52),(86,52),(150,120),(10,120)],fill='#50525c'); [d.rectangle([79,56+q*q*4,81,60+q*q*5],fill='#fff') for q in range(4)]; turtle(d,78,100,13); px(d,40,8,'LAP 2/3','#fff'); px(d,130,8,'31','#ffe23f'); [d.polygon([(x,52),(x+14,36),(x+28,52)],fill='#1f7a3a') for x in(4,24,110,132)]
def g1(d): [d.point((r.randint(0,159),r.randint(0,119)),fill='#fff') for _ in range(60)]; [d.rectangle([x,y,x+15,y+7],fill=r.choice(['#8a5a2a','#6a4420','#b8862f','#8a5a2a'])) for x in range(0,160,16) for y in range(48,120,8) if r.random()<.86]; d.rectangle([60,38,70,47],fill='#ffd23f'); d.rectangle([62,32,68,38],fill='#ffb08a'); [d.rectangle([x,y,x+4,y+4],fill='#28e0f0') for x,y in((22,60),(98,76),(130,92),(44,100))]; px(d,80,10,'GOLD 0412','#ffd23f')
def g2(d): d.rectangle([0,96,160,120],fill='#5b3a2a'); [d.rectangle([x,60,x+10,96],fill='#3a3f55') for x in range(0,160,26)]; [d.rectangle([x,84-8*k,x+30,88-8*k],fill='#a5533a') for k,x in enumerate((20,66,112))]; knight(d,40,72,9); d.ellipse([118,52,134,68],fill='#ff5a3c'); d.rectangle([122,56,124,59],fill='#fff'); px(d,80,10,'NIGHT 7','#ffd9a0'); px(d,80,24,'HP *****','#ff5a3c')
def g3(d): d.rectangle([0,0,160,120],fill='#0f4a6a'); dino(d,76,66,44); px(d,80,10,'SAY AHH','#7dffb0'); d.line([(120,20),(98,60)],fill='#ccc',width=3)
def g4(d): [d.point((r.randint(0,159),r.randint(0,119)),fill=r.choice(['#fff','#28e0f0','#ff7ad1'])) for _ in range(90)]; taxi(d,60,60,15); [d.ellipse([x-q,y-q,x+q,y+q],fill='#7a6a9a') for x,y,q in((120,30,9),(140,80,12),(100,100,6))]; px(d,80,10,'FARE $4','#ffe23f')
def g5(d): px(d,80,14,'HIGH SCORES','#ff7ad1'); [px(d,80,34+q*15,f'{n} {v}',c) for q,(n,v,c) in enumerate((('BIS','99990','#ffd23f'),('CAP','87120','#fff'),('ZIP','80030','#fff'),('BIS','71200','#fff'),('BIS','70000','#fff')))]; px(d,80,110,'INSERT COIN','#28e0f0')
for k,f in enumerate((g0,g1,g2,g3,g4,g5)): scr(f'scr{k}',f)
i,d=new(1100,1100,'#c98a45'); d.ellipse([10,10,1090,1090],fill='#d99a50')
for _ in range(900): a=r.uniform(0,6.28); q=r.uniform(490,540); x,y=ang(550,550,q,a); c=r.choice(['#b87430','#e3aa62','#a8622a','#efbd78']); e=r.uniform(4,18); d.ellipse([x-e,y-e,x+e,y+e],fill=c)
d.ellipse([72,72,1028,1028],fill='#c0391f')
for _ in range(2600): a=r.uniform(0,6.28); q=470*r.random()**.5; x,y=ang(550,550,q,a); e=r.uniform(8,38); d.ellipse([x-e,y-e*r.uniform(.6,1),x+e,y+e],fill=r.choice(['#f3cf6b','#efc352','#f7dc8a','#eab845','#f3cf6b','#e2a53a']))
for _ in range(170): a=r.uniform(0,6.28); q=450*r.random()**.5; x,y=ang(550,550,q,a); e=r.uniform(4,11); d.ellipse([x-e,y-e,x+e,y+e],fill=r.choice(['#b06a24','#c98230','#c0391f']))
i=i.filter(ImageFilter.GaussianBlur(2.2)); d=ImageDraw.Draw(i)
for _ in range(60): a=r.uniform(0,6.28); q=440*r.random()**.5; x,y=ang(550,550,q,a); d.ellipse([x-9,y-5,x+9,y+5],fill='#3f7a35')
[d.line([(550,550),ang(550,550,540,math.pi*k/4+.2)],fill='#8a4a20',width=9) for k in range(8)]; put('pizza',i)
i,d=new(300,300,'#a82a1a'); d.ellipse([4,4,296,296],fill='#b8301e'); [d.ellipse([x-e,y-e,x+e,y+e],fill=c) for x,y,e,c in[(r.uniform(30,270),r.uniform(30,270),r.uniform(4,16),r.choice(['#cf4a30','#94210f','#d9604a'])) for _ in range(90)]]; put('pepp',i.filter(ImageFilter.GaussianBlur(1)))
def slogo(d,x,y,q,num=True): d.ellipse([x-q,y-q,x+q,y+q],fill='#fff3d6',outline='#c22f22',width=int(q*.09)); d.pieslice([x-q*.86,y-q*.86,x+q*.86,y+q*.86],-90,0,fill='#efb93c'); d.pieslice([x-q*.86,y-q*.86,x+q*.86,y+q*.86],-90,-84,fill='#c98a45'); [d.ellipse([a-q*.09,b-q*.09,a+q*.09,b+q*.09],fill='#c22f22') for a,b in(ang(x,y,q*.42,-.9),ang(x,y,q*.66,-.4),ang(x,y,q*.64,-1.22))]; [d.line([ang(x,y,q*.88,a),ang(x,y,q*.72,a)],fill='#3a1a14',width=int(q*.05)) for a in np.arange(0,6.28,math.pi/6)]; d.line([(x,y),(x,y-q*.62)],fill='#3a1a14',width=int(q*.09)); d.line([(x,y),(x+q*.44,y)],fill='#3a1a14',width=int(q*.11))
i,d=new(900,900,'#c22f22'); d.rectangle([30,30,870,870],outline='#fff3d6',width=10); slogo(d,450,360,250); T(d,(450,700),"SLICE O'CLOCK",ft('u',120),'#fff3d6',maxw=780); T(d,(450,800),'PIZZA & ARCADE',ft('o',58),'#ffd23f'); put('pbox',i)
i,d=new(1400,360,'#1a0f2e'); slogo(d,190,180,150); T(d,(850,140),"SLICE O'CLOCK",ft('u',170),'#ff4fa0',maxw=980,stroke=6,sc='#0a0612'); T(d,(850,280),'PIZZA · ARCADE · BIRTHDAYS',ft('o',62),'#28e0f0',maxw=980); put('soc',i)
i,d=new(1100,700,'#211a18'); T(d,(550,70),'TODAY & ALWAYS',ft('l',76),'#ffd23f'); 
for q,(a,b) in enumerate((('Plain','6.50'),('Pepperoni','7.50'),('Everything','9.00'),('Nothing','3.00'),('By the slice','2.00'),('Dropped slice','free'))): y=170+q*78; d.text((70,y-30),a,font=ft('h',62),fill='#f4eeda'); d.text((1030,y-30),b,font=ft('h',62),fill='#ff9a7a',anchor='ra')
T(d,(550,654),'ovens off at nine',ft('h',40),'#8a8078'); put('menu',i)
i,d=new(1024,120,'#ff9a3c'); [ (d.rectangle([q*128+6,8,q*128+122,112],outline='#a8451a',width=4),T(d,(q*128+64,46),'TICKET',ft('b',24),'#a8451a'),T(d,(q*128+64,82),f'0{q+3}41{q}',ft('v',32),'#a8451a'),d.line([(q*128,0),(q*128,120)],fill='#a8451a',width=2)) for q in range(8)]; put('ticket',i)
i,d=grad(1400,240,'#ff2e88','#7a1f8a'); T(d,(700,124),'PRIZES',ft('B',210),'#fff3d6'); [star(d,x,120,60,'#ffd23f') for x in(90,1310)]; put('prizes',i)
i,d=grad(700,200,'#ffd23f','#ff7a1f'); T(d,(350,104),'GRAB-A-PAL',ft('u',130),'#7a1f8a',maxw=640,stroke=6,sc='#fff3d6'); put('claw',i)
for v in(10,20,30,50,100): i,d=new(170,120,'#fff3d6'); d.rectangle([5,5,164,114],outline='#c22f22',width=7); T(d,(85,64),str(v),ft('b',72),'#c22f22'); put(f'sk{v}',i)
i,d=new(560,380,'#fff3d6'); T(d,(280,70),'HAPPY BIRTHDAY',ft('c',52),'#7a1f8a',maxw=520); T(d,(280,180),'MAX',ft('B',170),'#ff2e88'); T(d,(280,310),'7 today, 8 next year',ft('g',50),'#333'); put('bday',i)
i,d=new(400,400,'#d9a63a'); d.ellipse([8,8,392,392],fill='#e6b84e',outline='#a8781e',width=16); slogo(d,200,200,130); put('token',i)
i,d=new(500,300,'#fff'); [d.rectangle([x*50,y*50,x*50+50,y*50+50],fill='#c22f22') for x in range(10) for y in range(6) if (x+y)%2]; put('gingham',i)
# ------------------------------------------------ backyard
for k,(t,c,fn) in enumerate((('TOMATOES','#c22f22',lambda d:[d.ellipse([a-52,b-46,a+52,b+46],fill='#d8402c') or star(d,a,b-38,26,'#3f8a44',5,.3) for a,b in((130,280),(210,330),(150,390))]),('CARROTS','#e8772c',lambda d:[d.polygon([(90+q*60,250),(130+q*60,250),(110+q*60,440)],fill='#e8772c') or d.line([(110+q*60,250),(100+q*60,190)],fill='#3f8a44',width=14) for q in range(3)]),('MOONFLOWER','#3d3a8a',lambda d:[star(d,170,320,110,'#f6f1ff',5,.6),d.ellipse([145,295,195,345],fill='#ffe08a')]))):
    i,d=new(340,500,'#f4ecd6'); d.rectangle([0,0,340,120],fill=c); T(d,(170,62),t,ft('s',56),'#fff',maxw=310); fn(d); T(d,(170,474),'full sun, no cars',ft('h',34),'#4a3a2a'); put(f'seed{k}',i)
i,d=new(720,420,'#f4ecd6'); d.rectangle([14,14,706,406],outline='#2f6b4f',width=12); T(d,(360,130),'PLEASE KEEP OFF',ft('s',76),'#2f6b4f',maxw=640); T(d,(360,270),'THE GRASS',ft('s',130),'#c22f22',maxw=640); put('keepoff',i)
i,d=new(440,620,'#ffd23f'); T(d,(220,108),'CAPTAIN\nLANTERN',ft('u',86),'#c22f22',maxw=400,stroke=6,sc='#fff'); [d.polygon([(220,400),ang(220,400,400,a),ang(220,400,400,a+.12)],fill='#ff9a3c') for a in np.arange(.2,6.2,.36) if 180<400+math.sin(a)*400]; d.ellipse([130,300,310,480],fill='#fff6c8'); d.rounded_rectangle([170,320,270,560],20,fill='#28577f'); d.ellipse([185,250,255,330],fill='#f0c8a0'); d.rectangle([180,275,260,292],fill='#222'); T(d,(220,594),'No. 12: LIGHTS OUT',ft('u',34),'#28577f'); put('comic',i)
i,d=new(620,380,'#ff8a1f'); [d.ellipse([x-60,y-60,x+60,y+60],fill='#ffb23f') for x,y in((80,300),(540,80),(470,330))]; T(d,(310,140),'OJ-ISH',ft('c',130),'#fff',stroke=6,sc='#c2470f'); T(d,(310,270),'10% juice, 90% confidence',ft('o',36),'#7a2a08'); put('juice',i)
i,d=new(480,640,'#2f6b4f'); T(d,(240,110),'WILD\nBIRD SEED',ft('s',66),'#f4ecd6',maxw=420); d.ellipse([110,240,370,470],fill='#c9503a'); d.ellipse([240,200,370,330],fill='#8a5a3c'); d.polygon([(360,250),(430,265),(360,285)],fill='#e8a92c'); d.ellipse([310,240,330,260],fill='#111'); T(d,(240,560),'(tame birds welcome)',ft('h',44),'#f4ecd6'); put('birdseed',i)
i,d=new(512,512,'#f4eee0'); [d.rectangle([q*128,0,q*128+64,512],fill='#e07a3c') for q in range(4)]; put('tent',i)
i,d=new(700,300,'#fff'); [d.polygon([(q*70,0),(q*70+35,0),(q*70+35,300),(q*70,300)],fill='#28a0c8') for q in range(10)]; put('poolside',i)
# shelve
items=[(n,i.resize((int(i.width*.8),int(i.height*.8)),Image.LANCZOS)) if n[:4] in('side','pbox','post','come','bird','come','tent','ging','pool','pizz') else (n,i) for n,i in items]
items.sort(key=lambda t:-t[1].height); x=y=0; rowh=0; Gp=8
for n,i in items:
    w,h=i.size
    if x+w+Gp>W: x=0; y+=rowh+Gp; rowh=0
    assert y+h<=H,(n,y,h); S.paste(i,(x,y)); D[n]=[(x+1.5)/W,1-(y+h-1.5)/H,(w-3)/W,(h-3)/H]; x+=w+Gp; rowh=max(rowh,h)
print('used',y+rowh,'of',H,len(items)); S.save('/home/user/race/game/public/tex/atlas2_a.webp',quality=86,method=4); Image.new('RGB',(16,16),(128,128,128)).save('/home/user/race/game/public/tex/atlas2_n.webp'); json.dump(D,open('/home/user/race/game/bake/art2.json','w')); S.resize((1600,1600)).save('/tmp/art2.jpg',quality=85); print(os.path.getsize('/home/user/race/game/public/tex/atlas2_a.webp')//1024,'KB')
