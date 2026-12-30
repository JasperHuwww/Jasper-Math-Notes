# Independent answer patterns at the vertices of actual cells

[PROOF, provisional hand proof] **Section 5 strengthens §1 to shared queries with all four states in each part, after a separate triangle count.** Unlike [corner shattering](corner-shattering.md), the main assertion here uses **only** the subcubic count at arbitrary positive density. It concerns projections and allows different query sets for the two directions looking into the same part. Those sets will even be disjoint. The inputs are elementary finite counting estimates.

## 1. Six simultaneous directions

Let $E$ be an order-$n$ partial Latin table with $N=o(n^3)$ four-sets spanning at most seven points. Mark any $A\subseteq E$ of size at least $\alpha n^2$, $\alpha>0$. For every ordered pair of distinct parts $U,V$ among $X,Y,Z$, probe the $U$-vertex of a cell with a query point in $V$. The answer is
* $1$ when the pair is occupied in $A$,
* $0$ when the pair is absent in $E$.

A position occupied only outside $A$ is ignored. For some constant $c_\alpha>0$, set
$$
      D_0=\frac{n^2+4N}{n^3},\qquad L=D_0^{-1/6},\qquad
      d=\lfloor c_\alpha\log L\rfloor .
$$
For each of the six directions one can choose $d$ query points, with the two sets in any one part disjoint, such that **every** one of the $2^{6d}$ joint words occurs on at least $n/(2\sqrt L)$ cells of a common matching in $A$. Take one witnessing cell for each word. These cells can be chosen so that the centres and all the third vertices completing the positive probes are fresh and disjoint within each part, apart from the repeated uses of the same centre vertex. They also avoid all query points. In particular this gives order $\log n$ query sets if $N=O(n^{3-\xi})$ for fixed $\xi>0$. The constant in this last statement can depend on $\xi$.

A growing family of independently selectable words comes with a cost. Prescribing two tests using the **same** query point in different directions is not justified by this assertion. In this separate-query construction each new edge at a centre has its own fresh vertex, so the resulting configurations alone cannot force a four-set on seven vertices.

## 2. A finite synchronization principle

For fixed $h$ let $V_0$ be a set of $r\ge c M$ records, where $M=n$ or $n^2$. For each channel $i=1,\ldots,h$ there are $n$ probes, with response alphabet of size $k_i\in\{2,3,4\}$ and an additional ignored symbol. Assume $1\ll L\le Cn$ with $L\to\infty$ and a fixed $0<\theta<1/4$. For every $S\subseteq V_0$ with $|S|\ge M/L$ and every channel, at least $\theta n$ probes give each of its $k_i$ responses on at least $\theta |S|$ records apiece. There is no condition on how these splitting probes overlap for different channels or subfamilies.

Take independent pools of $m_i=\lfloor c_i\log L\rfloor$ uniform distinct probes in the respective channels. For positive constants $c_i$ chosen below, with probability tending to one there exist subpools, each of size at least $c'\log L$, realizing the full product of the alphabets, with at least $M/\sqrt L$ witnesses per word. Here $c'$ is a positive constant depending on the parameters. The sum of the pool lengths may be required to satisfy $4^{\sum m_i}\le L^{1/4}$.

First choose the sum of the $c_i$ at most $1/(4\log(1/\theta))$. At stage $i$ we will apply the one-channel procedure to any family of size at least $r\theta^{\sum_{j<i}m_j}$. The final size threshold $r\theta^{\sum m_i}$ dominates $M/\sqrt L$. By [corner shattering §3](corner-shattering.md), independently of the input family, except with probability $\exp(-\Omega_\theta(m_i))$ this pool contains a subset of size at least $\lambda m_i$ realizing all words, with at least $r\theta^{\sum_{j\le i}m_j}$ witnesses each, for a fixed $\lambda>0$. At a split into $k$ responses, the parent count dominates $1/(k-1)$ times the sum of the child counts by the same union and intersection argument. Indeed a subset in $1$ to $k-1$ children contributes once, and one in all $k$ contributes twice. The factor per split along the uniform path is at least $4/3$ for all three arities. Use $\log(4/3)$ in place of $\log(3/2)$ when choosing the small entropy cutoff. Skips retain all records. The splitting test is used only on families meeting the required size threshold.

