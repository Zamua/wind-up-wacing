# The white duck on the pond: broad, soft, and quite sure of how she looks. A car stands on her back, and her left wing is the way up.
# python3 duck.py writes public/data/park_duck.bin and .json. src/open/park/duck.js moves it. Made standing on the ground with both wings stretched out flat, folding is what the bones do.
from plume import *
K=.87; WHITE,CREAM,SHADE='#f6f2e8','#f3e9d6','#d9d6d2'; ORANGE,DEEP,FOOT='#ef9322','#d9741a','#ea7d1c'; mir=((-1,'R'),(1,'L'))
SH=np.array((3.4,5.0,15.0)); EL=SH+(-1.4,7.0,.3); WR=EL+(1.8,7.6,-.1)       # shoulder, elbow, wrist of the left wing
def duck():
    s=Bird('park_duck'); s.bone('body',(-2,0,11)); s.bone('n0',(8.2,0,13.4)); s.bone('n1',(10.6,0,17.4)); s.bone('n2',(10.9,0,21.4)); s.bone('head',(11.4,0,24.8)); s.bone('beak',(14.4,0,24.0)); s.bone('tail',(-12.6,0,14.0))
    eye=np.array((13.5,2.95,26.6)); flip=lambda p,sg:np.array(p,float)*(1,sg,1)
    for sg,n in mir: s.bone('lid'+n,flip(eye,sg)); s.bone('leg'+n,(-1.2,sg*3.3,8.6)); s.bone('shank'+n,(-3.2,sg*3.6,5.2)); s.bone('foot'+n,(-1.6,sg*3.7,1.1)); s.bone('arm'+n,flip(SH,sg)); s.bone('fore'+n,flip(EL,sg)); s.bone('hand'+n,flip(WR,sg))
    # ---- body, neck and head in one skin. The back is a shallow tray between the wings
    P=[(ell((-2.5,0,11.2),(11.6,7.3,6.3)),WHITE,'body'),(ell((5.4,0,10.9),(6.9,6.7,6.2)),CREAM,'body'),(ell((-9.6,0,12.6),(7.0,5.0,4.3),(0,.22,0)),WHITE,'body'),(rbx((-3.6,0,15.4),(7.8,4.9,1.6),1.4),WHITE,'body',1.8)]
    P+=[(cap((6.4,0,13.2),(10.0,0,16.4),5.3,3.9),WHITE,'n0',2.2),(cap((10.0,0,16.4),(10.9,0,20.4),3.7,3.0),WHITE,'n1',1.6),(cap((10.9,0,20.4),(11.2,0,23.8),2.95,3.0),WHITE,'n2',1.6),(ell((11.6,0,25.7),(4.15,3.55,3.75)),WHITE,'head',1.4),(ell((13.0,0,24.5),(3.0,3.25,2.5)),WHITE,'head',1.2)]
    P+=[(rbx((-3.4,0,18.75),(6.2,3.7,1.75),1.3),WHITE,None,1.6,'cut')]+[(ell(flip(eye+(.1,.42,0),sg),(1.15,.75,1.0)),SHADE,None,.35,'cut') for sg,_ in mir]
    for sg,n in mir: P+=[(ell((-1.6,sg*3.5,7.4),(3.0,2.2,3.0)),WHITE,'leg'+n,1.6)]
    g=s.grow(P,1.09,1.5,.7,2,2.0,1.2)
    # ---- the bill: broad, a little longer than it need be, with a smile in it. Its lower half is a piece of its own
    U=[((14.0,25.4),(2.0,2.35,1.75)),((15.9,25.0),(1.9,2.15,1.35)),((17.7,24.55),(1.8,2.05,.95)),((19.4,24.3),(1.7,2.15,.70)),((20.7,24.25),(1.25,1.95,.55))]
    s.grow([(ell((x,0,z),r,(0,.16,0)),ORANGE,'head') for (x,z),r in U]+[(ell((21.6,0,24.05),(.62,.85,.5)),DEEP,'head',.25)]+[(ell((15.6,sg*2.1,24.35),(2.2,.55,.55),(0,.02,0)),ORANGE,'head',.5) for sg,_ in mir]+[(ell((17.0,sg*.95,25.75),(.62,.28,.32),(0,.3,sg*-.12)),'#6b3410',None,.14,'cut') for sg,_ in mir],.52,.75,.34,2,1.,.4)
    s.grow([(cap((14.2,0,23.75),(20.3,0,23.5),1.55,1.15),DEEP,'beak'),(ell((17.4,0,23.75),(3.6,1.8,.55)),ORANGE,'beak'),(ell((20.0,0,23.62),(1.2,1.55,.40)),ORANGE,'beak')]+[(rbx((17,0,25.0),(6,3,.95),.2),'#a8452a',None,.25,'cut')],.55,.5,.4,1,1.,.3); s.ball((15.6,0,24.1),1.5,'#7a2c22','head',.6,0,(1.7,.95,.30),12,6); s.ball((17.2,0,23.95),1.0,'#d9665a','beak',.35,0,(2.3,.95,.28),12,6)
    for sg,n in mir:
        e=flip(eye,sg); s.ball(e,.84,'#0d0a0c','head',.03,2,(1,1,1),14,9)
        # the lid: a cap that lies above the eye and comes down over it
        A,B_=np.meshgrid(np.linspace(0,2*np.pi,13),np.linspace(0,1.38,5),indexing='ij'); d=np.stack([np.sin(B_)*np.cos(A),np.sin(B_)*np.sin(A),np.cos(B_)],-1).reshape(-1,3); a=-sg*-.42; R=eul(a,0,0); d=d@R.T; F=[]; [F.extend([(i*5+j,i*5+j+1,i*5+j+5),(i*5+j+1,i*5+j+6,i*5+j+5)]) for i in range(12) for j in range(4)]; W=np.zeros((len(d),len(s.B))); W[:,s.at['lid'+n]]=1; k=np.repeat(np.linspace(1,.80,5)[None],13,0).reshape(-1,1); s.put(e+d*.95,d,rgb('#efe4d2')*k,.6,W,F)
    # ---- feet: three toes and the skin between them, one behind
    for sg,n in mir:
        c=np.array((-1.4,sg*3.8,.42)); tip=[c+np.array((math.cos(a)*l,math.sin(a)*l,-.12)) for a,l in((-.46,5.4),(sg*.03,6.1),(.46,5.4))]
        s.grow([(cap(c+(-.2,0,.5),t,.62,.34),FOOT,'foot'+n) for t in tip]+[(cap(c+(0,0,.4),c+(-2.1,0,-.05),.45,.22),FOOT,'foot'+n),(cap((-3.2,sg*3.6,5.4),(-1.7,sg*3.75,1.1),.78,.66),FOOT,'shank'+n,.5)]+[(ell(t+(.35,0,.10),(.42,.2,.2)),'#8a5a34','foot'+n,.1) for t in tip],.54,.45,.45,1,.8,.3)
        Pw,Fw,Cw=[],[],[]
        for a,b in((0,1),(1,2)):
            o=len(Pw)
            for i in range(5):
                u=i/4; e=tip[a]*(1-u)+tip[b]*u; e=e+(c-e)*.24*math.sin(math.pi*u)
                for j in range(5): q=j/4; p=c*(1-q)+e*q; Pw.append(p+(0,0,.12+.16*math.sin(math.pi*u)*-1*q)); Cw.append(DEEP if 0<i<4 and j<4 else FOOT)
            Fw+=[f for i in range(4) for j in range(4) for f in((o+i*5+j,o+i*5+j+5,o+i*5+j+1),(o+i*5+j+1,o+i*5+j+5,o+i*5+j+6))]
        s.web(Pw,Fw,Cw,'foot'+n,.42)
    # ---- the small feathers
    white=lambda X,Nn,q,C:np.minimum(1,C*q.uniform(.93,1.05,(len(X),1)))
    def length(X,Nn):
        x,y,z=X.T; h=np.linalg.norm((X-(11.6,0,25.6))/(4.4,3.8,4.0),axis=1); L=np.where(z>17.5,1.5,2.3); L=np.where(h<1.12,1.05,L); L=np.where((x>14.6)&(z>21),0,L); L=np.where(np.linalg.norm(np.abs(X*(0,1,0))+X*(1,0,1)-eye,axis=1)<1.55,0,L); L=np.where((np.abs(y)<3.6)&(x>-9.4)&(x<2.2)&(z>14),0,L); return np.where((z<6.6)&(np.abs(y)>1.2)&(np.abs(x+2.4)<2.2),1.4,L)
    def comb(X,Nn): x,y,z=X.T; h=np.clip((z-16)/5,0,1)[:,None]; return np.array((-1.,0,-.12))*(1-h)+np.array((-.75,0,-.75))*h
    s.tiles(g,1150,length,lambda X:np.where(X[:,2]>22,.95,np.where(X[:,2]>17.5,1.25,1.7)),comb,white,3)
    # ---- the wings. How much of a feather that grows at this distance from the shoulder belongs to which bone
    nb=len(s.B)
    def own(y,n): y=y-SH[1]; e,w=EL[1]-SH[1],WR[1]-SH[1]; a=np.clip((y-e+1.3)/2.6,0,1); h=np.clip((y-w+1.)/2.,0,1); W=np.zeros(nb); W[s.at['arm'+n]]=1-a; W[s.at['fore'+n]]=a*(1-h); W[s.at['hand'+n]]=a*h; return W
    line=lambda y:np.array((np.interp(y,(SH[1],EL[1],WR[1],WR[1]+5),(SH[0],EL[0],WR[0],WR[0]-1.6)),y,np.interp(y,(SH[1],EL[1],WR[1],WR[1]+5),(SH[2],EL[2],WR[2],WR[2]-.2))))
    for sg,n in mir:
        m=lambda p:flip(p,sg); HE=line(WR[1]+4.6)
        s.grow([(cap(m(SH+(-.9,-1.5,-.4)),m(EL+(-.3,0,-.4)),1.0,.8),'#c9c8c9','arm'+n),(ell(m((SH+EL)/2+(-2.0,0,-.85)),(3.8,4.6,.55)),'#c9c8c9','arm'+n),(cap(m(EL+(-.3,0,-.4)),m(WR+(-.2,0,-.3)),.8,.65),'#c9c8c9','fore'+n),(ell(m((EL+WR)/2+(-1.7,0,-.72)),(3.0,4.8,.5)),'#c9c8c9','fore'+n),(cap(m(WR+(-.2,0,-.3)),m(HE+(0,0,-.2)),.7,.4),'#c9c8c9','hand'+n)],1.1,.7,.7,2,1.5,.5)
        def row(ys,back,L,w,dz,fan,bend,k,tone,seg,up=(0,0,1)):
            for i,y in enumerate(ys):
                a=fan(y); r=line(y)+(-back,0,dz-.012*i); s.quill(m(r),(-math.cos(a),sg*math.sin(a),-.02),up,L(y),w(y),own(y,n),k,seg,bend,.14,tone)
        lo,e,w,hi=SH[1],EL[1],WR[1],WR[1]+4.6; fan=lambda y:np.interp(y,(lo,e,w,w+1.2,hi),(-.10,.02,.16,.34,1.18)); LF=lambda y:np.interp(y,(lo,e,w,w+2.4,hi),(8.6,9.6,10.2,11.2,9.2))
        row(np.r_[np.linspace(lo+.6,w-.4,11),np.linspace(w+.3,hi,9)],1.2,LF,lambda y:np.interp(y,(lo,w,hi),(2.35,2.2,1.75)),-.20,fan,-.035,'#e9e7e6',(.60,.80,.99),5)
        row(np.linspace(lo-.2,hi-.5,16),.2,lambda y:LF(y)*.60,lambda y:np.interp(y,(lo,w,hi),(2.3,2.0,1.4)),.36,fan,-.05,WHITE,(.68,.86,1.02),4); row(np.linspace(lo-.6,hi-.7,16),-.2,lambda y:LF(y)*.38,lambda y:np.interp(y,(lo,w,hi),(2.3,1.9,1.3)),.66,fan,-.07,WHITE,(.74,.92,1.02),4); row(np.linspace(lo-.9,hi-.9,16),-.9,lambda y:LF(y)*.26,lambda y:np.interp(y,(lo,w,hi),(2.3,1.8,1.2)),.80,fan,-.14,WHITE,(.82,.97,1.0),3); row(np.linspace(lo-.9,hi-.4,17),-1.55,lambda y:3.0 if y<w else 2.2,lambda y:np.interp(y,(lo,w,hi),(2.0,1.7,1.2)),-.35,lambda y:0,.30,WHITE,(.86,.97,1.0),3,(.75,0,.66))
    # ---- the tail: a short fan, turned up a little
    T=np.zeros(nb); T[s.at['tail']]=1; up=np.array((.30,0,1.))
    for lay,(L0,dz,num) in enumerate(((6.4,0,11),(4.2,.55,8))):
        for i in range(num): a=(i/(num-1)-.5)*1.25; s.quill((-12.8+abs(a)*.6+lay*.6,math.sin(a)*4.2,14.6+dz-abs(a)*.7),(-math.cos(a),math.sin(a),.34-abs(a)*.12),up,L0*(1-abs(a)*.28),2.0,T,WHITE,4,.10,.16,(.66,.93,1.))
    s.size(K); s.write()
if __name__=='__main__': duck()
