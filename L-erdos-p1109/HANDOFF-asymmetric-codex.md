# Erdős #1109. Asymmetric scores and joint arithmetic

2026-12-27. Local research only, rows 258–264 of [the research log](research-log.md). Supplements [the LS₊ handoff](HANDOFF-lsplus-codex.md) and [the earlier handover](HANDOVER-p1109-2026-12-27.md). No ProofMesh operation. All assertions are research drafts. The unrestricted upper bound on $f(N)$ has not been improved. In particular a bound on expectation under a family of orientation laws does not bound the maximum in [width §7](orientation-width.md).

## Start here

The main target is to force an incompatibility between different prime-square lifts of the same selected population. Read [joint lift paths](joint-lift-paths.md), §§7–8 first for the scope of the population obstruction. The sharpest LS₊ result is [the three-point argument](lsplus-triples.md), §6. The main reason for changing direction on the certificate side is [the cubic counterexample](dense-orientation.md), §6.

Throughout $L=\log N$, $l=\log L$, $y=L^k$ and $k$ is fixed. Scores for $i$ dominate the indicator that all of its prescribed orientation signs agree. A majorant can read auxiliary bits. The exact dual is the one-vertex projection, and a multi-vertex cut has to specify the consistency of the local populations.

### 1. Negative result at the model transition

[Asymmetric shifts](asymmetric-shifts.md), §§1–4, 7–8. For $k\ge3$ and degree $\lfloor cL/l\rfloor$ with $kc\le3.001$, any nonnegative majorants using just the required bits and $o(L)$ more have worst-case total at least
$$
 N^{\min(1/2,1+1/4000-(k-1)c/2)-o(1)} .
$$
This includes arbitrary signed Fourier coefficients and all nonnegative squares. At the hash threshold $c=2/(k-1)$ the exponent is positive. One proof calibrates the shifted-square law exactly, uses a smooth-modulus differencing argument and local Weil estimates, then bounds signed errors by the fair mean through hypercontractivity. Another uses independent prime masks, interpolating in the activation probability and bias to retain just monomials with one sign per prime. The coefficient norm in this restricted expansion is necessary even when the original score reads all ambient signs. A tensor norm argument allows dense label choices if the auxiliary prime product in these monomials is always at most $N^{1/2-\epsilon}$, with a smaller power saving. The proof does not cover the full dual. The local joint relaxation in §6 only matches prescribed bit subsets and its witnesses select singletons.

### 2. Positive construction and its failure mode

[Dense orientation](dense-orientation.md). The degree is $(24/(k-1)+o(1))L/l$. For any mixture of the stated shifted laws the expected sum is at most $N^{2/k+o(1)}$ using the quadratic large sieve, or $N^{4/k+o(1)}$ with the elementary sieve. This includes arbitrary prime-by-prime amplitudes and arbitrary correlations within a prime, with independence over primes conditional on the parameters. It beats the old averaging obstruction for $k>4$. The estimator uses a signed projection at each prime before averaging, a zero-on-agreement correction, and truncation of a binomial identity at both ends. Two points to preserve are the reflected Gram correction $(\chi_p(-1)-1)/p$ and the square-pair norm in the quadratic large sieve.

The integer-shift dictionary misses the shift $1/2$ and has worst-case sum at least $N^{1/2-o(1)}$. Rational shifts fix that example. The law from the image counts of $z^3+z$ defeats the repaired construction with total at least $N^{1/3-o(1)}$, regardless of the choice of a polynomial-size list of quadratic shifts with the indicated cutoff. These are counterexamples on scores. They do not give large stable sets.

### 3. Necessary conditions on actual populations

[Joint character patterns](joint-character-patterns.md). With $b=2$ distinct positive shifts, at $M\ge N^{3/k+\epsilon}$ all but $o(m)$ primes in the indicated interval force at least $(1/12-o(1))M$ disjoint pairs on opposite regular nonfixed patterns. This permits arbitrary handling of ties in the restricted table upper bound. Opposite patterns do not force opposite residues, as witnessed by $p=17$ and $i=5,j=161$. Section 4 gives a polylogarithmic result for a stronger restriction and polynomial-size primes.