We give the synchronization argument since successful samples for one family do not by themselves work for the exponentially many other families. Suppose the previous channels already have subpools of sizes $d_j$ and one such record family for every previous word. Use the same new random pool for all these families. The expected **fraction** of failing words tends to zero, uniformly in the history. With probability tending to one at least half the words have a successful new subpool. By pigeonhole the same new subpool of length at least $\lambda m_i$ works on a set $\mathcal B$ of previous words of relative size at least $2^{-m_i-1}$.

To shrink the previous subpools together use the following elementary product bound. A set of positions is shattered by $\mathcal B$ when its projection contains all strings there. Independently include each old position $v$ with probability $1/k(v)$ where $k(v)$ is its alphabet size. Then
$$
    \Pr\{\text{the random set is shattered by }\mathcal B\}
       \ \ge\ \frac{|\mathcal B|}{\prod_v k(v)}.                 \tag{1}
$$
Indeed, condition on one position of size $k$ and split the strings by their symbol there. For each subset of the other positions, let $l$ be the number of children shattering it. The parent shatters it without the position if $l>0$, and also with the position if $l=k$. Its weighted contribution is at least $l/k$ since $(k-1)1_{l>0}+1_{l=k}\ge l$. Induction from the empty product proves (1).

In a previous channel of length $d_j$ the number $Z$ of included positions satisfies
$$
             \Pr(Z< d_j/8)
                \le 2^{d_j/8}(7/8)^{d_j}<e^{-d_j/32}.
$$
Choose $c_{i+1}/c_i\le\lambda/1000$ with $\lambda\le1$. Then for all large orders
$$
                    \sum_{j<i} e^{-d_j/32}<2^{-m_i-1}
$$
even when each earlier length has been reduced by a factor eight at each subsequent stage, since $d_j\ge\lambda m_j/8^{i-1-j}$. Thus (1) gives a shattered subset retaining at least one eighth of each old channel. For every word on the reduced subpools choose one old word of $\mathcal B$ extending it. All new words occur over this particular extension with the required multiplicity. There are only $h$ stages, proving the principle. The argument permits arbitrary dependence between response functions on one record.

## 3. Application to the six projections

Discard from $A$ cells incident to any vertex of **original marked degree** below $\rho n$ with $\rho=\alpha/6$. This removes at most $3\rho n^2$ cells. A greedy matching on what remains has size at least $\alpha n/6$ since each chosen cell removes at most $3n$. Use this matching as the records in §2. Keep the tests in the original mark $A$.

Fix a direction and a subfamily of $s\ge n/L$ records. Their source vertices are distinct, and the number of marked pairs at these vertices is at least $\rho sn$. Thus at least $\rho n/2$ queries give a marked response on at least $\rho s/2$ of the records. Take $\theta=\rho/128$. If fewer than $\theta n$ queries split, at least $b\ge\rho n/4$ of the preceding queries have fewer than $\theta s$ holes apiece. On this $s$-by-$b$ rectangle the host projection has density at least $1-\theta$. The matched-pair count of [corner shattering §2](corner-shattering.md) gives
$$
                 (1-\theta)^2 b/n\le 2\theta +
                                      \frac{n^2+4N}{s^2 b}
                             \le 2\theta+4L^{-4}/\rho .
$$
This is impossible. The argument is identical on each ordered projection. This verifies the splitting property with no degree regularity, cut convergence or ordinary-octahedron hypothesis.

## 4. Freshness after selection

With probability tending to one the initial pools have no repeated vertex within a part, by their independence across directions and logarithmic sizes. We can also discard $o(n/\sqrt L)$ records so that no centre or third vertex of a positive response within a record coincides with a query, with each other, or with another centre vertex within that record, apart from the intended uses. Indeed for any record a given query hits a centre with probability $1/n$. At a fixed source the third vertex of a positive test depends injectively on its query wherever defined. Comparing it with a fixed centre costs at most $1/n$, and comparing it with any query in its own part, or with a third vertex of another test in that part, costs at most $1/(n-1)$ by exposing the other query first. There are $O((\sum m_i)^2)$ tests of equality per record. The chosen matching has size at most $n$, hence the expected number of defective records is $O((\sum m_i)^2)$. Markov gives the assertion as $L\le n^{1/6}$. This calculation concerns the original pools, so selecting subpools creates no conditioning issue.

