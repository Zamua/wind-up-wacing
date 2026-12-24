# Who lives in the storm drain: the crocodile (a pool toy, blown up), the teddy with one eye, a sock, a chess knight, a rubber duck, and the rat. Made like the animals of the street (beasts.py), moved by src/open/croc.js, teddy.js and under/folk.js.
# python3 drainfolk.py [name ...] writes public/data/under_<name>.bin and .json. Looks along +x, z is up, right is -y.
import sys, math, numpy as np
from beasts import Beast, ell, cap, rbx, rgb, eul
from scipy.spatial import cKDTree
A=lambda *a:np.array(a,float)
def cone(s,c,d,r,L,col,bone,rough=.3,n=8,flat=1.):
    d=np.array(d,float); d/=np.linalg.norm(d); u=np.cross(d,(0,1.,0)); u/=np.linalg.norm(u)+1e-9; w=np.cross(d,u); a=np.linspace(0,2*np.pi,n,endpoint=False); V=[]; N=[]; T=[]
    for i,t in enumerate(a):
        t2=a[(i+1)%n]; p,q=[np.array(c)+(u*math.cos(x)+w*math.sin(x)*flat)*r for x in(t,t2)]; tip=np.array(c)+d*L; k=np.cross(q-p,tip-p); k/=np.linalg.norm(k)+1e-9; k=k if k@(p-np.array(c))>0 else -k; j=len(V); V+=[p,q,tip]; N+=[k]*3; T.append((j,j+1,j+2) if np.cross(q-p,tip-p)@k>0 else (j,j+2,j+1))
    W=np.zeros((len(V),len(s.B))); W[:,s.at[bone]]=1; s.put(np.array(V),np.array(N),rgb(col),rough,W,T)
def dome(s,c,r,col,bone,rough=.2,cut=.5,nu=18,nv=7):     # the upper part of a ball, to close an eye with
    U,Vv=np.meshgrid(np.linspace(0,2*np.pi,nu+1),np.linspace(0,np.pi*cut,nv+1),indexing='ij'); n=np.stack([np.sin(Vv)*np.cos(U),np.sin(Vv)*np.sin(U),np.cos(Vv)],-1).reshape(-1,3); t=[]; q=nv+1
    for i in range(nu):
        for j in range(nv): a=i*q+j; t+=[(a,a+1,a+q),(a+1,a+q+1,a+q)]
    W=np.zeros((len(n),len(s.B))); W[:,s.at[bone]]=1; s.put(n*r+np.array(c),n,rgb(col),rough,W,t)
def tint(s,f):      # paint what has just been grown: f(points, normals, colours) gives new colours
    s.C[-1]=np.clip(f(s.V[-1],s.N[-1],np.array(s.C[-1])),0,1)
