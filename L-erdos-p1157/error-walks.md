# Moving disjoint error sets along walks of entry labels

[PROOF, provisional hand proof, 2026-12-29] This strengthens the multiplicity constraint in [binary six §12](binary-six.md). It uses the role $A$ of the six-cell relation and a finite walk lemma. There is no assumption of half density or of a vanishing reversal count. A second proof via [ball transport](transport-balls.md) removes the box hypothesis from the multiplicity, rectangle and sparse price conclusions by retaining the third arm. The first-arm estimate (8) and the coordinate estimate (12) use the couplings specific to this proof.

## 1. Statement

Let $E\subset X\times Y\times Z$ be partial Latin of order $n$, with $|E|\ge\delta n^2$ and $\min(C_X,C_Y,C_Z)=o(n^3)$. Give the vertices binary strings $U_x,V_t,W_r$ with any common nonnegative coordinate weights. Addition is XOR. Rescale the weights so that on every cell
$$
          |U_x+V_t+W_r|\le 1,\qquad
          |U_x+U_b|\ge6-\rho\quad(x\ne b),                       \tag{1}
$$
where $|\cdot|$ is weighted Hamming weight and $\rho\ge0$ tends to zero. Only $X$ requires separation. Allow positive weights of arbitrary total mass. Write $P_xt=r$ at a cell. In a triangle
$$
           (x,t,r),\ (x,c,d),\ (h,c,r)                           \tag{2}
$$
the outer triple is $(h,t,d)$. Its multiplicity is the number of these representations, at most $n$. Define
$$
   B=B(n,\rho)=\min_{k\in\mathbb N,\ k\ge1,\ 8192 k\rho\le1}
                           k(2n)^{2/k}.                          \tag{3}
$$
This is $n^{o(1)}$, and $O(\log n)$ when $\rho=O(1/\log n)$, in particular at exact equality. Indeed take $k$ of order $\min(\log(2n),1/(8192\rho))$ with the constant ensuring admissibility. All assertions involving (3) are for orders with a nonempty choice.

For every fixed $\zeta>0$ one may discard at most $\zeta n^2$ cells so that, for **every** $t,d$, there are at most $O_{\zeta,\delta}(B)$ possible $h$ in (2) in the remaining table. In fact only the first cell must be retained. The bound also holds if only the second cell must be retained. The lower bound on the number of records through a retained cell can depend on the given budget $\zeta$.

In the original table take any fractional sublist of triangles, with weights in $[0,1]$. Write $m$ for its **own** sum of weights at a tip. In full units $n^3$,
$$
      \lim_{\eta\downarrow0}\limsup_n
        n^{-3}\sum_{\text{list}}1_{\{m\le\eta n/B\}}=0,           \tag{4}
$$
where the sum uses the list weights, uniformly over the lists. In particular at the exact ratio the mass with $m=o(n/\log n)$ is negligible. This improves the bounded-multiplicity exclusion. Section 5 gives an additional consequence for actual rectangles.

## 2. Finite walk lemma

Write a string as its set of ones, with measure $\mu$ given by the coordinate weights. For entries $i,j$ write $D(i,j)$ for their set of disagreements. Suppose $S_a$ is a family of sets with
$$
   \mu(S_a)\le1,\qquad
   \mu(S_a\cap S_b)\le\rho/2\quad(a\ne b).
$$
For each $a$ there is a symmetric nonnegative matrix $P_a$ on the $n$ entries with row sums at most one. Every edge of $P_a$ satisfies
$$
  \mu(D(i,j))\le6,\qquad \mu(S_a\cap D(i,j))\ge3/4 .
$$
Let $\lambda_a=n^{-1}\sum_{ij}P_a(i,j)$, and $M=\sum_a\lambda_a$. Then for every admissible $k$ in (3),
$$
              M\le 8192 k(2n)^{2/k}.                             \tag{5}
$$
No relation between the coordinate dimension and $n$ is needed.

