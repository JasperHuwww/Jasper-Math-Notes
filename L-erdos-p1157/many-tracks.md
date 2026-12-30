# Simultaneous mixing at every fixed number of coordinates

[PROOF, provisional] This extends [fixed exponents](fixed-exponents.md) using [path differentials](path-differentials.md). In particular we need four rows and four columns in [separated weights](separated-weights.md). The length of the returning word can be chosen **after** the number of tracks.

## 1. Statement

Use $F=\mathbb F_q$, $q=p^k\to\infty$, fixed $P=p^i<Q=p^j$, $i\ge1$, and admissible $c$ as in fixed exponents. Put $D=Q/P-1$, $\Gamma=\mu_D(F)$ and $m=q-1$. The row and column sets are separate copies of $F^\times$. For fixed $a,b\ge0$, $t=a+b\ge1$, let
$$
     \tau_s(x_1,\ldots,x_a,y_1,\ldots,y_b)
         =(H_s x_1,\ldots,H_s x_a,H_s^{-1}y_1,\ldots,H_s^{-1}y_b).
$$
The domain $\mathcal U_{a,b}$ requires that no two entries on the same side have quotient in $\Gamma$. The target has exchanged sides and the analogous exclusions. The Latin matching is equivariant for opposite deck shifts, so these moves are bijections. The two spaces have uniform probability and equal size. For $M=\mathbb E_s \tau_s^*$, where the star on a map denotes pullback, and any fixed $l\ge\max(5,t+1)$,
$$
             \operatorname{tr}((MM^*)^l)=1+O(q^{-1/2}),\qquad
             \|M-\Pi\|=O(q^{-1/(4l)}).                            \tag{1}
$$
Here $M^*$ is the operator adjoint and $\Pi$ averages the input to a constant. Constants may depend on $P,Q,l$. In particular the bounded-test discrepancy on **unrestricted** tuples is $o(1)$, since each exceptional proportion is $O_t(D/m)$. There is no assertion of a norm gap on unrestricted tuples with repeated coordinates.

## 2. Checking the length in the double-point inputs

We record the details affected by varying the length $2l$ of the cycle.

For odd characteristic [single fold](single-fold.md) works for $l\ge3$. At any $l\ge5$ on the critical list variety the two $l$-tuples have equal sums and products. Prescribing $l-1$ entries in each determines the last two by a linear equation and a ratio, uniquely on a dense open. If the ratio is one, equality of partial sums is also needed. Those two independent conditions with the one free final entry leave smaller dimension. This gives geometric irreducibility and algebraic independence for any selection of at most $l-1$ entries per side. All the valuation patterns of §3 there are unchanged for arbitrary finite cycles, since a proper subset of their edges forms a forest. The three-edge recovery argument still uses only adjacent entries.

For $p=2$ admissibility gives $P\ge4$. In [the characteristic-two note](single-fold-char2.md) take $l$-term lists in place of quintics. We spell out the dimension changes.
* The elementary coefficients of two monic degree-$l$ polynomials with equal first and last coefficients are otherwise free. Thus $E=e_2(w_+)+e_2(w_-)$ and $F_3=\sum_e w_e^3$ are generically nonzero by the same Newton identity. The quotient $f=F_3/E$ has degree one under scaling and is transcendental over any two entries by the disjoint-pair argument. The critical fibre length is two since the order-two obstruction is exactly $E$ and $P\ge4$.
* In the separable projective model the generic critical image is a divisor. The critical locus has dimension $2l-1$, its restricted differential rank $2l-2$. The annihilator is spanned by $(1/z_e),(w_e/z_e)$. The kernel arc with $T(t)=T(1+t)$ has second coefficients $z_e h_e$ with $\sum h_e=E$, $\sum w_e h_e=F_3$ by the two expansions there. Hence the reduced logarithmic conormal is still $[(1+w_e)(f+w_e)]$. Its ordinary and logarithmic versions both vary projectively and have no zero entry generically. The same boundary exclusion gives finiteness over the generic point of this image for both orientations.
* For two critical preimages take the compositum of their residue fields, each of inseparable degree at most two by the geometric length. The span of the $d\log\sigma_e$ there has rank at least $2l-3$. But for $r_e=(1+f)w_e/(f+w_e)$ each $(r_e+r'_e)d\log\sigma_e$ belongs to the same space of at most five forms of §3 there. Hence at least $2l-8\ge2$ entries match. As there, comparing the matched entries gives $f=f'$ and proportionality scalar one. The changed $w$ entries would have to be flipped to $1+f+w_e$. Scaling by a free parameter gives equal numbers of unflipped entries on the two sides with equal products. If there is a flip, the number unflipped per side is between $1$ and $l-1$, impossible by independence. This proves uniqueness in the same orientation and rules out the other orientation as in §3 there.
* The henselian rank-two argument uses finiteness, normality and generic separability, with no numerical use of the length. It gives the same single supported swap including all deck lifts. We have kept the possible inseparability of the critical residue fields throughout.

## 3. Sufficiently many projective sheets

The unrelated-pair argument of [twisted pairs §§1–3](twisted-pairs.md) works with $l$ adjacent row matrices. Its forest and all-proportional bounds use only $l\ge3$. The single supported swap concerns the geometric generic point of a particular branch divisor. There is no requirement that this be the only branch divisor. In fact the generic projective degree in either orientation is at least $Q^{l-2}$. Start at a noncritical four-cycle with nonzero letters. Such points exist by the torus parametrization, since two pairs of equal product need not have equal sums. At one $x$ vertex insert $l-2$ successive backtracks returning to that vertex, with a prescribed nonzero letter on each backtrack. Each intermediate $y$ has $Q$ distinct nonzero choices by separability. The projective points are distinct because the initial $x$ remains fixed, and each backtrack cancels in the critical equation. These are étale branches of the projective map and give the asserted generic lower bound by passing to the strict henselization, as in the pair argument. A cyclic rotation gives the other starting orientation.

Each supported swap now has conjugates carrying any given lift to any prescribed lift over another projective sheet, by transitivity on unrelated pairs. Thus in either orientation we can realize all permutations of projective blocks and all zero-sum deck translations independently of the other orientation, by twisted pairs §4. Since the number of tracks in each orientation is less than the projective degree, a spare block absorbs any imbalance. There is one orbit on the product of ordered tuples of unrelated lifts as in §1. The entry exclusions detect precisely the unrelatedness condition generically by the pair argument. The passage back from separable to original coordinates is purely inseparable and preserves the component count.

## 4. Counting

In the trace the moves follow the two orientations of a common cyclic word, one track per coordinate. Over the generic word there is one geometrically irreducible component of dimension $2l$ by §3. Every nondominant component has dimension at most $2l-1$ by [path differentials §4](path-differentials.md), since $l+t<2l$. The equations and open exclusions have bounded complexity for fixed $P,Q,l$. Thus the same uniform Lang–Weil input as in fixed exponents §2 gives $q^{2l}+O(q^{2l-1/2})$ rational returns. Divide by $m^{2l}$ to obtain the trace in (1). The constant singular value contributes one and all remaining powers are nonnegative. This proves (1).

In particular $a=b=4$ needs only length eighteen. The proof uses the earlier double-point and pair inputs at that length with the checks in §§2–3. It does not infer a higher tensor gap just from the two-cell spectrum.
