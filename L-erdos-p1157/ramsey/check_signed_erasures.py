"""Finite accounting checks for signed-erasures.md, standard library only."""
from collections import defaultdict
from fractions import Fraction as R
from itertools import product
from math import exp, factorial, log
from random import Random


def margins():
    def lower_exp(x):
        return sum(x**k / factorial(k) for k in range(25))
    assert lower_exp(R(3))>20 and lower_exp(R(4))>50
    assert lower_exp(R(266,100))>R(169,12)
    out = []
    for c, gain, lam, kap, beta in (
        (3,R(19,20),R(1,300),R(1,10000),R(8,100)),
        (4,R(49,50),R(1,800),R(1,100000),R(11,100))):
        gap = gain*(R(1,4)-13*lam)-c*kap/(2*lam)-R(183,100)*beta
        assert gap>0
        out.append(gap)
    return out


def partial_integrals():
    count = 0
    for i in range(101):
        s = R(i,200)
        d0 = min(R(1,2),13*s/2)
        for j in range(101):
            d = R(j,200)
            assert s*d-d*d/13<=s*d0-d0*d0/13
            assert 12+2*d<=13
            count += 1
    return count


def kl(a,b):
    return sum(float(x)*log(x/y) for x,y in zip(a,b) if x)


def norm(w):
    return [R(v,sum(w)) for v in w]


def project(prob,channel):
    return [sum(x*y for x,y in zip(prob,col)) for col in zip(*channel)]


def tilt_tests(rng):
    tests = heavy = 0
    for _ in range(800):
        n = rng.randint(4,10)
        prior = norm([rng.randint(1,20) for _ in range(n)])
        posterior = norm([rng.randint(0,20) for _ in range(n)]+[1])
        posterior[0] += posterior.pop()
        h = [x>2*y for x,y in zip(posterior,prior)]
        l = 1-sum(x for x,b in zip(posterior,h) if b)
        if not l:
            continue
        X = [rng.choice((-1,1)) for _ in range(n)]
        law = [x*(not b)/l for x,b in zip(posterior,h)]
        low = min(sum(x for x,v in zip(law,X) if v==sg) for sg in (-1,1))
        if not low:
            continue
        channel = [norm([rng.randint(0,5),rng.randint(1,4),rng.randint(0,7)])
                   for _ in range(n)]
        light = project(law,channel)
        output = project(posterior,channel)
        wrong = sum(w*row[1-v] for w,row,v in zip(law,channel,X))
        sum_errors = 0
        for sign in (-1,1):
            x = sum(w for w,v in zip(law,X) if v==-sign)
            change = [w if b else w*(v==-sign)/x for w,b,v in zip(posterior,h,X)]
            altered = project(change,channel)
            k = sign+1
            yh = output[k]-l*light[k]
            err = sum(w*row[k] for w,row,v in zip(law,channel,X) if v==-sign)/x
            assert altered[k]==l*err+yh and sum(change)==1
            sum_errors += err
            a = kl(change,posterior)
            assert abs(a-l*log(1/x))<1e-12
            out = kl(altered,output)
            bit = kl([altered[k],1-altered[k]],[output[k],1-output[k]])
            assert bit-1e-12<=out<=a+1e-12
            for c in (3,4):
                assert bit+1e-12>=(1-exp(-c))*output[k]-c*altered[k]
                assert bit+1e-12>=l*((1-exp(-c))*light[k]-c*err)-c*(1-l)
            tests += 1
            heavy += int(l<1)
        assert low*sum_errors<=wrong
    return tests,heavy


def sign_checks():
    count = 0
    for sigma,f,h,g,F,H,G,w in product((-1,1), repeat=8):
        x = f if g==sigma else h
        y = F if G==sigma else H
        obs = (F+H)//2
        assert (x==1)==((f==1 and g==sigma) or (h==1 and -g==sigma))
        assert not obs or obs==y
        assert (obs==-x)<=int(w!=x)+int(w!=y)
        assert int(w!=x)==int(w==1)-int(x==1)+2*int(w==-1 and x==1)
        count += 1
    return count


