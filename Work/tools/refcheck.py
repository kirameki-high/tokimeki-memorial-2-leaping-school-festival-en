"""refcheck.py START END: every reference into START..END of MAIN.EXE from outside that range (calls, jumps, branches, stored pointers, lui pairs incl. loads), in MAIN.EXE and all overlays."""
import struct,glob,sys
S,E=[int(x,16) for x in sys.argv[1:]];n=0
def scan(p,base,skip):
    global n
    d=open(p,'rb').read()[skip:];w=struct.unpack('<%dI'%(len(d)//4),d[:len(d)//4*4]);hi={}
    for i,x in enumerate(w):
        pc=base+i*4;o=x>>26;im=((x&0xffff)^0x8000)-0x8000;rs=x>>21&31;T=[]
        if skip and S<=pc<E: continue
        if o in(2,3):T.append(('jump',0x80000000|(x&0x3ffffff)<<2))
        if o in(1,4,5,6,7):T.append(('branch',pc+4+im*4))
        T.append(('word',x))
        if o==15:hi[x>>16&31]=(i,(x&0xffff)<<16)
        elif o in(9,13,32,33,35,36,37,40,41,43) and rs in hi and i-hi[rs][0]<200:T.append(('lui',(hi[rs][1]+im)&0xffffffff))
        for k,t in T:
            if S<=t<E:n+=1;print(p[-12:],hex(pc),k,hex(t))
scan('x1/MAIN.EXE',0x80028000,2048)
for f in glob.glob('x1/BIN*/*.BIN'):scan(f,0x800a0000,0)
print('outside references:',n)