def lathe(s,c,prof,col,bone,rough=.4,n=28):
    a=np.linspace(0,2*np.pi,n+1); P=np.array(prof,float); d=np.gradient(P,axis=0); V=[]; N=[]
    for t in a:
        for (r,z),(dr,dz) in zip(P,d): V.append(np.array(c)+A(r*math.cos(t),r*math.sin(t),z)); k=A(dz*math.cos(t),dz*math.sin(t),-dr); N.append(k/(np.linalg.norm(k)+1e-9))
    m=len(P); T=[]; [T.extend([(i*m+j,(i+1)*m+j,i*m+j+1),((i+1)*m+j,(i+1)*m+j+1,i*m+j+1)]) for i in range(n) for j in range(m-1)]; W=np.zeros((len(V),len(s.B))); W[:,s.at[bone]]=1; s.put(np.array(V),np.array(N),rgb(col),rough,W,T)
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
# ---------------------------------------------------------------- the crocodile. 71 long, blown up, once bright green
def croc():
    s=Beast('under_croc'); G,GD,Y='#3f8f34','#1f5a26','#d8cf6a'
    for n,p in(('body',(-2,0,5.2)),('chest',(9,0,5.4)),('head',(14,0,6.6)),('jaw',(14.5,0,5.2)),('t0',(-15,0,5)),('t1',(-24,0,4.3)),('t2',(-31.5,0,3.7))): s.bone(n,p)
    for sg,n in((1,'L'),(-1,'R')): s.bone('eye'+n,(17.6,sg*3.15,11.0)); s.bone('lid'+n,(17.6,sg*3.15,11.0)); s.bone('f'+n,(8.5,sg*6,3.8)); s.bone('b'+n,(-10,sg*6,3.8))
    P=[(ell((-3,0,5.2),(15.5,7.6,5.1)),G,'body'),(ell((8.5,0,5.4),(10.5,6.7,4.9)),G,'chest'),(ell((17.6,0,7.6),(7.2,5.6,3.7)),G,'head'),(ell((26,0,7.4),(9.0,4.2,2.15)),G,'head'),(ell((32.4,0,7.7),(2.9,3.5,2.0)),G,'head')]
    P+=[(cap((-12,0,5),(-23,0,4.4),5.0,3.5),G,'t0'),(cap((-23,0,4.4),(-31,0,3.8),3.5,2.1),G,'t1'),(cap((-31,0,3.8),(-37.5,0,3.5),2.1,.8),G,'t2')]
    for sg,n in((1,'L'),(-1,'R')):
        P+=[(ell((17.4,sg*3.15,10.2),(2.7,2.3,2.2)),G,'head',.7),(ell((33.3,sg*1.55,9.2),(1.25,1.0,.95)),G,'head',.5)]
        for x,b,k in((9.5,'f',1),(-9,'b',-1)): P+=[(cap((x,sg*5.6,4.0),(x+k*1.5,sg*10.2,2.6),2.2,1.9),G,b+n,.8),(ell((x+k*2.6,sg*11.4,2.1),(2.9,2.3,1.7)),G,b+n,.7)]+[(ell((x+k*2.6+q*1.7,sg*13.4,1.7),(1.0,1.5,1.1)),G,b+n,.35) for q in(-1,0,1)]
    for i,x in enumerate(np.arange(10,-30,-3.6)):       # two rows of soft points along the back, one at the tail
        w=2.3 if x>-14 else 0; top=9.6 if x>-10 else np.interp(x,[-30,-23,-15,-10],[5.7,7.6,9.6,9.9])
        for sg in((1,-1) if w else (1,)): P.append((ell((x,sg*w,top+.35),(1.35,.62,1.25)),GD,'chest' if x>4 else 'body' if x>-13 else 't0' if x>-23 else 't1',.35))
    P+=[(ell((20,0,4.4),(14.5,4.6,1.55)),None,None,.8,'cut')]
    s.grow(P,.56,1.5,.20,2,2.2,.25)
    def print_(V,N,C):      # what is printed on the vinyl: a pale belly, scales, spots, a seam, and years of sun
        o=C.copy(); q=np.sin(V[:,0]*1.25+np.where(np.round(V[:,1]/2.3)%2>0,1.57,0))*np.cos(V[:,1]*1.36); up=sst(.15,.75,N[:,2])*(V[:,0]<17); o=o*(1-.0*q[:,None])+0; k=(sst(.42,.62,q)*up)[:,None]; o=o*(1-k)+rgb(GD)*k
        b=sst(.05,-.35,N[:,2])[:,None]*(1-sst(5.4,6.4,V[:,2]))[:,None]; o=o*(1-b)+rgb(Y)*b; m=((np.abs(V[:,1])<4.6)&(V[:,0]>14.6)&(V[:,2]<6.6)&(N[:,2]<.1))[:,None]; o=np.where(m,rgb('#a93a3c'),o); h=np.sin(V[:,0]*.31+1)*np.sin(V[:,1]*.5+V[:,0]*.13); o=o*(1+.10*h[:,None]); e=(sst(.22,.0,np.abs(V[:,2]-np.interp(V[:,0],[-38,-24,-10,34],[3.5,4.4,5.2,5.6])))*(np.abs(N[:,2])<.5)*(V[:,0]<15))[:,None]; return o*(1-.35*e)
    tint(s,print_)
    J=[(ell((22.5,0,3.5),(11.2,4.1,1.35)),G,'jaw'),(ell((15.5,0,3.9),(4.5,4.8,2.0)),G,'jaw')]; s.grow(J+[(ell((24,0,5.3),(10.5,3.2,1.0)),None,None,.5,'cut')],.5,.9,.20,2,1.5,.25); tint(s,lambda V,N,C:np.where(((N[:,2]>.35)&(np.abs(V[:,1])<3.3)&(V[:,2]>3.2))[:,None],rgb('#b8484a'),np.where((N[:,2]<-.1)[:,None],rgb(Y),C)))
    s.grow([(ell((22,0,4.6),(7.5,2.1,.6)),'#d8686a','jaw')],.4,.3,.25,1)
    for sg in(1,-1):        # teeth, soft and white
        for i,x in enumerate(np.linspace(18.4,33,9)): w=np.interp(x,[17,26,31,33.6],[4.5,3.9,3.4,2.4]); cone(s,(x,sg*w,6.05),(0,sg*.10,-1),.78,1.55,'#f4f0e2','head',.25)
        for i,x in enumerate(np.linspace(19.2,31.6,8)): w=np.interp(x,[17,26,30,33],[4.0,3.6,3.0,2.0]); cone(s,(x,sg*w,4.35),(0,sg*.05,1),.62,1.2,'#f4f0e2','jaw',.25)
    for sg,n in((1,'L'),(-1,'R')):
        c=A(17.6,sg*3.15,11.0); s.ball(c,2.02,'#fbf6e4','eye'+n,.08,3,(1,1,1),20,14); d=A(.90,sg*.20,.30); d/=np.linalg.norm(d); s.ball(c+d*1.15,1.10,'#0b0908','eye'+n,.05,2,(1,1,1),16,12); s.ball(c+d*1.98+A(0,sg*.35,.42),.27,'#ffffff','eye'+n,.05,0,(1,1,1),10,8); dome(s,c,2.22,'#357c2d','lid'+n,.2)
        s.grow([(cap((x0,sg*5.2,z0),(x1,sg*y1,z1),.42),'#e8e4d2','chest',.2) for x0,z0,x1,y1,z1 in((12.2,8.6,11.6,6.4,10.6),(8.2,8.8,8.8,6.6,10.7),(11.6,10.6,8.8,6.5,10.7))],.26,.25,.3,1)     # what children hold on to
    lathe(s,(-6.2,3.6,9.35),[(0,.9),(.55,.85),(.62,.45),(1.05,.4),(1.1,0),(0,-.1)][::-1],'#efeadb','body',.3,16)      # the valve
    for c,rz in(((3.5,-4.4,9.05),.4),((-15.8,3.0,8.7),-.3)): s.grow([(rbx(c,(1.5,1.2,.12),.1,(.55 if c[1]<0 else -.62,.10,rz)),'#d86a34','chest' if c[0]>0 else 't0',.05)],.2,.1,.5,1)     # patches: somebody has mended it before
    s.write()
