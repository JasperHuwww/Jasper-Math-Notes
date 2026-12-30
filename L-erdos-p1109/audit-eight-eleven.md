# Local checks of the three-prime bound

2026-12-27. Self-audit of [the draft](upper-eight-eleven.md), with an alternative finite proof of its smoothing step. See §4 for the subsequent independent AI review. No priority claim, Host verification or full formalization.

## 1. Quantifiers and failure modes

1. Only a single dyadic band with $\gg Q/\log Q$ usable primes is needed. The test at each prime uses *the same set* $A$ and holds pointwise on it. If two residue sets intersect after negation, the corresponding representatives can be the same integer. Thus the original squarefree-sum condition includes the diagonal. The occupancy-only statement also holds for arbitrary occupied sets of at most half the classes, even if they contain opposites.
2. Every surviving local numerator is nonzero modulo $p^2$. The full reduced denominator has valuation $2-v_p(a)$ at its own prime because the multiplier of $a$ is prime to $p$, and all the other terms vanish locally. Thus different triples of primes cannot yield equal frequencies. For the same triple the frequency recovers each label even when a denominator shortens. The sums use increasing base order. Otherwise there would be a permutation factor.
3. At $Q^{11}\le N$ a near collision between distinct terms has six distinct primes and all numerators are units. In particular $|\Delta|<L/2$, and the nearest integer is unambiguous. Reflection affects the multiplier at each of the last three positions by changing its numerator to the negative. It preserves absolute weights. For fixed positions and labels the roots are taken only modulo the two fixed prime squares. If either right side fails to be a unit, no completion by distinct primes exists.
4. The root count does not require the product to be equidistributed among progressions. Take the quotient of $m$ by $p^2q^2$. It lies in $\{0,\ldots,15\}$ since $m\le Q^4<16p^2q^2$. Each quotient permits at most four remainders. This gives 64 in place of 68. Unique factorization costs at most 24 per product. The lift back to ordered labelled sextuples after reflection is injective. Nothing depends on which two slots were frozen.
5. The weighting inequality works on *products* of full label weights. For the three disjoint pairs, cube each pair weight, average, then sum by the chosen pair. The bound is $64\cdot24\cdot 2\lfloor Q^{12}/(2N)\rfloor(\sum |c|^3)^2$ for the ordered off-diagonal mass. It also applies when the floor is zero. No additional sum over primes or numerators is implicit.
6. Both terms after division by $\binom P3^2$ have logarithmic exponent $36/11$ at the chosen $Q$, since $3+3/11=4-8/11$. The polynomial exponent is $8/11$, and $11/15-8/11=1/165$. Floors change the bounds by an absolute factor for sufficiently large $N$.

## 2. Finite cyclic version

Put $L_*=\prod_{p\in\mathcal P}p^2$, $H=4NL_*$ and $K=H/(2N)$. All the frequencies belong to $H^{-1}\mathbb Z/\mathbb Z$. On $\mathbb Z/H\mathbb Z$ put
$$
 h(r)=K^{-1}\#\{0\le i,j<K:i-j=r\bmod H\}=(1-2N\|r/H\|)_+.
$$
The normalized discrete Fourier coefficients are
$$
 \widehat h(n)={1\over HK}\left|\sum_{j=0}^{K-1}e(jn/H)\right|^2.
$$
They are nonnegative, and for $1\le n\le N$ their lower bound is $4K/(\pi^2 H)=2/(\pi^2 N)$ by $\sin t\ge 2t/\pi$ on $[0,\pi/2]$ in the numerator and $\sin t\le t$ in the denominator of the geometric sum. These $N$ indices are distinct modulo $H$. Now expand $\sum_{n\bmod H}\widehat h(n)|G(n)|^2$. Finite inversion gives the same right side as (2) in the draft. This avoids any infinite Fourier-series argument. A third route using bin suprema is in [the energy extension](three-prime-energy.md).

## 3. Machine checks and their limits

* [ThreePrimeCompletion.lean](ThreePrimeCompletion.lean) checks the two-root principle and the bound of 64 on the product set given its range, unit conditions, two quadratic congruences, coprime coefficients and distinct prime bases. It accepts separate residues of a possibly negative common integer. It does not derive the congruences from Fourier frequencies or formalize the factorization into four primes.
* [ThreePrimeAmplifier.lean](ThreePrimeAmplifier.lean) checks cubic AM–GM and the weighted sum from three bounded fibres of pair labels. The finite target type there represents ordered pairs of full labels, with their product as weight.
* Both files compiled locally with Lean 4.36.0. All five named results report only propext, Classical.choice and Quot.sound. No verification of the full asymptotic proof is implied.
* [check_three_prime.py](code/check_three_prime.py) passed at $Q=75,120,150,180,220$. For each of $N=Q^{11},2Q^{11}$ the test uses the top nine primes of the band. It generated all 11,236 signed near relations on increasingly ordered sextuples across the ten settings via the exact allowed integers. For 360 pair samples it enumerated roots by brute force, reconstructed the possible products, found the true product in each set and saw at most 18 candidates. This sample count is no replacement for the uniform proof.
* A separate sorted search on synthetic symmetric spectra with planted relations included imprimitive labels at both resolutions, and tested the unit part at $N=Q^{10}$. It found 80 or 120 ordered off-diagonals on the eight-base examples. All ten smaller six-base cases had 40 and agreed with a direct quadratic search. Exact integer checks include both signs, the bin inequality for the $2/3$ power of off-diagonal mass, and a separate wrap-around and boundary example. Floating-point tests are confined to local DFT inversion on $A=\{1,5\}$ and the small cyclic kernel.

The empirical choice of labels ensures that the off-diagonal tests are nonvacuous. The synthetic spectra need not come from a squarefree-sum set.


## 4. Separate review report

A separate Codex audit session subsequently reported checking §§1–5 of the main proof and §§1–4 of [the energy extension](three-prime-energy.md), including the use of Davis §§1–2. It found no gap and reported rerunning both Lean files and the Python check. It supplied [the two-set extension](three-prime-two-sets.md). This is an independent AI read, with no human or full formal verification claimed. Its report did not cover [the shift inverse statement](three-prime-shifts.md).


Subsequent reports from the same independent session found no gap in the initial shift proof, the tail and four-marked arguments or the asymmetric two-set extension. The session suggested the $O(R)$ dictionary improvement, the Newton test, the absolute tail argument, the asymmetric result and the filtered six-marked variant. These refinements are credited in their respective notes. A suggestion by an auditor is distinct from a second check of the resulting final text.

