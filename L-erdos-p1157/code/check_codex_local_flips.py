"""Integer tests of local weighting and the two quotient arguments."""
from collections import Counter
from itertools import permutations, product
from random import Random
from fractions import Fraction as Fr

rng = Random(610)
data = Counter()

def compose(a,b):
    return tuple(a[j] for j in b)

def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))

def perm(n):
    w = list(range(n))
    rng.shuffle(w)
    return w

def restricted_flips(G):
    # The table is transposed. x is the output and y is the input, T=left mult by yx.
    n = len(G)
    X = range(n)
    pairs = list(product(X,repeat=2))
    t = {(x,y):compose(G[y],G[x]) for x,y in pairs}
    P = {(s,x):G.index(compose(s,inverse(G[x]))) for x in X for s in G}
    d = len(G[0])
    def act(p,u):
        return tuple(u[k] for k in inverse(p))
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))
    for _ in range(120):
        I = rng.sample(list(X),rng.randint(1,n))
        m = len(I)
        a = {i:tuple(rng.choice([-1,1]) for _ in range(d)) for i in I}
        F = {ij:rng.randrange(2) for ij in pairs}
        f = {ij:2*F[ij]-1 for ij in pairs}
        g = {(i,s):F[i,P[s,i]] for i in I for s in G}
        kept = rng.randint(1,m)
        weighted = adjusted = loss = allowance = flipbound = 0
        for s in G:
            b = sum(g[i,s] for i in I)
            active = b >= kept
            for i,j in product(I,repeat=2):
                y = P[s,j]
                y1 = P[s,i]
                mat = compose(t[i,y],inverse(s))
                assert mat == compose(s,inverse(t[j,y1]))
                raw = f[i,y]*dot(act(mat,a[j]),a[i])*g[j,s]
                if active:
                    weighted += Fr(raw*g[i,s]*m,b)
                    adjusted += raw
                    flipbound += Fr(d*abs(f[i,y]+f[j,y1])*g[i,s]*g[j,s]*m,b)
                    data["active letter pair"] += g[i,s]*g[j,s]
                else:
                    loss += raw
                    allowance += d*g[j,s]
            data["omitted profiles"] += not active
        assert abs(2*weighted) <= flipbound
        assert abs(loss) <= allowance < d*kept*m*n
        DD = DT = DR = 0
        for i,j,y in product(I,I,X):
            val = dot(act(inverse(t[i,y]),a[i]),act(inverse(t[j,y]),a[j]))*f[i,y]
            DD += val*f[j,y]
            DT += val
            DR += val*F[j,y]
        assert DR == adjusted+loss and DD+DT == 2*DR
        assert DD <= abs(DT)+2*allowance+2*abs(weighted-adjusted)+flipbound
        data["local averages"] += 1

def quotient_check(m,l):
    # Input and output relabellings are independent at every base cell.
    base = range(m)
    fibre = range(l)
    n = m*l
    L = {}
    for i,j in product(base,repeat=2):
        a,b,c = perm(l),perm(l),perm(l)
        for x,y in product(fibre,repeat=2):
            L[l*i+x,l*j+y] = l*((i+j)%m)+c[(a[x]+b[y])%l]
    P = {(x,s):y for (x,y),s in L.items()}
    for _ in range(6):
        f = {ij:rng.choice([-1,1]) for ij in L}
        v = {(x,j):sum(f[x,j*l+y] for y in fibre) for x,j in product(range(n),base)}
        w = {(i,y):sum(f[i*l+x,y] for x in fibre) for i,y in product(base,range(n))}
        l1 = p = negative = 0
        for i,k,s in product(base,repeat=3):
            j,h = (s-i)%m,(s-k)%m
            rh = sum(v[t*l+x,j]*v[t*l+x,h] for t in (i,k) for x in fibre)
            cv = sum(w[i,t*l+y]*w[k,t*l+y] for t in (j,h) for y in fibre)
            raw = 0
            for x0,u0,z in product(fibre,repeat=3):
                x,u,lab = l*i+x0,l*k+u0,l*s+z
                y,y1 = P[x,lab],P[u,lab]
                assert y//l == j and y1//l == h
                v0 = (f[x,y]+f[u,y1])*(f[x,y1]+f[u,y])
                p += v0 == 4
                negative += v0 == -4
                raw += v0
            assert raw == rh+cv
            l1 += abs(raw)
            data["quotient identities"] += 1
            if i==k:
                data["repeated base"] += 1
        assert p>=negative and l1<=8*p
        data["quotient L1 bounds"] += 1

def signs(G):
    n=len(G)
    for _ in range(80):
        f = {ij:rng.choice((1,-1)) for ij in product(G,repeat=2)}
        sq = [0]*5
        for s in G:
            diag = {i:f[compose(s,i),i] for i in G}
            M = {(i,j):diag[i]*diag[j]*f[compose(s,i),j]*f[compose(s,j),i]
                 for i,j in product(G,repeat=2)}
            E = sum(a>0 for a in M.values())
            deg = {i:sum(M[i,j]>0 for j in G) for i in G}
            c3 = sum(M[i,j]*M[j,k]*M[k,i] for i,j,k in product(G,repeat=3))
            pos = sum(M[i,j]>0 and M[j,k]>0 and M[k,i]>0 for i,j,k in product(G,repeat=3))
            c4 = sum(sum(M[i,t]*M[j,t] for t in G)**2 for i,j in product(G,repeat=2))
            assert (n**3+c3)==2*(3*n*E-6*sum(x*x for x in deg.values())+4*pos)
            assert c4*n**4 >= (2*E-n**2)**4
            sq[0]+=c3
            sq[1]+=c4
            data["signed moments"]+=1
        assert 4*sq[1]<=3*n**5+n*sq[0]
        data["spectral comparisons"]+=1

for d in range(1,4):
    G=list(permutations(range(d)))
    restricted_flips(G)
    signs(G)
for m,l in product(range(1,7),range(1,6)):
    quotient_check(m,l)
e=Fr(1,16)
assert (1-2*e)**4-(1+3*e-6*e*e)/2==Fr(17,4096)
print(dict(data))
