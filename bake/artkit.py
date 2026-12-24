# Drawing tools for the printed things of a room: each room of "Far from Home" has a sheet of its own (bake/art_<room>.py makes public/tex/atlas_<room>_a.webp and bake/art_<room>.json: name -> x,y,w,h, y up).
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import json, math, random, numpy as np, os
F='/home/user/race/fonts/'; G_='/home/user/race/game/'; r=random.Random(23)
FN=dict(t='TitanOne-Regular',l='Lobster-Regular',b='Bungee-Regular',B='BungeeShade-Regular',a='AbrilFatface-Regular',r='Rye-Regular',s='AlfaSlabOne-Regular',p='Pacifico-Regular',h='PatrickHand-Regular',g='Gaegu-Bold',k='LondrinaSolid-Black',c='Chango-Regular',x='PressStart2P-Regular',m='Monoton-Regular',o='Righteous-Regular',u='LuckiestGuy-Regular',v='VT323-Regular',w='BowlbyOne-Regular',i='Shrikhand-Regular',n='Limelight-Regular',C='Cinzel',P='Playfair',f='B612-Bold',e='B612-Regular')
def _find(n):
    for q in sorted(os.listdir(F)):
        if q.lower().startswith(n.lower()): return F+q
    raise FileNotFoundError(n)
def ft(n,s): return ImageFont.truetype(_find(FN[n]),int(s))
items=[]
def put(n,i): items.append((n,i.convert('RGB')))
def new(w,h,c): i=Image.new('RGB',(w,h),c); return i,ImageDraw.Draw(i)
def T(d,xy,s,f,c,maxw=None,sp=.98,stroke=0,sc=None,anchor='mm'):
    L=s.split('\n')
    if maxw:
        while max(d.textlength(x,font=f) for x in L)>maxw: f=f.font_variant(size=f.size-2)
    x,y=xy; h=f.size*sp; y-=h*(len(L)-1)/2
    for k,t in enumerate(L): d.text((x,y+k*h),t,font=f,fill=c,anchor=anchor,stroke_width=stroke,stroke_fill=sc)
def ang(cx,cy,q,a): return (cx+q*math.cos(a),cy+q*math.sin(a))
def star(d,x,y,q,c,n=5,k=.45,a0=-math.pi/2): d.polygon([ang(x,y,q if i%2==0 else q*k,a0+math.pi*i/n) for i in range(2*n)],fill=c)
def hexc(c): return np.array([int(c[i:i+2],16) for i in(1,3,5)],float)
def shade(c,k): v=hexc(c); v=v*k if k<=1 else 255-(255-v)*(2-k); return '#%02x%02x%02x'%tuple(int(max(0,min(255,q))) for q in v)
def grad(w,h,a,b): a,b=hexc(a),hexc(b); t=np.linspace(0,1,h)[:,None,None]; i=Image.fromarray((a*(1-t)+b*t).repeat(w,1).astype(np.uint8)); return i,ImageDraw.Draw(i)
def rays(d,w,h,cx,cy,c,n=16,a0=0): [d.polygon([(cx,cy),ang(cx,cy,w+h,a0+2*math.pi*i/n),ang(cx,cy,w+h,a0+2*math.pi*(i+.5)/n)],fill=c) for i in range(n)]
def el(d,x,y,a,b,c,o=None,w=0): d.ellipse([x-a,y-b,x+a,y+b],fill=c,outline=o,width=w)
def rr(d,x0,y0,x1,y1,q,c,o=None,w=0): d.rounded_rectangle([x0,y0,x1,y1],q,fill=c,outline=o,width=w)
def robot(d,x,y,q,c='#3f8fa8',c2='#e8b23a',eye='#ffe9a0'):
    rr(d,x-q*.62,y-q*.2,x+q*.62,y+q*.75,q*.08,c,shade(c,.55),max(2,int(q*.03))); rr(d,x-q*.45,y-q*.95,x+q*.45,y-q*.28,q*.08,c2,shade(c2,.55),max(2,int(q*.03))); [el(d,x+s*q*.2,y-q*.66,q*.13,q*.13,eye,'#222',max(2,int(q*.03))) for s in(-1,1)]; [el(d,x+s*q*.2,y-q*.66,q*.05,q*.05,'#222') for s in(-1,1)]; d.rectangle([x-q*.25,y-q*.46,x+q*.25,y-q*.38],fill='#222'); [d.line([(x-q*.25+i*q*.1,y-q*.46),(x-q*.25+i*q*.1,y-q*.38)],fill=c2,width=2) for i in range(6)]
    d.line([(x,y-q*.95),(x,y-q*1.15)],fill='#555',width=max(3,int(q*.05))); el(d,x,y-q*1.2,q*.08,q*.08,'#d23a2c'); [rr(d,x+s*q*.78-q*.12,y-q*.12,x+s*q*.78+q*.12,y+q*.45,q*.1,c2,shade(c2,.55),2) for s in(-1,1)]; [rr(d,x+s*q*.32-q*.2,y+q*.78,x+s*q*.32+q*.2,y+q*1.1,q*.06,shade(c,.7)) for s in(-1,1)]; el(d,x,y+q*.2,q*.26,q*.26,'#f3ead2','#222',max(2,int(q*.03))); d.line([(x,y+q*.2),ang(x,y+q*.2,q*.2,-.8)],fill='#d23a2c',width=max(3,int(q*.05)))
