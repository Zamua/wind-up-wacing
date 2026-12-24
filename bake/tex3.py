# surfaces and printed things for the street map (conventions as in bake/tex.py)
import sys; sys.path.insert(0,'/home/user/race/game/bake')
from tex import *
from PIL import ImageDraw, ImageFont, ImageFilter
import math, json, random
FT=lambda n,s: ImageFont.truetype('/home/user/race/fonts/'+n+'.ttf',s)
def asphalt(n=1024):
    a=pn(n,1,14,201); b=pn(n,60,480,202,beta=.15); w=pn(n,3,30,203); crack=1-ss(.0,.012,np.abs(pn(n,1,9,204,beta=1.6))); c=mix(hx('#34363b'),hx('#26282c'),ss(-.5,.5,a)); c=c*(1+b*.55+w*.08)[...,None]; c=mix(c,hx('#121315'),crack*.7); c=mix(c,hx('#6b6a68'),ss(.42,.7,b)*.35); save('asphalt',c,b*1.5-crack*1.2,1.5,.5+b*.12,n2=512)
def pavement(n=1024):    # big slabs, two by three
    x,y=g(n); X,Y=x*2,y*3; row=np.floor(Y).astype(int); X=X+(row%2)*.5; ix=np.floor(X).astype(int)%2; fx,fy=X%1,Y%1; d=np.minimum(np.minimum(fx,1-fx)*3,np.minimum(fy,1-fy)*2); m=ss(.02,.045,d); t=R(211).rand(12)[row*2+ix]; a=pn(n,2,40,212); b=pn(n,40,460,213,beta=.35); c=mix(hx('#83817c'),hx('#6a6966'),t); c=mix(c,hx('#54534f'),ss(.05,.6,a)*.5); c=c*(1+b*.22)[...,None]; c=mix(hx('#2c2d2b'),c,m); save('pavement',c,m*1.6+b*.4+a*.3,1.4,.5+b*.08,n2=512)
def shingle(n=1024):
    x,y=g(n); ry=12; row=np.floor(y*ry).astype(int); fy=y*ry%1; X=x*9+(row%2)*.5+(row%3)*.17; cx=np.floor(X).astype(int)%9; fx=X%1; t=R(221).rand(256)[(row*9+cx)%256]; gap=ss(.0,.05,np.minimum(fx,1-fx)); a=pn(n,3,60,222); b=pn(n,60,480,223,beta=.2); lip=ss(.0,.10,fy); c=mix(hx('#3b4450'),hx('#56606c'),t); c=c*(1+b*.35+a*.12)[...,None]; c=mix(hx('#14181d'),c,gap*(.35+.65*lip)); save('shingle',c,gap*lip*1.6+(1-fy)*1.1+b*.3,1.5,.5+b*.1,n2=512)
