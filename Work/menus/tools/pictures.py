"""pictures.py: English versions of the small pictures. Same size, same palette. Sources: menus/x/arc (from DATA.ARC), x1/ETC. Output: menus/out.
Title words, Back/Exit buttons, the diner minigame's title board, the Godriller logo. Lettering is Aileron (CC0), drawn thicker."""
import sys,os,struct,random
H=os.path.dirname(os.path.abspath(__file__));W_=os.path.abspath(H+'/../..')
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
def words(t,h,wide=1.0,fat=0,k=8):
    """coverage 0..255; cap height h, stretched sideways by wide, strokes thickened by fat pixels"""
    f=ImageFont.load_default(100);b=f.getbbox('H',anchor='ls');f=ImageFont.load_default(100*h*k/-b[1]);p=int((fat+2)*k)
    w=int(f.getlength(t));im=Image.new('L',(w+2*p,int(h*k*1.35)+2*p),0);ImageDraw.Draw(im).text((p,h*k+p),t,font=f,fill=255,anchor='ls',stroke_width=int(fat*k))
    im=im.crop(im.getbbox());return im.resize((max(1,int(im.width*wide/k)),max(1,round(im.height/k))),Image.LANCZOS)
class Tim:
    def __init__(s,f):
        s.b=bytearray(open(f,'rb').read());m,fl=struct.unpack_from('<II',s.b);s.mode=fl&7;L,x,y,w,h=struct.unpack_from('<IHHHH',s.b,8);s.raw=struct.unpack_from('<%dH'%(w*h),s.b,20)[:16 if s.mode==0 else 256]
        s.pal=[((v&31)*8,(v>>5&31)*8,(v>>10&31)*8) for v in s.raw];p=8+L;L,x,y,w,h=struct.unpack_from('<IHHHH',s.b,p);s.o=p+12;s.w=w*(4 if s.mode==0 else 2);s.h=h;s.c={}
    def get(s,x,y):
        if s.mode: return s.b[s.o+y*s.w+x]
        v=s.b[s.o+(y*s.w+x)//2];return v>>4 if x&1 else v&15
    def put(s,x,y,i):
        if s.mode: s.b[s.o+y*s.w+x]=i
        else:
            q=s.o+(y*s.w+x)//2;s.b[q]=s.b[q]&15|i<<4 if x&1 else s.b[q]&240|i
    def near(s,c,skip=()):
        k=(tuple(int(v) for v in c),tuple(skip))
        if k not in s.c: s.c[k]=min((i for i in range(len(s.pal)) if i not in skip),key=lambda i:sum((a-b)**2 for a,b in zip(s.pal[i],k[0])))
        return s.c[k]
    def image(s): im=Image.new('RGB',(s.w,s.h));im.putdata([s.pal[s.get(x,y)] for y in range(s.h) for x in range(s.w)]);return im
def title(n,t):
    T=Tim(W_+'/menus/x/arc/'+n);bg=T.get(0,0);R=T.pal[bg];ink=[]
    for y in range(T.h):                                 # strongest lettering colour of each row
        c=max((T.pal[T.get(x,y)] for x in range(T.w)),key=lambda c:sum(abs(a-b) for a,b in zip(c,R)));ink.append(c)
    good=[y for y in range(T.h) if sum(abs(a-b) for a,b in zip(ink[y],R))>150]
    m=words(t,11,1.75,.45);assert m.width<220,(t,m.width)
    for y in range(T.h):
        for x in range(T.w): T.put(x,y,bg)
    for j in range(m.height):
        y=1+j
        if y>=T.h: continue
        c=ink[min(good,key=lambda q:abs(q-y))]
        for i in range(m.width):
            a=m.getpixel((i,j))/255
            if a>.08: T.put(36+i,y,T.near([R[k]+(c[k]-R[k])*min(1,a*1.1) for k in range(3)]))
    return T
def buttons():
    f=W_+'/menus/x/arc/S_SYSTEM.BMP';b=bytearray(open(f,'rb').read());im=Image.open(f);w,h=im.size;off=struct.unpack_from('<I',b,10)[0];px=im.load()
    p=im.getpalette();pal=[tuple(p[i*3:i*3+3]) for i in range(len(p)//3)];at=lambda x,y:off+(h-1-y)*w+x
    near=lambda c:min(range(1,len(pal)),key=lambda i:sum((x-y)**2 for x,y in zip(pal[i],c)))
    for x0,y0,t in((2,57,'Back'),(66,57,'Exit'),(2,81,'Back'),(66,81,'Exit')):
        bg=px[x0+5,y0+10];m=words(t,11,1.3,.3)
        for y in range(y0+3,y0+19):
            for x in range(x0+5,x0+55): b[at(x,y)]=bg
        ox=x0+30-m.width//2;oy=y0+5
        for j in range(m.height):
            for i in range(m.width):
                a=m.getpixel((i,j))/255
                if a>.1: b[at(ox+i,oy+j)]=near([pal[bg][k]+(248-pal[bg][k])*min(1,a*1.2) for k in range(3)])
    return bytes(b)
def wallpaper(T):
    """diner title card: the faded logo that repeats on the wall behind the girl, Japanese -> English (title screen pictures of logo.py). Only wall pixels change."""
    im=T.image();p=im.load();rd=lambda f:Image.open(W_+'/menus/'+f).convert('RGB').crop((26,22,471,130)).resize((106,42),Image.LANCZOS)
    a,b=rd('x/bmp/TITLE00.BMP').load(),rd('out/TITLE00.BMP').load();rnd=random.Random(2)
    def tile(x,y):                                       # fitted: logo 106x42 at (42,9), every 119x76, odd rows 58 to the right
        r=(y-9)//76;yy=y-9-r*76;xx=(x-42-58*(r%2))%119
        return (a[xx,yy],b[xx,yy]) if xx<106 and yy<42 else ((248,)*3,)*2
    girl=Image.new('1',(T.w,T.h));d=ImageDraw.Draw(girl)  # her headband and apron are as white as the wall
    d.polygon([(171,46),(171,27),(179,22),(187,18),(199,15),(215,13),(232,14),(243,17),(255,22),(262,34),(265,58),(250,58),(215,34),(190,40)],fill=1)
    d.polygon([(148,240),(149,184),(163,142),(166,127),(177,115),(190,117),(200,112),(230,112),(244,118),(258,117),(267,124),(266,133),(273,142),(286,200),(286,240)],fill=1)
    def wall(x,y):
        if girl.getpixel((x,y)): return False
        c=p[x,y];l=sum(c)/3;s=max(c)-min(c)
        if 25<=x<140 and 17<=y<229: return False         # the board and its frame
        return l>150 and s<75 if not dark(x,y) else 70<l<175 and s<40
    def dark(x,y): return x>=262 and y>=64               # the girl's shadow on the wall
    seen=set();st=[(2,2),(2,75),(2,140),(150,75),(160,120),(318,2),(318,100),(318,150),(318,200),(2,232),(230,2),(145,60),(150,150)]
    while st:
        q=st.pop()
        if q in seen or not(0<=q[0]<T.w and 0<=q[1]<T.h) or not wall(*q): continue
        seen.add(q);x,y=q;st+=[(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
    far=lambda c:sum(248-v for v in c);clean={q for q in seen if far(tile(*q)[0])<12};out={}
    for x,y in seen:
        A,B=tile(x,y)
        if max(far(A),far(B))<12: continue
        near=[p[i,j] for r in (3,6,10) for j in range(y-r,y+r+1) for i in range(x-r,x+r+1) if (i,j) in clean and dark(i,j)==dark(x,y)][:60]
        if len(near)<4: continue
        md=sorted(map(sum,near))[len(near)//2];n=rnd.choice([c for c in near if abs(sum(c)-md)<36]);out[x,y]=[n[k]-(248-B[k])*.42*(n[k]/245) for k in range(3)]
    for (x,y),c in out.items(): T.put(x,y,T.near(c))
    return len(seen),len(out)
def board():
    T=Tim(W_+'/x1/ETC/HAIZEN.TIM');wallpaper(T);random.seed(1);x0,x1,y0,y1=34,130,30,206
    old=[[T.get(x,y) for x in range(T.w)] for y in range(T.h)]
    green=lambda i:(lambda c:c[1]>c[0]+20 and c[1]>=c[2] and 60<c[1]<170)(T.pal[i])
    hit=Image.new('L',(T.w,T.h),0)
    for y in range(y0,y1):
        for x in range(x0,x1):
            if not green(old[y][x]) and not(x>108 and y>186): hit.putpixel((x,y),255)
    # keep the frame: only what lies well inside the board counts as lettering
    inner=Image.new('L',(T.w,T.h),0);ImageDraw.Draw(inner).rectangle((42,38,122,200),fill=255);hit=ImageChops.multiply(hit,inner).filter(ImageFilter.MaxFilter(5))
    clean=[(x,y) for y in range(40,200) for x in range(42,122) if not hit.getpixel((x,y)) and not(x>108 and y>186)]
    row={}
    for x,y in clean: row.setdefault(y,[]).append(old[y][x])
    allc=[old[y][x] for x,y in clean]
    for y in range(T.h):
        for x in range(T.w):
            if hit.getpixel((x,y)): T.put(x,y,random.choice(row.get(y) or allc))
    y=62
    for t in('Serving','Mini','Game'):
        m=words(t,17,1.0,.7)
        if m.width>80: m=m.resize((80,m.height),Image.LANCZOS)
        ox=82-m.width//2
        for dx,dy,c in((2,2,(16,40,32)),(0,0,(248,248,248))):
            for j in range(m.height):
                for i in range(m.width):
                    a=m.getpixel((i,j))/255
                    if a>.15: g=T.pal[T.get(ox+i+dx,y+j+dy)];T.put(ox+i+dx,y+j+dy,T.near([g[k]+(c[k]-g[k])*a for k in range(3)]))
        y+=42
    return T
def logo():
    """GODRILLER over the old lettering; the drill at the right end is kept"""
    T=Tim(W_+'/x1/ETC/TAITLE.TIM');clear=T.get(0,0);S=4
    drill={(x,y):T.get(x,y) for y in range(40,T.h) for x in range(178,T.w) if T.get(x,y)!=clear and (x-176)*0.0+y>=52}
    for y in range(T.h):
        for x in range(T.w): T.put(x,y,clear)
    def line(t,h,wide): return words(t,h*S,wide,2.2*S/2,k=2)
    lay=Image.new('L',(T.w*S,T.h*S),0)
    def slant(m,s=.22):
        e=int(m.height*s);o=Image.new('L',(m.width+e,m.height),0);o.paste(m,(0,0));return o.transform(o.size,Image.AFFINE,(1,s,-e,0,1,0),Image.BICUBIC)
    a=slant(line('GOD',30,1.0));b=slant(line('RILLER',34,1.12))
    lay.paste(a,(26*S,5*S));q=Image.new('L',lay.size,0);q.paste(b,(8*S,43*S));lay=ImageChops.lighter(lay,q)
    grow=lambda im,n:im.filter(ImageFilter.MaxFilter(2*n+1))
    small=lambda im:im.resize((T.w,T.h),Image.LANCZOS)
    face=small(lay);navy=small(grow(lay,int(1.5*S)));yel=small(grow(lay,int(3*S)));sh=ImageChops.offset(yel,3,3)
    for y in range(T.h):
        for x in range(T.w):
            f,n,l,s=(m.getpixel((x,y))/255 for m in(face,navy,yel,sh))
            if max(l,s)<.45: continue
            c=(150,150,158)
            if l>=.45: c=(248,216,24)
            if n>=.4: g=(16,24,88);c=tuple(c[k]+(g[k]-c[k])*min(1,n*1.2) for k in range(3))
            if f>.1: v=((y-4)%40)/40;g=(24+30*v,72+110*v,200+48*v);c=tuple(c[k]+(g[k]-c[k])*f for k in range(3))
            T.put(x,y,T.near(c,(clear,)+tuple(i for i,v in enumerate(T.raw) if v==0)))
    for x,y in drill: T.put(x,y,drill[x,y])
    return T
if __name__=='__main__':
    O=W_+'/menus/out/';R=[]
    for n,t in(('HAJIME.TIM','New Game'),('TUDUKI.TIM','Continue'),('OPTION.TIM','Options'),('OMAKE.TIM','Extras')): R.append((n,title(n,t)))
    R+=[('HAIZEN.TIM',board()),('TAITLE.TIM',logo())]
    for n,T in R: open(O+n,'wb').write(T.b)
    s=buttons();open(O+'S_SYSTEM.BMP','wb').write(s)
    W=Image.new('RGB',(1100,560),(90,0,90));y=0
    for n,T in R[:4]: W.paste(T.image().resize((512,32),0),(0,y));y+=36
    W.paste(R[4][1].image(),(0,160));W.paste(R[5][1].image().resize((528,176),0),(540,0));W.paste(Image.open(O+'S_SYSTEM.BMP').convert('RGB').resize((512,256),0),(540,200));W.save(sys.argv[1])
