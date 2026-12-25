// One shader for the whole house. Light comes baked from Blender; the cars add their lamps, their shadows and a little glow.
export const NL = 8;
export const COMMON = /* glsl */`
precision highp float; precision highp int;
#define NL ${NL}
uniform int uNL; uniform vec3 uCp[NL], uCf[NL], uCu[NL], uCr[NL]; uniform vec4 uCh[NL]; uniform vec4 uCl[NL];   // place, axes, half size + lamp x, lamps/boost/brake/ghost
uniform vec3 uCo[NL], uCw[NL], uCv[NL], uCx[NL];   // where the headlights are and where they look: ahead, up, right. In the story they turn, for there they are eyes: uEyes
uniform float uT, uHall, uFlick, uEyes; uniform vec3 uFire, uMoon, uEye; uniform vec4 uHallBeam, uHaze; uniform vec3 uHazeS; uniform vec3 uFilm; uniform vec2 uLift;   // uFilm: what a film on a screen throws into the room, on top of the hall light. uLift: in rooms where the hall light only falls in through a crack, what it leaves dim is brought up, and what is bright already stays as it is
uniform sampler2D tEnv; uniform vec3 uPano, uB0, uB1; uniform float uEnvK;
uniform sampler2D tSh; uniform mat4 uShM; uniform float uShOn;
vec3 dec(vec3 c){ return pow(c, vec3(LMP))*LMR; }
vec2 pano(vec3 d){ return vec2(atan(d.z, d.x)*.15915494+.5, asin(clamp(d.y,-1.,1.))*.31830989+.5); }
vec3 envAt(vec3 p, vec3 d, float r){   // the picture of the room, corrected for where you stand in it
  vec3 a=(uB0-p)/d, b=(uB1-p)/d, m=max(a,b); float t=min(m.x,min(m.y,m.z)); vec3 q=normalize(p+d*max(t,0.)-uPano); vec2 u=pano(q); return dec(textureLod(tEnv,u,r*6.5).rgb)*uEnvK; }
float D_(float nh,float r){ float a=r*r; a*=a; float d=nh*nh*(a-1.)+1.; return a/(3.14159*d*d); }
float hash(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
float shLamp(vec3 p){ if(uShOn<.5) return 1.; vec4 q=uShM*vec4(p,1.); if(q.w<.2) return 1.; vec3 c=q.xyz/q.w*.5+.5; if(any(lessThan(c.xy,vec2(.01)))||any(greaterThan(c.xy,vec2(.99)))||c.z>1.) return 1.; float s=0.; float z=c.z-.0006; vec2 e=vec2(1./float(textureSize(tSh,0).x)); float an=hash(gl_FragCoord.xy)*6.28; vec2 ro=vec2(cos(an),sin(an));
  for(int i=0;i<5;i++){ vec2 o=i==0?vec2(0.):vec2(cos(float(i)*1.5708),sin(float(i)*1.5708)); o=vec2(o.x*ro.x-o.y*ro.y,o.x*ro.y+o.y*ro.x)*1.5*e; s+=step(z,texture2D(tSh,c.xy+o).r); } return s/5.; }
// Three things a car does to a point nearby. d: from the car's middle to the point, q: the same as the car sees it (ahead, up, right). The point is looked at from the car only once for all three, and most of it is skipped where nothing of it arrives: this runs for every pixel and every car.
void lampOf(int i, vec3 p, vec3 q, vec3 n, vec3 v, float ro, inout vec3 dif, inout vec3 spe){ float on=uCl[i].x, x=q.x-uCh[i].w; vec2 a=vec2(abs(q.z),q.y-.12); if(uEyes>.5){ vec3 o=p-uCo[i]; x=dot(o,uCw[i]); a=vec2(abs(dot(o,uCx[i])),dot(o,uCv[i])); }
  if(x<.05||x>70.||on<.001) return; a/=x+.25; if(a.y>.17||a.y<-1.2) return; float b=max(0.,-a.y-.03)*2.941176, e=(a.x-.14)*3.846154, I=on*(exp(-e*e-b*b)+.22*exp(-1.6*a.x*a.x-b*b))*smoothstep(.17,-.03,a.y)*78./(5.+x*x*.10)*smoothstep(70.,30.,x);
  if(I>.0005){ vec3 l=-normalize(p-uCo[i]); float nl=max(dot(n,l),0.); if(nl>0.){ if(i==0) I*=mix(shLamp(p),1.,smoothstep(44.,60.,x)); vec3 c=vec3(1.,.86,.62)*I; dif+=c*nl/(nl+.22)*1.1; vec3 h=normalize(l+v); spe+=c*nl*min(D_(max(dot(n,h),0.),max(ro,.12)),12.)*.25; } } }
void glowOf(int i, vec3 d, vec3 q, vec3 n, inout vec3 dif){ vec4 L=uCl[i]; float hx=uCh[i].x; vec3 e=d+uCf[i]*hx; float r2=dot(e,e); vec3 l=-e/sqrt(r2+.01); float w=max(dot(n,l)*.6+.4,0.); dif+=vec3(1.,.05,.02)*(.05+.5*L.z)*w*smoothstep(.6,-.8,q.x+hx)/(.5+r2); if(L.y>0.) dif+=mix(vec3(1.,.55,.18),vec3(.45,.7,1.),step(1.1,L.y))*L.y*5.*w/(1.+r2*.8); }
// the dark a car puts on the floor, and the shadow it throws away from the moon
float shadeOf(int i, vec3 d, vec3 q, float dd, vec3 n, float moonK){ float s=1., G=uCl[i].w; vec3 h=uCh[i].xyz; if(dd<18.){ vec3 e=max(abs(q)-h*vec3(.92,.8,.90),0.); s=1.-G*.92*clamp(.55-.6*dot(n,normalize(d+1e-4)),0.,1.)*exp(-dot(e,e)*2.6); }
  float t=-dot(d,uMoon); if(t>0.){ vec3 k=d+uMoon*t; if(dot(k,k)<25.){ vec3 r=vec3(dot(uMoon,uCf[i]),dot(uMoon,uCu[i]),dot(uMoon,uCr[i])), c=abs(q+r*t)-h*.94; float sd=length(max(c,0.))+min(max(c.x,max(c.y,c.z)),0.); s*=1.-G*moonK*smoothstep(.10+t*.10,-.08-t*.06,sd)*smoothstep(26.,4.,t); } } return s; }
#define CARS(X) for(int i=0;i<NL;i++){ if(i>=uNL) break; if(i==self) continue; vec3 d=p-uCp[i], q=vec3(dot(d,uCf[i]),dot(d,uCu[i]),dot(d,uCr[i])); float dd=dot(d,d); X }
// lamps of every car on this point: diffuse in rgb, and a highlight
void lamps(vec3 p, vec3 n, vec3 v, float ro, int self, out vec3 dif, out vec3 spe){ dif=vec3(0.); spe=vec3(0.); CARS(lampOf(i,p,q,n,v,ro,dif,spe); if(dd<120.) glowOf(i,d,q,n,dif);) }
float carShade(vec3 p, vec3 n, int self, float moonK){ float s=1.; CARS(if(dd<400.) s*=shadeOf(i,d,q,dd,n,moonK);) return s; }
// The candle: one flame that moves, in places that ask for it (candle.js). g: the surface itself, n: with its bumps. What it stands on throws its own shadow, reckoned from its outline, everything else comes out of the six pictures around the flame
#ifdef CANDLE
uniform vec4 uCan; uniform vec3 uCanC, uCanP[6]; uniform sampler2D tCan; uniform float uMist;
float canSh(vec3 p, vec3 g){ vec3 d=p-uCan.xyz, a=abs(d); int f=a.x>a.y&&a.x>a.z?(d.x>0.?0:1):a.y>a.z?(d.y>0.?2:3):(d.z>0.?4:5); d=p+g*(.10+.006*length(d))-uCanP[f]; float m; vec2 q; if(f==0){ m=d.x; q=vec2(d.z,d.y); } else if(f==1){ m=-d.x; q=vec2(-d.z,d.y); } else if(f==2){ m=d.y; q=vec2(d.x,d.z); } else if(f==3){ m=-d.y; q=vec2(-d.x,d.z); } else if(f==4){ m=d.z; q=vec2(-d.x,d.y); } else { m=-d.z; q=vec2(d.x,d.y); }
  if(m<.3) return 1.; float n=float(textureSize(tCan,0).x)/3., z=m/130.*.992-.0012, s=0., an=hash(gl_FragCoord.xy)*6.28; q=q/m*.5+.5; vec2 c=vec2(cos(an),sin(an)), o=vec2(f==0||f==3?0.:f==1||f==4?1.:2.,f>2?1.:0.); for(int i=0;i<5;i++){ vec2 k=i==0?vec2(0.):i==1?c:i==2?vec2(-c.y,c.x):i==3?-c:vec2(c.y,-c.x); s+=step(z,texture2D(tCan,(o+clamp(q+k*1.4/n,vec2(.8/n),vec2(1.-.8/n)))/vec2(3.,2.)).r); } return s*.2; }
float under1(vec3 q, vec3 f, float y, vec2 h){ if(q.y>y-.05) return 0.; float t=(f.y-y)/(f.y-q.y); vec2 e=abs(mix(f.xz,q.xz,t))-h; return smoothstep(.14,-.14,max(e.x,e.y)); }
void candle(vec3 p, vec3 g, vec3 n, vec3 v, float ro, int self, inout vec3 dif, inout vec3 spe){ if(uCan.w<.003) return; vec3 d=uCan.xyz-p; float r2=dot(d,d); if(r2>16900.) return; float r=sqrt(r2); vec3 l=d/r; float a=uCan.w*(24./(r2+10.)+.46*exp(-r*.036))*smoothstep(130.,70.,r), nl=dot(n,l), s=0.; dif+=uCanC*a*.045*(.7+.3*nl);
  if(nl>0.&&dot(g,l)>-.05){ s=1.; if(self!=0&&uNL>0){ vec3 h=uCh[0].xyz, o=p-uCp[0], e=uCan.xyz-uCp[0]; vec3 q=vec3(dot(o,uCf[0]),dot(o,uCu[0]),dot(o,uCr[0])), f=vec3(dot(e,uCf[0]),dot(e,uCu[0]),dot(e,uCr[0])); if(dot(q,q)<900.&&f.y>h.y&&dot(e,e)<60.) s=1.-.94*max(under1(q,f,h.y*.95,vec2(h.x*.42,h.z*.72)),under1(q,f,-h.y*.1,vec2(h.x*.98,h.z*.95))); } if(s>.02&&self!=0) s*=canSh(p,g); a*=s; dif+=uCanC*a*nl/(nl+.18)*1.15; vec3 h=normalize(l+v); spe+=uCanC*a*nl*min(D_(max(dot(n,h),0.),max(ro,.10)),14.)*.30; } }
// the damp air around the flame. e: from the eye to the point
vec3 mist(vec3 e){ float L=length(e); vec3 w=e/L, o=uCan.xyz-uEye; float b=dot(o,w), h=sqrt(max(dot(o,o)-b*b,0.)+1.2); return uCanC*uCan.w*uMist*(atan((L-b)/h)+atan(b/h))/h; }
#endif
// both at once, for what is seen most. g: the surface itself, n: with its bumps
void carLight(vec3 p, vec3 g, vec3 n, vec3 v, float ro, int self, float moonK, out float s, out vec3 dif, out vec3 spe){ s=1.; dif=vec3(0.); spe=vec3(0.); CARS(lampOf(i,p,q,n,v,ro,dif,spe); if(dd<120.) glowOf(i,d,q,n,dif); if(dd<400.) s*=shadeOf(i,d,q,dd,g,moonK);)
#ifdef CANDLE
 candle(p,g,n,v,ro,self,dif,spe);
#endif
}
`;
const VS = /* glsl */`
#ifdef STATIC
 attribute vec2 uvl; varying vec2 vL;
#endif
#ifdef CAR
 attribute vec3 col; attribute vec4 mr; varying vec3 vC; varying vec4 vM; varying vec3 vO, vOn;
#endif
#ifdef INST
 attribute vec3 iTop, iSide; attribute vec4 iTint; varying vec3 vTop, vSide; varying vec4 vTint; varying vec3 vO, vOn;
#endif
varying vec3 vP, vN, vE; varying vec2 vU; uniform vec4 uClip; uniform vec3 uEye; varying float vClip;
#ifdef WAVE
 uniform float uT, uWind; uniform vec4 uLine;
#endif
#ifdef SKIN
 attribute vec4 bi, bw; uniform vec4 uBn[72];   // bones: three rows each (open/beast.js)
#endif
void main(){ vec4 p=vec4(position,1.); vec3 n=normal; vU=uv;
#ifdef SKIN
 { vec4 a=vec4(0.), b=a, c=a; for(int i=0;i<4;i++){ int k=int(bi[i]+.5)*3; a+=uBn[k]*bw[i]; b+=uBn[k+1]*bw[i]; c+=uBn[k+2]*bw[i]; } p=vec4(dot(a,p),dot(b,p),dot(c,p),1.); n=vec3(dot(a.xyz,n),dot(b.xyz,n),dot(c.xyz,n)); }
#endif
#ifdef STATIC
 vL=uvl;
#endif
#ifdef CAR
 vC=col; vM=mr; vO=position; vOn=normal;
#endif
#ifdef INST
 vO=position; vOn=normal; vTop=iTop; vSide=iSide; vTint=iTint; p=instanceMatrix*p; n=mat3(instanceMatrix)*n;
#endif
 p=modelMatrix*p;
#ifdef WAVE
 { float d=clamp((uLine.x-(uLine.x-uLine.y)*(p.x*.003+.5)-uLine.w-p.y)/44.,0.,1.3), k=pow(d,1.4); p.z+=k*(uWind*24.+sin(uT*1.7+p.x*.09)*1.3+sin(uT*11.+p.x*.45+p.y*.16)*(.3+uWind*2.6)); p.y+=k*k*uWind*9.; }
#endif
 vP=p.xyz; vE=vP-uEye; vN=normalize(mat3(modelMatrix)*n); vClip=dot(p,uClip); gl_Position=projectionMatrix*viewMatrix*p;
#ifdef SKY
 gl_Position.z=min(gl_Position.z,gl_Position.w*.99999);   // in a big place the sky stands farther away than the camera reaches: never cut a hole into it
#endif
}`;
const FS = /* glsl */`
varying vec3 vP, vN, vE; varying vec2 vU;   // vE: seen from the eye. Far from the middle of the world the differences between two neighbouring pixels of vP get lost in rounding
uniform sampler2D tA, tN; uniform vec3 uTint; uniform vec3 uPbr; uniform float uNs, uEmit; uniform vec4 uFog; uniform int uSelf;
#ifdef STATIC
 varying vec2 vL; uniform sampler2D tL, tH;
#else
 uniform vec3 uAmb[6];
#endif
#ifdef REFL
 uniform sampler2D tR; uniform vec2 uRes; uniform float uReflOn;
#endif
#ifdef DUST
 uniform sampler2D tDust; uniform vec4 uDustR; uniform vec2 uDustY;
#endif
#ifdef CAR
 varying vec3 vC; varying vec4 vM; varying vec3 vO, vOn; uniform vec3 uA, uBc, uCc; uniform int uSty; uniform float uFlash, uFade, uDirt; uniform sampler2D tNum, tBase; uniform vec4 uBase;   // the plate stamped into the belly, only in the garage: its middle, half length, half width, and how far the car is tipped over
 uniform vec4 uGlow; uniform vec3 uLid, uGaze; uniform vec4 uEye2, uPod;
#endif
#ifdef INST
 varying vec3 vTop, vSide; varying vec4 vTint; varying vec3 vO, vOn;
#endif
vec3 bump(vec3 n, vec2 uv, vec3 p, out float r){ vec3 t=texture2D(tN,uv).xyz; r=t.z*2.; vec2 b=(t.xy*2.-1.)*uNs*mix(.38,1.,smoothstep(5.,30.,length(p))); vec3 q0=dFdx(p), q1=dFdy(p); vec2 s0=dFdx(uv), s1=dFdy(uv); vec3 T=cross(q1,n)*s0.x+cross(n,q0)*s1.x, B=cross(q1,n)*s0.y+cross(n,q0)*s1.y; float m=max(dot(T,T),dot(B,B)); if(m<1e-12) return n; float k=inversesqrt(m); return normalize(n+(T*b.x+B*b.y)*k); }
#ifdef CAR
float stripe(float x,float a,float b){ float w=fwidth(x)*.8+.002; return smoothstep(a-w,a+w,x)*(1.-smoothstep(b-w,b+w,x)); }
vec3 paint(vec3 o, vec3 n, inout float ro, inout float me){ vec3 c=uA; float az=abs(o.z), top=smoothstep(.55,.75,n.y), sd=smoothstep(.55,.75,abs(n.z));
  if(uSty==0){ float k=stripe(az,.10,.30); c=mix(c,uBc,k*(1.-sd)); c=mix(c,uBc,sd*stripe(o.y,.36,.43)); }                                           // two long stripes
  else if(uSty==1){ float y=o.y-.06*sin(o.x*1.3); c=mix(c,uBc,1.-smoothstep(.64,.655,y)); c=mix(c,uCc,stripe(y,.655,.69)); }                       // two halves
  else if(uSty==2){ c=mix(c,uBc,stripe(az,.0,.035)*(1.-sd)); c=mix(c,uBc,sd*(stripe(o.y,.60,.622)+stripe(o.y,.65,.66))); c=mix(c,c*1.7,pow(1.-abs(n.y),3.)*.25); }                          // fine lines
  else if(uSty==3){ float g=sin(o.y*70.+sin(o.x*9.)*2.+sin(o.x*31.)*.6)*.5+.5; vec3 w=mix(uBc,uBc*.62,g*.7); float k=sd*stripe(o.y,.38,.74)*stripe(o.x,-1.75,1.5); c=mix(c,w,k); if(k>.5){ro=.4;} c=mix(c,uCc,sd*(stripe(o.y,.36,.38)+stripe(o.y,.74,.76))*stripe(o.x,-1.75,1.5)); }        // wooden sides
  else if(uSty==4){ float d=fract((o.x*1.+o.z*sign(o.z)*.0+o.y*1.)*1.9); float k=smoothstep(0.,.03,d)*(1.-smoothstep(.5,.53,d)); c=mix(c,uBc,k*max(sd*stripe(o.y,.30,.52),0.)); c=mix(c,uBc,(1.-sd)*top*stripe(o.x,1.1,1.62)*step(az,.62)*k); }    // hazard stripes
  else if(uSty==5){ float dr=.70+.09*sin(o.x*7.)+.05*sin(o.x*13.+1.)+(1.-sd)*.0; c=mix(uBc,c,1.-smoothstep(dr,dr+.012,o.y)); vec2 g=o.xz*vec2(7.,9.)+o.y*5.; vec2 id=floor(g); vec2 f=fract(g)-.5; float a=hash(id)*6.28; f=vec2(f.x*cos(a)-f.y*sin(a),f.x*sin(a)+f.y*cos(a)); float sp=step(abs(f.x),.28)*step(abs(f.y),.08)*step(dr+.04,o.y); vec3 h=hash(id+3.)<.33?uCc:hash(id+3.)<.66?vec3(.05,.32,.55):vec3(.75,.42,.04); c=mix(c,h,sp*.9); }         // icing and sprinkles
  else if(uSty==6){ float k=o.x*.55-o.y*1.2+.55; c=mix(c,uBc,smoothstep(0.,.015,k)*sd); c=mix(c,uCc,stripe(k,-.10,-.02)*sd); c=mix(c,uBc,(1.-sd)*smoothstep(0.,.012,(1.9-o.x)*.20-az+.02)*step(-.4,o.x)); }                  // an arrow
  else if(uSty==7){ vec2 g=vec2(o.x*6.,(o.y-.50)*12.); float k=mod(floor(g.x)+floor(g.y),2.); c=mix(c,mix(uBc,uCc,k),sd*stripe(o.y,.50,.6667)); c=mix(c,uCc,sd*(stripe(o.y,.485,.50)+stripe(o.y,.6667,.682))); }                 // chequers
  else if(uSty==8){ c=mix(c,uBc,sd*stripe(o.y,.50,.518)); }                 // a car from the street: one thin line and no number
  // the prize cars (bake/prizes.py): no numbers, but what the thing itself looks like
  else if(uSty==10){ float g=sin(o.y*46.+sin(o.x*5.)*2.4+sin(o.x*17.+o.z*3.)*.7)*.5+.5; c=mix(c,c*.55,g*.65); ro=.38; float a=sd*stripe(abs(o.x),-.1,1.62)*stripe(o.y,.44,.80), b=sd*stripe(abs(o.x),-.1,1.58)*stripe(o.y,.47,.77); c=mix(c,uCc,a-b); c=mix(c,uBc*(1.-g*.3),b); }   // a wooden box with an inlay
  else if(uSty==11){ float y=(o.y-.60-.10*smoothstep(-.2,-1.7,o.x))/.058; int b=int(floor(y)); vec3 r=b==0?vec3(.30,.09,.55):b==1?vec3(.03,.20,.65):b==2?vec3(.02,.42,.16):b==3?vec3(.86,.60,.03):b==4?vec3(.86,.22,.02):vec3(.66,.03,.02); if(y>=0.&&y<6.) c=mix(c,r,(1.-smoothstep(1.35,1.38,o.x))*step(.25,abs(n.z))); c=mix(c,uCc,stripe(o.x,1.52,1.60)); }   // a rainbow behind it
  else if(uSty==12){ c=mix(c,uBc,stripe(o.x,.74,.86)+stripe(o.x,.97,1.09)); }   // the two rings round a pin's neck
  else if(uSty==13){ c=mix(c,uBc,1.-smoothstep(.575,.585,o.y)); c=mix(c,uCc,stripe(o.y,.60,.622)); vec2 e=vec2(o.x+.1,o.y-1.15); float q=length(e), w=fwidth(q)+.002; if(sd>.5){ c=mix(c,uBc,smoothstep(.30-w,.30,q)*(1.-smoothstep(.36,.36+w,q))*step(-.55,sin(atan(e.y,e.x)*3.))); c=mix(c,uBc,1.-smoothstep(.10,.10+w,q)); } }   // round and round
  else if(uSty==14){ float u=abs(n.z)>.5?o.x*2.65+.5:o.z*3.5+.5, f=fract(u), w=fwidth(u)+.002; c=mix(c,uBc,smoothstep(0.,w,f)*(1.-smoothstep(.5,.5+w,f))*step(.36,o.y)); }   // striped card
  else if(uSty==15){ c=mix(c,uCc,1.-smoothstep(.640,.648,o.y)); c=mix(c,uBc,stripe(o.y,.66,.735)); vec2 q=vec2((fract((o.x+.02)*4.6)-.5)/4.6,o.y-.93); float d=length(q*vec2(1.,.78)); c=mix(c,vec3(.02,.03,.05),(1.-smoothstep(.052,.058,d))*stripe(o.x,-1.15,1.02)*step(.3,abs(n.z))); }   // an airliner
  // the four from around town (bake/prizes5.py)
  else if(uSty==16){ float a=atan(o.y-.94,o.z), f=abs(fract(a/1.0472)-.5), w=fwidth(o.x)+.004; f=min(f,abs(1.-f)); float e=abs(fract(a/1.0472+.5)-.5), cut=1.10+.42*e*e*2.; c=mix(c,c*.62,1.-smoothstep(.02,.045,e)); c=mix(c,uCc,stripe(o.x,-1.12,-1.06)+stripe(o.x,-1.0,-.97)); c=mix(c,uBc*(.86+.14*sin(o.x*60.+sin(a*3.)*4.)),smoothstep(cut-w,cut+w,o.x)); ro=o.x>cut?.7:ro; float l=smoothstep(1.80,1.815,o.x); c=mix(c,uCc,l); me=l*.35; }   // a pencil: six sides, sharpened
  else if(uSty==17){ if(n.y>.45){ vec2 q=vec2(o.x,az); float ln=floor(q.x*13.), f=fract(q.x*13.), end=.84-.30*step(.8,hash(vec2(ln,sign(o.z)))), wd=step(.16,hash(vec2(floor(q.y*32.+hash(vec2(ln,3.))*9.),ln))); float txt=stripe(f,.30,.62)*step(.15,q.y)*step(q.y,end)*wd*stripe(q.x,-1.55,1.55); if(o.z>0.&&q.x>.25){ txt=0.; vec2 p=vec2(q.x-.86,q.y-.50); float r=length(p); c=mix(c,vec3(.32,.62,.70),step(abs(p.x),.56)*step(abs(p.y),.33)); c=mix(c,vec3(.36,.52,.20),step(abs(p.x),.56)*step(abs(p.y),.33)*step(p.x,-.18+.06*sin(p.y*9.))); c=mix(c,uCc,1.-smoothstep(.15,.16,length(p*vec2(1.,.8)))); } c=mix(c,uBc,txt*.8); c*=1.-.35*exp(-az*18.); } else c=mix(c,c*.70,step(.5,fract(o.y*42.+.4*sin(o.x*3.)))); ro=.75; }   // printed pages, and their edges
  else if(uSty==18){ float s=(o.x+1.95)/3.9*9., f=fract(s); f=o.x<0.?f:1.-f; float g=sin(o.z*17.+o.x*4.+sin(o.y*9.)*1.5)*.5+.5, h=hash(floor(o.xz*34.)); c=mix(c,uBc,smoothstep(.55,1.,f)*.75+.18*g*smoothstep(.2,.6,f)); c=mix(c,uCc,(1.-smoothstep(.0,.26,f))*.65); c=mix(c,uBc,(1.-smoothstep(.46,.66,o.y))*.55); c*=.92+.14*h; ro=.36+.2*h; }   // rolled up, baked darker on the edges
  else if(uSty==19){ float a=atan(o.z*2.1,o.x)/6.2832*8.+.5, f=fract(a), k=mod(floor(a),2.), w=fwidth(o.x)*2.+.01; c=mix(c,uBc,k); c*=1.-.45*(1.-smoothstep(.0,.03,min(f,1.-f))); c=mix(c,c*.8,stripe(o.y,.872,.888)*step(.5,abs(n.x)+abs(n.z))); ro=.22; }   // a swim ring
  // the cars of the fair (bake/prizes6.py)
  else if(uSty==20){ vec2 g=vec2(o.x*5.5,o.y*5.5+o.z*2.), id=floor(g), f=fract(g)-.5; float q=length(f-(vec2(hash(id),hash(id+5.))-.5)*.5), back=smoothstep(.35,-.75,o.x)*smoothstep(1.05,1.35,o.y); c=mix(c,uBc,(1.-smoothstep(.10+.12*hash(id+2.),.26,q))*back*.8); c=mix(c,vec3(.75,.33,.30),stripe(o.x,1.60,1.80)*.5*step(1.85,o.y)); }   // a dappled horse with a pink nose
  else if(uSty==21){ float u=abs(n.z)>.45?o.x*2.78+.5:o.z*2.9+.5, f=fract(u), w=fwidth(u)+.002; c=mix(c,uBc,smoothstep(0.,w,f)*(1.-smoothstep(.5,.5+w,f))); }   // striped cart
  else if(uSty==22){ vec2 g=vec2(o.x*2.55,(abs(n.y)>.7?o.z*1.55:(o.y-.72)*1.75)); float a=g.x+g.y, b=g.x-g.y, w=fwidth(a)+.002, k=(smoothstep(-w,w,sin(a*3.14159)))*2.-1., l=(smoothstep(-w,w,sin(b*3.14159)))*2.-1.; c=mix(c,uBc,k*l*.5+.5); }   // diamonds
  else if(uSty==23){ float y=o.y-.44, fl=.17+.11*sin(o.x*4.2+.6)+.05*sin(o.x*9.1); c=mix(c,uBc,sd*(1.-smoothstep(fl,fl+.012,y))*step(.0,y)); c=mix(c,uCc,sd*(1.-smoothstep(fl-.075,fl-.063,y))*step(.0,y)); c=mix(c,uBc,(1.-sd)*top*stripe(az,.10,.17)); }   // flames that run along the sides
  // the cars of the holidays (bake/prizes7.py)
  else if(uSty==24){ if(o.y>1.47){ float u=o.x*3.4+o.y*2.6, f=fract(u), w=fwidth(u)+.002; c=mix(uBc,uCc,smoothstep(0.,w,f)*(1.-smoothstep(.5,.5+w,f))); ro=.8; } else { c=mix(c,c*.45,1.-smoothstep(.565,.575,o.y)); c=mix(c,vec3(.80,.48,.10),stripe(o.y,.72,.735)+stripe(o.y,.755,.762)); } }   // a night train and its cap
  else if(uSty==25){ if(o.y>1.57){ float a=atan(o.z,o.x+.38)*5.0929582, y=(o.y-1.80)*11., z=abs(fract(a)-.5)*2., k=step(.55,abs(y-1.1-z*.9)); c=mix(uBc,uCc,k); ro=.95; } else { vec2 g=vec2(fract(o.x*2.5)-.5,(o.y-.80)*2.5); vec2 id=floor(g*14.+.5); float r=abs(id.x)+abs(id.y), on_=max(step(abs(r-4.),.5),step(r,1.5)); on_=max(on_,step(abs(id.y),.5)*step(6.5,abs(id.x))); c=mix(c,uBc,sd*on_*step(abs(o.y-.80),.16)); c=mix(c,uBc,sd*(stripe(o.y,.625,.64)+stripe(o.y,.955,.97))); } }   // knitted
  else if(uSty==26){ float r=length(vec2(o.x+.10,o.z)); if(o.y>1.04&&r<.525){ float a=atan(o.z,o.x+.10), y=o.y-1.42-.045*sin(a*6.); c=mix(uBc,uCc,stripe(y,-.075,.075)); ro=.32; } else { float h=hash(floor(o.xz*95.)+floor(o.y*95.)*3.7), l=sin(o.x*6.+o.z*5.)*.05; c*=.80+.34*h; c=mix(c*.55,c,smoothstep(.46,.60,o.y+l)); ro=.95; } }   // sand, damp at the bottom, and a bucket with a wave
  else if(uSty==27){ if(o.y>1.37){ c=mix(uBc,uA,stripe(o.y,1.60,1.68)+stripe(o.y,1.79,1.82)); } else { c=mix(c,uBc,1.-smoothstep(.535,.543,o.y)); c=mix(c,uCc,stripe(o.y,.56,.615)); vec2 q=vec2((fract(o.x*4.2)-.5)/4.2,o.y-.79); float d=length(q); c=mix(c,vec3(.70,.42,.08),(1.-smoothstep(.044,.050,d))*stripe(o.x,-1.65,1.42)*step(.3,abs(n.z))); c=mix(c,vec3(.02,.05,.09),(1.-smoothstep(.030,.036,d))*stripe(o.x,-1.65,1.42)*step(.3,abs(n.z))); } }   // a white ship
  // a number in a circle, on both doors and the bonnet
  vec2 q=vec2(9.); if(sd>.5&&o.x<.62&&o.x>-.62) q=vec2((o.x+.02)*sign(o.z),o.y-.60)/.25; else if(top>.5&&o.x>.72) q=vec2(o.z,(o.x-1.22))/.27; else if(top>.5&&o.x<.1&&o.x>-.9&&o.y>1.) q=vec2(o.z,(o.x+.36))/.30;
  float d=length(q); if(d<1.05&&uSty<8){ float w=fwidth(d); vec4 t=texture2D(tNum,vec2(q.x*.5+.5,q.y*.5+.5)); c=mix(c,vec3(.86,.83,.76),(1.-smoothstep(1.-w,1.,d))); c=mix(c,vec3(.03),t.r*step(d,.99)); }
  return c; }
#endif
// CUT: a floor that mirrors shows nothing from below it, and an opening to another place nothing from this side of it. All other pictures do without the test
#ifdef CUT
varying float vClip; uniform vec4 uClip;
#endif
void main(){
#if defined(CUT) && defined(SKY)
 if(vClip<0.&&uClip.y>.5) discard;   // what is cut off beside us is not the sky
#elif defined(CUT)
 if(vClip<0.) discard;
#endif
#ifdef SKY
 gl_FragColor=vec4(skyAt(vP),1.); return;
#endif
 vec3 n=normalize(vN);
#if !defined(CANDLE) || !defined(SKIN)
 if(!gl_FrontFacing) n=-n;   // blades of fur beside a flame shine from both sides
#endif
 vec3 v=normalize(uEye-vP); float dist=length(uEye-vP); vec3 alb; float ro=uPbr.x, me=uPbr.y, coat=0., occ=1.; vec3 em=vec3(0.); float al=1.;
#ifdef CAR
 vec3 on=normalize(vOn); alb=vC; ro=vM.x; me=vM.y; float kd=vM.z*255.; em=vec3(0.);
 if(kd<.5){} else if(kd<1.5){ ro=.34; alb=paint(vO,on,ro,me); coat=1.;
  if(uBase.z>0.&&on.y<-.9&&vO.y<.5){ vec2 q=vec2(vO.x-uBase.x,vO.z)/uBase.yz; if(max(abs(q.x),abs(q.y))<1.){ vec2 u=q*.5+.5, e=vec2(.004,.006); float h=texture2D(tBase,u).r, hx=texture2D(tBase,u+vec2(e.x,0.)).r-texture2D(tBase,u-vec2(e.x,0.)).r, hy=texture2D(tBase,u+vec2(0.,e.y)).r-texture2D(tBase,u-vec2(0.,e.y)).r; alb=mix(vec3(.20,.205,.21),vec3(.82,.79,.72),h); me=.45; ro=mix(.42,.24,h); coat=0.; if(uSelf==0) n=normalize(n-(uCf[0]*hx+uCr[0]*hy)*.55); } } } else if(kd<2.5){ coat=1.2; alb=vec3(.012,.014,.018); ro=.08; }
 else if(kd<3.5){ float L=uEye2.z>.5?0.:uGlow.x; if(uPod.x>=0.&&vO.y>.79&&vO.y<1.05&&vO.x>1.7){ float k=vO.z*-1.; L=k<-.26?uPod.x:k<0.?uPod.y:k<.26?uPod.z:uPod.w; if(uEye2.w>.5) L*=.62; } em=vec3(1.,.86,.62)*L*2.6; if(L<.02) alb=vec3(.23,.22,.20); coat=1.; } else if(kd<4.5){ em=vec3(1.,.03,.01)*(uGlow.x*.35+uGlow.z*2.6); coat=1.; } else if(kd>5.5&&kd<6.5){ alb=vC.x>.5?uLid:uLid*.72; ro=.30; coat=1.; }
 else if(kd>6.5&&kd<7.5){ vec3 q=normalize(vO); float an=acos(clamp(dot(q,uGaze),-1.,1.)); vec3 a1=normalize(cross(uGaze,vec3(0.,1.,0.))), a2=cross(a1,uGaze); float ph=atan(dot(q,a2),dot(q,a1)); float w=fwidth(an)+.02; float core=smoothstep(uEye2.y+w,uEye2.y-w,an), rim=smoothstep(uEye2.y+.10+w,uEye2.y+.10-w,an)-core; float rib=.85+.15*cos(ph*28.)*smoothstep(uEye2.y+.1,1.1,an); float g=uEye2.x; vec3 wm=mix(vec3(1.,.55,.22),vec3(1.,.86,.62),clamp(g,0.,1.)); em=wm*g*(core*2.9+(1.-core)*(.30*rib*smoothstep(1.75,.7,an)+.05)-rim*.16); alb=mix(vec3(.20,.19,.17),vec3(.03),core); ro=.10; coat=1.; }
 else if(kd>7.5){ em=vec3(0.); }
 else { alb=mix(vec3(.75,.72,.64),vec3(.05),step(.5,fract(vO.z*14.))*step(abs(vO.y-.70),.03)*step(abs(vO.z),.17)); }
 em+=uFlash*vec3(1.,.8,.5); 
#elif defined(INST)
 alb=texture2D(tA,vU).rgb*uTint*vTint.rgb; ro=uPbr.x;
#else
 vec4 tx=texture2D(tA,vU);
 #ifdef RAW
 tx.rgb=mix(pow((tx.rgb+.055)/1.055,vec3(2.4)),tx.rgb/12.92,step(tx.rgb,vec3(.04045)));   // painted while we drive (easel.js), so the card doesn't do this by itself
 #endif
 #ifdef ALPHA
 if(tx.a<.42) discard; if(dist<6.) discard;
 #endif
 alb=tx.rgb*uTint; float rm; n=bump(n,vU,vE,rm); ro=clamp(ro*rm,.03,1.);
 #ifdef WET
 { vec2 q=vP.xz; float f=smoothstep(170.,20.,dist); vec2 w=vec2(sin(q.x*.61+uT*1.1+1.7*sin(q.y*.37-uT*.5)),sin(q.y*.67-uT*1.3+1.6*sin(q.x*.41+uT*.4)))*.030+vec2(sin(q.x*1.9-uT*2.1+2.*sin(q.y*1.1)),sin(q.y*2.1+uT*1.9+2.*sin(q.x*.9)))*.018*f; n=normalize(mix(n,normalize(vN),.72)+vec3(w.x,0.,w.y)); ro=uPbr.x; }   // a film of water over it that is never quite still
 #endif
#endif
#ifdef DUST
 if(uDustY.x>0.&&abs(vP.y-uDustY.x)<.06&&vN.y>.9){ vec2 du=(vP.xz-uDustR.xy)/uDustR.zw; if(all(greaterThan(du,vec2(0.)))&&all(lessThan(du,vec2(1.)))){ vec2 e=vec2(1.)/vec2(textureSize(tDust,0)); float m=texture2D(tDust,du).r, mx=texture2D(tDust,du+vec2(e.x,0.)).r-texture2D(tDust,du-vec2(e.x,0.)).r, my=texture2D(tDust,du+vec2(0.,e.y)).r-texture2D(tDust,du-vec2(0.,e.y)).r; float gr=hash(floor(vP.xz*46.)), g2=hash(floor(vP.xz*17.)+3.); float edge=smoothstep(0.,.06,min(min(du.x,1.-du.x)*4.4,min(du.y,1.-du.y))); m*=edge*uDustY.y; float fl=m*(.80+.20*gr); vec3 dc=vec3(.60,.585,.555)*(.86+.2*g2); alb=mix(alb,dc,clamp(fl*.74,0.,1.)); ro=mix(ro,1.,m); n=normalize(n+vec3(-mx,0.,-my)*.75*edge+vec3(gr-.5,0.,g2-.5)*.10*m); } }
#endif
 vec3 irr, dl, sl; float spk=1., cs;
#ifdef STATIC
 vec3 lm=dec(texture2D(tL,vL).rgb), lh=uHall+uFilm.g>.001?dec(texture2D(tH,vL).rgb):vec3(0.); lh*=uHall*uLift.x/(1.+max(lh.r,max(lh.g,lh.b))*uLift.y)+uFilm; vec3 fd=vP-uFire; lm*=1.+uFlick*exp(-dot(fd,fd)/1700.);
 carLight(vP,normalize(vN),n,v,ro,-1,.62,cs,dl,sl); irr=(lm+lh)*cs;
#else
 #ifdef INST
 irr=mix(vSide,vTop,smoothstep(-.6,1.,n.y)); 
 #else
 vec3 n2=n*n; irr=(n.x>0.?uAmb[0]:uAmb[1])*n2.x+(n.y>0.?uAmb[2]:uAmb[3])*n2.y+(n.z>0.?uAmb[4]:uAmb[5])*n2.z;
 #endif
 carLight(vP,normalize(vN),n,v,ro,uSelf,.5,cs,dl,sl); irr*=cs;
 #ifdef CAR
 occ=mix(smoothstep(-.1,.9,vO.y)*.6+.4,1.,uBase.w); irr*=occ;
 #endif
#endif
 float li=dot(irr,vec3(.3,.6,.1)); spk=clamp(li*5.,0.,1.); 
 float nv=max(dot(n,v),0.); vec3 f0=mix(vec3(.04),alb,me); vec3 F=f0+(max(vec3(1.-ro),f0)-f0)*pow(1.-nv,5.); vec3 rd=reflect(-v,n); vec3 ev=envAt(vP,rd,ro)*mix(.25,1.,spk);
#ifdef REFL
 if(uReflOn>.001&&abs(vP.y)<.45&&vN.y>.9){ vec2 u=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y)/uRes; u+=n.xz*vec2(.05,.09)*(1.-ro); vec4 R=textureLod(tR,u,clamp(ro*7.-.6,0.,6.))*uReflOn; ev=ev*(1.-clamp(R.a,0.,1.))+clamp(R.rgb,0.,12.); }
#endif
 float gs=1.-ro; vec3 c=alb*(1.-me)*(irr+dl)+ev*F*(.35+.65*gs)*mix(1.,occ,.5)+sl*mix(vec3(1.),alb,me);
 if(coat>0.){ float fc=.04+.96*pow(1.-nv,5.); fc*=coat; c=c*(1.-min(fc,.9))+envAt(vP,rd,.02)*fc*mix(.4,1.,spk)*1.3; }
 c+=em+alb*uEmit*(1.+uFlick*1.4);
 if(uHaze.w>0.){ float hz=1.-exp(-max(0.,dist-70.)*uHaze.w); c=mix(c,mix(uHaze.rgb,uHazeS,pow(max(0.,dot(v,uMoon)),5.)*.85),hz); }
#ifdef GLOWR
 { float q=fract(uT*.21-vU.x/11.), k=.62+1.05*exp(-q*7.); cs=carShade(vP,normalize(vN),-1,0.); float g=0.; for(int i=0;i<NL;i++){ if(i>=uNL) break; vec3 d=vP-uCp[i]; g+=uCl[i].w*exp(-dot(d,d)/90.); } c+=alb*uEmit*(k-1.+min(g,1.2)*1.1)*1.; c*=mix(.30,1.,cs); }
#endif
 if(uFog.w>0.) c=mix(c,uFog.rgb,1.-exp(-max(dist-30.,0.)*uFog.w));
#ifdef CANDLE
 if(uMist>0.) c+=mist(vP-uEye);
#endif
 #ifdef CAR
 if(uFade<.99){ if(hash(gl_FragCoord.xy)>uFade) discard; }
 #endif
 gl_FragColor=vec4(c,al); }`;
export { VS, FS };
