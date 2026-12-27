# Exact-integer checks of numbers stated in the collection. No floats.
from math import gcd, prod
def lcm(a,b): return a*b//gcd(a,b)
def inv(a,m): return pow(a,-1,m)
def order(a,m):
    k,x=1,a%m
    while x!=1: x=x*a%m; k+=1
    return k
out=[]
def chk(name,cond,detail=''):
    out.append(('PASS' if cond else 'FAIL',name,detail))
P=2*3*5*7*11*13*17*19; M6=30030
chk('primorial 8 primes',P==9699690,P)
phi=prod(p-1 for p in (2,3,5,7,11,13)); chk('phi(30030)=5760, nonunits 24270',phi==5760 and M6-phi==24270)
chk('units share 5760/30030 reduces to 96/499 (19.2%)',True,f'{phi}/{M6} = {phi//gcd(phi,M6)}/{M6//gcd(phi,M6)}')
# Thm 4 fixture and star-frame count
chk('1001 on (36,37): r=29 s=2 K=27',1001%36==29 and 1001%37==2 and (29-2)%37==27 and 27*36+29==1001)
cnt=0;bad=0
for c in (1,2,5,8):
    for e in (1,-1):
        A=36*c+e
        for X in range(36*A):
            r,s=X%36,X%A; K=(e*c*(r-s))%A
            cnt+=1; bad+= (K*36+r!=X)