[Joint lift paths](joint-lift-paths.md). No restriction on lookup tables is needed here. If $|A|\ge N^\theta$ and $\beta=k-1-2k(1-\theta)/(1-a)>0$, then for a typical ordered list of $r\le aL/(2kl)$ primes with $r\le L^{\beta-\epsilon}$ and typical start in $A$, almost every subset of coordinates can be flipped in order. Each flip requires the opposite **modulo $p$**, retaining the exact **modulo $p_h^2$** labels of every other prime on the list. For actual squarefree sums the flipped prime divides the sum exactly once. The proof uses a high moment on each conditioning class, then a loss estimate for a product of positive contractions. The paths need not commute. The endpoint count is too small for a contradiction, and §6 constructs a fully consistent single list. The open part is joint consistency across many lists. The statement currently only applies at power-size populations.

**Theorems P+ and P++ in the same paper, §§7–8.** For lists of prime-square product at most $N^{1-\epsilon}$, allow a separate full population satisfying all its listed prime exclusions. Even if every population has the same exact cardinality, the full orientation law is shared and each one-vertex law agrees jointly with every orientation sublist on overlaps, a common seed allows size $N^{1-o(1)}$. If joint vertex tests cover at most $N^{2-\lambda}$ prescribed pairs, size $N^{\lambda-o(1)}$ is still possible. Under a degree bound of $N^{1-\lambda}$ the marginals can even be equal on all vertices. The populations are **only legal on the indicated lists**. These conclusions do not transfer to the earlier whole-test polytope, whose local distributions impose global legality. Sharing every pair inclusion probability would already give true legality on the entire tested universe.

### 4. Integer LS₊ improvement

[Short triples](lsplus-triples.md). At $r\le(\log N)^{s+o(1)}$, $1\le s<2$, the new lower exponent is $(9/22)(2-s)$ up to $o(1)$. Start with §§1–5 for an easier $0.401(2-s)$ bound. If a progression of difference $d^2$ has too many multiples of a large square, force three nearby positions. CRT on their square divisors fixes $n$ modulo an lcm $M>N$. A large quadratic sum gives an approximation with a small numerator after multiplying by $M$. The numerator is a multiple of the first square and fixes two nonzero divisible quantities for the other squares. The optimized proof averages over the frequency before counting, and $q=1$ in the inverse estimate uses the approximation inequality directly. Independent AI review found no other material issue. There is no Lean proof of this estimate.

The bottleneck is $(\rho,t,z,v)=(9/22,0,5/22,1/11)$ in §6. The cost in the exceptional numerator count is now sharp for this calculation. Treating every frequency with the same crude cutoff loses power. This leaves [transfer §4.1](lsplus-transfer.md) open at $1/2$.

## Checks and confidence

* [Independent audit of rows 254–257](referee-lsplus-audit.md). Lean 4.36.0 locally checked P1109.Referee.cost_eq, P1109.Referee.selected and P1109.Referee.excluded using the three standard axioms. No other formalization is claimed. The two additional referee drafts [on growing groups](referee-growing-groups.md) and [on sharper atoms](referee-width-endpoint.md) are separate results awaiting review.
* [Arithmetic and scores](code/check_asymmetric.py). Exact tests include 2,393 shift Gram cases, 537 label cases, 1,133 conic means, 127 half-shift cases, 9 masked expectations, the diagonal functional, 900 binomial tails, 11,902 binary quadratic solution checks, 575 finite overlap tests and 2,384 cubic projections. The first run exposed the missing reflected Gram correction. Fixed in both proof and test.
* [Short triples](code/check_lsplus_triples.py). 12,348 CRT cases including 700 compatible noncoprime cases, 8,109 triple congruences, 18,456 numerator reductions, 460 difference and 100 kernel checks. The five vertices of the limiting exponent region and the single active vertex were checked over exact rationals. The exponential sums use floating point.
* [Paths](code/check_joint_paths.py). 2,454 local distributions and 432 order/subset cases, including eight noncommuting examples. Rational local calculations and floating point operators. All scripts passed locally. These checks are finite. The new main-line manuscripts have only self-review. The restricted results are not ready to be represented as a solution of the original problem.

* [Exact list couplings](code/check_joint_lists.py). The weighted construction was checked with unequal inclusion probabilities. The script checked 100 unweighted seed cases, 1,696 monitored seed cases and 36 clique-law comparisons with rational arithmetic.

## Next target

Study **aggregated** pair counts across lists. A fixed sparse set of monitored vertices or pairs is excluded as a sufficient mechanism by P++. In the opposite direction, requiring agreement of the total mass of forbidden pairs separately for each prime already makes every population globally legal at the tested primes. An intermediate target is to exploit signed linear combinations of pair counts indexed by overlapping divisors, while retaining the path constraints on their second digits. Test any candidate against the common-seed law of §7 before trying to deduce an upper bound. On the certificate route, adding more quadratic shifts alone cannot address §6 of the dense construction.

