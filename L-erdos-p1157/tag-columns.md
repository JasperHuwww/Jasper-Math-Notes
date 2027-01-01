# Forests on every added axis after all extensions

[PROOF, provisional hand proof] The order of introducing the tags does not restrict which of them can be used at the end. This note uses the two passes of [tag forests](tag-forests.md).

## 1. Statement

Fix $b\ge1$, put $R=3+b$, and take
$$
      q=64Rn,\qquad J=(64R+R^5+4R^3)n .
$$
Larger $J=O_R(n)$ also work. Give each entry $e$ of an arbitrary partial Latin table on three $n$-sets $b$ further names $t_1(e),\ldots,t_b(e)$ in separate parts of size $J$. There is an assignment to **all** entries with the following simultaneous properties.

1. The $R$-partite family is linear. Four distinct records have total deficit at most five, except on original Pasches where it is six. Every original witness has four different names in each new column.
2. In **each** new column, take any two distinct names and retain the records carrying either of them. Join two retained records if they meet on **any** of the other $R-1$ axes. The graph is a forest. In fact all these components may be required to have $O_R(\log(2n))$ vertices.
3. Given any prescribed $\exp(o(n^2))$ tests of modulus at most one on $M\times[J]^b$,
$$
  \max_\phi\left|\sum_{e\in M}\phi(e,t(e))-
           \sum_{e\in M}\mathbb E_{a\in[J]^b}\phi(e,a)\right|=o(n^2).    \tag{1}
$$
In particular all three-column projections other than the original have the power-one estimate of [crossing integrals §4](crossing-integrals.md) with cap one on parts padded to $J$. If a triple has $k>0$ new names the reference value at its old coordinates is the number of compatible original entries divided by $J^{k-1}$. These bounds follow by projecting (1) on the required catalogues.

For $b=1$ the smaller palette in [tag forests §1](tag-forests.md) suffices for the forest and comparison, without using the component size assertion. The constants for multiple columns are only convenient upper bounds.

## 2. Procedure

Process the columns in order. When adding column $j$, the previous family consists of whole records, including the three original axes. Halt on failure in an earlier column. Every name so far occurs on at most $n$ records by linearity and the original first axis. Form the graph $G$ on records by prohibiting all meetings and also the two disjoint endpoints of each $K_4$ minus an edge with five distinct pair intersections. Then
$$
                        \Delta(G)\le(R+R^5)n .
$$
For each of at most $R^5$ axis specifications with the missing endpoint fixed, choose the first of the middle vertices in at most $n$ ways. The second is determined by two prescribed coordinates, then so is the opposite endpoint. This deliberately overcounts. The argument in [tag forests §6](tag-forests.md) now applies one column at a time. In particular any original disjoint opposite pair that was prohibited and remains disjoint continues to be prohibited, since the original five meetings persist.

Use the same cutoff probability rule and two passes as there, now with $q$ above. Require properness for $G$ throughout. Also forbid the following cycles of the tested lengths, up to $K$ in the first pass and with no cutoff in the second.

* For the current column $j$ forbid two-coloured cycles in the previous meeting graph, using records already assigned in this column together with the proposed assignment.
* For every earlier new column $i$, forbid cycles alternating between two names of $i$, with meetings on any axis other than $i$, including the current column. Here **all** records are present, including blanks in $j$. A blank gives no new meeting. Test only cycles newly created by the proposal.

In the erasure step clear the current names on all vertices of all surviving forbidden cycles. For the second kind at least one meeting must be on the current column since the previous assignment had all the required forests. Erasure eliminates every surviving cycle and cannot create any. In the first pass the order is a fresh uniform permutation, in the second a fixed order restricted to blanks. As in tag forests, permit the blank outcome for the estimates.

The following convention applies to the whole trajectory, including earlier columns. Conditional on the column orders, any fixed list of equality classes of nonblank entry-attempt positions in their respective columns costs at most $q^{-(u-c)}$ for $u$ positions in $c$ classes. Orders are drawn independently beforehand. Regard all positions after an abort as blank. If we specify equalities of actual names at some stage of processing, we may sum over the two attempts at each position. In counting simultaneous witnesses a repeated entry in the same column at that stage uses the same attempt. No conditioning on subsequent successful completion is used.

## 3. Obstructions for the current column

Condition on a successful previous family. The proof of [tag forests §§3–4](tag-forests.md) applies with $R^l n^{l-2}$ in place of (2) there. In any possible alternating cycle its two meetings at each vertex are on different axes. Two bounds useful for the constants are as follows.

