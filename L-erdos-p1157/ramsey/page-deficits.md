# Common deficits on the endpoints of almost every key

[PROOF, provisional, conditional on the weighted obstruction] We take a contrapositive of [weighted codegree](weighted-codegree.md) allowing arbitrary bounded changes of the page distribution before choosing the two shifts. The conclusions are hereditary over positive fractions of the actual pages. This gives a test for a failure of short three-owner certificates. It is not a test for a failure of BES.

## 1. Three versions

Use a partial Latin table $T$ on three $n$-sets with ordinary cube statistic $K=o(n)$. Let $U^W_l$ count distinct originally missing triples having all three owners and word cost at most $l$. Define $U^B_l$ using binary cost. On each axis consider one of these menus of pages, with its corresponding hypothesis:
 
| allowed pages | size $a$ | hypothesis |
|---|---:|---|
| rectangle | 4 | $U^W_{17}=o(n^3/K)$ |
| tip | 3 | $U^B_{13}=o(n^3/K)$ |
| both | 4 or 3 | $U^B_{17}=o(n^3/K)$ |

The pages and endpoint are as in [adjacent holes §6](adjacent-holes.md). For each key $D$ write $H_x(D)$ for the number of these pages with endpoint $x$. There are at most $n^{a-1}$ keys and at most $n$ pages per key. Write $F,G$ for the two shadows with row axis $X$ and set $d_*=.367$. For a probability distribution $\sigma$ on endpoints define
$$
 \Phi_X(\sigma)=
 \mathbb E_y (d_*-\sigma F(\cdot,y))_+
   +\mathbb E_z(d_*-\sigma G(\cdot,z))_+ .
$$
The individual averages use uniform ambient vertices.

**Claim.** On every subsequence there is a further subsequence and a fixed pair of axes with this property. For every fixed $0<\eta<1$, for all large indices and on both axes, each allowed page type has at most $\eta n^{a-1}$ exceptional keys. At all remaining keys, every probability distribution on the individual pages of that key with atoms at most $1/(\eta n)$ induces an endpoint law with
$$
                     \Phi_X(\sigma)\ge c_\eta>0 .                  \tag{1}
$$
This includes arbitrary sublists of size at least $\eta n$, even when many pages have the same endpoint. At a smaller key the condition is empty. The constant may depend on the sequence and subsequence. In the last version both page types work on the same pair of axes. We do not assert that exceptional sets for different types or error thresholds are identical.

## 2. Selecting axes before the masks

For each axis and page type and each integer $j\ge2$ record the infimum of $s\in[0,2]$ for which at least $n^{a-1}/j$ keys admit a distribution with atoms at most $j/n$ and $\Phi_X\le s$. Record 2 if none do. Take a subsequence giving limits for these countably many statistics. If two distinct axes have zero limiting statistic for some choices, even with different types or $j$, take a uniform one of the qualifying keys on each axis and its selected distribution of pages. Choose two pages independently given each key.

Each specified page now has mass $O_j(n^{-a})$, and each page pair has mass $O_j(n^{-a-1})$. A given endpoint has mass $O_j(1/n)$ by the single-page count. The four shortfalls of [adjacent holes §5](adjacent-holes.md) tend to zero at the new threshold. The proof there needs only the indicated upper bounds on single marginals in replacing one draw by an independent ambient vertex. Thus at least one of the three tests has mass bounded below, allowing the test to depend on the index.

For completeness trim endpoint pairs with $J_{xs}>L K n^{a-1}$ where $J=HH^\top$ and $H$ here denotes the endpoint-by-key matrix for this page type. Their probability is at most
$$
 \frac{O_j(1)}{n^{a+1}}\frac{\|J\|_F^2}{LK n^{a-1}}=O_j(1/L)
