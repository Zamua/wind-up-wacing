# What the three new maps share: materials, neon, pins, balls, cabinets and pictures while building.
import sys, os; sys.path[:0]=['/home/user/race','/home/user/race/game/bake']
from common import *
A2=json.load(open('/home/user/race/game/bake/art2.json')); Room.ART=dict(Room.ART,**A2); FD='/home/user/race/fonts/'
M('art2','atlas2','#ffffff',.55,0,1,'#8a6a70'); M('art2g','atlas2','#ffffff',.18,0,1,'#8a6a70'); M('scr','atlas2','#ffffff',.25,0,1,'#404860',emit=1.7); M('lit','atlas2','#ffffff',.4,0,1,'#806070',emit=.9)
M('lane','lane','#ffffff',.16,0,40,'#b88a56',surf='wood',ns=.35); M('acarpet','acarpet','#ffffff',.95,0,92,'#2a2440',surf='rug',emit=.10); M('lawn','lawn','#ffffff',1,0,46,'#3a4a22',surf='grass'); M('soil','soil','#ffffff',1,0,34,'#3d2a1c',surf='rug'); M('paving','paving','#ffffff',.6,0,74,'#6e7072',surf='tile'); M('rubber','rubber','#1d1e22',.7,0,8,'#1d1e22')
M('chrome','plain','#dfe3e8',.12,1,16); M('satin','plain','#9aa3ad',.38,1,16); M('machine','paint','#3f6b78',.45,0,24); M('grease','paint','#22272c',.55,.3,24); M('pinw','plain','#efeadb',.16,0,16,'#e4dfd0'); M('pinr','plain','#c5202e',.2,0,16); M('navy','paint','#1c2140',.5,0,24); M('plum','paint','#3a1a4a',.5,0,24); M('vinyl','plastic','#b3202c',.35,0,24); M('vinylt','plastic','#17808a',.35,0,24); M('laminate','plastic','#e9e2d0',.22,0,30); M('ice','plain','#e8f0f4',.10,0,40,'#cfd8de'); M('deckw','wood','#8a6f58',.7,0,34,'#6e5744'); M('fence','wood','#a9927a',.85,0,34,'#7a6856'); M('terra','plaster','#b7603a',.85,0,18); M('leaf','paint','#3f7a35',.6,0,14,'#35652c'); M('leafd','paint','#24522a',.65,0,14); M('petal','paint','#f0e8ff',.6,0,14); M('bark2','wood','#5b4432',.95,0,20); M('pool','plastic','#2a9fc8',.28,0,22); M('poolw','plastic','#eef2f2',.28,0,22); M('hose','plastic','#2f8f4a',.4,0,14); M('canvas','fabric','#e07a3c',.95,0,14); M('canvasw','fabric','#e9e2cf',.95,0,14); M('sand','plaster','#d9bd86',1,0,14,'#cfb37c',surf='rug'); M('concrete','stone','#a9aaa8',.85,0,60,'#8d8e8c')
BC=['#c5202e','#1f7fd0','#e8952a','#7a3bc6','#1fa36a','#e23f8c','#101318','#18b8c8']
for k,c in enumerate(BC): M(f'ball{k}','plain',c,.06,0,16)
def lamp(s,name,col,e=6,emit=6): lamp_emis(s,name,col,e,emit)
def glowbox(s,c,d,name,rot=(0,0,0)): return s.box(c,d,name,None,0,rot,'none')
def neontube(s,pts,name,r=.28,cyc=False): return s.tube(pts,r,name,cyc,None,6,'none')
def neontext(s,txt,font,c,size,facing,name,r=.26,rot=0):
    """letters bent out of glass tube, standing on a wall that faces +x -x +y -y"""
    cu=D.curves.new('ntx','FONT'); cu.body=txt; cu.font=D.fonts.load(FD+font+'.ttf',check_existing=True); cu.size=size; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.fill_mode='NONE'; cu.bevel_depth=r; cu.bevel_resolution=2; cu.resolution_u=5; o=D.objects.new('ntx',cu); s.s.collection.objects.link(o)
    rz={'+x':math.pi/2,'-x':-math.pi/2,'-y':0,'+y':math.pi}[facing]; o.location=c; o.rotation_euler=Euler((math.pi/2,rot,rz)); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); mw=o.matrix_world.copy(); D.objects.remove(o); q=D.objects.new('nt',me); s.s.collection.objects.link(q); q.matrix_world=mw; bpy.context.view_layer.update(); return s.add(q,name,None,'none')
PINP=[(0,0),(1.05,.0),(1.15,.12),(1.45,1.2),(1.82,2.8),(1.93,3.9),(1.78,5.2),(1.35,6.6),(.92,7.9),(.76,8.8),(.78,9.4),(.98,10.4),(1.02,11.0),(.84,11.7),(.48,12.1),(0,12.2)]
def pin(s,x,y,z,k=1.,rot=None,col=None,lm='near'):
    o=s.lathe((x,y,z),[(a*k,b*k) for a,b in PINP],'pinw',col,20,lm); L=[o]
    for h in(8.25,9.05): q=s.lathe((x,y,z),[(.86*k,(h-.16)*k),(.93*k,(h-.1)*k),(.93*k,(h+.1)*k),(.86*k,(h+.16)*k)],'pinr',None,20,lm); L.append(q)
    if rot:
        for q in L: q.rotation_euler=rot
    return L
