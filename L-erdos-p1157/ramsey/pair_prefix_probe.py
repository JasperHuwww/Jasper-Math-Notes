"""Binary rank tests for opposite-parity source pairs on the open circuit."""
from collections import Counter
from itertools import combinations
from check_parity_circuit import rows, Q, tile, masks, path, qcols


def pack(v):
    return sum((x&1)<<i for i,x in enumerate(v))


def reduce(x, base):
    while x:
        k=x.bit_length()-1
        if k not in base:
            return x
        x^=base[k]
    return 0


def add(x,base):
    x=reduce(x,base)
    if x:
        base[x.bit_length()-1]=x
    return bool(x)


def mod(x, base):
    for k in sorted(base,reverse=True):
        if x>>k&1:x^=base[k]
    return x


def indices(a):
    while a:
        x=a&-a
        yield x.bit_length()-1
        a^=x


def kron(a,b):
    return sum(b<<(15*i) for i in indices(a))


def test(R,Z,verbose=True):
    n=len(R)-1
    K=[0]+[R[i-1]^R[i+1] for i in range(1,n)]+[0]
    H=[0]*15
    M=[[0]*15 for _ in range(15)]
    statistics=Counter()
    fail=[]
    for j in range(1,n+1):
        for c in indices(R[j-1]^R[j]):
            H[c]^=Z[j-1]^Z[j]
        for d in indices(K[j]):
            for c in range(15):
                M[d][c]^=H[c]
        # j is the last endpoint of the earlier edge.
        base={}
        # k is the first endpoint of the later edge.
        for k in range(j+1,n):
            if k>j+1:
                add(K[k-1],base)
            if len(base)==15:
                ker={}
            else:
                ker={}
                nonpiv=[i for i in range(15) if i not in base]
                for i in nonpiv:
                    D=1<<i
                    for a in sorted(base):
                        if bin(base[a]&D).count("1")%2:
                            D|=1<<a
                    for c in range(15):
                        a=0
                        for b in indices(D):
                            a^=M[b][c]
                        add(a,ker)
            for v,t in ((j-1,j),(j,j-1)):
                for r,h in ((k,k+1),(k+1,k)):
                    if (v-r)%2==0:
                        continue
                    a,b=Z[v]^Z[r],Z[t]^Z[h]
                    x,y=mod(a,ker),mod(b,ker)
                    if x and y and x!=y:
                        statistics["onto"]+=1
                        continue
                    lhs=rhs=0
                    for i in range(v,r):
                        lhs^=kron(R[i+(i-v)%2]^R[v], R[i]^R[i+1])
                    for i in range(t,h):
                        rhs^=kron(R[i+(i-t)%2]^R[t], R[i]^R[i+1])
                    why=0
                    if not x and lhs: why|=1
                    if not y and rhs: why|=2
                    if x==y and lhs!=rhs: why|=4
                    if why:
                        fail.append((v,t,r,h,why,len(ker),len(base)))
                        statistics["failed"]+=1
                    else:
                        statistics["rank-deficient consistent"]+=1
    assert not any(H) and not any(x for row in M for x in row)
    if verbose:
        print(dict(statistics), fail[:20])
    return statistics,fail


if __name__=="__main__":
    test(list(map(pack,rows(5))),list(map(pack,Q(5))))

