import numpy as np, pickle
exec(open('testF.py').read().split('def test(')[0])
rng=np.random.default_rng(4)
for S in found[::4]:
    T=build(S)
    x=rng.integers(0,n,300); y=rng.integers(0,n,300)
    nuc=set(a for a in range(n) if (T[T[a,x],y]==T[a,T[x,y]]).all())
    Z=set(a for a in nuc if (T[a]==T[:,a]).all())
    # coset id modulo Z: Z is a coordinate subspace? compute via representative min over a*Z
    Zl=np.array(sorted(Z))
    cos=np.array([min(T[a,Zl]) for a in range(n)])
    Z2=[a for a in range(n) if (cos[T[a,x]]==cos[T[x,a]]).all() and (cos[T[T[a,x],y]]==cos[T[a,T[x,y]]]).all() and (cos[T[T[x,a],y]]==cos[T[x,T[a,y]]]).all() and (cos[T[T[x,y],a]]==cos[T[x,T[y,a]]]).all()]
    print("|Z|",len(Z),"|Z2|",len(Z2),"|Nuc|",len(nuc),"Z2 subset Nuc:",set(Z2)<=nuc)
