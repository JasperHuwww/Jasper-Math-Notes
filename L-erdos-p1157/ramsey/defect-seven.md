# Exact-seven thresholds for products with binary addition off the defects

[PROOF with dependencies indicated] The additive and sail arguments are independent of the positive-density candidate. The nonadditive part uses a uniform ordered matched count. See [projective sails §§1–4](projective-sails.md) for the two shapes and the earlier special case.

## 1. Statement

Consider a product of Steiner quasigroups on punctured binary spaces $P_i=\mathbb F_2^{d_i}\setminus\{0\}$, of orders $b_i=|P_i|$ with $b_*=\min b_i\to\infty$ and product order $N$. The operation on the diagonal is idempotent. Allow deviations of the actual entry $s$ from $x+y$ on a set of cells called defects. Let $\theta_i$ be the defect fraction under a uniform ordered pair, and let $\gamma_i$ be the maximum defect degree in one letter on any of the three axes divided by $b_i$. Suppose
$$
     \gamma_*=\max_i\gamma_i\to0,\qquad
     \rho=\prod_i(1-\theta_i).
$$
In particular $\theta_i\ge1/b_i$ from the diagonal. Assume that for each fixed $\delta>0$ the product has a positive uniform matched probability for every ordered cell mark of density at least $\delta$.

The maximum possible fraction of unordered blocks subject to $o(N^3)$ four-block sets on **exactly seven points** is
$$
                                \rho/2+o(1).                      \tag{1}
$$
This means a family with no such sets attains the stated fraction up to $o(1)$, and every fixed excess gives a positive cubic count. For just the different-outer-symbol matched shape the analogous threshold is $\rho+o(1)$ on unordered blocks, or $\rho$ up to $o(1)$ on ordered marks. The parameter $\rho$ may vary along the sequence. No condition on $\sum\gamma_i$ is needed for this implication.

Examples subject to the earlier candidates are [line products](line-products.md) at bounded $q$ and unrestricted lengths, and arbitrary Steiner fillings satisfying the total maximum degree bound of [sparse defects §4](sparse-defects.md). For line products,
$$
        \theta_i=\gamma_i=\#\{t:\phi_i(t)\ne1+t\}/b_i.
$$
For the inversion example over $\mathbb F_8$ the threshold in (1) is $\tfrac12\prod_i(1-7/b_i)+o(1)$. At length $b$ with all orders $b$ it tends to $e^{-7}/2$, whereas the ordinary binary projective threshold tends to $e^{-1}/2$.

## 2. A defective middle

Let every marked cell have some defective coordinate. Sample (2) of line products by choosing $u,y,x$ independently uniform and solving for $v$. Given a marked $(u,y)$ use one defective site depending only on this pair. There $s=L(u,y)\ne u+y$. For a uniform $x$ the probability of a defect at $(x,v)$ is at most $\gamma_i$, using the symbol $s$. The analogous probabilities at $(x,y)$ and $(u,v)$ are at most $\gamma_i$ each by the column and row bounds, since $v$ is uniform for fixed $s$. In the absence of all three defects, equality of the outer entries would imply $x+y=u+v$, whence $s=x+v=u+y$, impossible. Thus
$$
 \Pr(\text{four marks and unequal outer entries})
        \ \ge\ \Pr(\text{four marks})-3\gamma_* .
$$
For (1) of line products the error may be replaced by $\max_i(q_i-1)/b_i$, since the chosen coordinate suffices whenever $x$ is off the line of $u$. This needs no summation over sites. The marked unordered blocks have six orientations each and are off the global diagonal. The distinctness and bounded-description check in [cyclic subsquares §5](cyclic-subsquares.md) therefore transfers this bound to exact-seven sets. This is the only use of the matched probability input.

## 3. Sampling legal copies of a finite binary projective system

Call a product block additive when all its coordinate triples have binary sum zero. This condition is invariant under orientation. Such blocks have fraction $N\rho/(N-1)$ among all blocks. Suppose $\rho\ge\eta>0$. Fix an auxiliary binary projective system on $W\setminus\{0\}$ of fixed vector dimension $D\ge3$. At each site take a uniform binary-linear injection $W\to\mathbb F_2^{d_i}$ independently, **conditioned on every source line giving an additive block of that site**. This conditioning is on a finite number of lines, the same number at every site.

