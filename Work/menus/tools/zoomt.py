"""zoomt.py OUT SCALE [+]NAME:x0,y0,x1,y1 ...   like zoom.py, for the base layer of a TML (+ = the finished one in menus/out)"""
import sys
sys.path.insert(0,'menus/tools')
from tmlr import render
from PIL import Image,ImageDraw
o,k,*J=sys.argv[1:];k=int(k);I=[]
for j in J:
    n,b=j.split(':');b=tuple(map(int,b.split(',')));p=('menus/out/' if n[0]=='+' else 'x/tml/')+n.lstrip('+')+'.TML'
    m=render(open(p,'rb').read(),['base']).convert('RGB').crop(b);m=m.resize((m.width*k,m.height*k),0);c=Image.new('RGB',(m.width+34,m.height+26),(60,60,60));c.paste(m,(30,12));d=ImageDraw.Draw(c);d.text((2,0),n,fill=(255,255,0))
    for x in range(-(-b[0]//10)*10,b[2],10): d.text((30+(x-b[0])*k-6,m.height+13),str(x),fill=(255,255,255));d.line([(30+(x-b[0])*k,m.height+6),(30+(x-b[0])*k,m.height+12)],fill=(0,255,255))
    for y in range(-(-b[1]//10)*10,b[3],10): d.text((2,12+(y-b[1])*k-5),str(y),fill=(255,255,255))
    I.append(c)
W=Image.new('RGB',(sum(i.width for i in I),max(i.height for i in I)));x=0
for i in I: W.paste(i,(x,0));x+=i.width
W.save(o)
