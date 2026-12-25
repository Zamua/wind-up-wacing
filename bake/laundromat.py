# SPIN CITY, a laundromat at night. x runs along the machines: washers on the +y wall, dryers on the -y wall, folding tables between them.
from nightkit import *
s=Room('laundromat',(-250,200,-120,124,104)); A=s.ART; r=s.rng
s.meta.update(zs=[1.4,6,14,24,34,48,66,88])
# ---- the dryers the course goes through: in at the door, up the side, over the top, down the other side and out at the same door
YF,DR,DD,ZB=-78.,20.,36.,9.; ZC=ZB+DR; X1=-78.; WAY=os.environ.get('WAY','main'); HT=11.8; PH=math.radians(24); OX=DR*math.sin(PH); TH=26.; RL=44.
def rampz(dx,y):    # the bent sheet in front of a dryer: flat on the floor, rounder towards the door, where it meets the drum
    t=np.clip((YF+RL-np.asarray(y,float))/RL,0,1); u=t*t*(3-2*t)*.45+t*.55; b=sstep(.15,1,t); dx=np.minimum(np.abs(dx),DR*.93); return .03+u*(ZB-.03)+b*(DR-np.sqrt(DR*DR-dx*dx))
def rampo(dx,y):    # the way out: a chute that leaves the drum as a trough, untwists and ends level, high above the floor
    v=np.clip((np.asarray(y,float)-YF)/20,0,1); b=1-sstep(0,1,v); dx=np.minimum(np.abs(dx),DR*.93); return ZB+(HT-ZB)*sstep(0,1,v)+b*(DR-np.sqrt(DR*DR-dx*dx))
def laneo(X):
    L=[]
    for y in np.linspace(YF,YF+24,7): h=1e-2; x=X-OX; sl=float(rampo(-OX+h,y)-rampo(-OX-h,y))/(2*h); L.append((x,float(y),float(rampo(-OX,y)),13,'ramp',math.degrees(math.atan(sl))))
    return L
def side(X,sg,y): y=np.asarray(y,float); return X+(17.6+10*sstep(12,40,y-YF) if sg>0 else -.6-9*sstep(26,42,y-YF))     # the edges of that sheet: it opens towards the room like a funnel
def card(X):        # and its two long flaps, folded up, so that nobody goes over the side
    y=np.linspace(YF,YF+RL,45); a,b=side(X,-1,y),side(X,1,y); u=np.linspace(0,1,27)[:,None]; XX=a+(b-a)*u; YY=np.broadcast_to(y,XX.shape); s.sheet(XX,YY,rampz(XX-X,YY),'card','paper','near',.35)
    for sg,e in((-1,a),(1,b)):
        z=rampz(e-X,y); h=2.7*(1-sstep(RL-12,RL-1,y-YF)); h=np.where(y<YF+25,np.clip(rampo(e-X,y)-.6-z,.02,h),h) if sg<0 else h     # on the left it stays below the way out
        v=np.linspace(0,1,4)[:,None]; XF=e+sg*v*.9*h/2.7; s.sheet(XF,np.broadcast_to(y,XF.shape),z+v*h,'card','paper','near',.3)
    x=np.linspace(a[-1]-.3,b[-1]+.3,20); yy=np.linspace(YF+RL-1.7,YF+RL+1.6,7); XX,YY=np.meshgrid(x,yy,indexing='ij'); s.sheet(XX,YY,rampz(XX-X,YY)+.06,'tapey',None,'near')     # taped to the floor
def lane(X,sg,down):    # the points of the course on that sheet, on the way in (sg 1) or out (sg -1)
    L=[]
    for y in np.linspace(YF+RL,YF,9): t=float(np.clip((YF+RL-y)/RL,0,1)); x=X+sg*OX; h=1e-2; sl=float(rampz(OX+h,y)-rampz(OX-h,y))/(2*h); L.append((x,float(y),float(rampz(OX,y)),13+8*(1-t),'ramp',math.degrees(math.atan(sl))))
    return L[::-1] if down else L
def drum(X):
    def f(x,y,z):
        rho=16.; Lt=rho*math.pi/2*1.35; k=lambda u:math.pi/2*(3*(u/Lt)**2-2*(u/Lt)**3) if u<Lt else math.pi/2      # the heading, from along the axis to round the drum, eased in and out
        n=400; us=np.linspace(0,Lt,n); h=np.array([k(u) for u in us]); du=us[1]; ca=np.cumsum(np.cos(h))*du; cc=np.cumsum(np.sin(h))*du; full=DR*(2*math.pi-2*PH); st=full-2*cc[-1]
        aa=np.r_[ca,np.full(200,ca[-1]),ca[::-1]]; c=np.r_[cc,cc[-1]+np.linspace(0,st,200),full-cc[::-1]]; d=np.r_[0,np.cumsum(np.hypot(np.diff(aa),np.diff(c)))]; m=int(d[-1]); u=np.linspace(0,d[-1],m+1); aa=np.interp(u,d,aa); c=np.interp(u,d,c); print('DRUM deepest',round(float(aa.max()),1),'length',m); out=[]
        for a,q in zip(aa,c): p=PH+q/DR; out.append((X+DR*math.sin(p),YF-a,ZC-DR*math.cos(p),12.,'drum',(-math.sin(p),0,math.cos(p))))
        return out
    return f
SLX0,SLX1=40.,-40.
def sheetz(x,y):     # the bedding that slid off the end of the table
    t=np.clip((SLX0-np.asarray(x,float))/(SLX0-SLX1),0,1); return TH*(1-(t*t*(3-2*t)))*1.0+.05
