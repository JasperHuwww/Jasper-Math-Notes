# Prescribed cycles of the relabelling and packings of oriented stars

[PROOF, provisional hand proof] The price argument of [crossing trades](crossing-trades.md) has a stronger version. One can prescribe the cycle length of **every** partial permutation there. We combine the three separate capacity constraints with the oriented patterns of [oriented stars](oriented-stars.md). All the estimates below work at arbitrary density.

## 1. Statement

Use an order-$n$ partial Latin table with occupied set $E$ and board $D$. Fix $k\ge2$ and an oriented simple graph $J$ on $[k]$ with $m\ge1$ arcs. There are no loops or opposite arcs. Fix a colouring of the cells of $E$ by at most $l$ colours, with $l$ bounded. One copy consists of
* $k$ distinct arms $(x_i,y_i)$ of one common label $s$ and colour,
* for every arc $i\to j$, an occupied **source** $(x_i,y_j)$ and the corresponding **target** $(x_j,y_i)$ on the board.

The $m$ labels completing the sources can be required to be distinct within the copy. They need not be the same colour as the arms. Require that throughout a packing the arms are all distinct, the sources are all distinct, and the targets are all distinct. These are three separate capacity constraints.

Put $M=\max(k,m)$. For every fixed $\epsilon>0$ there is $c=c(J,l,\epsilon)>0$ such that even after deleting any $cn^{k+1}$ labelled copies a packing of at least
$$
                         |E|/M-\epsilon n^2                        \tag{1}
$$
copies exists, for all sufficiently large $n$. Necessarily $|E|/M$ is an upper bound. If $Q^\circ=o(n^3)$ at this pivot, **all** targets can be required to be holes. Indeed any specified arc with both positions occupied costs at most $Q^\circ n^{k-2}$ copies. The count excludes loops. No assumption on ordinary octahedra is needed.

In particular take a directed cycle of length $k\ge3$. Then the label injections $\pi_s$ of [crossing trades §7](crossing-trades.md) can be taken to be permutations of subsets of $D_s$, consisting entirely of $k$-cycles. The occupied and hole tables have **identical** row-label and column-label shadows, since the used domain and range are identical at each label. Each covers all but $o(n^2)$ of the respective original incidences, taking a slow diagonal in $\epsilon$. For $k=3$ each cycle has its three original positions, three new occupied positions and three holes partitioning its entire three-by-three block. Different blocks can overlap across roles.

## 2. A price bound for copies

Price each arm by $b$ on $E$, each source by $a$ on $E$ and each target by $q$ on $D$. Use nonnegative prices truncated at one. Suppose
$$
         \Pi=\sum_E(a+b)+\sum_D q\le |E|/M-\delta n^2              \tag{2}
$$
for fixed $0<\delta<1/M$. We will find at least $\kappa n^{k+1}$ labelled copies whose total price is at most $1-\kappa$, for some $\kappa>0$ depending only on the fixed parameters.

Put
$$
 g=(1/m-a-(k/m)b)_+\,1_E,\qquad h=\delta/2.
$$
The sum of $g-q$ is at least $\delta n^2$, because $m\sum a+k\sum b+m\sum q\le M\Pi$. Let $\omega=hm/(64k)$. Bin the arms by $(\lfloor b/\omega\rfloor,\text{colour})$ in that order. Write $I_1,\ldots,I_L$ for the indicators of these classes and put $\gamma=h/(32L)$. For each class $i$ let $b_i$ be the lower endpoint of its price bin and set
$$
             G_i=g\sum_{j\ge i}I_j .
$$
For an arm pair in class $i$, if
$$
               G_i(x,y)-q(u,v)\ge h/8                             \tag{3}
$$
with source $(x,y)$ and target $(u,v)$, then the source is occupied, with price satisfying
$$
               a(x,y)+q(u,v)\le1/m-(k/m)b_i-h/8 .
$$
Thus any pattern with arms in class $i$ and (3) on each arc has price at most $1-mh/8+k\omega\le1-mh/16$. It remains to find the directed pattern under the paired test (3).

## 3. Uniformly many allowed arcs on large subsets

