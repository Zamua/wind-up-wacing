# The crow of the shops. Black, with blue and violet where the light catches it, a heavy beak, a shaggy throat, long wings with fingers at their ends. It has the bones of the town pigeon (pigeon.py), so src/open/pigeon.js moves both; src/open/square/crow.js says what a crow does with them.
# python3 crow.py writes public/data/square_crow.bin and .json. Made standing on the ground with both wings stretched out flat, folding is what the bones do.
from plume import *
INK,COAL,BACK,DARK='#15161c','#1d1f27','#20222c','#0e0f14'; BLUE,VIOLET='#212b46','#2b2540'; HORN,HORN2='#23242a','#17181d'; mir=((-1,'R'),(1,'L')); UP=np.array((0,0,1.7))      # UP: how much longer its legs are than those of a pigeon
SH=np.array((2.5,2.7,9.9))+UP; EL=SH+(-1.6,4.6,.2); WR=EL+(2.0,5.2,-.1); EYE=np.array((7.05,1.02,14.62))+UP; ER=.52; RIM=np.array((7.15,1.42,14.62))+UP; HD=np.array((6.1,0,14.1))+UP
def crow():
    s=Bird('square_crow'); b=lambda n,p:s.bone(n,np.array(p,float)+UP); b('body',(-.6,0,7.6)); b('n0',(3.6,0,9.2)); b('n1',(4.7,0,10.9)); b('n2',(5.3,0,12.4)); b('head',(5.8,0,13.6)); b('beak',(7.9,0,13.65)); b('tail',(-6.4,0,7.7))
    flip=lambda p,sg:np.array(p,float)*(1,sg,1); up_=lambda q:tuple(np.array(q,float)+UP)
    for sg,n in mir: s.bone('eye'+n,flip(EYE,sg)); s.bone('lid'+n,flip(EYE,sg)); s.bone('leg'+n,(-.2,sg*1.7,6.4)); s.bone('shank'+n,(-1.3,sg*1.85,3.7)); s.bone('foot'+n,(-.3,sg*1.9,.5)); s.bone('arm'+n,flip(SH,sg)); s.bone('fore'+n,flip(EL,sg)); s.bone('hand'+n,flip(WR,sg))
    # ---- body, neck and head in one skin: slim, held level, the neck as broad as the head
    P=[(ell(up_((-.8,0,7.7)),(6.2,3.25,3.05),(0,-.02,0)),INK,'body'),(ell(up_((2.4,0,7.9)),(3.6,3.15,3.2)),INK,'body'),(ell(up_((-5.0,0,7.6)),(3.6,2.3,1.9),(0,.05,0)),INK,'body')]
    P+=[(cap(up_((3.0,0,9.0)),up_((4.6,0,10.8)),2.95,2.5),INK,'n0',1.4),(cap(up_((4.6,0,10.8)),up_((5.2,0,12.3)),2.45,2.15),INK,'n1',1.0),(cap(up_((5.2,0,12.3)),up_((5.7,0,13.5)),2.10,1.90),INK,'n2',.8),(ell(HD,(2.35,1.72,1.72),(0,.10,0)),INK,'head',.7),(ell(up_((7.35,0,14.0)),(1.35,1.18,1.12),(0,.14,0)),INK,'head',.7)]
    P+=[(ell(flip(RIM+(0,.16,0),sg),(.62,.30,.58)),'#2b2c36',None,.2,'cut') for sg,_ in mir]
    for sg,n in mir: P+=[(ell((-.35,sg*1.75,5.9),(1.6,1.2,2.1),(0,.15,0)),INK,'leg'+n,1.0)]
    g=s.grow(P,.60,.9,.62,2,1.1,.6)
    # ---- the beak: long and heavy, its upper half bent down over the lower one, bristles at its root
    s.grow([(cap(up_((7.8,0,14.05)),up_((9.7,0,13.98)),.88,.70),HORN,'head'),(cap(up_((9.7,0,13.98)),up_((11.2,0,13.62)),.70,.42),HORN,'head',.4),(cap(up_((11.2,0,13.62)),up_((12.0,0,13.12)),.40,.13),HORN2,'head',.25)]+[(rbx(up_((9.8,0,12.98)),(2.6,1.2,.50),.05,(0,.06,0)),HORN,None,.10,'cut')],.26,.3,.24,1,1.,.12)
    s.grow([(cap(up_((7.8,0,13.38)),up_((9.8,0,13.30)),.66,.46),HORN2,'beak'),(cap(up_((9.8,0,13.30)),up_((11.4,0,13.22)),.44,.16),HORN2,'beak',.3)]+[(rbx(up_((9.6,0,14.02)),(2.8,1.2,.50),.05,(0,.05,0)),'#4a2426',None,.08,'cut')],.26,.2,.26,1,1.,.12); s.ball(up_((8.2,0,13.55)),.5,'#6a2a2c','head',.6,0,(1.9,.8,.22),8,4)
    for sg in(1,-1):
        for i in range(7): a=(i-3)*.24; s.quill(up_((7.75,sg*(.35+.10*(3-abs(i-3))),14.25+a*1.7-.15)),(1.,sg*(.10+.05*abs(i-3)),-.10+a*.10),(0,sg*.8,.6),1.05,.30,np.eye(len(s.B))[s.at['head']],DARK,3,-.04,.10)
    for sg,n in mir:
        e,o=flip(EYE,sg),unit((.40,sg*.90,.10)); s.ball(e,ER,'#3d2a1c','eye'+n,.06,0,(1,1,1),14,9); u=unit(np.cross(o,(0,0,1))); w=np.cross(u,o); a=np.linspace(0,2*np.pi,13)[:-1]
        def disc(r,h,col,rough,kind=0): R=ER+h; z=math.sqrt(R*R-r*r); X=np.r_[[e+o*R],[e+o*z+(u*math.cos(q)+w*math.sin(q))*r for q in a]]; W=np.zeros((13,len(s.B))); W[:,s.at['eye'+n]]=1; F=np.array([(0,1+i,1+(i+1)%12) for i in range(12)]); fn=np.cross(X[1]-X[0],X[2]-X[0]); F=F if fn@o>0 else F[:,::-1]; s.put(X,unit(X-e),rgb(col),rough,W,F,kind)
        disc(.30,.02,'#050405',.05,2); s.ball(e+o*(ER-.03)+w*.17*(1 if w[2]>0 else -1)+u*.11,.085,'#fffaf0','eye'+n,.4,0,(1,1,1),6,4)
        A,B_=np.meshgrid(np.linspace(0,2*np.pi,13),np.linspace(0,1.42,5),indexing='ij'); d=np.stack([np.sin(B_)*np.cos(A),np.sin(B_)*np.sin(A),np.cos(B_)],-1).reshape(-1,3)@eul(sg*.40,0,0).T; F=[f for i in range(12) for j in range(4) for f in((i*5+j,i*5+j+1,i*5+j+5),(i*5+j+1,i*5+j+6,i*5+j+5))]; W=np.zeros((len(d),len(s.B))); W[:,s.at['lid'+n]]=1; s.put(e+d*(ER+.06),d,rgb('#34363f')*np.repeat(np.linspace(1,.78,5)[None],13,0).reshape(-1,1),.6,W,F)
    # ---- black feet, three toes ahead and one behind
    for sg,n in mir:
        LG,TOE_='#26262b','#1c1c20'; c=np.array((-.2,sg*1.95,.36)); toes=[(sg*.05-.55,2.5),(sg*.05,3.1),(sg*.05+.55,2.5),(math.pi-sg*.2,2.0)]; tip=[c+np.array((math.cos(a)*l,math.sin(a)*l,-.10)) for a,l in toes]
        s.grow([(cap((-1.3,sg*1.85,4.4),(-.3,sg*1.92,.6),.46,.36),LG,'shank'+n,.3)]+[(cap(c+(0,0,.12),c+(t-c)*.55,.36,.34),LG,'foot'+n,.14) for t in tip]+[(cap(c+(t-c)*.5,t,.34,.24),TOE_,'foot'+n,.10) for t in tip]+[(cap(t,t+unit(t-c)*.62-np.array((0,0,.12)),.18,.06),'#0c0c0e','foot'+n,.05) for t in tip],.29,.2,.5,1,.45,.10)
    # ---- the small feathers: like scales on its back, long and shaggy at the throat, short and smooth on its head
    q_=lambda X:X-UP; far=type('',(),dict(uniform=lambda s,a,b,n:np.ones(n),normal=lambda s,a,b,n:np.zeros(n)))()
    def coat(X,Nn,q,C):
        x,y,z=q_(X).T; n=len(X); m=lambda c,k,col:c*(1-k[:,None])+rgb(col)*k[:,None]; c=np.tile(rgb(INK),(n,1)); c=m(c,np.clip((z-8.4)/1.6,0,1),COAL); sh=np.clip(.5+.5*np.sin(x*.9+z*.7)+q.normal(0,.25,n),0,1); c=m(c,.62*np.clip((z-7.6)/2,0,1)*sh,BLUE); c=m(c,.50*np.clip((z-7.6)/2,0,1)*(1-sh),VIOLET); return np.minimum(1,c*q.uniform(.90,1.12,(n,1)))
    def length(X,Nn): x,y,z=q_(X).T; L=np.where(z>12.9,.62,np.where((z>9.2)&(x>2.2),1.35,1.35)); L=np.where((x>7.9)&(z>12.2),0,L); return np.where(np.linalg.norm(np.c_[X[:,0],np.abs(y),X[:,2]]-RIM,axis=1)<.62,0,L)
    def comb(X,Nn): z=q_(X)[:,2]; h=np.clip((z-9)/2.5,0,1)[:,None]*(X[:,:1]>1.5); return np.array((-1.,0,-.12))*(1-h)+np.array((-.72,0,-.70))*h
    v,_,Nv,C0,_=g; eye_=np.linalg.norm(np.c_[v[:,0],np.abs(v[:,1]),v[:,2]]-RIM,axis=1)<.62; s.C[0]=np.where(eye_[:,None],C0,coat(v,Nv,far,C0)*.85); head=lambda X:q_(X)[:,2]>12.9; throat=lambda X:(q_(X)[:,2]>8.6)&(q_(X)[:,2]<12.9)&(X[:,0]>3.6)
    s.tiles(g,760,lambda X,Nn:np.where(head(X)|throat(X),0,length(X,Nn)),1.05,comb,coat,3,.05,.46,(.78,.96,1.10)); s.tiles(g,420,lambda X,Nn:np.where(head(X),length(X,Nn),0),.50,comb,coat,4,.04,.42,(.80,.96,1.08)); s.tiles(g,300,lambda X,Nn:np.where(throat(X),2.0,0),.62,comb,coat,5,.10,.46,(.70,.95,1.12))
    # ---- the wings
    nb=len(s.B)
    def own(y,n): y=y-SH[1]; e,w=EL[1]-SH[1],WR[1]-SH[1]; a=np.clip((y-e+.8)/1.6,0,1); h=np.clip((y-w+.7)/1.4,0,1); W=np.zeros(nb); W[s.at['arm'+n]]=1-a; W[s.at['fore'+n]]=a*(1-h); W[s.at['hand'+n]]=a*h; return W
    line=lambda y:np.array((np.interp(y,(SH[1],EL[1],WR[1],WR[1]+3),(SH[0],EL[0],WR[0],WR[0]-1.0)),y,np.interp(y,(SH[1],EL[1],WR[1],WR[1]+3),(SH[2],EL[2],WR[2],WR[2]-.1)))); G,P_,D=rgb(BACK),rgb(BLUE)*.55+rgb(COAL)*.5,rgb(DARK)
    band=lambda a,b,c0:(lambda u,q:c0*(1-.25*u)); hand_=lambda u,q:rgb('#1c2030')*(1-u)+D*u
    for sg,n in mir:
        m=lambda p:flip(p,sg); HE=line(WR[1]+2.8); UN=COAL
        s.grow([(cap(m(SH+(-.5,-.8,-.2)),m(EL+(-.2,0,-.2)),.62,.48),UN,'arm'+n),(ell(m((SH+EL)/2+(-1.3,0,-.50)),(2.3,2.9,.32)),UN,'arm'+n),(cap(m(EL+(-.2,0,-.2)),m(WR+(-.1,0,-.15)),.48,.40),UN,'fore'+n),(ell(m((EL+WR)/2+(-1.1,0,-.42)),(1.8,3.0,.30)),UN,'fore'+n),(cap(m(WR+(-.1,0,-.15)),m(HE+(0,0,-.1)),.42,.25),UN,'hand'+n)],.68,.42,.7,2,.9,.3)
        def row(ys,back,L,w,dz,fan,bend,paint,tone,seg,up=(0,0,1)):
            for i,y in enumerate(ys):
                a=fan(y); r=line(y)+(-back,0,dz-.007*i); s.quill(m(r),(-math.cos(a),sg*math.sin(a),-.02),up,L(y),w(y),own(y,n),G,seg,bend,.14,tone,.40,paint=paint(y))
        lo,e,w,hi=SH[1],EL[1],WR[1],WR[1]+2.9; fan=lambda y:np.interp(y,(lo,e,w,w+.8,hi),(-.10,.02,.14,.34,1.22)); LF=lambda y:np.interp(y,(lo,e,w,w+1.4,hi),(5.8,6.4,7.4,10.2,9.4)); wide=lambda a,b,c:(lambda y:np.interp(y,(lo,w,hi),(a,b,c)))
        row(np.r_[np.linspace(lo+.4,w-.3,10),np.linspace(w+.2,hi,9)],.8,LF,wide(1.65,1.6,.98),-.13,fan,-.035,lambda y:band(.62,.84,G) if y<w-.2 else hand_,(.62,.86,1.),6)
        row(np.linspace(lo-.1,hi-.3,15),.1,lambda y:LF(y)*(.62 if y<w else .50),wide(1.5,1.25,.85),.22,fan,-.05,lambda y:band(.60,.93,P_) if y<w-.4 else (lambda u,q:rgb('#20253a')),(.70,.90,1.02),5); row(np.linspace(lo-.4,hi-.4,15),-.1,lambda y:LF(y)*(.38 if y<w else .30),wide(1.5,1.2,.8),.40,fan,-.07,lambda y:(lambda u,q:P_),(.76,.94,1.03),3); row(np.linspace(lo-.5,hi-.5,14),-.55,lambda y:LF(y)*.26,wide(1.5,1.15,.75),.48,fan,-.14,lambda y:(lambda u,q:P_*.96),(.84,.98,1.),3); row(np.linspace(lo-.5,hi-.2,14),-.95,lambda y:1.9 if y<w else 1.4,wide(1.3,1.1,.75),-.20,lambda y:0,.30,lambda y:(lambda u,q:P_*.92),(.88,.98,1.),3,(.75,0,.66))
    # ---- the tail: long, its end round
    T=np.zeros(nb); T[s.at['tail']]=1; up=np.array((.12,0,1.)); end=lambda u,q:G*(1-u*.4)
    for i in range(12): a=(i/11-.5)*.50; s.quill((-6.0+abs(a)*.5,math.sin(a)*3.0,7.8+UP[2]-abs(i-5.5)*.045),(-math.cos(a),math.sin(a),-.02),up,9.4*(1-abs(a)*.62),1.55,T,G,6,.02,.10,(.66,.95,1.1),.42,.34,.93,end)
    for i in range(8): a=(i/7-.5)*.62; s.quill((-5.0,math.sin(a)*3.2,8.3+UP[2]-abs(a)*.5),(-math.cos(a),math.sin(a),-.06),up,3.8,1.5,T,COAL,3,.02,.14,(.80,1.,1.),.42)
    s.write()
if __name__=='__main__': crow()