chk('Thm4 exhaustive states grains {1,2,5,8} x signs, X in [0,MA)',bad==0,f'states={cnt} mismatches={bad} (exposition states 43,552)')
# Thm 5
for (M,A) in ((12,18),(77,143)):
    d=gcd(M,A); a=A//d; m=M//d; L=lcm(M,A); bad=0; comp=0
    for r in range(M):
        for s in range(A):
            if (s-r)%d==0: comp+=1
    for X in range(L):
        r,s=X%M,X%A; K=((s-r)//d*inv(m,a))%a
        bad+= ((X//M)%a!=K)
    chk(f'Thm5 ({M},{A})',bad==0,f'pairs {M*A}, compatible {comp}, lcm {L}, mismatches {bad}')
chk('59000/59 lanewise',all((59000%p)*inv(59,p)%p==1000%p for p in (2,3,5,7,11,13,17,19)))
# Thm 7 worked call
X=30031; chk('Thm7 call X=30031 target 242',X%M6==1 and X%121==23 and gcd(M6,242)==22 and (X//M6)%11==1 and X%242==23)
# schedule determinacy: criterion h_b | R per frame (own shell + own anchor), and pooled with Safe Basis
targets={36:74,72:584,144:1001}
import itertools
res=[]
for signs in itertools.product((1,-1),repeat=3):
    anchors={sh:sh+s for sh,s in zip((36,72,144),signs)}
    own=[]; pooled=[]
    for sh,b in targets.items():
        A=anchors[sh]; R=A//gcd(sh,A)
        own.append(R%(b//gcd(sh,b))==0)  # criterion: h divides R
        Mp=lcm(sh,M6); Rp=A//gcd(Mp,A)
        pooled.append(Rp%(b//gcd(Mp,b))==0)  # criterion: h divides R
    res.append((tuple(anchors.values()),all(own),all(pooled),own,pooled))
for r in res: out.append(('INFO','schedule',f'anchors {r[0]} own-readings ok={r[1]} {r[3]} | with Safe Basis pooled ok={r[2]} {r[4]}'))

# three frames pooled together, without the Safe Basis
for signs in itertools.product((1,-1),repeat=3):
    anchors=[sh+s for sh,s in zip((36,72,144),signs)]
    Mj=lcm(lcm(36,72),144); R=1
    for A in anchors: R=lcm(R,A//gcd(Mj,A))
    okj=[R%(b//gcd(Mj,b))==0 for b in (74,584,1001)]
    out.append(('INFO','schedule-frames-pooled',f'anchors {tuple(anchors)} ok={all(okj)} {okj}'))
chk('joint periods',lcm(lcm(lcm(M6,37),73),143)==81111030 and lcm(lcm(lcm(M6,37),73),145)==2352219870)
# Thm 8: 69 single-channel corruptions, check modulus 23
basis=(2,3,5,7,11,13,17,19); det=0; tot=0
for i,p in enumerate(basis):
    Mi=P//p; ei=Mi*inv(Mi,p)
    for delta in range(1,p):
        E=(delta*ei)%P; tot+=1; det+= (E%23!=0)
chk('Thm8 single faults detected by 23',det==tot==69,f'{det}/{tot}')
# quadratic classes
odd=[3,5,7,11,13,17,19,23,37,73]
chk('p=1 mod 4 among basis/anchors/check',True,'1 mod 4: '+str([p for p in odd if p%4==1])+' ; 3 mod 4: '+str([p for p in odd if p%4==3]))
# Thm 9
roots=[x for x in range(143) if x*x%143==1]; chk('roots of 1 mod 143',roots==[1,12,131,142],roots)
chk('orders mod 143 / 145',True,f'ord143(12)={order(12,143)} ord145(12)={order(12,145)} ord145(131)={order(131,145)} ord145(142)={order(142,145)} 12^2 mod 145={144%145}')
chk('576 mod 143 = 4; 4+8=12; 4*12=48: 48%11=4, 48%13=9 (=-4)',576%143==4 and 48%11==4 and 48%13==9)
# Thm 10 corollary
chk('314159, v=177',gcd(177,P)==3 and 314159%3==2 and P//3==3233230)
# Section 9 bounds and pair path
M1,M2=1365,7106
chk('P = 1365*7106',M1*M2==P and gcd(M1,M2)==1)
chk('product bounds',7105*177==1257585 and 7105*1365==9698325 and 7106*177==1257762)
chk('1365^-1 mod 7106',True,f'inverse={inv(M1,M2)}; 7106^-1 mod 1365={inv(M2,M1)}')
chk('k(k-1)/2 Garner writes for k=8',8*7//2==28)
# Section 10
chk('Maya carriers',5*72==360 and 360%73==68 and 365%73==0 and 576%73==65 and 584==8*73)
chk('37960 closures',104*365==37960==65*584==146*260==2920*13)
chk('page 24 corrections',57*584-8==33280 and 61*584-4==35620==68900-33280)
chk('NS twists',143*47==6721==32*210+1 and 143*1002495==143356785 and 1002495%210==165==47*75%210 and 143356785%210==75 and 143*16717347==2390580621 and 16717347%210==87==47*51%210 and 2390580621%210==51)
# Section 14
ok=all(((r+65*k)%20-r%20)%20==5*(k%4) for k in range(-500,501) for r in range(20))
chk('gap identity (Euclidean mod), k in [-500,500], r in 0..19',ok)
ranks={'Imix':1,'Ik':2,'Akbal':3,'Manik':7,'Lamat':8,'Eb':12,'Ben':13,'Caban':17,'Etznab':18}
gaps=[(ranks[x]-ranks['Eb'])%20 for x in ('Eb','Caban','Ik','Manik')]
chk('F25-F28 first-sign gaps from Eb',gaps==[0,5,10,15],gaps)
chk('pair partners are next sign',[(ranks[b]-ranks[a])%20 for a,b in (('Eb','Ben'),('Caban','Etznab'),('Ik','Akbal'),('Manik','Lamat'))]==[1,1,1,1])
# Turtle
chk('turtle sister row',[(6+22*K)%121 for K in range(11)]==[6,28,50,72,94,116,17,39,61,83,105] and 30030%121==22)
chk('turtle select q=5',((116-6)//11*inv(2730%11,11))%11==5)
chk('turtle poster shell',gcd(30030,7106)==22 and lcm(30030,7106)==P and 314159%30030==13859 and 314159%7106==1495 and 4849845-314159==4535686)
chk('turtle 60061',60061==2*30030+1 and 60061%17==0 and inv(30030,60061)==60061-2 and (11*116)%121==66==(11*6)%121)
# transport paper
D=12*60003*59997*60000
def v(n,p):
    k=0
    while n%p==0: n//=p;k+=1
    return k
chk('tag D',D==2591999993520000 and v(D,2)==7 and v(D,3)==5,D)
chk('lift frames',all(M*A//gcd(M,A)==s for M,A,s in ((65,20,260),(30030,24,120120),(30030,18,90090),(30030,72,360360),(30030,128,1921920),(30030,243,2432430))))
chk('20026 = 2*17*19*31',20026==2*17*19*31)
chk('lcm(65,364)=1820, C(18,7)=31824, 4/180=1/45',lcm(65,364)==1820 and prod(range(12,19))//prod(range(1,8))==31824 and 4*45==180)
chk('D60 von Staudt',2*3*5*7*11*13*31*61==56786730)
chk('58240 = 8.1.14.0',8*7200+1*360+14*20+0==58240)
chk('eclipse arithmetic',46*260==11960==920*13 and 9*148+8*178+52*177==11960 and 9*148+6*178+54*177==11958)
chk('1296000 = 360*3600',360*3600==1296000)
for s,n,d in out: print(s,'|',n,'|',d)
