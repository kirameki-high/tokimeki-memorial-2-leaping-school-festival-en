"""build_menus.py SRC_BUILD OUT_BUILD: copy a finished script build and add the English menus, pictures and minigame text on top. SRC_BUILD is only read. (From DSV.)"""
import sys,os,glob,subprocess,struct
H=os.path.dirname(os.path.abspath(__file__));R=os.path.join(H,'../../..');sys.path[:0]=[H,R+'/handoff/tools',R+'/Work/tools']
import exetext,haizentext,stamp
try: import nameentry
except ImportError: nameentry=None
from build import put,Disc,fix
src,dst=(x.rstrip('/') for x in sys.argv[1:3]);assert os.path.abspath(src)!=os.path.abspath(dst) and not os.path.exists(dst),'the output folder must be new'
os.makedirs(dst);a,b=os.path.basename(src),os.path.basename(dst)
for f in sorted(glob.glob(src+'/*')):
    n=os.path.basename(f).replace(a,b);subprocess.check_call(['cp','-c',f,dst+'/'+n])
    if n.endswith(('.cue','.m3u')): t=open(dst+'/'+n).read().replace(a,b);os.chmod(dst+'/'+n,0o644);open(dst+'/'+n,'w').write(t)
O=R+'/Work/menus/out/';new={n:open(O+n,'rb').read() for n in sorted(os.listdir(O)) if n.endswith(('.BMP','.TIM','.TML'))}
new['TITLE00.BMP']=stamp.stamp(new['TITLE00.BMP']);print('title screen shows',stamp.version())
bins=sorted(glob.glob(dst+'/*.bin'));assert len(bins)==2
for p in bins:
    os.chmod(p,0o644);d=Disc(p);fs={q:(l,s) for q,l,s,_ in d.walk()};log=[]
    e,ok=exetext.patch(d.read(*fs['MAIN.EXE']));assert ok
    if nameentry and hasattr(nameentry,'LSF'): e=nameentry.patch(e)
    g=d.read(*fs['SHOOT.EXE'])         # God Riller: "zanki" is Japanese for spare ships
    for u,v in ((b'Zanki:%d\0',b'Ships:%d\0'),(b'No Zanki!\0',b'Last Ship\0')): assert g.count(u)==1 and len(u)==len(v);g=g.replace(u,v)
    F={'MAIN.EXE':e,'HAIZEN.EXE':haizentext.patch(d.read(*fs['HAIZEN.EXE'])),'SHOOT.EXE':g,'RESOURCE/KANJI11.TIS':haizentext.font(d.read(*fs['RESOURCE/KANJI11.TIS']))}
    for q in fs:
        if q.startswith('ETC/') and q[4:] in new: F[q]=new[q[4:]]
    assert all(len(v)==fs[q][1] for q,v in F.items()),[(q,len(v),fs[q][1]) for q,v in F.items()]
    base,_=fs['DATA.ARC'];n=struct.unpack('<I',d.read(base,4))[0];t=d.read(base,4+n*24);W={}
    for i in range(n):
        q=t[4+i*24:28+i*24];nm=q[:16].split(b'\0')[0].decode('ascii','replace');z,o=struct.unpack('<II',q[16:])
        if nm in new and 'ETC/'+nm not in fs: assert len(new[nm])==z and o%2048==0;W[nm]=base+o//2048
    assert set(W)|{q[4:] for q in F if q[:4]=='ETC/'}==set(new)
    with open(p,'r+b') as f:
        for q,v in F.items(): put(d,f,fs[q][0],v,log)
        for nm,x in W.items(): put(d,f,x,new[nm],log)
        for q in fs:                       # ending movies (Disc 2): video sectors only, sound sectors must already match
            m=O+'mov/'+q.split('/')[-1]
            if q.endswith('.STR') and os.path.isfile(m):
                v=open(m,'rb').read();assert len(v)//2352==-(-fs[q][1]//2048)
                for i in range(len(v)//2352):
                    x=fs[q][0]+i;old=d.raw(x);w=v[i*2352:i*2352+2352]
                    if old[24:2072]==w[24:2072]: continue
                    assert old[16:24]==w[16:24] and not old[18]&0x24;w=bytearray(old[:24]+w[24:2072]+old[2072:])   # keep the disc's own sector address
                    f.seek(x*2352);f.write(fix(w));log.append(x)
                print('  movie',q)
    g=Disc(p);assert all(g.read(*fs[q])==v for q,v in F.items()) and all(g.read(x,len(new[nm]))==new[nm] for nm,x in W.items()) and all(fix(g.raw(x))==g.raw(x) for x in log)
    s=src+'/'+os.path.basename(p).replace(b,a);x,y=open(s,'rb'),open(p,'rb');bad=[];i=0
    while u:=x.read(2352*4096):
        v=y.read(2352*4096)
        if u!=v: bad+=[i+j for j in range(len(u)//2352) if u[j*2352:j*2352+2352]!=v[j*2352:j*2352+2352]]
        i+=4096
    assert sorted(set(log))==bad;print(os.path.basename(p),'ok,',len(bad),'sectors changed on top of',a)
