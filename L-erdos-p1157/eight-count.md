# Counting eight-entry relations inside an arbitrary table

[PROOF, provisional hand proof] This argument applies on the original entries, without extremality or random gluing. The finite estimate is elementary. Only the application replacing the octahedral error by $o(1)$ uses [ordinary scarcity §1](ordinary-scarcity.md) and its inputs.

## 1. Statement

Use rows $X$, columns $Y$, labels $Z$, of size at most $n$. Let $E,F$ be partial Latin tables on these parts, possibly different. Define
$$
      \eta=n^{-3}\sum_{p\in Y}\deg_E(p)\deg_F(p),\qquad
      \nu_E=n^{-5}\mathcal N_E
$$
where $\mathcal N_E$ is the ordinary ordered octahedron count including repetitions. Here use the row-label shadow and compare columns on corresponding corners. Let $J(E,F)$ count ordered injective physical realizations of [the eight-entry diagram](eight-relators.md), with the cycle in $E$ and the path in $F$. Then
$$
     \boxed{\quad J(E,F)\ \ge\
           \big(\eta^4-\sqrt{\nu_E\nu_F}-14/n\big)n^5 .\quad}        \tag{1}
$$
In particular for a single mark of size $\delta n^2$ the leading term is at least $\delta^8 n^5$. The diagram has thirteen vertices and eight distinct entries. In contrast with the [opposite-direction comparison](even-relations.md), both lists begin on rows and follow the same directions, so the two returns use the ordinary octahedron statistic. Its cyclic equations force equality of two distinct row generators with eight conjugated cell relators. One can choose any ordering of the parts, and in a common table take the two marks after seeing the table.

## 2. A shared pair of steps

Write $P_p$ for the partial bijection from rows to labels at column $p$ of $E$, and $Q_p$ for the analogous map of $F$. For a word $w=(p_1,p_2,p_3,p_4)$ put
$$
       R_w=P_{p_4}^{-1}P_{p_3}P_{p_2}^{-1}P_{p_1},\qquad
       S_w=Q_{p_4}^{-1}Q_{p_3}Q_{p_2}^{-1}Q_{p_1}.
$$
Composition is right to left, with the natural domains. Write $L_E(w)$ for the number of fixed points of $R_w$ and $D_F(w)$ for the domain size of $S_w$. Define $L_F$ in the same way. In particular $\sum_w L_E(w)^2=\mathcal N_E$ by choosing the two row-label rectangles with the same four columns.

For $a,b,t\in X$ let $H(a,b,t)$ be the number of choices of $s\in X$ and two columns $p,q$ taking $(a,s)$ to $(b,t)$ by the simultaneous two-step map
$$
                      (P_q^{-1}P_p,\ Q_q^{-1}Q_p).
$$
A second independent choice with the same $a,b,t$, taken backwards, closes the first row path and leaves the second free at its two ends. Thus
$$
                  \sum_w L_E(w)D_F(w)=\sum_{a,b,t} H(a,b,t)^2.      \tag{2}
$$
For each pair of labels $z,z'$ put $m(z,z')=\#\{p:z\in{\rm im}\,P_p,\ z'\in{\rm im}\,Q_p\}$. Then
$$
 \sum H=\sum_{z,z'}m(z,z')^2
       \ge n^{-2}\left(\sum_{z,z'} m(z,z')\right)^2
       =\eta^2 n^4 .
$$
Each ordered column pair through $z,z'$ gives one pair of starting rows and one pair of ending rows. Applying Cauchy in (2) gives $\eta^4 n^5$.

## 3. Degeneracies and loads

Subtract $\sum_w L_E(w)L_F(w)\le n^5\sqrt{\nu_E\nu_F}$ for a path returning to its start. For the other coincidences, choose the four cycle row and label coordinates and the starting row of the path. They determine every column and the entire path if defined.

* Equal opposite cycle vertices cost at most $2n^4$. Adjacent equal columns force equal opposite cycle vertices. Either equality of opposite columns costs at most $n^4$ by fixing three of the four cycle vertices and solving in a matching.
* A path repetition two steps apart forces equal adjacent columns. Four steps apart was already charged.
* There are ten possible same-part identifications between cycle and path vertices outside the columns. Each fixes the starting row of the path once the cycle is chosen, by partial bijectivity. Each costs at most $n^4$.

This proves (1). A physical entry at a specified position supports at most $n^3$ realizations by the same reasoning as [eight relators §2](eight-relators.md). An entry therefore supports at most $8n^3$ across all positions. The number of diagrams for a prescribed pair of endpoint rows, including noninjective ones, is at most
$$
                    n^{3/2}\sqrt{\mathcal N_E}=n^4\sqrt{\nu_E}.      \tag{3}
$$
Indeed at most $n^3$ possible words take one specified endpoint to the other in $F$, by choosing the three interior path vertices. Apply Cauchy to $L_E$ on those words. Thus for $\nu_E=o(1)$ a list of $O(n)$ endpoint pairs carries only $o(n^5)$ realizations, including any bounded list of partners per starting row. Each single endpoint carries at most $n^4$ by the choice of cycle. For positive density and vanishing $\nu_E,\nu_F$ with $\eta$ bounded below, there are $\omega(n)$ different endpoint pairs and a matching of $\Omega(n)$ such pairs.

## 4. Consequences at a quadratic witness budget

Use [ordinary scarcity (1)](ordinary-scarcity.md), including its inverse and counting inputs. If a sequence $T$ has $O(n^2)$ unordered witnesses of four entries on at most seven physical vertices, then $\mathcal N_T=o(n^5)$ in all directions. Hence the following apply to every fixed positive-density mark of $T$, uniformly, since the error bound is inherited.

1. For any specified first axis, a maximal entry-disjoint packing of injective eight-entry diagrams in the mark leaves only $o(n^2)$ entries. Otherwise the remaining mark still has a diagram by (1). Thus all but negligible mass is covered with eight-relator certificates on **one specified axis**. This refines the word-budget statement in [ordinary scarcity §2](ordinary-scarcity.md). It does not assert a similar improvement to the small-error input used there.
2. On two possibly disjoint marks with $\eta$ bounded below one obtains $\Omega(n^5)$ such mixed realizations, and a packing of $\Omega(n^2)$ of them by the load bound. For example one can take disjoint row sets and restrict the cycle and path to their respective rows when their column degrees overlap. A finite palette on a dense table admits the near-cover in item 1 separately inside each color in a prescribed orientation, ignoring classes of vanishing density.
3. On the cycle of any such pair of marks, there are $\Omega(n^4)$ ordered actual cycles whose very same column word moves $\Omega(n)$ path starts in $F$. Indeed the number of cycles is at most $n^4$ and each has at most $n$ starts. The assertions refer to injective realizations, so the starts move to different endpoints from themselves. For any fixed $l$ one can choose $l$ such paths simultaneously, pairwise disjoint off the columns and avoiding the cycle vertices. A previously used off-column vertex precludes at most five starts by partial bijectivity. This gives $\Omega_l(n^{4+l})$ ordered realizations in total.

These are larger diagrams. The simultaneous four-step paths do not imply an occupied crossed rectangle on four entries.
