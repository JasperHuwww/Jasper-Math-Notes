# Agent D: search for a subcubic scalar witness W3 (Agent C's W2 tip structure, e=1/4,
# eps=pi=0, l=0) with NONZERO arm statistics, against the arm-family inequalities:
# rotated arms (1),(3),(9),(11),(12); arm baselines (8),(9); arm quarter (5)-(7), §6 (6');
# 671; older low-tip caps (626, 652-653, 666).  Uniform model on both axes:
#   S_i = sigma, |d_i(j)| = w, |H_i(j)-S_i| = g (so h = g), b = E D S_r = e*sigma.
# Relaxation parameters (treated as free, which only enlarges the feasible set):
#   phi  in [0,1]: antisymmetric fraction of the deviation coupling, E d g = -phi*w*g,
#                  costing 2*phi*g in rotated arms (9) on those pairs;
#   kap  in [0,g]: E D (S_r - H_r(a)) = e*kap  (omission placed on low-H pairs);
#   E D H_a(r) >= e*(sigma-g)                    (same, other direction).
# [RELAXATION / NUMERICAL EVIDENCE] floats.
from math import sqrt
e=.25; eta=2.738*sqrt(1e-10)
f4=lambda u:u*(4-u)/(4+u)
def cons_list(sig,w,g,T,phi,kap):
    Edg=-phi*w*g; b=e*sig; Ql=T/.75; Qh=(1/3-T)/.25
    return [
      ('rot(1)', w+g<=sig and g<=sig/2),
      ('rot(9)', 2*sig+w+2*phi*g<=1),
      ('rot(11a)', T>=sig+Edg-e*sig-e*kap),
      ('rot(11b)', T>=1/12+e*(sig-g+w)),
      ('ab(8)up', T<=.15*(sig+w+g)+.5*sig*f4((sig-b)/sig)+eta),
      ('ab(8)lo', T>=sig-b-g),
      ('666', T>=1/12+3.7e-6),
      ('ab(9)', w<=sig/2+g/2),
      ('rot(12)', w<=1.25*sig*sig and w<=sig*sig+g*g),
      ('aq(6p)', w<=sig/2-2*sig*(sig-.5)**2+1.25*g),
      ('671', w<=.1962),
      ('rot(3)', Ql>=sig-g and Qh>=sig-g and Qh<=1),
      ('lowtip', Ql<=1/3),
      ('l=0', sig<=.5)]
def feasible(*a): return all(ok for _,ok in cons_list(*a))
best=None; n=0
for i in range(1,101):
    sig=i/200
    for jw in range(0,21):
        w=jw*sig/20
        for jg in range(0,21):
            g=jg*sig/40
            for jt in range(0,41):
                T=1/12+3.7e-6+jt*(1/3-1/12)/40
                for phi in (0,.25,.5,.75,1):
                    for kap in (0,g/2,g):
                        if feasible(sig,w,g,T,phi,kap):
                            n+=1
                            if best is None or g<best[0]: best=(g,sig,w,T,phi,kap)
print('feasible grid points:',n)
if best:
    g,sig,w,T,phi,kap=best
    print('minimal h=g=%.4f at sigma=%.3f w=%.4f T=%.4f phi=%.2f kap=%.4f'%best)
    print('  Q_low=%.4f Q_high=%.4f'%(T/.75,(1/3-T)/.25))
# which constraints kill the W2-like corner and small h?  report, for the h=0 slice,
# the constraint violated most often at the best T for each sigma.
from collections import Counter
viol=Counter()
for i in range(1,101):
    sig=i/200
    for jw in range(0,21):
        w=jw*sig/20
        for jt in range(0,41):
            T=1/12+3.7e-6+jt*(1/3-1/12)/40
            bad=[nm for nm,ok in cons_list(sig,w,0.0,T,0,0) if not ok]
            if len(bad)==1: viol[bad[0]]+=1
print('h=0 slice, points failing exactly one constraint:',dict(viol))
