# The street that the rainbow road crosses: house fronts, iron street lamps, parked toy cars grown to full size, telegraph poles, the autumn tree.
# Needs bake/kit.py + bake/common.py and the textures asphalt, pavement, shingle (tex3.py). z=0 is the road; x runs across the street, y along it.
# Your house is on the left (front at x=-FX), the neighbour's on the right (front at x=+FX). A toy car is 4 units long, so a door is about 115 high.
import struct
from common import *
FX,RX=168,100           # house fronts, kerbs
M('siding','paint','#a9b4b8',.7,0,40,'#9aa5a8'); M('doorr','paint','#7c3a2c',.4,0,24); M('doorg','paint','#1f4a3a',.35,0,24); M('brickr','brick','#c08a80',.9,0,21,'#5e2c24',ns=1.4); M('brickd','brick','#a5937f',.9,0,21,'#5d4c3e'); M('brickb','brick','#8f7a86',.9,0,21,'#4d4048')
M('asphalt','asphalt','#ffffff',.42,0,120,'#2c2e33',surf='asphalt'); M('pave','pavement','#ffffff',.72,0,96,'#6d6c68',surf='tile'); M('kerb','stone','#b9b6ae',.75,0,40,'#85827a'); M('stoop','stone','#cfc8ba',.7,0,40,'#9a948a'); M('roof','shingle','#ffffff',.7,0,70,'#444d59')
M('castiron','paint','#15191a',.45,.3,24,'#15191a'); M('pole','wood','#5d4a3a',.95,0,30,'#4c3c2e',ns=2); M('wire','plain','#0c0d10',.6,0,16); M('porc','plain','#e8e4d8',.15,0,16); M('barkt','wood','#5a4636',1,0,16,'#4a392b',ns=2.2); M('creamf','paint','#e6d9ba',.55,0,24,'#d8c9a6'); M('roadp','paint','#b9b6a8',.8,0,24)
for k,c in dict(leafo='#c8641c',leafy='#d79a24',leafr='#a13a1c',leafb='#7a4a22').items(): M(k,'paint',c,.8,0,14)
for k,c in dict(sid0='#8c9a86',sid1='#b08a72',sid2='#7d8794',sid3='#c2b391').items(): M(k,'paint',c,.7,0,40,c)
def glass_(s): 
    lamp_emis(s,'winw','#ffa853',1.5,1.0); MATS['winw'].update(tex='roomin',tint='#ffffff',scale=58,emit=.85); lamp_emis(s,'winc','#ffce8a',1.2,.8); lamp_emis(s,'winb','#6f8fd8',.5,.32); lamp_emis(s,'lantern','#ffb45a',9,5); M('wdark','plain','#0b1220',.07,0,16,'#0d1420')
    m=emis('curtl','#d2702c',.7); m['k']='curtl'; MATS['curtl']=dict(tex='fabric',tint='#c8683a',rough=.95,metal=0,scale=14,avg='#c0561c',emit=.55); s.bm['curtl']=m; m=emis('blindl','#e8c98a',.7); m['k']='blindl'; MATS['blindl']=dict(tex='fabric',tint='#e8c98a',rough=.95,metal=0,scale=14,avg='#d8b878',emit=.5); s.bm['blindl']=m
# ---- walls with holes: every cell between the edges of the holes that is not itself a hole
def cells(y0,y1,z0,z1,holes):
    Y=sorted({y0,y1,*[v for h in holes for v in h[:2]]}); Z=sorted({z0,z1,*[v for h in holes for v in h[2:4]]}); Y=[v for v in Y if y0<=v<=y1]; Z=[v for v in Z if z0<=v<=z1]
    for a,b in zip(Z,Z[1:]):
        run=None
        for c,d in zip(Y,Y[1:]):
            m=((c+d)/2,(a+b)/2); hole=any(h[0]<m[0]<h[1] and h[2]<m[1]<h[3] for h in holes)
            if hole:
                if run: yield (*run,a,b); run=None
            else: run=(run[0],d) if run else (c,d)
        if run: yield (*run,a,b)
