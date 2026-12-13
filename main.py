from bisect import*
from glob import*
p=glob('/input/*')[0]
t=map(int,open(p).read().split())
f=open(p.replace('in','out'),'w')
for _ in range(next(t)):
 d=[]
 for _ in range(next(t)):
  j=bisect_left(d,x:=next(t));d[j:j+1]=x,
 print(len(d),file=f)
