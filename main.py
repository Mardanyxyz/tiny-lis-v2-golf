import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
w=open(f'/output/{f[:-2]}out','w')
for _ in[0]*next(a):
 d=[]
 for _ in[0]*next(a):x=next(a);j=bisect_left(d,x);d[j:j+1]=x,
 print(len(d),file=w)
