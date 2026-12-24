"""zoom.py OUT SCALE NAME:x0,y0,x1,y1 ...   crops with a ruler every 10 pixels. NAME from out/ if NAME starts with +, else the original"""
import sys,os
from PIL import Image,ImageDraw
W=os.path.dirname(os.path.abspath(__file__))+'/../../'
o,k,*J=sys.argv[1:];k=int(k);T=[]
for j in J:
    n,b=j.split(':');b=list(map(int,b.split(',')));p=W+('menus/out/' if n[0]=='+' else 'x/bmp/')+n.lstrip('+')+'.BMP';im=Image.open(p).convert('RGB').crop(b);w,h=im.size
    t=Image.new('RGB',(w*k+30,h*k+26),(60,60,60));t.paste(im.resize((w*k,h*k),0),(30,14));d=ImageDraw.Draw(t);d.text((2,1),n,fill=(255,255,0))
    for x in range((b[0]+9)//10*10,b[2],10): X=30+(x-b[0])*k;d.line((X,10,X,h*k+18),fill=(255,0,255) if x%50==0 else (0,255,255),width=1) if x%50==0 else d.line((X,h*k+14,X,h*k+20),fill=(0,255,255));d.text((X-8,h*k+15),str(x),fill=(255,255,255))
    for y in range((b[1]+9)//10*10,b[3],10): Y=14+(y-b[1])*k;d.line((24,Y,30,Y),fill=(0,255,255));d.text((2,Y-5),str(y),fill=(255,255,255))
    T.append(t)
rows=[];r=[];w=0
for t in T:
    if w+t.width>1900 and r: rows.append(r);r=[];w=0
    r.append(t);w+=t.width+6
rows.append(r);H=sum(max(t.height for t in r)+6 for r in rows);s=Image.new('RGB',(max(sum(t.width+6 for t in r) for r in rows),H));y=0
for r in rows:
    x=0
    for t in r: s.paste(t,(x,y));x+=t.width+6
    y+=max(t.height for t in r)+6
s.save(o);print(s.size)