def wallx(s,xa,xb,y0,y1,z0,z1,holes,m,lm='near',col=None):
    for a,b,c,d in cells(y0,y1,z0,z1,holes): s.box(((xa+xb)/2,(a+b)/2,(c+d)/2),(abs(xb-xa),b-a,d-c),m,col,0,lm=lm)
def boards(s,x,sg,y0,y1,z0,z1,holes,m,lm='near',h=6.):     # weatherboards, each leaning out over the one below
    V_=[];F_=[]; n=int((z1-z0)/h); f=lambda y,z:any(q[0]-.01<y<q[1]+.01 and q[2]<z<q[3] for q in holes)
    for i in range(n):
        a=z0+i*h; E_=[y0]+sorted(v for q in holes if q[2]<a+h and q[3]>a for v in q[:2])+[y1]
        for u,v in zip(E_[::2],E_[1::2]):
            if v-u<.1: continue
            k=len(V_); V_+=[(x+sg*1.0,u,a),(x+sg*1.0,v,a),(x+sg*.12,v,a+h),(x+sg*.12,u,a+h),(x,u,a),(x,v,a)]; q=[(k,k+1,k+2,k+3),(k+4,k+5,k+1,k)]; F_+=q if sg>0 else [t[::-1] for t in q]
    s.add(mesh('brd',V_,F_,None,False),m,None,lm)
def frame_(s,sg,y0,y1,z0,z1,m,w=3.2,d=2.2,sill=5,lm='near',x=FX):
    X=sg*x; o=lambda t:X-sg*t
    for y in(y0-w/2,y1+w/2): s.box((o(d/2-.3),y,(z0+z1)/2),(d,w,z1-z0+2*w),m,None,.25,lm=lm)
    s.box((o(d/2),(y0+y1)/2,z1+w/2+.6),(d+1.2,y1-y0+2*w+2,w+1.2),m,None,.25,lm=lm); s.box((o(sill/2-.3),(y0+y1)/2,z0-1.4),(sill,y1-y0+2*w+3,2.8),m,None,.3,lm=lm)
def window_(s,sg,y0,y1,z0,z1,m,kind='dark',nx=2,nz=2,lm='near',x=FX,deep=3.4,w=3.2,sill=5):
    """a window in a front that faces the street: kind = dark, lit, curtain, blind, tv or open"""
    X=sg*(x+deep); c=(y0+y1)/2; frame_(s,sg,y0,y1,z0,z1,m,w,2.2,sill,lm,x)
    for y in(y0-.3,y1+.3): s.box((sg*(x+deep/2),y,(z0+z1)/2),(deep,.8,z1-z0),m,None,0,lm=lm)
    for z in(z0-.3,z1+.3): s.box((sg*(x+deep/2),c,z),(deep,y1-y0,.8),m,None,0,lm=lm)
    if kind!='open':
        g=dict(dark='wdark',lit='winw',curtain='winw',blind='blindl',tv='winb').get(kind); s.box((X,c,(z0+z1)/2),(.4,y1-y0,z1-z0),g,None,0,lm='near' if g=='wdark' else 'none')
        if kind=='curtain': [s.box((X-sg*.4,a,(z0+z1)/2),(.3,(y1-y0)*.24,z1-z0),'curtl',None,0,lm='none') for a in(y0+(y1-y0)*.12,y1-(y1-y0)*.12)]
        if kind=='blind': s.box((X-sg*.5,c,z0+(z1-z0)*.12),(.3,y1-y0,(z1-z0)*.24),'winw',None,0,lm='none')
        for i in range(1,nx): s.box((X-sg*.9,y0+(y1-y0)*i/nx,(z0+z1)/2),(1.2,1.3,z1-z0),m,None,0,lm=lm)
        for i in range(1,nz): s.box((X-sg*.9,c,z0+(z1-z0)*i/nz),(1.2+.8*(i*2==nz),y1-y0,1.3+1.0*(i*2==nz)),m,None,0,lm=lm)
