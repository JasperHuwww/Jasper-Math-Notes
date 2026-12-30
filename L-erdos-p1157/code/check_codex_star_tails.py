"""Exact local histograms, subset sums and the two-tail estimate."""
from collections import Counter
from itertools import product
from math import comb, prod
from check_codex_three_stars import full, cyclic


def law(m):
    H = Counter()
    for a,b,d in product((0,1), repeat=3):
        H[a,b,d,1-d] += m-1
        H[a,b,d,a^b^d] += 1
    return +H


def direct(m):
    E = full(cyclic(m))
    n = m << (3*m-1)
    target = law(m)
    for h in range(3):
        board = [[-1]*n for _ in range(n)]
        groups = [[] for _ in range(n)]
        for e in E:
            r,s,t = (e[(h+i)%3] for i in range(3))
            groups[t].append((r,s,e[3]))
            board[r][s] = e[3]
        H = Counter()
        for G in groups:
            for i,j,a in G:
                for k,l,b in G:
                    H[a,b,board[i][l],board[k][j]] += 1
        assert set(H)==set(target)
        assert all(H[p]*8*m==target[p]*n**3 for p in H)
    return 3*n**3


def subset_test(ms):
    k = len(ms)
    n = 1<<k
    den = prod(8*m for m in ms)
    H = [0]*(1<<n)
    R = [0]*(1<<n)
    for readings in product(*(law(m).items() for m in ms)):
        quad = [sum(a[0][j]<<i for i,a in enumerate(readings)) for j in range(4)]
        weight = prod(v for _,v in readings)
        a,b,d,e = [1<<i for i in quad]
        H[a|b|d|e] += weight
        R[d|e] += weight
    assert sum(H)==sum(R)==den
    for bit in (1<<j for j in range(n)):
        for mask in range(1<<n):
            if bit&mask:
                H[mask] += H[mask^bit]
                R[mask] += R[mask^bit]
    for mask,(Q,beta) in enumerate(zip(H,R)):
        assert Q*den**3>=beta**4
        if 2*bin(mask).count("1")>=n:
            assert Q*512>=beta and beta*(4*max(ms))>=den
        if min(ms)>=2:
            assert Q*n**3>=beta*bin(mask).count("1")**3
    return 1<<n


def tails():
    tests = 0
    for k in range(2,70,2):
        for l in range(1,k//2+1):
            tail = sum(comb(k,j) for j in range(k//2-l+1))
            assert (2**k-2*tail)**2*(k+1) <= (2*l-1)**2 * 4**k
            for m in {2,3,7,(4*k+l-1)//l}:
                # The two crosses agree on a binomial number of coordinates.
                # Conditional on that number the common bits and the other
                # bits of the first word are independent and uniform.
                pairs = 0
                for a in range(k+1):
                    choices = 0
                    for j in range(a+1):
                        for h in range(k-a+1):
                            if j+max(h,k-a-h)<=k//2-l:
                                choices += comb(a,j)*comb(k-a,h)
                    pairs += comb(k,a)*(2*m-1)**(k-a)*2*choices
                assert pairs<=comb(k,2*l)*(4*m)**k//(m**(2*l))
                if m*l>=4*k:
                    assert pairs*7**l <= (4*m)**k
                tests += 1
    return tests


if __name__=="__main__":
    print("actual ordered laws",direct(1)+direct(2),flush=True)
    cases = [(1,),(2,),(1,3),(1,1,1),(3,2,7),(1,1,2,4),(1,2,3,13),(2,3,5,7)]
    print("arbitrary masks",sum(subset_test(ms) for ms in cases),flush=True)
    print("tail laws",tails())
