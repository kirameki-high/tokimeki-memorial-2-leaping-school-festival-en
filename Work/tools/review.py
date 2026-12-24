"""review.py: write translations/review.html, Japanese and English side by side, from script_en.tsv."""
import html,os,re
H=os.path.dirname(os.path.abspath(__file__));D=os.path.join(H,'../../translations/')
NM={'SAK':'Akane','SHM':'Homura','SME':'Mei','SHK':'Hikari','SKO':'Kotoko','SKR':'Kaori','SMI':'Miho','SMA':'Maho','SMY':'Miyuki','SKD':'Kaedeko','SKS':'Kasumi','SMK':'Maeka'}
def title(f):
    d=f[-4:]
    if f=='SSTART': return 'October 23: the opening at the arcade'
    if f=='STEST': return 'Test scene left on the disc'
    w=NM.get(f[:3],'Shared scene')
    if d.isdigit() or f[1:5].isdigit():
        d=d if d.isdigit() else f[1:5];return ('October ' if d[:2]=='10' else 'November ')+str(int(d[2:]))+': '+w+(' (short linking lines)' if w[0]=='S' and f!='S1028N' else '')
    return w+(' ending' if f.endswith('END') else ', at home')
T=[l.split('\t') for l in open(D+'script_en.tsv',encoding='utf8').read().split('\n')[1:] if l]
K={r[0][:-4] for r in T};key=lambda f:(f!='SSTART',(re.search('[0-9]{4}',f) or ['9999'])[0],f);S=[(f,title(f)) for f in sorted(K,key=key)]
o=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Scenes so far: Japanese and English</title>
<style>:root{color-scheme:light dark}body{font:16px/1.5 system-ui,sans-serif;max-width:60rem;margin:0 auto;padding:1.5rem 1rem}h2{margin-top:2.5rem}.p{display:grid;grid-template-columns:1fr 1fr;gap:1rem;padding:.6rem 0;border-top:1px solid color-mix(in srgb,currentColor 18%,transparent)}.p div{overflow-wrap:anywhere}.c{background:color-mix(in srgb,currentColor 7%,transparent);padding:.6rem}.j{opacity:.75}@media(max-width:560px){.p{grid-template-columns:1fr;gap:.2rem}}</style>
<h1>Scenes so far</h1><p>Japanese and English side by side. "You" stands for the player's name, and "[nickname]" for the nickname the player picks. Branches follow one another, so after a choice you will see each answer in turn. Shaded rows are choices.</p>''']
o.append('<ul>'+''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t in S)+'</ul>')
for k,t in S:
    o.append(f'<h2 id="{k}">{t}</h2>');pages=[]
    for r in (r for r in T if r[0]==k+'.BIN' and r[2]!='choice_last'):
        cont=pages and r[2]==pages[-1][-1][2] and (r[2]!='line' or r[3][:1]==' ')
        pages[-1].append(r) if cont else pages.append([r])
    for g in pages:
        x=lambda i:'<br>'.join(html.escape((p[i].replace('主人公','You') if i==3 else p[i]).replace('%e','[nickname]').strip(' \u3000')) for p in g)
        o.append(f'<div class="p{" c" if g[0][2]!="line" else ""}"><div class="j" lang="ja">{x(4)}</div><div>{x(3)}</div></div>')
open(D+'review.html','w',encoding='utf8').write('\n'.join(o))
