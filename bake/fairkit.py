# What the four places of "At the Fair" share: one sheet of printed and painted things (bake/art_fair.py), the night with the rest of the fair out of focus behind it, strings of bulbs, stalls, and shapes that the page moves about.
from farkit import *
def sheet_fair(): 
    Room.ART=dict(Room.ART,**json.load(open('/home/user/race/game/bake/art_fair.json'))); t='atlas_fair'
    M('pa',t,'#ffffff',.55,0,1,'#8a7468'); M('pg',t,'#ffffff',.18,0,1,'#8a7468'); M('pl',t,'#ffffff',.5,0,1,'#a08468',emit=1.1); M('skyl',t,'#ffffff',1,0,1,'#3a2c40',emit=1.5)
M('trodden','trodden','#ffffff',.72,0,58,'#57525a',surf='tile',ns=.5); M('red2','paint','#b8242c',.42,0,24); M('crm','paint','#f0e4c8',.5,0,24); M('tealp','paint','#17767f',.45,0,24); M('pinkp','paint','#e47aa2',.5,0,24); M('goldp','plain','#d9a240',.36,.55,16,'#c08e36'); M('duckb','wood','#b09a80',.7,0,34,'#8f7a62'); M('awr','fabric','#c0282e',.95,0,16); M('awc','fabric','#efe5cf',.95,0,16); M('awt','fabric','#1a7a80',.95,0,16); M('awp','fabric','#e57fa6',.95,0,16); M('grit','stone','#6b666c',.95,0,40,'#4a464c'); M('night2','plaster','#262230',1,0,40)
WARM=(1.,.76,.46)
def fairlamps(s): lamp(s,'bulbw','#ffcf8a',9,8); lamp(s,'bulbr','#ff5a3a',6,6); lamp(s,'bulbb','#6ac4ff',5,5); lamp(s,'bulbp','#ff86b8',5,5); lamp(s,'bulbg','#8affb0',4,4)
def mold(s,name,build,**tint):
    """a shape that is not part of the room but is moved about by the page: built round the origin, looking along +x. name: its materials are name_0, name_1 ... and carry mold in mats_<room>.json; src/gfx/fairmovers.js picks them up"""
    n=len(s.o); build(); D_={}
    for q in s.o[n:]:
        k=q['m']; assert k!='*',name; nn=D_.setdefault(k,f'{name}_{len(D_)}'); 
        if nn not in MATS: d=MATS[k]; MATS[nn]=dict(tex='plain',tint=d['avg'] if d['tex']!='plain' else d['tint'],rough=d['rough'],metal=min(.6,d['metal']),scale=16,avg=d['avg'],mold=1,emit=d.get('emit',0))
        o=q['o']; o.data.materials.clear(); o.data.materials.append(s.mat(nn)); q['m']=nn; q['lm']='none'; q['col']=None; q['cm']=None; o.hide_render=True
def unseen(s):     # molds never stand in the light
    for q in s.o:
        if q['m'] and MATS.get(q['m'],{}).get('mold'): q['o'].hide_render=True
def night_sky(s,mood='field',moon_=(.42,-.52,-.62),R0=300,far=None):
    s.bg.inputs[0].default_value=rgb('#2c3a70'); s.bg.inputs[1].default_value=.16; s.meta['sky']=mood; s.meta['moonDir']=[moon_[0],moon_[2],-moon_[1]]
    n=48; a=np.linspace(0,2*np.pi,n,endpoint=False); e=np.linspace(-.06,math.pi/2,13); P=np.array([[(R0*math.cos(q)*math.cos(t),R0*math.sin(q)*math.cos(t),230*math.sin(t)) for q in a] for t in e]); v,f=grid(P,True); o=mesh('dome',v,[g[::-1] for g in f],None,True); m=emis('night','#2a3264',.35); m['k']='nightsky'; MATS['nightsky']=dict(tex='plain',tint='#3b4a82',rough=1,metal=0,scale=60,avg='#2a3264',emit=.5); s.bm['nightsky']=m; o.visible_shadow=False; o.visible_diffuse=False; s.add(o,'nightsky',None,'none')
    r_=s.ART['back']; n=54; ra,rb=R0*.86,R0*.80; hh=94     # the rest of the fair, out of focus
    for i in range(n):
        a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; u0,u1=(i%18)/18,(i%18+1)/18; P=[(ra*math.cos(a0),rb*math.sin(a0),-3),(ra*math.cos(a1),rb*math.sin(a1),-3),(ra*math.cos(a1),rb*math.sin(a1),hh-3),(ra*math.cos(a0),rb*math.sin(a0),hh-3)]; o=quad(s,[P[1],P[0],P[3],P[2]],'skyl','none',[r_[0]+u1*r_[2],r_[1],-(u1-u0)*r_[2],r_[3]]); o.visible_shadow=False; o.visible_diffuse=False
    n=40; x0,x1,y0,y1,_=s.B; V_=[]; F_=[]     # the ground out to there
    for k,(rx,ry) in enumerate(((x1+2,y1+2),(ra+2,rb+2))):
        for i in range(n):
            a0=2*math.pi*i/n; c,q=math.cos(a0),math.sin(a0); t=1/max(abs(c),abs(q)) if k==0 else 1; V_.append((rx*c*t,ry*q*t,-.12))
    F_=[(i,(i+1)%n,n+(i+1)%n,n+i)[::-1] for i in range(n)]; o=mesh('out',V_,F_,None,False)
    if o.data.polygons[0].normal.z<0: o.data.flip_normals()
    m=emis('outg','#10163a',.3); m['k']='outg'; MATS['outg']=dict(tex='plain',tint='#10163a',rough=1,metal=0,scale=60,avg='#10163a',emit=.3); s.bm['outg']=m; o.visible_diffuse=False; s.add(o,'outg',None,'none')
