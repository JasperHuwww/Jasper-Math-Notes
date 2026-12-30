# Conditional uniformity of cross signs from singular intervals

[PROOF, provisional hand proof] The positive counts in [cross patterns](ramsey/cross-patterns.md) do not require spectral hypotheses. Here we give a sufficient condition for asymptotically **uniform** conditional counts. We combine the changes of variables in [marked sign arrays §§1–3](marked-sign-arrays.md), the interval selection in [matching scales §§2–3](matching-scales.md), and the repeated-entry bound of [centre bands §5](centre-bands.md). There is no assumption on $K(S)$.

## 1. Statement

Use $E\subset X\times Y\times Z$ in the half regime, $N=o(n^3)$, and let $f,g,h$ be the signs on $XY,XZ,YZ$. Let $\nu$ be the maximum, over the three choices of entry axis, of the number of ordered pairs of rectangles with identical ordered entries divided by $n^5$. Degenerate rectangles are included. One can equivalently use the common number by the coordinate identifications of [isolated arcs §5](ramsey/isolated-arcs.md). For any nonempty family of signs $\mathcal J$ use the condition
$$
   \sup_{1\le r\le C(1+n\nu)} \sqrt r\,\min_{J\in\mathcal J}\lambda_r(J)
                        =o(1)\qquad\text{for every fixed }C>0,     \tag{1}
$$
where $\lambda_r(J)=\sigma_r(J/n)$ with zero padding. For one matrix this allows mass spread over a growing number of dyadic intervals, with negligible mass in each relevant interval. One may omit the cutoff $C(1+n\nu)$ at the cost of a stronger hypothesis.

Choose any one part as labels, denoted by $Y$ after permutation. Draw a fixed number $m$ of labels $b_i$ and an independent edge $e_i=(p_i,b_i,z_i)$ at each label, in the full denominator $n^{2m}$. Allow arbitrary marks $U_i(e_i)\in[0,1]$ and one joint mark $D(b_1,\ldots,b_m)\in[0,1]$. For any prescribed values on any $q$ of the distinct cross slots
$$
                       f(p_i,b_j),\quad h(b_j,z_i),\quad
                       g(p_i,z_j)\qquad(i\ne j),
$$
the marked count equals
$$
             2^{-q}\, n^{-2m}\sum_{\mathbf e\in E^m}
                          D(\mathbf b)\prod_i U_i(e_i)+o(1)       \tag{2}
$$
in either of the following situations.

* All slots are allowed, (1) holds for a singleton and also for the pair of the two remaining signs.
* The slots use only two of the three shadows, and (1) holds for that pair.

In particular for $m=2$ the first criterion gives all 64 frequencies $1/64+o(1)$ in the normalized conditional law for typical label pairs without edge marks. Indeed the full-denominator conditional error tends to zero in $L^1$ over the label tuple by testing the two signs of the error with $D$, and typical degrees are $n/2+o(n)$. More generally the same applies where the product of the relative marked degrees is bounded below. Equation (2) allows the prescriptions themselves to depend on the label tuple by a finite split. Repeated values in distinct free slots can be discarded at cost $O_m(1/n)$. We make no prediction under identification of the free labels at a smaller denominator.

## 2. A test against the other two vertices

For a shadow sign $P(a,s)$ let $a$ run over that vertex part in a source cell $e=(a,b,c)$, with $s$ an independent test in the other part of the sign. Use arbitrary weights $U(e),Q(c,s),T(b,s)$ of absolute value at most one. A positive absolute lower bound along a subsequence for
$$
                \mathcal T=n^{-3}\sum_{e,s}U(e)P(a,s)Q(c,s)T(b,s)
                                                                    \tag{3}
$$
forces a further subsequence with
$$
              r\to\infty,\qquad r=O(1+n\nu),\qquad
                  \sqrt r\,\lambda_r(P)\gg1.                       \tag{4}
$$
If $Q$ is a second sign matrix with its columns reindexed by a partial injection from $s$ and zero otherwise, (4) holds **at the same rank for both signs**, with the original second sign spectrum. Either of the matrices may be transposed in the setup. All constants are uniform in the masks and the injection.

To verify this, use the dyadic decomposition of $P,Q,T$, in the second-sign case on the original matrix before reindexing. That injection only decreases the norms and ranks in (6) and (8) of matching scales, and the column square sums remain at most one. By the argument of [centre bands §3](centre-bands.md) some $P_i$ on ranks $[2^i,2^{i+1})$ has individual contribution bounded away from zero with $Q,T$ left whole. Indeed if all its contributing bands had vanishing individual contributions, discard the few energy-heavy bands as there. The remainder would have vanishing maximum band energy but would have to contribute. Formula (7) of matching scales and the quantile argument for the original $P$ rule that out. Property (9) there holds for $P$ by the ordinary angular flip. Keeping the two other indices within a sufficiently large bounded distance of $i$ and applying the rank estimate (6) there to one contributing triple gives the two singular bounds as in centre bands §4. In the singleton case just use $\|P_i\|_2^2\le2^i\lambda_{2^i}(P)^2$. The cut of $P$ forces the selected rank to diverge.

