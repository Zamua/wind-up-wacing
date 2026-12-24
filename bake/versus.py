# The rooms of the party games: rooms of the house again, without the track and laid out for a game. NOHALL=1 python3 bake/versus.py ptable|ptown|ppaint|pbowl
# Takes the text of the room's own script (kitchen.py, bedroom.py, bowling.py), leaves out what belongs to the course and adds what the game needs, so a change there shows here after the next bake.
import sys, re; sys.path[:0]=['/home/user/race','/home/user/race/game/bake']
from mapkit import *
WHO=sys.argv[1]; HERE='/home/user/race/game/bake/'
def script(f,drop=(),swap=()):
    out=[]; skip=False
    for l in open(HERE+f+'.py').read().split('\n'):
        if skip and not l.startswith((' ','\t',']')): skip=False
        if skip: continue
        if l.startswith('if __name__') or l.startswith(('from ','import ')): skip=l.startswith('if __name__'); continue
        if any(l.startswith(d) for d in drop): skip=True; continue
        for a,b in swap:
            if a in l: l=l.replace(a,b)
        out.append(l)
    return '\n'.join(out)
def ring(pts,z,w): return [[(x,y,z,w,'tape') for x,y in pts]]
def oval(cx,cy,rx,ry,n=10): return [(cx+rx*math.cos(a),cy+ry*math.sin(a)) for a in np.linspace(0,-2*math.pi,n,endpoint=False)]
def ballm(s,c,r,m,col=None,n=20,sc=None): return s.lathe(c,[(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(0,math.pi,n//2+2)],m,col,n,scale=sc)
def hat(s,x,y,z,c,rot=None,k=1.):
    o=s.lathe((x,y,z),[(0,.02),(3.1*k,0),(3.2*k,.2*k),(.2*k,8.6*k),(0,8.7*k)],c,'prop',30); q=ballm(s,(x,y,z+8.8*k),.95*k,'pinw',None,14)
    b=s.lathe((x,y,z),[(3.14*k,.5*k),(3.2*k,.8*k),(2.62*k,2.2*k),(2.56*k,2.0*k)],'pinw',None,30)
    if rot:
        M_=Matrix.Translation((x,y,z))@Euler(rot).to_matrix().to_4x4()@Matrix.Translation((-x,-y,-z))
        for e in(o,q,b): e.matrix_world=M_@Matrix.Translation(e.location)
        bpy.context.view_layer.update()
def cup(s,x,y,z,c,h=8,r0=1.8,r1=2.5,fill='bark',straw=True):
    n=30; a=np.linspace(0,2*np.pi,n+1); v=[];f=[]
    for i in range(n+1): v+=[(r0*math.cos(a[i]),r0*math.sin(a[i]),0),(r1*math.cos(a[i]),r1*math.sin(a[i]),h)]
    for i in range(n): f.append((2*i,2*i+2,2*i+3,2*i+1))
    o=mesh('cup',v,f,None,True); o.location=(x,y,z); s.add(o,c,None); s.lathe((x,y,z),[(r1-.02,h-.35),(r1+.16,h-.3),(r1+.18,h+.1),(r1-.1,h)],'pinw',None,30)
    for g in(.32,.42): s.lathe((x,y,z),[(r0+(r1-r0)*g+.03,h*g),(r0+(r1-r0)*(g+.05)+.03,h*(g+.05))],'pinw',None,30)
    s.lathe((x,y,z),[(r1*.9,h*.7),(0,h*.7)],fill,None,20); s.cyl((x,y,z+h/2),r1-.1,h,None,'Z','prop',14,0,lm='phys')
    if straw: s.tube([(x,y,z+1),(x+1.4,y+.6,z+h+3.4),(x+3,y+1,z+h+4.0)],.24,'pinr')
def balloon(s,x,y,z,c,tie,k=1.):
    s.lathe((x,y,z),[(5.2*k*math.sin(a),-6.2*k*math.cos(a)-(1.0*k if a<.3 else 0)) for a in np.linspace(0,math.pi,17)],c,None,26); s.lathe((x,y,z-7.4*k),[(0,.9*k),(.35*k,.4*k),(.9*k,-.5*k),(0,-.3*k)],c,None,10)
    q=np.linspace(0,1,9); s.tube([(x+(tie[0]-x)*t+math.sin(t*7)*.5*(1-t)*t*4,y+(tie[1]-y)*t,z-7.6*k+(tie[2]-z+7.6*k)*t) for t in q],.10,'cream')
def bunting(s,a,b,sag,n,cols,size=5,facing='y'):
    a,b=np.array(a,float),np.array(b,float); P=[a+(b-a)*t-np.array([0,0,sag*4*t*(1-t)]) for t in np.linspace(0,1,n*4+1)]; s.tube([tuple(p) for p in P],.16,'cream',res=4); d=(b-a)/np.linalg.norm(b-a)
    for i in range(n):
        p,q=P[i*4+0],P[i*4+3]; m=(p+q)/2; o=mesh('bt',[tuple(p),tuple(q),(m[0],m[1],m[2]-size)],[(0,1,2),(2,1,0)],None,False); s.add(o,cols[i%len(cols)],None)
FL=('pinr','duck','skyblue','green','orange','purple')

if WHO=='ptable':
    src=script('kitchen',('hx,hy,hr','def hel','s.course','# the slide','_s=','s.build','# breakfast','z=39','s.artbox((-14,4','s.lathe((-30,-37','s.lathe((-66','r=s.rng','for i in range(46)','# the tower','for i,(k,h) in enumerate(((\'can0\',9)','s.artbox((hx','s.supports','line(','s.meta.update','chair(','# hall'),(("s=Room('kitchen'","s=Room('ptable'"),))
    src=src.replace("shell(s,","s.course(ring(oval(-31,-18,30,17),39.0,12)); r=s.rng; A_=s.ART\nshell(s,",1)
    # the hall's own lines start with s.box((60 and stay: the door has to lead somewhere
    exec(src); A_=s.ART; T0=39.0; cx,cy=tc
    M('pcloth','fabric','#efe7d6',.95,0,10,'#e6dcc8'); M('pedge','fabric','#c3352b',.95,0,10); M('frost','plain','#f6ead9',.42,0,16,'#f3e4d2'); M('frostp','plain','#ef8fa8',.36,0,16); M('sponge','plaster','#e3b26a',.95,0,9,'#d9a55c'); M('jam','plain','#b3182c',.25,0,16); M('chocs','plain','#4a2a1a',.4,0,16)
    chair(-52,-55,math.pi/2+.06); chair(-6,19,-math.pi/2+.14); chair(33,-24,math.pi+.22)
    # the cloth: flat on the table, falling in folds over its edges, with a red border you can see coming
    L_,W_=(TX1-TX0)/2+.35,(TY1-TY0)/2+.35; dp=10.5; n,m=190,130; U,V=np.meshgrid(np.linspace(-L_-dp,L_+dp,n),np.linspace(-W_-dp,W_+dp,m),indexing='ij'); ex,ey=np.clip(np.abs(U)-L_,0,None),np.clip(np.abs(V)-W_,0,None); mn=np.minimum(ex,ey); mx=np.maximum(ex,ey); out=(.25+.9*np.sin(np.where(ex>ey,V,U)*.55)*.55+.35)*(mx/dp)**.8
    X=cx+np.sign(U)*(np.minimum(np.abs(U),L_)+np.where(ex>0,out*(ex>=ey)+mn*.55,0)); Y=cy+np.sign(V)*(np.minimum(np.abs(V),W_)+np.where(ey>0,out*(ey>ex)+mn*.55,0)); Z=T0+.10-mx*.97-mn*.18+np.where(mx>0,0,.03*np.sin(U*.31+V*.17)*np.sin(V*.23))
    s.sheet(X,Y,Z,'pcloth',None,'near')
    def band(g0,g1,z):
        for (xa,xb,ya,yb) in((cx-L_+g0,cx+L_-g0,cy-W_+g0,cy-W_+g1),(cx-L_+g0,cx+L_-g0,cy+W_-g1,cy+W_-g0),(cx-L_+g0,cx-L_+g1,cy-W_+g1,cy+W_-g1),(cx+L_-g1,cx+L_-g0,cy-W_+g1,cy+W_-g1)): s.box(((xa+xb)/2,(ya+yb)/2,z),(xb-xa,yb-ya,.02),'pedge',None,0)
    band(1.0,2.5,T0+.15); band(3.1,3.5,T0+.15)
    # the cake, with a slice gone
    kx,ky=cx,cy; miss=.62; rot0=-1.25
    s.lathe((kx,ky,T0+.1),[(0,0),(5.5,0),(5.2,.5),(2.0,1.0),(1.9,1.5),(9.6,1.9),(10.3,2.3),(10.2,2.55),(9.4,2.35),(0,2.3)],'plasticw',None,64); s.cyl((kx,ky,T0+1.2),9.9,2.4,None,'Z','prop',28,0,lm='phys')
    s.meta['icing']=[]; BEAD=lambda x,y,z,k,m: s.meta['icing'].append([round(float(v),2) for v in(kx+x,z,-ky-y,k)]+[int(m=='frost')])
    def tier(R,z0,h,m,gone):
        a=np.linspace(rot0+(miss if gone else 0),rot0+2*math.pi,72 if gone else 73); P=[]
        for t in a: c,q=math.cos(t),math.sin(t); P.append([(kx+R*c,ky+R*q,z0),(kx+(R+.12)*c,ky+(R+.12)*q,z0+h*.5),(kx+R*c,ky+R*q,z0+h-.5),(kx+(R-.5)*c,ky+(R-.5)*q,z0+h),(kx,ky,z0+h)])
        v,f=grid(np.array(P)); o=mesh('ck',v,f,None,True); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); s.add(o,m,None)
        if gone:
            for t in(rot0,rot0+miss):
                c,q=math.cos(t),math.sin(t)
                for g0,g1,mm in((0,.42,'sponge'),(.42,.50,'jam'),(.50,.93,'sponge'),(.93,1,m)): quad(s,[(kx,ky,z0+h*g0),(kx+(R-.1)*c,ky+(R-.1)*q,z0+h*g0),(kx+(R-.1)*c,ky+(R-.1)*q,z0+h*g1),(kx,ky,z0+h*g1)][::-1 if t==rot0 else 1],mm)
        for i in range(int(R*4.2)):     # piped icing round the foot and the rim, drawn in the page: too small and round for baked light
            t=rot0+(miss+.08 if gone else 0)+i*((2*math.pi-(miss+.12 if gone else 0))/int(R*4.2)); c,q=math.cos(t),math.sin(t); BEAD((R+.10)*c,(R+.10)*q,z0-.05,1.,m); i%2 or BEAD((R-.75)*c,(R-.75)*q,z0+h-.06,1.05,m)
    zc=T0+2.4; tier(8.4,zc,5.6,'frost',True); tier(5.0,zc+5.6,4.2,'frostp',False); s.cyl((kx,ky,zc+4.9),8.4,9.8,None,'Z','prop',28,0,lm='phys')
    r=random.Random(3)
    for i in range(70): t=r.uniform(rot0+miss,rot0+2*math.pi); e=r.uniform(5.7,7.6); s.box((kx+e*math.cos(t),ky+e*math.sin(t),zc+5.72),(.7,.16,.16),FL[i%6],None,0,(0,0,r.uniform(0,3)))
    top=zc+9.8
    lamp_emis(s,'flame','#ffc46a',26,9)
    for i in range(8): a=i/8*2*math.pi+.2; x,y=kx+3.4*math.cos(a),ky+3.4*math.sin(a); s.cyl((x,y,top+1.7),.24,3.4,FL[i%6],'Z',None,12,.05); s.tube([(x,y,top+3.3),(x,y,top+3.8)],.06,'black',res=3); s.lathe((x,y,top+3.75),[(0,0),(.26,.3),(.2,.75),(0,1.35)],'flame',None,10,'none'); s.glow((x,y,top+4.5),'#ffb45a',1.0,.62,'fire'); light('POINT',(x,y,top+4.6),1500,(1.,.62,.26),.5)
    light('POINT',(kx,ky,top+9),9000,(1.,.62,.28),1.6)
    # plates, cups, hats, presents: what is left of the party
    def plate(x,y,c,slice_=False,rz=0):
        s.lathe((x,y,T0+.1),[(3.9,0),(6.0,.6),(5.9,.72),(3.9,.12),(0,.12)],'pinw',None,40); s.lathe((x,y,T0+.1),[(5.44,.60),(5.4,.64),(4.7,.42),(4.68,.38)],c,None,40); s.lathe((x,y,T0+.1),[(7.2,0),(5.8,.72),(4.2,.2),(0,.2)][::-1],None,'plastic',24,lm='phys')
        if slice_:
            C,q=math.cos(rz),math.sin(rz); Pp=lambda a,b,z:(x+a*C-b*q,y+a*q+b*C,T0+.25+z); R,h=6.4,3.6
            for g0,g1,mm in((0,.42,'sponge'),(.42,.5,'jam'),(.5,.92,'sponge'),(.92,1,'frost')):
                for sg in(1,-1): quad(s,[Pp(-3,0,h*g0),Pp(R-3,sg*2.1,h*g0),Pp(R-3,sg*2.1,h*g1),Pp(-3,0,h*g1)][::-sg],mm)
            quad(s,[Pp(R-3,-2.1,0),Pp(R-3,2.1,0),Pp(R-3,2.1,h),Pp(R-3,-2.1,h)],'frost'); o=mesh('tt',[Pp(-3,0,h),Pp(R-3,-2.1,h),Pp(R-3,2.1,h)],[(0,1,2)],None,False); s.add(o,'frost',None); ballm(s,Pp(1.6,0,h+.5),.8,'jam',None,14); s.cyl((x,y,T0+2.2),2.6,4,None,'Z','cloth',10,0,lm='phys')
    plate(-66.5,-34,'xblue',True,.6); plate(3.5,-2.5,'pinr',False); plate(-10,-37.5,'duck',False)
    cup(s,-66,1.5,T0+.1,'pinr'); cup(s,5,-36.5,T0+.1,'xblue'); cup(s,-33,-40.5,T0+.1,'duck',straw=False)
    hat(s,-49,4,T0+.1,'xblue'); hat(s,-58,-41.5,T0+.1,'orange',None,.9)
    present(s,-29,5.6,12,7.4,6.6,0,.08,'gold',T0+.1); present(s,-16.6,5.2,8.6,8,8.8,2,-.12,'pinw',T0+.1); present(s,11,-19,7,12,5.4,1,.05,'gold',T0+.1)
    # sweets that got away
    for i in range(16): a=r.uniform(0,6.3); e=r.uniform(12.5,17); x,y=kx+e*math.cos(a)*1.25,ky+e*math.sin(a); abs(y-cy)<24 and s.prop('marble',round(x,1),round(y,1),T0+.12,0,c=i%5)
    for i in range(26): a=r.uniform(0,6.3); q=r.random()**.6*7; s.prop('cereal',-57+q*math.cos(a),-22+q*math.sin(a),T0+.12,r.uniform(0,3),c=i%4)
    # streamers and balloons, flags along the cupboards
    for x,y,z,c,t in((-60,-61,74,'pinr',(-60,-62,48)),(-51,-64,80,'duck',(-54,-63,48)),(-44,-60,70,'skyblue',(-47,-62,48)),(40,-22,76,'purple',(43,-25,48)),(47,-30,84,'orange',(43,-23,48)),(-12,29,78,'green',(-6,28,48))): balloon(s,x,y,z,c,t)
    bunting(s,(-60,73,113),(115,73,113),12,26,FL,6.5); bunting(s,(-113,-46,108),(-113,72,108),14,18,FL,6.5)
    s.props=[p for p in s.props]; s.meta.update(title='Kitchen table',moonDir=[-.34,-.60,.66],zs=[1.4,14,26,40.4,46,56,72]); moonk=1
    if os.environ.get('LOOK'): [look(s,f'/tmp/lookpk{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(cx+18,cy-10,46),nearsize=int(os.environ.get('NEAR',2048)))

if WHO in('ptown','ppaint'):
    src=script('bedroom',('s.course','s.over','s.build','s.decal((24,-22','# block city','r=s.rng','for x,y,n in','s.cyl((-44','s.supports','line(','s.meta.update'),(("s=Room('bedroom'",f"s=Room('{WHO}'"),))
    src=src.replace("shell(s,",f"s.soft=None; s.course(ring(oval(8,-24,{'50,32' if WHO=='ptown' else '46,28'}),0,10)); r=s.rng\nshell(s,",1); src=src.replace('def quiltz','r=s.rng\ndef quiltz',1); exec(src); r=random.Random(11)
    CX,CY=8,-24
if WHO=='ptown':
    k=128/1174; at=lambda px,py:(CX+(px-587)*k,CY-(py-419)*k); s.decal((CX,CY,.07),(128,91.4),s.ART['mat'],0); s.box((CX,CY,.02),(129.4,92.8,.06),'cream',None,0,lm='share')
    lamp_emis(s,'winw','#ffcf7a',7,3.0); lamp_emis(s,'winc','#ff9fd8',6,2.6); lamp_emis(s,'winb','#bfe6ff',6,2.6)
    M('hred','paint','#c8402f',.5,0,24); M('hyel','paint','#eec14a',.5,0,24); M('hwhi','paint','#ece8dc',.5,0,24); M('hpur','paint','#a37cc0',.5,0,24); M('hora','paint','#e08b45',.5,0,24); M('hblu','paint','#6ba6c9',.5,0,24)
    def house(px,py,w,d,h,m,roof,win='winw',flat=False):
        x,y=at(px,py); s.box((x,y,h/2),(w,d,h),m,'prop',.35)
        if flat: s.box((x,y,h+.35),(w+1,d+1,.9),roof,'prop',.25)
        else:
            e=.8; q=[(x-w/2-e,y-d/2-e,h),(x+w/2+e,y-d/2-e,h),(x+w/2+e,y+d/2+e,h),(x-w/2-e,y+d/2+e,h),(x-w/2-e,y,h+d*.46),(x+w/2+e,y,h+d*.46)]; s.add(mesh('rf',q,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],None,False),roof,'prop'); s.box((x+w*.25,y+d*.2,h+d*.34),(1.8,1.8,d*.4),'brick',None,.1)
        nx=max(2,int(w//4.6)); ny=max(2,int(d//4.6)); fl=max(1,int(h//5.2))
        for f in range(fl):
            z=3.0+f*4.6
            for i in range(nx):
                a=x-w/2+(i+.5)*w/nx
                for sg in(1,-1): r.random()<.82 and s.box((a,y+sg*(d/2+.03),z),(1.7,.12,2.2),win,None,0,lm='none')
            for i in range(ny):
                a=y-d/2+(i+.5)*d/ny
                for sg in(1,-1): r.random()<.82 and s.box((x+sg*(w/2+.03),a,z),(.12,1.7,2.2),win,None,0,lm='none')
        c={'winw':(1.,.72,.36),'winc':(1.,.45,.75),'winb':(.6,.85,1.)}[win]
        for a,b in((w/2+2.4,0),(-w/2-2.4,0),(0,d/2+2.4),(0,-d/2-2.4)): light('POINT',(x+a,y+b,3.4),260,c,.7)
        return x,y
    house(255,247,13.2,11.4,8.5,'hred','red'); x,y=at(255,247); s.box((x-3.6,y,12),(4,4,12),'hred','prop',.3); s.box((x-3.6,y,18.4),(4.8,4.8,.9),'cream',None,.2); s.glow((x-3.6,y,20),'#ff5a3a',.9,.8,'bulb',tw=.8)
    house(449,247,16.6,11.2,7.5,'hyel','blue'); house(743,268,14.8,15.6,11.5,'hwhi','hwhi','winb',True); x,y=at(743,268); s.box((x,y,12.9),(6,1.8,.5),'xred',None,.1); s.box((x,y,12.9),(1.8,6,.5),'xred',None,.1)
    house(923,243,15.8,10.4,9.5,'hpur','plum','winc',True); x,y=at(923,243); 
    for i in range(9): s.glow((x-7+i*1.75,y-5.7,9.4),('#ffd27a','#ff7ac0')[i%2],.42,.9,'bulb',tw=.4)
    house(243,600,10.4,13,7,'hora','red'); house(474,588,11.4,14,9.5,'hblu','cream','winw',True); x,y=at(474,588); [s.cyl((x-4.2+i*2.8,y-8,4),.7,8,'cream','Z','prop',16,.1) for i in range(4)]; s.box((x,y-8,8.5),(11,2.4,1),'cream','prop',.15)
    for i,(px,py) in enumerate(((209,377),(276,386),(402,360),(470,369),(512,335),(654,536),(974,470),(640,560),(1000,640),(700,650))): x,y=at(px,py); h=r.uniform(5.4,7.6); s.cyl((x,y,h*.25),.55,h*.5,'oak','Z','prop',12,0); (s.lathe((x,y,h*.35),[(0,0),(2.6,.2),(1.9,1.9),(2.1,2.0),(1.2,3.9),(1.4,4.0),(0,6.4)],'leafd',None,14) if i%3==0 else ballm(s,(x,y,h*.72),2.3,'leaf',None,16))
    x,y=at(839,579); s.lathe((x,y,.12),[(1,.02),(0,.02)],'water',None,40,scale=(12.4,7.2,1))        # the lake shines
    # a plank over the lake's end, and two wedges to jump from
    def wedge(px,py,rz,l=11,w=8.5,h=2.7,m='pine'):
        x,y=at(px,py); c,q=math.cos(rz),math.sin(rz); P=lambda a,b,z:(x+a*c-b*q,y+a*q+b*c,z); v=[P(-l/2,-w/2,.1),P(-l/2,w/2,.1),P(l/2,w/2,.1),P(l/2,-w/2,.1),P(l/2,-w/2,h),P(l/2,w/2,h)]; s.add(mesh('wd',v,[(0,3,4),(1,5,2),(0,4,5,1),(3,2,5,4),(0,1,2,3)],None,False),m,'wood')
    wedge(560,600,0); wedge(400,420,math.pi/2,10,8)
    # little lamps along the streets
    for px,py in((165,165),(530,165),(645,165),(1010,165),(1010,365),(645,365),(165,415),(405,525),(1010,675),(165,675),(600,675),(1010,480)): x,y=at(px,py); s.cyl((x,y,3.6),.22,7.2,'iron','Z','prop',10,0); s.lathe((x,y,7.2),[(0,0),(1.0,0),(1.1,.1),(0,.9)],'iron',None,14); s.glow((x,y,6.9),'#ffd08a',.62,.95); light('POINT',(x,y,6.4),620,(1.,.74,.40),.5)
    # the town wall: books and blocks, laid end to end by somebody small
    hw,hd=71,52.5; per=[((-hw,-hd),(hw,-hd)),((hw,-hd),(hw,hd)),((hw,hd),(-hw,hd)),((-hw,hd),(-hw,-hd))]
    for (a,b) in per:
        a,b=np.array(a,float),np.array(b,float); L_=np.linalg.norm(b-a); d=(b-a)/L_; u=0; i=0
        while u<L_-1:
            if i%4==3 or L_-u<8: l=4.4; p=a+d*(u+l/2); [s.block(CX+p[0],CY+p[1],2.2+q*4.4,4.4,math.atan2(d[1],d[0])+r.uniform(-.06,.06)) for q in range(2 if r.random()<.25 else 1)]
            else: l=min(11.5,L_-u); p=a+d*(u+l/2); [s.book(CX+p[0],CY+p[1],q*1.9,l-.2,6.4,1.86,math.atan2(d[1],d[0])+r.uniform(-.02,.02)) for q in range(2)]
            u+=l; i+=1
    s.meta.update(title='Toy town',moonDir=[-.80,-.58,-.30],glowstars=1,zs=[1.4,5,10,18,30,48,70])
    if os.environ.get('LOOK'): [look(s,f'/tmp/lookpt{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(CX+4,CY+2,14),nearsize=int(os.environ.get('NEAR',2048)))
if WHO=='ppaint':
    W_,D_=124,88; M('paperw','paint','#f3efe4',.8,0,30,'#efeadd'); s.box((CX,CY,.03),(W_,D_,.10),'paperw',None,0,lm='share')
    for sx in(1,-1):
        for sy in(1,-1): s.box((CX+sx*(W_/2-1.4),CY+sy*(D_/2-1.4),.13),(9,2.6,.03),'tapey',None,0,(0,0,-sx*sy*.78),lm='share')
    PC=['#d8281f','#1f7fd0','#f2b21c','#1fa05a','#8a4bd0','#ee6a1f','#e8559a','#17a2a8']
    for i,c in enumerate(PC): M(f'pp{i}','plain',c,.22,0,16)
    # coloured pencils all the way round, so that nobody drives off into the dark
    hw,hd=W_/2+3.2,D_/2+3.2; n=0
    for (a,b) in(((-hw,-hd),(hw,-hd)),((hw,-hd),(hw,hd)),((hw,hd),(-hw,hd)),((-hw,hd),(-hw,-hd))):
        a,b=np.array(a,float),np.array(b,float); L_=np.linalg.norm(b-a); d=(b-a)/L_; k=int(round(L_/24)); l=L_/k; ang=math.atan2(d[1],d[0])
        for i in range(k):
            fl=1 if r.random()<.5 else -1; p=a+d*(i+.5)*l+np.array([CX,CY]); cc=n%8; n+=1; rr_=1.15; body=l-5.2; e=lambda t:(p[0]+d[0]*fl*t,p[1]+d[1]*fl*t,rr_)
            def hexc(t0,t1,r0,r1,m,col=None):
                v=[];
                for t,q in((t0,r0),(t1,r1)):
                    for j in range(6): g=j*math.pi/3; v.append((p[0]+d[0]*fl*t-d[1]*q*math.cos(g),p[1]+d[1]*fl*t+d[0]*q*math.cos(g),rr_*.88+q*math.sin(g)))
                f=[(j,(j+1)%6,(j+1)%6+6,j+6) for j in range(6)]+[tuple(range(6))[::-1],tuple(range(6,12))]; o=mesh('pc',v,f,None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); s.add(o,m,col)
            hexc(-l/2+.2,-l/2+.9,1.1,rr_,f'pp{cc}'); hexc(-l/2+.9,l/2-4.6,rr_,rr_,f'pp{cc}','prop'); hexc(l/2-4.6,l/2-1.5,rr_,.42,'pine','prop'); hexc(l/2-1.5,l/2-.2,.42,.06,f'pp{cc}')
    # eight jars of poster paint outside the corners, with their lids off, and the brushes
    J_=[(-66,-80),(-52,-82),(-78,-20),(-79,-6),(84,-18),(85,-34),(-79,-34),(84,-3)]
    for i,(x,y) in enumerate(J_): s.lathe((x,y,0),[(0,.1),(4.4,.1),(4.7,.5),(4.7,7.6),(4.3,8.2),(4.3,9.2),(4.05,9.2),(4.05,8.0)],'plasticw','prop',36); s.lathe((x,y,0),[(4.74,1.2),(4.76,1.4),(4.76,6.6),(4.74,6.8)],f'pp{i}',None,36); s.lathe((x,y,8.0),[(4.05,.05),(0,0)],f'pp{i}',None,30)
    for i,(x,y,a,c) in enumerate(((-70,-52,1.25,1),(83,-54,1.9,0),(40,28,.12,3),(-20,29,3.0,6))):
        C,q=math.cos(a),math.sin(a); P=lambda t,z:(x+C*t,y+q*t,z); s.tube([P(-12,.7),P(4,.75)],.55,'oak',col='prop'); s.tube([P(4,.75),P(6.6,.8)],.7,'brass'); s.tube([P(6.6,.8),P(8.2,.85),P(10.4,.5)],.75,f'pp{c}')
    s.meta.update(title='Big sheet of paper',moonDir=[-.80,-.58,-.30],glowstars=1)
    if os.environ.get('LOOK'): [look(s,f'/tmp/lookpp{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(CX+4,CY+2,14),nearsize=int(os.environ.get('NEAR',2048)))
if WHO=='pbowl':
    # Night Owl Lanes again, with eight narrow lanes instead of four, one for every car. Pins and balls move, so src/gfx/bowl.js draws them.
    src=script('bowling',('s.course','s.build','for k,y in enumerate(LY)','GUT=','for a,b in GUT','s.box(((LX0+PIT-4)/2','for y in(-114.5','for y,m in((-58','for y,c in((-58','cx=(LX0','s.box((cx,','x0,x1=-150','for q in(1,-1)','for q,x in enumerate(range(170','for x in range(-144','s.box(((-150+LX0)/2','for a,b in((-120','neontube(s,[(-151.8','mk=A','for y in(-114,-58','s.box((187,','for y in LY','def rack(','[s.box((221.6','for y in(-58,58,-112','s.box((204','def wheel','for y,zz in','s.box((252','s.box((283','for q,y in enumerate(range(-100','for q,(x,y,a) in enumerate(((261','s.box((292','s.box((290','for x,y in((262','light(\'AREA\',(214,0','rackballs(-62','[s.decal((LX0','RY=','for k,y in enumerate(RY)','s.cyl((HATCH','s.meta[\'ball\']','for x,y,z,d in((64.6','for k,(x,y,c) in enumerate(((-140','line(','s.meta.update(title'),
        (("s=Room('bowling',(-250,300","s=Room('pbowl',(-250,232"),('LX0,LX1,PIT=-55,196,224; LY=(-84,-32,32,84); LW=34','LX0,LX1,PIT=0,196,224; LY=tuple((k-3.5)*28 for k in range(8)); LW=22'),('np.linspace(196,300,14)','np.linspace(196,232,5)'),('wall((301.5,','wall((233.5,'),('(24,121.5,','(-9,121.5,'),('(24,-121.5,','(-9,-121.5,'),('(556,3,','(488,3,'),('(24,0,H+1),(556','(-9,0,H+1),(488')))
    src=src.replace('def slab(',"s.course(ring(oval(-70,0,30,60),0,12)); r=s.rng\ndef slab(",1); exec(src); A=s.ART
    X0,X1=LX0,LX1; PX=162.
    s.box((-150.6,0,LOW/2),(1.6,240,12),'plum','prop',0,lm='near')
    for k,y in enumerate(LY):
        slab(X0,X1,y-LW/2,y+LW/2,0,'lane')
        for q in range(7): u=(q-3)*3.0; x=46-abs(q-3)*5; o=mesh('ar',[(x-2.6,y+u-.8,.03),(x+2.6,y+u,.03),(x-2.6,y+u+.8,.03),(x-1.3,y+u,.03)],[(0,3,1),(3,2,1)],None,False); s.add(o,'pinr' if q!=3 else 'black',None,'share'); [s.cyl((x_,y+u,.03),.42,.03,'black','Z',None,14,0,lm='share') for x_ in(-16,-46)]
        s.box((197,y,-6),(1.6,LW,11.8),'machine','prop',0)
    # one gutter between two lanes, with a tube of light along its bottom, and a wall over it where the pins stand
    NEON=('neonv','neonp','neonc'); RGB=((.5,.25,1.),(1.,.16,.5),(.1,.8,1.))
    for k in range(9):
        y=(k-4)*28; m=min(k,8-k)%3; u=np.linspace(0,math.pi,11); X,T_=np.meshgrid(np.linspace(X0,X1+1.6,44),u,indexing='ij'); s.sheet(X,y-np.cos(T_)*3,-np.sin(T_)*3.3-.04,'grease','plastic','near'); s.box((X0-.4,y,-2),(.8,6.6,3.9),'black',None,0)
        glowbox(s,((X0+158)/2+2,y,-3.24),(156-X0,.34,.16),NEON[m])
        for x in range(8,158,30): light('AREA',(x,y,-1.2),1250,RGB[m],6,(x,y,20))
        s.box((195,y,17.6),(56,3.6,30),'navy','prop',.2); s.box((166.6,y,17.6),(.8,2.2,29.6),'satin',None,.1); s.box((212,y,-9),(22,2.6,6),'navy','prop',0)
    for sg in(1,-1): s.box((98,sg*117.6,-1),(196,5.2,2),'navy','prop',.2); s.box((187,sg*117,17.6),(72,6,30),'navy','prop',0); s.box((211,sg*117,-6),(24,6,12),'navy','prop',0); glowbox(s,(74,sg*119.2,.5),(146,.4,.4),'neonv')
    # over the pins: light, a place for the score of every lane (src/gfx/bowl.js), and the picture above
    for y in LY: glowbox(s,(153.6,y,31.0),(1.0,LW-1,.8),'tubew'); light('AREA',(155,y,30.4),4600,(.82,.90,1.),20,(178,y,2)); light('AREA',(188,y,30),1300,(.9,.8,1.),18,(176,y,2)); s.box((221,y,10),(1.2,28,44),'rubber','cloth',.1); s.box((151.2,y,40),(1.0,26,14.6),'black',None,.3); light('AREA',(146,y,40),700,(.4,.6,1.),18,(120,y,6))
    s.box((187,0,33),(72,238,.8),'navy',None,0); s.box((152.6,0,40.3),(2.0,240,16),'navy','prop',0); mk=A['mask']; s.artbox((151,0,64.5),(2.4,236,29),{'-x':mk},'navy','prop',(0,0,0),0,gloss='lit'); [s.box((151,0,z),(3.4,238,1.2),'chrome',None,.3) for z in(32.6,49.2,79.6)]; s.box((151,0,92),(2.4,240,25),'navy',None,0,lm='far'); light('AREA',(118,0,86),16000,(.8,.55,1.),60,(151,0,62))
    # balls on their racks along the riser, out of everybody's way
    rackballs(-143.5,-72,math.pi/2,5); rackballs(-143.5,72,math.pi/2,5); rackballs(-143.5,24,math.pi/2,4); light('AREA',(-128,0,60),9000,(1.,.8,.6),60,(-128,0,0))
    s.meta.update(title='Eight lanes',moonDir=[0,-1,.12],zs=[-10.6,-5,1.4,6,14,26,44,70],probes=(30,24))
    if os.environ.get('LOOK'): [look(s,f'/tmp/lookpw{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,(-20,0,16),nearsize=int(os.environ.get('NEAR',2048)))
