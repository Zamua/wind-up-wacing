# What toys have drawn on the walls of the storm drain with chalk: public/tex/atlas_under_a.webp (only the strokes, the rest is see-through) and bake/art_under.json (name -> x,y,w,h, y up). python3 bake/art_under.py
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math, json, os
G=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'; W=H=1024; R=np.random.RandomState(8)
S=Image.new('L',(W*2,H*2),0); C=Image.new('RGB',(W*2,H*2),'#e9e4d6'); D={}
def put(name,x,y,w,h): D[name]=[(x+1)/W,1-(y+h-1)/H,(w-2)/W,(h-2)/H]
class Pad:      # a place on the sheet, drawn on in its own measure: 0..1 across, y down
    def __init__(s,name,x,y,w,h): put(name,x,y,w,h); s.o=(x*2,y*2); s.w=w*2; s.h=h*2; s.d=ImageDraw.Draw(S); s.c=ImageDraw.Draw(C)
    def line(s,P,w=9,col='#e9e4d6',wob=.004,close=False,step=.02):
        P=[np.array(p,float) for p in P]+([np.array(P[0],float)] if close else []); Q=[]
        for a,b in zip(P,P[1:]): n=max(1,int(np.hypot(*(b-a))/step)); Q+=[a+(b-a)*i/n+R.normal(0,wob,2) for i in range(n)]
        Q.append(P[-1]); q=[(s.o[0]+min(max(a,.02),.98)*s.w,s.o[1]+min(max(b,.02),.98)*s.h) for a,b in Q]
        for a,b in zip(q,q[1:]): k=w*R.uniform(.75,1.2); v=int(R.uniform(190,255)); s.d.line([a,b],fill=v,width=max(2,int(k))); s.c.line([a,b],fill=col,width=int(k)+14)
        for a in q[::2]: k=w*.42; s.d.ellipse([a[0]-k,a[1]-k,a[0]+k,a[1]+k],fill=230)
    def arc(s,x,y,a,b,t0=0,t1=2*math.pi,**k): n=max(8,int(26*abs(t1-t0)/6.28)); s.line([(x+a*math.cos(t),y+b*math.sin(t)) for t in np.linspace(t0,t1,n)],step=.05,**k)
    def rub(s,x,y,a,b,ang=.6,n=16,w=7,col='#e9e4d6'):      # filled in, the way a hand does it
        for i in range(n):
            e=-1+2*(i+.5)/n; l=math.sqrt(max(0,1-e*e)); c,q=math.cos(ang),math.sin(ang); u=lambda t:(x+(t*c-e*q)*a,y+(t*q+e*c)*b); s.line([u(-l),u(l)],w,col,.006,step=.05)
