# Lullaby Lane after dark: what is different from the day (NIGHT=1 python3 button.py). The shapes are the same to the last corner, so the page takes them from button.bin and only the light is new. What is added here glows by itself and needs no light from anywhere.
from homekit import *
MOON=Vector((-.52,.66,.46)).normalized(); LAMP='#ffb45a'; KH,FY,PORCH=6.,400,26.
POSTS=((-500,128),(-70,128),(330,128),(-300,-128),(110,-128),(540,-128))
def sky(s): hour(s,MOON,'#16264e','#34487c','#5a76b8',.40,.8,3); moon(s,0,tuple(-MOON),2.6,(.52,.70,1.))
def own(s,name,col,e,emit,**k): lampm(s,name,col,e,emit); MATS[name].update(k); s.own.add(name); return name
def pane(s,x,y,z,w,h,f,m):     # a lit window, in front of the glass and behind the bars
    q=y+f*2.55; P=[(x-w/2,q,z-h/2),(x+w/2,q,z-h/2),(x+w/2,q,z+h/2),(x-w/2,q,z+h/2)]; o=mesh('pn',P,[(0,1,2,3) if f<0 else (3,2,1,0)],None,False); uv=o.data.uv_layers.new(name='uv0'); T=((0,0),(1,0),(1,1),(0,1))
    for p in o.data.polygons:
        for li in p.loop_indices: uv.data[li].uv=T[o.data.loops[li].vertex_index]
    s.add(o,m,None,'none')
def face(s,x,y,z,R,seed=0,f=-1):     # two eyes and a mouth full of teeth, cut into a pumpkin
    k=lambda u,v:(x+R*1.012*math.sin(u)*(1-.10*abs(math.sin(5*(-math.pi/2*(-f)+u*(-f))+seed)))*(.99-.35*max(0,(v-.62))**1.0),y+f*R*1.012*math.cos(u)*(1-.35*max(0,(v-.62))),z+R*v); T=[]
    for e in(1,-1): T.append([(e*.62,.62),(e*.20,.62),(e*.38,.94)])
    T.append([(-.09,.50),(.09,.50),(0,.64)]); n=8
    for i in range(n):
        a,b=-.80+1.6*i/n,-.80+1.6*(i+1)/n; lo=lambda u:.20+.34*u*u; hi=lambda u:.42+.10*u*u; m=(a+b)/2
        T+=[[(a,lo(a)),(b,lo(b)),(m,hi(m))]] if i%2 else [[(a,lo(a)+.02),(b,lo(b)+.02),(b,hi(b))],[(a,lo(a)+.02),(b,hi(b)),(a,hi(a))]]
    V_=[];F=[]
    for t in T:
        i=len(V_); V_+=[k(*p) for p in t]; F.append((i,i+1,i+2))
    o=mesh('fc',V_,F,None,False); b=bmesh.new(); b.from_mesh(o.data)
    for q in b.faces:
        if q.normal.y*f<0: q.normal_flip()
    b.to_mesh(o.data); b.free(); s.add(o,'jack',None,'none'); s.glow((x,y+f*R*1.1,z+R*.6),'#ff9a34',R*.16,.8,'fire'); light('POINT',(x,y+f*R*1.7,z+R*.8),2600*(R/11)**2,(1.,.55,.18),R*.3)
def dress(s):
    s.name,s.base,s.own='night','button',{'nightsky'}; [D.objects.remove(o) for o in list(D.objects) if o.type=='LIGHT' and o.data.type=='AREA']      # the lamp in the hall: the door is shut
    own(s,'lantn',LAMP,9,5); own(s,'winwn','#ffb868',1.6,.95,tex='roomin',tint='#ffffff'); own(s,'wintv','#7f9fe8',.8,.5); own(s,'jack','#ff8a20',9,4.4); own(s,'porchn','#ffc46a',8,5)
    for x,y in POSTS: s.box((x,y,KH+208),(17.3,17.3,25),'lantn',None,0,lm='none'); s.glow((x,y,KH+206),LAMP,8,.9); light('POINT',(x,y,KH+190),150000,rgb(LAMP)[:3],7)
    # who is still up. (house, side of the street, window, upstairs?, light)
    for cx,sg,u,up,m,e in((0,1,96,1,'winwn',1.),(0,1,-96,0,'winwn',1.),(-420,1,-96,0,'winwn',.8),(420,1,96,1,'winwn',.7),(0,-1,-96,0,'winwn',.9),(0,-1,96,0,'winwn',.9),(-420,-1,96,1,'wintv',.6),(420,-1,-96,1,'winwn',.7)):
        f=-sg; z=PORCH+(164 if up else 62); h=52 if up else 60; y=sg*FY; pane(s,cx+u,y,z,58,h,f,m); light('AREA',(cx+u,y+f*9,z),(26000 if m=='winwn' else 9000)*e,(1.,.70,.36) if m=='winwn' else (.45,.60,1.),44,(cx+u,y+f*90,z-60))
    for cx,sg in((0,1),(-420,1),(420,1),(420,-1),(0,-1)): y=sg*(FY-26); ball(s,(cx,y,PORCH+137),3.6,'porchn',lm='none'); s.glow((cx,y,PORCH+137),'#ffc46a',4.4,.7); light('POINT',(cx,y,PORCH+128),30000 if cx or sg<0 else 46000,(1.,.70,.36),4)
    for x,y,R,sd,z in((-50,FY-20,11,1,PORCH),(-38,FY-34,7,2,PORCH),(476,FY-20,12,3,PORCH),(362,FY-14,8,4,PORCH)): face(s,x,y,z,R,sd)
    face(s,-466,-FY+22,PORCH,10,5,1)
    MATS['nightsky'].update(tint='#2a4272',avg='#2a4272'); sd=MOON; s.meta.update(title='Lullaby Lane at night',sky='street',moonDir=[-sd.x,-sd.z,sd.y],haze=[.050,.066,.125,.00050],hazeSun=[.17,.21,.33])