def bear(d,x,y,q,c='#b47a45',c2='#e9c79a'):
    [el(d,x+s*q*.45,y-q*.95,q*.22,q*.22,c) for s in(-1,1)]; [el(d,x+s*q*.45,y-q*.95,q*.12,q*.12,c2) for s in(-1,1)]; [el(d,x+s*q*.72,y+q*.35,q*.24,q*.40,shade(c,.88)) for s in(-1,1)]; el(d,x,y+q*.45,q*.72,q*.72,c); el(d,x,y+q*.5,q*.45,q*.5,c2); el(d,x,y-q*.45,q*.62,q*.56,c); el(d,x,y-q*.28,q*.28,q*.22,c2); el(d,x,y-q*.38,q*.10,q*.07,'#2a1a12'); [el(d,x+s*q*.24,y-q*.55,q*.06,q*.08,'#2a1a12') for s in(-1,1)]; d.arc([x-q*.14,y-q*.36,x+q*.14,y-q*.16],20,160,fill='#2a1a12',width=max(2,int(q*.03))); [el(d,x+s*q*.45,y+q*1.02,q*.28,q*.22,shade(c,.92)) for s in(-1,1)]
def rocket(d,x,y,q,c='#d23a2c',c2='#f3ead2'):
    d.polygon([(x-q*.62,y+q*.95),(x-q*.28,y+q*.2),(x+q*.28,y+q*.2),(x+q*.62,y+q*.95)],fill=c); el(d,x,y,q*.36,q*1.0,c2); d.pieslice([x-q*.36,y-q*1.0,x+q*.36,y-q*.05],200,340,fill=c); el(d,x,y-q*.12,q*.17,q*.17,'#2f86c9','#444',max(2,int(q*.03))); [d.polygon([(x+s*q*.08,y+q*.92),(x+s*q*.02-q*.1,y+q*.92),(x-q*.02,y+q*(1.25+.1*s))],fill='#ffb23f') for s in(-1,1)]; d.polygon([(x-q*.2,y+q*.92),(x+q*.2,y+q*.92),(x,y+q*1.4)],fill='#ffb23f'); d.polygon([(x-q*.1,y+q*.92),(x+q*.1,y+q*.92),(x,y+q*1.18)],fill='#fff0b0')
