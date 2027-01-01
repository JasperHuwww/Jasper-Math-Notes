# Bounded linear tests on a uniform exact Steiner design

[PROOF, provisional, priority independent review] We apply a weighted version of the random ordering entropy bound to a subfamily of designs. The counting input is [Keevash, Counting designs, Theorem 6.1, author PDF p. 21](https://people.maths.ox.ac.uk/keevash/papers/count-designs-final.pdf#page=21), with multiplicity one. The underlying entropy argument is in the upper bound there, following Linial and Luria. We make no priority claim for the concentration deduction.

## 1. Statement

Fix $r>t\ge2$ and let $n$ increase through admissible orders, meaning $\binom{r-i}{t-i}$ divides $\binom{n-i}{t-i}$ for $0\le i<t$. Work on a labelled $n$-set. Put
$$
      q=\binom rt,\qquad D=\binom{n-t}{r-t},\qquad
      M=\binom nt/q .
$$
Let $\mathcal D$ be a uniformly random $S(t,r,n)$. Its marginals are $w_B=1/D$ for each $r$-set $B$. For any deterministic $f$ on the $r$-sets with $|f|\le1$ and fixed $0<\delta<1$,
$$
 \Pr\left\{\left|\sum_{B\in\mathcal D}f(B)-D^{-1}\sum_B f(B)\right|
                  \ge\delta M\right\}
    \le 2\exp\left((-\delta^2/2+o(1))M\right).                   \tag{1}
$$
The error is uniform over $f$ at fixed $\delta,r,t$. This gives the linear input of [matching colours §6](matching-colours.md) with $L=n^t$ for any prescribed family of $\exp(o(n^t))$ such tests. A union bound at every fixed accuracy implies convergence in probability at vanishing accuracy. No claim is made here on concentration for a small-scale count.

## 2. Entropy with a bounded tilt

Fix any nonempty family $\mathcal A$ of designs and use a uniform $\mathcal D$ from this family only in this section. Give each $t$-set $x$ an independent uniform priority in $[0,1]$, independent of the design. Reveal the block $B_x$ containing it, in decreasing priority order. Put $Z_x=\sum_{B\supset x}\exp(\lambda f(B))$ for fixed real $\lambda$. We claim
$$
 \log|\mathcal A|+\lambda\,\mathbb E\sum_{B\in\mathcal D} f(B)
 \le \frac1q\sum_x\log Z_x-(q-1)M+o(M).                          \tag{2}
$$

Condition on the priorities. At a step already covered by an exposed block the conditional entropy is zero. Otherwise the step is free, a fact determined by the past. The choice is supported on the $B\supset x$ having no $t$-set covered previously. Write $Z_x^*$ for their total exponential weight. The conditional entropy plus the conditional mean of $\lambda f(B_x)$ is at most $\log Z_x^*$ by the nonnegativity of relative entropy against the normalized weights. In each realization every block is charged at exactly one free step. By the entropy chain rule the left side of (2) is at most $\sum_x\mathbb E[1_{\{x\ {\rm free}\}}\log Z_x^*]$, interpreting the summand as zero off that event.

To estimate this expectation **now** fix the entire design and let the priority at $x$ be $p$. It is free with probability $p^{q-1}$. Conditional on freedom, consider a candidate $B\supset x$. Unless $B$ meets an actual block in at least $t+1$ points, its $q$ different $t$-sets are covered by $q$ distinct actual blocks. One is $B_x$. Each other block has $q$ distinct priority variables, disjoint from all the others and from the variables for $B_x$, since no $t$-set occurs twice. Thus the conditional availability probability is exactly $p^{q(q-1)}$. This calculation concerns the necessary availability test. It does not assert that every available candidate extends to a design.

Uniformly in the fixed design and $x$, there are $O_{r,t}(D/n)$ exceptional candidates. Indeed for an actual block $B'$ meeting $x$ in $i\le t$ points there are $O(n^{t-i})$ choices for $B'$ with that intersection size by counting blocks through an $i$-subset of $x$. To meet $B'$ in at least $t+1$ points, a candidate containing $x$ must select at least $t+1-i$ of its $r-t$ further points there. The product bound is $O(n^{r-t-1})$, with zero choices when infeasible. This includes $B_x$ itself among the possible exceptions.

Jensen now bounds the conditional expected log at a free step by
$$
             \log Z_x+\log\!\left(p^{q(q-1)}+O_{r,t,\lambda}(1/n)\right),
$$
taking a positive upper error since $Z_x\ge D e^{-|\lambda|}$. Integrate against $p^{q-1}\,dp$ on $[0,1]$. The log correction tends to $q(q-1)\int_0^1 p^{q-1}\log p\,dp=-(q-1)/q$, by domination by a constant plus $q(q-1)|\log p|$. This proves (2). The bound is uniform over subfamilies. The use of a fixed design in the availability calculation comes after the conditional entropy estimate.

## 3. Comparison with the total number

By the cited Theorem 6.1 at multiplicity one,
$$
              \log\#\{\mathcal D\}=M(\log D-(q-1)+o(1)).
$$
For each $x$,
$$
     \log Z_x\le\log D+\lambda D^{-1}\sum_{B\supset x} f(B)
                                      +\lambda^2/2 .
$$
Indeed the second derivative of the log sum is a variance of a variable in $[-1,1]$, bounded by one. Summing and dividing by $q$ counts each block once. Apply (2) to the family where the upper deviation is at least $\delta M$, with $\lambda=\delta$. Subtract the total log count to obtain $(-\delta^2/2+o(1))M$. Empty subfamilies are harmless. Apply the same argument to $-f$ for (1).

The design enumeration is the only external theorem used here. The proof does not require independent blocks, extension probabilities of a prescribed partial system, or a spread estimate at the $1/D$ scale.
