# Surfaces of the toy store, the museum and the airport (see tex.py for how)
import sys; sys.path[:0]=['/home/user/race/game/bake']
from tex import *
def herring(n=2048):    # short boards laid in a zigzag; 8 boards wide
    x,y=g(n); L=4; k=8; X=x*k; Y=y*k; R_=R(6); u=(X+Y); v=(X-Y); W=1.0
    # a herringbone of boards 1 x 4 in the turned grid: which board a point is on, and where on it
    a=X; b=Y; i=np.floor(a).astype(int); j=np.floor(b).astype(int); m=(i-j)%8; hz=m<4; fx=np.where(hz,(a-i+m)/4,a-i); fy=np.where(hz,b-j,(b-j+(7-m))/4); bi=np.where(hz,(i-m),i)%8; bj=np.where(hz,j,(j-(7-m)))%8; id_=(bi*8+bj+np.where(hz,0,64)); tone=R_.rand(128)[id_]; hue=R_.rand(128)[(id_*7)%128]; off=(R_.rand(128)*n).astype(int)[id_]
    al=np.where(hz,fx*4,fy*4); ac=np.where(hz,fy,fx); g1=pn(n,2,90,31,1.,.10,1.15); g2=pn(n,20,600,32,1.,.035,.6); yy=((ac*n/k).astype(int)+off)%n; xx=((al*n/k).astype(int)+off*3)%n; gr=g1[yy,xx]; fg=g2[yy,xx]; ring=.5+.5*np.sin(gr*24+fg*2)
    c=mix(hx('#9a6234'),hx('#6a3c1c'),ss(.2,.95,ring)*.65); c=mix(c,hx('#c08a50'),tone*.55); c=mix(c,hx('#3f210f'),ss(.12,.45,fg)*.4); c=mix(c,hx('#7a3a1e'),hue*.25)
    ea=np.minimum(ac,1-ac); el=np.where(hz,np.minimum(fx,1-fx),np.minimum(fy,1-fy))*4; gap=1-ss(.012,.04,ea)*ss(.012,.04,el); c=mix(c,hx('#1a0e07'),gap*.9); w=pn(n,1,24,34); c*=(1+w*.09)[...,None]; save('herring',c,-gap*2.2-ss(.1,.5,fg)*.25-ring*.05,1.6,.5+w*.15+ss(.1,.4,fg)*.1,1024)
def starwall(n=1024):   # old wallpaper: fine stripes and little stars
    x,y=g(n); k=6; X,Y=x*k,y*k; row=np.floor(Y); fx=(X+.5*(row%2))%1-.5; fy=Y%1-.5; a=np.arctan2(fy,fx); d=np.hypot(fx,fy); s=d-(.052+.034*np.cos(5*(a+np.pi/2))**1); st=1-ss(-.004,.004,s); f2x=(X+.5*(row%2)+.5)%1-.5; f2y=(Y+.5)%1-.5; dot=1-ss(.012,.016,np.hypot(f2x,f2y)); pin=ss(.46,.47,np.abs((X*2)%1-.5)); q=pn(n,1,40,41)
    c=mix(hx('#3d6a63'),hx('#477871'),((X*2)%2<1).astype(float)); c=mix(c,hx('#5c8b80'),pin*.7); c=mix(c,hx('#e8c069'),st); c=mix(c,hx('#d9b45a'),dot*.8); c*=(1+q*.08)[...,None]; save('starwall',c,q*.3+st*.25,1.0,.5-st*.18+q*.05,512)
def marble(n=2048):     # a museum floor: big polished squares, cream and dark green, with thin brass lines and small dark diamonds at the corners
    x,y=g(n); k=4; X,Y=x*k,y*k; ci,cj=np.floor(X).astype(int),np.floor(Y).astype(int); fx,fy=X-ci-.5,Y-cj-.5; dk=((ci+cj)%2).astype(float); R_=R(9); t=R_.rand(16)[(ci%k)*4+(cj%k)]
    a=pn(n,3,40,41,1.,.5,.9); b=pn(n,2,24,42,1.,.4,.9); d=pn(n,8,140,43,1.,.4,.8); v1=1-ss(.0,.055,np.abs(a+.35*d)); v2=1-ss(.0,.03,np.abs(b-.2+.4*d))
    A=mix(hx('#d9ceb6'),hx('#c4b698'),ss(-.6,.8,b)); A=mix(A,hx('#9a8a70'),v1*.45); A=mix(A,hx('#b0763e'),v2*.22); B=mix(hx('#22382f'),hx('#17271f'),ss(-.6,.8,a)); B=mix(B,hx('#8aa694'),v2*.45); B=mix(B,hx('#4a6a58'),v1*.5)
    c=mix(A,B,dk); c*=(1+(t-.5)*.16)[...,None]; dm=np.abs(np.abs(fx)-.5)+np.abs(np.abs(fy)-.5); dia=1-ss(.128,.134,dm); c=mix(c,hx('#1a1512'),dia); e=np.minimum(.5-np.abs(fx),.5-np.abs(fy)); ln=1-ss(.006,.010,e); br=(1-ss(.006,.012,np.abs(dm-.136))); c=mix(c,hx('#b08a42'),np.maximum(ln*(1-dia),br)*.85)
    save('marble',c,-ln*.35,.35,.45+d*.05,1024)
if __name__=='__main__':
    for k in sys.argv[1:]: globals()[k]()
