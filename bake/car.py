from lib import *
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype'
def font(sz,italic=True):
    for p in ('dejavu/DejaVuSans-BoldOblique.ttf','liberation/LiberationSans-BoldItalic.ttf','dejavu/DejaVuSans-Bold.ttf'):
        if os.path.exists(f'{F}/{p}'): return ImageFont.truetype(f'{F}/{p}',sz)
    return ImageFont.load_default(sz)
PX=512   # px per metre; side image spans x -2.2..2.2, z 0..1.6
def livery(key,base,c1,c2,c3,num,style):
    W,H=int(4.4*PX),int(1.6*PX); X=lambda x:(x+2.2)*PX; Z=lambda z:H-z*PX; out=[]
    for side in (1,-1):
        im=Image.new('RGB',(W,H),base); d=ImageDraw.Draw(im)
        if style=='sweep':
            for k,(c,z0,z1) in enumerate(((c1,.30,.42),(c2,.42,.50),(c3,.50,.545))): d.polygon([(X(-2.2),Z(z1+.36)),(X(-1.0),Z(z1+.36)),(X(.1),Z(z1)),(X(2.2),Z(z1)),(X(2.2),Z(z0)),(X(-.02),Z(z0)),(X(-1.12),Z(z0+.36)),(X(-2.2),Z(z0+.36))],fill=c)
        elif style=='half':
            d.polygon([(X(-2.2),Z(0)),(X(-2.2),Z(1.6)),(X(-.9),Z(1.6)),(X(.1),Z(0))],fill=c1); d.polygon([(X(-.9),Z(1.6)),(X(-.72),Z(1.6)),(X(.28),Z(0)),(X(.1),Z(0))],fill=c2)
        elif style=='bands':
            for i,c in enumerate((c1,c2,c3)): d.rectangle([X(-2.2),Z(.72-i*.09),X(2.2),Z(.72-i*.09-.065)],fill=c)
        elif style=='two': d.rectangle([X(-2.2),Z(.60),X(2.2),Z(0)],fill=c1); d.rectangle([X(-2.2),Z(.615),X(2.2),Z(.595)],fill=c2)
        if num:
            cx,cz=X(.0),Z(.68); r=.185*PX; d.ellipse([cx-r,cz-r,cx+r,cz+r],fill='#f4f1e8'); t=Image.new('L',(400,300),0); td=ImageDraw.Draw(t); td.text((200,150),num,font=font(int(.25*PX)),fill=255,anchor='mm')
            if side>0: t=t.transpose(Image.FLIP_LEFT_RIGHT)
            im.paste('#15171a',(int(cx-200),int(cz-150)),t)
            t=Image.new('L',(700,80),0); ImageDraw.Draw(t).text((350,40),key.upper(),font=font(int(.075*PX)),fill=255,anchor='mm')
            if side>0: t=t.transpose(Image.FLIP_LEFT_RIGHT)
            im.paste('#15171a' if base!='#15171a' else '#f4f1e8',(int(X(-.35)-350),int(Z(.33)-40)),t)
        p=f'/tmp/liv_{key}_{side}.png'; im.save(p); out.append(p)
    im=Image.new('RGB',(W,int(2*PX)),base); d=ImageDraw.Draw(im); Y=lambda y:(1-y)*PX
    if style=='sweep':
        for c,a,b in ((c1,.10,.30),(c2,.30,.40),(c3,.40,.45)): d.rectangle([0,Y(b),W,Y(a)],fill=c)
    elif style=='half': d.rectangle([0,0,X(-.35),2*PX],fill=c1); d.rectangle([X(-.35),0,X(-.2),2*PX],fill=c2)
    elif style=='bands':
        for i,c in enumerate((c1,c2,c3)): d.rectangle([0,Y(.14-i*.1),W,Y(.14-i*.1-.075)],fill=c)
    if num:
        cx,cy=X(-.45),Y(0); r=.27*PX; d.ellipse([cx-r,cy-r,cx+r,cy+r],fill='#f4f1e8'); t=Image.new('L',(400,400),0); ImageDraw.Draw(t).text((200,200),num,font=font(int(.36*PX)),fill=255,anchor='mm'); im.paste('#15171a',(int(cx-200),int(cy-200)),t.rotate(-90))
    p=f'/tmp/liv_{key}_t.png'; im.save(p); return out+[p]
