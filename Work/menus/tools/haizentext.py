"""haizentext.py: English text for the diner minigame (HAIZEN.EXE). patch(exe) -> bytes, same size. Strings share the space of the old ones; every reference is rewritten."""
import struct,sys,os
H=os.path.dirname(os.path.abspath(__file__));F=os.path.abspath(H+'/../../x1/HAIZEN.EXE');B=0x80028000
EN={'はーい！':'Coming!','、おまたせ～！':', ready!','さんきゅー':'Thanks!','どうもー':'Cheers!','うほっ！うまそう！':'Whoa! Looks great!','ウム！':'Mm-hm!',
 'あら、うまそうだこと！':'My, how tasty!','どこ見てんだよ？':"What're you lookin' at?",'なに、それぇ～？':"What's thaaat?",'それ、ちがうよ！':"That's not it!",
 'そんなものたのんでないぞー！':"I didn't order that!",'ワシのちゅーもんと<BR>ちがうとはナニゴトじゃ！':"That's not my order!<BR>What is this?!",'あら？いつそんなものたのんだかしら？':'Oh? Did I order that?',
 'ダンプしてこんなトコ見てる暇あったら普通に遊びなさい！':'If you have time to dump this, go play!','うなどん':'Eel Bowl','ひがわり<BR>ていしょく':'Daily<BR>Special','かつどん':'Katsudon','ラーメン':'Ramen','カレー':'Curry'}
def patch(exe):
    b=bytearray(exe[0x800:]);src=bytes(b);n=len(src)//4;w=struct.unpack('<%dI'%n,src[:n*4])
    A={}
    for t in EN:
        k=t.encode('cp932')+b'\0';o=src.find(k)
        while o%4: o=src.find(k,o+1);assert o>0,t
        A[B+o]=t
    R={a:[] for a in A};hi={}
    for i,x in enumerate(w):
        if x in R: R[x].append(('ptr',i*4))
        o,s,t,im=x>>26,x>>21&31,x>>16&31,x&0xffff
        if o==15: hi[t]=(i,im<<16)
        elif o==9 and s in hi and i-hi[s][0]<60 and hi[s][1]+(im^0x8000)-0x8000 in R: R[hi[s][1]+(im^0x8000)-0x8000].append(('lo',i*4))
    free=[]
    for a in A:
        assert R[a],hex(a);o=a-B;e=src.index(b'\0',o);end=(e//4+1)*4;b[o:end]=bytes(end-o);free.append([o,end-o])
    free.sort();P=[]
    for s,l in free:
        if P and sum(P[-1])==s: P[-1][1]+=l
        else: P.append([s,l])
    for a in sorted(A,key=lambda a:(-len(EN[A[a]]),a)):
        d=EN[A[a]].encode()+b'\0';d+=bytes(-len(d)%4);g=min((x for x in P if x[1]>=len(d)),key=lambda x:x[1],default=None);assert g,A[a]
        k=g[0];b[k:k+len(d)]=d;g[0]+=len(d);g[1]-=len(d)
        for kind,o in R[a]:
            if kind=='ptr': struct.pack_into('<I',b,o,B+k)
            else: assert (a+0x8000)>>16==(B+k+0x8000)>>16;struct.pack_into('<H',b,o,(B+k)&0xffff)
    o=0x8003682c-B;assert struct.unpack_from('<I',b,o)[0]==0x8c43e36c;struct.pack_into('<I',b,o,0x24030008)   # bubble width: 8 px per English letter, not 12
    print('diner text',len(A),'strings;',sum(len(v) for v in R.values()),'references');return exe[:0x800]+bytes(b)
if __name__=='__main__': e=open(F,'rb').read();assert len(patch(e))==len(e)
