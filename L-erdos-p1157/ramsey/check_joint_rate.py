"""The stronger local weights (12,10,5) and the two extra loss tests."""
from math import comb

import check_eight_direct as base
import check_tree_budget as bounds

weights=(12,10,5)


if __name__=='__main__':
    assert __debug__
    for m in range(2,6):
        assert 12*m-10-5*comb(m,2)>=0
    for m in range(6,9):
        for D in range(5,m):
            base.check(m,D,weights)
    print(dict(base.stats))
    assert max(3*bounds.clique[v]-10*(v-1) for v in range(1,11))==0
    # Reproduce the two strengthened comparisons in isolation.
    assert bounds.pure_test(9,5,20,9,3,5,False,5)==0
    assert bounds.pure_test(9,5,20,9,3,5,False,5,1)>=1
    assert bounds.pure_test(9,7,22,18,11,5,False,6)==1
    assert bounds.pure_test(9,7,22,18,11,5,False,6,2)>=2
    groups=0
    for m in range(9,51):
        end=m if m<30 else 17
        cases=[(bounds.gap(m,d,weights),d) for d in range(5,end)]
        print(m,*min(cases),flush=True)
        assert min(cases)[0]>=0
        groups+=len(cases)
    print('degree ranges',groups)
    result=min((bounds.tail(m,weights),m) for m in range(51,100))
    assert result[0]>=0
    print('51 through 99',result)
    def final(m):
        return 175*12*m-35*5*28*m+10*(6*m*m-170*m-26*175)
    assert final(101)>final(100)>0
    print('scaled slack at 100',final(100))
