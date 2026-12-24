"""signsheet.py OUT [NAME...]   the finished sign pictures side by side"""
import sys
sys.path.insert(0,'menus/tools')
from signjobs import JOBS
from PIL import Image,ImageDraw
o,*n=sys.argv[1:];n=n or list(JOBS);C=3;s=Image.new('RGB',(1920,490*-(-len(n)//C)))
for i,k in enumerate(n):
    m=Image.open('menus/out/%s.BMP'%k).convert('RGB').resize((636,470),Image.LANCZOS);x,y=i%C*640,i//C*490;s.paste(m,(x,y+18));ImageDraw.Draw(s).text((x+4,y+3),k,fill=(255,255,0))
s.save(o)