def bowl(s,x,y,z,r,k,col='prop',lm='near',ang=0): o=s.lathe((x,y,z+r),[(r*math.sin(a),-r*math.cos(a)) for a in np.linspace(0,math.pi,17)],f'ball{k%8}',col,28,lm); [s.cyl((x+math.cos(ang+q)*r*.24,y+math.sin(ang+q)*r*.24,z+2*r-.12*r),r*.10,.05*r,'black','Z',None,12,0,lm=lm) for q in(0,1.1,3.6)]; return o
def cabinet(s,x,y,z,rz,k,w=11,h=40,d=17):
    """an arcade machine: front looks along +x before turning by rz"""
    C,Sn=math.cos(rz),math.sin(rz); P=lambda a,b,c:(x+a*C-b*Sn,y+a*Sn+b*C,z+c); A=Room.ART; R=(0,0,rz)
    prof=[(-d*.42,0),(d*.40,0),(d*.40,h*.40),(d*.52,h*.44),(d*.50,h*.48),(d*.22,h*.56),(d*.06,h*.80),(d*.34,h*.86),(d*.32,h*1.0),(-d*.42,h*1.0)]
    for sg in(1,-1):      # sides, with their picture
        v=[P(a,sg*w/2,c) for a,c in prof]+[P(a,sg*(w/2-.7),c) for a,c in prof]; n=len(prof); f=[tuple(range(n)) if sg<0 else tuple(range(n))[::-1],tuple(range(n,2*n))[::-1] if sg<0 else tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]; o=mesh('cab',v,f,None,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); me=o.data; me.materials.append(s.mat('black')); me.materials.append(s.mat('art2g')); uv=me.uv_layers.new(name='uv0'); r=A[f'side{k%6}']
        for p in me.polygons:
            if p.index==0:
                p.material_index=1
                for li in p.loop_indices: a,c=prof[me.loops[li].vertex_index%n]; u=(a/d+.42)/.94; u=u if sg<0 else 1-u; uv.data[li].uv=(r[0]+u*r[2],r[1]+(c/h)*r[3])
        s.o.append(dict(o=o,m='*',col=None,lm='near',cm=None))
    iw=w-1.5; q=lambda pts,m,lm='near',uvr=None:quad(s,[P(*p) for p in pts],m,lm,uvr)
    s.box(P(-.05*d,0,h*.2),(d*.72,iw,h*.4),'black','prop',0,R); s.box(P(-d*.14,0,h*.70),(d*.54,iw,h*.6),'black','prop',0,R); q([(d*.505,-iw/2,h*.475),(d*.505,iw/2,h*.475),(d*.22,iw/2,h*.56),(d*.22,-iw/2,h*.56)],'grease'); q([(d*.40,-iw/2,h*.41),(d*.40,iw/2,h*.41),(d*.51,iw/2,h*.46),(d*.51,-iw/2,h*.46)],'black')
    q([(d*.225,-iw/2,h*.565),(d*.225,iw/2,h*.565),(d*.075,iw/2,h*.79),(d*.075,-iw/2,h*.79)],'scr','near',A[f'scr{k%6}']); q([(d*.335,-iw/2,h*.875),(d*.335,iw/2,h*.875),(d*.32,iw/2,h*.99),(d*.32,-iw/2,h*.99)],'lit','near',A[f'mq{k%6}']); s.box(P(-d*.02,0,h*.995),(d*.72,iw,.4),'black',None,0,R); q([(d*.08,-iw/2,h*.80),(d*.08,iw/2,h*.80),(d*.34,iw/2,h*.868),(d*.34,-iw/2,h*.868)],'black')
    for b,c in((-.28,'xred'),(-.05,'xblue'),(.12,'duck'),(.29,'xgreen')): s.cyl(P(d*.36,b*w,h*.525),.5,.5,c,'Z',None,14,.08,rot=(0,0,0))
    s.cyl(P(d*.36,-.36*w,h*.545),.16,2,'chrome','Z',None,10,0); s.lathe(P(d*.36,-.36*w,h*.57),[(0,-.5),(.5,0),(0,.5)],'xred',None,12)
    s.box(P(d*.41,0,h*.2),(.3,iw*.62,h*.22),'grease',None,.1,R); [s.box(P(d*.425,b*w,h*.24),(.3,1.1,1.8),'lampr',None,.05,R,'none') for b in(-.12,.12)]
    return P
def quad(s,P,m,lm='near',r=None,flip=False):
    o=mesh('qd',P,[(0,1,2,3)],None,False); uv=o.data.uv_layers.new(name='uv0'); T=[(0,0),(1,0),(1,1),(0,1)]
    for li in range(4): a,b=T[o.data.loops[li].vertex_index]; uv.data[li].uv=(r[0]+a*r[2],r[1]+b*r[3]) if r else (a,b)
    if r: o.data.materials.append(s.mat(m)); s.o.append(dict(o=o,m='*',col=None,lm=lm,cm=None)); return o
    return s.add(o,m,None,lm)
def wallpic(s,k,c,w,h,facing,m='art2',t=.4): rz={'+x':0,'-x':math.pi,'+y':math.pi/2,'-y':-math.pi/2}[facing]; return s.artbox(c,(t,w,h),{'+x':s.ART[k]},'black',None,(0,0,rz),0,gloss=m)
def bend(P,y0): return P
def carpark(s): pass
def main(s,pano,**k):
    if os.environ.get('LOOK'): [look(s,f'/tmp/look_{s.name}_{i}.png',*e) for i,e in enumerate(eval(os.environ['LOOK']))]
    else: finish(s,pano,**k)
