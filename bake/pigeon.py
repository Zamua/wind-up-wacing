# The town pigeon. Grey, with a neck that shines green and purple, two dark bars on each wing, pink feet, and two round orange eyes that each look where they like.
# python3 pigeon.py writes public/data/bird_pigeon.bin and .json. src/open/pigeon.js moves it. Made standing on the ground with both wings stretched out flat, folding is what the bones do.
from plume import *
GREY,PALE,BACK,HEAD,DARK='#747e8c','#8d96a2','#8b95a2','#465262','#262a32'; GREEN,VIOLET,WINE='#158055','#74307f','#665a74'; PINK,ROSE='#df7078','#c9535d'; mir=((-1,'R'),(1,'L'))
SH=np.array((2.5,2.9,9.9)); EL=SH+(-1.5,4.3,.2); WR=EL+(1.9,4.7,-.1); EYE=np.array((6.72,.90,14.5)); ER=.80; RIM=np.array((6.92,1.52,14.5)); HD=np.array((6.0,0,14.2))
def pigeon():
    s=Bird('bird_pigeon'); s.bone('body',(-.6,0,7.6)); s.bone('n0',(3.6,0,9.2)); s.bone('n1',(4.7,0,10.9)); s.bone('n2',(5.3,0,12.4)); s.bone('head',(5.8,0,13.6)); s.bone('beak',(7.6,0,13.75)); s.bone('tail',(-6.6,0,7.9))
    flip=lambda p,sg:np.array(p,float)*(1,sg,1)
    for sg,n in mir: s.bone('eye'+n,flip(EYE,sg)); s.bone('lid'+n,flip(EYE,sg)); s.bone('leg'+n,(-.2,sg*1.8,5.0)); s.bone('shank'+n,(-1.3,sg*1.95,2.9)); s.bone('foot'+n,(-.3,sg*2.0,.5)); s.bone('arm'+n,flip(SH,sg)); s.bone('fore'+n,flip(EL,sg)); s.bone('hand'+n,flip(WR,sg))
    # ---- body, neck and head in one skin: a proud breast, a flat place on the back
    P=[(ell((-.8,0,7.7),(6.0,3.75,3.5),(0,-.10,0)),GREY,'body'),(ell((2.6,0,7.7),(3.9,3.6,3.75)),GREY,'body'),(ell((-5.0,0,7.6),(3.6,2.7,2.1),(0,.05,0)),GREY,'body'),(rbx((-1.6,0,9.7),(3.9,2.6,.95),.8),GREY,'body',1.2)]
    P+=[(cap((3.0,0,9.0),(4.6,0,10.8),3.25,2.55),GREY,'n0',1.4),(cap((4.6,0,10.8),(5.2,0,12.3),2.45,1.85),GREY,'n1',1.0),(cap((5.2,0,12.3),(5.7,0,13.5),1.80,1.62),GREY,'n2',.8),(ell(HD,(1.95,1.62,1.68)),HEAD,'head',.7),(ell((7.1,0,13.95),(1.15,1.10,1.05)),HEAD,'head',.6)]
    P+=[(rbx((-1.6,0,11.9),(3.2,1.75,1.05),.7),GREY,None,.9,'cut')]+[(ell(flip(RIM+(0,.24,0),sg),(.78,.40,.76)),'#cfc6c0',None,.2,'cut') for sg,_ in mir]
    for sg,n in mir: P+=[(ell((-.3,sg*1.9,4.6),(1.8,1.35,1.75)),GREY,'leg'+n,1.0)]
    g=s.grow(P,.60,.9,.75,2,1.1,.6)
    # ---- the beak: slim, a little hooked, with the white lumps at its root that town pigeons have
    s.grow([(cap((7.6,0,14.1),(9.2,0,13.85),.55,.32),'#4a4850','head'),(cap((9.2,0,13.85),(9.85,0,13.45),.34,.16),'#35333a','head',.2)]+[(ell((8.05,sg*.27,14.45),(.62,.36,.36),(0,.18,sg*.12)),'#efe9e4','head',.10) for sg,_ in mir],.26,.3,.42,1,1.,.12)
    s.grow([(cap((7.5,0,13.62),(9.3,0,13.50),.42,.20),'#54515a','beak'),(rbx((8.4,0,14.12),(2.0,.8,.42),.05),'#a8453c',None,.08,'cut')],.26,.2,.45,1,1.,.12); s.ball((7.9,0,13.80),.42,'#8a2f2c','head',.6,0,(1.9,.8,.22),8,4)
    for sg,n in mir:
        # the eye turns in its place, and the black in it with it
        e,o=flip(EYE,sg),unit((.42,sg*.90,.08)); s.ball(e,ER,'#f07a12','eye'+n,.10,0,(1,1,1),14,9); u=unit(np.cross(o,(0,0,1))); w=np.cross(u,o); a=np.linspace(0,2*np.pi,13)[:-1]
        def disc(r,h,col,rough,kind=0): R=ER+h; z=math.sqrt(R*R-r*r); X=np.r_[[e+o*R],[e+o*z+(u*math.cos(q)+w*math.sin(q))*r for q in a]]; W=np.zeros((13,len(s.B))); W[:,s.at['eye'+n]]=1; F=np.array([(0,1+i,1+(i+1)%12) for i in range(12)]); fn=np.cross(X[1]-X[0],X[2]-X[0]); F=F if fn@o>0 else F[:,::-1]; s.put(X,unit(X-e),rgb(col),rough,W,F,kind)
        disc(.37,.02,'#0b0809',.05,2); s.ball(e+o*(ER-.08)+w*.18*(1 if w[2]>0 else -1)+u*.12,.085,'#fffaf0','eye'+n,.4,0,(1,1,1),6,4)
        A,B_=np.meshgrid(np.linspace(0,2*np.pi,13),np.linspace(0,1.42,5),indexing='ij'); d=np.stack([np.sin(B_)*np.cos(A),np.sin(B_)*np.sin(A),np.cos(B_)],-1).reshape(-1,3)@eul(sg*.40,0,0).T; F=[f for i in range(12) for j in range(4) for f in((i*5+j,i*5+j+1,i*5+j+5),(i*5+j+1,i*5+j+6,i*5+j+5))]; W=np.zeros((len(d),len(s.B))); W[:,s.at['lid'+n]]=1; s.put(e+d*(ER+.07),d,rgb('#c2b8b4')*np.repeat(np.linspace(1,.78,5)[None],13,0).reshape(-1,1),.6,W,F)
    # ---- pink feet, three toes ahead and one behind, with dark nails
    for sg,n in mir:
        c=np.array((-.2,sg*2.05,.36)); toes=[(sg*.05-.62,2.35),(sg*.05,2.85),(sg*.05+.62,2.35),(math.pi-sg*.2,1.55)]; tip=[c+np.array((math.cos(a)*l,math.sin(a)*l,-.10)) for a,l in toes]
        s.grow([(cap((-1.3,sg*1.95,3.1),(-.3,sg*2.02,.6),.44,.36),PINK,'shank'+n,.3)]+[(cap(c+(0,0,.12),c+(t-c)*.55,.36,.34),PINK,'foot'+n,.14) for t in tip]+[(cap(c+(t-c)*.5,t,.35,.24),PINK,'foot'+n,.10) for t in tip]+[(cap(t,t+unit(t-c)*.42-np.array((0,0,.10)),.17,.07),'#3a3034','foot'+n,.05) for t in tip],.29,.2,.5,1,.45,.10)
    # ---- the small feathers. The neck has its own, smooth ones, that shine
    r_=np.random.RandomState(9); inneck=lambda X:(X[:,2]>9.0+.10*np.maximum(0,3.2-X[:,0])*3)&(X[:,0]>1.6+(X[:,2]-9)*.55)&(X[:,2]<13.0-.10*(X[:,0]-5))
    def grey(X,Nn,q,C):
        x,y,z=X.T; n=len(X); c=np.tile(rgb(GREY),(n,1)); m=lambda k,col:c*(1-k[:,None])+rgb(col)*k[:,None]; c=m(np.clip((z-8.6)/1.4,0,1)*(x<2.5),BACK); c=m(np.clip((6.4-z)/2.4,0,1),PALE); c=m(np.clip((-3.4-x)/1.4,0,1)*(z>7.4),'#d3d8dc'); c=m(np.clip((x-3.2)/2,0,1)*(z<9.6)*.55,WINE); c=m(((z>12.2)&(x>3.5)).astype(float),HEAD); return np.minimum(1,c*q.uniform(.90,1.08,(n,1)))
    def shine(X,Nn,q,C):
        z=X[:,2]; a=np.arctan2(X[:,1],X[:,0]-3.); k=np.clip((z-10.35)/1.1+.38*np.sin(a*3+1)+q.normal(0,.13,len(X)),0,1)[:,None]; c=rgb(VIOLET)*(1-k)+rgb(GREEN)*k; top=np.clip((z-12.3)/.7,0,1)[:,None]; low=np.clip((9.7-z)/.9,0,1)[:,None]; c=c*(1-top)+rgb(HEAD)*top; c=c*(1-low)+rgb(WINE)*low; return np.minimum(1,c*q.uniform(.80,1.2,(len(X),1)))
    def length(X,Nn):
        x,y,z=X.T; L=np.where(z>12.6,.52,1.15); L=np.where((x>7.55)&(z>12.6),0,L); L=np.where(np.linalg.norm(np.c_[x,np.abs(y),z]-RIM,axis=1)<.80,0,L); L=np.where((np.abs(y)<1.75)&(x>-4.4)&(x<1.2)&(z>10),0,L); return np.where(inneck(X),0,L)
    def comb(X,Nn): h=np.clip((X[:,2]-9)/2.5,0,1)[:,None]*(X[:,:1]>1.5); return np.array((-1.,0,-.14))*(1-h)+np.array((-.62,0,-.85))*h
    # the skin below has the same colours, for between the feathers it shows
    v,_,Nv,C0,_=g; far=type('',(),dict(uniform=lambda s,a,b,n:np.ones(n),normal=lambda s,a,b,n:np.zeros(n)))(); eye_=np.linalg.norm(np.c_[v[:,0],np.abs(v[:,1]),v[:,2]]-RIM,axis=1)<.78; s.C[0]=np.where(eye_[:,None],C0,np.where(inneck(v)[:,None],shine(v,Nv,far,C0),grey(v,Nv,far,C0))*.8)
    crown=lambda X,Nn:np.where(X[:,2]>12.6,length(X,Nn)*1.15,0); rest=lambda X,Nn:np.where(X[:,2]>12.6,0,length(X,Nn))
    s.tiles(g,620,rest,.95,comb,grey,3); s.tiles(g,420,crown,.46,comb,grey,4,.06); s.tiles(g,640,lambda X,Nn:np.where(inneck(X),.66,0),.56,comb,shine,5,.08,.26,(.62,.95,1.10))
    # ---- the wings
    nb=len(s.B)
    def own(y,n): y=y-SH[1]; e,w=EL[1]-SH[1],WR[1]-SH[1]; a=np.clip((y-e+.8)/1.6,0,1); h=np.clip((y-w+.7)/1.4,0,1); W=np.zeros(nb); W[s.at['arm'+n]]=1-a; W[s.at['fore'+n]]=a*(1-h); W[s.at['hand'+n]]=a*h; return W
    line=lambda y:np.array((np.interp(y,(SH[1],EL[1],WR[1],WR[1]+3),(SH[0],EL[0],WR[0],WR[0]-1.0)),y,np.interp(y,(SH[1],EL[1],WR[1],WR[1]+3),(SH[2],EL[2],WR[2],WR[2]-.1)))); G,P_,D=rgb(BACK),rgb(PALE),rgb(DARK)
    band=lambda a,b,c0:(lambda u,q:D if a<u<b else c0); hand_=lambda u,q:rgb('#59626e')*(1-u)+D*u
    for sg,n in mir:
        m=lambda p:flip(p,sg); HE=line(WR[1]+2.8); UN='#8f98a3'
        s.grow([(cap(m(SH+(-.5,-.8,-.2)),m(EL+(-.2,0,-.2)),.62,.48),UN,'arm'+n),(ell(m((SH+EL)/2+(-1.3,0,-.50)),(2.3,2.9,.32)),UN,'arm'+n),(cap(m(EL+(-.2,0,-.2)),m(WR+(-.1,0,-.15)),.48,.40),UN,'fore'+n),(ell(m((EL+WR)/2+(-1.1,0,-.42)),(1.8,3.0,.30)),UN,'fore'+n),(cap(m(WR+(-.1,0,-.15)),m(HE+(0,0,-.1)),.42,.25),UN,'hand'+n)],.68,.42,.7,2,.9,.3)
        def row(ys,back,L,w,dz,fan,bend,paint,tone,seg,up=(0,0,1)):
            for i,y in enumerate(ys):
                a=fan(y); r=line(y)+(-back,0,dz-.007*i); s.quill(m(r),(-math.cos(a),sg*math.sin(a),-.02),up,L(y),w(y),own(y,n),G,seg,bend,.14,tone,.55,paint=paint(y))
        lo,e,w,hi=SH[1],EL[1],WR[1],WR[1]+2.9; fan=lambda y:np.interp(y,(lo,e,w,w+.8,hi),(-.10,.02,.14,.34,1.22)); LF=lambda y:np.interp(y,(lo,e,w,w+1.4,hi),(5.2,5.7,6.3,8.2,7.6)); wide=lambda a,b,c:(lambda y:np.interp(y,(lo,w,hi),(a,b,c)))
        row(np.r_[np.linspace(lo+.4,w-.3,10),np.linspace(w+.2,hi,9)],.8,LF,wide(1.55,1.45,1.15),-.13,fan,-.035,lambda y:band(.62,.84,G) if y<w-.2 else hand_,(.62,.86,1.),6)
        row(np.linspace(lo-.1,hi-.3,15),.1,lambda y:LF(y)*(.62 if y<w else .50),wide(1.5,1.25,.85),.22,fan,-.05,lambda y:band(.60,.93,P_) if y<w-.4 else (lambda u,q:rgb('#727b87')),(.70,.90,1.02),5); row(np.linspace(lo-.4,hi-.4,15),-.1,lambda y:LF(y)*(.38 if y<w else .30),wide(1.5,1.2,.8),.40,fan,-.07,lambda y:(lambda u,q:P_),(.76,.94,1.03),3); row(np.linspace(lo-.5,hi-.5,14),-.55,lambda y:LF(y)*.26,wide(1.5,1.15,.75),.48,fan,-.14,lambda y:(lambda u,q:P_*.96),(.84,.98,1.),3); row(np.linspace(lo-.5,hi-.2,14),-.95,lambda y:1.9 if y<w else 1.4,wide(1.3,1.1,.75),-.20,lambda y:0,.30,lambda y:(lambda u,q:P_*.92),(.88,.98,1.),3,(.75,0,.66))
    # ---- the tail: a dark band before its end, and the white above its root
    T=np.zeros(nb); T[s.at['tail']]=1; up=np.array((.12,0,1.)); end=lambda u,q:D if .70<u<.93 else rgb('#69737f')
    for i in range(12): a=(i/11-.5)*.62; s.quill((-6.4+abs(a)*.5,math.sin(a)*3.4,8.0-abs(i-5.5)*.045),(-math.cos(a),math.sin(a),.02),up,6.3*(1-abs(a)*.12),1.35,T,G,6,.03,.10,(.66,.95,1.),.6,.30,.93,end)
    for i in range(8): a=(i/7-.5)*.62; s.quill((-5.6,math.sin(a)*3.6,8.45-abs(a)*.5),(-math.cos(a),math.sin(a),-.06),up,2.9,1.4,T,'#e3e6e9',3,.02,.14,(.80,1.,1.))
    s.write()
if __name__=='__main__': pigeon()
