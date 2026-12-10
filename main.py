import os;from bisect import*
I=os.getenv('INPUT_PATH')or'/input/'+os.listdir('/input')[0]
O=os.getenv('OUTPUT_PATH')or'/output/'+I[7:-3]+'.out'
d=map(int,open(I).read().split())
f=open(O,'w')
for _ in[0]*next(d):
 s=[]
 for _ in[0]*next(d):
  x=next(d);j=bisect_left(s,x);s[j:j+1]=x,
 print(len(s),file=f)
