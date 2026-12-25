# The shops on Button Street as a child draws them, for bake/hoodmap.py: python3 bake/hoodmap.py square. The shops lie down on their backs, so that what is on the roofs has room above them
import math
AREA=(560,2400,-235,977)
def draw(g):
    from types import SimpleNamespace as N
    q=N(**{k:v for k,v in g.items() if not k.startswith('__')}); fill,line,shape,rect,circ,tree,carr,S_,L,INK,TC,cur,clown_=q.fill,q.line,q.shape,q.rect,q.circ,q.tree,q.carr,q.S_,q.L,q.INK,q.TC,q.cur,q.clown_; R=g['np'].random.RandomState(9)
    # ---- the ground
    fill(rect(560,-235,2400,-196),'#9cc46a',0,.42); fill(rect(560,190,682,977),'#9cc46a',1,.40); fill(rect(2010,190,2400,977),'#9cc46a',1,.36)
    fill(rect(560,-110,2400,110),'#a7a39c',4,.66); fill(rect(682,104,878,977),'#a7a39c',4,.66); fill(rect(682,-235,878,-104),'#a7a39c',4,.66)
    for sg in(1,-1): line([(560,sg*110),(682,sg*110)],INK,3); line([(878,sg*110),(2400,sg*110)],INK,3)
    line([(682,110),(682,977)],INK,3); line([(878,110),(878,977)],INK,3); line([(682,-110),(682,-235)],INK,3); line([(878,-110),(878,-235)],INK,3)
    for x in range(920,2360,130): line([(x,0),(x+62,0)],'#f0a51e',3.4,pencil=False)
    for y in(200,330,460,590,720,850): line([(780,y),(780,y+62)],'#f0a51e',3.4,pencil=False)
    [line([(704+i*24,128),(704+i*24,172)],INK,4.6) for i in range(8)]; [line([(1120+i*15,-92),(1120+i*15,92)],INK,4.2) for i in range(5)]
    # the square: big stones
    fill(rect(884,112,2000,700),'#d9cdb4',2,.42)
    for i in range(40):
        x,y=R.uniform(910,1960),R.uniform(150,560)
        if math.hypot(x-1420,y-440)<150: continue
        r=R.uniform(13,21); a=R.uniform(0,6); P=[(x+r*R.uniform(.85,1.2)*math.cos(a+k*1.2566)*1.3,y+r*math.sin(a+k*1.2566)) for k in range(5)]; line(P+[P[0]],'#b5a68a',2.2)
    # ---- the wall of the park, the hedge, and its gate
    shape(rect(884,-212,1112,-186),'#6fa04a',3,.8); shape(rect(1188,-212,2400,-186),'#6fa04a',3,.8); shape(rect(1106,-224,1124,-168),'#b8543a',0,.85); shape(rect(1176,-224,1194,-168),'#b8543a',0,.85); line([(1115+35*(1-math.cos(t)),-168+30*math.sin(t)) for t in[k*math.pi/12 for k in range(13)]],INK,4)
    # ---- the shops
    def shop(x0,x1,wall,roof,h,aw):
        shape(rect(x0,796,x1,796+h),roof,3,.62); shape(rect(x0,700,x1,796),wall,int(x0/270)%5,.78); n=max(3,int((x1-x0)/42)); w=(x1-x0)/n
        for i in range(n): shape([(x0+i*w,800),(x0+(i+1)*w,800),(x0+(i+1)*w-2,776),(x0+(i+.5)*w,768),(x0+i*w+2,776)],aw if i%2==0 else '#fbf3e0',0,.92,INK,2.4)
    def win(x,y,w,h,c='#ffe08a'): shape(rect(x-w/2,y-h/2,x+w/2,y+h/2),c,2,.75,INK,2.6)
    shop(970,1236,'#8fb7cf','#a7a39c',150,'#2f7fc4'); shop(1238,1368,'#ecd074','#b99a7a',164,'#3f9d5a'); shop(1370,1668,'#d08a72','#a7a39c',164,'#d6402c'); shop(1670,1968,'#efe6cc','#b99a7a',164,'#3f9d5a')
    for x in(1010,1062,1114): win(x,735,42,42,'#fbf3e0'); L(circ(x,734,13,14)+[(x+13,734)],'#2f7fc4',3)      # washing machines
    shape(rect(1160,702,1204,760),'#2c5f86',0,.85)
    shape(rect(1322,702,1360,762),'#3a3340',0,.85); S_(circ(1280,738,25,18),'#fbf3e0',2,.6); L([(1280,738),(1280,755)],INK,3); L([(1280,738),(1292,732)],INK,3)
    win(1430,734,76,44); win(1606,734,76,44); shape(rect(1494,702,1538,760),'#b83224',0,.85); S_([(1412,724),(1448,724),(1430,752)],'#f0b92e',0,.9); S_(circ(1428,730,3.4,7),'#d6402c',0,.95,1.6)
    win(1850,734,190,50); shape(rect(1688,702,1730,760),'#2f9a94',0,.85); S_([(1840,722),(1862,722),(1862,634),(1840,634)],'#d6402c',1,.92); clown_(1800,724,'#8a4fb0',.40); S_(circ(1912,730,12,12),'#e8762a',0,.9); S_(circ(1926,746,8,10),'#e8762a',0,.9)
    # ---- on the roofs
    L([(1010,872),(1062,864),(1120,866),(1180,874)],INK,2.6); [S_([(x,868),(x+30,866),(x+28,834),(x+2,836)],c,0,.9,2.2) for x,c in((1022,'#d6402c'),(1068,'#fbf3e0'),(1116,'#2f7fc4'))]
    S_([(1062,822),(1078,830),(1132,806),(1140,796),(1126,794)],'#2f7fc4',1,.9)
    shape(rect(1396,868,1436,936),'#b8543a',1,.85); L([(1416+9*math.sin(t*1.2),944+t*4) for t in range(8)],'#7d8a94',3)
    S_(circ(1520,868,44,20,26),'#fbf6ea',0,.4); [L([(1488+i*13,858+(i%2)*9),(1512+i*11,872-(i%3)*6)],'#8a5a30',3) for i in range(6)]
    S_(circ(1536,890,17,14,13),'#33363f',1,.95); S_(circ(1552,908,10,12),'#33363f',1,.95); S_([(1560,912),(1580,906),(1561,902)],'#e0a52c',0,.95,2); S_([(1522,894),(1494,884),(1520,880)],'#33363f',1,.95); L([(1536,876),(1535,864)],INK,2.6); L([(1543,876),(1544,864)],INK,2.6); L([(1554,911),(1555,911)],'#fbf3e0',4)
    [L([(1700+i*36,884),(1700+i*36,930)],INK,3) for i in range(6)]; L([(1694,930),(1886,930)],INK,3)
    # ---- the cinema, lying on its side like everything that stands in the east
    shape(rect(2000,232,2130,660),'#efe6cc',1,.6); shape(rect(1966,330,2002,550),'#d6402c',0,.9); [S_(circ(1984,344+i*32,6,8),'#ffd23a',0,.95,2) for i in range(7)]; shape(rect(2002,400,2040,480),'#b83224',2,.9); L([(2040,440),(2002,440)],INK,3); [shape(rect(2062,y,2106,y+44),c,2,.8) for y,c in((270,'#2f7fc4'),(570,'#8a4fb0'))]
    # ---- fountain, tables, trees
    shape(circ(1420,440,92,34),'#c9b896',2,.7); shape(circ(1420,440,70,30),'#5aa6d8',1,.62); shape(circ(1420,440,22,16),'#c9b896',0,.85); [L([(1420,440),(1420+e*18,476),(1420+e*42,462)],'#2f6f9f',3.4) for e in(1,-1)]
    for x,c in((1350,'#3f9d5a'),(1470,'#d6402c'),(1590,'#2f7fc4')): L([(x-26,572),(x-26,602)],INK,4); L([(x+26,572),(x+26,602)],INK,4); S_([(x-40,602),(x+40,602),(x+34,628),(x-34,628)],'#fbf3e0' if x==1470 else c,0,.92)
    S_(rect(1452,628,1488,644),'#f093ac',0,.92,2.2); [L([(1460+i*10,644),(1460+i*10,654)],'#d6402c',3) for i in range(3)]
    for i,(x,y,k,c) in enumerate(((1080,300,.72,0),(1740,290,.72,1),(1020,540,.68,1),(1912,560,.56,0),(620,300,.62,2),(620,760,.62,0),(2250,330,.72,2),(2290,700,.72,1),(2180,840,.62,0))): tree(x,y,k,*TC[c])
    for x,y in((1000,130),(1300,130),(1600,130),(1900,130),(1190,560),(1700,470)): L([(x,y),(x,y+56)],INK,4.4); S_([(x-9,y+56),(x+9,y+56),(x+12,y+80),(x-12,y+80)],'#ffd23a',1,.92,2.4)
    # ---- the bank, the letter box, the tap for the firemen, the black hole in the kerb
    for x,y in((1236,392),(1580,300)): S_(rect(x-34,y,x+34,y+10),'#8a5a30',0,.9); L([(x-28,y),(x-28,y-12)],INK,3); L([(x+28,y),(x+28,y-12)],INK,3)
    S_(rect(1558,136,1582,180),'#d6402c',0,.95); L([(1562,166),(1578,166)],INK,3.4); S_(rect(1472,136,1490,164),'#d6402c',0,.95); S_(circ(1481,166,9,10),'#d6402c',0,.95)
    S_(rect(888,104,932,124),'#2a2320',0,.98); S_(rect(934,212,966,304),'#c9c4b6',0,.95); S_(rect(938,212,962,252),'#2a2320',0,.95)
    # ---- what drives past
    carr(1300,52,'#2f7fc4',-1); carr(1800,52,'#b9c1c8',-1); carr(1490,-58,'#f0b92e'); carr(1980,-58,'#8a4fb0')
