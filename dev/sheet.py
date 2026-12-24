import sys; from PIL import Image
o,w,h,cols,*f=sys.argv[1:]; w,h,cols=int(w),int(h),int(cols); n=len(f); s=Image.new('RGB',(w*cols,h*((n+cols-1)//cols)))
for i,p in enumerate(f): s.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),(i%cols*w,i//cols*h))
s.save(o,quality=88)
