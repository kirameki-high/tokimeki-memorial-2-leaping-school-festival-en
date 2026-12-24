"""namemap.py: match DSV's name entry code (80024800-80026c00 and helpers) with LSF's; collect address, gp offset and call target pairs"""
import sys,os,collections,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import align as A
sys.path.insert(0,A.W+'/../handoff/tools')
from da import dis
def build(s=0x80024800,e=0x80026c00,ls=0x80039800,le=0x8003bc00):
    m=A.amap(s,e,ls,le);gp=collections.defaultdict(collections.Counter);call=collections.defaultdict(collections.Counter);diff=[]
    for a,b in sorted(m.items()):
        x,y=A.wd[(a-A.BD)//4],A.wl[(b-A.BL)//4];o=x>>26;sg=lambda v:((v&0xffff)^0x8000)-0x8000
        if o>7 and x>>21&31==28: gp[sg(x)][sg(y)]+=1
        if o in(2,3): call[0x80000000|(x&0x3ffffff)<<2][0x80000000|(y&0x3ffffff)<<2]+=1
        if o in(0,) or o>7 and o!=15 and x>>21&31!=28:
            if x!=y and x>>16!=y>>16: diff.append((a,b))
    return m,gp,call,diff
if __name__=='__main__':
    m,gp,call,diff=build();print('aligned',len(m),'of',(0x80026c00-0x80024800)//4)
    d=collections.Counter(b-a for a,b in m.items());print('shifts',[(hex(k),v) for k,v in d.most_common(12)])
    print('gp',{k:dict(v) for k,v in sorted(gp.items())});print('calls',{hex(k):{hex(q):n for q,n in v.items()} for k,v in sorted(call.items())})
    print('register or constant differences',len(diff))
    for a,b in diff[:40]: print(hex(a),dis(A.wd[(a-A.BD)//4],a),'|',hex(b),dis(A.wl[(b-A.BL)//4],b))
    un=[a for a in range(0x80024800,0x80026c00,4) if a not in m];r=[]
    for a in un:
        if r and r[-1][1]==a: r[-1][1]=a+4
        else: r.append([a,a+4])
    print('unmatched',[(hex(a),(b-a)//4) for a,b in r])