HEAD=[(-34,62,0,21,'tape'),(-8,62,0,20,'tape'),(20,60,0,19,'tape'),(50,65,0,18,'tape'),(86,58,0,18,'tape'),(112,59,0,17,'tape'),(126,60.5,.03,14,'plastic'),(150,59,5.5,13,'plastic'),(171.6,49.6,11.5,13,'plastic'),(180.5,29,17.5,13,'plastic'),(172,8.6,23,13,'plastic'),(153,.6,TH-.05,14,'plastic'),(146,0,TH,15,'ttape'),(118,3,TH,15,'ttape'),(90,-3,TH,15,'ttape'),(62,1,TH,16,'ttape'),(40.2,0,TH,17,'soft'),(20,0,float(sheetz(20,0)),18,'soft'),(0,0,float(sheetz(0,0)),18,'soft'),(-20,-.4,float(sheetz(-20,0)),18,'soft'),(-40.2,-2.6,.03,18,'tape')]
MAIN=[HEAD+[(-60,-10.5,0,18,'tape'),(-86,-24,0,17,'tape'),(-120,-37,0,17,'tape'),(-168,-42,0,17,'tape'),(-200,-31,0,17,'tape'),(-212,-2,0,17,'tape'),(-210,32,0,17,'tape'),(-196,54,0,18,'tape'),(-175,58,0,19,'tape'),(-157,47,0,18,'tape'),(-143,33,0,18,'tape'),(-126,28,0,18,'tape'),(-110,36,0,18.5,'tape'),(-98,50,0,19,'tape'),(-80,60,0,20,'tape'),(-60,62,0,22,'tape')]]
CUT=[HEAD+[(-58,-11.5,0,19,'tape'),(-68,-24,0,20,'tape')]+lane(X1,1,0)+[('path',drum(X1))],
 laneo(X1)+[(X1-OX,YF+26,HT,14,'air'),(X1-OX,-4,.03,18,'tape'),(X1-OX+.3,14,0,20,'tape'),(X1-OX+9,38,0,22,'tape'),(X1-OX+27,55.5,0,23,'tape')]]
s.course(CUT); s.St=['loop' if q=='drum' else q for q in s.St]; KC=(s.P.copy(),s.T.copy(),s.U.copy(),s.R.copy(),s.Wd.copy(),list(s.St),s.L.copy())
s.course(MAIN); KM=(s.P.copy(),s.T.copy(),s.U.copy(),s.R.copy(),s.Wd.copy(),list(s.St),s.L.copy())
def way(k): s.P,s.T,s.U,s.R,s.Wd,s.St,s.L=(q.copy() for q in k)
s.over=[]
def cloth(x,y):     # that slope with its edges hanging down and its folds; smooth where the cars go
    x,y=np.asarray(x,float),np.asarray(y,float); z=sheetz(x,y); e=np.abs(y+.9*np.sin(x*.21)); k=1-sstep(11.5,19.5,e)*.98; f=sstep(8.6,12,e)*(.55*np.sin(x*.55+y*.35)+.35*np.sin(x*.27-y*.8+2))*np.minimum(1,z/5); t=np.clip((SLX0-x)/(SLX0-SLX1),0,1); return np.maximum(.02,z*np.where(x>SLX0-3,1-sstep(17,20,e)*.3,k)+f)+.03
s.sew=True
s.soft=lambda x,y:float(cloth(x,y)) if SLX1<x<SLX0+.4 else float('nan')
s.build('plasticb'); s.startline()
way(KC); far=np.array([np.min(np.hypot(KM[0][:,0]-p[0],KM[0][:,1]-p[1])) for p in s.P]); idx=[i for i in range(len(s.P)) if s.St[i]=='tape' and far[i]>9.2 and s.P[i,1]<-12]; s.tapes(idx,'share','tapey'); idx=[i for i in range(len(s.P)) if s.St[i]=='tape' and far[i]>9.2 and s.P[i,1]>=-12]; s.tapes(idx,'share','tapey'); way(KM)

# ---- the driven drums: smooth inside for the wheels; what turns is drawn by src/gfx/night.js
def tubecol(X):
    a=np.linspace(0,2*np.pi,113); y=np.linspace(YF+.02,YF-DD,8); A_,Y_=np.meshgrid(a,y,indexing='ij'); v,f=grid(np.stack([X+DR*np.sin(A_),Y_,ZC-DR*np.cos(A_)],-1)); s.add(mesh('dc',v,f,None,True),None,'plastic','phys')
# ---- the room
for n,c,e,m in(('neonp','#ff3f7f',7,7),('neont','#25e0d2',6,6.5),('neony','#ffc53a',7,6),('neonw','#fff0d8',7,7),('tubew','#e4f0ff',8,6),('bulbw','#ffd9a0',9,8),('lampb','#58c8ff',5,4.5)): lamp(s,n,c,e,m)
WX=-250; DOOR=('-x',84,112,0,70); WIN=('-x',-62,68,20,84)
shell(s,'vinyl','butter','teal','ceil',win=[WIN],door=[DOOR],skh=5)
for c,d in(((199.7,2,20),(.6,244,30)),((-25,123.7,28),(450,.6,46)),((WX+.4,-91,20),(.8,58,30))): s.box(c,d,'mint',None,0,lm='far')
s.box((199.4,2,35.6),(1.2,244,1.2),'coral',None,.2)
for x in range(-240,200,22): s.box((x+10,2,103.8),(.5,244,.5),'satin',None,0,lm='far')
for y in range(-108,124,24): s.box((-25,y,103.8),(450,.5,.5),'satin',None,0,lm='far')
TR=[(-141,62,0),(-53,62,1),(57,62,0),(145,62,0),(-141,-34,0),(-53,-34,0),(57,-34,0),(145,-34,1)]
for x,y,on in TR: s.box((x,y,103.4),(38,17,.5),'tubew' if on else 'enamel',None,0,lm='none' if on else 'far'); [s.box((x+a*19.6,y,103.2),(.8,18.6,1),'satin',None,0) for a in(1,-1)]; [s.box((x,y+b*9,103.2),(40,.8,1),'satin',None,0) for b in(1,-1)]
for x,y,on in TR:
    if on: light('AREA',(x,y,102.6),4200,(.80,.94,1.),30,(x,y,0))
