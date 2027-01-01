# Descending arbitrary colours in Steiner systems with Latin fibres

[PROOF, provisional hand proof, independent review requested.] This gives the reverse direction to [triangle products §8](triangle-products.md) under mixing hypotheses. The seven-tag model and the importance of fresh crossed tags are already present for Latin tables in [BES lift profiles §§1,6–7](../lift-profiles.md). We handle all unordered base types together, including sails. The new comparison in §4 is sharp for the independent experiment on a single Pasch. It also applies directly to the Latin model, even without sails. No assumption of mixing on the base.

## 1. Statement

Let $S$ be an arbitrary Steiner triple system of order $n$. At each point put a fibre of $m$ points carrying an arbitrary Steiner triple system. Above each base block $e$ put a full Latin table $T_e$ on its three fibres, one from each, with arbitrary coordinate conventions. This gives a Steiner triple system $U$ on $nm$ points. We take $n,m\to\infty$ at arbitrary relative rates. Write $\nu_e=m1_{T_e}$ against the independent uniform law of the three coordinates. Assume

* (Q) $\|\nu_e-1\|_{d_3}=o(1)$ uniformly, where $d_3$ tests products of three real unit-bounded unary factors.
* For every seven-point configuration of intersection graph $K_4$ minus an edge, take the two blocks meeting all others as matched arms, with their common point as pivot. The disjoint blocks give the two crosses. Require mixed (C) of [crossed tensors §2](crossed-tensors.md) uniformly on the ordered arm pairs **in these orientations**, and also for every Pasch with each possible designated split as below. The uniformity means sequential vanishing in (2) there. No parallel tests within one orientation are assumed. In deriving a mean conclusion one may instead require vanishing average modulus over these descriptions in the base denominator $n^3$.

Here a Pasch has all six block intersections distinct, and the designated split permits the two occurrences of one of them to use different representatives. This leaves an abstract seven-point diagram with two disjoint blocks. The actual fibre inputs may still agree there. For sails alone only (Q) is needed.

Colour the blocks of $U$ in a fixed palette of size $q$, counting the blank if present. For each four-block set $B$ of $S$ on at most seven points prescribe an arbitrary set $\Omega_B$ of forbidden words on its four blocks. Use the same rule for all four-block sets upstairs projecting bijectively to $B$, including **every** permitted split when $B$ is a Pasch. The rules on all remaining sets upstairs are immaterial up to $O(1/n)$ in normalized weight. Give weight 1 to seven-point sets and 6 to Pasches. The zero-count application is about vanishing normalized counts, not exact avoidance.

There is a single random colouring of $S$ preserving every block's vector of marginal frequencies among the $m^2$ transversal blocks over it. For each base set write $p_B$ for its forbidden probability. For seven-point $B$ the actual forbidden weight over $B$, divided by $m^3$, is $p_B+o(1)$. For a Pasch $B$ with $k_B=|\Omega_B|>0$ the forbidden weight over $B$, divided by $6m^3$, is at least
$$
                         k_B^{-1/3}p_B^{4/3}-o(1).                  \tag{1}
$$
Under the uniform hypotheses these errors are uniform in $B$, the palette rules and the colouring. The averaged version has vanishing mean absolute error in the corresponding identities of §3, and vanishing mean positive shortfall in (1).

In particular, at every fixed palette size, existence of a colouring with subcubic forbidden count is equivalent upstairs and downstairs. Completeness is preserved. Any bounded linear objective on block colours can be retained up to $o(1)$ in normalized units. There is also transfer to **exactly seven** points upstairs, even when the lower bound on the base uses Pasches. See §5. No step gives a general Ramsey bound for the base.

## 2. One model with exact marginals

Choose an ordering of each base block once. Write $w_{e,c}$ for $\nu_e$ restricted to colour $c$. There are functions $F_{e,c}$ on the three independent fibre points, nonnegative and adding to 1 at every triple, satisfying uniformly
$$
    \|w_{e,c}-F_{e,c}\|_{d_3}=o(1),\qquad
                   \mathbb E F_{e,c}=\mathbb E w_{e,c}.             \tag{2}
$$
One way to see the approximation is to average the colour proportions under the actual law on bounded product partitions. Split by any witnessing triple of signs on any colour with discrepancy above a fixed tolerance against the old proportions, measuring the error first **under that law**. Squared conditional energy increases by at least the squared tolerance, and total energy is at most one. Fill empty atoms by any probability vector. At bounded partition size (Q) transfers the averaged proportions to the independent law against the same tests, by summing the errors over the atoms. Let the tolerance decrease sufficiently slowly, uniformly across all blocks. For the exact means take the stochastic matrix of a maximal coupling from the resulting marginal to the actual one, applied to each probability vector. It changes the integrated sum of absolute differences by at most the initial marginal discrepancy in that norm. A coupling here just leaves the common masses fixed and distributes the remaining excesses to deficits. In particular a missing colour need never be introduced. The construction is invariant under reordering the arguments with the functions.

