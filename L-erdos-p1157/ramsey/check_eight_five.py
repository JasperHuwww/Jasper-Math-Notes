"""Independent tree search and gluing tests for eight-five.md."""
from collections import Counter
from itertools import combinations, permutations
from fractions import Fraction as Q

stats = Counter()


def trees():
    def code(E,n):
        def root(x,p):
            return tuple(sorted(root(y,x) for y in range(n)
                                if y != p and {x,y} in E))
        return min(root(x,None) for x in range(n))
    level = {():[]}
    for i in range(1,7):
        nxt = {}
        for tree in level.values():
            for j in range(i):
                E=tree+[{i,j}]
                nxt[code(E,i+1)]=E
        level=nxt
    assert len(level)==11
    return level.values()


def models():
    root = frozenset(range(5))
    anchors = [frozenset(c) for c in combinations(root,3)]
    def walk(row,rest,miss):
        if not rest:
            if len(miss) != 6:
                return
            stats["matched"] += 1
            yield [root]+row
            return
        pair = frozenset(x+5 for x in rest[0])
        for P in anchors if row else anchors[:1]:
            B=P|pair
            deg=[len(B&E) for E in row]
            if 4 in deg or 5 in deg:
                continue
            lost=[i for i,d in enumerate(deg) if d<3]
            if len(lost)>1 or (lost and lost[0] in miss):
                continue
            stats["prefix"]+=1
            yield from walk(row+[B],rest[1:],miss|{lost[0],len(row)} if lost else miss)
    for tree in trees():
        yield from walk([],tree,set())


def connected(S):
    reached = [S[0]]
    for x in reached:
        reached.extend(y for y in S if x&y and y not in reached)
    return len(S)==len(reached)


def rooted(H,e):
    return [D for D in H if len(e&D)==3]


def choices(H,E):
    A = rooted(H,E)
    F, = [f for f in H if f!=E and f not in A]
    R = frozenset.union(*(D-E for D in A))
    assert len(R)==6
    z, = F-E-R
    paths=[]
    for D,G in combinations(A,2):
        if not (D&G)-E:
            continue
        union=E|D|G|F
        if len(union)>9:
            continue
        assert len(union)==9 and z in union
        extension=[L for L in A if L not in [D,G] and len(union|L)<=10]
        assert extension
        stats["passes"]+=1
        paths.append([E,D,G,F,extension[0]])
    assert paths
    return z,paths[0]


def check():
    # A geometric edge missing from the component would itself meet a used
    # projection at a degree-five root, since there is just one unused point.
    # This justifies enumerating the geometric matching in the exceptional case.
    representatives = {}
    for H in models():
        if not all(connected([D-E for D in rooted(H,E)]) for E in H):
            continue
        assert len(frozenset.union(*H))==12
        stats["models"]+=1
        for E in H[1:]:
            z,path=choices(H,E)
            stats["requests"]+=1
            for P in combinations(E,3):
                B=frozenset(P)|{z,12}
                if all(len(B&D)<=3 for D in H):
                    assert len(frozenset.union(B,*H))==13 and len(set(H+[B]))==8
                    stats["external"]+=1
            # A rooted path representative is enough for the relabelling test.
            signature=tuple(sorted(sum(1<<j for j,D in enumerate(path) if v in D)
                                   for v in range(12)))
            representatives[signature]=(z,path)
    assert representatives
    for z,A in representatives.values():
        for w,B in representatives.values():
            for p in permutations(sorted(A[0])):
                bij=dict(zip(sorted(B[0]),p))
                bij[w]=z
                rest=sorted(set(range(12))-set(bij))
                bij.update({x:i+12 for i,x in enumerate(rest)})
                C=[frozenset(bij[x] for x in e) for e in B]
                assert A[0]==C[0]
                H=A+C[1:4]
                assert len(set(H))==8 and len(frozenset.union(*H))<=13
                if all(len(e&f)<=3 for e,f in combinations(H,2)):
                    stats["packing"]+=1
                stats["glues"]+=1
    assert stats["packing"]>0
    assert Q(34,41)/5==Q(34,205) and Q(1,6)-Q(34,205)==Q(1,1230)
    assert Q(36,44)<Q(34,41)
    print("tree search",len(representatives),stats)


if __name__=="__main__":
    check()