Assume $M\ge8192 k$, since otherwise the conclusion already holds. In $P=\sum_a P_a$ iteratively discard vertices of current row sum below $M/2$. Some vertices remain, since the total initial sum is $nM$ and each deletion costs less than $M$ by symmetry. On the remainder let $d(i)$ be the current degree. Use the stationary walk with distribution proportional to $d(i)$ and one-step probabilities $P_a(i,j)/d(i)$ for the joint choice of the next vertex and mark. At any vertex the mark law has atoms at most $2/M$. The reverse transition with marks is identical by symmetry.

For any law $p$ on marks of maximum atom $2/M$,
$$
    \int\Big(\sum_a p_a1_{S_a}\Big)^2\,d\mu\le \rho/2+2/M .
$$
Write $D_j,S_j^*$ for the change and marked set on step $j$ of a $k$-step walk. The union of changes on earlier steps has measure at most $6k$. Condition on the preceding walk, apply the last display and use Cauchy. The expected intersection of $S_j^*$ with this union is at most $\sqrt{6k(\rho/2+2/M)}$. For the later steps reverse the walk first, giving the very same bound. In particular
$$
   \mathbb E\sum_{j=1}^k
     \mu\big(S_j^*\cap\bigcup_{\ell\ne j} D_\ell\big)
         \le 2k\sqrt{6k(\rho/2+2/M)} < k/8 .                     \tag{6}
$$
This uses separate conditioning on the two sides. After conditioning on both endpoints of a step the mark bound need not hold.

The symmetric difference of all the $D_j$ is the change $D_*$ between the initial and final entries. If $\mu(S_j^*\cap D_*)<1/2$, the loss counted at step $j$ in (6) is greater than $1/4$. Thus with probability at least $1/2$ at least $\lceil k/2\rceil$ of the marks belong to the list
$$
                 \mathcal L(D_*)=\{a:\mu(S_a\cap D_*)\ge1/2\}.
$$
For $l=|\mathcal L(D_*)|$, Cauchy on $D_*$ gives $l^2/4\le 6k(l+\rho l^2/2)$, so $l\le25 k$. Given the initial vertex, take the union over at most $n$ proposed final vertices and at most $2^k$ choices of good slots. In each specified slot the forward probability of a mark in the proposed list is at most $50k/M$, conditionally on the prior history. The final vertex is only a guess, not a conditioning variable. We obtain
$$
               1/2\le n\,2^k(50k/M)^{k/2}.
$$
This implies $M\le200 k(2n)^{2/k}$ in this case and proves (5).

## 3. Couplings at one fixed arm

For $A=(x,t,r)$ let $w_A n^2$ be the number of ordered records with ten different underlying vertices across the three disjoint parts in the array
$$
  (x,t,r),\ (b,t,s),\ (x,c,d),\ (b,y,d),\ (h,c,r),\ (j,y,s).        \tag{7}
$$
We have $w_A\le1$ by choosing $b,d$. By [binary six §§4, 7](binary-six.md), for each $\zeta>0$ all but $\zeta n^2$ cells have $w_A\ge\kappa_{\delta,\zeta}>0$ for large orders. This is the only use of an asymptotic box hypothesis in the proof of (4). In particular $w_A$ always uses the original table.

Let $S_A$ be the support of $U_x+V_t+W_r$. The XOR of the six error sets in (7) is $D(h,j)$, of weight at least $6-\rho$. The other five sets have total weight at most five, whence
$$
                     \mu(S_A\cap D(h,j))\ge 1-\rho .
$$
For each $h,j$ count the records (7) at $A$ and divide by $n$. The resulting matrix has both marginals at most one. Indeed $h$ fixes $c$ using $r$, hence fixes $d$, leaving $b$. With $j,b$ fixed one recovers $s$ at $b,t$, then $y$ at $j,s$, then $d$ at $b,y$. Symmetrize by the average with the transpose. This gives the matrix required in §2 for $S_A$, with $\lambda_A=w_A$. Using the role of the single cell at $h$ instead would not give these two marginal bounds.

