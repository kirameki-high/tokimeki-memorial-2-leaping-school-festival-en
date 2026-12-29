"""stamp.py: put the version from translations/VERSION on the title screen picture (TITLE00.BMP), level with the copyright line. build_menus.py calls it on every build."""
import os,struct,io
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__))
def version(): return 'v'+open(H+'/../../../translations/VERSION').read().strip()
def stamp(b,t=None,right=486,base=219):
    """8-bit BMP in, same size out; only the pixels under the number change"""
    t=t or version();o,=struct.unpack_from('<I',b,10);w,h=struct.unpack_from('<ii',b,18);assert struct.unpack_from('<H',b,28)[0]==8 and h>0
    im=Image.open(io.BytesIO(b));p=im.getpalette();rgb=[tuple(p[i*3:i*3+3]) for i in range(len(p)//3)];q=im.load();s=(w+3)&~3;b=bytearray(b)
    k=8;f=ImageFont.load_default(9*k);m=Image.new('L',(int(f.getlength(t))+k,12*k),0);ImageDraw.Draw(m).text((0,9*k),t,font=f,fill=255,anchor='ls')
    m=m.resize((round(m.width*1.2/k),12),Image.LANCZOS);x0=right-m.width;y0=base-9
    for y in range(12):
        for x in range(m.width):
            a=min(1,m.getpixel((x,y))/255*1.3)
            if a>.1:
                g=rgb[q[x0+x,y0+y]];c=[g[i]*(1-a)+30*a for i in range(3)]
                b[o+(h-1-y0-y)*s+x0+x]=min(range(len(rgb)),key=lambda i:sum((u-v)**2 for u,v in zip(rgb[i],c)))
    return bytes(b)
