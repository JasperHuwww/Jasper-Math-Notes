# Four edges under an arbitrary fixed power bound on slope atoms

[PROOF, local draft, unrefereed] This strengthens the affine-piece part of [sparse slopes](sparse-slopes.md). The argument uses [coset products](coset-products.md), [reciprocal actions](reciprocal-actions.md) and [norm circles](norm-circles.md). All growth and counting inputs from the earlier notes retain their stated hypotheses.

## 1. Statement

Let $q\to\infty$ be a prime power, $K=\mathbb F_q$, $V=K^d$, $n=q^d$, with $d\ge1$ arbitrary. In a partial Latin table of order $n$ suppose $\Omega(n)$ letters each agree on $\Omega(n)$ actual cells with distinct maps
$$
             X\mapsto a_s X+b_s,\qquad a_s\in K^\times,\quad b_s\in V
$$
in the same coordinates. Suppose for some fixed $\alpha>0$ the largest slope probability on these letters is at most $q^{-\alpha}$. Then there are $\Omega(n^3)$ ordered four-cell boxes on exactly seven vertices on the pieces alone.

No restriction on extension degrees, norm cosets or proper subfield cosets is needed. A positive fixed thinning is harmless throughout, decreasing $\alpha$ slightly when needed. The earlier product-collision test with $o(q^{-3/4})$ at a fixed length implies a polynomial atom bound by taking all slopes equal in the collision event. In particular any multiplicative subgroup of size at least $q^\alpha$ with bounded relative density of the slope law works, even in a proper subfield.

## 2. Selecting slopes

Work along a contrary sequence with $o(n^3)$ exact-seven boxes. As in [coset products §3](coset-products.md), choose a largest field index at which a single coset has positive mass on a subsequence. Rescale the output and view the space over that field, retaining this coset. The index is bounded in terms of $\alpha$. Renaming the field $K$, the slope law now satisfies (1) of that note.

Use [coset products §1](coset-products.md) and retain the resulting positive-mass family. We have one field $F\subseteq K$ of bounded index, $Q=|F|\to\infty$, and $Q^{o(1)}$ cosets $cF^\times$, each of mass at least $Q^{-o(1)}$. If $F\ne K$, the maximum coset mass tends to zero. Within each coset the conditional slope law after division by $c$ satisfies [product characters (1)](product-characters.md) with a common exponent $\beta\in(0,1/4]$ over $F$.

Let $W$ denote the normalized full single-move average of these letters on rectangles, and $\Pi$ the average in the starting points keeping both differences fixed, as in [projected lines §2](projected-lines.md). Actual cells outside the retained pieces are discarded. The goal on nonconstant frequencies is
$$
                          \|W(1-\Pi)\|=o(1).                         \tag{1}
$$
All operator norms here use the uniform rectangle measure. We can make further positive fixed restrictions before establishing (1).

## 3. A single field

First suppose $F=K$. For nonsquare $q$, [reciprocal actions §4](reciprocal-actions.md) applies to the two-step projection of [projected lines §2](projected-lines.md) whenever the maximum projected pencil probability tends to zero. Indeed at an orbit $(zR,T/z)$ with $R,T$ nonzero linear frequencies, the law is the symmetric two-step law with translations $(R(B),T(C))$ and slope $a_1/a_2$. With just one frequency take one coordinate, inverting the slope and the orbit parameter for the second coordinate. A pencil for the projected two-step map has probability at most the maximum single projected pencil probability by freezing one of the letters. The operator on differences tensored with each matrix is the identity in the normalized orbit coordinates. Self-adjointness gives (1). If instead one projected pencil has positive mass on a subsequence, [projected lines §3](projected-lines.md) and [abelian steps §2](abelian-steps.md) already give a contradiction.

For square $q$ a positive-mass norm coset gives (1) or the count by [norm circles §§1–2](norm-circles.md) after retaining that coset and rescaling. Otherwise partition into cosets of probability at least $q^{-\beta/4}$ and the remainder. If the remainder has positive mass, keep just that part. The preceding two-step proof applies with the additional norm bound of reciprocal actions, at a decreased exponent. If the remainder has mass $o(1)$ use [norm circles §3](norm-circles.md) and charge the remainder by its mass. These alternatives exhaust subsequences.

## 4. Many cosets and the frequency directions of their pencils

Now $F\ne K$. Write $p_c$ for the probabilities of the retained cosets, $\max p_c=o(1)$. Regard $V$ as an $F$-space. Its additive dual is an $F$-space with scalar action by $K$, where $(cR)(X)=R(cX)$ for $F$-linear functionals $R:V\to F$. Use a single nontrivial character of $F$ for all frequencies, invariant under the quadratic conjugation when $Q$ is square. Conditional on $c$ normalize the column coordinates by $Y\mapsto Y/c$. In the new coordinates the line slopes are $a_s/c$, the intercepts are $b_s/c$ and the original frequency pair $(R,T)$ is $(R,cT)$.

If $Q$ is square, set aside the conditional norm cosets of mass at least $Q^{-\beta/4}$ in each $c$. For any one of these pieces the nonexceptional operator norm in [norm circles §3](norm-circles.md) still tends to zero uniformly. In its pencil bound one has an extra factor at most $Q^{o(1)}$ from $1/p_c$, which is harmless. The only possible exception requires
$$
                    R,T\ne0,\qquad cT\in F^\times R.               \tag{2}
