import os
from bisect import*
i='/input/'
f=os.listdir(i)[0]
s=map(int,open(i+f).read().split())
r=[]
for _ in range(next(s)):
 d=[]
 for x in [next(s)for _ in range(next(s))]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 r+=str(len(d)),
open('/output/'+f[:-2]+'out','w').write('\n'.join(r)+'\n')
