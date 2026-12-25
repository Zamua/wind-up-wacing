# The sparrows of the neighborhood: a round little ball of feathers with a black bib. Same bones, same frame and nearly the same size as the pigeon (pigeon.py), so that pigeon.js can move them; life/birds.js makes them as small as they are.
# python3 sparrow.py writes public/data/bird_sparrow.bin and .json. There are always several at once, so it has far fewer feathers than the pigeon.
from plume import *
BUFF,BACK,CROWN,RUST,BIB,CHEEK,DARK='#b9ab98','#9a6a3e','#6f6a66','#7e3f1c','#1f1a18','#e6ded0','#33261c'; LEG='#c08a72'; mir=((-1,'R'),(1,'L'))
SH=np.array((2.5,2.9,9.4)); EL=SH+(-1.4,3.6,.2); WR=EL+(1.7,3.6,-.1); EYE=np.array((6.55,1.62,12.15)); HD=np.array((5.4,0,11.9))
def sparrow():
    s=Bird('bird_sparrow'); s.bone('body',(-.6,0,7.2)); s.bone('n0',(3.4,0,9.0)); s.bone('n1',(4.0,0,9.8)); s.bone('n2',(4.5,0,10.6)); s.bone('head',(5.0,0,11.3)); s.bone('beak',(7.5,0,11.5)); s.bone('tail',(-5.6,0,7.9))
    flip=lambda p,sg:np.array(p,float)*(1,sg,1)
    for sg,n in mir: s.bone('eye'+n,flip(EYE,sg)); s.bone('lid'+n,flip(EYE,sg)); s.bone('leg'+n,(-.2,sg*1.6,4.9)); s.bone('shank'+n,(-1.3,sg*1.75,2.9)); s.bone('foot'+n,(-.3,sg*1.8,.4)); s.bone('arm'+n,flip(SH,sg)); s.bone('fore'+n,flip(EL,sg)); s.bone('hand'+n,flip(WR,sg))
    P=[(ell((-.4,0,7.4),(5.4,3.9,3.7),(0,-.12,0)),BUFF,'body'),(ell((2.4,0,7.5),(3.7,3.8,3.9)),BUFF,'body'),(ell((-4.4,0,7.6),(2.8,2.1,1.8),(0,.05,0)),BUFF,'body')]
    P+=[(cap((3.0,0,8.8),(4.0,0,10.0),3.1,2.9),BUFF,'n0',1.4),(cap((4.0,0,10.0),(4.5,0,10.8),2.85,2.7),BUFF,'n1',1.),(cap((4.5,0,10.8),(5.0,0,11.6),2.7,2.6),BUFF,'n2',.8),(ell(HD,(2.55,2.35,2.25)),CROWN,'head',.7),(ell((6.6,0,11.6),(1.5,1.5,1.4)),CROWN,'head',.6)]
    for sg,n in mir: P+=[(ell((-.3,sg*1.6,4.6),(1.6,1.25,1.5)),BUFF,'leg'+n,1.0)]
    g=s.grow(P,.78,.9,.62,2,1.1,.6)
    s.grow([(cap((7.4,0,11.85),(9.15,0,11.45),.85,.16),'#3c3632','head')],.32,.3,.5,1,1.,.12); s.grow([(cap((7.4,0,11.35),(8.9,0,11.25),.55,.14),'#54483e','beak')],.30,.2,.5,1,1.,.12)
    for sg,n in mir:
        e,o=flip(EYE,sg),unit((.45,sg*.88,.12)); s.ball(e+o*.12,.58,'#120c0a','eye'+n,.05,2,(1,1,1),10,7); s.ball(e+o*.60+np.array((.16,0,.24)),.13,'#fffaf0','eye'+n,.4,0,(1,1,1),6,4)
        A,B_=np.meshgrid(np.linspace(0,2*np.pi,11),np.linspace(0,1.42,4),indexing='ij'); d=np.stack([np.sin(B_)*np.cos(A),np.sin(B_)*np.sin(A),np.cos(B_)],-1).reshape(-1,3)@eul(sg*.40,0,0).T; F=[f for i in range(10) for j in range(3) for f in((i*4+j,i*4+j+1,i*4+j+4),(i*4+j+1,i*4+j+5,i*4+j+4))]; W=np.zeros((len(d),len(s.B))); W[:,s.at['lid'+n]]=1; s.put(e+o*.10+d*.66,d,rgb('#6a5f56'),.6,W,F)
        c=np.array((-.2,sg*1.85,.28)); toes=[(sg*.05-.5,2.0),(sg*.05,2.5),(sg*.05+.5,2.0),(math.pi-sg*.2,1.5)]; tip=[c+np.array((math.cos(a)*l,math.sin(a)*l,-.12)) for a,l in toes]
        s.grow([(cap((-1.3,sg*1.75,3.1),(-.3,sg*1.82,.5),.30,.26),LEG,'shank'+n,.3)]+[(cap(c,t,.27,.15),LEG,'foot'+n,.12) for t in tip],.34,.2,.42,1,.45,.10)
    def coat(X,Nn,q,C):
        x,y,z=X.T; n=len(X); c=np.tile(rgb(BUFF),(n,1)); put=lambda m,col:c.__setitem__(m,rgb(col)); top=(z>8.3)&(x<3.4); put(top,BACK); streak=top&(np.sin(y*3.4+.6)>.25)&(x>-3.6); put(streak,DARK); put((x<-3.8)&(z>7.6),'#8b7a68')
        h=x>3.0+np.maximum(0,10.2-z)*.9; put(h&(z>9.4),CHEEK); put(h&(z>12.35),CROWN); put((z>10.3)&(x<4.6)&(z<13.4)&(np.abs(y)>.5)&(x>2.2),RUST); put((np.abs(z-12.2-.05*(6-x))<.55)&(x>4.6)&(x<6.9)&(np.abs(y)>1.4),RUST); bib=(x>4.6)&(z<11.35)&(z>7.9)&(np.abs(y)<1.15+.55*np.clip((z-8)/3,0,1)*1.2); put(bib,BIB); put((x>7.0)&(np.abs(y)<1.0)&(z<12.2),BIB); put((np.abs(z-11.85)<.35)&(x>6.7),BIB)
        return np.minimum(1,c*q.uniform(.86,1.10,(n,1)))
    v,_,Nv,C0,_=g; far=type('',(),dict(uniform=lambda s,a,b,n:np.ones(n)))(); s.C[0]=coat(v,Nv,far,C0)*.80
    ey=lambda X:np.linalg.norm(np.c_[X[:,0],np.abs(X[:,1]),X[:,2]]-EYE,axis=1)
    length=lambda X,Nn:np.where((ey(X)<.95)|(X[:,0]>7.35),0,np.where(X[:,2]>10.2,.80,1.25)); comb=lambda X,Nn:np.array((-1.,0,-.16))
    s.tiles(g,330,lambda X,Nn:np.where(X[:,2]>10.2,0,length(X,Nn)),1.12,comb,coat,3,.12); s.tiles(g,260,lambda X,Nn:np.where(X[:,2]>10.2,length(X,Nn),0),.80,comb,coat,4,.07)
    nb=len(s.B)
    def own(y,n): y=y-SH[1]; e,w=EL[1]-SH[1],WR[1]-SH[1]; a=np.clip((y-e+.8)/1.6,0,1); h=np.clip((y-w+.7)/1.4,0,1); W=np.zeros(nb); W[s.at['arm'+n]]=1-a; W[s.at['fore'+n]]=a*(1-h); W[s.at['hand'+n]]=a*h; return W
    line=lambda y:np.array((np.interp(y,(SH[1],EL[1],WR[1],WR[1]+3),(SH[0],EL[0],WR[0],WR[0]-1.0)),y,np.interp(y,(SH[1],EL[1],WR[1],WR[1]+3),(SH[2],EL[2],WR[2],WR[2]-.1)))); G,D,E_=rgb(BACK),rgb(DARK),rgb('#c59a66')
    edge=lambda c0:(lambda u,q:E_ if q!=0 else c0)
    for sg,n in mir:
        m=lambda p:flip(p,sg); HE=line(WR[1]+2.2); UN='#a89a88'
        s.grow([(cap(m(SH+(-.5,-.8,-.2)),m(EL+(-.2,0,-.2)),.6,.46),UN,'arm'+n),(ell(m((SH+EL)/2+(-1.2,0,-.45)),(2.1,2.4,.32)),UN,'arm'+n),(cap(m(EL+(-.2,0,-.2)),m(WR+(-.1,0,-.15)),.46,.38),UN,'fore'+n),(ell(m((EL+WR)/2+(-1.,0,-.4)),(1.6,2.3,.30)),UN,'fore'+n),(cap(m(WR+(-.1,0,-.15)),m(HE+(0,0,-.1)),.40,.24),UN,'hand'+n)],.9,.42,.5,1,.9,.3)
        def row(ys,back,L,w,dz,fan,bend,paint,tone,seg,up=(0,0,1)):
            for i,y in enumerate(ys): a=fan(y); r=line(y)+(-back,0,dz-.007*i); s.quill(m(r),(-math.cos(a),sg*math.sin(a),-.02),up,L(y),w(y),own(y,n),G,seg,bend,.14,tone,.55,paint=paint(y))
        lo,e,w,hi=SH[1],EL[1],WR[1],WR[1]+2.3; fan=lambda y:np.interp(y,(lo,e,w,w+.8,hi),(-.10,.02,.14,.34,1.15)); LF=lambda y:np.interp(y,(lo,e,w,w+1.2,hi),(4.6,4.9,5.4,6.6,6.0)); wide=lambda a,b,c:(lambda y:np.interp(y,(lo,w,hi),(a,b,c)))
        row(np.r_[np.linspace(lo+.4,w-.3,7),np.linspace(w+.2,hi,6)],.8,LF,wide(1.9,1.7,1.3),-.13,fan,-.035,lambda y:edge(rgb('#4a3626')),(.70,.92,1.),4)
        row(np.linspace(lo-.1,hi-.3,9),.1,lambda y:LF(y)*(.60 if y<w else .48),wide(2.1,1.6,1.1),.22,fan,-.05,lambda y:(lambda u,q:rgb('#efe6d6') if u>.86 and y<w else (E_ if q else D)),(.76,.94,1.),4); row(np.linspace(lo-.5,hi-.5,8),-.55,lambda y:LF(y)*.34,wide(2.2,1.7,1.1),.44,fan,-.12,lambda y:(lambda u,q:rgb(RUST)),(.80,.98,1.05),2)
    T=np.zeros(nb); T[s.at['tail']]=1; up=np.array((.12,0,1.))
    for i in range(7): a=(i/6-.5)*.40; s.quill((-5.0+abs(a)*.5,math.sin(a)*2.6,8.0-abs(i-3)*.05),(-math.cos(a),math.sin(a),.06),up,5.6*(1-abs(a)*.1),1.3,T,'#5a4632',4,.03,.10,(.7,.95,1.),.6,.30,.93)
    s.write()
if __name__=='__main__': sparrow()
