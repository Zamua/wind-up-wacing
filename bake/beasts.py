# Everybody on the street who is not a toy: the squirrel, the crow, the one who brings the letters. Soft bodies grown together out of balls and pipes, with hair, and with bones that src/open/beast.js moves.
# python3 beasts.py [name ...] writes public/data/button_<name>.bin and .json. Own frame here: looks along +x, z is up, right is -y. 1 unit = 1.75 cm.
import sys, os, json, math, numpy as np
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
OUT=os.environ.get('OUTD',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../public/data/'))
def rgb(h): h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def eul(rx,ry,rz): cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz); return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])
def ell(c,r,rot=(0,0,0)):
    R=eul(*rot); c=np.array(c,float); r=np.array(r,float)
    def f(P): q=(P-c)@R; k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/(r*r),axis=-1); return k0*(k0-1)/np.maximum(k1,1e-9)
    return f,c-max(r),c+max(r)
def cap(a,b,ra,rb=None):
    a,b=np.array(a,float),np.array(b,float); rb=ra if rb is None else rb; d=b-a; L=max(1e-9,d@d); m=max(ra,rb)
    def f(P): h=np.clip(((P-a)@d)/L,0,1); return np.linalg.norm(P-a-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
    return f,np.minimum(a,b)-m,np.maximum(a,b)+m
def rbx(c,h,r=.2,rot=(0,0,0)):
    R=eul(*rot); c=np.array(c,float); h=np.array(h,float)-r; m=np.linalg.norm(h)+r
    def f(P): q=np.abs((P-c)@R)-h; return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
    return f,c-m,c+m
class Beast:
    def __init__(s,name): s.name=name; s.B=[]; s.at={}; s.V=[]; s.N=[]; s.C=[]; s.M=[]; s.I=[]; s.W=[]; s.F=[]; s.n=0
    def bone(s,n,p): s.at[n]=len(s.B); s.B.append((n,np.array(p,float))); return n
    def grow(s,parts,res,k,rough=.8,smooth=2,soft=.45,csoft=.18):
        """parts: (shape, colour, bone, own blend or None, 'cut' or None)"""
        lo=np.min([p[0][1] for p in parts],0)-res*3; hi=np.max([p[0][2] for p in parts],0)+res*3; n=np.ceil((hi-lo)/res).astype(int)+1; ax=[lo[i]+np.arange(n[i])*res for i in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); F=np.full(tuple(n),1e3)
        for sh,c,b,*o in parts:
            kk=o[0] if o and o[0] is not None else k; a=np.maximum(0,((sh[1]-kk*2-res*3-lo)/res).astype(int)); e=np.minimum(n,((sh[2]+kk*2+res*3-lo)/res).astype(int)+2); sl=tuple(slice(a[i],e[i]) for i in range(3)); d=sh[0](G[sl]); q=F[sl]
            if len(o)>1 and o[1]=='cut': h=np.clip(.5-.5*(q+d)/kk,0,1); F[sl]=q*(1-h)-d*h+kk*h*(1-h)
            else: h=np.clip(.5+.5*(q-d)/kk,0,1); F[sl]=q*(1-h)+d*h-kk*h*(1-h)
        v,t,_,_=marching_cubes(F,0.,spacing=(res,)*3); v=v+lo; vol=np.einsum('ij,ij->i',v[t[:,0]],np.cross(v[t[:,1]],v[t[:,2]])).sum(); t=t if vol>0 else t[:,::-1]
        E=np.unique(np.sort(np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],1),axis=0); deg=np.bincount(E.ravel(),minlength=len(v))[:,None]
        for _ in range(smooth):
            for lam in(.55,-.50): S=np.zeros_like(v); np.add.at(S,E[:,0],v[E[:,1]]); np.add.at(S,E[:,1],v[E[:,0]]); v=v+lam*(S/np.maximum(deg,1)-v)
        C=np.zeros((len(v),3)); cw=np.zeros(len(v)); W=np.zeros((len(v),len(s.B)))
        for sh,c,b,*o in parts:
            d=np.maximum(sh[0](v),0)
            if c is not None: g=np.exp(-d/csoft); C+=g[:,None]*rgb(c); cw+=g
            if b is not None: W[:,s.at[b]]=np.maximum(W[:,s.at[b]],np.exp(-d/soft))
        fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); N=np.zeros_like(v); [np.add.at(N,t[:,i],fn) for i in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12
        C/=np.maximum(cw,1e-12)[:,None]; s.put(v,N,C,rough,W+1e-6,t); return v,t,N,C,W
    def put(s,v,N,C,rough,W,t,kind=0):
        k=len(v); C=np.broadcast_to(C,(k,3)); W=np.array(W,float); W=np.pad(W,((0,0),(0,max(0,4-W.shape[1])))); o=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,o,1); w=w**1.6; w/=w.sum(1,keepdims=True); s.V.append(v); s.N.append(N); s.C.append(C); s.M.append(np.tile([rough*255,0,kind,0],(k,1))); s.I.append(o); s.W.append(w); s.F.append(np.array(t)+s.n); s.n+=k
    def ball(s,c,r,col,bone,rough=.1,kind=0,sc=(1,1,1),nu=14,nv=10):
        U,Vv=np.meshgrid(np.linspace(0,2*np.pi,nu+1),np.linspace(0,np.pi,nv+1),indexing='ij'); n=np.stack([np.sin(Vv)*np.cos(U),np.sin(Vv)*np.sin(U),np.cos(Vv)],-1).reshape(-1,3); t=[]; q=nv+1
        for i in range(nu):
            for j in range(nv): a=i*q+j; t+=[(a,a+1,a+q),(a+1,a+q+1,a+q)]
        W=np.zeros((len(n),len(s.B))); W[:,s.at[bone]]=1; s.put(n*r*np.array(sc)+np.array(c),n,rgb(col),rough,W,t,kind)
    def hair(s,g,n,length,width,comb,col,seed=1,lift=.4,bow=0.):
        """thin blades that stand on the skin g, lie the way comb says and move with it"""
        v,t,N,C,W=g; q=np.random.RandomState(seed); a=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1); f=q.choice(len(t),n,p=a/a.sum()); r1,r2=np.sqrt(q.rand(n,1)),q.rand(n,1); b=np.c_[1-r1,r1*(1-r2),r1*r2]; mixb=lambda A:np.einsum('ij,ijk->ik',b,A[t[f]]); X,Nn,W_=mixb(v),mixb(N),mixb(W); Nn/=np.linalg.norm(Nn,axis=1,keepdims=True); L=length(X,Nn)*q.uniform(.7,1.25,n); ok=L>.09; X,Nn,W_,L=X[ok],Nn[ok],W_[ok],L[ok]; n=len(X)
        d=comb(X,Nn); d=d-Nn*(d*Nn).sum(1,keepdims=True); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; d+=q.normal(0,.16,(n,3)); s_=np.cross(Nn,d); s_/=np.linalg.norm(s_,axis=1,keepdims=True)+1e-9; w=width*q.uniform(.7,1.3,(n,1))*np.minimum(1,L[:,None]/.5); mid=X+d*L[:,None]*.5+Nn*L[:,None]*lift*.75; tip=X+d*L[:,None]+Nn*L[:,None]*(lift+bow)
        c0=col(X,Nn,q); P=np.stack([X-s_*w*.7-Nn*.05,X+s_*w*.7-Nn*.05,mid-s_*w*.6,mid+s_*w*.6,tip],1).reshape(-1,3); K=np.stack([c0*.62,c0*.62,c0,c0,np.minimum(1,c0*1.45+.015)],1).reshape(-1,3); NN=np.repeat(Nn*.8+d*.12,5,0); NN/=np.linalg.norm(NN,axis=1,keepdims=True); T=(np.arange(n)[:,None,None]*5+np.array([[0,1,3],[0,3,2],[2,3,4]])[None]).reshape(-1,3); s.put(P,NN,K,.75,np.repeat(W_,5,0),T)
    file=property(lambda s:s.name if '_' in s.name else 'button_'+s.name)      # a name with a place in front belongs to that place
    def write(s):
        V,N,C,M,I,W=[np.concatenate(q) for q in(s.V,s.N,s.C,s.M,s.I,s.W)]; F=np.concatenate(s.F); yup=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1); k=float(np.abs(V).max())/32000.; b=b''; J=dict(q=k,v=len(V),i=int(F.size),bones=[[n,*[round(float(x),3) for x in(p[0],p[2],-p[1])]] for n,p in s.B])
        def add(k_,a):
            nonlocal b
            b+=b'\0'*(-len(b)%4); J[k_]=len(b); b+=a.tobytes()
        add('p',np.c_[np.round(yup(V)/k),np.zeros(len(V))].astype('<i2')); add('n',np.c_[np.round(yup(N)*127),np.zeros(len(V))].astype('i1')); add('c',np.c_[np.round(np.clip(C,0,1)**(1/2.2)*255),np.zeros(len(V))].astype('u1')); add('m',M.astype('u1')); add('bi',I.astype('u1')); w=np.round(W*255); w[:,0]+=255-w.sum(1); add('bw',w.astype('u1')); add('x',F.astype('<u4' if len(V)>65535 else '<u2').ravel()); open(f'{OUT}{s.file}.bin','wb').write(b); json.dump(J,open(f'{OUT}{s.file}.json','w'),separators=(',',':')); print(s.name,len(V),'points',len(F),'triangles',len(b)//1024,'KB')
# ---------------------------------------------------------------- the squirrel. Sitting up, as it is made
def squirrel():
    s=Beast('squirrel'); RED,DRED,CREAM='#b4531c','#8a3a12','#f3e6cf'; hip,chest,head=np.array((-1.2,0,2.9)),np.array((.7,0,7.6)),np.array((2.3,0,11.)); hp=lambda *a:head+np.array(a,float)
    ax=(chest-hip)/np.linalg.norm(chest-hip); pi=math.atan2(ax[2],ax[0]); R=(0,-(pi-math.pi/2),0); f=np.array((math.sin(pi),0,-math.cos(pi))); mid=(hip+chest)/2+np.array((.35,0,0))
    s.bone('hip',hip); s.bone('chest',chest); s.bone('head',head)
    for sg,n in((-1,'R'),(1,'L')):
        s.bone('ear'+n,hp(-.75,sg*.95,1.15)); s.bone('eye'+n,hp(.98,sg*1.10,.38)); sh=chest+np.array((.5,sg*1.45,.5)); paw=np.array((sh[0]+2.7,sg*.95,sh[2]-1.4)); el=(sh+paw)/2+np.array((-.5,sg*.35,-1.0)); s.bone('arm'+n,sh); s.bone('fore'+n,el); s.bone('paw'+n,paw); s.bone('thigh'+n,hip+np.array((.2,sg*1.6,.2))); s.bone('foot'+n,(-.4,sg*2.1,.8))
    b0=hip+np.array((-2.2,0,-1.2)); tl=[b0,b0+(-2.6,0,.6),b0+(-3.7,0,4.0),b0+(-2.6,0,8.0),b0+(-2.4,0,11.2),b0+(-4.4,0,12.8)]; [s.bone(f't{i}',p) for i,p in enumerate(tl[:5])]
    P=[(ell(hip,(2.9,2.75,3.0),R),RED,'hip'),(ell(mid,(2.45,2.35,3.2),R),RED,None),(ell(chest,(1.95,1.9,2.3),R),RED,'chest'),(ell(hip+f*1.5+ax*.6,(1.7,1.9,2.4),R),CREAM,'hip'),(ell(mid+f*1.25+ax*.5,(1.5,1.65,2.9),R),CREAM,None),(ell(chest+f*.95,(1.2,1.3,2.1),R),CREAM,'chest'),(cap(chest+ax*.9,hp(-1.0,0,-.7),1.55,1.35),RED,None),(cap(chest+ax*.7+f*.7,hp(.3,0,-1.1),1.0,.8),CREAM,None)]
    P+=[(ell(hp(-.15,0,.1),(1.85,1.55,1.5)),RED,'head'),(cap(hp(.7,0,-.15),hp(2.25,0,-.55),1.05,.52),RED,'head'),(cap(hp(.6,0,-.75),hp(1.95,0,-.95),.72,.40),CREAM,'head')]+[(ell(hp(.55,sg*.85,-.55),(.85,.55,.7)),CREAM,'head') for sg in(1,-1)]
    for sg,n in((-1,'R'),(1,'L')):
        P+=[(cap(hp(-.75,sg*.95,1.15),hp(-1.15,sg*1.35,2.75),.52,.16),RED,'ear'+n,.25),(cap(hp(-.55,sg*1.0,1.25),hp(-.95,sg*1.32,2.4),.30,.08),'#d99a78','ear'+n,.1),(ell(hip+np.array((.9,sg*1.9,-.5)),(2.5,1.15,2.15),(0,-.35,0)),RED,'thigh'+n)]
        fx,fy=1.2,sg*2.1; P+=[(cap((fx-1.6,fy,.75),(fx+1.7,fy+sg*.25,.42),.62,.45),'#a8481a','foot'+n,.3)]+[(cap((fx+1.6,fy+sg*.25+q*.34,.36),(fx+2.6,fy+sg*.3+q*.5,.26),.24,.14),'#8a4a2a','foot'+n,.12) for q in(-1,0,1)]
        sh,el,paw=[dict(s.B)[k+n] for k in('arm','fore','paw')]; d=paw-el; d/=np.linalg.norm(d); u=np.cross(d,(0,0,1.)); u/=np.linalg.norm(u); P+=[(cap(sh,el,.85,.58),RED,'arm'+n,.4),(cap(el,paw,.55,.36),RED,'fore'+n,.3),(ell(paw+d*.15,(.42,.42,.36)),'#8a4a2a','paw'+n,.15)]+[(cap(paw+d*.3+u*q*.2,paw+d*.95+u*q*.34+np.array((0,0,-.12)),.16,.10),'#7a3f24','paw'+n,.08) for q in(-1.5,-.5,.5,1.5)]
    P+=[(ell(hp(.95,sg*1.22,.38),(.50,.42,.50)),'#e8cfae',None,.12,'cut') for sg in(1,-1)]; g=s.grow(P,.27,.55); v,t,N,C,W=g; tree=cKDTree(v)
    [s.ball(hp(.98,sg*1.10,.38),.56,'#0c0706','eye'+n,.03,2) for sg,n in((-1,'R'),(1,'L'))]; s.ball(hp(2.72,0,-.38),.28,'#4a2622','head',.2,0,(1,1.25,.85))
    [s.ball(hp(2.14,sg*.13,-1.12),.2,'#f6e7bd','head',.3,0,(.45,.6,1.4),8,6) for sg in(1,-1)]
    paws=[dict(s.B)['paw'+n] for n in 'RL']
    def length(X,Nn):
        q=X-head; z=np.clip(1.6-np.linalg.norm(q/np.array((2.6,1.9,2.0)),axis=1),0,1); L=.95*(1-z)+.42*z; e=(q[:,2]>1.5)&(np.abs(q[:,1])>.5); L=np.where(e,.6,L); L=np.where((q[:,2]>2.3)&(np.abs(q[:,1])>.6),1.45,L); L=np.where(q[:,0]>1.5,0,L); L=np.where(np.linalg.norm(q-np.array([.98,0,.38])-np.array([0,1.1,0])*np.sign(q[:,1:2]),axis=1)<.80,0,L); L=np.where(X[:,2]<1.0,0,L)
        for p in paws: L=np.where(np.linalg.norm(X-p,axis=1)<1.0,0,L)
        return L
    def comb(X,Nn): q=X-head; z=np.clip(1.6-np.linalg.norm(q/np.array((2.6,1.9,2.0)),axis=1),0,1)[:,None]; d=(-ax+np.array((0,0,-.25)))*(1-z)+np.array((-1.1,0,.15))*z; return np.where(((q[:,2]>1.6)&(np.abs(q[:,1])>.5))[:,None],np.array((-.3,0,1.4)),d)
    s.hair(g,2700,length,.23,comb,lambda X,Nn,q:C[tree.query(X)[1]]*q.uniform(.72,1.2,(len(X),1)),3,.30)
    # the tail: a thin rope with a great deal of hair on it
    T=[]; [T.extend([tl[i]+(tl[i+1]-tl[i])*u for u in np.linspace(0,1,4,endpoint=False)]) for i in range(5)]; T=np.array(T+[tl[5]]); u=np.linspace(0,1,len(T)); rr=.45+.95*np.sin(np.pi*np.clip(u*.88+.10,0,1))**.7; own=lambda i:f't{min(4,int(u[i]*5))}'
    g2=s.grow([(cap(T[i],T[i+1],rr[i],rr[i+1]),RED,own(i)) for i in range(len(T)-1)],.36,.4,.8,2,.9); kt=cKDTree(T); Tn=np.gradient(T,axis=0); Tn/=np.linalg.norm(Tn,axis=1,keepdims=True); pal=np.array([rgb('#bd5a1e'),rgb('#c9662a'),rgb('#e09a52'),rgb('#8a3a12')])
    s.hair(g2,2300,lambda X,Nn:(.9+2.3*np.sin(np.pi*np.clip(u[kt.query(X)[1]]*.86+.12,0,1))**.8),.38,lambda X,Nn:Tn[kt.query(X)[1]],lambda X,Nn,q:pal[q.choice(4,len(X),p=(.42,.26,.16,.16))]*q.uniform(.8,1.15,(len(X),1)),5,.52,-.12); s.write()
# ---------------------------------------------------------------- the crow
def crow():
    s=Beast('square_crow'); K,B2='#17181f','#23252f'; s.bone('body',(0,0,6.4)); s.bone('head',(3.2,0,9.6)); s.bone('beak',(4.4,0,9.5)); s.bone('tail',(-3.4,0,5.4))
    for sg,n in((-1,'R'),(1,'L')): s.bone('wing'+n,(1.4,sg*1.7,7.6)); s.bone('tip'+n,(-1.6,sg*2.1,6.6)); s.bone('leg'+n,(.2,sg*1.0,4.4)); s.bone('claw'+n,(.5,sg*1.1,.5)); s.bone('eye'+n,(3.75,sg*.95,10.0))
    P=[(ell((.2,0,6.4),(3.9,2.0,2.2),(0,.35,0)),K,'body'),(ell((2.0,0,7.8),(1.7,1.55,1.7)),K,'body'),(cap((2.4,0,8.3),(3.1,0,9.5),1.35,1.25),K,None),(ell((3.3,0,9.8),(1.5,1.22,1.2)),B2,'head'),(cap((4.2,0,9.75),(6.7,0,9.25),.56,.14),'#0c0c10','head',.25),(cap((4.2,0,9.3),(6.3,0,9.05),.36,.10),'#0c0c10','beak',.08)]
    for q in(-2,-1,0,1,2): P.append((rbx((-5.3,q*.50,4.75-abs(q)*.08),(2.4,.42,.13),.1,(0,-.24,-q*.07)),B2 if q%2 else K,'tail',.12))
    for sg,n in((-1,'R'),(1,'L')):
        P+=[(ell((.0,sg*1.95,7.0),(2.7,.42,1.5),(0,.32,0)),B2,'wing'+n,.2)]+[(rbx((-2.6-i*.42,sg*(2.05-.05*i),5.9+.25*i-.1*i*i*.3),(2.5-.12*i,.16,.42),.12,(0,.34,0)),K if i%2 else B2,'tip'+n,.10) for i in range(4)]; P+=[(cap((.2,sg*1.0,4.8),(.5,sg*1.1,2.6),.75,.30),K,'leg'+n,.3),(cap((.5,sg*1.1,2.6),(.4,sg*1.1,.4),.17,.17),'#2a2622','claw'+n,.1)]+[(cap((.4,sg*1.1,.3),(.4+math.cos(a)*l,sg*1.1+math.sin(a)*l,.15),.18,.09),'#2a2622','claw'+n,.1) for a,l in((0,1.5),(.55,1.4),(-.55,1.4),(math.pi,1.1))]
    g=s.grow(P,.23,.4,.42,2,.4); v,t,N,C,W=g; tree=cKDTree(v); [s.ball((3.72,sg*.98,10.02),.27,'#0a0808','eye'+n,.03,2) for sg,n in((-1,'R'),(1,'L'))]
    s.hair(g,900,lambda X,Nn:np.where((X[:,2]<4.4)|(X[:,0]>4.3)|(X[:,0]<-3.2)|(np.abs(X[:,1])>1.75),0,.85),.42,lambda X,Nn:np.broadcast_to(np.array((-1.,0,-.55)),X.shape),lambda X,Nn,q:C[tree.query(X)[1]]*q.uniform(.7,1.8,(len(X),1)),2,.12); s.write()
# ---------------------------------------------------------------- the one who brings the letters, reading somebody else's postcard. Made standing, 98 high
def postie():
    s=Beast('post'); COAT,TR,SK,BT,HAIR='#27477c','#38405a','#d9a07a','#5a3420','#6a3f22'; s.bone('hip',(0,0,47)); s.bone('chest',(0,0,66)); s.bone('head',(1,0,83)); s.bone('bag',(0,10,46))
    for sg,n in((-1,'R'),(1,'L')): s.bone('thigh'+n,(0,sg*4.6,46)); s.bone('shin'+n,(1.0,sg*4.8,25)); s.bone('foot'+n,(0,sg*4.8,3.6)); s.bone('arm'+n,(-.5,sg*10.2,73)); s.bone('fore'+n,(-1.5,sg*12.6,57)); s.bone('hand'+n,(.5,sg*13.0,42)); s.bone('eye'+n,(6.6,sg*2.5,86.0))
    P=[(ell((0,0,69),(6.6,10,9)),COAT,'chest'),(cap((0,0,62),(0,0,48),7.4,8.6),COAT,None),(ell((0,0,43),(8.6,10.4,8.5)),COAT,'hip'),(cap((0,0,76),(.6,0,80),3.4,3.2),SK,None,1.),(ell((1,0,86.5),(6.4,5.7,7.4)),SK,'head',.6),(ell((7.0,0,84.6),(1.9,1.25,1.4)),'#cf8a68','head',.5),(ell((-1.6,0,87.6),(6.6,6.3,6.6)),HAIR,'head',.5),(ell((-7.6,0,88),(3.0,3.0,3.0)),HAIR,'head',.5)]
    P+=[(ell((.2,0,92.4),(7.1,6.8,3.6)),'#1f3a68','head',.2),(rbx((7.0,0,90.6),(3.6,5.4,.55),.4,(0,.16,0)),'#16243f','head',.2),(ell((6.9,0,93.2),(.7,1.5,1.3)),'#e8b030','head',.1)]
    P+=[(cap((0,math.cos(a)*4.2,77.8+.8*math.sin(a*2)),(3.*math.sin(a+.4),math.cos(a+.5)*4.3,77.4),2.1),'#c43c2c','chest',.5) for a in np.linspace(0,2*math.pi,9,endpoint=False)]+[(rbx((6.6,2.4,67),(1.,2.2,8.),.8,(0,-.06,0)),'#c43c2c','chest',.4)]+[(ell((7.0-.1*i,0,70-i*8),(.8,.9,.9)),'#e8b030','chest' if i<2 else 'hip',.1) for i in range(4)]
    for sg,n in((-1,'R'),(1,'L')):
        P+=[(cap((0,sg*4.6,44),(1.0,sg*4.8,25),5.4,4.3),TR,'thigh'+n,1.2),(cap((1.0,sg*4.8,25),(.2,sg*4.8,9),4.3,3.9),TR,'shin'+n,1.2),(cap((-.4,sg*4.8,12.5),(-.2,sg*4.8,4.0),4.2,3.7),BT,'foot'+n,.5),(cap((0,sg*4.8,3.0),(7.6,sg*5.2,2.4),3.3,2.7),BT,'foot'+n,.6),(rbx((3.2,sg*5.0,.55),(8.2,3.6,.75),.5),'#e6d9be','foot'+n,.15),(ell((-.2,sg*4.8,13.2),(4.9,4.9,1.4)),'#e8e2d2','foot'+n,.3)]
        P+=[(cap((-.5,sg*9.6,74),(-1.5,sg*12.6,57),4.2,3.4),COAT,'arm'+n,1.2),(cap((-1.5,sg*12.6,57),(.2,sg*13.0,45),3.3,2.9),COAT,'fore'+n,1.),(ell((.3,sg*13.,41.4),(2.0,1.5,2.6)),SK,'hand'+n,.4)]+[(cap((.3+(q-1.5)*.95,sg*13.,40),(.6+(q-1.5)*1.05,sg*12.7,36.2),.62,.5),SK,'hand'+n,.2) for q in range(4)]+[(cap((2.0,sg*12.7,42),(3.4,sg*12.2,39.2),.7,.55),SK,'hand'+n,.3)]
    P+=[(rbx((0,12.6,40),(8.6,3.4,7.4),1.6),'#a86a34','bag',.2),(rbx((0,15.9,42.4),(8.8,.7,5.0),.5),'#8a5226','bag',.2)]+[(cap((-1.2+2*u,-7+19*u,75-30*u),(-1.2+2*(u+.1),-7+19*(u+.1),75-30*(u+.1)),1.0),'#8a5226','chest' if u<.6 else 'bag',.1) for u in np.arange(0,1,.1)]
    s.grow(P,1.05,1.6,.8,2,1.6,.5); [s.ball((6.5,sg*2.5,87.0),.85,'#120c0a','eye'+n,.05,2,(.6,1,1.2),10,8) for sg,n in((-1,'R'),(1,'L'))]; s.write()
# ---------------------------------------------------------------- somebody who is out shopping: a long coat, a scarf, boots with a heel. The same bones as the one with the letters, so whoever moves one can move the other
def lady(far=0):      # far: a coarse one, for the other side of the square
    s=Beast('square_lady'+'0'*far); COAT,SK,HAIR,TI,BT,SC='#a8502c','#dba888','#3a2418','#4a4350','#2a1a16','#e2b13a'; s.bone('hip',(0,0,47)); s.bone('chest',(0,0,66)); s.bone('head',(1,0,83)); s.bone('bag',(0,10,46))
    for sg,n in((-1,'R'),(1,'L')): s.bone('thigh'+n,(0,sg*4.6,46)); s.bone('shin'+n,(1.0,sg*4.8,25)); s.bone('foot'+n,(0,sg*4.8,3.6)); s.bone('arm'+n,(-.5,sg*10.2,73)); s.bone('fore'+n,(-1.5,sg*12.6,57)); s.bone('hand'+n,(.5,sg*13.0,42)); s.bone('eye'+n,(6.6,sg*2.5,86.0))
    S_=[]; P=[(ell((0,0,69),(6.0,8.8,8.6)),COAT,'chest'),(cap((0,0,63),(0,0,52),6.4,6.6),COAT,None),(ell((0,0,44),(8.4,9.8,9.0)),COAT,'hip'),(cap((0,0,76),(.6,0,80),3.0,2.8),SK,None,1.),(ell((1,0,86.5),(6.1,5.5,7.2)),SK,'head',.6),(ell((7.0,0,84.6),(1.6,1.0,1.2)),'#cf8a68','head',.5),(ell((-1.4,0,88.6),(7.0,6.8,7.0)),HAIR,'head',.5),(ell((-4.4,0,81.0),(4.8,6.2,7.0)),HAIR,'head',.8),(ell((-3.0,0,96.6),(4.0,4.0,3.6)),HAIR,'head',.4)]
    P+=[(cap((0,math.cos(a)*4.6,77.4+.8*math.sin(a*2)),(3.*math.sin(a+.4),math.cos(a+.5)*4.7,77.0),2.4),SC,'chest',.5) for a in np.linspace(0,2*math.pi,9,endpoint=False)]+[(rbx((6.2,-2.6,66),(1.,2.4,9.),.8,(0,-.06,0)),SC,'chest',.4)]+[(ell((6.6-.1*i,0,68-i*7),(.8,1.1,1.1)),'#2a1a16','chest' if i<2 else 'hip',.1) for i in range(3)]
    for sg,n in((-1,'R'),(1,'L')):
        P+=[(cap((0,sg*4.4,46),(1.0,sg*4.8,29),8.2,8.0),COAT,'thigh'+n,1.4),(cap((1.0,sg*4.8,30),(1.0,sg*4.8,25),4.0,3.7),TI,'thigh'+n,.5),(cap((1.0,sg*4.8,25),(.2,sg*4.8,14),3.8,3.2),TI,'shin'+n,.8),]; S_+=[(cap((.2,sg*4.8,17),(-.4,sg*4.8,6.0),4.1,3.2),BT,'shin'+n,.4),(cap((-.6,sg*4.8,5.8),(6.4,sg*5.0,2.6),3.0,2.3),BT,'foot'+n,1.2),(cap((6.0,sg*5.0,2.5),(9.4,sg*5.0,2.1),2.4,1.7),BT,'foot'+n,.6),(rbx((5.2,sg*5.0,.55),(5.6,2.5,.55),.4),'#120c0a','foot'+n,.1),(cap((-2.7,sg*4.8,4.6),(-3.0,sg*4.8,1.1),1.9,1.25),'#120c0a','foot'+n,.2),(ell((.2,sg*4.8,18.4),(4.75,4.75,1.4)),'#e8dcc4','shin'+n,.12),(cap((-2.,sg*4.8+3.3,8.),(1.8,sg*4.8+3.0,8.),.55),'#b98a3a','shin'+n,.08),(cap((-2.,sg*4.8-3.3,8.),(1.8,sg*4.8-3.0,8.),.55),'#b98a3a','shin'+n,.08)]
        P+=[(cap((-.5,sg*8.8,74),(-1.5,sg*12.0,57),3.7,3.1),COAT,'arm'+n,1.2),(cap((-1.5,sg*12.0,57),(.2,sg*12.8,45),3.1,2.9),COAT,'fore'+n,1.),(ell((.2,sg*12.8,45.6),(3.5,3.3,1.5)),'#e8dcc4','fore'+n,.3),(ell((.3,sg*13.,41.4),(1.9,1.4,2.5)),SK,'hand'+n,.4)]+[(cap((.3+(q-1.5)*.9,sg*13.,40),(.6+(q-1.5)*1.0,sg*12.7,36.6),.58,.46),SK,'hand'+n,.2) for q in range(4)]
    P+=[(rbx((0,13.4,34),(8.2,3.0,8.4),1.0),'#f0e6d2','bag',.2),(rbx((0,13.4,38),(8.4,3.15,1.6),.5),'#c22f22','bag',.1)]+[(cap((math.cos(a)*5,13.4+e*1.6,42+math.sin(a)*5),(math.cos(a+.45)*5,13.4+e*1.6,42+math.sin(a+.45)*5),.5),'#c22f22','bag',.1) for e in(1,-1) for a in np.linspace(0,math.pi-.45,7)]
    s.grow(P,(1.55,2.9)[far],1.7,.8,2,1.6,.4); s.grow(S_,(.62,1.5)[far],.6,.55,2,1.2,(.10,.3)[far]); [s.ball((6.5,sg*2.5,87.0),.85,'#120c0a','eye'+n,.05,2,(.6,1,1.2),10,8) for sg,n in((-1,'R'),(1,'L'))]; s.write()
# ---------------------------------------------------------------- and somebody in a jacket and jeans, with canvas shoes
def gent(far=0):      # far: a coarse one, for the other side of the square
    s=Beast('square_gent'+'0'*far); CO,TR,SK,HAIR,BT,SH='#4f6b52','#3c4f72','#c98f6c','#2a1c14','#c8402c','#f0e4cc'; s.bone('hip',(0,0,47)); s.bone('chest',(0,0,66)); s.bone('head',(1,0,83)); s.bone('bag',(0,10,46))
    for sg,n in((-1,'R'),(1,'L')): s.bone('thigh'+n,(0,sg*4.6,46)); s.bone('shin'+n,(1.0,sg*4.8,25)); s.bone('foot'+n,(0,sg*4.8,3.6)); s.bone('arm'+n,(-.5,sg*10.2,73)); s.bone('fore'+n,(-1.5,sg*12.6,57)); s.bone('hand'+n,(.5,sg*13.0,42)); s.bone('eye'+n,(6.6,sg*2.5,86.0))
    S_=[]; P=[(ell((0,0,69),(6.8,10,8.8)),CO,'chest'),(cap((0,0,62),(0,0,49),7.4,7.8),CO,None),(ell((0,0,45),(7.6,9.0,6.0)),TR,'hip'),(cap((0,0,76),(.6,0,80),3.3,3.1),SK,None,1.),(ell((1,0,86.5),(6.4,5.7,7.4)),SK,'head',.6),(ell((7.0,0,84.6),(2.0,1.2,1.4)),'#b97a58','head',.5),(ell((-1.6,0,89.4),(6.8,6.4,6.4)),HAIR,'head',.5),(ell((2.2,0,93.6),(5.4,5.4,2.8)),HAIR,'head',.6)]
    P+=[(cap((0,math.cos(a)*4.4,77.0),(3.*math.sin(a+.4),math.cos(a+.5)*4.5,76.8),1.9),CO,'chest',.5) for a in np.linspace(0,2*math.pi,9,endpoint=False)]; S_+=[(cap((6.2,0,76),(7.3,0,69),.42),'#e8d8b0','chest',.1),(cap((7.3,0,69),(7.7,0,60),.42),'#e8d8b0','chest',.1),(rbx((6.6,0,76.6),(.8,2.6,1.2),.4,(0,.5,0)),SH,'chest',.2)]
    for sg,n in((-1,'R'),(1,'L')):
        P+=[(cap((0,sg*4.6,44),(1.0,sg*4.8,25),5.3,4.2),TR,'thigh'+n,1.2),(cap((1.0,sg*4.8,25),(.2,sg*4.8,9.6),4.3,4.3),TR,'shin'+n,1.2),(ell((.2,sg*4.8,9.2),(5.1,5.0,1.6)),'#8fa3c2','shin'+n,.3),]; S_+=[(cap((-.6,sg*4.8,8.6),(-.4,sg*4.8,4.4),3.5,3.3),BT,'foot'+n,.5),(cap((0,sg*4.8,4.0),(7.2,sg*5.2,3.1),3.2,2.7),BT,'foot'+n,1.1),(ell((9.2,sg*5.2,2.7),(2.5,2.8,1.9)),SH,'foot'+n,.25),(rbx((3.6,sg*5.0,1.0),(8.3,3.45,1.0),.7),SH,'foot'+n,.1),(rbx((3.6,sg*5.0,1.35),(8.42,3.58,.26),.2),BT,'foot'+n,.05),(rbx((-4.1,sg*4.8,5.2),(.5,1.1,2.6),.3),SH,'foot'+n,.1),(ell((.0,sg*(4.8+3.25),6.2),(1.5,.5,1.5)),SH,'foot'+n,.08),(ell((.0,sg*(4.8-3.25),6.2),(1.5,.5,1.5)),SH,'foot'+n,.08)]+[(cap((2.5+q*1.25,sg*5.0-1.7,7.7-q*.62),(2.5+q*1.25,sg*5.0+1.7,7.7-q*.62),.36),SH,'foot'+n,.08) for q in range(4)]+[(cap((3.0,sg*5.0,7.6),(4.4,sg*5.0+e*2.7,6.2),.32),SH,'foot'+n,.08) for e in(1,-1)]
        P+=[(cap((-.5,sg*9.6,74),(-1.5,sg*12.6,57),4.1,3.4),CO,'arm'+n,1.2),(cap((-1.5,sg*12.6,57),(.2,sg*13.0,45),3.3,2.9),CO,'fore'+n,1.),(ell((.3,sg*13.,41.4),(2.0,1.5,2.6)),SK,'hand'+n,.4)]+[(cap((.3+(q-1.5)*.95,sg*13.,40),(.6+(q-1.5)*1.05,sg*12.7,36.2),.66,.55),SK,'hand'+n,.2) for q in range(4)]+[(cap((2.0,sg*12.7,42),(3.4,sg*12.2,39.2),.75,.6),SK,'hand'+n,.3)]
    s.grow(P,(1.55,2.9)[far],1.7,.8,2,1.6,.4); s.grow(S_,(.62,1.5)[far],.6,.55,2,1.2,(.10,.3)[far]); [s.ball((6.5,sg*2.5,87.0),.85,'#120c0a','eye'+n,.05,2,(.6,1,1.2),10,8) for sg,n in((-1,'R'),(1,'L'))]; s.write()
if __name__=='__main__': [dict(squirrel=squirrel,crow=crow,post=postie,lady=lady,gent=gent,lady0=lambda:lady(1),gent0=lambda:gent(1))[k]() for k in(sys.argv[1:] or('squirrel','crow','post','lady','gent','lady0','gent0'))]