s.hall+=[light('AREA',(x,y,102),150000,(1.,.97,.88),34,(x,y,0)) for x,y in((-141,-20),(-20,62),(57,-34),(140,40))]; s.meta['door']=[WX,30,-98]
# ---- the dryers
TUM=[]
for q in range(7):
    X=X1+96+48-48*q; dr=X==X1; HR=DR if dr else 15.2
    holeplate(s,X,ZC,X-23.6,X+23.6,.6,78,HR,YF,'enamel')
    for sg in(1,-1): s.box((X+sg*23.8,YF-21,39),(.5,42,78),'satin','prop',0)
    s.box((X,YF-21,78.4),(47.8,42.6,.9),'enamel','prop',.2); s.box((X,YF+.5,1.6),(47.2,1.2,3.2),'gasket','prop',.2) if not dr else None
    s.artbox((X,YF+.45,62.4),(38,.7,9.9),{'+y':A[f'dryp{q%3}']},'satin',None,(0,0,0),.1,gloss='artng'); s.box((X,YF+.3,72.6),(42,.5,5.6),'teal',None,.15); s.artbox((X+17.4,YF+.62,72.6),(4.6,.3,4.6),{'+y':A[f'num{7-q}']},'teal',None,(0,0,0),0,gloss='artng'); [s.box((X-16+w*2.6,YF+.62,72.6),(1.2,.2,3.4),'grease',None,0) for w in range(9)]
    for a,b in((-21.6,56.8),(21.6,56.8),(-21.6,67.8),(21.6,67.8),(-21.6,76.6),(21.6,76.6)): s.cyl((X+a,YF+.2,b),.42,.4,'satin','Y',None,10,.1)
    if dr:
        ring(s,(X,YF+.1,ZC),DR+.75,.72,'chrome')
        bore(s,X,ZC,DR+.35,YF,YF-DD-1,'white',lm='occ'); b=box('bp',(X,YF-DD-1.2,ZC),(2*DR+2,.6,2*DR+2),None); s.occ(b); s.cyl((X,YF-DD-.5,ZC),DR+.5,1,None,'Y','prop',40,0,lm='phys')
        light('POINT',(X,YF-4,ZC+15.5),4200,(1.,.72,.40),1.3); light('POINT',(X,YF-27,ZC+3),2400,(1.,.66,.36),2.); s.glow((X,YF+.6,ZC+18.3),'#ffc98a',.7,.9); s.box((X,YF+.6,ZC+19.6),(2,1.3,1.5),'gasket',None,.2); s.lathe((X,YF+.6,ZC+18.4),[(0,-.7),(.6,-.5),(.8,0),(.8,.5)],'bulbw',None,16,'none')
        h=(X+21.8,YF+2.0); an=.34; C,Sn=math.cos(an),math.sin(an); c=(h[0]+19.4*C,h[1]+19.4*Sn,ZC)      # its door, wide open, leaning against the neighbour
        for R_,rr_,m_ in((17.6,1.5,'chrome'),(15.4,.9,'gasket')): s.tube([(c[0]+R_*math.cos(t)*C,c[1]+R_*math.cos(t)*Sn,ZC+R_*math.sin(t)) for t in np.linspace(0,2*math.pi,64,endpoint=False)],rr_,m_,True,'prop',8)
        s.box((h[0]+.1,h[1]-1.2,ZC+7),(3.0,2.0,3.4),'chrome',None,.3); s.box((h[0]+.1,h[1]-1.2,ZC-7),(3.0,2.0,3.4),'chrome',None,.3); s.box((c[0]+17.4*C,c[1]+17.4*Sn+1.2,ZC),(1.2,1.6,5),'gasket',None,.4,(0,0,an)); s.meta.setdefault('panes',[]).append([c[0],ZC,-c[1],15.2,-an])
        s.box((X-22.4,YF+.9,ZC),(1.0,1.2,2.4),'gasket',None,.2); s.box((X-22.0,YF+1.35,ZC),(4.4,.12,1.3),'tapey',None,0,(0,.25,0)); s.box((X-22.4,YF+1.4,ZC+.3),(1.2,.12,4.2),'tapey',None,0,(0,.1,0))
        s.artbox((X-14.6,YF+.16,52.8),(8.8,.12,4.2),{'+y':A['ooo']},'page',None,(0,.05,0),0,gloss='artn')
    else:
        ring(s,(X,YF+.6,ZC),16.4,1.6,'chrome'); ring(s,(X,YF+.3,ZC),18.4,.5,'gasket'); s.box((X-18.6,YF+1.4,ZC),(1.6,2.0,5.4),'chrome','prop',.5); s.cyl((X,YF+.6,ZC),18,3.2,None,'Y','prop',30,0,lm='phys')
        bore(s,X,ZC,18.4,YF-.3,YF-DD,'perf'); a=np.linspace(0,2*np.pi,48,endpoint=False); o=mesh('dbk',[(X+18.4*math.sin(t),YF-DD+.2,ZC-18.4*math.cos(t)) for t in a],[tuple(range(48))[::-1]],None,False); o=s.add(o,'perf',None); o.data.flip_normals() if o.data.polygons[0].normal.y<0 else None
        light('POINT',(X,YF-5,ZC+13),1900,(1.,.70,.40),1.2); TUM.append([round(X,1),ZC,-YF+17,13.6]); s.meta.setdefault('panes',[]).append([X,ZC,-YF-.5,15.4,0])
    if dr: tubecol(X); card(X); XR=np.linspace(X-17.6,X-.2,23); YR=np.linspace(YF,YF+25,27); XX,YY=np.meshgrid(XR,YR,indexing='ij'); s.sheet(XX,YY,rampo(XX-X,YY),'card','paper','near',.35)
    if dr:      # what holds the bent cardboard up, and a strip of tape at its foot
        for yy in(YF+7,YF+18):
            zt=float(rampz(0,yy+3.9))-.5; s.box((X+6,yy,zt/2),(9,7,zt),'card','prop',.2)
        soapbox(s,X-4.4,YF+20.5,0,1,.0,HT-.45,8.4,5.4); soapbox(s,X-13.2,YF+20.5,0,3,.0,HT-.45,8.4,5.4); soapbox(s,X-9,YF+8,0,0,.0,float(rampo(0,YF+8))-.45,9,5.4)
        s.box((X+16.6,YF+8,(float(rampz(16,YF+12.5))-.5)/2),(1.2,9,float(rampz(16,YF+12.5))-.5),'card','prop',.1); s.box((X-8.9,YF+25,HT-.15),(17.4,1.8,.5),'tapey',None,.1)
