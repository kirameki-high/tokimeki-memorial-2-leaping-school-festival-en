"""haizentext.py: English text for the diner minigame (HAIZEN.EXE). patch(exe) -> bytes, same size. Strings share the space of the old ones; every reference is rewritten."""
import struct,sys,os
H=os.path.dirname(os.path.abspath(__file__));F=os.path.abspath(H+'/../../x1/HAIZEN.EXE');B=0x80028000
EN={'はーい！':'Coming!','、おまたせ～！':', ready!','さんきゅー':'Thanks!','どうもー':'Cheers!','うほっ！うまそう！':'Whoa!<BR>Looks great!','ウム！':'Mm-hm!',
 'あら、うまそうだこと！':'My, how<BR>tasty!','どこ見てんだよ？':"What're you<BR>lookin' at?",'なに、それぇ～？':"What's<BR>thaaat?",'それ、ちがうよ！':"That's<BR>not it!",
 'そんなものたのんでないぞー！':"I didn't<BR>order that!",'ワシのちゅーもんと<BR>ちがうとはナニゴトじゃ！':"What's this?!<BR>Not my order!",'あら？いつそんなものたのんだかしら？':'Oh? Did I<BR>order that?',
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
    o=src.index('%dにんアガリ\n'.encode('cp932'));assert not any(b[o+13:o+16]);b[o:o+16]=b'%d '+'Ｓｅｒｖｅｄ\0'.encode('cp932')      # customers finished; the wide letters are the white ones
    print('diner text',len(A),'strings;',sum(len(v) for v in R.values()),'references');return exe[:0x800]+bytes(b)
def font(t):
    """RESOURCE/KANJI11.TIS: the narrow letters' palettes (video memory 1008,492 to 499) are half-bright and see-through, so English was much darker than the Japanese. Make them solid white; the game tints them."""
    t=bytearray(t);n=0
    for y in range(236,244):
        for i in range(16):
            o=0x803c+(y*64+48+i)*2;v=struct.unpack_from('<H',t,o)[0];assert v in(0,0xbdef)
            if v: struct.pack_into('<H',t,o,0x7fff);n+=1
    assert n==64;return bytes(t)
if __name__=='__main__': e=open(F,'rb').read();assert len(patch(e))==len(e)
