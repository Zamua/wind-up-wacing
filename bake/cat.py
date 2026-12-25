# The ginger cat of the street. It has the bones of the dog (dog.py), at the same places, so that site/dog.js can move it; life/cat.js makes it as small as a cat is.
# python3 cat.py writes public/data/button_cat.bin and .json.
from beasts import *
class Cat(Beast):
    def hair(s,*a,**k): super().hair(*a,**k); s.F[-1]=s.F[-1][:,::-1]
def cat():
    s=Cat('button_cat'); G,D,W_,P_='#c8752c','#8a4316','#f1e6d4','#dd9a8c'; mir=((-1,'R'),(1,'L'))
    for n,p in(('hip',(-16,0,31)),('chest',(8,0,31)),('neck',(13,0,36)),('head',(21,0,47)),('jaw',(24.5,0,43.6)),('eyes',(28.2,0,49.7)),('brow',(27.6,0,52.2)),('t0',(-23,0,35)),('t1',(-29.5,0,41)),('t2',(-33,0,49))): s.bone(n,p)
    for sg,n in mir: s.bone('ear'+n,(19.5,sg*5.6,53)); s.bone('arm'+n,(9.5,sg*6,29)); s.bone('fore'+n,(6,sg*6.6,18.5)); s.bone('paw'+n,(8.2,sg*6.4,4.2)); s.bone('thigh'+n,(-15,sg*5.4,29)); s.bone('shin'+n,(-11.5,sg*6.6,18)); s.bone('foot'+n,(-21,sg*6.4,10.8))
    P=[(ell((5,0,31),(11.5,7.4,8.6)),G,'chest'),(ell((-6,0,31.4),(13,7.2,8.0)),G,None),(ell((-16,0,31.6),(8.6,7.4,8.2)),G,'hip'),(ell((13,0,30),(4.8,5.4,6.4)),W_,'chest'),(ell((-5,0,26.6),(11,5.0,4.0)),'#dba06a',None)]
    P+=[(cap((9,0,34),(14,0,39),7.2,6.0),G,'neck'),(cap((13,0,37.5),(19.5,0,45),6.0,5.6),G,'neck'),(cap((14.5,0,34),(21,0,42),4.2,3.8),W_,'neck')]
    P+=[(ell((21.4,0,48.4),(7.2,7.6,6.6)),G,'head'),(ell((26.6,0,45.8),(3.6,3.9,2.8)),W_,'head',1.2),(ell((26.2,0,49.0),(3.2,2.2,2.6)),G,'head',1.2)]+[(ell((23.8,sg*4.6,46.4),(3.6,2.8,3.2)),G,'head') for sg,_ in mir]+[(ell((28.6,sg*1.7,45.4),(1.7,1.9,1.5)),W_,'head',.8) for sg,_ in mir]+[(ell((27.6,sg*3.8,49.7),(1.9,2.0,2.1)),'#6a3517',None,.5,'cut') for sg,_ in mir]
    for sg,n in mir:
        P+=[(cap((19.2,sg*4.6,52.4),(18.4,sg*6.6,60.6),3.5,.5),G,'ear'+n,.8),(ell((21.6,sg*5.5,56.0),(1.8,1.7,3.6),(sg*.24,0,0)),P_,None,.5,'cut')]
        P+=[(cap((9,sg*5.2,30.5),(6.2,sg*6.2,18.8),4.9,3.2),G,'arm'+n,2.),(cap((6.2,sg*6.3,18.6),(8.,sg*6.4,5.4),3.1,2.4),G,'fore'+n,1.2),(ell((9.4,sg*6.4,2.6),(4.0,3.1,2.6)),W_,'paw'+n,1.)]+[(ell((12.1+(.4 if abs(q)<1 else 0),sg*6.4+q*1.5,1.8),(1.5,.9,1.5)),W_,'paw'+n,.35) for q in(-1.5,-.5,.5,1.5)]
        P+=[(ell((-14.2,sg*5.0,25.8),(7.4,4.0,8.8),(0,.30,0)),G,'thigh'+n,2.),(cap((-11.6,sg*6.3,18.4),(-20.6,sg*6.4,11.2),3.8,2.2),G,'shin'+n,1.4),(cap((-20.9,sg*6.4,10.8),(-19.4,sg*6.4,3.4),2.1,2.1),G,'foot'+n,1.),(ell((-17.6,sg*6.4,2.5),(4.4,3.0,2.5)),W_,'foot'+n,1.)]+[(ell((-14.5+(.4 if abs(q)<1 else 0),sg*6.4+q*1.45,1.75),(1.5,.9,1.45)),W_,'foot'+n,.35) for q in(-1.5,-.5,.5,1.5)]
    g=s.grow(P,1.45,2.2,.8,2,2.0,.8); v,t,N,C,W=g
    s.grow([(cap((24.0,0,43.4),(28.0,0,43.7),2.3,1.6),W_,'jaw')],.7,.8,.6,2,1.); s.ball((26.8,0,44.2),1.8,'#4a2024','head',.6,0,(1.4,.9,.35),10,6); s.grow([(ell((30.1,0,47.0),(.7,1.15,.75)),'#cf6f68','head')],.35,.3,.6,1,1.)
    for sg,_ in mir:
        e=np.array((26.45,sg*3.85,49.75)); o=np.array((.95,sg*.27,.04)); o/=np.linalg.norm(o); s.ball(e,2.2,'#a9b32c','eyes',.04,0,(1,1,1),18,12); u=np.cross((0,0,1),o); u/=np.linalg.norm(u); w=np.cross(o,u); R=2.26; F=[]; X=[e+o*R]; a=np.linspace(0,2*np.pi,17)[:-1]
        for q in a: x,z=math.cos(q)*.52,math.sin(q)*1.5; X.append(e+u*x+w*z+o*math.sqrt(R*R-x*x-z*z))
        X=np.array(X); F=np.array([(0,1+i,1+(i+1)%16) for i in range(16)]); fn=np.cross(X[1]-X[0],X[2]-X[0]); F=F if fn@o>0 else F[:,::-1]; Wt=np.zeros((17,len(s.B))); Wt[:,s.at['eyes']]=1; s.put(X,(X-e)/R,rgb('#080605'),.05,Wt,F,2)
        # whiskers: long thin blades, seen from both sides
        for i,(dy,dz) in enumerate(((1.,.16),(1.,-.05),(1.,-.28))): r=np.array((29.0,sg*2.4,45.9-i*.55)); d=np.array((.10-.16*i,sg*dy,dz)); d/=np.linalg.norm(d); X=np.array([r+(0,0,.13),r-(0,0,.13),r+d*8.5+(0,0,-.5)]); Wt=np.zeros((3,len(s.B))); Wt[:,s.at['head']]=1; s.put(X,np.tile((1.,0,.2),(3,1)),rgb('#f6f0e6'),.6,Wt,np.array([(0,1,2)]))
    stripe=lambda X:(np.sin(X[:,0]*.92+np.abs(X[:,1])*.18+np.sin(X[:,2]*.5)*.7)>.42)&(X[:,2]>27)&(X[:,0]<12)|(np.sin(X[:,2]*1.25)>.35)&(X[:,2]<25)&(X[:,2]>7)|(X[:,0]>14)&(X[:,2]>51.5)&(np.sin(X[:,1]*2.0)>.35)&(X[:,2]<56)|(X[:,0]>14)&(np.abs(X[:,1])>5)&(X[:,2]>43)&(X[:,2]<52)&(np.sin(X[:,2]*1.5+X[:,0]*.3)>.55)
    tree=cKDTree(v); ginger=np.linalg.norm(C-rgb(G),axis=1)<.09; s.C[0]=np.where((stripe(v)&ginger)[:,None],rgb(D),C)*.86
    def tone(X,Nn,q): i=tree.query(X)[1]; c=np.where((stripe(X)&ginger[i])[:,None],rgb(D),C[i]); return c*q.uniform(.80,1.16,(len(X),1))
    eye=np.array((26.6,3.75,49.6)); av=lambda X:np.linalg.norm(X*(1,0,1)+np.abs(X)*(0,1,0)-eye,axis=1)
    def length(X,Nn): x,y,z=X.T; L=np.full(len(X),2.2); L=np.where((x>13)&(z>41),1.25,L); L=np.where(x>25.5,.7,L); L=np.where(z<24,1.3,L); L=np.where(z<5,0,L); L=np.where((z>54)&(x>14),.8,L); L=np.where(av(X)<3.5,0,L); return np.where((x>12)&(z<40)&(z>25),2.8,L)
    def comb(X,Nn): x,y,z=X.T; d=np.tile(np.array((-1.,0,-.45)),(len(X),1)); d[(x>14)&(z>42)]=(-1,0,-.1); d[z<24]=(-.3,0,-1); return d
    s.hair(g,1090,length,1.25,comb,tone,3,.16,-.05)
    T=np.array([(-22,0,34.5),(-25.5,0,37),(-28.6,0,40),(-31,0,43.6),(-32.6,0,47.4),(-33,0,52),(-32.2,0,57),(-30.2,0,61.5),(-27.4,0,64.6)]); own=('t0','t0','t0','t1','t1','t2','t2','t2'); g2=s.grow([(cap(T[i],T[i+1],2.5-.07*i,2.45-.07*i),D if i in(2,4,6,7) else G,own[i],1.) for i in range(8)],1.15,.6,.8,2,2.2,.25); kt=cKDTree(T); Tn=np.gradient(T,axis=0); Tn/=np.linalg.norm(Tn,axis=1,keepdims=True); t2=cKDTree(g2[0])
    s.hair(g2,240,lambda X,Nn:np.full(len(X),1.7),1.1,lambda X,Nn:Tn[kt.query(X)[1]],lambda X,Nn,q:g2[3][t2.query(X)[1]]*q.uniform(.85,1.15,(len(X),1)),5,.18,-.05); s.write()
if __name__=='__main__': cat()