s.box((-248,YF-21,39),(4,41,78),'satin','prop',0); s.box((-31,YF-21,91.5),(338,42,25),'coral','prop',0,lm='far'); s.box((-31,YF+.6,79.6),(338,1.6,1.4),'chrome',None,.3); s.box((-31,YF+.6,102.6),(338,1.6,1.4),'chrome',None,.3)
neontext(s,'Spin City','Pacifico-Regular',(-54,YF+1.4,91),19,'+y','neonp',.46); light('AREA',(-54,YF+5,91),6500,(1.,.25,.5),46,(-54,-20,40)); neontube(s,[(-196,YF+.45,84),(-106,YF+.45,84)],'neont',.34); neontube(s,[(-196,YF+.45,99),(-106,YF+.45,99)],'neont',.34); neontube(s,[(-2,YF+.45,84),(130,YF+.45,84)],'neont',.34); neontube(s,[(-2,YF+.45,99),(130,YF+.45,99)],'neont',.34)
for x in(-170,-126,20,66,112): light('AREA',(x,YF+4,91),2200,(.15,.9,.85),30,(x,-30,20))
[ring(s,(x,YF+.45,91.5),q,.3,m,lm='none') for x in(-150,64) for q,m in((5.2,'neony'),(2.4,'neonp'))]
# ---- the sign over the fork: on the left a ring of arrows that shows the dryer (lit by src/gfx/night.js), on the right the road that is always open
SX,SY,SZ=-80.,-15.,37.; s.box((SX,SY,SZ),(2.6,46,23),'black',None,.8); s.box((SX,SY,SZ),(1.8,47.4,24.4),'chrome',None,.6); s.box((SX+1.36,SY+.5,SZ),(.2,.5,18),'satin',None,0)
for y in(SY-19,SY+19): s.tube([(SX,y,SZ+12),(SX,y,104)],.22,'chrome',False,None,5)
for P_ in([(8.4,-7.4),(8.4,-.6),(10.2,3.8),(15.2,7.0)],[(11.4,8.2),(15.6,7.3),(14.2,3.2)]): s.tube([(SX+1.9,SY+P_[k][0]-1.0,SZ+P_[k][1]) for k in range(len(P_))],.62,'neonw',False,None,8,lm='none')
s.meta['sign']=[SX+1.5,SZ,-(SY-11.8),7.6]; light('AREA',(SX+4,SY+10,SZ),900,(1.,.92,.8),14,(SX+60,SY+10,20))
for x,y,a in((-61.5,-15.2,-2.25),(-66.4,-22.6,-1.95),(-69.4,-30.4,-1.7)):
    for sg in(1,-1): c_,q_=math.cos(a),math.sin(a); s.box((x-c_*1.1+q_*sg*-1.55,y-q_*1.1+c_*sg*1.55,.05),(4.2,1.0,.05),'tapey',None,0,(0,0,a-sg*.62),lm='share')
# ---- the washers
WY=86.; LEAK=8; s.meta['ports']=[]
for q in range(10):
    X=-184+33*q; leak=q==LEAK; holeplate(s,X,21,X-16,X+16,4,37,10.4,WY,'enamel',sg=-1,n=64); s.box((X,WY+18.7,2),(31,35,4),'gasket','prop',.2); [s.box((X+a*15.9,WY+18.5,25),(.4,37,42),'satin','prop',0) for a in(1,-1)]; s.box((X,WY+18.5,46.2),(32,37.4,.9),'enamel','prop',.3); s.box((X,WY+20,25),(31,32,40),None,'prop',0,lm='phys')
    s.artbox((X,WY+.7,41.4),(31.4,1.6,8.6),{'-y':A[f'wasp{q%3}']},'satin',None,(-.12,0,0),.1,gloss='artng'); s.artbox((X+12.8,WY-.2,8),(4,.3,4),{'-y':A[f'num{q+1}']},'teal',None,(0,0,0),0,gloss='artng'); s.box((X-9.5,WY-.3,8),(8,.6,4.2),'satin',None,.2); s.box((X-9.5,WY-.7,9.2),(5,.3,.6),'gasket',None,0)
    bore(s,X,21,10.5,WY+.3,WY+14,'satin'); 
    if not leak: ring(s,(X,WY-.7,21),11.2,1.15,'chrome',n=48); ring(s,(X,WY-.1,21),12.8,.4,'gasket',n=48); s.box((X-12.4,WY-1.5,21),(1.4,1.4,4),'chrome',None,.4); s.cyl((X,WY-.5,21),12,2.4,None,'Y','prop',26,0,lm='phys'); s.meta['ports'].append([X,21,-WY-.1,10.4,q])
    else:
        h=(X+12.6,WY-1.4); an=-.5; s.box((X+12.8,WY-.9,21),(2.4,2.2,4),'chrome',None,.4); C,Sn=math.cos(an),math.sin(an); c=(h[0]+11.6*C,h[1]+11.6*Sn); s.tube([(c[0]+11*math.cos(t)*C,c[1]+11*math.cos(t)*Sn,21+11*math.sin(t)) for t in np.linspace(0,2*math.pi,48,endpoint=False)],1.2,'chrome',True,'prop',8); s.meta['panes'].append([c[0],21,-c[1],10,-an])
        fr=random.Random(4)
        for k in range(46): t=fr.random(); a=fr.uniform(-1,1); q_=fr.uniform(1.3,3.4)*(1-.2*t); s.lathe((X+a*(8-1.5*t)*(.6+.8*t),WY+2.5-t*6.5+fr.uniform(-1,1),17-13.5*t**1.5+fr.uniform(-2,3.4)*(1-t*.5)),[(q_*math.sin(u),-q_*math.cos(u)) for u in np.linspace(0,math.pi,9)],'foam',None,14)
