"""Exact exclusion of an 18-vertex horizontal independent set at p=5, m=2."""
from itertools import product


def run():
    p=5
    # By a left translation a nonempty independent set contains the origin.
    # Its remaining points have nonzero last coordinate.
    pts=[(x,y,z) for x,y,z in product(range(p),repeat=3) if z]
    def compatible(u,v):
        x,y,z=u
        a,b,c=v
        return (c-z-x*b+a*y)%p!=0
    adj=[sum(1<<j for j,v in enumerate(pts) if compatible(u,v))
         for u in pts]
    nodes=0
    def search(mask,need):
        nonlocal nodes
        nodes+=1
        if need==0:
            return []
        pool=mask
        order=[]
        color=0
        while pool:
            color+=1
            rest=pool
            while rest:
                bit=rest & -rest
                v=bit.bit_length()-1
                order.append((v,color))
                pool^=bit
                rest^=bit
                rest&=~adj[v]
        # Remaining candidates have a proper coloring with at most k colors.
        for v,k in reversed(order):
            if k<need:
                return None
            answer=search(mask&adj[v],need-1)
            if answer is not None:
                return answer+[v]
            mask^=1<<v
        return None

    # A matrix A sends (u,z) to (Au, det(A) z).
    # If u != 0 the second basis vector is free to fix det(A).
    # With u=0 any nonzero determinant is also available.
    for u in [(0,0,1),(1,0,1)]:
        v=pts.index(u)
        assert search(adj[v],16) is None
        print("excluded",u,"cumulative nodes",nodes,flush=True)
    for u in [(0,0,1),(1,0,1)]:
        v=pts.index(u)
        witness=search(adj[v],15)
        if witness is not None:
            W=[(0,0,0),u]+[pts[i] for i in witness]
            assert len(W)==17 and all(compatible(a,b) for i,a in enumerate(W) for b in W[i+1:])
            print("attained",W,"total nodes",nodes)
            return
    raise AssertionError("lower witness missing")


if __name__=="__main__":
    run()
