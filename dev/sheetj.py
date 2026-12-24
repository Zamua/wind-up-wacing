import sys,os
from PIL import Image
# sheetj.py out cols w files...
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=[f for f in sys.argv[4:] if os.path.exists(f)]
I=[Image.open(f).convert('RGB') for f in F];h=max(round(i.height*w/i.width) for i in I);im=Image.new('RGB',(c*w,h*((len(I)+c-1)//c)))
for k,i in enumerate(I): im.paste(i.resize((w,round(i.height*w/i.width))),((k%c)*w,(k//c)*h))
im.save(o,quality=88)
