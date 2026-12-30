# The common-label Gram matrix and the truncated rank test

Local research, 2026-12-27. [PROOF] Mathematical draft. Read with [P1](p1-common-restrictions.md), especially its §§1–4 and §7. Here the purpose is to separate the bounds valid for arbitrary arrays from those that require handling of **every** distinct pair. All edge counts in this file are ordered.

## 1. Correlation control [PROOF]

In the maximal-ratio family of P1 §2 (no windows necessary for this lemma), use arbitrary S_x in the depth-one Gram formula of P1 §1 with d_x≤√B. For each x and any U≥1,

    Σ_{y:K_{xy}≥U} K_{xy} ≤ n Σ_{d|d_x, d≥U} d^{−β}
                           ≤ n τ(d_x) U^{−β}.                    (11)

Indeed if K_{xy}=d>0, y has the same classes **and labels** as x at the primes of d. Such a cell has at most n d^{−1−β} elements by maximality. This applies to any arrays at such a maximizing cell, without validity. The divisor factor is B^o(1): for any ε>0 bound j+1 by p^{εj} for all sufficiently large p, and pay a finite constant for each smaller p. The same proof works with arbitrary depths if the selections impose prefixes through assigned depths, using independent labels at each class-prefix node. A surviving pair must agree in labels on all common selected class prefixes. Its Gram entry is precisely the product of those common prefix lengths in prime-power units. For a windowed maximizing family use this argument on the non-window primes.

Thus the growth is subpolynomial on average at the selected scale, even allowing member-dependent masks. A maximum-entry bound alone would lose up to √B.

## 2. A direct middle-pair contradiction on an extracted family [PROOF]

We give a second finish at the exponent needed to beat 2/3, using the original alphabet [p²]. The argument **uses both matrices** and allows a set of small handlers to stay unresolved through the spread step. Take β=.32, P=L^.5, C=300, Q=L^C and target α=.66. All constants are fixed. Take R=L^.001 and m=⌊L^.01⌋. Choose disjoint sets of primes below P, denoted F and J, with products ≤R and ≤L^.004 respectively. One may use any such sets, with empty products allowed. In P1 §7 at primes of F∪J leave the first remaining digit free and prescribe the common label window only from depths 2 through h_p+1. All other windows are unchanged.

Assume that the original family has more than 4 C₀ W Q² A^α members. The maximizing family again has n>4 C₀ Q² B^α members. At a prime with a free digit the mass of any class prefix through h_p+1 is ≤max(P^{-5},1/(2Q²)). For d=p^{h_p+1}≤√B this follows by splitting the free label into p possibilities and replenishing h_p labels, at total cost d. For larger d use capacity. Consequently, except for depth one at F∪J, every small-prime handler requires a common prefix of the bounded mass in P1 §7.

Repeat P1 §§2–5 using m disjoint color sets, assigning each atom to each particular side with probability q=1/(2m), to at most one side in total. The following quantitative checks are useful.

* The flow applies to each side. In §3 of P1 the per-round base 2/(u√r) is O((log L)L^{.01−.08})=o(1), so even after all O(log L) rounds the lost weight tends to zero.
* Every two sides obey (6) and (7) of P1 for t=1+10^{-6}, since q tends to zero. Private randomness is independent.
* For a given pair of sides, the probability of both succeeding and sharing a first class at p≥P is at most O(L^{(900(t−1)−.04)/t})=O(L^{−.039}). For p<P the sum of probabilities of the forbidden long-prefix agreements is O(P·(O(P^{-4}))^{2/t−1})=O(L^{-1}). Equality of two successful outputs also triggers one of these events whenever at least one prime is available.

The union over fewer than m² pairs is o(1). Since the expected number of successes is ≥.9m, some realization yields a set Y of at least m/2 distinct members with every possible handler confined to depth one on F∪J. All products and depths here refer to the current cell, with its fixed prefixes deleted. The selected family inherits validity if the original family was valid. Since all its handlers are at depth one, its first digits on F∪J alone satisfy the depth-one hypothesis of the rank test.

**Shorter finish from the independent audit.** Distinct members of Y differ at a first label on F∪J. Hence the label vector is injective and |Y|≤L^(.001+.004)=L^.005, already impossible. The [Lean lemma freeLabelBound](review-lean/P1085FreeLabels.lean) checks only this last implication. The rank calculation below gives a separate, weaker bound and identifies the middle-pair mechanism.

Draw the common labels at J on Y as in P1 §1, with S_x=J there. **Every pair with D_{xy}>R has K_{xy}=0**, since it must have a handler at J. This proves an upper bound of zero on the weighted intermediate term for every T>R, and also on the far tail. The diagonal is bounded by L^.004 per member. By (1) of P1,

    |Y|² / M_R ≤ |Y| L^.004,       M_R=Σ_{d≤R}d³ ≤ R⁴.

Hence |Y|≤L^.008, contradicting |Y|≥m/2. Equivalently, one can take a realization of these labels retaining ≥|Y|/L^.004 members. On this subfamily the **unweighted** middle and tail counts are zero and the size exceeds M_R. The truncated inclusion-exclusion matrix would have to be an identity of rank larger than its row-type bound.

