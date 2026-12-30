"""Finite accounting for even-returns.md and word-repetitions.md."""
from collections import Counter, defaultdict
from itertools import product
from random import Random

rnd = Random(1157284)
stats = Counter()


def neg(v):
    return tuple(-a for a in v)


def dist(v, w):
    return sum(abs(a-b) for a,b in zip(v,w))


def matrix(n, f):
    return [[f(a,b) for b in range(n)] for a in range(n)]


def mul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def tr(A):
    return list(zip(*A))


def board(n, rho, xor):
    I = range(n)
    out = list(I)
    rnd.shuffle(out)
    P = {(i,x):out[i^x if xor else (i+x)%n]
         for i,x in product(I,repeat=2) if rnd.random()<rho}
    T = {(i,z):x for (i,x),z in P.items()}
    J = {(x,z):i for (i,x),z in P.items()}
    assert len(P)==len(T)==len(J)
    D = [set() for _ in I]
    for i in I:
        for j in range(i):
            if rnd.random()<.78:
                D[i].add(j)
                D[j].add(i)
    for p,t in [(P,T),(T,P)]:
        check_paths(n,p,t,D)
    check_words(n,P,T,J,D)
    stats['boards']+=1


def check_paths(n,P,T,D):
    I = range(n)
    J = {(x,z):i for (i,x),z in P.items()}
    # A nonsymmetric endpoint mark stresses the reversed insertion.
    mark = {(i,a,p):rnd.randrange(2) for i,a,p in product(I,repeat=3)}
    for m in (2,4):
        if m==4 and n>5:
            continue
        marked = Counter()
        aug = Counter()
        unmarked = Counter()
        rev = Counter()
        for i in I:
            for word in product(sorted(D[i]),repeat=m):
                other = [l for l in I if set(word)<=D[l]]
                for t in I:
                    a = T.get((i,t))
                    if a is None:
                        continue
                    v = t
                    for j,k in enumerate(word):
                        v = (P if j%2 else T).get((k,v))
                        if v is None:
                            break
                    p = T.get((i,v))
                    if p is None or not mark[i,a,p]:
                        continue
                    marked[word]+=1
                    stats['marked walks']+=1
                    for l in other:
                        key = (i,l,a,p)
                        unmarked[key]+=1
                        if (l,a) in P:
                            rev[key]+=1
                            if (l,p) in P:
                                aug[key]+=1
        assert sum(unmarked.values())*n**(m+1)>=sum(marked.values())**2
        stats['common word bounds']+=1
        lhs = Counter()
        mid = Counter()
        final = Counter()
        for i,l in product(I,repeat=2):
            S = D[i]&D[l]
            M = matrix(n,lambda x,z:int(J.get((x,z)) in S))
            suffix = M if m==2 else mul(mul(M,tr(M)),M)
            L = {(y,k):T[i,t] for (k,y),t in P.items()
                 if k in S and (i,t) in T}
            assert len(L)==len({(y,a) for (y,k),a in L.items()})
            assert len(L)==len({(k,a) for (y,k),a in L.items()})
            for (y,k),a in L.items():
                for p in I:
                    if (i,p) not in P:
                        continue
                    val = suffix[y][P[i,p]]*mark[i,a,p]
                    if val:
                        lhs[i,l,a,p]+=val
                    # Here a is the last endpoint in the original order.
                    val = suffix[y][P[i,p]]*mark[i,p,a]
                    if val and (l,p) in P:
                        mid[i,l,p,a]+=val
                        if (l,a) in P:
                            final[i,l,p,a]+=val
                    stats['insertion terms']+=1
        assert lhs==unmarked and mid==rev and final==aug
        stats['joint activations']+=sum(aug.values())


