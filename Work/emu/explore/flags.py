"""For every scene, list the variables it tests and the values it tests them against (story flags), one file per scene: address size value value ..."""
import os,struct,glob,collections
H=os.path.dirname(os.path.abspath(__file__));GP=0x80071f10;PT={0x80072924:0x80010000,0x80072a40:0x80012000};SZ={32:1,36:1,33:2,37:2,35:4}
allc=collections.Counter();val=collections.defaultdict(set)
# never touch: names, money-like pointers, text state
SKIP=[(0x800110a0,0x800110b4),(0x80071f8c,0x80071f92),(0x80072920,0x80072928),(0x80072a40,0x80072a44)]
for p in sorted(glob.glob(H+'/../../x1/BIN*/S*.BIN')):
    b=open(p,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);pend={};hi={};con={};ptr={};F=collections.defaultdict(set)
    def kill(r): pend.pop(r,None);hi.pop(r,None);con.pop(r,None);ptr.pop(r,None)
    for x in w:
        o=x>>26;s,t,d=x>>21&31,x>>16&31,x>>11&31;im=(x&0xffff^0x8000)-0x8000
        if x==0: continue
        if o==15: kill(t);hi[t]=(x&0xffff)<<16
        elif o in SZ:
            a=GP+im if s==28 else ptr[s]+im if s in ptr else hi[s]+im if s in hi else None;kill(t)
            if a in PT: ptr[t]=PT[a]
            elif a and (0x80010000<=a<0x80014000 or 0x80071000<=a<0x80080000): pend[t]=(a,SZ[o])
        elif o in(8,9):
            if s==0: kill(t);con[t]=im
            elif s in ptr: q=ptr[s];kill(t);ptr[t]=q+im
            else: kill(t)
        elif o in(10,11):
            if s in pend: F[pend[s]]|={im,im-1}
            kill(t)
        elif o==12:
            q=pend.get(s);kill(t)
            if q: F[q]|={0,x&0xffff};pend[t]=q
        elif o in(4,5):
            for u,v in((s,t),(t,s)):
                if u in pend:
                    if v==0: F[pend[u]]|={0,1}
                    elif v in con: F[pend[u]].add(con[v])
        elif o==0 and x&63 in(0,2,3):
            q=pend.get(t);kill(d)
            if q: pend[d]=q
        elif o==0: 
            if x&63==33 and 0 in(s,t) and (s or t) in ptr: q=ptr[s or t];kill(d);ptr[d]=q
            else: kill(d)
    for k in F:
        if len(F[k])==1: F[k].add(0 if 0 not in F[k] else 1)     # tested against one value only: also try the other side
    nm=os.path.basename(p)[:-4];L=[(a,z,sorted(v)) for (a,z),v in sorted(F.items()) if not any(i<=a<j for i,j in SKIP) and a<0x80072000 and len(v)>1]
    open(H+'/flags/%s.txt'%nm,'w').write(''.join('%x %d %s\n'%(a,z,' '.join(map(str,v))) for a,z,v in L))
    for a,z,v in L: allc[a,z]+=1;val[a,z]|=set(v)
for k,c in sorted(allc.items()): print('%x'%k[0],k[1],'scenes',c,sorted(val[k])[:16])
