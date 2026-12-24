# The eight toys (car.py makes a car, this file says what is different about each). Exports merged low-ish poly bodies per material, one wheel per car, and a wind-up key.
import sys; sys.path.append('/home/user/race')
from car import *
import json,struct
T=dict(rally=False,toy=True,driver=False,dirt=0,flare=.09,wr=.37)
CARS={
 'captain':dict(rally=True,spokes=6),
 'biscuit':dict(nose=1.62,tail=-1.50,fx=1.02,rx=-.98,ws=(.66,.22),wh=(-1.02,-1.40),roof=1.44,rw=.60,zn=.76,wing='none',wr=.35,spokes=5),
 'midnight':dict(nose=2.12,tail=-2.05,zb=.19,zn=.66,zc=.84,zr=.90,ws=(.60,-.05),wh=(-1.0,-1.75),roof=1.235,rw=.55,fx=1.28,rx=-1.25,wr=.34,flare=.06,pop=True,wing='lip',spokes=5),
 'picnic':dict(ws=(.70,.12),wh=(-1.62,-1.84),roof=1.40,wing='none',spokes=10,flare=.05),
 'dozer':dict(ws=(.70,.18),wh=(-.42,-.58),roof=1.50,zb=.33,zn=.86,zc=.98,zr=.98,wr=.45,flare=.13,wing='none',blind=True,spokes=6,nose=1.95),
 'sundae':dict(nose=1.86,tail=-1.86,ws=(1.52,1.18),wh=(-1.74,-1.82),roof=1.96,rw=.68,zn=.80,zc=.90,wing='none',blind=True,spokes=5,flare=.05),
 'zip':dict(nose=2.22,tail=-1.95,zb=.16,zn=.50,zc=.84,zr=.86,w=.88,ws=(.78,-.10),wh=(-.70,-1.40),roof=1.10,rw=.50,flare=.10,wr=.36,wing='big',spokes=5,pop=True),
 'nickel':dict(ws=(.66,.10),wh=(-.86,-1.22),roof=1.40,wing='none',spokes=8,flare=.045),
}
def extras(k,B,S):
    P=[m for m in bpy.data.materials if m.name.startswith('paint_')][0]; tr=mat('trim2','#17191b',.42); ch=mat('chr2','#d8d8d8',.12,1); r=S['roof']
    G=lambda n,c,ro=.35: mat(n,c,ro,Coat_Weight=.6)
    if k=='picnic':
        for y in(-.44,.44): tube('rr',[(.05,y,r+.06),(-1.45,y,r+.06)],.022,ch,B)
        for x in(-.1,-.75,-1.35): tube('rc',[(x,-.46,r+.06),(x,.46,r+.06)],.018,ch,B)
        box('bsk',(-.95,.08,r+.21),(.62,.52,.28),G('c_wicker','#b07a3c',.8),B,.05); box('bsl',(-.95,.08,r+.37),(.66,.56,.05),G('c_red','#c5392b'),B,.02); box('sb',(-.28,-.1,r+.15),(.40,.30,.17),G('c_blue','#2f6d9c'),B,.05)
    if k=='dozer':
        for y in(-.40,.40): tube('rb',[(-.72,y,.95),(-.66,y,r+.12)],.035,ch,B)
        tube('rb',[(-.66,-.40,r+.12),(-.66,.40,r+.12)],.035,ch,B)
        for y in(-.27,0,.27): cyl('rl',(-.60,y,r+.13),.085,.08,'X',mat('blk3','#0b0c0d',.5),B,20,.004); cyl('rll',(-.555,y,r+.13),.075,.01,'X',mat('lens','#e9eef0',.08),B,20)
        box('bull',(1.93,0,.62),(.05,1.1,.10),tr,B,.02); [box('bl',(1.93,s*.42,.56),(.06,.07,.42),tr,B,.02) for s in(1,-1)]
    if k=='sundae':
        # a cone on the roof and a striped awning over the hatch
        w=G('c_cone','#d99a4a',.7); cyl('cone',(-.35,0,r+.30),.06,.52,'Z',w,B,20,0,.27)
        for i,(z,q,c) in enumerate(((.60,.30,'#f6e6d6'),(.80,.24,'#e86f8c'),(.96,.16,'#f6e6d6'))):
            m=G('c_ice%d'%(i%2),c,.45); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=12,radius=q); me=D.meshes.new('s'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); o=D.objects.new('ice',me); bpy.context.scene.collection.objects.link(o); o.parent=B; o.location=(-.35,0,r+z); o.scale=(1,1,.8)
        for i in range(6): box('aw',(.42-i*.24,.82,1.62),(.24,.42,.03),G('c_aw%d'%(i%2),('#e86f8c','#f6efe2')[i%2]),B,.006,(-.45,0,0))
        box('hatch',(-.18,.735,1.36),(1.36,.03,.42),mat('blk4','#101214',.4),B,.01,(-.09,0,0)); box('shelf',(-.18,.83,1.12),(1.46,.20,.035),ch,B,.008)
    if k=='nickel': box('sign',(-.35,0,r+.12),(.26,.62,.17),G('c_sign','#f3e3a4'),B,.04); box('signb',(-.35,0,r+.03),(.32,.70,.05),tr,B,.01)
    if k=='biscuit': [tube('rk',[(-.05,s*.42,r+.03),(-.10,s*.42,r+.10),(-.85,s*.42,r+.10),(-.90,s*.42,r+.03)],.02,ch,B) for s in(1,-1)]; 
