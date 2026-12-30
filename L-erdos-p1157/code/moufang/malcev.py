# search 5-dim nilpotent anticommutative algebras over F_p (strictly "upper": [e_i,e_j] in span e_k, k>max(i,j))
# satisfying Malcev identity J(x,y,[x,z]) = [J(x,y,z),x], with J != 0
import numpy as np, itertools, sys
p=int(sys.argv[1]) if len(sys.argv)>1 else 5
d=5
pairs=[(i,j) for i in range(d) for j in range(i+1,d)]
def bracket_from(C):
    def br(x,y):
        z=np.zeros(d,dtype=np.int64)
        for (i,j),v in C.items():
            if v is None: continue
            coef=(x[i]*y[j]-x[j]*y[i])%p
            if coef: z=(z+coef*v)%p
        return z
    return br
def J(br,x,y,z): return (br(br(x,y),z)+br(br(y,z),x)+br(br(z,x),y))%p
basis=[np.eye(d,dtype=np.int64)[i] for i in range(d)]
rng=np.random.default_rng(0)
def check(C):
    br=bracket_from(C)
    nonlie=False
    vecs=[rng.integers(0,p,d) for _ in range(6)]
    # Malcev is multilinear degree 4 -> linearized check on basis suffices: J(x,y,[x,z])=[J(x,y,z),x] is quadratic in x; check on random vectors
    for _ in range(40):
        x,y,z=[rng.integers(0,p,d) for _ in range(3)]
        if ((J(br,x,y,br(x,z))-br(J(br,x,y,z),x))%p).any(): return None
        if J(br,x,y,z).any(): nonlie=True
    return nonlie
# ansatz: brackets of basis vectors with targets single basis vectors times coefficient in {1}
found=[]
targets={pr:[k for k in range(max(pr)+1,d)] for pr in pairs}
opts=[[None]+[(k) for k in targets[pr]] for pr in pairs]
cnt=0
for choice in itertools.product(*opts):
    C={}
    for pr,ch in zip(pairs,choice):
        if ch is None: C[pr]=None
        else:
            v=np.zeros(d,dtype=np.int64); v[ch]=1; C[pr]=v
    if sum(ch is not None for ch in choice)<3: continue
    r=check(C)
    if r:
        found.append({pr:ch for pr,ch in zip(pairs,choice) if ch is not None}); 
        if len(found)<=5: print("NON-LIE MALCEV:",found[-1],flush=True)
print("total non-Lie found",len(found))