# ---------------------------------------------------------------- the teddy. 17 tall when it stands
def teddy():
    s=Beast('under_teddy'); B,L,DK='#b27a3e','#d9b07a','#7c4f26'; hip,chest,head=A(0,0,5.2),A(.1,0,8.2),A(.3,0,12.6)
    s.bone('hip',hip); s.bone('chest',chest); s.bone('head',head); s.bone('lid',head+A(2.75,-1.35,.75))
    for sg,n in((1,'L'),(-1,'R')): s.bone('ear'+n,head+A(-.2,sg*2.3,2.2)); s.bone('arm'+n,(.2,sg*2.5,9.4)); s.bone('fore'+n,(.6,sg*4.2,7.6)); s.bone('leg'+n,(.2,sg*1.6,4.2)); s.bone('foot'+n,(.5,sg*1.9,1.4))
    P=[(ell(hip,(3.2,3.3,3.0)),B,'hip'),(ell((.15,0,7.4),(2.9,2.9,2.9)),B,None),(ell(chest,(2.6,2.6,2.3)),B,'chest'),(ell((1.3,0,6.2),(2.35,2.35,2.9)),L,'hip'),(ell(head,(3.0,3.15,2.8)),B,'head'),(ell(head+A(2.4,0,-.75),(1.6,1.55,1.2)),L,'head',.4)]
    for sg,n in((1,'L'),(-1,'R')):
        e=head+A(-.3,sg*2.35,2.35); P+=[(ell(e,(.75,1.3,1.35)),B,'ear'+n,.3),(ell(e+A(.42,0,0),(.55,.8,.85)),L,'ear'+n,.15)]
        P+=[(cap((.2,sg*2.3,9.5),(.6,sg*4.2,7.6),1.15,1.05),B,'arm'+n,.6),(cap((.6,sg*4.2,7.6),(1.3,sg*5.2,5.7),1.05,1.05),B,'fore'+n,.4),(ell((1.55,sg*5.35,5.2),(1.0,.95,.95)),L,'fore'+n,.3),(cap((.2,sg*1.6,4.4),(.5,sg*1.9,1.6),1.55,1.3),B,'leg'+n,.7),(ell((1.1,sg*1.95,1.05),(2.0,1.25,1.05)),B,'foot'+n,.4),(ell((2.6,sg*1.95,1.2),(.6,.95,.85)),L,'foot'+n,.15)]
    g=s.grow(P,.27,.7,.95); v,t,N,C,W=g; tree=cKDTree(v); q=np.random.RandomState(2)
    def comb(X,Nn): return np.c_[-.2*np.ones(len(X)),.25*np.sign(X[:,1]),-1*np.ones(len(X))]
    def length(X,Nn): h=X-head; f=np.linalg.norm((h-A(2.6,0,-.6))/A(1.9,1.8,1.5),axis=1)<1; L_=np.where(f,.22,.62); return np.where(np.linalg.norm(h-A(2.3,1.35,.75),axis=1)<.75,0,L_)
    s.hair(g,5200,length,.26,comb,lambda X,Nn,q:C[tree.query(X)[1]]*q.uniform(.66,1.18,(len(X),1)),4,.55)
    s.ball(head+A(2.62,1.35,.75),.52,'#0b0706','head',.04,2,(.7,1,1),16,12); s.ball(head+A(3.0,1.52,1.0),.12,'#ffffff','head',.05,0,(1,1,1),8,6)      # the eye it has left
    X_=head+A(2.72,-1.35,.75); s.grow([(cap(X_+A(-.02,-.55,-.5),X_+A(-.02,.55,.5),.10),'#2a1c12','head',.03),(cap(X_+A(-.02,-.55,.5),X_+A(-.02,.55,-.5),.10),'#2a1c12','head',.03)],.09,.05,.6,1); s.grow([(cap(X_+A(.1,.1,.0),X_+A(.35,.3,-1.0),.06,.05),'#3a281a','head',.03)],.07,.04,.7,1)      # and a thread where the other one was
    s.ball(head+A(4.0,0,-.25),.46,'#3a2114','head',.25,0,(.75,1.25,.85),14,10); s.grow([(cap(head+A(3.95,0,-.6),head+A(3.9,0,-1.05),.09),'#3a2114','head',.04)]+[(cap(head+A(3.9,0,-1.05),head+A(3.55,sg*.75,-1.25),.09),'#3a2114','head',.04) for sg in(1,-1)],.09,.05,.6,1)
    dome(s,head+A(2.55,1.35,.75),.74,B,'lid',.9,.5,14,6)
    s.grow([(rbx((3.62,1.3,5.6),(.12,1.1,1.0),.08,(0,-.12,.36)),'#7a9ab8','hip',.03)],.13,.04,.9,1)      # a patch
    for i in range(18):      # a ribbon that was red once
        a0,a1=i/18*2*np.pi,(i+1)/18*2*np.pi
    s.grow([(cap(A(.2+2.25*math.cos(a),2.3*math.sin(a),10.25-.15*math.cos(a)),A(.2+2.25*math.cos(a+.36),2.3*math.sin(a+.36),10.25-.15*math.cos(a+.36)),.34),'#a8323a','chest',.05) for a in np.linspace(0,2*np.pi,18,endpoint=False)]+[(cap((2.55,0,10.1),(3.1,sg*1.35,10.4 if sg>0 else 9.6),.28,.5),'#a8323a','chest',.1) for sg in(1,-1)],.2,.1,.8,1); s.write()