def latin_checks(rng):
    total = pairs = different = 0
    for n in range(5,14):
        for run in range(6):
            by_s = {}
            rows,syms = {},{}
            for i,j in product(range(n),repeat=2):
                if rng.randrange(10)<6:
                    t = (i+j)%n if run%2 else (i^j) if n==8 else (i-j)%n
                    by_s[i,j] = t
                    rows[j,t] = i
                    syms[i,t] = j
            roots = defaultdict(dict)
            keys = set()
            for (r,b),t in by_s.items():
                for s in range(n):
                    if (s,t) not in rows or (r,s) not in by_s:
                        continue
                    a,c = rows[s,t],by_s[r,s]
                    if (a,b) in by_s or (a,c) in syms or (b,c) in rows:
                        continue
                    assert (b,s,t) not in keys
                    keys.add((b,s,t))
                    assert s not in roots[a,b,c]
                    assert by_s[a,s]==t and rows[b,t]==r
                    roots[a,b,c][s]=t
                    total += 1
            for (a,b,c),rep in roots.items():
                for (s,t),(j,u) in product(rep.items(),repeat=2):
                    for sigma in (-1,1):
                        wrong = errs1 = errs2 = 0
                        for p in range(n):
                            if (p,b) not in by_s:
                                continue
                            z=by_s[p,b]
                            f,h=2*((p,s) in by_s)-1,2*((s,z) in rows)-1
                            F,H=2*((p,j) in by_s)-1,2*((j,z) in rows)-1
                            x=f if 2*((p,t) in syms)-1==sigma else h
                            y=F if 2*((p,u) in syms)-1==sigma else H
                            w=(2*((a,z) in syms)-1)*(2*((p,c) in syms)-1)
                            wrong += (F+H)//2==-x
                            errs1 += w!=x
                            errs2 += w!=y
                        assert wrong<=errs1+errs2
                        pairs += 1
                        different += int(s!=j)
    assert different
    return total,pairs,different


def test_constants():
    # Scale the inequalities by k or by r before checking the fixed margins.
    alpha, eta = R(999,1000),R(1,1000)
    gamma = R(161,1000)
    assert alpha*gamma>R(16,100)
    lower = R(1,2)-R(14,5000)-R(5000,2*10**6)
    assert lower==R(4947,10000)
    assert lower**2>R(3,2)*gamma/(1-eta)
    assert lower>0
    assert R(8,10000)/(alpha*R(1,100))+eta<R(82,1000)
    assert R(1,1000)/(alpha*R(1,100))+eta<R(102,1000)
    assert R(33,100)-R(82,1000)==R(248,1000)
    assert (R(33,100)-R(102,1000))/(1-R(102,1000))>R(248,1000)
    assert R(3,2)*R(1,100)/(1-eta)<R(123,1000)**2
    return lower,lower**2-R(3,2)*gamma/(1-eta)


