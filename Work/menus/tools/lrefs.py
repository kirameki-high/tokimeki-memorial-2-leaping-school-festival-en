"""lrefs.py PROGRAM: Japanese strings in a program and who refers to them (lui/addiu, gp, pointers) with the next call."""
import struct,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from strs import strs
def load(f):
    e=open(f,'rb').read();B=struct.unpack('<I',e[0x18:0x1c])[0];return e,B,struct.unpack('<I',e[0x14:0x18])[0] or None
def scan(f,gp):
    e,B,_=load(f);b=e[0x800:]
    w=struct.unpack('<%dI'%(len(b)//4),b[:len(b)//4*4]);S=[(B+o,t) for o,t in strs(b)]
    refs={a:[] for a,_ in S};hi={}
    def call(i):
        for j in range(max(i-1,0),min(i+16,len(w))):
            if w[j]>>26==3: return 'jal %08x'%((w[j]&0x3ffffff)<<2|0x80000000)
        return '?'
    for i,x in enumerate(w):
        if x in refs: refs[x].append('ptr@%08x'%(B+i*4))
        o,s,t=x>>26,x>>21&31,x>>16&31
        if o==15: hi[t]=(i,(x&0xffff)<<16)
        elif o==9:
            im=((x&0xffff)^0x8000)-0x8000
            if s in hi and i-hi[s][0]<200:
                a=hi[s][1]+im
                if a in refs: refs[a].append('%08x r%d %s'%(B+i*4,t,call(i)))
            if s==28 and gp and gp+im in refs: refs[gp+im].append('gp %08x r%d %s'%(B+i*4,t,call(i)))
    return S,refs
if __name__=='__main__':
    S,r=scan(sys.argv[1],int(sys.argv[2],16) if len(sys.argv)>2 else 0)
    for a,t in S:
        if len(t)>1 or r[a]: print('%08x %3d %s | %s'%(a,len(t.encode('cp932')),t.replace('\n','\\n'),' ; '.join(r[a][:5]) or 'NONE'))
