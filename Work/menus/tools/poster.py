"""poster.py: Mei's hand-drawn sign (E_ST099.TML) in English. The writing is replaced with pieces of the picture's own paper, then new letters are drawn. Same size, same palette. Writes menus/out/E_ST099.TML"""
import os,sys,random
H=os.path.dirname(os.path.abspath(__file__));W=H+'/../..';sys.path.insert(0,H)
import tmlr
from PIL import Image,ImageDraw,ImageFont,ImageFilter
b=bytearray(open(W+'/x/tml/E_ST099.TML','rb').read());pal,P,L=tmlr.parse(b);rgb=[tmlr.col(v)[:3] for v in pal]
SP=L[0][2];pos={}                                   # screen pixel -> file offset
for fl,pg,u,v,w,h,x,y,z,_ in SP:
    o,pw,ph=P[pg]
    for j in range(h):
        for i in range(w): pos[x+i,y+j]=o+(v+j)*pw+u+i
im=Image.new('RGB',(512,240))
for (x,y),o in pos.items():
    if y<240 and x<512: im.putpixel((x,y),rgb[b[o]])
org=im.copy();px=im.load();op=org.load();random.seed(1)
lum=lambda c:(c[0]*3+c[1]*6+c[2])/10
blue=lambda c:c[2]>c[0]+12 and c[2]>=c[1] and lum(c)>140
pink=lambda c:c[0]>c[1]+25 and c[0]>c[2]+10 and lum(c)>130
# areas with writing (polygons in 512x240 pixels), the paper under it, and the darkness limit
A=[('blue',[(14,8),(300,8),(300,24),(283,26),(281,38),(268,44),(272,68),(252,76),(258,92),(272,100),(276,112),(262,126),(222,134),(222,118),(180,116),(150,113),(14,120)]),
   ('blue',[(316,8),(470,8),(470,46),(404,46),(396,36),(372,42),(364,40),(350,38),(334,34),(316,30)]),
   ('blue',[(446,38),(494,38),(494,170),(474,170),(470,164),(464,146),(462,130),(446,112),(444,80),(446,60)]),
   ('blue',[(24,128),(62,128),(62,136),(52,150),(50,172),(54,196),(60,199),(60,199),(24,199)]),
   ('blue!',[(220,108),(268,108),(268,119),(256,125),(234,137),(220,140)]),('blue!',[(270,41),(281,41),(281,47),(270,47)]),('blue!',[(279,24),(291,24),(291,30),(279,30)]),('blue!',[(36,114),(46,114),(46,124),(36,124)]),
   ('pink',[(236,154),(262,154),(312,164),(318,184),(286,186),(284,184),(236,184)]),
   ('pink',[(288,186),(340,186),(340,234),(282,234),(282,212)]),
   ('bubble',[(230,190),(280,190),(284,198),(276,205),(232,205),(228,198)])]
clean={k:[] for k in('blue','pink')}
for y in range(0,232,2):
    for x in range(0,504,2):
        for k,f,box in(('blue',blue,(0,0,512,196)),('pink',pink,(222,150,362,240))):
            if box[0]<=x<box[2]-8 and box[1]<=y<box[3]-8 and all(f(op[x+i,y+j]) for j in range(8) for i in range(8)): clean[k].append((x,y))
print({k:len(v) for k,v in clean.items()})
for kind,poly in A:
    every=kind[-1]=='!';kind=kind.strip('!')          # '!' = replace the whole area
    m=Image.new('L',(512,240));ImageDraw.Draw(m).polygon(poly,fill=255);mp=m.load()
    d=Image.new('L',(512,240));dp=d.load()
    good=blue if kind=='blue' else pink
    for y in range(240):
        for x in range(512):
            if mp[x,y] and (every or kind=='bubble' and lum(op[x,y])<200 or kind!='bubble' and not good(op[x,y]) and lum(op[x,y])<(175 if kind=='blue' else 165)): dp[x,y]=255
    d=d.filter(ImageFilter.MaxFilter(5));dp=d.load()
    for by in range(0,240,8):
        for bx in range(0,512,8):
            if kind!='bubble':
                near=[c for c in clean[kind] if abs(c[0]-bx)<120 and abs(c[1]-by)<70] or clean[kind];cx,cy=random.choice(near)
            for j in range(8):
                for i in range(8):
                    x,y=bx+i,by+j
                    if mp[x,y] and dp[x,y]: px[x,y]=(248,232,232) if kind=='bubble' else op[cx+i,cy+j]
