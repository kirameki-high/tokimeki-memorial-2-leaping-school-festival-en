"""English credits for the four ending movies, which share one text. Writes one tall strip, END.txt8 = white and shade planes (320x5000 each). Run in x/mov."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,SH,Z=320,5000,4
B='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
RX,NX=151,159
K='(KCET)';BU='(Buyuu)'
# y, kind: H heading / C centred / c centred small / P role + name + small suffix
L=[(479,'H','Voice Cast')]
for y,a,b in ((543,'Akane Ichimonji','Mayumi Nomura'),(586,'Homura Akai','Motoko Kumai'),(630,'Mei Ijuin','Yukari Tamura'),(674,'Kasumi Asou','Misa Torii'),(717,'Hikari Hinomoto','Junko Noda'),
 (761,'Kotoko Minazuki','Mami Kosuge'),(805,'Miyuki Kotobuki','Naoko Takano'),(850,'Miho / Maho Shirayuki','Hikari Tachibana'),(894,'Kaori Yae','Kazusa Murai'),(939,'Kaedeko Sakura','Chiaki Maeda'),
 (984,'Maeka Kudanshita','Miho Yamada'),(1027,'Takumi Sakaki','Yuki Masuda'),(1071,'Junichiro Hokari','Kenji Nojima'),(1114,'Saki Nijino','Sachiko Sugawara'),(1158,'Rei Ijuin','Narumi Tsunoda'),
 (1202,'Kaoru Ichimonji','Norio Wakamoto'),(1245,"Akane's Father",'Shozo Iizuka'),(1289,'Osawa','Akio Nojima'),(1302,'(Diner Owner)',''),(1332,'Ringo Akai','Koichi Kitamura'),(1345,"(Homura's Grandpa)",''),
 (1375,'Tome Tojo','Haruko Kitahama'),(1419,'','Masaaki Okura'),(1464,'','Ben Takada'),(1509,'','Takao Okuyama'),(1591,'Kazumi Bakuretsuzan','Goro Naya')): L.append((y,'P',a,b))
L+=[(1711,'H','Staff'),(1754,'c','Production'),(1771,'C','Studio Foma')]
def col(role,rows): # rows: (y,name[,suffix])
    for i,r in enumerate(rows): L.append((r[0],'P',role if i==0 else '',*r[1:]))
col('Game Design',[(1815,'Yasuhiro Iwata')])
col('Scenario',[(1844,'Yasuhiro Iwata'),(1859,'Yuichi Uemura'),(1873,'Yoshitaka Shirai'),(1888,'Shinsuke Nishiura',K)])
col('Programming',[(1917,'Yoshitaka Sakemi'),(1931,'Motohiro Katsume')])
col('Graphics',[(1960,'Masayoshi Takahashi'),(1975,'Tsutomu Fukada'),(1989,'Junpei Kato'),(2004,'Rei Ishida'),(2018,'Katsuhisa Ishino'),(2033,'Yoshimi Fukuda'),(2047,'Shintaro Watanabe'),(2062,'Toshiro Chiba'),(2076,'Hisashi Wada')])
col('Character Design',[(2105,'Akira Otsuka','(Studio Kikan)')])
col('Character Key Art',[(2134,'Yuji Takahashi'),(2149,'Masayoshi Takahashi')])
col('Background Key Art',[(2178,'Yuji Takahashi'),(2193,'Masayoshi Takahashi'),(2207,'Katsuhisa Ishino'),(2222,'Toshiro Chiba')])
col('Menko Key Art',[(2250,'Yuriko Takase')])
col('Menko Digital Paint',[(2279,'Makiko Doi',BU),(2293,'Shiho Oshikiri',BU),(2308,'Maki Miyamura',BU),(2322,'Reiko Kitajima',BU)])
col('Menko Final Check',[(2352,'Natsue Sasaki')]);col('Menko Production',[(2381,'Koji Nakano')])
L.append((2438,'H','Sound'))
col('Music',[(2467,'Atsushi Sato',K),(2496,'Sayaka Yamaoka',K)]);col('Sound Effects',[(2526,'Taku Urabe',K)]);col('Sound Driver Program',[(2555,'Osamu Kasai',K)])
L+=[(2598,'c','Audio Production'),(2614,'C','Studio Foma')]
col('Sound Director',[(2659,'Yasuhiro Iwata')]);col('Recording Engineer',[(2688,'Osamu Takizawa')])
col('Voice Editing',[(2716,'Ryosuke Mayuzumi'),(2731,'Satoru Tsugawa'),(2746,'Fumiyuki Ubukata'),(2760,'Hideaki Shirakabe'),(2775,'Takao Okuyama')])
col('Sound Effects',[(2803,'Ryosuke Mayuzumi')]);col('Sound Effect Sources',[(2833,'Yukiyoshi Itokawa')]);col('Voice Recording Coordinator',[(2862,'Akiko Kitazawa','(Aoni Pro.)')])
L+=[(2916,'c','Opening Movie Production'),(2932,'C','Studio Kikan')]
col('Director & Storyboards',[(2976,'Shigenori Kageyama')]);col('Character & Animation Dir.',[(3006,'Akira Otsuka')])
col('Art Director',[(3035,'Shigemi Ikeda')]);col('Director of Photography',[(3064,'Yoshito Kuwa')]);col('Color Design',[(3093,'Ryota Nakada')])
col('Key Animation',[(3122,'Tsutomu Oshiro'),(3136,'Toyohiro Okada'),(3151,'Akiko Asaki'),(3165,'Jun Uemura'),(3180,'Kazuo Sakai'),(3194,'Koji Ogawa'),(3209,'Akira Otsuka')])
col('Backgrounds',[(3238,'Atelier Musa'),(3252,'Mini Art')]);col('In-between Check',[(3281,'Tatsuya Kawashima'),(3296,'Mitsunori Matsumoto')])
col('In-betweens',[(3325,'F.A.I')]);col('Color & Paint Check',[(3354,'Ryota Nakada')]);col('Paint',[(3382,'F.A.I')]);col('Photography & Editing',[(3412,'Visual Workshop')]);col('Production Manager',[(3441,'Hideyuki Niisato')])
L.append((3514,'C','Cooperation'))
for y,n in zip((3542,3557,3571,3585,3600,3614,3629,3644),('Aoni Production','Arts Vision','Sigma Seven','81 Produce','Haikyo','Ezaki Production','Production Baobab','Theatre Echo')): L.append((y,'C',n))
L.append((3702,'H','Vocal Songs'))
MY='Metal Yuhki'
for y,t,r in ((3732,'Invisi-War',((3746,'Lyrics: IGA'),(3757,'Music: '+MY),(3768,'Arrangement: Mitsutoshi Hirose'),(3782,'Vocals: Motoko Kumai & Yukari Tamura & Mayumi Nomura'))),
 (3826,'Go! Homura Akai!',((3839,'Lyrics: Masashi Takehiro'),(3850,'Music: '+MY),(3861,'Arrangement: Nories M & Yoshio Tsuru'),(3875,'Vocals: Motoko Kumai'))),
 (3905,'Crimson Heartbeat',((3918,'Lyrics: Masashi Takehiro'),(3929,'Music: '+MY),(3940,'Arrangement: Nories M & Yoshio Tsuru'),(3954,'Vocals: Mayumi Nomura'))),
 (3984,'Super Special Day',((3997,'Lyrics & Music: Mika Watanabe'),(4008,'Arrangement: Yoshio Tsuru'),(4022,'Vocals: Yukari Tamura'))),
 (4052,'Goalstart',((4065,'Lyrics: Nana Shibata'),(4076,'Music & Arrangement: Mitsuhiro Tada'),(4090,'Vocals: Junko Noda')))):
    L.append((y,'C','\u201c'+t+'\u201d'));L.extend((a,'t',b) for a,b in r)
col('Package Design',[(4133,'Nobuyo Takeda')]);col('Public Relations',[(4162,'Yoko Sekiguchi'),(4176,'Hiroki Tabata')]);col('Debug Manager',[(4205,'Tatsuhiko Urushibara')]);col('Schedule Manager',[(4234,'Masaaki Harada')])
L+=[(4307,'C','Director'),(4338,'H','Shinsuke Nishiura'),(4411,'C','Producer'),(4441,'H',MY),(4557,'C','Copyright / Developer'),(4571,'C','KCE Tokyo'),(4601,'C','Copyright / Publisher'),(4615,'C','Konami')]
FC={}
def F(s):
    if s not in FC:FC[s]=ImageFont.truetype(B,int(s*Z))
    return FC[s]
def items(e):
    k=e[1]
    if k in 'HCct': return [(e[2],{'H':15,'C':13,'c':11,'t':10}[k],'m',W/2)]
    r=[]
    if e[2]: r.append((e[2],10,'r',RX))
    if e[3]:
        r.append((e[3],12.5,'l',NX))
        if len(e)>4: r.append((e[4],9.5,'l',NX+F(12.5).getlength(e[3])/Z+3))
    return r
def draw():
    white=Image.new('L',(W,SH));shade=Image.new('L',(W,SH));warn=set()
    for e in L:
        y=e[0]
        for s,sz,al,x in items(e):
            room=W-16 if al=='m' else x-8 if al=='r' else W-8-x
            while F(sz).getlength(s)/Z>room:sz-=.25;warn.add((s,sz))
            w=F(sz).getlength(s)/Z;x0=x-w/2 if al=='m' else x-w if al=='r' else x
            h=26;t=Image.new('L',(W*Z,h*Z));y0=round(y)-h//2
            ImageDraw.Draw(t).text((round(x0)*Z,(h/2+sz*.36)*Z),s,255,F(sz),anchor='ls')
            o=t.filter(ImageFilter.MaxFilter(2*7+1)).filter(ImageFilter.GaussianBlur(2.5))
            for im,p in((white,t.resize((W,h),Image.BOX)),(shade,o.resize((W,h),Image.BOX))):
                box=(0,y0,W,y0+h);im.paste(ImageChops.lighter(im.crop(box),p),box)
    open('END.txt8','wb').write(white.tobytes()+shade.tobytes())
    for w in sorted(warn):print('smaller:',*w)
    return white
if __name__=='__main__': draw().crop((0,0,W,4700)).save('END_en.pgm')
