"""evsheet.py OUTDIR   contact sheets of the event pictures (biggest layer of each E_*.TML), 12 a sheet"""
import sys,glob,os
sys.path.insert(0,'menus/tools')
from tmlr import parse,render
from PIL import Image,ImageDraw
f=sorted(glob.glob('x/tml/E_*.TML'));O=sys.argv[1]
for k in range(0,len(f),12):
    s=Image.new('RGB',(1920,4*380),(60,60,60))
    for i,n in enumerate(f[k:k+12]):
        b=open(n,'rb').read()
        try:
            L=parse(b)[2];big=max(L,key=lambda l:sum(q[4]*q[5] for q in l[2]));m=render(b,[big[0]]).convert('RGB').resize((636,360),Image.LANCZOS)
        except Exception as e: print(n,repr(e));continue
        x,y=i%3*640,i//3*380;s.paste(m,(x,y+16));ImageDraw.Draw(s).text((x+3,y+2),os.path.basename(n)+' '+big[0]+' of %d'%len(L),fill=(255,255,0))
    s.save(O+'/e%02d.png'%(k//12))
print(len(f))
