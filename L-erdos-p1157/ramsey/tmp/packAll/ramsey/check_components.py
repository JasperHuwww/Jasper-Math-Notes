"""Finite audit of the bow-tie argument. Only the standard library is needed."""
from collections import defaultdict, Counter
from itertools import combinations as choose
from math import comb

totals = Counter()


def subsets(a, lo=0):
    for k in range(lo, len(a)+1):
        for x in choose(a, k):
            yield frozenset(x)


def span(H, B):
    return len(set().union(*(H[i] for i in B)))


def components(H):
    """Direct incidence enumeration, independent of the shadow count."""
    B = range(len(H))
    meets = {}
    adj = defaultdict(set)
    tri = []
    for i, j in choose(B, 2):
        hit = H[i] & H[j]
        assert len(hit) <= 1
        if hit:
            meets[i, j] = next(iter(hit))
            adj[i, j]
    for b in choose(B, 3):
        angles = list(choose(b, 2))
        if all(a in meets for a in angles) and len({meets[a] for a in angles}) == 3:
            tri.append(angles)
            for a in angles:
                adj[a].update(t for t in angles if a != t)
    rest = set(adj)
    while rest:
        a = min(rest)
        frontier = [a]
        rest.remove(a)
        for u in frontier:
            for v in sorted(adj[u] & rest):
                rest.remove(v)
                frontier.append(v)
        K = set(frontier)
        B = frozenset(i for u in K for i in u)
        L = sum(t[0] in K for t in tri)
        assert sum(len(adj[a]) for a in K) == 6*L
        yield B, K, L


def check_general_fans(H,r,B,K,L):
    m=len(B)
    counts=Counter(x for i in B for x in H[i])
    inside=sum(v>=2 for v in counts.values())
    assert inside>=3
    budget=Counter()
    cc=benefit=0
    for i in B:
        neighbours=[j for j in B if (min(i,j),max(i,j)) in K]
        degrees=Counter(x for j in neighbours for x in H[j]-H[i])
        parts=len(degrees)-(r-2)*len(neighbours)
        assert parts>=1
        cc+=parts
        for z,t in degrees.items():
            assert t<=r
            if t>=3:
                budget[z]+=t-2
                benefit+=comb(t-1,2)
    assert all(v<=counts[z]-2 for z,v in budget.items())
    assert sum(budget.values())<=2*m-3-inside
    assert 3*L-2*len(K)==benefit-cc
    assert (r+1)*L<=r*len(K)-(2*r-1)
    totals['general_fans']+=1


def check_fans(H,B,K,L):
    m=len(B)
    d=Counter(x for i in B for x in H[i])
    p=sum(all(d[x]>=2 for x in H[i]) for i in B)
    assert len(d)==m+3 and sum(v==1 for v in d.values())==m-p
    branches=Counter()
    cc=0
    for i in B:
        neighbours=[j for j in B if (min(i,j),max(i,j)) in K]
        degrees=Counter(x for j in neighbours for x in H[j]-H[i])
        assert all(1<=v<=3 for v in degrees.values())
        branches.update(x for x in degrees if degrees[x]==3)
        components_count=len(degrees)-len(neighbours)
        assert components_count>=1
        cc+=components_count
    assert all(branches[x]<=max(0,d[x]-2) for x in d)
    assert 3*L-2*len(K)==sum(branches.values())-cc
    assert 3*L-2*len(K)<=m-p-6
    assert 3*p+(m-p)<=comb(p+3,2)
    totals['fan_identities']+=1
    if m>=4:
        check_peeling(H,B,K,L,d)


def check_peeling(H,B,K,L,d):
    """Check all terms before combining them in the inductive bound."""
    private={i for i in B if min(d[x] for x in H[i])==1}
    inner=B-private
    child={(i,j) for i,j in K if i in inner and j in inner}
    angular=Counter()
    for i,j in K:
        t=(i in private)+(j in private)
        joins=sum(1 for g in B-{i,j} if H[g] & (H[i]-H[j]) and H[g] & (H[j]-H[i]))
        angular[t,joins]+=1
        assert 1<=joins<=4>>t
    assert sum(j*v for (t,j),v in angular.items())==3*L
    c=0
    for i in private:
        y=[j for j in B if (min(i,j),max(i,j)) in K]
        c+=len(set().union(*(H[j]-H[i] for j in y)))-len(y)
    assert c>=len(private)
    assert sum(t*(2-j)*v for (t,j),v in angular.items())==2*c
    assert angular[2,1]<=c
    A=len(K)
    E=3*L-2*A
    assert E<=2*len(child)-c
    idx=sorted(inner)
    visible=set()
    L0=0
    for BB,KK,LL in components([H[i] for i in idx]):
        ks={(idx[i],idx[j]) for i,j in KK}
        if not (ks & child):
            continue
        assert ks<=child
        assert span(H,{idx[i] for i in BB})==len(BB)+3
        visible.update(ks)
        L0+=LL
    assert visible==child
    E0=3*L0-2*len(child)
    assert E-E0==A-len(child)-3*c
    if E>0:
        assert 2*E<=5*A and (5*A-2*E)**2>=21*A*A
        totals['positive_peels']+=1
    totals['peelings']+=1


