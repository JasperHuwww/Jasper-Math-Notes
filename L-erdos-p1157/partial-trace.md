# A return-count gap forced by a dense (7,4)-free system

**Update.** [Centred returns](centred-returns.md) gives a signed test using only symmetric pairs, with a different restriction on repeated neighbours.

[PROOF, local draft] No Latin completion is required. This translates the diagonal-slot estimate to a single count on the input partial square, and produces a dichotomy with only nonbacktracking words on the structured side.

Let $\mathcal E$ be a partial Latin square on three parts of size $n$. Write $d_s$ for the matching sizes in the symbol part, $\kappa=|\mathcal E|/n^2$, and
$$
\beta=\frac1n\sum_s\left(\frac{d_s(d_s-1)}{n(n-1)}\right)^2.
$$
This is at least $\kappa^4-O(1/n)$ by convexity. Let $U$ be the set of ordered pairs of cells with distinct rows and distinct columns, including unoccupied cells. For each symbol $s$ apply the usual matching move $(x,y)\mapsto(H_s^{-1}(y),H_s(x))$ on its domain, simultaneously on both cells. A step is undefined if any required incidence is missing. Let $D_{2l}$ count ordered starting points in $U$ and words of length $2l$ returning to the starting point by defined moves, with consecutive letters distinct, **including** the last and first.

**Claim.** For any fixed $l\ge5$ and $\kappa_0>0$ there is $a=a(l,\kappa_0)>0$ with the following dichotomy at all sufficiently large $n$ and density $\kappa\ge\kappa_0$.

1. Every subset of $\mathcal E$ of size at least $\kappa_0 n^2$ has at least $a n^3$ ordered nontrivial boxes of the specified orientation, or
2. $D_{2l}\ge(\beta^{2l}+a)n^{2l}$.

In particular a dense (7,4)-free sequence must exhibit a positive excess in **each** orientation, for each fixed $l\ge5$. These are absolute errors for fixed density. The statement says nothing uniform when $\kappa_0\to0$.

## Proof

Let $W$ be the average of these partial involutions acting by zero extension on $U$. It is a symmetric contraction. With $e$ the normalized constant vector,
$\langle e,We\rangle=\beta$ by counting the two distinct rows and two distinct columns in the domain of each matching. Put $T=\operatorname{tr} W^{2l}$. Jensen gives $T\ge\beta^{2l}$. Cyclicality of trace and the entrywise nonnegative matrices give
$$
0\le T-n^{-2l}D_{2l}
 \le (2l/n)\operatorname{tr}W^{2l-2}
 \le 2l\,n^{4/l-1}T^{1-1/l}.
$$
In the middle step a repeated letter squares to a diagonal projection bounded by the identity. The last step is Hölder over at most $n^4$ eigenvalues.

If the dichotomy fails along any sequence with $a\to0$, we have $T=O(1)$ and then $T=\beta^{2l}+o(1)$. Since $\beta$ is bounded below, the largest eigenvalue lies between $\beta$ and $\beta+o(1)$, all other eigenvalues are $o(1)$ in absolute value and the top unit eigenvector has squared inner product $1-o(1)$ with $e$ by the Rayleigh identity. Thus $\|W-\beta ee^t\|=o(1)$.

For clarity define $N_{\mathcal E}(f,g,h,k)$ as the same box sum as [one-part counting](one-part-counting.md), with the two antidiagonal edges $(a,d,s),(b,c,s)$ required in $\mathcal E$ but no occupancy condition on the diagonals. The cut estimate (C) holds for this form. Indeed for $\|k\|_\infty\le1$ put $K_s=k\circ T_s$ on the partial domain, zero elsewhere. The identity
$$
\sum_{s,t}\|K_s\overline{K_t}\|_\square^4=n^2\|\widetilde W B_k\|_2^2
$$
holds on **all** ordered cell pairs, since the partial domain is a rectangle, so membership for the diagonal pair implies membership for both cross cells. Here $B_k$ is the fourfold box product and $\widetilde W$ is the same walk without the distinctness restriction. The complement of $U$ is invariant whenever the maps are defined and has size $O(n^3)$. Therefore the right side is at most $n^6((\|k\|_\square^4/n^4)^2+o(1))$. The error is uniform in $k$. The Cauchy–Schwarz argument of [Theorem Q, Lemma 2](theorem-Q.md) uses the two incident slots only through functions of $(a,s)$ and $(c,s)$, which can be set to zero on missing pairs. It yields (C) with $\omega(t)=(4t)^{1/4}$ for real unit-bounded inputs and $o(1)$ additive error.

Finally apply [one-part counting](one-part-counting.md) to the indicator $F$ of the selected subset of occupied cells. The restricted diagonal multiplicity is now at most $|X|$ and the square main term sums only over defined antidiagonal edges. Its inner sums still add to $|X|\sum_c p_X(c)^2$ across all $s$ because the subset is supported on actual edges. All lower bounds therefore remain valid. This contradicts the assumed vanishing fraction of boxes and proves the dichotomy.

## What this does not do

A return excess need not identify a group. For example even a disjoint union of two independent large Latin squares has invariant components forced by its parts. A structural argument must either localize on such pieces or extract additional information from the residual in [negative-energy.md](negative-energy.md).
