import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(a)):
 d=[]
 for _ in range(next(a)):j=bisect_left(d,x:=next(a));d[j:j+1]=x,
 print(len(d),file=w)