Put $\Delta=h/8$, $\theta=(\Delta/4)^k/(8k)$, $\rho=\gamma h^2/(64L)$ and $\tau=\Delta\theta^2\rho^3/1000$. Apply the simultaneous two-partition argument of [crossing trades §3](crossing-trades.md) to
$$
                    g-q,\ q,\ I_1,\ldots,I_L,\ G_1,\ldots,G_L
$$
with the above $\delta,h,\tau$. Let $B$ be the bounded number of starting classes and $U$ a row class of size $r\ge\delta n/(4B)$ with total coarse-to-fine absolute error at most $\tau rn$ and mean of $g-q$ at least $h$. Write $P$ for the coarse average on $U$, separately per column. For each tested function the cut error after refinement is at most $\tau(\delta/(4B))^2 n^2$.

At least $hn/2$ columns have $P(g-q)\ge h/2$. For each such column choose the first $i$ with $P I_i\ge\gamma$. This exists since $g\le1_E$. Then $P G_i-Pq\ge h/2-L\gamma$. Also bin $Pq$ in intervals of width $h/16$ in $[0,1]$. There are at most $32/h$ such bins. On a common column set $V$ of size at least $h^2 n/(64L)$, both $i$ and this bin are the same. In particular
$$
                       \inf_V P G_i-\sup_V Pq\ge 3h/8.              \tag{4}
$$
Controlling the column variation of $Pq$ is needed because the two tests use opposite rectangles.

Take the matchings restricted to class $i$ in $U\times V$, writing $A_s$ for the row sets and $C_s=M_s A_s$ for the column sets. Then $\sum_s |A_s|\ge\rho rn$. At least $\rho n/2$ labels have $d_s=|A_s|\ge\rho r/2$. For each of these labels consider the maximum over $I,J'\subseteq A_s$ of the absolute errors in replacing
$$
   \sum_{x\in I,u\in J'} \Big(G_i(x,M_s u)-q(u,M_s x)\Big)
$$
by the corresponding expression with $P G_i,Pq$. The sum of the maxima over labels is at most $3\tau r^2 n$. There are two cut errors per label and the remaining absolute errors cost at most $\tau r^2n$ since each column is used at most $r$ times.

All but at most
$$
         {3\tau r^2 n\over \Delta\theta^2(\rho r/2)^2}
                         <\rho n/4
$$
of the large labels thus have maximal error at most $\Delta\theta^2 d_s^2$. For any such label, on every $I,J'$ of sizes at least $\theta d_s$ the mean of the displayed difference is at least $3h/8-\Delta=h/4$. Since the difference is at most one, a fraction at least $h/8=\Delta$ satisfies (3). We may include loops in this density calculation. Only distinct vertices are used next.

## 4. Choosing a pattern

For these labels the directed relation (3) thus has density at least $\Delta$ between any two subsets of relative sizes at least $\theta$. It contains at least $c_{k,\Delta}d_s^k$ ordered copies of $J$. To see this keep a candidate set for each future vertex, initially all $d_s$ indices. When selecting a vertex, for each future neighbour all but fewer than $\theta d_s$ choices have the required in-degree or out-degree at least $\Delta/2$ times that neighbour's current set size. Otherwise the two sets violate the density condition. Keep those neighbours and discard the chosen index from all future sets. For large $n$ each set retains at least a factor $\Delta/4$ at each step. Thus at least $(\Delta/4)^k d_s/2$ choices are available at every step. Opposite arcs would require joint in- and out-neighbours and the argument would cease to apply.

This gives $\Omega(n^{k+1})$ copies since $r/n$ is bounded below. Coincident source labels cost $O_J(n^k)$. For two different arcs choose one endpoint belonging to just the first arc. Fix $s$ and all other arms. The second arc determines its label, and the first then pins the remaining arm by Latin uniqueness. The label $s$ itself never completes a source. This proves §2.

## 5. Rounding with bounded pair loads

Use three vertex classes for arms, sources and targets. Each labelled copy is a hyperedge of size $d=k+2m$. Parallel hyperedges are permitted. Deleting at most $\kappa n^{k+1}/2$ labelled copies still leaves total positive price deficit at least $\kappa^2 n^{k+1}/2$ whenever (2) holds. The box-separation argument of [crossing trades §5](crossing-trades.md) gives fractional weights at most $2/(\kappa^2 n^{k-1})$, loads at most one, and total at least $|E|/M-\delta n^2$.

Any two distinct vertices have joint load $O_{J,\kappa}(1/n)$. To see this, fix their slots within a copy. We need at most $O(n^{k-2})$ completions.
* Two arms fix the label and two indices' worth of arm data. One arm and one cross also fix the label and at least two arms, since each cross specifies both its endpoint arms at fixed label.
* A source and target from the same arc determine both arm cells and hence the label.
* Crosses belonging to distinct arcs specify at least three arms for each fixed label, since the unordered pairs are different. Allow the $n$ choices of label. This case needs $k\ge3$.

Use the rounding of [crossing trades §6](crossing-trades.md) with the following update. Write $\xi=o(1)$ for the maximum of the pair loads and single edge weights. For bounded $S$, the sum of weights on edges meeting $S$ at least twice is at most $\binom{|S|}2\xi$. Thus the joint survival formula still has relative error $O_d(\xi)$, by taking logs. In the conditional variance at a vertex $v$, two incident edges sharing no other vertex still have covariance $O_d(\xi)$. For each given incident edge $e$ the sum of weights of those sharing a further vertex with $e$ is at most $(d-1)\xi$. Their covariance can be bounded by one. The total weighted variance remains $O_d(\xi)$. Pair loads grow by at most the same fixed rescaling factor as individual weights per round. All remaining arguments apply verbatim, choosing $\delta<\epsilon/2$ and a rounding loss at most $\epsilon n^2/2$. This proves (1).

## 6. Many choices of the new labels

For a fixed cycle length $k\ge3$, let $\mathscr L$ consist of the occupied relabellings arising from such packings of cycles, retaining the new label at each source and leaving all other cells blank. We allow any fixed bounded arm colouring. If $Q^\circ=o(n^3)$ we require the targets to be holes. For each fixed $\epsilon>0$ the number of these relabellings with at least $|E|-\epsilon n^2$ entries is at least
$$
          \exp\left((1-1/k)(|E|-\epsilon n^2)\log n
                               - O_{k,l,\epsilon}(n^2)\right) .    \tag{8}
$$
This bound also holds without the $Q^\circ$ assumption if targets on the entire board are allowed.

In §5 choose the fractional weights and fixed-round rounding parameters with expected packing size at least $|E|/k-\epsilon n^2/(2k)$. Since $|E|/k$ is an upper bound, the desired event has probability at least $1/2$. In each round each copy's proposal probability is bounded by $C_{k,l,\epsilon} n^{1-k}$, uniformly in the history. Use a fresh independent uniform random variable for each labelled copy in each round to decide its proposal. Thus any specified $j$ distinct labelled copies are all selected with probability at most $(C'_{k,l,\epsilon} n^{1-k})^j$, by requiring that their independent variables fall below this bound in some round. This estimate does not need independence of the acceptances.