For any fixed query and role the positive third vertex is also injective in the **record**, by distinctness of the sources in the matching and Latin uniqueness. The same is true of the centre vertices. Therefore one previously chosen record excludes at most $O((1+\sum m_i)^2)$ candidates. Since the total number of words is at most $L^{1/4}$ this costs $o(n/\sqrt L)$ choices. The common probability-one conclusions of §2 and the preceding paragraph give the asserted multiplicities and a greedy choice of all fresh witnesses.

## 5. The same query for both ends of a cell

We can in fact use just **three** query sets. At a centre $(x,y,z)\in A$, query $b\in Z$ by the two pairs $(x,b),(y,b)$ together. Use $1$ for presence in $A$, $0$ for absence from $E$, ignoring mixed mark status in either bit. Use the same convention in the other two parts. Keep $N=o(n^3)$ and $L$ of §1. Then for some $c_\alpha>0$ one may take $d=\lfloor c_\alpha\log L\rfloor$ queries in each part so that every one of the $4^{3d}$ words has at least $n^2/(2\sqrt L)$ centre cells in $A$. At every $11$, the three opposite pairs of the loose triangle can all be required empty **in the host**. In the displayed orientation the triangle is
$$
      (x,y,z),\quad (x,y',b),\quad (x',y,b),
      \qquad
      (x',y'),\ (x',z),\ (y',z)\text{ absent}.                  \tag{2}
$$
One may choose $\lfloor n/L\rfloor$ centres for **each** word simultaneously, with no vertex identifications except the fixed query vertices and the intended uses at each centre. In particular these centres form a matching. The independent directions of §1 can be recovered by splitting each of the three query sets in two and prescribing extra zero bits. The argument here uses graph triangle removal only to find many initial cells with a fixed positive fraction of $11$ answers in every orientation. All estimates after this input are elementary.

### 5.1. Initialization

For some $\rho>0$ depending only on $\alpha$, at least $\alpha n^2/2$ cells have at least $\rho n$ answers $11$ in **each** of the three parts. For example, take all cells with few such answers in $Z$. On their three pair projections all their generating triangles are edge-disjoint by Latin uniqueness. The number of graph triangles is at most the sum of the $11$ counts on their $XY$ edges measured in the full mark $A$. If there are at least $\alpha n^2/6$ such cells, graph triangle removal gives at least $c(\alpha)n^3$ triangles. Choosing $\rho<c(\alpha)$ excludes this many bad cells on each axis. Retain the good cells as records and continue testing with the original mark.

### 5.2. A one-sided comparison with a moving query set

Let $S$ be any set of $s$ retained cells and identify them by their $XY$ positions. At each $x$ use an arbitrary set $B_x$ of letters, possibly empty. Write $d_x$ for the number of selected $y$ at $x$, $e_x=|B_x|$, and $\ell_x$ for the number of holes of $H$ between these $y$ and $B_x$. Put
$$
             p=\frac{\sum_x d_x e_x}{sn},\qquad
             l=\frac{\sum_x\ell_x}{sn}.
$$
The following finite estimate holds for every $s>0$ with no lower degree assumptions:
$$
                 p \le 2\sqrt l+\frac{n^2}{s}\sqrt{D_0}.           \tag{3}
$$
Indeed, the ordered matching count in this $d_x$-by-$e_x$ rectangle gives
$$
   (d_x e_x-\ell_x)^2/n\le n^2+4N+2d_x\ell_x .
$$
Each ordered pair with a missing cross uses one of the holes and at most $d_x$ choices for its common row per orientation. Expanding the square and using $e_x\le n$ gives
$$
         d_x e_x\le \sqrt{n(n^2+4N)}+2\sqrt{n d_x\ell_x}.
$$
Summing and applying Cauchy proves (3). In this argument $B_x$ is shared by the selected $y$ at fixed $x$. Interchanging $x,y$ is allowed with the corresponding opposite shadow.

### 5.3. Simultaneous splitting into four states

At $s\ge n^2/L$ the additive cost in (3) is at most $L^{-2}$. For any $B\subseteq Z$ let $p_{ij}$ be the count of state $ij$ on $S\times B$ divided by $sn$. Set $B_x=\{b\in B:(x,b)\text{ marked}\}$. Then $p\ge p_{11}$ and $l=p_{10}$. Reverse the ends for the second bound below. Finally take $B_x$ with $(x,b)$ absent instead, for the third bound. This gives
$$
 p_{11}\le2\sqrt{p_{10}}+L^{-2},\qquad
 p_{11}\le2\sqrt{p_{01}}+L^{-2},\qquad
 p_{01}\le2\sqrt{p_{00}}+L^{-2}.                                \tag{4}