Draw an independent uniform tag from $[m]$ once at each base point. Given all these tags colour each base block independently with probabilities $F_{e,c}$ at its three tags. Equation (2) gives the claimed exact marginals. Each word probability on a fixed set of different blocks is an integral of four specified functions $F_e$. For a Pasch define also six alternative integrals using **independent** tags at the two occurrences of the designated point. The latter six laws are not used to colour the base.

## 3. Seven-point diagrams

We use the classification and exact lift multiplicities of [triangle products §8](triangle-products.md). In brief, three concurrent blocks use seven points and force a transversal fourth (a sail). Otherwise five or six distinct block pairs meet, giving respectively $K_4$ minus an edge or a Pasch. For seven points every base vertex must have one representative in a lift on at most seven points. For a Pasch at most one of the six can split. A specified seven-point diagram, including a specified permitted split, has $m^3$ realizations by Latin uniqueness. The six counts over a Pasch together have exactly the desired weight since an unsplit lift occurs six times.

**Sail.** Write $h$ for its hub, $x_1,x_2,x_3$ for the three points in the transversal, suppressing the base names. Use $w_0$ on this transversal and $w_i$ on spoke $i$, with the prescribed colours. Put $P_i(h,x_i)=\mathbb E_{y_i}w_i(h,x_i,y_i)$, a function in $[0,1]$ since each pair has a unique completion. The actual word frequency on the $m^3$ lifts is
$$
                  \mathbb E_{h,x_1,x_2,x_3}w_0(x_1,x_2,x_3)
                                     \prod_{i=1}^3 P_i(h,x_i).     \tag{3}
$$
Replace $w_0$ by $F_0$ at cost $o(1)$ by fixing $h$ and applying (2). Now replace each $P_i$ by $\mathbb E_{y_i} F_i$ at cost $o(1)$ by fixing the other two transversal inputs. What remains beside the difference is a product of one function of $x_i$ and one of $h$. This uses the same $F_e$ that will enter the other shapes. It needs no simultaneous strong colouring of the points of the Steiner system.

**Five intersections.** Choose variables so the arms are $(x,y,s),(u,v,s)$, and the two crosses use $(x,v),(u,y)$ together with their respective free leaves. This order of endpoints can be different at each occurrence of a block in another diagram. The true word frequency is
$$
           D(w_1,w_2;P_3,P_4),\qquad
                  P_i=\mathbb E_{\text{leaf}}w_i .                \tag{4}
$$
The two leaf inputs are integrated separately even at a designated split. First approximate both $P_i$ by conditional averages on product partitions with cut errors at most $t$. The partition sizes are bounded in terms of $t$ by squared energy increment. Mixed (C) makes the change small as $t$ goes to zero after the size limit. With the step functions fixed, expand into boundedly many rectangles. For each term, the other arm integrated against two endpoint indicators is a unary of $s$ bounded by one. Thus by (2) replace both arms by their $F_i$ at cost $o_t(1)$. Undo the step approximation at bounded density, then replace the crosses by their $F_i$ averages by the two-variable cut bound from (2). Both operations follow by fixing all inputs except those of the tested cross, leaving separate unary factors there. This is the seven-independent-tag experiment. This argument also proves the mean version, because the only nonuniform costs are the two mixed moduli at fixed $t$. In particular the averaged hypothesis does not demand any self test at a single block.

Summing over the bounded palette proves the assertion on seven-point $B$. For a Pasch the actual normalized weight divided by six is the mean of the six split-law probabilities up to the same errors. Replacing the two leaf tags by a single tag at this stage without an inequality could change a probability by a constant.

## 4. A sharp decoupling inequality on the Pasch

Consider any four functions $0\le F_i\le1$ at the vertices of a $K_4$, each reading the three incident edge variables. The six variables are independent, with arbitrary laws. In the Pasch interpretation the vertices index blocks, and an edge variable is the tag at their common point. Write $P$ for the integral of the product. For an edge $a$, let $Q_a$ be the integral after its variable is replaced by two independent copies with the original law, one at each endpoint. Then at **each** vertex $i$
$$
                 \left(\prod_{a\ni i}Q_a\right)^{1/3}
                                       \ \ge\ P^{4/3}.            \tag{5}
$$
Fix the three opposite edge variables. Let $A_a$ be the conditional mean of the factor at the other end of $a$ over the variable on $a$, for $a\ni i$. Write $R$ for the conditional product integral before splitting. Since $F_i\le1$, we have $0\le R\le\prod_{a\ni i} A_a$. In the split experiment the factor at the other end averages to $A_a$. Omitting that factor in the original expectation only increases $R$, hence $Q_a\ge\mathbb E R A_a$. Hölder and Jensen give
$$
      \left(\prod Q_a\right)^{1/3}
        \ge\mathbb E R\left(\prod A_a\right)^{1/3}
        \ge\mathbb E R^{4/3}\ge P^{4/3},
