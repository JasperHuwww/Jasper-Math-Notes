# Primitive odd walks at a fixed rank

[PROOF mod partite removal, provisional hand proof] This is an existence formulation for each of the two remaining universal sufficient tests of [coset cycles §1](coset-cycles.md). It adapts [primitive squares](primitive-squares.md) to the signed equation. It uses ordinary simplex removal on finite abelian groups. The two existence problems are open here.

## 1. Test

Fix one of the bases $D_8,C_3$ at $p=2,3$ as in [four primes §4](four-primes.md). Use the same $T(m,l)$ as in [primitive squares](primitive-squares.md). Recall that it is the joint image on $m$ generators from evaluations into $(C_{p^l})^d\rtimes P$, with $d=4,3$ and $P=D_8,C_3$ respectively. The quotient $\pi:T(m,l)\to\mathbb F_p^m$ reads the exponent vector modulo $p$. A step $g$ is primitive if $\pi g\ne0$.

For a marked set $E\subseteq T(m,l)^2$ and $q:E\to C$ for a compact metric space $C$, use the walks and change costs of [odd walks §4](odd-walks.md). Explicitly choose $D_0=(x_0,y_0)$ and primitive steps $g_1,\ldots,g_j$. Put
$$
 \begin{split}
 x_i=x_{i-1}g_i,\quad y_i=y_{i-1}g_i^{-1},\quad D_i=(x_i,y_i),\\
 A_i=(x_{i-1},y_i),\qquad B_i=(x_i,y_{i-1}).
 \end{split}
$$
Require $D_0,D_j,A_i,B_i$ all marked. The cost is the distance from the repeated $q(D_0)$ to $(q(A_1),q(B_1))$, then the distances from $(q(B_i),q(A_i))$ to $(q(A_{i+1}),q(B_{i+1}))$, and finally from $(q(B_j),q(A_j))$ to the repeated $q(D_j)$. Use the sum metric on pairs throughout. All that matters is the list of $2j+2$ marked cells.

The following are equivalent.

1. The diagonal sequence $T(r,r)$ has (L).
2. For every $C,\delta,\rho$ as above with $\delta,\rho>0$, there exist finite $m,J$ such that at **every precision** $l$, every $E$ of density at least $\delta$ and every $q$ have a walk of odd length $j\le J$ of cost less than $\rho$, with each step primitive.

No exceptional moves are allowed in item 2. At fixed $m,J$ and tolerance, the observations can be rounded to a finite net, with arbitrarily small extra cost. A stronger, unweighted sufficient condition is to have a bound on $J$ independent of the density in the one-point-space version, allowing $m$ to depend on density. Indeed choose a single small bin of readings and apply this condition inside it. The length-one case is the primitive-square problem.

## 2. A removal fact for affine systems

Let $H$ and $A_i$ be finite abelian groups and $f_i:H\to A_i$ surjective affine maps for $1\le i\le s$, with $s\ge3$ fixed. If
$$
             \Pr_{x\in H}[ f_i(x)\in E_i\ \forall i]=o(1),
$$
one may delete $o(|A_i|)$ values from each $E_i$ to eliminate all solutions. The assertion is uniform in the groups and affine maps.

