# Relative half bound over Latin bases with a density theorem

[PROOF, provisional hand proof] A separate transfer for a general Latin base. The hypothesis on the base is a positive-density square theorem in one orientation. The additional hypothesis on the individual tables can be weakened to a condition just on the part of their mass above half. We quantify the obstruction even without that hypothesis. For a group base and adaptive tests [lifted action cap](lifted-action-cap.md) needs no local hypothesis. The [common partition argument](clipped-lifts.md#7-a-common-label-partition-in-the-global-case) also makes the label pieces below common to all cells with that base label.

## 1. Statement

Let $B$ be a full Latin table of order $m$. Let $T$ be a partial table on three sets of $n=mb$ vertices with maps to the three base parts, all fibres of size $b$. Every occupied cell above $(i,j)$ has its label above $B(i,j)$. Thus each base position has its own partial Latin table $T_{ij}$ of order $b$. Identify each fibre with $[b]$, allowing padding. The match convention is always the base label. Let $F$ be the indicator of the occupied cells of $T$, and $Q(T)$ the number of ordered pairs of occupied cells with the same label and both crosses occupied, including repetitions.

Suppose along a sequence $n\to\infty$ we have $Q(T)=o(n^3)$. Assume that for each fixed $\delta>0$ the base has
$$
     Q(B|_D)\ge c(\delta)m^3\qquad (|D|\ge\delta m^2),             \tag{1}
$$
where $c(\delta)>0$ is uniform along the sequence. We allow bounded bases. For any row and column restrictions $R,S$ on the actual inputs write
$$
  e_{ij}=\mathbb E_{x,y\in[b]}
       1_R(i,x)1_S(j,y)(F(i,x;j,y)-1/2),\qquad
  E=\mathbb E_{ij}(e_{ij})_+ .
$$

Here is a sufficient condition for $E=o(1)$ uniformly in $R,S$. For each $\epsilon>0$ there is $M<\infty$ such that for every fixed $k$, for all sufficiently late tables and any partitions of the three internal parts at each $(i,j)$ into at most $k$ pieces each, the total number of entries in boxes of density greater than $M$ is at most $\epsilon n^2$. The density used in this condition is
$$
       \frac{\#\{(x,y,z)\in T_{ij}\cap(X\times Y\times Z)\}}
                      {|X||Y||Z|/b}.                              \tag{2}
$$
Empty boxes are ignored. The partitions are allowed to depend on the base position. Only row partitions depending on $i$ and column partitions depending on $j$ are needed. The condition holds, for example, if the sum over the base cells of the largest absolute discrepancy from $|X||Y||Z|/b$ on boxes in a full ambient table is $o(n^2)$. It passes to arbitrary submarks. An upper discrepancy bound alone suffices for partial tables.

In particular, under this condition the mean positive excess above half of the individual cell densities is $o(1)$. If $|T|/n^2\to1/2$, the mean absolute deviation from half tends to zero as well. If a sequence satisfies (1) but violates this conclusion on the high side, §4 gives a necessary concentration with a specified mass. The local condition is not automatic. For growing binary additive tables, partition each of the three axes by a common quotient of size $2^d$ with $d$ fixed. All entries lie in boxes of density $2^d$, which may be arbitrarily large.

## 2. A finite partition keeping the base coordinates

A row partition refines the base rows into at most $k$ pieces each and similarly for columns. A matrix approximation $P$ is the average of $F$ on each resulting rectangle separately. For any fixed $\tau>0$ and positive function $\sigma(k)$ there is such a partition refining $R,S$, and a finer partition with average $P'$, satisfying
$$
 \mathbb E|P-P'|\le\tau,\qquad
 \left|\mathbb E_{i,x,j,y}
       (F-P')(i,x;j,y) a(i,x)d(j,y)w(i,j)\right|\le\sigma(k)    \tag{3}
$$
for every three $[0,1]$-valued masks. The coarse bound $k$ depends only on the chosen tolerances. Start with the two restrictions and their complements. At each stage fix the tolerance for the current number of pieces per fibre. A violation occurs on indicator factors by integration, and splitting by the two input sets captures the test product, since the base coordinates are always known. The energy increases by more than $\sigma(k)^2$ by orthogonal projection. After boundedly many splits the second test passes, with at most a doubling per split. If the first bound fails, start anew from the fine partition, paying more than $\tau^2$ energy. This gives the claimed bounds.

Fix a height $h>0$ and put $D=1_{\{P\ge1/2+h\}}$. Count ordered matched pairs of **actual** occupied ends under the extra condition that **all four** input positions, including the crosses, are in $D$. Denote their number by $T_0$. Then
$$
             2h T_0 \le Q(T) + 2(\tau+k^4\sigma(k))n^3 .        \tag{4}
$$
Indeed on every such pair the two cross indicators sum to at most one plus their product. Reverse the ends to have twice the same sum and replace the tested cross indicator by $P$. The change from $P'$ to $P$ costs at most $\tau n^3$ per cross since fixing the cross and the actual label recovers the ordered ends. For the other change fix the actual label and the four coarse piece indices of the two rows and two columns, numbering pieces locally within each base vertex. Given the tested row, the first matched end and its column are determined when they exist. Given the tested column, the other matched end and its row are determined. Existence and piece indices are separate row and column tests. The two missing base vertices are determined by the two tested base vertices and the base label, so the four $D$ conditions together are a function of the two tested base vertices. Thus (3) applies once per actual label and tuple of indices. This gives (4), including the repeated cases.

## 3. Sampling one position over each vertex

For a coarse row piece $X$ over $i$, a column piece $Y$ over $j$, and an actual label index $z$ over $s=B(i,j)$, put
$$
   u_{ijXY}(z)=\frac{\#\{(x,y)\in X\times Y:T_{ij}(x,y)=z\}}
                          {|X||Y|/b}.
$$
Its mean over $z$ is the coarse density $P_{ijXY}$. Define the bounded quantity
$$
       \Lambda=\mathbb E_{i,j,x,y,z}
          D(i,x;j,y)\min\{1,u_{ij,X_i(x),Y_j(y)}(z)\},           \tag{5}
$$
where $x,y,z$ are independent uniform internal indices and $X_i(x),Y_j(y)$ are their pieces on the inputs. If $\Lambda\ge\delta$ then
$$
                     T_0\ge \tfrac{\delta}{2}c(\delta/2)m^3 b^3
                                        -m^2 b^3 .               \tag{6}
$$
For each base row, column and label sample one independent uniform internal index. A base cell is selected when the corresponding $D$ is one and an independent uniform coin with parameter $\min\{1,u\}$ succeeds. The expected density is $\Lambda$, so with probability at least $\delta/2$ the density is at least $\delta/2$. Apply (1). Discard base repetitions at cost at most $m^2$.

For a fixed ordered base square with distinct ends, condition on the common sampled index of its matched label. The two matched positions have disjoint base inputs. The event that the four $D$ tests pass depends only on the four sampled input pieces. Drop the two cross coins. At each matched position with the specified pieces $X,Y$, the probability of drawing them and passing its coin is at most
$$
      \frac{|X||Y|}{b^2}u_{ijXY}(z)
                =\frac{\#\{(x,y)\in X\times Y:T_{ij}(x,y)=z\}}b .
$$
The two bounds multiply by independence of the input draws. Summing over the four pieces and averaging the common label index charges the survival probability to the actual count over this base square divided by $b^3$. This proves (6). In particular there is no factor depending on the number or the sizes of the pieces in its main term. The condition on both crosses in §2 is needed in this comparison.

## 4. A necessary local concentration

For every fixed $\epsilon>0$ there is $k_0=k_0(\epsilon,c)$ such that for every sufficiently late table and every $R,S$ we can partition the fibres as in §1 into at most $k_0$ pieces each and find a union of boxes of normalized volume at most $\epsilon$ containing at least
$$
                         (2E-\epsilon)n^2                         \tag{7}
$$
actual occupied cells, all lying in $R\times S$. Normalized volume means the average over the $m^2$ base positions of the fraction of $[b]^3$ used there. One can also require the base positions to have $e_{ij}>0$.

For bounded $m$ the original [half cap §1](half-cap.md) on each base rectangle gives $E=o(1)$ and the empty union suffices. For large $m$ fix $h=\delta=\min\{\epsilon/10,1/10\}$. In (3) take $\tau$ sufficiently small in terms of $h,\delta,c(\delta/2)$ and $\sigma(k)=\tau/k^4$. For $m\ge 4/(\delta c(\delta/2))$ and $Q(T)/n^3$ sufficiently small, (4) and (6) imply $\Lambda<\delta$. All smaller $m$ are covered by the bounded case.

Restrict to the cells of $R\times S$ with $e_{ij}>0$ and $D=1$. On this part the total $F$ mass in units $n^2$ is at least $2(E-h)$, since $P-1/2\le P/2$ and the omitted low rectangles contribute at most $h$ to the excess. For each such coarse rectangle take the label set $\{z:u_{ijXY}(z)>1\}$. The volume used is at most $\Lambda$ and the lost mass at most $\Lambda$ by (5). The label sets at each base position can all be represented by one partition there with at most $2^{k^2}$ parts, by common refinement. This proves (7).

Under the condition in §1 a union of boxes of normalized volume at most $\epsilon$ contains at most $(M\epsilon+\epsilon')n^2$ occupied entries, taking $M$ for the desired tail tolerance $\epsilon'$ before choosing $\epsilon$ and the resulting bound $k_0$. This proves $E=o(1)$. In fact any portion that is uniformly absolutely continuous in this sense can be deducted from the obstruction in (7). No assertion that all large Latin fibres satisfy the condition is needed.

Both uses of a fixed positive-density lower bound matter. The coins in (5) permit a lower bound independent of the coarse partition size. Replacing the coins by requiring a uniformly sampled triple to be an actual cell would lose a factor depending on $b$.

## 5. Checks

[Integer checker](code/check_codex_lifted_base_cap.py) uses 96 incomplete lifts of cyclic tables with independently relabelled local tables and unequal random coarse pieces. It checked the comparison with the two surviving coins on 308010 summands. The direct computation of matched pairs over distinct base ends with all four positions high gave the same 90026 pairs as multiplication of the two label sizes. It also checked the exact decomposition of the clipped mass in (5) into the volume at $u>1$ and the occupied mass at $u\le1$. These finite tests concern the counting identities only.