def ground(s,m='trodden',n=30): x0,x1,y0,y1,_=s.B; X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,n),indexing='ij'); s.sheet(X,Y,X*0,m,None,'floor'); s.box(((x0+x1)/2,(y0+y1)/2,-1.55),(x1-x0+10,y1-y0+10,3),'white',MATS[m].get('surf','tile'),0,lm='phys')
def string(s,a,b,sag,n,cols=('#ffcf8a',),e=0,size=.8,wire=True):
    """bulbs on a wire from a to b; e: how much real light the whole string gives"""
    a,b=np.array(a,float),np.array(b,float); at=lambda t:a+(b-a)*t-np.array([0,0,sag*4*t*(1-t)])
    if wire: s.tube([tuple(at(t)) for t in np.linspace(0,1,18)],.09,'black',False,None,3)
    for i in range(n): p=at((i+.5)/n); s.glow((p[0],p[1],p[2]-.7),cols[i%len(cols)],size,.75)
    if e:
        for t in(.25,.75): p=at(t); light('POINT',(p[0],p[1],p[2]-2),e/2,WARM,1.6)
def post(s,x,y,h,cap='bulbw',e=0,m='tealp',glow=1.6):
    s.lathe((x,y,0),[(0,0),(2.2,0),(2.2,.8),(1.2,1.8),(.8,3),(.62,5),(.62,h-1),(1.0,h-.6),(1.0,h),(0,h)],m,'prop',14)
    if cap: ball(s,(x,y,h+1.5),1.7,cap,n=14,lm='none'); s.glow((x,y,h+1.5),'#ffd08a',glow,.9)
    if e: light('POINT',(x,y,h+3.6),e,WARM,1.7)
def awning(s,P,x0,x1,y,z,d,drop,c1,c2,n=8,scal=2.4):    # a striped roof in front of a stall, with scallops. P: from the stall's own places to the room's
    w=(x1-x0)/n
    for i in range(n):
        m=(c1,c2)[i%2]; a,b=x0+i*w,x0+(i+1)*w; o=mesh('aw',[P(d,a,z-drop),P(d,b,z-drop),P(y,b,z),P(y,a,z)],[(0,1,2,3)],None,False); s.add(o,m,None,'near'); o2=mesh('aw2',[P(d,a,z-drop-.12),P(d,b,z-drop-.12),P(y,b,z-.12),P(y,a,z-.12)],[(3,2,1,0)],None,False); s.add(o2,m,None,'near')
        k=7; V_=[P(d+.02,a,z-drop),P(d+.02,b,z-drop)]+[P(d+.02,b-(b-a)*t,z-drop-scal*(.45+.55*math.sin(math.pi*t))) for t in np.linspace(0,1,k)]; f=tuple(range(len(V_))); o=mesh('sc',V_,[(f[0],)+f[2:][::-1]+(f[1],)],None,False); o.data.update(); s.add(o,m,None,'near'); o=mesh('sc',[tuple(np.array(q)) for q in V_],[(f[1],)+f[2:]+(f[0],)],None,False); s.add(o,m,None,'near')
