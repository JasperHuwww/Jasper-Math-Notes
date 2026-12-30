"""Agent A experiments for gamma-strengthening.md (stdlib only; run: python3 -I gamma_models.py).

Model H: Heisenberg group H(F_p) = {(a,b,c)}, (a,b,c)(a',b',c')=(a+a',b+b',c+c'+ab').
  Group table, label k = y^{-1} z.  tau_B(full table) = k(G) = p^2+p-1, n/tau_B ~ p.
  q_i(k) = f(alpha*a + beta*b), (alpha,beta) over all nonzero functionals, f(x)=sign cos(2 pi x/p).
  q depends on k only mod Z=[G,G] (|Z| = p).  For sampled triples t we count fourth labels with
  |Gamma(t,k4)| >= c and compare to n/tau_B.  Also report Delta_1 = E_t Gamma(t, k3 k1^{-1} k2)^2.
Model S: block-Sidon model.  Gamma in {0,1}, =1 iff blocks pair up; checks the exact
  pairing probability 3/m^2-2/m^3 and the fraction of triples with any good completion.
"""
import math, random, itertools
random.seed(1)

def heis(p, samples=150, cs=(0.1,0.2,0.3,0.5)):
    f = [1 if math.cos(2*math.pi*x/p) > 0 else -1 for x in range(p)]
    funcs = [(al,be) for al in range(p) for be in range(p) if (al,be)!=(0,0)]
    # q table on abelianization classes (a,b)
    Q = {(a,b): [f[(al*a+be*b) % p] for (al,be) in funcs] for a in range(p) for b in range(p)}
    I = len(funcs)
    def mul(x,y): return ((x[0]+y[0])%p, (x[1]+y[1])%p, (x[2]+y[2]+x[0]*y[1])%p)
    def inv(x): return ((-x[0])%p, (-x[1])%p, (-x[2]+x[0]*x[1])%p)
    n = p**3; kG = p*p+p-1
    counts = {c: [] for c in cs}; dsum = 0.0
    for _ in range(samples):
        t = [(random.randrange(p),random.randrange(p),random.randrange(p)) for _ in range(3)]
        g = [Q[(k[0],k[1])][j]*Q[(t[1][0],t[1][1])][j]*Q[(t[2][0],t[2][1])][j] for j,k in [(j,t[0]) for j in range(I)]]
        comp = mul(mul(t[2], inv(t[0])), t[1])
        gam = {}
        for cls, col in Q.items():
            gam[cls] = sum(g[j]*col[j] for j in range(I))/I
        dsum += gam[(comp[0],comp[1])]**2
        for c in cs:
            counts[c].append(p*sum(1 for v in gam.values() if abs(v) >= c))  # p labels per class
    print(f"Heisenberg p={p}: n={n}, k(G)={kG}, n/tau_B={n/kG:.2f}, Delta_1~{dsum/samples:.3f}")
    for c in cs:
        L = sorted(counts[c])
        print(f"  c={c}: #good k4 per triple: min={L[0]} median={L[len(L)//2]} max={L[-1]}  (in units of n/tau_B: median {L[len(L)//2]/(n/kG):.2f})")

def sidon(m=40, trials=200000):
    hit = sum(1 for _ in range(trials) if (lambda b: (b[0]==b[1] and b[2]==b[3]) or (b[0]==b[2] and b[1]==b[3]) or (b[0]==b[3] and b[1]==b[2]))([random.randrange(m) for _ in range(4)]))
    print(f"block-Sidon m={m}: Pr[Gamma=1] ~ {hit/trials:.5f}, exact 3/m^2-2/m^3 = {3/m**2-2/m**3:.5f}; "
          f"fraction of triples with a good completion = Pr[two of three blocks equal] = {1-(m-1)*(m-2)/m**2:.4f}")

if __name__ == "__main__":
    for p in (7, 11, 13):
        heis(p)
    sidon()