# ---------------------------------------------------------------- the sock, a chess knight, the duck
def sock():
    s=Beast('under_sock'); Q=[A(-5.6,0,1.0),A(-2.8,0,1.1),A(0,0,1.3),A(2.4,0,1.5),A(5.2,0,1.5)]; [s.bone(f's{i}',p) for i,p in enumerate(Q[:4])]; s.bone('jaw',(2.7,0,.9))
    P=[(cap(Q[0],Q[1],1.25,1.15),'#e9e2cf','s0'),(cap(Q[1],Q[2],1.15,1.25),'#e9e2cf','s1'),(cap(Q[2],Q[3],1.25,1.45),'#e9e2cf','s2'),(ell((4.0,0,1.75),(2.6,1.5,1.1)),'#e9e2cf','s3'),(ell((3.9,0,.75),(2.2,1.35,.6)),'#c5473a','jaw',.12)]; g=s.grow(P,.2,.45,.95)
    def st(V,N,C): b=(np.floor((V[:,0]+7)/1.05)%3==0)&(V[:,0]<2.2); o=np.where(b[:,None],rgb('#c5473a'),C); h=(V[:,0]>5.0)|((V[:,0]>-.9)&(V[:,0]<.7)&(V[:,2]<.8)); o=np.where((h&(V[:,2]>.7))[:,None],rgb('#3c6f8f'),o); return o*(.90+.12*np.sin(V[:,0]*21))[:,None]
    tint(s,st)
    for sg,c in((1,'#23292e'),(-1,'#d8a02c')): lathe(s,(4.4,sg*.72,2.62),[(0,.0),(.5,.0),(.55,.1),(.5,.2),(.36,.14),(0,.14)],c,'s3',.3,16)       # two buttons that don't match
    s.write()