def duck(d,x,y,q,c='#f2c21c'):
    el(d,x,y+q*.25,q*.85,q*.55,c); el(d,x+q*.45,y-q*.45,q*.42,q*.40,c); d.polygon([(x+q*.80,y-q*.55),(x+q*1.2,y-q*.42),(x+q*.80,y-q*.28)],fill='#e8772c'); el(d,x+q*.55,y-q*.55,q*.06,q*.08,'#222'); d.polygon([(x-q*.7,y+q*.1),(x-q*1.15,y-q*.3),(x-q*.5,y-q*.1)],fill=c); d.arc([x-q*.5,y-q*.05,x+q*.3,y+q*.5],10,170,fill=shade(c,.75),width=max(2,int(q*.05)))
def dino(d,x,y,q,c='#5aa05a'):
    d.polygon([(x-q*1.3,y+q*.35),(x-q*.4,y-q*.2),(x-q*.3,y+q*.5)],fill=c); el(d,x,y+q*.12,q*.72,q*.45,c); d.polygon([(x+q*.35,y+q*.1),(x+q*.78,y-q*.95),(x+q*1.02,y-q*.9),(x+q*.72,y+q*.2)],fill=c); el(d,x+q*1.02,y-q*.92,q*.28,q*.17,c); el(d,x+q*1.06,y-q*.98,q*.04,q*.05,'#222'); [d.rectangle([x+a*q-q*.13,y+q*.35,x+a*q+q*.13,y+q*.9],fill=shade(c,.85)) for a in(-.45,-.12,.22,.5)]; [d.polygon([(x-q*.6+i*q*.2,y-q*.22-q*.12*math.sin(i*.6)),(x-q*.5+i*q*.2,y-q*.48-q*.14*math.sin(i*.6)),(x-q*.4+i*q*.2,y-q*.22-q*.12*math.sin(i*.6))],fill='#e8a92c') for i in range(6)]
def ship(d,x,y,q):
    d.polygon([(x-q,y+q*.3),(x+q,y+q*.3),(x+q*.7,y+q*.85),(x-q*.7,y+q*.85)],fill='#8a5230'); [d.line([(x+a*q,y+q*.3),(x+a*q,y-q)],fill='#5b3218',width=max(3,int(q*.05))) for a in(-.4,.25)]; [d.polygon([(x+a*q-q*.32,y-q*.75),(x+a*q+q*.32,y-q*.75),(x+a*q+q*.38,y-q*.1),(x+a*q-q*.38,y-q*.1)],fill=c) for a,c in((-.4,'#f3ead2'),(.25,'#c5392b'))]; d.polygon([(x-q*.4,y-q),(x-q*.05,y-q*.9),(x-q*.4,y-q*.8)],fill='#1c1e22')
def kite(d,x,y,q,c='#d23a2c',c2='#f0b92e'):
    d.polygon([(x,y-q),(x+q*.7,y-q*.1),(x,y+q),(x-q*.7,y-q*.1)],fill=c); d.polygon([(x,y-q),(x+q*.7,y-q*.1),(x,y-q*.1)],fill=c2); d.polygon([(x,y+q),(x-q*.7,y-q*.1),(x,y-q*.1)],fill=c2); P=[(x+math.sin(i*.7)*q*.2,y+q+i*q*.12) for i in range(9)]; d.line(P,fill='#444',width=max(2,int(q*.03)))
