# denoise an HDR float image (h,w,3) with the library that ships inside bpy
import ctypes as C, numpy as np, bpy, os, glob, sys
import sysconfig; p=os.path.join(sysconfig.get_path('purelib'),'bpy','lib'); L=None
def lib():
    global L
    if L: return L
    L=C.CDLL(p+('/libOpenImageDenoise.dylib' if sys.platform=='darwin' else '/libOpenImageDenoise.so.2'),mode=C.RTLD_GLOBAL)
    for f,r,a in(('oidnNewDevice',C.c_void_p,[C.c_int]),('oidnCommitDevice',None,[C.c_void_p]),('oidnNewFilter',C.c_void_p,[C.c_void_p,C.c_char_p]),('oidnNewBuffer',C.c_void_p,[C.c_void_p,C.c_size_t]),('oidnGetBufferData',C.c_void_p,[C.c_void_p]),('oidnSetFilterImage',None,[C.c_void_p,C.c_char_p,C.c_void_p,C.c_int,C.c_size_t,C.c_size_t,C.c_size_t,C.c_size_t,C.c_size_t]),('oidnSetFilterBool',None,[C.c_void_p,C.c_char_p,C.c_bool]),('oidnCommitFilter',None,[C.c_void_p]),('oidnExecuteFilter',None,[C.c_void_p]),('oidnGetDeviceError',C.c_int,[C.c_void_p,C.POINTER(C.c_char_p)])):
        g=getattr(L,f); g.restype=r; g.argtypes=a
    return L
def denoise(img,kind=b'RT'):
    l=lib(); h,w=img.shape[:2]; d=l.oidnNewDevice(1); l.oidnCommitDevice(d); f=l.oidnNewFilter(d,kind); n=h*w*12; a=l.oidnNewBuffer(d,n); b=l.oidnNewBuffer(d,n); src=np.ascontiguousarray(img,dtype=np.float32); C.memmove(l.oidnGetBufferData(a),src.ctypes.data,n)
    l.oidnSetFilterImage(f,b'color',a,3,w,h,0,0,0); l.oidnSetFilterImage(f,b'output',b,3,w,h,0,0,0)
    if kind==b'RT': l.oidnSetFilterBool(f,b'hdr',True)
    l.oidnCommitFilter(f); l.oidnExecuteFilter(f); e=C.c_char_p(); c=l.oidnGetDeviceError(d,C.byref(e))
    if c: print('OIDN',c,e.value)
    o=np.empty_like(src); C.memmove(o.ctypes.data,l.oidnGetBufferData(b),n); return o
if __name__=='__main__':
    r=np.random.RandomState(1); x=np.ones((512,512,3),np.float32)*np.linspace(0,1,512)[None,:,None]; y=x*r.exponential(1,x.shape).astype(np.float32); z=denoise(y); print('in',np.abs(y-x).mean(),'out',np.abs(z-x).mean())
