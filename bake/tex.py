# Tileable surface pictures made from numbers: <name>_a = colour, <name>_n = bump direction (rg) and shine (b, 128 = as given)
import numpy as np, os
from PIL import Image
FLAT=('check','hex','wtile','lane')     # nearly flat: a lossy picture leaves blocks that lean one way or another, seen as patches on the floor
O='/home/user/race/game/public/tex/'; R=np.random.RandomState
def pn(n,lo,hi,seed,ax=1.,ay=1.,beta=1.):     # periodic noise from a band of frequencies, -1..1
    r=R(seed); f=np.fft.fftfreq(n)*n; fx,fy=np.meshgrid(f,f); k=np.hypot(fx*ax,fy*ay); a=np.where((k>=lo)&(k<=hi),1/np.maximum(k,1e-6)**beta,0); s=np.fft.ifft2(a*np.exp(2j*np.pi*r.rand(n,n))*n*n).real; s-=s.mean(); return s/(np.abs(s).max()+1e-9)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def hx(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
def mix(a,b,t): t=np.asarray(t)[...,None]; return np.asarray(a)*(1-t)+np.asarray(b)*t
def save(name,col,h,st,rough=None,n2=None,q=88):
    n=h.shape[0]; dx=(np.roll(h,-1,1)-np.roll(h,1,1))*st; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*st; l=np.sqrt(dx*dx+dy*dy+1); nx,ny=-dx/l,dy/l
    r=np.full(h.shape,.5) if rough is None else np.broadcast_to(np.clip(rough,0,1),h.shape); N=np.stack([nx*.5+.5,ny*.5+.5,r],-1); col=np.broadcast_to(np.asarray(col),(n,n,3)); d=(R(3).rand(n,n,1)-.5)/255
    Image.fromarray((np.clip(col+d,0,1)*255).round().astype(np.uint8)).save(O+name+'_a.webp',quality=q,method=6); m=Image.fromarray((np.clip(N,0,1)*255).round().astype(np.uint8))
    if n2: m=m.resize((n2,n2),Image.LANCZOS)
    m.save(O+name+'_n.webp',**(dict(lossless=True,quality=90) if name in FLAT else dict(quality=90)),method=6); print('TEX',name,n,os.path.getsize(O+name+'_a.webp')//1024,os.path.getsize(O+name+'_n.webp')//1024,'mean','#%02x%02x%02x'%tuple(int(255*x) for x in col.mean((0,1))))
g=lambda n:np.meshgrid(np.arange(n)/n,np.arange(n)/n)
def planks(n=2048):
    x,y=g(n); rows=10; row=np.floor(y*rows).astype(int); fy=y*rows-row; r=R(5); off=r.rand(rows); ln=r.randint(1,3,rows); xs=x+off[row]; cell=np.floor(xs*ln[row]).astype(int)%ln[row]; fx=xs*ln[row]%1; id_=row*3+cell; tone=r.rand(64)[id_]; hue=r.rand(64)[id_+17 if False else id_]; sh=(r.rand(64)*n).astype(int)[id_]
    gr=pn(n,2,90,11,1.,.10,1.15); fg=pn(n,20,600,12,1.,.035,.6); yy=(np.arange(n)[:,None]+sh)%n; xx=(np.arange(n)[None,:]+sh*3)%n; gr=gr[yy,xx]; fg=fg[yy,xx]; ring=.5+.5*np.sin(gr*26+fg*2)
    c=mix(hx('#8a5a35'),hx('#5c3519'),ss(.2,.95,ring)*.75); c=mix(c,hx('#b27a48'),tone*.45); c=mix(c,hx('#3a1e0e'),ss(.12,.45,fg)*.42); c=mix(c,hx('#7a3f22'),hue*.18)
    w=.5-np.abs(fy-.5); wx=(.5-np.abs(fx-.5))/ln[row]*rows; gap=1-ss(.006,.020,w)*ss(.006,.02,wx); c=mix(c,hx('#150b06'),gap*.9); wear=pn(n,1,24,14); c*=(1+wear*.10)[...,None]
    h=-gap*2.2-ss(.1,.5,fg)*.28-ring*.05; save('planks',c,h,1.6,.5+wear*.16+ss(.1,.4,fg)*.12-ring*.03,1024)
def wood(n=1024):
    gr=pn(n,1,70,21,1.,.13,1.2); fg=pn(n,16,400,22,1.,.04,.6); ring=.5+.5*np.sin(gr*30+fg*2.2); c=np.ones((n,n,3))*(.98-.20*ss(.2,.95,ring)-.30*ss(.12,.5,fg))[...,None]*np.array([1,.985,.96]); save('wood',c,-ss(.1,.5,fg)*.4-ring*.05,1.2,.5+fg*.1)
def paint(n=512): a=pn(n,2,30,31); b=pn(n,40,200,32,beta=.3); save('paint',np.ones((n,n,3))*(.97+a*.03)[...,None],b*.10+a*.2,.7,.5+a*.10)
def plaster(n=512): a=pn(n,1,12,33); b=pn(n,20,220,34,beta=.6); save('plaster',np.ones((n,n,3))*(.95+a*.05+b*.03)[...,None],b,.55,.5+a*.05)
def plastic(n=512):
    a=pn(n,1,10,35); s=np.zeros((n,n)); r=R(36)
    for i in range(150):
        x0,y0=r.rand(2)*n; L=r.uniform(20,260); an=r.normal(0,.22); t=np.arange(int(L)); s[(y0+np.sin(an)*t).astype(int)%n,(x0+np.cos(an)*t).astype(int)%n]=r.uniform(.2,1)
    save('plastic',np.ones((n,n,3))*(.96+a*.04+s*.05)[...,None],-s*.5+a*.2,.5,.42+a*.10+s*.35)
def plain(n=64): save('plain',np.ones((n,n,3))*.98,np.zeros((n,n)),0)
def card(n=1024,name='card'):
    a=pn(n,2,20,41); f=pn(n,30,420,42,.35,1.,.5); x,y=g(n); flute=np.sin(y*2*np.pi*64); c=hx('#b98a58')*(1+a*.05+f*.08)[...,None]; c=mix(c,hx('#8d6238'),ss(.25,.6,f)*.4); return c,f*.25+flute*.05,.5+a*.05,x,y
def road(n=1024):   # v runs across, u along; hand-drawn with a marker
    c,h,r,x,y=card(n); w=pn(n,1,5,43)*.006+pn(n,8,40,44)*.0022; ink=np.zeros((n,n)); 
    for v0,wd in((.075,.010),(.925,.010)): ink=np.maximum(ink,1-ss(wd*.8,wd*1.15,np.abs(y+w-v0)))
    dash=ss(.03,.04,x)*(1-ss(.55,.56,x)); ink2=(1-ss(.009,.0125,np.abs(y+np.roll(w,300,1)-.5)))*dash; st=.82+.18*pn(n,30,300,45,.1,1.,.4); c=mix(c,hx('#24303f'),ink*.88*st); c=mix(c,hx('#b8392a'),ink2*.85*st); ty=sum(np.exp(-((y+w*2-q)/.035)**2) for q in(.32,.43,.57,.68)); c=mix(c,hx('#4a3524'),np.clip(ty*(.16+.12*pn(n,2,40,46,1.,.3)),0,.4)); save('road',c,h,1.1,r); c,h,r,x,y=card(n); save('card',c,h,1.1,r)
def tape(n=256): x,y=g(n); a=pn(n,3,60,51,.2,1.,.4); cr=pn(n,16,120,52,1.,.12,.3); save('tape',np.ones((n,n,3))*(.93+a*.07+cr*.10)[...,None],cr,1.4,.5)
def fabric(n=512):
    x,y=g(n); k=48; wx=np.sin(x*2*np.pi*k); wy=np.sin(y*2*np.pi*k); ch=np.sign(np.sin(x*np.pi*2*k/2)*np.sin(y*np.pi*2*k/2)); h=np.where(ch>0,np.abs(wx),np.abs(wy)); a=pn(n,2,30,53); f=pn(n,60,250,54,beta=.2); save('fabric',np.ones((n,n,3))*(.80+h*.16+a*.06+f*.10)[...,None],h*.8+f*.6,1.6,.5)
def knit(n=512):
    x,y=g(n); k=16; u=(x*k)%1; v=y*k*1.5; d=np.abs(u-.5); s=(v+d*1.4)%1; st=np.sin(s*np.pi)**.6*np.sin(np.clip(np.abs(u-.5)*2,0,1)*np.pi)**.4; f=pn(n,40,250,55,beta=.2); save('knit',np.ones((n,n,3))*(.52+.44*st+f*.10)[...,None],st*1.6+f*.4,2.2,.5)
def rug(n=1024):
    x,y=g(n); f=pn(n,60,500,56,beta=.15); a=pn(n,1,8,57); w=pn(n,4,30,58)*.004; c=np.ones((n,n,3))*hx('#8e3527'); cr=hx('#d9c39c'); nv=hx('#22405a'); go=hx('#c98a35'); X=(x+w)*6; Y=(y+w)*6; ux,uy=X%1-.5,Y%1-.5; d=np.abs(ux)+np.abs(uy); c=mix(c,nv,(d<.46)); c=mix(c,cr,(d<.40)&(d>.34)); c=mix(c,hx('#a5402f'),(d<.30)); c=mix(c,go,(d<.17)); c=mix(c,nv,(d<.08)); e=np.minimum(np.abs(ux),np.abs(uy)); c=mix(c,cr,(d>.5)&(d<.56)&(e<.5)); t=.5+.5*np.sin(y*2*np.pi*120); c=c*(.80+.14*t+f*.22+a*.08)[...,None]; save('rug',c,t*.6+f*1.4,1.6,.5)
def stone(n=1024): a=pn(n,2,60,61,beta=1.2); b=pn(n,30,400,62,beta=.4); c=mix(hx('#8a847b'),hx('#5d5852'),ss(-.4,.5,a)); c=mix(c,hx('#b3aba0'),ss(.3,.7,b)*.5); save('stone',c,a*2+b*.6,1.5,.5+b*.1)
def brick(n=1024):
    x,y=g(n); ry=8; row=np.floor(y*ry).astype(int); X=x*4+(row%2)*.5; cx=np.floor(X).astype(int)%4; fx=X%1; fy=y*ry%1; dx=(.5-np.abs(fx-.5))*2; dy=(.5-np.abs(fy-.5)); m=ss(.05,.10,dx)*ss(.06,.12,dy); t=R(63).rand(64)[row*4+cx]; a=pn(n,3,80,64); b=pn(n,40,400,65,beta=.4); c=mix(hx('#7d3b2b'),hx('#a55a3f'),t); c=mix(c,hx('#4a2720'),ss(.1,.6,a)*.6)*(1+b*.15)[...,None]; c=mix(hx('#8c857b')*(1+b*.1)[...,None],c,m); save('brick',c,m*3+a*.6*m+b*.3,1.6,.5)
def tiles(name,n,k,ca,cb,grout,var=.06,bev=.02):
    x,y=g(n); X,Y=x*k,y*k; ix,iy=np.floor(X).astype(int),np.floor(Y).astype(int); fx,fy=X%1,Y%1; d=.5-np.maximum(np.abs(fx-.5),np.abs(fy-.5)); m=ss(bev*.5,bev,d); e=ss(bev,bev*3.,d); t=R(71).rand(256)[(iy*k+ix)%256]; a=pn(n,2,40,72); b=pn(n,40,300,73,beta=.4); vein=1-ss(.0,.035,np.abs(pn(n,1,24,74,beta=1.3))); c=np.where(((ix+iy)%2==0)[...,None],hx(ca),hx(cb))*(1+(t-.5)*var*2+a*.04)[...,None]; c=mix(c,c*.8,vein*.4); c=mix(hx(grout)*(1+b*.1)[...,None],c,m); save(name,c,m*1.5+e*1.2+a*.15,1.5,np.where(m>.5,.42+a*.08+t*.05,.95),1024 if n>1024 else None)
def quilt(n=1024):
    x,y=g(n); k=6; X,Y=x*k,y*k; ix,iy=np.floor(X).astype(int),np.floor(Y).astype(int); fx,fy=X%1,Y%1; pal=[hx(c) for c in('#b5382a','#28587f','#e3c27a','#3f7a5c','#e9e0cb','#7d4b6b','#d98a4a','#5d86a8')]; r=R(91); q=r.randint(0,8,(k,k)); q2=(q+r.randint(1,7,(k,k)))%8; t=r.randint(0,4,(k,k)); a=q[iy,ix]; b=q2[iy,ix]; m=t[iy,ix]; P=np.array(pal); u=fx*6%1; w=fy*6%1; pat=np.select([m==0,m==1,m==2],[(np.hypot(u-.5,w-.5)<.22),(np.abs((fx+fy)*5%1-.5)<.14),((np.floor(fx*6)+np.floor(fy*6))%2>0)],False); c=np.where(pat[...,None],P[b],P[a]); e=.5-np.maximum(np.abs(fx-.5),np.abs(fy-.5)); st=((np.abs(e-.05)<.008)&(((fx+fy)*40%1)<.55)); c=mix(c,hx('#f4eeda'),st*.9); f=pn(n,60,400,92,beta=.2); puff=ss(0,.22,e)**.6; c=c*(.72+.26*puff+f*.08)[...,None]; save('quilt',c,puff*7+f*.5-st*.6,1.4,.5)
def needle(n=1024):
    from PIL import ImageDraw
    k=2; i=Image.new('RGBA',(n*k,n*k//2),(38,70,48,0)); d=ImageDraw.Draw(i); r=R(81); W,H=n*k,n*k//2
    def twig(x0,y0,x1,y1,w,ln):
        L=np.hypot(x1-x0,y1-y0); d.line([(x0,y0),(x1,y1)],fill=(74,54,36,255),width=w); a=np.arctan2(y1-y0,x1-x0)
        for t in np.linspace(0,1,int(L/7)):
            for sg in(1,-1): q=a+sg*r.uniform(.55,.95); l=ln*r.uniform(.8,1.1)*(1-.35*t); g=r.uniform(.7,1.25); x,y=x0+(x1-x0)*t,y0+(y1-y0)*t; d.line([(x,y),(x+np.cos(q)*l,y+np.sin(q)*l)],fill=(int(40*g),int(82*g),int(52*g),255),width=5)
    for t in np.linspace(.12,.9,11):
        for sg in(1,-1): x=t*W; l=H*.46*(1-t*.62); twig(x,H/2,min(W-20,x+l*.75),H/2+sg*l*.86,7,60)
    twig(0,H/2,W-60,H/2,12,64); i=i.resize((n,n//2),Image.LANCZOS); i.save(O+'needle_a.webp',quality=85,method=6); Image.new('RGB',(16,16),(128,128,128)).save(O+'needle_n.webp'); print('TEX needle',os.path.getsize(O+'needle_a.webp')//1024)
if __name__=='__main__':
    import sys; W=sys.argv[1:]
    J=dict(needle=needle,quilt=quilt,planks=planks,wood=wood,paint=paint,plaster=plaster,plastic=plastic,plain=plain,road=road,tape=tape,fabric=fabric,knit=knit,rug=rug,stone=stone,brick=brick,check=lambda:tiles('check',2048,4,'#d9d3c3','#3d5a5e','#77736a'),hex=lambda:tiles('hex',1024,8,'#e3e6e4','#dfe3e1','#8c9490',.03,.03),wtile=lambda:tiles('wtile',1024,4,'#8fb5b0','#8ab1ac','#d8dcd8',.08,.02))
    for k,f in J.items():
        if not W or k in W: f()