This answers the middle-pair question by extraction and a new cutoff. It does not assert an upper bound below the old rank lower bound on the entire unconditioned array at a fixed power of A. The two-side argument of P1 is simpler and works for every fixed β>0.

## 3. Why an array-wide upper bound at the old cutoff is problematic [PROOF]

Here is a counterexample to a relaxation **without exact pairwise handling**. It satisfies both the joint class capacities and the class-and-label caps at the root, has all but o(n²) pairs handled, and defeats an attempt to prove that diagonal plus weighted middle mass is below n²/M_R for some choice of masks by those data alone.

Take n=⌊A^{2/3}⌋, L=log A, Q=L^300, R=A^{1/32}, T=√(A/Q). Only the following primes are used.

* Take ⌊.02 L/log L⌋ primes in [L^{3/2},2L^{3/2}] (the first group).
* Form ⌈L⌉ disjoint blocks of primes near L⁴, multiplying in each until the product W_i first exceeds 2R.

For clarity, intervals [X,2X] in this construction can all be enlarged to [X,D X] for a sufficiently large fixed D. Then the elementary bounds for the sum of log p in [the grid note §6](grid-three-restrictions.md) guarantee enough primes: the second group needs O(L²/log L). Thus W_i=A^{1/32+o(1)}<T uniformly and the first group's product is A^{.03+o(1)}. Primes outside these groups can be omitted from the model. If all primes up to Q are required as coordinates, assign the remaining ones independent uniform classes in [p²] and constant labels (they never handle). For the proof of the class-and-label caps below, their class probabilities alone already give p^{-2}.

Independently for every vertex and used prime, draw a uniform class from ⌈p^.5⌉ classes in the first group and ⌈p^{1.6}⌉ classes in the blocks. Draw an independent uniform label in [p]. In the depth-one model there are no deeper digits.

**Capacity checks.** For a prescribed class tuple of product d the probability per vertex is ≤d^{−1.6} A^{.033+o(1)}. Its expected count is ≤A^{−.09} max(1,A/d²) for sufficiently large A, by checking the junction d=√A. For all d≤Q√A there are O((Q√A)³) tuple tests since each d has ≤d² class tuples. The probability of exceeding 100 max(1,A/d²) in any test tends to zero: for a binomial variable of mean μ, the tail at integer k≥μ is ≤(eμ/k)^k by the factorial moment bound. For d>Q√A pass to a divisor in (√A,Q√A] by first crossing. This proves the capacities with C₀=100.

The probability of any prescribed class-and-label tuple is ≤d^{-1.5}. For 1<d≤√A the bound n d^{-1.32} is ≥A^{1/150+o(1)} and exceeds the mean by at least the factor 2^.18. The exponential Markov bound with a fixed sufficiently small positive parameter gives exponentially small failure in that threshold. There are at most Σ_{d≤√A}d³ tests. Thus all these caps hold simultaneously with probability tending to one. The expected fraction of unhandled pairs tends to zero because the sum of handling probabilities over the first group is ≫L^{1/4}/log L, and different primes are independent. Markov's inequality gives the same conclusion with high probability.

**Middle pairs.** At each block i join two vertices when they agree in class and differ in label at every prime in i and disagree in class at every other used prime. With unused coordinates included, require class disagreement there too. Conditional on either endpoint the probability is a constant independent of its data,

    π_i = A^{−1.6/32+o(1)}.

Indeed the class matches cost W_i^{-1.6+o(1)}, the within-block label differences cost exp(−o(L)), and the excluded class matches cost exp(−o(L)): the first group has o(L) primes, the other blocks have O(L²/log L) primes of size at least L⁴, and the unused primes have summable p^{-2}. Each vertex degree is conditionally binomial with mean (n−1)π_i. Exponential Markov bounds and a union bound over all vertices and blocks give degrees between nπ_i/2 and 2nπ_i simultaneously with probability tending to one. Fix an array satisfying all the conclusions.

For arbitrary member-dependent masks S_x, if Σ_x d_x≥n²/M_R then the desired strict upper bound on the right of (1) already fails. Otherwise at most n²/A=o(n) vertices have d_x>A. Each other vertex touches at most O(L/log L) blocks, since their primes are ≥L⁴. By averaging, some block has all but o(n) vertices with masks missing that block entirely. Among these vertices remain ≫n²π_i ordered edges by the two degree estimates. Each has D_{xy}=W_i in (R,T] and K_{xy}=1. Indeed all its agreements are inside the unmasked block. Consequently its block alone contributes

    ≫ n² A^{−1.6/32+o(1)}  ≫  n²/M_R,

where M_R is of order R⁴. This holds simultaneously for all masks. The arrays cannot be valid, as also follows from P1. No counterexample to P1 or to a valid-family inequality is claimed. The conclusion pinpoints a limitation of arguments based on capacity, label caps and almost-complete handling. The extraction in §2 uses that even a small specially selected subfamily must still be valid.

**Implication for labelled-AK recursion.** Retain exact validity under restrictions, maximize over cells with sliding label windows, and test the residual family jointly. A near-complete edge-density hypothesis with no quantitative error cannot replace hereditary validity. In the grid argument an exceptional graph is allowed only after bounding its mass under the conditional selectors.