$$
by the two endpoint bounds in adjacent holes §6. On the remainder the pair mass is $O_{j,L}(K/n^2)$. In the single change the other base letter is integrated with point masses $O_j(1/n)$. In a double change fix the two shifted letters and the base output. The original two letters lie on an actual matching. Bound the first endpoint pair by its cap and sum the second pair over that matching, paying at most the second single marginal. Thus each target has mass $O(K/n^3)$ even with different types. The actual targets cost $O(K/n)=o(1)$. Choose $L$ large according to the margin. Two pages at one key give a comparison at cost at most $2a$ in the relevant problem. A rectangle word proof also abelianizes modulo two. For this upper bound, cancellations or repeated slot labels can only help. We obtain $\gg n^3/K$ distinct missing three-owner targets within the applicable length, contradicting §1.

Thus at most one axis has any zero limiting statistic. Choose the other two. For a given $\eta$ take $1/j<\eta$ and a common positive number below the finitely many corresponding limits on those axes. This gives (1).

## 3. A pair of sets works simultaneously at each key

For every nonexceptional key there exist sets $A_D\subset Y$ and $B_D\subset Z$ such that all but fewer than $\eta n$ pages at this key have endpoints $x$ satisfying
$$
   |N_F(x)\cap A_D|+|N_G(x)\cap B_D|
       \le d_*(|A_D|+|B_D|)-c_\eta n/2 .                         \tag{2}
$$
At a key below size $\eta n$ allow empty sets. Otherwise take the compact convex set of capped page distributions of §1. For a fixed distribution its shortfall is the maximum over two masks valued in $[0,1]$ of the mean score
$$
     n^{-1}\sum_y a_y(d_*-F(x,y))+n^{-1}\sum_z b_z(d_*-G(x,z)).
$$
The finite bilinear minimax step can be seen by taking the vector of mean scores against all binary mask pairs. Its compact convex range misses the open orthant of vectors with all coordinates below $c_\eta$. A separating normal pointing toward the range has nonnegative coordinates by unboundedness of that orthant. Normalize it to a probability vector. Its mean masks give score at least $c_\eta$ for every capped distribution.

Round the masks independently with probabilities their respective entries. For each endpoint the centered error on the unnormalized score has fourth moment $O(n^2)$ by expanding and keeping terms with no singleton index. A union bound over $n$ endpoints shows some rounding loses at most $c_\eta n/4$ at every endpoint for large $n$. If $\eta n$ or more pages violated (2), a uniform distribution on them would contradict this guarantee. This rounding is per key. A joint choice is possible because the masks at distinct keys are unrestricted.

If both shadows have vanishing cut discrepancy from a common density at least $d_*-o(1)$, the set of all $x$ satisfying (2) is $o(n)$ uniformly in the chosen masks. Sum (2) on this set and use the two cuts. The exceptional pages across the two kinds of loss in §1 and §3 number at most $2\eta n^a$ per type. The small sets of endpoints can vary with the key.

## 4. A common subspace for the same sets, uniform in subsequent page marks

Assume also $\liminf |T|/n^2\ge d_*$. Let $d_T=|T|/n^2$. For one of the two axes and one allowed type put
$$
     V=n^{-1/2}[F-d_T\mathbf1,\ G-d_T\mathbf1],\quad
     Q=VV^\top/n,\quad D_0=HH^\top/n^a,\quad
     R=\operatorname{tr}D_0^2\le K .
$$
Rows of $V$ are ordinary Euclidean vectors in $\mathbb R^{2n}$. The trace of $Q$ is at most 2. Also $D_0$ is positive semidefinite and substochastic by the row and key page counts.

Fix $\eta$. For a sufficiently small fixed $\theta>0$ depending on $\eta,c_\eta$, let $\Pi$ project onto the right singular vectors of $V$ with squared singular values divided by $n$ at least $\theta/(1+R)$. Its rank is at most $2(1+R)/\theta$. Write $V_0=V\Pi$, $V_1=V(I-\Pi)$, $Q_i=V_i V_i^\top/n$. The two parts of $Q$ sum to $Q$ and $\|Q_1\|_F^2\le2\theta/(1+R)$.

