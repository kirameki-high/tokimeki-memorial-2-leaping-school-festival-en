"""listarc.py: unpack BMP and TML pictures of DATA.ARC (both discs) to Work/x, list the rest"""
import sys,os,collections
sys.path.insert(0,'../handoff/tools');import arc
from iso import Disc
N={}
for k in(1,2):
    img=f'../Japanese/LSF Disc {k}.bin';l=[l for p,l,s,_ in Disc(img).walk() if p=='DATA.ARC'][0]
    d,b,E=arc.load(img,l);N[k]=E;c=collections.defaultdict(list)
    for e in E:c[e[0].split('.')[-1].upper()].append(e)
    print('disc',k,len(E),{x:len(v) for x,v in c.items()})
    for t in('BMP','TML'):
        for e in c[t]:
            q=f'x/{t.lower()}/{e[0]}'
            if not os.path.exists(q):open(q,'wb').write(arc.get(d,b,e))
print('same table on both discs:',N[1]==N[2])
print(*sorted(e[0]+':%d'%e[1] for e in N[1] if e[0].upper().endswith(('BMP','TML'))))
