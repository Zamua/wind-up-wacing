# The one who sleeps on the line. Everybody else in town is as long as a finger, this one is as long as a street is wide. Made standing, 15 at the shoulder, like everybody in beasts.py.
# python3 town_cat.py writes public/data/town_cat.bin and .json. src/open/town/cat.js moves it.
from beasts import *
class Soft(Beast):
    def hair(s,*a,**k): super().hair(*a,**k); s.F[-1]=s.F[-1][:,::-1]; c=s.C[-1].reshape(-1,5,3); m=c.mean(1,keepdims=True); s.C[-1]=(m+(c-m)*np.array((.35,.35,.6,.6,.75))[None,:,None]).reshape(-1,3)      # the blades show their fronts, and are soft at the root
TAIL=[(-12.6,0,14.2),(-17.6,0,15.6),(-22.6,0,16.6),(-27.4,0,17.2),(-32.0,0,17.6)]
def cat():
    s=Soft('town_cat'); RED,DARK,PALE,PINK='#c9702c','#8f4418','#f3e4cc','#d98f86'; mir=((-1,'R'),(1,'L'))
    for n,p in(('hip',(-8.6,0,12.6)),('chest',(5.6,0,12.4)),('neck',(8.6,0,14.6)),('head',(13.0,0,18.6)),('jaw',(14.6,0,17.0)),('eyes',(16.0,0,19.5)),('pup',(16.4,0,19.5))): s.bone(n,p)
    for i in range(4): s.bone('t%d'%i,TAIL[i])
    s.bone('ears',(12.4,0,21.2))   # one for both, there is room for twenty-four
    for sg,n in mir: s.bone('arm'+n,(6.4,sg*2.5,11.4)); s.bone('fore'+n,(4.8,sg*2.7,6.6)); s.bone('paw'+n,(6.0,sg*2.6,1.5)); s.bone('thigh'+n,(-7.6,sg*2.5,12.0)); s.bone('shin'+n,(-5.0,sg*2.9,7.0)); s.bone('foot'+n,(-10.2,sg*2.8,4.2))
    P=[(ell((4.6,0,12.4),(5.6,3.5,4.5)),RED,'chest'),(ell((-1.8,0,12.4),(7.2,3.6,4.1)),RED,None),(ell((-8.2,0,12.7),(5.2,3.6,4.2)),RED,'hip'),(ell((8.2,0,11.6),(2.6,2.6,3.4)),PALE,'chest'),(ell((-1.,0,9.7),(8.0,2.4,1.9)),PALE,None)]
    P+=[(cap((7.0,0,14.2),(11.4,0,17.2),3.3,2.9),RED,'neck'),(cap((9.4,0,13.2),(13.0,0,16.2),2.1,1.9),PALE,'neck')]
    P+=[(ell((13.2,0,19.0),(3.5,3.55,3.1)),RED,'head'),(ell((13.6,0,18.0),(3.2,3.7,2.3)),RED,'head')]+[(ell((16.2,sg*.95,17.7),(1.35,1.25,1.05)),PALE,'head',.7) for sg,_ in mir]+[(cap((15.0,0,19.6),(16.9,0,18.6),1.25,.75),RED,'head',.6),(ell((15.6,0,16.8),(1.4,1.3,.9)),PALE,'head',.6)]
    P+=[(ell((15.9,sg*1.75,19.45),(1.0,.95,.95)),'#4a2a1c',None,.25,'cut') for sg,_ in mir]
    for sg,n in mir:
        P+=[(cap((12.4,sg*1.9,21.0),(12.2,sg*2.7,24.2),1.55,.18),RED,'ears',.5),(ell((13.35,sg*2.25,22.1),(.55,.8,1.5),(sg*-.22,-.10,0)),PINK,'ears',.18)]
        P+=[(cap((6.4,sg*2.3,12.2),(4.9,sg*2.75,7.0),2.7,1.65),RED,'arm'+n,.9),(cap((4.9,sg*2.7,6.8),(5.8,sg*2.6,2.2),1.6,1.2),RED,'fore'+n,.6),(ell((6.7,sg*2.6,1.15),(2.1,1.6,1.15)),PALE,'paw'+n,.5)]+[(ell((8.1+(.2 if abs(q)<1 else 0),sg*2.6+q*.72,.85),(.8,.46,.72)),PALE,'paw'+n,.14) for q in(-1.5,-.5,.5,1.5)]
        P+=[(ell((-7.2,sg*2.5,10.4),(3.9,2.1,4.4),(0,.30,0)),RED,'thigh'+n,.9),(cap((-5.1,sg*2.8,7.2),(-10.0,sg*2.8,4.4),1.9,1.15),RED,'shin'+n,.6),(cap((-10.2,sg*2.8,4.2),(-9.2,sg*2.8,1.3),1.1,1.05),RED,'foot'+n,.4),(ell((-8.2,sg*2.8,1.05),(2.1,1.5,1.05)),PALE,'foot'+n,.5)]+[(ell((-6.8+(.2 if abs(q)<1 else 0),sg*2.8+q*.7,.8),(.75,.44,.7)),PALE,'foot'+n,.14) for q in(-1.5,-.5,.5,1.5)]
    g=s.grow(P,.46,.95,.85,2,1.0,.42); v,t,N,C,W=g
    # stripes: over the back, round the legs, an M on the forehead
    def tab(X,c):
        x,y,z=X.T; k=np.zeros(len(X)); body=(x<9.5)&(z>8.6); k=np.where(body,np.clip(np.sin(x*1.35+.35*np.abs(y)+.5*np.sin(z*.9))*2.2-.7,0,1)*np.clip((z-9.4)/2.,0,1),k); legs=(z<=8.6)&(z>2.6); k=np.where(legs,np.clip(np.sin(z*2.3)*2.-.8,0,1)*.9,k); hd=(x>11)&(z>19.6); k=np.where(hd,np.clip(np.cos(y*3.3)*2.2-1.1,0,1)*np.clip((z-19.9)/1.,0,1),k); ck=(x>11)&(z<=19.6)&(np.abs(y)>2.5); k=np.where(ck,np.clip(np.sin(z*3.+x*.8)*2.-1.,0,1),k); spine=np.clip(1-np.abs(y)/1.1,0,1)*(z>14.8)*(x<8); k=np.maximum(k,spine*.8); pale=np.clip((c[:,1]-.30)/.25,0,1); return k*(1-pale)
    kk=tab(v,C)[:,None]; C=C*(1-kk)+rgb(DARK)*kk; s.C[-1]=C; g=(v,t,N,C,W); tree=cKDTree(v)
    s.grow([(cap((14.4,0,16.5),(16.9,0,16.6),1.15,.8),PALE,'jaw')],.3,.4,.85,2,.6); s.ball((16.2,0,17.2),.9,'#5a2024','head',.5,0,(1.3,.9,.3))
    for sg,_ in mir: s.ball((15.78,sg*1.72,19.45),.98,'#a8c840','eyes',.04,2,(.8,1,1),20,14); s.ball((16.35,sg*1.82,19.45),.60,'#070504','pup',.04,2,(.55,.42,1.25),14,10)
    s.ball((17.45,0,18.45),.42,'#c9605c','head',.3,0,(.7,1.2,.8),12,8)
    # collar, with a bell on it
    n=26; ax=np.array((.62,0,.78)); u1=np.array((.78,0,-.62)); c=np.array((9.6,0,15.5)); ring=[c+3.55*(math.cos(a)*u1+math.sin(a)*np.array((0,.96,0))) for a in np.linspace(0,2*np.pi,n,endpoint=False)]; s.grow([(cap(ring[i],ring[(i+1)%n],.5),'#2a6fb8','neck') for i in range(n)],.25,.15,.5,1,1.); s.ball(c+4.3*u1,.95,'#d8a63a','neck',.2,0,(1,1,1),16,10)
    eye=np.array((15.9,1.75,19.45)); av=lambda X:np.linalg.norm(X*(1,0,1)+np.abs(X)*(0,1,0)-eye,axis=1)
    def length(X,Nn):
        x,y,z=X.T; h=np.clip((np.linalg.norm((X-(13.4,0,18.8))/(4.2,4.2,3.8),axis=1)-1)*2,0,1); L=1.35*h+.75*(1-h); L=np.where(x>15.4,.32,L); L=np.where(x>16.9,0,L); L=np.where((z>21.6)&(x>10),.5,L); L=np.where(z<7.,.75,L); L=np.where(z<3.,.4,L); L=np.where(z<1.2,0,L); L=np.where(av(X)<1.25,0,L); L=np.where((np.abs(np.abs(y)-3.4)<.8)&(x>11.6)&(x<14.6)&(z<18.8),1.7,L); d=(X-c)@ax; return np.where((np.abs(d)<.8)&(x>4)&(x<15)&(z>11),0,L)
    def comb(X,Nn):
        x,y,z=X.T; d=np.tile(np.array((-1.,0,-.35)),(len(X),1)); hd=(x>10.4)&(z>16); d[hd]=np.stack([np.full(hd.sum(),-.7),y[hd]*.12,(z[hd]-18.6)*.10],1); d[z<8]=(-.3,0,-1); e=(z>21.4)&(x>10); d[e]=(-.1,0,1); return d
    s.hair(g,6500,length,.42,comb,lambda X,Nn,q:C[tree.query(X)[1]]*q.uniform(.86,1.13,(len(X),1)),3,.20,-.03)
    # whiskers
    for sg,_ in mir: s.grow([(cap((16.6,sg*1.5,17.7+.35*i),(16.0-.5*i,sg*5.4,17.2+1.0*i),.045,.02),'#fff6e6','head') for i in range(3)],.10,.05,.5,0,1.)
    # the tail
    T=[]; [T.extend([np.array(TAIL[i])+(np.array(TAIL[i+1])-np.array(TAIL[i]))*u for u in np.linspace(0,1,3,endpoint=False)]) for i in range(4)]; T=np.array(T+[TAIL[4]]); rr=np.linspace(1.35,1.05,len(T)); own=lambda i:'t%d'%min(3,i//3); g2=s.grow([(cap(T[i],T[i+1],rr[i],rr[i+1]),(DARK if i%3==2 or i>9 else RED),own(i)) for i in range(len(T)-1)],.38,.4,.85,2,1.3,.3); kt=cKDTree(g2[0]); C2=g2[3]
    s.hair(g2,2000,lambda X,Nn:np.full(len(X),1.35),.5,lambda X,Nn:np.tile(np.array((-1.,0,.1)),(len(X),1)),lambda X,Nn,q:C2[kt.query(X)[1]]*q.uniform(.86,1.12,(len(X),1)),5,.42,-.1); s.write()
if __name__=='__main__': cat()
