import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+'/*.png')); c=int(sys.argv[3]); a=Image.open(fs[0]); w,h=a.size; r=-(-len(fs)//c); s=Image.new('RGB',(w*c,h*r),(200,204,200))
for i,f in enumerate(fs):
    m=Image.open(f).convert('RGBA'); s.paste(m,(i%c*w,i//c*h),m)
s.save(sys.argv[2],quality=88)
