"""All four movies scroll the same text at the same speed: join their letter masks, close the holes inside words along each row, widen a little, write ALL.raw (320x5000). Run in x/mov."""
from PIL import Image, ImageChops, ImageFilter
u=None
for m in ('AK','HM','ME','SB'):
    a=Image.open(m+'.msk').convert('L');u=a if u is None else ImageChops.lighter(u,a)
W,H=u.size;b=bytearray(u.tobytes())
for y in range(H):          # tall thin false marks at the picture's edges have no neighbours, so they stay thin
    r=[x for x in range(W) if b[y*W+x]]
    for p,q in zip(r,r[1:]):
        if 1<q-p<=14:
            for x in range(p+1,q): b[y*W+x]=110
z=Image.frombytes('L',(W,H),bytes(b));z=ImageChops.lighter(z,z.point(lambda v:110 if v else 0).filter(ImageFilter.MaxFilter(3)))
open('ALL.raw','wb').write(z.tobytes());z.save('ALL.pgm')
