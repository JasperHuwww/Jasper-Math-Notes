# Gluing the pinned classes at the eight-error threshold

[PROOF, provisional hand proof] This replaces §§3–4 of [pin classes](pin-classes.md) when a negligible edit to the table of names is allowed. Only the $Z$ count is used. It suffices that the two-sided angle error and the half cuts hold on this projection. There is no assumption of uniform input separation.

## 1. Statement

Use the hypotheses and the deletions of [pin classes §1](pin-classes.md), with
$$
      d(a_x b_y,c_z)\le e<1/8
$$
on the remaining entries and distinct output values at distance at least one. After deleting $o(n)$ further vertices on each input side, distance at most $4e$ is an equivalence on each input. Distinct classes are at distance at least $1-4e$. Take equality of the $c$ values on the output. After deleting $o(n^2)$ further entries the three names give a partial Latin relation. All three conclusions allow $e$ to vary below $1/8$.

## 2. Small pieces and their records

Cover the rows by the neighbourhoods of a slowly increasing number of column pins up to $o(n)$ uncovered rows. For example $k$ independent pins miss at most $(1/2+o(1))^k n$ rows in expectation. Do the same for the columns. Assign each covered point to its first successful pin and partition within that domain by the output at the pin. Denote the resulting pieces on the two sides by $U,V$. Every piece has coordinate diameter at most $2e$. Therefore all entries in $U\times V$, if any, have the same output value, since $6e<1$.

Write $F$ for occupancy. The following holds for all simultaneous unary restrictions $R,S$:
$$
 \sup_{R,S}\sum_{U,V}
      \left|\sum_{x\in U\cap R,\ y\in V\cap S}(2F(x,y)-1)\right|
                           =o(n^2).                              \tag{1}
$$
Indeed [pin classes (3)](pin-classes.md) holds with any further unary restrictions by the same input from [unequal names §7](unequal-names.md). For each pair of pins impose first success by unary restrictions and sum over at most $k^2$ pairs. Choose $k$ slowly enough for the accumulated error still to vanish. No conditioning on the size of one piece is involved.

Weight the pieces by their actual sizes divided by the total covered size on the corresponding axis. For rows put
$$
   \epsilon_U=\max_{A\subseteq U}
       \mathbb E_V\left|\frac{1}{|U||V|}
                     \sum_{x\in A,\, y\in V}(2F(x,y)-1)\right|.
$$
Then $\mathbb E_U\epsilon_U=o(1)$ by choosing the maximizing subset separately on each $U$ in (1). Likewise for columns. Discard pieces of total weight $o(1)$ so both errors are uniformly $o(1)$. Renormalizing the opposite measure changes these bounds by $o(1)$ uniformly, and all individual degrees remain $(1/2+o(1))n$. From now on use only these pieces and the renormalized weights.

Call $U,V$ active if the density on their product is at least $1/4$. For each $U$ the inactive $V$ have weight $o(1)$ uniformly by the full-subset test, and conversely. Let $P_U(V)$ be the actual output value on active cells and a dummy value otherwise. We use weighted Hamming distance between these records.

## 3. Agreement at one active position