def stall(s,x,y,rz,w,sign,c1='awr',c2='awc',body='red2',h=46,d=22,back='pa',pic='harle1',e=9000,lampcol=WARM):
    """a stall that looks along rz: counter, posts, a striped awning, its sign over it"""
    P=seat(s,x,y,0,rz); R=(0,0,rz); s.box(P(d/2-1.5,0,7),(3,w,14),body,'prop',.3,R); s.box(P(d/2-1.2,0,14.5),(5.4,w+1.6,1),'duckb','prop',.25,R); s.box(P(-d/2+.8,0,h/2),(1.6,w,h),body,'prop',.2,R); r=s.ART[pic]; nx=max(1,round(w/14)); nz=2
    for i in range(nx):
        for j in range(nz): quad(s,[P(-d/2+1.65,-w/2+1+(w-2)*i/nx,15+(h-17)*j/nz),P(-d/2+1.65,-w/2+1+(w-2)*(i+1)/nx,15+(h-17)*j/nz),P(-d/2+1.65,-w/2+1+(w-2)*(i+1)/nx,15+(h-17)*(j+1)/nz),P(-d/2+1.65,-w/2+1+(w-2)*i/nx,15+(h-17)*(j+1)/nz)],back,'near',r)
    for b in(1,-1):
        s.box(P(0,b*(w/2-.6),7),(d,1.2,14),body,'prop',.2,R); s.box(P(0,b*(w/2-.6),h/2+7),(d*.98,1.0,h-14),(c2 if c2!='awc' else 'crm'),None,.1,R) if False else None; s.cyl(P(d/2-1,b*(w/2-.8),h/2),.7,h,'goldp','Z','prop',12,.1)
    s.box(P(0,0,h+.4),(d+1,w+1,.9),body,None,.2,R); awning(s,P,-w/2-.6,w/2+.6,d/2,h,d/2+9,6,c1,c2,max(6,round(w/6.4))); r=s.ART[sign]; sh=min(13,(w-4)*r[3]*2048/(r[2]*3072)); sw=sh*r[2]*3072/(r[3]*2048); s.artbox(P(d/2+.2,0,h+sh/2+.8),(1,sw,sh),{'+x':r},'goldp',None,R,.1,gloss='pl')
    light('AREA',P(0,0,h-1.6),e,lampcol,min(w*.6,16),P(3,0,0)); [ball(s,P(d/2-3,w*(q-.5)*.8,h-2.4),.8,'bulbw',n=10,lm='none') for q in(0,.33,.67,1)]; [s.glow(P(d/2-2,w*(q-.5)*.8,h-2.6),'#ffcf8a',.9,.7) for q in(0,.33,.67,1)]; return P
def barrier(s,a,b,h=9,m='steel'):     # what queues stand between
    n=max(1,round(math.dist(a,b)/24)); 
    for i in range(n):
        p=[a[j]+(b[j]-a[j])*(i+.03)/n for j in(0,1)]; q=[a[j]+(b[j]-a[j])*(i+.97)/n for j in(0,1)]; s.tube([(*p,.3),(*p,h),(*q,h),(*q,.3)],.34,m,res=4); s.tube([(*p,1.6),(*q,1.6)],.22,m,res=4); [s.tube([(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,1.6),(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,h)],.16,m,res=3) for t in np.linspace(0,1,9)[1:-1]]; rz=math.atan2(q[1]-p[1],q[0]-p[0]); s.box(((p[0]+q[0])/2,(p[1]+q[1])/2,h/2),(math.dist(p,q),.8,h),None,'prop',0,(0,0,rz),lm='phys'); [s.box((*c,.18),(.9,4.4,.36),m,None,.1,(0,0,rz)) for c in(p,q)]
def fence(s,gaps=(),h=26):     # painted boards round the ground, one after the other in two colours; the fair goes on behind
    x0,x1,y0,y1,_=s.B
    for ax,at,sg in((0,x0,-1),(0,x1,1),(1,y0,-1),(1,y1,1)):
        a0,a1=(y0,y1) if ax==0 else (x0,x1); n=round((a1-a0)/10)
        for i in range(n):
            u=a0+(a1-a0)*(i+.5)/n; w=(a1-a0)/n-.12
            if any(g[0]==ax and g[1]==sg and g[2]<u<g[3] for g in gaps): continue
            c=(at+sg*.7,u) if ax==0 else (u,at+sg*.7); d=(1.2,w) if ax==0 else (w,1.2); s.box((*c,h/2),(*d,h),('red2','crm')[i%2],None,.1,lm='far'); s.box((*c,h+.6),(d[0]+.5,d[1]+.3,1.2),'goldp',None,.2,lm='far')
        c=(at+sg*1.2,(a0+a1)/2) if ax==0 else ((a0+a1)/2,at+sg*1.2); s.box((*c,30),((2,a1-a0,60) if ax==0 else (a1-a0,2,60)),None,'prop',0,lm='phys')
