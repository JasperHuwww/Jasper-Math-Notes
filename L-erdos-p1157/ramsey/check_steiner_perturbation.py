"""Finite audit of the balanced order, span and overlap tests in steiner-perturbation."""
from collections import Counter, defaultdict
from itertools import product, permutations, combinations
from random import Random

rng=Random(291213)
stats=Counter()
sizes=Counter()


def binary(n):
    return {frozenset((i,j,i^j)) for i,j in combinations(range(1,n+1),2)}


def bose(m):
    # Bose construction on three copies of the cyclic quasigroup of odd order m.
    T={frozenset((3*i,3*i+1,3*i+2)) for i in range(m)}
    for a,b in combinations(range(m),2):
        c=(a+b)*((m+1)//2)%m
        for i in range(3):
            T.add(frozenset((3*a+i,3*b+i,3*c+(i+1)%3)))
    return T


def affine(p,d):
    mult4=((0,0,0,0),(0,1,2,3),(0,2,3,1),(0,3,1,2))
    def move(x,y,q):
        if p==4:
            return tuple(i^mult4[q][j] for i,j in zip(x,y))
        return tuple((i+q*j)%p for i,j in zip(x,y))
    V=list(product(range(p),repeat=d))
    at={x:i for i,x in enumerate(V)}
    T=set()
    for y in V[1:]:
        if next(v for v in y if v)!=1:
            continue
        seen=set()
        for x in V:
            if x in seen:
                continue
            B={move(x,y,q) for q in range(p)}
            seen.update(B)
            T.add(frozenset(at[z] for z in B))
    return T


def indices(T):
    pair={}
    star=defaultdict(list)
    for F in T:
        for i in F:
            star[i].append(F)
            for j in F-{i}:
                assert (i,j) not in pair
                pair[i,j]=F
    return pair,star


def sequence(A,x,y,B,C,pair,k):
    sides=(x,y)
    near=B-A
    frontier=near
    small=None
    for radius in range(2*k+3):
        if any((u,w) not in pair for u in sides for w in frontier):
            stats['spoiled']+=1
            return None
        if radius==k+1:
            small=near
        frontier=frozenset(z for u in sides for w in frontier
                           for z in pair[u,w] if z not in A and z not in near)
        near=near|frontier
        if not frontier:
            small=near if small is None else small
            break
    out=[]
    fresh=set(B-A)
    while fresh and len(out)<k:
        start=C if not out else pair[x,min(fresh)]
        comp=set()
        candidates={x:{start},y:set()}
        while len(out)<k:
            u=sides[len(out)%2]
            if not candidates[u]:
                assert len(out)%2==0 and not candidates[x] and not candidates[y]
                break
            F=min(candidates[u],key=sorted)
            candidates[u].remove(F)
            assert F not in out
            assert F&A=={u}
            if comp:
                assert any(F&G and u not in G for G in comp)
            else:
                assert F&B
            comp.add(F)
            out.append(F)
            fresh.difference_update(F)
            other=y if u==x else x
            for z in F-A:
                G=pair[other,z]
                if G not in comp:
                    candidates[other].add(G)
        stats['components']+=1
    assert out[0]==C and all(F-A<=small for F in out)
    assert len(out)>=2
    if len(out)<k:
        assert len(out)%2==0
        assert B-A<=set().union(*out)
        assert len(set().union(*out)-A)*2==len(out)*(len(A)-1)
        stats['exhausted']+=1
    stats['ordered']+=1
    return small,out


def build(A,v,x,y,group,k):
    left=k-1
    take=[]
    for B,L in group:
        assert left>=2
        l=min(len(L),left-1)
        left-=1+l
        if left==1:
            assert l==len(L) and l>=2
            l-=1
            left+=1
            stats['one_gap']+=1
        take.append((B,L[:l]))
        if not left:
            break
    assert left==0
    F={A}
    R=set()
    for B,L in take:
        assert A&B=={v} and B&L[0]
        F.add(B)
        for h,G in enumerate(L):
            assert G&A=={(x,y)[h%2]}
            assert G not in F
            # A, G and a previous block intersect at three distinct points.
            assert any(len(H&G)==1 and len(H&A)==1 and not (H&G&A)
                       for H in F-{A})
            F.add(G)
            if h:
                R.add(G)
    assert set().union(*F)==A|set().union(*[B for B in F if B!=A])
    assert len(F)==k and len(set().union(*F))<=k*(len(A)-2)+3
    assert not set.intersection(*map(set,F))
    assert len(R)<=k-3
    assert max(sum(point in E for E in R) for point in (x,y))<=(k-2)//2
    sizes[k]+=1
    if len(take)>1:
        stats['several_partners']+=1
    return frozenset(F),frozenset(R)


def run(T,tests,holes=False,U=frozenset()):
    s=len(next(iter(T)))
    assert all(len(F)==s for F in T)
    pair,star=indices(T)
    assert len(pair)==len(star)*(len(star)-1)
    if holes:
        T={F for F in T if rng.random()>.015}
        pair,star=indices(T)
    marked={F for F in T if rng.random()<.77}
    witnesses=defaultdict(dict)
    for _ in range(tests):
        A=rng.choice(sorted(marked,key=sorted))
        v,x,y=rng.sample(sorted(A),3)
        if not U:
            k=rng.choice((4,5,6,7,8,9,10,11,12,15,19))
        else:
            k=rng.choice((4,5,6,7))
        used=set()
        bank=[]
        for B in star[v]:
            if B==A or B not in marked:
                continue
            Cs=[pair[x,w] for w in sorted(B-A) if pair.get((x,w)) in marked]
            if not Cs:
                continue
            ret=sequence(A,x,y,B,Cs[0],pair,k)
            if not ret:
                continue
            ball,L=ret
            if ball&used:
                continue
            used.update(ball)
            bank.append((B,L))
        for lo in range(0,len(bank),k):
            group=bank[lo:lo+k]
            if len(group)<k:
                # The proof groups k candidates. Also test smaller sufficient banks.
                if sum(1+len(L) for B,L in group)<k:
                    continue
                stats['smaller_banks']+=1
            else:
                stats['full_banks']+=1
            F,R=build(A,v,x,y,group,k)
            assert F-R<=marked
            lift=lambda E:frozenset(B|U for B in E)
            F1,R1=lift(F),lift(R)
            assert set.intersection(*map(set,F1))==U
            assert len(set().union(*F1))<=k*(s-2)+len(U)+3
            witnesses[k][F1]=(R1,A,v,x,y)
    for k,W in witnesses.items():
        seen=set()
        group_keys=set()
        for F,(R,A,v,x,y) in W.items():
            for H in F-{A|U}:
                key=A,v,x,y,H
                assert key not in group_keys
                group_keys.add(key)
            for G,(S,B,b,i,j) in W.items():
                if len(R&S)<=(k-2)//2:
                    continue
                H=next(E for E in R&S if i in E)
                J=next(E for E in R&S if j in E)
                assert H!=J and pair[i,j]==B
                key=F,H,J,i,j,b
                assert key not in seen
                seen.add(key)
                stats['overlap_keys']+=1
                if F!=G:
                    stats['nondiagonal']+=1
    stats['links']+=1


def targeted():
    # Exhaust all directed first connectors in a Fano plane.
    T=binary(7)
    pair,star=indices(T)
    families=defaultdict(set)
    for A in T:
        for v,x,y in permutations(A):
            for B in star[v]:
                if B==A:
                    continue
                for z in B-{v}:
                    C=pair[x,z]
                    ball,L=sequence(A,x,y,B,C,pair,5)
                    F,R=build(A,v,x,y,[(B,L)],5)
                    assert len(R)==2
                    families[R].add(F)
    for R,S in families.items():
        for F,G in permutations(S,2):
            assert R<=F&G
            H,J=tuple(R)
            candidates={pair[i,j] for i in H-J for j in J-H}
            assert candidates&G
            stats['target_nondiagonal']+=1
    # The partner touches two different connector components.
    A=frozenset((0,1,2))
    T={A}
    for l in (3,7):
        for i in range(4):
            T.add(frozenset((1+i%2,l+i,l+(i+1)%4)))
    for i in range(3,7):
        T.add(frozenset((0,i,i+4)))
    pair,star=indices(T)
    for i in range(3,7):
        B=pair[0,i]
        for k in range(4,11):
            _,L=sequence(A,1,2,B,pair[1,i],pair,k)
            build(A,0,1,2,[(B,L)],k)
            if k>6:
                assert len(L)>4
                stats['multiple_components']+=1


def test_all_arms(T,k,drop=False):
    # A deterministic trial for every ordered partner pair in each slice.
    pair,star=indices(T)
    if drop:
        T={F for F in T if rng.random()>.013}
        pair,star=indices(T)
    s=len(next(iter(T)))
    d=k-2
    slice_count=Counter()
    opposite_count=Counter()
    keys=set()
    for v,arms in star.items():
        for A,B in permutations(arms,2):
            x,y=sorted(A-{v})[:2]
            z=min(B-{v})
            result=sequence(A,x,y,B,pair.get((x,z)),pair,k)
            if not result:
                stats['trial_holes']+=1
                continue
            ball,L=result
            L=L[:d]
            assert len(set(L))==len(L)
            assert all(v not in E for E in L)
            if len(L)<d:
                stats['trial_short']+=1
            for E in L:
                i=next(iter(E&A))
                assert pair[i,v]==A
                # Recover the partner from a bounded neighbourhood of E.
                near=set(E-A)
                for _ in range(k+1):
                    near.update({a for j in (x,y) for w in near
                                 for a in pair.get((j,w),()) if a not in A})
                assert near&B
                w=min(near&B)
                assert pair[v,w]==B
                key=(v,i,E,w)
                assert key not in keys
                keys.add(key)
                slice_count[v,E]+=1
                other=[G for G in L if i not in G]
                assert len(other)+d-len(L)>=d//2
                for G in other:
                    j=next(iter(G&A))
                    assert i!=j and pair[i,j]==A
                    opposite_count[E,G]+=1
                    stats['opposite_checks']+=1
            stats['trial_pairs']+=1
    # Degree estimates with deliberately crude geometric constants.
    ball_bound=(s-1)*sum((2*(s-2))**i for i in range(k+2))
    assert max(slice_count.values(),default=0)<=s*ball_bound
    assert max(opposite_count.values(),default=0)<=s**3*ball_bound
    stats['slice_keys']+=len(slice_count)
    stats['repeat_opposite']+=sum(z>1 for z in opposite_count.values())
    stats['repeat_slice']+=sum(z>1 for z in slice_count.values())


def cap_check():
    # Exhaust a toy intersection pattern and all masks of accepted sets.
    outputs=[frozenset(E) for E in ((0,1,2,3),(0,1,4,5),(0,3,5,6),
                                   (1,2,4,5),(2,3,5,6),(0,2,4,6),(1,3,4,6))]
    m=len(outputs)
    for h in range(1,5):
        val={0:0}
        for mask in range(1,1<<m):
            selected=[i for i in range(m) if mask>>i&1]
            occ=Counter(a for i in selected for a in outputs[i])
            if max(occ.values())<=h:
                val[mask]=len(selected)
            else:
                val[mask]=max(val[mask^(1<<i)] for i in selected)
            constraints=[sum(1<<j for j in selected if a in outputs[j])
                         for a in range(7)]+[1<<i for i in selected]
            lost=[val[mask]-val[mask&~C] for C in constraints]
            assert min(lost)>=0 and max(lost)<=h and sum(lost)<=5*val[mask]
            stats['cap_masks']+=1


if __name__=='__main__':
    for T in (binary(127),bose(61),affine(3,4),affine(4,4),affine(5,4)):
        run(T,55)
        run(T,28,True)
    # Links in the binary Steiner quadruple system at the zero point.
    run(binary(63),65,U=frozenset((0,)))
    for t,k in product(range(2,20),range(5,151)):
        assert (t+1)*((k-2)//2)<=t*(k-3)
        stats['exponents']+=1
    targeted()
    cap_check()
    for T in (binary(15),bose(7),affine(3,3),affine(4,2),affine(5,2)):
        for k in (4,5,8,11):
            test_all_arms(T,k)
        test_all_arms(T,7,True)
    assert stats['repeat_opposite'] and stats['trial_short'] and stats['trial_holes']
    assert stats['target_nondiagonal'] and stats['multiple_components']
    assert stats['one_gap'] and stats['spoiled'] and stats['several_partners']
    print(dict(stats))
    print(dict(sorted(sizes.items())))
