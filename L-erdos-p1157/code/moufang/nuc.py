import numpy as np, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(4)
for S in found[::8]:
    T=build(S)
    x=rng.integers(0,n,400); y=rng.integers(0,n,400)
    nuc=[a for a in range(n) if (T[T[a,x],y]==T[a,T[x,y]]).all()]
    cen=[a for a in nuc if (T[a]==T[:,a]).all()]
    print(S,"|Nuc|",len(nuc),"|Z|",len(cen))
