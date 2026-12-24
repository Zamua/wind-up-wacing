# The child in the yellow boots: raincoat with a pointed hood, boots much too big, a red bucket. python3 kid.py writes public/data/park_kid.bin and .json, src/open/park/kid.js moves it.
# pip install fast-simplification. Every material is a skin of its own, sculpted fine and then made simpler, so that the edges between the colours stay sharp. Bones as in beasts.py postie(), and tip (of the hood), hem (of the coat), jaw, brows and the fingers of the right hand.
from beasts import *
from scipy.ndimage import map_coordinates
from scipy.optimize import brentq
import fast_simplification as simple
v3=lambda *a:np.array(a,float)
def field(parts,k,P):
    F=np.full(P.shape[:-1],1e3)
    for sh,c,b,*o in parts:
        kk=o[0] if o and o[0] is not None else k; d=sh[0](P)
        if len(o)>1 and o[1]=='cut': h=np.clip(.5-.5*(F+d)/kk,0,1); F=F*(1-h)-d*h+kk*h*(1-h)
        else: h=np.clip(.5+.5*(F-d)/kk,0,1); F=F*(1-h)+d*h-kk*h*(1-h)
    return F
def fold(sh,c,ax,wave,amp,wide,twist=.6):
    """the same shape with creases across ax around the place c, where the cloth bends"""
    c,ax=np.array(c,float),np.array(ax,float); ax/=np.linalg.norm(ax)
    def f(P): q=P-c; u=q@ax; w=q-u[...,None]*ax; a=np.arctan2(w[...,1],w[...,0]); return sh[0](P)-amp*np.cos(u/wave*2*np.pi+twist*np.sin(a*2+u)+a*.5)*np.exp(-(u/wide)**2)
    return f,sh[1]-amp,sh[2]+amp
def ring(c,ax,R,r):
    def f(P): q=P-c; u=q@ax; return np.hypot(u,np.linalg.norm(q-u[...,None]*ax,axis=-1)-R)-r
    return f,c-R-r,c+R+r
