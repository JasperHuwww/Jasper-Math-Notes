# Ordered layers at the actual entries of all three orientations

[PROOF, provisional hand proof] The [short-cycle audit](crossing-audit.md) leaves open whether simultaneous obligations at a common actual triple force a closed route through the selected copies. Here one can impose a common strict order on a large family of steps, as well as logarithmic incidence girth in §5. This restricts what can be deduced about the original table solely from the packing conclusions.

## 1. Statement

Take a bounded list of packing problems of [crossing groups](crossing-groups.md) on the same original table, with possibly different pivots, choices of directions and original arm colours. The capacity constraints are separate per packing. The following **sites** are common to them all.

* An occupied projected cell in any orientation is identified with its unique original triple. This is the same site in all three views.
* An unoccupied projected pair is its own site, including the names of its two parts.

A candidate at a fixed pivot has $k^2$ sites, one at each $(x_i,y_j)$. They are distinct within the candidate, even under the identifications. The cell $(x_i,y_{gi})$ has role $g$. Choose arbitrary fixed nonnegative integer offsets $\ell_g$ per packing, ranging from zero to at most $b$.

One may impose, simultaneously with the original conclusions, a single level function $h$ on **sites** such that in every selected candidate $e$
$$
                h(x_i,y_{gi})=t_e+\ell_g
                     \quad(i,g\in\Gamma)                         \tag{1}
$$
for some integer $t_e$. Here $h(x,y)$ means the value at the site of the projected pair. At fixed loss its range may be taken to be $\{0,\ldots,H-1\}$ with $H$ a sufficiently large **constant**. In [crossing uniform](crossing-uniform.md) take $H\to\infty$ arbitrarily slowly and retain vanishing loss and the same comparison densities. The conditions of that result are needed at each orientation where it is used. There is no requirement of agreement between selected subsets of arms in different orientations.

In particular, take $\ell_1=0$ and all other offsets one. From any selected arm one can jump to the original triple completing **any** of its orbit's occupied off-diagonal cells. Every jump goes up exactly one level, even when the pivot or the orbit membership changes between jumps. No directed cycle is possible. For the completion test $X,Y$ of [the audit](crossing-audit.md), this orients every good $X$ and every good $Y^{-1}$ step upwards. Thus neither permutation has any wholly good cycle. Their ordinary product $YX$ still acts by the specified cycles at the label. Alternatively, with distinct offsets one may order all the roles and orient jumps from any lower role to any higher one.

## 2. A random assignment before rounding

Work on the disjoint union of the capacity hypergraphs. Use the actual size $d_e$ on each edge, bounded by a fixed $d$, as specified below. Let $N=n^2$. The map from capacity vertices to sites has fibres of bounded size $B$, is injective within each candidate, and there are $O(N)$ sites. Let $w$ be the fractional weights of the packing proofs. They have vertex loads at most one and maximum pair load $\xi=O(1/n)$. Accordingly the sum of weights through one site is at most $B$, and through two distinct sites at most $B^2\xi$.

Fix $H>b$ and sample the levels independently and uniformly on the sites. Retain the candidate $e$ precisely when (1) holds for a $t_e\in\{0,\ldots,H-b-1\}$. Define
$$
      z_e=H^{d_e-1} w_e 1_{\{e\ {\rm retained}\}},\qquad
      \mathbb E z_e=(1-b/H)w_e .                                 \tag{2}
$$
At a single capacity vertex $v$, condition on the level of its site. For each incident edge the pinned level allows at most one $t_e$. Thus the conditional expected load is at most one. Two incident edge terms are conditionally independent unless they meet in another site. For each incident edge the total weight of the exceptions is $O_{B,d}(\xi)$, including itself, where $d$ bounds all edge sizes and each edge has size at least two. The conditional variance of the load is $O_{B,d,H}(\xi)$. Consequently the summed overload above one is $o_{\mathbb P}(N)$. Decrease weights successively at overloaded vertices to obtain feasibility, at total cost at most this summed overload.