for y in(-1,): s.box((-35.5,122.4,47.5),(331,3,3),'satin',None,.4)
for q in range(10): X=-184+33*q; [s.tube([(X+a,121.4,46),(X+a,121.4,h_)],.55,m) for a,m,h_ in((-3,'pinr',60),(3,'xblue',62.6))]; s.lathe((X+3,121.4,54),[(.5,-.9),(1.0,-.7),(1.4,0),(1.0,.7),(.5,.9)],'chrome',None,12); s.lathe((X-3,121.4,54),[(.5,-.9),(1.0,-.7),(1.4,0),(1.0,.7),(.5,.9)],'chrome',None,12)
[s.tube([(-205,124.5,z_),(-205,122,z_),(-204.4,121.4,z_),(117.4,121.4,z_),(118,122,z_),(118,124.5,z_)],.9,m) for z_,m in((60,'pinr'),(62.6,'xblue'))]; [s.box((x,122.9,61.3),(1.4,2.2,5.4),'satin',None,.2) for x in range(-184,118,66)]
s.artbox((-52,123.6,80),(112,.8,18),{'-y':A['rules']},'black',None,(0,0,0),0,gloss='artn'); neontext(s,'WASH','Righteous-Regular',(-150,122.4,81),19,'-y','neont',.42); light('AREA',(-150,116,81),3000,(.15,.9,.85),30,(-150,40,20)); neontext(s,'WASH','Righteous-Regular',(52,122.4,81),19,'-y','neont',.42); light('AREA',(52,116,81),3000,(.15,.9,.85),30,(52,40,20))
for x in(-184,-118,-52,14,96): light('AREA',(x+14,83,20),900,(.35,.78,1.),16,(x+14,50,4))
r=s.rng
for q,(k,x) in enumerate(((0,-190),(2,-178),(1,-120),(3,-60),(0,16),(2,28))): soapbox(s,x,100+q%3*3,46.7,k,.2*(q%3)-.2)
towels(s,-150,104,46.7,5,.1); towels(s,-88,102,46.7,3,-.2); towels(s,110,104,46.7,4,.15); lump(s,-26,101,49.6,5.6,'cloth4',3); lump(s,50,100,49.4,5,'cloth1',5)
def bottle(x,y,z,m,m2,k=1.): s.lathe((x,y,z),[(0,0),(2.6*k,0),(2.8*k,.5*k),(2.8*k,7*k),(2.2*k,8.6*k),(1.2*k,9.4*k),(1.2*k,10*k)],m,None,24,scale=(1,.72,1)); s.lathe((x,y,z),[(1.15*k,9.7*k),(1.6*k,9.8*k),(1.6*k,12*k),(0,12.2*k)],m2,None,18); s.cyl((x,y,z+5*k),2.4*k,10*k,None,'Z','prop',12,0,lm='phys')
bottle(-104,103,46.7,'plasticb','plasticy'); bottle(-70,105,46.7,'pinr','cream'); bottle(82,104,46.7,'plasticg','cream',1.1)
# ---- the folding table, and what waits on it
for x0,x1 in((38,94.97),(95.03,152)):
    s.box(((x0+x1)/2,0,TH-.55),(x1-x0,42,1.1),'laminate','wood',.35); s.box(((x0+x1)/2,0,TH-1.0),(x1-x0+.4,42.4,.7),'chrome',None,.2)
    for x in(x0+5,x1-5):
        for y in(-16,16): s.box((x,y,(TH-1.4)/2+.5),(1.7,1.7,TH-2.4),'chrome','prop',.3); s.lathe((x,y,0),[(1.7,0),(1.7,.5),(1,.9)],'gasket',None,14)
        s.box((x,0,TH-2.0),(1.4,32,1.4),'chrome',None,.3)
    s.box(((x0+x1)/2,0,7),(x1-x0-8,34,.8),'laminate','prop',.3)
