# A lower model for lifting positive density over Latin bases

[PROOF, provisional hand proof] Compare [extension counting §§1–4](extension-counting.md), [two row test](two-row-test.md) and [lifted base cap](lifted-base-cap.md). We keep a mixed counting assumption in the crossed slots. We remove the individual trilinear quasirandomness assumption and quantify precisely a remaining concentration alternative. This is a fixed positive-density result when the alternative is excluded.

## 1. Statement

Let $B$ be a partial Latin table on three sets of order $m$. At each occupied position $e=(i,j)$ put any partial Latin table $T_e$ on three internal fibres of order $b$, giving a table of order $n=mb\to\infty$. Empty positions give empty fibres. Suppose the base satisfies the positive-density hypothesis [lifted base cap (1)](lifted-base-cap.md) on its occupied positions with the full denominator.

An ordered base pair has matched positions $(i,l),(k,j)$ carrying the same base label $s$. For internal input indices $x,X,y,Y$ and common internal label $z$, denote the corresponding two matching indicators by
$$
      1_{\{T_{il}(x,Y)=z\}},\qquad 1_{\{T_{kj}(X,y)=z\}} .
$$
Denote by $\mathcal N(f,g,u,v)$ the sum over such pairs and indices of their product times
$$
            f_{ij}(x,y)\ g_{kj}(X,y)\ u_{il}(x,Y)\ v_{kl}(X,Y),
$$
divided by $n^3$. All tests are real, bounded by one and defined on the corresponding input pairs. Use zero outside occupied base positions. The tests at an occupied base position may include coordinates missing in that internal table. The two crossed positions are the first and fourth.

Assume one of the following estimates for a function tending to zero at zero, with uniform additive error tending to zero:
$$
        |\mathcal N(f,g,u,v)|\le \omega(\Delta(f))+o(1).
                                                                    \tag{1}
$$
This automatically includes the fourth slot by reversal.

* **Global tests.** $\Delta(f)=\sup|\mathbb E f_{ij}(x,y)a(i,x)d(j,y)w(i,j)|$ with independent uniform variables and three real unit-bounded factors.
* **Individual tests.** $\Delta(f)$ is the maximum normalized rectangular cut norm of $f_{ij}$ over all internal tables. In particular (1) follows from the individual mixed estimates of extension counting, allowing exceptions on $o(m^3)$ ordered base pairs. The distinction matters since a partition in one table need not agree with the partitions in its neighbours.

Let $F$ be any marked subfamily, also denoting its occupancy indicator. Suppose $\mathcal N(F,F,F,F)=o(1)$. For every fixed $\epsilon>0$ there is $k$ independent of the orders such that on all sufficiently late tables one can capture **all but $\epsilon n^2$ marked cells** in a union of boxes of normalized volume at most $\epsilon$. Boxes are taken separately in each $[b]^3$ above a base cell and use at most $k$ pieces on each of the three internal parts. In the global case the input partitions can be taken common over each base row and each base column respectively. The label partitions can depend on the base cell. Volume is measured in units $m^2 b^3$.

Consequently any fixed positive density forces cubic supersaturation under the uniform absolute continuity condition of [lifted base cap §1](lifted-base-cap.md) on the permitted boxes. It suffices that the marks have a subfamily of fixed positive density satisfying that condition. We also obtain a contrapositive test for (1) in §5. No assertion that (1) holds for arbitrary pairs of local tables is made.

## 2. A one-sided trilinear approximation

Let $h\ge0$ on a product of three finite probability spaces, with $\mathbb E h\le1$. Start with any finite partition on each part. For any $\delta>0$ refine them by at most $\lceil 2/\delta^2\rceil$ binary splits per part to obtain
$$
       A=\min\{1,\mathbb E(h\mid\text{product partition})\},
       \quad
       \mathbb E h\,u v w\ge \mathbb E A\,u v w-\delta            \tag{2}
$$
for all one-variable tests with values in $[0,1]$. There is **no** upper bound on $h$. In fact the same argument works in any number of parts.

For the proof use the convex function
$$
     \Phi(t)=t^2\ (0\le t\le1),\qquad \Phi(t)=2t-1\ (t\ge1).
