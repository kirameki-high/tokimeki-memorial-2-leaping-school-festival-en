"""align.py START END: line up a stretch of DSV's main program with LSF's (same source, different addresses/registers). Prints DSV address, LSF address, both words. Import: amap(start,end)->{dsv:lsf}"""
import struct,sys,os,difflib
H=os.path.dirname(os.path.abspath(__file__));W=os.path.abspath(H+'/../..')
D=open(W+'/../../Dancing Summer Vacation/Work/x1/SLPM_865.49','rb').read()[0x800:];L=open(W+'/x1/MAIN.EXE','rb').read()[0x800:]
BD,BL=0x80010000,0x80028000
wd=struct.unpack('<%dI'%(len(D)//4),D[:len(D)//4*4]);wl=struct.unpack('<%dI'%(len(L)//4),L[:len(L)//4*4])
def key(x):
    o=x>>26
    if o in(2,3): return (o,)
    if o==0: return (0,x&0xffff if (x&63) in(0,2,3) else x&63)         # keep registers out: compilers assign them the same way mostly
    if o in(15,): return (o,)
    s=x>>21&31
    if s==28: return (o,'gp')
    if o in(4,5,6,7,1): return (o,)
    return (o,x&0xffff)
def best(start,end,hint=None):
    """find the LSF stretch: vote on 6-word key runs"""
    idx={}
    k=[key(x) for x in wl]
    for i in range(len(k)-6): idx.setdefault(tuple(k[i:i+6]),[]).append(i)
    v={}
    for i in range((start-BD)//4,(end-BD)//4-6):
        for j in idx.get(tuple(key(x) for x in wd[i:i+6]),[])[:40]: v[(j-i)//16]=v.get((j-i)//16,0)+1
    return sorted(v.items(),key=lambda x:-x[1])[:5]
def amap(start,end,ls,le):
    a=[key(x) for x in wd[(start-BD)//4:(end-BD)//4]];b=[key(x) for x in wl[(ls-BL)//4:(le-BL)//4]]
    m={}
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if t=='equal':
            for q in range(i2-i1): m[start+4*(i1+q)]=ls+4*(j1+q)
    return m
if __name__=='__main__':
    s,e=int(sys.argv[1],16),int(sys.argv[2],16)
    for d,n in best(s,e): print(hex(BL+(s-BD)+d*64),n)