$$
where both products in this display are over that star. This proof works in any simple graph, with exponent $1+1/d$ at a vertex of degree $d>0$, absorbing factors at nonneighbours into the fixed conditional weight.

The arithmetic mean over all six splits is therefore at least $P^{4/3}$. Apply this separately to every forbidden word and use convexity to obtain (1). For monochromatic words one may use $k_B=q$ with $q$ the number of nonblank colours tested.

**Sharpness in the independent experiment.** Take independent uniform edge variables in a finite abelian group of order $r$. Orient the graph arbitrarily and at each vertex require signed sum zero, with opposite signs at the two endpoints of every edge. The four constraints have three independent equations by tree elimination, giving $P=r^{-3}$. After splitting any edge the four constraints give $Q_a=r^{-4}$. Indeed the remaining graph is connected, and the prescribed imbalance at the two loose ends must cancel, costing $1/r$ before tree elimination. For an event consisting of $k$ distinct feasible vectors of prescribed signed sums, colour each vertex by its sum and obtain $P_{\rm event}=k r^{-3}$, $Q_{a,{\rm event}}=k r^{-4}$. Thus the word-count factor also attains equality. This sharpness concerns one configuration and this tag coupling. It does not assert sharpness for optimizing a colouring on a whole system.

## 5. Normalized consequences and collisions

Write $W=N+5P_{\rm Pasch}$ for the forbidden weight, where $N$ counts all forbidden sets. The total weight of all four-sets in an order-$n$ system is $w(n)=5n(n-1)(n-3)/12$ by triangle products §8. The leftover weight upstairs is at most $w(nm)-m^3w(n)=O(n^2m^3)$. Let $v=W(U)/(nm)^3$, $v_0=W(S)/n^3$ for the random colouring and $k\ge1$ a bound on all forbidden word counts. For seven points $p_B\ge k^{-1/3}p_B^{4/3}$ as well. Thus
$$
              v\ \ge\ (12/(5k))^{1/3}
                          (\mathbb E v_0)^{4/3}-o(1).            \tag{6}
$$
Use Jensen with the weights $1,6$ and $w(n)/n^3\le5/12$. This implication is independent of the colouring on blocks within fibres. In the other direction the constant pullback over blocks of $S$ changes $v$ by $O(1/n)$ by the lift count. The objective assertion follows from (2) and Markov when the count vanishes. In fact for a fixed bounded linear objective with coefficients per block and colour, in $n^2$ units, variance is $O(1/n)$, since disjoint blocks have independent colours and only $O(n^3)$ ordered pairs share points. The analogous count variance is $O(1/n)$ in $n^3$ units, since a fixed point belongs to $O(n^2)$ configurations. For example fix its role in the sail or matched diagram, then two other free point choices suffice by pair uniqueness. Consequently finitely many objectives and the count concentrate together.

For a permitted split mark each of the $m$ inner names of the split vertex by independent fair signs. At each of the two crossed blocks read the sign of the completed leaf, and leave the matched blocks uncoloured. The expected product in (4) is the fraction of lifts in which the split has not occurred. The expected box fourth power of the first sign board is at most $3/m$, since its first label must repeat at one of the other three corners and each equality has probability $1/m$. Thus its cut norm tends to zero in mean. Apply mixed (C) to obtain $o(1)$ collision fraction, using boundedness and Markov also for the averaged hypothesis. This proves that the weighted contribution of unsplit lifts of Pasches is negligible. Hence (6) remains valid with **only the seven-point count upstairs**, retaining the full weighted base count. For the asymptotic minimum of a fixed forbidden objective, if the base has $o(n^3)$ Pasches the seven-point identity and pullback give equality up to $o(1)$ with no power loss.

For a constant common Steiner fibre table the direct product is included whenever its Latin operation has (Q) and (H). Symmetry under all permutations of the three inputs in the block relation makes the two matched operations identical even when the conventions of different diagrams disagree. For varying tables it is the paired orientation that must be checked. Two separate self estimates need not suffice by [crossed tensors §6](crossed-tensors.md).

## 6. Finite checks

[Independent checker](check_steiner_descent.py) tested (5) with integer numerators on 468 systems of binary or weighted kernels and nine equality cases over groups of orders 2, 3 and 4. It separately generated 1,910 base sets, 346,760 actual four-sets and 1,428 permitted base splits over ten examples, including arbitrary independent relabellings on the fibres. It checked the weighted counts by projected support and word, and the unsplit formula on untwisted products. These are checks of finite identities only. The original script path quoted in triangle products §8 was later used for a different test in Steiner stars, so this is a fresh enumeration.
