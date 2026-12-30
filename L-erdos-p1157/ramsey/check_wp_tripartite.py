"""Tripartite coefficients and loose-triangle count for the p1157 comparison."""
from fractions import Fraction as Q
from collections import Counter
from itertools import permutations
from check_wp_flags import profile
from check_components import components
from check_triples import children,canonical

def threepart(h):
    # Fix colours on one triple. Propagate a forced missing colour or branch
    # at a triple with just one old vertex. Handle a disjoint triple as well.
    def visit(labels,rest):
        if not rest:return True
        e=max(rest,key=lambda f:sum(v in labels for v in f))
        prior=[labels[v] for v in e if v in labels]
        if len(set(prior))!=len(prior):return False
        missing=[v for v in e if v not in labels]
        nextset=rest-{e}
        if len(missing)==3:
            all_orders=permutations(range(3))
            return any(visit({**labels,**dict(zip(missing,t))},nextset) for t in all_orders)
        for t in permutations({0,1,2}-set(prior)):
            copy=labels.copy()
            copy.update(zip(missing,t))
            if visit(copy,nextset):return True
        return False
    return visit(dict(zip(h[0],range(3))),set(h[1:]))

def run(limit):
    layer={((0,1,2),(0,3,4))}
    shapes={}
    for m in range(2,limit):
        shapes[m]=Counter()
        for h in sorted(layer):
            H=[set(e) for e in h]
            for B,K,L in components(H):
                if len(B)!=m:continue
                a,c,r=profile(H,K)
                assert 3*L==2*a-c and 2*c>=a+3
                assert (a,c,L)==(2*m-3,m,m-2)
                shapes[m][a,c,r,L]+=1
        print('layer',m,len(layer),sum(shapes[m].values()),flush=True)
        if m+1<limit:
            layer={canonical(g) for h in layer for g in children(h) if threepart(g)}
    for k in range(5,limit+1):
        alpha=[];beta=[]
        for m in range(2,k):
            for a,c,r,L in shapes[m]:
                w=Q(r) if k>=6 and m>=max(4,k-3) else Q(0)
                donor=k-m
                edge=Q(donor-1,donor)
                tri=Q(1,9) if donor==3 else Q(0)
                flags=2*a+c+w
                alpha.append(((2*a+w*edge)/flags,(m,a,c,r,L)))
                beta.append(((L+w*tri)/flags,(m,a,c,r,L)))
        top=max(alpha)[0]
        tri=max(beta)[0]
        cloud=[(x[0],y[0]) for x,y in zip(alpha,beta)]
        h,j=max(cloud,key=lambda p:p[0]*p[1])
        assert all(j*x+h*y<=2*h*j for x,y in cloud)
        if k in (6,7):
            assert (top/9,h*j/9)=={6:(Q(11,144),Q(2,189)),7:(Q(5,63),Q(2,169))}[k]
        print('tangent',h,j,h*j/9)
        print('k',k,'M/n²',top/9,'L/(nM)',tri,'L/n³',h*j/9,'bind',max(alpha),max(beta))
def labelled():
    # No canonicalization or cached cores. Fix the two initial arms and colours.
    from check_wp_cross import profiles
    layer=[([{0,1,2},{0,3,4}],(0,1,2,1,2))]
    for m in range(2,7):
        found=set()
        new=[]
        for H,col in layer:
            found.update(profiles(list(map(frozenset,H))))
            if m==6:continue
            for x in range(m+3):
                for y in range(x):
                    if col[x]==col[y] or any({x,y}<=e for e in H):continue
                    if not any(x in e and y in f and e&f for e in H for f in H):continue
                    new.append((H+[{x,y,m+3}],col+(3-col[x]-col[y],)))
        print('labelled',m,len(layer),sorted(found))
        if m==4:assert found=={(5,4,2)}
        if m==5:assert found=={(7,5,2)}
        layer=new

if __name__=='__main__':
    labelled()
    run(11)