def beyond(c,ax,far=5.): return (lambda P:-((P-c)@ax)),c-far,c+far      # everything on the other side of a plane
class Doll(Beast):
    def __init__(s,name): super().__init__(name); s.S=[]
    def shell(s,parts,res,tris,k=.6,rough=.8,paint=None,soft=.9,csoft=.10,shade=1.,agg=5,trim=None): s.S.append(dict(parts=parts,res=res,tris=tris,k=k,rough=rough,paint=paint,soft=soft,csoft=csoft,shade=shade,agg=agg,trim=trim))
    def solid(s,P): return np.min([field(q['parts'],q['k'],P) for q in s.S],0)
    def bake(s,lo,hi,res=.55,dark=(.30,.26,.20),reach=(.8,2.0,4.4)):
        lo,hi=v3(*lo),v3(*hi); n=np.ceil((hi-lo)/res).astype(int)+1; A=[]
        G=np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*res for i in range(3)],indexing='ij'),-1); s.all=s.solid(G); at=lambda p:map_coordinates(s.all,((p-lo)/res).T,order=1,mode='nearest')
        s.ao=lambda v,N:1-sum(w*np.clip((d-at(v+N*d))/d,0,1.2) for d,w in zip(reach,dark))
        for q in s.S:
            P,r=q['parts'],q['res']; a=np.min([p[0][1] for p in P if len(p)<5],0)-r*3; e=np.max([p[0][2] for p in P if len(p)<5],0)+r*3; m=np.ceil((e-a)/r).astype(int)+1; F=field(P,q['k'],np.stack(np.meshgrid(*[a[i]+np.arange(m[i])*r for i in range(3)],indexing='ij'),-1)); v,t,_,_=marching_cubes(F,0.,spacing=(r,)*3); vol=np.einsum('ij,ij->i',v[t[:,0]],np.cross(v[t[:,1]],v[t[:,2]])).sum(); t=t if vol>0 else t[:,::-1]
            v,t=simple.simplify(v.astype(np.float32),t.astype(np.int32),target_count=q['tris'],agg=q['agg']) if len(t)>q['tris'] else (v,t); v=v.astype(float); sd=lambda p:map_coordinates(F,(p/r).T,order=1,mode='nearest'); N=np.stack([sd(v+x)-sd(v-x) for x in np.eye(3)*r],1); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; v=v+a
            if q['trim'] is not None: keep=~q['trim'](v[t].mean(1)); t=t[keep]; u,i=np.unique(t,return_inverse=True); t=i.reshape(-1,3); v,N=v[u],N[u]
            C=np.zeros((len(v),3)); cw=np.zeros(len(v)); W=np.zeros((len(v),len(s.B)))
            for sh,c,b,*o in P:
                if len(o)>1 and o[1]=='cut' and c is None: continue
                d=np.maximum(np.abs(sh[0](v)) if len(o)>1 and o[1]=='cut' else sh[0](v),0)
                if c is not None: g=np.exp(-d/q['csoft']); C+=g[:,None]*rgb(c); cw+=g
                if b is not None: W[:,s.at[b]]=np.maximum(W[:,s.at[b]],np.exp(-d/q['soft']))
            C/=np.maximum(cw,1e-12)[:,None]; C=q['paint'](v,N,C) if q['paint'] else C; l=np.clip(s.ao(v,N),.16,1)[:,None]; l=1-(1-l)*q['shade']; s.put(v,N,C*l,q['rough'],W+1e-7,t); A.append(len(t))
        return A
    def lathe(s,prof,c,seg,col,bone,rough,tilt=(0,0,0)):
        """turned on the wheel: profile (radius, height) from the outside bottom up and over the rim to the inside"""
        p=np.array(prof,float); m=len(p); a=np.linspace(0,2*np.pi,seg+1); R=eul(*tilt); d=np.gradient(p,axis=0); nn=np.c_[d[:,1],-d[:,0]]; nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; X=np.stack([np.outer(np.cos(a),p[:,0]),np.outer(np.sin(a),p[:,0]),np.tile(p[:,1],(seg+1,1))],-1).reshape(-1,3); N=np.stack([np.outer(np.cos(a),nn[:,0]),np.outer(np.sin(a),nn[:,0]),np.tile(nn[:,1],(seg+1,1))],-1).reshape(-1,3); i=(np.arange(seg)[:,None]*m+np.arange(m-1)).ravel(); t=np.r_[np.c_[i,i+m,i+m+1],np.c_[i,i+m+1,i+1]]; W=np.zeros((len(X),len(s.B))); W[:,s.at[bone]]=1; C=np.tile(np.array([rgb(x) for x in col] if isinstance(col,list) else [rgb(col)]*m),(seg+1,1)); s.put(X@R.T+v3(*c),N@R.T,C,rough,W,t); return len(t)
    def tube(s,pts,r,seg,col,bone,rough):
        p=np.array(pts,float); m=len(p); d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); u=np.cross(d,v3(.13,.98,.11)); u/=np.linalg.norm(u,axis=1,keepdims=True); w=np.cross(d,u); a=np.linspace(0,2*np.pi,seg,endpoint=False); r=np.broadcast_to(r,(m,)); N=(u[:,None]*np.cos(a)[:,None]+w[:,None]*np.sin(a)[:,None]).reshape(-1,3); X=np.repeat(p,seg,0)+N*np.repeat(r,seg)[:,None]; i,j=np.meshgrid(np.arange(m-1),np.arange(seg),indexing='ij'); i,j=i.ravel(),j.ravel(); q=(j+1)%seg; t=np.r_[np.c_[i*seg+j,i*seg+q,(i+1)*seg+q],np.c_[i*seg+j,(i+1)*seg+q,(i+1)*seg+j]]; W=np.zeros((len(X),len(s.B)))
        for k,b in enumerate(bone if isinstance(bone,list) else [bone]*m): W[k*seg:(k+1)*seg,s.at[b]]=1
        s.put(X,N,rgb(col),rough,W,t); return len(t)
