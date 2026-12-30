"""Local verification for triangle-overlays.md, independent of the graph limits."""
from collections import Counter
from itertools import product, permutations

def bits(mask):
    return [i for i in range(3) if mask>>i & 1]

def sign(mask,i):
    return 1 if mask>>i&1 else -1

def profiles():
    cnt=Counter()
    for i,j,k in permutations(range(3)):
        for t,x,a,u in product((0,1), repeat=4):
            # Two cyclic implications at a central i-edge.
            ok = (not t or (not x and a)) and (not x or (not t and u))
            if ok:
                # The sum on the right has zero mean by four cut tests.
                excess = (1-t-x)+(a-t)+(u-x)
                assert excess >= 0
                assert (excess == 0) == (a==t and 1-t==x and x==u)
                cnt["feasible central profiles"]+=1
                cnt["zero excess"] += excess==0
    return cnt

def enumerate_overlays():
    # One vertex of each of the eight activity types on each side.
    cnt=Counter()
    A = [[v for v in range(8) if v>>i&1] for i in range(3)]
    choices=[]
    for i in range(3):
        other = [j for j in range(3) if j!=i]
        matches=[]
        for vals in permutations(A[i]):
            M = dict(zip(A[i],vals))
            # Degree-three vertices must have degree-two neighbours, and
            # such neighbours cannot see a second centre by the pair flip.
            if any(not (len(bits(x))!=3 or len(bits(t))==2) or
                   not (len(bits(t))!=3 or len(bits(x))==2) for x,t in M.items()):
                continue
            matches.append(M)
        choices.append(matches)
    for P in product(*choices):
        T = [{t:x for x,t in M.items()} for M in P]
        cnt["candidate overlays"]+=1
        if not all(len({M[i][x] for i in bits(x)})==len(bits(x))
                   for M in (P,T) for x in range(8)):
            continue
        if not all(sign(M[i][x],j)==-sign(M[j][x],i)
                   for M in (P,T) for x in range(8) for i,j in permutations(bits(x),2)):
            continue
        cnt["exact flips and cyclic centres"]+=1
        if not all(sign(x,k)==-sign(t,k)==-sign(T[j][t],k)==sign(P[j][x],k)
                   for i,j,k in permutations(range(3)) for x,t in P[i].items()
                   if j in bits(x) and j in bits(t)):
            continue
        cnt["saturated"]+=1
        covered=set()
        for d,M in enumerate((P,T)):
            for i in range(3):
                x=M[i][7]
                j,=[j for j in bits(x) if j!=i]
                y=(T,P)[d][j][x]
                assert bits(y)==[j]
                covered.add((1-d,x))
                covered.add((d,y))
            covered.add((d,7))
        assert len(covered)==14
        for i,j,k in permutations(range(3)):
            for x,t in P[i].items():
                assert sign(x,j)*sign(t,j)==-sign(x,k)*sign(t,k)
                cnt["link identities"]+=1
    assert cnt["saturated"]==4
    return cnt

def wheel():
    cnt=Counter()
    for l in (3,5,7,9,11):
        for colors in product((1,-1),repeat=l):
            assert sum(colors[k]==colors[k-1] for k in range(l))%2==1
            cnt["odd rims"]+=1
    return cnt

if __name__=="__main__":
    print(dict(profiles()+enumerate_overlays()+wheel()))

