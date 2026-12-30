# Opposite directions in the cut profiles of shared comparisons

[JOINT PROOF, provisional hand proof] The underlying packing argument is [symmetric centres](../symmetric-centres.md) and [component packing](component-packing.md). We show that its two directions can come from different edges. This strengthens the earlier conclusion about actual mutual selections. Throughout, $N=o(n^3)$ and the order-$n$ partial Latin host is in the half regime.

## 1. Statement

Use an arbitrary directed selector $D(i,k)$ satisfying, up to $o(n^3)$ total failures,
$$
       f(x,k)=c_i(x)s_{ik}h(k,P_i x)
                   \qquad (x\in A_i,\ D(i,k)=1).                  \tag{1}
$$
Neither scalar sign class needs to be removed. Take $0\le P\le1$ with
$$
     \|D-P\|_\square=o(1),\qquad
     \lim_{l\to\infty}\limsup_n\|P-P^{[l]}\|_1=0,                 \tag{2}
$$
where $P^{[l]}$ have boundedly many row and column types at each fixed $l$ and values in $[0,1]$. Such arrays exist on subsequences by [angular blocks §2](angular-blocks.md). All norms here use probability, and we may use the cut norm against signed factors bounded by one. Then
$$
          \mathbb E_{i,k} P(i,k)P(k,i)=o(1).                       \tag{3}
$$
This has content even for an actual oriented graph, where the corresponding product with $D$ is identically zero. In particular
$$
  \sup_{U,V\subseteq Y}
     \mathbb E_{i,k}1_U(i)1_V(k)
        \big(D(i,k)+D(k,i)-1/2\big)\le o(1).                      \tag{4}
$$
The probabilities on the left retain the original denominators.

## 2. Selecting a symmetric profile, without selecting mutual edges

Suppose (3) fails and pass to a positive lower bound. Independently retain the ordered pairs of $D$ with probabilities $P(k,i)$. The resulting directed selector $L$ can be taken cut-close to the symmetric profile $R(i,k)=P(i,k)P(k,i)$. Indeed $(D-P)P^\top$ with entrywise multiplication has vanishing cut norm by replacing $P^\top$ by a fixed coarse version in (2), paying the $L^1$ error, and summing the boundedly many cut errors before taking $l$ large. Independent rounding changes cut norm by $o(1)$ for some outcome. For example, the exponential bound for independent centred summands of range at most one gives failure probability at most $2\exp(-2 n^{10/3}/n^2)$ for a fixed rectangle at counting tolerance $n^{5/3}$. Sum over at most $4^n$ rectangles. The retained comparisons still satisfy (1). Products of fixed coarse approximations give (2) for $R$.

Trim the symmetric **profile** to minimum weighted degree $\delta n$ on a positive set $Y_0$ by repeatedly deleting smaller degrees at cost at most $2\delta n^2$. Choose $\delta>0$ small enough to retain positive mass. Restrict $L$ to the same square and zero-pad both arrays. Their cut discrepancy remains negligible, and restricting the coarse arrays to the same square retains compact approximation. In particular the row and column degrees of $L$ both differ from the profile degrees by $o(1)$ in normalized $L^1$.

## 3. Where direction matters in packing

Here are the changes to [symmetric centres §§2–5](../symmetric-centres.md). We specify the directed incidences used at every step. Write
$$
        J_k^R(x,z)=\sum_j E(x,j,z)R(j,k)
$$
and similarly with $L$. Incoming always means that the moving matching label $j$ selects the fixed probe $k$.

1. Choose paired component partitions for incoming $J_k^R$ with macroscopic expansion, as in symmetric centres §2. That construction until pruning only uses $R$: the two cuts give the margins, a sparse two-step cut splits a part by assigning each symbol to the larger received mass, and each limiting nonempty part has size at least $\delta$ by the ambient cut. Outside an arbitrarily small fixed mass, group the probes by a bounded net of close columns, so each group has one common partition with uniform expansion and negligible spill. For clarity, two close columns have a minimum of mass at least $\delta/2$, so the joint refinement has each positive part of size at least $\delta/2$. Such a nontrivial split contradicts expansion of one of the columns by the two-step $L^1$ bound. This is the same uniform selection with fixed positive cut thresholds as there.
2. Choose two groups bearing positive $R$ mass between them, allowing two copies. Prune their bipartite **profile** to minimum cross degree $2\gamma n$ for sufficiently small $\gamma>0$. By cut closeness in both directions, after discarding $o(n)$ vertices per side each vertex has both incoming and outgoing $L$ degree at least $\gamma n$ across, using the symmetry of $R$. Write $A,B$ for the final sides. The full trimmed $L,R$ of §2 are used for walks. For any one fixed representative partition on side $A$, let $e_j$ count the off-block edges of matching $j$ divided by $n$. Then
$$
 \mathbb E_{i,j}1_A(i)L(j,i)e_j=o(1),\qquad
 \mathbb E_{i,j}1_A(i)L(i,j)e_j=o(1).                              \tag{5}
