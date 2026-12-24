import sys
S=sys.argv[1];m={'r':'right','l':'left','u':'up','d':'down','O':'circle','T':'triangle','X':'cross','S':'start'}
seq='d'+'r'*9+'O'+'O'+'drrrrO'+'ullllO'+'drO'+'ulO'+'#'+'l'*9+'O'+'#'+'rrrrO'+'dO'+'llllO'+'u'+'r'*8+'O'+'#'+'X#'+'S#'
o=['run=2700','tap=start:6:600','save=%s/mt_title'%S,'tap=circle:6:500'];k=0
for c in seq:
    if c=='#': k+=1;o.append('shot=%s/n1%d.png'%(S,k))
    else: o.append('tap=%s:4:20'%m[c])
o+=['save=%s/mt_name'%S,'tap=circle:6:400','look=80072924:4','shot=%s/n21.png'%S]
for i in range(22,29): o+=['tap=circle:6:400','shot=%s/n%d.png'%(S,i)]
print('\0'.join(o),end='')