The occupied relabelling and the original table determine all the directed cycles. A new source $(x,y)$ of label $s$ specifies the successor $M_s^{-1}y$ of $x$. Each cycle has at most $k$ choices of its starting slot. Hence a prescribed output of size $kj$ has probability at most $(k C'_{k,l,\epsilon} n^{1-k})^j$. The same recovery works from the target table, by tracing the inverse cycles. Summing probabilities proves (8) for either output separately. The bound is trivial when the requested size is nonpositive.

For a **fixed** $\epsilon>0$ we can alternatively require at least $(|E|-\epsilon n^2)/k$ cycles while excluding individual source-label assignments on any lists of at most $\alpha n$ labels per cell, where $\alpha=\alpha(k,l,\epsilon)>0$ is small enough. Each excluded assignment pins two arms at a fixed label and costs at most $k n^{k-2}$ copies. The identical argument applies to target lists, with both sets of exclusions imposed together if $\alpha$ is decreased. This uses only the deletion allowance in §1.

Increasing $k$ slowly and decreasing $\epsilon$ slowly along any sequence gives
$$
       \log|\mathscr L_{\rm near}|
                  = |E|\log n+o(n^2\log n)
$$
for the resulting near-complete relabellings, with one common length at each order. For the upper bound count the at most $2^{n^2}$ possible supports of size at most $|E|$ and at most $n^{|E|}$ label choices. This conclusion concerns the outputs of the construction. It imposes no upper bound on the number of witnesses in the new tables.
