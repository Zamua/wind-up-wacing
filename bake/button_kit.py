# What a big place out of doors needs besides homekit.py: pipes made straight away and boxes with fewer corners (first written for button.py).
from homekit import *
def tube_(self,pts,r,m,cyc=False,col=None,res=6,lm='near'):
    """the same pipe as in kit.py without Blender's curves, which are slow when there are thousands. r may be a list"""
    P=np.array(pts,float); n=len(P); R=np.broadcast_to(np.asarray(r,float),(n,)); T=np.roll(P,-1,0)-np.roll(P,1,0) if cyc else np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; k=max(4,res); u=np.cross(T[0],(0,0,1.) if abs(T[0][2])<.9 else (1.,0,0)); G=[]
    for i in range(n): u=u-T[i]*u.dot(T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); G.append([P[i]+R[i]*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*np.pi,k,endpoint=False)])
    if cyc: G.append(G[0])
    v,f=grid(np.array(G),True); f=[tuple(q) for q in f]
    if not cyc: f+=[tuple(range(k-1,-1,-1)),tuple(range((n-1)*k,n*k))]
    o=mesh('t',v,f,None,True); b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free(); return self.add(o,m,col,lm)
def box_(was): return lambda self,c,d,m,col='wood',bev=.3,rot=(0,0,0),lm='near',seg=2: was(self,c,d,m,col,bev,rot,lm,seg if bev>.7 else 1)      # a small round edge needs one step
# ---- the way under Button Street East for toads and whoever is no bigger. The street, the park and the shops all have the whole of it, each in its own light, so that nothing changes when one passes from one place into the next at y 0 (src/open/doors.js)
TX,TW,TH,TZ=950,9.,14.,-16.
TOAD=[(TX-13,TX+13,213,309),(TX-13,TX+13,-309,-213),(TX-TW-1,TX+TW+1,-214,214)]      # where the ground outside leaves room for it: west, east, south, north
def holed(flat,x0,x1,y0,y1,z,m,holes=TOAD,**k):
    """flat ground with rectangles left out"""
    xs=sorted({x0,x1,*[min(x1,max(x0,v)) for h in holes for v in h[:2]]}); ys=sorted({y0,y1,*[min(y1,max(y0,v)) for h in holes for v in h[2:]]})
    for b,d in zip(ys,ys[1:]):
        r=[]
        for a,c in zip(xs,xs[1:]):
            if any(h[0]<=(a+c)/2<=h[1] and h[2]<=(b+d)/2<=h[3] for h in holes): continue
            if r and r[-1][1]==a: r[-1][1]=c
            else: r.append([a,c])
        for a,c in r: flat(a,c,b,d,z,m,**k)
