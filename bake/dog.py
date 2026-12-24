# The one who guards the building site: big, shaggy, and looking for somebody to play with. Made like everybody in beasts.py, standing, 37 at the shoulder.
# python3 dog.py writes public/data/site_dog.bin and .json. src/open/site/dog.js moves it.
from beasts import *
class Shaggy(Beast):
    def hair(s,*a,**k): super().hair(*a,**k); s.F[-1]=s.F[-1][:,::-1]      # the blades show their fronts
def dog():
    s=Shaggy('site_dog'); SAND,DARK,PALE,GREY='#b98a52','#4a3a30','#e6cfa4','#6f5a48'; mir=((-1,'R'),(1,'L'))
    for n,p in(('hip',(-16,0,31)),('chest',(8,0,31)),('neck',(13,0,36)),('head',(21,0,47)),('jaw',(24.5,0,43.6)),('eyes',(28.2,0,49.7)),('brow',(27.6,0,52.2)),('t0',(-23,0,35)),('t1',(-29.5,0,41)),('t2',(-33,0,49))): s.bone(n,p)
    for sg,n in mir: s.bone('ear'+n,(19.5,sg*5.6,53)); s.bone('arm'+n,(9.5,sg*6,29)); s.bone('fore'+n,(6,sg*6.6,18.5)); s.bone('paw'+n,(8.2,sg*6.4,4.2)); s.bone('thigh'+n,(-15,sg*5.4,29)); s.bone('shin'+n,(-11.5,sg*6.6,18)); s.bone('foot'+n,(-21,sg*6.4,10.8))
    P=[(ell((5,0,30.4),(14.5,8.8,11.4)),SAND,'chest'),(ell((5,0,35.4),(13,7.2,7.6)),DARK,'chest'),(ell((-6,0,30.8),(13,7.8,9.2)),SAND,None),(ell((-6,0,35.2),(13,6.8,6.2)),DARK,None),(ell((-16,0,31.2),(9.8,8.2,9.4)),SAND,'hip'),(ell((-16.5,0,35.2),(8.8,6.8,6.4)),DARK,'hip'),(ell((14.5,0,28.6),(5.6,6.6,8.4)),PALE,'chest')]
    P+=[(cap((9,0,35.5),(14.5,0,40),9.2,8.2),SAND,'neck'),(cap((13,0,38),(20,0,45.6),8.2,6.8),SAND,'neck'),(cap((8,0,39),(17.5,0,48),6.4,5.4),DARK,'neck'),(cap((15.5,0,34.5),(22,0,43),5.4,4.8),PALE,'neck')]
    P+=[(ell((21.2,0,48.6),(7.6,7.2,6.7)),SAND,'head'),(ell((19.5,0,51.4),(6.4,5.6,4.4)),GREY,'head'),(cap((25.5,0,47.0),(36.2,0,45.9),4.7,3.3),PALE,'head'),(cap((26,0,49.0),(34.5,0,47.6),3.0,2.2),SAND,'head')]+[(cap((27.6,sg*2.5,44.8),(34.6,sg*1.7,44.4),2.5,2.1),PALE,'head',1.) for sg,_ in mir]+[(ell((24.6,sg*4.6,46.4),(4.,2.6,3.6)),SAND,'head') for sg,_ in mir]
    P+=[(ell((27.9,sg*3.5,49.6),(1.7,1.6,1.6)),'#3a2a22',None,.5,'cut') for sg,_ in mir]
    for sg,n in mir:
        P+=[(cap((19.2,sg*5.6,53.2),(19.8,sg*8.4,51.6),2.6,2.6),GREY,'ear'+n,1.),(ell((20.6,sg*10.2,46.6),(4.,1.5,6.6),(sg*.22,-.10,0)),DARK,'ear'+n,1.)]
        P+=[(cap((9,sg*5.6,31),(6.2,sg*6.8,18.8),6.4,4.1),SAND,'arm'+n,2.),(cap((6.2,sg*6.7,18.6),(8.,sg*6.4,5.4),4.0,3.0),SAND,'fore'+n,1.2),(ell((9.4,sg*6.4,2.9),(4.6,3.6,2.9)),PALE,'paw'+n,1.)]+[(ell((12.3+(.5 if abs(q)<1 else 0),sg*6.4+q*1.75,2.),(1.9,1.05,1.75)),PALE,'paw'+n,.35) for q in(-1.5,-.5,.5,1.5)]
        P+=[(ell((-14.2,sg*5.4,25.6),(8.0,4.8,10.),(0,.30,0)),SAND,'thigh'+n,2.),(cap((-11.6,sg*6.5,18.4),(-20.6,sg*6.4,11.2),4.6,2.8),SAND,'shin'+n,1.4),(cap((-20.9,sg*6.4,10.8),(-19.4,sg*6.4,3.6),2.6,2.6),SAND,'foot'+n,1.),(ell((-17.6,sg*6.4,2.8),(4.6,3.5,2.8)),PALE,'foot'+n,1.)]+[(ell((-14.7+(.5 if abs(q)<1 else 0),sg*6.4+q*1.7,1.95),(1.8,1.0,1.7)),PALE,'foot'+n,.35) for q in(-1.5,-.5,.5,1.5)]
    g=s.grow(P,.96,2.2,.85,2,2.2,1.); v,t,N,C,W=g; tree=cKDTree(v)
    # the lower jaw is a piece of its own, or the mouth could not open. The tongue lies in it
    s.grow([(cap((24.5,0,42.6),(33.4,0,42.4),3.1,2.1),PALE,'jaw'),(cap((23,0,42.4),(26,0,42.4),3.6,3.),SAND,'jaw')],.6,.8,.85,2,1.); s.grow([(ell((29.4,0,44.4),(5.4,2.3,.9)),'#d9636a','jaw'),(ell((33.4,0,44.2),(2.4,2.0,.8)),'#e07a7e','jaw')],.45,.6,.35,2,1.); s.ball((31,0,45.0),2.6,'#3a1c1e','head',.6,0,(1.7,.8,.35))
    [s.ball((26.2+i*1.5,sg*(2.7-.12*i),44.7),.5,'#efe6d0','jaw',.3,0,(.8,.7,1.3),6,5) for sg,_ in mir for i in range(5)]
    [s.ball((28.5,sg*3.5,49.7),1.62,'#140c08','eyes',.03,2,(.9,1,1),18,12) for sg,_ in mir]; s.ball((38.8,0,47.4),2.15,'#0e0b0c','head',.16,0,(.85,1.12,.85),18,12)
    # collar and its tag
    n=30; ax=np.array((.62,0,.78)); u1=np.array((.78,0,-.62)); c=np.array((15.8,0,39.8)); ring=[c+8.7*(math.cos(a)*u1+math.sin(a)*np.array((0,1,0)))*(1,.96,1) for a in np.linspace(0,2*np.pi,n,endpoint=False)]; s.grow([(cap(ring[i],ring[(i+1)%n],1.05),'#c4281e','neck') for i in range(n)],.45,.3,.5,1,1.); s.ball(c+9.6*u1+np.array((.4,0,-2.2)),1.9,'#d8a63a','neck',.25,0,(.28,1,1),18,10)
    paws=np.array([dict(s.B)[k+n] for n in 'RL' for k in('paw','foot')]); eye=np.array((28.2,3.45,49.7)); av=lambda X:np.linalg.norm(X*(1,0,1)+np.abs(X)*(0,1,0)-eye,axis=1)
    def length(X,Nn):
        x,y,z=X.T; h=np.clip((np.linalg.norm((X-(21,0,48.6))/(9.5,8.6,8.6),axis=1)-1)*2,0,1); L=3.7*h+2.3*(1-h); L=np.where((x>26)&(z>40),1.5+1.3*np.clip((46-z)/3,0,1),L); L=np.where((x>31)&(z>46.4),.7,L); L=np.where(x>37,0,L); L=np.where((np.abs(y)>8.)&(z>40)&(x>14),3.2,L); L=np.where(z<24,2.7,L); L=np.where(z<9,1.7,L); L=np.where(z<4,0,L); L=np.where((z<26)&(z>18)&(x>-6)&(x<14)&(np.abs(y)<6),4.4,L); L=np.where(av(X)<2.7,0,L); d=(X-c)@ax; return np.where((np.abs(d)<1.7)&(x>4)&(x<27)&(z>27),0,L)
    def comb(X,Nn):
        x,y,z=X.T; d=np.tile(np.array((-1.,0,-.55)),(len(X),1)); hd=(x>17)&(z>41); d[hd]=(-.55,0,-.8); mz=(x>27)&(z>39)&(z<46.6); d[mz]=(.25,0,-1); d[(z<24)]=(-.35,0,-1); e=(np.abs(y)>8.)&(z>40)&(x>14); d[e]=(0,0,-1); return d
    tone=lambda X,Nn,q:C[tree.query(X)[1]]*q.uniform(.66,1.25,(len(X),1)); s.hair(g,5600,length,1.12,comb,tone,3,.26,-.05)
    # the brows say most of what it has to say
    b=s.grow([(ell((27.3,sg*3.5,52.7),(1.5,2.0,.9),(sg*-.25,0,0)),GREY,'brow') for sg,_ in mir],.45,.5,.85,1,1.); s.hair(b,200,lambda X,Nn:np.full(len(X),1.9),.62,lambda X,Nn:np.stack([np.full(len(X),1.),X[:,1]*.10,np.full(len(X),-.12)],1),lambda X,Nn,q:np.array([rgb('#7d6650'),rgb('#a3885f'),rgb('#5a4838')])[q.choice(3,len(X))],6,.35)
    # the tail: a plume
    T=np.array([(-22,0,34.5),(-25.5,0,37),(-28.6,0,40),(-31,0,43.6),(-32.6,0,47.4),(-33,0,51),(-32.4,0,54.5)]); own=('t0','t0','t0','t1','t1','t2'); rr=(3.2,2.9,2.7,2.5,2.2,1.8,1.2); g2=s.grow([(cap(T[i],T[i+1],rr[i],rr[i+1]),SAND,own[i]) for i in range(6)],.7,1.,.85,2,2.5); kt=cKDTree(T); Tn=np.gradient(T,axis=0); Tn/=np.linalg.norm(Tn,axis=1,keepdims=True); pal=np.array([rgb(q) for q in(SAND,'#c79a62',DARK,PALE)])
    s.hair(g2,900,lambda X,Nn:3.2+2.6*np.sin(np.pi*np.clip(kt.query(X)[1]/6*.9+.1,0,1)),1.0,lambda X,Nn:Tn[kt.query(X)[1]]*.8+Nn*.2+np.array((-.5,0,-.35)),lambda X,Nn,q:pal[q.choice(4,len(X),p=(.45,.25,.12,.18))]*q.uniform(.75,1.2,(len(X),1)),5,.45,-.1); s.write()
if __name__=='__main__': dog()
