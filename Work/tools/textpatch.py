"""textpatch.py: proportional line renderer for MAIN.EXE.
Lives in 80055210-80055e27, code that nothing refers to (deadcode.py, refcheck.py). The original letter function (8002d8a0), cell function
(8002db7c) and line function (8002dc78) are left as they are; only the 4 calls to the line function are redirected here.
BIOS kanji stay 16 px wide; ASCII 20-7A uses our own font. VRAM layout is unchanged (cells of 16x16, x from 512, y = 16 * row).
Name (up to 6 letters) and nickname inserts end at their real length instead of being padded to 3 letters."""
import os,sys,struct;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mips import asm
from makefont import glyphs,TOP,ROWS,CH
START,LINE,END,BASE=0x80055210,0x8002dc78,0x80055e28,0x80028000
FRONT='''
; a0 = letter ptr -> v0 = BIOS picture ptr or -1
krom: lbu v0,0(a0)
 lbu a0,1(a0)
 sll v0,v0,8
 j 0x80065d40
 or a0,a0,v0
; v1 = 16 pixels (bit 15 = left) -> 8 bytes at a1, a1 += 8. Uses t0-t3
expand: li t3,2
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
 addiu t3,t3,-1
 bne t3,zr,e1
 addiu a1,a1,4
 jr ra
 nop
; frame: 16 rect, 24 pixel rows (64), 88 VRAM cell (128, ends at 216), 216-248 saved registers
; send the finished 16 px cell (column s4) to VRAM and slide the next one into place
flush: sw ra,248(sp)
 addiu a1,sp,88
 move t6,s6
 li t5,16
f1: lw v1,0(t6)
 addiu t5,t5,-1
 sll v0,v1,16
 sw v0,0(t6)
 srl v1,v1,16
 jal expand
 addiu t6,t6,4
 bne t5,zr,f1
 sll v0,s4,2
 addiu v0,v0,512
 sh v0,16(sp)
 jal 0x8005ed6c
 move a0,zr
 addiu a0,sp,16
 jal 0x8005f018
 addiu a1,sp,88
 jal 0x8005ed6c
 move a0,zr
 lw ra,248(sp)
 addiu s4,s4,1
 jr ra
 nop
; end of a line: send what is left, blank the rest
finish: jal flush
 nop
 lh v0,98(gp)
 nop
 slt v0,s4,v0
 bne v0,zr,finish
 nop
done: lw ra,244(sp)
 lw s0,216(sp)
 lw s1,220(sp)
 lw s2,224(sp)
 lw s3,228(sp)
 lw s4,232(sp)
 lw s5,236(sp)
 lw s6,240(sp)
 jr ra
 addiu sp,sp,256
'''
MAIN='''
; line(a0 = row). s0 text, s1 where to go back to after an insert, s2 insert letters left + 1, s3 pen in cell, s4 cell, s5 width, s6 pixel rows
line: addiu sp,sp,-256
 sw ra,244(sp)
 sw s0,216(sp)
 sw s1,220(sp)
 sw s2,224(sp)
 sw s3,228(sp)
 sw s4,232(sp)
 sw s5,236(sp)
 sw s6,240(sp)
 sll s0,a0,8
 lui v0,hi(0x80075148)
 addiu v0,v0,lo(0x80075148)
 addu s0,s0,v0
 sll v0,a0,4
 sh v0,18(sp)
 li v0,4
 sh v0,20(sp)
 li v0,16
 sh v0,22(sp)
 addiu s6,sp,24
 move s2,zr
 move s3,zr
 move s4,zr
 move t6,s6
l0: sw zr,0(t6)
 addiu v0,v0,-1
 bne v0,zr,l0
 addiu t6,t6,4
next: lh v0,98(gp)
 lbu s5,0(s0)
 slt v0,s4,v0
 beq v0,zr,done
 nop
 beq s2,zr,text
 addiu s2,s2,-1
 beq s2,zr,pop
 nop
 bne s5,zr,draw
 nop
pop: move s0,s1
 j next
 move s2,zr
text: beq s5,zr,finish
 move s2,zr
 lui a0,hi(0x80071fb0)
 addiu a0,a0,lo(0x80071fb0)
 move a1,s0
 jal 0x800651d0
 li a2,6
 bne v0,zr,notname
 li v0,37
 addiu s1,s0,6
 lui s0,hi(0x80072924)
 lw s0,lo(0x80072924)(s0)
 li s2,7
 j next
 addiu s0,s0,4266
notname: bne s5,v0,draw
 li v1,101
 lbu v0,1(s0)
 addiu s1,s0,2
 beq v0,zr,finish
 nop
 bne v0,v1,next
 move s0,s1
 lw s0,2664(gp)
 lw v0,2620(gp)
 li s2,13
 lbu v0,0(v0)
 lui v1,hi(0x80071f1c)
 beq v0,zr,next
 lw v1,lo(0x80071f1c)(v1)
 nop
 lw v1,0(v1)
 lbu v0,152(gp)
 andi v1,v1,1
 bne v1,zr,next
 nop
 beq v0,zr,next
 nop
 jal 0x800327f8
 nop
 j next
 nop
draw: sltiu v0,s5,128
 beq v0,zr,sjis
 addiu t0,s5,-32
 sltiu v0,t0,91
 bne v0,zr,a1
 addiu s0,s0,1
 move t0,zr
a1: lui t1,hi(WIDTHS)
 addiu t1,t1,lo(WIDTHS)
 lui t2,hi(FONT)
 addiu t2,t2,lo(FONT)
a2: lbu s5,0(t1)
 addiu t1,t1,1
 beq t0,zr,a3
 srl v0,s5,7
 beq v0,zr,a4
 addiu t2,t2,ROWS
 addiu t2,t2,ROWS
a4: j a2
 addiu t0,t0,-1
a3: andi s5,s5,127
 subu t3,zr,v0
 li t7,ROWS
 li t5,1
 li t4,ROWS
 j blit
 addiu t6,s6,TOP4
sjis: jal krom
 move a0,s0
 addiu s0,s0,2
 li t3,-1
 beq v0,t3,adv
 li s5,16
 move t2,v0
 li t7,1
 li t5,2
 li t4,15
 move t6,s6
blit: addu t0,t2,t7
 lbu t0,0(t0)
 lbu v1,0(t2)
 and t0,t0,t3
 sll v1,v1,8
 or v1,v1,t0
 sll v1,v1,16
 srlv v1,v1,s3
 lw t0,0(t6)
 addu t2,t2,t5
 or t0,t0,v1
 sw t0,0(t6)
 addiu t4,t4,-1
 bne t4,zr,blit
 addiu t6,t6,4
adv: addu s3,s3,s5
 sltiu v0,s3,16
 bne v0,zr,next
 nop
 jal flush
 addiu s3,s3,-16
 j next
 nop
'''
def build():
    """-> bytes for START..END"""
    g=glyphs();w=bytearray();f=bytearray()
    for c in CH:
        adv,rows=g[c];wide=any(r&255 for r in rows)
        w.append(adv|wide<<7);f+=bytes(r>>8 for r in rows)
        if wide:f+=bytes(r&255 for r in rows)
    sym={'WIDTHS':START,'FONT':START,'ROWS':ROWS,'TOP4':TOP*4};src=FRONT+MAIN
    n=len(asm(src,START,sym)[0]);sym.update(WIDTHS=START+n,FONT=START+n+len(w));m,lab=asm(src,START,sym)
    out=m+bytes(w)+bytes(f);print('renderer',n,'+ widths',len(w),'+ font',len(f),'=',len(out),'of',END-START)
    assert len(out)<=END-START
    return out.ljust(END-START,b'\0'),lab
def patch(exe):
    """exe = whole MAIN.EXE -> patched copy, same size"""
    e=bytearray(exe);off=lambda a:a-BASE+0x800
    new,lab=build();e[off(START):off(END)]=new;n=0
    for a in range(BASE,0x80071000,4):
        if START<=a<END: continue
        if struct.unpack_from('<I',e,off(a))[0]==3<<26|(LINE>>2&0x3ffffff): struct.pack_into('<I',e,off(a),3<<26|(lab['line']>>2&0x3ffffff));n+=1
    print('line callers moved:',n);assert n==4 and len(e)==len(exe)
    return bytes(e),lab
if __name__=='__main__': build()
