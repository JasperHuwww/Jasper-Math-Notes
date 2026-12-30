# Locating the missing square divisors in the quartic example

Local 2026-12-27. This sharpens the obstruction in [the quartic construction](sidon-quartic-obstruction.md) and [the simultaneous thinning](sidon-quartic-thinning.md). In the stated large-sample construction one can arrange many violations at **each** split prime in the test bands, while keeping all the positive properties listed there. The lower bound is for this example and for populations meeting the input-density criterion below. A general squarefree-sum candidate need not have such a parametrization.

## 1. A local density criterion

Fix a large prime $p\equiv1,7\bmod8$, $p\nmid a$, and choose $h$ with $h^2\equiv2\bmod p^2$ by lifting a nonsingular root. A sufficient condition for $p^2\mid F_a(x)+F_a(y)$ is
$$
 x^2+hxy+y^2\equiv2a\bmod p^2. \tag{1}
$$
This follows by factoring (1) of the quartic note. Among unit classes modulo $p^2$, the directed relation (1), restricted to solutions with $2x+hy$ and $2y+hx$ nonzero modulo $p$, has at least $p^2-O(p)$ edges and both in- and out-degree at most two.

Indeed over the field use $(2x+hy)^2+2y^2=8a$. For nonzero $b$ the sum $\sum_y\chi_p(y^2-b)=-1$ follows by factoring $y^2-z^2=b$ and counting $p-1$ solutions. Hence the number of field points is $p-\chi_p(-2)$. Deleting the roots of $xy(2x+hy)(2y+hx)=0$ costs at most eight points, by intersection with four lines through the origin and $p\nmid 2a$. Every remaining solution lifts to exactly $p$ solutions since either input lift determines the other one uniquely. Fixing an input class, each of the at most two remaining field roots has at most one lift.

Suppose a probability law on input units has masses $(1+o(1))/\varphi(p^2)$ uniformly and a subpopulation has been retained by deleting mass at most $\delta<1/4$ (allow fractional deletions). Two independent input draws initially satisfy the restricted (1) with probability at least $(1-o(1))/p^2$. Deleting all directed edges incident to deleted mass costs at most $(4\delta+o(1))/p^2$ by the degree bound. Thus the remaining mass of pairs is at least $(1-4\delta-o(1))/p^2$. In particular such a population must lose at least $1/4-o(1)$ of its mass to avoid even one split prime. The uniformity assumption concerns the original law, so this is not an iteration at successive primes.

## 2. Selecting the parameter and initial orientations

Take either scale $X$ of [the thinning result](sidon-quartic-thinning.md). Prescribe finitely many comparable bands at $y=(\log N)^k$ with fixed $k>1$. We can choose the common parameter $a$ coprime to all the primes in these bands since their reciprocal sum is $O(1/\log y)$ and their count is $o(T)$. All earlier $o(T)$ deletions still apply in the appropriate versions.

For a fixed input prime $x$ the only possible odd prime factors of $F_a(x)$ lie in the two split classes, by applying the nonsplitting property to the double. In particular any prime square obstruction has $p\ge7$. The union bound on the bad proportion of parameters in §2 of the quartic note therefore improves to
$$
 2\sum_{n\ge7,\ n\ {\rm odd}} n^{-2}+o(1)
 \le 2(1/49+1/14)+o(1)<0.19
$$
by the integral test on steps of two. This includes the earlier vanishing error for $p=x$. Hence after all parameter deletions there is an $a$ for which the subset $S$ of inputs giving squarefree values has size at least $0.81n$ with $n=|\mathcal X|$.

For the normalized random weights of the thinning note put $Z=n^{-1}\sum_{\mathcal X} W$ and $Z_S=n^{-1}\sum_S W$. We have $\mathbb E(Z_S-0.8Z)\ge0.01$ and $\mathbb E Z^2\ll1$. Thus with a probability bounded below, $Z_S-0.8 Z\ge0.005$ and $Z\ll1$. This follows by Cauchy–Schwarz on the positive part above $0.005$, then Markov with a sufficiently large cutoff. Choose an outcome with these properties and the centered class estimates at all primes of the prescribed bands. In (3) of the thinning note take the target deviation $(\log X)^{-2K-1}$ and $A>7K+3$ in the union bound. This gives **relative** $o(1)$ error in the input class probabilities under the law $W/(nZ)$, uniformly in those primes. On $S$ the nonzero weights are exactly $2^\ell$. The retained squarefree inputs therefore form the uniform population after normalization, obtained by deleting less than $0.2$ mass from that law.

By §1, for **every** split prime in those bands at least $c|B|^2/p^2$ ordered pairs of retained outputs have sum divisible by $p^2$, for some fixed $c>0$. None is a double. We count just the restricted conic graph for (1), of maximum in- and out-degree $O(|B|/p^2)$ by the bound on input classes. At every nonsplit prime there are no such pairs.

## 3. Passing to the test size

One can simultaneously keep this contrast and the endpoint caps in a uniform sample of size $m=\lceil y^2\rceil$ from the retained population. For a graph on $n'=|B|$ vertices supplied by §2, the expected number of induced ordered edges is $\gg m^2/p^2\gg m$. Its variance is $O(m)$ uniformly. Disjoint ordered edges have nonpositive covariance under sampling without replacement; equal or reversed edges contribute $O((n')^2p^{-2}(m/n')^2)=O(m)$, and edges sharing just one vertex cost
$$
 O\left(n' (n'/p^2)^2 (m/n')^3\right)=O(m).
$$
Chebyshev and a union bound over $O(y)$ primes prove the claim together with the analogous cap estimate from the quartic note. Every such sampled population is still Sidon, has squarefree doubles, retains the imposed small-prime interval, and inherits privacy in the smaller-parameter construction.

These examples show that the challenge is to force an analogous abundance or at least one offending pair at an eligible prime **without** the polynomial input law. They do not prove that the nonsplit residue classes are irrelevant for arbitrary populations.