def paint(key,imgs,dirt=1.,coat=1.,rough=.28,dcol='#9a8566',flake=0):
    m=mat('paint_'+key,rough=rough,Coat_Weight=coat,Coat_Roughness=.04,Metallic=flake); n=N(m); b=bsdf(m); o=n.obj(); s=n.sep(o); g=n.a('ShaderNodeTexCoord').outputs['Normal']; nz=n.sep(g)
    u=n.m('DIVIDE',n.m('ADD',s[0],2.2),4.4)
    def tex(p,v): return n.a('ShaderNodeTexImage',{0:n.a('ShaderNodeCombineXYZ',{0:u,1:v})},image=D.images.load(p),extension='EXTEND').outputs[0]
    vz=n.m('DIVIDE',s[2],1.6); L=tex(imgs[0],vz); R=tex(imgs[1],vz); T=tex(imgs[2],n.m('DIVIDE',n.m('ADD',s[1],1.),2.))
    side=n.mix(n.m('GREATER_THAN',s[1],0),R,L); c=n.mix(n.m('GREATER_THAN',n.m('ABSOLUTE',nz[2]),.62),side,T)
    if dirt:
        low=n.ss(s[2],.95,.12); ns=n.noise(5,8,o,.7); fine=n.noise(60,3,o,.6); f=n.m('MULTIPLY',n.ss(n.m('ADD',n.m('ADD',n.m('MULTIPLY',low,1.0),n.m('MULTIPLY',ns,.75)),n.m('MULTIPLY',fine,.25)),.78,1.35),dirt,clamp=True)
        c=n.mix(f,c,rgb(dcol)); n.p(b,'Roughness',n.m('ADD',rough,n.m('MULTIPLY',f,.5))); n.p(b,'Coat Weight',n.m('MULTIPLY',n.m('SUBTRACT',1,f),coat))
    n.p(b,'Base Color',c); return m
