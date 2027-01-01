# Which common-label tests require a bounded density?

[PROOF, provisional hand proof.] This characterizes the minimal comparison of [projection mass §1](projection-mass.md), using [crossed tensors §2](crossed-tensors.md). For the test family below the cap can be kept **exactly** at the limiting one-box upper constant. This is different from [crossing substitution §1](../crossing-substitution.md) which also allows parallel factors. All comparisons are in a fixed orientation unless indicated otherwise.

## 1. Equivalent tests

Fix $0<C<\infty$ and a sequence of partial Latin tables $T$ of order $N\to\infty$. Write $\nu=N1_T$. Use independent uniform measures and (1) of crossed tensors, with the pivot $s$ shared across slots. The following are equivalent.

1. The sequence has (H) and
$$
     \sup_{I,J,K}\Big(\mathbb E(\nu-C)1_{I\times J\times K}\Big)_+
                            \longrightarrow0.                      \tag{1}
$$
This is the additive version of the upper condition in [structure randomness §6.2](../structure-randomness.md).
2. For every $0\le w\le\nu$ one can choose $0\le K_w\le C$ giving the one-slot unary and two-slot repeated-cross comparisons of projection mass with uniform $o(1)$ error. One may even restrict this hypothesis to actual subtable weights $N1_A$, $A\subseteq T$.
3. For each fixed finite palette and each splitting of $\nu$ into colour densities there is a simultaneous splitting of a kernel bounded by $C$ matching the unary tests and any fixed number of the following slots with uniform $o(1)$ error. Each arm may independently read any of the colours. One may also take choices $K_w$ for all individual subdensities and use different ones in the same test. The tests have arbitrary unit-bounded unary factors, and arbitrary real unit-bounded **crosses** $F_{ij}(x_i,y_j)$ for $i\ne j$ between arms with common $s$.
$$
          \mathbb E h(s)\prod_i
                 w_i(x_i,y_i,s)u_i(x_i)v_i(y_i)
                       \prod_{i\ne j}F_{ij}(x_i,y_j).              \tag{2}
$$
The choices need not depend on the tests, orientations with (H), or number of slots. Convergence is asserted for each fixed number of slots. Splittings here preserve the chosen total for that splitting. There is no consistency requirement across unrelated splittings of the same table.

In particular the sixth-power comparison in [crossing substitution §4](../crossing-substitution.md) holds with this $C$ under just 1. For a finite number of orientations one can use the same kernels at every orientation satisfying (H). Only the upper condition (1) is orientation independent.

## 2. Necessity and a linear estimate for a single small cross

The implication 3 to 2 is immediate. Suppose 2 holds on subtables, and let $\epsilon$ bound the two errors at this order. The one-slot comparison on $\nu$ gives (1). For $|f|\le1$ compare the repeated-cross integral with both crosses $f$ using
$$
     D(w,w;f,f)=2D(w,w;f_+,f_+)+2D(w,w;f_-,f_-)
                                      -D(w,w;|f|,|f|).
$$
Hence on every such subtable
$$
           |D(w,w;f,f)|\le C^2 c(f)+5\epsilon .                     \tag{3}
$$
For the dense term fix $s,u,y$ and apply the cut bound on $x,v$. Write $R=C^2c(f)+5\epsilon$.

On the set of occupied arms consider the symmetric bilinear form with kernel $f(x,v)f(u,y)$ and common pivot. For disjoint subsets the mixed indicator pairing is at most $3R/2$ in absolute value by expanding the diagonal form on their union. For arbitrary indicators split off the intersection, giving at most $R+3(3R/2)$. Decomposing signed functions into positive and negative parts and using layer cake now bounds arbitrary signed arm pairings by $22R$. The fixed-pivot cut witnesses from crossed tensors §2 can be chosen independently at each pivot. Thus
$$
                 \mathbb E_s b_4(f f_s)\le22R,
$$
which implies (H) by the one-step criterion.

In fact for arbitrary different crosses $f,g$ and arbitrary signed arms one has
$$
    |D(a,b;f,g)|\le 16 C^2 c(f)+O(\epsilon+N^{-1})                 \tag{4}
$$
with an absolute error constant. Here is a separate proof. Split the rows randomly into two sets $I,J$ by fair independent coins. Use the first arm only on $I$ and the second only on $J$. First take indicator submarks. Combine the two disjoint restricted submarks into a single submark $w$. Use the two nonnegative crosses $p=1_I(x)f_0(x,v)$, $q=1_J(u)g_0(u,y)$ with $0\le f_0,g_0\le1$. Their sum as functions on the same board is at most one. By subtracting the two squares from the square of the sum and dividing by two, the comparison error for the mixed pairing of $p,q$ at $w,w$ is at most $3\epsilon/2$. By signed expansion this is at most $6\epsilon$ for the original $f,g$. The same kernel $K_w$ occurs in all these comparisons. In its pairing fix the other variables to get the upper bound $C^2 c(f)$, since row restrictions do not increase the cut norm. Average the split, multiply by four for distinct rows and pay at most $1/N$ for equal rows by the Latin property. Finally allow signed arms by four nonnegative layer-cake tests. This gives (4), with error $96\epsilon+4/N$.