def key():   # the wind-up key: axle along +z, wings in x
    e=D.objects.new('key',None); bpy.context.scene.collection.objects.link(e); m=mat('brass','#d9a63a',.22,1)
    cyl('ax',(0,0,.13),.045,.30,'Z',m,e,16,.006); cyl('col',(0,0,.27),.075,.06,'Z',m,e,16,.01)
    for s in(1,-1): tube('w',[(s*(.17+.135*math.cos(a)),0,.42+.135*math.sin(a)) for a in np.linspace(0,2*math.pi,20,endpoint=False)],.04,m,e,True,4)
    return e
def dump(root,skip=()):
    # merge evaluated meshes below root by material, in root space
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); out={}; inv=root.matrix_world.inverted()
    def walk(o):
        for c in o.children:
            if c in skip: continue
            if c.type in('MESH','CURVE'):
                e=c.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); M=inv@c.matrix_world; n=len(me.loop_triangles)
                if n:
                    co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); A=np.array(M); P_=co@A[:3,:3].T+A[:3,3]; vi=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('vertices',vi); li=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('loops',li); mi=np.empty(n,np.int32); me.loop_triangles.foreach_get('material_index',mi)
                    nr=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3); Ni=np.linalg.inv(A[:3,:3]).T; nr=nr@Ni.T; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
                    if np.linalg.det(A[:3,:3])<0: pass
                    ms=[s.material.name if s.material else 'none' for s in c.material_slots] or ['none']
                    for k in np.unique(mi): q=np.repeat(mi==k,3); out.setdefault(ms[min(k,len(ms)-1)],[]).append((P_[vi[q]],nr[li[q]]))
                e.to_mesh_clear()
            walk(c)
    walk(root); return out
def pack(groups):
    # weld, convert to y-up, quantise
    J=[]; blob=b''
    for name,L in groups.items():
        P=np.concatenate([a for a,_ in L]); Nn=np.concatenate([b for _,b in L]); P=P[:,[0,2,1]]*[1,1,-1]; Nn=Nn[:,[0,2,1]]*[1,1,-1]; q=np.concatenate([np.round(P*4000),np.round(Nn*100)],1).astype(np.int32); u,ix,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1)
        t=inv.reshape(-1,3); t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
        a=np.round(P[ix]*8000).clip(-32767,32767).astype('<i2'); b=np.round(Nn[ix]*127).astype('i1'); a=np.concatenate([a,np.zeros((len(a),1),'<i2')],1); b=np.concatenate([b,np.zeros((len(b),1),'i1')],1)
        idx=t.astype('<u4' if len(a)>65535 else '<u2').ravel(); r=dict(m=name,v=len(a),i=len(idx),o=len(blob)); blob+=a.tobytes()+b.tobytes()+idx.tobytes(); blob+=b'\0'*(-len(blob)%4); J.append(r)
    return J,blob
if __name__=='__main__':
    out='/home/user/race/game/public/data/'; J={}; blob=b''
    for k,o in CARS.items():
        s=reset(); S={**SPEC,**T,'wing':'none',**o}; r,B,W=car(k,('#ffffff','#ff0000','#00ff00','#0000ff','','none'),**{**T,'wing':'none',**o}); extras(k,B,S); bpy.context.view_layer.update()
        hubs=[c for c in r.children if c.name.startswith('hub')]; body=dump(B); wheel=dump(W[0][0]); j1,b1=pack(body); j2,b2=pack(wheel); 
        rec=dict(body=j1,wheel=j2,o=len(blob),wo=len(blob)+len(b1),hubs=[[round(h.location.x,4),round(h.location.z,4),round(-h.location.y,4)] for h in hubs],wr=S['wr'],roof=S['roof'],nose=S['nose'],tail=S['tail'],zr=S['zr'],lamp=[S['nose']-.1,(S['zn']+.075 if S['pop'] else .62)]); blob+=b1+b2; J[k]=rec
        print('RENDERED',k,sum(x['i'] for x in j1)//3,sum(x['i'] for x in j2)//3,len(b1)+len(b2),flush=True)
    s=reset(); e=key(); bpy.context.view_layer.update(); j,b=pack(dump(e)); J['key']=dict(body=j,o=len(blob)); blob+=b
    open(out+'cars.bin','wb').write(blob); json.dump(J,open(out+'cars.json','w'),separators=(',',':')); print('RENDERED total',len(blob))
