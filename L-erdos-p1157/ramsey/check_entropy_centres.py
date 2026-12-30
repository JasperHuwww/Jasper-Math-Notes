"""Finite accounting for entropy-centres.md. Standard library only."""
from fractions import Fraction as R
from itertools import combinations, product
from math import log, factorial, sqrt
from random import Random


SHIFT = R(7,25)


def certificate():
    def f(j,x):
        return x*(j-x)/(j+x)
    def slope(j,x):
        return 2*j*j/(j+x)**2-1
    assert slope(2,R(1,2)) == SHIFT
    x,y=R(226,1000),R(199,1000)
    a2,a4=slope(2,x),slope(4,y)
    ell=(a4+SHIFT)/(a2+a4)
    assert 0<ell<1
    k=SHIFT+2*(1-ell)*a4
    b0=2*ell*(f(2,x)-x*a2)+2*(1-ell)*(f(4,y)-y*a4)
    assert k>0 and -2*SHIFT+2*ell*a2-2*(1-ell)*a4==0
    cut=b0+(R(3,5)+k-2*b0)**2/(8*k)
    assert cut<R(308,1000)
    tests=0
    for i in range(101):
        t=R(i,100)
        assert 2*f(2,t)+SHIFT*(1-2*t)<=R(3,5)
        for j in range(i+1):
            d=R(j,100)
            assert SHIFT*(t-2*d)+2*min(f(2,d),f(4,t-d))<=b0+k*t
            tests+=1
    def exp_lower(z):
        return sum(z**i/factorial(i) for i in range(20))
    assert exp_lower(R(236,100))>R(21,2)
    assert exp_lower(R(108,100))>R(35,12)
    a,b=(1-SHIFT)**2,(1+SHIFT)**2
    cost=(a+6*b)/7+max(R(336,100)*a+b/2,R(208,100)*b-b/2)
    assert cost==R(4067072,10**6)<R(41,10)
    base=(R(3,10)+R(308,1000))/2
    beta=(R(1,3)-base)**2/(4*R(41,10))
    assert beta==R(121,2306250)>R(1,20000)
    return tests,cut,cost,beta


def entropy(w):
    s=sum(w)
    return -sum((x/s)*log(x/s) for x in w if x)


def conditional_tests(rng):
    # Compute actual divergences including the varying activation.
    counts=[0]*5
    for run in range(72):
        for i in range(1,50):
            plus=R(i,50)
            nu=2*plus-1
            s=1 if nu>=SHIFT else -1
            p=1-plus if s==1 else plus
            assert p>0
            P={1:plus,-1:1-plus}
            law={}
            for j in (-1,1):
                vals=[rng.randrange(11) for _ in range(3)]
                if run%8==0:
                    vals=[0,1,0] if j==1 else [4,5,1]
                if not sum(vals):
                    vals[1]=1
                law[j]=[R(a,sum(vals)) for a in vals]
            mixed=[sum(P[j]*law[j][i] for j in P) for i in range(3)]
            y={j:2*(law[j][2]-law[j][0]) for j in P}
            d={j:1-law[j][1] for j in P}
            v={j:y[j]/(2*d[j]) if d[j] else 0 for j in P}
            mean=2*(mixed[2]-mixed[0])
            r=1-mixed[1]
            active=mean/(2*r) if r else 0
            gain=sum(P[j]*(j-SHIFT)*y[j] for j in P)
            move=s*(1-s*SHIFT)*(1-p)*(y[s]-y[-s])
            assert gain==(nu-SHIFT)*y[-s]+move
            bound=R(rng.randrange(81),80)
            error=max(0,s*y[-s]-bound)
            assert gain<=abs(nu-SHIFT)*(bound+error)+move
            info=entropy(mixed)-sum(float(P[j])*entropy(law[j]) for j in P)
            act=sum(P[j]*d[j]*(v[j]-active)**2 for j in P)/2
            assert info+1e-12>=act
            var=p*(1-p)*(y[1]-y[-1])**2/4
            assert var==sum(P[j]*(y[j]-mean)**2 for j in P)/4
            residual=abs(act-var)
            assert residual<=6*(abs(r-R(1,2))+sum(P[j]*abs(d[j]-R(1,2)) for j in P))
            h=entropy([p,1-p])
            cost=float((1-s*SHIFT)**2*(1-p)/p)*h
            assert abs(move)<=2*sqrt(max(0,(info+float(residual))/h)*cost)+1e-7
            assert (1-p)/p*h<=1+log(1/p)-p+1e-12
            counts[0]+=1
            counts[1]+=p>R(1,2)
            counts[2]+=p==R(1,2)
            counts[3]+=d[-1]!=d[1]
            counts[4]+=min(d.values())==0
    # Sign check for the invalid alternative from the exploratory calculation.
    L,Y,B=-1,1,-1
    assert L*Y-B==0 and L*(Y-B)==-2
    return counts