## 3. Sufficiency with the same cap

Let $r_N$ denote the supremum in (1). For each tolerance and each splitting into a fixed number $q$ of parts, take a common bounded product partition on which the arm densities are all approximated by their box averages in trilinear cut distance $d_3$ (the supremum against three real unit-bounded unary factors). Here is a direct construction. For a partition with $m$ boxes, the sum $S$ of the box averages of the colours satisfies $\mathbb E (S-C)_+\le m r_N$. Scale down the averages together to total at most $C$. The total $L^1$ cost is at most $m r_N$.

For a size bound independent of $N$, track the sum of the energies $\mathbb E\phi(S_i)$ of the **unclipped** colour averages, where $\phi(t)=t^2$ up to $2C$ and is continued linearly with slope $4C$ thereafter. This sum is at most $4C$. When one $d_3$ error exceeds $\xi$, split by a witnessing triple of signs. For its old and new averages $s,s'$, the mean of $|s'-s|$ is greater than $\xi$. Discard all parents with $s>3C/2$. Their total contribution to the mean of $|s'-s|$ is at most $6m r_N$ by nonnegativity, the conditional mean and $s\le 3(s-C)$ there. For $s\le3C/2$ the remainder is at least
$$
           \min\big(|s'-s|^2,(C/2)|s'-s|\big).
