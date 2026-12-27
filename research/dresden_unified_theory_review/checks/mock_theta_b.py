N=41
def mul(a,b):
  c=[0]*N
  for i,x in enumerate(a):
    if x:
      for j,y in enumerate(b[:N-i]): c[i+j]+=x*y
  return c
def inv(a):
  r=[0]*N; r[0]=1
  for k in range(1,N): r[k]=-sum(a[j]*r[k-j] for j in range(1,k+1))
  return r
def poly(d):
  p=[0]*N
  for e,c in d.items():
    if e<N:p[e]+=c
  return p
one=poly({0:1})
def prodf(fn,lo,hi):
  r=one
  for i in range(lo,hi): r=mul(r,fn(i))
  return r
# f(q)=sum q^{n^2}/(-q;q)_n^2
f=[0]*N;phi=[0]*N;psi=[0]*N
for n in range(7):
  den=prodf(lambda i:poly({0:1,i:1}),1,n+1); den=mul(den,den)
  t=mul(poly({n*n:1}),inv(den)); f=[a+b for a,b in zip(f,t)]
  t=mul(poly({n*n:1}),inv(prodf(lambda i:poly({0:1,2*i:1}),1,n+1))); phi=[a+b for a,b in zip(phi,t)]
  if n>=1:
    t=mul(poly({n*n:1}),inv(prodf(lambda i:poly({0:1,2*i-1:-1}),1,n+1))); psi=[a+b for a,b in zip(psi,t)]
neg=lambda a:[c*(-1)**i for i,c in enumerate(a)]
E=prodf(lambda i:poly({0:1,i:-1}),1,N)
E2=prodf(lambda i:poly({0:1,2*i:-1}),1,N)
b=mul(mul(mul(E,E),E),inv(mul(E2,E2)))
print("f",f[:8]);print("b",b[:8])
print("b==2phi(-q)-f:",b==[2*x-y for x,y in zip(neg(phi),f)])
print("b==f+4psi(-q):",b==[x+4*y for x,y in zip(f,neg(psi))])
print("P_f<=4(-1):",sum(c*(-1)**i for i,c in enumerate(f[:5])))
