# Everything printed at the swimming pool: rules, depths, numbers, posters, towels.
from artkit import *
BL='#1d5f8a'; WH='#f4f6ef'; RED='#c22f22'; IN='#16323f'
def sign(n,t,w,h,c,fc,f='a',k=.46): i,d=new(w,h,c); d.rectangle([7,7,w-8,h-8],outline=fc,width=5); T(d,(w/2,h/2),t,ft(f,h*k),fc,maxw=w*.86,sp=1.1); put(n,wear(i,.04,len(t)))
i,d=new(560,760,WH); d.rectangle([12,12,547,747],outline=BL,width=12); T(d,(280,84),'POOL RULES',ft('a',66),BL,maxw=470)
for k,(t,c) in enumerate((('No running.',IN),('No diving.',IN),('No diving with wheels.',RED),('No ball games.',IN),('No lending goggles.',IN),('Shower first. You know who.',IN),('The duck stays here.',IN),('No, really.',RED))): el(d,62,176+k*68,11,11,c); d.text((92,176+k*68-26),t,font=ft('h',42),fill=c)
put('rules',wear(i,.05,3))
for k,t in enumerate(('0.6 m','1.2 m','DEEP','DEEPER')): sign(f'dep{k}',t,300,130,WH,BL)
for k in range(1,6): i,d=new(200,200,WH); d.rectangle([8,8,191,191],outline=BL,width=10); T(d,(100,100),str(k),ft('a',130),BL); put(f'no{k}',wear(i,.05,k))
i,d=new(300,300,WH); el(d,150,150,146,146,WH,IN,10); [T(d,ang(150,150,106,-math.pi/2+q*math.pi/6),str(q*5 or 60),ft('a',30),IN) for q in range(12)]; [d.line([ang(150,150,136,q*math.pi/30),ang(150,150,126,q*math.pi/30)],fill=IN,width=3) for q in range(60)]; el(d,150,150,10,10,RED); put('clock',i)
i,d=new(700,900,'#8fd0dc'); d.rectangle([0,430,700,900],fill='#1d7f9a'); [d.arc([-60+q*130,404,90+q*130,460],0,180,fill='#eaf8f5',width=12) for q in range(7)]; T(d,(350,120),'LEARN TO',ft('a',90),IN); T(d,(350,226),'SINK',ft('a',170),RED); el(d,350,620,120,60,'#ffd23f'); el(d,430,550,56,52,'#ffd23f'); d.polygon([(480,548),(540,562),(480,578)],fill='#e8842c'); el(d,446,538,9,9,IN); T(d,(350,800),'beginners, Tuesdays',ft('h',56),WH); put('poster',wear(i,.05,6))
i,d=new(700,900,'#f0e2b8'); T(d,(350,110),'LOST',ft('a',120),RED); el(d,260,360,96,82,'#9fd6e2',IN,14); el(d,440,360,96,82,'#9fd6e2',IN,14); d.line([(164,350),(60,310)],fill=IN,width=16); d.line([(536,350),(640,310)],fill=IN,width=16); T(d,(350,560),'one pair of goggles\ncan not see where',ft('h',64),IN,sp=1.2); T(d,(350,760),'reward: a wave',ft('h',58),BL); put('lost',wear(i,.07,8))
sign('shal','SHALLOW END',620,130,WH,BL); sign('deep','DEEP END',620,130,WH,BL); sign('exit','WAY OUT',420,120,BL,WH); sign('nodive','NO DIVING',520,130,RED,WH); sign('towel','TOWELS',420,130,BL,WH)
for k,(a,b) in enumerate((('#c9463a','#f4f0e2'),('#1d7f9a','#f4f0e2'),('#e0a72c','#2a5f7a'),('#5a8a5a','#f0e2b8'))): i,d=new(420,240,b); [d.rectangle([x,0,x+(34 if q%3 else 60),240],fill=a) for q,x in enumerate(range(20,420,86))]; put(f'tow{k}',i)
for k,c in enumerate(('#c9463a','#1d7f9a','#e0a72c')): i,d=new(300,420,c); rr(d,20,20,280,400,40,None,WH,8); T(d,(150,150),('KICK','SPLASH','FLOAT')[k],ft('a',66),WH,maxw=220); [d.arc([60+q*60,240,120+q*60,280],0,180,fill=WH,width=8) for q in range(3)]; put(f'kick{k}',i)
i,d=new(420,560,WH); d.rectangle([0,0,419,559],outline=IN,width=10); [d.line([(60,166+k*50),(360,166+k*50)],fill='#9fb6bd',width=2) for k in range(8)]; T(d,(210,70),'LANE 3',ft('a',60),BL); [d.text((64,130+k*50-6),t,font=ft('h',36),fill=IN) for k,t in enumerate(('Otto   0:58','Mina   0:57','Duck   9:40','Otto   0:56','Mina   0:55','Duck   9:12','Duck   DNF','Duck   happy'))]; put('times',wear(i,.05,2))
shelve('pool',2560,2300)
