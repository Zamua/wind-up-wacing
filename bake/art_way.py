# Everything printed on the long way home, on one sheet: public/tex/atlas3_a.webp and bake/art_way.json (name -> x,y,w,h, y up)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, math, random, numpy as np, os
G='/home/user/race/game/'; F='/home/user/race/fonts/'; r=random.Random(5); W,H=4096,3584; S=Image.new('RGB',(W,H),'#222'); D={}; items=[]
FN=dict(t='TitanOne-Regular',l='Lobster-Regular',b='Bungee-Regular',B='BungeeShade-Regular',a='AbrilFatface-Regular',s='AlfaSlabOne-Regular',p='Pacifico-Regular',h='PatrickHand-Regular',g='Gaegu-Bold',k='LondrinaSolid-Black',c='Chango-Regular',x='PressStart2P-Regular',o='Righteous-Regular',u='LuckiestGuy-Regular',v='VT323-Regular',w='Oswald')
def ft(n,s): return ImageFont.truetype(F+FN[n]+'.ttf',s)
def new(w,h,c): i=Image.new('RGB',(w,h),c); return i,ImageDraw.Draw(i)
def put(n,i): items.append((n,i))
def T(d,xy,s,f,c,maxw=None,sp=.98,stroke=0,sc=None,rot=0):
    L=s.split('\n')
    if maxw:
        while max(d.textlength(x,font=f) for x in L)>maxw: f=f.font_variant(size=f.size-2)
    x,y=xy; h=f.size*sp; y-=h*(len(L)-1)/2
    for k,t in enumerate(L): d.text((x,y+k*h),t,font=f,fill=c,anchor='mm',stroke_width=stroke,stroke_fill=sc)
def ang(cx,cy,q,a): return (cx+q*math.cos(a),cy+q*math.sin(a))
def star(d,x,y,q,c,n=5,k=.45,a0=-math.pi/2): d.polygon([ang(x,y,q if i%2==0 else q*k,a0+math.pi*i/n) for i in range(2*n)],fill=c)
def rays(d,x,y,q,c,n=14): [d.polygon([(x,y),ang(x,y,q,a),ang(x,y,q,a+math.pi/n)],fill=c) for a in np.arange(0,6.28,6.2832/n)]
def grad(w,h,a,b): a,b=[np.array([int(c[i:i+2],16) for i in(1,3,5)],float) for c in(a,b)]; t=np.linspace(0,1,h)[:,None,None]; i=Image.fromarray((a*(1-t)+b*t).repeat(w,1).astype(np.uint8)); return i,ImageDraw.Draw(i)
def crayon(d,P,c,w=9):    # a wobbly child's line
    for q in range(3): d.line([(x+r.uniform(-2.4,2.4),y+r.uniform(-2.4,2.4)) for x,y in P],fill=c,width=w-q*2,joint='curve')
def scribble(d,x0,y0,x1,y1,c,step=11): 
    P=[]; y=y0; k=0
    while y<y1: P+=[(x0+r.uniform(-4,6),y),(x1+r.uniform(-6,4),y+step*.5)]; y+=step; k+=1
    crayon(d,P,c,8)
def kidcar(d,x,y,q,c):
    scribble(d,x-q,y-q*.38,x+q,y+q*.18,c); scribble(d,x-q*.45,y-q*.8,x+q*.4,y-q*.38,c); crayon(d,[(x-q,y+q*.2),(x-q,y-q*.36),(x-q*.5,y-q*.4),(x-q*.42,y-q*.82),(x+q*.4,y-q*.82),(x+q*.55,y-q*.38),(x+q,y-q*.3),(x+q,y+q*.2),(x-q,y+q*.2)],'#333',6)
    for sx in(-.55,.55): crayon(d,[ang(x+sx*q,y+q*.25,q*.2,a) for a in np.linspace(0,6.6,16)],'#222',9)
