# One small deletion for a dominated family of matrices

[PROOF, provisional] In [separated weights](separated-weights.md) the four-coordinate spectral gap assumption can be dropped for all the counting applications in [letter profiles](letter-profiles.md) and [column actions](column-actions.md). Bounded discrepancy on the doubled tuples suffices. Here is the upgrade, which also works for partial matchings. The retained set need not be invariant.

## 1. Pruning

Use probability $L^2$ on two finite spaces. Let $P$ be a nonnegative kernel with both marginals of mass density at most $C$ for some fixed $C$. Write $P(E,F)=\langle 1_E,P1_F\rangle$. Suppose
$$
      P(E,F)\le C\,\Pr(E)\Pr(F)+\epsilon,\qquad \epsilon\to0,      \tag{1}
$$
for all rectangles. Suppose a family $R_\alpha$ satisfies $|R_\alpha|\le P$ entrywise, with
$$
       \sup_{\alpha,\,|f|,|g|\le1}|\langle f,R_\alpha g\rangle|
                            \longrightarrow0.                    \tag{2}
$$
There are left and right deletions of total measure $o(1)$ depending only on $P$ and the convergence parameters such that restricting all $R_\alpha$ to the remaining rectangle gives norm $o(1)$, **simultaneously**. Use zero extension throughout, with unchanged normalization.

Fix $0<t<\min(1,C)$ and $a=t^2/(8C^2)$. While possible remove from the remaining two sides any pair $E,F$ with measures $x,y$ such that
$$
             \min(x,y)\le a,\qquad P(E,F)>t\sqrt{xy}.
$$
Each removal has positive measures. The marginal bound gives $\max(x,y)\le (C/t)^2\min(x,y)$ and $t\sqrt{xy}\ge t^2(x+y)/(2C)$. By (1) and $\sqrt{xy}\le\sqrt a$, each removal has $x+y=O_{C,t}(\epsilon)$, since $Cxy\le(t/2)\sqrt{xy}$. In the unions of all removals to any stage, of combined measure $s$, nonnegativity and disjointness give
$$
             t^2 s/(2C)\le C s^2/4+\epsilon .
$$
For small $\epsilon$ the combined measure therefore remains $O_{C,t}(\epsilon)$ at every stage. Indeed a first passage through $t^2/(2C^2)$ would have vanishing overshoot and violate the inequality. The procedure stops since the spaces are finite.

## 2. Truncation on the remainder

Let $f,g$ be unit vectors supported on the remaining sides. For nonnegative absolute values make dyadic bins $E_i=\{2^{i-1}<|f|\le2^i\}$ and $F_j$ likewise. Write $a_i=2^i\sqrt{\Pr(E_i)}$, $b_j=2^j\sqrt{\Pr(F_j)}$, with each squared sum at most four. If $|i-j|>L$, use the marginal bound on the higher bin. For instance when $i>j+L$ the contribution is at most $C 2^{j-i}a_i^2$. The total of both directions is at most $8C\,2^{-L}$.

For $|i-j|\le L$, whenever a bin index exceeds a fixed $I$ with $2^{-2I}\le a$, pruning gives cost at most $t a_i b_j$. The sum at these distances is at most $4(2L+1)t$ by Cauchy. Terms with **both** indices at most $I$ are kept together as a bounded pairing and cost at most $2^{2I}$ times (2). More precisely, apply the first two bounds only to the terms outside this last rectangle of indices. Zero coordinates cost nothing. First choose $L$ large, then $t$ small, then $I$ and the board size. A slow diagonal choice proves §1. The proof does not depend on the cardinality of the family.

## 3. Application

For [separated weights (5)](separated-weights.md) subtract the proposed rank-one reference on the **full** base tuple spaces. The difference is dominated by the unweighted nonnegative matching average plus the constant kernel. This has bounded marginals and satisfies (1) by the doubled test with dummy variables. Equations (2) and (3) of that note give the required bounded-pairing convergence. Thus the comparison in norm holds after one common removal of negligible base-tuple measure, simultaneously for all the Fourier sectors or all the required matrix entries. Take unions with the exchanged deletions if coordinates are identified by a swap.

In the applications take the direct sum on the remaining rectangle, then restore the omitted states only in bounded full pairings. Their contribution is $o(1)$ by the two marginal bounds for the actual and reference kernels, including after any internal relabellings. The comparison suffices for the diagonal argument. In the case of the constant projection it also gives (H) by testing the difference on a bounded rectangle product against its own image as in [matching profiles §4](matching-profiles.md). A norm claim on the entire original space without deletion does not follow. In particular for the equivalence in letter profiles §4, the original invariant-set hypothesis is still used for conclusion 3 as worded there.