def balloons(s,x,y,z,n,seed=1,h=26,k=1.):    # tied to something at x,y,z
    q=random.Random(seed); C_=('xred','xblue','duck','xgreen','pinkp','orange','purple')
    for i in range(n):
        a=i*2.4+seed; d=2.4+math.sqrt(i)*2.7; c=(x+d*math.cos(a)*k,y+d*math.sin(a)*k,z+h+q.uniform(-4,4)); m=C_[(i+seed)%7]; s.lathe(c,[(0,-3.9*k),(.35*k,-3.7*k),(.2*k,-3.4*k),(1.4*k,-2.6*k),(2.7*k,-.6*k),(3.0*k,.9*k),(2.5*k,2.5*k),(1.4*k,3.4*k),(0,3.7*k)],m,None,18); s.tube([(x,y,z),((x+c[0])/2+q.uniform(-.8,.8),(y+c[1])/2,z+(c[2]-z)*.45),(c[0],c[1],c[2]-3.7*k)],.07,'page',res=3)
def apple(s,x,y,z,k=1.,m='xred'): ball(s,(x,y,z+2.1*k),2.1*k,m,(1,1,.92),n=16); s.lathe((x,y,z),[(2.0*k,.02),(1.7*k,.4*k),(0,.45*k)],m,None,16); s.cyl((x,y,z+5.6*k),.2*k,4*k,'pine','Z',None,8,0)
def booth(s,x,y,rz,w=26,h=54):    # where the tickets come from
    P=seat(s,x,y,0,rz); R=(0,0,rz); s.box(P(0,0,10),(w,w,20),'red2','prop',.4,R); s.box(P(0,0,20.6),(w+2,w+2,1.2),'goldp','prop',.3,R); [s.box(P(a*(w/2-1),b*(w/2-1),32),(2,2,23),'crm','prop',.2,R) for a in(1,-1) for b in(1,-1)]; s.box(P(-2,0,31),(w-6,w-3,21),'tealp',None,0,R); [s.box(P(w/2-4.9,0,22.5+k*2.1),(.25,w-3.4,.5),'crm',None,.1,R) for k in range(9)]; s.box(P(0,0,44.6),(w+3,w+3,2.4),'crm',None,.4,R); light('AREA',P(w/2-1,0,42),3600,WARM,8,P(w/2,0,20)); s.box(P(w/2-1.9,0,31.5),(.3,w-4,20),'glowin',None,0,R,lm='none') if 'glowin' in s.bm else None
    r=s.ART['canopy']; n=16; R1=w*.80
    for i in range(n): a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; p=lambda a,q,z:P(q*math.cos(a),q*math.sin(a),z); quad(s,[p(a0,R1,46),p(a1,R1,46),p(a1,.4,h+12),p(a0,.4,h+12)],'pa','near',r); quad(s,[p(a1,R1,45.9),p(a0,R1,45.9),p(a0,.4,h+11.9),p(a1,.4,h+11.9)],'pa','near',r); s.glow(p((a0+a1)/2,R1+.4,45.6),'#ffcf8a',.8,.8)
    ball(s,P(0,0,h+13),1.6,'goldp',n=14); s.artbox(P(w/2+1.4,0,41.4),(1,w*.96,w*.36),{'+x':s.ART['s_tickets']},'goldp',None,R,.1,gloss='pl'); [s.artbox(P(w/2+.2,b*w*.24,10),(.3,8,11.4),{'+x':s.ART[k]},'page',None,R,0,gloss='pa') for b,k in((1,'po_wheel'),(-1,'po_floss'))]; return P
def litter(s,n,avoid=None,seed=4):    # tickets and popcorn on the ground
    q=random.Random(seed); x0,x1,y0,y1,_=s.B
    for i in range(n):
        for _ in range(30):
            x,y=q.uniform(x0+6,x1-6),q.uniform(y0+6,y1-6)
            if not(avoid and avoid(x,y)): break
        s.decal((x,y,.05+.002*(i%5)),(3.4,1.7),s.ART['tick%d'%(i%3)],q.uniform(0,6.3),gloss='pa')
def main(s,pano,**k):
    unseen(s)
    if os.environ.get('LOOK'): [look(s,f'/tmp/look_{s.name}_{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,pano,**k)