$$
The mean of $\Phi$ of the conditional average is at most two. If the inequality fails, take an indicator witness by integration and split all three coordinates by its factors. Write $a,a'$ for the old and new averages. The gain equals
$$
   \mathbb E[\Phi(a')-\Phi(a)-2\min(1,a)(a'-a)]
            \ \ge\ \mathbb E(\min(1,a)-a')_+^2>\delta^2 .
$$
For $a\le1$ and $a'\le1$ the remainder is $(a'-a)^2$. For $a>1>a'$ it is $(1-a')^2$. The remaining cases follow by convexity. For the strict lower bound the new average integrates on the witness exactly as $h$ does. This proves (2). For any such model the cells of the partition with average greater than one have volume at most $\mathbb E A$, and the $h$ mass outside them is at most $\mathbb E A$. Refinement can only decrease the mean clipped density, by concavity of the clipping function.

## 3. From vanishing counts to small models

We first treat $m$ large. Fix $0<\epsilon<1$ and let $\tau=\epsilon/4$. For an accuracy $\sigma>0$ take partitions of the two inputs so their average $P$ of $F$ satisfies $\Delta(F-P)\le\sigma$, using $K=K(\sigma)$ parts per input in each internal table. For individual tests this is the usual separate energy increment in each cell. For global tests use the energy increment in [lifted base cap §2](lifted-base-cap.md), allowing a factor eight in the tolerance for signed tests. Define
$$
                    D=1_{\{P\ge\tau\}},\qquad G=F D.
$$
The discarded mass is at most $\tau n^2$. Restrict both matched ends to $G$. Then (1), applied twice before lowering $P$ to $\tau D$, gives
$$
     \mathcal N(F,F,F,F)
          \ge \tau^2 \mathcal N(D,G,G,D)-2\omega(\sigma)-o(1),    \tag{3}
$$
using a nondecreasing majorant. In the global case $\mathcal N(D,G,G,D)$ is precisely the count where all four positions pass $D$ and the matched ends belong to $F$.

For individual tests apply (2) to
$$
        h_{ij}(x,y,z)= b\,G_{ij}(x,y)1_{\{T_{ij}(x,y)=z\}},
$$
with independent uniform variables and the two starting partitions defining $D_{ij}$. Let the models be $A_{ij}$. They are supported on $D_{ij}$ and satisfy $0\le A_{ij}\le1$. Expand the two cross masks on each base pair as a sum of at most $K^4$ products of four separate internal input indicators. Replace the matched ends in each term by their models, obtaining a lower bound with total error at most $2K^4\delta$ in full units. Indeed after averaging over the two input variables of one end conditional on $z$, its factor is a test of $z$ of size at most one, since a matching has at most $b$ entries. This applies both to the true $h$ and the bounded model. Thus (2) suffices in the required direction. The resulting main term is
$$
 \frac1{m^3}\sum_{i,l,k,j:\, B(i,l)=B(k,j)}
     \mathbb E_{x,X,y,Y,z}
         D_{ij}(x,y)D_{kl}(X,Y) A_{il}(x,Y,z) A_{kj}(X,y,z),     \tag{4}
$$
where the sum uses defined equal labels. The five internal variables are independent uniform.

For global tests we can instead use models defined by clipping the actual average of $h_{ij}$ on the two starting pieces at each **individual** $z$. In (4) the mask expansion now uses the same pieces at the two ends of each base row or column. Conditional on $z$ each end integral on those pieces only decreases upon clipping, so there is no replacement error. To express the final exceptional boxes with boundedly many label parts, partition by all subsets of the tests of whether each piece pair had average above one. There are at most $2^{K^2}$ parts at that cell. This step does not require the numerical model itself to have finitely many distinct values independent of $b$.

## 4. Sampling and parameters

Let $\bar A$ be the mean of the models over a uniform base position and three independent uniform indices. If $\bar A\ge\tau$, sample an independent uniform index per base vertex in all three roles. Independently retain each occupied base cell with probability its model on the three sampled indices. As in [lifted base cap §3](lifted-base-cap.md), (4) is at least
$$
                       (\tau/2)c(\tau/2)-1/m .                    \tag{5}
$$
For distinct matched base positions, the probability of retaining all four is bounded by the displayed integrand since each model is supported on its own $D$ and the end labels agree. Repeated positions were discarded.

