"""thirdline.py: list third lines of a page so wide that the button icon (last ~16 px of 448) covers their end"""
import sys,os,struct,glob
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);R=H+'/../..'
from makefont import glyphs
G=glyphs();LIM=int(sys.argv[1]) if len(sys.argv)>1 else 432
rows=[l.rstrip('\n').split('\t') for l in open(R+'/translations/script_en.tsv',encoding='utf8')][1:]
def width(t): 
    n=t.count('主人公')*78;t=t.replace('主人公','').replace('%e','健'*6);return n+sum(G[c][0] if ord(c)<128 else 16 for c in t)
P={os.path.basename(p):p for p in glob.glob(H+'/../x1/BIN*/*.BIN')};D={}
for f,o,k,e,j in rows: D.setdefault(f,{})[int(o,16)]=(k,e)
n=0
for f in sorted(D):
    b=open(P[f],'rb').read();w=struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4]);r=0;num=0;order={o:i for i,o in enumerate(D[f])}
    for i,x in enumerate(w):
        if x>>26==3 and (0x80000000|(x&0x3ffffff)<<2)==0x8002dffc: r=0
        if i*4 in D[f]:
            k,e=D[f][i*4];r=r%3+1
            if r==3 and k=='line' and width(e)>LIM: n+=1;print(f,order[i*4]+1,width(e),e)
print(n,'lines')
