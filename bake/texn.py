# tileable surfaces for the laundromat and the movie theater (same conventions as bake/tex.py)
import sys; sys.path.insert(0,'/home/user/race/game/bake')
from tex import *
from PIL import ImageDraw, ImageFilter
import math
def vinyl(n=2048):     # eight by eight vinyl tiles, cream and teal, speckled, walked on for thirty years
    x,y=g(n); k=8; i=np.floor(x*k).astype(int); j=np.floor(y*k).astype(int); fx,fy=x*k%1,y*k%1; r=R(4); tone=r.rand(k,k)[j,i]; ch=(i+j)%2; c=mix(hx('#d9d0b8'),hx('#2f8088'),ch); c=c*(1+(tone-.5)*.10)[...,None]
    sp=pn(n,60,420,21,1,1,.2); s2=pn(n,60,420,22,1,1,.2); c=mix(c,hx('#6f6a5c'),ss(.30,.36,sp)*.55*(1-ch)); c=mix(c,hx('#c8dcd6'),ss(.30,.36,sp)*.45*ch); c=mix(c,hx('#b7603a'),ss(.36,.42,s2)*.35)
    w=np.minimum(.5-np.abs(fx-.5),.5-np.abs(fy-.5)); gap=1-ss(.004,.012,w); c=mix(c,hx('#2a2a26'),gap*.75); wear=pn(n,1,14,23); sc=pn(n,30,500,24,.12,1.,.6); c*=(1+wear*.09)[...,None]; c=mix(c,hx('#8f8a7c'),ss(.25,.6,sc)*.10); save('vinyl',c,-gap*.8+ss(.3,.36,sp)*.02,.8,.5+wear*.22+ss(.2,.6,sc)*.12+gap*.2)
def perf(n=512):     # steel sheet with round holes, staggered
    x,y=g(n); k=6; best=np.full((n,n),9.)
    for a in range(-1,k+1):
        for b in range(-1,2*k+1): dx=x*k-(a+.5*(b%2)+.25); dy=y*k-(b/2+.25); best=np.minimum(best,np.hypot(dx,dy))
    h=1-ss(.17,.21,best); rim=ss(.17,.21,best)*(1-ss(.21,.27,best)); gr=pn(n,10,250,31,.05,1.,.4); c=mix(hx('#c3c8cc'),hx('#a8aeb4'),ss(-.3,.5,gr)); c=mix(c,hx('#101214'),h); c=mix(c,hx('#e8ecef'),rim*.5); save('perf',c,-h*1.4+rim*.25,1.2,.5+gr*.10)
def cinecarpet(n=1024):   # deep red with golden fans, the sort only movie theaters buy
    K=2; S=n*K; i=Image.new('RGB',(S,S),'#571019'); d=ImageDraw.Draw(i); q=S//4
    for b in range(-1,10):
        for a in range(-1,5):
            cx=a*q+(q//2 if b%2 else 0); cy=b*q//2+q//2
            for m,(f,c) in enumerate(((.50,'#c08a2e'),(.47,'#6d1420'),(.40,'#c08a2e'),(.375,'#43303a'),(.26,'#c08a2e'),(.235,'#7e1826'))): e=q*f*2/2; d.pieslice([cx-e,cy-e,cx+e,cy+e],180,360,fill=c)
            for w in range(7): t=math.pi+math.pi*(w+1)/8; d.line([(cx+math.cos(t)*q*.10,cy+math.sin(t)*q*.10),(cx+math.cos(t)*q*.36,cy+math.sin(t)*q*.36)],fill='#d9a84a',width=9)
            d.ellipse([cx-q*.05,cy-q*.07,cx+q*.05,cy+q*.03],fill='#e6c06a')
    c=np.asarray(i.resize((n,n),Image.LANCZOS),float)/255; pile=pn(n,120,500,41,1,1,.1); wear=pn(n,1,10,42); c=c*(1+pile*.22+wear*.08)[...,None]; save('cinecarpet',c,pile*.5,1.0,.62)
def velvet(n=512): pile=pn(n,30,250,51,1,1,.3); b=pn(n,2,18,52); c=mix(hx('#ffffff'),hx('#b9b0b4'),ss(-.4,.7,b)); c=c*(1+pile*.10)[...,None]; save('velvet',c,pile*.35+b*.4,.9,.55+b*.1)
if __name__=='__main__':
    for f in(vinyl,perf,cinecarpet,velvet):
        if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f()
