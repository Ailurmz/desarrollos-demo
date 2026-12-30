"""PNG de Blender -> WebP de la demo. uso: python optimizar.py carpeta_render carpeta_fijas"""
import sys,os,glob,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R,F=sys.argv[1:3]; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','docs','assets')
def limpiar(im,lx=.12):
    """Funde la sombra del piso contra los bordes para que no se vea el rectangulo del render."""
    a=np.array(im.convert('RGBA')).astype(float); h,w=a.shape[:2]; y=np.minimum(np.arange(h),np.arange(h)[::-1])/(h*.12); x=np.minimum(np.arange(w),np.arange(w)[::-1])/(w*lx)
    m=np.clip(y,0,1)[:,None]*(np.clip(x,0,1)[None,:]); m=m*m*(3-2*m); s=np.clip((46-a[...,:3].max(-1))/30,0,1)*(a[...,3]<200); a[...,3]*=1-s*(1-m); a[...,3][a[...,3]<3]=0; return Image.fromarray(a.astype('uint8'))
def cuadro(f):
    t=f.split(os.sep)[-2]; o=f'{D}/secuencia/{t}/{os.path.basename(f)[:3]}.webp'; os.makedirs(os.path.dirname(o),exist_ok=True); limpiar(Image.open(f),.3 if t=='m' else .16).save(o,quality=80,alpha_quality=85,method=5)
def fija(f):
    n=os.path.basename(f)[:-4]; im=Image.open(f)
    if n[0]=='d' and n[1].isdigit(): limpiar(im).save(f'{D}/img/{n}.webp',quality=84,method=5)
    else:
        im=im.convert('RGB'); im.save(f'{D}/img/{n}.webp',quality=82,method=6); im.resize((800,round(800*im.height/im.width)),Image.LANCZOS).save(f'{D}/img/{n}-800.webp',quality=80,method=6)
        if n=='bosques': im.crop((0,158,1400,893)).resize((1200,630),Image.LANCZOS).save(f'{D}/img/og.jpg',quality=84)
with ThreadPoolExecutor(3) as p: list(p.map(cuadro,glob.glob(R+'/[dm]/*.png'))); list(p.map(fija,glob.glob(F+'/*.png')))
for i,n in enumerate((0,31,69,95)):
    q=f'{R}/d/{n:03d}.png'
    if os.path.exists(q): limpiar(Image.open(q)).save(f'{D}/img/etapa-{i}.webp',quality=80,method=5)
