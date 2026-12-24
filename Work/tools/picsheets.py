"""picsheets.py: contact sheets of the DATA.ARC pictures and loose TIMs -> x/sheets"""
import glob,os,sys
from PIL import Image,ImageDraw
sys.path[:0]=['../handoff/tools','menus/tools']
import gfx
B=sorted(glob.glob('x/bmp/*.BMP'))
def sheet(name,L,w,h,c):
    S=Image.new('RGB',(w*c,(h+10)*-(-len(L)//c)),(90,0,90));d=ImageDraw.Draw(S)
    for i,(n,m) in enumerate(L):
        x,y=i%c*w,i//c*(h+10);S.paste(m.convert('RGB').resize((w,h)),(x,y));d.text((x,y+h-1),n,fill=(255,255,0))
    S.save(f'x/sheets/{name}.png')
g={'sys':[],'bg':[],'est':[],'lst':[]}
for f in B:
    n=os.path.basename(f)[:-4]
    if n.startswith('L_') and n[2:4]!='ST': continue
    if n.startswith('S_') and n not in('S_SYSTEM','S_KCET','S_KONAMI','S_AK','S_HM','S_ME','S_SB'): continue
    k='est' if n.startswith('E_') else 'lst' if n.startswith('L_') else 'bg' if n[0] in 'DGM' else 'sys'
    g[k].append((n,Image.open(f)))
sheet('sys',g['sys'],400,190,4);sheet('est',g['est'],260,122,6)
for i in range(0,len(g['bg']),48): sheet('bg%d'%(i//48),g['bg'][i:i+48],260,122,6)
L=[]
for f in sorted(glob.glob('x1/**/*.TI*',recursive=True)):
    try: L.append((os.path.basename(f),gfx.tim(open(f,'rb').read())[0]))
    except Exception as e: print(f,repr(e))
sheet('tim',L,250,170,6);print(len(L))