C8=['#d2281e','#c98a3a','#27408f','#3b8f4a','#e8a81c','#e58ab0','#25a0c8','#8a8f96']
# the poster that hangs along the way: a kid has lost eight cars
i,d=new(620,860,'#fbf6e6'); T(d,(310,92),'LOST!',ft('g',190),'#d2281e'); [kidcar(d,165+(k%2)*290,250+(k//2)*112,72,C8[k]) for k in range(8)]; T(d,(310,700),'my 8 best cars',ft('g',84),'#27408f'); T(d,(310,786),'please come home',ft('g',72),'#27408f'); [d.rectangle([a-50,-8,a+50,26],fill='#d8cfa0') for a in(120,500)]; put('lost',i)
i,d=new(760,420,'#2f6b4f'); d.rounded_rectangle([14,14,746,406],30,outline='#f4ecd6',width=9); T(d,(380,120),'PLAYGROUND',ft('t',104),'#ffd23f',maxw=690); T(d,(380,232),'closes at dusk',ft('p',66),'#f4ecd6'); T(d,(380,330),'please take all your toys home',ft('h',50),'#f4ecd6',maxw=690); put('psign',i)
# ---- the shop
def pack(n,bg,name,f,col,sub,art,w=360,h=520,sz=92,bg2=None):
    i,d=grad(w,h,bg,bg2 or bg); art(d,w,h); T(d,(w/2,h*.17),name,ft(f,sz),col,maxw=w*.9,stroke=5,sc='#1b1512' if col!='#1b1512' else '#fff'); T(d,(w/2,h*.92),sub,ft('h',34),col,maxw=w*.88); put(n,i)
pack('pk0','#d2281e','CAPTAIN\nCRUNCH-A-LOT','u','#ffd23f','now with more racing stripes',lambda d,w,h:(d.ellipse([w*.1,h*.42,w*.9,h*.84],fill='#f4ecd6'),[d.ellipse([x-18,y-18,x+18,y+18],outline='#d98a2a',width=11) for x,y in((w*.3,h*.6),(w*.5,h*.55),(w*.68,h*.62),(w*.42,h*.70),(w*.6,h*.72))]),bg2='#8a1410')
pack('pk1','#f0dfb8',"BISCUIT'S\nBISCUITS",'l','#7a3c1a','they are fine',lambda d,w,h:[d.rounded_rectangle([w*.2+q*22,h*.40+q*34,w*.66+q*22,h*.62+q*34],18,fill=('#c98a3a','#d99a4a','#b87a30')[q],outline='#7a3c1a',width=5) for q in range(3)],bg2='#d9b878')
pack('pk2','#141a3a','MIDNIGHT\nSNACK','b','#c8d4ff','do not open before 12',lambda d,w,h:(d.ellipse([w*.25,h*.40,w*.78,h*.78],fill='#ffe9a8'),d.ellipse([w*.38,h*.36,w*.90,h*.72],fill='#1c2450'),[star(d,x,y,12,'#fff',4,.3) for x,y in((60,240),(300,420),(90,400),(200,440))]),bg2='#2a3270')
pack('pk3','#3b8f4a','PICNIC\nJAM','p','#fff6e0','spreads slowly',lambda d,w,h:(d.rounded_rectangle([w*.26,h*.42,w*.74,h*.84],26,fill='#a01840'),d.rectangle([w*.24,h*.36,w*.76,h*.44],fill='#fff'),[d.rectangle([w*.24+q*46,h*.36,w*.24+q*46+23,h*.44],fill='#d2281e') for q in range(4)]))
pack('pk4','#e8a81c','DOZER','b','#1b1512','heavy duty washing powder',lambda d,w,h:([d.polygon([(q*72-60,h*.36),(q*72-24,h*.36),(q*72+16,h*.44),(q*72-20,h*.44)],fill='#1b1512') for q in range(8)],rays(d,w/2,h*.66,120,'#fff6e0'),T(d,(w/2,h*.66),'XXL',ft('b',92),'#1b1512')),bg2='#f2c84a')
pack('pk5','#e58ab0','SUNDAE','l','#fff6e0','three scoops, one wheel',lambda d,w,h:([d.ellipse([w*x-52,h*y-52,w*x+52,h*y+52],fill=c) for x,y,c in((.36,.56,'#fff0d0'),(.64,.56,'#8a4a2c'),(.5,.46,'#ffd0dc'))],d.polygon([(w*.24,h*.62),(w*.76,h*.62),(w*.5,h*.88)],fill='#d99a4a')),bg2='#f4b8cc')
pack('pk6','#25a0c8','ZIP','u','#fff','fizzes for up to four seconds',lambda d,w,h:([d.ellipse([x-q,y-q,x+q,y+q],outline='#d8f4ff',width=5) for x,y,q in((100,260,26),(250,320,40),(150,400,18),(290,220,16),(80,360,12),(220,420,22))],d.polygon([(w*.55,h*.34),(w*.3,h*.62),(w*.48,h*.62),(w*.4,h*.84),(w*.72,h*.54),(w*.52,h*.54)],fill='#ffd23f')),bg2='#0f5c94',sz=150)
pack('pk7','#c9ced2',"NICKEL'S\nSOUP",'s','#8a1410','five cents since 1954',lambda d,w,h:(d.ellipse([w*.18,h*.44,w*.82,h*.82],fill='#e8772c'),d.ellipse([w*.26,h*.49,w*.74,h*.77],fill='#f2a04a'),[T(d,(w*x,h*y),c,ft('t',40),'#fff6e0') for x,y,c in((.4,.58,'V'),(.55,.66,'R'),(.6,.56,'O'),(.44,.70,'M'))]),bg2='#eef0f2')
pack('pk8','#6c4a86','SNORE\nTEA','p','#ffe9a8','good night, sleep tight',lambda d,w,h:(d.pieslice([w*.2,h*.40,w*.8,h*.86],0,180,fill='#fff6e0'),d.arc([w*.7,h*.6,w*.92,h*.76],-90,90,fill='#fff6e0',width=14),[T(d,(w*(.4+q*.12),h*(.52-q*.05)),'z',ft('t',44+q*16),'#ffe9a8') for q in range(3)]),bg2='#3a2454')
pack('pk9','#f4f0e4','PLAIN','w','#1b1512','the plain one',lambda d,w,h:d.rectangle([w*.12,h*.40,w*.88,h*.82],outline='#1b1512',width=5))
pack('pk10','#e8772c',"CAT'S\nDINNER",'c','#fff6e0','she will act like you never fed her',lambda d,w,h:(d.ellipse([w*.24,h*.46,w*.76,h*.82],fill='#1b1512'),d.polygon([(w*.27,h*.56),(w*.28,h*.38),(w*.46,h*.48)],fill='#1b1512'),d.polygon([(w*.73,h*.56),(w*.72,h*.38),(w*.54,h*.48)],fill='#1b1512'),[d.ellipse([w*x-20,h*.6-20,w*x+20,h*.6+20],fill='#c8f04a') for x in(.4,.6)],[d.ellipse([w*x-6,h*.6-17,w*x+6,h*.6+17],fill='#111') for x in(.4,.6)]),bg2='#c2470f')
pack('pk11','#0f5a3c','PEAS','a','#f4ecd6','give them a chance',lambda d,w,h:[d.ellipse([w*.5+x*62-30,h*.6+y*58-30,w*.5+x*62+30,h*.6+y*58+30],fill=('#9ed85a','#86c446')[int(x+y+1.5)%2]) for x in(-1.5,-.5,.5,1.5) for y in(-1,0,1)],sz=130)
def label(n,w,h,bg,s,f,c,sz,brd=None,sub=None,subc=None):
    i,d=new(w,h,bg)
    if brd: d.rectangle([10,10,w-10,h-10],outline=brd,width=8)
    T(d,(w/2,h*(.5 if not sub else .38)),s,ft(f,sz),c,maxw=w*.9)
    if sub: T(d,(w/2,h*.76),sub,ft('h',int(h*.19)),subc or c,maxw=w*.9)
    put(n,i)
label('ais0',620,300,'#1f4a86','3','b','#ffd23f',150,None,'breakfast · socks · string','#fff'); label('ais1',620,300,'#1f4a86','4','b','#ffd23f',150,None,'frozen things · thawed things','#fff'); label('ais2',620,300,'#1f4a86','5','b','#ffd23f',150,None,'lost property','#fff')
label('sale',420,300,'#ffd23f','2 FOR 3','u','#d2281e',150,'#d2281e'); label('closed',420,240,'#d2281e','CLOSED','b','#fff',100); label('open',420,240,'#2f8f4a','OPEN','b','#fff',120); label('push',360,160,'#e9e6de','NO CARS','w','#d2281e',96)
i,d=grad(2200,360,'#12204a','#2c3f86'); [star(d,r.uniform(0,2200),r.uniform(0,360),r.uniform(2,6),'#fff',4,.3) for _ in range(60)]; d.ellipse([70,60,310,300],fill='#ffe9a8'); d.ellipse([140,40,370,270],fill='#16265a'); d.ellipse([1890,60,2130,300],fill='#ffb23f'); rays(d,2010,180,170,'#ffb23f',10); d.ellipse([1920,90,2100,270],fill='#ffd23f'); T(d,(1100,185),'NIGHT & DAY MARKET',ft('t',210),'#fff6e0',maxw=1400,stroke=8,sc='#0a1230'); put('market',i)
i,d=new(700,130,'#fff'); [d.rectangle([20+q*17,14,20+q*17+r.choice((4,7,10)),90],fill='#111') for q in range(38)]; put('barcode',i)
# ---- the buses, the bread van
i,d=new(900,230,'#0c0d10'); 
for q in range(0,900,9): d.line([(q,0),(q,230)],fill='#15171b')
T(d,(150,118),'42',ft('v',230),'#ffb02e'); T(d,(560,118),'HOME',ft('v',230),'#ffb02e'); put('dest',i)
i,d=new(700,700,'#e9e6de'); T(d,(350,360),'42',ft('w',560),'#b3261c',maxw=640); put('roof42',i)
i,d=new(700,700,'#e9e6de'); T(d,(350,360),'7',ft('w',600),'#1f4a86',maxw=640); put('roof7',i)
i,d=grad(1500,420,'#fff0d0','#f2c98a'); d.ellipse([60,60,420,360],fill='#d98a3a'); [d.arc([80+q*52,40,240+q*52,380],60,300,fill='#a85f1e',width=14) for q in range(5)]; T(d,(960,150),'EARLY BREAD',ft('l',190),'#7a3c1a',maxw=1000); T(d,(960,310),'up before the sun, every day',ft('p',74),'#b3261c',maxw=980); put('bread',i)
i,d=grad(1500,360,'#2a1a4a','#c94a6a'); T(d,(560,180),'SLICE O’CLOCK',ft('t',150),'#ffd23f',maxw=980,stroke=7,sc='#2a1020'); T(d,(1240,180),'open\nlate',ft('p',96),'#fff6e0'); put('adbus',i)
i,d=grad(1500,360,'#12306a','#25a0c8'); T(d,(750,130),'NIGHT OWL LANES',ft('b',150),'#fff',maxw=1300,stroke=6,sc='#0a1a3a'); T(d,(750,270),'the pins are waiting',ft('p',84),'#ffd23f'); put('adbus2',i)
i,d=new(520,520,'#1f4a86'); d.rounded_rectangle([20,20,500,500],40,outline='#fff',width=12); T(d,(260,150),'BUS',ft('b',150),'#fff'); T(d,(260,300),'42 · 7',ft('b',96),'#ffd23f'); T(d,(260,420),'every now and then',ft('h',56),'#fff',maxw=440); put('busstop',i)
label('plate0',300,110,'#f2e9c0','ZZZ 042','w','#1b1512',84,'#1b1512'); label('plate1',300,110,'#f2e9c0','BUN 1','w','#1b1512',84,'#1b1512')
# ---- the street and home
label('street',900,200,'#1f5a3c','LULLABY LANE','o','#fff',130,'#fff'); label('no12',240,240,'#1b2436','12','s','#f2c84a',150,'#f2c84a'); label('nojunk',420,160,'#e9e2c8','NO JUNK MAIL','w','#3a2a1a',80,None,'(toys: use the slot below)','#3a2a1a')
i,d=new(700,420,'#b98a54'); T(d,(350,120),'FRAGILE',ft('s',130),'#8a1410',maxw=640); d.rectangle([24,230,676,396],fill='#f7f3e6'); T(d,(350,275),'12 Lullaby Lane',ft('g',66),'#1b1512'); T(d,(350,345),'leave by the door, thank you',ft('g',50),'#1b1512',maxw=620); put('parcel',i)
i,d=new(620,860,'#f1ecdd'); T(d,(310,64),'THE MORNING',ft('a',84),'#1b1512',maxw=560); d.line([(30,116),(590,116)],fill='#1b1512',width=5); T(d,(310,176),'WHO DRIVES AT NIGHT?',ft('s',50),'#1b1512',maxw=560); d.rectangle([30,220,590,520],fill='#9a958a'); kidcar(d,310,400,120,'#666'); [d.line([(30+c*195,560+q*22),(200+c*195-(q%5==4)*60,560+q*22)],fill='#8a857a',width=7) for c in range(3) for q in range(13)]; put('paper',i)
i,d=new(560,260,'#0a0c0a'); T(d,(280,136),'6:59',ft('v',300),'#ff4a2a',maxw=520); put('a659',i)
i,d=new(1024,1024,'#565a5e'); [d.ellipse([x-2,y-2,x+2,y+2],fill=r.choice(['#686c70','#474a4e'])) for x,y in((r.uniform(0,1024),r.uniform(0,1024)) for _ in range(5000))]; Q=[(300+k%3*0,120) for k in range(1)]
def chalk(P,c): crayon(d,P,c,12)
for k,(a,b) in enumerate(((512,930),(512,790),(400,650),(624,650),(512,510),(400,370),(624,370),(512,230))): chalk([(a-64,b-64),(a+64,b-64),(a+64,b+64),(a-64,b+64),(a-64,b-64)],('#f4ecd6','#f2b8c8','#b8d8f2')[k%3]); T(d,(a,b),str(k+1),ft('g',110),'#f4ecd6')
chalk([ang(512,80,70,q) for q in np.linspace(math.pi,2*math.pi,14)]+[(582,140),(442,140),(442,80)],'#ffe28a'); put('hop',i)
items.sort(key=lambda t:-t[1].height); x=y=0; rowh=0; Gp=8
for n,i in items:
    w,h=i.size
    if x+w+Gp>W: x=0; y+=rowh+Gp; rowh=0
    assert y+h<=H,(n,y,h); S.paste(i,(x,y)); D[n]=[(x+1.5)/W,1-(y+h-1.5)/H,(w-3)/W,(h-3)/H]; x+=w+Gp; rowh=max(rowh,h)
print('used',y+rowh,'of',H,len(items)); S.save(G+'public/tex/atlas3_a.webp',quality=86,method=4); Image.new('RGB',(16,16),(128,128,128)).save(G+'public/tex/atlas3_n.webp'); json.dump(D,open(G+'bake/art_way.json','w')); S.resize((1600,1400)).save('/tmp/p/art3.jpg',quality=85); print(os.path.getsize(G+'public/tex/atlas3_a.webp')//1024,'KB')
