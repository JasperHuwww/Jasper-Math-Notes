import numpy as np, itertools, sys
exec(open('dcommon.py').read())
mh=hat(5); print("sigma(mhat)==mhat^-1:",eqg(sig(mh),ginv(mh)))
x=randG(6); print("sigma involutive-ish:",eqg(sig(sig(x)),x), " rho sigma rho = sigma:",eqg(shift(sig(shift(x))),sig(x)))
for A,gens in normal_A_list():
    Akeys={key(hat(int(a))):int(a) for a in A}
    good=0;tot=0
    for _ in range(15):
        x=randG(6); h=mul(x,sig(x)); hi=ginv(h)
        for a in gens:
            c=mul(mul(hi,hat(a)),h); tot+=1; good+= key(c) in Akeys
    print(f"|A|={len(A)}: H-conjugates of A-generators landing in A-hat: {good}/{tot}",flush=True)
