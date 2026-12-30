import sys, random, itertools
sys.path.insert(0,'../dcyc'); sys.path.insert(0,'../mix')
from cyc import setup, edges
from dc import proj_edges
for p,e in [(13,3),(13,4),(13,6),(19,3),(19,6),(31,5),(31,6)]:
    rnd=random.Random(p*100+e)
    th,I,info=setup(p,e,rnd)
    M1=edges(p,e,th,I); M2=proj_edges(p,th)
    bad=0
    for r in range(e+1):
        for S in itertools.combinations(range(e),r):
            S=set(S); A={t for t in range(1,p) if I(t) in S}
            f1=all(not x<=S for x in M1); f2=all(not x<=A for x in M2)
            bad+= f1!=f2
    print(p,e,info,"mismatches",bad)