def kid():
    s=Doll('park_kid'); COAT,IN,SK,TR,BT,SO,RED,HAIR,CREAM='#f2b616','#c98d12','#e9b08c','#34588f','#e6a408','#4a3322','#cf2a1c','#8a4a1e','#f4ead2'
    J=dict(thigh=(0,3.0,19.6),shin=(.5,3.25,12.4),foot=(0,3.6,4.3),arm=(0,5.9,34.0),fore=(-.6,8.5,27.6),hand=(.4,9.6,21.6)); HD=v3(.6,0,43.4)
    s.bone('hip',(0,0,20.5)); s.bone('chest',(0,0,28.5)); s.bone('head',(.2,0,38.0)); s.bone('bag',(.5,9.6,19.0)); s.bone('tip',(-2.2,0,50.2)); s.bone('hem',(0,0,22.5)); s.bone('jaw',(6.0,0,40.75))
    for sg,n in((-1,'R'),(1,'L')): [s.bone(a+n,(x,sg*y,z)) for a,(x,y,z) in J.items()]; s.bone('eye'+n,(5.75,sg*2.2,44.1)); s.bone('brow'+n,(5.7,sg*2.3,46.2))
    s.bone('gripR',(.5,-10.2,19.2)); LR=((-1,'R'),(1,'L'))
    # ---- the coat: wide at the hem and hollow, for you look up into it from below
    P=[(cap((0,0,33.2),(0,0,27.),5.0,6.2),COAT,'chest',1.5),(cap((0,0,27.),(.2,0,20.5),6.1,7.5),COAT,'hip',1.5),(cap((.2,0,20.5),(.2,0,16.),7.4,8.9),COAT,'hem',1.2),(cap((.1,-2.8,34.4),(.1,2.8,34.4),3.1),COAT,'chest',1.6)]
    P+=[(rbx((7.0,0,25.5),(.5,1.15,9.6),.35,(0,-.17,0)),COAT,None,.25)]
    for sg,n in LR: P+=[(rbx((5.7,sg*4.5,21.4),(.75,2.0,1.7),.5,(0,-.12,sg*.62)),COAT,'hip',.12),(rbx((6.2,sg*4.75,23.3),(.75,2.2,.55),.35,(0,-.12,sg*.62)),COAT,'hip',.10)]
    P+=[(rbx((0,0,6.4),(14,14,10.0),.1),IN,'hem',.12,'cut'),(cap((.2,0,12.),(.2,0,18.0),8.0,6.4),IN,'hem',.2,'cut')]
    # the sleeves are skins of their own, or the coat would stretch along with a lifted arm like a bat's wing
    def sleeve(sg,n):
        a,e,h=[v3(J[q][0],sg*J[q][1],J[q][2]) for q in('arm','fore','hand')]; d=(h-e)/np.linalg.norm(h-e); A=[(ell(a+v3(0,-sg*.3,.15),(3.1,3.0,3.0)),COAT,'arm'+n),(fold(cap(a,e,3.05,2.75),e+(a-e)*.12,a-e,1.5,.20,2.6),COAT,'arm'+n,1.0),(fold(cap(e,h+(e-h)*.10,2.7,2.55),e,e-h,1.5,.20,2.8),COAT,'fore'+n,.9),(ring(h+d*-.45,d,2.45,.52),COAT,'fore'+n,.25),(beyond(h-d*.35,d),IN,'fore'+n,.10,'cut'),(cap(h+d*3,h-d*2.0,2.0,1.95),IN,'fore'+n,.15,'cut')]; s.shell(A,.30,780,1.0,.30,None,1.3,.08)
    def coat(v,N,C):
        k=np.exp(-((v[:,2]-17.6)/.16)**2)*(np.hypot(v[:,0],v[:,1])>6)*.25; C=C*(1-k[:,None]); return C
    s.shell(P,.36,1500,1.0,.30,coat,1.5,.08); [sleeve(sg,n) for sg,n in LR]
    # ---- the hood stands around the face, with a thick rim, and ends in a point that nods
    out=[(ell((.1,0,44.1),(7.5,7.35,7.7)),COAT,'head'),(cap((-1.7,0,49.8),(-4.8,0,55.3),3.4,.75),COAT,'tip',2.6),(ell((-.4,0,37.2),(5.6,5.9,2.5)),COAT,'chest',1.8)]
    edge=lambda Q:Q[...,0]-4.55-.10*(Q[...,2]-44); room=ell((.4,0,43.9),(6.75,6.6,6.75)); inf=(v3(-9,-9,35),v3(9,9,53)); gone=(lambda Q:np.maximum(-edge(Q),np.linalg.norm((Q-v3(4.5,0,43.8))/v3(9,6.6,5.7),axis=-1)*6-6),*inf)
    rim=(lambda Q:np.hypot(edge(Q),(np.hypot(Q[...,1]/5.85,(Q[...,2]-43.9)/6.0)-1)*5.9)-.62,v3(2,-7,37),v3(6,7,51))
    s.shell([*out,(room,IN,'head',.25,'cut'),(gone,IN,'head',.2,'cut'),(rim,COAT,'head',.3)],.34,1660,2.0,.30,lambda v,N,C:C*(1-.3*np.exp(-(v[:,1]/.13)**2)*(N[:,2]>-.2)*(v[:,0]<4.0))[:,None],1.6,.08)
    # ---- the face
    face=[(ell(HD,(5.5,5.6,5.6)),SK,'head'),(ell((3.7,0,40.6),(2.9,3.3,2.3)),SK,'head',1.2),(cap((.2,0,34),(.4,0,39),2.6,2.8),SK,'head',.8)]+[(ell((3.75,sg*3.0,41.6),(2.35,2.2,2.0)),SK,'head',.8) for sg in(1,-1)]+[(ell((6.55,0,42.75),(.95,.92,.78)),SK,'head',.35),(ell((5.0,0,39.2),(1.05,1.35,.85)),SK,'head',.5)]+[(ell((6.5,sg*2.2,44.2),(1.1,1.05,1.15)),SK,'head',.6,'cut') for sg in(1,-1)]
    def skin(v,N,C):
        red=sum(np.exp(-(((v-v3(5.3,sg*3.55,41.7))/v3(1.9,1.55,1.35))**2).sum(1)) for sg in(1,-1)); nose=np.exp(-(((v-v3(7.3,0,42.8))/v3(.9,1.0,.8))**2).sum(1)); return C*(1-np.outer(np.clip(red*.85+nose*.45,0,1),1-v3(.88,.34,.30)))
    s.shell(face,.26,2100,.6,.62,skin,2.0,.2,.8,agg=4,trim=lambda c:(c[:,0]<-1.2)|(c[:,2]<35.5)); fs=lambda p:field(face,.6,p)
    # ---- hair that comes out from under the hood
    q=np.random.RandomState(4); H=[]; at_=lambda x,y,z:float(fs(v3(x,y,z)[None])[0]); on=lambda y,z,o=.06:v3((brentq(at_,1.2,9.,args=(y,z)) if at_(1.2,y,z)<0 else 1.2)+o,y,z)      # where the skin of the face is
    for i,y in enumerate(np.linspace(-4.1,4.1,10)):
        way=.8 if y>-1.2 else -.8; dn=q.uniform(1.5,2.4)-abs(y)*.10; L=[on(np.clip(y*(1-.06*u)+way*u*u*1.3,-4.6,4.6),48.7-abs(y)**1.6*.10-dn*u,.30-.16*u) for u in np.linspace(0,1,6)]; H+=[(cap(L[j],L[j+1],.86-.13*j,.86-.13*(j+1)),HAIR,'head',.10) for j in range(5)]
    s.shell(H,.22,900,.10,.55,lambda v,N,C:C*(.95+.22*np.sin(v[:,1]*8+v[:,2]*2.2))[:,None],1.,.1)
    # ---- hands: the right one open enough for a toy car, the left one shut around the handle
    def hand(sg,n):
        h=v3(J['hand'][0],sg*J['hand'][1],J['hand'][2]); o=lambda x,y,z:h+v3(x,sg*y,z); P=[(cap(o(0,0,1.4),o(.05,0,-.4),1.25,1.2),SK,'hand'+n,.5),(rbx(o(.05,.15,-1.7),(1.65,.85,1.35),.75),SK,'hand'+n,.5)]
        for x in(-1.2,-.40,.42,1.18): r=.52-.05*abs(x); P+=[(cap(o(x,.35,-2.6),o(x*1.03,.55,-4.0),r,r*.96),SK,'grip'+n,.16),(cap(o(x*1.03,.55,-4.0),o(x,-.05,-5.1),r*.96,r*.86),SK,'grip'+n,.10)] if n=='R' else [(cap(o(x,.45,-2.5),o(x,.30,-3.4),r,r),SK,'hand'+n,.14),(cap(o(x,.30,-3.4),o(x,-.75,-3.3),r,r*.9),SK,'hand'+n,.10)]
        P+=[(cap(o(1.25,-.35,-1.1),o(1.55,-1.25,-2.4),.66,.58),SK,'hand'+n,.3),(cap(o(1.55,-1.25,-2.4),o(1.45,-1.35,-3.7),.56,.46),SK,'hand'+n,.12)] if n=='R' else [(cap(o(1.35,-.2,-1.2),o(1.5,-1.0,-2.5),.66,.56),SK,'hand'+n,.3),(cap(o(1.5,-1.0,-2.5),o(.6,-1.35,-3.1),.55,.46),SK,'hand'+n,.12)]
        s.shell(P,.17,580,.3,.62,lambda v,N,C:C*(1-np.outer(np.exp(-((v[:,2]-(h[2]-5.0))/.9)**2)*.35+.12,1-v3(.95,.55,.48))),.35,.1,.8,agg=4)
    [hand(sg,n) for sg,n in LR]
    # ---- trousers, only a little of them
    for sg,n in LR: s.shell([(cap((0,sg*3.0,20.2),(.5,sg*3.25,12.8),2.7,2.5),TR,'thigh'+n),(cap((.5,sg*3.25,13.2),(.4,sg*3.3,9.6),2.6,2.4),TR,'shin'+n,.5)],.45,220,.6,.85)
    # ---- boots: a wide shaft, a toe like a loaf, a rim and a thick brown sole. Seen from the ground they are most of what there is
    for sg,n in LR:
        y=sg*3.6; B=[(cap((.45,sg*3.3,13.2),(-.15,y,6.2),3.30,3.05),BT,'shin'+n,.8),(cap((-.6,y,5.6),(-.3,y,3.6),3.25,3.35),BT,'foot'+n,1.2),(ell((3.4,y+sg*.15,3.4),(5.4,3.15,2.7)),BT,'foot'+n,1.6),(ell((6.3,y+sg*.35,3.5),(3.55,3.35,2.95)),BT,'foot'+n,1.0),(cap((.5,sg*3.3,13.75),(.47,sg*3.3,13.3),3.55,3.55),BT,'shin'+n,.12),(rbx((2,y,-3.4),(14,7,4.4),.1),SO,'foot'+n,.1,'cut'),(rbx((.5,sg*3.3,19.4),(6,3.35,5.4),.1),BT,'shin'+n,.10,'cut'),(cap((.5,sg*3.3,17),(.45,sg*3.3,11.2),2.85,2.7),'#8a5f0a','shin'+n,.12,'cut')]
        s.shell(B,.28,1150,1.0,.10,lambda v,N,C:C*(1-.35*np.exp(-((v[:,2]-12.55)/.14)**2)*(np.hypot(v[:,0]-.4,v[:,1]-sg*3.3)>2.95))[:,None],1.1,.08,.75)
        S=[(ell((-.5,y,.95),(4.0,3.65,1.5)),SO,'foot'+n),(ell((6.2,y+sg*.35,.95),(4.15,3.8,1.5)),SO,'foot'+n,1.6),(rbx((2.8,y+sg*.1,.95),(4.4,3.3,1.0),.6),SO,'foot'+n,.8),(rbx((2,y,-3.0),(14,7,3.0),.05),SO,'foot'+n,.1,'cut'),(rbx((2,y,5.05),(14,7,3.4),.05),SO,'foot'+n,.2,'cut')]+[(rbx((x,y,0),(.32,6,.36),.1),SO,'foot'+n,.08,'cut') for x in(-2.9,-1.4,.1,4.6,6.1,7.6)]
        s.shell(S,.24,440,.6,.72)
    n=s.bake((-12,-15,-2),(14,15,59))
    # ---- what is put on: eyes, brows, mouth, buttons, cords, bucket
    for sg,m in LR:
        s.ball((5.55,sg*2.2,44.05),.92,'#140a07','eye'+m,.16,0,(.62,.86,1.12),12,8); s.ball((6.06,sg*2.2+.27,44.42),.19,'#fffaf0','eye'+m,.4,0,(.5,1,1),6,3); s.tube([on(sg*(1.2+u*2.1),46.0+.42*math.sin(u*2.6)-.1*u,.05) for u in np.linspace(0,1,7)],[.08,.20,.25,.25,.22,.15,.05],6,'#6e3a18','brow'+m,.8)
    U=np.linspace(-1,1,13); s.tube([on(u*1.85,40.75+.62*u*u,.02) for u in U],np.clip(.17-.10*U**4,.03,1),6,'#7c2a22','head',.6)
    # the mouth: its upper edge belongs to the head, and the further down, the more it goes with the jaw. Jaw 2.05 higher: shut
    rows=7; X=[];C=[];O=[]
    for i in range(rows+1):
        for u in U: k=i/rows; top=40.75+.62*u*u; dep=2.05*math.sqrt(max(0,1-abs(u)**2.4)); z=top-dep*k; X.append(on(u*1.72,z,.09)); O.append(dep*k/2.05); C.append(rgb('#f6eee0') if .02<k<.24 and abs(u)<.8 else rgb('#d8606a') if k>.62 and abs(u)<.72 else rgb('#5c1518'))
    X=np.array(X); C=np.array(C); m=len(U); i=(np.arange(rows)[:,None]*m+np.arange(m-1)).ravel(); t=np.r_[np.c_[i,i+m,i+m+1],np.c_[i,i+m+1,i+1]]; O=np.array(O); W=np.zeros((len(X),len(s.B))); W[:,s.at['jaw']]=O**(1/1.6); W[:,s.at['head']]=(1-O)**(1/1.6); s.put(X,np.tile(v3(1,0,0),(len(X),1)),C,.5,W,t)      # put() takes weights to the power of 1.6
    cs=lambda p:field(P,1.0,p); front=lambda y,z,o:(lambda X:v3(X[np.nonzero(cs(np.c_[X,np.full(len(X),y),np.full(len(X),z)])<0)[0][0]]+o,y,z))(np.arange(14,3,-.02))
    for z,b in((33.0,'chest'),(29.4,'chest'),(25.8,'hip'),(22.2,'hip')): s.ball(front(0,z,.02),.62,CREAM,b,.35,0,(.45,1,1),9,4)
    for sg in(1,-1): c=[front(sg*(1.5+.25*u),35.0-3.6*u,.16) for u in np.linspace(0,1,6)]; s.tube(c,.16,5,CREAM,'chest',.8); s.ball(c[-1]-v3(-.1,0,.35),.42,RED,'chest',.35,0,(1,1,1.15),8,5)
    b0=v3(.5,9.6,11.2); rr=lambda z:3.0+z*.17
    s.lathe([(0,-3.35),(2.9,-3.35),(3.05,-3.2),(rr(3.),0),(rr(5.4),2.3),(rr(5.4)+.35,2.35),(rr(5.4)+.38,2.95),(rr(5.4)-.05,3.0),(rr(5.4)-.25,2.8),(rr(3.)-.3,0),(2.75,-2.9),(0,-2.95)],b0,22,[RED]*8+['#b02014','#7e150d','#4a0b07','#3a0805'],'bag',.22)
    s.tube([b0+v3(math.cos(a)*3.95,0,2.6+math.sin(a)*5.3) for a in np.linspace(-.05,math.pi+.05,15)],.24,6,CREAM,'bag',.4); [s.ball(b0+v3(sx*3.98,0,2.55),.55,CREAM,'bag',.4,0,(.7,1,1),8,4) for sx in(1,-1)]
    print('skins',n); s.write()
if __name__=='__main__': kid()