Suppose $U,U'$ agree in output at some position $V_0$ active for both. Take the subsets $A,A'$ of rows hitting $V_0$ in the two pieces. They have relative sizes at least $1/4$. For **every** $x\in A,x'\in A'$,
$$
                        d(a_x,a_{x'})\le 4e                     \tag{2}
$$
by the common output and the diameter of $V_0$. Each of $A,A'$ hits a set of $V$ of weight $1-o(1)$, since missing a piece costs at least $1/4$ in the corresponding subset test. At every such common hit the output values coincide by (2), the diameter of $V$ and $2e$ for the two equation errors, costing at most $8e<1$. Hence the two records are at distance $o(1)$ uniformly.

If there is no active agreement then their distance is $1-o(1)$ uniformly. Distance below $1/2$ therefore defines an equivalence by the triangle inequality, and on this list is exactly the existence of an active agreement. The same proof applies to column records. In particular every active common output at a single fixed opposite piece already identifies the two pieces on the tested side up to this equivalence.

## 4. Identification by the original metric

We show that for all physical rows $x\in U,x'\in U'$ the pieces are equivalent precisely when $d(a_x,a_{x'})\le4e$. The point of this step is the uniformity over individual rows, including a mate chosen separately for each row. Write $N(x)$ for neighbours among the retained columns. Each row hits pieces of weight at least $1/2-o(1)$.

First suppose $d(a_x,a_{x'})\le2e$. Every $u'\in U'$ is then within $4e$ of $x$ in coordinates. Take a piece $V$ hit by $x$ that is active for both $U,U'$. Its outputs agree by the same eight-error comparison as in §3. Hence the pieces are equivalent.

Suppose now that $U,U'$ are equivalent but $d(a_x,a_{x'})>4e$. At a piece $V$ hit by $x$ and active with agreeing outputs, some $u'\in U'$ is within $4e$ of $x$ by (2). Thus every member of $U'$ has distance from $x$ in $(2e,6e]$. This interval is inside $(2e,1-2e)$, so all their neighbourhoods are disjoint from $N(x)$ by comparison at a common column. In particular
$$
                |N(u')\triangle N(x')|=o(n)
                           \quad\text{uniformly on }U'          \tag{3}
$$
by the half degrees. Consequently $x'$ hits pieces of weight $1-o(1)$. Indeed outside the pieces hit by $x'$, the mean number of neighbours per row of $U'$ is $o(n)$ by (3), whereas every active piece contributes at least a quarter of its size. Now $x,x'$ hit a common active piece with agreeing outputs, giving distance at most $4e$, a contradiction.

Conversely, let $d(a_x,a_{x'})\le4e$ and suppose that the pieces are inequivalent. Every member of $U'$ is within $6e$ of $x$ and, by the first paragraph, at distance greater than $2e$. This again proves (3). Choose a common hit of $x,x'$ active for both. The outputs there agree by $8e<1$, again impossible.

Lastly if the distance is in $(4e,1-4e)$, all members of $U'$ have distance in $(2e,1-2e)$ from $x$. Apply (3) once more. At a common hit the two outputs are within distance strictly less than $(1-4e)+4e=1$, forcing distance at most $4e$ between the rows. This proves the claimed gap. Transposition with the opposite multiplication establishes the column conclusion.

## 5. Rounding the joint table

Choose one representative **piece** of each equivalence class independently, with probability proportional to size. On a pair of classes keep the output at the representative pieces if active, leaving the position blank otherwise. This table is partial Latin. Uniqueness given a row class and output, or a column class and output, follows from the last sentence of §3 using the same representative on the fixed side.

For an independent pair $U,V$ sampled by physical weights, the probability of inactivity is $o(1)$. Change first $U$ and then $V$ to their respective representatives. The first change costs $o(1)$ in disagreement by §3 since $V$ is fresh. For the second, the new first piece has its original marginal by size-biased resampling and is independent of the second piece and its representative. Thus the same bound applies. The final inactive probability remains $o(1)$. Some deterministic choices therefore lose only $o(n^2)$ actual entries through disagreement or blanks. Delete those entries. This proves §1, and also gives (1) with the coarser names by summation.

On each of the other projections, when its own count is subcubic at half density, the coarser names now satisfy [unequal names §§5–7](unequal-names.md) with the **original** metric errors. Sample representatives on the original first and second axes regardless of the choice of pivot. Only the retained entries of the rounded table are used. The sample need not agree with an evaluation at the representative pieces of this section.

The proof does not give a Latin relation containing every exceptional entry before rounding at $e<1/8$. The direct diameter argument in [pin classes §4](pin-classes.md) retains them at $e<1/10$.