* The expected number of vertices to clear for this reason after pass one is $O_R(32^{-K})n^2$. The probability of any obstruction with length greater than $L=\lceil 20\log(2n)\rceil$ is $o(1)$, by the series with ratio $2Rn/q=1/32$.
* In an ordered list of $m=\lceil C_R\log(2n)\rceil$ certificates at a vertex, those with no reuse outside the root cost per extension at most
$$
       \sum_{l\ge4} R^l n^{l-2}2^{l-1}q^{-(l-3)}
                       =4R^3n/31 .
$$
For $k$ repeated vertices, $u=l-1-k$ new ones, the factor is bounded by $R^l(mL^2)^k n^{u-\max(1,k-1)}2^u q^{-(u-1)}$, summing to $o(n)$ when $k\ge1$. Thus with probability tending to one at most $R^3n$ graph-legal names are blocked for this reason at any insertion. Indeed otherwise one obtains at least $(R^3n-2m)^m$ lists by choosing each blocked colour outside both earlier colours, as in tag forests.

## 4. Paths using the previous names

Fix $i<j$ where $i$ is a new column. Consider any graph during column $j$, including partial assignments, using meetings outside $i$. At a vertex $e$ an additional graph-legal name in $j$ can create a two-coloured cycle for $i$ only by creating **one** of its two incident meetings there. The adjacent records cannot both meet $e$ on the new axis, as they have the same $i$-name. Removing that last meeting gives a simple path from $e$ of odd length at least three, alternating in $i$ and ending at a record whose present $j$-name blocks the proposal. We bound the number of such endpoints uniformly in $e$ and the processing stage.

First, with probability tending to one, every two-name component in column $i$ at every such stage has size $O_R(\log(2n))$. If there are $s+1$ vertices in a rooted subtree, specify a rooted ordered tree in at most $4^s$ ways and its meeting axes in at most $R^s$ ways. For $d$ edges meeting in nonoriginal axes (none equal to $i$) there are at most $n^2 n^{s+d}$ actual placements. Use $n$ choices on an old meeting, $n^2$ on a new one. The $i$-names cost at most $2^{s+1}q^{-(s-1)}$ for the two parity classes. The $d$ additional equalities cost at most $(4/q)^d$. Indeed at a vertex the incident tree edges must use distinct axes, by properness of the alternating names, so at each axis the edge tests are disjoint. The bound is valid for occurrence at any stage, by counting attempts. For $s$ a sufficiently large multiple of $\log(2n)$, the resulting bound $2q n^2(8Rn/q)^s=o(1)$ proves the assertion. This argument also applies with $i=j$ for the new component bound at the end of the column.

Call the resulting size cutoff $L'=O_R(\log(2n))$. At a fixed $e$, if more than $Rn$ endpoints are possible simultaneously, there are at least $(Rn-mL')^m$ ordered lists of $m$ endpoint paths of odd length $3$ to $L'$ with distinct **other** $i$-names. Choose a deterministic path per endpoint. Discarding each earlier other name loses at most $L'$ endpoints. As before we count the paths with their witnessing attempt choices. A repeated vertex must be in the parity class of $e$ and two repeated vertices cannot be consecutive.

Here is the bound for extending such a list. A path has length $l$, with $k$ repeated vertices besides $e$ and $u=l-k$ new vertices. There are $k$ nonempty intervening paths between successive fixed vertices, followed by a nonempty terminal segment. For specified meeting axes, if $d$ edges use nonoriginal axes, the placements of the new vertices number at most
$$
                              n^{u+d-k}.                            \tag{2}
$$
To see this for one intervening path with $v$ new vertices and $d'$ nonoriginal meetings, if $d'=0$ take $n^{v-1}$ choices by closing with two different prescribed axes. Otherwise break at the $d'$ nonoriginal meetings. The two end pieces grow from prescribed entries with at most $n$ choices per new vertex. Each of the $d'-1$ unanchored pieces costs one extra factor $n$ to start. For the terminal segment just grow forward. This proves (2), also when an end piece is empty.

The root's $i$-attempt may be prescribed once with a factor two. Each path costs at most $2^u q^{-(u-1)}$ for the $i$-attempts. Only one new equality class, the other name, can start. Each nonoriginal meeting costs at most $4/q$ in addition. To justify this in the presence of overlaps, each meeting involves at least one new vertex, and the same axis is never used twice at that vertex in the path. Thus each additional equality introduces at least one new position and increases the number of positions minus classes by one. Attempts at any previously used positions are unchanged. This counting works over the whole list even though the times of assignment and the path choices are dependent.