SPEC=dict(nose=2.0,tail=-1.93,zb=.235,zn=.735,zc=.885,zr=.915,w=.835,ws=(.74,.17),wh=(-1.2,-1.66),roof=1.345,rw=.565,fx=1.24,rx=-1.23,wr=.325,flare=.075,pop=False,rally=True,wing='big')
def car(key='salt',liv=None,parent=None,lights=0,steer=0,spin=0,susp=(0,0,0),dirt=1.,driver=True,toy=False,**kw):
    S={**SPEC,**kw}; I=lambda x,xs,ys:np.interp(x,xs,ys); root=D.objects.new('car_'+key,None); bpy.context.scene.collection.objects.link(root); root.parent=parent
    B=D.objects.new('body_'+key,None); bpy.context.scene.collection.objects.link(B); B.parent=root; B.location=(0,0,susp[0]); B.rotation_euler=(susp[1],susp[2],0)
    P=paint(key,livery(key,*liv),dirt); blk=mat('blk','#0b0c0d',.55); rub=mat('rub','#141414',.85); trim=mat('trim','#17191b',.42); chrome=mat('chr','#d8d8d8',.12,1); red=mat('red','#7a0508',.12,Coat_Weight=1.); amb=mat('amb','#d06008',.15,Coat_Weight=1.)
    if lights: red=emis('redE','#ff1408',lights*.25)
    gl=D.materials.new('glass'); gl.use_nodes=True; n=N(gl); n.n.clear(); fr=n.a('ShaderNodeFresnel',{0:1.5}); mx=n.a('ShaderNodeMixShader',{0:n.m('ADD',n.m('MULTIPLY',fr.outputs[0],1.),.03),1:n.a('ShaderNodeBsdfTransparent',{0:(.32,.36,.37,1)}),2:n.a('ShaderNodeBsdfGlossy',{0:(1,1,1,1),1:.01})}); n.l.new(mx.outputs[0],n.a('ShaderNodeOutputMaterial').inputs[0])
    # ---- lower body
    nose,tail=S['nose'],S['tail']; xs=np.unique(np.round(np.concatenate([[tail,tail+.012,tail+.04,tail+.1],np.linspace(tail+.18,nose-.18,56),[nose-.1,nose-.04,nose-.012,nose]]),4)); cowl=S['ws'][0]; hb=S['wh'][1]
    P3=[]
    for x in xs:
        w=S['w']*I(x,[tail,tail+.05,tail+.35,-.6,.7,nose-.45,nose-.06,nose],[.955,.975,.99,1,1,.975,.935,.915]); zb=S['zb']+I(x,[tail,tail+.35,nose-.35,nose],[.10,0,0,.02]); zs=I(x,[tail,hb,cowl,nose-.06,nose],[S['zr']-.015,S['zr'],S['zc'],S['zn'],S['zn']-.012]); cr=I(x,[tail,cowl,nose-.3,nose],[.012,.035,.03,.012]); zm=.60
        P3.append([(0,zb),(w-.10,zb),(w-.035,zb+.012),(w-.012,zb+.045),(w-.004,(zb+zm)/2),(w,zm-.012),(w+.006,zm),(w-.006,zm+.012),(w-.022,(zm+zs)/2),(w-.045,zs-.03),(w-.055,zs-.012),(w-.075,zs),(w*.72,zs+cr*.6),(w*.36,zs+cr*.92),(0,zs+cr)])
    half=np.array([[(x,y,z) for y,z in r] for x,r in zip(xs,P3)]); other=half[:,-2:0:-1].copy(); other[...,1]*=-1; full=np.concatenate([half,other],1); v,f=grid(full,True); m=full.shape[1]; f+= [tuple(range(m))[::-1],tuple(range((len(xs)-1)*m,len(xs)*m))]
    body=mesh('shell',v,f,P,True); bm=bmesh.new(); bm.from_mesh(body.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(body.data); bm.free()
    wr=S['wr']; ar=wr+.055; zw=wr
    top=lambda x:float(I(x,[tail,hb,cowl,nose-.06,nose],[S['zr']-.015,S['zr'],S['zc'],S['zn'],S['zn']-.012])); lid=lambda x:top(x)+float(I(x,[tail,cowl,nose-.3,nose],[.012,.035,.03,.012]))   # height of the body along its edge and down its middle
    # a wheel that stands higher than the bonnet gets a bulge of its own (in): how far the arch reaches in from the side, and the bonnet stays whole between the two
    arch={ax:.20 if zw+.01+ar>min(top(ax-.12),top(ax+.12))-.02 else .05 for ax in (S['fx'],S['rx'])}
    for ax in (S['fx'],S['rx']):
        for s in(1,-1):
            cut(body,cyl('cut',(ax,s*(S['w']-arch[ax]+.5),zw+.01),ar,1.0,'Y',blk)); r_=min(ar,top(ax+.15)-.05-zw-.01); cut(body,cyl('cut',(ax,s*(S['w']-.33+.5),zw+.01),r_,1.0,'Y',blk))
    # shut lines
    def slot(poly,y0,y1,w=.0035,cyc=True):   # polyline in x,z extruded in y
        q=[Vector((a,0,b)) for a,b in poly]; n_=len(q); obs=[]
        for i in range(n_ if cyc else n_-1):
            a,b=q[i],q[(i+1)%n_]; d=(b-a); L=d.length; o=box('sl',((a.x+b.x)/2,(y0+y1)/2,(a.z+b.z)/2),(L+w*2,abs(y1-y0),w*2),blk,None,0,(0,-math.atan2(d.z,d.x),0)); obs.append(o)
        return obs
    wv=S['w']; dx0,dx1=.70,-.50; door=[(dx0,1.0),(dx0+.015,.55),(dx0-.03,.33),(dx1+.12,.33),(dx1+.02,.42),(dx1,1.0)]
    for sgn in (1,-1):
        for o in slot(door,sgn*(wv-.09),sgn*(wv+.05),cyc=False): cut(body,o)
    for o in [box('h',(nose-.09,0,1),(.007,1.5,.62),blk),*[box('h',((nose-.09+cowl+.03)/2,s*(wv-.125),1),(nose-.09-cowl-.03,.007,.6),blk) for s in(1,-1)],box('h',(cowl+.035,0,1),(.02,1.42,.34),blk)]: cut(body,o)
    # nose recess (grille + lamps)
    zg0,zg1=.545,S['zn']-.045
    cut(body,box('g',(nose,0,(zg0+zg1)/2),(.12,1.40,zg1-zg0),blk)); cut(body,box('t',(tail,0,.70),(.07,1.42,.20),blk))
    bevel(body,.004,2,40); body.parent=B
    gx=nose-.058; box('gb',(gx,0,(zg0+zg1)/2),(.004,1.40,zg1-zg0),blk,B)
    for i in range(7): box('sl',(gx+.022,0,zg0+.018+i*(zg1-zg0-.03)/6),(.03,.74,.005),trim,B)
    em=emis('lampE','#fff0cf',lights) if lights else mat('lens','#e9eef0',.08,0,Coat_Weight=1.); refl=mat('refl','#cfd4d6',.18,1)
    if not S['pop']:
        for s in(1,-1):
            for y in ((.44,.60) if S['rally'] else (.55,)):
                cyl('lh',(gx+.025,s*y,(zg0+zg1)/2),.066,.05,'X',refl,B,40,.004); cyl('ll',(gx+.052,s*y,(zg0+zg1)/2),.058,.006,'X',em,B,40)
            box('ind',(gx+.03,s*.69,(zg0+zg1)/2),(.04,.04,zg1-zg0-.02),amb,B,.004)
    else:
        for s in(1,-1):
            box('pu',(nose-.27,s*.56,S['zn']+.075),(.22,.25,.13),P,B,.012,(0,-.02,0)); box('pl',(nose-.158,s*.56,S['zn']+.078),(.01,.20,.085),em,B,.004); box('ind',(gx+.04,s*.55,(zg0+zg1)/2),(.03,.22,.05),amb,B,.004)
    # tail lamps
    tx=tail+.03
    box('tb',(tx,0,.70),(.004,1.42,.20),blk,B)
    for s in(1,-1):
        for k in range(3): box('tl',(tx-.018,s*(.36+k*.135),.715),(.03,.122,.11),[chrome,amb,red][k] if k<2 else red,B,.006)
        box('tl2',(tx-.018,s*.632,.63),(.03,.122,.05),red,B,.006)
    box('pl',(tx-.01,0,.70),(.012,.42,.11),mat('plate','#e6e2d4',.5),B,.003)
    # bumpers, sills, splitter
    def bump(x,s,wid,z,h,dep):
        pts=[]; 
        for y in np.linspace(-1,1,33): pts.append((x-s*dep*.9*max(0,abs(y)-.86)/.14*.9 if True else x, y*wid, z))
        V=[];Fc=[]
        for p in pts:
            for a,b in ((0,-h/2),(dep*.75,-h/2+.01),(dep,-h/2+.05),(dep,h/2-.04),(dep*.8,h/2),(0,h/2)): V.append((p[0]-s*dep+s*a if False else p[0]+s*a-s*.06,p[1],p[2]+b))
        k=6
        for i in range(len(pts)-1):
            for j in range(k): Fc.append((i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k))
        Fc+=[tuple(range(k)),tuple(range((len(pts)-1)*k,len(pts)*k))[::-1]]
        o=mesh('bump',V,Fc,P,False,B); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); bevel(o,.008,2,25); return o
    f1=bump(nose,1,wv*.985,.415,.24,.13); bump(tail,-1,wv*.985,.44,.24,.11)
    box('duct',(nose+.062,0,.40),(.02,.62,.10),blk,B,.008); box('strip',(nose+.066,0,.505),(.014,1.3,.022),trim,B,.004); box('stripr',(tail-.048,0,.53),(.014,1.3,.022),trim,B,.004)
    box('split',(nose-.02,0,.285),(.30,1.56,.022),trim,B,.006)
    if S['rally']:
        for s in(1,-1): cyl('fog',(nose+.07,s*.52,.405),.052,.02,'X',em,B,32); tube('tow',[(nose+.07,s*.36,.36),(nose+.13,s*.36,.36),(nose+.13,s*.36,.42),(nose+.07,s*.36,.42)],.008,red,B)
    for s in(1,-1): box('sill',(0,s*(wv+.0),.275),(1.72,.09,.11),trim if S['rally'] else P,B,.015)
    # box flares
    for ax in (S['fx'],S['rx']):
        for s in(1,-1):
            A=np.linspace(-.12,math.pi+.12,30); w0=wv-arch[ax]; fl=S['flare']; prof=[(ar-.012,w0),(ar-.012,wv+fl),(ar+.03,wv+fl+.004),(ar+.075,wv+fl-.012),(ar+.125,wv+.0),(ar+.13,w0)]
            Q=np.array([[(ax+r*math.cos(t),s*y,zw+.01+r*math.sin(t)*1.0) for r,y in prof] for t in A]); vv,ff=grid(Q,True); o=mesh('fl',vv,ff,P,True,B); k=len(prof); o.data.clear_geometry(); o.data.from_pydata([tuple(p) for p in vv],[],[tuple(int(i) for i in q) for q in ff]+[tuple(range(k)),tuple(range((len(A)-1)*k,len(A)*k))[::-1]])
            bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); bevel(o,.01,3,25)
            if arch[ax]>.1: C_=[(ax,s*(w0+.006),zw+.01)]+[(ax+(ar+.10)*math.cos(t),s*(w0+.006),zw+.01+(ar+.10)*math.sin(t)) for t in A]; o=mesh('flw',C_+[(x,y-s*.012,z) for x,y,z in C_],[(0,i,i+1)[::-s] for i in range(1,len(A))]+[(len(C_),len(C_)+i,len(C_)+i+1)[::s] for i in range(1,len(A))],P,False,B)   # its wall towards the bonnet
            if S['rally'] and ax<0 or S['rally']: box('mf',(ax-ar-.03,s*(wv-.04),.24),(.008,.24,.26),red if False else rub,B,.002,(0,-.12,0))
    # ---- greenhouse
    zb=.87; zt=S['roof']; (w0,w1),(h1,h0)=S['ws'],S['wh']; bw,rw=wv-.10,S['rw']; T=np.linspace(0,1,9); U=np.linspace(-1,1,17)
    xf=lambda t:w0+(w1-w0)*t-.035*math.sin(t*math.pi)*0+.02*t*(1-t)*4*0; 
    def gh(ins=0,dz=0):
        V=[]; 
        ring=[]
        for t in ([0] if ins else [-1,0])+list(np.linspace(0,1,10)[1:]):
            foot=t<0; t=max(t,0); z=min(S['zc']-.05,S['zr']-.05,zb-.02) if foot else zb+(zt-.035-zb-dz)*t; xF=w0+(w1-w0)*t+.03*math.sin(math.pi*t)-ins; xR=h0+(h1-h0)*t-.03*math.sin(math.pi*t)+ins; wd=bw+(rw-bw)*t+.018*math.sin(math.pi*t)-ins; r=[]
            for u in np.linspace(-1,1,13): r.append((xF-.07*u*u*(1-.3*t)-.02*abs(u)**8,wd*u*.985 if abs(u)==1 else wd*u,z))
            for q in np.linspace(0,1,12)[1:-1]: x=(xF-.09)+(xR+.06-(xF-.09))*q; r.append((x,wd*(1+.012*math.sin(math.pi*q)),z))
            for u in np.linspace(1,-1,13): r.append((xR+.05*u*u+.01*abs(u)**8,wd*u,z))
            for q in np.linspace(1,0,12)[1:-1]: x=(xF-.09)+(xR+.06-(xF-.09))*q; r.append((x,-wd*(1+.012*math.sin(math.pi*q)),z))
            ring.append(r)
        top=np.array(ring[-1]); c=top.mean(0)
        for k,(sc,h) in enumerate(((.965,.018),(.90,.028),(.6,.040),(.25,.045))): q=c+(top-c)*sc; q[:,2]=top[0,2]+h; ring.append([tuple(p) for p in q])
        R=np.array(ring); v,f=grid(R,True); m=R.shape[1]; f+=[tuple(range(m))[::-1],tuple(range((len(R)-1)*m,len(R)*m))]; return v,f
    v,f=gh(); G=mesh('gh',v,f,P,True); bm=bmesh.new(); bm.from_mesh(G.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(G.data); bm.free()
    v,f=gh(.03,.03); Gi=mesh('ghi',v,f,blk,True); Gi.location=(0,0,-.012); bm=bmesh.new(); bm.from_mesh(Gi.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(Gi.data); bm.free(); cut(G,Gi)
    def prism(poly,axis,a,b):   # polygon in the plane, extruded
        n_=len(poly); V=[]
        for t in(a,b):
            for p,q in poly: V.append((p,t,q) if axis=='Y' else (t,p,q))
        F_=[(i,(i+1)%n_,n_+(i+1)%n_,n_+i) for i in range(n_)]+[tuple(range(n_))[::-1],tuple(range(n_,2*n_))]; o=mesh('pr',V,F_,blk,False); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
    z0,z1=.925,zt-.075; at=lambda x0,x1,z:x0+(x1-x0)*(z-zb)/(zt-.035-zb)
    sideW=[(at(w0,w1,z0)-.16,z0),(at(w0,w1,z1)-.125,z1),(-.42,z1),(-.42,z0)]; sideR=[(-.49,z0),(-.49,z1),(at(h0,h1,z1)+.13,z1),(at(h0,h1,z0)+.30,z0)]
    for pl in ((sideW,) if S.get('blind') else (sideW,sideR)): cut(G,prism(pl,'Y',-1.2,1.2))
    fw=lambda z:(bw+(rw-bw)*(z-zb)/(zt-zb))
    cut(G,prism([(-fw(z0)+.075,z0),(-fw(z1)+.07,z1),(fw(z1)-.07,z1),(fw(z0)-.075,z0)],'X',.12 if w1>.1 else w1-.05,1.4)); cut(G,prism([(-fw(z0)+.10,z0+.02),(-fw(z1)+.09,z1),(fw(z1)-.09,z1),(fw(z0)-.10,z0+.02)],'X',-2.4,(h1+h0)/2+.18 if h1-h0<.6 else h1+.02))
    bevel(G,.004,2,40); G.parent=B
    v,f=gh(.012,.012); g2=mesh('glass',v,f,gl,True,B)
    # interior
    zs_=lambda k:min(k,zb+(zt-.035-zb)*.5); xd=lambda z:w0+(w1-w0)*(z-zb)/(zt-.035-zb); dt=zs_(1.0)
    box('floor',(-.35,0,min(.80,S['zc']-.09)),(2.2,1.36,.10),blk,B); box('dash',(min(.42,xd(dt)-.27),0,dt-.07),(.34,1.25,.14),blk,B,.03)
    m0=max(lid(0),S['zr']+.036)+.006; k_=(m0-zb)/(zt-.035-zb); D_=[(xd(m0)-.05-.07*u*u,(bw+(rw-bw)*k_-.05)*u,m0) for u in np.linspace(-1,1,13)]+[(h0+(h1-h0)*k_+.05+.05*u*u,(bw+(rw-bw)*k_-.05)*u,m0) for u in np.linspace(1,-1,13)]; mesh('deck',D_,[tuple(range(len(D_)))],trim,False,B)
    for y in(.33,-.33):
        st=min(1.23,zt-.11); box('seat',(-.32,y,(.77+st)/2),(.12,.42,st-.77),trim,B,.05,(0,-.22,0))
        if driver:
            hm=mat('helm','#e8e4da' if y>0 else '#c9302c',.2,Coat_Weight=1.); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=.135); me=D.meshes.new('h'); bm.to_mesh(me); bm.free(); me.materials.append(hm); me.shade_smooth(); o=D.objects.new('h',me); bpy.context.scene.collection.objects.link(o); o.parent=B; o.location=(-.17,y,1.17); o.scale=(1.08,.92,1.02); box('vis',(-.075,y,1.175),(.10,.20,.075),blk,B,.03); box('tor',(-.18,y,.95),(.22,.40,.26),mat('suit','#26406b',.8),B,.06)
    cg=mat('cage','#c8ccce',.4)
    for y in((.60,-.60) if S['rally'] else ()): tube('cage',[(.5,y,.9),(.17,y*.88,1.27),(-.45,y*.86,1.275),(-1.2,y*.9,.92)],.02,cg,B)
    if S['rally']: tube('cage',[(-.45,.62,.88),(-.45,.52,1.275),(-.45,-.52,1.275),(-.45,-.62,.88)],.02,cg,B); tube('cage',[(-.47,.55,.9),(-.47,-.45,1.26)],.018,cg,B)
    for s in(1,-1):
        mx_=min(.50,xd(.955)+.02); box('mir',(mx_,s*(wv+.035),.985),(.075,.15,.095),P,B,.018,(0,0,s*.15)); my=bw+(rw-bw)*(.955-zb)/(zt-.035-zb)-.05; box('mst',(mx_,s*(wv+my)/2,.955),(.03,wv-my,.02),trim,B); box('hnd',(-.36,s*(wv-.015),.80),(.12,.02,.022),trim,B,.005)
        tube('wip',[(w0+.055,s*.05+.18,.905),(w0-.05,s*.05-.18,.985)],.006,blk,B)
    if S['rally']:
        for i,y in enumerate((-.42,-.21,0,.21,.42)):
            if i==2 and False: continue
        ph=S['zn']+.115
        box('pod',(nose-.16,0,ph-.055),(.05,1.02,.03),trim,B,.006)
        for y in(-.39,-.13,.13,.39): cyl('pl',(nose-.13,y,ph+.035),.105,.09,'X',blk,B,40,.006,.112); cyl('pr',(nose-.082,y,ph+.035),.100,.012,'X',refl,B,40,.003); cyl('plg',(nose-.073,y,ph+.035),.094,.006,'X',em,B,40)
        box('scoop',(w1-.22,0,zt+.045),(.36,.34,.07),P,B,.018,(0,.03,0)); box('scb',(w1-.037,0,zt+.048),(.01,.28,.045),blk,B)
        for y in (.5,): tube('ant',[(-.95,.0,zt),(-1.12,.0,zt+.55)],.003,blk,B)
        for s in(1,-1): box('vent',(nose-.62,s*.32,lid(nose-.62)+.002),(.26,.20,.016),blk,B,.003,(0,math.atan2(lid(nose-.75)-lid(nose-.49),.26),0))
        for s in(1,-1):
            for x in(nose-.17,): cyl('pin',(x,s*.62,.775),.018,.03,'Z',chrome,B,16)
    if S['wing']=='big':
        wx=h0+.10
        box('wing',(wx-.17,0,zt-.01),(.32,1.38,.028),P,B,.01,(0,.12,0)); 
        for s in(1,-1): box('wend',(wx-.17,s*.69,zt-.055),(.34,.018,.17),P,B,.006,(0,0,0)); zl=lid(wx-.17)-.02; box('wsup',(wx-.17,s*.30,(zl+zt-.015)/2),(.12,.016,zt-.015-zl),trim,B,.004)
    elif S['wing']=='lip': box('wing',(tail+.10,0,S['zr']+.075),(.20,1.42,.022),P,B,.008,(0,.18,0)); [box('ws',(tail+.13,s*.55,S['zr']+.03),(.10,.03,.09),P,B,.006) for s in(1,-1)]
    tube('exh',[(tail+.1,.42,.31),(tail-.09,.42,.31)],.038,chrome,B); cyl('exi',(tail-.0905,.42,.31),.03,.004,'X',blk,B,24)
    # ---- wheels
    rim=mat('rim',S.get('rim','#e9e6dc'),.32,0,Coat_Weight=.6); n=N(rim); b=bsdf(rim); o_=n.obj(); 
    if dirt: n.p(b,'Base Color',n.mix(n.m('MULTIPLY',n.ss(n.noise(9,5,o_),.35,.7),.6*dirt),rgb(S.get('rim','#e9e6dc')),rgb('#8d7859')))
    tyr=mat('tyre','#17171a',.8); n=N(tyr); b=bsdf(tyr); o_=n.obj(); n.p(b,'Base Color',n.mix(n.m('MULTIPLY',n.ss(n.noise(7,6,o_),.38,.7),.55*dirt),rgb('#121214'),rgb('#7d6a4e')))
    disc=mat('disc','#8a8a8a',.3,1); wheels=[]; tw=.235 if not toy else .19
    for ax in(S['fx'],S['rx']):
        for s in(1,-1):
            H=D.objects.new('hub',None); bpy.context.scene.collection.objects.link(H); H.parent=root; H.location=(ax,s*(wv+S['flare']-tw/2-.012),wr); H.rotation_euler=(0,0,(steer if ax>0 else 0)+(0 if s>0 else math.pi)); W=D.objects.new('spin',None); bpy.context.scene.collection.objects.link(W); W.parent=H; W.rotation_euler=(0,spin*(1 if s>0 else -1)+ax,0); wheels.append((W,s))
            h=tw/2; rr=wr*.655
            lathe('tyre',[(rr-.01,-h*.8),(rr,-h*.86),(rr+.03,-h*.98),(wr-.045,-h*1.0),(wr-.012,-h*.86),(wr-.004,-h*.6),(wr-.003,0),(wr-.004,h*.6),(wr-.012,h*.86),(wr-.045,h*1.0),(rr+.03,h*.98),(rr,h*.86),(rr-.01,h*.8)],tyr,W)
            if S['rally'] or not toy:
                V=[];Fc=[]; nb=44 if S['rally'] else 0
                for i in range(nb):
                    for row,(y0,y1) in enumerate(((-.96,-.52),(-.44,-.04),(.04,.44),(.52,.96))):
                        a0=2*math.pi*(i+(.5 if row%2 else 0))/nb; a1=a0+2*math.pi*.62/nb; k=len(V)
                        for R in(wr-.014,wr+.006):
                            for a in(a0,a1):
                                for y in(y0*h,y1*h): RR=R-(.014 if abs(y)>.8*h else 0); V.append((RR*math.cos(a),y,RR*math.sin(a)))
                        Fc+=[tuple(k+q for q in w_) for w_ in((4,5,7,6),(0,4,6,2),(1,3,7,5),(0,1,5,4),(2,6,7,3))]
                if V: mesh('tread',V,Fc,tyr,False,W)
            lathe('barrel',[(rr+.004,h*.84),(rr+.006,h*.90),(rr-.012,h*.92),(rr-.018,h*.6),(rr-.035,h*.2),(rr-.03,-h*.8)],rim,W)
            lathe('disc',[(.06,-.01),(rr-.05,-.01),(rr-.05,.008),(.06,.008)],disc,W); lathe('back',[(.001,-h*.3),(rr-.02,-h*.3)],blk,W)
            lathe('hubc',[(.001,h*.72),(.034,h*.70),(.045,h*.55),(.075,h*.50),(.08,h*.3)],rim,W,32)
            sp=S.get('spokes',8); st=.028 if sp>6 else .05
            for i in range(sp):
                a=2*math.pi*i/sp; L=rr-.055; o=box('sp',(math.cos(a)*(.045+L/2),h*.52,math.sin(a)*(.045+L/2)),(L+.02,h*.28,st*1.5),rim,W,.006,(0,-a,0))
            for i in range(5): a=2*math.pi*(i+.5)/5; cyl('nut',(math.cos(a)*.055,h*.56,math.sin(a)*.055),.009,.03,'Y',chrome,W,8)
    return root,B,wheels
LIV={'salt':('#ece6d6','#c8321f','#e2882a','#1f4e63','7','sweep'),'kelp':('#1f4f46','#e6dcc2','#d99a2b','#111111','12','half'),'gannet':('#e3b23c','#f2ead6','#1c2b3a','#c8321f','31','bands'),'slack':('#2a5d86','#e9e4d6','#c8321f','#111111','4','two'),'wrack':('#9c2a22','#f0e9d8','#15171a','#e2a02a','22','half'),'ebb':('#d9dcd8','#17303b','#e4562a','#5fa7a5','9','two')}