$$
For each $b$ with any of its four frequencies below $\theta$, assign it to one such deficient state. On the four disjoint sets so obtained the respective $11$ masses are bounded by $\theta$, $2\sqrt\theta+L^{-2}$ twice, and $2\sqrt{2\sqrt\theta+L^{-2}}+L^{-2}$. Choose $\theta>0$ sufficiently small in terms of $\rho$ so their sum is below $\rho/2$ for all large orders, and $\theta\le\rho/2$. By initialization at least $\theta n$ queries remain. This proves the splitting hypothesis of §2 on all three channels with $M=n^2$.

### 5.4. Opposite holes and simultaneous disjointness

The random pools in §2 allow us to drop $o(n^2/\sqrt L)$ defective records before selecting the final subpools, or after selection by testing all original pool positions. A sampled query coinciding with a centre or unwanted third vertex, or two third vertices coinciding in a common part, costs $O((1+\sum m_i)^2/n)$ in probability at a given record by the argument of §4. Within one query the two new third vertices are in different parts. For an answer $11$ with $b\ne z$, any violation of (2) gives an actual four-set on at most seven vertices. The three triangle cells are distinct, and the extra cell cannot equal any of them because it occupies a pair of the three degree-one vertices. Each four-set admits boundedly many orders and choices of the missing pair. Thus over all centres and orientations at most $O(N)$ such query records fail. The expected number touched by the pools is $O((\sum m_i)N/n)=O(n^2 L^{-6}\log L)$. Markov gives the claimed deletion bound. In particular at least $n^2/(2\sqrt L)$ candidates remain per word.

At a fixed query and role a vertex can be a third vertex of at most $n$ records, since it determines the source vertex by Latin uniqueness. A fixed centre vertex has the same load bound. Each chosen record therefore excludes at most $O(n(1+\sum m_i)^2)$ later records. The total number required is at most $nL^{-3/4}$. The resulting cost is $o(n^2/\sqrt L)$ and greedy selection succeeds.

The three channel sets are shared by all centres. This is a joint statement about actual marked cells, with prescribed absences in the ambient table. Queries still avoid the vertices of the chosen centres. In particular (2) describes three empty pairs rather than filling any one of them.

## 6. Checks

[DATA] [Integer tests](code/check_codex_joint_shattering.py) passed. There were 8,376 product projection checks including all subfamilies on the $(3,4)$ and $(2,2,3)$ alphabets. The counting tests on 34 boards used 105,570 moving subrectangles, 18,360 one-sided sums, 13,068 oriented marked triangles and 27,414 charges to four-sets. There are at most 24 charges per four-set if each possible fourth cell is counted once per permutation of the parts. Choose the three generating cells and the permutation. Then the centre is determined by the two intersection parts. These calculations check finite steps. The use of triangle removal and the limiting multiplicity statements are hand proofs.

## 7. A four-set lower bound from dimension

Write $d_*(A,E)$ for the largest common query length in the three-part assertion of §5, using only **one** centre per word, including simultaneous freshness and the opposite holes. Set it to zero if positive length is impossible. At each fixed marked density floor $\alpha$ there are constants $a_\alpha,b_\alpha>0$ such that
$$
          N+n^2 \ge a_\alpha n^3 \exp(-b_\alpha d_*(A,E)).      \tag{5}
$$
Indeed, the bound in §5 with its fixed constant holds whenever $D_0$ is sufficiently small depending only on $\alpha$. Otherwise along failures with $D_0\to0$ one has $n\to\infty$ and all the estimates give that bound. Reversing the logarithm and absorbing the floor gives (5) there. At larger $D_0$ decrease $a_\alpha$.

In particular a uniform bound on this dimension forces cubic supersaturation. Even $d_*(A,E)=o(\log n)$ implies $N\ge n^{3-o(1)}$. Either hypothesis may be imposed on any one marked shadow by using its ordinary binary VC dimension. Indeed, projecting the joint words to this one bit on its query set gives all traces in the marked shadow, since a required absence is absent even in $E$. One may also bound the VC dimension of the ambient shadow. This gives a sufficient criterion only. The estimates allow all six dimensions to be of order $\log n$.