def door_(s,sg,y,z0,w,h,m,fm,no=None,steps=2,lm='near',x=FX,slot=True):
    A=s.ART; c=lambda t:sg*(x-t)
    s.box((sg*(x+2.2),y,z0+h/2),(1.6,w,h),m,None,.2,lm=lm)
    for a,b,cc,d in((-.25,.26,.36,.40),(.25,.26,.36,.40),(-.25,.72,.36,.34),(.25,.72,.36,.34)): s.box((sg*(x+1.2),y+a*w,z0+b*h),(.8,cc*w,d*h),m,None,.35,lm=lm)
    for q in(1,-1): s.box((c(.2),y+q*(w/2+2.4),z0+h/2+4),(4.4,4.8,h+8),fm,None,.4,lm=lm)
    s.box((c(.8),y,z0+h+15),(6.4,w+14,3.4),fm,None,.5,lm=lm); s.box((c(-1),y,z0+h+6.6),(2.4,w+2,13),'winc',None,0,lm='none'); [s.box((c(.4),y+q*w/3,z0+h+6.6),(1.2,1.2,13),fm,None,0,lm=lm) for q in(-1,0,1)]
    if slot: s.box((sg*(x+.9),y,z0+h*.49),(.9,w*.32,2.6),'brass',None,.25,lm=lm)
    s.cyl((sg*(x+.2),y-w*.39*sg,z0+h*.48),1.5,1.6,'brass','X',None,18,.3,lm=lm)
    if no: s.artbox((sg*(x+.8),y,z0+h*.62),(.4,6.4,6.4),{'-x' if sg>0 else '+x':A[no]},m,None,(0,0,0),0,gloss='art3')
    for i in range(steps): s.box((c(5+i*5.0+(i+1)*0),y,z0-(i+.5)*z0/steps),(12+i*10.,w+16+i*9,z0/steps),'stoop',None,.5,lm=lm)
def roofx(s,sg,y0,y1,z,rise=78,deep=84,over=9,lm='far',chim=True,pots=3,r=None,m='roof',cm='brickd'):
    xa,xb=sg*(FX-over),sg*(FX+deep); zz=z-over*rise/deep
    P=[(xa,y0,zz),(xa,y1,zz),(xb,y1,z+rise),(xb,y0,z+rise)]; o=mesh('rf',P,[(0,1,2,3) if sg<0 else (3,2,1,0)],None,False); s.add(o,m,None,lm); s.box((sg*(FX-over/2-.4),(y0+y1)/2,zz-1.6),(over+3,y1-y0,3.6),'white',None,.4,lm=lm); s.cyl((xa-sg*1.6,(y0+y1)/2,zz-.2),2.2,y1-y0,'castiron','Y',None,12,0,lm=lm); s.box((xb,(y0+y1)/2,z+rise),(3,y1-y0,3),'terra' if 'terra' in MATS else 'kerb',None,.6,lm=lm)
    if chim:
        y=y0+(y1-y0)*(.86 if r is None else r); s.box((sg*(FX+deep*.72),y,z+rise*.72+20),(20,34,64),cm,None,.4,lm=lm); s.box((sg*(FX+deep*.72),y,z+rise*.72+53),(24,38,4),'stoop',None,.5,lm=lm); [s.cyl((sg*(FX+deep*.72),y+(q-(pots-1)/2)*10,z+rise*.72+61),3.4,13,'kerb','Z',None,14,.3,2.8,lm=lm) for q in range(pots)]
