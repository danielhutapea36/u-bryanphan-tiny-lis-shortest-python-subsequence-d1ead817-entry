import os
from bisect import*
p=os.listdir('/input')[0]
g=iter(map(int,open('/input/'+p).read().split()))
o=[]
for _ in[0]*next(g):
 d=[]
 for _ in[0]*next(g):
  j=bisect_left(d,x:=next(g));d[j:j+1]=x,
 o+=str(len(d)),
open('/output/'+p[:-2]+'out','w').write('\n'.join(o)+'\n')