MF='/System/Library/Fonts/MarkerFelt.ttc';BH='/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf'
def put(s,size,cx,cy,ang=0,font=MF,idx=1,col=(16,8,8),room=None):
    """draw at 4x in square pixels, then squash to the game's 512x240 on a 4:3 screen (1.6 wide)"""
    f=ImageFont.truetype(font,size*4,index=idx);l,t,r,bt=f.getbbox(s);T=Image.new('L',(r-l+40,bt-t+40));ImageDraw.Draw(T).text((20-l,20-t),s,255,f)
    if ang: T=T.rotate(ang,expand=True,resample=Image.BICUBIC)
    w,h=round(T.width/4*1.6),round(T.height/4)
    if room and w>room: w=room
    T=T.resize((w,h),Image.LANCZOS);im.paste(Image.new('RGB',(w,h),col),(round(cx-w/2),round(cy-h/2)),T)
put('NO DOGS OR',31,140,28,3,room=240);put('MOUNTAIN',31,136,60,-2,room=225);put('MONKEYS!!',32,142,93,3,room=235)
put('Magnificent Mei',17,470,98,-90,BH,0,(40,30,60))
for i,c in enumerate('Grrrr'): put(c,17,40+(i%2)*3,136+i*14,0,BH,0,(40,30,60))
put('The',16,248,165,-8,BH,0);put('gap',18,298,175,-8,BH,0);put('HUGE',12,256,198,0,BH,0,room=44)
put('between',15,325,198,0,BH,0,room=66);put('me & the rabble',16,296,222,0,BH,0,room=128)
n=0;cache={}
for y in range(240):
    for x in range(512):
        c=im.getpixel((x,y))
        if c==op[x,y]: continue
        if c not in cache: cache[c]=min((i for i in range(256) if pal[i]),key=lambda i:sum((a-q)**2 for a,q in zip(rgb[i],c)))
        b[pos[x,y]]=cache[c];n+=1
open(W+'/menus/out/E_ST099.TML','wb').write(b);print('pixels changed',n)
if len(sys.argv)>1: tmlr.render(bytes(b),['base']).convert('RGB').resize((1280,960),Image.LANCZOS).save(sys.argv[1])
# the album's own copies: L_ST099.BMP (same size) and S_ST099.BMP (160x75)
for nm in('L_ST099','S_ST099'):
    a=bytearray(open(W+'/x/bmp/%s.BMP'%nm,'rb').read());I=Image.open(W+'/x/bmp/%s.BMP'%nm);w,h=I.size;q=I.getpalette();old=I.convert('RGB')
    use=sorted(set(I.tobytes()));st=(w+3)//4*4;off=int.from_bytes(a[10:14],'little');new=im if w==512 else im.resize((w,h),Image.LANCZOS);was=org if w==512 else org.resize((w,h),Image.LANCZOS);ch={};n=0
    for y in range(h):
        for x in range(w):
            c=new.getpixel((x,y));d=was.getpixel((x,y))
            if sum(abs(s-t) for s,t in zip(c,d))<(1 if w==512 else 24): continue
            if c not in ch: ch[c]=min(use,key=lambda i:sum((s-t)**2 for s,t in zip(q[i*3:i*3+3],c)))
            a[off+(h-1-y)*st+x]=ch[c];n+=1
    open(W+'/menus/out/%s.BMP'%nm,'wb').write(a);print(nm,'pixels changed',n)
