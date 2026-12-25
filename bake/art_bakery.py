# Everything printed in the bakery: flour sacks, the price board, the recipe, dials and small signs.
from artkit import *
INK='#3a2416'; RED='#a8321f'; CR='#f3e6c8'
def sack(k,top,name,sub,c,pic):
    i,d=new(420,560,'#dccba6'); [d.line([(0,y),(420,y)],fill=shade('#dccba6',.95 if y%8 else 1.04),width=2) for y in range(0,560,4)]; rr(d,34,60,386,500,18,None,c,7); T(d,(210,112),top,ft('a',34),c,maxw=300); pic(d,c); T(d,(210,392),name,ft('a',76),c,maxw=310); T(d,(210,456),sub,ft('h',30),INK,maxw=300); put(f'sack{k}',wear(i,.10,k+3))
def ear(d,c):      # an ear of wheat
    d.line([(210,350),(210,170)],fill=c,width=7)
    for k in range(6): [d.polygon([(210,330-k*26),(210+s*44,300-k*26),(210+s*34,270-k*26),(210,300-k*26)],fill=c) for s in(1,-1)]
    d.polygon([(210,190),(196,160),(210,132),(224,160)],fill=c)
def mill(d,c): d.polygon([(170,350),(250,350),(236,220),(184,220)],fill=c); [d.line([(210,220),ang(210,220,92,a)],fill=c,width=16) for a in(.6,2.17,3.74,5.31)]
def moon_(d,c): el(d,210,250,84,84,c); el(d,244,232,70,70,'#dccba6'); star(d,268,250,24,c)
sack(0,'STONE GROUND','FLOUR','rises by itself','#28407a',ear); sack(1,'THE OLD MILL','RYE','dark and quiet',RED,mill); sack(2,'NIGHT SHIFT','SUGAR','not for toys','#2f5f4a',moon_)
i,d=new(1000,640,'#22302a'); d.rectangle([10,10,989,629],outline='#7a5230',width=20); T(d,(500,82),'TODAY',ft('S' if 0 else 'C',62),'#f3ead2')
for k,(a,b) in enumerate((('Croissant','1.20'),('Rye, the heavy one','3.40'),('Bun with a face','0.90'),('Cake, whole','18.00'),('Cake, a look at it','free'),('Yesterday','half'))): y=170+k*72; T(d,(70,y),a,ft('h',46),'#e9e2cf',an='lm') if 0 else d.text((70,y-26),a,font=ft('h',46),fill='#e9e2cf'); d.text((800,y-26),b,font=ft('h',46),fill='#ffd86a'); d.line([(70+d.textlength(a,font=ft('h',46))+20,y+16),(780,y+16)],fill='#6a7a70',width=3)
put('board',wear(i,.05,4))
i,d=new(420,560,'#f6eeda'); [d.line([(24,y),(396,y)],fill='#b9cfe0',width=2) for y in range(120,540,40)]; T(d,(210,66),'Dough',ft('P',64),INK)
for k,t in enumerate(('Flour, a small hill','Water, a puddle','Salt. Less. Less.','Knead till sorry','Leave it alone','Leave it ALONE','It knows when','400 folds','no peeking')): d.text((36,126+k*40-6),t,font=ft('h',32),fill='#28407a' if k!=5 else RED)
put('recipe',wear(i,.07,5))
i,d=new(300,300,'#f7f4ea'); el(d,150,150,146,146,'#fbf6e6','#2a2a2a',10); [T(d,ang(150,150,108,-math.pi/2+q*math.pi/6),str(q or 12),ft('a',30),'#222') for q in range(12)]; d.line([(150,150),ang(150,150,64,.35)],fill='#222',width=10); d.line([(150,150),ang(150,150,100,-1.57)],fill='#222',width=6); el(d,150,150,9,9,RED); put('clock',i)
i,d=new(300,300,'#f2f0e6'); el(d,150,150,146,146,'#fbfaf2','#8a2a1a',12); [d.line([ang(150,150,130,.75*math.pi+q*1.5*math.pi/20),ang(150,150,112 if q%5 else 98,.75*math.pi+q*1.5*math.pi/20)],fill='#222',width=5) for q in range(21)]; T(d,(150,214),'kg',ft('a',34),'#222'); d.line([(150,150),ang(150,150,112,4.0)],fill=RED,width=8); el(d,150,150,12,12,'#222'); put('scale',i)
i,d=new(300,300,'#20242a'); el(d,150,150,146,146,'#f3ead2','#b9bfc6',12); [d.line([ang(150,150,130,.75*math.pi+q*1.5*math.pi/12),ang(150,150,104,.75*math.pi+q*1.5*math.pi/12)],fill=RED if q>8 else '#222',width=7) for q in range(13)]; T(d,(150,206),'HOT',ft('a',40),RED); d.line([(150,150),ang(150,150,108,5.9)],fill='#222',width=8); el(d,150,150,12,12,'#222'); put('heat',i)
def sign(n,t,w,h,c,fc,f='a'): i,d=new(w,h,c); d.rectangle([7,7,w-8,h-8],outline=fc,width=5); T(d,(w/2,h/2),t,ft(f,h*.46),fc,maxw=w*.86); put(n,wear(i,.04,len(t)))
sign('oven','TUNNEL OVEN No. 1',900,130,'#7a1f16','#ffe2a8'); sign('hot','MIND THE HEAT',520,130,'#e0a72c','#2a1a10'); sign('in','DOUGH GOES IN',520,120,'#f3e6c8','#7a1f16'); sign('open','OPEN AT SIX',420,150,'#2f5f4a','#f3e6c8','C'); sign('exit','WAY OUT',420,120,'#1f3a5a','#f3e6c8')
for k,(t,c) in enumerate((('CINNAMON','#a8542c'),('VANILLA','#c79a2e'),('POPPY','#3a3f4a'),('RAISINS','#5a3a5a'),('ALMOND','#b98a5a'))):
    i,d=new(300,200,CR); d.rectangle([8,8,291,191],outline=c,width=8); T(d,(150,100),t,ft('a',50),c,maxw=250); put(f'jar{k}',wear(i,.04,k))
for k,t in enumerate(('1.20','0.90','2.50','not for sale')): i,d=new(240,130,'#fbf6e6'); d.rectangle([5,5,234,124],outline=INK,width=4); T(d,(120,66),t,ft('h',52),INK,maxw=200); put(f'tag{k}',i)
i,d=new(700,900,'#f0dfb8'); el(d,350,330,250,250,'#e07a3a'); [d.pieslice([200+k*44,250-k%2*10,340+k*44,470],180,360,fill=('#c98a3e','#b8742c')[k%2],outline='#7a4a1a',width=5) for k in range(5)]; T(d,(350,120),'BREAD',ft('a',110),'#7a1f16'); T(d,(350,650),'since\nbefore you\nwoke up',ft('C',62),INK,sp=1.15); d.rectangle([14,14,685,885],outline='#7a1f16',width=14); put('poster',wear(i,.07,9))
i,d=new(420,300,'#c9a06a'); T(d,(210,90),'12 EGGS',ft('a',62),INK,maxw=340); T(d,(210,190),'handle like\neggs',ft('h',44),INK); put('eggs',wear(i,.12,2))
i,d=new(600,300,'#f3ead2'); [d.line([(x,0),(x,300)],fill='#c9463a' if (x//50)%2 else '#f3ead2',width=50) for x in range(25,600,50)]; put('stripe',i)
shelve('bakery',2560,2300)
