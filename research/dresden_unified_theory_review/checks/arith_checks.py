from fractions import Fraction as F
from math import gcd
from sympy import factorint, isprime, legendre_symbol as L
pr=lambda n: factorint(n)
print("1 closing spans v5:",{n:pr(n) for n in (260,780,1820,2920,7280,11960,18980,37960,58240)})
print("2 365%20,584%20:",365%20,584%20,"orbits",20//gcd(365,20),20//gcd(584,20))
# K-elim A=M+1 and star anchor, exhaustive small
ok=all(((X%M - X%(M+1))%(M+1))==X//M for M in range(2,60) for X in range(M*(M+1)))
print("3 K-elim A=M+1 exhaustive M<60:",ok)
bad=0
for M in range(2,40):
  for c in range(1,5):
    for e in (1,-1):
      A=c*M+e
      if A<2: continue
      for X in range(M*A):
        if (e*c*(X%M - X%A))%A != X//M: bad+=1
print("  star anchor A=cM+e, K=ec(r-s) failures:",bad)
print("  20^-1 mod 13 =",pow(20,-1,13), "  (s-r)*2 mod13 == X//20 for X<260:",all(((X%13-X%20)*2)%13==X//20 for X in range(260)))
sols=[(x,y,z) for z in range(70) for x in range(70) for y in [69-x-z] if y>=0 and 178*x+177*y+148*z==11960]
print("4 census total 11960:",sols,"lunations",[6*x+6*y+5*z for x,y,z in sols])
s2=[(x,y,z) for z in range(70) for x in range(70) for y in [69-x-z] if y>=0 and 178*x+177*y+148*z==11959]
print("  census total 11959:",s2,"lunations",[6*x+6*y+5*z for x,y,z in s2])
print("  53*177+9*148+7*178 =",53*177+9*148+7*178)
# saros / inex with declared mean constants as exact rationals (Meeus-style)
syn=F(29530588853,10**9); dra=F(27212220817,10**9)
print("5 223 syn =",float(223*syn)," 358 syn/dra =",float(358*syn/dra)," 223 syn/dra=",float(223*syn/dra))
T=1655*syn; print("  1655 syn =",T," in draconic:",T/dra,"=",float(T/dra)," residual days vs 1796 drac:",float(T-1796*dra))
print("6 89 mod12",89%12," star-number primes = p≡±1 mod12 check p<500:",all(((any((6*n*(n-1)+1)%p==0 for n in range(p)))==(p%12 in(1,11))) for p in range(5,500) if isprime(p)))
print("  260 dark primes:",pr(260))
print("7 mod5:",{n:n%5 for n in (584,364,819,11959,260,365,2920,11960,18980,177,178,148,1820)})
print("8 11959 prime?",isprime(11959),pr(11959),"  6586",pr(6586)," 6585%37",6585%37," 18980%37",18980%37, " 11960/260",11960/260)
print("9 1820",pr(1820),"gcd",gcd(30030,1820)," 1366560",pr(1366560),[1366560//d for d in (584,260,365,18980,37960)], 9*144000+9*7200+16*360)
print("10 Sigma check: 177",pr(177)," 178",pr(178)," 148",pr(148))
print("11 lcm(24,60,120,168)",__import__('math').lcm(24,60,120,168)," 30030/210",30030/210)
# 3-SAT psi1 claim: subset sums of {1..n} distinct?
from itertools import combinations
for n in range(1,7):
  sums=[sum(c) for k in range(n+1) for c in combinations(range(1,n+1),k)]
  print("12 n=%d 2^n=%d distinct degrees=%d"%(n,2**n,len(set(sums))))
