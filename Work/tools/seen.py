# seen.py [FOLDER]: which English lines came up in the emulator logs, and anything shown that is not in the script
import glob,os,sys,re,collections
d=sys.argv[1] if len(sys.argv)>1 else 'shown3/play'
want=collections.defaultdict(set)
for p in glob.glob('../translations/S*.txt'):
    for l in open(p,encoding='utf8').read().split('\n'):
        if l and not re.match('[１-４]',l): want[l.rstrip()].add(os.path.basename(p)[:-4])
seen=collections.Counter()
for p in glob.glob(d+'/*.txt'):
    for l in open(p,'rb').read().decode('cp932','replace').split('\n'): seen[l.rstrip()]+=1
got=[w for w in want if w in seen]
print(f'{len(got)} of {len(want)} different lines seen')
o=[s for s in seen if s and s not in want and not s.startswith('[') and not re.search('[ぁ-んァ-ヶ一-龥]',s.replace('主人公',''))]
print('shown but not in script:',len(o),o[:25])
j=[s for s in seen if re.search('[ぁ-んァ-ヶ一-龥]',s.replace('主人公',''))]; print('Japanese shown:',len(j),j[:25])
by=collections.Counter();tot=collections.Counter()
for w,f in want.items():
    for x in f: tot[x]+=1; by[x]+=w in seen
print(' '.join(f'{k}:{by[k]*100//tot[k]}%' for k in sorted(tot) if tot[k]>10))