soapbox(s,60,-9,7.4,1,.2); soapbox(s,74,-8,7.4,3,-.1); soapbox(s,78,4,7.4,0,.5); towels(s,118,0,7.4,6,.1,13,9.5); towels(s,137,2,7.4,2,1.5,15,14); gablecat(s,137,2,10.9,.6); lump(s,50,5,10.6,6,'cloth2',8)
towels(s,124,-12.6,TH,5,.06,12,8.6,ks=[1,5,1]); towels(s,137,-14,TH,3,-.1,11,8,ks=[5,0]); towels(s,91,13.4,TH,6,.05,12,8.6,ks=[0,5,2]); towels(s,104,14.2,TH,3,.2,11,7.6,ks=[6]); towels(s,64,-13.8,TH,5,-.05,12,8,ks=[3,5]); towels(s,51,-14.6,TH,2,.2,11,7,ks=[7,4]); bottle(80,-15.4,TH,'plasticw','xblue',.8); bottle(116,15.6,TH,'duck','pinr',.8)
for q,(x,y,a) in enumerate(((70,15.2,.3),(77,16.6,-.5))): s.artbox((x,y,TH+.25+q*.3),(6.4,8.6,.4),{'+z':A[f'mag{q}']},'page',None,(0,0,a),0,gloss='artng')
for x in(66,124): s.box((x,0,79),(34,4.4,1.2),'enamel',None,.3); s.box((x,0,78.2),(32,2.6,.6),'tubew',None,.1,lm='none'); [s.tube([(x+a*15,0,79.6),(x+a*15,0,104)],.14,'black') for a in(1,-1)]; light('AREA',(x,0,77.4),3600,(.92,.96,1.),26,(x,0,TH))
# the bedding on its way to the floor
x=np.linspace(SLX0+.8,SLX1-.5,74); y=np.linspace(-21,21,57); XX,YY=np.meshgrid(x,y,indexing='ij'); s.sheet(XX,YY,cloth(XX,YY),'quilt','cloth','near')
XX,YY=np.meshgrid(np.linspace(SLX0+.6,SLX0+7,5),np.linspace(-19.6,19.6,30),indexing='ij'); s.sheet(XX,YY,TH+.055+.0*XX,'quilt','cloth','near')
for q,(a,b,k,m,sd) in enumerate(((22,24.5,6.5,'cloth5',1),(-4,24,6.5,'cloth1',2),(-24,22,5,'cloth0',3),(14,-25,7,'cloth2',4),(-10,-23.5,6,'cloth6',5),(33,26,5.5,'cloth3',7),(32,-27,6,'cloth5',9))): lump(s,a,b,k*.5,k,m,sd+10,.55,'near','cloth')
# ---- carts with washing in them
def cart(x,y,rz,full=(0,1,2),hang=False):
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,c); hx,hy,z0,z1=14.5,9.6,11,29
    for c_ in(z0,z1): s.tube([P(-hx,-hy,c_),P(hx,-hy,c_),P(hx,hy,c_),P(-hx,hy,c_)],.55 if c_==z1 else .42,'chrome',True)
    for k in range(-5,6): a=k/6*hx; [s.tube([P(a,b,z1),P(a,b*.98,z0)],.17,'chrome',False,None,4) for b in(-hy,hy)]; s.tube([P(a,-hy,z0),P(a,hy,z0)],.17,'chrome',False,None,4)
    for k in range(-3,4): b=k/4*hy; [s.tube([P(a,b,z1),P(a,b,z0)],.17,'chrome',False,None,4) for a in(-hx,hx)]
    for c_ in(17,23): s.tube([P(-hx,-hy,c_),P(hx,-hy,c_),P(hx,hy,c_),P(-hx,hy,c_)],.2,'chrome',True,None,4)
    for a in(-1,1):
        for b in(-1,1): s.tube([P(a*hx,b*hy,z0),P(a*(hx+.6),b*hy,3.4)],.5,'chrome'); s.lathe(P(a*(hx+.6),b*hy,2.2),[(0,-.6),(1.7,-.6),(1.9,-.3),(1.9,.3),(1.7,.6),(0,.6)],'gasket',None,18).rotation_euler=(math.pi/2,0,rz+.4*a+.7*b); s.cyl(P(a*(hx+.6),b*hy,2),1.9,4,None,'Z','prop',10,0,lm='phys')
    s.tube([P(-hx-.6,-hy,3.4),P(hx+.6,-hy,3.4),P(hx+.6,hy,3.4),P(-hx-.6,hy,3.4)],.42,'chrome',True)
    if hang: s.tube([P(-hx,0,z1),P(-hx,0,62),P(hx,0,62),P(hx,0,z1)],.55,'chrome')
    s.add(box('b',P(0,0,(z0+z1)/2),(2*hx+1,2*hy+1,z1-z0),None,None,0,(0,0,rz)),None,'prop','phys')
    for q,k in enumerate(full): lump(s,*P(-7+q*7,(-2,2.4,-1.4)[q%3],z0+7+2.5*(q%2)),7.4,f'cloth{k}',int(abs(x)+q*3),.78)
CX,CY=-176,4; cart(CX,CY,.35,(1,5,0),True); cart(84,-52,1.9,(2,6,4)); cart(-127.5,62,-.08,(3,0,5),False)
def shirts():     # on the rail of the first cart: shoulders, short sleeves, a collar
    C,Sn=math.cos(.35),math.sin(.35)
    for q,k in enumerate((0,5,1,2)):
        a=-9+q*6; V_=np.linspace(0,1,17); W_=np.linspace(-1,1,25); VV,WW=np.meshgrid(V_,W_,indexing='ij'); hw=np.interp(VV,[0,.06,.16,.30,.34,.40,1],[2.4,6.4,9.6,10.4,6.6,6.2,6.6]); b=WW*hw; z=60.6-VV*25-np.maximum(0,np.abs(b)-2.4)**1.05*np.interp(VV,[0,.12,.32,.42],[.50,.62,.45,.0]); d=(.55*np.sin(b*1.1+q)+.3*np.sin(b*2.3+q*2))*sstep(.1,.7,VV); X_=CX+(a+d)*C-b*Sn; Y_=CY+(a+d)*Sn+b*C; v_,f_=grid(np.stack([X_,Y_,z],-1)); o=mesh('sh',v_,f_,None,True); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.45; s.add(o,f'cloth{k}',None)
        s.tube([(CX+a*C+w*Sn,CY+a*Sn-w*C,60.4+h) for w,h in((3.4,-.9),(0,.5))]+[(CX+a*C,CY+a*Sn,62.3),(CX+(a+.5)*C,CY+(a+.5)*Sn,62.6)],.14,'chrome',False,None,4); s.tube([(CX+a*C-w*Sn,CY+a*Sn+w*C,60.4+h) for w,h in((3.4,-.9),(0,.5))],.14,'chrome',False,None,4)