def moving_checks(rng):
    # Compare weighted sums on both parameter grids before any asymptotic cut use.
    counts = [0]*5
    for run in range(90):
        n = 5+run%9
        board = {(a,s):(a+s)%n for a,s in product(range(n),repeat=2)
                 if rng.randrange(10)<6}
        labels = {(a,t):s for (a,s),t in board.items()}
        rows = {(s,t):a for (a,s),t in board.items()}
        chosen = {s for s in range(n) if rng.randrange(5)}
        mark = {(a,t) for (a,s),t in board.items() if s in chosen and rng.randrange(4)}
        test = {(a,b,p):rng.randint(-4,4) for a,b,p in product(range(n),repeat=3)}
        def f(p,s):
            return 2*((p,s) in board)-1
        def h(s,z):
            return 2*((s,z) in rows)-1
        def g(p,t):
            return 2*((p,t) in labels)-1
        full = linear = mixed = reordered = 0
        direct = transformed = excluded = omitted = 0
        for a,b,p,t in product(range(n),repeat=4):
            if (a,t) not in mark or b not in chosen or (a,b) in board or (p,b) not in board:
                continue
            z,s = board[p,b],labels[a,t]
            w = test[a,b,p]
            linear += w*g(p,t)*h(s,z)
            mixed += w*h(b,t)*g(p,t)*h(s,z)
            if (b,t) not in rows:
                continue
            full += w*g(p,t)*h(s,z)
            counts[1] += 1
            r = rows[b,t]
            for sigma in (-1,1):
                X = f(p,s) if g(p,t)==sigma else h(s,z)
                D2 = sigma*g(p,t)*(f(p,s)-h(s,z))
                assert 2*X==D2+f(p,s)+h(s,z)
                counts[2] += 1
            transformed += w
            if (r,s) not in board:
                assert f(r,s)==f(a,b)
                excluded += w
                counts[3] += 1
                continue
            c = board[r,s]
            if (a,c) in labels or (b,c) in rows:
                assert g(a,c)==g(r,t) or h(b,c)==h(s,t)
                omitted += w
                counts[4] += 1
        for (a,s),t in board.items():
            if (a,t) not in mark:
                continue
            for b in chosen:
                if (b,t) not in rows or (a,b) in board:
                    continue
                r = rows[b,t]
                if (r,s) not in board:
                    continue
                c = board[r,s]
                if (a,c) in labels or (b,c) in rows:
                    continue
                direct += sum(test[a,b,p] for p in range(n) if (p,b) in board)
        for a,z in product(range(n),repeat=2):
            for b in chosen:
                if (b,z) not in rows or (a,b) in board:
                    continue
                p = rows[b,z]
                for t in range(n):
                    if (a,t) not in mark:
                        continue
                    s = labels[a,t]
                    uprime = h(b,t)*g(p,t)
                    reordered += test[a,b,p]*h(s,z)*uprime
        assert transformed==direct+excluded+omitted
        assert mixed==reordered and 2*full==linear+mixed
        counts[0] += 1
    return counts


def block_duality(rng):
    # Independent finite verification of the signed support function on a weight.
    for _ in range(200):
        n = 5
        col = [[rng.choice((-1,0,1)) for _ in range(n)] for _ in range(6)]
        weight = [rng.randrange(10) for _ in col]
        sums = [sum(w*x for w,x in zip(weight,values)) for values in zip(*col)]
        assert sum(abs(t) for t in sums)==max(
            sum(v*t for v,t in zip(test,sums)) for test in product((-1,1), repeat=n))


def raw_moments(rng):
    # The identities retain the two cut residuals and both skew residuals.
    boards = records = splits = 0
    for run in range(72):
        n = 4+run%9
        pairs = list(product(range(n),repeat=2))
        E = {(a,s):(a+s)%n for a,s in pairs if rng.randrange(8)<5}
        S = {(a,t):s for (a,s),t in E.items()}
        T = {(s,t):a for (a,s),t in E.items()}
        def f(a,s):return 2*((a,s) in E)-1
        def h(s,t):return 2*((s,t) in T)-1
        def g(a,t):return 2*((a,t) in S)-1
        A = {(a,p):sum(f(p,S[a,t])*g(p,t) for t in range(n) if (a,t) in S)
             for a,p in pairs}
        B = {(t,z):sum(g(a,z)*h(S[a,t],z) for a in range(n) if (a,t) in S)
             for t,z in pairs}
        term1 = term2 = cutH = cutF = 0
        for a,p,b,t in product(range(n),repeat=4):
            if (p,b) not in E or (a,t) not in S:
                continue
            z,s = E[p,b],S[a,t]
            u = g(a,z)*g(p,t)
            if (a,b) not in E:
                cutH += u*f(p,s)*h(b,t)
            if (b,t) in T:
                cutF += u*h(s,z)*f(a,b)
            if (a,b) in E or (b,t) not in T:
                continue
            records += 1
            term1 += u*f(p,s)
            term2 += u*h(s,z)
        lin1 = sum(A[a,p]*sum(g(a,E[p,b]) for b in range(n) if (p,b) in E)
                   for a,p in pairs)
        lin2 = sum(B[t,z]*sum(g(T[b,z],t) for b in range(n) if (b,z) in T)
                   for t,z in pairs)
        assert 4*term1==2*cutH+lin1-sum(A[a,p]*A[p,a] for a,p in pairs)
        assert 4*term2==-2*cutF+lin2+sum(B[t,z]*B[z,t] for z,t in pairs)
        for D in (A,B):
            assert -sum(D[i,j]*D[j,i] for i,j in pairs)==sum(
                D[i,j]**2-D[i,j]*(D[i,j]+D[j,i]) for i,j in pairs)
        for L,Y,X,r in product((-1,1),repeat=4):
            W = L*Y
            mass = int(W==1 and X==-1 and L==r)-int(W==-1 and X==1 and L==r)
            assert 4*mass==W-X+r*(Y-L*X)
            splits += 1
        boards += 1
    return boards,records,splits