For each prescribed bounded linear test changing one level changes the untrimmed test by at most $BH^{d-1}$ times its coefficient bound. Independent bounded differences give $\exp(-c_{\epsilon,H}N)$ tails at fixed additive error $\epsilon N$. Hence all $\exp(o(N))$ predeclared tests of [crossing catalogue](crossing-catalogue.md) hold at once with target $(1-b/H)w$, up to $o(N)$ including trimming. The weight and pair bounds are enlarged by at most $H^{d-1}$ before rounding.

## 3. Rounding and the two loss regimes

At fixed $H$ use the rounding of crossing catalogue. For mixed edge sizes retain the same removal probability $1-q$ at each vertex and multiply surviving weights by $q^{1-d_e}$. The joint survival calculation holds for any bounded set, the conditional residual expectation for a member of size $d_e$ given survival of one of its vertices has factor $q^{d_e-1}(1+O_d(\xi))$, and the load variance argument is unchanged. The per-round linear expectation is $q$ times its original value to $O_d(N\xi)$. All increment and conflict bounds use the largest $d$. This proves the claimed extension.

For fixed loss start with less than half the desired loss, choose $H$ large enough to pay for (2) and round. The catalogue comparisons are to the scaled fractional references with the same upper bounds, so all hereditary (H) and mixed conclusions hold. For vanishing loss take a slow diagonal in $H$. Since every fixed reference has bounded mass, the factor $1-b/H$ disappears. In particular the [joint profiles](crossing-profiles.md) and the predeclared quartic comparisons of [two full orbits §1.2](../arithmetic-tensor-geometry/tensor-curve-1157.md) survive. This step uses the **original** comparison measures in the limit. The possibly growing pointwise cap on the intermediate reweighted edges in (2) is not used as a final comparison constant.

## 4. Same-site joint tests

At vanishing layer loss we may also retain [Round 7 packing §4](literature/round7/03-packing.md). Namely test the incident edge choices at a fixed number $j$ of **distinct capacity vertices**, possibly over the same site, with an arbitrary bounded score on the chosen edges depending on the anchors. Sum over tuples of anchors with nonnegative weights of total at most $L$ through any vertex in a given position. The prediction uses independent incident choices with masses $w_e$ per edge. Missing mass contributes zero. The additive error is $o(N)$ simultaneously for a prescribed $\exp(o(N))$ family. Here the layer values are not arguments of the prescribed scores.

Indeed, at a fixed anchor tuple, under the product weights the choices meeting another distinct anchor site, or sharing any site besides their common anchor site, have mass $O_{B,d,j}(\xi)$. For different anchor sites first exclude an edge hitting the other site, then condition on that edge and use the two-site bound for each of its sites. For equal anchor sites only the nonanchor sites need to be tested. For fixed $H$ the contribution of these exceptions is still negligible after the bounded multiplier in (2). For every remaining tuple condition on all the anchor levels. The other sites used in (2) are disjoint, and the expected product equals the original product times indicators that each slot's anchor level admits a translate. This costs at most $jb/H$ in relative error on averaging, even for coincident anchor sites. Thus the absolute error in expectation is $O_{B,d,j,L}(Nb/H)+o_H(N)$.

For concentration, the untrimmed vertex loads are at most $H^{d-1}$. On this bounded domain a joint test is Lipschitz for the sum of absolute changes in weights, with constant at most $jLd H^{(d-1)(j-1)}$ by telescoping. Changing one level has bounded cost as in §2. Use the same concentration and trimming, then joint rounding as in the cited proof. In its one-round argument the pure survivor term on $j'$ disjoint residual edges has main factor $q^{j'}$ even at mixed sizes by using each edge's own exponent. All remaining bounds use the largest size. Taking $H$ slowly to infinity proves the assertion. This permits preassigned tests involving all three incident pivot views of the very same original entry.

## 5. Girth in the joint incidence graph

