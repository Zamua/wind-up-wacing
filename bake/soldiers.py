# The green plastic soldiers from the sandbox: seven kinds, each cast in one piece with its base, five high, faces a little blurred, a seam where the two halves of the mould met.
# pip install fast-simplification; python3 soldiers.py writes public/data/park_soldiers.bin and .json. src/open/park/soldiers.js moves them. One file: which kind a point belongs to is written down as its bone. Colour is how much light gets there, the green comes in the page.
from beasts import *
from skimage.measure import find_contours, approximate_polygon
import fast_simplification as simple
v3=lambda *a:np.array(a,float); RES=.055; HEADS=[]
def joint(a,b,l,out): d=b-a; L=np.linalg.norm(d); o=np.array(out,float); o-=d*(o@d)/(L*L); o/=np.linalg.norm(o)+1e-9; return (a+b)/2+o*math.sqrt(max(.0,l*l-L*L/4))      # where a bent arm or leg has its joint, both halves l long
def rifle(a,b,P):
    """from the butt to the muzzle"""
    a,b=v3(*a),v3(*b); d=(b-a)/np.linalg.norm(b-a); L=np.linalg.norm(b-a); dn=v3(0,0,-1); p=lambda t,h=0:a+d*L*t+dn*h; e=-math.asin(d[2]); y=math.atan2(d[1],d[0]); R=(0,e,y)
    P+=[(rbx(p(.09,.13),(.27,.075,.17),.05,R),.05),(cap(p(.16,.05),p(.36,.0),.10,.10),.05),(rbx(p(.38,.02),(.30,.085,.12),.04,R),.04),(cap(p(.40),p(.72),.092,.075),.04),(cap(p(.70),p(1.),.060,.055),.03),(rbx(p(.44,.24),(.075,.055,.16),.03,R),.03),(ell(p(.95,-.09),(.05,.03,.07)),.03),(cap(p(.31,.12),p(.29,.26),.07,.06),.04)]