def hidden_activation(rng):
    # Full posterior, light law and tilt may all have different activation.
    cases = heavy = zero = ties = changed = 0
    for run in range(160):
        n = rng.randint(4,9)
        prior = norm([rng.randint(1,20) for _ in range(n)])
        post = norm([rng.randint(1,20) for _ in range(n)])
        if run%8==0:
            post = prior = norm([1]*n)
        h = [x>2*y for x,y in zip(post,prior)]
        l = 1-sum(w for w,b in zip(post,h) if b)
        law = [w*(not b)/l for w,b in zip(post,h)]
        cutoff = R(1,8)
        tilted_err = orig_err = 0
        # A channel on (b,c) independent of the fresh probe z.
        labels = 5
        channel = [norm([rng.randint(0,8) for _ in range(labels*2)]+[1])
                   for _ in range(n)]
        for row in channel:
            row[0] += row.pop()
        for z in range(11):
            L = [rng.choice((-1,1)) for _ in range(n)]
            nu = sum(x*w for x,w in zip(L,law))
            q = (1-abs(nu))/2
            if q<cutoff:
                continue
            minority = -1 if nu>=0 else 1
            tilt = [w if b else w*(v==minority)/q for w,v,b in zip(post,L,h)]
            assert sum(tilt)==1
            active = [rng.randrange(2) if z else 0 for _ in range(labels)]
            signs = [active[k//2]*rng.choice((-1,1)) for k in range(labels*2)]
            ternary = [[sum(p for p,x in zip(row,signs) if x==v)
                        for v in (-1,0,1)] for row in channel]
            r0,r1 = project(post,ternary),project(tilt,ternary)
            d0,d1 = 1-r0[1],1-r1[1]
            y0 = (r0[2]-r0[0])/d0 if d0 else 0
            y1 = (r1[2]-r1[0])/d1 if d1 else 0
            diff = abs(d1*y1-d0*y0)
            Z = [(v-nu)/(2*q) for v in L]
            assert diff==l*abs(sum(w*t*(r[2]-r[0]) for w,t,r in zip(law,Z,ternary)))
            k0,k1 = kl(tilt,post),kl(r1,r0)
            assert abs(k0-l*log(1/q))<1e-12
            assert d1*(y1-y0)**2/2<=k1+1e-12<=k0+2e-12
            assert diff<=(2*d1*max(k1,0))**0.5+abs(d1-d0)+1e-12
            tilted_err += abs(d1-R(1,2))
            orig_err += sum(w*abs(r[1]-R(1,2)) for w,r in zip(post,ternary))
            cases += 1
            heavy += l<1
            changed += d0!=d1
            zero += d1==0
            ties += q==R(1,2)
        assert cutoff*tilted_err<=orig_err
    return cases,heavy,zero,ties,changed


if __name__=="__main__":
    print("Hidden probes, heavy cases, null activations, ties, shifts",
          hidden_activation(Random(1157405)))
    rng = Random(1157401)
    print("First moment boards, records, splits",raw_moments(Random(1157404)))
    print("Block margins",test_constants())
    print("Boards, active tests, sign expansions, angle exclusions, outer exclusions",
          moving_checks(Random(1157402)))
    block_duality(Random(1157403))
    print("Block support checks",200)
    print("Margins",margins())
    print("Partial integral comparisons",partial_integrals())
    print("Two-sided tilts and heavy cases",tilt_tests(rng))
    print("Sign assignments",sign_checks())
    print("Latin triangles, paired sign tests, different representations",latin_checks(rng))