def toad(s,KH=6.,road=110):
    ss=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1)); top=lambda y:KH if abs(y)>road+2 else 0.
    from common import MATS
    for k,a in(('conc',('concrete','#d6d2c8',.9,0,70,'#9a968c')),('plY',('plastic','#f2b62c',.25,0,30))): k in MATS or M(k,*a)
    def bx(x0,x1,y0,y1,z0,z1,m,col=None,bev=.3,lm='near'): x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); return s.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,col,bev,lm=lm)
    flatp(s,TX-TW-.4,TX+TW+.4,-214.5,214.5,TZ,'conc','near','tile',9)
    for sg in(1,-1):      # down between two walls from both ends
        yy=np.linspace(-309.5,-214,24); zz=np.where(yy>-216,TZ,KH-(KH-TZ)*ss((yy+306)/90.)); X,Y=np.meshgrid(np.linspace(TX-TW-.4,TX+TW+.4,5),sg*yy,indexing='ij'); s.sheet(X,Y,np.broadcast_to(zz,X.shape),'conc','tile','near')
        if (o:=s.o[-1]['o']).data.polygons[0].normal.z<0: o.data.flip_normals()
        for e in(1,-1):
            P=[(TX+e*TW,sg*y,z-3) for y,z in zip(yy,zz)]+[(TX+e*TW,sg*y,KH+1.2) for y in yy]; k=len(yy); F=[(i,i+1,i+1+k,i+k) for i in range(k-1)]; o=mesh('rw',P,F,None,False); s.add(o,'conc','prop','near')
            if o.data.polygons[0].normal.x*e>0: o.data.flip_normals()
            bx(TX+e*(TW-.4),TX+e*(TW+4),sg*309.5,sg*212,KH-1,KH+3,'step','prop',.8); bx(TX+e*TW,TX+e*22,sg*214,sg*199,TZ-2,TZ+TH+.2,'conc','prop',.3)
        bx(TX-22,TX+22,sg*214,sg*199,TZ+TH,KH+16,'conc','prop',.8); bx(TX-24,TX+24,sg*216,sg*197,KH+16,KH+19,'step','prop',1.)
    for e in(1,-1): o=mesh('tw',[(TX+e*TW,-214,TZ-1),(TX+e*TW,214,TZ-1),(TX+e*TW,214,TZ+TH),(TX+e*TW,-214,TZ+TH)],[(0,1,2,3) if e<0 else (3,2,1,0)],None,False); s.add(o,'conc','prop','near'); o.data.polygons[0].normal.x*e>0 and o.data.flip_normals()
    for i in range(27):      # the roof: beams with slots of daylight between them, and a grating in every slot. It lies level with the road and the pavement
        y=-199+15*i; bx(TX-TW-1,TX+TW+1,y,y+8.4,TZ+TH,top(y+5)+.04,'conc',None,.4); c=y+11.7; c<198 and [s.box((TX+q*3.0,c,top(c)-.9),(1.1,6.8,1.8),'iron',None,0) for q in range(-3,4)]
    for a,b,z in((-214,-road-2,KH),(-road-2,road+2,0),(road+2,214,KH)): bx(TX-TW-2,TX+TW+2,a,b,TZ+TH,z,None,'tile',0,'phys')
    for y in range(-184,190,46): [s.cyl((TX+e*(TW-.6),y,TZ+7.5),1.5,.5,'plY','X',None,14,.1) for e in(1,-1)]
def toadsign(s,x,y,rz,z=6.,h=44):
    """a round sign with a toad on it, so that people know what the hole is for. It looks along rz"""
    C,Sn=math.cos(rz),math.sin(rz); el=lambda cx,cy,a,b,n=20,t0=0:[(cx+a*math.cos(t)*math.cos(t0)-b*math.sin(t)*math.sin(t0),cy+a*math.cos(t)*math.sin(t0)+b*math.sin(t)*math.cos(t0)) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
    s.cyl((x-1.4*C,y-1.4*Sn,z+h*.56),1.1,h*1.13,'steel','Z','prop',10,.2); s.box((x,y,z+h),(.6,17,17),'trim',None,.2,(0,0,rz))
    for k,(P,m) in enumerate(((el(0,0,7.6,7.6,30),'hydr'),(el(0,0,6.2,6.2,30),'mumW'),(el(0,-1.2,3.8,2.5),'lg1'),(el(2.6,1.4,1.7,1.3),'lg1'),(el(3.0,2.5,.7,.7,12),'lg1'),(el(-2.9,-3.0,2.0,.6,12,.3),'lg1'),(el(1.4,-3.4,1.5,.5,12,-.2),'lg1'),(el(3.1,2.5,.28,.3,10),'blackh' if 'blackh' in __import__('common').MATS else 'black'))):
        d=.35+k*.03; o=mesh('pg',[(x+d*C-u*Sn,y+d*Sn+u*C,z+h+v) for u,v in P],[tuple(range(len(P)))],None,False); n=o.data.polygons[0].normal; n.x*C+n.y*Sn<0 and o.data.flip_normals(); s.add(o,m,None,'near')