## 4. A weighted inequality at each key

For fixed $t,d$, write
$$
       s_h(t,d)=\max\{w_{(x,t,r)}:\ (2)\text{ holds}\},
$$
using zero on the empty set. Choose a maximizing triangle at every occurring $h$. For two different $h,j$ these two triangles have XOR of their six errors equal to $U_h+U_j$. Even without imposing ten distinct vertices, the total weight lost in cancellation is at most $\rho$. Every coordinate belonging to the two chosen first-arm errors incurs at least twice its weight in this loss. Hence their intersection has measure at most $\rho/2$. By §2 and the original couplings from §3,
$$
                \boxed{\quad\sum_h s_h(t,d)\le8192 B.\quad}        \tag{8}
$$
This inequality is finite, including for tables with many boxes or very low density. It uses no global upper bound on the number of bits. For the other arm interchange $Y,Z$ and $t,d$ throughout. A single deletion can serve both roles by splitting $\zeta$ into two budgets.

Delete the cells of first-arm weight below $\kappa_{\delta,\zeta}$ to obtain the uniform list bound. A fixed first cell is used by at most $n$ triangles, as $d$ determines the rest. The triangles omitted this way cost at most $\zeta n^3$. The rest of the sublist with $m\le\eta n/B$ costs at most $8192\eta n^3/\kappa_{\delta,\zeta}$ by (8), using the actual list multiplicity at each tip. First let $\eta$ decrease and then $\zeta$. Equivalently before thresholding, the sum of the sublist weights times $w_A/m$ over its positive occurrences is bounded by $8192 B n^2$.

## 5. Consequences at arbitrary positive density

All estimates here are under §1. The conclusion $B=O(\log n)$ will refer only to $\rho=O(1/\log n)$.

**Large multiplicity on thin supports.** Let $\mathcal F$ be any list of at least $\xi n^3$ triangles as in (2), allowing weights in $[0,1]$ in the mass requirement. Then
$$
          \sum m_{\mathcal F}^2\gg_{\delta,\xi} n^4/B .           \tag{9}
$$
This follows at once from (4). In fact one can retain $1-\eta$ of the mass, for any fixed $\eta>0$, on $O_{\eta,\xi,\delta}(Bn^2)$ tips with at most $O_{\eta,\xi,\delta}(B)$ first coordinates per pair $t,d$. One can enforce $O_{\eta,\xi,\delta}(B)$ candidates in **all three** projections on the same retained mass. Start with tolerance $\eta/2$. In either of the other projections, keys with more than $KB$ candidates now number $O_{\eta,\xi,\delta}(n^2/K)$. A fixed pair of outer vertices carries at most $n$ occurrences, by giving one internal vertex and using Latin uniqueness. Thus taking $K$ large enough pays for both further deletions. This is a trimming of occurrences, with no assertion that a cell deletion realizes that trimming.

**Rectangles.** For any subtable $D$ of positive density the number of ordered pairs of rectangles in $D$ having the same entry array satisfies
$$
                   \mathcal N_D\gg n^5/B^2                       \tag{10}
$$
in every orientation. Indeed take all genuine triangles in $D$, of count $\Omega(n^3)$ by triangle removal on its three shadows. The multiplicity at outer vertices uses the same triangle and outer vertices for any permutation of the parts. Thus (9) holds irrespective of the entry orientation in [prism overlaps (2)](prism-overlap.md), which gives (10). Repeated positions or coincidences among the four entries cost $O(n^4)$ as in that note, negligible here. The argument works also with arbitrary prior deletions to positive density. At $N=O(n^2)$ the [ordinary scarcity](ordinary-scarcity.md) upper bound is $o(n^5)$, compatible with (10).

