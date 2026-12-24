"""reach.py [LOGFOLDER]   lines not yet seen, split into ones the code can reach and dead code. Follows the code of each scene from its function starts and pointer tables. With a third argument prints them."""
import struct,glob,collections,sys,os
R=os.path.dirname(os.path.abspath(__file__))+'/../../';D=sys.argv[1] if len(sys.argv)>1 else R+'shown4/all'
B=0x800a0000;seen=set()
def norm(t): return t.replace('主人公','\1').rstrip()
for f in glob.glob(D+'/*.txt'):
    for l in open(f,'rb').read().decode('cp932','replace').replace('主人公','\1').replace('Tanaka','\1').split('\n'):
        seen.add(l.rstrip());seen.add(l.strip())
rows=collections.defaultdict(list)
for l in open(R+'../translations/script_en.tsv',encoding='utf8').read().split('\n')[1:]:
    if l:
        f,o,k,e,j=l.split('\t');t=e
        if k!='line' and e and ord(e[0])>127: t=e[1:]
        rows[f[:-4]].append((int(o,16),k,norm(t).replace('Tanaka','\1')))
live=collections.defaultdict(dict);dead=collections.defaultdict(dict);wrong=[];done=set()
for p in sorted(glob.glob(R+'x1/BIN*/S*.BIN')+glob.glob(R+'x2/BIN*/S*.BIN')):
    nm=os.path.basename(p)[:-4].upper()
    if nm not in rows or nm in done: continue
    done.add(nm);b=open(p,'rb').read();n=len(b)//4;w=struct.unpack('<%dI'%n,b[:n*4]);ro=[r[0] for r in rows[nm]]
    c=[i for i in range(n-1) if w[i]>>16==0x27bd and w[i]&0x8000 and i*4<=min(ro) and any(w[i+k]>>16==0xafbf for k in range(1,8) if i+k<n)]
    st=min(c) if c else 0
    todo=[i for i,x in enumerate(w) if i>=st and x>>16==0x27bd and x&0x8000]+[(x-B)//4 for x in w[:st] if B+st*4<=x<B+n*4 and x%4==0]
    s1=set()
    while todo:
        i=todo.pop()
        while 0<=i<n and i not in s1:
            s1.add(i);x=w[i];o=x>>26;s,t=x>>21&31,x>>16&31;im=(x&0xffff^0x8000)-0x8000
            if o==2: s1.add(i+1);i=((x&0x3ffffff)*4+0x80000000-B)//4;continue
            if o in(1,4,5,6,7):
                todo.append(i+1+im)
                if o==4 and s==t: s1.add(i+1);break
            if o==0 and x&63==8: s1.add(i+1);break
            i+=1
    ok={t for o,k,t in rows[nm] if o//4 in s1}
    for o,k,t in rows[nm]:
        hit=t in seen or t.strip() in seen
        if t in ok:
            if not hit: live[nm][t]=(o,k)
        elif hit: wrong.append((nm,t))
        else: dead[nm][t]=(o,k)
L={t for d in live.values() for t in d};K={t for d in dead.values() for t in d}-L
print('unseen',len(L|K),'reachable',len(L),'dead',len(K),'| seen elsewhere or misjudged',len(wrong))
print('files missing:',sorted(set(rows)-done))
for nm,d in sorted(live.items(),key=lambda q:-len(q[1])): print(nm,len(d),end='  ')
print()
if len(sys.argv)>2:
    for nm,d in sorted(live.items()):
        for t,(o,k) in sorted(d.items(),key=lambda q:q[1]): print(nm,'%x'%o,k,t.replace('\1','PLAYER'),sep='\t')
