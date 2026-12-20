import os
from math import gcd,isqrt
def prime(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in(2,3,5,7,11,13,17,19,23,29,31,37):
  if a%n==0:continue
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 c=0
 while 1:
  c+=1;y=2;r=q=g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    z=y
    for _ in range(min(256,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=256
   r*=2
  if g<n:return g
  g=1
  while g==1:z=(z*z+c)%n;g=gcd(x-z,n)
  if g<n:return g
def fac(n,d):
 if n<2:return
 if prime(n):d[n]=d.get(n,0)+1;return
 r=isqrt(n)
 if r*r==n:fac(r,d);fac(r,d);return
 p=rho(n);fac(p,d);fac(n//p,d)
def sig(n):
 d={}
 for p in range(2,50):
  if p*p>n:break
  while n%p==0:d[p]=d.get(p,0)+1;n//=p
 fac(n,d);s=1
 for p,e in d.items():s*=(p**(e+1)-1)//(p-1)
 return s
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];N=[*map(int,open(I+'/'+f).read().split()[1:])]
if len(N)>8 and len(os.sched_getaffinity(0))>1:
 from multiprocessing import Pool
 with Pool()as p:R=p.map(sig,N,1)
else:R=[*map(sig,N)]
open(O+'/'+f[:-2]+'out','w').write('\n'.join(map(str,R)))