After summing over at most $R^l$ specifications and the choices of repeated vertices, the extension cost for $k=0$ is at most
$$
                   2Rn\sum_{l\ge3}(2Rn/q)^{l-1}<Rn/100 .
$$
For $k\ge1$ it is at most
$$
           R^l(m(L')^2)^k n^{u-k}2^u q^{-(u-1)}
$$
per pair $l,k$, since $(4n/q)^d\le1$. This sums to $o(n)$ by the geometric factors $2Rn/q$ and $Rm(L')^2/n$. Hence the expected number of lists is at most $2(Rn/10)^m$ for large $n$. Comparing with the lower bound and summing over roots and the bounded number of columns proves the endpoint bound with probability tending to one, simultaneously at all processing stages.

Finally, every surviving earlier-colour cycle requiring erasure after the first pass contains a $j$ meeting. Root it there and use the same path count for $k=0$, then impose the closing equality in column $j$ at cost at most $4/q$. The two incident axes differ at each end, so both closing positions are fresh in that column along the path. Include a factor equal to the cycle length to pay for all vertices touched. The expected number erased for this reason is $O_R((K+1)32^{-K})n^2$.

## 5. Completing the comparison

The graph bans, §3 and the $i<j$ bounds in §4 together cost at most
$$
          (R+R^5+R^3+R^2)n\le J-q
$$
at every attempt with probability tending to one. In particular no unexpected blank occurs. For each fixed cutoff, the expected fraction on the $n^2$ scale cleared for repair over the bounded number of columns is $O_R((K+1)32^{-K})$. These assertions use unconditional counts, including the convention of stopping at a failed column.

For concentration in column $j$, condition only on the previous successful family, before the first pass in $j$. Inequality (5) of [tag forests](tag-forests.md) holds with constant depending on $R,K,J/n$. Its proof for graph bans and alternating cycles in $j$ is unchanged. For column $i<j$ consider a difference in a cycle ban at an unprocessed $v$, for a proposal legal on graph neighbours in both histories. An alternating cycle newly closed in one history must contain a changed record $f\ne v$ on some meeting in $j$, or the same cycle would also be newly closed in the other history. The $i$-name of $f$ is fixed. Choose the other $i$-name, the length, and relative positions in $O_K(J)$ ways. Grow both paths from $f$ avoiding $v$. Each step has at most $R$ choices since the next $i$-name and a meeting coordinate pin the record, even on a current $j$ meeting in this partial history. Exactly one meeting at $v$ is in $j$. Its opposite neighbour at $v$ pins $v$ with the known $i$-name and a previous coordinate. The $j$ neighbour pins the proposed value. This proves the claimed bound after summing over $i$ and $f$.

The exposure proof now applies conditionally with uniform constants. Given the earlier columns, every nonblank first-pass name is uniform by current palette symmetry. The conditional expectation error against uniform is bounded by the conditional expected number of blanks, which is $o(n^2)$ in probability by the **unconditional** no-blank estimate and Markov. This step needs no uniform success assertion on atypical previous columns. For each $\phi$ of (1), at step $j$ use the function with earlier names substituted and later names integrated independently. The conditional list size is unchanged. Telescope these comparisons, pay the total number of repair changes twice, and take $K$ to infinity sufficiently slowly as in tag forests §5. This proves all assertions with probability tending to one.

## 6. Consequences and limits

For any two names in any appended column, let $U$ be a nonempty sublist of their records, $c$ the number of components on $U$ after ignoring the chosen column. No other vertex occurs more than twice, and distinct edges of the forest represent distinct shared vertices. Consequently the span outside the chosen column is **exactly**
$$
                           (R-2)|U|+c .
$$
For $R=4$ the entire restriction to any two tags is thus a union of loose trees on the original parts. Each such pair admits arbitrary prescribed group products on its records by assigning values to the original vertices. Root each tree and process parents before children. At most one value in a record has already been assigned, so one can fill the others to attain the specified product in any fixed coordinate order, even over a noncommutative group. The assignments may depend on the pair of tags.

For each fixed $b$, BES is equivalent to forcing a witness in the original projection at positive density in families satisfying §§1–5, including the comparison for prescribed catalogues. Indeed a free sequence extends with positive density at fixed order ratio, and a witness in a projection is a witness on that projected table. At four-record deficit at most five any such witness on the original axes is on exactly seven points. The all-pairs forest assertion does not force the original projection to satisfy (H). The odd cyclic and circle inputs in [crossing extension §§8–9](crossing-extension.md) remain available at this larger order ratio. Their witnesses in the original projection survive with exactly the same multiplicities.