For the cutoff, use (3) with $P_i,Q,T$. The clip of $P_i$ at level $A$ costs at most $1/A$ because the $(a,s)$ marginal is dominated by uniform. Writing $a=L(b,c)$ for the entry, square the sum over $b$ at fixed $c,s$, dropping $Q(c,s)$ by Cauchy. Expand the two choices $b,b'$. A second Cauchy over $b,b',s$ drops the $T$ factors, leaving two choices $c,c'$. The $U$ weights have no $s$ dependence. Hence the fourth power of the clipped count is bounded by the full-denominator mean over rectangles of the absolute fourfold column average of the clipped $P_i$, just as in [centre bands (8)](centre-bands.md). The same three-entry bound and dyadic clipping of (9) there permit replacing just the first factor by $P_i$, at small fixed cost. Its operator norm is at most $2^{-i/2}$. Consequently a positive mass of rectangles has multiplicity $\gg 2^i$ and $2^i=O(n\nu)$. This proves (4).

It follows that (1) for one sign permits deleting it in any such signed test in the sense that the entire signed mean is negligible. For two signs under the stated reindexing, their joint signed test has the same property under (1) for the pair. In particular with any edge mark $U$ the conditional biases
$$
             n^{-1}\sum_{(p,b,z)\in E}U(p,b,z)f(p,s)h(s,z)
$$
where $b$ is fixed inside the sum, tend to zero in mean absolute value over $(b,s)$ under (1) for $f,h$. Typical conditional frequencies thus factor even for a selector depending on both labels.

## 3. One sign can be tested against all the others

Expand (2) into signed monomials. It suffices to show each nonempty one has mean $o(1)$ uniformly with the marks. Freeze all edges except two on which there is a cross of interest. The other signs and all marks except the joint label weight become separate edge weights or constants, and the joint weight becomes an arbitrary $w(b,s)$ on the two unfrozen labels. Thus it suffices to treat the two-edge problem, since a failing average would give a failing sequence of frozen choices.

Write the two cells as $(p,b,t)$ and $(x,s,z)$. Suppose one sign in the monomial satisfies the singleton condition (1). Exchange the two edges if needed, without exchanging the label part. The following table specifies the target vertex to freeze, independent test and two allowed masks for the source position $(p,b,t)$. A target edge weight or definedness depends only on the test at that fixed vertex. Put it into either mask. Any subset of the other indicated factors is permitted.

| Sign tested | Frozen | Test | Position factors in addition to its mark | First mask | Second mask |
|---|---|---|---|---|---|
| $f(p,s)$ | $z$ | $s$, $x=T_s z$ | $g(p,z)$ | $h(s,t)g(x,t)$ on $t,s$ | $w(b,s)f(x,b)h(b,z)$ on $b,s$ |
| $h(s,t)$ | $x$ | $s$, $z=P_s x$ | $g(x,t)$ | $f(p,s)g(p,z)$ on $p,s$ | $w(b,s)f(x,b)h(b,z)$ on $b,s$ |
| $g(p,z)$ | $s$ | $z$, $x=T_s z$ | $f(p,s)h(s,t)$ | $g(x,t)$ on $t,z$ | $w(b,s)f(x,b)h(b,z)$ on $b,z$ |

Every other cross occurs once in its row. In each case (3) applies, giving a vanishing mean. In particular no singleton test needs a rank estimate for a product of the other signs.

## 4. Two remaining shadows

Here a monomial may use any nonempty subset of the crosses from the indicated pair of signs. If a single factor uses $g$ and the other $g$ direction is absent, fixing $b,s$ makes every other factor separate between the two matching variables, and cut of $g$ suffices. If both $g$ directions and no other factors are used, fix $x,b$ and test in $p,s$. The first factor is $g(p,P_s x)$ and the reverse one is $g(x,P_b p)$ depending only on $p$. All other weights separate, and the cut gives $o(1)$ by injectivity. This argument works with any $w(b,s)$.

With no $g$ factors, sum over the target cell at fixed $s$ keeping the source label $b$ as a parameter. This leaves an arbitrary weight on $b,s$. The source contributes $f(p,s)$ and/or $h(s,t)$, after exchanging the two cells if necessary. With just one factor use the cut on the source matching against $s$ at each $b$. With both use (3) for the pair, with the original indexing on both signs.

It remains to consider the two $g$ factors and some factors of just one other shadow. By exchanging $X$ and $Z$, take that other shadow to be $f$. By exchanging the two cells ensure that $f(p,s)$ occurs. Use the first row of the table in §3. Since no $h$ occurs, the first mask is exactly $g(T_s z,t)$, a partially reindexed copy of $g$ with $s\mapsto T_s z$ injective. Put the target mark into the second mask. Now (3) for the pair finishes the proof. In all changes of variables the free source cell, frozen target coordinate and independent target test use denominator $n^4$. This proves (2).

## 5. Finite tests

[DATA] [Direct integer comparisons](code/check_codex_uniform_crosses.py) on 42 cyclic thinnings checked 2,646 signed monomials with two independent edge marks and a nonsymmetric joint label weight. All 8,064 target substitutions agreed, including 7,333 nonzero values. The further 2,016 regroupings of §4 also agreed. These test the finite substitutions only.
