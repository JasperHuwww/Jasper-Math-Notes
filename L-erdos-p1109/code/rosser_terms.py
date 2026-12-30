import math, numpy as np
def primes(n):
    s = np.ones(n+1, bool); s[:2] = False
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = False
    return np.flatnonzero(s)
for x in [1e12, 1e18]:
    y = math.sqrt(x); L = math.log(x)
    D = int(round((2/math.pi**2)**(1/3) * (x*L)**(1/3)))
    P = primes(max(D, int(y**(1/3))+10)).astype(float)
    Pd = P[P <= D]
    deficit = 6/math.pi**2 * x * sum(1/p**2 for p in primes(50*D) if p > D) * 1.0  # tail beyond 50D approximated next line
    deficit += 6/math.pi**2 * x / (50*D*math.log(50*D))
    # T2: pairs p<q<=D with pq > y
    T2 = 0
    for i, q in enumerate(Pd):
        T2 += np.count_nonzero(Pd[:i] > y/q)
    # T4 bound: 4-tuples p1>p2>p3>p4, p1p2p3 <= y < p1p2p3p4 (exact count of tuples, primes <= D)
    small = P[P <= y**(1/3) + 1]
    T4 = 0
    Pd_list = Pd
    for a in range(len(Pd_list)):
        p1 = Pd_list[a]
        if p1**3 > y * p1: pass
        for b in range(a):
            p2 = Pd_list[b]
            if p1*p2*2 > y: break
            for c in range(b):
                p3 = Pd_list[c]
                e = p1*p2*p3
                if e > y: break
                # p4 < p3, p4 > y/e
                lo = y/e
                T4 += max(0, int(np.count_nonzero((Pd_list[:c] > lo))))
    unit = x**(2/3)/L**(4/3)
    print(f"x={x:.0e}: D={D}, deficit={deficit:.3e}, T2={T2:.3e} (pi(D)^2/2={len(Pd)**2/2:.3e}), T4={T4:.3e}, "
          f"total/(x^(2/3)/log^(4/3))={(deficit+T2+T4)/unit:.2f}, Prop A scale x^(2/3)={x**(2/3):.3e}")