For each fixed source line, its image distribution is within $o(1)$ total variation of a uniform additive product block. We prove this first for an ordered generating pair. At a single site write $B$ for the event of legality of this pair and $A$ for legality of all lines. Before conditioning the two images are uniform ordered distinct points. Hence $\Pr(A^c)\le C_D\theta_i$ by a union bound, and conditional on $B$ the pair is uniform on the additive pairs. Given any such images,
$$
          1-\Pr(A\mid\text{pair images})\le C_D\gamma_i.          \tag{2}
$$
Indeed any different binary line meets the fixed two-dimensional subspace in dimension at most one. If it shares a nonzero point, choose that point and one new generator. The latter is uniform outside the fixed subspace, and there are at most $b_i\gamma_i$ forbidden choices by the single-letter bound. If it shares none, expose a first generator outside the fixed subspace and then another outside the span so far, losing at most seven nonzero points from the pool. The same bound applies. It suffices to check a single generating pair per line by Steiner symmetry. Sum over the fixed list of lines.

The density ratio of the pair law given $A$ relative to that given $B$ is $\Pr(A\mid\text{pair images})/\Pr(A\mid B)$. By (2) its deviation from one is $O_D(\gamma_i)$ uniformly. The mean absolute deviation is $O_D(\theta_i)$ by $\Pr(A^c)\le C_D\theta_i$ and $A\subset B$. Thus its mean square deviation is $O_D(\gamma_i\theta_i)$. For the product the mean square deviation of the density ratio is at most
$$
             \exp(C'_D\gamma_*\textstyle\sum_i\theta_i)-1=o(1)
$$
since $\sum_i\theta_i\le\log(1/\eta)$. Cauchy gives the required total variation bound on ordered images, then forget the order. The square-mean step allows positive total expected defect count and even unbounded sum of maximum degrees divided by the orders.

For a fixed source sail the conditional sampling gives any particular three independent basis images probability at most $O_{D,\eta}(N^{-3})$. Before conditioning the denominator is $\prod b_i(b_i-1)(b_i-3)$, bounded below by a positive multiple of $N^3$ since $\sum 1/b_i\le\sum\theta_i$. The product conditioning event has probability bounded below by $\prod(1-C_D\theta_i)\gg_{D,\eta}1$. The basis determines the sail and any seven-set has boundedly many descriptions. These are upper bounds for individual atoms, without a claim of uniform distribution on legal sail images.

## 4. The extremal comparison

If the mass of marked additive blocks among all blocks exceeds $\rho/2+\epsilon$, necessarily $\rho$ is bounded below. By §3 a fixed source line is marked with probability at least $1/2+\epsilon/2$ for large orders. Choose $D$ so the sail-free bound $(n+1)/(2(n-1))$ of [projective sails (2)](projective-sails.md) at $n=2^D-1$ is below $1/2+\epsilon/4$. The sampled source then contains a marked sail with probability bounded below. Some fixed source sail succeeds with positive probability, giving $\Omega_\epsilon(N^3)$ distinct images by the atom estimate. This proves the upper bound for the additive part. An excess of $\epsilon$ in the full problem gives either an excess of $\epsilon/2$ there or a nonadditive mass of at least $\epsilon/2$, handled by §2.

Conversely keep only additive blocks. The differing-outer-symbol shape is impossible by addition. Choose a coordinate and further keep only blocks on which an alternating form on that coordinate takes value one on a generating pair. This is well-defined for additive blocks. Use a form of radical dimension at most one. For a uniform distinct pair the probability is $1/2+o(1)$ by [projective sails §1](projective-sails.md), and conditioning on additivity at that site changes this by $o(1)$ because $\theta_i\to0$. Thus the fraction retained among all blocks is $\rho/2+o(1)$. A sail in this family would have a transversal projecting to a genuine binary line and its center projecting outside it, since all spokes are additive. The linear functional obtained from the projected center cannot be one on all three points of the projected line. This excludes every sail. The two-shape classification of projective sails §2 concludes the proof. In particular for the lower bound and the entire additive upper bound no positive-density matched input is necessary.
