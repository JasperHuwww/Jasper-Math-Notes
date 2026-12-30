# An intrinsic threshold from Pasch incidence counts

[PROOF, provisional hand proof] The local comparisons and moment formula here do not require the box inverse theorem or the four-position theorem. The connection to the exact-seven extremum uses [defect seven](defect-seven.md), including its ordered supersaturation assumption. Throughout a Pasch means four distinct Steiner blocks on six points.

## 1. Statement

Let $\mathcal B$ be the whole block family of a product of Steiner quasigroups of orders $b_i=2^{d_i}-1$ as in defect seven, with growing minimum order and $\gamma_*=\max_i\gamma_i\to0$. Write $N=\prod b_i$, $D_B$ for the number of Pasches containing $B$, and $P$ for their total number. Then
$$
   \boxed{\quad \frac{16P^2}{|\mathcal B|\sum_{B\in\mathcal B}D_B^2}
                   =\rho+o(1),\qquad \rho=\prod_i(1-\theta_i).\quad} \tag{1}
$$
In particular the denominator is nonzero for large orders. There is no bounded-sum assumption. Under the uniform ordered matched hypothesis of defect seven, the sharp asymptotic threshold among all blocks at vanishing cubic exact-seven count is **half the left side** up to $o(1)$. No choice of coordinates or factorization is needed to evaluate that expression. The scope of the threshold theorem still depends on the assumptions about the host.

## 2. A per-cell statistic

For any Steiner table $L$ of order $b$, at a uniform ordered middle cell $e=(u,y)$ let
$$
       p_e=\Pr_x[L(x,y)=L(u,v)],\qquad L(x,v)=L(u,y),
$$
with $x$ uniform. If $u=y$ then $bp_e=1$. If $u\ne y$, let $B$ be the associated block. Then
$$
                          bp_e=1+D_B.                            \tag{2}
$$
Indeed $x=u$ gives the trivial completion. On the diagonal, for $x\ne u$ the two outer symbols are $v$ and $x$, different. Off the diagonal, write $s=L(u,y)$. For $x=y$ or $x=s$ the two outer symbols differ by the three-point table on $B$. Outside $B$ the second middle pair $x,v$ is disjoint from $B$ by the matching at $s$. If the outer symbols agree they give one further point away from these five, and the four triples form a Pasch. Conversely in a Pasch through $B$ all six degrees are two, and each two of its blocks meet. This follows by linearity and equality in the pair count on the six points, summing the binomial coefficients of the degrees. The other block through $s$ is forced. Of its other two points the one in the remaining block through $y$ must be $x$. This gives exactly one completion per Pasch for the chosen ordering.

In a product $p_e$ factors exactly over the sites, since the free row and the solution for $v$ factor. This is valid even for projected diagonal cells.

## 3. A one-site dichotomy

Suppress the site index and let $A$ be the indicator of an additive cell. Under the uniform ordered cell,
$$
  |p_e-A|\le3\gamma,\qquad
  \mathbb E|p_e-A|\le3\theta,\qquad
  \mathbb E(1-p_e)\le4\theta .                                   \tag{3}
$$
Indeed whenever the other three cells are additive, the two outer symbols agree precisely when the chosen middle is additive. Conditional on $e$, the chance of any of the other three being defective is at most $3\gamma$ by the three axes of the degree bound. Averaging uses the uniform marginal of each other cell, giving $3\theta$. This proves (3). In particular $p_e>1/2$ distinguishes the additive cells exactly in each sufficiently large factor, with no labelling information.

Set $\mu=\mathbb E p_e$, $m=\mathbb E p_e^2$ and $a=\mathbb E A=1-\theta$. Write $b_0=\mathbb E[A(p_e-A)]$, $b_1=\mathbb E[(1-A)p_e]$ and $r=\mathbb E(p_e-A)^2$. Then $\mu=a+b_0+b_1$, $m=a+2b_0+r$. Hence
$$
       \mu^2-am=2ab_1+(b_0+b_1)^2-ar .
