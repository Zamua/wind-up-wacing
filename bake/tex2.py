# more tileable surfaces for the three new maps (same conventions as bake/tex.py)
import sys; sys.path.insert(0,'/home/user/race/game/bake')
from tex import *
from PIL import ImageDraw
import math
def lane(n=1024):     # thirty narrow maple boards, long along u, polished
    x,y=g(n); k=30; row=np.floor(y*k).astype(int); fy=y*k-row; r=R(5); tone=r.rand(k)[row]; hue=r.rand(k)[(row*7)%k]; sh=(r.rand(k)*n).astype(int)[row]; xx=(np.arange(n)[None,:]+sh)%n; yy=(np.arange(n)[:,None]+sh)%n
    gr=pn(n,2,90,111,1.,.06,1.1)[yy,xx]; fg=pn(n,20,500,112,1.,.02,.5)[yy,xx]; c=mix(hx('#d8ae74'),hx('#b98549'),ss(-.2,.6,gr)*.7); c=mix(c,hx('#ecc998'),tone*.55); c=mix(c,hx('#a4693a'),(hue>.82)*.35); c=mix(c,hx('#7d4d27'),ss(.18,.5,fg)*.28); w=.5-np.abs(fy-.5); gap=1-ss(.01,.05,w); c=mix(c,hx('#5b3a1f'),gap*.55); save('lane',c,-gap*.5-ss(.2,.5,fg)*.05,.5,.5+gr*.06)
def arcadecarpet(n=1024):   # the carpet every arcade had
    from PIL import ImageFilter
    k=2; i=Image.new('RGB',(n*k,n*k),'#0d0a24'); d=ImageDraw.Draw(i); r=R(17); C=['#ff2e88','#18d6e8','#f7d321','#7bea3a','#a45bff','#ff7a1f']; S=n*k
    def wrapd(f,x,y,q):
        for ox in(-S,0,S):
            for oy in(-S,0,S):
                if -q<x+ox<S+q and -q<y+oy<S+q: f(x+ox,y+oy)
    P=[]
    def spot(q):
        for _ in range(400):
            x,y=r.rand(2)*S
            if all(min(abs(x-a),S-abs(x-a))**2+min(abs(y-b),S-abs(y-b))**2>(q+e)**2 for a,b,e in P): P.append((x,y,q)); return x,y
        return None
    def planet(x,y,q,c,c2,a): d.ellipse([x-q,y-q,x+q,y+q],fill=c); d.chord([x-q,y-q,x+q,y+q],a,a+150,fill=c2); pts=[(x+math.cos(t)*q*1.75*math.cos(.4)-math.sin(t)*q*.45*math.sin(.4),y+math.cos(t)*q*1.75*math.sin(.4)+math.sin(t)*q*.45*math.cos(.4)) for t in np.linspace(-.3,3.45,40)]; d.line(pts,fill='#f4efe0',width=14,joint='curve')
    def squig(x,y,q,c,a): pts=[(x+math.cos(a)*t*q-math.sin(a)*math.sin(t*6.5)*q*.33,y+math.sin(a)*t*q+math.cos(a)*math.sin(t*6.5)*q*.33) for t in np.linspace(-1,1,60)]; d.line(pts,fill=c,width=22,joint='curve'); [d.ellipse([u-11,v-11,u+11,v+11],fill=c) for u,v in(pts[0],pts[-1])]
    def tri(x,y,q,c,a): d.line([(x+math.cos(a+k*2.0944)*q,y+math.sin(a+k*2.0944)*q) for k in(0,1,2,0,1)],fill=c,width=18,joint='curve')
    def star(x,y,q,c,a): d.polygon([(x+math.cos(a+k*math.pi/5)*(q if k%2==0 else q*.42),y+math.sin(a+k*math.pi/5)*(q if k%2==0 else q*.42)) for k in range(10)],fill=c)
    def bolt(x,y,q,c,a): p=[(-.2,-1),(.35,-1),(.05,-.2),(.45,-.2),(-.3,1),(-.05,.12),(-.42,.12)]; d.polygon([(x+(u*math.cos(a)-v*math.sin(a))*q,y+(u*math.sin(a)+v*math.cos(a))*q) for u,v in p],fill=c)
    for j,(q,f) in enumerate([(230,planet)]*4+[(210,squig)]*7+[(120,tri)]*7+[(130,bolt)]*5+[(95,star)]*9):
        p=spot(q*(.75 if f is squig else .95))
        if not p: continue
        c,c2=C[r.randint(6)],C[r.randint(6)]; a=r.rand()*6.28; qq=q*.58 if f is planet else q*.92
        wrapd((lambda x,y:planet(x,y,qq,c,c2 if c2!=c else '#f4efe0',a*57)) if f is planet else (lambda x,y:f(x,y,qq,c,a)),p[0],p[1],q*2)
    for _ in range(420): x,y=r.rand(2)*S; q=r.uniform(3,9); c=C[r.randint(6)]; wrapd(lambda x,y:d.ellipse([x-q,y-q,x+q,y+q],fill=c),x,y,12)
    a=np.asarray(i.resize((n,n),Image.LANCZOS)).astype(float)/255; f=pn(n,60,500,56,beta=.15); x,y=g(n); t=.5+.5*np.sin(y*2*np.pi*150); a=a*(.80+.10*t+f*.28)[...,None]; save('acarpet',a,t*.5+f*1.4,1.5,.5)
