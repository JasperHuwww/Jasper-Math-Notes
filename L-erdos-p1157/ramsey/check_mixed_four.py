"""Exact checks for the overlap coupling, defect weights and edge choices."""
from fractions import Fraction as F
from itertools import product
from random import Random


def overlap(rng):
    total=bare=zero=0
    for j in (2,3):
        for _ in range(500):
            weights=[[rng.randrange(10) for _ in range(6)] for h in range(j)]
            masses=[sum(w) for w in weights]
            assert min(masses)>0
            pi=[[F(x,m) for x in w] for w,m in zip(weights,masses)]
            common=[min(col) for col in zip(*pi)]
            d=1-sum(common)
            assert d<=sum(sum(abs(q-r) for q,r in zip(pi[0],p)) for p in pi[1:])/2
            for i,c in enumerate(common):
                for h in range(j):
                    assert 0<=c<=pi[h][i]
                    zero+=pi[h][i]==0
            means=[[F(rng.randrange(x+1),x) if x else F(0) for x in w] for w in weights]
            approx=[F(rng.randrange(9),8) for _ in common]
            active=[rng.randrange(2) for _ in common]
            error=sum(q*abs(mu-w) for ph,mh in zip(pi,means)
                      for q,mu,w in zip(ph,mh,approx))
            value=F(0)
            for i,c in enumerate(common):
                term=c*active[i]
                for mh in means:
                    term*=mh[i]
                value+=term
            rhs=sum(q*hit*w**j for q,hit,w in zip(pi[0],active,approx))
            assert value>=rhs-d-error
            # Replacing the conditional product by a product of mismatched marginals
            # is unjustified even at zero estimation error.
            if sum(c*w**j for c,w in zip(common,approx))<sum(q*w**j for q,w in zip(pi[0],approx)):
                bare+=1
            total+=1
    assert bare and zero
    print("couplings, missing common-mass charge failures, zero atoms",total,bare,zero)


def det(u,v):
    return u[0]*v[1]-u[1]*v[0]


def rank_defect():
    # Two lifts in a model of exponent three. Defect weight given the sampled value.
    field=list(range(3))
    pairs=list(product(field,repeat=2))
    coeff=list(product(pairs,repeat=2))
    good=[(a,b) for a,b in coeff if det(a,b)%3]
    assert len(good)==48
    aggregate={t:F(0) for t in pairs}
    raw={t:F(0) for t in pairs}
    samples=0
    for y in pairs:
        def image(a):
            return sum(i*j for i,j in zip(y,a))%3
        counts={t:[0,0] for t in pairs}
        for a,b in coeff:
            counts[image(a),image(b)][int(bool(det(a,b)%3))]+=1
        for t,(fail,success) in counts.items():
            n=fail+success
            if n:
                defect=F(fail,n)
                aggregate[t]+=F(n,len(coeff))*(1-defect)
                raw[t]+=F(n,len(coeff))
                samples+=1
    for t in pairs:
        assert aggregate[t]==F(len(good),len(coeff))
    assert raw[(0,0)]>1
    print("defect atoms, raw zero ratio, retained zero ratio",samples,raw[(0,0)],aggregate[(0,0)])


def slots(rng):
    # The same edge can be valid in only one of the copies.
    edges=nonvalid=0
    for m in (5,25,35):
        for j in (2,3):
            for _ in range(300):
                r,s=[tuple(rng.randrange(m) for _ in range(2)) for _ in range(2)]
                selected=rng.randrange(j)
                b=[rng.randrange(m) for _ in range(j)]
                B=[(v+det(r,s)+(h!=selected))%m for h,v in enumerate(b)]
                w,x,y=[rng.randrange(m) for _ in range(3)]
                for h in range(j):
                    # Origins zero, X_i=(r,w+x), Y_i=(-r,w-x+2b_i).
                    a=(x+y-2*B[h]+det(r,s))%m
                    c=(x+y-2*b[h]+det(s,r))%m
                    assert (a==c)==(h==selected)
                    nonvalid+=a!=c
                edges+=1
    print("edge labels, invalid copies requiring a substitute symbol",edges,nonvalid)


if __name__=="__main__":
    rng=Random(11571163)
    overlap(rng)
    rank_defect()
    slots(rng)

