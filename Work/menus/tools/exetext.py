"""exetext.py: put Work/menus/exe_en.tsv into MAIN.EXE. patch(exe) -> (bytes, ok), same size. Run after Work/tools/textpatch.py.
Strings are packed into the space of the Japanese ones at 80028a74-80029a93 and every reference is rewritten; mode p strings stay where they were. (From DSV.)"""
import struct,sys,os
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../../..');sys.path[:0]=[H,R+'/Work/tools']
from makefont import glyphs
B=0x80028000;GP=0x80071f10;CODE=0x8002b400;CEND=0x8006b400;POOL=0x80029a94;DISC=(0x80028b4c,0x80028bb4);DATE=0x80028c64;G=glyphs()
def width(t): return sum(G[c][0] if c in G else 16 for c in t)
def rows(orig):
    out=[]
    for l in open(R+'/Work/menus/exe_en.tsv',encoding='utf8').read().split('\n'):
        if l and l[0]!='#': a,m,t=l.split('\t');a=int(a,16);out.append((a,m,t,orig[a-B:orig.index(b'\0',a-B)]))
    return out
def refs(b,targets):
    n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);T={a:[] for a in targets};hi={}
    for i,x in enumerate(w):
        if x in T: T[x].append(('ptr',i*4))
        if i*4>=CEND-B: continue
        o,s,t=x>>26,x>>21&31,x>>16&31
        if i>1 and w[i-2]>>26==3:                       # a call has returned: only s registers survive
            for r in [*range(1,16),24,25]: hi.pop(r,None)
        if o==15: hi[t]=(i,(x&0xffff)<<16)
        elif o==0: hi.pop(x>>11&31,None)
        elif 8<=o<40 and o!=9: hi.pop(t,None)
        elif o==9:
            im=((x&0xffff)^0x8000)-0x8000
            for base,k in ((hi[s][1] if s in hi and i-hi[s][0]<200 else None,'lo'),(GP if s==28 else None,'gp')):
                if base and base+im in T: T[base+im].append((k,i*4))
            if s!=t or s in hi: hi.pop(t,None)
    return T
def patch(exe):
    exe=bytearray(exe);b=bytearray(exe[0x800:]);src=open(R+'/Work/x1/MAIN.EXE','rb').read()[0x800:]
    L=rows(src);T=refs(src,[r[0] for r in L]);bad=[];free=[];todo=[]
    for a,m,t,jp in L:
        assert b[a-B:a-B+len(jp)+1]==jp+b'\0',hex(a)
        o=a-B;e=o+len(jp);end=(e//4+1)*4;c=t;disc=DISC[0]<=a<=DISC[1]
        assert not any(src[e:end]),hex(a)
        if m=='m':
            while len(c)%2 or len(c)*8<width(c)+4: c+=' '
        if m in('n','np') and '%' not in t and a!=DATE and len(jp)>2 and jp[:2]!=b'\x82\x81' and width(t)>len(jp)*8 and not(0x80028f00<a<0x80029100): bad.append((hex(a),t,width(t),len(jp)*8))
        if (m=='n' and a>=0x800293d8 or disc and 'f' not in m) and '%' not in t:       # box width = string length: leave room for the text and the card icon
            while len(c.encode('cp932'))*8<width(t)+(24 if t[0]=='　' else 8): c+=' '
        if a in (0x800292e4,0x80029304,0x80029324): c+=' '*(len(jp)-len(c.encode('cp932')))   # volume lines: as long as the original, they keep the Options box wide when a plain controller hides the vibration line (from DSV)
        d=c.encode('cp932')+b'\0';b[o:end]=bytes(end-o)
        if 'p' in m or a>=POOL and len(d)<=end-o or not T[a]:
            if not T[a] : print('no reference found, kept in place',hex(a),t)
            if len(d)>end-o: bad.append((hex(a),t,'does not fit its slot',len(d),end-o));continue
            b[o:o+len(d)]=d
        else:
            if a<POOL: free.append([o,end-o])
            todo.append((a,d))
    free.sort();F=[]
    for s,l in free:
        if F and sum(F[-1])==s: F[-1][1]+=l
        else: F.append([s,l])
    for a,d in sorted(todo,key=lambda x:(-len(x[1]),x[1],x[0])):
        g=min((x for x in F if x[1]>=len(d)),key=lambda x:x[1],default=None);assert g,(hex(a),d)
        n=g[0];b[n:n+len(d)]=d;k=(len(d)+3)//4*4;g[0]+=k;g[1]-=k
        for kind,o in T[a]:
            if kind=='ptr': struct.pack_into('<I',b,o,B+n)
            else:
                assert kind=='lo' and (a+0x8000)>>16==(B+n+0x8000)>>16,(kind,hex(a))      # same high half
                struct.pack_into('<H',b,o,(B+n)&0xffff)
    print(len(todo),'strings placed,',sum(x[1] for x in F),'bytes of old text space left')
    for i,c in enumerate('ＳＭＴＷＴＦＳ'):                              # weekday letter in save slots
        p=struct.unpack_from('<I',src,0x8006d38c-B+4*i)[0]-B;b[p:p+4]=c.encode('cp932')+bytes(2)
    o=0x8003e2cc-B;assert struct.unpack_from('<I',b,o)[0]==0x24a52640;struct.pack_into('<I',b,o,0x24a52638)      # 君 -> the くん string
    for x in bad: print('CHECK',x)
    exe[0x800:]=b;return bytes(exe),not bad
if __name__=='__main__':
    e=open(R+'/Work/x1/MAIN.EXE','rb').read();o,ok=patch(e);print('ok' if ok else 'PROBLEMS',len(o)==len(e))
