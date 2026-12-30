"""Finite accounting checks for mixed-to-full.md. No limit assertion is tested."""
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
import re


def audit(n, edges, rng, stats):
    I = range(n)
    P = {(i,b):t for i,b,t in edges}
    T = {(b,t):i for i,b,t in edges}
    M = {(i,t):b for i,b,t in edges}
    assert len(edges) == len(P) == len(M) == len(T)

    def g(i,t):
        return 2*((i,t) in M)-1

    def e(i,b,s):
        return 2*((s,P[i,b]) in T)-1

    def active(b,i,r):
        return g(i,P[r,b]) if (r,b) in P and (i,b) in P else 0

    # Compare the opposite-type sign formula with the actual path comparison.
    for b,s in product(I,repeat=2):
        J = [i for i in I if (i,b) in P and (i,s) in P]
        for r,i in product(J, repeat=2):
            if (e(r,b,s),e(i,b,s)) != (1,-1):
                continue
            t,c,u,w = P[r,b],P[r,s],P[i,s],P[i,b]
            a = T[s,t]
            if ((a,b) in P or (a,c) in M or (b,c) in T or
                    g(r,w)!=-g(i,t) or g(r,u)!=-g(i,c)):
                stats['flip or hole losses'] += 1
                continue
            W = g(a,w)*g(i,c)
            valid = W == (-g(i,t))
            assert (active(b,r,i)*active(s,r,i)==-g(a,w)) == valid
            stats['mixed sign tests'] += 1
            stats['comparison errors'] += int(not valid)
            k = T.get((b,u))
            if (k is None or (k,s) in P or (k,w) in M or g(k,t)!=g(i,c)):
                continue
            for sigma in (-1,1):
                # The reverse probe uses the second baseline.
                forward = ((i,s) in P and g(i,t)==sigma) or (
                    (s,w) in T and g(r,w)==sigma)
                reverse = ((a,b) in P and g(a,u)==sigma) or (
                    (b,t) in T and g(i,t)==sigma)
                assert forward==reverse==(g(i,t)==sigma)
                J = int(not forward and W==1)
                assert J==int(not reverse and g(a,w)*g(k,t)==1)
                fail = int(forward and W==-1)
                K = active(b,r,i)*active(s,r,i)
                assert abs(K-sigma*g(a,w))==2*(J+fail)
                stats['common tests'] += 1
                stats['common extra successes'] += J

    alpha,beta,gamma = [{(a,b):rng.choice([-1,1]) for a,b in product(I,repeat=2)}
                        for _ in range(3)]
    def test(a,b,p):
        return alpha[a,b]*beta[p,b]*gamma[a,p]

    # Reindex the untrimmed lift with every error charged before passing to (12).
    for sign in (-1,1):
        lift = {}
        for a,b,p in product(I,repeat=3):
            if (a,b) in P or (p,b) not in P:
                continue
            A = {s for s in I if (a,s) in P and (p,s) in P}
            S = {s for s in A if g(p,P[a,s])==sign}
            assert 2*len(S)==len(A)+sign*sum(active(s,p,a) for s in I)
            assert len({P[a,s] for s in S})==len(S)
            for s in S:
                t = P[a,s]
                if (b,t) in T:
                    lift[a,b,p,s] = test(a,b,p)*g(a,P[p,b])
        moved = {}
        for t,s,r,p in product(I,repeat=4):
            if (s,t) not in T or (r,t) not in M or g(p,t)!=sign:
                continue
            a,b = T[s,t],M[r,t]
            if (a,b) in P or (p,b) not in P or not active(s,p,r):
                continue
            key = a,b,p,s
            assert key not in moved and key in lift
            moved[key] = active(s,p,r)*alpha[a,b]*beta[p,b]*gamma[a,p]
            c = P[r,s]
            ok = (b,c) not in T and (a,c) not in M
            good_test = g(a,P[p,b])*g(p,c)==1
            assert (moved[key]==lift[key])==good_test
            stats['valid baseline slots'] += int(ok)
            stats['baseline failures'] += int(ok and not good_test)
        assert len(lift)-len(moved)==sum((T[b,P[a,s]],s) not in P for a,b,p,s in lift)
        assert abs(sum(moved.values())-sum(lift.values())) <= (
            len(lift)-len(moved)+2*sum(v!=lift[k] for k,v in moved.items()))
        stats['lifts'] += len(lift)
        stats['reindexed'] += len(moved)
    # Check the two parameterizations in (15) before replacing the
    # final H by its mean. Retain the incidence flip defects explicitly.
    for sign in (-1,1):
        for size in (1,2,3):
            probe = tuple(rng.sample(list(I),size))
            common = {b for b in I if all((p,b) in P for p in probe)}
            good = {t for t in I if all(g(p,t)==sign for p in probe)}
            left,right = set(),set()
            for x in I:
                supported = [P[x,b] for b in common if (x,b) in P and P[x,b] in good]
                assert len(supported)==len(set(supported))
                for t in supported:
                    u = M[x,t]
                    for v in common:
                        if (v,t) not in T:
                            continue
                        if (x,v) in P:
                            left.add((u,v,t))
                        else:
                            right.add((v,u,t))
            dom = {(b,s,t) for b,s,t in product(common,common,good)
                   if (b,t) in T and (s,t) in T}
            assert left=={(b,s,t) for b,s,t in dom if (T[b,t],s) in P}
            assert right=={(b,s,t) for b,s,t in dom if (T[s,t],b) not in P}
            assert len(left^right)==sum(((T[b,t],s) in P)==((T[s,t],b) in P)
                                        for b,s,t in dom)
            stats['tuple domains'] += len(dom)
            stats['tuple angle charges'] += len(left^right)
            stats['tuple tests'] += 1
    stats['boards'] += 1


