# The last bus, number 42. A solid thing with bones like those of beasts.py: the body, two axles and the two leaves of its door.
# python3 last_bus.py writes public/data/site_bus42.bin and .json. src/open/site/bus.js drives it. Own frame: looks along +x, z is up, right is -y; the ground is at 0.
import bpy, bmesh
from beasts import *
class Solid(Beast):
    def mesh(s,b,col,bone,rough=.5,kind=0,smooth=.6):
        """a bmesh as it is, with hard edges where it is sharper than `smooth`"""
        me=bpy.data.meshes.new('m'); bmesh.ops.triangulate(b,faces=b.faces); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); me.shade_smooth(); me.set_sharp_from_angle(angle=smooth); n=len(me.loops); P=np.empty(len(me.vertices)*3,'f'); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); L=np.empty(n,'i'); me.loops.foreach_get('vertex_index',L); N=np.empty(n*3,'f'); me.corner_normals.foreach_get('vector',N); N=N.reshape(-1,3)
        K,ix,inv=np.unique(np.c_[L,np.round(N*50).astype(int)],axis=0,return_index=True,return_inverse=True); W=np.zeros((len(ix),len(s.B))); W[:,s.at[bone]]=1; s.put(P[L[ix]],N[ix],rgb(col),rough,W,inv.reshape(-1,3),kind)
    def box(s,c,d,col,bone='body',rough=.5,kind=0,bev=0,seg=2,rot=(0,0,0)):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1); R=eul(*rot)
        for v in b.verts: v.co=[v.co[i]*d[i] for i in range(3)]
        if bev: bmesh.ops.bevel(b,geom=list(b.edges),offset=bev,segments=seg,profile=.5,affect='EDGES')
        for v in b.verts: v.co=list(R@np.array(v.co)+np.array(c))
        s.mesh(b,col,bone,rough,kind)
    def cyl(s,c,r,h,col,bone='body',ax='Z',rough=.5,kind=0,n=24,bev=0,r2=None):
        b=bmesh.new(); bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h); bev and bmesh.ops.bevel(b,geom=[e for e in b.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6],offset=bev,segments=2,profile=.5,affect='EDGES'); R=dict(Z=eul(0,0,0),X=eul(0,math.pi/2,0),Y=eul(math.pi/2,0,0))[ax]
        for v in b.verts: v.co=list(R@np.array(v.co)+np.array(c))
        s.mesh(b,col,bone,rough,kind)
    def dots(s,txt,c,step,ax,col='#ffb03a'):
        """letters out of little lamps, on a board that looks along ax (+1: ahead, -1: behind, 'r': to the right)"""
        G={'4':('00010','00110','01010','10010','11111','00010','00010'),'2':('01110','10001','00001','00110','01000','10000','11111'),'H':('10001','10001','10001','11111','10001','10001','10001'),'O':('01110','10001','10001','10001','10001','10001','01110'),'M':('10001','11011','10101','10101','10001','10001','10001'),'E':('11111','10000','10000','11110','10000','10000','11111'),' ':('000',)*7}
        W=sum(len(G[t][0])+1 for t in txt)-1; u=-W/2
        for t in txt:
            for j,row in enumerate(G[t]):
                for i,q in enumerate(row):
                    if q=='1': a=(u+i+.5)*step; z=c[2]+(3-j)*step; p={1:(c[0],c[1]+a,z),-1:(c[0],c[1]-a,z),'r':(c[0]+a,c[1],z)}[ax]; e=step*.74; s.box(p,(.5,e,e) if ax!='r' else (e,.5,e),col,'body',.5,3)
            u+=len(G[t][0])+1