RED,YEL,BLU,GRN,ORG='#d8765e','#f0cf72','#8fb8d6','#9cc58a','#eda85e'
def flame(p,x,y,k=1.): p.line([(x,y-.10*k),(x+.028*k,y-.03*k),(x+.012*k,y),(x-.012*k,y),(x-.028*k,y-.03*k)],8,ORG,close=True); p.line([(x,y-.05*k),(x,y-.02*k)],8,YEL)
def candle(p,x,y,k=1.,lit=True): p.line([(x-.022*k,y),(x-.022*k,y-.20*k),(x+.022*k,y-.20*k),(x+.022*k,y)],8,close=True); [p.line([(x-.022*k,y-(.03+.06*i)*k),(x+.022*k,y-(.07+.06*i)*k)],7,RED) for i in range(3)]; p.line([(x,y-.20*k),(x,y-.225*k)],6); lit and flame(p,x,y-.225*k,k)
# the monster: a mouth with far too many teeth, and little ones that run
p=Pad('monster',0,0,1024,400); A=.39
p.line([(.98,.50),(.86,.40),(.74,.36),(.60,.30),(.50,.26),(.40,.24),(.30,.20),(.14,.16)],15); p.line([(.98,.52),(.88,.62),(.72,.72),(.56,.74),(.42,.72),(.34,.70),(.18,.80)],15)
p.line([(.14,.16),(.33,.44),(.18,.80)],13); [p.line([(.155+.021*i,.20+.030*i),(.150+.020*i,.30+.026*i),(.172+.022*i,.235+.031*i)],10) for i in range(7)]; [p.line([(.19+.019*i,.775-.041*i),(.178+.018*i,.66-.036*i),(.207+.019*i,.735-.041*i)],10) for i in range(7)]
for x in(.47,.56): p.arc(x,.17,.034,.090,w=12); p.rub(x-.004,.18,.014,.036,n=6,w=8,col=YEL)
for i in range(8): p.line([(.62+.045*i,.30+.012*i),(.635+.045*i,.20+.014*i),(.66+.045*i,.32+.012*i)],10,GRN)
for x in(.55,.74): p.line([(x,.72),(x-.01,.88),(x-.05,.92),(x+.02,.93)],12)
for x,y in((.045,.60),(.085,.80),(.03,.92)): p.line([(x-.03,y),(x-.02,y-.06),(x+.012,y-.06),(x+.026,y)],8,RED,close=True); p.arc(x-.014,y+.02,.007,.017,w=7); p.arc(x+.012,y+.02,.007,.017,w=7); p.line([(x+.05,y-.03),(x+.07,y-.035)],6); p.line([(x+.05,y),(x+.075,y)],6)
# keep away from the drops: a flame, a drop on it, no flame
p=Pad('drops',0,400,512,250); candle(p,.16,.86,2.4); p.line([(.30,.50),(.42,.50),(.38,.43)],10); p.line([(.42,.50),(.38,.57)],10); p.line([(.56,.10),(.60,.24),(.56,.31),(.52,.24)],11,BLU,close=True); candle(p,.56,.92,2.2,False); p.line([(.66,.50),(.78,.50),(.74,.43)],10); p.line([(.78,.50),(.74,.57)],10)
for x in(.85,.93): p.arc(x,.45,.030,.10,w=11); p.rub(x,.46,.012,.04,n=5,w=8,col=YEL)
# this way: an arrow with a candle for a head start
p=Pad('arrow',512,400,512,250); p.line([(.10,.60),(.40,.56),(.84,.58)],17); p.line([(.68,.34),(.86,.58),(.70,.82)],17); candle(p,.30,.50,1.36)
# home, as somebody small remembers it
p=Pad('home',0,650,360,374); p.line([(.18,.88),(.18,.46),(.80,.46),(.80,.88)],12,close=True); p.line([(.08,.48),(.49,.14),(.92,.48)],14,RED); p.line([(.42,.88),(.42,.64),(.58,.64),(.58,.88)],10,BLU); p.line([(.66,.56),(.74,.56),(.74,.68),(.66,.68)],9,YEL,close=True); p.line([(.68,.28),(.68,.12),(.76,.12),(.76,.34)],10); p.line([(.72,.08),(.78,.05),(.74,.03)],7); p.line([(.02,.89),(.98,.89)],10,GRN)
p.arc(.27,.74,.05,.05,w=8,col=ORG); p.arc(.27,.82,.065,.06,w=8,col=ORG); [p.arc(.27+q*.045,.69,.02,.02,w=7,col=ORG) for q in(1,-1)]
# the party that has not happened yet
p=Pad('cake',360,650,420,374); p.line([(.20,.84),(.20,.60),(.80,.60),(.80,.84)],13,close=True); p.line([(.20,.66),(.28,.72),(.36,.66),(.44,.72),(.52,.66),(.60,.72),(.68,.66),(.76,.72),(.80,.67)],10,RED); p.line([(.10,.87),(.90,.87)],12)
candle(p,.50,.59,1.5); [p.line([(.50+math.cos(a)*.13,.17+math.sin(a)*.13),(.50+math.cos(a)*.20,.17+math.sin(a)*.18)],8,YEL) for a in np.linspace(.2,2.9,1)]; [p.line([(x,.10),(x+.05,.20),(x+.10,.10)],8,c,close=True) for x,c in((.04,RED),(.18,BLU),(.32,GRN),(.62,YEL),(.76,RED),(.88,BLU))]; p.line([(.02,.07),(.30,.11),(.60,.11),(.98,.07)],8)
# so many nights
p=Pad('nights',780,650,244,374)
for r_ in range(5):
    for c_ in range(3):
        x,y=.08+c_*.31,.05+r_*.19
        if r_*3+c_>12: continue
        [p.line([(x+q*.055,y),(x+q*.055+.01,y+.14)],10) for q in range(4 if r_*3+c_<12 else 2)]
        if r_*3+c_<12: p.line([(x-.03,y+.11),(x+.20,y+.02)],10)
# chalk sits on the bumps of the brick only
a=np.asarray(S.resize((W,H),Image.LANCZOS)).astype(float)/255; n=R.rand(H,W); n=n*.55+np.asarray(Image.fromarray((R.rand(H//3+1,W//3+1)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC)).astype(float)/255*.45; a=np.clip((a*1.25-n*.62)/.5,0,1)
c=np.asarray(C.resize((W,H),Image.LANCZOS)).astype(float)*(.86+.2*n)[...,None]; o=np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8); I=Image.fromarray(o,'RGBA'); f=G+'public/tex/atlas_under_a.webp'; I.save(f,quality=80,method=6,alpha_quality=80,exact=True); json.dump(D,open(G+'bake/art_under.json','w')); B=Image.new('RGB',(W,H),'#5a4438'); B.paste(I,(0,0),I); B.save('/tmp/p/under_art.jpg'); print(os.path.getsize(f)//1024,'KB')
Image.new('RGB',(16,16),(128,128,128)).save(G+'public/tex/atlas_under_n.webp')
