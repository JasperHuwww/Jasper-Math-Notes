# Konyagin's 4-clusters: consecutive fractions a/p^2 (p<=X prime, 1<=a<p^2) with a_k/p_k^2 - a_{k-3}/p_{k-3}^2 <= Y/X^4,
# requiring the 4 primes distinct.  Compare the count with Y^3 (heuristic) and Y^4 (Konyagin's Lemma 2).
import sys, numpy as np
X=int(sys.argv[1])
P=[p for p in range(2,X+1) if all(p%q for q in range(2,int(p**.5)+1))]
num=[];den=[]
for p in P:
    a=np.arange(1,p*p,dtype=np.int32); num.append(a); den.append(np.full(p*p-1,p,dtype=np.int32))
num=np.concatenate(num); den=np.concatenate(den)
v=num/den.astype(float)**2
o=np.argsort(v,kind='stable'); v=v[o]; d=den[o]
gap3=v[3:]-v[:-3]
distinct=(d[3:]!=d[2:-1])&(d[3:]!=d[1:-2])&(d[3:]!=d[:-3])&(d[2:-1]!=d[1:-2])&(d[2:-1]!=d[:-3])&(d[1:-2]!=d[:-3])
print(f"X={X}: #fractions={len(v)}")
for e in [0.25,0.5,0.625,0.75,0.875,1.0]:
    Y=X**e; cnt=int(((gap3<=Y/X**4)&distinct).sum())
    print(f"  Y=X^{e:.2f}={Y:8.1f}: 4-clusters={cnt:7d}  /Y^3={cnt/Y**3:8.3f}  /Y^4={cnt/Y**4:8.3f}  heur X^3(Y/X)^3/log^4 ~ {len(v)*(len(v)*Y/X**4)**3:9.1f}")