shirts()
# ---- round the walls: chairs, sweets for the washing, the noticeboard
def seat(x,y,rz,m):
    C,Sn=math.cos(rz),math.sin(rz); u=np.linspace(0,1,16); w=np.linspace(-1,1,13); U_,W_=np.meshgrid(u,w,indexing='ij'); a=np.interp(U_,[0,.08,.5,.62,1],[7.6,8,-3.6,-5.6,-8.4]); z=np.interp(U_,[0,.08,.45,.6,1],[12.2,13.2,12.6,14.6,28]); hw=np.interp(U_,[0,.1,.5,.8,1],[7,7.8,7.8,7.2,5.2]); z=z+np.abs(W_)**3*np.interp(U_,[0,.5,1],[1.6,3.2,.4]); a=a+np.abs(W_)**3*np.interp(U_,[0,.55,1],[0,1.0,2.4]); X_=x+a*C-W_*hw*Sn; Y_=y+a*Sn+W_*hw*C; v,f=grid(np.stack([X_,Y_,z],-1)); o=mesh('seat',v,[q[::-1] for q in f],None,True); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.6; s.add(o,m,None); s.box((x,y,11.4),(9,4,2.8),'grease',None,.2,(0,0,rz)); s.add(box('b',(x-1*C,y-1*Sn,14),(15,15,5),None,None,0,(0,0,rz)),None,'prop','phys')
for q,y in enumerate((-46,-29,-12,5,22,39)): seat(-236,y,0,('orange','teal')[q%2])
s.box((-236,-3.5,9.6),(2.4,104,1.6),'grease','prop',.3); [(s.box((-236,y,4.8),(2,2,9.6),'grease','prop',.2),s.box((-236,y,.5),(14,2.2,1),'grease','prop',.3)) for y in(-44,-3.5,37)]
TX,TY=-128,-13; s.box((TX,TY,11),(17,26,1),'laminate','prop',.3); [s.box((TX+a*7,TY+b*11,5.4),(1.2,1.2,10.6),'chrome','prop',.2) for a in(1,-1) for b in(1,-1)]; [s.artbox((TX+a,TY+b,11.7+.35*(k%2)),(6.2,8.2,.35),{'+z':A[f'mag{k}']},'page',None,(0,0,c),0,gloss='artng') for k,(a,b,c) in enumerate(((-2,-7,.3),(3,1,-.4),(-2.6,9.2,1.4)))]
window(s,*WIN,nx=3,nz=1,sill=3); hw=light('AREA',(-264,3,60),15000,(1.,.62,.34),50,(-150,0,0)); light('AREA',(-262,3,74),6000,(.4,.55,1.),60,(-170,10,0))
neontext(s,'OPEN','Righteous-Regular',(-251.6,-28,66),20,'-x','neonp',.42); neontext(s,'24 hours','Pacifico-Regular',(-251.6,28,66),17,'-x','neony',.36); light('AREA',(-246,-28,66),2600,(1.,.25,.5),26,(-190,-28,0)); light('AREA',(-246,28,66),2600,(1.,.7,.25),26,(-190,28,0))
# the street door
for y in(85,111): s.box((-251,y,35),(3,2.4,70),'satin','prop',.3)
s.box((-251,98,69),(3,28,2.4),'satin','prop',.3); s.box((-251,98,4),(2.4,24,8),'satin','prop',.3); s.box((-249.4,98,33),(1.2,24,2),'chrome','prop',.4); q_=mesh('sky2',[(-253,84,0),(-253,112,0),(-253,112,70),(-253,84,70)],[(0,1,2,3)],None,False); q_.visible_shadow=False; s.add(q_,'nightsky',None,'none'); s.box((-252.6,98,35),(.6,28,70),None,'prop',0,lm='phys')
s.box((-234,98,.35),(24,20,.7),'gasket','rug',.3)
# the machines that sell things
def vend(k,x,y,w,h,d,facing,m,body='satin',glow=(1.,.5,.4),e=1500): rz={'+y':0,'-x':math.pi/2}[facing]; C,Sn=math.cos(rz),math.sin(rz); s.box((x,y,h/2),(w,d,h),body,'prop',.6,(0,0,rz)); s.artbox((x-Sn*(d/2+.15),y+C*(d/2+.15),h/2),(w-2.4,.4,h-2.4),{'+y':A[k]},'black',None,(0,0,rz),0,gloss=m); light('AREA',(x-Sn*(d/2+2),y+C*(d/2+2),h*.55),e,glow,min(w,h)*.7,(x-Sn*60,y+C*60,0)) if e else None
vend('soda',152,-104,26,52,25,'+y','litn','pinr',(1.,.35,.3),2600); vend('soapv',181,-104,30,42,26,'+y','litn','teal',(.6,1.,.95),1700); vend('change',193,-68,16,26,11,'-x','artng'); s.box((193,-68,13),(11,16,26),None,'prop',0,lm='phys')
signplane(s,'lost',(199.7,28,54),54,37,'-x'); signplane(s,'clock',(198.8,84,76),20,20,'-x','artng'); ring(s,(198.4,84,76),10.4,.7,'coral','X'); signplane(s,'prices',(199.7,-88,56),28,36,'-x'); signplane(s,'postn0',(199.7,-20,54),23,33.5,'-x'); signplane(s,'postn1',(-249.7,-90,52),23,33.5,'+x')
s.box((197,110,70),(8,26,18),'black','prop',.8); s.artbox((192.8,110,70),(.3,23,14),{'-x':A['tv']},'black',None,(0,0,0),0,gloss='scrn'); s.box((199,110,58),(2.4,3,8),'grease',None,.2); light('AREA',(190,110,70),900,(.5,.7,1.),16,(150,80,0))
# a deep sink in the corner
s.box((158,106,24),(34,27,2),'enamel','prop',.8); s.box((158,120.6,33),(36,2,22),'enamel','prop',.5); [s.box((158+a*15,106+b*11,11.5),(2,2,23),'satin','prop',.2) for a in(1,-1) for b in(1,-1)]; [s.box((158+a*16,106,30),(2,27,11),'enamel','prop',.6) for a in(1,-1)]; s.box((158,93.4,30),(34,2,11),'enamel','prop',.6); s.tube([(158,119,42),(158,119,47),(158,113,49.4),(158,107,48),(158,106,45)],.9,'chrome'); [s.lathe((158+a,119,44),[(0,-.4),(1.8,-.2),(1.8,.6),(0,.9)],m,None,16) for a,m in((-5,'pinr'),(5,'xblue'))]; lump(s,152,104,29,7,'cloth2',21); s.tube([(170,93,36),(170,91.6,32),(170,91.4,20)],1.1,'cloth0')
# the yellow sign, a bucket, baskets
for sg in(1,-1): s.artbox((2+sg*2.6,38,8.6),(.7,12,17.6),{'+x' if sg>0 else '-x':A['wet']},'duck','prop',(0,sg*-.27,0),.2,gloss='artng')
s.lathe((-30,40,0),[(0,.5),(6.2,.5),(7.4,12),(7.9,12.4),(7.9,13.2),(7.2,13.2),(6.0,1.2),(0,1.2)],'duck','prop',36); s.lathe((-30,40,10),[(0,0),(7,0)],'water',None,30); s.tube([(-30-7.7,40,12.8),(-31,40.4,18),(-30+4,41,19.6),(-30+7.7,40,12.8)],.22,'satin'); s.tube([(-30.5,40.5,2),(-9.5,19.5,44)],.62,'pine'); [s.tube([(-29+.6*math.cos(t),39+.6*math.sin(t),6),(-29.6+3.6*math.cos(t),39.4+3.6*math.sin(t),2.6)],.5,'cream') for t in np.linspace(0,6.28,13)]
def basket(x,y,rz,m,full=()):
    hx,hy=11.5,8; C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,c); t=np.linspace(0,2*np.pi,48,endpoint=False); se=lambda k,a:(math.copysign(abs(math.cos(a))**.5,math.cos(a))*hx*k,math.copysign(abs(math.sin(a))**.5,math.sin(a))*hy*k)
    for z,k,q in((.5,.84,.5),(4.6,.89,.4),(8.6,.94,.4),(12.6,1,.75)): s.tube([P(*se(k,a),z) for a in t],q,m,True)
    for a in t[::2]: s.tube([P(*se(.84,a),.4),P(*se(1,a),12.6)],.36,m,False,None,4)
    s.box((x,y,.7),(17,11,.5),m,None,.2,(0,0,rz)); s.add(box('b',(x,y,6.5),(21,15,13),None,None,0,(0,0,rz)),None,'prop','phys'); [lump(s,*P(-4+q*7,q*1.5-1,8.6+q),6.2,f'cloth{k}',int(abs(x)+q),.8) for q,k in enumerate(full)]