def knight():
    s=Beast('under_knight'); s.bone('body',(0,0,1.6)); W_='#e2bf86'
    lathe(s,(0,0,0),[(0,0),(1.12,0),(1.16,.12),(1.1,.3),(.92,.40),(.98,.52),(.90,.66),(.66,.80),(.58,.98),(.70,1.10),(.72,1.18),(0,1.2)],W_,'body',.28,32); lathe(s,(0,0,-.03),[(0,0),(1.02,0),(1.0,.05)],'#2f6a48','body',.95,24)
    P=[(cap((-.16,0,1.2),(-.34,0,2.3),.60,.52),W_,'body'),(cap((-.34,0,2.3),(.05,0,3.05),.50,.46),W_,'body'),(cap((.05,0,3.0),(1.05,0,2.45),.44,.29),W_,'body'),(ell((1.12,0,2.36),(.30,.26,.27)),W_,'body',.12),(ell((.2,0,2.75),(.5,.36,.45)),W_,'body')]+[(cap((-.22,sg*.22,3.35),(-.30,sg*.27,3.85),.15,.05),W_,'body',.12) for sg in(1,-1)]
    P+=[(cap((-.70+.10*i,0,1.6+i*.27),(-.98+.10*i,0,1.72+i*.27),.17,.10),W_,'body',.08) for i in range(7)]; s.grow(P,.105,.16,.28,1); tint(s,lambda V,N,C:C*(.88+.14*np.sin(V[:,0]*9+np.sin(V[:,2]*2.2)*2+V[:,1]*5))[:,None])
    for sg in(1,-1): s.ball((.42,sg*.36,2.93),.10,'#1a120c','body',.15,2,(1,.6,1),10,8); s.ball((1.24,sg*.19,2.43),.05,'#3a2818','body',.4,0,(1,1,1),6,5)
    s.write()
def duck():
    s=Beast('under_duck'); s.bone('body',(0,0,1.4)); s.bone('head',(.9,0,2.6)); Y='#f2b51d'
    P=[(ell((0,0,1.35),(2.1,1.5,1.35)),Y,'body'),(cap((-1.4,0,1.7),(-2.4,0,2.5),.75,.25),Y,'body'),(ell((.95,0,3.05),(1.15,1.1,1.08)),Y,'head',.3)]+[(ell((-.35,sg*1.35,1.6),(1.15,.35,.7),(0,.25,0)),'#e8a512','body',.2) for sg in(1,-1)]; s.grow(P,.17,.35,.22)
    s.grow([(ell((2.15,0,2.95),(.72,.62,.20),(0,-.12,0)),'#e2641c','head'),(ell((2.05,0,2.68),(.58,.52,.15),(0,.12,0)),'#c9521a','head',.05)],.1,.1,.25,1)
    for sg in(1,-1): s.ball((1.65,sg*.62,3.42),.23,'#0b0908','head',.05,2,(.7,1,1.15),12,9); s.ball((1.83,sg*.66,3.53),.07,'#ffffff','head',.05,0,(1,1,1),6,5)
    s.write()
