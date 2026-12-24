"""draft.py NAME...: turn draft/NAME into translations/NAME.txt.
Speaker codes at line start (P: H: M: A: ...) become labels; a leading space means a continuation line (4 spaces after a label, 1 inside a thought).
A last choice that repeats the line before it (choice_last) is filled in by itself."""
import sys,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..')
C={'P':'主人公','H':'Homura','M':'Mei','A':'Akane','G':'Gramps','O':'Pops','T':'Tojo','S':'Sakunoshin','B':'Bakuretsuzan','R':'Rei','K':'Hikari','Ko':'Kotoko','My':'Miyuki','Mi':'Shirayuki','Kr':'Kaori','Mk':'Maeka','Kd':'Kaedeko','Tk':'Takumi','Ju':'Junichiro','Ks':'Kasumi','N':'Saki','F':'Fubuki','Na':'Natsumi','?':'???'}
rows=[l.rstrip('\n').split('\t') for l in open(R+'/handoff/script_jp.tsv',encoding='utf8')][1:]
def expand(L):
    out=[];th=False
    for l in L:
        m=re.match(r'(\?|[A-Z][a-z]?): ',l)
        if m and m[1] in C: l=C[m[1]]+l[len(m[1]):]
        if l[:1]==' ': l=(' ' if th else '    ')+l.strip()
        else: th=l[:1]=='('
        out.append(l)
    return out
if __name__=='__main__':
    for n in sys.argv[1:]:
        J=[r for r in rows if r[0]==n+'.BIN'];D=expand(open(f'{R}/Work/draft/{n}',encoding='utf8').read().rstrip('\n').split('\n'));o=[];k=0
        for i,r in enumerate(J):
            if r[2]=='choice_last' and i and J[i-1][7]==r[7] and J[i-1][2]!='line' : o.append(o[-1]);continue
            if k<len(D): o.append(D[k]);k+=1
        o+=D[k:]
        open(f'{R}/translations/{n}.txt','w',encoding='utf8').write('\n'.join(o)+'\n');print(n,len(o),'of',len(J))