Take $K_i$ the kernels of the linear parts and $L=\sum_i K_i$. First condition on a coset of $L$, with origin $h$. On this coset sample $x=h+\sum_i t_i$ with $t_i\in K_i$ independent uniform. Each test omits $t_i$. Use the partite simplex removal lemma [Tao, Corollary 1.14](https://arxiv.org/pdf/math/0503572v2#page=6) on these $s$ parts. In a sequence of cosets with vanishing solution probability we can delete a vanishing fraction of each face type to eliminate every simplex. For bounded part sizes one can equally repeat vertices to have equal large part sizes, by common multiples. Projection of the deletion from repeated copies uses the same fibre counting below.

For each $i$ remove a test value when at least a $1/s$ fraction of the faces giving it were deleted. Conditional on $x$ the face opposite $i$ is uniform among the faces giving $f_i(x)$. Indeed for every such face the omitted parameter is uniquely determined by $x$ and belongs to $K_i$ by equality of the readings. With repeated vertices each such completion has the same number of copies. A surviving solution would therefore retain a whole simplex by the union bound. Costs are negligible in each individual image $f_i(h+L)$ since the values there are equiprobable.

Distinct cosets of $L$ have disjoint images for each $i$, because $K_i\le L$. All the images for a fixed $i$ have the same size. By Markov one may discard an exceptional vanishing fraction of cosets, applying the uniform conclusion above on the others, with their conditional probabilities tending uniformly to zero. This proves the assertion. The argument does not invoke a removal lemma for a prescribed integer coefficient matrix.

## 3. Cleaning walks on the model

At fixed $m$ the group $T=T(m,l)$ has an abelian normal subgroup $N$ of index bounded independently of $l$. Take the kernel of all permutation coordinates simultaneously. There are at most $|P|^m$ permutation assignments relevant to a word, and the kernels of the projections onto these permutation images intersect in a subgroup of a product of the abelian bases. The map $\pi$ factors through the permutation image since one can test each generator separately in a cyclic permutation subgroup of order $p$.

Fix an odd $j$. For a uniform start and $j$ independent uniform steps use the above $2j+2$ readings. Impose separate subsets on them and require each step primitive. If the probability tends to zero, delete a vanishing fraction of board entries to destroy all such walks with these tests. Indeed partition the starts and steps by their images modulo $N$, discarding the nonprimitive types. At a fixed remaining type the $j+2$ free inputs are independent uniform on their specified cosets. Every word with multiplication and inverses has affine dependence on those $N$-coordinates, since conjugation is determined by the cosets and $N$ is abelian. Each reading is onto its specified coset pair by varying the two starts alone. Apply §2 to $N^{j+2}$ with targets $N^2$, using origins in each coset. The number of types is bounded. Delete the union of the bad test entries, even if a single set was used in all roles.

This remains valid for any bounded list of patterns of marked colours on these positions, by another union. In particular at fixed $J$ a net on $C$ of mesh $\epsilon$ allows cleaning of all patterns of cost below any fixed threshold in the rounded metric. The cost error in either direction is at most $4(J+1)\epsilon$.

## 4. Proof of the equivalence

Property (L) descends along quotients by pullback. Every $T(m,l)$ is a quotient of some diagonal model by the inclusion of the monomial models and the redundant generators. Thus item 1 gives the deletion criterion of [odd walks §4](odd-walks.md) uniformly on all models. Choose $m$ so large that $p^{-m}$ is below its suppression allowance and suppress all moves with $\pi g=0$. Reversal preserves this condition. The cost is at most $p^{-m}$ by the full denominator, proving item 2.

Conversely, if item 1 fails, [odd walks §4](odd-walks.md) gives fixed $C,\delta,\rho$, a sequence of diagonal models $T(r,r)$, marks of density at least $\delta$ with readings, and suppressed moves of mass $o(1)$ after which no odd walk of cost below $\rho$ and length at most $J_r\to\infty$ remains. The orders must grow because the trivial-step loops would otherwise suffice. Apply item 2 at $\delta/2,\rho/2$, getting fixed $m,J$. Take a fixed net of mesh $\epsilon$ with $4(J+1)\epsilon<\rho/8$.

Pull back by a random homomorphism $\phi:T(m,r)\to T(r,r)$ sending the generators to independent uniform elements, and independent uniform left translations of the two starts. The map on cells is
$$
                      (x,y)\mapsto(X\phi(x),Y\phi(y)).
$$
Each fixed primitive step maps to an exactly uniform element by the generator-change proof of [primitive squares §2](primitive-squares.md). For each fixed path the two left translations make the starts of **each individual move** independent uniform conditional on the homomorphism. It follows that a fixed path of length at most $J$ with primitive steps uses a suppressed move with probability $o(1)$. The estimate applies without conditioning on the pulled-back marks.

Round the pulled-back readings to the net. Any primitive odd walk in the pullback of length at most $J$ with all its required marks and rounded cost below $3\rho/4$ would give a walk of cost below $\rho$ in the target. For large $r$ it must therefore use a suppressed move. Averaging over uniform paths on the small-rank model shows that the expected probability of each such rounded marked pattern is $o(1)$. By Markov there is a pullback on which all these probabilities tend to zero and the mark density is at least $3\delta/4$, since its expected density is at least $\delta$ and density is bounded by one.

Clean these finitely many patterns by §3. What remains has density at least $\delta/2$ and has no walk as required in item 2 with the original pulled-back readings. Indeed a walk of cost below $\rho/2$ would have rounded cost below $3\rho/4$. This contradiction finishes the proof. Only the existence of an odd walk in the model was needed. No uniformity of a whole word list under random substitutions was assumed.

## 5. Checks and small examples

[DATA] [Checker](code/check_codex_odd_walks.py) tested the double cover and the finite sign minimum of [odd walks §§1–2](odd-walks.md) on 455 nonempty move graphs after excluding trivial steps on the cyclic boards of orders two and three. There were 1820 further tests with binary readings and the lifted metric. These boards had no example with shortest odd return longer than one. An initial assertion expecting such a case there failed. The checker now also includes this explicit example in the cyclic group of order seven:
$$
 E=\{(0,0),(3,-3)\}\cup
           \{(i,-i-1),(i+1,-i):0\le i<3\}.
$$
With loops excluded, there is no one-step return but the three moves through $(i,-i)$ give an odd return. This distinguishes the finite tests even in an abelian group. It says nothing about a separation of the asymptotic properties.

There were also 28240 incidences in the conditional completion tests of §2 on groups of exponents two, three and four, and 141480 checks of affine slots on noncommutative paths of lengths one, three and five in the Heisenberg group over the field of three elements. These tests do not prove the uniform comparison.