$$
Indeed replace $L$ by $R$ against the indicated rectangle weights in both sums, use symmetry of $R$, then the common off-block bound. The same holds for side $B$. Delete a further $o(n)$ labels for uniform individual comparison and flip errors in the needed roles, and uniform individual errors in (5), reducing $\gamma$ if necessary. Thus (5) holds separately for each direction, even if their actual neighbour sets are disjoint.
3. Choose the minimum $M$ of the column covering numbers over both sides and their row parts, at the fixed small radius and fixed covered mass of symmetric centres §4. Suppose it is attained on $A,U$ with paired symbol part $V$. Within one ball, split by a maximal set of labels with pairwise **incoming** overlaps from $B$ below $\sigma n$, $\sigma=\gamma^2/2$. Cauchy bounds the number by $2/\gamma^2$. The distance-gap argument of symmetric centres §3 uses two comparisons at the same pivot $j\in B$, namely $L(j,i)=L(j,i')=1$, and the incoming version of (5). The $c_j$ cancel. Small fixed ball radius therefore upgrades to vanishing diameter relative to each reference on $U$ for the $f$ columns, and up to an individual sign on $V$ for $h$. No outgoing overlap was used.
4. For a reference $i$ take $S_i=\{k\in B:L(i,k)=1\}$, now using **outgoing** neighbours. On all of $S_i$ the comparison extends to each group member $i'$ with the scalar row of $i$ and centre $c_i$ times the individual sign. On common active rows the row flips at $i,k$ and $i',k$ give $h(k,P_{i'}x)=-h(i',P_k x)$ and the corresponding identity with $i$. Use the outgoing estimate of (5) to put $P_k x$ in $V$, so closeness of the two $h$ rows works. The $f$ closeness costs $o(n)$ rows. The remaining missing positions follow by the two cut sums on the fixed $S_i$ with the common scalar multiplier as in symmetric centres (5). This uses no comparison with $i$ as probe of $k$.
5. The smoothing and tensor argument of symmetric centres §§4–5 now has the very same inputs. Discard groups of size below a sufficiently small fixed multiple of $n/M$. Positive covered mass remains. Average their matching labels with the extended row signs, using the common outgoing strips. The weighted grid trace is $o(M)$ by the column diameter on $U$. The common output space and product estimate there give a strip $S\subseteq B$ of size at least $\gamma n$ on which the rows in $U$ have an $o(M)$-ball cover to arbitrary fixed accuracy after an arbitrarily small fixed loss. The sparse frames use (1) on the original full host. In the last angular return at a fresh $t$, propagate the seed $T_t S$ on the opposite side by the full **incoming** walks of $L$ at a probe $k\in B$. The common-seed approximation [angular blocks (2)](angular-blocks.md) applies because of (2) for $R$ and cut closeness, without symmetry of $L$. The seed is fixed independently of $k$ at fixed $t$. Expansion and the signed operator net in symmetric centres §5 therefore cover the prescribed positive mass of columns on a $B$ part by $o(M)$ balls at the original radius. This contradicts minimality.

This proves (3). For (4), the rectangle cap [comparison parity (3)](../comparison-parity.md) implies $\mathbb E(P-1/2)_+=o(1)$ using the fixed coarse approximants as tests and then (2). Also $\mathbb E\min(P,P^\top)\le(\mathbb E PP^\top)^{1/2}=o(1)$. Thus $\mathbb E(P+P^\top-1/2)_+=o(1)$, giving (4) by cut approximation.

## 4. Conditional selections

For two choices of actual comparisons with profiles $P_1,P_2$ on the same host we have $\mathbb E P_1(i,k)P_2(k,i)=o(1)$. Otherwise partition the pivots into two sets retaining a positive fraction of this mass from the first to the second. Independent fair bits retain a quarter in expectation away from loops. Use the first choice on the first set and the second elsewhere. Its profile is the same splice of $P_1,P_2$, satisfying (2) by restricting each term. This contradicts (3).

For conditional selection probabilities $\Lambda$ from auxiliary data at each uniform pivot, with vanishing full comparison error, (3) and (4) still hold for a profile $P$ of $\Lambda$ satisfying (2). Fix a positive integer $r$ and draw $r$ choices of the whole assignment, independently, allowing arbitrary coupling between different pivots within one draw if the marginals are correct. For their selectors $D_j$ write $\bar D=r^{-1}\sum D_j$. Then $\mathbb E\|\bar D-\Lambda\|_2^2\le1/(4r)$. Choose outcomes with all $r$ actual errors vanishing and $\|\bar D-\Lambda\|_2\le1/\sqrt r$ by Markov. On further subsequences take profiles $P_j$ for each and average to $\bar P$. For fixed $r$ the preceding splice argument gives $\mathbb E\bar P(i,k)\bar P(k,i)=o(1)$. Moreover
$$
      \|\bar P-P\|_2^2
       =\langle \bar P-P,\bar D-\Lambda\rangle+o(1)
       \le \|\bar P-P\|_2/\sqrt r+o(1).
$$
Indeed approximate the first factor at any fixed coarse level before testing cut errors. Thus the limsup of the desired product for $P$ is at most $2/\sqrt r$. Send $r$ to infinity. A single random choice per pivot would not in general be cut-close to its mean.

## 5. A strict bound below three sixteenths

There exists an absolute $\eta>0$ such that even with arbitrary shared row signs and arbitrary scalar signs as in (1),
$$
                       \limsup_n \mathbb E D\le 3/16-\eta.          \tag{6}
$$
This bounds the probability of near-perfect signed comparisons, not the edge density of the partial Latin square. It is enough to argue for deterministic assignments by maximizing selected mass minus a slowly diverging multiple of the normalized error at each pivot.

Suppose along a subsequence the mean tends to a limit at least $3/16$. Since $3/16>1/6$, a positive fraction of probes have degree above $1/6$ by a fixed amount. By [angular blocks §§3–4](angular-blocks.md), one typical such probe has exactly two components. The odd-image test for those components, in probability over all dense outgoing strips, gives equal-size classes $Y_1,\ldots,Y_q$ for a fixed $q\ge2$ with almost every outgoing strip contained up to negligible error in a single class. Indeed otherwise choose a dense violating strip sequence satisfying all the fixed length tests by diagonal selection, contradicting the last assertion of §4 there. Delete a vanishing fraction of entries in total and assign each pivot a target class, arbitrary in the empty case. This use of the angular result is before any symmetrization in its §5.

For $q\ge3$ sum the half rectangle bound over pivot sets with common target to get at most $1/(2q)\le1/6$. For $q=2$ call the classes $A,B$. Let $a,b$ be the limiting fractions of pivots in $A,B$ respectively assigned to the **other** class. Think of two independent uniform labels. The fraction of ordered pairs allowing neither direction is
$$
         \frac{a^2+b^2+2(1-a)(1-b)}4
                       =\frac{1+(a+b-1)^2}4 .
$$
Inside a class both pivots must target the other class. Across classes both must target their own. Partition the ordered pairs into the sixteen rectangles specified by the class and assignment of each endpoint. On the allowed rectangles apply (4). Dividing by two to undo the sum of orientations yields
$$
           \limsup\mathbb E D
                \le\frac{3-(a+b-1)^2}{16}\le\frac3{16}.           \tag{7}
$$
Exactly one direction is allowed for pairs with different own-vs-other choices in a common class, and for pairs with different choices across classes. Thus this probability equals $(a+b)(2-a-b)/2$. At equality in (7) it is $1/2$. Some fixed positive-area rectangle therefore permits just one direction. On this rectangle use [comparison saturation (1)](../comparison-saturation.md) in that direction, gaining a fixed positive amount over (4). This excludes equality. A diagonal choice of instances of increasing order with normalized host and comparison errors tending to zero gives the absolute gap in (6). No numerical value for $\eta$ is claimed.

## 6. Finite checks

[DATA] [check_directed_support.py](check_directed_support.py), seed 1157279, checked 3,336 profile entries, 2,304 directional spill inequalities and 6,048 splices. The four-type counts of §5 were tested on 12,528 assignments of the two cross fractions with denominators up to 32, including 560 extremal assignments. This tests the finite estimates only. The component choice, comparison extension and covering steps use the cited hand proofs.