def car(d,x,y,q,c='#c22f22',c2='#f0e6d0',no='5'):
    d.polygon([(x-q,y+q*.18),(x-q*.95,y-q*.10),(x-q*.55,y-q*.16),(x-q*.30,y-q*.48),(x+q*.30,y-q*.48),(x+q*.55,y-q*.12),(x+q*.95,y-q*.02),(x+q,y+q*.18)],fill=c); d.polygon([(x-q*.42,y-q*.14),(x-q*.24,y-q*.41),(x-.02*q,y-q*.41),(x-q*.02,y-q*.14)],fill='#cfe6ee'); d.polygon([(x+q*.05,y-q*.14),(x+q*.05,y-q*.41),(x+q*.26,y-q*.41),(x+q*.44,y-q*.13)],fill='#cfe6ee'); d.rectangle([x-q*.97,y+q*.05,x+q*.97,y+q*.11],fill=c2); el(d,x-q*.16,y+q*.03,q*.15,q*.15,'#fff'); T(d,(x-q*.16,y+q*.03),no,ft('k',q*.24),'#111')
    [el(d,x+a*q,y+q*.2,q*.22,q*.22,'#17181a') for a in(-.58,.6)]; [el(d,x+a*q,y+q*.2,q*.11,q*.11,'#cfd4da') for a in(-.58,.6)]; el(d,x+q*.93,y+q*.0,q*.05,q*.06,'#ffe9a0'); d.line([(x-q*.1,y-q*.48),(x-q*.1,y-q*.62)],fill='#d9a63a',width=max(3,int(q*.05))); [el(d,x-q*.1+s*q*.1,y-q*.68,q*.09,q*.07,None,'#d9a63a',max(3,int(q*.04))) for s in(-1,1)]
def wear(i,k=.06,seed=1):   # printed card is never quite even
    a=np.asarray(i).astype(float); q=np.random.RandomState(seed); n=np.asarray(Image.fromarray((q.rand(max(2,i.height//40),max(2,i.width//40))*255).astype(np.uint8)).resize(i.size,Image.BICUBIC)).astype(float)/255-.5; a*=(1+n*k*2)[...,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def shelve(room,W,H,**k):
    """put all pictures on one sheet; each goes where it leaves the least room beside it. When they do not fit they are all made a little smaller"""
    for q in range(20):
        if _shelve(room,W,H,.97**q,**k): return print('all at',round(.97**q,2))
def _shelve(room,W,H,all_,q=88,gap=8,shrink=()):
    L=items
    items_=[(n,i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS)) if (k:=all_*next((k for p,k in shrink if n.startswith(p)),1))!=1 else (n,i) for n,i in L]; items_.sort(key=lambda t:-max(t[1].size)); S=Image.new('RGB',(W,H),'#4a4038'); D={}; free=[(0,0,W+gap,H+gap)]; low=0
    for n,i in items_:
        w,h=i.width+gap,i.height+gap; b=min(((min(f[2]-w,f[3]-h),max(f[2]-w,f[3]-h),f[1],f[0]) for f in free if f[2]>=w and f[3]>=h),default=None); 
        if not b: return False
        px,py=b[3],b[2]; out=[]
        for x,y,fw,fh in free:
            if px>=x+fw or px+w<=x or py>=y+fh or py+h<=y: out.append((x,y,fw,fh)); continue
            if px>x: out.append((x,y,px-x,fh))
            if px+w<x+fw: out.append((px+w,y,x+fw-px-w,fh))
            if py>y: out.append((x,y,fw,py-y))
            if py+h<y+fh: out.append((x,py+h,fw,y+fh-py-h))
        free=[a for k,a in enumerate(out) if not any((a[0]>=c[0] and a[1]>=c[1] and a[0]+a[2]<=c[0]+c[2] and a[1]+a[3]<=c[1]+c[3]) and (a!=c or k>j) for j,c in enumerate(out) if j!=k)]
        w,h=i.size; S.paste(i,(px,py)); low=max(low,py+h); D[n]=[(px+1.5)/W,1-(py+h-1.5)/H,(w-3)/W,(h-3)/H]
    o=f'{G_}public/tex/atlas_{room}'; print('used',low,'of',H,len(items_),'pictures',round(sum(i.width*i.height for _,i in items_)/W/H*100),'%'); S.save(o+'_a.webp',quality=q,method=4); Image.new('RGB',(16,16),(128,128,128)).save(o+'_n.webp'); json.dump(D,open(f'{G_}bake/art_{room}.json','w')); S.resize((1500,1500*H//W)).save(f'/tmp/p/art_{room}.jpg',quality=85); print(os.path.getsize(o+'_a.webp')//1024,'KB'); return True