# ---------------------------------------------------------------- the rat, as it sits
def rat():
    s=Beast('under_rat'); F,PK='#5e564e','#c78f86'; hip,chest,head=A(-1.8,0,2.9),A(1.2,0,4.9),A(3.2,0,6.6); hp=lambda *a:head+A(*a)
    s.bone('hip',hip); s.bone('chest',chest); s.bone('head',head); s.bone('jaw',hp(1.2,0,-.8))
    for sg,n in((1,'L'),(-1,'R')): s.bone('ear'+n,hp(-.7,sg*1.05,1.0)); s.bone('arm'+n,(2.0,sg*1.5,4.3)); s.bone('fore'+n,(3.2,sg*1.6,3.2)); s.bone('foot'+n,(-.4,sg*2.4,.5))
    tl=[A(-4.6,0,1.0),A(-7.6,.8,.6),A(-10.4,2.6,.5),A(-12.4,5.4,.5),A(-12.6,8.6,.45)]; [s.bone(f't{i}',p) for i,p in enumerate(tl[:4])]
    P=[(ell(hip,(3.5,3.2,2.9)),F,'hip'),(ell((-.2,0,3.8),(2.8,2.6,2.6)),F,None),(ell(chest,(2.1,2.0,2.1)),F,'chest'),(ell((1.2,0,3.1),(2.2,2.0,2.2)),'#a89c8c','chest'),(ell(hp(0,0,0),(1.75,1.35,1.3)),F,'head'),(cap(hp(.8,0,-.2),hp(3.0,0,-.75),1.0,.42),F,'head')]
    for sg,n in((1,'L'),(-1,'R')): P+=[(ell(hp(-.8,sg*1.25,1.35),(.28,.95,1.0),(sg*-.3,0,sg*.4)),PK,'ear'+n,.12),(ell((-1.2,sg*2.3,1.9),(2.2,1.2,1.7)),F,'hip'),(cap((-1.6,sg*2.6,.45),(1.0,sg*2.8,.35),.5,.34),PK,'foot'+n,.2),(cap((1.9,sg*1.5,4.4),(3.2,sg*1.6,3.2),.72,.48),F,'arm'+n,.3),(cap((3.2,sg*1.6,3.2),(4.6,sg*.8,3.4),.46,.32),F,'fore'+n,.2)]+[(cap((4.6,sg*.8,3.4),(5.2,sg*(.5+q*.3),3.35),.16,.09),PK,'fore'+n,.06) for q in(-1,0,1)]
    g=s.grow(P,.24,.5,.85); v,t,N,C,W=g; tree=cKDTree(v); H=np.linalg.norm(rgb(PK)-C,axis=1)
    def length(X,Nn): i=tree.query(X)[1]; q=X-head; return np.where(H[i]<.12,0,np.where(q[:,0]>1.6,.14,np.where(np.linalg.norm(q-A(.9,0,.45)-A(0,.9,0)*np.sign(q[:,1:2]),axis=1)<.5,0,.72)))
    s.hair(g,3000,length,.22,lambda X,Nn:np.c_[-np.ones(len(X)),np.zeros(len(X)),-.45*np.ones(len(X))],lambda X,Nn,q:C[tree.query(X)[1]]*q.uniform(.6,1.25,(len(X),1)),7,.35)
    [s.ball(hp(.95,sg*.92,.42),.36,'#0a0606','head',.03,2) for sg in(1,-1)]; s.ball(hp(3.32,0,-.68),.26,'#c9807c','head',.25,0,(1,1.2,.9)); [cone(s,hp(2.7,sg*.12,-1.05),(0,0,-1),.13,.5,'#efdf9c','head',.3,6) for sg in(1,-1)]
    s.grow([(cap(hp(1.0,0,-.95),hp(2.5,0,-1.15),.42,.25),'#8c8074','jaw')],.14,.1,.8,1); T=np.array(tl); s.grow([(cap(T[i],T[i+1],.62-.13*i,.49-.13*i),PK,f't{i}') for i in range(4)],.17,.25,.6,2,.8)
    for sg in(1,-1):
        for k in range(4): s.grow([(cap(hp(2.6,sg*.45,-.6-.08*k),hp(3.0+.1*k,sg*(2.2+.15*k),-.3-.5*k),.035,.02),'#d8d0c4','head',.01)],.05,.02,.6,0)
    s.write()
if __name__=='__main__': [globals()[n]() for n in sys.argv[1:] or('croc','teddy','sock','knight','duck','rat')]