# ---- the street itself
def road(s,near=128,far=800,slab=None):
    X=lambda x0,x1,y0,y1,z,m,lm,nx,ny:(lambda G:s.sheet(G[0],G[1],G[0]*0+z,m,'asphalt' if lm=='floor' else None,lm))(np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny),indexing='ij'))
    for a,b,lm in((-near,near,'floor'),(near,far,'far'),(-far,-near,'far')):
        X(-RX,RX,a,b,0,'asphalt',lm,14,14 if lm=='floor' else 24); n=2
        for sg in(1,-1):
            X(*sorted((sg*(RX+6),sg*(FX+4))),a,b,6,'pave',lm,6,14 if lm=='floor' else 24); L=32; k=int((b-a)/L)
            for i in range(k): s.box((sg*(RX+3),a+(i+.5)*L,2.7),(6,L-.5,7),'kerb',None,.6,lm='near' if lm=='floor' else 'far')
    for y in range(-780,790,60): s.box((0,y,.05),(3.2,30,.14),'roadp',None,0,lm='share' if abs(y)<112 else 'far')
    for (x,y) in((-38,-22),(30,232),(-30,-260)): s.cyl((x,y,.12),12,.5,'castiron','Z',None,36,.1,lm='near' if abs(y)<128 else 'far'); [s.box((x+q*4-10,y,.45),(1.5,17-abs(q-2.5)*3,.3),'iron',None,0,lm='near' if abs(y)<128 else 'far') for q in range(6)]
    for sg,y in((1,16),(-1,-4),(1,-330),(-1,300)): [s.box((sg*(RX-5),y+q*2.4-8,.15),(8,1.1,.5),'castiron',None,0,lm='near' if abs(y)<128 else 'far') for q in range(8)]
def lamppost(s,x,y,z1=139,lit=True,e=150000,lm='near',arm=True,k=1.):
    """an old iron lamp with a four-sided lantern; z1 = where the lantern starts, k = how wide it is"""
    s.lathe((x,y,0),[(10,6),(10,9),(8.4,11),(8,24),(6.4,27),(5,30),(5,36),(3.8,39),(3.2,44)],'castiron',None,24,lm); n=24 if lm=='near' else 7; a=np.linspace(0,2*np.pi,n*2,endpoint=False); P=np.array([[((2.9-.6*t)*(1+.09*(-1)**i)*math.cos(q)+x,(2.9-.6*t)*(1+.09*(-1)**i)*math.sin(q)+y,42+(z1-50)*t) for i,q in enumerate(a)] for t in np.linspace(0,1,3)]); v,f=grid(P,True); s.add(mesh('sh',v,f,None,False),'castiron',None,lm)
    [s.lathe((x,y,z),[(2.6,-2),(4.2,-1),(4.4,0),(4.2,1),(2.6,2)],'castiron',None,20,lm) for z in(66,z1-24,z1-8)]
    if arm: s.cyl((x,y,z1-17),.9,34,'castiron','Y',None,12,.2,lm=lm); [s.lathe((x,y+q*17,z1-17),[(0,-1.7),(1.7,0),(0,1.7)],'castiron',None,12,lm) for q in(1,-1)]
    b,t,h=5.6*k,8.6*k,17; cr=lambda k,z:[(x+k*q,y+k*w,z) for q,w in((-1,-1),(1,-1),(1,1),(-1,1))]; B,Tt=cr(b,z1),cr(t,z1+h)
    for i in range(4): s.tube([B[i],Tt[i]],.55,'castiron',lm=lm); s.tube([B[i],B[(i+1)%4]],.6,'castiron',lm=lm); s.tube([Tt[i],Tt[(i+1)%4]],.75,'castiron',lm=lm); s.tube([(x,y,z1-5),B[i]],.5,'castiron',lm=lm)
    P=np.array([cr(t+1.6,z1+h),cr(t*.42,z1+h+7.5),cr(t*.42,z1+h+9.5),cr(.6,z1+h+13)]); v,f=grid(P,True); s.add(mesh('cap',v,f,None,False),'castiron',None,lm); s.lathe((x,y,z1+h+14),[(0,-2),(1.6,0),(.5,1.8),(0,4)],'castiron',None,14,lm)
    if lit:
        v=[*cr(b-.7,z1+.4),*cr(t-.8,z1+h-.4)]; s.add(mesh('gl',v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,False),'lantern',None,'none').visible_shadow=False; s.glow((x,y,z1+h*.5),'#ffb45a',15 if k==1 else 8,.95 if k==1 else .3,'fire'); light('POINT',(x,y,z1+h*.5),e,(1.,.66,.30),5)