$$
For each $c$, the subspace given by (2) is invariant under every move there by the frequency formula $(R,T)\mapsto(a_s T,R/a_s)$. The spaces for distinct $cF^\times$ are mutually orthogonal since the $K$ action on a nonzero frequency is free. The operator norms of their weighted contributions are bounded by $p_c$. Their sum therefore has norm $o(1)$. This handles all the set-aside pieces.

Fix $\epsilon>0$. Within each $c$ the remaining part, or the whole coset if $Q$ is nonsquare, may be discarded at total cost at most $\epsilon$ over all $c$ if its conditional mass is below $\epsilon$. Otherwise write $W'_c$ for its normalized single-move operator and $p'_c\le p_c$ for its global mass. In its own normalized coordinates the slope law satisfies all the slope assumptions of reciprocal actions at a common exponent, for instance $\beta/8$ for large orders. Only projected pencils need care.

For a fixed $0<\delta<1$, mark an $F$-direction $L$ (a one-dimensional space of nonzero frequencies with zero adjoined) if for some $R\in L\setminus\{0\}$ and $u,v\in F$,
$$
             \Pr\{R(b_s/c)+u a_s/c=v\}\ge\delta                    \tag{3}
$$
on this piece. There are at most $2/\delta$ marked directions for large orders. Indeed two different directions impose independent scalar conditions on the intercept at any fixed slope. Their pencils share at most $Q n/Q^2=n/Q$ letters, by distinctness of the maps. The piece contains at least $\Omega(\epsilon n Q^{-o(1)})$ letters. Taking $\lfloor 2/\delta\rfloor$ different directions and one witness per direction would contradict the two-term union lower bound.

Write $L^*=L\setminus\{0\}$. Exclude for this $c$ the inputs with
$$
                  R\in L^*\quad\text{or}\quad T\in c^{-1} L^*       \tag{4}
$$
for some marked direction. This union of input frequency spaces is invariant under $W'_c$, because the two tests are interchanged by a move. On the other nonconstant inputs the norm tends to zero in the order $q\to\infty$ and then $\delta\downarrow0$, uniformly in the retained cosets. Otherwise take a sequence of counterexamples with $\delta\to0$, a coset and a nonconstant orbit witnessing the failure for the squared operator. The two projections on that orbit, or the one active projection, have pencil probabilities at most $\delta$ in the single-letter law. All $F^\times$ multiples have the same maximum. Apply reciprocal actions §4 to the two-step law exactly as in §3. This contradicts the failure.

Here is the accounting for (4). Split each excluded input into disjoint pieces by first using the row test when it holds, and otherwise the column test. For a row test with direction $L$ the input row direction is $L$, and the output column direction is $c^{-1}L$. For the column test the reverse ordered pair works. In either sum, the ordered pair of directions determines $cF^\times$ uniquely. Take unit input and output vectors and use their norms on the corresponding single-direction spaces. The row-test pairing is bounded by
$$
 \sum_{c,L\ {\rm marked}}p'_c\,x_L y_{c^{-1}L}
       \le \left((2/\delta)\sum_c p_c^2\right)^{1/2}
                  \left(\sum_{L,L'} x_L^2 y_{L'}^2\right)^{1/2}=o(1)
$$
at fixed $\delta$, since both norm lists have squared sum at most one. The column-test pairing has the same bound. The zero direction is never used in this charge. This avoids summing large exceptional norms on many different thin pieces. Take limits first in $q$, then in $\delta$ and finally in $\epsilon$ to obtain (1).

## 5. Conclusion and a necessary concentration

For the starting-point constants the slope law after the positive fixed restrictions still satisfies [coset products (1)](coset-products.md) in the ambient field of §2. By §3 there, $\|W_0K_f\|_2=o(1)$ for $\Delta(f)\to0$ in the ambient matrix-phase test. Here one uses the singleton base. The conditional changes of field and column coordinates in §4 were used **only** on the nonconstant starting-point frequencies. The projection $\Pi$ is independent of those identifications. Now (1), the diagonal test and the transpose tags of [scalar extensions §5](scalar-extensions.md) give the cubic count on at most seven vertices. To lose one vertex the two diagonal letters must coincide, requiring opposite slopes for distinct rows. Each ordered pair of maps gives at most $n$ such boxes and the largest slope mass tends to zero. This proves §1.

For the triple histogram $C$ of [slope histograms §1](slope-histograms.md), any $0\le w\le1$ with
$$
               \liminf\sum_a w(a)C(a)>0,\qquad
               \max_a w(a)C(a)\le q^{-\alpha}                   \tag{5}
$$
at fixed $\alpha>0$ also suffices. Use the greedy choice of distinct maps there and decrease the exponent to absorb constants. In particular on a sequence with $o(n^3)$ boxes on exactly seven vertices, in **every** chart and for every fixed $\alpha>0$,
$$
          \sum_{a:C(a)\le q^{-\alpha}} C(a)=o(1).               \tag{6}
$$
Equivalently the histogram mass outside its largest $q^{o(1)}$ atoms is $o(1)$, by slow diagonalization. If the count including intercalates is subcubic then also $\max_a C(a)=o(1)$ by the single-slope argument of the histogram note. These restrictions allow the whole histogram to vanish, or the mass to spread among a slowly growing number of slopes. No inference from positive density alone to (5) is available.
