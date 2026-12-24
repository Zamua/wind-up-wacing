# tileable surfaces for the attic and the garage (same conventions as bake/tex.py)
import sys; sys.path.insert(0,'/home/user/race/game/bake')
from tex import *
def fluff(n=1024):     # the pink wool between the joists: soft lumps, combed threads
    a=pn(n,3,22,201); b=pn(n,14,90,202,.6,1.,.7); f=pn(n,60,460,203,1.,.22,.25); t=pn(n,50,420,204,.25,1.,.25); c=mix(hx('#d98f98'),hx('#f0b8bc'),ss(-.5,.6,a+b*.5)); c=mix(c,hx('#b56a76'),ss(.15,.6,-(a*.6+b))*.7); c=mix(c,hx('#fbdcdc'),ss(.25,.7,np.maximum(f,t))*.45); save('fluff',c,a*2.2+b*1.8+f*.5+t*.4,1.9,.5,512)
def ticking(n=512):    # mattress cloth: blue stripes on cream, a herringbone in the weave
    x,y=g(n); k=2; u=(x*k)%1; s=lambda c,w:1-ss(w*.8,w,np.abs(u-c)); st=np.maximum.reduce([s(.30,.055),s(.42,.018),s(.18,.018),s(.80,.014),s(.86,.014)]); z=.5+.5*np.sin((y*96+np.abs(((x*24)%1)-.5)*3)*2*np.pi); a=pn(n,2,16,211); f=pn(n,60,250,212,beta=.2); c=mix(hx('#ddd4bd')*(1+a*.05)[...,None],hx('#46618a'),st*.9); c=c*(.90+.10*z+f*.06)[...,None]; c=mix(c,hx('#b59a68'),ss(.35,.8,a)*.25); save('ticking',c,z*.5+f*.5,1.3,.5)
def scallop(n=512):    # fish-scale shingles
    x,y=g(n); k=6; col=np.zeros((n,n,3)); H_=np.full((n,n),-9.); r=R(221); tn=r.rand(k*2,k)
    for row in range(-1,k*2+2):
        cy=(row)/(k*2.); of=.5*(row%2); u=x*k+of; i=np.floor(u).astype(int)%k; fx=u%1-.5; dy=(y-cy)*k*2.; top=1.55-1.0*(1-np.sqrt(np.clip(1-(fx*2)**2,0,1))); m=(dy>=0)&(dy<top); h=dy*.55+row*0-ss(top-.12,top,dy)*.4; edge=ss(.0,.10,top-dy)*ss(0,.06,.5-np.abs(fx)); t=tn[row%(k*2),i]; c=mix(hx('#ffffff')*(.72+.34*t)[...,None],hx('#40484a'),(1-edge)*.75); col=np.where(m[...,None],c,col); H_=np.where(m,h,H_)
    a=pn(n,3,40,222); save('scallop',col*(1+a*.10)[...,None],H_*1.5+a*.2,1.4,.5)
if __name__=='__main__':
    W=sys.argv[1:]
    for k,f in dict(fluff=fluff,ticking=ticking,scallop=scallop).items():
        if not W or k in W: f()