def floral(n=1024):      # the neighbour's wallpaper: stripes, and bunches of roses on a trellis
    k=2; S=n*k; i=Image.new('RGB',(S,S),'#d7d0a8'); d=ImageDraw.Draw(i); r=random.Random(5)
    for q in range(8): d.rectangle([q*S/8,0,q*S/8+S/16,S],fill='#cdc69a')
    def wr(f,x,y):
        for a in(-S,0,S):
            for b in(-S,0,S):
                if -260<x+a<S+260 and -260<y+b<S+260: f(x+a,y+b)
    def rose(x,y,q,c):
        P={'p':('#b8485c','#d9788a','#f0aeb8'),'c':('#c98a4a','#e6b878','#f6dcb0'),'m':('#7c4a78','#a777a0','#d3a9cd')}[c]
        for a in range(7): t=a*.8976+q; d.ellipse([x+math.cos(t)*q*.5-q*.55,y+math.sin(t)*q*.5-q*.55,x+math.cos(t)*q*.5+q*.55,y+math.sin(t)*q*.5+q*.55],fill=P[a%2])
        for z,cc in((.62,P[1]),(.46,P[0]),(.32,P[2]),(.16,P[0])): d.ellipse([x-q*z,y-q*z*.92,x+q*z,y+q*z*.92],fill=cc)
    def leaf(x,y,a,L): c,s_=math.cos(a),math.sin(a); d.polygon([(x,y),(x+c*L*.5-s_*L*.22,y+s_*L*.5+c*L*.22),(x+c*L,y+s_*L),(x+c*L*.5+s_*L*.22,y+s_*L*.5-c*L*.22)],fill=r.choice(['#5d7a4a','#6f8b57','#48663d']))
    def bunch(x,y,c):
        for q in range(9): a=q*.698+.2; leaf(x+math.cos(a)*46,y+math.sin(a)*46,a+.2,104)
        for dx,dy,q,cc in((0,-6,66,c),(-74,44,44,'c'),(70,52,48,'m' if c=='p' else 'p')): rose(x+dx,y+dy,q,cc)
        for q in range(8): a=q*.785+.4; u,v=x+math.cos(a)*142,y+math.sin(a)*142; d.ellipse([u-9,v-9,u+9,v+9],fill='#b8485c')
    for a in range(2):
        for b in range(2):
            for o,c in((0,'p'),(.5,'m')): X,Y=(a+.25+o*1)*S/2,(b+.25+o)*S/2; wr(lambda x,y:bunch(x,y,c),X%S,Y%S)
    for t in range(-S,S*2,S//2):     # trellis
        for sg in(1,-1):
            P=[((t+sg*q)%S if False else t+sg*q+math.sin(q/S*math.pi*8)*14,q) for q in range(0,S+20,20)]; d.line(P,fill='#a9a878',width=7)
    for a in range(2):
        for b in range(2):
            for o,c in((0,'p'),(.5,'m')): X,Y=(a+.25+o*1)*S/2,(b+.25+o)*S/2; wr(lambda x,y:bunch(x,y,c),X%S,Y%S)
    a=np.asarray(i.resize((n,n),Image.LANCZOS)).astype(float)/255; f=pn(n,20,300,231,beta=.3); save('floral',a*(1+f*.06)[...,None],f*.4,.7,.5,n2=512)
def damask(n=1024):      # white cloth with a woven pattern
    x,y=g(n); k=4; X,Y=(x*k)%1-.5,(y*k)%1-.5; q=np.hypot(X,Y); t=np.arctan2(Y,X); p1=(q<.20+.10*np.cos(t*6)).astype(float); p2=((q>.36)&(q<.40+.03*np.cos(t*12))).astype(float); X2,Y2=(x*k+.5)%1-.5,(y*k+.5)%1-.5; q2=np.hypot(X2,Y2); t2=np.arctan2(Y2,X2); p3=(q2<.10+.06*np.cos(t2*4)).astype(float); p=np.clip(p1+p2+p3,0,1); w=np.sin(x*2*np.pi*220)*np.sin(y*2*np.pi*220); a=pn(n,2,16,241); c=mix(hx('#efe9dc'),hx('#dcd3c0'),p*.8)*(1+a*.03+w*.03)[...,None]; save('damask',c,p*.8+w*.2+a*1.0,1.2,.55-p*.14,n2=512)
def glowt(n=512):        # one piece of glowing track: u along the piece, v across. Milky plastic: brighter where it is thick
    x,y=g(n); e=np.minimum(y,1-y); u=np.minimum(x,1-x); band=ss(.030,.038,e)*(1-ss(.062,.070,e)); dia=((np.floor(x*14+y*9)+np.floor(x*14-y*9))%2); a=pn(n,1,8,251); core=.60+.10*np.cos((y-.5)*2*np.pi)+.05*dia+a*.05; L=core+band*.55; seam=ss(.006,.016,u); L=L*(.05+.95*seam)*(.35+.65*ss(.0,.012,e)); c=np.clip(L,0,1.2)[...,None]*np.ones(3); c=np.clip(c/1.2,0,1); save('glowt',c,dia*.35*ss(.09,.1,e)-(1-seam)*1.5,.9,.5)
def roomin(n=512):      # what you see of a lit room through its window from across the street, out of focus
    i=Image.new('RGB',(n,n),'#ffb86a'); d=ImageDraw.Draw(i); r=random.Random(7)
    for y in range(n): d.line([(0,y),(n,y)],fill=tuple(int(a+(b-a)*(y/n)) for a,b in zip((255,205,140),(214,120,58))))
    for x,w,h,c in((20,90,300,'#7a3f22'),(150,60,120,'#a85a30'),(260,110,210,'#8a4a2a'),(420,70,340,'#6b3620'),(380,30,90,'#4f6a3a')): d.rectangle([x,n-h,x+w,n],fill=c)
    for x,y,q in((200,170,46),(440,90,30),(70,150,26)): d.ellipse([x-q,y-q,x+q,y+q],fill='#fff3cf')
    for k in range(9): x,y=r.randint(0,n),r.randint(60,300); d.rectangle([x,y,x+34,y+26],fill=r.choice(['#c9793f','#e8a860','#9a5230']))
    a=np.asarray(i.filter(ImageFilter.GaussianBlur(13))).astype(float)/255; a=(a+a[:,::-1])/2*.35+a*.65; save('roomin',a,a[...,0]*0,.1,.5)
if __name__=='__main__':
    W=sys.argv[1:]
    for k,f in dict(asphalt=asphalt,pavement=pavement,shingle=shingle,floral=floral,damask=damask,glowt=glowt,roomin=roomin).items():
        if not W or k in W: f()