For the local version, in a positive triangle list and up to any fixed small error in $n^3$ units, the occurrences have $\gg n/B$ partners at their tip with $\gg n/B^2$ alternatives and both overlaps $\gg n/B^2$ in [prism overlaps §§1–2](prism-overlap.md). Indeed use (4) first with cutoff $\eta n/B$. At overlap threshold $\theta=a/B^2$ the number of bad ordered pairs is at most $3\sqrt a\,n^4/B$ by (5) there. Thus the number of first records losing at least $\eta n/(2B)$ partners is at most $6\sqrt a\,n^3/\eta$. Choose $a$ after $\eta$. This uses an unweighted list. The implicit constants depend on the fixed tolerance.

**Gluing at a tip.** If $N=o(n^3)$, triangles not having all outer pairs missing may be discarded, losing $o(n^3)$. For every fixed $e=6$ or $e\ge9$, writing $h=\lfloor e/3\rfloor$, every positive-density subtable contains
$$
                 \Omega_e(n^3(n/B)^{h-1})                         \tag{11}
$$
different $e$-sets of cells on exactly $e+3$ vertices, with constants also depending on the densities. Apply [mixed incidence §§1–3](ramsey/mixed-incidence.md) with $M_0\gg n/B$ from (9). For multiples of three one may simply choose $h$ different representations of the same outer triple, whose $h$ internal vertices in each part are distinct by the Latin property. A given set determines its outer vertices and decomposition up to bounded multiplicity at fixed $e$. These constructions alone give no seven- or eight-edge assertion and need not contain any four-set on seven vertices.

## 6. A second use of the same walk inequality

For any group of well-rooted cells (role $A$ load at least $\kappa$) with first-arm errors of pairwise intersection at most $\rho/2$, its size is at most $8192 B/\kappa$, independently of the keys. The assertion follows by taking the individual matrices from §3. At $\rho=0$ a maximal pairwise disjoint family therefore has size $O_\kappa(\log n)$. The following integral version avoids any assertion that disjointness controls all moderate overlaps.

For each coordinate $i$ call it available at level $\beta$ if it admits a symmetric matrix on $X$ with row sums at most one, total at least $\beta n$, supported on pairs differing at $i$ and of distance at most six. If the weight of the coordinate is $w_i$, then
$$
                  \sum_{i\text{ available}} w_i
                         \le 16\log n/\beta .           \tag{12}
$$
Here the logarithm is natural. To prove this, reveal coordinates of a uniform $X$ label successively. Take independent exponential times of rate $w_i$ on available positive-weight coordinates, and reveal these bits in time order until time $1/6$. For an available $i$, sample a pair from its matrix normalized by $n$ (a subprobability). On at least $\exp(-(6-w_i)t)$ of its mass in expectation, none of the differing coordinates **other than $i$** were revealed before time $t\le1/6$. This follows from the distance bound and is independent of the time of $i$. For a fixed schedule of the other bits, any estimate of bit $i$ from the earlier revealed bits must err on at least half the surviving pair mass under the uniform vertex law, by the two marginal bounds. The conditional entropy in nats is at least $2(\log 2)$ times that prediction error. Each available bit has $w_i\le6$. Integrating its reveal time with density $w_i\exp(-w_i t)$ gives a contribution at least $(\log 2)\beta w_i(1-e^{-1})/6\ge\beta w_i/16$ to the expected chain rule sum. This sum is at most $\log n$. All arguments may be made with finitely many bits by merging identical patterns on the vertices.

For a well-rooted cell $A$ take its matrix of total $nw_A$. Outside at most $\rho$ of the weight of its error set, the coordinates are available at level $\kappa/2$. Indeed the six errors of (7) lose at most $\rho$ on taking the symmetric difference. A coordinate in $S_A$ absent from that difference costs at least twice its weight in this loss. Average and discard the coordinates missed by over half the normalized coupling. This also shows that the active-bit budget relative to unit error can be taken to be logarithmic after pruning. It does not bound the number of distinct bits of tiny weight.

## 7. A price inequality with no vertex term in the sparse case

