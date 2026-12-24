"""bootexe.py COPY_OF_DISC1 PROGRAM.EXE: make a scratch copy start another program (SYSTEM.CNF only)"""
import sys;sys.path.insert(0,'../handoff/tools')
from iso import Disc;from xasector import fix
p,x=sys.argv[1:];assert 'Japanese' not in p
d=Disc(p);l,s=[(l,s) for q,l,s,_ in d.walk() if q=='SYSTEM.CNF'][0];r=bytearray(d.raw(l));t=bytes(r[24:24+s])
i=t.index(b'cdrom:');j=t.index(b'\r',i) if b'\r' in t else t.index(b'\n',i)
n=t[:i]+b'cdrom:\\'+x.encode()+b';1'+t[j:];n=n.ljust(s,b' ')[:s];r[24:24+s]=n
f=open(p,'r+b');f.seek(l*2352);f.write(fix(r));print(n)