# ---- parked cars: the game's own toys, grown up
PAINT_=dict(captain=('#c22f22','#f0e6d0'),biscuit=('#6db59a','#f2ead6'),midnight=('#1a2a5c','#d9a63a'),picnic=('#35694a','#b98046'),dozer=('#e6a823','#1a1a1c'),sundae=('#f7ead6','#f093ac'),zip=('#e9ecec','#1799a5'),nickel=('#b9c1c8','#f3f0e6'))
CMT=dict(blk=('#0b0c0d',.55,0),rub=('#141414',.85,0),trim=('#17191b',.42,0),chr=('#d8d8d8',.12,1),refl=('#cfd4d6',.18,1),disc=('#8a8a8a',.3,1),cage=('#c8ccce',.4,.4),rim=('#e8e8ea',.26,.35),tyre=('#17171a',.82,0),amb=('#d06008',.15,0),glass=('#0a0c0e',.06,0),lens=('#e9eef0',.08,0),red=('#7a0508',.12,0),plate=('#e6e2d4',.5,0),brass=('#d9a63a',.22,1),c_wicker=('#b07a3c',.8,0),c_red=('#c5392b',.35,0),c_blue=('#2f6d9c',.35,0),c_cone=('#d99a4a',.7,0),c_ice0=('#f6e6d6',.45,0),c_ice1=('#e86f8c',.45,0),c_aw0=('#e86f8c',.5,0),c_aw1=('#f6efe2',.5,0),c_sign=('#f3e3a4',.4,0))
for k,(c,ro,me) in CMT.items(): M('v_'+k,'plain',c,ro,me,16,c)
for k,(a,b) in PAINT_.items(): M('p1_'+k,'plain',a,.24,0,16,a); M('p2_'+k,'plain',b,.28,0,16,b)
_CJ=None
def parked(s,kind,x,y,rz,k=44.,lm='near',keep=.5,z=0,col=True):
    """a toy car as a real one; rz = where its nose points; keep = share of its triangles"""
    global _CJ; DP='/home/user/race/game/public/data/'
    if _CJ is None: _CJ=(json.load(open(DP+'cars.json')),open(DP+'cars.bin','rb').read())
    J,B=_CJ[0][kind],_CJ[1]; R_=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(k,4)
    def part(L,base,off=(0,0,0)):
        for g in L:
            o=base+g['o']; P=np.frombuffer(B,'<i2',g['v']*4,o).reshape(-1,4)[:,:3]/8000.+np.array(off); xo=o+g['v']*12; X=np.frombuffer(B,'<u4' if g['v']>65535 else '<u2',g['i'],xo).reshape(-1,3); nm=re_(g['m'])
            P=np.stack([P[:,0],-P[:,2],P[:,1]],1); u,inv=np.unique(np.round(P*4000).astype(int),axis=0,return_inverse=True); inv=inv.reshape(-1); T_=inv[X]; T_=T_[(T_[:,0]!=T_[:,1])&(T_[:,1]!=T_[:,2])&(T_[:,0]!=T_[:,2])]; me=mesh('pc',u/4000.,T_,None,True); 
            if nm=='disc': continue
            if len(T_)>(900 if lm=='near' else 60) and keep<1: d=me.modifiers.new('d','DECIMATE'); d.ratio=keep; apply(me)
            me.data.shade_smooth_by_angle(angle=.6) if hasattr(me.data,'shade_smooth_by_angle') else None; me.matrix_world=R_; bpy.context.view_layer.update()
            if nm.startswith('paint_'):
                me.data.materials.append(s.mat('p1_'+kind)); me.data.materials.append(s.mat('p2_'+kind))
                for f in me.data.polygons:
                    c,n=f.center,f.normal; side=abs(n.y)>.6
                    f.material_index=int(dict(biscuit=c.z<.645,dozer=side and .30<c.z<.44,picnic=side and .38<c.z<.74 and -1.75<c.x<1.5,captain=abs(c.y)<.30 and abs(c.y)>.1 and not side,sundae=c.z>.72,nickel=side and .5<c.z<.66,zip=side and c.z<.42,midnight=False).get(kind,False))
                s.o.append(dict(o=me,m='*',col=None,lm=lm,cm=None))
            else: s.add(me,'v_'+nm,None,lm)
    part(J['body'],J['o'])
    for h in J['hubs']:
        hb=(h[0],h[1],h[2]); part(J['wheel'],J['wo'],hb) if h[2]>0 else flipw(s,part,J,hb)
