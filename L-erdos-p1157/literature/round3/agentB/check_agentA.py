"""Independent re-verification (own code, exact Fractions) of Agent A's two relaxation obstructions
(literature/round3/agentA/obstruction.py output), and a test of the same configurations against the newer
two-label inequality of ramsey/two-label-budget.md (7) (item 664).
Run: python3 -I -B check_agentA.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import Fr, Delta

def Fq(s): return Fr(s)
CONFIGS = {
 'codex h=49/6250000': dict(mode='codex', r2=Fr(49, 1562500), r=Fr(7, 1250), eps=Fr(0), rho=Fr(7, 1250), th=Fr(3535, 10000)**2,
    nonJ=[(Fq('30912511773/50000000000'), Fq('707/62500')), (Fq('106488227/50000000000'), Fq('176691/500000'))],
    J=[(Fq('18873890217/50000000000'), Fq('494341/1000000')), (Fq('107109783/50000000000'), Fq('707/2000'))]),
 'refined h=9/250000': dict(mode='refined', r2=Fr(9, 62500), r=Fr(3, 250), eps=Fq('114127/10000000'), rho=Fq('37081/10000000'), th=Fr(3535, 10000)**2,
    nonJ=[(Fq('2806456187343/5000000000000'), Fq('7659/1000000')), (Fq('8233812657/5000000000000'), Fq('176691/500000'))],
    J=[(Fq('216834159888033/500000000000000'), Fq('30653/62500')), (Fq('1696840111967/500000000000000'), Fq('707/2000'))]),
}
def gfun(y, eps, rho):  # u=y^2
    u = y * y
    return u * (Fr(1, 4) - u) / 2 - (u * eps + y * rho) / 4
allok = True
for name, c in CONFIGS.items():
    r2, r, eps, rho, th = c['r2'], c['r'], c['eps'], c['rho'], c['th']
    assert r * r == r2
    tot = sum(w for w, _ in c['nonJ']) + sum(w for w, _ in c['J'])
    alpha = sum(w for w, _ in c['J'])
    Mn = [(w, y, max(Fr(0), gfun(y, eps, rho))) for w, y in c['nonJ']]
    MJ = [(w, y, max(Fr(0), gfun(y, eps, rho))) for w, y in c['J']]
    EMn = sum(w * m for w, _, m in Mn); EMJ = sum(w * m for w, _, m in MJ)
    checks = {'mass=1': tot == 1,
              'nonJ<theta': all(y * y < th for _, y in c['nonJ']),
              'J in [theta,1/4]': all(th <= y * y <= Fr(1, 4) for _, y in c['J'])}
    if c['mode'] == 'codex':
        checks['budgets'] = EMn <= r2 / 2 and EMJ <= r2 / 2
        Phi = sum(w * ((Fr(1, 4) - y * y) ** 2 + r / 8 + 2 * m) for w, y, m in MJ)
        checks['count a^2/32<=(1+32a)Phi'] = alpha ** 2 / 32 <= (1 + 32 * alpha) * Phi
    else:
        checks['disk'] = eps ** 2 + rho ** 2 <= r2
        checks['budget'] = EMn + EMJ <= r2 / 2 - (eps ** 2 + rho ** 2) / 4
        Phi = sum(w * ((Fr(1, 4) - y * y) ** 2 + eps / 8 + 2 * m) for w, y, m in MJ)
        Ed = sum(w * (Fr(1, 4) - y * y) for w, y, m in MJ)
        checks['count R2'] = alpha ** 2 / 16 <= (1 + 32 * alpha) * Phi + alpha * Ed / 4
    mu = sum(w * y * y for w, y, _ in Mn)
    t = (1 - alpha) / 2
    exc = 2 * t * t * Delta(t) / Fr(8, 5) - 2 * mu - r2
    checks['excess<0'] = exc < 0
    ok = all(checks.values()); allok &= ok
    print(f"{name}: alpha={float(alpha):.4f} mu/r^2={float(mu/r2):.3f} excess={float(exc):.4e} "
          + ' '.join(f"{k}:{'ok' if v else 'FAIL'}" for k, v in checks.items()) + (' => A-OBSTRUCTION CONFIRMED' if ok else ' => NOT CONFIRMED'))
    # test against two-label-budget (7), first form, J = the J atoms, sink count b_s=u_s (most favourable to A)
    delta = sum(w * y * y for w, y, _ in MJ)
    lhs = alpha * delta / 4; rhs = (1 + 4 * alpha) * Phi
    print(f"   item-664 (7) first form: alpha*delta_J/4={float(lhs):.4e} vs (1+4alpha)Phi={float(rhs):.4e} -> "
          f"{'VIOLATED: configuration excluded by 664' if lhs > rhs else 'satisfied'}")
print('ALL A-OBSTRUCTIONS CONFIRMED' if allok else 'SOME CHECK FAILED')