def man(hip,chest,head,feet,knees,hands,elbows,hat='helmet',yaw=0.,nod=0.,pack=True,grip=.13):
    """joints as they are, everything else hangs on them. Right is -y"""
    hip,chest,head=v3(*hip),v3(*chest),v3(*head); HEADS.append(head); P=[]; ax=(chest-hip)/np.linalg.norm(chest-hip); lean=math.atan2(ax[0],ax[2]); T=(0,lean,0); H=eul(0,-nod,yaw); h=lambda *a:head+H@v3(*a); RH=(0,-nod,yaw)
    P+=[(cap(hip+ax*.05,chest,.42,.47),.16),(ell(chest+ax*.12,(.43,.62,.40),T),.14),(ell(hip-ax*.10,(.50,.54,.36),T),.12),(ell(hip+ax*.26,(.475,.505,.085),T),.03),(cap(chest+ax*.35,head-(0,0,.22),.22,.20),.10)]
    P+=[(rbx(hip+ax*.22+eul(*T)@v3(math.cos(a)*.47,math.sin(a)*.50,0),(.13,.12,.15),.05,(0,lean,a)),.03) for a in(.55,-.55,1.5,-1.5,2.5)]+[(cap(chest+ax*.42+v3(.05,s*.26,0),hip+ax*.3+v3(.40,s*.24,0),.055,.05),.04) for s in(1,-1)]
    if pack: P+=[(rbx(chest+eul(*T)@v3(-.52,0,-.02),(.22,.36,.42),.10,T),.04),(cap(chest+eul(*T)@v3(-.50,-.40,.46),chest+eul(*T)@v3(-.50,.40,.46),.155),.04),(rbx(chest+eul(*T)@v3(-.76,0,-.10),(.06,.22,.18),.05,T),.04)]
    P+=[(ell(hip+ax*.05+eul(*T)@v3(-.22,-.56,-.10),(.17,.13,.21),T),.04)]
    # a head with a face that lost its edges in the mould
    P+=[(ell(h(0,0,0),(.335,.285,.36)),.05),(ell(h(.08,0,-.20),(.24,.225,.19)),.07),(cap(h(.30,0,.02),h(.40,0,-.10),.050,.088),.03),(cap(h(.25,-.09,-.245),h(.25,.09,-.245),.085),.04),(ell(h(.23,0,-.335),(.10,.12,.075)),.04),(cap(h(.29,-.17,.075),h(.29,.17,.075),.058),.04)]+[(ell(h(.355,s*.128,-.005),(.095,.075,.062)),.03,'cut') for s in(1,-1)]+[(cap(h(.37,-.085,-.232),h(.37,.085,-.232),.030),.02,'cut')]+[(ell(h(-.02,s*.285,-.05),(.075,.05,.105)),.04) for s in(1,-1)]
    if hat=='helmet': P+=[(ell(h(-.03,0,.17),(.485,.435,.365),RH),.03),(ell(h(-.02,0,.075),(.545,.485,.075),(0,-nod+.05,yaw)),.05)]+[(cap(h(.03,s*.33,.02),h(.13,s*.20,-.30),.032),.03) for s in(1,-1)]
    if hat=='cap': P+=[(ell(h(-.03,0,.26),(.44,.40,.17),(0,-nod-.12,yaw)),.04),(ell(h(-.05,0,.40),(.54,.50,.11),(0,-nod-.14,yaw)),.05),(ell(h(.36,0,.175),(.22,.29,.040),(0,-nod+.30,yaw)),.04),(ell(h(.42,0,.34),(.05,.075,.075)),.03)]
    for s,f,k in((-1,feet[0],knees[0]),(1,feet[1],knees[1])):
        f=v3(*f); a=hip+v3(0,s*.25,-.12); an=f+v3(0,0,.27); kn=joint(a,an,max(1.10,np.linalg.norm(an-a)/2+.01),k) if len(k)==3 else v3(*k[:3]); toe=f+v3(math.cos(f_yaw(k,s)),math.sin(f_yaw(k,s)),0)*.42 if len(k)<5 else v3(*k[3])
        P+=[(cap(a,kn,.345,.265),.12),(cap(kn,an,.255,.185),.08),(ell(an+(kn-an)*.30,(.245,.245,.22)),.07),(ell(kn,(.27,.26,.25)),.08),(cap(an+v3(0,0,.02),an-v3(0,0,.12),.20,.19),.04),(cap(f+v3(-.08,0,.14),toe+v3(0,0,.11),.165,.150),.05)]
    for s,q,e in((-1,hands[0],elbows[0]),(1,hands[1],elbows[1])):
        q=v3(*q); a=chest+ax*.24+v3(0,s*.55,0); el=joint(a,q,max(.80,np.linalg.norm(q-a)/2+.01),e); d=(q-el)/np.linalg.norm(q-el); P+=[(cap(a,el,.225,.175),.10),(cap(el,q-d*.20,.165,.125),.07),(cap(q-d*.30,q-d*.20,.158,.150),.03),(ell(q,(.135,.135,.135)),.05)]+[(cap(q+d*.02,q+d*grip+np.cross(d,(0,0,1))*w,.062,.05),.04) for w in(-.07,.02,.10)]
    return P