def audit(H, r, deep=True):
    assert all(len(e) == r for e in H)
    cs = list(components(H))
    totals['instances'] += 1
    totals['angles'] += sum(len(K) for _, K, _ in cs)
    for B, K, L in cs:
        A = len(K)
        m = len(B)
        h = (r-2)*m+3-span(H, B)
        assert h >= 0
        if h == 0:
            totals['exact'] += 1
            if m>=3: check_general_fans(H,r,B,K,L)
            if m>=3 and r==3:
                check_fans(H,B,K,L)
            assert L <= A-m+1
            assert m*3*L <= (3*m-6)*A
        else:
            totals['positive_slack'] += 1
        if deep:
            # Check every subfamily, regardless of which blocks an attachment shares.
            for S in subsets(B, 1):
                added = span(H,B)-span(H,S)
                assert added <= (r-2)*(m-len(S)) + (len(S)==1 and h==0)
                totals['overlaps'] += 1
    return cs


def all_seven():
    triples = [frozenset(t) for t in choose(range(7), 3)]
    def visit(i,H):
        audit(H,3)
        count = 1
        for j in range(i,len(triples)):
            if all(len(e & triples[j]) <= 1 for e in H):
                count += visit(j+1,H+[triples[j]])
        return count
    assert visit(0,[]) == 5596


def affine():
    lines = [frozenset(t) for t in choose(range(9),3)
             if sum(x//3 for x in t)%3 == sum(x%3 for x in t)%3 == 0]
    assert len(lines)==12
    for B in subsets(range(12)):
        audit([lines[i] for i in B],3,deep=(len(B)<=7))


def fan_cases():
    # m-1 spokes meeting at a common point, plus a transversal.
    for r in range(3,10):
        for m in range(3,r+2):
            H=[frozenset(range(r))]
            for i in range(m-1):
                H.append(frozenset([i,r]+list(range(r+1+i*r,2*r-1+i*r))))
            [(B,K,L)] = audit(H,r)
            assert m*3*L == (3*m-6)*len(K)
            totals['sharp_fans'] += 1


def trial_growth():
    from random import Random
    rng=Random(1157)
    for r in range(4,10):
        for _ in range(90):
            H=[frozenset(range(r)),frozenset(range(r-1,2*r-1))]
            n=2*r-1
            for _ in range(13):
                while True:
                    i,j=rng.sample(range(len(H)),2)
                    if not H[i]&H[j]: continue
                    a=rng.choice(sorted(H[i]-H[j]))
                    b=rng.choice(sorted(H[j]-H[i]))
                    if not any(a in f and b in f for f in H): break
                H.append(frozenset([a,b]+list(range(n,n+r-2))))
                n+=r-2
            audit(H,r,deep=False)
            totals['higher_growth']+=1


def translated_chains():
    for m in list(range(3,27))+[40,60,90]:
        H=[frozenset((i,i+2,i+3)) for i in range(m)]
        [(B,K,L)]=list(components(H))
        check_fans(H,B,K,L)
        assert len(B)==m and len(K)==3*m-6 and L==2*m-5
        assert span(H,B)==m+3 and 2*len(K)-3*L==3
        assert all((u,v) in K for u,v in choose(range(m),2) if v-u<=3)
        totals['translated_chains']+=1


def glued_pasches():
    # Forty Pasches on one root block, with otherwise disjoint petals.
    def pasches():
        H = [frozenset((0,1,2))]
        for i in range(40):
            a,b,c = 3+3*i,4+3*i,5+3*i
            H.extend([frozenset((0,a,b)),frozenset((1,b,c)),frozenset((2,a,c))])
        return H
    H = pasches()
    cs = audit(H,3)
    roots = [B for B,K,L in cs if 0 in B and len(B)==4]
    assert len(roots)==40
    for k in range(5,10):
        assert len(roots)>comb(k,2)
        for b in roots:
            S = set(b)
            for B in roots:
                if B <= S:
                    continue
                while B-S and len(S)<k:
                    S.add(min(B-S))
                if len(S)==k:
                    break
            assert b<=S and len(S)==k and span(H,S)<=k+3
            totals['rooted_witnesses']+=1
    # Add a fourth point to each block in two petals. Reuse an extra
    # point to test an overlapping extension.
    H4 = [e|{500+i} for i,e in enumerate(H[:7])]
    H4[5] = (H4[5]-{505})|{501}
    cs4 = audit(H4,4)
    assert any(len(B)==7 for B,K,L in cs4)


if __name__ == '__main__':
    all_seven()
    affine()
    fan_cases()
    translated_chains()
    trial_growth()
    glued_pasches()
    print(dict(totals))