def check_words(n,P,T,J,D):
    I = range(n)
    X = [tuple(2*((x,z) in J)-1 for z in I) for x in I]
    Z = list(zip(*X))
    load = Counter()
    keys = [set(),set(),set()]
    for (s,x),t in P.items():
        for b in D[s]:
            r = T.get((b,t))
            if (s,r) not in P:
                continue
            z = P[s,r]
            if (b,x) in P or (b,z) in T or (x,z) in J:
                continue
            load[x,b,z]+=1
            f = (x,b,z)
            for h in range(3):
                key = (s,)+f[:h]+f[h+1:]
                assert key not in keys[h]
                keys[h].add(key)
            stats['tip representations']+=1
    phi = {(i,x):P.get((i,x),max(I,key=lambda z:load[x,i,z]))
           for i,x in product(I,repeat=2)}
    psi = {(i,z):T.get((i,z),max(I,key=lambda x:load[x,i,z]))
           for i,z in product(I,repeat=2)}
    for cutoff in range(1,n+1):
        for triples in [[(x,i,z) for (i,x),z in phi.items()
                         if (i,x) in P or load[x,i,z]>=cutoff],
                        [(x,i,z) for (i,z),x in psi.items()
                         if (i,z) in T or load[x,i,z]>=cutoff]]:
            for h in range(3):
                hits = Counter(f[:h]+f[h+1:] for f in triples)
                assert all(k<=1+n//cutoff for k in hits.values())
                stats['completion pairs']+=len(hits)
    def V(i,g):
        return tuple((1-2*((i,x) in P))*g[phi[i,x]] for x in I)
    def W(i,g):
        return tuple((1-2*((i,z) in T))*g[psi[i,z]] for z in I)
    def follow(word,g,opposite=False):
        for step,i in enumerate(word):
            g = (W if (step%2)^opposite else V)(i,g)
        return g
    for m in (4,6):
        if m==6 and n>5:
            continue
        starts = defaultdict(set)
        omission = [set() for _ in range(m)]
        counted = 0
        for vertices in product(I,repeat=m):
            word = tuple(J.get((vertices[h],vertices[(h+1)%m]) if h%2==0
                               else (vertices[(h+1)%m],vertices[h])) for h in range(m))
            if None in word:
                continue
            x = vertices[0]
            assert x not in starts[word]
            starts[word].add(x)
            stats['cycles']+=1
            for j in range(m):
                key = (vertices[(j+1)%m],)+word[j+1:]+word[:j]
                assert key not in omission[j]
                omission[j].add(key)
            pref = word[:-1]
            last = word[-1]
            for h in set.intersection(*(D[b] for b in word)):
                counted+=1
                t = phi[h,x]
                eps = 2*((h,x) in P)-1
                # Move the extra letter across the prefix one letter at a time.
                chain = []
                for j in range(m):
                    v = follow(pref[:j],X[x])
                    v = (W if j%2 else V)(h,v)
                    v = follow(pref[j:],v,not (j%2))
                    chain.append(neg(v) if j%2 else v)
                assert chain[0]==follow(pref,V(h,X[x]),True)
                assert chain[-1]==neg(W(h,follow(pref,X[x])))
                chain.extend([neg(W(h,Z[vertices[-1]])),neg(W(h,V(last,X[x]))),
                              W(last,V(h,X[x]))])
                lhs = follow(pref,Z[t],True)
                rhs = X[psi[last,t]]
                if (last,t) not in T:
                    rhs = neg(rhs)
                if eps<0:
                    chain = [neg(v) for v in chain]
                chain = [lhs]+chain+[W(last,Z[t]),rhs]
                assert dist(lhs,rhs)<=sum(map(dist,chain,chain[1:]))
                stats['transported words']+=1
                stats['hole starts']+=eps<0
                stats['hole ends']+=(last,t) not in T
                stats['nonzero residual']+=lhs!=rhs
        assert counted==sum(len(v)*len(set.intersection(*(D[b] for b in w)))
                            for w,v in starts.items())


def boolean_tests():
    for freq in product(range(4),repeat=4):
        # Counts of (second input, desired output), first bit frozen.
        a,b,c,d = freq
        err = min(a,b)+min(c,d)
        assert err**2<=2*(a*b+c*d)
        signed = min(a+d,b+c)
        imbalance = abs(a+c-b-d)
        assert signed<=2*err+imbalance
        stats['boolean bounds']+=1
    for m in (4,6,8):
        even = [v for v in product((-1,1),repeat=m) if v.count(-1)%2==0]
        assert len(even)==2**(m-1)
        for mask in range(1<<m):
            value = 0
            for v in even:
                term = 1
                for j,u in enumerate(v):
                    if (mask>>j)&1:
                        term*=u
                value+=term
            assert value==len(even)*int(mask in [0,(1<<m)-1])
            stats['parity expansions']+=1


def profile_tests():
    # Three-edge cancellation and removal of the changing prediction bit.
    signs = (-1,1)
    for ca,ex,cr,ev in product(signs,repeat=4):
        first,middle,last = ca*ex,cr*ex,cr*ev
        assert ca*ev==first*last*middle
        stats['outer identities']+=1
    for a,i,j in product(range(8),repeat=3):
        t = a^i
        x = t^j
        z = x^i
        assert a^j==z
        stats['binary triangle checks']+=1
    for h in (1,2,3,4):
        hist = Counter()
        for vec in product(signs,repeat=2*h):
            hist[tuple(vec[j]*vec[j+1] for j in range(0,2*h,2))]+=1
        assert len(hist)==2**h and set(hist.values())=={2**h}
    for n in range(2,12):
        for _ in range(15):
            S = range(n)
            B = matrix(n,lambda i,l:rnd.choice(signs))
            A = matrix(n,lambda i,l:rnd.choice(signs))
            centres = [rnd.randrange(n) for _ in range(rnd.randint(1,n))]
            approx = [B[rnd.choice(centres)] for i in S]
            blocks = defaultdict(list)
            for l,col in enumerate(zip(*approx)):
                blocks[col].append(l)
            for group in blocks.values():
                charged = 0
                for i,l,k in product(S,group,group):
                    for bit in (0,1):
                        value = A[i][l]*B[i][l]**bit*A[i][k]*B[i][k]**bit
                        assert (value!=A[i][l]*A[i][k])==bool(bit and B[i][l]!=B[i][k])
                        charged+=value!=A[i][l]*A[i][k]
                        stats['paired bit tests']+=1
                assert charged<=2*len(group)*sum(B[i][l]!=approx[i][l]
                                                 for i,l in product(S,group))
                stats['type budgets']+=1


def centered_tests():
    # A centered indicator of a k-subset, scaled to have norm infinity one.
    # A balanced sign can saturate the smaller part. Average over which
    # coordinates in the larger part receive the same sign.
    from math import comb
    for n in range(2,70):
        for k in range(1,n//2+1):
            c = n-k
            sum_num,den = 0,1
            for h in (n//2,n-n//2):
                j = h-k
                hits = comb(c-1,j-1) if j else 0
                ways = comb(c,j)
                sum_num,den = sum_num*ways+(2*hits-ways)*den,den*ways
            assert c*sum_num==-2*k*den
            stats['balanced averages']+=1
            for d in range(1,k+1):
                assert d*k*(n-d)**2>=d*d*(n-d)*(n-k)
                stats['degree inequalities']+=1


if __name__=='__main__':
    for n in range(3,8):
        for trial in range(6):
            board(n,.53+.07*trial,n==4 and trial%2)
    boolean_tests()
    profile_tests()
    centered_tests()
    print(dict(stats))
