# printed things for the street map: portraits, signs, the box, laundry. One 2048 sheet.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, json, random
S=2048; im=Image.new('RGB',(S,S),'#8a7a66'); F=lambda n,s: ImageFont.truetype('/home/user/race/fonts/'+n+'.ttf',s); R={}; cur=[0,0,0]
def put(k,i):
    w,h=i.size
    if cur[0]+w>S: cur[0]=0; cur[1]+=cur[2]+6; cur[2]=0
    im.paste(i,(cur[0],cur[1])); R[k]=[cur[0]/S,1-(cur[1]+h)/S,w/S,h/S]; cur[0]+=w+6; cur[2]=max(cur[2],h)
def canvas(w,h,c): i=Image.new('RGB',(w*2,h*2),c); return i,ImageDraw.Draw(i)
def done(k,i): put(k,i.resize((i.width//2,i.height//2),Image.LANCZOS))
def oval(d,x,y,a,b,c): d.ellipse([x-a,y-b,x+a,y+b],fill=c)
def port(k,bg,f):
    i,d=canvas(300,380,bg); g=Image.new('L',i.size,0); ImageDraw.Draw(g).ellipse([90,60,510,640],fill=90); g=g.filter(ImageFilter.GaussianBlur(70)); i.paste(Image.new('RGB',i.size,'#c9a56a'),(0,0),g); d=ImageDraw.Draw(i); f(d); i=i.filter(ImageFilter.GaussianBlur(1.5)); n=Image.effect_noise(i.size,18).convert('RGB'); i=Image.blend(i,n,.06); done(k,i)
def goose(d):
    d.polygon([(150,760),(180,560),(300,500),(430,560),(460,760)],fill='#2c2f45'); d.polygon([(250,520),(300,600),(350,520),(300,490)],fill='#efe6d2')
    d.line([(300,530),(290,430),(285,330)],fill='#ece8dc',width=92); oval(d,285,300,74,62,'#f3efe4'); d.polygon([(340,275),(470,318),(345,345)],fill='#e08a34'); d.line([(345,314),(465,319)],fill='#9a5218',width=5); oval(d,312,284,11,11,'#15130f'); oval(d,315,281,4,4,'#fff')
    d.rectangle([205,205,365,246],fill='#17181d'); d.rectangle([232,90,338,210],fill='#1b1c22'); d.rectangle([232,178,338,202],fill='#8a2f2a'); d.arc([286,256,340,312],0,360,fill='#d9a63a',width=6); d.line([(338,290),(352,470)],fill='#d9a63a',width=3)
def pug(d):
    oval(d,300,740,230,200,'#6b2536'); [oval(d,300+math.cos(a)*150,560+math.sin(a)*50,44,32,'#efe8d8') for a in [q*.42 for q in range(15)]]; oval(d,300,370,150,150,'#c79f6c'); oval(d,300,430,100,84,'#3a2c25'); oval(d,175,275,56,64,'#33261f'); oval(d,425,275,56,64,'#33261f'); [ (oval(d,300+q*66,350,36,36,'#17120f'),oval(d,300+q*66-10,338,10,10,'#fff')) for q in(1,-1)]; oval(d,300,404,28,20,'#0e0b0a'); d.arc([240,420,300,490],10,170,fill='#0e0b0a',width=8); d.arc([300,420,360,490],10,170,fill='#0e0b0a',width=8); d.line([(230,300),(280,320)],fill='#8a6a44',width=8); d.line([(370,300),(320,320)],fill='#8a6a44',width=8); d.rectangle([282,560,318,600],fill='#d9a63a')
def parrot(d):
    d.polygon([(160,760),(200,460),(300,360),(420,470),(450,760)],fill='#2f7a52'); oval(d,310,310,110,120,'#3b9160'); d.polygon([(200,215),(260,120),(300,205),(330,100),(360,210),(420,150),(400,240)],fill='#d7b23c'); oval(d,350,300,44,48,'#efe9d6'); oval(d,356,296,16,16,'#17120f'); d.polygon([(395,270),(490,330),(410,390)],fill='#2b2a2c'); d.polygon([(150,560),(300,500),(450,560),(300,640)],fill='#7a2d6a'); [oval(d,190+q*36,560+20*math.sin(q),13,13,'#f3ead2') for q in range(7)]
def aunt(d):    # a hat with an armchair of a woman under it
    d.polygon([(90,760),(150,560),(300,500),(450,560),(510,760)],fill='#3f3556'); oval(d,300,370,96,120,'#dcae8e'); oval(d,300,270,150,60,'#b9b4ad'); oval(d,300,215,220,50,'#5a2440'); d.rectangle([190,110,410,215],fill='#6a2c4c'); d.rectangle([190,180,410,212],fill='#d9b25a'); [oval(d,x,y,30,30,c) for x,y,c in((210,120,'#c9485a'),(250,90,'#e6b04a'),(300,104,'#7aa05a'))]; [oval(d,300+q*36,360,9,9,'#241a16') for q in(1,-1)]; d.arc([255,395,345,460],200,340,fill='#8a3a34',width=8); [d.ellipse([300+q*36-30,330,300+q*36+30,390],outline='#c9a24a',width=6) for q in(1,-1)]; [oval(d,215+q*28,520+30*math.sin(q/6*3.14),14,14,'#f1ebdc') for q in range(7)]
port('por0','#3a4436',goose); port('por1','#4a3a2c',pug); port('por2','#2f3b46',parrot); port('por3','#463428',aunt)
def card(w,h): 
    i,d=canvas(w,h,'#b98c5a'); r=random.Random(w*h)
    for y in range(0,h*2,7): d.line([(0,y),(w*2,y)],fill='#b28452' if r.random()<.6 else '#c0945f',width=3)
    return i,d
def hand(d,p,t,s,c,rot=0): [d.text((p[0]+a,p[1]+b),t,font=F('Gaegu-Bold',s),fill=c,anchor='mm') for a in(-2,0,2,4) for b in(-2,0,2)]
i,d=card(420,250); hand(d,(420,170),'JUMP!!',250,'#c8322a'); d.line([(150,350),(620,350)],fill='#1f4e8c',width=30); d.polygon([(600,290),(730,350),(600,410)],fill='#1f4e8c'); [d.line([(x,440),(x+34,470)],fill='#e6b02c',width=14) for x in range(100,760,70)]; done('jump',i)
i,d=card(420,250); hand(d,(420,130),"DON'T LOOK",150,'#1f4e8c'); hand(d,(420,320),'DOWN',220,'#1f4e8c'); [oval(d,x,440,20,20,'#f4eedc') or oval(d,x+4,446,9,9,'#111') for x in(370,440)]; done('down',i)
i,d=canvas(560,360,'#1a1440'); 
for x in range(0,1120,8): d.line([(x,0),(x,720)],fill=tuple(int(a+(b-a)*x/1120) for a,b in zip((22,18,70),(90,20,90))))
C=['#ff4a3d','#ff9a2e','#ffe14a','#5be36a','#35c6ff','#7a6bff','#ff5bd0']; r=random.Random(2); [oval(d,r.randint(0,1120),r.randint(0,420),3,3,'#fff') for _ in range(90)]
for q,c in enumerate(C): d.polygon([(90+q*140,690-q*66),(236+q*140,640-q*66),(270+q*140,572-q*66),(124+q*140,622-q*66)],fill=c); d.line([(104+q*140,684-q*66),(240+q*140,638-q*66)],fill='#fff',width=5)
d.text((70,60),'GLOW',font=F('TitanOne-Regular',170),fill='#fff6b0',stroke_width=8,stroke_fill='#e0309a'); d.text((76,226),'ROAD',font=F('TitanOne-Regular',170),fill='#a9fff0',stroke_width=8,stroke_fill='#2a5be0'); oval(d,960,560,110,110,'#ffd23a'); d.text((960,540),'144',font=F('TitanOne-Regular',90),fill='#c22f22',anchor='mm'); d.text((960,604),'PIECES',font=F('TitanOne-Regular',38),fill='#c22f22',anchor='mm'); done('gbox',i)
i,d=canvas(560,120,'#1a1440'); d.text((560,120),'GLOW ROAD',font=F('TitanOne-Regular',150),fill='#fff6b0',stroke_width=7,stroke_fill='#e0309a',anchor='mm'); done('gside',i)
i,d=canvas(300,300,'#27406e'); [oval(d,x,y,16,16,'#f3e6a0') for x in range(30,620,90) for y in range(30+(x//90%2)*45,620,90)]; done('pj',i)
i,d=canvas(300,300,'#ece7da'); [d.rectangle([0,y,600,y+34],fill='#c5473f') for y in range(0,600,80)]; done('strp',i)
i,d=canvas(300,420,'#f0eee6'); [d.line([(x,0),(x,840)],fill='#dfe3e2',width=6) for x in range(0,600,40)]; d.rectangle([0,60,600,90],fill='#7fa6c4'); d.rectangle([0,760,600,800],fill='#7fa6c4'); done('towl',i)
i,d=canvas(420,300,'#f7f2e4'); d.rectangle([14,14,826,586],outline='#d8cdb2',width=6); r=random.Random(4)    # a child's drawing of the whole plan
d.rectangle([60,250,250,560],fill='#9fb4c0'); d.polygon([(40,250),(155,130),(270,250)],fill='#4a5a78'); d.rectangle([590,230,780,560],fill='#a8493a'); d.rectangle([570,190,800,232],fill='#7c3328'); d.rectangle([170,290,226,350],fill='#ffe58a'); d.rectangle([610,290,666,350],fill='#ffe58a')
P=[(200,320),(290,350),(360,420),(430,400),(500,340),(560,360),(636,320)]
for q in range(len(P)-1): d.line([P[q],P[q+1]],fill=C[q%7],width=22)
d.ellipse([380,60,440,120],fill='#ffe27a'); hand(d,(420,500),"my road!!",80,'#c8322a'); done('plan2',i)
i,d=canvas(200,200,'#1f4a3a'); d.text((200,190),'14',font=F('AbrilFatface-Regular',230),fill='#e6c46a',anchor='mm'); done('no14',i)
i,d=canvas(200,200,'#7c3a2c'); d.text((200,190),'7',font=F('AbrilFatface-Regular',260),fill='#e6c46a',anchor='mm'); done('no7',i)
im.save('/home/user/race/game/public/tex/art3_a.webp',quality=92); im.resize((1024,1024)).save('/tmp/p/art3.jpg'); json.dump(R,open('/home/user/race/game/bake/art3.json','w')); print(R.keys(),cur)
