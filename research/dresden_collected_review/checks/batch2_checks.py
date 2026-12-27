"""Exact-integer checks for the second batch (poster, Carapace spec Nov 27,
Cosmic Turtle session Mar 9, June 10 processor paper, Turtle CRT workbench).
Integers and Fractions only. Run: python3 -I batch2_checks.py"""
from fractions import Fraction as Fr
from math import gcd, prod
from functools import reduce
def lcm(a,b): return a//gcd(a,b)*b
def inv(a,m): return pow(a,-1,m)
P=[]; F=[]
def chk(name, cond, detail=""):
    (P if cond else F).append(name); print(("PASS " if cond else "FAIL ")+name+(" :: "+str(detail) if detail else ""))
def info(name, detail): print("INFO "+name+" :: "+str(detail))

P19=9699690; P23=P19*23; base=(3,5,7,13); shadow=(2,11,17,19)
M1=prod(base); M2=prod(shadow); N=314159
chk("M1=1365, M2=7106, P19, P23", (M1,M2,M1*M2,P23)==(1365,7106,9699690,223092870))
# --- poster worked example
true_b=tuple(N%m for m in base); true_s=tuple(N%m for m in shadow)
chk("exact residues base (2,4,6,1) shadow (1,10,16,13), mod 23 = 2", (true_b,true_s,N%23)==((2,4,6,1),(1,10,16,13),2))
post_b=(1,4,3,10); post_s=(1,9,11,5)   # as printed on the poster image
diff=sum(a!=b for a,b in zip(true_b+true_s,post_b+post_s))
chk("poster differs on 6 of 8 lanes", diff==6, diff)
carapace_transcribed_s=(1,9,5,5)
chk("Carapace line 104 transcribes poster shadow as (1,9,5,5); poster prints (1,9,11,5)", carapace_transcribed_s!=post_s)
M11=P19//11
chk("M_11 = 881,790 = 11*80,162 + 8; inverse mod 11 = 7 (poster prints 4)", M11==881790 and M11%11==8 and inv(M11%11,11)==7)
chk("poster term 9*881,790*4 = 31,744,440 (its own arithmetic)", 9*881790*4==31744440)
chk("poster total 164,510,340 mod P19 = 9,315,300", 164510340%P19==9315300)
def crt(res,mods):
    M=prod(mods); return sum(r*(M//m)*inv(M//m,m) for r,m in zip(res,mods))%M
Xpost=crt(post_b+post_s, base+shadow)
info("the poster's printed 8-lane vector is the state of N", Xpost)
# try to reproduce 164,510,340 from the printed residues
lanes=base+shadow; res=post_b+post_s
terms=[r*(P19//m)*inv((P19//m)%m,m) for r,m in zip(res,lanes)]
info("raw sum of printed residues with correct inverses", sum(terms))
t2=list(terms); i11=lanes.index(11); t2[i11]=9*881790*4
info("same, with the poster's lane-11 term 31,744,440", sum(t2))
# corrected instance
r1=N%M1; r2=N%M2; K=((r2-r1)*inv(M1,M2))%M2
chk("inv(1365 mod 7106)=177; 177*1365 = 241,605 = 34*7106+1", inv(M1,M2)==177 and 177*1365==241605==34*7106+1)
chk("inv(15 mod 77)=36", inv(15,77)==36)
chk("r1=209, r2=1,495, K=230, 209+230*1365=314,159", (r1,r2,K)==(209,1495,230) and r1+K*M1==N)
raw9=sum(r*(P23//m)*inv((P23//m)%m,m) for r,m in zip(true_b+true_s+(N%23,),base+shadow+(23,)))
chk("nine-lane raw CRT sum 8,700,936,089 reduces to 314,159 mod P23", raw9==8700936089 and raw9%P23==N, raw9)
chk("sqrt(P19) lies between 3,114 and 3,115 (1365 < it < 7106)", 3114**2<=P19<3115**2)
# Colony / sisters
phi=sum(1 for x in range(30030) if gcd(x,30030)==1)
chk("phi(30,030)=5,760, void 24,270", phi==5760 and 30030-phi==24270)
chk("5,760/30,030 rounds to 19.18 percent", Fr(1918,10000)<=Fr(5760,30030)<Fr(1919,10000))
cnt=sum(1 for a in range(77) for b in range(143) if a%11==b%11)
chk("(77,143): 1,001 of 11,011 pairs agree mod 11", cnt==1001 and 77*143==11011)
chk("30,030/11 = 2,730", 30030//11==2730 and 30030%11==0)
# Section 4 calendrical instance
chk("360=-5, 365=0, 576=-8, 584=0 mod 73", (360%73,365%73,576%73,584%73)==(73-5,0,73-8,0))
chk("37,960 = 104*365 = 65*584 = 146*260 = 2,920*13", 37960==104*365==65*584==146*260==2920*13)
chk("Venus table cumulative stations 236, 326, 576, 584 (intervals 236,90,250,8)", [236,236+90,236+90+250,236+90+250+8]==[236,326,576,584])
chk("grains are the cofactors of 73: 365/73=5, 584/73=8, gcd(365,584)=73", (365//73,584//73,gcd(365,584))==(5,8,73))
chk("5*584 = 8*365 = 2,920 = 40*73", 5*584==8*365==2920==40*73)
# Theorem 10 as literally stated at M=72
for c in (5,8):
    for e in (1,-1):
        A=c*72+e
        ok=(72*(-e*c))%A==1%A
        Ks=all(((((r+72*K)%A)-r)*(-e*c))%A==K for K in range(A) for r in range(0,72,7))
        info(f"Thm10 frame M=72, grain {c}, eps {e:+d}: anchor A", (A, "inverse -eps*c holds" if ok else "inverse fails", "K exact" if Ks else "K fails"))
# Venus corrections
chk("33,280 = 57*584 - 8; 35,620 = 61*584 - 4 = 68,900 - 33,280", 33280==57*584-8 and 35620==61*584-4==68900-33280)
def lc(n):
    out=[]
    for p in (7200,360,20): out.append(n//p); n%=p
    return out+[n]
chk("long counts: 33,280 = 4.12.8.0, 68,900 = 9.11.7.0, 35,620 = 4.18.17.0", (lc(33280),lc(68900),lc(35620))==([4,12,8,0],[9,11,7,0],[4,18,17,0]))
chk("33,280, 35,620, 68,900 are whole Tzolkins (128, 137, 265 x 260)", (33280//260,35620//260,68900//260)==(128,137,265) and all(x%260==0 for x in (33280,35620,68900)))
chk("57 + 61 = 118 Venus cycles; 118*584 - 12 = 68,900", 118*584-12==68900)
# Theorem 5 / orbits
chk("gcd(177,P19)=3 and 3 does not divide 314,159; period 3,233,230; 59 windings", gcd(177,P19)==3 and N%3!=0 and P19//3==3233230 and 177*3233230//P19==59)
tw=[t for t in range(1155) if (5*t)%1155==0]
info("twin system: step v with gcd(v,1155)=5 from N0=0 annuls at", tw)
chk("Thm 7: 69 single-lane errors = sum(m-1)", sum(m-1 for m in lanes)==69)
chk("59,000/59 = 1,000; 59 coprime to P19", 59000//59==1000 and gcd(59,P19)==1)
chk("7,105*177 = 1,257,585; 7,106*177 = 1,257,762; 7,105*1,365 = 9,698,325", (7105*177,7106*177,7105*1365)==(1257585,1257762,9698325))
chk("19*P19 = 184,294,110 bounds the direct-CRT products (measured 165,405,240 below it)", 19*P19==184294110 and 165405240<184294110)
chk("P19 mod 23 = 15", P19%23==15)
# Theorem 11 worked call
X=30031; b=242; h=b//gcd(30030,b)
chk("X=30,031: r=1, K=1, target 242 -> 23, sister 121 -> 23, h=11", (X%30030,X//30030,X%242,X%121,h)==(1,1,23,23,11))
# Theorem 10 receipt count (same figure as the exposition)
cnt=sum(36*(c*36+e) for c in (1,2,5,8) for e in (1,-1))
chk("Thm 10 receipt: 8 anchors at M=36 give 41,472 states, not 43,552", cnt==41472, cnt)
# cross-tray diagnostic
chk("143*47 = 6,721 = 32*210+1", 143*47==6721==32*210+1)
for ch,q,cls in ((143356785,1002495,165),(2390580621,16717347,87)):
    chk(f"{ch} = 143*{q}; class {cls} = 47*(change mod 210) mod 210", ch==143*q and q%210==cls and (47*(ch%210))%210==cls, ch%210)
chk("roots of 1 mod 143 = {1,12,131,142}", sorted(x for x in range(143) if x*x%143==1)==[1,12,131,142])
chk("pooled with the Safe Basis: lcm(30,030,37,73,143)=81,111,030; with 145: 2,352,219,870; ratio 29", reduce(lcm,(30030,37,73,143))==81111030 and reduce(lcm,(30030,37,73,145))==2352219870 and 2352219870==29*81111030)
# --- Workbench
chk("gcd(30,030, 7,106)=22; lcm = 9,699,690", gcd(30030,7106)==22 and lcm(30030,7106)==P19)
chk("half-turn: 15,015/30,030 = 3,553/7,106; joint state 4,849,845", Fr(15015,30030)==Fr(3553,7106) and 4849845%30030==15015 and 4849845%7106==3553)
chk("Fit poster shell r=13,859, s=1,495 is N=314,159 (both 21 mod 22)", N%30030==13859 and N%7106==1495 and 13859%22==21 and 1495%22==21)
chk("phaseJoin: seam 22, two alignments per joint cycle (gcd(22,1365-323)=2)", gcd(22,1365-323)==2)
chk("step 177 cannot reach an alignment from 314,159 (gcd(4,849,845,177)=3, 3 does not divide it)", gcd(4849845,177)==3 and N%3!=0)
chk("121 preset: sister marks 6+22K mod 121 for K=0..10; K=5 -> 116", [ (6+30030*K)%121 for K in range(11)]==[6,28,50,72,94,116,17,39,61,83,105])
chk("30,030 mod 121 = 22", 30030%121==22)
K=((6-1)%30031); chk("StarLift preset (30,031 = M+1, s=1): K=5, X=150,156", K==5 and (6+5*30030)%30031==1)
chk("30,031 = 59*509 and 177 = 3*59: gcd(177,30,031) = 59", 30031==59*509 and gcd(177,30031)==59)
A=60061; chk("Order-34 preset: 60,061 = 2*30,030+1 = 17*3,533; K = 2*(6-30,034) mod 60,061 = 5; reads 12 mod 34", A==2*30030+1==17*3533 and (2*(6-30034))%A==5 and (6+5*30030)%34==12)
# --- Cosmic Turtle
chk("gcd(20,365)=5; Calendar Round lcm(260,365)=18,980=52*365=73*260 (13*20*365=94,900)", gcd(20,365)==5 and lcm(260,365)==18980==52*365==73*260 and 13*20*365==94900)
chk("365 mod 20 = 5: four year-bearer day signs", 365%20==5 and 20//gcd(20,365)==4)
chk("first-batch stride 65 also moves the 20-lane by 5 (65 mod 20 = 5)", 65%20==5)
chk("solar year / lunation = 365.2422/29.5306 lies between 12 and 13", 12*295306<3652422*10//10<13*295306)
chk("101 + 2 = 103", 101+2==103)
# --- June 10 paper
cnt=sum(1 for n in range(30030) if all(n%p not in (0,(-2)%p) for p in (2,3,5,7,11,13)))
info("oracle 'n not 0 or -2 mod any basis prime' marks", cnt)
chk("paper's marked count 4,950 is 165/1001 = 16.484 percent of 30,030", Fr(4950,30030)==Fr(165,1001))
Nn=30030
def grover1(Mk):
    a_m=Fr(2*(Nn-2*Mk),Nn)+1; a_u=Fr(2*(Nn-2*Mk),Nn)-1
    return Mk*a_m**2/(Mk*a_m**2+(Nn-Mk)*a_u**2)
for Mk in (4950,cnt):
    info(f"one exact Grover step from {Mk}/30,030", (grover1(Mk), "= %.5f"%float(0) if False else ""))
pp=Fr(87560550,96614430); info("paper's P(1) = 87,560,550/96,614,430 reduces to", pp)
chk("Lords-of-the-Night 9 = 3^2: 9 does not divide 30,030; reduced precision h = 3", 30030%9!=0 and 9//gcd(30030,9)==3)
chk("20-day month: 20 does not divide 30,030; h = 2 (the mod-5 lane alone reads 5 of 20)", 30030%20!=0 and 20//gcd(30030,20)==2)
chk("13-night reading would sit on lane 13 directly (13 | 30,030)", 30030%13==0)
periods={"tzolkin":260,"tun":360,"haab":365,"venus":584,"mars":780,"819":819,"5 venus":2920,"eclipse":11960,"CR":18980,"GC":37960,"148":148,"177":177,"178":178,"33280":33280,"35620":35620,"68900":68900}
chk("no codex period in this list is divisible by 11", all(v%11 for v in periods.values()), {k:v%11 for k,v in periods.items()})
chk("rails/void: 5,760 units = 19.18 percent (paper says about 28 percent rails)", Fr(5760,30030)<Fr(28,100))
print(f"\n{len(P)} PASS, {len(F)} FAIL"); print("FAIL list:",F)
# --- Theory of the One docs/WINDING_ENGINE.md (commit 68f4c82, 2 Dec 2026) schedule table
print("\n# repo schedule table")
P2=[]
chk("lcm(36,35)=1,260; 1,260 mod 74 = 2", lcm(36,35)==1260 and 1260%74==2)
chk("lcm(72,71)=5,112; 5,112 mod 584 = 440", lcm(72,71)==5112 and 5112%584==440)
chk("lcm(144,145,77)=1,607,760; mod 1,001 = 154", reduce(lcm,(144,145,77))==1607760 and 1607760%1001==154)
def readable(b,obs): 
    Pm=reduce(lcm,obs); return Pm%b==0
sch={}
for s1 in (37,35):
    for s2 in (73,71):
        for s3 in (145,143):
            loc=(readable(74,(36,s1)),readable(584,(72,s2)),readable(1001,(144,s3,77)))
            noloc77=readable(1001,(144,s3))
            sch[(s1,s2,s3)]=(all(loc),noloc77)
chk("with the 77 reading, only (37,73,143) serves all three targets locally", [k for k,v in sch.items() if v[0]]==[(37,73,143)], sch)
chk("without the 77 reading, no choice serves 1,001 locally (Carapace/exposition wording)", not any(v[1] for v in sch.values()))
chk("Venus boundaries 0,236,326,576,584 read (11,13) = (0,0),(5,2),(7,1),(4,4),(1,12)", [(x%11,x%13) for x in (0,236,326,576,584)]==[(0,0),(5,2),(7,1),(4,4),(1,12)])
chk("584 = 12 mod 143 and 12^2 = 1 mod 143 (584 = +1 mod 11, -1 mod 13)", 584%143==12 and 144%143==1)
print(f"\nTOTAL {len(P)} PASS, {len(F)} FAIL")