For all but at most another $\eta n^{a-1}$ keys, **every** capped distribution in §1 satisfies
$$
                        \|\sigma^\top V_1\|_2\le c_\eta/16.         \tag{3}
$$
In fact choose separately at every eligible key a maximizing distribution on pages. Multiply its mass per page by $\eta n$, collecting by endpoint to get a new matrix $H'$ with $0\le H'\le H$ entrywise, zero on keys too small to qualify. For $D'=H'H'^\top/n^a$ we have $\|D'\|_F\le\sqrt R$ by entrywise domination. Hence
$$
 \frac{\eta^2}{n^{a-1}}\sum_{\text{eligible }D}
       \|\sigma_D^\top V_1\|_2^2
      =\operatorname{tr} D'Q_1
      \le\sqrt{2\theta}.
$$
Choose $\sqrt{2\theta}<\eta^3(c_\eta/16)^2$. This works for choices depending on the entire input. No positive semidefinite order between $D'$ and $D_0$ is required.

At each remaining key use the same binary masks as in §3, concatenated and divided by $\sqrt n$ to give $u_D$ of norm at most $\sqrt2$. For any capped distribution the score after rounding was at least $3c_\eta/4$. Thus $-\sigma^\top V u_D\ge 3c_\eta/4-o(1)$ by the lower bound on $d_T$. By (3), $-\sigma^\top V_0 u_D\ge c_\eta/2$. Consequently all but fewer than $\eta n$ pages at this key satisfy
$$
                         -V_x\cdot(\Pi u_D)\ge c_\eta/3.          \tag{4}
$$
In particular (2) and (4) hold simultaneously off at most $4\eta n^a$ pages in total. The subspace is common to all these keys. In a joint menu one can use the larger of the two values of $R$ to take the same projection across the two types on an axis.

For any fixed $\beta>0$ and any mark of at least $\beta n^a$ pages, choose $\eta<\beta/4$ before choosing the projection. Let $H'$ now be the matrix of the mark. On nonexceptional keys of size at least $\eta n$ in the mark, use the uniform distribution on the marked pages in (1). The centered mean has norm at least $c_\eta/2$ by Cauchy with the maximizing masks and the lower bound on $d_T$. By (3) the projected mean has norm at least $c_\eta/3$. These keys support at least $(\beta-3\eta)n^a$ pages. Squaring the column masses and using Cauchy over at most $n^{a-1}$ keys gives
$$
      \operatorname{tr}(D'Q_0)\ge (c_\eta/3)^2(\beta-3\eta)^2,
      \qquad D'=H'H'^\top/n^a.                                    \tag{5}
$$
As $D'$ is a positive semidefinite contraction, $\operatorname{tr}Q_0$ must be bounded below whenever such a mark exists. In particular a sufficient spectral escape condition on an axis is that the sum of the top $\lceil C(1+R)\rceil$ eigenvalues of $Q$ tends to zero for every fixed $C$, provided the full page family has positive mass. If this condition holds on two distinct axes for types permitted by the same menu, the scarcity hypothesis of §1 is impossible even after passing to subsequences. The page mass condition holds at positive density by the rectangle or triangle count of adjacent holes §6, respectively.

When both centered shadow fourth moments vanish, $\|Q\|_F=o(1)$, so (5) forces the dimension of this common space to diverge. There is no bounded-rank conclusion or converse from high spectral mass alone.

[DATA] [check_page_deficits.py](check_page_deficits.py) enumerates 147,864 vertices of the finite capped probability polytopes on the two page types over 544 tables, at cap $1/\lceil n/2\rceil$. It maximizes projected squared norm per key and checks 2,176 resulting marked trace identities and Frobenius bounds using integer numerators. The two complementary feature projections in this test are fixed explicitly. These tests check the arbitrary-mark calculation, not the spectral cutoff or the minimax implication.
