"""Exact enumeration by affine forms for a planted two-colour table.

We index the base by Z/(2p) using the Chinese remainder identification.
This tests actual Latin permutations and counts. We directly prescribe
the frequencies here, so this is not a test of the sampling law.
"""
from collections import Counter
from random import Random

rng = Random(11571188)
dim = 32
unit = 1 << dim


def inverse(vectors):
    # The linear part acts by dot products with the successive vectors.
    table = {}
    for j, v in enumerate(vectors):
        row, code = v % unit, 1 << j
        while row:
            t = row.bit_length()
            if t not in table:
                table[t] = row, code
                break
            a, b = table[t]
            row, code = row ^ a, code ^ b
        if not row:
            return None
    inv = []
    for j in range(dim):
        row, code = 1 << j, 0
        while row:
            a, b = table[row.bit_length()]
            row, code = row ^ a, code ^ b
        inv.append(code)
    return inv


def xor_rows(mask, rows):
    result = 0
    while mask:
        bit = mask & -mask
        result ^= rows[bit.bit_length()-1]
        mask ^= bit
    return result


def affine_pullback(freq, rows):
    return xor_rows(freq % unit, rows) ^ (freq & unit)


def plant(p):
    m = 2*p
    def fresh():
        return rng.getrandbits(dim+1)
    w = {(i,s): fresh() for i in range(m) for s in range(0,m,2)}
    mat = {}
    inv = {}
    for s in range(m):
        forced = [dict() for _ in range(m)]
        if s % 2 == 0:
            for i in range(0,m,2):
                for k in range(1,m,2):
                    t = ((i+k+s) % m)//2
                    pad = fresh()
                    forced[i][t] = pad ^ w[i,s]
                    forced[k][t+p] = pad ^ w[k,s] ^ unit
        for i in range(m):
            for attempt in range(100):
                f = [forced[i].get(z, fresh()) for z in range(dim)]
                g = inverse(f)
                if g is not None:
                    break
            assert g is not None
            g = [a ^ (affine_pullback(a, f) & unit) for a in g]
            assert all(affine_pullback(a,f) == 1 << j for j,a in enumerate(g))
            assert all(affine_pullback(a,g) == 1 << j for j,a in enumerate(f))
            mat[i,s] = f
            inv[i,s] = g
    # Bit masks on X,Y,Z (and an additional constant bit).
    signs = {}
    for i in range(m):
        for s in range(m):
            j = (i+s) % m
            if s % 2 == 0:
                u, v, t = 0, 0, w[i,s]
            else:
                index = ((i+j)%m)//2
                u = 1 << (index+p*(i % 2))
                v = 1 << (index+p*(1-i % 2))
                t = 0
            name = (i,j,s)
            # At XY use a = B^{-1}(x+y). At XZ or YZ use B(a).
            d = affine_pullback(t,inv[i,s])
            signs[name,2] = (u ^ d, v ^ (d % unit), 0)
            signs[name,0] = (0, u ^ v, t ^ affine_pullback(u,mat[i,s]))
            signs[name,1] = (u ^ v, 0, t ^ affine_pullback(v,mat[i,s]))
            for axis in range(3):
                assert any(c % unit for c in signs[name,axis])
    return signs, mat, inv


def implied_name(axis, u, v, m):
    if axis == 2:
        return (u,v,(v-u)%m)
    if axis == 0:
        return ((u-v)%m,u,v)
    return (u,(u+v)%m,v)


def rank_images(forms):
    basis = {}
    for form in forms:
        while form:
            key = form.bit_length()
            if key not in basis:
                basis[key] = form
                break
            form ^= basis[key]
    return len(basis)


def check(p):
    m = 2*p
    signs, mat, inv = plant(p)
    total = Counter()
    for axis in range(3):
        other = [a for a in range(3) if a != axis]
        for common in range(m):
            for u in range(m):
                for up in range(m):
                    if (u-up) % p == 0:
                        continue
                    v, vp = [((a+common) if axis == 2 else
                              (a-common) if axis == 0 else (common-a)) % m
                             for a in (u,up)]
                    names = [implied_name(axis,x,y,m) for x,y in
                             ((u,v),(up,vp),(u,vp),(up,v))]
                    assert names[0][axis] == names[1][axis] == common
                    assert names[2][axis] != names[3][axis]
                    for independent in (False, True):
                        # For actual names the two common letters in the
                        # matched edges share a tag. Both other tags are
                        # free. For the independent model take all four
                        # endpoint tags independently instead.
                        coeff = []
                        const = 0
                        for j, name in enumerate(names):
                            if independent or j >= 2:
                                f = signs[name,axis]
                                masks = [0]*4
                                masks[int(j in (1,3))] = f[other[0]]
                                h = int(j in (1,2))
                                g = f[other[1]]
                                if independent:
                                    masks[2+h] = g
                                else:
                                    # Pull back the second endpoint of
                                    # the cross along its matched arm.
                                    i0, _, s0 = names[h]
                                    if axis == 2:
                                        masks[h] ^= g
                                        masks[2] ^= affine_pullback(g,mat[i0,s0])
                                    else:
                                        t0 = affine_pullback(g,inv[i0,s0])
                                        masks[h] ^= t0 % unit
                                        masks[2] ^= t0
                            else:
                                f = signs[name,other[1]]
                                masks = [0]*4
                                masks[j] = f[other[0]]
                                masks[2] = f[axis]
                            if sum(x // unit for x in masks) % 2:
                                const |= 1 << j
                            coeff.append(sum((mask%unit) << (dim*z) for z,mask in enumerate(masks)))
                        rank = rank_images(coeff)
                        special = axis == 2 and common%2 == 0 and (u-up)%2 and not independent
                        if special:
                            assert rank == 3 and coeff[0]^coeff[1]^coeff[2]^coeff[3] == 0
                            assert bin(const).count("1") % 2 == 1
                        else:
                            assert rank == 4, (axis, independent, names, coeff)
                        total[axis,independent,rank] += 1
    norm = m*m*(m-2)
    assert total[2,False,3]*4 == norm
    for axis in range(3):
        assert total[axis,True,4] == norm
        assert total[axis,False,4]*4 == (3 if axis == 2 else 4)*norm
    print("base",m,"affine inverses",m*m,"ordered records",sum(total.values()),
          "forced negative",total[2,False,3],"rank four",sum(total.values())-total[2,False,3])


if __name__ == "__main__":
    for p in (3,5,7):
        check(p)