basket(-58,20,.5,'plasticw',(1,4)); basket(26,-56,-.3,'plasticb',(0,5)); basket(-228,72,1.2,'plasticr',(3,2))
soapbox(s,-44,32,0,2,.4); soapbox(s,134,-60,0,0,-.3); soapbox(s,142,-52,0,1,.5)
for q,(x,y,k,m,sd) in enumerate(((-146,-6,4.5,'cloth7',31),(-166,24,5,'cloth0',33),(-24,-60,5.5,'cloth1',35),(170,-30,5,'cloth3',37),(150,-66,6,'cloth4',39))): lump(s,x,y,k*.42,k,m,sd,.5,'near','cloth')
s.supports()
if WAY=='cut': way(KC)
else:
    q=lambda a:[round(float(v),3) for v in yup(np.asarray(a)).ravel()]; sty=sorted(set(KC[5])); SC=np.r_[0,np.cumsum(np.linalg.norm(np.diff(KC[0],axis=0),axis=1))]; FK=round(float(SC[np.argmax(far>1.5)])); JN=round(float(SC[len(far)-np.argmax(far[::-1]>3.2)])); print('FORK',FK,'JOIN',JN)
    s.meta['cut']=dict(p=q(KC[0]),u=q(KC[2]),w=[round(float(v),2) for v in KC[4]],st=[sty.index(v) for v in KC[5]],styles=sty,fork=FK,join=JN)
s.meta['mach']=dict(k='laundry',drums=[dict(x=X1,y=ZC,r=DR,z=[-YF,-YF+DD],o=0)],foam=dict(x=[18,123],z=[-86.5,-34],src=[80,-84],h=2.4,top=6),tumble=TUM)
for k,(x,y,rz) in enumerate(((-36,26,.4),(12,-30,2.),(-190,34,1.),(-152,-14,.2),(166,20,.7))): s.prop('sock',x,y,0,rz,c=k)
line(s,'coin',.03,.09,7,10.6); line(s,'cork',.60,.64,4,-10.8); line(s,'coin',.955,.99,5,11)
s.meta.update(title='Spin City',key=[-241,1.6,-19],moonDir=[.3,-1,.2])
if __name__=='__main__': main(s,(-60,20,18),nearsize=int(os.environ.get('NEAR',4096)),floorsize=2048,farsize=1024)