This section does not assume any Hamming labelling. As in [binary prices §1](binary-prices.md), fix $\delta,\alpha>0$, set $L=100/\delta$ and take $|E|\ge\delta n^2$. The box hypothesis is $\min C=o(n^3)$. For any parameters $\rho=\rho_n\ge0$ for which (3) is defined and $B(n,\rho)=o(n^{1/2})$, one has the following alternative. Either there are a probability $\lambda$ on distinct unordered $X$ pairs and cell prices $c$ with
$$
     \lambda_{ij}\le\alpha/n,\qquad
     0\le c_e\le L/n^2,\qquad \sum_e c_e\le6-\rho ,
$$
such that for every subset $S$ of the vertex set
$$
      \sum_{i<j}\lambda_{ij}1_{\{|S\cap\{i,j\}|=1\}}
           \le\sum_{e}c_e1_{\{|S\cap e|\ {\rm odd}\}},           \tag{13}
$$
or else in **every** orientation
$$
             \mathcal N_E\gg_{\delta,\alpha} n^5/B(n,\rho)^2.     \tag{14}
$$
The second conclusion holds on the failing orders for all sufficiently large $n$. On those orders some fixed positive-density subtable has support of size $O_{\delta,\alpha}(B n^2)$ for **all** its triangle tips and satisfies the list bound in §1. The proof uses the finite form of (8), so it applies also to a sufficiently small fixed $\rho$ satisfying the growth requirement on $B$.

Indeed if (13) fails, the same finite separation as in [binary prices §2](binary-prices.md), with zero vertex prices, gives a binary labelling on a subtable of density bounded below in terms of $\delta,\alpha$. After scaling its cell errors are at most one, with entry separation at least $6-\rho$ among used $X$ vertices. Explicitly write $D$ for the minimum of the labelled pair distance averaged over capped probabilities. Strict separation gives $D>0$, put $\epsilon=D/(6-\rho)$, discard cells of error above $\epsilon$ and retain an independent set in the sparse graph of pairs of distance below $D$ on vertices of remaining degree at least $\delta n/4$. Scale by $1/\epsilon$. No bound on the individual vertex weights is needed. Pruning poorly rooted cells as in §4 retains positive density. The genuine triangles in this subtable occupy only $O(Bn^2)$ tips. Equations (9)–(10) give the conclusion. No bound on tips of triangles lost in the first separation step is asserted.

In particular, if some orientation has $\mathcal N_E=o(n^5/(\log n)^2)$ then (13) holds eventually with $\rho=1/\log(2n)$. If $\mathcal N_E\le n^{5-\xi}$ in one orientation for fixed $\xi>0$, choose $k> \max(4,4/\xi)$ fixed and $\rho=1/(8192 k)$ for a **constant** saving in (13). Here $\mathcal N_E$ includes degeneracies. One can use the same conclusion under a corresponding bound for nondegenerate counts with $0<\xi<1$, since the $O(n^4)$ degeneracies are smaller than the threshold in (14).

At the exact budget six the inequality without vertex prices follows already by averaging (7) over all records and paying one unit per cell, with caps depending on their density and an $o(1/n)$ pair cap by §5 of binary six with the tip cutoff tending slowly to zero. This last assertion concerns relaxed cell caps. To see the alternative with exactly the caps above at budget six use the separation argument directly. Any positive-density subtable with entry separation **strictly** greater than six and errors at most one is excluded by a single record (7), independently of the size of the strict excess. If separation of the two convex sets is strict at budget six, choose $\epsilon$ strictly below $D/6$ but above the strict maximum price payoff divided by six before pruning. This gives just that contradiction.

[DATA] [Walk checks](code/check_codex_error_walks.py) include 15,280 ordered pairs at common keys and 1,008 arm matrices in synthetic Hamming examples, with both disjoint errors and a weighted common bit. On irregular weighted cubes they check 24,976 marked walks, reversal, prefix and suffix costs and list counts. The small examples check local identities and constants, not the large-$M$ pruning premise or asymptotic removal.