Consider the bipartite graph joining each selected copy to its sites. These include all the sites of its off-diagonal cells, also in other views whenever they coincide as actual triples. One can additionally require that every simple cycle uses more than $c\log n$ copies, for a constant $c>0$ depending only on the maximum size and the site multiplicity bound. This controls undirected circuits of distinct copies with distinct intermediate sites. It has no bearing on the forced identities inside a single copy.

To keep the logarithmic coefficient independent of the layer and rounding accuracies, let $w'$ denote the feasible weights **after** §2, condition on these weights, and first fix $H$, the proposal parameter $\alpha$ and the number $T$ of rounds. If $e_1,\ldots,e_l$ are distinct edges and $l=O(\log n)$, then the unconditioned rounding law satisfies
$$
 \Pr(e_1,\ldots,e_l\text{ all accepted})
 \ \le\ \exp(O_{H,\alpha,T}(l^2/n))
                    (1-q^T)^l \prod_i w'_{e_i}.                   \tag{3}
$$
Underlying fixed constants of the packing problems are suppressed. Intersecting capacity edges have probability zero, so suppose the edges are disjoint. Prescribe the round $t_i\in\{0,\ldots,T-1\}$ of acceptance of each edge. At round $t$ require the vertices $S$ of the edges scheduled for later rounds to survive. On the required histories these vertices are present. The exact conditional probability is
$$
      q^{|S|}\prod_{e:\,|e\cap S|\ge2}
          (1-\alpha w_e(t))^{1-|e\cap S|}.
$$
This follows by cancellation of the one-vertex probabilities and is valid for arbitrary $S$. The log correction is at most $2\alpha\binom{|S|}2$ times the maximum current pair load, which is $O_{H,\alpha,T}(1/n)$. Proposals due now concern edges disjoint from $S$, so their bits are independent of this survival event given the history. Drop their isolation conditions to bound their contribution above by the product of $\alpha w'_{e_i}q^{(1-d_{e_i})t_i}$ over edges due now. Multiplication over rounds supplies $q^{d_{e_i}t_i}$ per edge from survival, leaving $\alpha q^{t_i}$. Summing the scheduled rounds proves (3).

For distinct sites $v,u$ put $P_{vu}=\sum_{e:\ v,u\in{\rm sites}(e)}w'_e$, with diagonal zero. Each row sum is at most $D=\max(2,B(d-1))$ by feasibility. Each entry is $O_H(1/n)$. For simple cycles using $l$ copies, use (3) on the distinct supporting edges and then allow repetitions in the sum of products. This gives
$$
             \mathbb E\,\#\{\text{such cycles}\}
            \le (1+o(1))\operatorname{tr}P^l
            \le O_H(n D^{l-1})
$$
by bounding the closing factor separately. Up to $l=\lfloor\log n/(3\log D)\rfloor$ the total is $O_H(n^{4/3})$. With probability tending to one at most $n^{5/3}$ such cycles occur. Intersect with the positive-probability rounding events and delete one supporting copy per cycle. The cost in all tests above is $o(N)$ by bounded coefficients or §4's Lipschitz argument at load one. Finally take the slow diagonal. Girth survives without assuming any vanishing rate for the comparison errors. This argument also applies without (1), by using the initial weights directly.

## 6. Limit of the obstruction

A completion of the common-board partial bijection can close paths using bad steps. For (1) with binary offsets every all-good $X$ run and every all-good $Y$ run has length at most $H-1$. In fact if the retained $M$ has $m$ entries and $r$ errors in the board comparison, every $X$ cycle has at least one bad step and length at most $H$ times its bad steps. Thus $r\ge m/H$. In particular the bounded height construction requires the allowance for fixed loss, or a growing height at vanishing loss. The [witness injection](crossing-audit.md) then detects zero witnesses via all-good transpositions even when the input contains many actual configurations. This precludes forcing returns from these packing conclusions alone. A strategy selecting a special packing in response to specific close pairs in the input is still possible.
