"""thumbs.py   album thumbnails (S_*.BMP, 160x75) of the pictures signs.py changed. Run in Work/menus after signs.py.
Also NOWPRINTING.BMP: the faded logo, from the title screen pictures that logo.py uses and makes."""
import glob,os,sys
from PIL import Image,ImageChops,ImageStat
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from signjobs import JOBS
from signs import requant
rd=lambda f:Image.open(f).convert('RGB')
def save(n,new):
    f='x/bmp/%s.BMP'%n;b=bytearray(open(f,'rb').read());z=len(b);requant(b,Image.open(f),new);assert len(b)==z;open('out/%s.BMP'%n,'wb').write(b)
def blend(old,a,b,t=10):      # old picture + (b - a) where the big pictures differ
    d=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>t else 0);o=old.copy();o.paste(b,(0,0),d);return o
for n in [k for k in JOBS if k.startswith('L_')]:
    s='S_'+n[2:]
    if not os.path.isfile('x/bmp/%s.BMP'%s): print('no',s);continue
    old=rd('x/bmp/%s.BMP'%s);a=rd('x/bmp/%s.BMP'%n).resize(old.size,Image.LANCZOS);b=rd('out/%s.BMP'%n).resize(old.size,Image.LANCZOS)
    e=ImageStat.Stat(ImageChops.difference(old,a)).mean
    print(s,'thumbnail differs from the scaled picture by',[round(v,1) for v in e]);save(s,blend(old,a,b))
p=rd('x/bmp/NOWPRINTING.BMP');t=rd('x/bmp/TITLE00.BMP').crop((20,15,480,132));u=rd('out/TITLE00.BMP').crop((20,15,480,132))
g=lambda i:ImageChops.invert(i.convert('L')).point(lambda v:255 if v>16 else 0)
P=g(p).crop((6,6,152,68)).getbbox();T=g(t).getbbox();P=tuple(v+6 for v in P);w,h=P[2]-P[0],P[3]-P[1]
print('faded logo at',P,'title logo',T)
A=t.crop(T).resize((w,h),Image.LANCZOS);B=u.crop(T).resize((w,h),Image.LANCZOS);o=p.crop(P)
f=min((sum(ImageStat.Stat(ImageChops.difference(Image.blend(Image.new('RGB',A.size,p.getpixel(P[:2])),A,k/40),o)).sum),k/40) for k in range(41))[1];print('strength',f)
bg=Image.new('RGB',A.size,p.getpixel(P[:2]));q=p.copy();q.paste(blend(o,Image.blend(bg,A,f),Image.blend(bg,B,f),3),P[:2]);save('NOWPRINTING',q)