First take $m$ large enough to retain half the first term of (5). Choose $\sigma$ so small that $2\omega(\sigma)$ costs at most one quarter of this remaining lower bound times $\tau^2$. Then choose $\delta$ so that $2K^4\delta$ costs at most a quarter of that remaining lower bound. Thus along vanishing counts we have $\bar A<\tau$ eventually. Use the high-density boxes from §2 in each cell, or exactly the corresponding sets of individual labels in the global case. They capture all but at most $(\tau+\bar A)n^2$ entries, using volume at most $\bar A$, as claimed.

For bounded $m$ along any subsequence, each positive-density marked internal table has the one-table cross estimate by restricting (1) to that cell and paying a bounded factor. Thus [one part counting](one-part-counting.md) applies, also for partial tables. In its final displayed square, interpret the sum over a letter as over its actual matching. Its lower bound uses the marked cells alone and its two absolute error costs are upper bounds for partial matchings. Consequently the mark has density tending to zero in this case. This also handles the finitely many small values of $m$ omitted before (5).

## 5. Directions and witnesses

The same result with **individual tests** holds if the base lower bound is only for the sum over a nonempty set of orientations, with (1) in those orientations. For this variant take $m\to\infty$ and volume partitions depending on each base cell. At each occupied base position carry out the weak input approximations in all the orientations first. Keep $G$ only on entries passing every high mask, losing at most $3\tau n^2$. Take $\tau=\epsilon/8$. Refine the boundedly many input partitions on each of the three internal parts to begin (2) for this same $G$. Then (3) and (4) apply separately with common model $A$ and the corresponding $D$ in each orientation. The same draw at each vertex gives the base bound on the sum, with repeated terms at cost at most $3/m$. The fixed accuracy choices can absorb factors of three. No single orientation must work throughout. For bounded $m$ use just one orientation at a time on the dense cells with the uniform estimate as in §4.

Thus on a sequence where volume concentration fails at a fixed accuracy, a subcubic marked count implies failure of the cross estimate. More explicitly, on a subsequence one orientation admits bounded tests with $\Delta(f)\to0$ and $|\mathcal N|\ge c_0>0$. If this were impossible, the supremum of the correlations for $\Delta(f)\le\theta$ in the limit superior would tend to zero with $\theta$, giving the required estimates by taking $\sigma$ first. For individual tests this failure also supplies a positive fraction in units $m^3$ of ordered base pairs with internal mixed correlation bounded away from zero at vanishing cut norm. Use the same tests restricted to these pairs and discard small correlations. This is a mixed obstruction between **two** internal tables, with no assertion of failure of the single-table estimate in either.

## 6. An example with unrelated finite partitions in different cells

Fix $t\ge2$ and let $b=tq$, $q\to\infty$. At each occupied base position independently specify a partition of each input fibre into $t$ classes of size $q$. Even at two positions of the same base row these may be unrelated partitions of the physical row indices. Use one fixed such partition of each label fibre, shared by the cells of that label. Use any order-$t$ Latin table in each base position to specify the **output class** from the two input classes. Within each prescribed triple of classes place a table of order $q$ from a family satisfying

* the trilinear upper discrepancy on boxes is $o(q^2)$ relative to the uniform reference,
* the individual mixed cross estimate holds uniformly for any two of the tables used at the same actual output class.

Arbitrary deletions are allowed. The resulting lift has the positive-density conclusion in the prescribed orientation. To see the volume condition, refine each bounded partition by the $t$ classes. On every resulting box the reference density from the first condition is at most $t$ times the uniform reference on the whole fibre, with additive error $o(b^2)$ in the number of entries. Summing over the bounded list proves the required uniform absolute continuity. For the individual estimate, fix a base pair and expand in the two input classes of each matched end. Only a bounded number of terms occur. On each term the two internal tables have a common output class. Restriction of the first cross test has normalized cut norm at most $t^2$ times the original by extending input sets by zero, even when the restrictions come from different cell partitions. Input bijections preserve this norm. Apply the second condition. Thus (1) holds. The full tables here fail uniform trilinear discrepancy on the $b$ scale, by testing one compatible class triple.