f_yaw=lambda k,s:s*.18
STAND=dict(hip=(0,0,2.42),chest=(.06,0,3.42),head=(.12,0,4.40))
def kinds():
    K={}
    P=man((0,0,2.30),(.16,0,3.28),(.40,-.06,4.17),((-.80,-.38,.20),(.72,.36,.20)),((.5,-.1,.2),(1,.15,.1)),((.78,-.20,3.46),(1.52,.06,3.60)),((0,-1,-.45),(.1,.55,-1)),yaw=-.04); rifle((.22,-.24,3.72),(2.95,.12,3.80),P); K['aim']=(P,(1.28,.80))
    P=man((-.12,0,1.42),(.06,0,2.38),(.32,-.06,3.27),((-1.12,-.36,.22),(.80,.38,.20)),((.62,-.5,-.75),(.25,.15,1)),((.70,-.20,2.56),(1.42,.06,2.68)),((0,-1,-.45),(.1,.45,-1)),yaw=-.04); rifle((.14,-.24,2.82),(2.85,.12,2.88),P); K['kneel']=(P,(1.45,.82))
    P=man((-1.15,0,.58),(.02,0,.80),(.62,-.04,1.42),((-3.05,-.62,.12),(-2.95,.66,.12)),((.2,-1,.0),(.2,1,.0)),((.98,-.16,.92),(1.62,.14,1.00)),((.1,-1,-.35),(.1,1,-.35)),yaw=-.03,nod=.06); rifle((.42,-.22,1.10),(3.15,.08,1.16),P); K['lie']=(P,(2.55,.98))
    P=man((0,0,2.42),(.02,0,3.42),(.12,.02,4.42),((-.42,-.40,.20),(.46,.40,.20)),((1,-.1,0),(1,.1,0)),((.40,-.78,2.56),(1.86,.50,3.98)),((-.8,-1,.1),(-.1,.5,-1)),hat='cap',pack=False,yaw=.02,nod=.06); P+=[(cap((1.90,.50,3.99),(2.28,.49,4.06),.062,.050),.04),(cap((.44,-.80,2.58),(.86,-.80,2.50),.065,.055),.03),(rbx((.50,-.80,2.54),(.16,.055,.075),.03),.03),(cap((-.35,.45,3.62),(.35,-.42,2.80),.05),.03)]; K['officer']=(P,(1.10,.84))
    P=man((0,0,2.42),(.04,0,3.40),(.10,0,4.36),((-.40,-.42,.20),(.42,.42,.20)),((1,-.1,0),(1,.1,0)),((.62,-.27,4.30),(.62,.27,4.30)),((.2,-1,-.55),(.2,1,-.55)),nod=.05); P+=[(cap((.40,s*.135,4.42),(.86,s*.15,4.46),.095,.135),.03) for s in(1,-1)]+[(cap((.55,-.12,4.44),(.55,.12,4.44),.07),.04),(cap((-.30,.40,3.55),(.38,-.36,2.72),.05),.03)]; K['look']=(P,(1.10,.84))
    P=man((0,0,2.36),(.08,0,3.34),(.20,.04,4.30),((-.62,-.38,.20),(.62,.40,.20)),((.8,-.1,.1),(1,.1,.1)),((.30,-.36,4.26),(.86,.30,3.02)),((.35,-1,-.6),(.1,1,-.5)),pack=False,yaw=.12); P+=[(rbx((-.60,0,3.36),(.27,.44,.62),.07),.03),(rbx((-.89,0,3.22),(.04,.30,.34),.03),.03),(cap((-.62,-.30,3.9),(-.74,-.34,6.35),.055,.040),.04),(cap((-.62,-.30,3.92),(-.62,-.30,4.12),.085),.03),(cap((.18,-.40,4.44),(.42,-.36,4.04),.075,.085),.03),(rbx((.96,.28,3.04),(.11,.16,.20),.04),.03)]+[(cap(a,b,.045),.03) for a,b in(((.40,-.38,4.02),(.05,-.66,3.40)),((.05,-.66,3.40),(-.52,-.46,3.10)))]; K['radio']=(P,(1.25,.84))
    P=man((0,0,2.36),(.20,0,3.32),(.44,0,4.20),((-.66,-.40,.20),(.56,.38,.20)),((.8,-.1,.1),(1,.1,.1)),((.62,-.26,2.62),(1.28,-.04,2.28)),((-.2,-1,-.2),(.1,1,-.5)),nod=-.26); P+=[(cap((-.25,-.42,3.10),(2.55,.24,.50),.085,.075),.04),(ell((2.75,.26,.24),(.66,.62,.10)),.04),(ell((2.75,.26,.31),(.34,.32,.10)),.04),(cap((2.55,.24,.52),(2.72,.26,.30),.09),.04),(rbx((-.34,-.44,3.18),(.17,.12,.13),.04),.03)]+[(ell((.42,s*.40,4.22),(.14,.085,.17)),.03) for s in(1,-1)]; K['mine']=(P,(1.25,.84))
    return K