def trees(rng):
    stats=[0]*6
    for trial in range(96):
        count=80+trial%45
        cutoff=R(1,8)
        prior=[rng.randrange(1,5) for _ in range(count)]
        total=sum(prior)
        # A noisy terminal channel with a row-specific tilt.
        W=[]
        for i in range(count):
            values=[rng.randrange(5) for _ in range(5)]
            values[i%5]+=9
            W.append([x/sum(values) for x in values])
        features=[]
        for k in range(0 if trial%8==0 else 1+trial%9):
            features.append([rng.randrange(12)<=k+1 for _ in range(count)])
        threshold=R(1,6+trial%3)
        T=-log(threshold)
        limit=-log(cutoff)
        def mass(rows):
            return sum(prior[i] for i in rows)
        def out(rows):
            sz=mass(rows)
            return [sum(prior[i]*W[i][k] for i in rows)/sz for k in range(5)]
        all_rows=list(range(count))
        info=entropy(out(all_rows))-sum(prior[i]*entropy(W[i]) for i in all_rows)/total
        # Independently compute weighted node sums and leaf quantities.
        queue=[(all_rows,0.0)]
        h_path=[0.0]*count
        s_path=[0.0]*count
        h_nodes=used=gain_nodes=variances=0.0
        paths=[]
        while queue:
            rows,cur=queue.pop()
            mu=R(mass(rows),total)
            if mu<=threshold:
                s=-log(mu)
                assert T-1e-11<=s<=T+limit+1e-11
                paths.append((float(mu),s,cur,entropy(out(rows))))
                for i in rows:
                    s_path[i]=s
                    assert abs(h_path[i]-cur)<1e-11
                stats[3]+=1
                continue
            assert max(prior[i]/mass(rows) for i in rows)<0.25
            base=entropy(out(rows))
            def evaluate(yes,no):
                p=R(mass(yes),mass(rows))
                h=entropy([p,1-p])
                value=base-float(p)*entropy(out(yes))-float(1-p)*entropy(out(no))
                return value/h,h,value
            score=-1.0
            for feat in features:
                yes=[i for i in rows if feat[i]]
                no=[i for i in rows if not feat[i]]
                p=R(mass(yes),mass(rows))
                if cutoff<=p<=1-cutoff:
                    a,b,c=evaluate(yes,no)
                    if a>score:
                        score,h,gain,sides=a,b,c,(yes,no)
            if score<0:
                yes=[]
                for i in rows:
                    yes.append(i)
                    if 4*mass(yes)>=mass(rows):
                        break
                no=rows[len(yes):]
                _,h,gain=evaluate(yes,no)
                score=0.0
                sides=(yes,no)
                stats[2]+=1
            assert -1e-12<=score<=1+1e-12
            h_nodes+=float(mu)*h
            used+=float(mu)*h*score
            gain_nodes+=float(mu)*gain
            for i in rows:
                h_path[i]+=h
            for part in sides:
                p=R(mass(part),mass(rows))
                assert cutoff<=p<=1-cutoff
                variances+=float(mu*p)*(-log(p)-h)**2
                queue.append((part,cur+h))
                stats[4]+=1
            stats[1]+=1
        leaf_info=entropy(out(all_rows))-sum(p*ent for p,s,h,ent in paths)
        assert abs(leaf_info-gain_nodes)<1e-10
        assert used<=leaf_info+1e-10<=info+2e-10
        assert abs(h_nodes-sum(p*s for p,s,h,ent in paths))<1e-10
        assert abs(h_nodes-sum(p*h for p,s,h,ent in paths))<1e-10
        assert abs(sum(p*(s-h)**2 for p,s,h,ent in paths)-variances)<1e-10
        assert abs(sum(prior[i]*h_path[i]/h_nodes for i in all_rows)/total-1)<1e-10
        l1=sum(p*abs(h/h_nodes-1) for p,s,h,ent in paths)
        assert l1<=(sqrt(variances)+limit)/h_nodes+1e-10
        stats[5]+=l1>1e-8
        stats[0]+=1
    return stats


def bundles():
    # A family with a prescribed first record and zero or one extra record.
    # The slot types give different residues of the final size modulo three.
    def triangle(a,j,i):
        return ((a,j,i),(i,0,i),(i,j,a))
    stats=[0]*3
    for m in range(2,11):
        first=[triangle(0,i,i) for i in range(1,m+1)]
        for s in range(3):
            v=m+3
            other=[[],[triangle(v,m+1,1),triangle(v,m+2,2)],
                      [triangle(v,1,m+1),triangle(v,m+1,2)]][s]
            board=set(sum(first+other,()))
            for d,e in combinations(range(3),2):
                assert len({(x[d],x[e]) for x in board})==len(board)
            for a in [0,v]:
                assert not any((x==a and y==0) or (y==0 and z==a)
                               or (x==a and z==a) for x,y,z in board)
            base=set(sum(first[:2]+other,()))
            observed=set()
            for k in range(m-1):
                for selected in combinations(first[2:],k):
                    result=frozenset(base.union(sum(selected,())))
                    assert result not in observed
                    observed.add(result)
                    size=3*(2+int(s>0)+k)+s
                    assert len(result)==size
                    assert sum(len({x[d] for x in result}) for d in range(3))==size+3
                    recovered={triangle(0,j,z) for a,j,z in result-base if a==0}
                    assert recovered==set(selected)
                    stats[s]+=1
            assert len(observed)==2**(m-2)
    return stats


def deletion_tests():
    # Integral thresholds allow exhaustive checks at small sizes.
    count=0
    for threshold in range(1,13):
        for m in range(1,57):
            for kept in range(m+1):
                deleted=m-kept
                rich=int(m>threshold)
                high=int(2*kept>threshold)
                assert high*kept>=rich*m-2*deleted
                assert 2*kept**2>=threshold*(rich*m-2*deleted)
                count+=1
    return count


if __name__=="__main__":
    print("Tangents, cut, information factor, beta",certificate())
    print("Responses, nonminority targets, ties, varying activation, null cases",
          conditional_tests(Random(1157409)))
    print("Trees, live nodes, fallbacks, leaves, branches, nonuniform finite weights",
          trees(Random(1157410)))
    print("Glued subsets by residue",bundles())
    print("Deletion inequalities",deletion_tests())