def corners(n,rng,stats):
    I = range(n)
    R = {(b,i,r):rng.randrange(-1,2) for b,i,r in product(I,repeat=3)}
    signs = list(product((-1,1), repeat=n))
    for b,s in product(I,repeat=2):
        E = [rng.randrange(2) for _ in I]
        K = {(i,r): R[b,i,r]*R[s,i,r] for i,r in product(I,repeat=2)}
        cut = max(sum(abs(sum(K[i,r]*w[r] for r in I if E[i]!=E[r]))
                      for i in I) for w in signs)
        mixed = 0
        for i,j in product(I,repeat=2):
            C = sum(K[i,r]*K[j,r] for r in I)
            assert C==sum((R[b,i,r]*R[b,j,r])*(R[s,i,r]*R[s,j,r]) for r in I)
            if E[i]!=E[j]:
                c1,c2 = [sum(K[i,r]*K[j,r] for r in I if E[k]!=E[r]) for k in (i,j)]
                assert C==c1+c2
                mixed += C*C
            stats['Gram cells'] += 1
        assert mixed<=2*cut*n*n
        stats['cut bounds'] += 1


def slot_checks(stats):
    for a,d in product(range(2,8),range(1,8)):
        rows = set(range(a))
        cols = set(range(a,a+d))
        marks = [rows,cols]+[cols|{i} for i in rows]
        slots = [{i,j,b} for i in rows for j in rows if i<j for b in cols]
        for loc,S in enumerate(slots):
            assert all(len(S&T)<=2 for T in marks)
            assert all(len(S&T)<=2 for k,T in enumerate(slots) if k!=loc)
            stats['slot scopes'] += 1
        if a==d:
            ordered = {frozenset((i,j,a+j)) for i in rows for j in rows if i!=j}
            assert len(ordered)==a*(a-1)
            stats['independent edge crosses'] += len(ordered)
    for k in range(1,8):
        signs = list(product((-1,1), repeat=k))
        for X in signs:
            for Y in signs:
                # The sum over all subsets, accumulated one slot at a time.
                whole = 1
                for x,y in zip(X,Y):
                    whole += x*y*whole
                assert whole == (2**k if X==Y else 0)
                stats['indicator expansions'] += 1


def paired_deletions(stats):
    # Every bipartite graph on 3+3 positions, every two-sided deletion.
    for mask in range(512):
        pairs = [(i,j+3) for i in range(3) for j in range(3)
                 if mask & (1<<(3*i+j))]
        for remove in range(64):
            left = [(i,j) for i,j in pairs if not (remove & ((1<<i)|(1<<j)))]
            assert len(pairs)-len(left)<=3*bin(remove).count("1")
            used = set()
            for i,j in left:
                if i not in used and j not in used:
                    used.update([i,j])
            assert len(left)<=3*len(used)
            stats['paired deletions'] += 1


def two_probes(stats):
    laws = [v for v in product((-1,1),repeat=4)
            for a,b,c,d in [v] if (a<0 or c==b) and (b>0 or d==-a)]
    assert len(laws)==9
    for a,b,c,d in laws:
        assert (-b,-a,d,c) in laws
    # Each mass is a count in an even population with p,p,q,q counts.
    for half in range(1,28):
        for p in range(half+1):
            q = half-p
            optimum = 2*half
            for x,w in product(range(q+1),repeat=2):
                y,z = x+p-q,w+p-q
                if not (0<=y<=p and 0<=z<=p):
                    continue
                for overlap in range(max(0,x+w-q),min(x,w)+1):
                    law = Counter()
                    for a,b,N,j1,j2,both in [(1,1,p,0,z,0),(1,-1,q,0,0,0),
                                              (-1,1,q,x,w,overlap),(-1,-1,p,y,0,0)]:
                        for k in range(N):
                            left = k<j1
                            right = k<both or j1<=k<j1+j2-both
                            c = b if a==1 or left else -b
                            d = -a if b==-1 or right else a
                            law[a,b,c,d] += 1
                    assert set(law)<=set(laws)
                    assert all(sum(v[i]*m for v,m in law.items())==0 for i in range(4))
                    assert law[-1,1,1,1]==overlap
                    assert overlap>=max(0,(x+y+w+z)//2-p)
                    optimum=min(optimum,overlap)
                    stats['two probe tables'] += 1
            assert optimum==max(0,q-2*p)
            stats['sharp overlap minima'] += 1


def main():
    stats = Counter()
    rng = Random(1157468)
    raw = Path(__file__).with_name('tmp').joinpath('wp-board-source.txt').read_text()
    boards = []
    for k,line in re.findall(r'^\s*(\d+): "([a-z0-9. ]+)",',raw,re.M):
        boards.append((int(k),[(i,j,int(c,36)) for i,row in enumerate(line.split())
                              for j,c in enumerate(row) if c!='.']))
    for n in range(3,12):
        for rate in [28,44,55,66,79,90]:
            boards.append((n,[(i,b,(i+b)%n) for i,b in product(range(n),repeat=2)
                               if rng.randrange(100)<rate]))
    for n,E in boards:
        audit(n,E,rng,stats)
        audit(n,[(t,b,i) for i,b,t in E],rng,stats)
    for n in range(2,8):
        for _ in range(12):
            corners(n,rng,stats)
    slot_checks(stats)
    paired_deletions(stats)
    two_probes(stats)
    print(dict(stats))


if __name__=='__main__':
    main()
