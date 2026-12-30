# Predicting the opposite label and a strict loss under distinctness

[PROOF, provisional hand proof] The first statement holds for every partial Latin table. It needs no initial assumption about octahedra, density of the table, or sparse submarks. Only the graph version of [triangle switches §§1–4,8](triangle-switches.md) is used.

## 1. Prediction on the true corner law

Fix a table $D$ of order $n$ and a label orientation, say $Z$. Use a directed crossing move between $(x,y)$ and $(u,v)$ when $(x,v),(u,y)$ are occupied with the same label. We include repetitions. Take only moves with start in $D$. There are $\Delta$ of these, exactly the triangles on the three shadows of $D$. Indeed $(x,y)$ gives the $XY$ edge and the matched label gives the other two. Call the start label $s$. For any function $\phi:Z\to Z$ predict that the target is filled with label $\phi(s)$. A missing target is always an error. Let $B$ be the number of errors and $J_0$ the number of moves with both positions filled with the **same** label. Thus $J_0$ counts ordered intercalates including repetitions.

Uniformly for arbitrary sequences of tables and arbitrary predictors,
$$
                 B=o(n^3)\quad\Longrightarrow\quad
                          \Delta-J_0=o(n^3).                       \tag{1}
$$
In particular for each $\delta>0$ there is $c_\delta>0$ such that, if $\Delta-J_0\ge\delta n^3$, every predictor has at least $c_\delta n^3$ errors for large $n$. The same result holds for independent randomization given the starting label by taking a deterministic optimizer.

**Proof.** Call a move good if both it and its reverse are predicted correctly. At most $2B$ moves with filled start fail this condition. The forward-correct moves have filled ends and reversal is injective. For a good move $\phi^2(s)=s$. Write $L$ for the union of the two-cycles of $\phi$ and $D_L$ for the cells of $D$ with label in $L$.

If the conclusion fails, there are $\Omega(n^3)$ good moves starting in $D_L$. They form a mixed four-table test for $D_L$. Use the free indices $v,u,t$ where $t$ is the matched label. The auxiliary maps are
$$
       (v,t)\mapsto x\ \ (D(x,v)=t),\qquad
       (t,u)\mapsto y\ \ (D(u,y)=t),\qquad
       (u,v)\mapsto\phi(D_L(u,v)).
$$
The last is partial Latin since $\phi$ is one-to-one on $L$. These representations are distinct for distinct good moves. Hence there are $\Omega(n^3)$ edge-disjoint closed trails of length seven for $D_L$ starting at cells of $D_L$. All of their switches are also moves for $D$.

Delete the undirected edges underlying the at most $2B$ exceptions at filled starts. A surviving trail exists. Follow it from its specified start. Every next vertex is filled, since the current one is filled and the step is good. Its label is obtained by applying $\phi$ once. After seven steps the label differs from the original one, contradicting closure. This proves (1).

In fact the quantitative version uses only one call to the packing theorem. At $\Delta-J_0\ge\delta n^3$, either $B\ge\delta n^3/4$ or the representation density just used is at least $\delta/2$, and the packing size is at most $2B$.

## 2. A strict maximum over off-diagonal entries

Let
$$
       K(s,t)=n^{-2}\#\{\text{moves from label }s\text{ to label }t\}.
$$
This is the open $K_4$ matrix with the edge of axis $Z$ cut, in the normalization of [ambient joins §3](ambient-joins.md). The labels at the two resulting half-edges are $s,t$ and the other edge of the same colour is the matched label. Transposition has no effect, by reversal. In general $\sum_{s,t} K(s,t)/n\le\Delta/n^3$.

Use now $T,E,D,S$ as in ambient joins. Put $m_S=1/4$ for a single pivot, $1/8$ otherwise. By [ambient switches §3](ambient-switches.md), $\Delta/n^3\le m_S+o(1)$ in **every** orientation. There exists an absolute $\eta>0$ such that
$$
                      \frac1n\sum_s\max_{t\ne s} K(s,t)
                                      \le m_S-\eta+o(1).          \tag{2}
$$
Indeed, a maximizing predictor with no fixed point can only succeed on moves not counted by $J_0$. Either $\Delta-J_0<n^3/16$, or §1 costs $c_{1/16}n^3$ errors. Thus one may take $\eta=\min(1/16,c_{1/16})$. This is a loss on the whole row maximum, even if the maximizing labels were chosen separately for every row and have arbitrary multiplicities.

## 3. Gluing to any other open diagram

Suppose a connected properly axis-coloured cubic diagram contains a shore of a two-edge cut consisting of a $K_4$ with one edge removed. Require the two cut variables to have distinct values. The rest of the diagram may include parallel edges. Then
$$
             N^{\ne}_G(T)/n^g
                      \le (1-4\eta)\,2^{-b(G,S)}+o(1).             \tag{3}
$$
In particular **every injective count** of this type has a strict loss compared with the sharp raw bound.

Here is a precise justification of the needed complementary cap. Denote the other shore with its two ports by $W$. Decompose it into an open chain with nested children. Use the following recursion on the capped graph with oriented root edge $e$.

* If the capped graph has no two-edge cut, take it as the ported core.
* If a cut uses $e$, the two capped shores in series, each opened at its new cap, give the desired network.
* Otherwise choose a cut avoiding $e$, open the shore containing $e$ still at $e$, and insert the other shore opened at its cap on the new wire of the first shore. Recurse on both smaller capped graphs, tracking this wire through each substitution.

This is the rooted version of the decomposition in [Ramsey, ambient networks §2](ramsey/ambient-networks.md). The bounds in ambient joins §§2–5 hold for this presentation too. The replacement of simple-piece vertices by $D$ takes place on the **original closed diagram** before estimating open matrices. In particular all four vertices on the displayed shore use $D$. The open matrix for $W$ has column and row caps $2^{-B_W}$ after the allowed clipping, where $B_W$ counts its internal charges and excludes a possible port request. Closing against the displayed $K_4$ gives
$$
                  2^{-b(G,S)}=m_S 2^{-B_W}.
$$
Indeed treat this $K_4$ as the simple root, so a charge requested on the cut wire is already included. The equality also follows from the rank formula in ambient joins §7.

The normalized restricted count is bounded by
$$
         \frac1n\sum_{s\ne t} K(s,t)W(t,s)+o(1)
           \le 2^{-B_W}\frac1n\sum_s \max_{t\ne s}K(s,t)+o(1).
$$
Apply (2), noting $m_S\le1/4$. The proof uses no assumption of uniformity of the open entries and gives no optimal distinct-variable constant.

## 4. A limitation

The proof gives no transfer to the law conditioned on the target also being filled. The propagation argument has to exclude exits from $D$. Nor does (1) alone force a dense table to have a positive intercalate density. It is an obstruction to near-perfect prediction on the full law of occupied starts.