$$
Indeed when $s'>2C$ and $t=2C-s$, it is $2t(s'-s)-t^2\ge t(s'-s)$. For $6m r_N\le\xi/2$ the increment is at least $\min(\xi^2/16,C\xi/8)$ by separating changes of size at most $C/2$ and the larger ones. This gives a fixed bound on the number of splits. Each multiplies the number of boxes by at most eight, so by (1) the small-error requirements and the final clipping cost hold at all required stages. Take accuracies decreasing sufficiently slowly. This constructs the simultaneous bounded models. Use the split $w,\nu-w$ for each individual choice.

To transfer (2), first approximate every cross by fixed bounded rectangle steps to cut accuracy $t$. The error is uniformly small as $t\downarrow0$ on the actual side. To see it for one replaced factor, condition on $s$ and the endpoints in all slots except its two incident slots. The other incident factors give separate masks on the two arms and at most one opposite cross. At fixed $s$ the other slots have total absolute mass at most one. Thus the average error is bounded by the mean over $s$ of the supremum of the conditional two-arm absolute pairing. This is a legal (C) bound since the two maximizing arm masks may be chosen separately for every $s$, absorbing the sign in one mask, while the two cross functions are independent of $s$. All other factors have been frozen. If needed, divide a cross difference by two first. On the bounded side the cost is at most $\max(1,C)^h t$ per cross at $h$ slots, by fixing all but the two tested variables.

At fixed $t$, expand the boundedly many step rectangles. In each term each arm is tested on its two separate endpoints, and the remaining slot integrals give a bounded unary test on $s$. Thus the $d_3$ errors vanish uniformly by telescoping. Send $t$ to zero. This proves 3. The kernels in the argument come from the orientation-independent one-slot test alone.

## 4. Arbitrary substitution under compatible inner pairs

Suppose the base satisfies 1 at cap $C$ and the inner menu has uniform mixed (C) and uniform (1) at cap $D$. Then for arbitrary substitutions as in crossed tensors §5, condition 1 and hence all three conditions hold at cap $CD$. Indeed (H) follows there. For a product box take the three fibre fractions $i(x),j(y),k(s)$ on the outer coordinates. Apply the inner upper bound at each outer edge to bound the box mass by $D\mathbb E\nu_M i j k+o(1)$. Now apply the outer bound by layer cake. This argument also allows (9) in crossed tensors when the self estimates are uniform.

For fixed cap one can additionally deduce (H) here from comparison on (2) with four slots. Every factor of the four-corner product before and after the move links a row and a column in distinct slots when the four slots are the two starting rows with their matched columns and the two starting columns with their matched rows. The simpler derivation in §2 already suffices for the qualitative condition.

## 5. The coded examples and parallel factors

Use [crossing coded §§1–3](../crossing-coded.md). After the tag-dependent relabelling, the fine table is a partial Latin restriction with $q$ tags per vertex over the product group table. It has (H) by the bounded-tag argument there. The inner product group table has trilinear discrepancy $o(1)$ from independent uniform triples by the convolution estimate in §4 there. Here the product includes the base group, which also has minimum nontrivial representation dimension tending to infinity. Therefore (1) holds at least with $C=q$ for **any** choices of incidence codes. Indeed drop the restriction, fix three tags and allow the entire underlying product table on each such choice. The fine density normalization charges $1/q^2$ per tag triple. Summation gives the claimed factor $q$.

In the random examples one can choose the codes with the following optimal caps for $j=1,2,3$ selected incidences respectively,
$$
                           1,\qquad 1/q,\qquad 1/q^2 .             \tag{5}
$$
In fact after relabelling the entire fine table measure has $d_3$ discrepancy $o(1)$ from these densities on the following tag events, and zero outside. For $j=1$ the two unselected tags agree, for $j=2$ the unselected tag is 1, for $j=3$ there is no restriction on the tags. For each fixed tag triple allowed this way the prescribed colours agree with it on a random set of base entries of mean fraction $q^{-j}$. With high probability its discrepancy from this fraction times the base table is $o(1)$ on all products of three base unary tests simultaneously. Use independent bounded summands per base entry and a union bound over the $2^{3b_0}$ sign triples at base order $b_0$, and the fixed number of tags. This event coexists with the assignment bound of crossing coded (2).

To apply this fact to arbitrary fine unary tests, first average on the inner group product above each fixed base entry, paying $o(1)$ by its trilinear discrepancy uniformly in the chosen three sections. What remains is a product of the three base unary averages. Apply the code discrepancy and then the base group estimate. The normalization is $q^{-2}q^{-j}$ for the tested tag triple against independent group points, which is exactly a density $q^{1-j}$ relative to the independent tag mass $q^{-3}$. Testing just that tag triple shows no smaller cap is possible. Thus the minimal comparison of projection mass holds, even at the sharp cap, despite the failures of whole-image descent in crossing coded. For the sixth-power estimate at $C<1$ retain $C^{-2}$ in the mean error before dropping it, or use the qualitative limit.

In contrast the unrestricted two-slot property of [crossing substitution §1](../crossing-substitution.md) **fails** for all the positive-density coded refinements over these growing groups. At the label pivot of a multiplication table write $xy=uv=s$ in the underlying group after relabelling and inversion of the label. Then
$$
                          u^{-1}x=v y^{-1} .
$$
Use a sign function $\epsilon$ on the group to test the parallel pairs $(u,x)$ and $(v,y)$ by these two arguments. Their product is identically one on the actual two arms, of mass at least the squared fine density by Jensen. The first sign matrix can be made cut-small by the random-sign argument of crossed tensors §6, unchanged by replicating tags and permuting vertices. For any proposed bounded kernel the integral tends to zero by fixing the two column inputs and the label, leaving a separate factor on each row input. Thus no fixed comparison cap works for this larger test family. Cyclically permuting $xyz=1$ gives the same obstruction in the other orientations. The slot distinction matters even with no tags and a group satisfying trilinear discrepancy from independent uniforms.

## 6. What remains under (H) alone for zero targets

Let $T$ satisfy (H) at the designated pivot, without (1). Use arbitrary maps to a target with $Q_Z^\circ(M)=0$, as in projection mass. For every fixed $\alpha>0$ the entries of $T$ mapping to $M$ have all but $\alpha N^2$ of their mass on triples with **all three names heavy**, at some fixed positive threshold depending only on the sequence and $\alpha$. Indeed the portion with row atom at most $\tau$ has normalized count including repetitions at most $\tau$ by the repetition argument of projection mass §3. Apply positive-density supersaturation under (H), as in [compact profiles §6](../compact-profiles.md), to force its mass below $\alpha/3$ at some fixed $\tau>0$. Likewise for columns. Among the remaining names there are at most $\tau^{-2}$ possible target labels since each pair fixes its label. Labels of atom at most $\alpha\tau^2/4$ among these cost at most $\alpha/4$ in the fine denominator. This proves the assertion and the single diffuse label conclusion under (H) alone. It does not give domination by a fixed density times product.

In particular for any two partial Latin sequences on the same vertex sets with (H) and vanishing $d_3$ distance, the two projected measures have vanishing unhalved $\ell^1$ distance on **any** common zero-count target. Apply the preceding tail bound separately. The remaining bounded list of heavy triples consists of product boxes of the three maps, so $d_3$ controls the full sum there. The quantitative rate in projection mass uses stronger comparisons.

**Checks.** See [crossed tensors §8](crossed-tensors.md) for the finite algebra tests. One can omit the balanced sign input to the necessity direction by using (4) and the direct walk reduction there. The cap construction and the uniformities in §§3–5 are hand arguments.
