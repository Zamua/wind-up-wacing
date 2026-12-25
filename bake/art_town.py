# Everything printed in the second new place of the open story: old notices, what stands on the tins and cartons its houses are made of, signs without words.
from artkit import *
def paper(w,h,c='#efe2c0',seed=1,fade=.0):
    i,d=new(w,h,c); q=np.random.RandomState(seed); a=np.asarray(i).astype(float); n=np.asarray(Image.fromarray((q.rand(14,10)*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)/255-.5; a*=(1+n*.22)[...,None]; i=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); return i,ImageDraw.Draw(i)
def old(n,draw,seed):      # nobody ever came: the ink has gone pale, the corners are brown
    i,d=paper(280,390,'#e4d2a6',seed); T(d,(140,52),'LOST',ft('t',70),'#a8553c'); draw(d); [d.line([(40,300+k*22),(240-40*(k==2),300+k*22)],fill='#a8916a',width=5) for k in range(3)]
    a=np.asarray(i).astype(float); y,x=np.mgrid[0:390,0:280]; e=np.minimum(np.minimum(x,279-x),np.minimum(y,389-y)); a=a*(.72+.28*np.clip(e/40,0,1))[...,None]; a=a*.86+np.array([214,190,140])*.14; put(n,Image.fromarray(np.clip(a,0,255).astype(np.uint8)))
I_='#6d5a48'
old('old0',lambda d:(el(d,140,180,66,66,'#b06a5a'),d.arc([74,114,206,246],200,340,fill='#d8c49a',width=16),d.arc([74,130,206,300],200,340,fill='#d8c49a',width=16)),3)                                    # a ball
old('old1',lambda d:(rr(d,92,150,176,246,30,'#7c8a92'),[rr(d,94+k*21,104,112+k*21,176,9,'#7c8a92') for k in range(4)],rr(d,170,176,214,200,12,'#7c8a92'),d.rectangle([92,226,176,246],fill='#5f6c74')),4)      # a glove
old('old2',lambda d:(rr(d,86,110,194,250,8,'#8a7a9c'),d.rectangle([98,110,106,250],fill='#5f5272'),star(d,150,180,34,'#d8c49a')),5)                                                                        # a book
old('old3',lambda d:(el(d,140,150,34,34,None,I_,14),d.rectangle([133,182,147,262],fill=I_),d.rectangle([147,232,172,244],fill=I_),d.rectangle([147,250,166,262],fill=I_)),6)                                # a key
old('old4',lambda d:bear(d,140,176,62,'#a88a64','#d8c49a'),7)
old('old5',lambda d:(d.polygon([(70,190),(140,110),(210,190)],fill='#8a6a5a'),d.line([(140,110),(140,250)],fill=I_,width=8),d.arc([140,232,172,266],0,180,fill=I_,width=8)),8)                             # an umbrella
old('old6',lambda d:(d.polygon([(100,130),(180,130),(196,170),(168,250),(150,214),(130,214),(112,250),(84,170)],fill='#f0e8d0',outline=I_)),9)                                                              # a tooth
old('old7',lambda d:duck(d,132,180,60,'#c8a860'),10)
# what the time is does not matter to anybody any more
i,d=new(420,420,'#f4ead0'); el(d,210,210,206,206,'#f7efd8','#8a5a24',14)
for k in range(60): a=math.pi*k/30; d.line([ang(210,210,188,a),ang(210,210,168 if k%5==0 else 180,a)],fill='#1a1512',width=9 if k%5==0 else 3)
for k in range(12): T(d,ang(210,210,140,math.pi*(k-2)/6),str(k+1),ft('a',50),'#1a1512')
put('face',i)
# a wireless: its cloth, its glass
i,d=new(620,340,'#6a3f22'); rr(d,22,22,360,318,24,'#c9a86a'); [d.line([(26,y),(356,y)],fill='#a9884e',width=3) for y in range(30,316,9)]; [d.line([(x,26),(x,314)],fill='#b8975c',width=2) for x in range(30,358,9)]; [d.arc([190-q,170-q,190+q,170+q],200,340,fill='#6a3f22',width=16) for q in(60,100,140)]
rr(d,384,26,598,176,14,'#ffe2a0','#3a2010',8); d.arc([396,60,586,250],190,350,fill='#5a3414',width=5); [d.line([ang(491,155,92,math.pi+math.pi*k/12),ang(491,155,78 if k%3 else 70,math.pi+math.pi*k/12)],fill='#5a3414',width=5) for k in range(1,12)]; d.line([(491,155),ang(491,155,88,-1.1)],fill='#c22f22',width=7); [el(d,x,246,38,38,'#2a1810','#d9a63a',7) for x in(436,546)]; [d.line([(x,246),(x+a,216)],fill='#f4ead0',width=6) for x,a in((436,-14),(546,12))]; put('radio',wear(i,.05,3))
# cartons, tins, boxes
def carton(n,c,draw,c2='#f6f1e2'): i,d=grad(260,420,c2,shade(c2,.94)); d.rectangle([0,0,260,92],fill=c); d.pieslice([-60,40,320,150],0,180,fill=c); draw(d); put(n,wear(i,.04,len(n)))
carton('car0','#2f6fb4',lambda d:(el(d,130,250,78,56,'#ffffff','#1c2430',6),el(d,100,236,28,20,'#1c2430'),el(d,164,262,24,18,'#1c2430'),T(d,(130,44),'MOO',ft('t',74),'#ffffff')))
carton('car1','#d23a2c',lambda d:(el(d,130,262,62,62,'#d8263a'),d.polygon([(100,208),(130,226),(166,204),(134,196)],fill='#3f8a3a'),T(d,(130,44),'JAM JUICE',ft('u',50),'#fff3c8',maxw=236)))
carton('car2','#3f9a5a',lambda d:(el(d,130,256,60,60,'#f29a2a'),el(d,130,256,44,44,'#ffcf70'),[d.line([(130,256),ang(130,256,42,k*math.pi/4)],fill='#f29a2a',width=5) for k in range(8)],T(d,(130,44),'SQUEEZE',ft('t',46),'#ffffff',maxw=236)))
def tin(n,c,t,f,draw,tc='#fff3d0'):
    i,d=grad(760,300,shade(c,1.12),shade(c,.85)); d.rectangle([0,16,760,28],fill='#e8c25a'); d.rectangle([0,272,760,284],fill='#e8c25a')
    for x in(190,570): rr(d,x-150,54,x+150,246,40,shade(c,.62),'#e8c25a',6); T(d,(x,108),t,ft(f,62),tc,maxw=262); draw(d,x)
    put(n,wear(i,.05,len(n)+3))
tin('tin0','#8a2430','NIGHT TEA','l',lambda d,x:(d.pieslice([x-46,150,x+46,238],0,180,fill='#f4ead0'),d.arc([x+30,176,x+66,216],-90,90,fill='#f4ead0',width=8),[d.arc([x-26+k*22,146,x-8+k*22,186],90,270,fill='#f4ead0',width=5) for k in range(3)]))
tin('tin1','#1f5f68','COCOA','t',lambda d,x:(star(d,x,186,42,'#ffd76a'),star(d,x-70,180,20,'#ffd76a'),star(d,x+70,180,20,'#ffd76a')))
tin('tin2','#d99a2a','BEANS AGAIN','k',lambda d,x:[el(d,x-60+k*30,186+(k%2)*16,20,13,'#8a3a1c') for k in range(5)],'#5a1c10')
tin('tin3','#3f7a44','PEAS & QUIET','k',lambda d,x:[el(d,x-60+k*30,186+(k%2)*14,17,17,'#a8d86a') for k in range(5)])
def boxf(n,w,h,c,draw): i,d=grad(w,h,shade(c,1.12),shade(c,.88)); d.rectangle([8,8,w-9,h-9],outline=shade(c,.6),width=5); draw(d,w,h); put(n,wear(i,.05,len(n)))
boxf('sho0',520,250,'#e8dcc4',lambda d,w,h:(d.polygon([(150,170),(160,96),(214,96),(222,128),(330,146),(352,170)],fill='#8a3a24'),d.rectangle([150,170,352,182],fill='#2a1a14'),T(d,(430,60),'2',ft('t',72),'#8a3a24')))
boxf('sho1',520,250,'#3f6f86',lambda d,w,h:(T(d,(190,120),'BIG FEET',ft('t',76),'#ffe9b0',maxw=300),d.ellipse([370,60,460,190],fill='#ffe9b0'),[el(d,382+k*18,50+abs(k-2)*6,9,11,'#ffe9b0') for k in range(5)]))
boxf('sho2',520,250,'#b8483a',lambda d,w,h:([d.polygon([(60+k*140,180),(110+k*140,70),(160+k*140,180)],outline='#ffe2a0',width=8) for k in range(3)]))
boxf('mat0',420,240,'#d8b04a',lambda d,w,h:(d.pieslice([130,70,290,230],180,360,fill='#c23a2c'),d.rectangle([60,150,360,166],fill='#2a1a14'),[d.line([(210,150),ang(210,150,110,-math.pi*(k+1)/8)],fill='#c23a2c',width=5) for k in range(7)],T(d,(210,200),'SUNRISE SAFETY',ft('s',34),'#2a1a14')))
boxf('mat1',420,240,'#2f4a7a',lambda d,w,h:(star(d,210,104,70,'#ffd76a',8,.6),T(d,(210,204),'NIGHT WATCH',ft('s',38),'#ffe9b0')))
boxf('cra0',420,420,'#c89a5c',lambda d,w,h:([d.line([(0,y),(w,y)],fill='#8a6434',width=6) for y in(105,210,315)],d.polygon([(210,110),(250,180),(170,180)],fill='#5a3a1c'),d.rectangle([198,180,222,250],fill='#5a3a1c'),T(d,(210,310),'THIS WAY UP',ft('r',46),'#5a3a1c'),T(d,(210,362),'(OR NOT)',ft('r',34),'#5a3a1c')))
boxf('bis0',760,300,'#1f3f6a',lambda d,w,h:([el(d,90+k*145,150,58,58,'#d9a05a','#a8703a',6) for k in range(5)],[el(d,90+k*145+18*math.cos(j*2.1),150+26*math.sin(j*2.1),7,7,'#5a3218') for k in range(5) for j in range(4)],d.rectangle([0,24,w,34],fill='#e8c25a'),d.rectangle([0,h-34,w,h-24],fill='#e8c25a')))
# signs without a word
def sig(n,c,draw,w=220,h=220): i,d=new(w,h,shade(c,.55)); rr(d,8,8,w-9,h-9,30,c,'#f4e6c0',8); draw(d); put(n,wear(i,.04,len(n)))
C_='#fff0c8'
sig('g_train','#1f5f4a',lambda d:(rr(d,50,60,130,150,8,C_),d.rectangle([130,96,180,150],fill=C_),d.rectangle([152,66,168,100],fill=C_),[el(d,x,160,18,18,C_) for x in(70,112,156)],el(d,150,46,14,10,C_)))
sig('g_cup','#8a4a24',lambda d:(d.pieslice([50,40,160,180],0,180,fill=C_),d.arc([140,104,190,156],-90,90,fill=C_,width=12),[d.arc([66+k*28,50,86+k*28,98],90,270,fill=C_,width=7) for k in range(3)]))
sig('g_bed','#3a3a6a',lambda d:(d.rectangle([40,120,184,146],fill=C_),d.rectangle([36,70,50,172],fill=C_),d.rectangle([174,120,188,172],fill=C_),rr(d,56,92,98,120,10,C_),d.pieslice([128,34,176,82],60,300,fill=C_)))
sig('g_bread','#a8642a',lambda d:(rr(d,46,76,176,160,34,C_),[d.line([(80+k*30,88),(70+k*30,122)],fill='#a8642a',width=9) for k in range(3)]))
sig('g_note','#7a2a4a',lambda d:(el(d,80,154,26,20,C_),el(d,156,140,26,20,C_),d.rectangle([98,56,108,154],fill=C_),d.rectangle([174,42,184,140],fill=C_),d.polygon([(98,56),(184,38),(184,66),(98,84)],fill=C_)))
sig('g_wrench','#44525a',lambda d:(d.line([(70,160),(146,84)],fill=C_,width=26),el(d,156,72,34,34,C_),d.polygon([(156,72),(166,26),(206,62)],fill='#44525a'),el(d,66,164,22,22,C_),el(d,66,164,9,9,'#44525a')))
sig('g_bolt','#c23a2c',lambda d:d.polygon([(124,30),(64,124),(106,124),(92,192),(160,92),(116,92)],fill='#ffd84a'))
sig('g_fish','#1f6a8a',lambda d:(el(d,102,112,58,36,C_),d.polygon([(150,112),(192,76),(192,148)],fill=C_),el(d,74,102,7,7,'#1f6a8a')))
# a postage stamp as large as a wall, a playing card, a ticket, a lid
i,d=new(300,360,'#f6efdc'); d.rectangle([26,26,274,334],fill='#2a5a7a'); d.polygon([(26,250),(110,150),(170,220),(210,180),(274,250),(274,334),(26,334)],fill='#3f8a6a'); el(d,206,96,30,30,'#ffd76a'); T(d,(64,304),'5',ft('a',56),'#fff'); [el(d,x,y,9,9,'#8a8070') for x in range(0,301,30) for y in(0,360)]; [el(d,x,y,9,9,'#8a8070') for y in range(0,361,30) for x in(0,300)]; put('stamp',i)
i,d=new(300,420,'#fbf6ea'); rr(d,8,8,291,411,22,None,'#c8bda0',4); [d.polygon([(x,y-52*k),(x+38*k,y),(x,y+52*k),(x-38*k,y)],fill='#c5202e') for x,y,k in((90,110,.8),(210,110,.8),(150,210,1),(90,310,.8),(210,310,.8))]; T(d,(36,44),'5',ft('a',46),'#c5202e'); T(d,(264,376),'5',ft('a',46),'#c5202e'); put('cardq',i)
# the board at the station: nothing goes
i,d=new(620,300,'#15181c'); [rr(d,20,18+k*68,600,74+k*68,6,'#23282e') for k in range(4)]
for k in range(4):
    [rr(d,30+j*36,24+k*68,62+j*36,68+k*68,4,'#0e1013') for j in range(15)]; [T(d,(46+j*36,47+k*68),'-',ft('b',36),'#e8c25a') for j in range(15) if (j*7+k*3)%5]
put('board',i)
# flags for the strings over the streets come from plain cloth. A sheet of music for the hall
i,d=paper(260,340,'#f6eed8',12); [[d.line([(24,50+k*70+j*10),(236,50+k*70+j*10)],fill='#5a4a3a',width=2) for j in range(5)] for k in range(4)]; [(el(d,46+j*27,60+k*70+((j*5+k*3)%5)*7,8,6,'#2a201a'),d.line([(53+j*27,60+k*70+((j*5+k*3)%5)*7),(53+j*27,30+k*70+((j*5+k*3)%5)*7)],fill='#2a201a',width=3)) for k in range(4) for j in range(7)]; put('score',i)
shelve('town',2048,2048)
