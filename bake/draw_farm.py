# The fields as a child draws them, for bake/hoodmap.py: python3 bake/hoodmap.py farm. The lanes and the course are the real ones (public/data/farm.json), everything else is as big as it felt
import math,json,os
AREA=(870,2510,-2500,-1270)
def draw(g):
    from types import SimpleNamespace as N
    q=N(**{k:v for k,v in g.items() if not k.startswith('__')}); fill,line,shape,rect,circ,tree,ribbon,S_,L,INK,TC,clown_=q.fill,q.line,q.shape,q.rect,q.circ,q.tree,q.ribbon,q.S_,q.L,q.INK,q.TC,q.clown_
    M=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public','data','farm.json')))['meta']; way=lambda P: [tuple(p) for i,p in enumerate(P) if i==0 or math.dist(p,P[i-1])>1]; R=g['np'].random.RandomState(3)
    # ---- grass, wheat, what is cut already
    fill(rect(870,-2500,2510,-1270),'#a9cb68',0,.44); wx0,wx1,wy0,wy1=M['wheat']; cx0,cx1,cy0,cy1=M['stub']; shape(rect(wx0,wy0,wx1,wy1),'#eab83a',1,.78); shape(rect(cx0,cy0,cx1,cy1),'#efdca2',2,.6)
    for y in range(int(cy0)+36,int(cy1),46): L([(cx0+14,y),(cx1-14,y+4)],'#c9a24e',2.4)
    for a,b in((874,1548),(1732,2506)): shape(rect(a,-1296,b,-1274),'#6fa04a',3,.82)
    shape(rect(874,-2210,896,-1296),'#6fa04a',1,.82); shape(rect(2486,-2210,2508,-1296),'#6fa04a',1,.82)
    # ---- lanes
    for w,P in M['paths']: ribbon(way(P),max(9,w*1.15),'#e3cfa0',2,.76,True,INK,2.4)
    # ---- ears of wheat, everywhere where nobody drives
    P_=[p for _,P in M['paths'] for p in P]; n=0
    for _ in range(900):
        x,y=R.uniform(wx0+22,wx1-22),R.uniform(wy0+24,wy1-40)
        if n>74 or min(math.hypot(x-a,y-b) for a,b in P_)<44 or math.hypot(x-1180,y+1740)<120 or any(math.hypot(x-a,y-b)<44 for a,b in g.setdefault('_e',[])): continue
        g['_e'].append((x,y)); n+=1; L([(x,y-14),(x+1,y+8)],'#9a6d1c',2.6); S_(circ(x+1,y+17,5.5,9,12),'#f7d458',0,.95,2)
    # ---- the big railway, lying across everything, and where one gets over
    fill(rect(870,-2330,2510,-2212),'#c9c4b6',4,.6)
    for e in(-2246,-2296): L([(870,e),(2510,e)],INK,4)
    [L([(x,-2232),(x,-2310)],'#8a5a30',5) for x in range(886,2510,34) if abs(x-1640)>40]; S_(rect(1604,-2336,1676,-2206),'#c98f52',1,.92); [L([(1606,y),(1674,y)],INK,2) for y in range(-2322,-2210,18)]
    for x,y in((1560,-2196),(1722,-2362)): L([(x,y),(x,y+66)],INK,4); L([(x-22,y+52),(x+22,y+84)],'#d6402c',8); L([(x-22,y+84),(x+22,y+52)],'#fbf3e0',8); S_(circ(x-13,y+34,7,8),'#d6402c',0,.95,2); S_(circ(x+13,y+34,7,8),'#d6402c',0,.95,2)
    S_([(2010,-2262),(2250,-2262),(2250,-2200),(2010,-2200)],'#3f9d5a',1,.9); S_([(2250,-2262),(2320,-2262),(2306,-2216),(2250,-2200)],'#f0b92e',0,.92); [S_(rect(2032+i*52,-2236,2064+i*52,-2212),'#dff0f7',0,.8,2) for i in range(4)]; [S_(circ(x,-2264,11,12),'#5a5650',0,.95,2.4) for x in(2046,2092,2180,2226,2290)]
    # ---- the old wall with its arches
    shape(rect(870,-2496,2510,-2452),'#c9745a',3,.78); [S_([(x+30*math.cos(t),-2494+34*math.sin(t)) for t in[k*math.pi/12 for k in range(13)]],'#a85a44',0,.7,2.4) for x in range(960,2500,110) if abs(x-1180)>50]; S_([(1180+30*math.cos(t),-2496+36*math.sin(t)) for t in[k*math.pi/12 for k in range(13)]],'#2a2320',0,.97)
    # ---- the barn, lying on its back with its doors open, the kennel, the hen house, the heap, the pump
    S_(rect(1866,-1990,2114,-1870),'#c23a2c',0,.86); S_([(1846,-1870),(2134,-1870),(2060,-1790),(1920,-1790)],'#8a4a34',2,.86); S_(rect(1946,-1990,2034,-1896),'#3a2a1e',0,.95); [L([(a,-1990),(b,-1896)],'#fbf3e0',4) for a,b in((1892,1940),(1940,1892),(2040,2088),(2088,2040))]; S_(rect(1968,-1862,2012,-1826),'#3a2a1e',0,.95)
    kx,ky=M['kennel'][:2]; S_(rect(kx-26,ky-14,kx+26,ky+20),'#7fb0cc',0,.9); S_([(kx-34,ky+20),(kx+34,ky+20),(kx,ky+50)],'#d6402c',0,.92); S_(circ(kx,ky-2,11,14),'#2a2320',0,.96)
    S_(rect(1846,-2110,1922,-2066),'#ecd074',0,.86); S_([(1836,-2066),(1932,-2066),(1910,-2036),(1858,-2036)],'#6f8f5a',1,.9); S_(rect(1874,-2104,1894,-2076),'#3a2a1e',0,.95); L([(1862,-2110),(1862,-2126)],INK,3); L([(1906,-2110),(1906,-2126)],INK,3)
    S_([(1952,-2084),(1974,-2036),(2000,-2020),(2026,-2036),(2050,-2084)],'#7a5a36',2,.92); [L([(1976+i*22,-2010),(1982+i*22,-1994),(1974+i*22,-1978)],'#7d8a94',2.6) for i in range(3)]
    ux,uy=M['pump'][:2]; L([(ux-16,uy-50),(ux,uy+34)],INK,4); L([(ux+16,uy-50),(ux,uy+34)],INK,4); [S_([(ux,uy+40),(ux+34*math.cos(a-.22),uy+40+34*math.sin(a-.22)),(ux+34*math.cos(a+.22),uy+40+34*math.sin(a+.22))],'#d6402c' if i%2 else '#fbf3e0',0,.92,2.2) for i,a in enumerate([k*math.pi/4 for k in range(8)])]
    # ---- the pen, sheep, hens, the cow
    x0,x1,y0,y1=M['pen'][:4]; [L([(a,b),(c,d)],'#8a5a30',6) for a,b,c,d in((x0,y0,x1,y0),(x1,y0,x1,y1),(x0,y1,x1,y1))]
    def sheep(x,y,e=1): S_(circ(x,y,22,14,15),'#fbf6ea',0,.45); S_(circ(x+e*22,y+5,8,9),'#33291f',0,.96,2); [L([(x+o,y-14),(x+o,y-26)],INK,3) for o in(-11,9)]
    for x,y,e in((1640,-2090,1),(1590,-2126,-1),(1676,-2140,1),(1760,-2056,-1)): sheep(x,y,e)
    for x,y in((1766,-1886),(1808,-1920),(1742,-1930)): S_(circ(x,y,13,10,12),'#c9723a',0,.92); S_(circ(x+12,y+12,6,8),'#c9723a',0,.95,2); S_([(x+17,y+13),(x+25,y+10),(x+17,y+8)],'#f0b92e',0,.95,1.6); L([(x+9,y+19),(x+13,y+23)],'#d6402c',5); L([(x,y-10),(x,y-18)],INK,2.4)
    cx,cy=1900,-1520; S_(rect(cx-52,cy-24,cx+46,cy+26),'#fbf6ea',0,.4); S_(circ(cx-18,cy+6,17,13,13),'#33291f',0,.95,2); S_(circ(cx+22,cy+10,12,13,9),'#33291f',0,.95,2); S_(circ(cx+64,cy+30,19,14,15),'#fbf6ea',0,.45); S_(circ(cx+76,cy+22,11,12,8),'#f0a9a0',0,.95,2); [L([(cx+o,cy-24),(cx+o,cy-52)],INK,4) for o in(-42,-28,24,38)]; L([(cx+60,cy+34),(cx+61,cy+34)],INK,5); L([(cx-52,cy+18),(cx-66,cy-8)],INK,3)
    # ---- the green machine that cuts, bales
    mx,my=2318,-1660; S_(rect(mx-52,my-24,mx+40,my+30),'#3f9d5a',1,.92); S_(rect(mx-10,my+30,mx+34,my+66),'#dff0f7',0,.8); S_(circ(mx-28,my-28,20,18),'#f0b92e',0,.95); S_(circ(mx+26,my-30,13,14),'#f0b92e',0,.95); S_(circ(mx+78,my-14,26,16),'#d6402c',0,.9); [L([(mx+78,my-14),(mx+78+26*math.cos(a),my-14+26*math.sin(a))],INK,2.4) for a in[k*math.pi/4 for k in range(8)]]
    for x,y in((2210,-1410),(2300,-1400),(2440,-1420),(2440,-2050),(2220,-2060),(2210,-1880)): S_(circ(x,y,22,18),'#e3b548',1,.9); L([(x+3,y),(x+9,y+4),(x+6,y+12),(x-6,y+12),(x-12,y),(x-4,y-12)],'#9a6d1c',2.4)
    # ---- whoever stands in the middle of the wheat with his arms out
    fill(circ(1180,-1740,70,30),'#e3cfa0',2,.8); L([(1180,-1786),(1180,-1700)],'#8a5a30',7); L([(1136,-1716),(1224,-1716)],'#8a5a30',6); S_([(1148,-1704),(1212,-1704),(1204,-1754),(1156,-1754)],'#2f7fc4',0,.9); S_(circ(1180,-1686,15,15),'#f0dc9a',0,.9); S_([(1154,-1676),(1206,-1676),(1190,-1672),(1186,-1650),(1174,-1650),(1170,-1672)],'#8a5a30',0,.95)
    # ---- trees, the clown at his start, the gate one drives under
    for i,(x,y,k) in enumerate(((1540,-1880,.62),(1690,-1400,.6),(2090,-1370,.6),(1726,-1764,.5),(1840,-1350,.5),(2134,-1820,.5))): tree(x,y,k,*TC[i%3])
    clown_(1660,-1680,'#b5382a',.44)
    for x in(1551,1729): S_(rect(x-7,-1316,x+7,-1262),'#8a5a30',0,.95)
    for y in(-1282,-1272): L([(1556,y),(1724,y)],'#8a5a30',5)
