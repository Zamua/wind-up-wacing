# python3 dev/hear.py a.wav ...: loudness per second, clipping, and where the energy lies; draws a spectrogram next to each file
import sys,wave,numpy as np
from PIL import Image
for f in sys.argv[1:]:
    w=wave.open(f); r=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    print(f,round(len(a)/r,1),'s peak',round(float(np.abs(a).max()),2),'clipped',int((np.abs(a)>.999).sum())); print(' dB per s',[round(20*np.log10(np.sqrt((a[i:i+r]**2).mean())+1e-6)) for i in range(0,len(a)-r,r)])
    n=2048; h=512; S=np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(a,n)[::h]*np.hanning(n),axis=1)); fr=np.fft.rfftfreq(n,1/r); e=(S**2).mean(0); T=e.sum(); print(' share %',{f'{lo}-{hi}':round(100*float(e[(fr>=lo)&(fr<hi)].sum()/T),1) for lo,hi in((0,60),(60,200),(200,600),(600,2000),(2000,6000),(6000,20000))})
    q=np.geomspace(40,16000,260); k=np.clip(np.searchsorted(fr,q),0,len(fr)-1); I=20*np.log10(S[:,k]+1e-4).T[::-1]; I=np.clip((I+30)/70,0,1)*255; Image.fromarray(I.astype(np.uint8)).resize((1000,260)).save(f[:-4]+'.png')