def field(P):
    lo=np.min([p[0][1] for p in P],0)-RES*3; hi=np.max([p[0][2] for p in P],0)+RES*3; lo[2]=-RES*2; n=np.ceil((hi-lo)/RES).astype(int)+1; ax=[lo[i]+np.arange(n[i])*RES for i in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype(np.float32); F=np.full(tuple(n),9.,np.float32)
    for sh,k,*o in P:
        a=np.maximum(0,((sh[1]-k*2-.5-lo)/RES).astype(int)); e=np.minimum(n,((sh[2]+k*2+.5-lo)/RES).astype(int)+2); sl=tuple(slice(a[i],e[i]) for i in range(3)); d=sh[0](G[sl]); q=F[sl]
        if o: h=np.clip(.5-.5*(q+d)/k,0,1); F[sl]=q*(1-h)-d*h+k*h*(1-h)
        else: h=np.clip(.5+.5*(q-d)/k,0,1); F[sl]=q*(1-h)+d*h-k*h*(1-h)
    F=np.maximum(F,-G[...,2]); return F,lo      # flat underneath
HR,HK=.56,3.2
def soldiers(tris=1800):
    from scipy.ndimage import map_coordinates, gaussian_filter
    s=Beast('park_soldiers'); K=kinds(); [s.bone(n,(0,0,0)) for n in K]
    for (n,(P,(bx,by))),head in zip(K.items(),HEADS):
        P=[(rbx((0,0,.11),(bx,by,.11),.10),.02),(rbx((.12,-.05,.13),(bx*.86,by*.86,.11),.10),.03)]+P; F,lo=field(P); F=gaussian_filter(F,.55); v,t,_,_=marching_cubes(F,0.,spacing=(RES,)*3); vol=np.einsum('ij,ij->i',v[t[:,0]],np.cross(v[t[:,1]],v[t[:,2]])).sum(); t=t if vol>0 else t[:,::-1]
        # the face keeps more of its points: the head is blown up while the rest is made simpler, then let out again
        o=head-lo+v3(.06,0,-.08); r=lambda p:np.linalg.norm(p-o,axis=1,keepdims=True)+1e-9; q=r(v); v=o+(v-o)*np.where(q<HR,HK,1+HR*(HK-1)/q); v,t=simple.simplify(v.astype(np.float32),t.astype(np.int32),target_count=tris,agg=4); v=v.astype(float); q=r(v); v=o+(v-o)*np.where(q<HR*HK,1/HK,1-HR*(HK-1)/q)
        fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); sd=lambda p:map_coordinates(F,(p/RES).T,order=1,mode='nearest')
        g=np.stack([sd(v+e)-sd(v-e) for e in np.eye(3)*RES],1); N=g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9); ao=np.ones(len(v))
        for d,w in((.10,.9),(.22,.8),(.42,.6),(.75,.4)): ao-=w*np.clip((d-sd(v+N*d))/d,0,1)*.42
        edge=np.clip((.12+sd(v-N*.12))/.12,0,1); hollow=map_coordinates(gaussian_filter(np.clip(F,-.3,.3),1.7)-np.clip(F,-.3,.3),(v/RES).T,order=1,mode='nearest'); c=np.clip(ao,.12,1)*.82+edge*.30+np.clip(hollow*9,-.42,.05); W=np.zeros((len(v),len(s.B))); W[:,s.at[n]]=1; s.put(v+lo,N,np.clip(c,0,1)[:,None]*np.ones(3),.4,W,t); m=len(t)
        # the seam: where the outline of the figure crosses the plane of the mould a thin edge has been left standing
        iy=int(round((.0-lo[1])/RES)); L=[q for q in find_contours(F[:,iy,:],0.) if len(q)>24]
        for q in L:
            q=approximate_polygon(q,.55); 
            if len(q)<4: continue
            q=q*RES; p=np.c_[q[:,0],np.full(len(q),iy*RES),q[:,1]]; nn=np.stack([sd(p+e)-sd(p-e) for e in np.eye(3)*RES],1); nn[:,1]=0; nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; o=v3(0,.024,0); V=np.stack([p-o-nn*.01,p+nn*.022,p+o-nn*.01],1).reshape(-1,3)+lo; NN=np.stack([nn-v3(0,.6,0),nn,nn+v3(0,.6,0)],1).reshape(-1,3); NN/=np.linalg.norm(NN,axis=1,keepdims=True); k=len(p); keep=(p[:-1,2]+lo[2]>.24)&(p[1:,2]+lo[2]>.24); i=np.nonzero(keep)[0][:,None]*3; f=np.concatenate([i+np.array([[a,a+1,a+4]]) for a in(0,1)]+[i+np.array([[a,a+4,a+3]]) for a in(0,1)]); fn=np.cross(V[f[:,1]]-V[f[:,0]],V[f[:,2]]-V[f[:,0]]); f=np.where(((fn*NN[f[:,0]]).sum(1)>0)[:,None],f,f[:,::-1]); W=np.zeros((len(V),len(s.B))); W[:,s.at[n]]=1; s.put(V,NN,np.full((len(V),3),.86),.4,W,f); m+=len(f)
        print(n,m,end='  ')
    s.write()
if __name__=='__main__': soldiers()
