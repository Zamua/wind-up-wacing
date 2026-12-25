# more tileable surfaces, for the long way home (same conventions as bake/tex.py)
import sys; sys.path.insert(0,'/home/user/race/game/bake')
from tex import *
def tarmac(n=1024): a=pn(n,1,16,201); b=pn(n,90,480,202,beta=.1); d=pn(n,30,200,203,beta=.3); c=mix(hx('#4a4d52'),hx('#3a3c41'),ss(-.4,.5,a)); c=mix(c,hx('#8d8f92'),ss(.30,.5,b)*.55); c=mix(c,hx('#1f2023'),ss(.30,.6,-b)*.6); save('tarmac',c,b*1.5+d*.5,1.5,.5+a*.08)
def sand(n=1024):       # loose sand: grains, soft hollows, and here and there faint ripples from the wind. Strong ripples look like planed wood
    a=pn(n,2,9,211); w=pn(n,1,4,212); x,y=g(n); m=ss(-.05,.45,pn(n,1,5,214)); rip=(.5+.5*np.sin((y*16+w*.9)*2*np.pi))*m; b=pn(n,120,480,213,beta=.1); d=pn(n,9,46,215,beta=.6); k=pn(n,200,500,216,beta=0); c=mix(hx('#cfae74'),hx('#dcc08a'),.5+a*.45+d*.25); c=c*(1+b*.42+rip*.035)[...,None]; c=mix(c,hx('#7d6238'),ss(.50,.62,k)*.7); c=mix(c,hx('#f4e6c4'),ss(.50,.62,-k)*.7); save('sand',c,rip*1.1+b*1.0+d*1.3+a*1.2,1.5,.62-ss(.5,.62,-k)*.2)
def slabs(n=1024):      # square pavement slabs, 4 x 4, no two alike
    x,y=g(n); k=4; off=(np.floor(y*k)%2)*.5/k; X=(x+off)%1; i=np.floor(X*k).astype(int); j=np.floor(y*k).astype(int); fx=X*k-i; fy=y*k-j; r=R(221); t=r.rand(k*k)[i+j*k]; u=r.rand(k*k)[(i*3+j*5)%(k*k)]; e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy)); m=ss(.010,.030,e); a=pn(n,2,40,222); b=pn(n,60,460,223,beta=.25); cr=pn(n,3,26,224); c=mix(hx('#a3a29d'),hx('#8b8c8b'),t); c=mix(c,hx('#a8998a'),(u>.7)*.4); c=c*(1+b*.22+a*.12)[...,None]; crack=(np.abs(cr)<.006)*(t>.9); c=mix(c,hx('#4a4844'),crack*.7); c=mix(hx('#3d3c36')*(1+b*.4)[...,None],c,m); save('slabs',c,m*2.6+b*.7+a*.6-crack*1.5,1.6,.5)
def shopfloor(n=1024):  # big pale speckled tiles, waxed
    x,y=g(n); k=4; i=np.floor(x*k).astype(int); j=np.floor(y*k).astype(int); fx=x*k-i; fy=y*k-j; r=R(231); t=r.rand(k*k)[i+j*k]; e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy)); m=ss(.004,.010,e); b=pn(n,80,480,232,beta=.1); a=pn(n,1,10,233); c=mix(hx('#dcdad2'),hx('#d0cec6'),t); c=mix(c,hx('#8f9296'),ss(.34,.5,b)*.5); c=mix(c,hx('#b9a992'),ss(.36,.5,-b)*.4); c=c*(1+a*.04)[...,None]; c=mix(hx('#8a8780'),c,m); save('shopfloor',c,m*.7,.6,.5+a*.10,None,90)
def roofpaint(n=1024):  # painted sheet metal with long ribs along u, dew on it
    x,y=g(n); rib=ss(.44,.47,np.abs((y*6)%1-.5)); a=pn(n,2,24,241); b=pn(n,60,480,242,beta=.2); d=ss(.30,.46,pn(n,50,240,243,beta=.1)); c=np.ones((n,n,3))*(.93+a*.06+b*.05)[...,None]; c=mix(c,hx('#7d7568'),ss(.15,.6,a)*.35); c=mix(c,hx('#6a6052'),rib*.22); save('roofpaint',c,rib*3+d*1.0+b*.2,1.1,.5+a*.12-d*.22)
def waves(n=512): a=pn(n,2,7,261); b=pn(n,4,16,262); c=pn(n,10,34,263); save('waves',np.ones((n,n,3)),a*2.2+b*1.5+c*.5,2.2,.5)
def concrete(n=1024): a=pn(n,1,12,251); b=pn(n,40,460,252,beta=.35); s=pn(n,1,60,253,8.,.35,1.); h=ss(.30,.42,pn(n,60,240,254,beta=.05)); c=mix(hx('#a4a29b'),hx('#83827c'),ss(-.4,.5,a)); c=mix(c,hx('#5a5c50'),ss(.05,.5,s)*.55); c=c*(1+b*.2)[...,None]; c=mix(c,hx('#4c4b46'),h*.6); save('concrete',c,-h*2.2+b*.7+a*.8,1.5,.5-ss(.05,.5,s)*.12)
if __name__=='__main__':
    W=sys.argv[1:]
    for k,f in dict(tarmac=tarmac,sand=sand,slabs=slabs,shopfloor=shopfloor,roofpaint=roofpaint,concrete=concrete).items():
        if not W or k in W: f()