def ground(n=1024):         # what is under the grass
    a=pn(n,2,30,121); b=pn(n,30,420,122,beta=.3); c=mix(hx('#3f5a22'),hx('#5b7a2f'),ss(-.4,.5,a)); c=mix(c,hx('#4a3a22'),ss(.15,.5,-a)*.6); c=mix(c,hx('#7d9a45'),ss(.25,.6,b)*.5); c=c*(1+b*.35)[...,None]; save('lawn',c,b*1.4+a*.5,1.8,.5)
def soil(n=1024): a=pn(n,3,60,131); b=pn(n,30,420,132,beta=.4); c=mix(hx('#4a3323'),hx('#2e1f15'),ss(-.4,.5,a)); c=mix(c,hx('#8a7a66'),ss(.42,.6,b)*.8); save('soil',c,a*2+b*2.2,1.8,.5)
def paving(n=1024):         # irregular flagstones: cells of a jittered, wrapped grid
    k=4; r=R(141); x,y=g(n); P=[((i+.5+r.uniform(-.28,.28))/k,(j+.5+r.uniform(-.28,.28))/k) for j in range(k) for i in range(k)]; D1=np.full((n,n),9.); D2=np.full((n,n),9.); I=np.zeros((n,n),int)
    for q,(a,b) in enumerate(P): dx=np.abs(x-a); dx=np.minimum(dx,1-dx); dy=np.abs(y-b); dy=np.minimum(dy,1-dy); d=np.maximum(dx,dy)*.55+np.hypot(dx,dy)*.45; m=d<D1; D2=np.where(m,D1,np.minimum(D2,d)); D1=np.where(m,d,D1); I=np.where(m,q,I)
    e=D2-D1; w=pn(n,8,90,142)*.006; m=ss(.010,.022,e+w); t=r.rand(k*k)[I]; a=pn(n,2,60,143); b=pn(n,30,400,144,beta=.4); c=mix(hx('#8c8d8e'),hx('#6d7072'),t); c=mix(c,hx('#a39a8a'),ss(.0,.6,a)*.5); c=c*(1+b*.18)[...,None]; c=mix(hx('#3b4524')*(1+b*.4)[...,None],c,m); save('paving',c,m*2.4+a*.5+b*.5,1.7,.5)
def rubber(n=512): b=pn(n,40,250,151,beta=.2); x,y=g(n); rib=.5+.5*np.sin(x*2*np.pi*32); save('rubber',np.ones((n,n,3))*(.86+b*.12)[...,None],rib*1.2+b*.3,1.2,.5)
if __name__=='__main__':
    import sys; W=sys.argv[1:]
    for k,f in dict(lane=lane,acarpet=arcadecarpet,lawn=ground,soil=soil,paving=paving,rubber=rubber).items():
        if not W or k in W: f()
