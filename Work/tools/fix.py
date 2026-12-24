"""fix.py NAME < lines: replace or add `N english` lines in draft/NAME, then run dr.py -w. Several overlays: start each block with `== NAME`."""
import sys,re,os,subprocess
H=os.path.dirname(os.path.abspath(__file__));D=H+'/../draft/';cur=None;S={}
for l in sys.stdin.read().split('\n'):
    if l[:3]=='== ': cur=l[3:].strip();S[cur]={}
    elif re.match(r'\d+ ',l): S[cur][l.split(' ',1)[0]]=l
for n,F in S.items():
    L=[x for x in open(D+n,encoding='utf8').read().split('\n') if x and x.split(' ',1)[0] not in F]+list(F.values())
    L.sort(key=lambda x:int(x.split(' ',1)[0]));open(D+n,'w',encoding='utf8').write('\n'.join(L)+'\n')
subprocess.run([sys.executable,H+'/dr.py','-w',*S])