For instance the order-$q$ tables can all be the same quasirandom group table with minimum nontrivial representation degree tending to infinity, up to arbitrary input permutations in each class triple and an output permutation shared within each physical output class. See [structure and randomness §2](structure-randomness.md) and [extension counting §1](extension-counting.md). More generally use the fixed-exponent twisted-field tables with the compatible output changes of [algebraic lifts §§1–4](algebraic-lifts.md). The latter application is conditional on the geometric steps cited there. In either case the extra finite partitions need not be common quotients of the whole Latin table.

## 7. A common label partition in the global case

We can strengthen §1 in the global case and [lifted base cap §4](lifted-base-cap.md) in the half-density problem. In both, the label partition can be taken common over each base label, so that a **single** partition on each of the three actual parts, refining its base fibres with boundedly many pieces in each, witnesses the concentration. No condition on the architecture inside the fibres is needed in the half-density theorem.

Here are the additional steps. For a common mask $D$ as in either proof, keep $G=FD$ on actual triples. In the half-density case one can also keep only the chosen rectangle and the positive-excess base positions, as in §4 of lifted base cap. Work on the probability space of a uniform base position $(i,j)$ and three independent uniform indices $x,y,z$, taking $s=B(i,j)$ when defined. Densities vanish on missing cells. Apply the proof of (2) to $h=b G_{ij}(x,y)1_{\{T_{ij}(x,y)=z\}}$, with the base cell always recorded, the starting input pieces and trivial label pieces in every fibre. Split using a witness to
$$
      \mathbb E(h-A) \psi(i,j) U(i,x)V(j,y)J(s,z)\ge-\delta      \tag{6}
$$
where all factors lie in $[0,1]$. They can again be indicators. Each split refines all three physical partitions by a bit on the respective vertex. The base factor is measurable from the start. The energy proof is unchanged. This gives a clipped model $A$ supported on $D$, whose high-density boxes use the three common partitions.

Use the regrouping of [mixed lifts §3.3](mixed-lifts.md) for clarity about the global weights. At fixed base label $s$ index the two matched ends by their two base rows $i,k$. In each term of the expansion of the cross masks by the **starting** piece indices, one gets a $[0,1]$ weight depending on $s,i,k$ and a separate row and column test on each of the two ends. For the first replacement hold $k$ fixed and integrate the second end, obtaining $J(s,z)$ since its column is determined by $s,k$. The remaining weight is a function of $i,s$ and thus of the first base cell. Formula (6) applies with error $\delta$. For the second replacement hold $i$ fixed and integrate the model on the first end, again a function bounded by one. Average the fixed row in each case with full denominator. The total loss is at most $2K^4\delta$ with $K$ the **starting** piece bound. This proves the claimed upgrade in §1. With multiple global orientations choose the same model for all of them. One weight on the base cell is enough since it determines all three base vertices.

For the half-density problem use the same comparison below the upper bound (4) of lifted base cap, on the **number** of matched pairs, without requiring the mixed estimate (1) here. Indeed $\mathcal N(D,G,G,D)$ is bounded above by $T_0/n^3$ there. For any prescribed $\delta_0>0$, make that upper bound sufficiently small compared with $(\delta_0/2)c(\delta_0/2)$ by the parameters of that proof. Then take the new model accuracy $\delta$ small after $K$ is known. By (5) this forces $\bar A<\delta_0$. The high boxes now capture all but $\delta_0 n^2$ of the kept entries with volume at most $\delta_0$. Their initial mass was at least $2(E-h)n^2$. Choosing $2h+\delta_0<\epsilon$ proves (7) of lifted base cap with the strengthened partition requirement.

## 8. Finite checks

[Integer and rational tests](code/check_codex_clipped_lifts.py) checked the supporting-line inequality of §2 on 39204 rational pairs. In 250 synthetic instances for §7, at fixed physical input masks, the two end arrays are integer weights in $[0,b]$. The candidate models use label averages rounded down and clipped at $\lfloor b/2\rfloor$. The test computes each one-sided error by exact enumeration over the shared label mask and optimization over the base-cell mask, separately for each base symbol. The mixed sum uses arbitrary additional weights in $[0,b]$ on the two base rows and symbol. Both single replacements and their sum were within the budgets. Positive losses occurred in 3, 5 and 1 instances respectively. These tests concern the inequalities and do not verify (1) for any asymptotic family.