$$
Here $b_1\le3\gamma\theta$, $r\le9\gamma\theta$, and $|b_0+b_1|\le3\theta$. For $\gamma\le1/16$, $m\ge(1-4\theta)^2\ge9/16$. Consequently
$$
       \left|\frac{\mu^2}{m}-(1-\theta)\right|\le 43\gamma\theta. \tag{4}
$$
The linear loss on the additive portion cancels in this ratio.

## 4. Product and removal of the trivial completions

Let $U=\mathbb E p_e$, $M=\mathbb E p_e^2$ for the full product. Put $s=\sum_i\theta_i$. By (4) and independence,
$$
                 U^2/M=\rho+O(\gamma_*)
$$
uniformly even for $s$ unbounded. For example for $\gamma_*\le1/86$ both factors in each comparison are bounded by $1-\theta_i/2$. Telescoping costs at most $43\gamma_* s e^{-(s-1)/2}$.

Next $NU=\prod_i b_i\mu_i\ge\prod_i b_i(1-4\theta_i)\to\infty$ with growing minimum order. Since $M\ge U^2$, replacing $p_e$ by $p_e-1/N$ changes its mean and second moment by relative $o(1)$. By (2) the new variable is zero on the global diagonal and $D_B/N$ elsewhere, with six ordered descriptions of each block. Its squared mean divided by its second moment is
$$
          (1-1/N)\frac{(\sum_B D_B)^2}{|\mathcal B|\sum_B D_B^2}.
$$
Since $\sum_B D_B=4P$, this proves (1).

A direct structural consequence at $\rho$ bounded below is concentration on two portions. With $A_{\rm all}$ the all-additive event, $\|p_e-U A_{\rm all}/\rho\|_2=o(1)$. Indeed $p_e\le3\gamma_*$ off that event and $M=U^2/\rho+o(1)$ by the ratio estimate. Also $U$ is bounded below by the product of $1-4\theta_i$, since $\sum\theta_i$ is bounded. Thus the active portion can be detected up to $o(N^2)$ cells from the Pasch counts alone, without preliminary knowledge of the factors.

## 5. Relabelling and a counterexample without conditional control

For one factor, two different binary charts with maximum rates $\gamma,\gamma'$ satisfying $3(\gamma+\gamma')<1$ must differ by a linear change of basis. Indeed their additive indicators both approximate $p_e$ by (3), so coincide exactly. Extend the change of chart $T$ by $T(0)=0$. For every $x$ the equation $T(x+y)=T(x)+T(y)$ holds for all but at most $(\gamma+\gamma')b$ nonzero $y$, since a common nondefective triple gives it. Here the bound is on the union of the bad pairs in the two charts, with the original input labels aligned. Given $x,y$ choose $z$ with additivity for $(x+y,z),(x,y+z),(y,z)$ by a union bound. Three substitutions give additivity at $(x,y)$. This proves linearity.

The incidence formula in §4 is not true for every sparse **average** rate in arbitrary labels. In an ordinary projective system on $b$ points interchange the names of two points. Of the original blocks, exactly $b-3$ change, namely those through one of the two points but not both. Their changed triples are nonadditive, since the third point at the two untouched inputs used to be the other swapped point. With the diagonal this gives
$$
      \theta=(7b-18)/b^2,\qquad \gamma=(b-2)/b
$$
for $b\ge7$. At length $b$ the displayed chart therefore has $\rho\to e^{-7}$, but the system is just a relabelled binary projective product, so its Pasch ratio tends to $e^{-1}$ by the standard chart. The sail-free construction in that chart already gives density tending to $e^{-1}/2$ with zero exact-seven sets. This disproves the proposed $\rho/2$ threshold in the distorted labels **without** any ordered matched input. It does not refute an ordered matched bound when the maximum rate condition is removed.

By contrast the inversion filling on eight-element-field lines in [line products §7](line-products.md) has the same leading average rate $7/b$ with small conditional rate, and the Pasch ratio really does tend to $e^{-7}$ at length $b$.