def bus():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=Solid('site_bus42'); RED,CREAM,DK,IRON,GREY='#b3261c','#ece2c8','#141518','#3a3d42','#8f959a'; L,W=286.,80.; x0,x1,hw=-L/2,L/2,W/2; FX,RX=92.,-84.; DA,DB=104.,132.
    for n,p in(('body',(0,0,50)),('axF',(FX,0,17)),('axR',(RX,0,17)),('dA',(DA,-hw,48)),('dB',(DB,-hw,48))): s.bone(n,p)
    # the shell, in slices so that there is a real hole where the wheels and the door are
    s.box((0,0,98),(L-6,W-3,16),CREAM,rough=.4,bev=6,seg=4); s.box((0,0,88.5),(L,W,9),RED,rough=.3,kind=1,bev=1.2)
    for a,b in((x0,RX-22),(RX+22,FX-22),(DB,x1)): s.box(((a+b)/2,0,31),(b-a,W,38),RED,rough=.3,kind=1,bev=1.4)
    s.box(((FX+22+DA)/2-6,0,31),(DA-FX-10,W,38),RED,rough=.3,kind=1,bev=.6) if DA-FX>12 else None; s.box((118,16,31),(28,W-34,38),RED,rough=.3,kind=1)
    for x in(RX,FX): s.box((x,0,44),(44,W,12),RED,rough=.3,kind=1,bev=.6); s.box((x,0,30),(43,W-26,24),DK,rough=.9); [s.box((x+e*20.5,sg*(hw-2),30),(4,4.6,18),RED,rough=.3,kind=1,rot=(0,e*.35,0)) for e in(1,-1) for sg in(1,-1)]
    s.box((0,0,13),(L-4,W-6,4),DK,rough=.9)
    for sg in(1,-1): s.box((0,sg*(hw+.1),51.4),(L-.4,1.2,2.6),CREAM,rough=.4) if sg>0 else [s.box(((a+b)/2,sg*(hw+.1),51.4),(b-a,1.2,2.6),CREAM,rough=.4) for a,b in((x0,DA),(DB,x1))]
    # windows: a warm light behind them, and what stands before it
    z0,z1=54.,84.; mid=(z0+z1)/2; s.box((0,0,mid),(L-5,W-5,z1-z0+2),DK,rough=.9)
    n=8; a,b=x0+6,DA-4; w=(b-a)/n
    for sg in(1,-1):
        aa,bb,k=(a,b,n) if sg<0 else (a,x1-10,n+1); w=(bb-aa)/k
        for i in range(k):
            x=aa+(i+.5)*w; s.box((x,sg*(hw-1.6),mid),(w-4.6,1.4,z1-z0-1),'#ffe0b0',kind=3,bev=0); s.box((x,sg*(hw-.75),z1-9),(w-4.6,.7,1.2),DK,rough=.4)
            if i<n-1:
                for u in(-.22,.24): s.box((x+u*w,sg*(hw-.95),z0+5.2),(9.,.6,12.5),'#4a322c',rough=.8,bev=.28)
            s.box((x-.02*w,sg*(hw-.9),mid),(1.,.5,z1-z0-1),'#5a4a30',rough=.4)
        [s.box((aa+i*w,sg*(hw-.55),mid),(5,1.6,z1-z0+1.6),RED,rough=.3,kind=1,bev=.3) for i in range(k+1)]
    # somebody who slept past their stop, forehead on the glass, on the side one sees while running after it
    px=a+2.5*((b-a)/n)-4
    for sg in(-1,1): s.cyl((px,sg*(hw-.62),z0+14.5),5.2,.7,'#2a201e',ax='Y',rough=.8,n=20); s.box((px-3,sg*(hw-.62),z0+4),(15,.7,9),'#2a201e',rough=.8,bev=.3); s.box((px+1.8,sg*(hw-.6),z0+19.4),(12.5,.7,1.8),'#2a201e',rough=.8); s.box((px+.4,sg*(hw-.6),z0+22),(8,.7,5),'#2a201e',rough=.8,bev=.3)
    # behind: window, number, lamps, grille, and the step that everything depends on
    s.box((x0+1.4,0,71),(1.6,60,24),'#ffe0b0',kind=3); [s.box((x0+.8,y,71),(1.8,3 if abs(y)>20 else 1.4,26),RED if abs(y)>20 else DK,rough=.3,kind=1 if abs(y)>20 else 0) for y in(-31,0,31)]; [s.box((x0+.7,y,64),(.7,12,11),'#4a322c',rough=.8,bev=.3) for y in(-20,-7,7,20)]
    s.box((x0+.4,0,91.6),(2.4,58,12.4),DK,rough=.3,bev=.6); s.dots('42 HOME',(x0-.9,0,91.6),1.24,-1)
    for sg in(1,-1): s.box((x0-.1,sg*33,39),(1.6,8,17),DK,rough=.4,bev=.5); s.box((x0-1,sg*33,43),(1.2,6.4,6.4),'#c0140c',kind=4,rough=.2,bev=.5); s.box((x0-1,sg*33,35),(1.2,6.4,6.4),'#c0140c',kind=4,rough=.2,bev=.5); s.cyl((x0-1.,sg*33,28),2.,1.2,'#d98a1a',ax='X',rough=.25)
    [s.box((x0-.3,0,26+i*3.4),(1.2,44,1.7),DK,rough=.5) for i in range(7)]; s.box((x0-.5,0,51),(1.2,15,5),'#efe7d0',rough=.4,bev=.3); [s.box((x0-1.2,-2.4+q*4.8,51),(.4,2.6,3.2),DK) for q in(0,1)]
    s.box((x0-7,0,11.6),(15,70,2.4),GREY,rough=.45,bev=.7); [s.box((x0-7,y,12.9),(13,1.2,.5),DK,rough=.7) for y in np.arange(-30,31,6)]; s.box((x0-14.4,0,13.2),(1.2,70,3.),'#e0b030',rough=.5,bev=.4); [s.box((x0-2,y,15),(3,3,8),IRON,rough=.6) for y in(-28,28)]
    [s.cyl((x0-3.4,y,66),.9,56,GREY,rough=.3,n=10) for y in(27.5,37)]; [s.cyl((x0-3.4,32.2,40+i*9),.8,9.5,GREY,ax='Y',rough=.3,n=8) for i in range(6)]; s.cyl((x0-4,-27,17),2.2,9,'#5a5048',ax='X',rough=.6)
    # ahead: the window, whoever drives, the number, lamps, wipers
    s.box((x1-1.2,0,69),(1.6,W-9,31),'#ffe0b0',kind=3); [s.box((x1-.7,sg*37,68),(1.8,4,34),RED,rough=.3,kind=1,bev=.3) for sg in(1,-1)]; s.box((x1-.7,0,68),(1.6,1.6,32),DK,rough=.4); s.cyl((x1-.6,19,63),5.4,.7,'#2a201e',ax='X',rough=.8,n=20); s.box((x1-.6,19,55),(.7,21,9),'#2a201e',rough=.8,bev=.3); s.box((x1-.5,19,67.4),(.7,13,3),'#1c2a4a',rough=.8,bev=.3); s.box((x1-.4,19,65.6),(.7,14,1.2),DK,rough=.6)
    [s.cyl((x1-.3,19+5.8*math.cos(q),56+4.6*math.sin(q)),.7,.7,DK,ax='X',n=8) for q in np.linspace(0,math.pi,9)]; s.box((x1+.2,0,91.6),(2.4,58,12.4),DK,rough=.3,bev=.6); s.dots('42 HOME',(x1+1.5,0,91.6),1.24,1)
    for sg in(1,-1): s.cyl((x1+.4,sg*30,32),5.6,2.2,DK,ax='X',rough=.3,n=28,bev=.4); s.cyl((x1+1.3,sg*30,32),4.4,1.4,'#fff0cc',ax='X',kind=3,n=28); s.cyl((x1+.6,sg*30,22.5),2.,1.4,'#d98a1a',ax='X',rough=.25); s.box((x1+.6,sg*16,60),(.5,.7,22),DK,rot=(sg*.9,0,0)); s.box((x1+4,sg*43,74),(3,5,13),DK,rough=.4,bev=.8); s.cyl((x1+2,sg*41,82),.7,8,IRON,n=8)
    s.box((x1+1.4,0,15),(4.4,W-1,7),GREY,rough=.45,bev=1.4); [s.box((x1+.3,0,36+i*3),(1.2,34,1.4),DK,rough=.5) for i in range(4)]
    s.dots('42',(DA-18,-hw-.2,88.5),1.05,'r')
    # the door, on the side of the pavement: warm light in there, two steps, a post to hold on to
    s.box((118,-21,48),(27,1.4,72),'#ffe0b0',kind=3); [s.box((118,-31+i*5,15+i*6),(27,9,2),DK,rough=.7) for i in range(3)]; [s.box((118,-35.6+i*5,16.4+i*6),(27,.7,1.),'#e0b030',rough=.5) for i in range(3)]; s.box((103.6,-31,48),(1.4,18,73),'#5a3430',rough=.7); s.box((132.4,-31,48),(1.4,18,73),'#5a3430',rough=.7); s.cyl((108,-33,50),.8,64,'#d8a63a',rough=.3,n=10)
    for n,x,e in(('dA',DA,1),('dB',DB,-1)): s.box((x+e*7,-hw+.2,48),(13.6,1.2,72),RED,n,.3,1,.4); s.box((x+e*7,-hw-.2,60),(9.6,1.2,42),'#ffe0b0',n,kind=3); s.box((x+e*12.6,-hw-.6,46),(.8,1.2,18),GREY,n,.3)
    # wheels
    for n,x in(('axF',FX),('axR',RX)):
        for sg in(1,-1): s.cyl((x,sg*(hw-6),17),17,11,'#1c1d20',n,'Y',.85,0,36,1.6); s.cyl((x,sg*(hw-.4),17),9.6,1.,CREAM,n,'Y',.4,0,28,.3); s.cyl((x,sg*(hw+.4),17),3.6,2,GREY,n,'Y',.35,0,20,.4); [s.cyl((x+6.6*math.cos(q),sg*(hw+.3),17+6.6*math.sin(q)),.8,1.,IRON,n,'Y',.4,0,8) for q in np.arange(0,6.28,6.2832/8)]
    # on the roof
    s.box((-40,0,108),(62,44,7),CREAM,rough=.5,bev=2.2); [s.box((-40+q*6,0,111.7),(2,34,.6),DK) for q in range(-4,5)]; s.box((60,0,106.4),(26,26,2.6),GREY,rough=.4,bev=.8); s.write()
if __name__=='__main__': bus()
