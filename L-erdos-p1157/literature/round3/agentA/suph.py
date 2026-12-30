"""NUMERICAL EVIDENCE: sup h with positive excess, per relaxation variant (b0=0 limit and fixed gamma)."""
import math, sys
from explore import worst, FLAGS

def ex(h, b0, fl, **kw):
    return worst(math.sqrt(4*h), b0, **fl, **kw)[0]

def suph(b0, fl, lo=1e-6, hi=2e-4, **kw):
    for _ in range(22):
        mid = math.sqrt(lo*hi)
        if ex(mid, b0, fl, **kw) > 0: lo = mid
        else: hi = mid
    return lo
kw = dict(nalpha=120, NU=160, ND=100, nang=7, thetas=(0.125, 0.1, 0.08, 0.06, 0.04))
for name in sys.argv[1:] or FLAGS:
    fl = FLAGS[name]
    for gam in (0.0, 1e-8, 1e-6, 1/120000):
        b0 = 2.867*math.sqrt(gam)
        s = suph(b0, fl, **kw)
        print('%-8s gamma=%.3g  sup h ~ %.4e  (r=%.5f)' % (name, gam, s, math.sqrt(4*s)))
        sys.stdout.flush()
