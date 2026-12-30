# Mixed box estimates for algebraically related output labels

[PROOF, local draft, unrefereed] 2026-12-29. Inputs are [letter curves](letter-curves.md), [fixed exponents](fixed-exponents.md) and [extension counting](extension-counting.md). We work with real unit-bounded tests. The main new point is a uniform mixed estimate even if a different algebraic branch is selected at every letter. There is no randomness or ratio condition on the two sizes.

**Update.** [Centred packets §§1–3](centred-packets.md) gives the estimate needed in §4 for a growing union of $o(n^{1/20})$ bounded-degree curves. The proof uses the full-component estimate of §2 here.

## 1. Pair estimate

Fix $p$, a finite menu of pairs $1\le i<j$, and $D_0\ge1$. On $F^\times$, $F=\mathbb F_{p^k}$, $n=|F|-1$, use any two tables
$$
 xy-c x^{P}y^{Q},\qquad xy-c' x^{P'}y^{Q'}
$$
as in [fixed exponents](fixed-exponents.md), with admissible coefficients, independently chosen pairs from the menu, and corresponding row-to-column matchings $H_s,H'_t$. A separate arbitrary permutation of each input alphabet in each table is allowed. For the proof use natural coordinates, since the four input alphabets can be renamed independently.

Let $\mathcal P\subset (F^\times)^2$ be any partial matching contained in the zero locus of a nonzero polynomial of total degree at most $D_0$. With $l=H_s(i)$ and $j=(H'_t)(k_0)$ put
$$
 \mathcal L=\frac1n\sum_{(s,t)\in\mathcal P}
 \mathbb E_{i,k_0} f(i,j)g(k_0,j)u(i,l)v(k_0,l).
$$
Write $\delta(f)$ for the cut norm divided by $n^2$. Uniformly as $k\to\infty$,
$$
 |\mathcal L|^4\le C\delta(f)+O(n^{-1/20}),\qquad
 |\mathcal L|^4\le C\delta(v)+O(n^{-1/20}).
 \tag{1}
$$
Constants depend only on the fixed data. The same holds with an extra additive error $O(\epsilon)$ if at most $\epsilon n$ pairs are exceptional. In particular the matching need not itself be definable. For the estimate one needs the matching assumption only to control vertical and horizontal components.

## 2. Trace on one geometrically irreducible curve

First take the full set of rational points of an absolutely irreducible curve $C$ over $F$ of bounded degree with both projections nonconstant, restricted to the torus. We can make both projections generically separable. In an irreducible equation, write the polynomial as $G(s^{p^a},t^{p^b})$ by using the highest possible powers in the two variables. Then $G$ is absolutely irreducible with both partial derivatives nonzero. The two Frobenius powers give a bijection on finite-field letter pairs. Simultaneously apply the corresponding field automorphisms to the two tables, including their coefficients and inputs. This simply relabels the alphabets. This reduction is done **separately** for each curve.

Use $C$ in these separable coordinates. Its torus point count $h$ is $n+O(\sqrt n)$ by the same uniform Lang–Weil input as in [fixed exponents §2](fixed-exponents.md). For $(s,t)$ a rational point put
$$
 T_{s,t}(i,j)=((H'_t)^{-1}(j),H_s(i)),\qquad
 W=\mathbb E_{C(F)}(T_{s,t}^{\otimes2})^*
$$
where the star denotes pullback, both here and for individual maps. The operator goes between two ordered rectangle spaces. In its output space remove ratios in $\mu_{Q/P-1}$ between the first two row coordinates and in $\mu_{Q'/P'-1}$ between the two column coordinates. In its input space use the corresponding swapped restrictions. Each map bijects the good parts and the bad parts separately by the deck identities. Bad parts have proportion $O(1/n)$.

On the good part, the trace of $(WW^\dagger)^5$ counts the closed ten-step words divided by $h^{10}$, where $\dagger$ denotes the Hilbert space adjoint. The two row tracks use the first letters starting with forward matchings, and the two column tracks use the second letters starting with inverse matchings. Thus these are exactly the opposite R and C problems over $C^{10}$. By [letter curves §6](letter-curves.md) there is a unique geometric component dominating that base on the unrelated-pair locus. As in [fixed exponents §2](fixed-exponents.md), purely inseparable coordinate changes have no effect on the component count.

Each projection from $C^{10}$ to a single word space has zero-dimensional fibres, including over the omitted branch values within the torus. On a proper closed subset of the base the dimension is at most nine if all tracks have finite fibres. Where any track has positive fibre dimension the word belongs to a locus of dimension at most five by [exceptional words](twisted-exceptional.md). All four fibres together cost at most four dimensions. Thus the complement of the generic calculation, including singular points of the curve, gives no further ten-dimensional component. All degrees and numbers of variables are bounded independently of coefficients and of $k$. The unique geometric top component descends to $F$. The trace is consequently
$$
 \frac{|F|^{10}+O(|F|^{19/2})}{h^{10}}=1+O(n^{-1/2}).
$$
Constants give a singular value one, and on their orthogonal complement the singular norm is $O(n^{-1/20})$. No spectral estimate is claimed on the discarded parts.

## 3. Passing to selected letters

For real $a$ let $\Box a$ be the four-corner product, $b(a)=\mathbb E\Box a$. At a fixed letter pair, Cauchy–Schwarz on the two independent coordinates $i,j$ gives
$$
 \left|\mathbb E_{i,j}
 f(i,j)v(T_{s,t}(i,j))\,u(i,H_s i)\,g((H'_t)^{-1}j,j)
 \right|^4 \le b(f\cdot (v\circ T_{s,t})) .
 \tag{2}
$$
The last two factors are one-coordinate functions here. The right side is nonnegative **at each pair**. For the full curve its mean equals
$$
 \langle\Box f,W\Box v\rangle
 = b(f)b(v)+O(n^{-1/20}).
 \tag{3}
$$
The errors from the discarded parts are $O(1/n)$ by boundedness. Also $0\le b(f)\le4\delta(f)$ by freezing two opposite coordinates and using the signed cut estimate.

Factor the original polynomial geometrically. Horizontal and vertical components contribute at most $D_0$ matching points altogether. Components not defined over $F$ contribute only $O_{D_0}(1)$ points since rational points belong to an intersection with a distinct Frobenius conjugate. For each remaining component use (3) on the **whole** component after the reduction of §2. By (2), Hölder and $|\mathcal P|\le n$, summing these upper bounds with weights $h/n$ proves (1). In particular we never infer a small singular norm on the operator of an arbitrary selected subset.

## 4. A deterministic extension theorem

Let $Q_0$ be a partial Latin square of order $m$. Suppose for every fixed $\alpha>0$ every subset of at least $\alpha m^2$ of its occupied cells contains at least $b_0(\alpha)m^3$ ordered boxes with equal antidiagonal letters, including trivial ones, where $b_0(\alpha)>0$ is uniform in the sequence. Use parts of size $mn$. Over a cell $(a,c)$ of letter $x$ use a twisted table as in §1 on internal rows and columns. Take **any partial Latin table** of triples supported on these blocks, with an edge in this block having actual symbol $(x,h)$. Identify $h$ with a member of $F^\times$ separately at each $x$, by an arbitrary bijection shared over that $x$.

Here are two sufficient rules.

1. In each block the natural twisted letter $s$ is relabelled by a partial injection to $h$. For every two blocks of the same $x$, the relation between their natural letters at common $h$ lies on a curve of degree at most $D_0$ as in §1, uniformly up to $o(n)$ exceptions. It suffices to check this on the pairs used by all but $o(m^3)$ quotient boxes.
2. In each block each actual edge satisfies $P_{ac}(s,h)=0$ for some nonzero bivariate polynomial fixed in that block of degree at most $D_0$. Different cells of the same natural letter may make different choices.

For either rule and each $\kappa>0$, any set of at least $\kappa(mn)^2$ actual cells has $\Omega_{\kappa,b_0,p,\mathrm{menu},D_0}((mn)^3)$ nontrivial ordered boxes, as $mn\to\infty$. This counts four distinct triples on at most seven vertices. The denominator is the full side length cubed, including for partial tables.

To reduce the second rule to the first, discard vertical and horizontal components in each block. This loses $O(D_0 n)$ cells per block by the natural and actual Latin conditions. The remaining relation on $(s,h)$ has degrees at most $D_0$ on both sides. Colour its pairs greedily with at most $2D_0-1$ colours by matchings. In each block keep a colour maximizing the retained marked mass. For a common output the two remaining polynomial equations have a nonzero resultant in $h$ of bounded degree in the two natural letters. Indeed a shared root over two independent letters would be algebraic over each individual letter and hence constant, contrary to removal of horizontal components. The same argument applies after discarding all the removed factors over an algebraic closure, taking the product of those retained so it is defined over $F$ up to scalar. This proves the reduction for $n\to\infty$.

For the first rule, extend each injection arbitrarily to a permutation for the sole purpose of modelling its marked antidiagonal edges. Each completed block satisfies the one-edge quasirandomness (Q) of [extension counting §1](extension-counting.md), by [its one-cell argument](extension-counting.md) and [fixed exponents §3](fixed-exponents.md), invariant under these renamings. In §§2–4 of the extension proof take the original marks zero on all unused cells. The first replacement keeps both antidiagonal inputs supported on these marks. Thus their common actual $h$ restricts the summation exactly to a partial matching as in (1). The arbitrary completions at other letters play no role in this estimate. Hypothesis 3 there is needed only for these supported tests, so (1) suffices. The antidiagonal modelling then uses (Q) on each completed block. The independent sampling of a row, column and letter at each quotient vertex uses only the marked quotient bound. In a partial quotient only boxes with all four positions occupied enter the proof. A bounded $m$ is covered by the original single-table result applied to a dense block. These arguments first give the theorem for $n\to\infty$.

For bounded $n$ and $m\to\infty$ fix one internal row, column and actual symbol shared by at least $(\kappa/n)m^2$ marked quotient positions by averaging over the $n^3$ possibilities. Any nontrivial quotient box on them lifts. This also handles the second rule for bounded $n$ without any loss from discarded components. Taking the bounded range up to the fixed threshold of the large-$n$ argument gives the stated uniform conclusion.

## 5. Scope

For example the output permutations may be unrelated Möbius transformations wherever defined with bounded repairs, different bounded-degree permutation polynomials, or permutations selected point by point from a bounded list of bounded-degree rational functions. In rule 1 it is only the **relative** permutation that needs a curve. Coordinate Frobenius powers can also be chosen arbitrarily before checking that rule, one per block, by first renaming both internal inputs and conjugating its coefficient.

The argument covers arbitrary growth rates of $m,n$ and adversarial marked subsets. The quotient bound is an input. An arbitrary permutation graph can require unbounded algebraic degree and is not covered by the curve argument. No estimate for a general partial Latin square follows without further work.
