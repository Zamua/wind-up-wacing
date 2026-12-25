# Floors of "At the Fair" (see tex.py for how)
import sys; sys.path[:0]=['/home/user/race/game/bake']
from tex import *
def trodden(n=2048):    # black top that a thousand people have walked over: old gum, paper confetti pressed into it
    x,y=g(n); r=R(31); a=pn(n,1,12,51,1.,1.,1.); b=pn(n,30,500,52,1.,1.,.35); c_=pn(n,6,60,53,1.,1.,.8); c=mix(hx('#4d4a50'),hx('#656068'),ss(-.6,.7,a)); c*=(1+b*.42)[...,None]; c=mix(c,hx('#37343c'),ss(.25,.8,c_)*.55); h=b*.9+c_*.3; ro=.62+b*.18
    def spot(k,rad,cols,al,dh,sq=False):
        nonlocal c,h
        for _ in range(k):
            px,py=r.randint(0,n,2); q=r.uniform(*rad); m=int(q*1.6)+2; yy,xx=np.mgrid[-m:m+1,-m:m+1]; t=r.uniform(0,3.14); u=xx*np.cos(t)+yy*np.sin(t); v=-xx*np.sin(t)+yy*np.cos(t); d=np.maximum(np.abs(u),np.abs(v)*r.uniform(1,1.8)) if sq else np.hypot(u,v*r.uniform(1,1.25)); k_=(1-ss(q-1.2,q+.4,d))*r.uniform(*al); iy=(py+yy)%n; ix=(px+xx)%n; c[iy,ix]=mix(c[iy,ix],hx(cols[r.randint(len(cols))]),k_); h[iy,ix]+=k_*dh
    spot(170,(7,15),('#2c2a30','#8d8890','#3a363e'),(.35,.8),.25); spot(1500,(5,9),('#e0606e','#e8c04c','#5fb0d8','#70c088','#f0ead8','#e88ab4'),(.55,.95),.18,True); spot(420,(5,8),('#f0ead8','#e8c04c','#d8505e'),(.5,.9),.18)
    save('trodden',c,h,.55,ro,1024)
def funfloor(n=1024):   # the floor of a hall of mirrors: big cream and plum diamonds, worn along the middle
    x,y=g(n); k=2; u=(x+y)*k; v=(x-y)*k; d=((np.floor(u)+np.floor(v))%2); e=np.minimum(np.minimum(u%1,1-u%1),np.minimum(v%1,1-v%1)); w=pn(n,2,40,61); s_=pn(n,40,400,62,1.,1.,.5); c=mix(hx('#e6dcc6'),hx('#5b2f6b'),d); c=mix(c,hx('#c9a04a'),(1-ss(.012,.02,e))*.9); c*=(1+w*.10+s_*.05)[...,None]; save('funfloor',c,-(1-ss(.008,.016,e))*.5+s_*.05,.6,.42+w*.10,512)
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
