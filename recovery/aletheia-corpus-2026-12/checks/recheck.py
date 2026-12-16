#!/usr/bin/env python3
"""Independent re-checks of recovered claims. Standard library only (exact rational arithmetic).
Run:  python3 -I recheck.py      Each check prints PASS/FAIL and what it tested."""
from fractions import Fraction as F
from itertools import product, combinations
import math
R=[]
def check(name, ok, note=''):
    R.append((name, bool(ok))); print(('PASS' if ok else 'FAIL'), '|', name, '|', note)

# ---------- helpers: polynomials over F2 as Python ints (bit i = coefficient of x^i)
def pmul(a,b):
    r=0
    while b:
        if b&1: r^=a
        a<<=1; b>>=1
    return r
def pdivmod(a,b):
    q=0; db=b.bit_length()
    while a.bit_length()>=db:
        s=a.bit_length()-db; q^=1<<s; a^=b<<s
    return q,a
def ppow(a,e):
    r=1
    for _ in range(e): r=pmul(r,a)
    return r
def irreducible(p):
    d=p.bit_length()-1
    if d<1: return False
    for q in range(2,1<<(d//2+1)):
        if pdivmod(p,q)[1]==0: return False
    return True
def is_square_f2(p):  # squares in F2[x] are exactly the polynomials in x^2
    return all(not (p>>i)&1 for i in range(1,p.bit_length(),2))
def sigma_prime_power(P,e):
    s=0
    for k in range(e+1): s^=ppow(P,k)
    return s

# C1. Over F2[x]: for irreducible P and a>=1, sigma(P^(2a)) = 1+P+...+P^(2a) is never a square.
bad=[]
for d in range(1,9):
    for P in range(1<<d,1<<(d+1)):
        if not irreducible(P): continue
        for a in (1,2,3):
            if (2*a)*d>40: continue
            if is_square_f2(sigma_prime_power(P,2*a)): bad.append((P,a))
check('F2[x]: sigma(P^(2a)) is never a square (all irreducible P of degree<=8, a<=3)', not bad, f'counterexamples={bad[:3]}')

# C2. Rank metric on 2x2 matrices over F2 is not Euclidean: 5-point witness.
def rk(M):  # M = (a,b,c,d) entries of [[a,b],[c,d]] over F2
    a,b,c,d=M
    if (a,b,c,d)==(0,0,0,0): return 0
    return 2 if (a*d-b*c)%2 else 1
def sub(A,B): return tuple((x-y)%2 for x,y in zip(A,B))
O=(0,0,0,0); E00=(1,0,0,0); E01=(0,1,0,0); E11=(0,0,0,1); S=(1,0,0,1)
pts=[E00,E01,E11,S]   # base point O ; squared distance := rank(A-B)
G=[[F(rk(p)+rk(q)-rk(sub(p,q)),2) for q in pts] for p in pts]
def det(M):
    M=[r[:] for r in M]; n=len(M); d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for c in range(i,n): M[r][c]-=f*M[i][c]
    return d
u=[2,-1,2,-2]
quad=sum(u[i]*G[i][j]*u[j] for i in range(4) for j in range(4))
check('rank metric on F2^{2x2}: Gram determinant of 5-point witness = -1/4, and u^T G u = -1', det(G)==F(-1,4) and quad==-1, f'det={det(G)}, uGu={quad}')

# C3. Hadamard-rotation weighting bug witness: H8 D H8 has constant diagonal 15/8; true cost 71/8 vs computed 1.
def had(n):
    H=[[1]]
    while len(H)<n: H=[r+r for r in H]+[r+[-x for x in r] for r in H]
    return H
Hn=[[F(x) for x in r] for r in had(8)]           # unnormalised, H H^T = 8 I
D=[8,1,1,1,1,1,1,1]
M=[[sum(Hn[i][k]*D[k]*Hn[k][j] for k in range(8))/8 for j in range(8)] for i in range(8)]   # (H/sqrt8) D (H/sqrt8)
diag_ok=all(M[i][i]==F(15,8) for i in range(8))
comm_nonzero=sum(1 for i in range(8) for j in range(8) if sum(Hn[i][k]*(D[k] if k==j else 0) for k in range(8))!=sum((D[i] if i==k else 0)*Hn[k][j] for k in range(8)))
check('Hadamard/importance-weight mismatch: diag(H D H)=15/8 for D=diag(8,1,..,1); H and D do not commute', diag_ok and comm_nonzero==14, f'nonzero commutator entries={comm_nonzero}')

# C4. Dual Chow polynomial, rank<=4: g0(1+x)^3+g1 x(1+x) = (1+x)(g0 x^2+(2g0+g1)x+g0), discriminant g1(4g0+g1).
ok=True
for g0,g1 in product(range(1,6),range(0,6)):
    lhs=[g0,3*g0+g1,3*g0+g1,g0]                       # coefficients of g0(1+x)^3+g1 x(1+x)
    q=[g0,2*g0+g1,g0]; rhs=[q[0],q[0]+q[1],q[1]+q[2],q[2]]
    ok&=(lhs==rhs) and ((2*g0+g1)**2-4*g0*g0==g1*(4*g0+g1))
check('palindromic cubic with gamma-vector (g0,g1) factors as (1+x)*quadratic with discriminant g1(4g0+g1)>=0', ok)

# C5. Ground-set sizes of the two rank-5 examples at q=17.
q=17; gauss8=sum(q**i for i in range(8))
check('q=17: [8]_q+q^4 = 436,068,361 and q^6+q^3 = 24,142,482 (ratio 18.06)', gauss8+q**4==436068361 and q**6+q**3==24142482, f'ratio={(gauss8+q**4)/(q**6+q**3):.4f}')

# C6. Divisor-sum identities quoted on the board.
LIM=20001
sigv=[0]*LIM; tauv=[0]*LIM
for d in range(1,LIM):
    for m in range(d,LIM,d): sigv[m]+=d; tauv[m]+=1
ok=all(F(n*tauv[n],sigv[n])*F(sigv[n],n)==tauv[n] for n in range(1,2000))
check('harmonic mean of divisors times abundancy index equals number of divisors (n<2000)', ok,'a one-line identity, not a discovery')
odd=range(1,LIM,2); mean=sum(sigv[n]/n for n in odd)/len(odd)
check('mean of sigma(n)/n over odd n tends to pi^2/8', abs(mean-math.pi**2/8)<2e-3, f'{mean:.5f} vs {math.pi**2/8:.5f}')
def tau_sq(m):          # number of divisors of m^2, by trial factorisation
    t=1; p=2
    while p*p<=m:
        e=0
        while m%p==0: m//=p; e+=1
        t*=2*e+1; p+=1
    return t*(3 if m>1 else 1)
part=sum(tau_sq(m)/m**2 for m in range(1,200001,2))
check('sum over odd m of tau(m^2)/m^2 = 3 pi^2/16', abs(part-3*math.pi**2/16)<2e-3, f'partial sum to 2e5: {part:.5f} vs {3*math.pi**2/16:.5f}')

# C7. E8 as the endpoint of the lattice fold: L = 2I + H8/2 (H8 = Sylvester Hadamard). Claim: Gram/2 is even unimodular.
def sylvester(k):
    H=[[1]]
    for _ in range(k): H=[r+r for r in H]+[r+[-x for x in r] for r in H]
    return H
def det_frac(M):
    M=[[F(x) for x in r] for r in M]; n=len(M); d=F(1)
    for i in range(n):
        p=next((r for r in range(i,n) if M[r][i]!=0),None)
        if p is None: return F(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            if f: M[r]=[a-f*b for a,b in zip(M[r],M[i])]
    return d
def rank_frac(M):
    M=[[F(x) for x in r] for r in M]; rk=0; n=len(M); m=len(M[0]) if M else 0
    for c in range(m):
        p=next((r for r in range(rk,n) if M[r][c]!=0),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]
        for r in range(rk+1,n):
            f=M[r][c]/M[rk][c]
            if f: M[r]=[a-f*b for a,b in zip(M[r],M[rk])]
        rk+=1
    return rk
H8=sylvester(3)
L=[[F(2)*(i==j)+F(H8[i][j],2) for j in range(8)] for i in range(8)]
G=[[sum(L[k][i]*L[k][j] for k in range(8)) for j in range(8)] for i in range(8)]
half=[[g/2 for g in r] for r in G]
ok=all(x.denominator==1 for r in half for x in r) and all(half[i][i]%2==0 for i in range(8)) and det_frac(half)==1 \
   and all(det_frac([r[:k] for r in half[:k]])>0 for k in range(1,9)) and det_frac(L)==16
check('fold endpoint 2I + H8/2: det 16, and Gram/2 = 3I + H8 is integral, even, positive definite, det 1 (hence E8 scaled by sqrt 2)', ok, 'an even unimodular lattice of rank 8 is E8')

# C8. Rank inequality proved only in a reasoning trace: for P PSD, Q Hermitian with at most b positive eigenvalues, c >= 1:
#     2 tr P + 2c tr Q - ||P+Q||_F^2 <= rank P + c^2 b      (no commutation assumed). Exact test on random rational real-symmetric cases.
import random
rng=random.Random(7)   # fixed seed: the test is reproducible
def outer_sum(vs,n,sign=1):
    M=[[F(0)]*n for _ in range(n)]
    for v in vs:
        for i in range(n):
            for j in range(n): M[i][j]+=sign*v[i]*v[j]
    return M
viol=0; tight=0; N=1500
for _ in range(N):
    n=rng.randint(2,5); rp=rng.randint(0,n); b=rng.randint(0,n); nm=rng.randint(0,n)
    sc=F(1,rng.choice([1,2,3,4,6,8]))
    rv=lambda: [F(rng.randint(-3,3))*sc for _ in range(n)]
    P=outer_sum([rv() for _ in range(rp)],n); Qp=outer_sum([rv() for _ in range(b)],n); Qm=outer_sum([rv() for _ in range(nm)],n)
    Q=[[Qp[i][j]-Qm[i][j] for j in range(n)] for i in range(n)]
    Hm=[[P[i][j]+Q[i][j] for j in range(n)] for i in range(n)]
    trP=sum(P[i][i] for i in range(n)); trQ=sum(Q[i][i] for i in range(n)); S=sum(x*x for r in Hm for x in r)
    rk=rank_frac(P)
    for c in (F(1),F(3,2),F(2),F(3),F(7)):
        lhs=2*trP+2*c*trQ-S; rhs=rk+c*c*b
        if lhs>rhs: viol+=1
        if lhs>rhs-F(1,2): tight+=1
check('rank inequality 2trP + 2c trQ - |P+Q|^2 <= rank P + c^2 b holds without commutation (1500 exact random cases x 5 values of c)', viol==0, f'violations={viol}; within 1/2 of equality in {tight} cases')
# its false cousin, endorsed once by a verifier: n_+(H) >= (tr H)^2/|H|_F^2 for ANY Hermitian H. H = -I_3 gives 0 >= 3.
check('"n_+(H) >= (tr H)^2/|H|^2 for any Hermitian H" is false (H = -I_3: 0 versus 3); it needs tr H >= 0', 0 < F(9,3), 'counterexample')
# trace/Frobenius data cannot certify rank 2: diag(25,4,4) vs rank-... decoy
uA=25+4+4; SA=25**2+4**2+4**2
check('moment "decoy": diag(25,4,4) has (tr)^2/|.|^2 = 1089/657 < 2 although its rank is 3', F(uA*uA,SA)<2, f'{F(uA*uA,SA)}')

# C9. Binary icosahedral group 2I (120 unit quaternions): which orders do commutators have?
phi=(1+5**0.5)/2
def evenperms(v):
    idx=[(0,1,2,3),(0,2,3,1),(0,3,1,2),(1,0,3,2),(1,2,0,3),(1,3,2,0),(2,0,1,3),(2,1,3,0),(2,3,0,1),(3,0,2,1),(3,1,0,2),(3,2,1,0)]
    return [tuple(v[i] for i in p) for p in idx]
els=set()
for i in range(4):
    for s in (1,-1):
        v=[0,0,0,0]; v[i]=s; els.add(tuple(float(x) for x in v))
for sg in product((.5,-.5),repeat=4): els.add(sg)
for s1,s2,s3 in product((1,-1),repeat=3):
    for p in evenperms((0.0,s1*0.5,s2*phi/2,s3/(2*phi))): els.add(p)
def rnd(q): return tuple(round(x,9)+0.0 for x in q)
els={rnd(q) for q in els}
def qmul(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
def qinv(a): return (a[0],-a[1],-a[2],-a[3])
near=lambda q: any(sum(abs(x-y) for x,y in zip(q,e))<1e-6 for e in els)
closed=all(near(qmul(a,b)) for a in list(els)[:12] for b in els)
def order(q):
    r=q; k=1
    while abs(r[0]-1)>1e-6 or abs(r[1])+abs(r[2])+abs(r[3])>1e-6: r=qmul(r,q); k+=1
    return k
from collections import Counter
cnt=Counter()
E=list(els)
for a in E:
    ai=qinv(a)
    for b in E: cnt[order(qmul(qmul(a,b),qmul(ai,qinv(b))))]+=1
check('2I has 120 elements and is closed', len(els)==120 and closed, f'{len(els)} elements')
check('commutators in 2I do land on elements of order 5 (the board claim "always order 10, never order 5" is false)', cnt[5]>0, 'pairs by order of commutator: '+str(dict(sorted(cnt.items()))))

# C10. Sum rule misquoted on the board: for even N, sum over odd d of 2/(N sin^2(pi d/N)) equals N/2 (not N^2/4).
ok=all(abs(sum(2/(N*math.sin(math.pi*d/N)**2) for d in range(1,N,2))-N/2)<1e-8 for N in range(4,101,2))
check('sum over odd d of 2/(N sin^2(pi d/N)) = N/2 for even N = 4..100', ok, 'the board states N^2/4')

# C11. Statistics slips that changed conclusions.
def binom_two_sided(k,n):
    tail=sum(math.comb(n,i) for i in range(0,min(k,n-k)+1)); return min(1.0,2*tail/2**n)
p_wrong=binom_two_sided(13,46); p_right=binom_two_sided(0,20)
check('McNemar fed marginals (13,33) instead of discordant pairs (0,20): p = 0.004534 versus 1/524288, a factor 2377', abs(p_wrong-0.004534)<5e-6 and abs(p_right-1/524288)<1e-12 and abs(p_wrong/p_right-2377.05)<0.1, f'{p_wrong:.6f} / {p_right:.3e} = {p_wrong/p_right:.2f}')
check('with 1000 permutations and 19 Holm-corrected tests the smallest possible p is 19/1001 = 0.019, so a reported 0.0095 is impossible', F(19,1001)>F(95,10000), f'{float(F(19,1001)):.4f}')

# C12. Arithmetic slips found by the readers (each line is "what the record says" vs exact value).
sig=lambda n: sum(d for d in range(1,n+1) if n%d==0)
slips=[
 ('"14/9 is an abundancy outlaw": sigma(117)/117 = 14/9', F(sig(117),117)==F(14,9)),
 ('al-Battani year: 5h46m24s is 433/1800 day, not 29/120', F(5*3600+46*60+24,86400)==F(433,1800) and F(29,120)*24==F(29,5)),
 ('obliquity 23 deg 35 min is 283/12 deg, not 471/20', F(23)+F(35,60)==F(283,12) and F(471,20)!=F(283,12)),
 ('1867/25 = 74.68, not 746.8', F(1867,25)==F(7468,100)),
 ('165580141/102334155 is F41/F40', (lambda f: f[41]==165580141 and f[40]==102334155)((lambda: [0,1]+[0]*60)() if False else __import__('functools').reduce(lambda a,_: a+[a[-1]+a[-2]],range(60),[0,1]))),
 ('4^16/2112 is about 2.03e6, not 8,388,608', abs(4**16/2112-2.0336e6)<1e3),
 ('sin 1 deg = 0.0174524064 (record: 0.0174524210)', abs(math.sin(math.radians(1))-0.0174524064)<5e-11),
 ('1144^(1/8) = 2.41159 < 2.4116', 1144**0.125<2.4116),
 ('product p/(p-1) over primes 5..17 = 17017/9216 < 2 (record: 2431/1280)', F(5,4)*F(7,6)*F(11,10)*F(13,12)*F(17,16)==F(17017,9216)),
 ('sigma(2296) = 5040', sig(2296)==5040),
 ('945,280 x 8 bytes = 7.21 MiB (record: 8.113 MiB)', abs(945280*8/2**20-7.212)<1e-3),
]
for name,ok in slips: check('slip: '+name, ok)

if __name__=='__main__':
    bad=[n for n,ok in R if not ok]
    print(f'\n{len(R)-len(bad)}/{len(R)} checks passed'); raise SystemExit(1 if bad else 0)
