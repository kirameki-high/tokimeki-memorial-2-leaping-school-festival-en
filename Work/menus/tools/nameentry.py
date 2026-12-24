"""nameentry.py: English name entry for LSF. patch(exe) -> exe, run after textpatch and exetext. Ported from DSV's nameentry.py; same behaviour.
Names are kept as one byte per letter: 6 letters each in the same 6-byte fields (800110aa surname, 800110a2 given name), so saves keep their layout.
Left panel = capitals, digits, marks; right panel = small letters. Choosing a letter on the left jumps to the right panel; a finished name jumps back.
New code: A = 8003a0ac-8003a4f0 (old kanji candidate code), B = 8003a640-8003a8e8 (old delete, finish and store functions)."""
import struct,sys,os
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../..';sys.path[:0]=[R+'/Work/tools']
import textpatch
from mips import asm
LSF=True;B=0x80028000;A0,A1=0x8003a0ac,0x8003a4f0;B0,B1=0x8003a640,0x8003a8e8;CELL=10;NAMEW=176
PROMPT=['Your surname?  ','Your first name? ','All right? '];LABEL='Name: '
W=lambda s:''.join('　' if c==' ' else {'-':'－',"'":'’','.':'．'}.get(c,chr(ord(c)+0xfee0)) for c in s)
LEFT=['ABCDEFGHIJ','KLMNOPQRST',"UVWXYZ - '",'0123456789',".!?&,- ' ."]
RIGHT=['abcdefghi','jklmnopqr',"stuvwxyz'",'-.       ']+[' '*9]*2
MARK="-'.,!?&"
CODEA='''
glyph: lb v0,0(a0)
 lbu t0,0(a0)
 bgez v0,nar
 lbu t9,1(a0)
 j 0x8002d8a0
 nop
nar: lui t8,hi(ST)
 addiu t8,t8,lo(ST)
 bne s4,zr,n1
 li t1,17
 move t2,t8
n0: sw zr,0(t2)
 addiu t1,t1,-1
 bne t1,zr,n0
 addiu t2,t2,4
n1: addiu t0,t0,-32
 lui t1,hi(WIDTHS)
 addiu t1,t1,lo(WIDTHS)
 lui t2,hi(FONT)
 addiu t2,t2,lo(FONT)
n2: lbu t3,0(t1)
 addiu t1,t1,1
 beq t0,zr,n4
 srl v0,t3,7
 beq v0,zr,n3
 addiu t2,t2,13
 addiu t2,t2,13
n3: j n2
 addiu t0,t0,-1
n4: andi t3,t3,127
 subu t7,zr,v0
 li t0,2
 bne t9,t0,n5
 move t9,zr
 li t0,CELL
 subu t9,t0,t3
 bgez t9,n6
 sra t9,t9,1
 move t9,zr
n6: move t3,t0
n5: lw t0,64(t8)
 li t4,13
 addu t9,t9,t0
 addu t3,t3,t0
 addiu t5,t8,8
n7: lbu v0,0(t2)
 lbu v1,13(t2)
 sll v0,v0,8
 and v1,v1,t7
 or v0,v0,v1
 sll v0,v0,16
 srlv v0,v0,t9
 lw v1,0(t5)
 addiu t2,t2,1
 or v0,v0,v1
 sw v0,0(t5)
 addiu t4,t4,-1
 bne t4,zr,n7
 addiu t5,t5,4
 andi t0,t3,3
 sw t0,64(t8)
 subu t3,t3,t0
 sw t3,20(s2)
 li t4,16
n8: lw t6,0(t8)
 li t9,2
 sllv v0,t6,t3
 sw v0,0(t8)
 srl v1,t6,16
e1: li t2,1
 move t1,zr
e2: andi t0,v1,0x8000
 beq t0,zr,e3
 sll v1,v1,1
 or t1,t1,t2
e3: sll t2,t2,4
 bne t2,zr,e2
 nop
 sw t1,0(a1)
 addiu t9,t9,-1
 bne t9,zr,e1
 addiu a1,a1,4
 addiu t4,t4,-1
 bne t4,zr,n8
 addiu t8,t8,4
 jr ra
 nop
; full-width letter a0 a1 -> ASCII in v0, 0 if none
asc: li v0,0x82
 bne a0,v0,p0
 sltiu v0,a1,0x81
 bne v0,zr,p1
 addiu v0,a1,-31
 addiu v0,a1,-32
p1: jr ra
 nop
p0: lui v1,hi(PUN)
 addiu v1,v1,lo(PUN)
p2: lbu v0,0(v1)
 nop
 beq v0,zr,p1
 nop
 bne v0,a1,p2
 addiu v1,v1,2
 lbu v0,-1(v1)
 jr ra
 nop
; a0 = show the letter under the cursor (a1 a2) or the dash
comp: addiu sp,sp,-24
 sw ra,16(sp)
 move t9,a0
 move a0,a1
 jal asc
 move a1,a2
 bne t9,zr,c0
 move t7,v0
 move t7,zr
c0: lui t0,hi(NAME)
 addiu t0,t0,lo(NAME)
 lui t1,hi(OUT2)
 addiu t1,t1,lo(OUT2)
 move t2,zr
 lw t3,2768(gp)
c1: lbu t4,0(t0)
 bne t2,t3,c2
 li t5,1
 move t4,t7
 li t5,2
c2: bne t4,zr,c3
 sltiu v0,t4,128
 li t4,95
 li v0,1
 li t5,2
c3: bne v0,zr,c4
 nop
 lbu t5,1(t0)
 addiu t0,t0,1
 addiu t2,t2,1
c4: sb t4,0(t1)
 sb t5,1(t1)
 addiu t1,t1,2
 addiu t0,t0,1
 addiu t2,t2,1
 li v0,6
 bne t2,v0,c5
 li v0,12
 li t6,32
 sb t6,0(t1)
 sb v0,1(t1)
 addiu t1,t1,2
c5: sltu v1,t2,v0
 bne v1,zr,c1
 nop
 sb zr,0(t1)
 sb zr,1(t1)
 lw ra,16(sp)
 addiu sp,sp,24
 jr ra
 nop
; add the letter at a0 -> v0: 1 more letters, 0 name full, -1 refused
add: addiu sp,sp,-24
 sw ra,16(sp)
 lbu a1,1(a0)
 lbu a0,0(a0)
 jal asc
 nop
 lw v1,2768(gp)
 beq v0,zr,abad
 slti t0,v1,12
 beq t0,zr,abad
 lui t0,hi(NAME)
 addiu t0,t0,lo(NAME)
 addu t0,t0,v1
 sb v0,0(t0)
 addiu v1,v1,1
 sw v1,2768(gp)
 sw zr,2776(gp)
 jal 0x80032144
 sw zr,2780(gp)
 lw v1,2768(gp)
 li t0,6
 beq v1,t0,aend
 move v0,zr
 li t0,12
 beq v1,t0,aend
 nop
 j aend
 li v0,1
abad: jal 0x800321ac
 nop
 li v0,-1
aend: lw ra,16(sp)
 addiu sp,sp,24
 jr ra
 nop
'''
CODEB='''; O button in the left panel, in the right panel
st0: jal add
 addiu a0,sp,40
 li t0,1
 bne v0,t0,back
 nop
 j 0x8003ae9c
 li s1,1
back: j 0x8003b2e8
 nop
st1: jal add
 addiu a0,sp,40
 beq v0,zr,s1a
 nop
 j 0x8003b1ec
 nop
s1a: jal left
 nop
 j 0x8003b2e8
 nop
; cursor back to the left panel
left: lw a2,12(s3)
 lw a3,16(s3)
 move s1,zr
 slti v0,a2,5
 bne v0,zr,l1
 sw zr,2780(gp)
 addiu a2,a2,1
l1: sll t0,a2,2
 addu t0,t0,a2
 sll t0,t0,2
 addiu t0,t0,49
 sw t0,2804(gp)
 sll t0,a3,2
 addu t0,t0,a3
 sll t0,t0,2
 addiu t0,t0,103
 sw t0,2808(gp)
 lw t0,2796(gp)
 lw t1,2800(gp)
 sw t0,2812(gp)
 sw t1,2816(gp)
 li t0,16
 sw t0,2820(gp)
 sw zr,12(s2)
 sw zr,16(s2)
 sll t0,a3,1
 addu t0,t0,a3
 sll t0,t0,2
 addu t0,t0,a2
 sll t0,t0,1
 lui t1,0x8007
 addu t0,t0,t1
 lbu v0,-17712(t0)
 lbu v1,-17711(t0)
 sb v0,40(sp)
 jr ra
 sb v1,41(sp)
; X button
del: lw v1,2768(gp)
 lui t0,hi(NAME)
 beq v1,zr,dbad
 addiu t0,t0,lo(NAME)
 addu t0,t0,v1
d1: addiu v1,v1,-1
 addiu t0,t0,-1
 lbu v0,0(t0)
 beq v1,zr,d2
 nop
 beq v0,zr,d1
 andi v0,v1,1
 beq v0,zr,d2
 lb v0,-1(t0)
 nop
 bgez v0,d2
 nop
 sb zr,0(t0)
 addiu v1,v1,-1
 addiu t0,t0,-1
d2: sb zr,0(t0)
 j 0x800320dc
 sw v1,2768(gp)
dbad: j 0x800321ac
 nop
; Exit / triangle: this name is done
fin: lw v1,2768(gp)
 sw zr,2776(gp)
 li v0,2
 sh v0,2826(gp)
 li t0,12
 bne v1,t0,f1
 slti t1,v1,6
 lw v0,1340(gp)
 nop
 addiu v0,v0,1
 j 0x80032144
 sw v0,1340(gp)
f1: beq v1,zr,dbad
 li t0,6
 beq v1,t0,dbad
 nop
 beq t1,zr,f2
 li v1,12
 li v1,6
 sw v1,2768(gp)
 move t9,ra
 jal left
 nop
 move ra,t9
 j 0x80032144
 nop
f2: j 0x80032144
 sw v1,2768(gp)
; put prompt a0 in the title box
setp: lui t0,hi(PSTR)
 addiu t0,t0,lo(PSTR)
q0: beq a0,zr,q2
 lui t1,hi(PBUF)
q1: lbu v0,0(t0)
 addiu t0,t0,1
 bne v0,zr,q1
 nop
 j q0
 addiu a0,a0,-1
q2: addiu t1,t1,lo(PBUF)
 li t2,1
q3: lbu v0,0(t0)
 addiu t0,t0,1
 sb v0,0(t1)
 beq v0,zr,q4
 sb t2,1(t1)
 j q3
 addiu t1,t1,2
q4: jr ra
 sb zr,1(t1)
; store both names
store: lui t0,hi(NAME)
 addiu t0,t0,lo(NAME)
 lui t1,hi(0x80072924)
 lw t1,lo(0x80072924)(t1)
 nop
 addiu t1,t1,4258
 li t2,6
t1: lbu v0,0(t0)
 lbu v1,6(t0)
 sb v0,8(t1)
 sb v1,0(t1)
 addiu t0,t0,1
 addiu t2,t2,-1
 bne t2,zr,t1
 addiu t1,t1,1
 sb zr,8(t1)
 jr ra
 sb zr,0(t1)
'''
pair=lambda s,k:b''.join(bytes([ord(c),k]) for c in s)
def patch(exe):
    e=bytearray(exe);off=lambda a:a-B+0x800
    _,lab=textpatch.build();S={'WIDTHS':lab['WIDTHS'],'FONT':lab['FONT'],'CELL':CELL,'NAME':0x8007b938,'PBUF':0x800292b0}
    dat=['ST','OUT','OUT2','PSTR','PUN'];fun=['left','st0','st1','del','fin','setp','store','glyph','asc','comp','add']
    size=len(asm(CODEA,A0,{**S,**{k:A0 for k in dat+fun}})[0]);D=bytearray();p=A0+size
    def put(k,d,al=4):
        while (p+len(D))%al: D.append(0)
        S[k]=p+len(D);D.extend(d)
    put('ST',bytes(68));put('OUT',pair(LABEL,1)+bytes(28));S['OUT2']=S['OUT']+2*len(LABEL)
    put('PSTR',b''.join(x.encode()+b'\0' for x in PROMPT),1)
    put('PUN',b''.join(bytes([W(c).encode('cp932')[1],ord(c)]) for c in MARK)+b'\0',1);assert all(W(c).encode('cp932')[0]==0x81 for c in MARK)
    # the three Japanese prompts make room for the title box buffer
    old='君の苗字を教えて？'.encode('cp932')+bytes(2)+'名前を教えて？'.encode('cp932')+bytes(2)+'これでいい？'.encode('cp932')
    o=off(S['PBUF']);assert e[o:o+len(old)]==old and 2*max(map(len,PROMPT))+2<=52;pb=pair(PROMPT[0],1);e[o:o+52]=pb+bytes(52-len(pb))
    la=asm(CODEA,A0,{**S,**{k:A0 for k in fun}})[1];S.update({k:la[k] for k in('glyph','asc','comp','add')})
    lb=asm(CODEB,B0,S)[1];S.update({k:lb[k] for k in('left','st0','st1','del','fin','setp','store')})
    for c,a,z,x in((CODEA,A0,A1,bytes(D)),(CODEB,B0,B1,b'')):
        n=asm(c,a,S)[0]+x;print('name entry code',len(n),'of',z-a);assert len(n)<=z-a;e[off(a):off(z)]=n.ljust(z-a,b'\0')
    def at(a,src,was,n=None):
        """write code at a; n = pad with nops to this many instructions; was = the instruction that must be there"""
        assert e[off(a):off(a)+4]==asm(was,a)[0],(hex(a),was);w=asm(src,a,S)[0]
        if n: assert len(w)<=4*n,(hex(a),len(w)//4);w+=bytes(4*n-len(w))
        e[off(a):off(a)+len(w)]=w
    def calls(old,new,count):
        k=0
        for a in range(B,0x80071000,4):
            if (A0<=a<A1 or B0<=a<B1): continue
            if e[off(a):off(a)+4]==asm('jal %d'%old,a)[0]: e[off(a):off(a)+4]=asm(new,a,S)[0];k+=1
        assert k==count,(hex(old),k)
    calls(0x8003a134,'nop',7);calls(0x8003a640,'jal del',2);calls(0x8003a6fc,'jal fin',2);calls(0x8003a7dc,'jal store',1)
    at(0x8003ae6c,'sw zr,2788(gp)','jal 0x8003a38c');at(0x8003ab84,'sw zr,2788(gp)','sw s1,2788(gp)')
    at(0x80031048,'jal glyph','jal 0x8002d8a0')
    # set-up: text buffers, box widths, no template writes
    at(0x8003a94c,'lui s0,hi(PBUF)\naddiu s0,s0,lo(PBUF)','lui s0,0x8007')
    at(0x8003a994,'sll v1,v1,3','sll v1,v1,4')
    at(0x8003a9b0,'lui v0,hi(OUT)\naddiu s5,v0,lo(OUT)','lui v0,0x8007');at(0x8003a9e4,'li v1,%d'%NAMEW,'sll v1,v1,4')
    o=off(0x800292a0);assert e[o:o+12]=='＿＿＿＿＿＿'.encode('cp932');e[o:o+12]=bytes(12)
    for a in(0x8003ab04,0x8003ac10):
        assert all(struct.unpack_from('<I',e,off(a)+4*i)[0]>>26 in(32,34,38,40,42,46) for i in range(16));e[off(a):off(a)+64]=bytes(64)
    at(0x8003ac08,'li v0,12','li v0,6');at(0x8003ac54,'j 0x8003ad38\nnop','lui s4,0x8008')
    # buttons
    at(0x8003ae94,'j st0','jal 0x80032144',2);at(0x8003b114,'j st1','lw v0,2768(gp)',2)
    # X in the small-letter panel: back to the left, with the letter under the hand ready
    at(0x8003b1cc,'jal 0x800320dc\nnop\njal left\nnop\nj 0x8003b2e8','jal 0x800320dc',8)
    # spoken prompts when a name is finished
    at(0x8003b318,'slti v0,v0,6','slti v0,v0,3');at(0x8003b320,'li v0,6','li v0,3')
    at(0x8003b370,'slti v0,v0,12','slti v0,v0,6');at(0x8003b378,'li v0,12','li v0,6')
    # title box text
    at(0x8003b44c,'slti v0,v1,6','slti v0,v1,3');at(0x8003b458,'sw zr,1340(gp)\njal setp\nmove a0,zr\nj 0x8003b53c','sw zr,1340(gp)',17)
    at(0x8003b49c,'slti v0,v1,12','slti v0,v1,6');at(0x8003b4a8,'sw v0,1340(gp)\njal setp\nli a0,1\nj 0x8003b53c','sw v0,1340(gp)',17)
    at(0x8003b50c,'sw s5,1340(gp)\njal setp\nli a0,2','lui v0,0x8003',12)
    at(0x8003b53c,'lui a0,hi(PBUF)\naddiu a0,a0,lo(PBUF)','lui a0,0x8007')
    at(0x8003b554,'lui a2,hi(PBUF)\naddiu a2,a2,lo(PBUF)','lui a2,0x8007');at(0x8003b574,'sll v1,v1,3','sll v1,v1,4')
    # name line: blink phase in a0 -> compose
    at(0x8003b5d0,'slti a0,a0,26\nlbu a1,40(sp)\nlbu a2,41(sp)\njal comp\nnop\nlw v1,2776(gp)','slti a0,a0,26',45)
    # panels and button hints
    l='\n\n'.join(W(r[:5]+' '+r[5:]) for r in LEFT).encode('cp932');r='\n\n'.join(W(x) for x in RIGHT).encode('cp932')
    for a,s,first in((0x8006bad0,l,'あい'),(0x8006bb5c,r,'・・')):
        o=off(a);assert len(s)==118 and e[o:o+4]==first.encode('cp932') and e[o+118] in(0,10);e[o:o+118]=s
    o=off(0x8006bd98);h='　　…決定　　　…戻る　\n\n　　…終了'.encode('cp932');assert e[o:o+len(h)+4]==h+bytes(4)
    k='　　…ＯＫ　　　…Ｄｅｌ\n\n　　…Ｅｎｄ'.encode('cp932');assert len(k)==len(h)+2;e[o:o+len(k)]=k
    # nothing outside may still point into the replaced code
    ok=set(range(A0,A1,4))|set(range(B0,B1,4));new=set(S.values())
    for a in range(B,0x80071000,4):
        w=struct.unpack_from('<I',e,off(a))[0]
        if w>>26 in(2,3) and a not in ok: t=0x80000000|(w&0x3ffffff)<<2;assert t not in ok or t in new,(hex(a),hex(t))
    assert len(e)==len(exe);return bytes(e)