def flipw(s,part,J,h): part(J['wheel'],J['wo'],h)
def re_(m): import re; m=re.sub(r'\.\d+$','',m); return m if m.startswith('paint_') or m.startswith('c_') else re.sub(r'\d+$','',m)
# ---- wires, tree, leaves
def telegraph(s,x,y,h,arms=((-3.5,34),),lm='near',ax='y'):
    s.cyl((x,y,(h-2)/2),4.0,h-2,'pole','Z',None,18,.3,3.0,lm); s.cyl((x,y,7),6,3,'kerb','Z',None,18,.6,lm=lm)
    for dz,L in arms:
        s.box((x,y,h+dz),(3.0,L,3.0) if ax=='y' else (L,3.0,3.0),'pole',None,.3,lm=lm)
        for q in(-1,1): s.tube([(x,y,h+dz-13),((x,y+q*L*.32,h+dz-1.4) if ax=='y' else (x+q*L*.32,y,h+dz-1.4))],.6,'castiron',lm=lm)
    for i in range(7): s.cyl((x+(-1)**i*4.4,y,40+i*11),.5,5,'castiron','X',None,8,0,lm=lm)
def insulator(s,x,y,z,lm='near'): s.lathe((x,y,z),[(.5,0),(.5,1),(1.5,1.2),(1.7,2),(1.1,2.6),(1.5,3.0),(1.5,3.8),(.8,4.4),(0,4.5)],'porc',None,14,lm)
def sag(a,b,d,n=26): return [tuple(np.array(a)*(1-t)+np.array(b)*t-np.array((0,0,4*d*t*(1-t)))) for t in np.linspace(0,1,n)]
def tree(s,tx,ty,h=230,R=62,n=3600,seed=3,lm='far',ax=1):
    q=np.random.RandomState(seed); a=np.linspace(0,2*np.pi,48,endpoint=False); P=np.array([[(tx+(9+8*math.exp(-z/8)*(1+.5*math.cos(5*t))+.8*math.sin(9*t+z*.05)-z*.03)*math.cos(t),ty+(9+8*math.exp(-z/8)*(1+.5*math.cos(5*t))+.8*math.sin(9*t+z*.05)-z*.03)*math.sin(t),6+z) for t in a] for z in np.r_[np.linspace(0,20,10),np.linspace(26,h*.62,14)]]); v,f=grid(P,True); s.add(mesh('trunk',v,f,None,True),'barkt',None,'near'); E_=[]
    for i in range(9):
        w=i*2.4+.3; z=h*(.40+.026*i); L=R*q.uniform(.75,1.); p=[(tx+L*u*math.cos(w+.3*u),ty+L*u*math.sin(w+.3*u),z+(h*.30)*u**.8) for u in np.linspace(0,1,7)]; [s.tube([p[j],p[j+1]],4.6*(1-j/7.2),'barkt',lm=lm) for j in range(6)]; E_+=p[2:]
    E_.append((tx,ty,h*.92))
    for k,m in enumerate(('leafo','leafy','leafr')):
        V_=[];F_=[]
        for _ in range(n//3):
            c=np.array(E_[q.randint(len(E_))])+q.normal(0,1,3)*np.array((15,15,12)); 
            if c[0]<-FX+4 and c[2]<300: c[0]=-FX+4+q.uniform(0,8)
            e=Euler((q.uniform(-.9,.9),q.uniform(-.9,.9),q.uniform(0,6.28))).to_matrix(); g=q.uniform(2.6,4.6); i=len(V_); V_+=[tuple(Vector(c)+e@Vector(p)*g) for p in((-1.2,0,0),(-.2,-.8,.15),(1.3,0,-.1),(-.2,.8,.15))]; F_+=[(i,i+1,i+2),(i,i+2,i+3)]
        s.add(mesh('lv',V_,F_,None,False),m,None,lm)
def fallen(s,n=1500,seed=9,y0=-126,y1=126,big=(1.6,3.0)):      # leaves that have come down; most lie along the kerbs and under the tree
    q=np.random.RandomState(seed)
    for m,k in(('leafo',.4),('leafy',.28),('leafb',.32)):
        V_=[];F_=[]
        for _ in range(int(n*k)):
            w=q.rand(); x=q.uniform(-FX+3,FX-3) if w<.4 else q.choice((-1,1))*(RX-abs(q.normal(0,7))) if w<.75 else q.choice((-1,1))*(FX-3-abs(q.normal(0,8))); y=q.uniform(y0,y1) if q.rand()<.6 else y1-abs(q.normal(0,60)); 
            if y<y0 or abs(abs(x)-RX-3)<5: continue
            z=.18 if abs(x)<RX else 6.18; e=Euler((q.uniform(-.25,.25),q.uniform(-.25,.25),q.uniform(0,6.28))).to_matrix(); g=q.uniform(*big); i=len(V_); V_+=[tuple(Vector((x,y,z+g*.18))+e@Vector(p)*g) for p in((-1.2,0,0),(-.5,-.62,.05),(.5,-.5,0),(1.3,0,.1),(.5,.5,0),(-.5,.62,.05))]; F_+=[(i,i+1,i+2,i+3),(i,i+3,i+4,i+5)]
        s.add(mesh('fl',V_,F_,None,False),m,None,'share')
def terrace(s,sg,k,r,full=True):      # one of the other houses: a front of 256, k houses up or down the street
    y0=k*256-128; y1=y0+256; lm='far'; brick=sg>0; m=r.choice(('brickd','brickb','brickr')) if brick else r.choice(('sid0','sid1','sid2','sid3')); fm='creamf' if brick else 'white'; top=262+r.uniform(-14,18); c=y0+128; dy=r.choice((-1,1))*r.uniform(20,60) if brick else r.uniform(-14,14)
    kinds=lambda:r.choice(('dark','dark','dark','curtain','blind','lit','tv','dark','dark')); H=[]
    for (a,z0,w,h) in [(-82,44 if not brick else 58,52,62),(82,44 if not brick else 58,52,62),(-74,170,50,64),(74,170,50,64)]+([(0,170,34,64)]): H.append((c+a-w/2,c+a+w/2,z0,z0+h))
    dw=34; dz=10 if not brick else 26; hd=(c-dw/2,c+dw/2,dz,dz+104)
    wallx(s,sg*FX,sg*(FX+6),y0,y1,0,top,H+[hd],m,lm)
    if not brick: boards(s,sg*FX,-sg,y0+3,y1-3,12,top-6,[(h[0]-3,h[1]+3,h[2]-3,h[3]+4) for h in H]+[(hd[0]-8,hd[1]+8,0,hd[3]+18)],m,lm); [s.box((sg*(FX-.6),y,top/2),(2.2,6,top),'white',None,.2,lm=lm) for y in(y0+3,y1-3)]
    else: s.box((sg*(FX-1.4),c,top-3),(5,256,8),'stoop',None,.6,lm=lm); s.box((sg*(FX-.8),c,152),(2.6,256,5),'stoop',None,.5,lm=lm); [s.box((sg*(FX-.4),(h[0]+h[1])/2,h[3]+7),(1.8,h[1]-h[0]+12,8),'stoop',None,.3,lm=lm) for h in H]
    for h in H: window_(s,sg,*h,fm,kinds() if full else r.choice(('dark','dark','lit','blind')),2,2,lm)
    door_(s,sg,c,dz,dw,104,r.choice(('doorg','doorr','blue','black','sid2')),fm,None,2 if not brick else 4,lm,slot=False); roofx(s,sg,y0,y1,top,rise=r.uniform(62,86),lm=lm,r=r.choice((.1,.9)),cm='brickd')
